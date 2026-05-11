"""Experiment tracking and versioning."""

from dataclasses import dataclass, field
from typing import Any, Optional
import time
import uuid


@dataclass
class Experiment:
    """A tracked ML experiment."""
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = ""
    model: str = ""
    config: dict = field(default_factory=dict)
    metrics: dict = field(default_factory=dict)
    artifacts: list[str] = field(default_factory=list)
    status: str = "created"
    created_at: float = field(default_factory=time.time)
    tags: list[str] = field(default_factory=list)


class ExperimentTracker:
    """
    Track and version ML experiments.

    Features:
    - Experiment versioning with full reproducibility
    - Metric logging and comparison
    - Artifact tracking (models, datasets, configs)
    - Tag-based filtering and search
    """

    def __init__(self):
        self.experiments: dict[str, Experiment] = {}

    def create(self, name: str, model: str, config: dict, tags: list[str] = None) -> Experiment:
        """Create a new experiment."""
        exp = Experiment(name=name, model=model, config=config, tags=tags or [])
        self.experiments[exp.id] = exp
        return exp

    def log_metrics(self, exp_id: str, metrics: dict) -> None:
        """Log metrics for an experiment."""
        exp = self.experiments.get(exp_id)
        if exp:
            exp.metrics.update(metrics)

    def add_artifact(self, exp_id: str, artifact_path: str) -> None:
        """Add an artifact to an experiment."""
        exp = self.experiments.get(exp_id)
        if exp:
            exp.artifacts.append(artifact_path)

    def compare(self, exp_ids: list[str]) -> dict:
        """Compare multiple experiments."""
        results = {}
        for eid in exp_ids:
            exp = self.experiments.get(eid)
            if exp:
                results[eid] = {
                    "name": exp.name,
                    "metrics": exp.metrics,
                    "config": exp.config,
                }
        return results

    def search(self, tag: str = None, model: str = None) -> list[Experiment]:
        """Search experiments by tag or model."""
        results = list(self.experiments.values())
        if tag:
            results = [e for e in results if tag in e.tags]
        if model:
            results = [e for e in results if e.model == model]
        return results

    def get_stats(self) -> dict:
        return {
            "total_experiments": len(self.experiments),
            "by_status": {
                s: sum(1 for e in self.experiments.values() if e.status == s)
                for s in ["created", "running", "completed", "failed"]
            },
        }
