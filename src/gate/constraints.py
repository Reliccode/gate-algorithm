from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Protocol

from .models import (
    ApproximationClass,
    Candidate,
    ConstraintDecision,
    ConstraintObservation,
    Verdict,
)


class Constraint(Protocol):
    name: str
    hard: bool

    def evaluate(self, candidate: Candidate) -> ConstraintObservation: ...


@dataclass(frozen=True, slots=True)
class CallableConstraint:
    name: str
    hard: bool
    evaluate_fn: Callable[[Candidate], ConstraintObservation]

    def evaluate(self, candidate: Candidate) -> ConstraintObservation:
        observation = self.evaluate_fn(candidate)
        if observation.name != self.name:
            raise ValueError(
                f"constraint '{self.name}' returned observation for '{observation.name}'"
            )
        if observation.hard != self.hard:
            raise ValueError(f"constraint '{self.name}' changed its hard/soft classification")
        return observation


class ConstraintKernel:
    """Deterministic tri-state classifier for a set of declared constraints."""

    def __init__(
        self,
        constraints: Sequence[Constraint],
        *,
        confidence_threshold: float = 0.80,
        uncertainty_margin: float = 0.0,
    ) -> None:
        if not 0.0 <= confidence_threshold <= 1.0:
            raise ValueError("confidence_threshold must be between 0 and 1")
        if uncertainty_margin < 0:
            raise ValueError("uncertainty_margin cannot be negative")
        names = [constraint.name for constraint in constraints]
        if len(names) != len(set(names)):
            raise ValueError("constraint names must be unique")
        self._constraints = tuple(constraints)
        self._confidence_threshold = confidence_threshold
        self._uncertainty_margin = uncertainty_margin

    def evaluate(self, candidate: Candidate) -> ConstraintDecision:
        observations = tuple(c.evaluate(candidate) for c in self._constraints)
        hard_violations: list[str] = []
        soft_violations: list[str] = []
        unresolved: list[str] = []

        for obs in observations:
            is_unresolved = (
                obs.approximation is ApproximationClass.UNRESOLVED
                or obs.confidence < self._confidence_threshold
                or (
                    self._uncertainty_margin > 0
                    and abs(obs.margin) <= self._uncertainty_margin
                )
            )
            if is_unresolved:
                unresolved.append(obs.name)
                continue

            if obs.margin < 0:
                if obs.hard and obs.approximation in {
                    ApproximationClass.EXACT,
                    ApproximationClass.CONSERVATIVE,
                }:
                    hard_violations.append(obs.name)
                elif obs.hard:
                    unresolved.append(obs.name)
                else:
                    soft_violations.append(obs.name)

        if hard_violations:
            verdict = Verdict.REJECT
        elif unresolved:
            verdict = Verdict.UNCERTAIN
        else:
            verdict = Verdict.PASS

        worst_margin = min((obs.margin for obs in observations), default=None)
        return ConstraintDecision(
            candidate_id=candidate.id,
            verdict=verdict,
            worst_margin=worst_margin,
            hard_violations=tuple(hard_violations),
            soft_violations=tuple(soft_violations),
            unresolved=tuple(unresolved),
            observations=observations,
        )
