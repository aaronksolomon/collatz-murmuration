"""Compare canonical/incoming interval hulls on fixed saved SR01 prefixes.

The domain is exactly 192 saved starts, boundaries 0 through 28. No orbit
generator, floating-point arithmetic, or exhaustive word enumeration is used.
"""
from __future__ import annotations

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "2026-10-23-sr01-ONYX1-01-files" / "traces.jsonl"
EXPECTED_SHA = "1b49edac9e47d060be872e53e4ebaa696a97c238f401d011b1892a17e63df578"
N, U, HORIZON = 65, 41, 28
D = 2**N - 3**U
CAPS = [N * t // U for t in range(U + 1)]
MIN_EXPONENT = {1: 2, 2: 3, 4: 2, 5: 3, 7: 4, 8: 5}


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def eligible(m: int, e: int) -> bool:
    return (pow(2, e, 9) * (m % 9)) % 9 in (4, 7)


def root_upper(e: int) -> int:
    return sum(3 ** (40 - t) * 2 ** min(CAPS[t], 25 - e + t)
               for t in range(U))


def at_boundary(m: int, bits: str, states: list[int], j: int) -> dict:
    odd_positions = [i for i, b in enumerate(bits[:j]) if b == "1"]
    s = len(odd_positions)
    r, length, y = U - s, N - j, states[j]
    shape = (s <= U and r <= length and j <= CAPS[s]
             and all(p <= CAPS[t] for t, p in enumerate(odd_positions)))
    result = {"j": j, "s": s, "x": y, "remaining_length": length,
              "remaining_ones": r, "canonical_shape": shape}
    if not shape:
        result.update(canonical_pass=False, separate_pass=False,
                      joint_pass=False, reason="canonical shape")
        return result
    needed = 2**length * m - 3**r * y
    lo = 3**r - 2**r
    hi = sum(3 ** (40 - t) * 2 ** (CAPS[t] - j) for t in range(s, U))
    canonical = lo <= needed <= hi
    if r == 0:
        result.update(required=needed, canonical_bounds=[0, 0], bands=[],
                      canonical_pass=(needed == 0),
                      separate_pass=(needed == 0), joint_pass=(needed == 0))
        return result
    bands = []
    for e in range(2, length - r + 2):
        if not eligible(m, e):
            continue
        q = N - e
        low = 3**r - 3 * 2 ** (r - 1) + 2 ** (length - e)
        unrestricted_high = 2 ** (length - e - r + 1) * (3**r - 2**r)
        high = 2 ** (length - e) + sum(
            3 ** (40 - t) * 2 ** (min(CAPS[t], q - (40 - t)) - j)
            for t in range(s, 40))
        require(low <= high <= min(hi, unrestricted_high),
                f"stratum nesting failed at m={m}, j={j}, e={e}")
        bands.append({"e": e, "lo": low, "joint_hi": high,
                      "unrestricted_hi": unrestricted_high})
    incoming = any(b["lo"] <= needed <= b["unrestricted_hi"] for b in bands)
    joint = any(b["lo"] <= needed <= b["joint_hi"] for b in bands)
    require(not joint or canonical and incoming, "joint hull not a subset")
    result.update(required=needed, canonical_bounds=[lo, hi], bands=bands,
                  canonical_pass=canonical,
                  separate_pass=canonical and incoming, joint_pass=joint)
    return result


def main() -> None:
    raw = SOURCE.read_bytes()
    require(sha256(raw).hexdigest() == EXPECTED_SHA, "source digest differs")
    saved = [json.loads(line) for line in raw.splitlines()]
    carrier = sorted(12 * k + a for k in range(96) for a in (7, 11))
    require(sorted(row["minimum"] for row in saved) == carrier,
            "source carrier coverage differs")
    root_table = {str(e): {"upper_numerator": root_upper(e),
                          "denominator": D, "integer_floor": root_upper(e) // D}
                  for e in range(2, 6)}
    require(all(root_upper(e) > root_upper(e + 1) for e in range(2, 25)),
            "root maxima not strictly decreasing")
    c130 = [m for m in carrier if 87 <= m <= 867]
    derived = [m for m in c130 if D * m <= root_upper(MIN_EXPONENT[m % 9])]
    records = []
    checked = 0
    with (HERE / "joint-caps.jsonl").open("w") as out, (HERE / "joint-caps.log").open("w") as log:
        for row in sorted(saved, key=lambda row: row["minimum"]):
            m = row["minimum"]
            states, bits = row["states"][:29], row["bits"][:28]
            require(len(states) == 29 and len(bits) == 28 and states[0] == m,
                    "insufficient or misrooted saved prefix")
            for j, bit in enumerate(bits):
                x = states[j]
                require(x > 0 and int(bit) == (x % 2), "saved parity differs")
                nxt = (3 * x + 1) // 2 if x % 2 else x // 2
                require(states[j + 1] == nxt, "saved transition differs")
            observations = [at_boundary(m, bits, states, j) for j in range(29)]
            checked += len(observations)
            first = {}
            for method in ("canonical", "separate", "joint"):
                first[method] = next(
                    (o["j"] for o in observations if not o[method + "_pass"]), None)
                require(first[method] is not None, "unexpected interval survivor")
            require(first["joint"] <= first["separate"] <= first["canonical"],
                    "first-failure order differs from nesting")
            witness_indices = sorted(set(first.values()) | {0})
            record = {"m": m, "native_mod9": m % 9,
                      "least_incoming_exponent": MIN_EXPONENT[m % 9],
                      "in_carrier130": m in c130, "in_root_subcarrier": m in derived,
                      "first": first,
                      "witnesses": [observations[j] for j in witness_indices]}
            records.append(record)
            out.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
            out.flush()
            message = json.dumps({"m": m, "first": first}, sort_keys=True)
            log.write(message + "\n")
            log.flush()
            print(message, flush=True)
    histograms = {
        method: dict(sorted(Counter(r["first"][method] for r in records).items()))
        for method in ("canonical", "separate", "joint")}
    gains_canonical = [{"m": r["m"], **r["first"]} for r in records
                       if r["first"]["joint"] < r["first"]["canonical"]]
    gains_separate = [{"m": r["m"], **r["first"]} for r in records
                      if r["first"]["joint"] < r["first"]["separate"]]
    summary = {
        "scope": {"row": [N, U], "starts": len(records), "boundaries_per_start": 29,
                  "checked_boundaries": checked, "verified_transitions": len(records) * 28,
                  "trajectory_generation": False, "latest_used_boundary": HORIZON},
        "sha256": {"traces.jsonl": EXPECTED_SHA,
                   "joint_caps.py": sha256(Path(__file__).read_bytes()).hexdigest(),
                   "joint-caps.jsonl": sha256((HERE / "joint-caps.jsonl").read_bytes()).hexdigest()},
        "root_upper_extrema": root_table, "carrier130": c130,
        "root_subcarrier": derived, "removed_from_carrier130": sorted(set(c130) - set(derived)),
        "histograms": histograms,
        "gains_over_canonical": gains_canonical,
        "gains_over_separate_intersection": gains_separate,
        "maximum_first_rejection": {key: max(r["first"][key] for r in records)
                                    for key in ("canonical", "separate", "joint")},
        "last_joint_candidates": [r["m"] for r in records
                                 if r["first"]["joint"] == max(x["first"]["joint"] for x in records)],
        "status": "complete candidate evidence; independent validation pending"}
    (HERE / "joint-summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"complete": True, "checked_boundaries": checked,
                      "root_subcarrier_size": len(derived),
                      "removed_from_carrier130": summary["removed_from_carrier130"],
                      "gains_over_canonical": len(gains_canonical),
                      "gains_over_separate_intersection": len(gains_separate),
                      "maximum_first_rejection": summary["maximum_first_rejection"],
                      "last_joint_candidates": summary["last_joint_candidates"]}, sort_keys=True),
          flush=True)


if __name__ == "__main__":
    main()
