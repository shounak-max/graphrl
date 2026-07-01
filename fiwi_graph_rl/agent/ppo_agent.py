"""PPO agent with multi-timescale actor-critic and GNN backbone."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from fiwi_graph_rl.agent.action_space import MultiTimescaleActionSpec, default_action, should_update
from fiwi_graph_rl.graph.gnn_encoder import HeteroGraphEncoder
from fiwi_graph_rl.graph.hetero_graph import build_hetero_data


@dataclass(frozen=True)
class PPOConfig:
    hidden_dim: int
    learning_rate: float
    gamma: float
    gae_lambda: float
    clip_epsilon: float
    value_coef: float
    entropy_coef: float
    max_grad_norm: float
    update_epochs: int
    minibatch_size: int

    @classmethod
    def from_mapping(cls, config: dict) -> "PPOConfig":
        return cls(
            hidden_dim=int(config["hidden_dim"]),
            learning_rate=float(config["learning_rate"]),
            gamma=float(config["gamma"]),
            gae_lambda=float(config["gae_lambda"]),
            clip_epsilon=float(config["clip_epsilon"]),
            value_coef=float(config["value_coef"]),
            entropy_coef=float(config["entropy_coef"]),
            max_grad_norm=float(config["max_grad_norm"]),
            update_epochs=int(config["update_epochs"]),
            minibatch_size=int(config["minibatch_size"]),
        )


class _ContinuousHead(nn.Module):
    """Outputs mean and log_std for continuous actions (power, traffic_shift)."""

    def __init__(self, input_dim: int, output_dim: int):
        super().__init__()
        self.mean_layer = nn.Linear(input_dim, output_dim)
        self.log_std = nn.Parameter(torch.zeros(output_dim))

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        mean = torch.sigmoid(self.mean_layer(x))
        return mean, self.log_std.expand_as(mean)


class _DiscreteHead(nn.Module):
    """Outputs logits for a single categorical per unit."""

    def __init__(self, input_dim: int, num_units: int, num_categories: int):
        super().__init__()
        self.num_units = num_units
        self.num_categories = num_categories
        self.logits_layer = nn.Linear(input_dim, num_units * num_categories)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raw = self.logits_layer(x)
        return raw.view(-1, self.num_units, self.num_categories)


class PPOAgent(nn.Module):
    """Multi-timescale PPO agent with GNN encoder and separate action heads."""

    def __init__(
        self,
        gnn_encoder: HeteroGraphEncoder,
        action_spec: MultiTimescaleActionSpec,
        ppo_config: PPOConfig,
    ):
        super().__init__()
        self.gnn_encoder = gnn_encoder
        self.action_spec = action_spec
        self.ppo_config = ppo_config

        policy_input_dim = gnn_encoder.hidden_dim + gnn_encoder.global_dim
        hidden = ppo_config.hidden_dim

        # Shared policy trunk
        self.policy_trunk = nn.Sequential(
            nn.Linear(policy_input_dim, hidden),
            nn.ReLU(),
            nn.Linear(hidden, hidden),
            nn.ReLU(),
        )

        # Continuous heads
        self.power_head = _ContinuousHead(hidden, action_spec.num_devices)
        self.traffic_shift_head = _ContinuousHead(hidden, action_spec.num_onus)

        # Discrete heads
        self.spectrum_head = _DiscreteHead(
            hidden, action_spec.num_devices, action_spec.num_spectrum_slices
        )
        self.offload_head = _DiscreteHead(
            hidden, action_spec.num_devices, action_spec.num_mecs + 1
        )
        self.routing_head = _DiscreteHead(
            hidden, action_spec.num_onus, action_spec.num_routers
        )

        # Value function
        self.value_trunk = nn.Sequential(
            nn.Linear(gnn_encoder.global_dim, hidden),
            nn.ReLU(),
            nn.Linear(hidden, hidden),
            nn.ReLU(),
            nn.Linear(hidden, 1),
        )

        self.optimizer = torch.optim.Adam(self.parameters(), lr=ppo_config.learning_rate)

    def forward_policy(
        self, observation: dict[str, np.ndarray]
    ) -> tuple[dict[str, Any], dict[str, torch.Tensor], torch.Tensor]:
        """Produce actions, log_probs, and value from a single observation."""
        data = build_hetero_data(observation)
        node_embs, global_emb = self.gnn_encoder(data)

        # Use the ONU-0 node embedding as the representative local embedding
        local_emb = node_embs["onu"].mean(dim=0)
        policy_input = torch.cat([local_emb, global_emb], dim=-1).unsqueeze(0)
        trunk_out = self.policy_trunk(policy_input)

        # Continuous actions
        power_mean, power_log_std = self.power_head(trunk_out)
        power_dist = torch.distributions.Normal(power_mean, power_log_std.clamp(-5.0, 2.0).exp())
        power_sample = power_dist.rsample().clamp(0.0, 1.0)

        shift_mean, shift_log_std = self.traffic_shift_head(trunk_out)
        shift_dist = torch.distributions.Normal(
            shift_mean * 2.0 - 1.0, shift_log_std.clamp(-5.0, 2.0).exp()
        )
        shift_sample = shift_dist.rsample().clamp(-1.0, 1.0)

        # Discrete actions
        spectrum_logits = self.spectrum_head(trunk_out)
        spectrum_dist = torch.distributions.Categorical(logits=spectrum_logits)
        spectrum_sample = spectrum_dist.sample()

        offload_logits = self.offload_head(trunk_out)
        offload_dist = torch.distributions.Categorical(logits=offload_logits)
        offload_sample = offload_dist.sample()

        routing_logits = self.routing_head(trunk_out)
        routing_dist = torch.distributions.Categorical(logits=routing_logits)
        routing_sample = routing_dist.sample()

        # Aggregate log probs
        log_probs = {
            "power": power_dist.log_prob(power_sample).sum(),
            "traffic_shift": shift_dist.log_prob(shift_sample).sum(),
            "spectrum": spectrum_dist.log_prob(spectrum_sample).sum(),
            "offload": offload_dist.log_prob(offload_sample).sum(),
            "routing": routing_dist.log_prob(routing_sample).sum(),
        }

        # Entropy
        entropies = {
            "power": power_dist.entropy().sum(),
            "traffic_shift": shift_dist.entropy().sum(),
            "spectrum": spectrum_dist.entropy().sum(),
            "offload": offload_dist.entropy().sum(),
            "routing": routing_dist.entropy().sum(),
        }

        # Value
        value = self.value_trunk(global_emb.unsqueeze(0)).squeeze()

        action = {
            "power": power_sample.squeeze(0).detach().cpu().numpy(),
            "spectrum": spectrum_sample.squeeze(0).detach().cpu().numpy(),
            "offload": offload_sample.squeeze(0).detach().cpu().numpy(),
            "routing": routing_sample.squeeze(0).detach().cpu().numpy(),
            "traffic_shift": shift_sample.squeeze(0).detach().cpu().numpy(),
        }

        return action, log_probs, entropies, value

    def evaluate_actions(
        self,
        observation: dict[str, np.ndarray],
        action: dict[str, np.ndarray],
    ) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        """Re-evaluate log_probs, value, and entropy for a stored transition."""
        data = build_hetero_data(observation)
        node_embs, global_emb = self.gnn_encoder(data)

        local_emb = node_embs["onu"].mean(dim=0)
        policy_input = torch.cat([local_emb, global_emb], dim=-1).unsqueeze(0)
        trunk_out = self.policy_trunk(policy_input)

        total_log_prob = torch.tensor(0.0)
        total_entropy = torch.tensor(0.0)

        # Power
        power_mean, power_log_std = self.power_head(trunk_out)
        power_dist = torch.distributions.Normal(power_mean, power_log_std.clamp(-5.0, 2.0).exp())
        power_tensor = torch.as_tensor(action["power"], dtype=torch.float32).unsqueeze(0)
        total_log_prob = total_log_prob + power_dist.log_prob(power_tensor).sum()
        total_entropy = total_entropy + power_dist.entropy().sum()

        # Traffic shift
        shift_mean, shift_log_std = self.traffic_shift_head(trunk_out)
        shift_dist = torch.distributions.Normal(
            shift_mean * 2.0 - 1.0, shift_log_std.clamp(-5.0, 2.0).exp()
        )
        shift_tensor = torch.as_tensor(action["traffic_shift"], dtype=torch.float32).unsqueeze(0)
        total_log_prob = total_log_prob + shift_dist.log_prob(shift_tensor).sum()
        total_entropy = total_entropy + shift_dist.entropy().sum()

        # Spectrum
        spectrum_logits = self.spectrum_head(trunk_out)
        spectrum_dist = torch.distributions.Categorical(logits=spectrum_logits)
        spectrum_tensor = torch.as_tensor(action["spectrum"], dtype=torch.long).unsqueeze(0)
        total_log_prob = total_log_prob + spectrum_dist.log_prob(spectrum_tensor).sum()
        total_entropy = total_entropy + spectrum_dist.entropy().sum()

        # Offload
        offload_logits = self.offload_head(trunk_out)
        offload_dist = torch.distributions.Categorical(logits=offload_logits)
        offload_tensor = torch.as_tensor(action["offload"], dtype=torch.long).unsqueeze(0)
        total_log_prob = total_log_prob + offload_dist.log_prob(offload_tensor).sum()
        total_entropy = total_entropy + offload_dist.entropy().sum()

        # Routing
        routing_logits = self.routing_head(trunk_out)
        routing_dist = torch.distributions.Categorical(logits=routing_logits)
        routing_tensor = torch.as_tensor(action["routing"], dtype=torch.long).unsqueeze(0)
        total_log_prob = total_log_prob + routing_dist.log_prob(routing_tensor).sum()
        total_entropy = total_entropy + routing_dist.entropy().sum()

        value = self.value_trunk(global_emb.unsqueeze(0)).squeeze()

        return total_log_prob, value, total_entropy

    @torch.no_grad()
    def act(self, observation: dict[str, np.ndarray]) -> tuple[dict[str, np.ndarray], dict[str, Any]]:
        """Select action for environment interaction (no grad)."""
        self.eval()
        action, log_probs, entropies, value = self.forward_policy(observation)
        total_lp = sum(v.item() for v in log_probs.values())
        info = {
            "log_prob": total_lp,
            "value": value.item(),
            "entropy": sum(v.item() for v in entropies.values()),
        }
        self.train()
        return action, info

    def get_value(self, observation: dict[str, np.ndarray]) -> float:
        """Get value estimate for a single observation."""
        data = build_hetero_data(observation)
        _, global_emb = self.gnn_encoder(data)
        value = self.value_trunk(global_emb.unsqueeze(0)).squeeze()
        return value.item()


class RolloutBuffer:
    """Simple rollout buffer for on-policy PPO collection."""

    def __init__(self):
        self.observations: list[dict[str, np.ndarray]] = []
        self.actions: list[dict[str, np.ndarray]] = []
        self.rewards: list[float] = []
        self.values: list[float] = []
        self.log_probs: list[float] = []
        self.dones: list[bool] = []

    def add(
        self,
        obs: dict[str, np.ndarray],
        action: dict[str, np.ndarray],
        reward: float,
        value: float,
        log_prob: float,
        done: bool,
    ) -> None:
        self.observations.append(obs)
        self.actions.append(action)
        self.rewards.append(reward)
        self.values.append(value)
        self.log_probs.append(log_prob)
        self.dones.append(done)

    def compute_returns_and_advantages(
        self, last_value: float, gamma: float, gae_lambda: float
    ) -> tuple[np.ndarray, np.ndarray]:
        """GAE advantage estimation."""
        n = len(self.rewards)
        advantages = np.zeros(n, dtype=np.float64)
        last_gae = 0.0
        for t in reversed(range(n)):
            next_value = last_value if t == n - 1 else self.values[t + 1]
            next_non_terminal = 0.0 if self.dones[t] else 1.0
            delta = self.rewards[t] + gamma * next_value * next_non_terminal - self.values[t]
            last_gae = delta + gamma * gae_lambda * next_non_terminal * last_gae
            advantages[t] = last_gae
        returns = advantages + np.array(self.values, dtype=np.float64)
        return returns, advantages

    def clear(self) -> None:
        self.observations.clear()
        self.actions.clear()
        self.rewards.clear()
        self.values.clear()
        self.log_probs.clear()
        self.dones.clear()

    def __len__(self) -> int:
        return len(self.rewards)


def ppo_update(
    agent: PPOAgent,
    buffer: RolloutBuffer,
    config: PPOConfig,
) -> dict[str, float]:
    """Perform PPO update on collected rollout data."""
    if len(buffer) == 0:
        return {"policy_loss": 0.0, "value_loss": 0.0, "entropy": 0.0}

    last_value = agent.get_value(buffer.observations[-1])
    returns, advantages = buffer.compute_returns_and_advantages(
        last_value, config.gamma, config.gae_lambda
    )
    advantages = (advantages - advantages.mean()) / (advantages.std() + 1e-8)

    total_policy_loss = 0.0
    total_value_loss = 0.0
    total_entropy = 0.0
    n_updates = 0

    for _ in range(config.update_epochs):
        indices = np.random.permutation(len(buffer))
        for start in range(0, len(buffer), max(config.minibatch_size, 1)):
            end = min(start + config.minibatch_size, len(buffer))
            batch_indices = indices[start:end]

            for idx in batch_indices:
                obs = buffer.observations[idx]
                act = buffer.actions[idx]
                old_log_prob = buffer.log_probs[idx]
                ret = returns[idx]
                adv = advantages[idx]

                new_log_prob, value, entropy = agent.evaluate_actions(obs, act)

                log_ratio = torch.clamp(new_log_prob - old_log_prob, min=-20.0, max=20.0)
                ratio = torch.exp(log_ratio)
                adv_tensor = torch.tensor(adv, dtype=torch.float32)
                surr1 = ratio * adv_tensor
                surr2 = torch.clamp(ratio, 1.0 - config.clip_epsilon, 1.0 + config.clip_epsilon) * adv_tensor
                policy_loss = -torch.min(surr1, surr2)

                ret_tensor = torch.tensor(ret, dtype=torch.float32)
                value_loss = F.smooth_l1_loss(value, ret_tensor)

                loss = policy_loss + config.value_coef * value_loss - config.entropy_coef * entropy

                agent.optimizer.zero_grad()
                loss.backward()
                nn.utils.clip_grad_norm_(agent.parameters(), config.max_grad_norm)
                agent.optimizer.step()

                total_policy_loss += policy_loss.item()
                total_value_loss += value_loss.item()
                total_entropy += entropy.item()
                n_updates += 1

    n_updates = max(n_updates, 1)
    return {
        "policy_loss": total_policy_loss / n_updates,
        "value_loss": total_value_loss / n_updates,
        "entropy": total_entropy / n_updates,
    }
