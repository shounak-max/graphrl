"""Unit tests for environment modules."""

import numpy as np
import pytest

from fiwi_graph_rl.env.channel_model import ChannelConfig, WirelessChannel
from fiwi_graph_rl.env.traffic_model import TrafficConfig, TrafficGenerator
from fiwi_graph_rl.env.failure_model import FailureConfig, FailureModel, StaleMessageBuffer
from fiwi_graph_rl.env.fiwi_env import FiWiEnv


def test_channel_model():
    cfg = ChannelConfig(
        bandwidth_mhz=20.0, snr_min_db=0.0, snr_max_db=30.0,
        path_loss_exponent=3.0, reference_distance_m=1.0,
        tx_power_dbm=20.0, noise_floor_dbm=-90.0,
        packet_size_bits=1000, base_delay_ms=0.5
    )
    ch = WirelessChannel(cfg)
    metrics = ch.sample_link_metrics(np.array([10.0, 50.0]))
    assert metrics.snr_db.shape == (2,)
    assert metrics.achievable_rate_mbps.shape == (2,)
    assert metrics.delay_ms.shape == (2,)


def test_traffic_model():
    cfg = TrafficConfig(poisson_lambda=2.0, burst_probability=0.1, burst_multiplier=5.0, task_size_mbits=0.1)
    tg = TrafficGenerator(cfg)
    arr = tg.sample_device_arrivals(10)
    assert arr.shape == (10,)
    assert np.all(arr >= 0)


def test_failure_model():
    cfg = FailureConfig(
        failure_rate=0.5, min_duration_steps=2, max_duration_steps=5,
        max_delay_steps=2, stale_threshold_steps=5, imputation_decay=0.8, gradient_noise_std=0.0
    )
    fm = FailureModel(cfg)
    fm.reset(10, 100)
    state = fm.step(10, 10)
    assert state.failed_mask.shape == (10,)
    assert state.delay_steps.shape == (10,)


def test_stale_buffer():
    buf = StaleMessageBuffer((2, 4), decay=0.5)
    val1 = np.ones((2, 4))
    delivered = np.array([True, False])
    out = buf.update(val1, delivered, method="last")
    np.testing.assert_allclose(out[0], 1.0)
    np.testing.assert_allclose(out[1], 0.0)  # Not seen yet
    
    val2 = np.full((2, 4), 2.0)
    out2 = buf.update(val2, np.array([False, True]), method="last")
    np.testing.assert_allclose(out2[0], 1.0) # Last value
    np.testing.assert_allclose(out2[1], 2.0) 


def test_fiwi_env():
    config = {
        "random_seed": 42,
        "env": {
            "num_onus": 2, "num_routers": 1, "num_mecs": 1, "devices_per_onu": 5,
            "episode_length": 10, "step_duration_ms": 1.0, "fiber_capacity_mbps": 1000.0,
            "fiber_propagation_ms": 0.1, "num_spectrum_slices": 2, "medium_interval": 5,
            "slow_interval": 20, "max_queue": 100.0, "queue_latency_ms": 0.25,
            "mec_service_rate_tasks": 30.0, "local_service_rate_tasks": 1.0,
            "imputation_method": "last"
        },
        "channel": {
            "bandwidth_mhz": 40.0, "snr_min_db": 0.0, "snr_max_db": 30.0, "path_loss_exponent": 3.0,
            "reference_distance_m": 1.0, "tx_power_dbm": 23.0, "noise_floor_dbm": -94.0,
            "packet_size_bits": 12000, "base_delay_ms": 0.2
        },
        "traffic": {
            "poisson_lambda": 1.0, "burst_probability": 0.0, "burst_multiplier": 1.0, "task_size_mbits": 0.1
        },
        "failure": {
            "failure_rate": 0.0, "min_duration_steps": 1, "max_duration_steps": 2,
            "max_delay_steps": 0, "stale_threshold_steps": 10, "imputation_decay": 0.5, "gradient_noise_std": 0.0
        },
        "reward": {
            "alpha": 1.0, "beta": 0.5, "gamma": 0.3, "congestion_threshold": 0.8
        }
    }
    env = FiWiEnv(config)
    obs, info = env.reset()
    assert "onu" in obs
    assert "router" in obs
    assert "mec" in obs
    assert "device" in obs
    
    action = env.action_space.sample()
    next_obs, reward, terminated, truncated, info = env.step(action)
    assert isinstance(reward, float)
    assert isinstance(terminated, bool)
    assert isinstance(truncated, bool)
