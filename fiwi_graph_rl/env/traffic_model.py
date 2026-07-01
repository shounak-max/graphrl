from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class TrafficConfig:
    poisson_lambda: float
    burst_probability: float
    burst_multiplier: float
    task_size_mbits: float

    @classmethod
    def from_mapping(cls, config: dict) -> "TrafficConfig":
        return cls(
            poisson_lambda=float(config["poisson_lambda"]),
            burst_probability=float(config["burst_probability"]),
            burst_multiplier=float(config["burst_multiplier"]),
            task_size_mbits=float(config["task_size_mbits"]),
        )


class TrafficGenerator:
    """Poisson traffic with independent burst amplification."""

    def __init__(self, config: TrafficConfig, rng: np.random.Generator | None = None):
        self.config = config
        self.rng = rng or np.random.default_rng()

    def sample_device_arrivals(self, num_devices: int) -> np.ndarray:
        base = self.rng.poisson(self.config.poisson_lambda, size=num_devices).astype(np.float64)
        burst_mask = self.rng.random(num_devices) < self.config.burst_probability
        base[burst_mask] *= self.config.burst_multiplier
        return base

    def sample_onu_arrivals(self, device_to_onu: np.ndarray) -> np.ndarray:
        device_arrivals = self.sample_device_arrivals(len(device_to_onu))
        return np.bincount(device_to_onu, weights=device_arrivals, minlength=int(device_to_onu.max()) + 1)

    def tasks_to_mbits(self, tasks: np.ndarray | float) -> np.ndarray:
        return np.asarray(tasks, dtype=np.float64) * self.config.task_size_mbits
