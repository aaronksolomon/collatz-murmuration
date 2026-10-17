"""Independent fixed-domain verification of the delivered CPR1/24 evidence.

No author mathematical functions are imported. No new domain is explored.
"""

import argparse
import json
import signal
import time
from collections import Counter
from collections.abc import Callable
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path

X = (
    7,
    11,
    47,
    71,
    107,
    161,
    121,
    175,
    263,
    395,
    593,
    445,
    167,
    251,
    377,
    283,
    481,
    361,
    271,
    143,
    215,
    323,
    485,
    221,
    83,
    125,
    17,
)
E = (1, 1, 1, 1, 1, 2, 2, 1, 1, 1, 2, 3, 1, 1, 2, 1, 2, 2, 1, 1, 1, 1, 4, 3, 1, 3, 2)
SEVEN = (
    (0, 1),
    tuple(range(2, 7)),
    tuple(range(7, 16)),
    tuple(range(16, 19)),
    tuple(range(19, 23)),
    (23, 24, 25),
    (26,),
)
FIVE = ((0, 1, 26), (23, 24, 25, 2, 3, 4, 5, 6), SEVEN[2], SEVEN[3], SEVEN[4])
D = 2**43 - 3**27
RHO = sum(3 ** (26 - t) * 2 ** (43 * t // 27) for t in range(27))
ROUNDS = Path(__file__).resolve().parents[2]
CR = ROUNDS / "cr14"


def require(test: bool, message: str) -> None:
    if not test:
        raise ValueError(message)


def odd_step(x: int) -> tuple[int, int]:
    require(x > 0 and x % 2 == 1, "not a positive odd source")
    y, e = 3 * x + 1, 0
    while y % 2 == 0:
        y //= 2
        e += 1
    return y, e


def evaluate(ids: tuple[int, ...]) -> dict:
    require(sorted(ids) == list(range(27)), "not the fixed edge inventory")
    starts = [X[i] for i in ids]
    ends = []
    prefix = 0
    heights, caps, failures = [], [], []
    for t, i in enumerate(ids):
        y, actual = odd_step(X[i])
        require(actual == E[i], "wrong valuation")
        ends.append(y)
        h = 43 * t // 27 - prefix
        cap = (RHO * (1 if t == 0 else 2 ** (h + 1)) - 1) // D if h >= 0 else None
        heights.append(h)
        caps.append(cap)
        if h < 0:
            failures.append((t, "height", X[i], h))
        elif X[i] > cap:
            failures.append((t, "cap", X[i], cap))
        prefix += E[i]
    require(prefix == 43, "wrong exponent sum")
    require(sum(starts) == sum(ends) and prod(starts) == prod(ends), "scalar failure")
    bad = [t for t in range(27) if ends[t] != starts[(t + 1) % 27]]
    return {
        "joins": 27 - len(bad),
        "bad": bad,
        "legal": min(heights) >= 0,
        "admitted": not failures,
        "first_failure": failures[0] if failures else None,
        "word": [E[i] for i in ids],
        "max_height": max(heights),
        "caps": caps,
    }


def necklace(word: list[int]) -> tuple[int, ...]:
    return min(tuple(word[t:] + word[:t]) for t in range(len(word)))


def component_audit(checkpoint: Callable[[int], None]) -> dict:
    expected = json.loads((CR / "2026-10-17-cr14-MARTEN14-01-files/seams720-summary.json").read_text())
    counts, first = Counter(), Counter()
    admitted, gains, legal_gains = [], 0, 0
    for completed, tail in enumerate(permutations(range(1, 7)), 1):
        order = (0,) + tail
        ids = tuple(i for j in order for i in SEVEN[j])
        row = evaluate(ids)
        name = "".join(chr(65 + j) for j in order)
        counts[f"{row['joins']}/{int(row['legal'])}/{int(row['admitted'])}"] += 1
        first["admitted" if row["admitted"] else row["first_failure"][1]] += 1
        gains += row["joins"] > 20
        legal_gains += row["legal"] and row["joins"] > 20
        if row["joins"] > 20:
            require(row["first_failure"][1] == "cap", "unexpected gainer classification")
        if row["admitted"]:
            admitted.append({"order": name, "bad": row["bad"], "word": row["word"]})
        if completed % 100 == 0:
            checkpoint(completed)
    require(dict(counts) == expected["counts_joins_legality_cap"], "MARTEN census differs")
    require(first == {"admitted": 4, "height": 24, "cap": 692}, "ROWAN first-failure census differs")
    require(gains == 216 and legal_gains == 29, "join-gain census differs")
    require({r["order"] for r in admitted} == {r["order"] for r in expected["cap_accepted"]}, "admitted orders differ")
    require(len({necklace(r["word"]) for r in admitted}) == 4, "admitted necklace discrepancy")
    source_count, end_count = Counter(X), Counter(odd_step(x)[0] for x in X)
    overlap = sum(min(c, end_count[x]) for x, c in source_count.items())
    require(overlap == 22, "endpoint matching bound differs")
    five_words = set()
    for tail in permutations(range(1, 5)):
        ids = tuple(i for j in (0,) + tail for i in FIVE[j])
        row = evaluate(ids)
        require(row["joins"] == 22 and not row["admitted"], "five-chain discrepancy")
        five_words.add(necklace(row["word"]))
        # Fixed verification of the author's all-cyclic-root rejection claim.
        for t in range(27):
            require(not evaluate(ids[t:] + ids[:t])["admitted"], "cyclic-root cap claim fails")
    require(len(five_words) == 24, "five-chain necklaces differ")
    return {
        "seven_orders": 720,
        "counts_joins_legality_cap": dict(counts),
        "first_encountered_failure": dict(first),
        "raw_improving": gains,
        "height_legal_improving": legal_gains,
        "admitted": admitted,
        "five_chain_orders": 24,
        "five_chain_rotation_checks": 648,
        "fixed_inventory_max_joins": overlap,
    }


def four_source_audit(checkpoint: Callable[[int], None]) -> dict:
    delivered = json.loads((CR / "2026-10-17-cr14-MINK14-03-files/compact-results.json").read_text())
    caps = evaluate(tuple(range(27)))["caps"]
    cases, checked = [], 0
    for case in delivered["cases"]:
        free = case["free"]
        grids = []
        for i in free:
            grid = {}
            for x in range(1, min(caps[i], 700) + 1, 2):
                y, e = odd_step(x)
                if e == E[i] and y <= 700:
                    grid[x] = y
            grids.append(grid)
        require([len(g) for g in grids] == case["grid_sizes"], "native grids differ")
        outside = [i for i in range(27) if i not in free]
        out_y = [odd_step(X[i])[0] for i in outside]
        m0 = sum(out_y) - sum(X[i] for i in outside)
        numerator, denominator = prod(out_y), prod(X[i] for i in outside)
        found = []
        for roots3 in product(*(tuple(g) for g in grids[:3])):
            checked += 1
            require(checked <= 200000, "fixed verification ceiling")
            if checked % 10000 == 0:
                checkpoint(checked)
            ends3 = tuple(grids[j][x] for j, x in enumerate(roots3))
            required_moment = -m0 - sum(y - x for x, y in zip(roots3, ends3))
            last, rem = divmod(2 ** E[free[3]] * required_moment - 1, 3 - 2 ** E[free[3]])
            if rem or last not in grids[3]:
                continue
            roots = roots3 + (last,)
            ends = ends3 + (grids[3][last],)
            if numerator * prod(ends) != denominator * prod(roots):
                continue
            full = list(X)
            for i, x in zip(free, roots):
                full[i] = x
            ys = [odd_step(x)[0] for x in full]
            require(sum(full) == sum(ys) and prod(full) == prod(ys), "full scalar replay")
            bad = [i for i in range(27) if ys[i] != full[(i + 1) % 27]]
            require(
                all(
                    sorted(full[i] for i in free if E[i] == e) == sorted(X[i] for i in free if E[i] == e)
                    for e in {E[i] for i in free}
                ),
                "new type inventory unexpectedly found",
            )
            found.append({"roots": list(roots), "bad": bad})
        require(
            sorted(found, key=lambda r: r["roots"]) == sorted(case["witnesses"], key=lambda r: r["roots"]),
            "MINK complete witness set differs",
        )
        cases.append({"free": free, "grid_sizes": list(map(len, grids)), "survivors": len(found)})
    return {"method": "three-root enumeration, fourth eliminated by moment", "root_triples": checked, "cases": cases}


def neutral_pair_audit(checkpoint: Callable[[int], None]) -> dict:
    # Independent coverage order: all four-A subsets, single inverse-B lookup.
    a = [(k, Fraction((6 * k + 5) * (6 * k + 7), (4 * k + 3) * (8 * k + 9))) for k in range(1, 91) if k % 3]
    b = {Fraction((20 * m + 15) * (16 * m + 13), (30 * m + 23) * (6 * m + 5)): m for m in range(1, 91) if m % 3 == 1}
    hits, count = [], 0
    for subset in combinations(a, 4):
        count += 1
        if count % 10000 == 0:
            checkpoint(count)
        ratio = prod((v for _, v in subset), start=Fraction(1))
        if ratio in b:
            hits.append([*(k for k, _ in subset), b[ratio]])
    require(count == 487635 and not hits, "ROWAN fixed ratio box differs")
    return {"four_A_subsets": count, "B_options": len(b), "hits": hits}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    require(not args.output.exists(), "refuse to overwrite verification evidence")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("90 second ceiling")))
    signal.alarm(90)
    report = {
        "status": "running",
        "source_baseline": "e09aad84c",
        "checks": {},
        "verifier_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }

    def save() -> None:
        temp = args.output.with_suffix(".tmp")
        temp.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        temp.replace(args.output)

    save()
    try:
        for name, check in (
            ("components", component_audit),
            ("four_sources", four_source_audit),
            ("moment_neutral_pairs", neutral_pair_audit),
        ):
            print("checking", name, flush=True)

            def checkpoint(count: int) -> None:
                report["progress"] = {"check": name, "completed_units": count}
                save()
                print("heartbeat", name, count, flush=True)

            report["checks"][name] = check(checkpoint)
            save()
            print("PASS", name, flush=True)
        report["status"] = "complete"
    except BaseException as exc:
        report["status"] = "failed/partial"
        report["error"] = repr(exc)
        raise
    finally:
        report["seconds"] = time.monotonic() - started
        save()
        print(report["status"], report["seconds"], flush=True)
        signal.alarm(0)


if __name__ == "__main__":
    main()
