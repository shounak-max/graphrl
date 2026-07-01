"""Generate paper-ready figures from FiWi Graph RL experiment JSON files.

The script intentionally plots only metrics emitted by the current experiment
code: reward, latency, p95 latency, congestion, energy, curriculum stage,
federated aggregation count, skipped updates, topology generalization,
failure-rate robustness, and ablation variants.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np


RESULTS_DIR = Path("results")
FIG_DPI = 300
FIG_EXT = "png"

COLORS = {
    "graph_rl": "#1f77b4",
    "shortest_path": "#ff7f0e",
    "greedy_offload": "#2ca02c",
    "full_system": "#1f77b4",
    "no_federation": "#9467bd",
    "no_gnn": "#d62728",
    "no_curriculum": "#8c564b",
    "reward": "#1f77b4",
    "latency": "#d62728",
    "p95": "#ff7f0e",
    "congestion": "#9467bd",
    "energy": "#2ca02c",
    "updates": "#17becf",
}

DISPLAY_NAMES = {
    "graph_rl": "Graph RL + FL",
    "shortest_path": "Shortest Path",
    "greedy_offload": "Greedy Offload",
    "full_system": "Full System",
    "no_federation": "No Federation",
    "no_gnn": "No GNN",
    "no_curriculum": "No Curriculum",
}


def load_json(name: str) -> dict[str, Any] | None:
    path = RESULTS_DIR / name
    if not path.exists():
        print(f"skip: {path} not found")
        return None
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def savefig(name: str) -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / f"{name}.{FIG_EXT}", dpi=FIG_DPI, bbox_inches="tight")
    plt.close()


def series(episodes: list[dict[str, Any]], key: str, default: float | None = None) -> np.ndarray:
    values = []
    for ep in episodes:
        if key in ep:
            values.append(float(ep[key]))
        elif default is not None:
            values.append(float(default))
        else:
            values.append(np.nan)
    return np.asarray(values, dtype=float)


def moving_average(values: np.ndarray, window: int | None = None) -> np.ndarray:
    finite = np.asarray(values, dtype=float)
    if finite.size == 0:
        return finite
    if window is None:
        window = max(1, min(25, finite.size // 10))
    if window <= 1 or finite.size < window:
        return finite
    kernel = np.ones(window, dtype=float) / window
    return np.convolve(finite, kernel, mode="same")


def sorted_failure_items(data: dict[str, Any]) -> list[tuple[float, str, dict[str, Any]]]:
    items = []
    for key, value in data.items():
        if not key.startswith("failure_"):
            continue
        rate = float(key.replace("failure_", "").replace("%", ""))
        items.append((rate, key, value))
    return sorted(items, key=lambda item: item[0])


def sorted_topology_items(data: dict[str, Any]) -> list[tuple[int, str, dict[str, Any]]]:
    items = []
    for key, value in data.items():
        if not key.endswith("_onus"):
            continue
        items.append((int(key.split("_")[0]), key, value))
    return sorted(items, key=lambda item: item[0])


def plot_training() -> list[str]:
    data = load_json("train_results.json")
    if not data or not data.get("episodes"):
        return []

    episodes = data["episodes"]
    x = series(episodes, "episode")
    reward = series(episodes, "reward")
    mean_latency = series(episodes, "mean_latency_ms")
    p95_latency = series(episodes, "p95_latency_ms")
    congestion_penalty = series(episodes, "congestion_penalty")
    congestion_rate = series(episodes, "congestion_rate") * 100.0
    energy = series(episodes, "energy")
    skipped_updates = series(episodes, "skipped_updates", default=0.0)
    fed_rounds = series(episodes, "fed_aggregations", default=0.0)
    failed_links = series(episodes, "mean_failed_wireless_links")
    delayed_links = series(episodes, "mean_delayed_wireless_links")

    outputs = []

    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax1.plot(x, reward, color=COLORS["reward"], linewidth=1.4, alpha=0.65, label="Reward")
    ax1.plot(x, moving_average(reward), color=COLORS["reward"], linewidth=2.4, label="Reward MA")
    ax1.set_xlabel("Episode")
    ax1.set_ylabel("Episode Reward")
    ax2 = ax1.twinx()
    ax2.plot(x, mean_latency, color=COLORS["latency"], linewidth=1.8, label="Mean Latency")
    ax2.set_ylabel("Mean Latency (ms)")
    ax1.set_title("Training Progression")
    lines, labels = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines + lines2, labels + labels2, loc="best")
    savefig("training_curve")
    outputs.append("training_curve.png")

    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.plot(x, reward, color=COLORS["reward"], alpha=0.45, linewidth=1.1, label="Raw")
    ax.plot(x, moving_average(reward), color=COLORS["reward"], linewidth=2.5, label="Moving average")
    ax.set_xlabel("Episode")
    ax.set_ylabel("Episode Reward")
    ax.set_title("PPO Learning Curve")
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend()
    savefig("training_reward_curve")
    outputs.append("training_reward_curve.png")

    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.plot(x, mean_latency, color=COLORS["latency"], linewidth=2.0, label="Mean latency")
    ax.plot(x, p95_latency, color=COLORS["p95"], linewidth=2.0, label="95th percentile latency")
    ax.set_xlabel("Episode")
    ax.set_ylabel("Latency (ms)")
    ax.set_title("End-to-End Task Latency During Training")
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend()
    savefig("training_latency_curve")
    outputs.append("training_latency_curve.png")

    fig, axes = plt.subplots(3, 1, figsize=(10, 9), sharex=True)
    axes[0].plot(x, congestion_rate, color=COLORS["congestion"], linewidth=2.0)
    axes[0].set_ylabel("Congested Steps (%)")
    axes[0].set_title("Congestion, Energy, and Federated Update Signals")
    axes[0].grid(True, linestyle="--", alpha=0.35)
    axes[1].plot(x, energy, color=COLORS["energy"], linewidth=2.0)
    axes[1].set_ylabel("Energy / Episode")
    axes[1].grid(True, linestyle="--", alpha=0.35)
    axes[2].plot(x, skipped_updates, color=COLORS["updates"], linewidth=2.0, label="Skipped updates")
    axes[2].plot(x, fed_rounds, color="#7f7f7f", linewidth=1.8, label="Fed aggregations")
    axes[2].set_xlabel("Episode")
    axes[2].set_ylabel("Count")
    axes[2].grid(True, linestyle="--", alpha=0.35)
    axes[2].legend()
    savefig("training_resource_federated_curves")
    outputs.append("training_resource_federated_curves.png")

    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.plot(x, congestion_penalty, color=COLORS["congestion"], linewidth=2.0, label="Congestion penalty")
    ax.set_xlabel("Episode")
    ax.set_ylabel("Queue Overflow Penalty")
    ax.set_title("Congestion Penalty During Training")
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend()
    savefig("training_congestion_penalty")
    outputs.append("training_congestion_penalty.png")

    stages = [ep.get("curriculum_stage", "unknown") for ep in episodes]
    stage_names = list(dict.fromkeys(stages))
    stage_to_id = {name: idx for idx, name in enumerate(stage_names)}
    stage_y = np.asarray([stage_to_id[name] for name in stages], dtype=float)
    fig, ax = plt.subplots(figsize=(10, 2.8))
    ax.step(x, stage_y, where="post", color="#4c78a8", linewidth=2.0)
    ax.set_yticks(list(stage_to_id.values()))
    ax.set_yticklabels(stage_names)
    ax.set_xlabel("Episode")
    ax.set_title("Robustness Curriculum Stage Schedule")
    ax.grid(True, axis="x", linestyle="--", alpha=0.35)
    savefig("curriculum_stage_schedule")
    outputs.append("curriculum_stage_schedule.png")

    if np.isfinite(failed_links).any() or np.isfinite(delayed_links).any():
        fig, ax = plt.subplots(figsize=(10, 4.8))
        if np.isfinite(failed_links).any():
            ax.plot(x, failed_links, color="#d62728", linewidth=2.0, label="Failed wireless links")
        if np.isfinite(delayed_links).any():
            ax.plot(x, delayed_links, color="#ff7f0e", linewidth=2.0, label="Delayed wireless links")
        ax.set_xlabel("Episode")
        ax.set_ylabel("Mean Links / Step")
        ax.set_title("Missing and Delayed Neighbor Messages")
        ax.grid(True, linestyle="--", alpha=0.35)
        ax.legend()
        savefig("training_failure_message_stats")
        outputs.append("training_failure_message_stats.png")

    fed_skip_counts = data.get("fed_skip_counts", {})
    if fed_skip_counts:
        agent_ids = sorted(fed_skip_counts, key=lambda value: int(value))
        counts = [float(fed_skip_counts[agent_id]) for agent_id in agent_ids]
        fig, ax = plt.subplots(figsize=(9, 4.8))
        ax.bar([f"ONU {agent_id}" for agent_id in agent_ids], counts, color=COLORS["updates"])
        ax.set_xlabel("Local Federated Agent")
        ax.set_ylabel("Skipped Sync Decisions")
        ax.set_title("Wireless-Aware Federated Update Skips")
        ax.grid(True, axis="y", linestyle="--", alpha=0.3)
        savefig("federated_skip_counts")
        outputs.append("federated_skip_counts.png")

    return outputs


def plot_generalization() -> list[str]:
    data = load_json("generalization_results.json")
    if not data:
        return []

    items = sorted_topology_items(data)
    if not items:
        return []

    methods = ["graph_rl", "shortest_path", "greedy_offload"]
    methods = [method for method in methods if method in items[0][2]]
    sizes = [item[0] for item in items]
    labels = [f"{size} ONUs" for size in sizes]
    x = np.arange(len(labels))
    width = 0.8 / max(len(methods), 1)
    offsets = (np.arange(len(methods)) - (len(methods) - 1) / 2.0) * width
    outputs = []

    metric_specs = [
        ("mean_latency_ms", "Mean Latency (ms)", "generalization_bar", "Cross-Topology Mean Latency"),
        ("mean_p95_latency_ms", "95th Percentile Latency (ms)", "generalization_p95_latency", "Cross-Topology Tail Latency"),
        ("mean_congestion_rate", "Congested Steps (%)", "generalization_congestion", "Cross-Topology Congestion"),
        ("mean_energy", "Energy / Episode", "generalization_energy", "Cross-Topology Energy"),
    ]
    for metric, ylabel, filename, title in metric_specs:
        fig, ax = plt.subplots(figsize=(9, 5.5))
        for idx, method in enumerate(methods):
            values = [float(item[2][method][metric]) for item in items]
            if metric == "mean_congestion_rate":
                values = [value * 100.0 for value in values]
            ax.bar(x + offsets[idx], values, width, label=DISPLAY_NAMES.get(method, method), color=COLORS.get(method))
        ax.set_xticks(x)
        ax.set_xticklabels(labels)
        ax.set_ylabel(ylabel)
        ax.set_title(title)
        ax.grid(True, axis="y", linestyle="--", alpha=0.3)
        ax.legend()
        savefig(filename)
        outputs.append(f"{filename}.png")

    return outputs


def plot_robustness() -> list[str]:
    data = load_json("robustness_results.json")
    if not data:
        return []

    items = sorted_failure_items(data)
    if not items:
        return []

    rates = np.asarray([item[0] for item in items], dtype=float)
    rewards = np.asarray([float(item[2]["mean_reward"]) for item in items], dtype=float)
    latencies = np.asarray([float(item[2]["mean_latency_ms"]) for item in items], dtype=float)
    p95_latencies = np.asarray([float(item[2]["mean_p95_latency_ms"]) for item in items], dtype=float)
    congestion = np.asarray([float(item[2]["mean_congestion_rate"]) * 100.0 for item in items], dtype=float)
    energy = np.asarray([float(item[2]["mean_energy"]) for item in items], dtype=float)
    degradation = np.asarray([float(item[2].get("degradation_ratio", 1.0)) * 100.0 for item in items], dtype=float)
    latency_degradation = latencies / max(latencies[0], 1e-9)
    outputs = []

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(rates, degradation, marker="o", linewidth=2.2, color=COLORS["p95"], label="Reward degradation ratio")
    ax.set_xlabel("Wireless Link Failure Rate (%)")
    ax.set_ylabel("Reward Ratio: Failure / No Failure (%)")
    ax.set_title("Robustness to Coordination Link Failures")
    ax.set_ylim(bottom=min(0, degradation.min() - 5), top=max(105, degradation.max() + 5))
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend()
    savefig("robustness_curve")
    outputs.append("robustness_curve.png")

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(rates, latencies, marker="o", linewidth=2.2, color=COLORS["latency"], label="Mean latency")
    ax.plot(rates, p95_latencies, marker="s", linewidth=2.2, color=COLORS["p95"], label="95th percentile latency")
    ax.set_xlabel("Wireless Link Failure Rate (%)")
    ax.set_ylabel("Latency (ms)")
    ax.set_title("Latency Under Wireless Coordination Failures")
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend()
    savefig("robustness_latency")
    outputs.append("robustness_latency.png")

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(rates, latency_degradation, marker="o", linewidth=2.2, color=COLORS["latency"])
    ax.axhline(1.0, color="#7f7f7f", linestyle="--", linewidth=1.5)
    ax.set_xlabel("Wireless Link Failure Rate (%)")
    ax.set_ylabel("Latency Degradation Ratio")
    ax.set_title("Relative Latency Degradation")
    ax.grid(True, linestyle="--", alpha=0.35)
    savefig("robustness_latency_degradation")
    outputs.append("robustness_latency_degradation.png")

    fig, ax1 = plt.subplots(figsize=(8, 5))
    ax1.plot(rates, congestion, marker="o", linewidth=2.2, color=COLORS["congestion"], label="Congestion")
    ax1.set_xlabel("Wireless Link Failure Rate (%)")
    ax1.set_ylabel("Congested Steps (%)")
    ax2 = ax1.twinx()
    ax2.plot(rates, energy, marker="s", linewidth=2.2, color=COLORS["energy"], label="Energy")
    ax2.set_ylabel("Energy / Episode")
    ax1.set_title("Congestion and Energy Under Failures")
    lines, labels = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines + lines2, labels + labels2, loc="best")
    ax1.grid(True, linestyle="--", alpha=0.35)
    savefig("robustness_congestion_energy")
    outputs.append("robustness_congestion_energy.png")

    return outputs


def aggregate_variant_metrics(episodes: list[dict[str, Any]]) -> dict[str, float]:
    metrics = {"reward": np.nan, "mean_latency_ms": np.nan, "energy": np.nan, "congestion_rate": np.nan}
    if not episodes:
        return metrics
    aliases = {
        "energy": ("energy", "mean_energy"),
        "congestion_rate": ("congestion_rate", "mean_congestion_rate"),
    }
    for key in list(metrics):
        candidate_keys = aliases.get(key, (key,))
        values = [
            float(ep[candidate])
            for ep in episodes
            for candidate in candidate_keys
            if candidate in ep
        ]
        if values:
            metrics[key] = float(np.mean(values))
    return metrics


def plot_ablation() -> list[str]:
    data = load_json("ablation_results.json")
    if not data:
        return []

    variants = [key for key, value in data.items() if isinstance(value, list) and value]
    if not variants:
        return []

    variant_metrics = {variant: aggregate_variant_metrics(data[variant]) for variant in variants}
    outputs = []

    fig, ax = plt.subplots(figsize=(10, 5.5))
    y_pos = np.arange(len(variants))
    rewards = [variant_metrics[variant]["reward"] for variant in variants]
    colors = [COLORS.get(variant, "#7f7f7f") for variant in variants]
    ax.barh(y_pos, rewards, color=colors)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([DISPLAY_NAMES.get(variant, variant) for variant in variants])
    ax.set_xlabel("Mean Episode Reward (Higher is Better)")
    ax.set_title("Ablation Study: Objective Value")
    ax.grid(True, axis="x", linestyle="--", alpha=0.3)
    savefig("ablation_bar")
    outputs.append("ablation_bar.png")

    metric_specs = [
        ("mean_latency_ms", "Mean Latency (ms)", "ablation_latency", "Ablation Study: Latency"),
        ("energy", "Energy / Episode", "ablation_energy", "Ablation Study: Energy"),
        ("congestion_rate", "Congested Steps (%)", "ablation_congestion", "Ablation Study: Congestion"),
    ]
    for metric, ylabel, filename, title in metric_specs:
        values = [variant_metrics[variant][metric] for variant in variants]
        if np.all(np.isnan(values)):
            continue
        if metric == "congestion_rate":
            values = [value * 100.0 if np.isfinite(value) else value for value in values]
        fig, ax = plt.subplots(figsize=(9, 5.2))
        ax.bar([DISPLAY_NAMES.get(variant, variant) for variant in variants], values, color=colors)
        ax.set_ylabel(ylabel)
        ax.set_title(title)
        ax.tick_params(axis="x", labelrotation=20)
        ax.grid(True, axis="y", linestyle="--", alpha=0.3)
        savefig(filename)
        outputs.append(f"{filename}.png")

    return outputs


def write_metrics_summary() -> str | None:
    rows: list[dict[str, Any]] = []

    generalization = load_json("generalization_results.json")
    if generalization:
        for size, _, methods in sorted_topology_items(generalization):
            for method, metrics in methods.items():
                rows.append(
                    {
                        "source": "generalization",
                        "scenario": f"{size}_onus",
                        "method": method,
                        "mean_reward": metrics.get("mean_reward", ""),
                        "mean_latency_ms": metrics.get("mean_latency_ms", ""),
                        "mean_p95_latency_ms": metrics.get("mean_p95_latency_ms", ""),
                        "mean_congestion_rate": metrics.get("mean_congestion_rate", ""),
                        "mean_energy": metrics.get("mean_energy", ""),
                    }
                )

    robustness = load_json("robustness_results.json")
    if robustness:
        for rate, _, metrics in sorted_failure_items(robustness):
            rows.append(
                {
                    "source": "robustness",
                    "scenario": f"{rate:g}%_failure",
                    "method": "graph_rl",
                    "mean_reward": metrics.get("mean_reward", ""),
                    "mean_latency_ms": metrics.get("mean_latency_ms", ""),
                    "mean_p95_latency_ms": metrics.get("mean_p95_latency_ms", ""),
                    "mean_congestion_rate": metrics.get("mean_congestion_rate", ""),
                    "mean_energy": metrics.get("mean_energy", ""),
                    "degradation_ratio": metrics.get("degradation_ratio", ""),
                }
            )

    ablation = load_json("ablation_results.json")
    if ablation:
        for variant, episodes in ablation.items():
            if isinstance(episodes, list) and episodes:
                metrics = aggregate_variant_metrics(episodes)
                rows.append(
                    {
                        "source": "ablation",
                        "scenario": "training_topology",
                        "method": variant,
                        "mean_reward": metrics["reward"],
                        "mean_latency_ms": metrics["mean_latency_ms"],
                        "mean_congestion_rate": metrics["congestion_rate"],
                        "mean_energy": metrics["energy"],
                    }
                )

    if not rows:
        return None

    output = RESULTS_DIR / "paper_metrics_summary.csv"
    fieldnames = sorted({key for row in rows for key in row.keys()})
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return output.name


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    outputs: list[str] = []
    outputs.extend(plot_training())
    outputs.extend(plot_generalization())
    outputs.extend(plot_robustness())
    outputs.extend(plot_ablation())
    summary = write_metrics_summary()
    if summary:
        outputs.append(summary)

    if outputs:
        print("Generated:")
        for name in outputs:
            print(f"  results/{name}")
    else:
        print("No plots generated. Run experiments first to create results/*.json.")


if __name__ == "__main__":
    main()
