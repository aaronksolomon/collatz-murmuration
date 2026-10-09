"""Preregistered MAPLE03 NC85 test. Exact arithmetic; no orbit search."""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
import time
from fractions import Fraction
from math import comb
from pathlib import Path

U, Z, H = 137528045312, 80448749305, 85
FLOOR = Fraction(145893750, 17)
START = time.monotonic()
COUNTERS = {"summands": 0, "small_tuples": 0, "lengths": 0}


def guard() -> None:
    if time.monotonic() - START > 20:
        raise RuntimeError("20-second internal limit")
    if COUNTERS["summands"] > 50000 or COUNTERS["small_tuples"] > 200000:
        raise RuntimeError("preregistered operation limit")


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def inventory(length: int, budget: int) -> int:
    if budget < 0:
        return 0
    if length < 1:
        raise ValueError("positive remaining precision required")
    return sum(comb(min(budget, length - 2*j + 1) + j - 1, j - 1)
               for j in range(max(1, ceil_div(length-budget, 2)), (length+1)//2 + 1))


def exact_weight(r: int, ell: int, q: int) -> Fraction:
    return min(Fraction(1), Fraction(3**(r+ell), 2**(r+2*ell+q)))


def height_weight(r: int, ell: int, q: int) -> Fraction:
    height = max(0, ell+q-ceil_div((r+ell)*Z, U))
    return Fraction(1, 2**height)


def chord_weight(r: int, ell: int, q: int) -> Fraction:
    m, rem = divmod((r+ell)*Z, U)
    deficit = ell+q-m
    return Fraction(1) if deficit <= 0 else Fraction(U+rem, U*2**deficit)


def pack(q: Fraction | int) -> dict:
    q = Fraction(q)
    if max(q.numerator.bit_length(), q.denominator.bit_length()) > 4096:
        raise RuntimeError("4096-bit bound")
    return {"numerator": str(q.numerator), "denominator": str(q.denominator)}


def evaluate(ell: int) -> dict:
    total_nc = total_parts = total_height = total_chord = total_raw = Fraction(0)
    rows = []
    for r in range(ceil_div(2*ell-29, 3), 48):
        cap = (3*r+29-2*ell)//5
        length = H-r
        assert ceil_div(length, 2) < ell
        ns = [inventory(length, q) for q in range(cap+1)]
        fs = [exact_weight(r, ell, q) for q in range(cap+1)]
        nc = parts = height = chord = Fraction(0)
        strata = []
        previous = 0
        for q, count in enumerate(ns):
            COUNTERS["summands"] += 1
            increment = count-previous
            assert increment >= 0
            value = increment * fs[q]
            nc += value
            height += count * height_weight(r, ell, q)
            chord += count * chord_weight(r, ell, q)
            strata.append({"q_min": q, "new_codes": increment,
                           "weight_cap": pack(fs[q]), "weight_upper": pack(value)})
            previous = count
        parts = ns[-1]*fs[-1] + sum((ns[q]*(fs[q]-fs[q+1]) for q in range(cap)), Fraction(0))
        assert nc == parts
        assert nc <= height and nc <= chord
        total_nc += nc
        total_parts += parts
        total_height += height
        total_chord += chord
        total_raw += ns[-1]
        rows.append({"r": r, "L": length, "q_max": cap, "raw_codes": ns[-1],
                     "NC": pack(nc), "height": pack(height), "chord": pack(chord),
                     "strata": strata})
    assert total_nc == total_parts
    COUNTERS["lengths"] += 1
    guard()
    return {"ell": ell, "NC": pack(total_nc), "height": pack(total_height),
            "chord": pack(total_chord), "raw": pack(total_raw),
            "strictly_below_floor": total_nc < FLOOR,
            "floor_minus_NC": pack(FLOOR-total_nc), "renewals": rows}


def direct_code_histogram(length: int, max_q: int) -> list[int]:
    """Enumerate preterminal tuples, not front-row integer trajectories."""
    histogram = [0]*(max_q+1)
    stack = [(0, 0, ())]  # cumulative exponent, excess, exact preterminal tuple
    seen = set()
    while stack:
        power, spent, prefix = stack.pop()
        COUNTERS["small_tuples"] += 1
        assert prefix not in seen
        seen.add(prefix)
        required = spent + max(0, length-power-2)
        if required <= max_q:
            histogram[required] += 1
        for excess in range(max_q-spent+1):
            if power+2+excess < length:
                stack.append((power+2+excess, spent+excess, prefix+(excess,)))
        guard()
    return histogram


def main(output: Path) -> None:
    result = {"status": "partial", "row": {"u": U, "z": Z, "n": U+Z},
              "H": H, "compulsory_floor": pack(FLOOR), "small_checks": [], "lengths": []}
    try:
        assert inventory(41,7) == 353630
        assert inventory(41,8) == 843944
        for length in range(2,17):
            hist = direct_code_histogram(length,8)
            running = 0
            for q, count in enumerate(hist):
                running += count
                assert running == inventory(length,q), (length,q,running,inventory(length,q))
            result["small_checks"].append({"L": length, "min_excess_counts": hist})
        for ell in range(36,64):
            row = evaluate(ell)
            result["lengths"].append(row)
        def unpack(obj: dict) -> Fraction:
            return Fraction(int(obj["numerator"]), int(obj["denominator"]))
        by_ell = {r["ell"]: r for r in result["lengths"]}
        assert unpack(by_ell[49]["height"]) == Fraction(190107935,16)
        assert unpack(by_ell[50]["height"]) == Fraction(1073201355,128)
        assert unpack(by_ell[59]["raw"]) == 8081475
        for left, right in zip(result["lengths"], result["lengths"][1:]):
            assert unpack(left["NC"]) >= unpack(right["NC"])
        result["status"] = "complete"
    except Exception as exc:
        result["error"] = {"type": type(exc).__name__, "detail": str(exc)}
        raise
    finally:
        result["counters"] = COUNTERS.copy()
        result["elapsed_seconds"] = time.monotonic()-START
        result["environment"] = {"python": platform.python_version(), "platform": platform.platform()}
        result["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    for row in result["lengths"]:
        f = Fraction(int(row["NC"]["numerator"]), int(row["NC"]["denominator"]))
        print(f'ell={row["ell"]}: NC={f} [~{float(f):,.6f}], fires={row["strictly_below_floor"]}')
    print('COUNTERS', COUNTERS)
    print('SOURCE_SHA256', result['source_sha256'])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    main(parser.parse_args().output)
