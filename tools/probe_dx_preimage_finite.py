"""Exact finite forward-barrier survivor forests under a universal preimage library."""

from __future__ import annotations

import argparse
import json
import time
from collections import Counter
from pathlib import Path

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_preimage_cover import TernaryCover, load_cover
from tools.probe_dx_survivor_tails import LARGE_ROW


def lower_survives(root: int, depth: int, n: int, u: int) -> bool:
    if root < 1 or depth < 0 or not 0 < u < n:
        raise ValueError("invalid lower-barrier domain")
    q = 0
    for b in range(1, depth + 1):
        bit = root & 1
        q += bit
        root = (3 * root + 1) // 2 if bit else root // 2
        if n * q < u * b:
            return False
    return True


def forest_panel(
    n: int, u: int, depth: int, covers: dict[int, TernaryCover], output: Stream, accepted, deadline: float
) -> list[dict]:
    representatives: dict[int, dict[int, int]] = {h: {} for h in covers}
    parents_count = Counter()
    residue_count = Counter()
    primitive_residues = {h: Counter() for h in covers}
    attempts = 0
    status = "complete"
    for root in range(3, 1 << depth, 4):
        if time.monotonic() >= deadline:
            status = "time_cap"
            break
        attempts += 1
        if lower_survives(root, depth, n, u):
            accepted.write(json.dumps(dict(n=n, u=u, depth=depth, root=root, attempt=attempts)) + "\n")
            accepted.flush()
            residue_count[root % 3] += 1
            for h, cover in covers.items():
                mapping = cover.lookup(root)
                ancestor = mapping.ancestor(root) if mapping else None
                if ancestor is not None:
                    if ancestor not in representatives[h]:
                        raise ArithmeticError("smaller-ancestor survivor closure failed; input persisted")
                    representative = representatives[h][ancestor]
                    parents_count[h] += 1
                else:
                    representative = root
                    primitive_residues[h][root % 3] += 1
                representatives[h][root] = representative
                output.emit(
                    dict(
                        n=n,
                        u=u,
                        depth=depth,
                        cutoff=h,
                        root=root,
                        root_mod3=root % 3,
                        ancestor=ancestor or 0,
                        representative=representative,
                        word=mapping.word if mapping else "",
                    )
                )
        if attempts % 1024 == 0:
            output.event("progress", n=n, u=u, depth=depth, attempts=attempts, survivors=sum(residue_count.values()))
    summaries = []
    for h, forest in representatives.items():
        fibers = Counter(forest.values())
        target_reps = {rep for root, rep in forest.items() if root % 3}
        summaries.append(
            dict(
                n=n,
                u=u,
                depth=depth,
                cutoff=h,
                status=status,
                attempts=attempts,
                survivors=len(forest),
                survivor_residues=dict(residue_count),
                covered=parents_count[h],
                primitives=len(fibers),
                primitive_residues=dict(primitive_residues[h]),
                max_fiber=max(fibers.values(), default=0),
                unit_targets=sum(root % 3 != 0 for root in forest),
                unit_target_representatives=len(target_reps),
                target_representative_residues=dict(Counter(rep % 3 for rep in target_reps)),
            )
        )
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = Stream(args.output, {"schema": "dx-preimage-finite-v1", "seconds": 180})
    status = "complete"
    try:
        catalog = Path("working_data/direct_exclusion/DX-P0-01/antichains.csv")
        covers = {h: load_cover(catalog, h) for h in (4, 8, 12, 16, 20, 24)}
        with (
            (args.output / "accepted.jsonl").open("x") as accepted,
            (args.output / "summary.jsonl").open("x") as summary,
        ):
            for n, u in ((5, 3), (100, 63), LARGE_ROW):
                for depth in (12, 16, 20):
                    rows = forest_panel(n, u, depth, covers, output, accepted, output.start + 180)
                    for row in rows:
                        summary.write(json.dumps(row) + "\n")
                        summary.flush()
                        output.event("panel_done", **row)
                    if rows[0]["status"] != "complete":
                        status = rows[0]["status"]
                        return
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
