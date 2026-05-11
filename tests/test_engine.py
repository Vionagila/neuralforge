import pytest
from core.engine import PipelineEngine
from core.scheduler import TrainingScheduler
from core.tracker import ExperimentTracker


def test_engine_create_run():
    engine = PipelineEngine()
    run = engine.create_run("test-pipeline", ["preprocess", "augment"])
    assert run.name == "test-pipeline"
    assert len(run.stages) == 2


def test_scheduler_submit():
    scheduler = TrainingScheduler(max_nodes=16)
    scheduler.submit("job-1", {"epochs": 10}, priority=1, nodes=4)
    scheduler.submit("job-2", {"epochs": 5}, priority=2, nodes=2)
    stats = scheduler.get_stats()
    assert stats["queue_length"] == 2


def test_tracker_create():
    tracker = ExperimentTracker()
    exp = tracker.create("test-exp", "mimo-v2.5-pro", {"lr": 0.001})
    assert exp.name == "test-exp"
    tracker.log_metrics(exp.id, {"accuracy": 94.2})
    assert exp.metrics["accuracy"] == 94.2
