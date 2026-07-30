# Conceptual overview

## Problem setting

Let \(X\) be a set of candidates. A candidate may require several evaluators before its feasibility and quality are known. Evaluators differ in cost, latency, fidelity, reliability, and prerequisite information.

A conventional optimization loop often hides this complexity behind a single objective call. GATE exposes it as a first-class scheduling problem.

At time \(t\), the controller maintains:

- candidate state \(s_t(x)\);
- completed and available evaluators;
- constraint evidence and uncertainty;
- remaining budget;
- objective and stopping criteria;
- an append-only history of decisions and outcomes.

The controller chooses an admissible candidate-evaluator pair, executes it, updates state, and repeats.

## Four components

### 1. Constraint kernel

A deterministic boundary around feasibility evidence. It prevents approximate or low-confidence evidence from silently becoming a hard rejection.

### 2. Evaluator DAG

A directed acyclic graph \(G=(V,E)\) where each node is an evaluator and each edge is a prerequisite relation.

### 3. Allocation policy

A replaceable policy that estimates decision value per unit cost while accounting for reliability and elite-candidate protection.

### 4. Audit layer

A complete record of inputs, routes, outcomes, approximations, failures, and state transitions.

## Controller loop

1. ingest or generate candidates;
2. run low-cost constraints;
3. classify each candidate as pass, reject, or uncertain;
4. derive admissible evaluator actions from the DAG;
5. estimate utility, cost, reliability, and elite risk;
6. select the next action under budget;
7. execute and record the outcome;
8. update candidate state and metrics;
9. stop when budget, convergence, or operational criteria are met.
