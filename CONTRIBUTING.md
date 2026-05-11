# Contributing to NeuralForge

We welcome contributions from the ML community!

## Getting Started

```bash
git clone https://github.com/Vionagila/neuralforge.git
cd neuralforge
pip install -e ".[dev]"
```

## Development Workflow

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/new-pipeline`)
3. Write code + tests
4. Run `pytest tests/`
5. Submit a Pull Request

## Adding New Pipeline Stages

1. Create a new module in `src/pipeline/`
2. Inherit from `BaseStage`
3. Register in the stage registry
4. Add integration tests

## Code Standards

- Python 3.10+ with type hints
- Docstrings for all public APIs
- Test coverage > 90%
- Ruff for linting
