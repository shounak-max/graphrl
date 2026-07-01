"""Unit tests for curriculum and baselines."""

import numpy as np
import pytest

from fiwi_graph_rl.curriculum.curriculum import CurriculumScheduler, CurriculumStage
from fiwi_graph_rl.env.failure_model import FailureConfig
from fiwi_graph_rl.baselines.shortest_path import dijkstra, ShortestPathPolicy
from fiwi_graph_rl.baselines.greedy_offload import GreedyOffloadPolicy
from fiwi_graph_rl.agent.action_space import MultiTimescaleActionSpec


def test_curriculum():
    s1 = CurriculumStage("s1", 0, 100, 0.0, 0, 0.0)
    s2 = CurriculumStage("s2", 100, 200, 0.1, 5, 0.01)
    base = FailureConfig(0.0, 1, 2, 0, 10, 0.5, 0.0)
    sched = CurriculumScheduler([s1, s2], base)
    
    c1 = sched.get_failure_config(50)
    assert c1.failure_rate == 0.0
    
    c2 = sched.get_failure_config(150)
    assert c2.failure_rate == 0.1
    assert c2.max_delay_steps == 5
    assert c2.gradient_noise_std == 0.01


def test_dijkstra():
    adj = {
        0: [(1, 1.0), (2, 4.0)],
        1: [(2, 2.0), (3, 5.0)],
        2: [(3, 1.0)],
        3: []
    }
    dists = dijkstra(adj, 0)
    assert dists[0] == 0.0
    assert dists[1] == 1.0
    assert dists[2] == 3.0
    assert dists[3] == 4.0


def test_shortest_path():
    spec = MultiTimescaleActionSpec(1, 1, 2, 1, 1, 1, 1)
    p = ShortestPathPolicy(spec)
    obs = {}
    onu_pos = np.array([[0.0, 0.0]])
    router_pos = np.array([[10.0, 0.0], [5.0, 0.0]])
    action = p.select_action(obs, onu_pos, router_pos)
    assert action["routing"][0] == 1


def test_greedy_offload():
    spec = MultiTimescaleActionSpec(2, 1, 1, 2, 1, 1, 1)
    p = GreedyOffloadPolicy(spec)
    obs = {"mec": np.array([[0,0,0.8], [0,0,0.2]])} # queues are 0.8 and 0.2
    action = p.select_action(obs)
    # Target MEC 2 (index 1 + 1 = 2)
    assert action["offload"][0] == 2
    assert action["offload"][1] == 2
