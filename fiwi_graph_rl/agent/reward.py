from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class RewardWeights:
    alpha: float
    beta: float
    gamma: float
    congestion_threshold: float

    @classmethod
    def from_mapping(cls, config: dict) -> "RewardWeights":
        return cls(
            alpha=float(config["alpha"]),
            beta=float(config["beta"]),
            gamma=float(config["gamma"]),
            congestion_threshold=float(config["congestion_threshold"]),
        )


@dataclass(frozen=True)
class RewardBreakdown:
    reward: float
    mean_latency_ms: float
    p95_latency_ms: float
    congestion_penalty: float
    congestion_rate: float
    total_energy: float


def compute_reward(latencies_ms: np.ndarray, normalized_queues: list[np.ndarray], total_energy: float, weights: RewardWeights):
    latencies = np.asarray(latencies_ms, dtype=np.float64)
    if latencies.size == 0:
        latencies = np.zeros(1, dtype=np.float64)
    queue_vector = np.concatenate([np.asarray(queue, dtype=np.float64).ravel() for queue in normalized_queues])
    overflow = np.maximum(0.0, queue_vector - weights.congestion_threshold)
    congestion_penalty = float(overflow.sum())
    congestion_rate = float(np.any(queue_vector > weights.congestion_threshold))
    mean_latency = float(np.mean(latencies))
    p95_latency = float(np.percentile(latencies, 95))
    energy = float(total_energy)
    reward = -weights.alpha * mean_latency - weights.beta * congestion_penalty - weights.gamma * energy
    return RewardBreakdown(
        reward=float(reward),
        mean_latency_ms=mean_latency,
        p95_latency_ms=p95_latency,
        congestion_penalty=congestion_penalty,
        congestion_rate=congestion_rate,
        total_energy=energy,
    )
