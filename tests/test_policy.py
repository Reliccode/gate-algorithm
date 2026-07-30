from gate.models import CandidateState
from gate.policy import AllocationPolicy


def test_policy_respects_budget_and_prefers_value_per_cost() -> None:
    states = [
        CandidateState("cheap", "e", 0.7, 0.4, 0.7, 1.0, 0.9),
        CandidateState("expensive", "e", 0.9, 0.2, 0.9, 10.0, 0.99),
    ]
    selected = AllocationPolicy().select(states, budget=2.0)
    assert len(selected) == 1
    assert selected[0].candidate_id == "cheap"


def test_tie_break_is_deterministic() -> None:
    states = [
        CandidateState("b", "e", 0.5, 0.5, 0.5, 1.0, 1.0),
        CandidateState("a", "e", 0.5, 0.5, 0.5, 1.0, 1.0),
    ]
    assert AllocationPolicy().select(states, budget=1.0)[0].candidate_id == "a"
