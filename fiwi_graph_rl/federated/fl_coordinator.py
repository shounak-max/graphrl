"""Staleness-weighted FedAvg aggregation for GNN encoder weights."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import math
import torch
from torch import nn


@dataclass
class FederatedUpdate:
    """Represents a local model update ready for aggregation."""
    agent_id: int
    state_dict: dict[str, torch.Tensor]
    staleness: int  # steps since last sync
    step: int  # global step when update was produced


class StalenessWeightedFedAvg:
    """FedAvg with exponential staleness-weighted averaging.

    weight_i = exp(-lambda * staleness_i)
    Only encoder weights are shared (not policy heads).
    """

    def __init__(
        self,
        staleness_lambda: float = 0.1,
        share_encoder_only: bool = True,
    ):
        self.staleness_lambda = float(staleness_lambda)
        self.share_encoder_only = share_encoder_only
        self.global_state: dict[str, torch.Tensor] | None = None
        self._aggregation_count = 0

    @classmethod
    def from_config(cls, config: dict[str, Any]) -> "StalenessWeightedFedAvg":
        fed_cfg = config.get("federated", {})
        return cls(
            staleness_lambda=float(fed_cfg.get("staleness_lambda", 0.1)),
            share_encoder_only=bool(fed_cfg.get("share_encoder_only", True)),
        )

    def _filter_encoder_keys(self, state_dict: dict[str, torch.Tensor]) -> dict[str, torch.Tensor]:
        """Keep only GNN encoder parameters."""
        if not self.share_encoder_only:
            return state_dict
        return {
            k: v
            for k, v in state_dict.items()
            if k.startswith("gnn_encoder.") or k.startswith("gnn_encoder_")
        }

    def initialize_global(self, model: nn.Module) -> None:
        """Set initial global state from a model."""
        full_state = model.state_dict()
        self.global_state = {
            k: v.clone().detach() for k, v in self._filter_encoder_keys(full_state).items()
        }

    def compute_weight(self, staleness: int) -> float:
        """Exponential staleness weight."""
        return math.exp(-self.staleness_lambda * staleness)

    def aggregate(self, updates: list[FederatedUpdate]) -> dict[str, torch.Tensor]:
        """Perform staleness-weighted averaging across local updates."""
        if not updates:
            if self.global_state is None:
                raise ValueError("No updates and no global state.")
            return self.global_state

        # Compute weights
        weights = [self.compute_weight(u.staleness) for u in updates]
        total_weight = sum(weights)
        if total_weight < 1e-12:
            total_weight = 1.0

        # Filter to encoder keys
        filtered_updates = [self._filter_encoder_keys(u.state_dict) for u in updates]

        if not filtered_updates[0]:
            raise ValueError("No GNN encoder weights found in federated updates.")

        # Weighted average
        keys = list(filtered_updates[0].keys())
        averaged: dict[str, torch.Tensor] = {}
        for key in keys:
            stacked = torch.stack([u[key].float() for u in filtered_updates])
            weight_tensor = torch.tensor(weights, dtype=torch.float32).view(-1, *([1] * (stacked.dim() - 1)))
            averaged[key] = (stacked * weight_tensor).sum(dim=0) / total_weight

        self.global_state = averaged
        self._aggregation_count += 1
        return averaged

    def distribute(self, model: nn.Module) -> None:
        """Load the global averaged encoder weights into a model."""
        if self.global_state is None:
            return
        current_state = model.state_dict()
        current_state.update(self.global_state)
        model.load_state_dict(current_state, strict=False)

    @property
    def aggregation_count(self) -> int:
        return self._aggregation_count
