"""Compare saved published outputs and replays; this runs no mathematical search."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_BLOBS = {
    "long_orbits.py": "29a3b69ecbc7b5cd14b0e2afa7a742bf2d16a7ea",
    "census.c": "b939e3125e7901e229bc4b1ffbaa1acb88256956",
    "verify_cycles.py": "eb1b7e43054961743760ac40cb5d9c955bf7a4ea",
    "out-run2.txt": "2edc7408fa685ac889e0b2e2358fe43a3e13d7db",
    "original-run3.txt": "8c5be6d01cf6d78564257819feb36ab01186ebf5",
    "original-run6.txt": "5ac2a2ffe885896b86e5f099e96cd3aa8dd3fe26",
    "original-run7.txt": "7a347524d0cf4873eea85dea7e41610025b43fc4",
}


def git_blob(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def main() -> None:
    sources = {}
    for name, expected in EXPECTED_BLOBS.items():
        actual = git_blob((ROOT / name).read_bytes())
        sources[name] = {"git_blob": actual, "matches_published": actual == expected}
        if actual != expected:
            raise ValueError(f"Published-source mismatch: {name}")
    comparisons = {}
    for number in (3, 6, 7):
        old = (ROOT / f"original-run{number}.txt").read_bytes()
        new = (ROOT / f"replay-run{number}.txt").read_bytes()
        if number == 7:
            old_normalized = re.sub(rb"elapsed=\d+s", b"elapsed=<wall-time>", old)
            new_normalized = re.sub(rb"elapsed=\d+s", b"elapsed=<wall-time>", new)
        else:
            old_normalized, new_normalized = old, new
        events = [json.loads(line) for line in
                  (ROOT / f"monitor-run{number}.jsonl").read_text().splitlines()]
        end = events[-1]
        if end["event"] != "end" or end["returncode"] != 0:
            raise ValueError(f"Replay did not complete successfully: {number}")
        if old_normalized != new_normalized:
            raise ValueError(f"Replay mismatch: {number}")
        comparisons[f"run{number}"] = {
            "byte_equal": old == new,
            "equal_under_declared_comparison": True,
            "ignored_field": "elapsed wall time only" if number == 7 else None,
            "output_git_blob": git_blob(new),
            "output_sha256": hashlib.sha256(new).hexdigest(),
            "output_bytes": len(new),
            "returncode": end["returncode"],
            "elapsed_seconds": end["elapsed_seconds"],
        }
    run3 = (ROOT / "replay-run3.txt").read_text()
    run7 = (ROOT / "replay-run7.txt").read_text().splitlines()[-1]
    receipt = {
        "scope": "Saved-data verification only; unchanged published TIBER1 Runs 3, 6 and 7.",
        "source_commit": "0ce9f164239a848c779401f98641cb32b5d909e7",
        "source_files": sources,
        "comparisons": comparisons,
        "run3_outcomes": dict(sorted(Counter(re.findall(r"outcome=(\w+)", run3)).items())),
        "run7_final_line": run7,
        "limitations": [
            "No new census or mathematical algorithm.",
            "Run 6 verifies listed cycles, not census exhaustiveness or statistical claims.",
            "A nonreturn prefix is a finite period bound, not a divergence proof.",
            "Carry-free polynomial model only; no integer-cycle exclusion."
        ],
    }
    text = json.dumps(receipt, indent=2, ensure_ascii=False) + "\n"
    (ROOT / "replay-comparison.json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()

