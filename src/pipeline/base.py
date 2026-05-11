"""Base pipeline stage."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Optional
import time
import uuid


class StageStatus(Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    RETRYING = "retrying"


@dataclass
class StageResult:
    """Result from a pipeline stage execution."""
    stage_id: str
    stage_name: str
    status: StageStatus
    output: Any
    tokens_used: int
    duration_seconds: float
    metrics: dict = field(default_factory=dict)
    error: Optional[str] = None


class BaseStage(ABC):
    """Base class for all pipeline stages."""

    def __init__(self, name: str, model: str = "mimo-v2.5-pro", token_budget: int = 500_000_000):
        self.name = name
        self.model = model
        self.token_budget = token_budget
        self.tokens_consumed = 0
        self.status = StageStatus.PENDING
        self.run_history: list[StageResult] = []

    @abstractmethod
    async def execute(self, input_data: Any, config: dict) -> StageResult:
        """Execute this pipeline stage."""
        ...

    @abstractmethod
    def validate_input(self, input_data: Any) -> bool:
        """Validate input data for this stage."""
        ...

    def get_stats(self) -> dict:
        return {
            "name": self.name,
            "model": self.model,
            "status": self.status.value,
            "tokens_consumed": self.tokens_consumed,
            "token_budget": self.token_budget,
            "runs": len(self.run_history),
            "success_rate": self._calc_success_rate(),
        }

    def _calc_success_rate(self) -> float:
        if not self.run_history:
            return 0.0
        success = sum(1 for r in self.run_history if r.status == StageStatus.COMPLETED)
        return round(success / len(self.run_history) * 100, 1)
