"""Exact fixed-domain calibration for JASPER3/01; Python standard library."""

from __future__ import annotations

import json
import time
from fractions import Fraction
from pathlib import Path


MIN_BAND = 4255
MAX_BAND = 915263
MAX_WORD = 24
ROOT = Path(__file__).resolve().parent


def floor_log_three(k: int) -> int:
    if k == 0:
        return 0
    if k > 0:
        return (3**k).bit_length() - 1
    return -(3 ** (-k)).bit_length()


def ceil_log_three(k: int) -> int:
    return -floor_log_three(-k)


def rational_json(value: Fraction | None) -> list[int] | None:
    return None if value is None else [value.numerator, value.denominator]


def mechanical_words(length: int) -> list[tuple[int, tuple[int, ...]]]:
    cuts = sorted(
        range(length + 1),
        key=lambda j: Fraction(2 ** ceil_log_three(j), 3**j),
    )
    words = []
    for j in cuts:
        sums = [
            ceil_log_three(j) + floor_log_three(k - j)
            for k in range(length + 1)
        ]
        word = tuple(sums[k + 1] - sums[k] for k in range(length))
        if sums[0] != 0 or not all(e in (1, 2) for e in word):
            raise ValueError("Invalid mechanical prefix")
        words.append((j, word))
    if len(set(w for _, w in words)) != length + 1:
        raise ValueError("Incomplete or duplicated factor language")
    return words


def affine_data(word: tuple[int, ...]):
    sums = [0]
    offsets = [0]
    for e in word:
        offsets.append(3 * offsets[-1] + 2 ** sums[-1])
        sums.append(sums[-1] + e)
    slopes = [Fraction(3**j, 2**s) for j, s in enumerate(sums)]
    translates = [Fraction(r, 2**s) for r, s in zip(offsets, sums)]
    modulus = 2 ** (sums[-1] + 1)
    residue = ((2 ** sums[-1] - offsets[-1]) *
               pow(3 ** len(word), -1, modulus)) % modulus
    return sums, offsets, slopes, translates, modulus, residue


def ceil_fraction(q: Fraction) -> int:
    return -((-q.numerator) // q.denominator)


def band_interval(slopes, translates):
    low = Fraction(1)
    high = Fraction(2 * MAX_BAND - 1)
    low_reason = ["positive"]
    high_reason = ["entrance_cap"]
    contradiction = None

    def impose(a: Fraction, bound: Fraction, reason):
        nonlocal low, high, low_reason, high_reason, contradiction
        if a == 0:
            if bound < 0:
                contradiction = {"reason": reason, "bound": rational_json(bound)}
        elif a > 0:
            candidate = bound / a
            if candidate < high:
                high, high_reason = candidate, reason
        else:
            candidate = bound / a
            if candidate > low:
                low, low_reason = candidate, reason

    for j, (a, c) in enumerate(zip(slopes, translates)):
        impose(-a, c - MIN_BAND, ["state_floor", j])
        impose(a, 2 * MAX_BAND - 1 - c, ["state_cap", j])
    for j, (a, c) in enumerate(zip(slopes, translates)):
        for ell, (aa, cc) in enumerate(zip(slopes, translates)):
            impose(a - 2 * aa, 2 * cc - c - 1, ["band_pair", j, ell])
    return low, high, low_reason, high_reason, contradiction


def count_multiples_three(first: int, modulus: int, count: int) -> int:
    if count == 0:
        return 0
    index = (-first * pow(modulus, -1, 3)) % 3
    return 0 if index >= count else (count - 1 - index) // 3 + 1


def witness(x: int, word: tuple[int, ...], slopes, translates):
    states = [a * x + c for a, c in zip(slopes, translates)]
    if any(v.denominator != 1 or v.numerator % 2 != 1 for v in states):
        raise ValueError("Native class failed to give odd integer states")
    integers = [v.numerator for v in states]
    for a, z, e in zip(integers, integers[1:], word):
        if 3 * a + 1 != 2**e * z:
            raise ValueError("Native recurrence failed")
    lo = max(MIN_BAND, (max(integers) + 1) // 2)
    hi = min(MAX_BAND, min(integers))
    if lo > hi or any(not lo <= v < 2 * lo for v in integers):
        raise ValueError("Same-path band intersection failed")
    return {
        "entrance": x,
        "states": integers,
        "band_interval": [lo, hi],
        "distinct": len(set(integers)) == len(integers),
    }


def row_for_word(length: int, cut: int, word: tuple[int, ...]):
    sums, offsets, slopes, trans, modulus, residue = affine_data(word)
    low, high, lr, hr, contradiction = band_interval(slopes, trans)
    integer_low = ceil_fraction(low)
    integer_high = high.numerator // high.denominator
    first = residue + ceil_fraction(Fraction(integer_low - residue, modulus)) * modulus
    count = 0 if contradiction or first > integer_high else (
        (integer_high - first) // modulus + 1
    )
    unit_count = count - count_multiples_three(first, modulus, count)
    row = {
        "b": length,
        "cut_index": cut,
        "word": list(word),
        "sum_e": sums[-1],
        "rho": offsets[-1],
        "modulus": modulus,
        "residue": residue,
        "lower": rational_json(low),
        "upper": rational_json(high),
        "lower_reason": lr,
        "upper_reason": hr,
        "constant_contradiction": contradiction,
        "integer_interval": [integer_low, integer_high],
        "native_count": count,
        "native_three_unit_count": unit_count,
        "first_progression_at_lower": first,
    }
    if count:
        last = first + (count - 1) * modulus
        row["first_witness"] = witness(first, word, slopes, trans)
        row["last_witness"] = witness(last, word, slopes, trans)
        first_unit = first if first % 3 else first + modulus
        if unit_count:
            row["first_three_unit_witness"] = witness(first_unit, word, slopes, trans)
    return row


def main():
    started = time.monotonic()
    out = ROOT / "catalogue.jsonl"
    summary_path = ROOT / "summary.json"
    log_path = ROOT / "run.log"
    if any(p.exists() for p in (out, summary_path, log_path)):
        raise FileExistsError("Preserve existing evidence; use a distinct run directory")
    with log_path.open("x") as log, out.open("x") as data:
        def report(record):
            line = json.dumps(record, sort_keys=True)
            print(line, flush=True)
            log.write(line + "\n")
            log.flush()

        report({"status": "started", "m0": MIN_BAND, "m1": MAX_BAND, "b_max": MAX_WORD})
        guards = []
        for k in range(1, MAX_WORD + 1):
            ceil_value = ceil_log_three(k)
            lhs = (3 * MIN_BAND + 1) ** k
            rhs = 2**ceil_value * MIN_BAND**k
            guards.append({"k": k, "ceiling": ceil_value, "margin": rhs - lhs})
            if lhs > rhs:
                report({"status": "guard_failed", "k": k, "lhs": lhs, "rhs": rhs})
                raise ValueError("Registered mechanical-language guard failed")

        control = [Fraction(7, 2)]
        for _ in range(3):
            control.append((3 * control[-1] + 1) / 4)
        if not all(Fraction(2) <= x < Fraction(4) for x in control):
            raise ValueError("Real adverse control invalid")
        if affine_data((2, 2, 2))[-1] != 1:
            raise ValueError("Native adverse control residue failed")
        report({"status": "guards_and_controls_pass", "guards": len(guards)})
        summaries = []
        total = 0
        for b in range(1, MAX_WORD + 1):
            rows = []
            for cut, word in mechanical_words(b):
                row = row_for_word(b, cut, word)
                data.write(json.dumps(row, sort_keys=True) + "\n")
                data.flush()
                rows.append(row)
                total += 1
                if time.monotonic() - started > 60:
                    report({"status": "timeout", "completed_words": total, "b": b})
                    raise TimeoutError("Registered ceiling reached")
            record = {
                "b": b,
                "word_count": len(rows),
                "surviving_words": sum(r["native_count"] > 0 for r in rows),
                "native_entrances": sum(r["native_count"] for r in rows),
                "three_unit_entrances": sum(r["native_three_unit_count"] for r in rows),
            }
            summaries.append(record)
            report(record)
        summary = {
            "status": "complete",
            "m0": MIN_BAND,
            "m1": MAX_BAND,
            "b_max": MAX_WORD,
            "completed_words": total,
            "guards": guards,
            "by_length": summaries,
            "first_empty_length": next((r["b"] for r in summaries if r["native_entrances"] == 0), None),
            "first_empty_three_unit_length": next((r["b"] for r in summaries if r["three_unit_entrances"] == 0), None),
            "control_states": [rational_json(q) for q in control],
        }
        summary_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
        report({"status": "complete", "completed_words": total,
                "first_empty_length": summary["first_empty_length"]})


if __name__ == "__main__":
    main()
