"""Main script to run all experiments (train, evaluate, ablation) sequentially."""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

from fiwi_graph_rl.config.loader import deep_merge
from fiwi_graph_rl.experiments.ablation import run_ablation
from fiwi_graph_rl.experiments.eval import eval_generalization, eval_robustness
from fiwi_graph_rl.experiments.train import _write_training_output, fast_training_overrides, train


def main() -> None:
    parser = argparse.ArgumentParser(description="Run all FiWi Graph RL experiments")
    parser.add_argument("--config", type=str, default="fiwi_graph_rl/config/default.yaml", help="Path to config YAML")
    parser.add_argument("--episodes", type=int, default=10, help="Number of episodes for quick testing (use 3000 for full run)")
    parser.add_argument("--eval_episodes", type=int, default=3, help="Number of evaluation episodes per configuration")
    parser.add_argument("--output_dir", type=str, default="results", help="Directory to save all results")
    parser.add_argument("--checkpoint", type=str, default=None, help="Path for periodic training checkpoints")
    parser.add_argument("--checkpoint_interval", type=int, default=25, help="Episodes between checkpoints")
    parser.add_argument("--resume", type=str, default=None, help="Resume training from a checkpoint")
    parser.add_argument("--fast", action="store_true", help="Use speed-oriented local experiment settings")
    parser.add_argument("--active_trainers", type=int, default=None, help="Number of federated trainers to update")
    parser.add_argument("--episode_length", type=int, default=None, help="Override environment steps per episode")
    parser.add_argument("--num_onus", type=int, default=None, help="Override topology ONU count")
    parser.add_argument("--devices_per_onu", type=int, default=None, help="Override devices per ONU")
    parser.add_argument("--ppo_epochs", type=int, default=None, help="Override PPO update epochs")
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(exist_ok=True, parents=True)

    overrides: dict[str, Any] = {
        "experiments": {
            "episodes": args.episodes,
            "eval_episodes": args.eval_episodes,
        }
    }
    if args.fast:
        overrides = deep_merge(fast_training_overrides(), overrides)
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

    start_time = time.time()
    print("=" * 80)
    print("🚀 STARTING FIWI GRAPH RL EXPERIMENTS")
    print(f"Configuration: {args.config}")
    print(f"Training Episodes: {args.episodes}")
    print(f"Evaluation Episodes: {args.eval_episodes}")
    print("=" * 80)

    # 1. Training
    print("\n\n" + "-" * 80)
    print("STEP 1: TRAINING GRAPH RL AGENT WITH FEDERATED CURRICULUM")
    print("-" * 80)
    checkpoint_path = args.checkpoint or args.resume
    train_results = train(
        config_path=args.config,
        overrides=overrides,
        checkpoint_path=checkpoint_path,
        checkpoint_interval=args.checkpoint_interval,
        resume_from=args.resume,
        output_path=str(out_dir / "train_results.json"),
    )
    
    # Save training results
    _write_training_output(out_dir / "train_results.json", train_results)
    print(f"✅ Training completed. Saved to {out_dir / 'train_results.json'}")

    # 2. Generalization Evaluation
    print("\n\n" + "-" * 80)
    print("STEP 2: CROSS-TOPOLOGY GENERALIZATION EVALUATION")
    print("-" * 80)
    gen_results = eval_generalization(config_path=args.config, overrides=overrides)
    (out_dir / "generalization_results.json").write_text(json.dumps(gen_results, indent=2, default=str))
    print(f"✅ Generalization eval completed. Saved to {out_dir / 'generalization_results.json'}")

    # 3. Robustness Evaluation
    print("\n\n" + "-" * 80)
    print("STEP 3: ROBUSTNESS EVALUATION (FAILURE DEGRADATION)")
    print("-" * 80)
    rob_results = eval_robustness(config_path=args.config, overrides=overrides)
    (out_dir / "robustness_results.json").write_text(json.dumps(rob_results, indent=2, default=str))
    print(f"✅ Robustness eval completed. Saved to {out_dir / 'robustness_results.json'}")

    # 4. Ablation Studies
    print("\n\n" + "-" * 80)
    print("STEP 4: ABLATION STUDIES (NO-GNN, NO-FL, NO-CURRICULUM)")
    print("-" * 80)
    abl_results = run_ablation(config_path=args.config, overrides=overrides)
    
    # Clean up serialization for ablation
    abl_serializable = {}
    for key, val in abl_results.items():
        abl_serializable[key] = val if isinstance(val, list) else str(val)
    
    (out_dir / "ablation_results.json").write_text(json.dumps(abl_serializable, indent=2, default=str))
    print(f"✅ Ablation studies completed. Saved to {out_dir / 'ablation_results.json'}")

    total_time = time.time() - start_time
    print("\n\n" + "=" * 80)
    print(f"🎉 ALL EXPERIMENTS COMPLETED IN {total_time:.2f} SECONDS")
    print(f"Check the '{out_dir}' directory for full JSON dumps.")
    print("=" * 80)


if __name__ == "__main__":
    main()
