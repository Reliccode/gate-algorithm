from gate.constraints import CallableConstraint, ConstraintKernel
from gate.models import ApproximationClass, Candidate, ConstraintObservation

candidate = Candidate(id="design-001", parameters={"span": 18.0})
constraint = CallableConstraint(
    name="max_span",
    hard=True,
    evaluate_fn=lambda c: ConstraintObservation(
        name="max_span",
        margin=20.0 - float(c.parameters["span"]),
        hard=True,
        approximation=ApproximationClass.EXACT,
        confidence=1.0,
        diagnostics={"limit": 20.0, "observed": c.parameters["span"]},
    ),
)

decision = ConstraintKernel([constraint]).evaluate(candidate)
print(decision)
