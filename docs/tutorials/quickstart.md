# Quickstart

```bash
python -m pip install -e ".[dev]"
pytest
python examples/minimal.py
python examples/routing_demo.py
python -m benchmarks.run_benchmark --seed 42 --budget 30
```

Read the output together with the source. The reference policy is deliberately simple so that every score component can be inspected and replaced.
