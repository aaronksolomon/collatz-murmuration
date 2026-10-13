"""Saved-data only: distinguish each common-length class; preserve replayable cases."""

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from audit import relative_clock


def analyze(base: Path, destination: Path) -> None:
    out = base / "strict"
    packets = json.loads((out / "valid-incoming54.json").read_text())
    groups = defaultdict(list)
    for packet in packets:
        groups[(packet["seed_id"], packet["ell"])].append(packet)
    traces = defaultdict(list)
    for line in (out / "events.jsonl").read_text().splitlines():
        event = json.loads(line)
        if event["type"] == "step":
            traces[event["seed_id"]].append(event["step"])
    rows = []
    for (seed, ell), group in sorted(groups.items()):
        for first, following in zip(group, group[1:]):
            v, b = first["reset_image_phase"], following["s"]
            word = [p["e"] for p in traces[seed][v:b]]
            B, rho = 0, 0
            for e in word:
                rho = 3 * rho + 2**B
                B += e
            if 2**B * int(following["source"]) != 3 ** len(word) * int(first["reset_image"]) + rho:
                raise ValueError("same-length gap endpoint replay failed")
            clock = relative_clock(word)
            rows.append(
                {
                    "seed_id": seed,
                    "ell": ell,
                    "source_phase": first["s"],
                    "reset_phase": v,
                    "next_source_phase": b,
                    "gap": b - v,
                    "surplus": B - len(word),
                    "word": word,
                    "clock": [str(clock.numerator), str(clock.denominator)],
                }
            )
    (out / "same-length-gaps.json").write_text(json.dumps(rows, indent=2) + "\n")
    summary = json.loads((out / "diagnostic.json").read_text())
    summary["selection"] = json.loads((base / "selection/summary.json").read_text())
    summary["incoming54_ell_counts"] = dict(sorted(Counter(p["ell"] for p in packets).items()))
    summary["same_length_incoming54_pairs"] = {
        str(ell): {
            "pairs": sum(r["ell"] == ell for r in rows),
            "positive_gap_pairs": sum(r["ell"] == ell and r["gap"] > 0 for r in rows),
            "max_gap": max([r["gap"] for r in rows if r["ell"] == ell], default=None),
        }
        for ell in sorted({p["ell"] for p in packets})
    }
    # Preserve two mixed-pool positive gaps, a longest trajectory, and a
    # same-length non-touching pair. Complete finite exponents regenerate all edges.
    selected = ["P0108", "P0149", "P0112"]
    positive = [r for r in rows if r["gap"] > 0]
    if positive:
        selected.append(max(positive, key=lambda r: r["gap"])["seed_id"])
    manifest = json.loads((base / "selection/manifest.json").read_text())
    failures = {r["seed_id"]: r for r in json.loads((out / "summary.json").read_text())["first_failures"]}
    cases = []
    for seed_id in dict.fromkeys(selected):
        seed = next(s for s in manifest["seeds"] if s["seed_id"] == seed_id)
        cases.append(
            {
                "seed_id": seed_id,
                "root": seed["root"],
                "shift": seed["shift"],
                "exponents": [r["e"] for r in traces[seed_id]],
                "first_failure": failures[seed_id],
                "same_length_positive_gaps": [r for r in rows if r["seed_id"] == seed_id and r["gap"] > 0],
            }
        )
    destination.mkdir(exist_ok=True)
    (destination / "results.json").write_text(json.dumps(summary, indent=2) + "\n")
    (destination / "witnesses.json").write_text(json.dumps(cases, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    analyze(Path(sys.argv[1]), Path(sys.argv[2]))
