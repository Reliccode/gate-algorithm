from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SyntheticCandidate:
    id: str
    latent_quality: float
    feasible: bool
    proxy_quality: float
    proxy_uncertainty: float


def make_problem(*, seed: int, count: int = 100) -> list[SyntheticCandidate]:
    rng = random.Random(seed)
    candidates = []
    for index in range(count):
        latent = rng.random()
        feasible = rng.random() > 0.20
        noise = rng.gauss(0.0, 0.18)
        proxy = min(1.0, max(0.0, latent + noise))
        uncertainty = min(1.0, 0.15 + abs(noise))
        candidates.append(
            SyntheticCandidate(
                id=f"c-{index:04d}",
                latent_quality=latent,
                feasible=feasible,
                proxy_quality=proxy,
                proxy_uncertainty=uncertainty,
            )
        )
    return candidates
