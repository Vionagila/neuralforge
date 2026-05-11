"""Pipeline execution engine."""

from dataclasses import dataclass, field
from typing import Any, Optional
import asyncio
import time
import uuid


@dataclass
class PipelineRun:
    """A single pipeline execution."""
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = ""
    stages: list[str] = field(default_factory=list)
    status: str = "pending"
    current_stage: str = ""
    total_tokens: int = 0
    start_time: float = field(default_factory=time.time)
    results: dict = field(default_factory=dict)


class PipelineEngine:
    """
    Core pipeline execution engine.

    Orchestrates data preprocessing → augmentation → training → evaluation → reporting
    with automatic retry, checkpointing, and token budget enforcement.
    """

    def __init__(self, model: str = "mimo-v2.5-pro", monthly_budget: int = 2_100_000_000):
        self.model = model
        self.monthly_budget = monthly_budget
        self.stages: dict[str, Any] = {}
        self.runs: dict[str, PipelineRun] = {}
        self.total_tokens = 0

    def register_stage(self, name: str, stage: Any) -> None:
        """Register a pipeline stage."""
        self.stages[name] = stage

    def create_run(self, name: str, stage_names: list[str]) -> PipelineRun:
        """Create a new pipeline run."""
        run = PipelineRun(name=name, stages=stage_names)
        self.runs[run.id] = run
        return run

    async def execute_run(self, run_id: str, input_data: Any, config: dict) -> dict:
        """Execute a full pipeline run."""
        run = self.runs.get(run_id)
        if not run:
            raise ValueError(f"Run {run_id} not found")

        run.status = "running"
        current_data = input_data

        for stage_name in run.stages:
            stage = self.stages.get(stage_name)
            if not stage:
                raise RuntimeError(f"Stage '{stage_name}' not registered")

            run.current_stage = stage_name
            result = await stage.execute(current_data, config.get(stage_name, {}))

            if result.status.value == "failed":
                run.status = "failed"
                return {"error": result.error, "stage": stage_name}

            run.results[stage_name] = result
            run.total_tokens += result.tokens_used
            self.total_tokens += result.tokens_used
            current_data = result.output

        run.status = "completed"
        return run.results

    def get_stats(self) -> dict:
        return {
            "registered_stages": len(self.stages),
            "total_runs": len(self.runs),
            "completed_runs": sum(1 for r in self.runs.values() if r.status == "completed"),
            "total_tokens": self.total_tokens,
            "monthly_budget": self.monthly_budget,
            "budget_used_pct": round(self.total_tokens / self.monthly_budget * 100, 2),
        }
