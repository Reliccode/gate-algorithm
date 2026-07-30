from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass

from .audit import AuditLedger
from .models import CandidateState, RouteDecision
from .policy import AllocationPolicy


@dataclass(slots=True)
class GateController:
    policy: AllocationPolicy
    audit: AuditLedger | None = None

    def route(
        self,
        states: Iterable[CandidateState],
        *,
        budget: float,
        run_id: str,
        limit: int = 1,
    ) -> tuple[RouteDecision, ...]:
        states = tuple(states)
        decisions = self.policy.select(states, budget=budget, limit=limit)
        if self.audit is not None:
            self.audit.append(
                "routing_batch",
                {
                    "budget": budget,
                    "candidate_state_count": len(states),
                    "decisions": decisions,
                },
                run_id=run_id,
            )
        return decisions
