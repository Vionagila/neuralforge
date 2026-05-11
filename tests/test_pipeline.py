import pytest
import asyncio
from pipeline.preprocessor import Preprocessor
from pipeline.augmentor import DataAugmentor
from pipeline.evaluator import ModelEvaluator


@pytest.fixture
def preprocessor():
    return Preprocessor(token_budget=520_000_000)


@pytest.fixture
def augmentor():
    return DataAugmentor(token_budget=680_000_000)


@pytest.mark.asyncio
async def test_preprocessor(preprocessor):
    result = await preprocessor.execute(
        {"record_count": 50000},
        {"clean": True, "normalize": True, "dedup_threshold": 0.95}
    )
    assert result.status.value == "completed"
    assert result.output["processed_records"] == 50000
    assert result.tokens_used > 0


@pytest.mark.asyncio
async def test_augmentor(augmentor):
    result = await augmentor.execute(
        {"processed_records": 50000},
        {"strategy": "paraphrase", "target_samples": 100000}
    )
    assert result.status.value == "completed"
    assert result.output["generated_samples"] == 100000


def test_preprocessor_stats(preprocessor):
    stats = preprocessor.get_stats()
    assert stats["name"] == "preprocessor"
    assert stats["token_budget"] == 520_000_000
