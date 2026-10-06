"""Exact forward entrance sieve for the nine capped canonical carriers."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Root, Run, check_equal, numerator
from tools.probe_tra_hidden import pinned_json, trajectory
from tools.probe_tra_realize import canonical_prefix
from tools.probe_tra_root import root_states

PRIMARY = {(100, x): size for x, size in zip((31, 47, 71, 91, 103), (1427, 2165, 3271, 697, 130))}
PRIMARY.update({(149, x): size for x, size in zip((703, 1055, 1583, 2111), (22448, 33688, 50549, 33704))})
CONTROLS = {(46, 167), (65, 703)}


def entrance_candidates(terminal: int, length: int, weight: int, residue: int = 0, modulus: int = 1) -> range:
    """Exact integer/progression envelope, without a state-window filter."""
    if terminal < 1 or length < 0 or not 0 <= weight <= length or modulus < 1:
        raise ValueError("invalid entrance domain")
    power = 3**weight
    low_rho = power - 2**weight
    high_rho = 2 ** (length - weight) * low_rho
    low = max(1, -((high_rho - 2**length * terminal) // power))
    high = (2**length * terminal - low_rho) // power
    first = low + (residue - low) % modulus
    return range(first, high + 1, modulus)


def forward_word(entrance: int, terminal: int, length: int, weight: int) -> tuple[str, str]:
    """Run actual parity, pruning only impossible final one counts."""
    if min(entrance, terminal) < 1 or length < 0 or not 0 <= weight <= length:
        raise ValueError("invalid forward domain")
    value, ones, bits = entrance, 0, []
    for j in range(length):
        bit = value % 2
        ones += bit
        bits.append(str(bit))
        value = (3 * value + 1) // 2 if bit else value // 2
        if not ones <= weight <= ones + length - j - 1:
            return "weight", ""
    return ("terminal", "") if value != terminal else ("accepted", "".join(bits))


def target_geometry(entrances: list[int], target: int) -> str:
    if not entrances:
        return "empty"
    if target in entrances:
        return "match"
    return "internal_missing" if min(entrances) < target < max(entrances) else "outside"


def main() -> int:  # noqa: C901
    run = Run("TRA-entrance-01", 120, 128 * 1024**2)
    candidates = csv.writer(run.open("candidates.csv"))
    candidates.writerow(["n", "u", "x", "entrance", "disposition"])
    fields = [
        "n",
        "u",
        "x",
        "q",
        "N",
        "U",
        "y",
        "V",
        "candidates",
        "positive",
        "canonical",
        "phases",
        "window",
        "status",
        "geometry",
        "window_geometry",
        "minimum",
        "maximum",
        "nearest",
    ]
    cases = csv.DictWriter(run.open("cases.csv"), fieldnames=fields)
    cases.writeheader()
    words = run.open("words.jsonl")
    try:
        run.tick(True)
        preg = Path(
            "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-entrance-01.md"
        )
        for path in (Path(__file__), preg, BASE / "TRA-realize-02-words.jsonl"):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        known = {
            (r["n"], r["x"]): r for r in map(json.loads, (BASE / "TRA-realize-02-words.jsonl").read_text().splitlines())
        }
        source = pinned_json(
            run,
            BASE / "TRA-horizon-01-candidates.jsonl",
            "c9e547c4c9daa248f3d9d3195a1222819b401c95cf913867f3edb088d72de096",
        )
        selected = sorted(
            (r for r in source if r["status"] == "critical" and (r["n"], r["initial"]) in set(PRIMARY) | CONTROLS),
            key=lambda r: (r["n"], r["initial"]),
        )
        check_equal(len(selected), 11, "locked panel")
        totals = Counter()
        primary_attempts = 0
        for rec in selected:
            n, u, x, q, a, prefix, upper = (rec[k] for k in ("n", "u", "initial", "step", "ones", "bits", "V"))
            length, weight, denominator = n - q, u - a, 2**n - 3**u
            check_equal(canonical_prefix(prefix, n, u), True, "canonical observed prefix")
            observed = trajectory(x, prefix)
            y = observed[-1]
            r2 = -pow(3**a, -1, 2**q) * numerator(prefix) % 2**q
            root = Root(prefix + "1" * weight + "0" * (length - weight), q, a, prefix, r2, x % 3**weight)
            pinned = root_states(root, upper)
            check_equal(pinned["retained"], 1, "singleton state")
            check_equal(pinned["prefix"]["prefix_progression"]["first"], x, "pinned entrance")
            interval = entrance_candidates(x, length, weight)
            if (n, x) in PRIMARY:
                check_equal(len(interval), PRIMARY[n, x], "pre-evaluation budget")
            run.emit(
                {
                    "kind": "interval",
                    "n": n,
                    "x": x,
                    "first": interval.start,
                    "stop": interval.stop,
                    "step": interval.step,
                    "prefix": prefix,
                }
            )
            counts = Counter()
            family, phases, window = {}, set(), []
            for entrance in interval:
                status, hidden = forward_word(entrance, x, length, weight)
                if status == "accepted":
                    counts["positive"] += 1
                    if not canonical_prefix(prefix + hidden, n, u):
                        status = "prior"
                    else:
                        states = trajectory(entrance, hidden)
                        check_equal(states[-1], x, "terminal replay")
                        rho = numerator(prefix + hidden)
                        check_equal(3**weight * entrance, 2**length * x - numerator(hidden), "hidden identity")
                        check_equal(rho - denominator * x, 2**q * 3**weight * (y - entrance), "closure identity")
                        check_equal(
                            numerator(hidden) * pow(2**length, -1, 3**weight) % 3**weight,
                            root.r3,
                            "ternary observation",
                        )
                        family[hidden] = entrance
                        phases.add(rho % denominator)
                        valid = all(v <= upper for v in states)
                        if valid:
                            window.append(entrance)
                        words.write(
                            json.dumps(
                                {
                                    "n": n,
                                    "u": u,
                                    "x": x,
                                    "q": q,
                                    "y": y,
                                    "word": prefix + hidden,
                                    "hidden": hidden,
                                    "entrance": entrance,
                                    "states": states,
                                    "window": valid,
                                    "difference": entrance - y,
                                    "canonical_rho_residue": rho % denominator,
                                }
                            )
                            + "\n"
                        )
                        if entrance == y:
                            run.tick(True)
                            raise ArithmeticError("matching entrance: independent cycle audit required")
                counts[status] += 1
                candidates.writerow([n, u, x, entrance, status])
                run.state.update(
                    phase="entrances",
                    n=n,
                    x=x,
                    last_entrance=entrance,
                    next_entrance=entrance + 1,
                    current_counts=dict(counts),
                    queries=run.state["queries"] + 1,
                )
                run.tick()
            if (n, x) in CONTROLS:
                check_equal(
                    {prefix + h: v for h, v in family.items()},
                    {known[n, x]["word"]: known[n, x]["entrance"]},
                    "complete control family",
                )
            else:
                primary_attempts += len(interval)
            status = "proper" if len(phases) >= 2 else "nonproper" if family else "unrealized"
            entrances = list(family.values())
            result = dict(
                n=n,
                u=u,
                x=x,
                q=q,
                N=length,
                U=weight,
                y=y,
                V=upper,
                candidates=len(interval),
                positive=counts["positive"],
                canonical=len(family),
                phases=len(phases),
                window=len(window),
                status=status,
                geometry=target_geometry(entrances, y),
                window_geometry=target_geometry(window, y),
                minimum=min(entrances, default=""),
                maximum=max(entrances, default=""),
                nearest=min((abs(v - y) for v in entrances), default=""),
            )
            cases.writerow(result)
            totals[("control_" if (n, x) in CONTROLS else "primary_") + status] += 1
            run.emit({"kind": "case_complete", **result})
            run.state.update(counts=dict(totals), cases_done=sum(totals.values()), primary_attempts=primary_attempts)
            run.tick(True)
        check_equal(primary_attempts, 148079, "complete primary entrance domain")
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
