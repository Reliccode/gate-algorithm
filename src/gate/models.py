from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class Verdict(StrEnum):
    PASS = "PASS"
    REJECT = "REJECT"
    UNCERTAIN = "UNCERTAIN"


class ApproximationClass(StrEnum):
    EXACT = "EXACT"
    CONSERVATIVE = "CONSERVATIVE"
    HEURISTIC = "HEURISTIC"
    UNRESOLVED = "UNRESOLVED"


@dataclass(frozen=True, slots=True)
class Candidate:
    id: str
    parameters: Mapping[str, Any]
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class ConstraintObservation:
    """A non-negative margin is feasible; a negative margin is a violation."""

    name: str
    margin: float
    hard: bool
    approximation: ApproximationClass
    confidence: float
    diagnostics: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")


@dataclass(frozen=True, slots=True)
class ConstraintDecision:
    candidate_id: str
    verdict: Verdict
    worst_margin: float | None
    hard_violations: tuple[str, ...]
    soft_violations: tuple[str, ...]
    unresolved: tuple[str, ...]
    observations: tuple[ConstraintObservation, ...]


@dataclass(frozen=True, slots=True)
class EvaluationOutcome:
    candidate_id: str
    evaluator_id: str
    value: float | None
    uncertainty: float
    cost: float
    latency_seconds: float
    reliability: float
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class CandidateState:
    candidate_id: str
    evaluator_id: str
    predicted_gain: float
    uncertainty: float
    elite_probability: float
    estimated_cost: float
    evaluator_reliability: float
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        for name in ("uncertainty", "elite_probability", "evaluator_reliability"):
            value = float(getattr(self, name))
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must be between 0 and 1")
        if self.estimated_cost <= 0:
            raise ValueError("estimated_cost must be positive")


@dataclass(frozen=True, slots=True)
class RouteDecision:
    candidate_id: str
    evaluator_id: str
    score: float
    estimated_cost: float
    rationale: Mapping[str, float]
