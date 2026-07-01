from __future__ import annotations

import numpy as np
import torch


def remove_failed_wireless_edges(edge_index: torch.Tensor, failed_device_mask: np.ndarray) -> torch.Tensor:
    if edge_index.numel() == 0:
        return edge_index
    failed = torch.as_tensor(failed_device_mask, dtype=torch.bool, device=edge_index.device)
    keep = ~failed[edge_index[1]]
    return edge_index[:, keep]


def nearest_indices(source_positions: np.ndarray, target_positions: np.ndarray) -> np.ndarray:
    distances = np.linalg.norm(source_positions[:, None, :] - target_positions[None, :, :], axis=-1)
    return np.argmin(distances, axis=1)


def build_complete_bipartite(num_src: int, num_dst: int) -> torch.Tensor:
    src, dst = np.meshgrid(np.arange(num_src), np.arange(num_dst), indexing="ij")
    return torch.as_tensor(np.stack([src.ravel(), dst.ravel()], axis=0), dtype=torch.long)
