from __future__ import annotations

import random

from .problems import SyntheticCandidate


def random_order(candidates: list[SyntheticCandidate], *, seed: int) -> list[SyntheticCandidate]:
    ordered = list(candidates)
    random.Random(seed).shuffle(ordered)
    return ordered


def proxy_rank(candidates: list[SyntheticCandidate]) -> list[SyntheticCandidate]:
    return sorted(candidates, key=lambda c: (-c.proxy_quality, c.id))


def gate_rank(candidates: list[SyntheticCandidate]) -> list[SyntheticCandidate]:
    def score(candidate: SyntheticCandidate) -> float:
        elite_protection = candidate.proxy_quality
        information_value = candidate.proxy_quality + 0.35 * candidate.proxy_uncertainty
        return information_value + 0.75 * elite_protection

    return sorted(candidates, key=lambda c: (-score(c), c.id))
