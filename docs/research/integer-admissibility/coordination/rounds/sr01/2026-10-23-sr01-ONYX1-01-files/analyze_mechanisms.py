"""Postprocess only the fixed saved SR01 prefix evidence; see run.md Phase B."""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
import time

BASE = Path(__file__).resolve().parent


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def main() -> None:
    started = time.monotonic()
    raw = (BASE / "traces.jsonl").read_bytes()
    rows = [json.loads(line) for line in raw.splitlines()]
    require([r["minimum"] for r in rows] ==
            [12 * k + d for k in range(96) for d in (7, 11)], "wrong carrier")
    result_rows = []
    with (BASE / "mechanisms.log").open("x", encoding="utf-8") as log:
        for index, row in enumerate(rows, 1):
            m = row["minimum"]
            states = row["states"]
            bits = row["bits"]
            first_cap = None
            odd_count = 0
            for j, current in enumerate(states):
                if j:
                    odd_count += int(bits[j - 1])
                r, v = 65 - j, 41 - odd_count
                eligible = (
                    0 <= v <= r
                    and min(states[:j + 1]) >= m
                    and len(set(states[:min(j + 1, 65)])) == min(j + 1, 65)
                )
                if eligible:
                    left = current * (3 * m + 1)**v
                    right = (2**r) * m**(v + 1)
                    if left < right and first_cap is None:
                        first_cap = {
                            "step": j, "odd_count": odd_count, "state": current,
                            "remaining": r, "missing_odds": v,
                            "left": left, "right": right,
                        }

            if m % 16 == 3:
                group, j, numerator, word = "3_mod_16", 4, 9*m + 5, "1100"
            elif m % 32 == 11:
                group, j, numerator, word = "11_mod_32", 5, 27*m + 23, "11010"
            elif m % 32 == 23:
                group, j, numerator, word = "23_mod_32", 5, 27*m + 19, "11100"
            else:
                require(m % 32 in (7, 15, 27, 31), "residue partition error")
                group, j, word = "five_step_survivor", 5, None
                coefficient, constant = {
                    7: (81, 73), 15: (81, 65), 27: (81, 85), 31: (243, 211)
                }[m % 32]
                numerator = coefficient*m + constant
            require(states[j] * 2**j == numerator, "residue affine formula")
            if word:
                require(bits[:j] == word and states[j] < m, "descent word")
            require((min(states[1:6]) >= m) == (group == "five_step_survivor"),
                    "five-step survivor equivalence")

            packed = row["first"]["product_upper"]
            if first_cap:
                require(packed is not None and packed["step"] <= first_cap["step"],
                        "packing should dominate the simple cap")
            result_rows.append({
                "minimum": m, "first_minimum_cap": first_cap,
                "first_packing_cap": packed["step"] if packed else None,
                "residue_group": group,
            })
            if index % 16 == 0:
                message = f"SAVED-DATA CHECKPOINT {index}/192; new transitions=0"
                print(message, flush=True)
                log.write(message + "\n")
                log.flush()
            require(time.monotonic() - started < 60, "time ceiling")

        hits = [r for r in result_rows if r["first_minimum_cap"]]
        strict = [r["minimum"] for r in result_rows
                  if r["first_packing_cap"] is not None and
                  (r["first_minimum_cap"] is None or
                   r["first_packing_cap"] < r["first_minimum_cap"]["step"])]
        only = [r["minimum"] for r in result_rows
                if r["first_packing_cap"] is not None
                and r["first_minimum_cap"] is None]
        combinations = {}
        for names in (("descent", "minimum_cap"),
                      ("descent", "minimum_cap", "suffix_envelope"),
                      ("descent", "product_upper", "suffix_envelope")):
            firsts = []
            for original, derived in zip(rows, result_rows):
                values = []
                for name in names:
                    witness = (derived["first_minimum_cap"] if name == "minimum_cap"
                               else original["first"][name])
                    if witness is not None:
                        values.append(witness["step"])
                firsts.append(min(values) if values else None)
            combinations["+".join(names)] = {
                "covered": sum(v is not None for v in firsts),
                "latest": max(v for v in firsts if v is not None),
                "sum_first_times": sum(v for v in firsts if v is not None),
                "latest_starts": [r["minimum"] for r, v in zip(rows, firsts)
                                  if v == max(x for x in firsts if x is not None)],
            }
        output = {
            "status": "complete", "scope": "192 saved traces only; zero new transitions",
            "trace_sha256": hashlib.sha256(raw).hexdigest(),
            "minimum_cap_hits": len(hits),
            "minimum_cap_histogram": dict(sorted(Counter(
                r["first_minimum_cap"]["step"] for r in hits).items())),
            "packing_strictly_earlier": strict,
            "packing_only_before_guard_failure": only,
            "residue_counts": dict(Counter(r["residue_group"] for r in result_rows)),
            "combinations": combinations,
            "rows": result_rows,
        }
        with (BASE / "mechanisms.json").open("x", encoding="utf-8") as handle:
            json.dump(output, handle, indent=2, sort_keys=True)
            handle.write("\n")
        summary = {k: v for k, v in output.items() if k != "rows"}
        text = json.dumps(summary, sort_keys=True)
        print(text, flush=True)
        log.write(text + "\n")
        log.flush()


if __name__ == "__main__":
    main()
