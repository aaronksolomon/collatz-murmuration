#!/usr/bin/env python3
"""Independent FOX2/03 exact TC audit; fixed registered domain, no R1 search.

A reproduces TIGR2-TP4. B removes the initial root-head condition.
C additionally permits the final original successor to fall below base height.
Only the standard library is used. Run without -O so assertions remain active.
"""
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import platform
import sys
import time

LIMIT = 1 << 30
FAST_LIMIT = 6_000_000
REFERENCE_LIMIT = 20_000
RISES = (1, 10, 17, 25, 34, 41)
M = tuple(19 * t // 12 for t in range(44))
A = tuple(M[t + 1] - M[t] - 1 for t in range(43))
CALLS = 0
REFERENCE_CALLS = 0


def nu2(n: int) -> int:
    if n <= 0:
        raise ValueError("positive valuation input required")
    return (n & -n).bit_length() - 1


def f_height(r: int, next_increment: int) -> int:
    return 3 + next_increment - nu2(9 * r + 5)


def table(p: int, q: int) -> dict:
    d = q - p
    constants = []
    for k in range(1, d):
        total = 0
        for t in range(p, q):
            h = int(1 <= t - p <= k)
            total += (1 << (M[t] - M[p] + 1 - h)) * 3 ** (q - 1 - t)
        constants.append(total)
    return {"p": p, "q": q, "d": d, "P": 2 * 3 ** d,
            "Q": 1 << (M[q] - M[p] + 1), "C": constants,
            "a_first": A[p + 1], "a_last": A[q - 1], "a_next": A[q + 1]}


TABLES = tuple(table(p, q) for p, q in zip(RISES, RISES[1:]))


def next_state(r: int, index: int, tail: str = "standard") -> int | None:
    global CALLS
    CALLS += 1
    if CALLS > FAST_LIMIT:
        raise RuntimeError("registered fast-call limit exceeded")
    if r <= 0 or r % 4 != 3 or r % 3 == 0:
        return None
    t = TABLES[index]
    h_first = f_height(r, t["a_first"])
    if h_first not in (0, 1):
        return None
    lo, hi = (1, 1) if h_first == 0 else (2, t["d"] - 1)
    pr = t["P"] * r
    lower = (pr + t["C"][hi - 1] + t["Q"] - 1) // t["Q"]
    s = lower + (3 - lower) % 4
    if s <= 0 or s * t["Q"] > pr + t["C"][lo - 1]:
        return None
    last_heights = [h for h in (0, 1)
                    if ((1 << (1 + t["a_last"] + h)) * s) % 9 in (4, 7)]
    if not last_heights:
        return None
    assert len(last_heights) == 1
    if last_heights[0] == 1:
        lo = max(lo, t["d"] - 1)
    else:
        hi = min(hi, t["d"] - 2)
    if lo > hi or not (pr + t["C"][hi - 1] <= s * t["Q"] <= pr + t["C"][lo - 1]):
        return None
    terminal_height = f_height(s, t["a_next"])
    if tail == "standard":
        return s if terminal_height in (0, 1) else None
    if tail == "nonrise":
        return s if terminal_height <= 1 else None
    raise ValueError("unknown terminal predicate")


def direct_reference(r: int, index: int, tail: str = "standard") -> int | None:
    """Independent vertex recurrence; no use of the fast constant table."""
    global REFERENCE_CALLS
    REFERENCE_CALLS += 1
    if REFERENCE_CALLS > REFERENCE_LIMIT:
        raise RuntimeError("registered reference-call limit exceeded")
    if r <= 0 or r % 4 != 3 or r % 3 == 0:
        return None
    p, q = RISES[index:index + 2]
    endpoint = (3 * r + 1) // 2
    first_height = 2 + A[p + 1] - nu2(3 * endpoint + 1)
    if first_height not in (0, 1):
        return None
    vertices = []
    for k in range(1, q - p):
        if int(k >= 2) != first_height:
            continue
        v = F(r)
        for t in range(p, q):
            h = int(1 <= t - p <= k)
            v = (3 * v + F(1, 1 << h)) / (1 << (1 + A[t]))
        vertices.append((k, v))
    lower, upper = min(v for _, v in vertices), max(v for _, v in vertices)
    candidates = [s for s in range(math.ceil(lower), math.floor(upper) + 1)
                  if s > 0 and s % 4 == 3]
    assert len(candidates) <= 1
    for s in candidates:
        kept = []
        for k, v in vertices:
            last_height = int(k == q - p - 1)
            exponent = 1 + A[q - 1] + last_height
            if ((1 << exponent) * s) % 9 in (4, 7):
                kept.append(v)
        if not kept or not min(kept) <= s <= max(kept):
            continue
        next_endpoint = (3 * s + 1) // 2
        next_height = 2 + A[q + 1] - nu2(3 * next_endpoint + 1)
        if (tail == "standard" and next_height in (0, 1)) or (tail == "nonrise" and next_height <= 1):
            return s
    return None


def sieve_and_lift(head: bool) -> dict:
    period = 3 * (1 << (20 if head else 19))
    output_increment = 32 * 3 ** (11 if head else 10)
    passing = []
    inputs = 0
    start, step = (7, 8) if head else (3, 4)
    for entrance in range(start, period, step):
        if entrance % 3 == 0:
            continue
        inputs += 1
        r = (3 * entrance + 1) // 2 if head else entrance
        s = next_state(r, 0)
        if s is not None:
            passing.append((entrance, s))
    assert inputs == 262144
    r_increment = 3 * period // 2 if head else period
    assert TABLES[0]["P"] * r_increment == TABLES[0]["Q"] * output_increment
    assert output_increment % (32 * 9) == 0
    assert r_increment % 16 == 0
    counts = [0] * 5
    relaxed_last_count = 0
    survivors = []
    relaxed_survivors = []
    penultimate = []
    for base, first_state in passing:
        for k in range((LIMIT - base) // period + 1):
            root = base + k * period
            s = first_state + k * output_increment
            counts[0] += 1
            trace = [s]
            for index in (1, 2, 3):
                s = next_state(s, index)
                if s is None:
                    break
                counts[index] += 1
                trace.append(s)
            if s is None:
                continue
            penultimate.append({"entrance": root, "rise_outputs": trace[:]})
            final = next_state(s, 4)
            if final is not None:
                counts[4] += 1
                survivors.append({"entrance": root, "rise_outputs": trace + [final]})
            if not head:
                relaxed = next_state(s, 4, "nonrise")
                if relaxed is not None:
                    relaxed_last_count += 1
                    relaxed_survivors.append({"entrance": root, "rise_outputs": trace + [relaxed],
                        "final_relative_height": f_height(relaxed, TABLES[4]["a_next"])})
    digest = hashlib.sha256(json.dumps(passing, separators=(",", ":")).encode()).hexdigest()
    return {"domain": "head_x" if head else "free_first_rise_r", "ceiling": LIMIT,
            "period": period, "output_increment": output_increment,
            "first_period_inputs": inputs, "first_period_passes": len(passing),
            "first_period_sha256": digest, "first_eight_pairs": passing[:8],
            "stage_counts": counts, "final_survivors": survivors,
            "penultimate_traces": penultimate,
            "relaxed_final_count": None if head else relaxed_last_count,
            "relaxed_final_survivors": None if head else relaxed_survivors}


def reference_audit(audit_a: dict, audit_b: dict) -> dict:
    discrepancies = []
    for r in range(1, 2049):
        for index in range(5):
            fast, slow = next_state(r, index), direct_reference(r, index)
            if fast != slow:
                discrepancies.append([r, index, "standard", fast, slow])
        fast, slow = next_state(r, 4, "nonrise"), direct_reference(r, 4, "nonrise")
        if fast != slow:
            discrepancies.append([r, 4, "nonrise", fast, slow])
    period_checks = 0
    for head, report in ((True, audit_a), (False, audit_b)):
        for entrance, output in report["first_eight_pairs"]:
            for k in (0, 1, 2):
                lifted = entrance + k * report["period"]
                r = (3 * lifted + 1) // 2 if head else lifted
                fast, slow = next_state(r, 0), direct_reference(r, 0)
                expected = output + k * report["output_increment"]
                period_checks += 1
                if fast != slow or fast != expected:
                    discrepancies.append([r, 0, "period", fast, slow, expected])
    return {"reference_calls": REFERENCE_CALLS, "period_reference_checks": period_checks,
            "discrepancies": discrepancies}


def transport_panel() -> dict:
    checked, discrepancies = 0, []
    for index, tab in enumerate(TABLES):
        p, q = tab["p"], tab["q"]
        for base_height in range(7):
            for r in (7, 11, 31, 101):
                for weights in (((1, F(1)),), ((q - p - 1, F(1)),),
                                ((1, F(1, 2)), (q - p - 1, F(1, 2)))):
                    v = F(r, 1 << base_height)
                    for t in range(p, q):
                        source = sum(w * F(1, 1 << (base_height + int(1 <= t - p <= k)))
                                     for k, w in weights)
                        v = (3 * v + source) / (1 << (1 + A[t]))
                    expected = sum(w * F(tab["P"] * r + tab["C"][k - 1], tab["Q"])
                                   for k, w in weights)
                    checked += 1
                    if (1 << base_height) * v != expected:
                        discrepancies.append([index, base_height, r])
    return {"checked": checked, "discrepancies": discrepancies}


def single_row() -> dict:
    n, u = 24727, 15601
    m = [t * n // u for t in range(u + 1)]
    increments = [m[t + 1] - m[t] - 1 for t in range(u)]
    word = A[1:43]
    occurrences = [p for p in range(u)
                   if all(increments[(p + j) % u] == word[j] for j in range(42))]
    numerator = 0
    for t in range(u):
        numerator = 3 * numerator + (1 << m[t])
    denominator = (1 << n) - 3 ** u
    assert math.gcd(n, u) == 1 and denominator > 1
    bounds = [{"base_height": h,
               "strict_uniform_upper_floor": ((1 << (h + 1)) * numerator) // denominator,
               "upper_below_X_plus_1": (1 << (h + 1)) * numerator <= (LIMIT + 1) * denominator}
              for h in range(7)]
    return {"n": n, "u": u, "floor_m_mech": numerator // denominator,
            "coefficient_word": "".join(map(str, word)),
            "mechanical_occurrences_count": len(occurrences), "mechanical_occurrences": occurrences,
            "state_bounds": bounds, "record_rise_motif_presence_not_asserted": True}


def main() -> None:
    started = time.perf_counter()
    report = {"status": "running", "python": platform.python_version(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "ceiling": LIMIT, "mechanical_prefix": "".join(map(str, A)),
              "tables": TABLES}
    # Equality at the lower phase endpoint and the open upper phase endpoint.
    assert all(M[t] == (65 * t - 1) // 41 for t in range(1, 44))
    for tab in TABLES:
        assert all(a > b for a, b in zip(tab["C"], tab["C"][1:]))
        assert tab["C"][1] - tab["C"][-1] < 2 * tab["Q"]
    report["A"] = sieve_and_lift(True)
    print("A complete: " + str(report["A"]["stage_counts"]), file=sys.stderr, flush=True)
    report["B_C"] = sieve_and_lift(False)
    print("B/C complete: " + str(report["B_C"]["stage_counts"]) + "; relaxed=" +
          str(report["B_C"]["relaxed_final_count"]), file=sys.stderr, flush=True)
    report["reference"] = reference_audit(report["A"], report["B_C"])
    report["transport"] = transport_panel()
    report["single_row"] = single_row()
    report["TP4_published_counts_match"] = report["A"]["stage_counts"] == [1007616, 10848, 214, 5, 0]
    report["fast_calls"] = CALLS
    report["elapsed_seconds"] = time.perf_counter() - started
    report["status"] = "complete"
    report["full_R1_survivor_claimed"] = False
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
