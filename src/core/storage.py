"""Model registry and storage."""

from dataclasses import dataclass, field
from typing import Any, Optional
import time
import uuid


@dataclass
class ModelVersion:
    """A versioned model entry."""
    model_id: str
    version: str
    path: str
    metrics: dict = field(default_factory=dict)
    tags: list[str] = field(default_factory=list)
    created_at: float = field(default_factory=time.time)
    size_mb: float = 0.0


class ModelRegistry:
    """
    Registry for trained models with versioning.

    Features:
    - Semantic versioning for models
    - Metric-based model comparison
    - Promotion workflow (staging → production)
    - Rollback support
    """

    def __init__(self):
        self.models: dict[str, list[ModelVersion]] = {}
        self.production: dict[str, str] = {}  # model_name -> version

    def register(self, model_name: str, version: str, path: str,
                 metrics: dict = None, tags: list[str] = None) -> ModelVersion:
        """Register a new model version."""
        mv = ModelVersion(
            model_id=str(uuid.uuid4())[:8],
            version=version,
            path=path,
            metrics=metrics or {},
            tags=tags or [],
        )
        if model_name not in self.models:
            self.models[model_name] = []
        self.models[model_name].append(mv)
        return mv

    def promote(self, model_name: str, version: str) -> bool:
        """Promote a model version to production."""
        if model_name in self.models:
            for mv in self.models[model_name]:
                if mv.version == version:
                    self.production[model_name] = version
                    return True
        return False

    def get_production(self, model_name: str) -> Optional[ModelVersion]:
        """Get the production version of a model."""
        version = self.production.get(model_name)
        if version:
            for mv in self.models.get(model_name, []):
                if mv.version == version:
                    return mv
        return None

    def compare_versions(self, model_name: str) -> list[dict]:
        """Compare all versions of a model."""
        versions = self.models.get(model_name, [])
        return [
            {
                "version": mv.version,
                "metrics": mv.metrics,
                "size_mb": mv.size_mb,
                "created": mv.created_at,
            }
            for mv in versions
        ]

    def get_stats(self) -> dict:
        total_versions = sum(len(v) for v in self.models.values())
        return {
            "registered_models": len(self.models),
            "total_versions": total_versions,
            "production_models": len(self.production),
        }
