"""Centralized DQN baseline — single-agent upper bound with full state access."""

from __future__ import annotations

from typing import Any

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from fiwi_graph_rl.agent.action_space import MultiTimescaleActionSpec, default_action


class _QNetwork(nn.Module):
    """Simple MLP Q-network over flattened state; outputs Q-values for discretised actions."""

    def __init__(self, obs_dim: int, num_actions: int, hidden_dim: int = 128):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(obs_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, num_actions),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


class ReplayBuffer:
    """Fixed-size ring buffer for experience replay."""

    def __init__(self, capacity: int = 10000):
        self.capacity = int(capacity)
        self.buffer: list[tuple[np.ndarray, int, float, np.ndarray, bool]] = []
        self.position = 0

    def push(self, state: np.ndarray, action: int, reward: float, next_state: np.ndarray, done: bool) -> None:
        entry = (state, action, reward, next_state, done)
        if len(self.buffer) < self.capacity:
            self.buffer.append(entry)
        else:
            self.buffer[self.position] = entry
        self.position = (self.position + 1) % self.capacity

    def sample(self, batch_size: int, rng: np.random.Generator | None = None) -> list:
        rng = rng or np.random.default_rng()
        indices = rng.integers(0, len(self.buffer), size=batch_size)
        return [self.buffer[i] for i in indices]

    def __len__(self) -> int:
        return len(self.buffer)


class CentralizedDQNAgent:
    """Single-agent DQN with full-state access.

    Discretises the joint action space into a manageable set of
    macro-actions for tractability.
    """

    # Macro-action presets: combinations of (power_level, offload_mode, routing_mode)
    POWER_LEVELS = [0.3, 0.5, 0.8]
    OFFLOAD_MODES = ["local", "greedy"]
    ROUTING_MODES = ["round_robin", "load_balance"]

    def __init__(
        self,
        obs_dim: int,
        action_spec: MultiTimescaleActionSpec,
        hidden_dim: int = 128,
        lr: float = 1e-3,
        gamma: float = 0.99,
        epsilon_start: float = 1.0,
        epsilon_end: float = 0.05,
        epsilon_decay: int = 500,
        batch_size: int = 32,
        target_update_freq: int = 100,
        buffer_capacity: int = 10000,
    ):
        self.action_spec = action_spec
        self.gamma = gamma
        self.epsilon_start = epsilon_start
        self.epsilon_end = epsilon_end
        self.epsilon_decay = epsilon_decay
        self.batch_size = batch_size
        self.target_update_freq = target_update_freq

        # Build macro-action table
        self.macro_actions: list[tuple[float, str, str]] = [
            (p, o, r)
            for p in self.POWER_LEVELS
            for o in self.OFFLOAD_MODES
            for r in self.ROUTING_MODES
        ]
        num_actions = len(self.macro_actions)

        self.q_net = _QNetwork(obs_dim, num_actions, hidden_dim)
        self.target_net = _QNetwork(obs_dim, num_actions, hidden_dim)
        self.target_net.load_state_dict(self.q_net.state_dict())
        self.optimizer = torch.optim.Adam(self.q_net.parameters(), lr=lr)
        self.replay = ReplayBuffer(buffer_capacity)
        self.rng = np.random.default_rng()
        self._steps = 0

    @property
    def epsilon(self) -> float:
        return self.epsilon_end + (self.epsilon_start - self.epsilon_end) * np.exp(
            -self._steps / max(self.epsilon_decay, 1)
        )

    def _macro_to_action(self, macro_idx: int) -> dict[str, np.ndarray]:
        """Convert a macro-action index to a full action dict."""
        power_level, offload_mode, routing_mode = self.macro_actions[macro_idx]
        action = default_action(self.action_spec)
        action["power"] = np.full(self.action_spec.num_devices, power_level, dtype=np.float32)

        if offload_mode == "local":
            action["offload"] = np.zeros(self.action_spec.num_devices, dtype=np.int64)
        else:
            # Greedy: round-robin across MECs
            action["offload"] = (np.arange(self.action_spec.num_devices, dtype=np.int64) % self.action_spec.num_mecs) + 1

        if routing_mode == "round_robin":
            action["routing"] = np.arange(self.action_spec.num_onus, dtype=np.int64) % self.action_spec.num_routers
        else:
            # Load balance: spread evenly
            action["routing"] = np.arange(self.action_spec.num_onus, dtype=np.int64) % max(self.action_spec.num_routers, 1)

        return action

    def select_action(self, flat_obs: np.ndarray) -> tuple[dict[str, np.ndarray], int]:
        """Epsilon-greedy action selection."""
        self._steps += 1
        if self.rng.random() < self.epsilon:
            macro_idx = int(self.rng.integers(0, len(self.macro_actions)))
        else:
            with torch.no_grad():
                state_t = torch.as_tensor(flat_obs, dtype=torch.float32).unsqueeze(0)
                q_values = self.q_net(state_t)
                macro_idx = int(q_values.argmax(dim=1).item())
        return self._macro_to_action(macro_idx), macro_idx

    def store_transition(
        self, state: np.ndarray, macro_idx: int, reward: float, next_state: np.ndarray, done: bool
    ) -> None:
        self.replay.push(state, macro_idx, reward, next_state, done)

    def update(self) -> float:
        """One step of DQN update. Returns loss value."""
        if len(self.replay) < self.batch_size:
            return 0.0

        batch = self.replay.sample(self.batch_size, self.rng)
        states = torch.as_tensor(np.array([t[0] for t in batch]), dtype=torch.float32)
        actions = torch.as_tensor([t[1] for t in batch], dtype=torch.long)
        rewards = torch.as_tensor([t[2] for t in batch], dtype=torch.float32)
        next_states = torch.as_tensor(np.array([t[3] for t in batch]), dtype=torch.float32)
        dones = torch.as_tensor([t[4] for t in batch], dtype=torch.float32)

        current_q = self.q_net(states).gather(1, actions.unsqueeze(1)).squeeze(1)
        with torch.no_grad():
            next_q = self.target_net(next_states).max(dim=1).values
            target_q = rewards + self.gamma * next_q * (1.0 - dones)

        loss = F.mse_loss(current_q, target_q)
        self.optimizer.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(self.q_net.parameters(), 1.0)
        self.optimizer.step()

        if self._steps % self.target_update_freq == 0:
            self.target_net.load_state_dict(self.q_net.state_dict())

        return loss.item()
