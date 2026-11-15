"""Independent saved-certificate checker: no producer import or new trajectory search."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path


def require(value: bool, message: str) -> None:
    if not value:
        raise ValueError(message)


def verify(path: Path, n: int, u: int, p: int, q: int) -> dict:  # noqa: C901 — explicit certificate obligations
    require(q * n - p * u == 1 and 2**p < 3**q and 3**u < 2**n, "Bracket failed")
    aa = 2 * u * 3 ** (6 * u)
    bb = 2 ** (6 * n) - 3 ** (6 * u)
    cap = (aa + bb - 1) // bb
    require((cap - 1) * bb < aa <= cap * bb, "Strict minimum cap failed")
    population = [m for m in range(3, cap + 1) if m % 12 in (7, 11)]
    opener = gzip.open if path.suffix == ".gz" else open
    counts = Counter()
    depths = Counter()
    transitions = 0
    witnesses = []
    selected = []
    interval_deepest = {}

    @lru_cache(None)
    def upper_from_start(s: int) -> int:
        # Direct sum, independently of the producer's backward-tail recurrence.
        return sum(pow(3, u - 1 - t) * (1 << (n * t // u)) for t in range(s, u))

    with opener(path, "rt", newline="") as file:
        records = csv.DictReader(file)
        for ordinal, m in enumerate(population):
            r = next(records, None)
            require(r is not None and int(r["m"]) == m, f"Coverage missing at {m}")
            stop = int(r["j"])
            require(0 <= stop <= min(512, n), f"Horizon {m}")
            require(len(r["word"]) == stop, f"Word length {m}")
            x = m
            a = 0
            prefix_ok = True
            reason = "pass"
            for j in range(stop + 1):
                v = u - a
                length = n - j
                # A proper prefix of a canonical-rooted coprime word has
                # strictly more odds than its global density. Track every cut.
                prefix_ok = prefix_ok and (j in (0, n) or n * a > u * j)
                if not (prefix_ok and 0 <= v <= length):
                    reason = "geometry"
                else:
                    low = pow(3, v) - pow(2, v)
                    upper_numerator = upper_from_start(a)
                    require(upper_numerator % (1 << j) == 0, f"Upper sum nonintegral {m},{j}")
                    high = upper_numerator // (1 << j)
                    needed = pow(2, length) * m - pow(3, v) * x
                    reason = "lower" if needed < low else "upper" if needed > high else "pass"
                if j < stop:
                    require(reason == "pass", f"Not first rejection {m},{j}")
                    bit = x % 2
                    require(str(bit) == r["word"][j], f"Parity mismatch {m},{j}")
                    a += bit
                    x = (3 * x + 1) // 2 if bit else x // 2
                else:
                    require(reason == r["reason"] and reason != "pass", f"Rejection mismatch {m}")
            require(x == int(r["x"]) and a == int(r["s"]), f"Endpoint/count {m}")
            require((x < m) == (r["descent"] == "True"), f"Descent label {m}")
            counts[reason] += 1
            depths[stop] += 1
            transitions += stop
            small = dict(m=m, j=stop, s=a, x=x, reason=reason, word=r["word"])
            if stop > max((w["j"] for w in witnesses), default=-1):
                witnesses = [small]
            elif stop == witnesses[0]["j"]:
                witnesses.append(small)
            if reason in ("lower", "upper") and stop > interval_deepest.get(reason, {}).get("j", -1):
                interval_deepest[reason] = small
            if ordinal % 4096 == 0:
                print(f"verified row {n}/{u}: {ordinal + 1}/{len(population)}", flush=True)
        require(next(records, None) is None, "Extra carrier records")
    selected = witnesses + list(interval_deepest.values())
    return dict(
        n=n,
        u=u,
        lower_neighbor=[p, q],
        minimum_cap=cap,
        empty_prefix_interval=[
            (3**u - 2**u + (2**n - 3**u) - 1) // (2**n - 3**u),
            upper_from_start(0) // (2**n - 3**u),
        ],
        records=len(population),
        counts=dict(counts),
        step_zero=depths[0],
        max_depth=max(depths),
        hardest=witnesses,
        transitions=transitions,
        selected=selected,
        certificate_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    summaries = []
    for n, u, p, q in ((485, 306, 84, 53), (1539, 971, 1054, 665)):
        path = args.directory / f"certificate-{n}.csv.gz"
        if not path.exists():
            path = args.directory / f"certificate-{n}.csv"
        summaries.append(verify(path, n, u, p, q))
    result = dict(status="PASS", domain="Saved complete-carrier certificates only", rows=summaries)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
