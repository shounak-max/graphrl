"""Ablation studies: no GNN / no FL / no curriculum."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import torch

from fiwi_graph_rl.agent.action_space import MultiTimescaleActionSpec
from fiwi_graph_rl.agent.ppo_agent import PPOAgent, PPOConfig, RolloutBuffer, ppo_update
from fiwi_graph_rl.config.loader import load_config
from fiwi_graph_rl.env.fiwi_env import FiWiEnv
from fiwi_graph_rl.experiments.eval import evaluate_policy
from fiwi_graph_rl.experiments.train import _build_agent, train
from fiwi_graph_rl.graph.gnn_encoder import HeteroGraphEncoder


class _MLPEncoder(torch.nn.Module):
    """Flat MLP that mimics the GNN encoder interface but uses no graph structure."""

    def __init__(self, flat_obs_dim: int, hidden_dim: int = 64):
        super().__init__()
        self.hidden_dim = hidden_dim
        self.node_types = ["onu", "router", "mec", "device"]
        self.net = torch.nn.Sequential(
            torch.nn.Linear(flat_obs_dim, hidden_dim),
            torch.nn.ReLU(),
            torch.nn.Linear(hidden_dim, hidden_dim),
            torch.nn.ReLU(),
        )

    @property
    def global_dim(self) -> int:
        return self.hidden_dim * len(self.node_types)

    def forward(self, data):
        # Flatten all node features and concatenate
        features = []
        for nt in self.node_types:
            features.append(data[nt].x.float().reshape(-1))
        flat = torch.cat(features)
        h = self.net(flat)
        # Fake node embeddings and global
        node_embs = {nt: h.unsqueeze(0) for nt in self.node_types}
        global_emb = h.repeat(len(self.node_types))
        return node_embs, global_emb


def _build_mlp_agent(config: dict[str, Any], env: FiWiEnv) -> PPOAgent:
    """Build agent with MLP encoder instead of GNN."""
    ppo_cfg = PPOConfig.from_mapping(config["ppo"])
    hidden_dim = config["gnn"]["hidden_dim"]

    # Calculate flat obs dim from node types only
    node_types = ["onu", "router", "mec", "device"]
    flat_dim = sum(
        np.prod(env.observation_space.spaces[nt].shape) for nt in node_types
    )

    encoder = _MLPEncoder(int(flat_dim), hidden_dim)
    agent = PPOAgent(
        gnn_encoder=encoder,
        action_spec=env.action_spec,
        ppo_config=ppo_cfg,
    )
    return agent


def _run_single_agent_no_fl(
    config: dict[str, Any], num_episodes: int, seed: int
) -> list[dict[str, float]]:
    """Train a single global agent without federated learning."""
    torch.manual_seed(seed)
    np.random.seed(seed)
    env = FiWiEnv(config)
    agent = _build_agent(config, env)
    ppo_cfg = PPOConfig.from_mapping(config["ppo"])
    buffer = RolloutBuffer()
    metrics = []

    for ep in range(num_episodes):
        obs, _ = env.reset(seed=seed + ep)
        ep_reward = 0.0
        ep_latencies = []
        ep_energy = []
        done = False

        while not done:
            action, info = agent.act(obs)
            next_obs, reward, terminated, truncated, step_info = env.step(action)
            done = terminated or truncated
            buffer.add(obs, action, float(reward), info["value"], info["log_prob"], done)
            ep_reward += float(reward)
            ep_latencies.append(step_info["mean_latency_ms"])
            ep_energy.append(step_info["total_energy"])
            obs = next_obs

        ppo_update(agent, buffer, ppo_cfg)
        buffer.clear()
        metrics.append({
            "episode": ep,
            "reward": ep_reward,
            "mean_latency_ms": float(np.mean(ep_latencies)),
            "mean_energy": float(np.mean(ep_energy)),
        })

    return metrics


def _run_no_curriculum(
    config: dict[str, Any], num_episodes: int, seed: int
) -> list[dict[str, float]]:
    """Train with federated RL but no curriculum (fixed failure rate)."""
    # Override curriculum: use moderate failure from the start
    overrides = {
        "failure": {"failure_rate": 0.1, "max_delay_steps": 5},
        "experiments": {"episodes": num_episodes},
    }
    merged_config = load_config(overrides=overrides)
    merged_config.update({k: v for k, v in config.items() if k not in overrides})
    # Simplify: just run with fixed failure
    torch.manual_seed(seed)
    np.random.seed(seed)
    env = FiWiEnv(config)
    env.set_failure_config(env.failure_config.__class__(
        failure_rate=0.1,
        min_duration_steps=config["failure"]["min_duration_steps"],
        max_duration_steps=config["failure"]["max_duration_steps"],
        max_delay_steps=5,
        stale_threshold_steps=config["failure"]["stale_threshold_steps"],
        imputation_decay=config["failure"]["imputation_decay"],
        gradient_noise_std=0.0,
    ))
    agent = _build_agent(config, env)
    ppo_cfg = PPOConfig.from_mapping(config["ppo"])
    buffer = RolloutBuffer()
    metrics = []

    for ep in range(num_episodes):
        obs, _ = env.reset(seed=seed + ep)
        ep_reward = 0.0
        ep_latencies = []
        done = False

        while not done:
            action, info = agent.act(obs)
            next_obs, reward, terminated, truncated, step_info = env.step(action)
            done = terminated or truncated
            buffer.add(obs, action, float(reward), info["value"], info["log_prob"], done)
            ep_reward += float(reward)
            ep_latencies.append(step_info["mean_latency_ms"])
            obs = next_obs

        ppo_update(agent, buffer, ppo_cfg)
        buffer.clear()
        metrics.append({
            "episode": ep,
            "reward": ep_reward,
            "mean_latency_ms": float(np.mean(ep_latencies)),
        })

    return metrics


def _run_no_gnn(
    config: dict[str, Any], num_episodes: int, seed: int
) -> list[dict[str, float]]:
    """Train with MLP encoder instead of GNN."""
    torch.manual_seed(seed)
    np.random.seed(seed)
    env = FiWiEnv(config)
    agent = _build_mlp_agent(config, env)
    ppo_cfg = PPOConfig.from_mapping(config["ppo"])
    buffer = RolloutBuffer()
    metrics = []

    for ep in range(num_episodes):
        obs, _ = env.reset(seed=seed + ep)
        ep_reward = 0.0
        ep_latencies = []
        done = False

        while not done:
            action, info = agent.act(obs)
            next_obs, reward, terminated, truncated, step_info = env.step(action)
            done = terminated or truncated
            buffer.add(obs, action, float(reward), info["value"], info["log_prob"], done)
            ep_reward += float(reward)
            ep_latencies.append(step_info["mean_latency_ms"])
            obs = next_obs

        ppo_update(agent, buffer, ppo_cfg)
        buffer.clear()
        metrics.append({
            "episode": ep,
            "reward": ep_reward,
            "mean_latency_ms": float(np.mean(ep_latencies)),
        })

    return metrics


def run_ablation(
    config_path: str | None = None,
    overrides: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run all ablation variants and compare."""
    config = load_config(config_path, overrides)
    seed = int(config.get("random_seed", 7))
    num_episodes = int(config.get("experiments", {}).get("episodes", 10))

    results: dict[str, Any] = {}

    print("=" * 60)
    print("ABLATION: Full system (Graph RL + FL + Curriculum)")
    print("=" * 60)
    full_results = train(config_path, overrides)
    results["full_system"] = full_results["episodes"]

    print("\n" + "=" * 60)
    print("ABLATION: No Federation (single global agent)")
    print("=" * 60)
    results["no_federation"] = _run_single_agent_no_fl(config, num_episodes, seed)

    print("\n" + "=" * 60)
    print("ABLATION: No GNN (MLP encoder)")
    print("=" * 60)
    results["no_gnn"] = _run_no_gnn(config, num_episodes, seed)

    print("\n" + "=" * 60)
    print("ABLATION: No Curriculum (fixed failure)")
    print("=" * 60)
    results["no_curriculum"] = _run_no_curriculum(config, num_episodes, seed)

    # Summary comparison
    print("\n" + "=" * 60)
    print("ABLATION SUMMARY")
    print("=" * 60)
    for variant, eps in results.items():
        if eps:
            rewards = [e["reward"] for e in eps]
            latencies = [e.get("mean_latency_ms", 0) for e in eps]
            print(f"  {variant:25s}: mean_reward={np.mean(rewards):8.2f}  "
                  f"mean_latency={np.mean(latencies):.2f}ms")

    return results


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="FiWi Graph RL Ablation Studies")
    parser.add_argument("--config", type=str, default=None)
    parser.add_argument("--episodes", type=int, default=None)
    parser.add_argument("--output", type=str, default="ablation_results.json")
    args = parser.parse_args()

    overrides: dict[str, Any] = {}
    if args.episodes is not None:
        overrides.setdefault("experiments", {})["episodes"] = args.episodes

    results = run_ablation(config_path=args.config, overrides=overrides)

    # Serialize
    serializable = {}
    for key, val in results.items():
        if isinstance(val, list):
            serializable[key] = val
        else:
            serializable[key] = str(val)

    Path(args.output).write_text(json.dumps(serializable, indent=2, default=str))
    print(f"\nAblation results saved to {args.output}")


if __name__ == "__main__":
    main()
