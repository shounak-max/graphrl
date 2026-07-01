"""Greedy nearest-MEC offloading baseline."""

from __future__ import annotations

from typing import Any

import numpy as np

from fiwi_graph_rl.agent.action_space import MultiTimescaleActionSpec, default_action


class GreedyOffloadPolicy:
    """Offloads every device task to the nearest MEC server (by queue length).

    Falls back to nearest-by-position if no queue info is available.
    """

    def __init__(self, action_spec: MultiTimescaleActionSpec):
        self.action_spec = action_spec

    def select_action(
        self,
        observation: dict[str, np.ndarray],
        device_to_onu: np.ndarray | None = None,
        onu_positions: np.ndarray | None = None,
        mec_positions: np.ndarray | None = None,
    ) -> dict[str, np.ndarray]:
        action = default_action(self.action_spec)
        num_devices = self.action_spec.num_devices
        num_mecs = self.action_spec.num_mecs

        mec_features = observation.get("mec", None)
        if mec_features is not None and num_mecs > 0:
            # Greedy: pick MEC with lowest queue (3rd feature = queue/max_queue)
            mec_queues = mec_features[:, 2] if mec_features.ndim == 2 else np.zeros(num_mecs)
            best_mec = int(np.argmin(mec_queues))
            # Offload target: 0 = local, 1..num_mecs = MEC server
            action["offload"] = np.full(num_devices, best_mec + 1, dtype=np.int64)
        elif onu_positions is not None and mec_positions is not None and device_to_onu is not None:
            # Fallback: nearest MEC by position
            offload = np.zeros(num_devices, dtype=np.int64)
            for d in range(num_devices):
                onu_id = device_to_onu[d]
                dists = np.linalg.norm(onu_positions[onu_id] - mec_positions, axis=1)
                offload[d] = int(np.argmin(dists)) + 1
            action["offload"] = offload
        else:
            # Default: all offload to MEC 0
            action["offload"] = np.ones(num_devices, dtype=np.int64)

        return action
