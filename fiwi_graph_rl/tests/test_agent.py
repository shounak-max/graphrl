"""Unit tests for agent modules."""

import numpy as np
import pytest
import torch

from fiwi_graph_rl.agent.action_space import MultiTimescaleActionSpec, build_action_space, sanitize_action
from fiwi_graph_rl.agent.ppo_agent import PPOAgent, PPOConfig, RolloutBuffer
from fiwi_graph_rl.agent.reward import RewardWeights, compute_reward
from fiwi_graph_rl.graph.gnn_encoder import HeteroGraphEncoder


def test_action_space():
    spec = MultiTimescaleActionSpec(
        num_devices=4, num_onus=2, num_routers=1, num_mecs=1, num_spectrum_slices=2, medium_interval=5, slow_interval=20
    )
    space = build_action_space(spec)
    assert "power" in space.spaces
    assert "spectrum" in space.spaces
    assert "offload" in space.spaces
    assert "routing" in space.spaces
    assert "traffic_shift" in space.spaces


def test_sanitize_action():
    spec = MultiTimescaleActionSpec(
        num_devices=2, num_onus=1, num_routers=2, num_mecs=2, num_spectrum_slices=4, medium_interval=5, slow_interval=20
    )
    action = {
        "power": [0.5, 1.5],  # Should clip
        "spectrum": [5, 2],  # modulo 4
        "offload": [3, -1],  # clip 0 to 2
        "routing": [5],  # clip 0 to 1
        "traffic_shift": [2.0],  # clip -1 to 1
    }
    clean = sanitize_action(action, spec)
    np.testing.assert_allclose(clean["power"], [0.5, 1.0])
    np.testing.assert_array_equal(clean["spectrum"], [1, 2])
    np.testing.assert_array_equal(clean["offload"], [2, 0])
    np.testing.assert_array_equal(clean["routing"], [1])
    np.testing.assert_allclose(clean["traffic_shift"], [1.0])


def test_reward():
    weights = RewardWeights(alpha=1.0, beta=0.5, gamma=0.3, congestion_threshold=0.8)
    latencies = np.array([10.0, 20.0])
    queues = [np.array([0.5, 0.9]), np.array([0.2])]
    energy = 5.0
    
    br = compute_reward(latencies, queues, energy, weights)
    assert br.mean_latency_ms == 15.0
    assert br.congestion_penalty > 0.09 and br.congestion_penalty < 0.11
    assert br.congestion_rate == 1.0
    assert br.total_energy == 5.0


def test_ppo_agent_forward():
    spec = MultiTimescaleActionSpec(
        num_devices=2, num_onus=1, num_routers=1, num_mecs=1, num_spectrum_slices=2, medium_interval=5, slow_interval=20
    )
    ppo_cfg = PPOConfig(
        hidden_dim=32, learning_rate=1e-3, gamma=0.99, gae_lambda=0.95,
        clip_epsilon=0.2, value_coef=0.5, entropy_coef=0.01,
        max_grad_norm=0.5, update_epochs=1, minibatch_size=32
    )
    encoder = HeteroGraphEncoder(
        {"onu": 3, "router": 3, "mec": 3, "device": 3}, hidden_dim=16, num_layers=1, use_pyg=False
    )
    agent = PPOAgent(encoder, spec, ppo_cfg)
    
    obs = {
        "onu": np.zeros((1, 3)),
        "router": np.zeros((1, 3)),
        "mec": np.zeros((1, 3)),
        "device": np.zeros((2, 3)),
        "wireless_link": np.zeros((2, 4)),
        "failure_mask": np.zeros(2),
        "step": np.zeros(1),
    }
    
    action, info = agent.act(obs)
    assert "power" in action
    assert "log_prob" in info
    assert "value" in info
