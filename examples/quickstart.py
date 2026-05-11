"""NeuralForge Quick Start Example."""

import asyncio
from core.engine import PipelineEngine
from core.tracker import ExperimentTracker
from pipeline.preprocessor import Preprocessor
from pipeline.augmentor import DataAugmentor
from pipeline.evaluator import ModelEvaluator
from pipeline.reporter import ReportGenerator


async def main():
    # Initialize engine
    engine = PipelineEngine(model="mimo-v2.5-pro", monthly_budget=2_100_000_000)

    # Register stages
    engine.register_stage("preprocess", Preprocessor(token_budget=520_000_000))
    engine.register_stage("augment", DataAugmentor(token_budget=680_000_000))
    engine.register_stage("evaluate", ModelEvaluator(token_budget=420_000_000))
    engine.register_stage("report", ReportGenerator(token_budget=160_000_000))

    # Create and run pipeline
    run = engine.create_run("sentiment-analysis-v3", [
        "preprocess", "augment", "evaluate", "report"
    ])

    results = await engine.execute_run(run.id, {"record_count": 100000}, {
        "preprocess": {"clean": True, "normalize": True},
        "augment": {"strategy": "paraphrase", "target_samples": 500000},
        "evaluate": {"metrics": ["accuracy", "f1", "bleu"], "benchmark_sets": ["mmlu"]},
        "report": {},
    })

    for stage, result in results.items():
        print(f"  {stage}: {result.tokens_used:,} tokens")

    print(f"\nTotal: {engine.total_tokens:,} tokens")


if __name__ == "__main__":
    asyncio.run(main())
