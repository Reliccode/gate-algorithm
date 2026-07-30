# GATE: Cost-Aware Evaluation Routing for Expensive Constrained Optimization

## Abstract

Many optimization systems assume that evaluating a candidate is a single homogeneous operation. Real engineering workflows instead use heterogeneous evaluators with different costs, fidelities, dependencies, failure modes, and uncertainty. GATE models this as an inspectable allocation problem. It combines a tri-state constraint kernel, evaluator dependency DAG, reliability-aware routing policy, and append-only audit layer. This document specifies the architecture, exposes the current assumptions, and defines an empirical program for evaluating compute efficiency, solution quality, and elite-candidate retention.

## 1. Motivation

Expensive evaluation creates a resource-allocation problem inside the optimization loop. Uniform evaluation wastes compute; aggressive early rejection may remove rare high-value candidates; opaque learned routers complicate diagnosis and governance.

## 2. Problem formulation

Define candidates, evaluator graph, observations, budget, admissible actions, policy, stopping condition, and target metrics.

## 3. Constraint kernel

Specify verdict semantics, approximation classes, margins, confidence, and diagnostics.

## 4. Evaluator DAG

Specify dependency, cost, reliability, execution outcome, caching, and failure semantics.

## 5. Allocation policy

Specify utility-per-cost routing, reliability adjustment, elite protection, and policy interfaces.

## 6. Audit and replay

Specify event schema, provenance, determinism boundaries, and replay requirements.

## 7. Benchmark methodology

Compare against uniform, random, proxy-only, pruning, successive-halving, and relevant Bayesian or multi-fidelity baselines under equal cost budgets.

## 8. Limitations

Separate conceptual architecture from theoretical guarantees and production-scale validation.

## 9. Research roadmap

Add real workloads, ablations, calibration studies, distributed scheduling, and formal analysis.
