"""Curriculum scheduler: progressively harder failure scenarios."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from fiwi_graph_rl.env.failure_model import FailureConfig


@dataclass(frozen=True)
class CurriculumStage:
    name: str
    start_episode: int
    end_episode: int
    failure_rate: float
    max_delay_steps: int
    gradient_noise_std: float

    @classmethod
    def from_mapping(cls, config: dict[str, Any]) -> "CurriculumStage":
        return cls(
            name=str(config["name"]),
            start_episode=int(config["start_episode"]),
            end_episode=int(config["end_episode"]),
            failure_rate=float(config["failure_rate"]),
            max_delay_steps=int(config["max_delay_steps"]),
            gradient_noise_std=float(config["gradient_noise_std"]),
        )


class CurriculumScheduler:
    """Manages progressive curriculum stages that adjust failure parameters."""

    def __init__(self, stages: list[CurriculumStage], base_failure_config: FailureConfig):
        self.stages = sorted(stages, key=lambda s: s.start_episode)
        self.base_failure_config = base_failure_config
        self._current_stage_idx: int = 0

    @classmethod
    def from_config(cls, config: dict[str, Any]) -> "CurriculumScheduler":
        stages = [CurriculumStage.from_mapping(s) for s in config["curriculum"]["stages"]]
        base = FailureConfig.from_mapping(config["failure"])
        return cls(stages, base)

    @property
    def current_stage(self) -> CurriculumStage:
        return self.stages[self._current_stage_idx]

    @property
    def current_stage_name(self) -> str:
        return self.current_stage.name

    @property
    def num_stages(self) -> int:
        return len(self.stages)

    def get_stage_for_episode(self, episode: int) -> CurriculumStage:
        """Find which stage the given episode belongs to."""
        for i, stage in enumerate(self.stages):
            if stage.start_episode <= episode < stage.end_episode:
                self._current_stage_idx = i
                return stage
        # Past all stages, return last
        self._current_stage_idx = len(self.stages) - 1
        return self.stages[-1]

    def get_failure_config(self, episode: int) -> FailureConfig:
        """Build a FailureConfig reflecting the current curriculum stage."""
        stage = self.get_stage_for_episode(episode)
        return FailureConfig(
            failure_rate=stage.failure_rate,
            min_duration_steps=self.base_failure_config.min_duration_steps,
            max_duration_steps=self.base_failure_config.max_duration_steps,
            max_delay_steps=stage.max_delay_steps,
            stale_threshold_steps=self.base_failure_config.stale_threshold_steps,
            imputation_decay=self.base_failure_config.imputation_decay,
            gradient_noise_std=stage.gradient_noise_std,
        )

    def summary(self) -> list[dict[str, Any]]:
        """Return a summary of all stages."""
        return [
            {
                "name": s.name,
                "episodes": f"{s.start_episode}-{s.end_episode}",
                "failure_rate": s.failure_rate,
                "max_delay": s.max_delay_steps,
                "grad_noise": s.gradient_noise_std,
            }
            for s in self.stages
        ]
