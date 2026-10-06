#!/usr/bin/env python3
"""Verify the portable CE-01 exceptional-head certificate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _load(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("certificate root must be an object")
    return value


def _first_witness(value: int) -> tuple[int, int, int]:
    odd_count = 0
    for step in range(1, 513):
        if value & 1:
            odd_count += 1
            value = (3 * value + 1) // 2
        else:
            value //= 2
        density = 65 * odd_count - 41 * step
        if density <= 0:
            return step, odd_count, density
    raise ValueError("root has no witness through depth 512")


def _validate_metadata(cert: dict[str, Any]) -> None:
    if cert.get("schema") != "ce01-head-cert-v1":
        raise ValueError("unsupported certificate schema")
    expected_metadata = {
        "source_claim": "CE-e",
        "modulus_power": 70,
        "root_ceiling_power": 75,
        "entrance_numerator": "5969*2^67-1568693",
        "entrance_denominator": 7153,
        "root_count": 32,
    }
    for key, expected in expected_metadata.items():
        if cert.get(key) != expected:
            raise ValueError(f"invalid {key}: {cert.get(key)!r}")


def verify(path: Path) -> tuple[int, int]:
    cert = _load(path)
    _validate_metadata(cert)

    numerator = 5969 * 2**67 - 1_568_693
    entrance, remainder = divmod(numerator, 7153)
    if remainder or not 0 < entrance < 2**70:
        raise ValueError("invalid exceptional-head entrance")

    witnesses = cert.get("witnesses")
    if not isinstance(witnesses, list) or len(witnesses) != 32:
        raise ValueError("certificate must contain 32 witnesses")

    transitions = 0
    for expected_i, record in enumerate(witnesses):
        if not isinstance(record, dict) or record.get("i") != expected_i:
            raise ValueError(f"invalid witness index at position {expected_i}")
        claimed_n = record.get("N")
        claimed_a = record.get("A_N")
        claimed_density = record.get("density")
        if not isinstance(claimed_n, int) or not isinstance(claimed_a, int):
            raise ValueError(f"noninteger witness for root {expected_i}")

        found = _first_witness(entrance + expected_i * 2**70)
        transitions += found[0]
        if found != (claimed_n, claimed_a, claimed_density):
            raise ValueError(f"root {expected_i}: computed {found}, claimed {(claimed_n, claimed_a, claimed_density)}")

    if cert.get("transition_count") != transitions:
        raise ValueError(f"transition count {transitions} != {cert.get('transition_count')}")
    return len(witnesses), transitions


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    roots, transitions = verify(args.certificate)
    print(f"PASS roots={roots} transitions={transitions}")


if __name__ == "__main__":
    main()
