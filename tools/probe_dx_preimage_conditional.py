"""Audit universal ancestry on saved actual forward-barrier survivor panels."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from pathlib import Path

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_preimage_cover import TernaryCover, load_cover
from tools.probe_dx_survivor_tails import LARGE_ROW, trace_root


def descend(root: int, cover: TernaryCover, cap: int = 512) -> tuple[int, list[dict], bool]:
    chain = []
    value = root
    for _ in range(cap):
        mapping = cover.lookup(value)
        if mapping is None:
            return value, chain, True
        parent = mapping.ancestor(value)
        if parent is None or parent % 4 != 3:
            raise ArithmeticError("ancestry map failed its entrance domain")
        replay = parent
        for bit in mapping.word:
            if replay % 2 != int(bit):
                raise ArithmeticError("ancestry parity mismatch")
            replay = (3 * replay + 1) // 2 if bit == "1" else replay // 2
        if replay != value:
            raise ArithmeticError("ancestry endpoint mismatch")
        chain.append(dict(target=value, parent=parent, word=mapping.word, weight=mapping.weight))
        value = parent
    return value, chain, cover.lookup(value) is None


def main() -> None:  # noqa: C901 -- explicit panel, ancestry-cap and unresolved-certificate branches
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = Stream(args.output, {"schema": "dx-preimage-conditional-v1", "seconds": 180, "chain_cap": 512})
    status = "complete"
    try:
        catalog = Path("working_data/direct_exclusion/DX-P0-01/antichains.csv")
        covers = {h: load_cover(catalog, h) for h in (4, 8, 12, 16, 20, 24)}
        with (
            (args.output / "accepted.jsonl").open("x") as accepted,
            (args.output / "chains.jsonl").open("x") as chains,
            (args.output / "representatives.jsonl").open("x") as reps,
            (args.output / "summary.jsonl").open("x") as summary,
        ):
            for panel in ("DX-H1-01", "DX-H2-01", "DX-H4-01"):
                seen = set()
                representatives = {}
                target_reps = set()
                counts = Counter()
                covered = Counter()
                unit_covered = Counter()
                primitive_mod3 = Counter()
                max_chain = max_length = max_failure = 0
                with (Path("working_data/direct_exclusion") / panel / "rows.csv").open() as source:
                    for record in csv.DictReader(source):
                        if time.monotonic() - output.start >= 180:
                            status = "time_cap"
                            break
                        counts["inputs"] += 1
                        root = int(record["root"])
                        if root in seen:
                            counts["duplicates"] += 1
                            continue
                        seen.add(root)
                        accepted.write(
                            json.dumps(dict(panel=panel, root=root, input_index=counts["inputs"] - 1)) + "\n"
                        )
                        accepted.flush()
                        counts["unique"] += 1
                        counts["unit_targets"] += root % 3 != 0
                        memberships = {h: cover.lookup(root) is not None for h, cover in covers.items()}
                        for h, member in memberships.items():
                            covered[h] += member
                            unit_covered[h] += member and root % 3 != 0
                        if not memberships[24]:
                            primitive_mod3[root % 3] += 1
                        representative, chain, complete = descend(root, covers[24])
                        length = sum(len(link["word"]) for link in chain)
                        chains.write(
                            json.dumps(
                                dict(
                                    panel=panel,
                                    root=root,
                                    representative=representative,
                                    complete=complete,
                                    chain=chain,
                                )
                            )
                            + "\n"
                        )
                        chains.flush()
                        counts["chain_caps"] += not complete
                        if representative not in representatives:
                            trajectory = trace_root(*LARGE_ROW, representative, 1000)
                            reps.write(json.dumps(dict(panel=panel, **trajectory)) + "\n")
                            reps.flush()
                            if trajectory["initial_state"] is None:
                                raise ArithmeticError("representative lost inherited 75-bit legality")
                            representatives[representative] = trajectory["first_failure"]
                        failure = representatives[representative]
                        original_failure = int(record["first_failure"])
                        if failure and failure < length + original_failure:
                            raise ArithmeticError("ancestral failure-transfer inequality failed")
                        counts["unresolved_inputs"] += failure == 0
                        counts["target_steps"] += original_failure
                        counts["representative_steps_with_repeats"] += failure or 1000
                        if root % 3:
                            target_reps.add(representative)
                        max_chain = max(max_chain, len(chain))
                        max_length = max(max_length, length)
                        max_failure = max(max_failure, failure)
                        output.emit(
                            dict(
                                panel=panel,
                                root=root,
                                root_mod3=root % 3,
                                covered=json.dumps(memberships),
                                representative=representative,
                                representative_mod3=representative % 3,
                                primitive=complete,
                                links=len(chain),
                                ancestry_length=length,
                                original_failure=original_failure,
                                representative_failure=failure,
                            )
                        )
                        if counts["unique"] % 256 == 0:
                            output.event(
                                "progress", panel=panel, covered=dict(covered), max_failure=max_failure, **dict(counts)
                            )
                row = dict(
                    panel=panel,
                    status=status,
                    counts=dict(counts),
                    covered=dict(covered),
                    unit_covered=dict(unit_covered),
                    primitive_mod3=dict(primitive_mod3),
                    representatives=len(representatives),
                    representative_mod3=dict(Counter(x % 3 for x in representatives)),
                    unit_target_representatives=len(target_reps),
                    unit_target_representative_mod3=dict(Counter(x % 3 for x in target_reps)),
                    unique_representative_steps=sum(f or 1000 for f in representatives.values()),
                    unresolved_representatives=sum(f == 0 for f in representatives.values()),
                    max_chain=max_chain,
                    max_length=max_length,
                    max_failure=max_failure,
                )
                summary.write(json.dumps(row) + "\n")
                summary.flush()
                output.event("panel_done", **row)
                if status != "complete":
                    break
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
