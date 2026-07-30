from gate.constraints import CallableConstraint, ConstraintKernel
from gate.models import ApproximationClass, Candidate, ConstraintObservation, Verdict


def observation(name: str, margin: float, *, hard: bool = True, confidence: float = 1.0):
    return ConstraintObservation(
        name=name,
        margin=margin,
        hard=hard,
        approximation=ApproximationClass.EXACT,
        confidence=confidence,
    )


def test_exact_hard_violation_rejects() -> None:
    kernel = ConstraintKernel([
        CallableConstraint("c1", True, lambda _: observation("c1", -0.1))
    ])
    decision = kernel.evaluate(Candidate("x", {}))
    assert decision.verdict is Verdict.REJECT
    assert decision.hard_violations == ("c1",)


def test_low_confidence_is_uncertain() -> None:
    kernel = ConstraintKernel([
        CallableConstraint("c1", True, lambda _: observation("c1", 0.5, confidence=0.4))
    ])
    assert kernel.evaluate(Candidate("x", {})).verdict is Verdict.UNCERTAIN


def test_soft_violation_does_not_reject() -> None:
    kernel = ConstraintKernel([
        CallableConstraint("comfort", False, lambda _: observation("comfort", -1.0, hard=False))
    ])
    decision = kernel.evaluate(Candidate("x", {}))
    assert decision.verdict is Verdict.PASS
    assert decision.soft_violations == ("comfort",)


def test_exact_zero_margin_passes_by_default() -> None:
    kernel = ConstraintKernel([
        CallableConstraint("c1", True, lambda _: observation("c1", 0.0))
    ])
    assert kernel.evaluate(Candidate("x", {})).verdict is Verdict.PASS
