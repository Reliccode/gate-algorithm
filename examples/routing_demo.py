from dataclasses import asdict
from pathlib import Path

from gate import AllocationPolicy, AuditLedger, CandidateState
from gate.controller import GateController

states = [
    CandidateState("design-a", "medium-fidelity", 0.65, 0.35, 0.72, 3.0, 0.94),
    CandidateState("design-b", "medium-fidelity", 0.48, 0.80, 0.88, 3.0, 0.94),
    CandidateState("design-c", "high-fidelity", 0.93, 0.20, 0.95, 12.0, 0.99),
]

controller = GateController(
    policy=AllocationPolicy(),
    audit=AuditLedger(Path("experiments/results/routing-demo.jsonl")),
)
for decision in controller.route(states, budget=6.0, run_id="routing-demo", limit=2):
    print(asdict(decision))
