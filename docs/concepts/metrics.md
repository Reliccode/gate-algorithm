# Metrics

## Outcome quality

- best feasible objective;
- feasible hypervolume;
- constraint satisfaction rate;
- rank correlation with high-fidelity truth.

## Resource efficiency

- total compute cost;
- wall-clock latency;
- cost to reach a target objective;
- hypervolume velocity per unit cost;
- evaluator utilization.

## Decision safety

### EliteMiss@k

Let \(E_k\) be the true top-\(k\) feasible candidates under a trusted evaluator and \(D_t\) the candidates that remain eligible for deep evaluation at time \(t\):

\[
\operatorname{EliteMiss@k}(t) = 1 - \frac{|E_k \cap D_t|}{|E_k|}
\]

The metric exposes a policy that appears economical because it prematurely discards difficult but valuable candidates.

## Reliability and calibration

- pass/reject/uncertain confusion matrix;
- calibration error for confidence and elite probability;
- evaluator failure and timeout rates;
- disagreement between approximation classes and exact evaluation.
