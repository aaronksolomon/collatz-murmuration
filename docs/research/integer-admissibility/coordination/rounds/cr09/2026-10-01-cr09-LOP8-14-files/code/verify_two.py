"""Independent word-numerator validation of saved two-excursion types."""

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

U, Z = 137_528_045_312, 80_448_749_305
INPUT_HASH = "0a8bda5921f5c74b1b16b312a94a6940f6c7a52dabc927878a1dae664a1d9ab4"


def require(condition: bool, label: str) -> None:
    if not condition:
        raise ValueError(label)


def word_admits(root: int, a1: int, h1: int, a2: int, h2: int) -> bool:
    word = [1] * (a2 - 1) + [h2 + 1] + [1] * (a1 - 1) + [h1 + 1]
    constant = power = 0
    for valuation in word:
        constant = 3 * constant + (1 << power)
        power += valuation
    return ((1 << power) * root - constant) % pow(3, len(word)) == 0


def expected_row(old: dict) -> dict:
    root = old["root"]
    if old["status"] == "rejected":
        return {"root": root, "status": "prior_rejected", "tested": 0, "failures": {}, "types": []}
    failures: Counter[str] = Counter()
    found = []
    tested = 0
    for previous in old["types"]:
        a1, h1 = previous["a"], previous["h_minus"]
        for a2 in range(1, 11 - a1):
            for h2 in (1, 2, 3):
                tested += 1
                height = h1 + h2 - (-(-(a1 + a2) * Z // U))
                if height < 0:
                    failures["canonical_suffix_height"] += 1
                elif not word_admits(root, a1, h1, a2, h2):
                    failures["composed_ternary_cylinder"] += 1
                else:
                    found.append({
                        "a1": a1, "h1": h1, "a2": a2, "h2": h2,
                        "k": previous["k"], "h_plus": previous["h_plus"],
                        "nearest_height": h1 - (-(-a1 * Z // U)),
                        "outer_height": height, "ternary_modulus": pow(3, a1 + a2),
                    })
    require(bool(found) == (root % 9 != 8), "independent mod-nine lemma")
    return {"root": root, "status": "local_survivor" if found else "newly_rejected",
            "tested": tested, "failures": dict(failures), "types": found}


def verify(source: Path, folder: Path) -> dict:
    raw = source.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == INPUT_HASH, "input identity")
    old = [json.loads(line) for line in raw.splitlines()]
    rows = [json.loads(line) for line in (folder / "roots.jsonl").read_text().splitlines()]
    require(len(old) == len(rows) == 64 and 6 * U // Z == 10, "coverage and length bound")
    process = json.loads((folder / "process_status.json").read_text())
    require(process == {"status": "finished", "exit_code": 0}, "process")
    for original, row in zip(old, rows, strict=True):
        require(row == expected_row(original), f"root {row['root']}")
    summary = {
        "status": "complete", "input_sha256": INPUT_HASH, "input_roots": 64,
        "statuses": dict(Counter(row["status"] for row in rows)),
        "extension_checks": sum(row["tested"] for row in rows),
        "extended_types": sum(len(row["types"]) for row in rows),
        "max_total_run_length": 10, "neighbor_states_assigned": 0, "full_fibers_tested": 0,
    }
    require(json.loads((folder / "summary.json").read_text()) == summary, "summary")
    return {"status": "pass", "root_records_checked": 64,
            "extension_candidates_checked": summary["extension_checks"], "mod_nine_classification_checked": True}


if __name__ == "__main__":
    print(json.dumps(verify(Path(sys.argv[1]), Path(sys.argv[2])), sort_keys=True))
