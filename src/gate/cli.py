from __future__ import annotations

import argparse
import json
from dataclasses import asdict

from .models import CandidateState
from .policy import AllocationPolicy


def _demo() -> int:
    states = [
        CandidateState("A", "coarse-sim", 0.70, 0.40, 0.65, 1.0, 0.90),
        CandidateState("B", "coarse-sim", 0.50, 0.80, 0.80, 1.2, 0.90),
        CandidateState("C", "deep-sim", 0.95, 0.20, 0.90, 8.0, 0.99),
    ]
    decisions = AllocationPolicy().select(states, budget=2.0, limit=2)
    print(json.dumps([asdict(item) for item in decisions], indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(prog="gate")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("demo", help="Run a deterministic routing demonstration")
    args = parser.parse_args()
    if args.command == "demo":
        return _demo()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
