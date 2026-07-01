from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any

import numpy as np

from fiwi_graph_rl.agent.action_space import (
    MultiTimescaleActionSpec,
    build_action_space,
    default_action,
    sanitize_action,
    should_update,
)
from fiwi_graph_rl.agent.reward import RewardWeights, compute_reward
from fiwi_graph_rl.env.channel_model import ChannelConfig, WirelessChannel
from fiwi_graph_rl.env.failure_model import FailureConfig, FailureModel, StaleMessageBuffer
from fiwi_graph_rl.env.spaces import Box, DictSpace, Env
from fiwi_graph_rl.env.traffic_model import TrafficConfig, TrafficGenerator


@dataclass(frozen=True)
class FiWiEnvConfig:
    num_onus: int
    num_routers: int
    num_mecs: int
    devices_per_onu: int
    episode_length: int
    step_duration_ms: float
    fiber_capacity_mbps: float
    fiber_propagation_ms: float
    num_spectrum_slices: int
    medium_interval: int
    slow_interval: int
    max_queue: float
    queue_latency_ms: float
    mec_service_rate_tasks: float
    local_service_rate_tasks: float
    imputation_method: str

    @classmethod
    def from_mapping(cls, config: dict[str, Any]) -> "FiWiEnvConfig":
        return cls(
            num_onus=int(config["num_onus"]),
            num_routers=int(config["num_routers"]),
            num_mecs=int(config["num_mecs"]),
            devices_per_onu=int(config["devices_per_onu"]),
            episode_length=int(config["episode_length"]),
            step_duration_ms=float(config["step_duration_ms"]),
            fiber_capacity_mbps=float(config["fiber_capacity_mbps"]),
            fiber_propagation_ms=float(config["fiber_propagation_ms"]),
            num_spectrum_slices=int(config["num_spectrum_slices"]),
            medium_interval=int(config["medium_interval"]),
            slow_interval=int(config["slow_interval"]),
            max_queue=float(config["max_queue"]),
            queue_latency_ms=float(config["queue_latency_ms"]),
            mec_service_rate_tasks=float(config["mec_service_rate_tasks"]),
            local_service_rate_tasks=float(config["local_service_rate_tasks"]),
            imputation_method=str(config["imputation_method"]),
        )


class FiWiEnv(Env):
    """Gymnasium-compatible FiWi MEC simulator with stochastic wireless coordination."""

    metadata = {"render_modes": ["ansi"]}

    def __init__(self, config: dict[str, Any]):
        self.raw_config = config
        self.random_seed = int(config.get("random_seed", 0))
        self.config = FiWiEnvConfig.from_mapping(config["env"])
        self.rng = np.random.default_rng(self.random_seed)

        self.channel_config = ChannelConfig.from_mapping(config["channel"])
        self.traffic_config = TrafficConfig.from_mapping(config["traffic"])
        self.failure_config = FailureConfig.from_mapping(config["failure"])
        self.reward_weights = RewardWeights.from_mapping(config["reward"])

        self.channel = WirelessChannel(self.channel_config, np.random.default_rng(self.random_seed + 1))
        self.traffic = TrafficGenerator(self.traffic_config, np.random.default_rng(self.random_seed + 2))
        self.failure_model = FailureModel(self.failure_config, np.random.default_rng(self.random_seed + 3))

        self.num_devices = self.config.num_onus * self.config.devices_per_onu
        self.device_to_onu = np.repeat(np.arange(self.config.num_onus), self.config.devices_per_onu)
        self.action_spec = MultiTimescaleActionSpec(
            num_devices=self.num_devices,
            num_onus=self.config.num_onus,
            num_routers=self.config.num_routers,
            num_mecs=self.config.num_mecs,
            num_spectrum_slices=self.config.num_spectrum_slices,
            medium_interval=self.config.medium_interval,
            slow_interval=self.config.slow_interval,
        )
        self.action_space = build_action_space(self.action_spec)
        self.observation_space = self._build_observation_space()

        self._init_topology()
        self.time_step = 0
        self.last_action = default_action(self.action_spec)
        self.skipped_updates = 0
        self.wireless_buffer = StaleMessageBuffer((self.num_devices, 4), decay=self.failure_config.imputation_decay)
        self._reset_state()

    def _build_observation_space(self) -> DictSpace:
        return DictSpace(
            {
                "onu": Box(0.0, 1.0, shape=(self.config.num_onus, 3), dtype=np.float32),
                "router": Box(0.0, 1.0, shape=(self.config.num_routers, 3), dtype=np.float32),
                "mec": Box(0.0, 1.0, shape=(self.config.num_mecs, 3), dtype=np.float32),
                "device": Box(0.0, 1.0, shape=(self.num_devices, 3), dtype=np.float32),
                "wireless_link": Box(0.0, 1.0, shape=(self.num_devices, 4), dtype=np.float32),
                "failure_mask": Box(0.0, 1.0, shape=(self.num_devices,), dtype=np.float32),
                "step": Box(0.0, 1.0, shape=(1,), dtype=np.float32),
            }
        )

    def _init_topology(self) -> None:
        self.onu_positions = self.rng.uniform(0.0, 1000.0, size=(self.config.num_onus, 2))
        self.router_positions = self.rng.uniform(0.0, 1000.0, size=(self.config.num_routers, 2))
        mec_indices = np.arange(self.config.num_mecs) % self.config.num_onus
        self.mec_positions = self.onu_positions[mec_indices] + self.rng.normal(0.0, 20.0, size=(self.config.num_mecs, 2))
        device_offsets = self.rng.normal(0.0, 35.0, size=(self.num_devices, 2))
        self.device_positions = self.onu_positions[self.device_to_onu] + device_offsets
        self.device_distances = np.linalg.norm(
            self.device_positions - self.onu_positions[self.device_to_onu], axis=1
        )

    def set_failure_config(self, failure_config: FailureConfig) -> None:
        self.failure_config = failure_config
        self.failure_model.with_config(failure_config)
        self.wireless_buffer.decay = failure_config.imputation_decay

    def set_num_onus(self, num_onus: int) -> None:
        env_dict = dict(self.raw_config["env"])
        env_dict["num_onus"] = int(num_onus)
        self.raw_config["env"] = env_dict
        self.config = replace(self.config, num_onus=int(num_onus))

    def reset(self, *, seed: int | None = None, options: dict[str, Any] | None = None):
        super().reset(seed=seed)
        if seed is not None:
            self.random_seed = int(seed)
            self.rng = np.random.default_rng(self.random_seed)
            self.channel.rng = np.random.default_rng(self.random_seed + 1)
            self.traffic.rng = np.random.default_rng(self.random_seed + 2)
            self.failure_model.rng = np.random.default_rng(self.random_seed + 3)
        self._init_topology()
        self._reset_state()
        self.failure_model.reset(self.num_devices, self.config.episode_length)
        self.wireless_buffer.reset()
        observation = self._observation()
        return observation, {"seed": self.random_seed}

    def _reset_state(self) -> None:
        self.time_step = 0
        self.skipped_updates = 0
        self.device_queue = np.zeros(self.num_devices, dtype=np.float64)
        self.onu_queue = np.zeros(self.config.num_onus, dtype=np.float64)
        self.router_buffer = np.zeros(self.config.num_routers, dtype=np.float64)
        self.mec_queue = np.zeros(self.config.num_mecs, dtype=np.float64)
        self.fiber_util = np.zeros(self.config.num_onus, dtype=np.float64)
        self.router_load = np.zeros(self.config.num_routers, dtype=np.float64)
        self.router_throughput = np.zeros(self.config.num_routers, dtype=np.float64)
        self.mec_cpu = np.zeros(self.config.num_mecs, dtype=np.float64)
        self.mec_memory = np.zeros(self.config.num_mecs, dtype=np.float64)
        self.last_wireless_features = np.zeros((self.num_devices, 4), dtype=np.float32)
        self.last_failure_mask = np.zeros(self.num_devices, dtype=bool)
        self.last_action = default_action(self.action_spec)

    def step(self, action: dict[str, Any]):
        cleaned = sanitize_action(action, self.action_spec)
        if should_update(self.time_step, self.config.medium_interval):
            self.last_action["offload"] = cleaned["offload"]
        if should_update(self.time_step, self.config.slow_interval):
            self.last_action["routing"] = cleaned["routing"]
            self.last_action["traffic_shift"] = cleaned["traffic_shift"]
        self.last_action["power"] = cleaned["power"]
        self.last_action["spectrum"] = cleaned["spectrum"]

        failure_state = self.failure_model.step(self.time_step, self.num_devices)
        self.last_failure_mask = failure_state.failed_mask
        delivered_mask = ~failure_state.failed_mask & (failure_state.delay_steps == 0)
        self.skipped_updates += int(failure_state.failed_mask.sum())

        per_slice_counts = np.bincount(
            self.last_action["spectrum"], minlength=self.config.num_spectrum_slices
        ).astype(np.float64)
        per_slice_counts = np.maximum(per_slice_counts[self.last_action["spectrum"]], 1.0)
        bandwidth_fraction = 1.0 / per_slice_counts
        metrics = self.channel.sample_link_metrics(
            self.device_distances,
            tx_power_scale=np.maximum(self.last_action["power"], 1e-3),
            bandwidth_fraction=bandwidth_fraction,
        )
        raw_wireless_features = metrics.as_features().astype(np.float32)
        self.last_wireless_features = self.wireless_buffer.update(
            raw_wireless_features,
            delivered_mask=delivered_mask,
            method=self.config.imputation_method,
        )

        arrivals = self.traffic.sample_device_arrivals(self.num_devices)
        self.device_queue += arrivals
        effective_rate = metrics.achievable_rate_mbps.copy()
        effective_rate[failure_state.failed_mask] *= 0.02
        effective_rate[failure_state.delay_steps > 0] *= 0.5
        service_capacity_tasks = (
            effective_rate * (self.config.step_duration_ms / 1000.0) / self.traffic_config.task_size_mbits
        )
        transmitted_tasks = np.minimum(self.device_queue, service_capacity_tasks)
        self.device_queue -= transmitted_tasks

        offload_targets = self.last_action["offload"]
        local_mask = offload_targets == 0
        local_processed = np.minimum(
            transmitted_tasks[local_mask], self.config.local_service_rate_tasks * self.config.step_duration_ms
        )
        local_backlog = transmitted_tasks[local_mask] - local_processed
        if local_backlog.size:
            self.device_queue[np.flatnonzero(local_mask)] += local_backlog

        offload_mask = ~local_mask
        offloaded_tasks = transmitted_tasks[offload_mask]
        if offloaded_tasks.size:
            mec_ids = offload_targets[offload_mask] - 1
            np.add.at(self.mec_queue, mec_ids, offloaded_tasks)
            onu_ids = self.device_to_onu[offload_mask]
            np.add.at(self.onu_queue, onu_ids, offloaded_tasks)

        self._apply_fiber_and_mec_service()
        latency = self._estimate_latency(metrics.delay_ms, failure_state.delay_steps, offload_targets)
        total_energy = self._estimate_energy(self.last_action["power"], local_mask)
        normalized_queues = [
            self.device_queue / self.config.max_queue,
            self.onu_queue / self.config.max_queue,
            self.router_buffer / self.config.max_queue,
            self.mec_queue / self.config.max_queue,
        ]
        breakdown = compute_reward(latency, normalized_queues, total_energy, self.reward_weights)

        self.time_step += 1
        terminated = False
        truncated = self.time_step >= self.config.episode_length
        observation = self._observation()
        info = {
            "mean_latency_ms": breakdown.mean_latency_ms,
            "p95_latency_ms": breakdown.p95_latency_ms,
            "congestion_penalty": breakdown.congestion_penalty,
            "congestion_rate": breakdown.congestion_rate,
            "total_energy": breakdown.total_energy,
            "skipped_updates": self.skipped_updates,
            "failed_wireless_links": int(failure_state.failed_mask.sum()),
            "delayed_wireless_links": int((failure_state.delay_steps > 0).sum()),
        }
        return observation, breakdown.reward, terminated, truncated, info

    def _apply_fiber_and_mec_service(self) -> None:
        route = self.last_action["routing"]
        shifted = np.clip(self.onu_queue + self.last_action["traffic_shift"], 0.0, None)
        fiber_capacity_tasks = (
            self.config.fiber_capacity_mbps
            * (self.config.step_duration_ms / 1000.0)
            / self.traffic_config.task_size_mbits
        )
        moved_from_onu = np.minimum(shifted, fiber_capacity_tasks)
        self.onu_queue = np.maximum(0.0, shifted - moved_from_onu)
        self.fiber_util = np.clip(moved_from_onu / max(fiber_capacity_tasks, 1e-9), 0.0, 1.0)
        self.router_buffer *= 0.75
        np.add.at(self.router_buffer, route, moved_from_onu)
        self.router_load = np.clip(self.router_buffer / self.config.max_queue, 0.0, 1.0)
        throughput_per_router = np.bincount(route, weights=moved_from_onu, minlength=self.config.num_routers)
        self.router_throughput = np.clip(throughput_per_router / max(fiber_capacity_tasks, 1.0), 0.0, 1.0)

        service = np.minimum(self.mec_queue, self.config.mec_service_rate_tasks * (1.0 - 0.3 * self.mec_cpu))
        self.mec_queue -= service
        self.mec_cpu = np.clip(0.85 * self.mec_cpu + 0.15 * (service / max(self.config.mec_service_rate_tasks, 1e-9)), 0.0, 1.0)
        self.mec_memory = np.clip(0.8 * self.mec_memory + 0.2 * (self.mec_queue / self.config.max_queue), 0.0, 1.0)

    def _estimate_latency(self, wireless_delay: np.ndarray, delay_steps: np.ndarray, offload_targets: np.ndarray) -> np.ndarray:
        queue_delay = (
            self.device_queue
            + self.onu_queue[self.device_to_onu]
            + np.where(offload_targets > 0, self.mec_queue[np.maximum(offload_targets - 1, 0)], 0.0)
        ) * self.config.queue_latency_ms
        fiber_delay = np.where(offload_targets > 0, 2.0 * self.config.fiber_propagation_ms, 0.0)
        stale_delay = delay_steps.astype(np.float64) * self.config.step_duration_ms
        return wireless_delay + queue_delay + fiber_delay + stale_delay

    def _estimate_energy(self, power: np.ndarray, local_mask: np.ndarray) -> float:
        radio_energy = float(np.sum(np.square(power)))
        local_cpu_energy = float(local_mask.sum()) * 0.05
        mec_energy = float(np.sum(self.mec_cpu)) * 0.1
        return radio_energy + local_cpu_energy + mec_energy

    def _observation(self) -> dict[str, np.ndarray]:
        onu_users = np.bincount(self.device_to_onu, minlength=self.config.num_onus) / max(self.config.devices_per_onu, 1)
        onu = np.stack(
            [
                np.clip(self.onu_queue / self.config.max_queue, 0.0, 1.0),
                np.clip(self.fiber_util, 0.0, 1.0),
                np.clip(onu_users, 0.0, 1.0),
            ],
            axis=-1,
        )
        router = np.stack(
            [
                np.clip(self.router_load, 0.0, 1.0),
                np.clip(self.router_buffer / self.config.max_queue, 0.0, 1.0),
                self.router_throughput,
            ],
            axis=-1,
        )
        mec = np.stack(
            [
                np.clip(self.mec_cpu, 0.0, 1.0),
                np.clip(self.mec_memory, 0.0, 1.0),
                np.clip(self.mec_queue / self.config.max_queue, 0.0, 1.0),
            ],
            axis=-1,
        )
        max_rate = self.channel_config.bandwidth_mhz * np.log2(1.0 + 10 ** (self.channel_config.snr_max_db / 10.0))
        link = self.last_wireless_features.copy()
        if link.size:
            link[:, 0] = np.clip(link[:, 0] / max(self.channel_config.snr_max_db, 1e-9), 0.0, 1.0)
            link[:, 1] = np.clip(link[:, 1] / max(max_rate, 1e-9), 0.0, 1.0)
            link[:, 2] = np.clip(link[:, 2], 0.0, 1.0)
            link[:, 3] = np.clip(link[:, 3] / 20.0, 0.0, 1.0)
        device = np.stack(
            [
                np.clip(self.device_queue / self.config.max_queue, 0.0, 1.0),
                self.device_to_onu / max(self.config.num_onus - 1, 1),
                link[:, 1] if link.size else np.zeros(self.num_devices),
            ],
            axis=-1,
        )
        return {
            "onu": onu.astype(np.float32),
            "router": router.astype(np.float32),
            "mec": mec.astype(np.float32),
            "device": device.astype(np.float32),
            "wireless_link": link.astype(np.float32),
            "failure_mask": self.last_failure_mask.astype(np.float32),
            "step": np.asarray([self.time_step / max(self.config.episode_length, 1)], dtype=np.float32),
        }

    def flatten_observation(self, observation: dict[str, np.ndarray]) -> np.ndarray:
        return np.concatenate([np.asarray(value, dtype=np.float32).ravel() for value in observation.values()])

    @property
    def flat_observation_dim(self) -> int:
        return int(sum(np.prod(space.shape) for space in self.observation_space.spaces.values()))

    def render(self):
        return (
            f"step={self.time_step} mean_onu_queue={self.onu_queue.mean():.3f} "
            f"mean_mec_queue={self.mec_queue.mean():.3f} skipped_updates={self.skipped_updates}"
        )
