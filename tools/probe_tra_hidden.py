"""Exact hidden prehistories of saved pinned critical-root carriers."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path
from typing import Callable

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Run, check_equal, numerator


def trajectory(entrance: int, word: str) -> list[int]:
    if entrance < 1 or set(word) - {"0", "1"}:
        raise ValueError("positive entrance and binary word required")
    states = [entrance]
    for bit in word:
        value = states[-1]
        check_equal(value % 2, int(bit), "actual inverse parity")
        states.append((3 * value + 1) // 2 if bit == "1" else value // 2)
    return states


def prehistories(
    terminal: int,
    length: int,
    weight: int,
    upper: int | None = None,
    progress: Callable[[dict], None] = lambda _r: None,
    admit_suffix: Callable[[int, int], bool] = lambda _depth, _ones: True,
) -> dict[str, int]:
    """Reverse by the last bit; preserve the entire word in each state."""
    if terminal < 1 or length < 0 or (upper is not None and upper < 1):
        raise ValueError("invalid prehistory domain")
    if not 0 <= weight <= length or (upper is not None and terminal > upper):
        return {}
    frontier = [(terminal, "", 0)]
    for depth in range(1, length + 1):
        following = []
        for value, word, ones in frontier:
            options = [(2 * value, "0", ones)]
            if value % 3 == 2:
                options.append(((2 * value - 1) // 3, "1", ones + 1))
            for previous, bit, count in options:
                if (
                    count <= weight <= count + length - depth
                    and (upper is None or previous <= upper)
                    and admit_suffix(depth, count)
                ):
                    following.append((previous, bit + word, count))
        frontier = following
        progress({"depth": depth, "frontier": frontier, "upper": upper})
    return {word: value for value, word, _ in frontier}


def filter_entrances(
    family: dict[str, int], residue: int, modulus: int, prior: Callable[[str], bool]
) -> dict[str, int]:
    if modulus < 1:
        raise ValueError("positive modulus required")
    return {word: v for word, v in family.items() if (v - residue) % modulus == 0 and prior(word)}


def fixed_words(length: int, weight: int):
    for positions in combinations(range(length), weight):
        bits = ["0"] * length
        for j in positions:
            bits[j] = "1"
        yield "".join(bits)


def envelope_contains(x: int, y: int, length: int, weight: int, upper: int) -> bool:
    low = 3**weight - 2**weight
    high = 2 ** (length - weight) * low
    target = 2**length * x - 3**weight * y
    return 1 <= y <= upper and low <= target <= high


def pinned_json(run: Run, path: Path, expected: str) -> list[dict]:
    digest = hashlib.sha256()
    records = []
    with path.open("rb") as handle:
        for line in handle:
            digest.update(line)
            records.append(json.loads(line))
            run.tick()
    check_equal(digest.hexdigest(), expected, "source pin")
    run.emit({"source": str(path), "sha256": digest.hexdigest()})
    return records


def main() -> int:  # noqa: C901
    run = Run("TRA-hidden-01", 120, 64 * 1024**2)
    paths = run.open("paths.jsonl")
    cases = csv.DictWriter(
        run.open("cases.csv"),
        fieldnames=[
            "n",
            "u",
            "carrier",
            "proper",
            "x",
            "y",
            "q",
            "N",
            "U",
            "V",
            "positive",
            "window",
            "envelope",
            "exact_hull",
            "hard",
            "pruned",
            "nearest",
        ],
    )
    cases.writeheader()
    try:
        run.tick(True)
        folder = Path("docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations")
        for path in [folder / "TRA04-forecast-01.md", folder / "TRA-hidden-01.md", Path(__file__)]:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if path.name == "TRA04-forecast-01.md":
                check_equal(digest, "626876e8a18fd82940dca87bc6f922390dbefac5db7722c130d7076fd4b9c818", "forecast pin")
            run.emit({"source": str(path), "sha256": digest})
        check_equal(
            json.loads((BASE / "TRA-root-01-checkpoint.json").read_text())["status"], "complete", "source complete"
        )
        source = pinned_json(
            run,
            BASE / "TRA-root-01-witnesses.jsonl",
            "a76396cab98f1c3937cc9641b8e5845bb4d38fe938f7bf49af560563af9a036a",
        )
        selected = [r for r in source if r["states"]["retained"]]
        del source
        profiles = pinned_json(
            run,
            BASE / "TRA-root-01-necklaces.jsonl",
            "373af0b1dae91695c7f7befe1ad67f0dcf931ab2ff9eb3be90485282299006bb",
        )
        words = {(r["row"][0], r["profile"]): (r["word"], r["phase"]) for r in profiles}
        check_equal(
            Counter((r["row"][0], r["proper"]) for r in selected),
            Counter({(21, True): 17, (21, False): 12, (22, True): 6, (22, False): 7}),
            "panel",
        )
        counts = Counter()
        for record in selected:
            n, u, _ = record["row"]
            q, a, prefix, upper = record["k"], record["A"], record["prefix"], record["upper"]
            check_equal(record["states"]["retained"], 1, "pinned regime")
            x = record["states"]["prefix"]["prefix_progression"]["first"]
            observed = trajectory(x, prefix)
            check_equal(all(1 <= v <= upper for v in observed), True, "observed window")
            y, length, weight = observed[-1], n - q, u - a
            expected = {}
            for profile, rotation, phase in record["members"]:
                word, saved_phase = words[n, profile]
                check_equal(phase, saved_phase, "member phase")
                rooted = word[rotation:] + word[:rotation]
                check_equal(rooted[:q], prefix, "member prefix")
                expected[rooted[q:]] = (profile, rotation, phase)
            origin = {"n": n, "carrier": record["carrier"]}
            run.state.update(origin, phase="inverse")

            def progress(frontier: dict) -> None:
                run.emit({"kind": "frontier", **origin, **frontier})
                run.state["queries"] += len(frontier["frontier"])
                run.tick()

            positive = prehistories(x, length, weight, progress=progress)
            check_equal(set(positive), set(expected), "inverse versus complete physical carrier")
            brute = set()
            for hidden in fixed_words(length, weight):
                if numerator(hidden) * pow(2**length, -1, 3**weight) % 3**weight == record["r3"]:
                    brute.add(hidden)
                run.state["queries"] += 1
                run.tick()
            check_equal(brute, set(expected), "independent fixed-weight residue enumeration")
            window = prehistories(x, length, weight, upper, progress)
            post = {}
            for hidden, entrance in positive.items():
                states = trajectory(entrance, hidden)
                check_equal(states[-1], x, "terminal replay")
                check_equal(3**weight * entrance, 2**length * x - numerator(hidden), "hidden numerator")
                check_equal(
                    numerator(prefix + hidden) - (2**n - 3**u) * x, 2**q * 3**weight * (y - entrance), "closure defect"
                )
                violation = next((j for j, v in enumerate(states) if not 1 <= v <= upper), None)
                if violation is None:
                    post[hidden] = entrance
                paths.write(
                    json.dumps(
                        {
                            **origin,
                            "member": expected[hidden],
                            "hidden": hidden,
                            "entrance": entrance,
                            "states": states,
                            "first_violation": violation,
                            "difference": entrance - y,
                        }
                    )
                    + "\n"
                )
                if entrance == y:
                    raise ArithmeticError("closure match requires independent audit")
            check_equal(window, post, "independent window filters")
            env = envelope_contains(x, y, length, weight, upper)
            entrances = sorted(window.values())
            hard, pruned = bool(window) and env, len(window) < len(positive)
            result = dict(
                n=n,
                u=u,
                carrier=record["carrier"],
                proper=int(record["proper"]),
                x=x,
                y=y,
                q=q,
                N=length,
                U=weight,
                V=upper,
                positive=len(positive),
                window=len(window),
                envelope=int(env),
                exact_hull=int(bool(entrances) and entrances[0] <= y <= entrances[-1]),
                hard=int(hard),
                pruned=int(pruned),
                nearest=min((abs(v - y) for v in entrances), default=""),
            )
            cases.writerow(result)
            label = f"{n}_{'proper' if record['proper'] else 'nonproper'}"
            counts[label + "_cases"] += 1
            for name in ["positive", "window", "hard", "pruned", "envelope", "exact_hull"]:
                counts[label + "_" + name] += result[name]
            run.state["counts"] = dict(counts)
            run.emit({"kind": "case_complete", **result})
            run.tick(True)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
