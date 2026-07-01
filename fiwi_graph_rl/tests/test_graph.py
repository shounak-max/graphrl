"""Unit tests for graph modules."""

import numpy as np
import pytest
import torch

from fiwi_graph_rl.graph.gnn_encoder import HeteroGraphEncoder
from fiwi_graph_rl.graph.hetero_graph import build_hetero_data, NODE_TYPES, EDGE_TYPES


def test_hetero_data():
    obs = {
        "onu": np.zeros((2, 3)),
        "router": np.zeros((1, 3)),
        "mec": np.zeros((1, 3)),
        "device": np.array([[0, 0, 0], [0, 1, 0], [0, 0.1, 0]]),
        "wireless_link": np.zeros((3, 4)),
        "failure_mask": np.zeros(3),
    }
    data = build_hetero_data(obs)
    assert getattr(data["onu"], "x") is not None
    assert getattr(data[("onu", "wireless", "device")], "edge_index") is not None
    assert getattr(data[("onu", "wireless", "device")], "edge_index").shape[1] == 3


def test_gnn_encoder():
    encoder = HeteroGraphEncoder(
        {"onu": 3, "router": 3, "mec": 3, "device": 3}, hidden_dim=16, num_layers=2, use_pyg=False
    )
    obs = {
        "onu": np.zeros((2, 3)),
        "router": np.zeros((1, 3)),
        "mec": np.zeros((1, 3)),
        "device": np.array([[0, 0, 0], [0, 1, 0]]),
        "wireless_link": np.zeros((2, 4)),
        "failure_mask": np.zeros(2),
    }
    data = build_hetero_data(obs)
    x_dict, global_emb = encoder(data)
    
    assert "onu" in x_dict
    assert x_dict["onu"].shape == (2, 16)
    assert global_emb.shape == (64,)
