"""Shortest-path (Dijkstra) routing baseline."""

from __future__ import annotations

import heapq
from typing import Any

import numpy as np

from fiwi_graph_rl.agent.action_space import MultiTimescaleActionSpec, default_action


def dijkstra(adjacency: dict[int, list[tuple[int, float]]], source: int) -> dict[int, float]:
    """Classic Dijkstra shortest path on a weighted adjacency list.

    Args:
        adjacency: {node_id: [(neighbor_id, weight), ...]}.
        source: Start node.

    Returns:
        {node_id: shortest_distance_from_source}.
    """
    dist: dict[int, float] = {source: 0.0}
    visited: set[int] = set()
    heap: list[tuple[float, int]] = [(0.0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        for v, w in adjacency.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist


class ShortestPathPolicy:
    """Baseline: Dijkstra routing + default power/offloading.

    Builds an adjacency graph from ONU/router positions, runs Dijkstra
    from each ONU to find the nearest router.
    """

    def __init__(self, action_spec: MultiTimescaleActionSpec):
        self.action_spec = action_spec

    def select_action(
        self,
        observation: dict[str, np.ndarray],
        onu_positions: np.ndarray | None = None,
        router_positions: np.ndarray | None = None,
    ) -> dict[str, np.ndarray]:
        action = default_action(self.action_spec)
        num_onus = self.action_spec.num_onus
        num_routers = self.action_spec.num_routers

        if onu_positions is not None and router_positions is not None:
            # Build adjacency: ONU nodes [0, num_onus), router nodes [num_onus, num_onus+num_routers)
            adjacency: dict[int, list[tuple[int, float]]] = {}
            for i in range(num_onus):
                adjacency[i] = []
                for j in range(num_routers):
                    dist = float(np.linalg.norm(onu_positions[i] - router_positions[j]))
                    adjacency[i].append((num_onus + j, dist))
                    adjacency.setdefault(num_onus + j, []).append((i, dist))

            routing = np.zeros(num_onus, dtype=np.int64)
            for onu_id in range(num_onus):
                dists = dijkstra(adjacency, onu_id)
                best_router = 0
                best_dist = float("inf")
                for r in range(num_routers):
                    d = dists.get(num_onus + r, float("inf"))
                    if d < best_dist:
                        best_dist = d
                        best_router = r
                routing[onu_id] = best_router
            action["routing"] = routing
        else:
            # Fallback: round-robin
            action["routing"] = np.arange(num_onus, dtype=np.int64) % num_routers

        return action
