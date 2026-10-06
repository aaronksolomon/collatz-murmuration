"""Unrun exact discriminator for IBEX9-R2-R0; see ../run.md."""

import argparse
import itertools
import json
import time


def run(depth: int) -> None:
    start = time.monotonic()
    cases = 0
    states = 0

    def tick() -> None:
        nonlocal cases
        cases += 1
        if cases > 100_000 or time.monotonic() - start > 60:
            raise RuntimeError("Stopped at preregistered case/time bound")

    old = [(1, 0), (1, 1), (1, 2), (1, 3), (2, 3), (1, 4), (2, 4)]
    c0, c1, c2, d, e, _f, g = range(7)
    p1 = {c0, c1, c2, e, g}
    seeds = [
        (14, p1, ({c1, c2, g}, {c0, c1, c2, g}, {g})),
        (30, p1, ({c1, c2, g}, {c0, c1, c2}, set())),
        (6, p1 | {d}, ({c1, c2, d, e, g}, {c0, c1, c2, d, g}, {d, g})),
        (22, p1 | {d}, ({c1, c2, d, e, g}, {c0, c1, c2, d}, {d})),
    ]
    root_cases = {6: ("even", 2), 14: ("even", 1), 22: ("odd", 2)}
    strata = ("whole",) if depth == 5 else ("low", "high")
    modulus = 2**depth
    for stratum in strata:
        cells = old.copy()
        if depth == 6:
            cells += [(1, 5), (2, 5)]
            if stratum == "high":
                cells.append((3, 5))
        if len(cells) > 10:
            raise RuntimeError("Cell bound exceeded")
        predecessors = [
            {j for j, (b, blevel) in enumerate(cells)
             if b >= a and b - blevel >= a - level}
            for a, level in cells
        ]
        weights = [(-2**level * pow(3, a - level - 4, modulus)) % modulus
                   for a, level in cells]
        ideals = []
        for mask in range(2 ** len(cells)):
            tick()
            chosen = {j for j in range(len(cells)) if mask & (1 << j)}
            if all(predecessors[j] <= chosen for j in chosen):
                ideals.append(chosen)
        for q0, old_parent, old_filters in seeds:
            seed_states = 0
            for q in range(q0, 3 * modulus, 32):
                if q % 24 not in root_cases:
                    continue
                parity, root = root_cases[q % 24]
                targets = (2, q + 1, q + 2)
                for parent in ideals:
                    tick()
                    if parent & set(range(7)) != old_parent:
                        continue
                    choices = []
                    for old_filter, target in zip(old_filters, targets):
                        found = []
                        for child in ideals:
                            tick()
                            if not child <= parent:
                                continue
                            removed = parent - child
                            if removed & set(range(7)) != old_filter:
                                continue
                            if sum(weights[j] for j in removed) % modulus == target % modulus:
                                found.append(removed)
                        choices.append(found)
                    for filters in itertools.product(*choices):
                        tick()
                        seed_states += 1
                        states += 1
                        print(json.dumps({
                            "kind": "witness", "depth": depth, "stratum": stratum,
                            "q0": q0, "q": q, "q_modulus": 3 * modulus,
                            "beta_parity": parity, "minus_root_mod3": root,
                            "parent": [cells[j] for j in sorted(parent)],
                            "filters": [[cells[j] for j in sorted(f)] for f in filters],
                            "scope": "binary_and_root_projection_only",
                        }), flush=True)
            print(json.dumps({"kind": "seed_summary", "stratum": stratum,
                              "q0": q0, "states": seed_states}), flush=True)
    print(json.dumps({"kind": "complete", "depth": depth, "states": states,
                      "cases": cases, "wall_seconds": time.monotonic() - start}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, choices=(5, 6), required=True)
    run(parser.parse_args().depth)
