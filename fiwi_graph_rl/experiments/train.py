"""Main training loop with federated Graph RL and curriculum scheduling."""

from __future__ import annotations

import json
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

import numpy as np
import torch

from fiwi_graph_rl.agent.action_space import MultiTimescaleActionSpec
from fiwi_graph_rl.agent.ppo_agent import PPOAgent, PPOConfig
from fiwi_graph_rl.config.loader import deep_merge, load_config
from fiwi_graph_rl.curriculum.curriculum import CurriculumScheduler
from fiwi_graph_rl.env.fiwi_env import FiWiEnv
from fiwi_graph_rl.federated.fl_coordinator import FederatedUpdate, StalenessWeightedFedAvg
from fiwi_graph_rl.federated.local_trainer import LocalPPOTrainer
from fiwi_graph_rl.federated.scheduler import WirelessAwareUpdateScheduler
from fiwi_graph_rl.graph.gnn_encoder import HeteroGraphEncoder

try:
    import wandb
    HAS_WANDB = True
except ImportError:
    HAS_WANDB = False


def _build_agent(config: dict[str, Any], env: FiWiEnv) -> PPOAgent:
    """Build a PPO agent from config and env."""
    gnn_cfg = config["gnn"]
    ppo_cfg = PPOConfig.from_mapping(config["ppo"])
    input_dims = {
        "onu": 3, "router": 3, "mec": 3, "device": 3,
    }
    encoder = HeteroGraphEncoder(
        input_dims=input_dims,
        hidden_dim=gnn_cfg["hidden_dim"],
        num_layers=gnn_cfg["num_layers"],
        use_pyg=False,
    )
    agent = PPOAgent(
        gnn_encoder=encoder,
        action_spec=env.action_spec,
        ppo_config=ppo_cfg,
    )
    return agent


def fast_training_overrides() -> dict[str, Any]:
    """Speed-oriented overrides for local iteration runs."""
    return {
        "env": {
            "num_onus": 4,
            "num_routers": 2,
            "num_mecs": 2,
            "devices_per_onu": 5,
            "episode_length": 40,
        },
        "gnn": {
            "hidden_dim": 32,
        },
        "ppo": {
            "hidden_dim": 64,
            "update_epochs": 1,
            "minibatch_size": 64,
        },
        "federated": {
            "sync_frequency_steps": 40,
        },
        "experiments": {
            "active_trainers": 1,
            "train_topology_onus": 4,
            "generalization_onus": [6, 8],
        },
    }


def _format_duration(seconds: float | None) -> str:
    """Return a compact wall-clock duration string."""
    if seconds is None or not np.isfinite(seconds) or seconds < 0:
        return "--:--"
    rounded = int(round(seconds))
    hours, remainder = divmod(rounded, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours:
        return f"{hours:d}h {minutes:02d}m {secs:02d}s"
    return f"{minutes:02d}m {secs:02d}s"


def _training_output(results: dict[str, Any]) -> dict[str, Any]:
    """Build the JSON-serializable training output."""
    output = {
        "episodes": results["episodes"],
        "curriculum_stages": results["curriculum_stages"],
        "fed_skip_counts": {str(k): v for k, v in results["fed_skip_counts"].items()},
        "total_fed_rounds": results["total_fed_rounds"],
    }
    if "runtime" in results:
        output["runtime"] = results["runtime"]
    return output


def _write_training_output(path: str | Path, results: dict[str, Any]) -> None:
    """Write training metrics atomically enough for periodic progress saves."""
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_suffix(output_path.suffix + ".tmp")
    tmp_path.write_text(json.dumps(_training_output(results), indent=2))
    tmp_path.replace(output_path)


def _save_checkpoint(
    path: str | Path,
    *,
    next_episode: int,
    global_step: int,
    all_episode_metrics: list[dict[str, Any]],
    agents: list[PPOAgent],
    trainers: list[LocalPPOTrainer],
    fed_avg: StalenessWeightedFedAvg,
    scheduler: WirelessAwareUpdateScheduler,
) -> None:
    """Persist restartable training state after completed episodes."""
    checkpoint_path = Path(path)
    checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "next_episode": next_episode,
        "global_step": global_step,
        "episodes": all_episode_metrics,
        "agents": [agent.state_dict() for agent in agents],
        "optimizers": [agent.optimizer.state_dict() for agent in agents],
        "trainers": [
            {
                "last_sync_step": trainer._last_sync_step,
                "total_updates": trainer._total_updates,
            }
            for trainer in trainers
        ],
        "fed_avg": {
            "global_state": fed_avg.global_state,
            "aggregation_count": fed_avg.aggregation_count,
        },
        "scheduler": {
            "last_sync_step": scheduler._last_sync_step,
            "skip_counts": scheduler._skip_counts,
            "total_rounds": scheduler.total_rounds,
        },
        "torch_rng_state": torch.random.get_rng_state(),
        "numpy_rng_state": np.random.get_state(),
    }
    tmp_path = checkpoint_path.with_suffix(checkpoint_path.suffix + ".tmp")
    torch.save(payload, tmp_path)
    tmp_path.replace(checkpoint_path)


def _load_torch_checkpoint(path: str | Path) -> dict[str, Any]:
    """Load a checkpoint across PyTorch versions."""
    try:
        return torch.load(path, map_location="cpu", weights_only=False)
    except TypeError:
        return torch.load(path, map_location="cpu")


def _restore_checkpoint(
    path: str | Path,
    *,
    agents: list[PPOAgent],
    trainers: list[LocalPPOTrainer],
    fed_avg: StalenessWeightedFedAvg,
    scheduler: WirelessAwareUpdateScheduler,
) -> tuple[int, int, list[dict[str, Any]]]:
    """Restore restartable training state.

    Returns:
        (start_episode, global_step, metrics_so_far)
    """
    checkpoint = _load_torch_checkpoint(path)

    agent_states = checkpoint.get("agents", [])
    optimizer_states = checkpoint.get("optimizers", [])
    trainer_states = checkpoint.get("trainers", [])
    if len(agent_states) != len(agents):
        raise ValueError(
            f"Checkpoint has {len(agent_states)} agents but current config builds {len(agents)}."
        )

    for agent, state in zip(agents, agent_states):
        agent.load_state_dict(state)
    for agent, state in zip(agents, optimizer_states):
        agent.optimizer.load_state_dict(state)

    for trainer, state in zip(trainers, trainer_states):
        trainer._last_sync_step = int(state.get("last_sync_step", 0))
        trainer._total_updates = int(state.get("total_updates", 0))
        trainer.buffer.clear()

    fed_state = checkpoint.get("fed_avg", {})
    fed_avg.global_state = fed_state.get("global_state")
    fed_avg._aggregation_count = int(fed_state.get("aggregation_count", 0))

    sched_state = checkpoint.get("scheduler", {})
    scheduler._last_sync_step = {
        int(k): int(v) for k, v in sched_state.get("last_sync_step", {}).items()
    }
    scheduler._skip_counts = {
        int(k): int(v) for k, v in sched_state.get("skip_counts", {}).items()
    }
    scheduler._total_rounds = int(sched_state.get("total_rounds", 0))

    if "torch_rng_state" in checkpoint:
        torch.random.set_rng_state(checkpoint["torch_rng_state"])
    if "numpy_rng_state" in checkpoint:
        np.random.set_state(checkpoint["numpy_rng_state"])

    return (
        int(checkpoint.get("next_episode", len(checkpoint.get("episodes", [])))),
        int(checkpoint.get("global_step", 0)),
        list(checkpoint.get("episodes", [])),
    )


def train(
    config_path: str | None = None,
    overrides: dict[str, Any] | None = None,
    *,
    checkpoint_path: str | None = None,
    checkpoint_interval: int = 25,
    resume_from: str | None = None,
    output_path: str | None = None,
) -> dict[str, Any]:
    """Run the full training loop.

    Returns:
        Summary dict with episode metrics.
    """
    config = load_config(config_path, overrides)
    seed = int(config.get("random_seed", 7))
    torch.manual_seed(seed)
    np.random.seed(seed)

    exp_cfg = config.get("experiments", {})
    num_episodes = int(exp_cfg.get("episodes", 10))
    use_wandb = bool(exp_cfg.get("use_wandb", False)) and HAS_WANDB

    if use_wandb:
        wandb.init(project="fiwi-graph-rl", config=config)

    # Build environment
    env = FiWiEnv(config)

    # Build federated components
    num_onus = config["env"]["num_onus"]
    active_trainer_count = max(1, min(num_onus, int(exp_cfg.get("active_trainers", num_onus))))
    active_agent_ids = list(range(active_trainer_count))
    curriculum = CurriculumScheduler.from_config(config)
    fed_avg = StalenessWeightedFedAvg.from_config(config)
    scheduler = WirelessAwareUpdateScheduler.from_config(config)
    ppo_cfg = PPOConfig.from_mapping(config["ppo"])

    # Build one agent per ONU
    agents: list[PPOAgent] = []
    trainers: list[LocalPPOTrainer] = []
    for i in range(num_onus):
        agent = _build_agent(config, env)
        agents.append(agent)
        trainers.append(LocalPPOTrainer(agent, agent_id=i, config=ppo_cfg))

    # Initialize global model from first agent
    fed_avg.initialize_global(agents[0])
    for agent in agents[1:]:
        fed_avg.distribute(agent)

    # Metrics
    all_episode_metrics: list[dict[str, Any]] = []
    global_step = 0
    start_episode = 0

    if resume_from is not None:
        start_episode, global_step, all_episode_metrics = _restore_checkpoint(
            resume_from,
            agents=agents,
            trainers=trainers,
            fed_avg=fed_avg,
            scheduler=scheduler,
        )
        print(
            f"Resumed from {resume_from}: next_episode={start_episode}, "
            f"global_step={global_step}"
        )

    run_started_at = time.time()
    total_episodes_this_run = max(num_episodes - start_episode, 0)
    print(
        f"Training target: {num_episodes} episodes "
        f"({total_episodes_this_run} this run), "
        f"episode_length={config['env']['episode_length']}, "
        f"active_trainers={active_trainer_count}/{num_onus}"
    )

    for episode in range(start_episode, num_episodes):
        episode_started_at = time.time()
        # Update curriculum
        failure_config = curriculum.get_failure_config(episode)
        env.set_failure_config(failure_config)
        for agent_id in active_agent_ids:
            trainers[agent_id].gradient_noise_std = failure_config.gradient_noise_std

        obs, info = env.reset(seed=seed + episode)
        episode_reward = 0.0
        episode_metrics: dict[str, list[float]] = {
            "latency": [], "congestion": [], "energy": [],
            "p95_latency": [], "congestion_rate": [],
            "failed_wireless_links": [], "delayed_wireless_links": [],
        }

        done = False
        step_in_episode = 0

        while not done:
            # Use agent 0 as the acting agent (representative)
            # In full federated setup, each ONU would act independently
            primary_agent = agents[0]
            action, act_info = primary_agent.act(obs)

            next_obs, reward, terminated, truncated, step_info = env.step(action)
            done = terminated or truncated

            # Record transition for active trainers (shared experience).
            for agent_id in active_agent_ids:
                trainer = trainers[agent_id]
                trainer.collect_transition(
                    obs=obs,
                    action=action,
                    reward=float(reward),
                    value=act_info["value"],
                    log_prob=act_info["log_prob"],
                    done=done,
                )

            episode_reward += float(reward)
            episode_metrics["latency"].append(step_info["mean_latency_ms"])
            episode_metrics["p95_latency"].append(step_info["p95_latency_ms"])
            episode_metrics["congestion"].append(step_info["congestion_penalty"])
            episode_metrics["congestion_rate"].append(step_info["congestion_rate"])
            episode_metrics["energy"].append(step_info["total_energy"])
            episode_metrics["failed_wireless_links"].append(step_info["failed_wireless_links"])
            episode_metrics["delayed_wireless_links"].append(step_info["delayed_wireless_links"])

            global_step += 1
            obs = next_obs

            # Federated sync check
            if scheduler.should_sync_global(global_step):
                # Determine which agents can sync
                failure_masks = {}
                for i in range(num_onus):
                    # Use representative ONU link status
                    onu_device_start = i * config["env"]["devices_per_onu"]
                    if onu_device_start < len(env.last_failure_mask):
                        failure_masks[i] = bool(env.last_failure_mask[onu_device_start])
                    else:
                        failure_masks[i] = False

                decisions = scheduler.decide(active_agent_ids, failure_masks, global_step)

                # Collect updates from participating agents
                updates = []
                for decision in decisions:
                    if decision.should_sync:
                        trainer = trainers[decision.agent_id]
                        update_metrics = trainer.update()
                        trainer.record_sync(global_step)
                        updates.append(FederatedUpdate(
                            agent_id=decision.agent_id,
                            state_dict=trainer.get_encoder_state_dict(),
                            staleness=decision.staleness,
                            step=global_step,
                        ))

                # Aggregate and distribute
                if updates:
                    fed_avg.aggregate(updates)
                    for agent in agents:
                        fed_avg.distribute(agent)

            step_in_episode += 1

        # End-of-episode local updates for any remaining data
        for agent_id in active_agent_ids:
            trainers[agent_id].update()
            trainers[agent_id].buffer.clear()

        # Compute episode summary
        episode_wall_time_s = time.time() - episode_started_at
        elapsed_wall_time_s = time.time() - run_started_at
        episodes_done_this_run = episode - start_episode + 1
        avg_episode_wall_time_s = elapsed_wall_time_s / max(episodes_done_this_run, 1)
        episodes_remaining = max(num_episodes - episode - 1, 0)
        estimated_remaining_s = avg_episode_wall_time_s * episodes_remaining
        expected_finish = datetime.now() + timedelta(seconds=estimated_remaining_s)
        ep_summary = {
            "episode": episode,
            "reward": episode_reward,
            "mean_latency_ms": float(np.mean(episode_metrics["latency"])),
            "p95_latency_ms": float(np.mean(episode_metrics["p95_latency"])),
            "congestion_penalty": float(np.mean(episode_metrics["congestion"])),
            "congestion_rate": float(np.mean(episode_metrics["congestion_rate"])),
            "energy": float(np.mean(episode_metrics["energy"])),
            "mean_failed_wireless_links": float(np.mean(episode_metrics["failed_wireless_links"])),
            "mean_delayed_wireless_links": float(np.mean(episode_metrics["delayed_wireless_links"])),
            "skipped_updates": step_info.get("skipped_updates", 0),
            "curriculum_stage": curriculum.current_stage_name,
            "fed_aggregations": fed_avg.aggregation_count,
            "episode_wall_time_s": episode_wall_time_s,
            "avg_episode_wall_time_s": avg_episode_wall_time_s,
            "elapsed_wall_time_s": elapsed_wall_time_s,
            "estimated_remaining_s": estimated_remaining_s,
        }
        all_episode_metrics.append(ep_summary)

        runtime_summary = {
            "completed_episodes": len(all_episode_metrics),
            "completed_episodes_this_run": episodes_done_this_run,
            "target_episodes": num_episodes,
            "elapsed_wall_time_s": elapsed_wall_time_s,
            "avg_episode_wall_time_s": avg_episode_wall_time_s,
            "estimated_remaining_s": estimated_remaining_s,
            "estimated_total_wall_time_s": elapsed_wall_time_s + estimated_remaining_s,
            "expected_finish_local": expected_finish.strftime("%Y-%m-%d %H:%M:%S"),
            "episode_length": int(config["env"]["episode_length"]),
            "active_trainers": active_trainer_count,
            "total_trainers": num_onus,
        }
        results_so_far = {
            "config": config,
            "episodes": all_episode_metrics,
            "curriculum_stages": curriculum.summary(),
            "fed_skip_counts": scheduler.get_skip_counts(),
            "total_fed_rounds": scheduler.total_rounds,
            "runtime": runtime_summary,
        }
        should_checkpoint = (
            checkpoint_path is not None
            and checkpoint_interval > 0
            and ((episode + 1) % checkpoint_interval == 0 or episode + 1 == num_episodes)
        )
        if should_checkpoint:
            _save_checkpoint(
                checkpoint_path,
                next_episode=episode + 1,
                global_step=global_step,
                all_episode_metrics=all_episode_metrics,
                agents=agents,
                trainers=trainers,
                fed_avg=fed_avg,
                scheduler=scheduler,
            )
            print(f"Checkpoint saved to {checkpoint_path}")
        if output_path is not None and (should_checkpoint or episode + 1 == num_episodes):
            _write_training_output(output_path, results_so_far)

        if use_wandb:
            wandb.log(ep_summary)

        print(
            f"[Ep {episode:4d}] reward={episode_reward:8.2f}  "
            f"latency={ep_summary['mean_latency_ms']:.2f}ms  "
            f"p95={ep_summary['p95_latency_ms']:.2f}ms  "
            f"congestion={ep_summary['congestion_penalty']:.3f}  "
            f"energy={ep_summary['energy']:.3f}  "
            f"stage={curriculum.current_stage_name}  "
            f"ep_time={_format_duration(episode_wall_time_s)}  "
            f"avg={_format_duration(avg_episode_wall_time_s)}/ep  "
            f"eta={_format_duration(estimated_remaining_s)}  "
            f"finish~{expected_finish.strftime('%H:%M:%S')}"
        )

    if use_wandb:
        wandb.finish()

    # Save results
    final_elapsed_wall_time_s = time.time() - run_started_at
    final_completed_this_run = max(num_episodes - start_episode, 0)
    final_avg_episode_wall_time_s = (
        final_elapsed_wall_time_s / max(final_completed_this_run, 1)
        if final_completed_this_run
        else 0.0
    )
    results = {
        "config": config,
        "episodes": all_episode_metrics,
        "curriculum_stages": curriculum.summary(),
        "fed_skip_counts": scheduler.get_skip_counts(),
        "total_fed_rounds": scheduler.total_rounds,
        "runtime": {
            "completed_episodes": len(all_episode_metrics),
            "completed_episodes_this_run": final_completed_this_run,
            "target_episodes": num_episodes,
            "elapsed_wall_time_s": final_elapsed_wall_time_s,
            "avg_episode_wall_time_s": final_avg_episode_wall_time_s,
            "estimated_remaining_s": 0.0,
            "estimated_total_wall_time_s": final_elapsed_wall_time_s,
            "expected_finish_local": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "episode_length": int(config["env"]["episode_length"]),
            "active_trainers": active_trainer_count,
            "total_trainers": num_onus,
        },
    }
    return results


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="FiWi Graph RL Training")
    parser.add_argument("--config", type=str, default=None, help="Path to config YAML")
    parser.add_argument("--episodes", type=int, default=None, help="Override number of episodes")
    parser.add_argument("--seed", type=int, default=None, help="Override random seed")
    parser.add_argument("--wandb", action="store_true", help="Enable wandb logging")
    parser.add_argument("--output", type=str, default="train_results.json", help="Output JSON path")
    parser.add_argument("--checkpoint", type=str, default=None, help="Path for periodic training checkpoints")
    parser.add_argument("--checkpoint_interval", type=int, default=25, help="Episodes between checkpoints")
    parser.add_argument("--resume", type=str, default=None, help="Resume training from a checkpoint")
    parser.add_argument("--fast", action="store_true", help="Use speed-oriented local training settings")
    parser.add_argument("--active_trainers", type=int, default=None, help="Number of federated trainers to update")
    parser.add_argument("--episode_length", type=int, default=None, help="Override environment steps per episode")
    parser.add_argument("--num_onus", type=int, default=None, help="Override topology ONU count")
    parser.add_argument("--devices_per_onu", type=int, default=None, help="Override devices per ONU")
    parser.add_argument("--ppo_epochs", type=int, default=None, help="Override PPO update epochs")
    args = parser.parse_args()

    overrides: dict[str, Any] = {}
    if args.fast:
        overrides = deep_merge(overrides, fast_training_overrides())
    if args.episodes is not None:
        overrides.setdefault("experiments", {})["episodes"] = args.episodes
    if args.seed is not None:
        overrides["random_seed"] = args.seed
    if args.wandb:
        overrides.setdefault("experiments", {})["use_wandb"] = True
    if args.active_trainers is not None:
        overrides.setdefault("experiments", {})["active_trainers"] = args.active_trainers
    if args.episode_length is not None:
        overrides.setdefault("env", {})["episode_length"] = args.episode_length
    if args.devices_per_onu is not None:
        overrides.setdefault("env", {})["devices_per_onu"] = args.devices_per_onu
    if args.ppo_epochs is not None:
        overrides.setdefault("ppo", {})["update_epochs"] = args.ppo_epochs
    if args.num_onus is not None:
        overrides.setdefault("env", {})["num_onus"] = args.num_onus
        overrides["env"]["num_routers"] = max(args.num_onus // 2, 1)
        overrides["env"]["num_mecs"] = max(args.num_onus // 2, 1)
        overrides.setdefault("experiments", {})["train_topology_onus"] = args.num_onus

    checkpoint_path = args.checkpoint or args.resume
    results = train(
        config_path=args.config,
        overrides=overrides,
        checkpoint_path=checkpoint_path,
        checkpoint_interval=args.checkpoint_interval,
        resume_from=args.resume,
        output_path=args.output,
    )

    _write_training_output(args.output, results)
    print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
