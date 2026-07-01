"""Per-agent local PPO trainer with gradient clipping and noise injection."""

from __future__ import annotations

from typing import Any

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from fiwi_graph_rl.agent.ppo_agent import PPOAgent, PPOConfig, RolloutBuffer


class LocalPPOTrainer:
    """Manages local PPO updates for a single federated agent.

    Supports gradient noise injection (for robustness curriculum)
    and gradient clipping per the PPOConfig.
    """

    def __init__(
        self,
        agent: PPOAgent,
        agent_id: int,
        config: PPOConfig,
        gradient_noise_std: float = 0.0,
    ):
        self.agent = agent
        self.agent_id = agent_id
        self.config = config
        self.gradient_noise_std = gradient_noise_std
        self.buffer = RolloutBuffer()
        self._last_sync_step: int = 0
        self._total_updates: int = 0

    @property
    def staleness(self) -> int:
        """Steps since last federated sync."""
        return self._total_updates - self._last_sync_step

    def record_sync(self, step: int) -> None:
        """Mark that a federated sync occurred at this step."""
        self._last_sync_step = step

    def collect_transition(
        self,
        obs: dict[str, np.ndarray],
        action: dict[str, np.ndarray],
        reward: float,
        value: float,
        log_prob: float,
        done: bool,
    ) -> None:
        """Store a single transition in the local buffer."""
        self.buffer.add(obs, action, reward, value, log_prob, done)

    def update(self) -> dict[str, float]:
        """Perform a local PPO update and return metrics."""
        if len(self.buffer) == 0:
            return {"policy_loss": 0.0, "value_loss": 0.0, "entropy": 0.0, "agent_id": self.agent_id}

        last_value = self.agent.get_value(self.buffer.observations[-1])
        returns, advantages = self.buffer.compute_returns_and_advantages(
            last_value, self.config.gamma, self.config.gae_lambda
        )
        advantages = (advantages - advantages.mean()) / (advantages.std() + 1e-8)

        total_policy_loss = 0.0
        total_value_loss = 0.0
        total_entropy = 0.0
        n_updates = 0

        for _ in range(self.config.update_epochs):
            indices = np.random.permutation(len(self.buffer))
            for start in range(0, len(self.buffer), max(self.config.minibatch_size, 1)):
                end = min(start + self.config.minibatch_size, len(self.buffer))
                batch_indices = indices[start:end]

                for idx in batch_indices:
                    obs = self.buffer.observations[idx]
                    act = self.buffer.actions[idx]
                    old_log_prob = self.buffer.log_probs[idx]
                    ret = returns[idx]
                    adv = advantages[idx]

                    new_log_prob, value, entropy = self.agent.evaluate_actions(obs, act)

                    log_ratio = torch.clamp(new_log_prob - old_log_prob, min=-20.0, max=20.0)
                    ratio = torch.exp(log_ratio)
                    adv_t = torch.tensor(adv, dtype=torch.float32)
                    surr1 = ratio * adv_t
                    surr2 = torch.clamp(
                        ratio, 1.0 - self.config.clip_epsilon, 1.0 + self.config.clip_epsilon
                    ) * adv_t
                    policy_loss = -torch.min(surr1, surr2)

                    ret_t = torch.tensor(ret, dtype=torch.float32)
                    value_loss = F.smooth_l1_loss(value, ret_t)

                    loss = (
                        policy_loss
                        + self.config.value_coef * value_loss
                        - self.config.entropy_coef * entropy
                    )

                    self.agent.optimizer.zero_grad()
                    loss.backward()

                    # Inject gradient noise if curriculum demands it
                    if self.gradient_noise_std > 0.0:
                        for param in self.agent.parameters():
                            if param.grad is not None:
                                noise = torch.randn_like(param.grad) * self.gradient_noise_std
                                param.grad.add_(noise)

                    nn.utils.clip_grad_norm_(
                        self.agent.parameters(), self.config.max_grad_norm
                    )
                    self.agent.optimizer.step()

                    total_policy_loss += policy_loss.item()
                    total_value_loss += value_loss.item()
                    total_entropy += entropy.item()
                    n_updates += 1

        self._total_updates += 1
        n_updates = max(n_updates, 1)
        self.buffer.clear()
        return {
            "policy_loss": total_policy_loss / n_updates,
            "value_loss": total_value_loss / n_updates,
            "entropy": total_entropy / n_updates,
            "agent_id": self.agent_id,
        }

    def get_encoder_state_dict(self) -> dict[str, torch.Tensor]:
        """Return the encoder state dict for federated aggregation."""
        full = self.agent.state_dict()
        return {k: v.clone().detach() for k, v in full.items() if k.startswith("gnn_encoder.")}
