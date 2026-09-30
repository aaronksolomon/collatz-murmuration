"""Replay the tracked motif and incompatible-tail certificates without raw data."""

from __future__ import annotations

import json
from pathlib import Path

from check_trace import check, replay


def main() -> None:
    results = Path(__file__).resolve().parent.parent / "results"
    count = 0
    for name in ("motif-certificate.json", "conflict-certificate.json"):
        groups = json.loads((results / name).read_text())
        for group in groups:
            for variant in group["variants"].values():
                replay(group["word"], variant)
                count += 1
            if name == "conflict-certificate.json":
                envelope = group["synthetic_tail_envelope"]
                pins = envelope["pins"]
                for pin in pins:
                    j = pin["j"]
                    depth = max(v["nu"][j] - j for v in group["variants"].values())
                    check(depth == pin["depth"], "marginal maximum mismatch")
                    center = group["word"]["prefix_C"][j] // 3**j
                    check(center == pin["c"], "tail center mismatch")
                    check(pin["residue"] == (-center) % 3**depth, "tail residue mismatch")
                conflict = envelope["first_incompatible_pair"]
                left, right = conflict["left_pin"], conflict["right_pin"]
                modulus = 3 ** min(left["depth"], right["depth"])
                check((left["residue"] - right["residue"]) % modulus != 0, "no certified conflict")
                check(not envelope["envelope_compatible"], "conflict label mismatch")
    print(f"PASS: {count} tracked paths replayed; incompatible tail pair independently verified.")


if __name__ == "__main__":
    main()
