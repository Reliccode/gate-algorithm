from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass

from .models import CandidateState, RouteDecision


@dataclass(frozen=True, slots=True)
class PolicyWeights:
    gain: float = 1.0
    uncertainty: float = 0.35
    elite_protection: float = 0.75
    reliability: float = 0.50
    cost: float = 1.0


class AllocationPolicy:
    """Transparent reference policy; replaceable by learned or domain-specific policies."""

    def __init__(self, weights: PolicyWeights | None = None) -> None:
        self._weights = weights or PolicyWeights()

    def score(self, state: CandidateState) -> RouteDecision:
        information_value = (
            self._weights.gain * state.predicted_gain
            + self._weights.uncertainty * state.uncertainty
            + self._weights.elite_protection * state.elite_probability
        )
        reliability_factor = (
            1.0 - self._weights.reliability
            + self._weights.reliability * state.evaluator_reliability
        )
        adjusted_value = information_value * reliability_factor
        score = adjusted_value / (state.estimated_cost ** self._weights.cost)

        return RouteDecision(
            candidate_id=state.candidate_id,
            evaluator_id=state.evaluator_id,
            score=score,
            estimated_cost=state.estimated_cost,
            rationale={
                "predicted_gain": state.predicted_gain,
                "uncertainty": state.uncertainty,
                "elite_probability": state.elite_probability,
                "evaluator_reliability": state.evaluator_reliability,
                "information_value": information_value,
                "adjusted_value": adjusted_value,
            },
        )

    def select(
        self,
        states: Iterable[CandidateState],
        *,
        budget: float,
        limit: int = 1,
    ) -> tuple[RouteDecision, ...]:
        if budget < 0:
            raise ValueError("budget cannot be negative")
        if limit <= 0:
            raise ValueError("limit must be positive")

        ranked = sorted(
            (self.score(state) for state in states if state.estimated_cost <= budget),
            key=lambda decision: (-decision.score, decision.candidate_id, decision.evaluator_id),
        )

        selected: list[RouteDecision] = []
        remaining = budget
        for decision in ranked:
            if len(selected) >= limit:
                break
            if decision.estimated_cost <= remaining:
                selected.append(decision)
                remaining -= decision.estimated_cost
        return tuple(selected)
