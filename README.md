# GATE Algorithm

**A cost-aware, constraint-aware evaluation controller for expensive multi-stage optimization.**

> **Research status:** active design and reference implementation. The repository separates implemented behavior, experimental hypotheses, and future claims so that readers can distinguish evidence from intent.

GATE addresses a recurring systems problem: when evaluating a candidate is expensive, heterogeneous, and staged, **which candidate should receive which evaluation next—and why?**

Instead of treating optimization as a single objective-function call, GATE models evaluation as an inspectable decision system composed of:

1. a **constraint kernel** that classifies candidates as `PASS`, `REJECT`, or `UNCERTAIN`;
2. an **evaluator DAG** that represents dependency, cost, reliability, and information flow across evaluation stages;
3. a **reliability-aware allocation policy** that routes limited compute toward the most decision-relevant evaluations;
4. an **audit ledger** that records every routing decision, outcome, approximation, and failure;
5. a **benchmarking layer** that measures quality, cost, latency, and elite-candidate retention.

## Why this repository exists

This is not only a package. It is the canonical technical record for GATE:

- **Conceptual specification** — definitions, assumptions, invariants, and failure modes.
- **Reference implementation** — small, typed, inspectable components rather than an opaque monolith.
- **Executable examples** — from a minimal constraint decision to a multi-stage routing loop.
- **Reproducible experiments** — versioned configurations, seeded runs, and machine-readable outputs.
- **Benchmark suite** — baselines, synthetic problems, and metrics such as `EliteMiss@k`.
- **Engineering record** — architecture decisions, roadmap, governance, contribution rules, and security policy.

## Core question

For candidate \(x\), evaluator \(v\), estimated utility \(u_v(x)\), cost \(c_v\), reliability \(r_v\), and remaining budget \(B\), GATE seeks an allocation policy that repeatedly chooses the next evaluation:

\[
(x^*, v^*) = \arg\max_{(x,v) \in \mathcal{A}_t}
\frac{\operatorname{DecisionValue}(x,v) \cdot r_v}{c_v}
\]

subject to evaluator dependencies, hard constraints, uncertainty, and budget. The exact utility estimator is intentionally pluggable; GATE defines the controller contract and the observability required to evaluate it.

## Architecture

```mermaid
flowchart LR
    C[Candidate pool] --> K[Constraint kernel]
    K -->|REJECT| R[Reject + diagnostics]
    K -->|PASS / UNCERTAIN| S[Candidate state]
    S --> P[Allocation policy]
    D[Evaluator DAG] --> P
    B[Budget + objectives] --> P
    P --> E[Selected evaluation]
    E --> O[Outcome + uncertainty]
    O --> S
    O --> A[Append-only audit ledger]
    S --> M[Metrics and stopping rules]
    M --> P
```

## Repository map

| Path | Purpose |
|---|---|
| `src/gate/` | Typed reference implementation of the kernel, DAG, policy, controller, and audit ledger |
| `docs/concepts/` | In-depth explanation of the algorithmic components |
| `docs/architecture/` | System boundaries, data contracts, and architecture decisions |
| `docs/research/` | Assumptions, claims/non-claims, related work, and reproducibility protocol |
| `paper/` | Long-form whitepaper source and publication roadmap |
| `examples/` | Small runnable integrations |
| `experiments/` | Versioned experiment configurations and output location |
| `benchmarks/` | Synthetic problems, baselines, and benchmark runner |
| `tests/` | Unit tests for behavioral invariants |

## Quick start

```bash
git clone <YOUR_REPOSITORY_URL>
cd gate-algorithm
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -m pip install -e ".[dev]"
pytest
python examples/minimal.py
python -m gate demo
```

## Minimal example

```python
from gate.constraints import CallableConstraint, ConstraintKernel
from gate.models import ApproximationClass, Candidate, ConstraintObservation

candidate = Candidate(id="design-001", parameters={"span": 18.0, "depth": 0.8})

kernel = ConstraintKernel([
    CallableConstraint(
        name="max_span",
        hard=True,
        evaluate_fn=lambda c: ConstraintObservation(
            name="max_span",
            margin=20.0 - float(c.parameters["span"]),
            hard=True,
            approximation=ApproximationClass.EXACT,
            confidence=1.0,
            diagnostics={"limit": 20.0},
        ),
    )
])

print(kernel.evaluate(candidate))
```

## What is implemented

- tri-state constraint decisions with hard/soft violations;
- explicit approximation classes and confidence;
- evaluator-DAG validation and topological ordering;
- a transparent cost/reliability/uncertainty routing policy;
- append-only JSONL audit records;
- a small controller surface and deterministic demo;
- tests for core invariants.

## What remains research work

- calibration of decision-value estimators on real expensive-evaluation workloads;
- theoretical regret or convergence guarantees under heterogeneous evaluator reliability;
- domain-specific elite-protection policies;
- large-scale distributed scheduling and fault tolerance;
- empirical comparison across architecture, simulation, ML, and engineering-design workloads.

See [`docs/research/claims-and-non-claims.md`](docs/research/claims-and-non-claims.md).

## Evaluation metrics

GATE should be evaluated as a **decision system**, not only by final objective value:

- total evaluation cost and wall-clock latency;
- feasible hypervolume or best-achieved objective;
- hypervolume velocity per unit cost;
- constraint classification accuracy;
- uncertainty calibration;
- evaluator utilization and queueing delay;
- `EliteMiss@k`: promising candidates incorrectly eliminated before deep evaluation;
- audit completeness and replayability.

## Documentation

Run locally:

```bash
python -m pip install -e ".[docs]"
mkdocs serve
```

Start with:

- [Conceptual overview](docs/concepts/overview.md)
- [Constraint kernel](docs/concepts/constraint-kernel.md)
- [Evaluator DAG](docs/concepts/evaluator-dag.md)
- [Allocation policy](docs/concepts/allocation.md)
- [Metrics](docs/concepts/metrics.md)
- [Claims and non-claims](docs/research/claims-and-non-claims.md)
- [Reproducibility protocol](docs/research/reproducibility.md)

## Research and engineering principles

1. **Inspectability over cleverness.** Every route must have a machine-readable reason.
2. **Uncertainty is a first-class outcome.** Unknown is not silently coerced into pass or reject.
3. **Cost is part of correctness.** A decision policy that ignores compute and latency is incomplete.
4. **Reliability is explicit.** Approximate evaluators declare confidence and approximation class.
5. **Claims follow evidence.** Benchmarks and artifacts must support public performance claims.
6. **Reproducibility is designed in.** Seeds, configurations, versions, and outputs are recorded.

## Citation

A `CITATION.cff` file is included. Update the release DOI and publication fields when the preprint or archival paper is available.

## License

No open-source license has been selected yet. Until a license is added, copyright remains with the author and reuse requires permission. See [`LICENSE.md`](LICENSE.md).
