# Constraint kernel

The constraint kernel converts heterogeneous feasibility evidence into a stable tri-state decision.

## Verdicts

- `PASS`: no decisive hard violation and no unresolved hard evidence.
- `REJECT`: at least one hard violation is established by exact or declared-conservative evidence.
- `UNCERTAIN`: available evidence is insufficient, low-confidence, heuristic, or too close to the decision boundary.

## Observation contract

Each constraint observation records:

- signed margin, where non-negative means feasible;
- hard or soft classification;
- approximation class: exact, conservative, heuristic, or unresolved;
- confidence in \([0,1]\);
- structured diagnostics.

## Safety invariant

A heuristic violation must not become a hard rejection unless the domain explicitly promotes that heuristic and documents the consequence. This invariant protects promising candidates from opaque early elimination.

## Worst margin

`worst_margin` is retained for ranking and diagnostics, but it does not replace per-constraint evidence. Aggregating all constraints into one scalar can conceal which approximation or boundary caused the decision.
