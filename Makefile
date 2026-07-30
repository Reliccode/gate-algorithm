PYTHON ?= python

.PHONY: install test quality docs-serve docs benchmark clean

install:
	$(PYTHON) -m pip install -e ".[dev,docs]"

test:
	PYTHONPATH=src $(PYTHON) -m pytest

quality:
	ruff check .
	mypy src/gate

docs-serve:
	mkdocs serve

docs:
	mkdocs build --strict

benchmark:
	$(PYTHON) -m benchmarks.run_benchmark --seed 42 --count 200 --budget 30

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache htmlcov site dist build
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
