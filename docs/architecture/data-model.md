# Data model

Core records are immutable dataclasses where practical.

- `Candidate`: identity, parameter map, metadata.
- `ConstraintObservation`: signed margin, hardness, approximation class, confidence, diagnostics.
- `ConstraintDecision`: tri-state verdict and all supporting observations.
- `EvaluatorNode`: cost, reliability, dependencies, metadata.
- `CandidateState`: policy-facing estimate of gain, uncertainty, elite probability, and cost.
- `RouteDecision`: selected action, score, and rationale decomposition.
- `EvaluationOutcome`: observed value, uncertainty, cost, latency, reliability, and metadata.

Schemas should remain versioned before the repository introduces long-lived persisted runs.
