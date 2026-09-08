"""Stream the complete potentially proper three-root spacing inventory."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import resource
import signal
import sys
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from functools import cache
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_ia142_ed1 import _word_from_bridge
from tools.probe_tra_c01 import positive_cell_mass
from tools.probe_tra_sync import (
    BASE,
    PANEL,
    SOURCE,
    SOURCE_HASH,
    ceil_div,
    check_equal,
    crt,
    first_critical,
    numerator,
    observe,
    progression,
    two_edge_states,
)
from tools.probe_tra_sync_prefix import prefix_window

PREFIX = "TRA-cover-01"


@cache
def inverse(value: int, modulus: int) -> int:
    return pow(value, -1, modulus)


@dataclass(frozen=True, slots=True)
class Root:
    word: str
    k: int
    a: int
    prefix: str
    r2: int
    r3: int


def root_inventory(word: str, denominator: int) -> tuple[Root, ...]:
    n, u = len(word), word.count("1")
    threshold = n + u - (denominator.bit_length() - 1)
    result = []
    for rotation in range(n):
        rooted = word[rotation:] + word[:rotation]
        k, a = first_critical(rooted, threshold)
        p, s = rooted[:k], rooted[k:]
        q2, q3 = 1 << k, 3 ** (u - a)
        r2 = (-inverse(3**a, q2) * numerator(p)) % q2
        r3 = (inverse(1 << (n - k), q3) * numerator(s)) % q3
        rho = numerator(rooted)
        check_equal(rho * inverse(denominator, q2) % q2, r2, "rational dyadic replay")
        check_equal(rho * inverse(denominator, q3) % q3, r3, "rational ternary replay")
        result.append(Root(rooted, k, a, p, r2, r3))
    return tuple(result)


def eligible_types(roots: tuple[Root, ...]) -> list[dict]:
    groups: dict[tuple[int, int], dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for rotation, root in enumerate(roots):
        groups[root.k, root.a][root.prefix].append(rotation)
    return [
        {"k": k, "A": a, "prefixes": dict(prefixes), "eligible": len(prefixes) >= 3}
        for (k, a), prefixes in sorted(groups.items())
    ]


@dataclass(frozen=True, slots=True)
class ArcObservation:
    k: int
    a: int
    remaining: int
    lengths: tuple[int, int, int]
    weights: tuple[int, int, int]
    arc_rho: tuple[int, int]
    dyadic: tuple[int, int, int]
    ternary: tuple[int, int, int]
    known: str
    h: int
    b: int
    hidden_residue: int
    diameter: int

    def full_key(self) -> tuple:
        return (self.k, self.a, self.lengths, self.weights, self.arc_rho, self.dyadic, self.ternary)

    def reduced_key(self) -> tuple:
        return self.lengths, self.k, self.a, self.known, self.hidden_residue


def observe_arcs(roots: tuple[Root, ...], rotation: int, l1: int, l2: int) -> tuple[str, ArcObservation | None]:
    n, m = len(roots), l1 + l2
    if not (l1 > 0 and l2 > 0 and m < n):
        raise ValueError("arcs must be positive with a nonempty omitted arc")
    selected = tuple(roots[(rotation + offset) % n] for offset in (0, l1, m))
    if len({(r.k, r.a) for r in selected}) != 1:
        return "different_type", None
    if len({r.prefix for r in selected}) != 3:
        return "repeated_prefix", None
    first = selected[0]
    k, a, word = first.k, first.a, first.word
    if m + k >= n:
        return "decoded_overlap", None
    known, hidden = word[: m + k], word[m + k :]
    h, b = len(hidden), hidden.count("1")
    remaining = word.count("1") - a
    modulus = 3**remaining
    diameter = ((1 << (h - b)) - 1) * (3**b - (1 << b))
    if diameter < modulus:
        return "decoded_diameter", None
    left, right = word[:l1], word[l1:m]
    weights = (left.count("1"), right.count("1"), word[m:].count("1"))
    arc_rho = numerator(left), numerator(right)
    # The hidden residue is derived from observable data; H is only a replay oracle.
    hidden_residue = (inverse(1 << m, modulus) * ((1 << (n - k)) * first.r3 - 3**b * numerator(known[k:]))) % modulus
    check_equal(hidden_residue, numerator(hidden) % modulus, "hidden residue decoder")
    denominator = (1 << n) - 3 ** word.count("1")
    for i, (length, weight, rho) in enumerate(zip((l1, l2), weights[:2], arc_rho)):
        check_equal(
            (1 << length) * numerator(selected[i + 1].word) - 3**weight * numerator(selected[i].word),
            denominator * rho,
            "exact arc transport",
        )
    return "undecoded", ArcObservation(
        k,
        a,
        remaining,
        (l1, l2, n - m),
        weights,
        arc_rho,
        tuple(r.r2 for r in selected),
        tuple(r.r3 for r in selected),
        known,
        h,
        b,
        hidden_residue,
        diameter,
    )


def state_equalities(positions: tuple[int, ...], ones: tuple[int, ...], nums: tuple[int, ...]) -> set[int]:
    fixed = set()
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            coefficient = 3 ** ones[i] * (1 << positions[j]) - 3 ** ones[j] * (1 << positions[i])
            constant = nums[j] * (1 << positions[i]) - nums[i] * (1 << positions[j])
            if not coefficient:
                raise ArithmeticError("equal slopes at distinct cuts")
            if constant % coefficient == 0:
                fixed.add(constant // coefficient)
    return fixed


def arc_states(
    k: int,
    remaining: int,
    lengths: tuple[int, int],
    weights: tuple[int, int],
    arc_rho: tuple[int, int],
    dyadic: tuple[int, int, int],
    ternary: tuple[int, int, int],
    upper: int,
) -> dict:
    """TRA-S2 for arbitrary positive arc lengths, without the omitted edge."""
    if min(lengths) <= 0 or upper < 1 or k < 0 or remaining < 0:
        raise ValueError("invalid arc/window parameters")
    for length, weight in zip(lengths, weights):
        if not 0 <= weight <= length:
            raise ValueError("invalid arc weight")
    q2, q3 = 1 << k, 3**remaining
    g2 = [progression(crt(a, q2, b, q3), q2 * q3, 1, upper) for a, b in zip(dyadic, ternary)]
    positions = (0, lengths[0], sum(lengths))
    ones = (0, weights[0], sum(weights))
    nums = (0, arc_rho[0], 3 ** weights[1] * arc_rho[0] + (1 << lengths[0]) * arc_rho[1])
    deep = 1 << (k + positions[2])
    r2 = inverse(3 ** ones[2], deep) * ((1 << positions[2]) * dyadic[2] - nums[2]) % deep
    residue, modulus = crt(r2, deep, ternary[0], q3), deep * q3
    lower = max(ceil_div((1 << j) - c, 3**a) for j, a, c in zip(positions, ones, nums))
    last = min(((1 << j) * upper - c) // 3**a for j, a, c in zip(positions, ones, nums))

    def states(x: int) -> list[int]:
        result = []
        for j, a, c, r2, r3 in zip(positions, ones, nums, dyadic, ternary):
            value, rem = divmod(3**a * x + c, 1 << j)
            check_equal(rem, 0, "integer state transport")
            check_equal(value % q2, r2, "dyadic state replay")
            check_equal(value % q3, r3, "ternary state replay")
            result.append(value)
        return result

    states(residue)
    fixed = state_equalities(positions, ones, nums)
    window = progression(residue, modulus, lower, last)
    removed = sorted(x for x in fixed if lower <= x <= last and (x - residue) % modulus == 0)
    count = window["count"] - len(removed)
    examples = []
    if count:
        value = window["first"]
        while value in fixed:
            value += modulus
        examples.append(states(value))
    return {
        "g2": g2,
        "g2_counts": [item["count"] for item in g2],
        "g3": window,
        "fixed_points": sorted(fixed),
        "removed": removed,
        "g3_count": count,
        "survivor_examples": examples,
    }


def all_state_gates(obs: ArcObservation, upper: int) -> dict:
    result = arc_states(
        obs.k,
        obs.remaining,
        obs.lengths[:2],
        obs.weights[:2],
        obs.arc_rho,
        obs.dyadic,
        obs.ternary,
        upper,
    )
    if not all(result["g2_counts"]):
        check_equal(result["g3_count"], 0, "coupling cannot restore a root miss")
        result.update(branch="g2_reject", retained=0)
    elif not result["g3_count"]:
        result.update(branch="g3_reject", retained=0)
    else:
        prog = result["g3"]
        prefix = prefix_window(obs.known, prog["residue"], prog["modulus"], upper, result["survivor_examples"][0][0])
        interval = prefix["prefix_progression"]
        lower, last = max(prog["lower"], interval["lower"]), min(prog["upper"], interval["upper"])
        joined = progression(prog["residue"], prog["modulus"], lower, last)
        removed = [
            x for x in result["fixed_points"] if lower <= x <= last and (x - prog["residue"]) % prog["modulus"] == 0
        ]
        retained = joined["count"] - len(removed)
        result.update(
            prefix=prefix,
            final_progression=joined,
            retained=retained,
            branch="prefix_reject" if retained == 0 else "survivor",
        )
    return result


class Run:
    """Small shared streaming harness; all generated files are exclusive-create."""

    def __init__(self, prefix: str, seconds: float = 300, data_cap: int = 768 * 1024**2) -> None:
        self.prefix, self.seconds, self.data_cap = prefix, seconds, data_cap
        self.started, self.last_tick = time.monotonic(), 0.0
        self.handles: dict[str, TextIO] = {}
        self.signals: list[int] = []
        self.state: dict = {"status": "running", "phase": "init", "queries": 0}
        for sig in (signal.SIGINT, signal.SIGTERM):
            signal.signal(sig, lambda value, _frame: self.signals.append(value))
        self.json_handle = self.open("events.jsonl")
        self.emit({"command": sys.argv, "seed": None})

    def open(self, suffix: str) -> TextIO:
        handle = (BASE / f"{self.prefix}-{suffix}").open("x", newline="")
        self.handles[suffix] = handle
        return handle

    def emit(self, record: dict) -> None:
        self.json_handle.write(json.dumps(record, separators=(",", ":")) + "\n")

    def tick(self, force: bool = False) -> None:
        now = time.monotonic()
        if not force and now - self.last_tick < 1.5:
            return
        self.last_tick = now
        for handle in self.handles.values():
            handle.flush()
            os.fsync(handle.fileno())
        self.state.update(
            elapsed=round(now - self.started, 3),
            rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if sys.platform == "darwin" else 1024),
            data_bytes=sum(os.fstat(h.fileno()).st_size for h in self.handles.values()),
        )
        path = BASE / f"{self.prefix}-checkpoint.json"
        temporary = path.with_suffix(".tmp")
        temporary.write_text(json.dumps(self.state) + "\n")
        temporary.replace(path)
        print(json.dumps(self.state), flush=True)
        if self.state["status"] == "running" and (
            self.signals
            or now - self.started > self.seconds
            or self.state["rss_bytes"] > 3 * 1024**3
            or self.state["data_bytes"] > self.data_cap
            or self.state["queries"] > 18_201_050
        ):
            raise TimeoutError("signal or resource cap")

    def finish(self, error: Exception | None = None) -> int:
        self.state["status"] = (
            "complete" if error is None else "partial" if isinstance(error, TimeoutError) else "invalid"
        )
        if error:
            self.state["error"] = repr(error)
        self.emit(dict(self.state))
        self.tick(True)
        for handle in self.handles.values():
            handle.close()
        return 0 if error is None else 2


def load_profiles(run: Run) -> dict[tuple[int, int, int], list[tuple[int, str, int]]]:
    digest = hashlib.sha256()
    run.state["phase"] = "source_hash"
    with SOURCE.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024**2), b""):
            digest.update(chunk)
            run.tick()
    check_equal(digest.hexdigest(), SOURCE_HASH, "source pin")
    run.emit(
        {
            "source": str(SOURCE),
            "sha256": digest.hexdigest(),
            "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        }
    )
    records = {key: [] for key in PANEL}
    mechanical = {
        key: numerator("".join(map(str, _word_from_bridge([0] * (key[1] + 1), u=key[1], z=key[2])))) for key in PANEL
    }
    run.state.update(phase="load", source_scanned=0)
    with SOURCE.open(newline="") as handle:
        for rec in csv.DictReader(handle):
            run.state["source_scanned"] += 1
            key = tuple(int(rec[c]) for c in ("n", "u", "z"))
            if key in records:
                n, u, z = key
                denominator = (1 << n) - 3**u
                check_equal(int(rec["denominator"]), denominator, "denominator")
                word = "".join(map(str, _word_from_bridge(json.loads(rec["bridge"]), u=u, z=z)))
                mass = sum(positive_cell_mass(g, u=u, z=z) for g in json.loads(rec["ideal"]))
                phase = int(rec["flat_endpoint"])
                check_equal(numerator(word), mechanical[key] - 4 * mass, "numerator/mass")
                check_equal((1 + PANEL[key][1] * mass) % denominator, phase, "canonical phase")
                records[key].append((int(rec["profile_index"]), word, phase))
            if run.state["source_scanned"] % 1000 == 0:
                run.tick()
    for key, values in records.items():
        check_equal(len(values), PANEL[key][0], "profile count")
        check_equal(len({word for _, word, _ in values}), len(values), "unique words")
        check_equal(len({p for p, _, _ in values}), len(values), "unique profiles")
    return records


@dataclass(slots=True)
class Carrier:
    identifier: int
    obs: ArcObservation
    members: list[tuple[int, int, int]] = field(default_factory=list)


def main() -> int:  # noqa: C901
    run = Run(PREFIX)
    members = csv.writer(run.open("members.csv"))
    members.writerow(["n", "u", "l1", "l2", "carrier", "profile", "rotation", "phase", "k", "A", "Q", "hidden_residue"])
    classes = csv.writer(run.open("classes.csv"))
    classes.writerow(
        ["n", "u", "l1", "l2", "carrier", "words", "necklaces", "phases", "branch", "g2_min", "g3_count", "retained"]
    )
    row_out = run.open("rows.jsonl")
    spacing_out = run.open("spacings.jsonl")
    proper_out = run.open("proper.jsonl")
    inventory_out = run.open("inventory.jsonl")
    necklace_out = run.open("necklaces.jsonl")
    try:
        run.tick(True)
        profiles = load_profiles(run)
        for key, values in profiles.items():
            n, u, z = key
            denominator, upper = (1 << n) - 3**u, ((1 << z) * (3**u - (1 << u))) // ((1 << n) - 3**u)
            roots_by_profile = {}
            flags = {}
            run.state.update(phase="root_inventory", row=key)
            for profile, word, phase in values:
                roots = root_inventory(word, denominator)
                types = eligible_types(roots)
                roots_by_profile[profile] = roots
                flags[profile] = {
                    "row": key,
                    "profile": profile,
                    "word": word,
                    "phase": phase,
                    "eligible": any(t["eligible"] for t in types),
                    "proper": 0,
                    "reject": 0,
                    "survive": 0,
                    "consecutive": 0,
                }
                inventory_out.write(
                    json.dumps(
                        {"row": key, "profile": profile, "word": word, "phase": phase, "types": types},
                        separators=(",", ":"),
                    )
                    + "\n"
                )
                run.state["inventory_profiles"] = len(roots_by_profile)
                run.tick()
            totals = Counter()
            next_id, worst = 0, -1
            for m in range(2, z):
                for l1 in range(1, m):
                    l2 = m - l1
                    counts = Counter()
                    carriers = {}
                    reverse = {}
                    run.state.update(phase="queries", spacing=[l1, l2], spacing_counts=counts)
                    for profile, _, phase in values:
                        roots = roots_by_profile[profile]
                        for rotation in range(n):
                            run.state["queries"] += 1
                            counts["queries"] += 1
                            gate, obs = observe_arcs(roots, rotation, l1, l2)
                            counts[gate] += 1
                            if (l1, l2) == (1, 1) and obs is not None:
                                old_gate, old = observe(roots[rotation].word, denominator)
                                check_equal(old_gate, "eligible", "consecutive gate")
                                check_equal(
                                    (old.k, old.a, old.known, old.hidden_residue, old.dyadic, old.ternary),
                                    (obs.k, obs.a, obs.known, obs.hidden_residue, obs.dyadic, obs.ternary),
                                    "consecutive observation replay",
                                )
                            if obs is not None:
                                full, reduced = obs.full_key(), obs.reduced_key()
                                if full in reverse:
                                    check_equal(reverse[full], reduced, "full key determines reduced key")
                                else:
                                    reverse[full] = reduced
                                if reduced not in carriers:
                                    carriers[reduced] = Carrier(next_id, obs)
                                    next_id += 1
                                carrier = carriers[reduced]
                                check_equal(carrier.obs.full_key(), full, "reduced key determines full key")
                                carrier.members.append((profile, rotation, phase))
                                members.writerow(
                                    [
                                        n,
                                        u,
                                        l1,
                                        l2,
                                        carrier.identifier,
                                        profile,
                                        rotation,
                                        phase,
                                        obs.k,
                                        obs.a,
                                        obs.known,
                                        obs.hidden_residue,
                                    ]
                                )
                            run.tick()
                    run.state["phase"] = "complete_carriers"
                    for carrier in carriers.values():
                        obs = carrier.obs
                        necklaces = {p for p, _, _ in carrier.members}
                        phases = {p for _, _, p in carrier.members}
                        proper = len(necklaces) >= 2 and len(phases) >= 2
                        counts["carriers"] += 1
                        counts["max_words"] = max(counts["max_words"], len(carrier.members))
                        decision = {}
                        branch = "singleton" if len(carrier.members) == 1 else "nonproper"
                        if proper:
                            counts["proper"] += 1
                            decision = all_state_gates(obs, upper)
                            branch = decision["branch"]
                            if (l1, l2) == (1, 1):
                                old = two_edge_states(
                                    obs.k, obs.remaining, obs.weights[:2], obs.dyadic, obs.ternary, upper
                                )
                                for name in ("g2_counts", "g3", "g3_count", "fixed_points", "survivor_examples"):
                                    check_equal(decision[name], old[name], "consecutive state replay")
                            record = {
                                "row": key,
                                "carrier": carrier.identifier,
                                "observation": asdict(obs),
                                "members": carrier.members,
                                "states": decision,
                                "upper": upper,
                            }
                            proper_out.write(json.dumps(record, separators=(",", ":")) + "\n")
                            if decision["retained"] > worst or decision["g3_count"]:
                                worst = max(worst, decision["retained"])
                                run.emit({"kind": "worst_or_late_carrier", **record})
                            for profile in necklaces:
                                flags[profile]["proper"] += 1
                                flags[profile]["survive" if branch == "survivor" else "reject"] += 1
                                if (l1, l2) == (1, 1):
                                    flags[profile]["consecutive"] += 1
                        counts[branch] += 1
                        classes.writerow(
                            [
                                n,
                                u,
                                l1,
                                l2,
                                carrier.identifier,
                                len(carrier.members),
                                len(necklaces),
                                len(phases),
                                branch,
                                min(decision.get("g2_counts", [-1])),
                                decision.get("g3_count", -1),
                                decision.get("retained", -1),
                            ]
                        )
                        run.tick()
                    check_equal(counts["queries"], n * len(values), "spacing completeness")
                    if (l1, l2) == (1, 1):
                        expected = (1318, 1318, 0, 2069) if n == 21 else (6739, 6738, 1, 9175)
                        check_equal(
                            (
                                counts["proper"],
                                counts["g2_reject"],
                                counts["prefix_reject"],
                                sum(bool(f["consecutive"]) for f in flags.values()),
                            ),
                            expected,
                            "consecutive baseline",
                        )
                    spacing_out.write(json.dumps({"row": key, "spacing": [l1, l2], "counts": dict(counts)}) + "\n")
                    for name, value in counts.items():
                        totals[name] = max(totals[name], value) if name.startswith("max_") else totals[name] + value
                    run.tick(True)
            dispositions = Counter()
            for record in flags.values():
                branch = (
                    "proper_reject"
                    if record["reject"]
                    else "proper_survive"
                    if record["survive"]
                    else ("eligible_nonproper" if record["eligible"] else "no_eligible")
                )
                record["disposition"] = branch
                dispositions[branch] += 1
                necklace_out.write(json.dumps(record, separators=(",", ":")) + "\n")
            summary = {
                "row": key,
                "counts": dict(totals),
                "necklaces": dict(dispositions),
                "proper_covered": sum(bool(f["proper"]) for f in flags.values()),
                "survivor_covered": sum(bool(f["survive"]) for f in flags.values()),
                "eligible_necklaces": sum(f["eligible"] for f in flags.values()),
                "upper": upper,
            }
            row_out.write(json.dumps(summary) + "\n")
            run.emit({"kind": "row_complete", **summary})
            run.state["rows_done"] = run.state.get("rows_done", 0) + 1
            run.tick(True)
        check_equal(run.state["queries"], 18_201_050, "complete locked query domain")
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
