"""Wireless-aware federated update scheduler: skip agents with stale links."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np


@dataclass(frozen=True)
class SyncDecision:
    """Per-agent sync decision for a federated round."""
    agent_id: int
    should_sync: bool
    staleness: int
    reason: str


class WirelessAwareUpdateScheduler:
    """Decides which agents participate in federated sync each round.

    Agents whose wireless coordination link is in failure or whose
    staleness exceeds a threshold are skipped.
    """

    def __init__(
        self,
        sync_frequency_steps: int = 50,
        stale_skip_threshold_steps: int = 100,
    ):
        self.sync_frequency = int(sync_frequency_steps)
        self.stale_skip_threshold = int(stale_skip_threshold_steps)
        self._last_sync_step: dict[int, int] = {}
        self._skip_counts: dict[int, int] = {}
        self._total_rounds: int = 0

    @classmethod
    def from_config(cls, config: dict[str, Any]) -> "WirelessAwareUpdateScheduler":
        fed_cfg = config.get("federated", {})
        return cls(
            sync_frequency_steps=int(fed_cfg.get("sync_frequency_steps", 50)),
            stale_skip_threshold_steps=int(fed_cfg.get("stale_skip_threshold_steps", 100)),
        )

    def should_sync_global(self, global_step: int) -> bool:
        """Check if this global step triggers a federated sync round."""
        return global_step > 0 and global_step % self.sync_frequency == 0

    def decide(
        self,
        agent_ids: list[int],
        failure_masks: dict[int, bool],
        global_step: int,
    ) -> list[SyncDecision]:
        """For each agent, decide whether to participate in sync.

        Args:
            agent_ids: List of agent IDs.
            failure_masks: {agent_id: True if link is failed}.
            global_step: Current global step.

        Returns:
            List of SyncDecision per agent.
        """
        self._total_rounds += 1
        decisions = []
        for agent_id in agent_ids:
            last_sync = self._last_sync_step.get(agent_id, 0)
            staleness = global_step - last_sync
            link_failed = failure_masks.get(agent_id, False)

            if link_failed:
                self._skip_counts[agent_id] = self._skip_counts.get(agent_id, 0) + 1
                decisions.append(SyncDecision(
                    agent_id=agent_id,
                    should_sync=False,
                    staleness=staleness,
                    reason="wireless_link_failed",
                ))
            elif staleness > self.stale_skip_threshold:
                self._skip_counts[agent_id] = self._skip_counts.get(agent_id, 0) + 1
                decisions.append(SyncDecision(
                    agent_id=agent_id,
                    should_sync=False,
                    staleness=staleness,
                    reason="staleness_exceeded",
                ))
            else:
                self._last_sync_step[agent_id] = global_step
                decisions.append(SyncDecision(
                    agent_id=agent_id,
                    should_sync=True,
                    staleness=staleness,
                    reason="ok",
                ))
        return decisions

    def get_skip_counts(self) -> dict[int, int]:
        """Return cumulative skip count per agent."""
        return dict(self._skip_counts)

    @property
    def total_rounds(self) -> int:
        return self._total_rounds

    def reset(self) -> None:
        self._last_sync_step.clear()
        self._skip_counts.clear()
        self._total_rounds = 0
