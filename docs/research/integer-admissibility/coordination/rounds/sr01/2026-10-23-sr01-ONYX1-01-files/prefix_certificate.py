"""Fixed SR01 65/41 certificate producer; see the preregistered run.md."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import sys
import time

N = 65
U = 41
BOUND = 1152
EXPANSION = Fraction(2**N, 3**U)
CARRIER = tuple(12 * k + r for k in range(96) for r in (7, 11))
OUT = Path(__file__).resolve().parent
TESTS = (
    "descent", "repeat", "odd_budget", "product_lower",
    "product_upper", "suffix_envelope", "nonreturn",
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def completion_upper(m: int, seen_odd: set[int], product: Fraction) -> Fraction:
    """Largest product allowed by distinct unused odd 3-units above m."""
    upper = product
    needed = U - len(seen_odd)
    value = m
    while needed:
        if value % 3 and value not in seen_odd:
            upper *= Fraction(3 * value + 1, 3 * value)
            needed -= 1
        value += 2
    return upper


def make_record(m: int) -> dict:
    states = [m]
    bits: list[int] = []
    for _ in range(N):
        bits.append(states[-1] % 2)
        states.append(shortcut(states[-1]))

    first: dict[str, dict | None] = {key: None for key in TESTS}
    odd_count = 0
    product = Fraction(1)
    seen_odd: set[int] = set()
    seen_states = {m: 0}
    minimum_ok = True
    distinct_sources = True

    def mark(name: str, witness: dict) -> None:
        if first[name] is None:
            first[name] = witness

    for j, x in enumerate(states):
        if j:
            source = states[j - 1]
            if bits[j - 1]:
                odd_count += 1
                product *= Fraction(3 * source + 1, 3 * source)
                seen_odd.add(source)
            if x < m:
                minimum_ok = False
                mark("descent", {"step": j, "value": x})
            if j < N and x in seen_states:
                distinct_sources = False
                mark("repeat", {"step": j, "earlier": seen_states[x], "value": x})
            seen_states.setdefault(x, j)

        remaining = N - j
        missing_odds = U - odd_count
        budget_ok = 0 <= missing_odds <= remaining
        if not budget_ok:
            mark("odd_budget", {"step": j, "odd_count": odd_count,
                                "remaining": remaining})

        # No distinctness is needed here: the product counts odd transitions.
        if odd_count <= U and (
            product > EXPANSION
            or (odd_count < U and product == EXPANSION)
        ):
            mark("product_lower", {"step": j, "odd_count": odd_count,
                                  "numerator": product.numerator,
                                  "denominator": product.denominator})

        if minimum_ok and distinct_sources and budget_ok:
            require(len(seen_odd) == odd_count, "repeated odd source")
            upper = completion_upper(m, seen_odd, product)
            if upper < EXPANSION:
                mark("product_upper", {
                    "step": j, "odd_count": odd_count,
                    "numerator": upper.numerator, "denominator": upper.denominator,
                })

        if budget_ok:
            lo = 3**missing_odds - 2**missing_odds
            hi = (2 ** (remaining - missing_odds)) * lo
            requested = 2**remaining * m - 3**missing_odds * x
            if requested < lo or requested > hi:
                mark("suffix_envelope", {
                    "step": j, "odd_count": odd_count,
                    "remaining": remaining, "missing_odds": missing_odds,
                    "requested": requested, "lower": lo, "upper": hi,
                    "side": "below" if requested < lo else "above",
                })

    if states[-1] != m:
        mark("nonreturn", {"step": N, "value": states[-1]})
    return_times = [j for j in range(1, N + 1) if states[j] == m]
    acceptance = (
        states[N] == m and odd_count == U
        and not any(j < N for j in return_times)
    )
    earliest = min(
        (w["step"] for w in first.values() if w is not None), default=None
    )
    return {
        "minimum": m, "states": states, "bits": "".join(map(str, bits)),
        "odd_count": odd_count, "return_times": return_times,
        "accepted": acceptance, "first": first, "earliest": earliest,
        "earliest_tests": [
            name for name, witness in first.items()
            if witness is not None and witness["step"] == earliest
        ],
    }


def main() -> None:
    started = time.monotonic()
    require(sys.version_info >= (3, 12), "Python >=3.12 required")
    require(2**390 > 3**246, "wrong expansion sign")
    require(1234 * 3**246 <= 1152 * 2**390, "AOP minimum ceiling failed")
    require(len(CARRIER) == 192 and len(set(CARRIER)) == 192, "carrier error")
    require(CARRIER == tuple(m for m in range(2, BOUND + 1)
                            if m % 12 in (7, 11)), "carrier mismatch")
    all_rows: list[dict] = []
    with (OUT / "traces.jsonl").open("x", encoding="utf-8") as evidence, \
            (OUT / "progress.log").open("x", encoding="utf-8") as progress:
        def log(message: str) -> None:
            print(message, flush=True)
            progress.write(message + "\n")
            progress.flush()

        log("START: exactly 192 starts, 65 transitions each; Python " + sys.version.split()[0])
        for index, m in enumerate(CARRIER, 1):
            require(time.monotonic() - started < 60, "60-second ceiling")
            row = make_record(m)
            evidence.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
            evidence.flush()
            all_rows.append(row)
            if index % 16 == 0:
                log(f"CHECKPOINT starts={index}/192 transitions={65 * index}")
        summary = {
            "status": "complete", "n": N, "u": U, "minimum_bound": BOUND,
            "starts": len(all_rows), "transitions": N * len(all_rows),
            "accepted": [r["minimum"] for r in all_rows if r["accepted"]],
            "final_return": [r["minimum"] for r in all_rows if r["states"][-1] == r["minimum"]],
            "final_odd_count_41": [r["minimum"] for r in all_rows if r["odd_count"] == U],
            "first_witness_histograms": {
                name: dict(sorted(Counter(
                    r["first"][name]["step"] for r in all_rows
                    if r["first"][name] is not None
                ).items()))
                for name in TESTS
            },
            "test_nonfiring": {
                name: [r["minimum"] for r in all_rows if r["first"][name] is None]
                for name in TESTS
            },
            "earliest_histogram": dict(sorted(Counter(r["earliest"] for r in all_rows).items())),
            "largest_earliest": max(r["earliest"] for r in all_rows),
            "largest_state": max(max(r["states"]) for r in all_rows),
            "elapsed_seconds": time.monotonic() - started,
        }
        with (OUT / "summary.json").open("x", encoding="utf-8") as handle:
            json.dump(summary, handle, indent=2, sort_keys=True)
            handle.write("\n")
        log(f"COMPLETE starts=192 transitions=12480 accepted={summary['accepted']}")
        print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

