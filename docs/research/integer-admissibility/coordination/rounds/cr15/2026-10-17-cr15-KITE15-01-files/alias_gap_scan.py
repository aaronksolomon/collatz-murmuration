#!/usr/bin/env python3
"""Preregistered finite necessary-condition scan for KITE15 MSP1 aliases."""
from __future__ import annotations

import argparse
import json


def scan(max_s: int) -> dict:
    weak: list[int] = []
    strong: list[int] = []
    nearest: tuple[int, int, int] | None = None
    for s in range(1, max_s + 1):
        A = 3 ** s
        a = A.bit_length() - 1  # exactly floor(log_2 3**s)
        delta = (1 << (a + 1)) - A
        assert 0 < delta < (1 << a)
        threshold = 1 << (a - s)
        if delta < threshold:
            weak.append(s)
        # Numerators of both sides of the exact strong necessary test.
        if delta * (1 << s) * A < (1 << a) * (A - (1 << s)):
            strong.append(s)
        if nearest is None or delta * nearest[2] < nearest[1] * threshold:
            nearest = (s, delta, threshold)
    assert set(strong).issubset(weak)
    return {
        "max_s": max_s,
        "tested_s": max_s,
        "weak_candidate_count": len(weak),
        "weak_candidate_lengths": weak,
        "strong_candidate_count": len(strong),
        "strong_candidate_lengths": strong,
        "nearest_weak_ratio": {
            "s": nearest[0], "gap": str(nearest[1]),
            "weak_threshold": str(nearest[2]),
        } if nearest else None,
        "method": "exact integer arithmetic; strict inequalities"
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=4096)
    args = parser.parse_args()
    if not 1 <= args.max_s <= 4096:
        parser.error("Pre-registered range is 1 <= max-s <= 4096.")
    print(json.dumps(scan(args.max_s), sort_keys=True, indent=2))
