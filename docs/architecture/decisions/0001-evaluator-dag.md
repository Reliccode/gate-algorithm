# ADR-0001: Represent evaluation dependencies as a DAG

- **Status:** accepted
- **Date:** 2026-07-30

## Context

Evaluators may require outputs from cheaper or lower-fidelity stages. A flat evaluator registry cannot express admissibility or detect cycles.

## Decision

Represent evaluator dependencies as a directed acyclic graph with explicit node cost and reliability metadata.

## Consequences

- invalid cycles fail before execution;
- admissible actions are deterministic from completed nodes;
- caching and provenance have natural boundaries;
- dynamic loops must be represented at the controller level rather than as graph cycles.
