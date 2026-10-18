#!/usr/bin/env python3
"""FR05 BIRCH5/01: bounded exact-cylinder probe for Q=3 final-tail words."""
from __future__ import annotations

import json

LOW = (1 << 71) + 1
HIGH = (1 << 85) + (1 << 45) - 1


def numerator(word: list[int]) -> int:
    length = len(word)
    prefix = 0
    total = 0
    for j, exponent in enumerate(word):
        total += pow(3, length - 1 - j) * (1 << prefix)
        prefix += exponent
    return total


def candidate_sources(word: list[int]) -> list[int]:
    length = len(word)
    exponent_sum = sum(word)
    modulus = 1 << (exponent_sum + 2)
    n = numerator(word)
    residue = ((3 << exponent_sum) - n) * pow(pow(3, length), -1, modulus)
    residue %= modulus
    first = LOW + (residue - LOW) % modulus
    return list(range(first, HIGH + 1, modulus))


def simulate(source: int, word: list[int]) -> bool:
    x = source
    if x <= 0 or x % 2 != 1:
        return False
    for exponent in word:
        y = 3 * x + 1
        if y % (1 << exponent) != 0:
            return False
        x = y >> exponent
        if x % 2 != 1 or x <= 0:
            return False
    return x % 4 == 3


def main() -> None:
    by_length: dict[str, dict[str, int]] = {}
    examples: list[dict[str, int]] = []
    total_templates = total_inputs = templates_with_inputs = 0
    for ell in range(27, 45):
        n_templates = n_nonempty = n_inputs = 0
        for r in range(1, 48):
            if r + ell < 47 or 2 * ell + 5 * 3 > 3 * r + 29:
                continue
            word = [1] * r + [2] * (ell - 1) + [5]
            sources = candidate_sources(word)
            if not all(simulate(source, word) for source in sources):
                raise AssertionError((ell, r, "modular/exact cylinder mismatch"))
            n_templates += 1
            n_nonempty += bool(sources)
            n_inputs += len(sources)
            if sources and len(examples) < 10:
                examples.append({"ell": ell, "r": r, "source": sources[0],
                                 "inputs_for_template": len(sources),
                                 "exponent_sum": sum(word)})
        by_length[str(ell)] = {"templates": n_templates,
                                "nonempty_templates": n_nonempty,
                                "source_inputs": n_inputs}
        total_templates += n_templates
        total_inputs += n_inputs
        templates_with_inputs += n_nonempty
    print(json.dumps({"scope": "Q=3, all surplus in last tail exponent",
                      "source_low": LOW, "source_high": HIGH,
                      "templates": total_templates,
                      "nonempty_templates": templates_with_inputs,
                      "candidate_sources": total_inputs,
                      "by_length": by_length, "examples": examples},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
