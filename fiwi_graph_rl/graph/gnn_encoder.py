from __future__ import annotations

from typing import Any

import torch
from torch import nn
from torch.nn import functional as F

from fiwi_graph_rl.graph.hetero_graph import EDGE_TYPES, HAS_PYG, NODE_TYPES

try:  # pragma: no cover - exercised when torch_geometric is installed.
    from torch_geometric.nn import HeteroConv, SAGEConv
except ImportError:  # pragma: no cover - fallback is tested in this environment.
    HeteroConv = None
    SAGEConv = None


class HeteroGraphEncoder(nn.Module):
    """Two-layer heterogeneous GraphSAGE encoder with a torch fallback."""

    def __init__(
        self,
        input_dims: dict[str, int],
        hidden_dim: int = 64,
        num_layers: int = 2,
        node_types: list[str] | None = None,
        edge_types: list[tuple[str, str, str]] | None = None,
        use_pyg: bool | None = None,
    ):
        super().__init__()
        self.node_types = node_types or NODE_TYPES
        self.edge_types = edge_types or EDGE_TYPES
        self.hidden_dim = int(hidden_dim)
        self.num_layers = int(num_layers)
        self.use_pyg = HAS_PYG if use_pyg is None else bool(use_pyg and HAS_PYG)
        self.projectors = nn.ModuleDict(
            {node_type: nn.Linear(int(input_dims[node_type]), self.hidden_dim) for node_type in self.node_types}
        )
        self.self_layers = nn.ModuleList(
            [
                nn.ModuleDict({node_type: nn.Linear(self.hidden_dim, self.hidden_dim) for node_type in self.node_types})
                for _ in range(num_layers)
            ]
        )
        if self.use_pyg:
            self.convs = nn.ModuleList(
                [
                    HeteroConv(
                        {
                            edge_type: SAGEConv((self.hidden_dim, self.hidden_dim), self.hidden_dim)
                            for edge_type in self.edge_types
                        },
                        aggr="sum",
                    )
                    for _ in range(num_layers)
                ]
            )
        else:
            self.relation_layers = nn.ModuleList(
                [
                    nn.ModuleDict(
                        {
                            self._edge_key(edge_type): nn.Linear(self.hidden_dim, self.hidden_dim, bias=False)
                            for edge_type in self.edge_types
                        }
                    )
                    for _ in range(num_layers)
                ]
            )

    @property
    def global_dim(self) -> int:
        return self.hidden_dim * len(self.node_types)

    def forward(self, data: Any) -> tuple[dict[str, torch.Tensor], torch.Tensor]:
        x_dict = {
            node_type: F.relu(self.projectors[node_type](data[node_type].x.float()))
            for node_type in self.node_types
        }
        edge_index_dict = {
            edge_type: data[edge_type].edge_index.long()
            for edge_type in self.edge_types
            if getattr(data[edge_type], "edge_index", None) is not None
        }
        if self.use_pyg:
            x_dict = self._forward_pyg(x_dict, edge_index_dict)
        else:
            x_dict = self._forward_torch(x_dict, edge_index_dict)
        global_embedding = torch.cat([x_dict[node_type].mean(dim=0) for node_type in self.node_types], dim=-1)
        return x_dict, global_embedding

    def _forward_pyg(self, x_dict: dict[str, torch.Tensor], edge_index_dict: dict) -> dict[str, torch.Tensor]:
        for layer_idx, conv in enumerate(self.convs):
            conv_out = conv(x_dict, edge_index_dict)
            next_x = {}
            for node_type in self.node_types:
                residual = self.self_layers[layer_idx][node_type](x_dict[node_type])
                message = conv_out.get(node_type, torch.zeros_like(residual))
                next_x[node_type] = F.relu(residual + message)
            x_dict = next_x
        return x_dict

    def _forward_torch(self, x_dict: dict[str, torch.Tensor], edge_index_dict: dict) -> dict[str, torch.Tensor]:
        for layer_idx, relation_layer in enumerate(self.relation_layers):
            aggregates = {node_type: torch.zeros_like(x_dict[node_type]) for node_type in self.node_types}
            degrees = {
                node_type: torch.ones((x_dict[node_type].shape[0], 1), device=x_dict[node_type].device)
                for node_type in self.node_types
            }
            for edge_type, edge_index in edge_index_dict.items():
                src_type, _, dst_type = edge_type
                if edge_index.numel() == 0:
                    continue
                src_index = edge_index[0]
                dst_index = edge_index[1]
                messages = relation_layer[self._edge_key(edge_type)](x_dict[src_type][src_index])
                aggregates[dst_type].index_add_(0, dst_index, messages)
                degrees[dst_type].index_add_(
                    0, dst_index, torch.ones((dst_index.numel(), 1), device=x_dict[dst_type].device)
                )
            next_x = {}
            for node_type in self.node_types:
                residual = self.self_layers[layer_idx][node_type](x_dict[node_type])
                next_x[node_type] = F.relu(residual + aggregates[node_type] / degrees[node_type].clamp_min(1.0))
            x_dict = next_x
        return x_dict

    def policy_input(
        self,
        node_embeddings: dict[str, torch.Tensor],
        global_embedding: torch.Tensor,
        node_type: str,
        node_index: int,
    ) -> torch.Tensor:
        local = node_embeddings[node_type][node_index]
        return torch.cat([local, global_embedding], dim=-1)

    @staticmethod
    def _edge_key(edge_type: tuple[str, str, str]) -> str:
        return "__".join(edge_type)
