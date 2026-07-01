"""Cross-topology generalization evaluation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import torch

from fiwi_graph_rl.agent.ppo_agent import PPOAgent, PPOConfig
from fiwi_graph_rl.baselines.greedy_offload import GreedyOffloadPolicy
from fiwi_graph_rl.baselines.shortest_path import ShortestPathPolicy
from fiwi_graph_rl.config.loader import load_config
from fiwi_graph_rl.env.fiwi_env import FiWiEnv
from fiwi_graph_rl.experiments.train import _build_agent


def evaluate_policy(
    env: FiWiEnv,
    agent: PPOAgent | None,
    baseline_policy: Any | None,
    num_episodes: int,
    seed: int,
) -> dict[str, float]:
    """Run evaluation episodes and collect metrics."""
    latencies = []
    p95_latencies = []
    congestion_rates = []
    energies = []
    rewards = []

    for ep in range(num_episodes):
        obs, _ = env.reset(seed=seed + ep)
        ep_reward = 0.0
        ep_latencies = []
        ep_p95 = []
        ep_congestion = []
        ep_energy = []
        done = False

        while not done:
            if agent is not None:
                action, _ = agent.act(obs)
            elif baseline_policy is not None:
                action = baseline_policy.select_action(obs)
            else:
                action = env.action_space.sample()

            obs, reward, terminated, truncated, info = env.step(action)
            done = terminated or truncated
            ep_reward += float(reward)
            ep_latencies.append(info["mean_latency_ms"])
            ep_p95.append(info["p95_latency_ms"])
            ep_congestion.append(info["congestion_rate"])
            ep_energy.append(info["total_energy"])

        rewards.append(ep_reward)
        latencies.append(float(np.mean(ep_latencies)))
        p95_latencies.append(float(np.mean(ep_p95)))
        congestion_rates.append(float(np.mean(ep_congestion)))
        energies.append(float(np.mean(ep_energy)))

    return {
        "mean_reward": float(np.mean(rewards)),
        "std_reward": float(np.std(rewards)),
        "mean_latency_ms": float(np.mean(latencies)),
        "std_latency_ms": float(np.std(latencies)),
        "mean_p95_latency_ms": float(np.mean(p95_latencies)),
        "mean_congestion_rate": float(np.mean(congestion_rates)),
        "mean_energy": float(np.mean(energies)),
    }


def eval_generalization(
    config_path: str | None = None,
    overrides: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Evaluate trained agent across different topology sizes."""
    config = load_config(config_path, overrides)
    seed = int(config.get("random_seed", 7))
    torch.manual_seed(seed)
    np.random.seed(seed)

    exp_cfg = config.get("experiments", {})
    eval_episodes = int(exp_cfg.get("eval_episodes", 3))
    topology_sizes = exp_cfg.get("generalization_onus", [12, 16])
    train_onus = int(exp_cfg.get("train_topology_onus", 8))

    results: dict[str, Any] = {}

    # Evaluate on training topology first
    for num_onus in [train_onus] + topology_sizes:
        topo_overrides = dict(overrides or {})
        topo_overrides.setdefault("env", {})["num_onus"] = num_onus
        # Adjust MECs proportionally
        num_mecs = max(num_onus // 2, 2)
        topo_overrides["env"]["num_mecs"] = num_mecs
        topo_config = load_config(config_path, topo_overrides)

        env = FiWiEnv(topo_config)

        # Graph RL agent
        agent = _build_agent(topo_config, env)
        agent_results = evaluate_policy(env, agent, None, eval_episodes, seed)

        # Shortest-path baseline
        sp_policy = ShortestPathPolicy(env.action_spec)
        sp_results = evaluate_policy(env, None, sp_policy, eval_episodes, seed)

        # Greedy offload baseline
        greedy_policy = GreedyOffloadPolicy(env.action_spec)
        greedy_results = evaluate_policy(env, None, greedy_policy, eval_episodes, seed)

        results[f"{num_onus}_onus"] = {
            "graph_rl": agent_results,
            "shortest_path": sp_results,
            "greedy_offload": greedy_results,
        }

        print(f"\n--- {num_onus} ONUs ---")
        for name, res in results[f"{num_onus}_onus"].items():
            print(f"  {name:20s}: reward={res['mean_reward']:.2f}  "
                  f"latency={res['mean_latency_ms']:.2f}ms  "
                  f"energy={res['mean_energy']:.3f}")

    return results


def eval_robustness(
    config_path: str | None = None,
    overrides: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Evaluate performance degradation at different failure rates."""
    config = load_config(config_path, overrides)
    seed = int(config.get("random_seed", 7))
    torch.manual_seed(seed)
    np.random.seed(seed)

    exp_cfg = config.get("experiments", {})
    eval_episodes = int(exp_cfg.get("eval_episodes", 3))
    failure_rates = [0.0, 0.1, 0.3]

    results: dict[str, Any] = {}

    for fr in failure_rates:
        fr_overrides = dict(overrides or {})
        fr_overrides.setdefault("failure", {})["failure_rate"] = fr
        if fr > 0:
            fr_overrides["failure"]["max_delay_steps"] = int(fr * 30)
        fr_config = load_config(config_path, fr_overrides)

        env = FiWiEnv(fr_config)
        agent = _build_agent(fr_config, env)
        agent_results = evaluate_policy(env, agent, None, eval_episodes, seed)

        results[f"failure_{fr:.0%}"] = agent_results
        print(f"\nFailure rate {fr:.0%}: reward={agent_results['mean_reward']:.2f}  "
              f"latency={agent_results['mean_latency_ms']:.2f}ms")

    # Compute degradation ratios
    if "failure_0%" in results:
        baseline_reward = results["failure_0%"]["mean_reward"]
        for key in results:
            if baseline_reward != 0:
                results[key]["degradation_ratio"] = (
                    results[key]["mean_reward"] / baseline_reward
                )
            else:
                results[key]["degradation_ratio"] = 1.0

    return results


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="FiWi Graph RL Evaluation")
    parser.add_argument("--config", type=str, default=None)
    parser.add_argument("--mode", choices=["generalization", "robustness", "both"], default="both")
    parser.add_argument("--output", type=str, default="eval_results.json")
    args = parser.parse_args()

    results: dict[str, Any] = {}
    if args.mode in ("generalization", "both"):
        results["generalization"] = eval_generalization(config_path=args.config)
    if args.mode in ("robustness", "both"):
        results["robustness"] = eval_robustness(config_path=args.config)

    Path(args.output).write_text(json.dumps(results, indent=2, default=str))
    print(f"\nEval results saved to {args.output}")


if __name__ == "__main__":
    main()
