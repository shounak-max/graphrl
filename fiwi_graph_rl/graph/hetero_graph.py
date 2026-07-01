from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import torch

NODE_TYPES = ["onu", "router", "mec", "device"]
EDGE_TYPES = [
    ("onu", "fiber", "router"),
    ("onu", "wireless", "device"),
    ("router", "backhaul", "mec"),
    ("onu", "offload", "mec"),
]

try:  # pragma: no cover - exercised when torch_geometric is installed.
    from torch_geometric.data import HeteroData as PyGHeteroData

    HAS_PYG = True
except ImportError:  # pragma: no cover - fallback is tested in this environment.
    PyGHeteroData = None
    HAS_PYG = False


@dataclass
class _Store:
    x: torch.Tensor | None = None
    edge_index: torch.Tensor | None = None
    edge_attr: torch.Tensor | None = None


class SimpleHeteroData:
    """Small subset of PyG HeteroData used by tests and non-PyG environments."""

    def __init__(self):
        self._stores: dict[Any, _Store] = {}

    def __getitem__(self, key: Any) -> _Store:
        if key not in self._stores:
            self._stores[key] = _Store()
        return self._stores[key]

    @property
    def node_types(self) -> list[str]:
        return [key for key in self._stores if isinstance(key, str)]

    @property
    def edge_types(self) -> list[tuple[str, str, str]]:
        return [key for key in self._stores if isinstance(key, tuple)]

    def metadata(self):
        return self.node_types, self.edge_types


def _new_data():
    return PyGHeteroData() if HAS_PYG else SimpleHeteroData()


def build_hetero_data(
    observation: dict[str, np.ndarray],
    route_map: np.ndarray | None = None,
    offload_map: np.ndarray | None = None,
    include_failed_wireless: bool = False,
) -> Any:
    data = _new_data()
    for node_type in NODE_TYPES:
        data[node_type].x = torch.as_tensor(observation[node_type], dtype=torch.float32)

    num_onus = observation["onu"].shape[0]
    num_routers = observation["router"].shape[0]
    num_mecs = observation["mec"].shape[0]
    num_devices = observation["device"].shape[0]
    device_to_onu = np.floor(observation["device"][:, 1] * max(num_onus - 1, 1) + 1e-6).astype(np.int64)
    device_to_onu = np.clip(device_to_onu, 0, num_onus - 1)

    if route_map is None:
        route_map = np.arange(num_onus, dtype=np.int64) % max(num_routers, 1)
    if offload_map is None:
        offload_map = np.arange(num_onus, dtype=np.int64) % max(num_mecs, 1)

    onu_router_edges = np.stack([np.arange(num_onus), np.asarray(route_map, dtype=np.int64)], axis=0)
    data[("onu", "fiber", "router")].edge_index = torch.as_tensor(onu_router_edges, dtype=torch.long)

    wireless_src = device_to_onu
    wireless_dst = np.arange(num_devices, dtype=np.int64)
    if not include_failed_wireless and "failure_mask" in observation:
        delivered = np.asarray(observation["failure_mask"]) < 0.5
        wireless_src = wireless_src[delivered]
        wireless_dst = wireless_dst[delivered]
        wireless_attr = observation["wireless_link"][delivered]
    else:
        wireless_attr = observation["wireless_link"]
    data[("onu", "wireless", "device")].edge_index = torch.as_tensor(
        np.stack([wireless_src, wireless_dst], axis=0), dtype=torch.long
    )
    data[("onu", "wireless", "device")].edge_attr = torch.as_tensor(wireless_attr, dtype=torch.float32)

    router_ids, mec_ids = np.meshgrid(np.arange(num_routers), np.arange(num_mecs), indexing="ij")
    data[("router", "backhaul", "mec")].edge_index = torch.as_tensor(
        np.stack([router_ids.ravel(), mec_ids.ravel()], axis=0), dtype=torch.long
    )

    onu_ids = np.arange(num_onus, dtype=np.int64)
    data[("onu", "offload", "mec")].edge_index = torch.as_tensor(
        np.stack([onu_ids, np.asarray(offload_map, dtype=np.int64) % max(num_mecs, 1)], axis=0),
        dtype=torch.long,
    )
    return data
