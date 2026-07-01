from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class FailureConfig:
    failure_rate: float
    min_duration_steps: int
    max_duration_steps: int
    max_delay_steps: int
    stale_threshold_steps: int
    imputation_decay: float
    gradient_noise_std: float

    @classmethod
    def from_mapping(cls, config: dict) -> "FailureConfig":
        return cls(
            failure_rate=float(config["failure_rate"]),
            min_duration_steps=int(config["min_duration_steps"]),
            max_duration_steps=int(config["max_duration_steps"]),
            max_delay_steps=int(config["max_delay_steps"]),
            stale_threshold_steps=int(config["stale_threshold_steps"]),
            imputation_decay=float(config["imputation_decay"]),
            gradient_noise_std=float(config["gradient_noise_std"]),
        )


@dataclass(frozen=True)
class FailureState:
    failed_mask: np.ndarray
    delay_steps: np.ndarray
    stale_mask: np.ndarray


class FailureModel:
    """Episode-level link dropouts, delay injection, and staleness tracking."""

    def __init__(self, config: FailureConfig, rng: np.random.Generator | None = None):
        self.config = config
        self.rng = rng or np.random.default_rng()
        self._windows: list[tuple[int, int, int]] = []
        self._last_delivered_step: np.ndarray | None = None

    def with_config(self, config: FailureConfig) -> "FailureModel":
        self.config = config
        return self

    def reset(self, num_links: int, episode_length: int) -> None:
        self._windows = []
        self._last_delivered_step = np.zeros(num_links, dtype=np.int64)
        selected = self.rng.random(num_links) < self.config.failure_rate
        for link_id in np.flatnonzero(selected):
            duration = int(
                self.rng.integers(
                    self.config.min_duration_steps,
                    max(self.config.min_duration_steps + 1, self.config.max_duration_steps + 1),
                )
            )
            latest_start = max(1, episode_length - duration + 1)
            start = int(self.rng.integers(0, latest_start))
            self._windows.append((int(link_id), start, start + duration))

    def step(self, step_idx: int, num_links: int) -> FailureState:
        failed = np.zeros(num_links, dtype=bool)
        for link_id, start, end in self._windows:
            if start <= step_idx < end:
                failed[link_id] = True
        delay = np.zeros(num_links, dtype=np.int64)
        if self.config.max_delay_steps > 0:
            delayed = (~failed) & (self.rng.random(num_links) < self.config.failure_rate)
            delay[delayed] = self.rng.integers(1, self.config.max_delay_steps + 1, size=int(delayed.sum()))
        if self._last_delivered_step is None or len(self._last_delivered_step) != num_links:
            self._last_delivered_step = np.zeros(num_links, dtype=np.int64)
        delivered = ~failed & (delay == 0)
        self._last_delivered_step[delivered] = step_idx
        staleness = step_idx - self._last_delivered_step
        stale = staleness > self.config.stale_threshold_steps
        return FailureState(failed_mask=failed, delay_steps=delay, stale_mask=stale)


class StaleMessageBuffer:
    """Zero, last-value, or exponential learned-imputation for missing neighbor messages."""

    def __init__(self, feature_shape: tuple[int, ...], decay: float):
        self.decay = float(decay)
        self.last_value = np.zeros(feature_shape, dtype=np.float32)
        self.running_mean = np.zeros(feature_shape, dtype=np.float32)
        self.seen = np.zeros(feature_shape[0], dtype=bool)

    def reset(self) -> None:
        self.last_value.fill(0.0)
        self.running_mean.fill(0.0)
        self.seen.fill(False)

    def update(self, values: np.ndarray, delivered_mask: np.ndarray, method: str = "learned") -> np.ndarray:
        values = np.asarray(values, dtype=np.float32)
        delivered = np.asarray(delivered_mask, dtype=bool)
        if values.shape != self.last_value.shape:
            raise ValueError(f"expected values shape {self.last_value.shape}, got {values.shape}")
        self.running_mean[delivered] = (
            self.decay * self.running_mean[delivered] + (1.0 - self.decay) * values[delivered]
        )
        self.last_value[delivered] = values[delivered]
        self.seen[delivered] = True
        if method == "zero":
            output = np.zeros_like(values)
            output[delivered] = values[delivered]
            return output
        if method == "last":
            output = self.last_value.copy()
            output[~self.seen] = 0.0
            return output
        if method == "learned":
            output = self.last_value.copy()
            missing = ~delivered
            output[missing] = self.decay * self.last_value[missing] + (1.0 - self.decay) * self.running_mean[missing]
            output[~self.seen] = 0.0
            return output
        raise ValueError(f"unknown imputation method: {method}")
