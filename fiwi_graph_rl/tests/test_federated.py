"""Unit tests for federated modules."""

import torch
import pytest

from fiwi_graph_rl.federated.fl_coordinator import StalenessWeightedFedAvg, FederatedUpdate
from fiwi_graph_rl.federated.scheduler import WirelessAwareUpdateScheduler
import torch.nn as nn

class DummyModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.gnn_encoder_layer = nn.Linear(10, 10)
        self.policy_layer = nn.Linear(10, 10)


def test_fedavg():
    model = DummyModel()
    model.gnn_encoder_layer.weight.data.fill_(1.0)
    
    fed = StalenessWeightedFedAvg(staleness_lambda=0.1, share_encoder_only=True)
    fed.initialize_global(model)
    
    update_dict = {"gnn_encoder_layer.weight": torch.full((10, 10), 2.0)}
    u1 = FederatedUpdate(agent_id=0, state_dict=update_dict, staleness=0, step=10)
    u2 = FederatedUpdate(agent_id=1, state_dict=update_dict, staleness=10, step=10)
    
    avg = fed.aggregate([u1, u2])
    assert "gnn_encoder_layer.weight" in avg
    assert "policy_layer.weight" not in avg
    
    # Check weight > 1.0 but < 2.0
    val = avg["gnn_encoder_layer.weight"][0,0].item()
    assert val == 2.0 # Both updates have 2.0, so avg is 2.0


def test_scheduler():
    sched = WirelessAwareUpdateScheduler(sync_frequency_steps=10, stale_skip_threshold_steps=15)
    
    assert sched.should_sync_global(10) == True
    assert sched.should_sync_global(15) == False
    
    decisions = sched.decide([0, 1, 2], {1: True}, 10) # Agent 1 failed
    assert decisions[0].should_sync == True
    assert decisions[1].should_sync == False # link failed
    assert decisions[1].reason == "wireless_link_failed"
    
    # Advance time to make synced agents stale.
    decisions2 = sched.decide([0, 1, 2], {}, 30)
    assert decisions2[0].staleness == 20
    assert decisions2[0].should_sync == False
    assert decisions2[0].reason == "staleness_exceeded"
