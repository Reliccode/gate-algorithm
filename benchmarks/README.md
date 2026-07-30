# Benchmark suite

The benchmark layer tests GATE as a routing policy rather than as a standalone optimizer.

## Current synthetic benchmark

The initial benchmark generates candidates with a latent quality, feasibility label, noisy proxy estimate, and proxy uncertainty. It compares:

- random allocation;
- proxy-only ranking;
- the transparent GATE reference score.

```bash
python -m benchmarks.run_benchmark --seed 42 --count 200 --budget 30 \
  --output experiments/results/synthetic-seed-42.json
```

The synthetic benchmark is a harness test, not evidence of superiority. Publish performance claims only after adding domain-realistic workloads, repeated seeds, confidence intervals, ablations, and compute-normalized comparisons.

## Required benchmark families

1. cheap exact constraints + expensive simulation;
2. noisy multi-fidelity evaluators;
3. delayed and failed evaluations;
4. multi-objective constrained optimization;
5. adversarial elite-miss scenarios;
6. non-stationary evaluator reliability.
