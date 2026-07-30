from __future__ import annotations

import argparse
import json
from pathlib import Path

from benchmarks.baselines import gate_rank, proxy_rank, random_order
from benchmarks.problems import make_problem


def evaluate(order, *, budget: int, elite_k: int = 10):
    evaluated = order[:budget]
    feasible = [candidate for candidate in evaluated if candidate.feasible]
    best = max((candidate.latent_quality for candidate in feasible), default=0.0)

    true_elite = {
        candidate.id
        for candidate in sorted(
            (c for c in order if c.feasible),
            key=lambda c: (-c.latent_quality, c.id),
        )[:elite_k]
    }
    retained = len(true_elite.intersection({candidate.id for candidate in evaluated}))
    return {
        "best_feasible_quality": best,
        "elite_miss_at_k": 1.0 - retained / max(1, len(true_elite)),
        "evaluations": len(evaluated),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--count", type=int, default=200)
    parser.add_argument("--budget", type=int, default=30)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    candidates = make_problem(seed=args.seed, count=args.count)
    results = {
        "config": vars(args) | {"output": str(args.output) if args.output else None},
        "results": {
            "random": evaluate(random_order(candidates, seed=args.seed), budget=args.budget),
            "proxy": evaluate(proxy_rank(candidates), budget=args.budget),
            "gate_reference": evaluate(gate_rank(candidates), budget=args.budget),
        },
    }
    encoded = json.dumps(results, indent=2, sort_keys=True)
    print(encoded)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
