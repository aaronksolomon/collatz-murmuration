"""Independent validation of the frozen TOPAZ1 T7 comparison.

Read only the existing 192 saved starts and boundaries0..28. Construct extremal
FULL-word one-position lists, compare their fixed-root numerators with D*m,
then translate those numerators to the saved suffix witness coordinates.
No producer imports, trajectory generator, word enumeration, or extra row.
The checker writes no files. Its final stdout is one compact JSON receipt.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
import time
from typing import Any


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "2026-10-23-sr01-ONYX1-01-files" / "traces.jsonl"
SOURCE_SHA = "1b49edac9e47d060be872e53e4ebaa696a97c238f401d011b1892a17e63df578"
EVIDENCE_SHA = "34b0cceaee29aeb539e17a6aeec24df3a38d0a428295927f096c3f8f935b3f8a"
N, U, STOP = 65, 41, 28
D = (1 << N) - 3**U
POW2 = [1 << k for k in range(N + 1)]
WEIGHTS = [3 ** (U - 1 - t) for t in range(U)]
CAPS = [N * t // U for t in range(U)]
MAX_SECONDS = 30


def require(ok: bool, label: str) -> None:
    if not ok:
        raise ValueError(label)


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def numerator(positions: list[int], canonical: bool = False) -> int:
    """Evaluate one explicitly constructed full word's fixed-root numerator."""
    require(len(positions) == U, "full-word odd count")
    require(all(0 <= p < N for p in positions), "full-word position range")
    require(all(a < b for a, b in zip(positions, positions[1:])), "full-word strict order")
    if canonical:
        require(all(p <= CAPS[t] for t, p in enumerate(positions)), "full-word canonical caps")
    return sum(weight * POW2[p] for weight, p in zip(WEIGHTS, positions))


def admissible_incoming(m: int, exponent: int) -> bool:
    """Use the integer predecessor equation, independently of the mod9 table."""
    scaled = POW2[exponent] * m - 1
    if scaled % 3:
        return False
    predecessor = scaled // 3
    return predecessor >= m and predecessor % 3 != 0


def least_exponent(m: int) -> int:
    for exponent in range(2, 8):
        if admissible_incoming(m, exponent):
            return exponent
    raise ValueError("missing native incoming exponent")


def right_packed(past: list[int], boundary: int, last: int | None, capped: bool) -> list[int]:
    """Construct the coordinatewise greatest completion by backward placement."""
    total = len(past)
    future = [0] * (U - total)
    limit = N - 1
    for t in range(U - 1, total - 1, -1):
        if t == U - 1 and last is not None:
            position = last
        else:
            position = min(limit, CAPS[t]) if capped else limit
        future[t - total] = position
        limit = position - 1
    require(all(p >= boundary for p in future), "right-packing crosses prefix")
    return past + future


def check_boundary(m: int, bits: str, states: list[int], boundary: int) -> dict[str, Any]:
    past = [j for j in range(boundary) if bits[j] == "1"]
    used = len(past)
    remaining = U - used
    length = N - boundary
    # Feasibility is checked through the actual earliest completed position list.
    earliest = past + list(range(boundary, boundary + remaining)) if remaining >= 0 else past
    shape = (
        remaining >= 0
        and len(earliest) == U
        and all(0 <= p < N and p <= CAPS[t] for t, p in enumerate(earliest))
        and all(a < b for a, b in zip(earliest, earliest[1:]))
    )
    result: dict[str, Any] = {
        "j": boundary, "s": used, "x": states[boundary],
        "remaining_length": length, "remaining_ones": remaining,
        "canonical_shape": shape,
    }
    if not shape:
        result.update(canonical_pass=False, separate_pass=False, joint_pass=False, reason="canonical shape")
        return result

    past_score = sum(WEIGHTS[t] * POW2[p] for t, p in enumerate(past))
    prefix_numerator = past_score // (3**remaining)
    require(POW2[boundary] * states[boundary] == 3**used * m + prefix_numerator, "saved prefix affine identity")

    def tail_score(full_score: int) -> int:
        quotient, remainder = divmod(full_score - past_score, POW2[boundary])
        require(remainder == 0, "full/tail numerator scaling")
        return quotient

    lower_full = numerator(earliest, canonical=True)
    upper_full = numerator(right_packed(past, boundary, None, capped=True), canonical=True)
    root_target = D * m
    canonical_pass = lower_full <= root_target <= upper_full
    needed = tail_score(root_target)
    require(needed == POW2[length] * m - 3**remaining * states[boundary], "saved residual coordinate crosscheck")

    if remaining == 0:
        require(lower_full == upper_full == past_score, "all-zero completion")
        result.update(required=needed, canonical_bounds=[0, 0], bands=[],
                      canonical_pass=canonical_pass, separate_pass=canonical_pass,
                      joint_pass=canonical_pass)
        return result

    incoming_pass = False
    joint_pass = False
    bands = []
    # Iterate the last global one-position, rather than suffix exponent formulas.
    for last in range(N - 2, boundary + remaining - 2, -1):
        exponent = N - last
        if not admissible_incoming(m, exponent):
            continue
        left_positions = past + list(range(boundary, boundary + remaining - 1)) + [last]
        joint_positions = right_packed(past, boundary, last, capped=True)
        unrestricted_positions = right_packed(past, boundary, last, capped=False)
        low_score = numerator(left_positions, canonical=True)
        high_score = numerator(joint_positions, canonical=True)
        unrestricted_score = numerator(unrestricted_positions)
        require(lower_full <= low_score <= high_score <= upper_full, "joint/canonical full-word nesting")
        require(high_score <= unrestricted_score, "joint/incoming full-word nesting")
        incoming_pass |= low_score <= root_target <= unrestricted_score
        joint_pass |= low_score <= root_target <= high_score
        bands.append({"e": exponent, "lo": tail_score(low_score),
                      "joint_hi": tail_score(high_score),
                      "unrestricted_hi": tail_score(unrestricted_score)})

    require(not joint_pass or canonical_pass and incoming_pass, "joint predicate inclusion")
    result.update(required=needed,
                  canonical_bounds=[tail_score(lower_full), tail_score(upper_full)],
                  bands=bands, canonical_pass=canonical_pass,
                  separate_pass=canonical_pass and incoming_pass, joint_pass=joint_pass)
    return result


def root_extrema() -> dict[int, int]:
    values = {}
    for exponent in range(2, 26):
        positions = right_packed([], 0, N - exponent, capped=True)
        require(positions[-1] == N - exponent, "root last-odd exponent")
        require(positions == [min(CAPS[t], 25 - exponent + t) for t in range(U)], "empty-prefix position specialization")
        values[exponent] = numerator(positions, canonical=True)
    require(all(values[e] > values[e + 1] for e in range(2, 25)), "strict root-bound monotonicity on feasible exponents")
    return values


def main() -> None:
    started = time.monotonic()
    data_path = HERE / "joint-caps.jsonl"
    summary_path = HERE / "joint-summary.json"
    producer_path = HERE / "joint_caps.py"
    require(digest(SOURCE) == SOURCE_SHA, "saved trace source hash")
    require(digest(data_path) == EVIDENCE_SHA, "frozen T7 evidence hash")
    traces = [json.loads(line) for line in SOURCE.read_bytes().splitlines()]
    evidence = [json.loads(line) for line in data_path.read_bytes().splitlines()]
    saved_summary = json.loads(summary_path.read_text(encoding="utf-8"))
    carrier = [12 * k + a for k in range(96) for a in (7, 11)]
    require(len(traces) == len(evidence) == 192, "192-start record coverage")
    require(sorted(row["minimum"] for row in traces) == carrier, "distinct source carrier")
    require([row["m"] for row in evidence] == carrier, "ordered evidence carrier")
    source_by_start = {row["minimum"]: row for row in traces}

    roots = root_extrema()
    least = {residue: least_exponent(residue) for residue in (1, 2, 4, 5, 7, 8)}
    require(least == {1: 2, 2: 3, 4: 2, 5: 3, 7: 4, 8: 5}, "least native exponent table")
    carrier130 = [12 * k + a for k in range(7, 72) for a in (7, 11)]
    require(len(carrier130) == 130, "prior carrier size")
    subcarrier = [m for m in carrier130 if D * m <= roots[least[m % 9]]]
    require(len(subcarrier) == 127, "root subcarrier count")
    require(sorted(set(carrier130) - set(subcarrier)) == [827, 835, 863], "root removals")
    root_table = {str(e): {"upper_numerator": roots[e], "denominator": D, "integer_floor": roots[e] // D} for e in range(2, 6)}

    results = []
    transitions = 0
    boundaries = 0
    band_count = 0
    for saved in evidence:
        require(time.monotonic() - started <= MAX_SECONDS, "validation wall ceiling")
        m = saved["m"]
        source = source_by_start[m]
        states = source["states"][:STOP + 1]
        bits = source["bits"][:STOP]
        require(len(states) == 29 and len(bits) == 28 and states[0] == m, "saved prefix shape")
        for j, bit in enumerate(bits):
            require(bit in "01" and states[j] > 0 and states[j + 1] > 0, "saved transition domain")
            parity = int(bit)
            require(states[j] % 2 == parity, "saved parity")
            require(2 * states[j + 1] == (1 + 2 * parity) * states[j] + parity, "saved transition equation")
            transitions += 1
        observations = [check_boundary(m, bits, states, j) for j in range(STOP + 1)]
        boundaries += len(observations)
        band_count += sum(len(row.get("bands", [])) for row in observations)
        first = {method: next((row["j"] for row in observations if not row[method + "_pass"]), None)
                 for method in ("canonical", "separate", "joint")}
        require(all(value is not None for value in first.values()), "unexpected 28-step survivor")
        require(first["joint"] <= first["separate"] <= first["canonical"], "failure-time nesting")
        witness_indices = sorted(set(first.values()) | {0})
        expected = {
            "m": m, "native_mod9": m % 9, "least_incoming_exponent": least_exponent(m),
            "in_carrier130": m in carrier130, "in_root_subcarrier": m in subcarrier,
            "first": first, "witnesses": [observations[j] for j in witness_indices],
        }
        require(saved == expected, f"complete saved witness record for m={m}")
        require(observations[0]["joint_pass"] == (m in subcarrier), f"boundary-zero carrier equality m={m}")
        results.append(expected)
        if len(results) % 32 == 0:
            print(f"verified {len(results)}/192 saved starts", file=sys.stderr, flush=True)

    methods = ("canonical", "separate", "joint")
    histograms = {method: {str(k): count for k, count in sorted(Counter(r["first"][method] for r in results).items())} for method in methods}
    gains_canonical = [{"m": r["m"], **r["first"]} for r in results if r["first"]["joint"] < r["first"]["canonical"]]
    gains_separate = [{"m": r["m"], **r["first"]} for r in results if r["first"]["joint"] < r["first"]["separate"]]
    maxima = {method: max(r["first"][method] for r in results) for method in methods}
    last = [r["m"] for r in results if r["first"]["joint"] == maxima["joint"]]
    require(len(gains_canonical) == len(gains_separate) == 8, "eight strict first-failure gains")
    require(maxima == {"canonical": 28, "separate": 28, "joint": 28} and last == [223], "maximum-depth nonimprovement")
    expected_summary = {
        "scope": {"row": [N, U], "starts": 192, "boundaries_per_start": 29,
                  "checked_boundaries": boundaries, "verified_transitions": transitions,
                  "trajectory_generation": False, "latest_used_boundary": STOP},
        "sha256": {"traces.jsonl": SOURCE_SHA, "joint_caps.py": digest(producer_path), "joint-caps.jsonl": digest(data_path)},
        "root_upper_extrema": root_table, "carrier130": carrier130,
        "root_subcarrier": subcarrier, "removed_from_carrier130": sorted(set(carrier130) - set(subcarrier)),
        "histograms": histograms, "gains_over_canonical": gains_canonical,
        "gains_over_separate_intersection": gains_separate,
        "maximum_first_rejection": maxima, "last_joint_candidates": last,
        "status": "complete candidate evidence; independent validation pending",
    }
    require(saved_summary == expected_summary, "complete joint summary")
    require(boundaries == 5568 and transitions == 5376, "declared validation counters")
    hashes = {path.name: digest(path) for path in (SOURCE, producer_path, data_path, summary_path, Path(__file__).resolve())}
    print(json.dumps({
        "status": "ACCEPT", "source_starts": 192, "saved_transitions_checked": transitions,
        "prefix_positions_checked": boundaries, "formal_exponent_bands_checked": band_count,
        "latest_used_boundary": STOP, "new_trajectories": 0,
        "root_subcarrier_size": len(subcarrier), "removed_starts": [827, 835, 863],
        "gains_over_canonical": len(gains_canonical), "gains_over_separate_intersection": len(gains_separate),
        "maximum_first_rejection": maxima, "last_joint_candidates": last,
        "independent_method": "full-word extremal positions and D*m root numerators; no producer import",
        "sha256": hashes,
    }, sort_keys=True, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "REJECT", "error": str(exc)}, sort_keys=True, separators=(",", ":")), flush=True)
        raise SystemExit(1) from exc
