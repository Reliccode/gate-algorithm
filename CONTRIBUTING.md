# Contributing

Contributions should improve correctness, evidence, or usability—not only add surface area.

## Pull-request requirements

- state the problem and intended invariant;
- include tests for behavioral changes;
- update documentation and experiment schemas where relevant;
- preserve deterministic behavior under a fixed seed;
- distinguish benchmark evidence from hypotheses;
- avoid performance claims without reproducible artifacts.

## Development

```bash
python -m pip install -e ".[dev]"
ruff check .
mypy src/gate
pytest --cov=gate
```

Use architecture decision records for changes to persisted schemas, evaluator semantics, routing interfaces, or repository-wide experimental policy.
