from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np

from fiwi_graph_rl.env.spaces import Box, DictSpace, MultiDiscrete


@dataclass(frozen=True)
class MultiTimescaleActionSpec:
    num_devices: int
    num_onus: int
    num_routers: int
    num_mecs: int
    num_spectrum_slices: int
    medium_interval: int
    slow_interval: int

    @property
    def discrete_dims(self) -> dict[str, tuple[int, int]]:
        return {
            "spectrum": (self.num_devices, self.num_spectrum_slices),
            "offload": (self.num_devices, self.num_mecs + 1),
            "routing": (self.num_onus, self.num_routers),
        }


def build_action_space(spec: MultiTimescaleActionSpec) -> DictSpace:
    return DictSpace(
        {
            "power": Box(0.0, 1.0, shape=(spec.num_devices,), dtype=np.float32),
            "spectrum": MultiDiscrete([spec.num_spectrum_slices] * spec.num_devices),
            "offload": MultiDiscrete([spec.num_mecs + 1] * spec.num_devices),
            "routing": MultiDiscrete([spec.num_routers] * spec.num_onus),
            "traffic_shift": Box(-1.0, 1.0, shape=(spec.num_onus,), dtype=np.float32),
        }
    )


def default_action(spec: MultiTimescaleActionSpec) -> dict[str, np.ndarray]:
    return {
        "power": np.full(spec.num_devices, 0.5, dtype=np.float32),
        "spectrum": np.arange(spec.num_devices, dtype=np.int64) % spec.num_spectrum_slices,
        "offload": np.ones(spec.num_devices, dtype=np.int64),
        "routing": np.arange(spec.num_onus, dtype=np.int64) % spec.num_routers,
        "traffic_shift": np.zeros(spec.num_onus, dtype=np.float32),
    }


def sanitize_action(action: dict[str, Any] | None, spec: MultiTimescaleActionSpec) -> dict[str, np.ndarray]:
    cleaned = default_action(spec)
    if action is None:
        return cleaned
    if "power" in action:
        cleaned["power"] = np.clip(np.asarray(action["power"], dtype=np.float32), 0.0, 1.0).reshape(spec.num_devices)
    if "spectrum" in action:
        cleaned["spectrum"] = (
            np.asarray(action["spectrum"], dtype=np.int64).reshape(spec.num_devices) % spec.num_spectrum_slices
        )
    if "offload" in action:
        cleaned["offload"] = np.clip(
            np.asarray(action["offload"], dtype=np.int64).reshape(spec.num_devices), 0, spec.num_mecs
        )
    if "routing" in action:
        cleaned["routing"] = np.clip(
            np.asarray(action["routing"], dtype=np.int64).reshape(spec.num_onus), 0, spec.num_routers - 1
        )
    if "traffic_shift" in action:
        cleaned["traffic_shift"] = np.clip(
            np.asarray(action["traffic_shift"], dtype=np.float32).reshape(spec.num_onus), -1.0, 1.0
        )
    return cleaned


def should_update(step_idx: int, interval: int) -> bool:
    return step_idx % interval == 0
