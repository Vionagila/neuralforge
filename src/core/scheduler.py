"""Training job scheduler."""

from dataclasses import dataclass, field
from typing import Optional
import heapq


@dataclass
class TrainingJob:
    """A scheduled training job."""
    priority: int
    job_id: str
    config: dict
    nodes_required: int = 1
    token_estimate: int = 50_000_000

    def __lt__(self, other):
        return self.priority < other.priority


class TrainingScheduler:
    """
    Priority-based scheduler for training jobs.

    Manages job queues, resource allocation, and node assignment
    for distributed training workloads.
    """

    def __init__(self, max_nodes: int = 16, max_concurrent: int = 8):
        self.max_nodes = max_nodes
        self.max_concurrent = max_concurrent
        self.queue: list[TrainingJob] = []
        self.running: dict[str, TrainingJob] = {}
        self.completed: list[str] = []

    def submit(self, job_id: str, config: dict, priority: int = 5,
               nodes: int = 1, token_estimate: int = 50_000_000) -> None:
        """Submit a training job to the queue."""
        job = TrainingJob(
            priority=priority,
            job_id=job_id,
            config=config,
            nodes_required=nodes,
            token_estimate=token_estimate,
        )
        heapq.heappush(self.queue, job)

    def next_job(self) -> Optional[TrainingJob]:
        """Get the next job if resources are available."""
        used_nodes = sum(j.nodes_required for j in self.running.values())
        if not self.queue:
            return None
        next_up = self.queue[0]
        if used_nodes + next_up.nodes_required > self.max_nodes:
            return None
        if len(self.running) >= self.max_concurrent:
            return None
        job = heapq.heappop(self.queue)
        self.running[job.job_id] = job
        return job

    def complete_job(self, job_id: str) -> None:
        """Mark a job as completed."""
        if job_id in self.running:
            del self.running[job_id]
            self.completed.append(job_id)

    def get_stats(self) -> dict:
        used_nodes = sum(j.nodes_required for j in self.running.values())
        return {
            "queue_length": len(self.queue),
            "running_jobs": len(self.running),
            "completed_jobs": len(self.completed),
            "nodes_used": used_nodes,
            "nodes_available": self.max_nodes - used_nodes,
        }
