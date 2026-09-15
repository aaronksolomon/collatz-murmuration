"""Stream a bounded quotient audit of the completed critical-root alphabet."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Run, check_equal, crt, progression, root_inventory
from tools.probe_tra_sync import ceil_div

PREFIX = "TRA-coarse-01"
MEMBERS = BASE / "TRA-root-01-members.csv"
CLASSES = BASE / "TRA-root-01-classes.csv"
PREREG = (
    Path(__file__).resolve().parents[1]
    / "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-coarse-01.md"
)
MEMBERS_HASH = "e6c95f148c1dcdab8a53967dff9e10c503b512ffb038243ee53cea97d9673f1d"
CLASSES_HASH = "adf924ac29df196efa298f123e6636cd95a5f33c8598dbecfa026d144dbba32b"
ROWS = {(21, 13): (807, 203490), (22, 13): (312, 497420)}
Key = tuple[int, int, int, int]
Member = tuple[int, int, int, int, int, int, int, int]


def precision_panel(n: int, u: int, upper: int) -> list[tuple[int, int]]:
    """The integer-defined panel, including type-only and exact controls."""
    z = n - u
    if z < 2 or upper < 1:
        raise ValueError("invalid panel parameters")
    pairs = {(0, 0), (z, 0), (n, u)}
    for b in (z - 2, z - 1):
        c, modulus = 0, 1 << b
        while modulus <= upper:
            c += 1
            modulus *= 3
        pairs.update((b, value) for value in range(c + 2))
    return sorted(pairs)


def coarse_key(k: int, a: int, r2: int, r3: int, u: int, b: int, c: int) -> Key:
    if min(k, a, b, c) < 0 or a > min(k, u):
        raise ValueError("invalid observation or precision")
    return k, a, r2 % (1 << min(b, k)), r3 % (3 ** min(c, u - a))


def decoded_prefix(residue: int, bits: int) -> str:
    """Decode exactly the observed dyadic precision, allowing residue zero."""
    if bits < 0:
        raise ValueError("negative dyadic precision")
    value = residue % (1 << bits)
    prefix = []
    for _ in range(bits):
        bit = value % 2
        prefix.append(str(bit))
        value = (3 * value + 1) // 2 if bit else value // 2
    return "".join(prefix)


@cache
def prefix_limits(bits: int, residue: int, upper: int) -> tuple[str, int, int]:
    known = decoded_prefix(residue, bits)
    a, rho, lower, last = 0, 0, 1, upper
    for j, symbol in enumerate(known, 1):
        bit = int(symbol)
        a += bit
        rho = 3**bit * rho + (1 << (j - 1)) * bit
        lower = max(lower, ceil_div((1 << j) - rho, 3**a))
        last = min(last, ((1 << j) * upper - rho) // 3**a)
    return known, lower, last


def g0_gate(key: Key, u: int, b: int, c: int, upper: int) -> dict:
    k, a, r2, r3 = key
    b_eff, c_eff = min(b, k), min(c, u - a)
    m2, m3 = 1 << b_eff, 3**c_eff
    residue = crt(r2, m2, r3, m3)
    initial = progression(residue, m2 * m3, 1, upper)
    known, lower, last = prefix_limits(b_eff, r2, upper)
    window = progression(residue, m2 * m3, lower, last)
    return {
        "known": known,
        "initial": initial,
        "window": window,
        "branch": "crt_reject" if not initial["count"] else "prefix_reject" if not window["count"] else "survivor",
    }


@dataclass(frozen=True, slots=True)
class Candidate:
    x: int
    k: int
    a: int
    prefix: str
    states: tuple[int, ...]
    inside: bool
    row_type: bool


def critical_candidate(x: int, n: int, u: int, upper: int) -> Candidate:
    """G1: first-critical type and prefix windows only; never full closure."""
    denominator = (1 << n) - 3**u
    if x < 1 or denominator <= 1 or upper < 1:
        raise ValueError("invalid candidate row or window")
    threshold = n + u - (denominator.bit_length() - 1)
    value, a, prefix, states = x, 0, [], [x]
    while len(prefix) + a < threshold:
        bit = value % 2
        prefix.append(str(bit))
        a += bit
        value = (3 * value + 1) // 2 if bit else value // 2
        states.append(value)
    k = len(prefix)
    return Candidate(
        x,
        k,
        a,
        "".join(prefix),
        tuple(states),
        all(1 <= s <= upper for s in states),
        k <= n and a <= u and k - a <= n - u,
    )


def g1_index(candidates: list[Candidate], u: int, b: int, c: int) -> dict[Key, tuple[int, ...]]:
    groups: dict[Key, list[int]] = {}
    for candidate in candidates:
        if candidate.inside and candidate.row_type:
            key = coarse_key(candidate.k, candidate.a, candidate.x, candidate.x, u, b, c)
            groups.setdefault(key, []).append(candidate.x)
    return {key: tuple(values) for key, values in groups.items()}


@dataclass(slots=True)
class Carrier:
    representative: Member
    words: int = 0
    profiles: set[int] = field(default_factory=set)
    phases: set[int] = field(default_factory=set)

    def add(self, member: Member) -> None:
        self.words += 1
        self.profiles.add(member[1])
        self.phases.add(member[3])

    @property
    def proper(self) -> bool:
        return len(self.profiles) >= 2 and len(self.phases) >= 2


def pin_source(run: Run, path: Path, expected: str) -> None:
    digest = hashlib.sha256()
    run.state.update(phase="source_pin", source=str(path))
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024**2), b""):
            digest.update(chunk)
            run.tick()
    check_equal(digest.hexdigest(), expected, "coarse source SHA-256")
    run.emit({"source": str(path), "sha256": expected})


def load_sources(run: Run) -> tuple[dict[tuple[int, int], list[Member]], dict[tuple[int, int, int], tuple[int, ...]]]:
    pin_source(run, MEMBERS, MEMBERS_HASH)
    pin_source(run, CLASSES, CLASSES_HASH)
    members = {row: [] for row in ROWS}
    original = {}
    run.state.update(phase="load_members")
    with MEMBERS.open(newline="") as handle:
        for rec in csv.DictReader(handle):
            n, u = int(rec["n"]), int(rec["u"])
            if (n, u) not in members:
                raise ArithmeticError("unexpected source row")
            member = tuple(int(rec[name]) for name in ("carrier", "profile", "rotation", "phase", "k", "A", "r2", "r3"))
            members[n, u].append(member)
            run.state["queries"] += 1
            if run.state["queries"] % 1000 == 0:
                run.tick()
    check_equal(run.state["queries"], 700910, "complete source membership domain")
    for row, (_, count) in ROWS.items():
        check_equal(len(members[row]), count, "row membership count")
    run.state.update(phase="load_original_classes", original_classes=0)
    with CLASSES.open(newline="") as handle:
        for rec in csv.DictReader(handle):
            key = tuple(int(rec[name]) for name in ("n", "u", "carrier"))
            if key in original:
                raise ArithmeticError("duplicate original carrier identifier")
            original[key] = tuple(
                int(rec[name]) for name in ("words", "necklaces", "phases", "proper", "initial", "retained")
            )
            run.state["original_classes"] += 1
            if run.state["original_classes"] % 1000 == 0:
                run.tick()
    return members, original


def main() -> int:  # noqa: C901
    run = Run(PREFIX, 180, 256 * 1024**2)
    answers = csv.writer(run.open("answers.csv"))
    answers.writerow(
        [
            "n",
            "u",
            "b",
            "c",
            "k",
            "A",
            "b_eff",
            "c_eff",
            "r2",
            "r3",
            "words",
            "necklaces",
            "phases",
            "proper",
            "g0_initial",
            "g0_retained",
            "g1_retained",
            "g0_parent_retained",
            "g1_parent_retained",
            "g0_phase_gain",
            "g1_phase_gain",
            "profile",
            "rotation",
            "phase",
            "fine_carrier",
        ]
    )
    candidate_csv = csv.writer(run.open("candidates.csv"))
    candidate_csv.writerow(
        ["n", "u", "x", "k", "A", "prefix", "prefix_inside", "row_type", "first_window_failure", "states"]
    )
    cases = run.open("cases.jsonl")
    witnesses = run.open("witnesses.jsonl")
    try:
        run.emit(
            {
                "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                "preregistration": str(PREREG),
                "preregistration_sha256": hashlib.sha256(PREREG.read_bytes()).hexdigest(),
                "observation": "(k,A,r2 mod 2^min(b,k),r3 mod 3^min(c,u-A))",
                "membership_recovery": (
                    "Filter the pinned complete source by row and the exact coarse observation key; "
                    "no physical word is removed by candidate gates."
                ),
            }
        )
        check_equal(
            sum(len(precision_panel(n, u, upper)) for (n, u), (upper, _) in ROWS.items()), 21, "locked panel size"
        )
        run.tick(True)
        source, original = load_sources(run)
        replayed = 0
        for (n, u), members in source.items():
            upper, _ = ROWS[n, u]
            pool = []
            run.state.update(phase="candidate_prefixes", row=[n, u])
            for x in range(1, upper + 1):
                candidate = critical_candidate(x, n, u, upper)
                pool.append(candidate)
                failure = next((i for i, value in enumerate(candidate.states) if not 1 <= value <= upper), None)
                candidate_csv.writerow(
                    [
                        n,
                        u,
                        x,
                        candidate.k,
                        candidate.a,
                        candidate.prefix,
                        int(candidate.inside),
                        int(candidate.row_type),
                        failure,
                        json.dumps(candidate.states, separators=(",", ":")),
                    ]
                )
                run.tick()
            for b, c in precision_panel(n, u, upper):
                run.state.update(phase="aggregate", precision=[b, c], aggregated=0, answer_count=0)
                carriers: dict[Key, Carrier] = {}
                for member in members:
                    key = coarse_key(*member[4:], u, b, c)
                    if key not in carriers:
                        carriers[key] = Carrier(member)
                    carrier = carriers[key]
                    carrier.add(member)
                    run.state["aggregated"] += 1
                    if run.state["aggregated"] % 1000 == 0:
                        run.state["answer_count"] = len(carriers)
                        run.tick()
                if (b, c) == (n - u, 0):
                    extreme = root_inventory("0" * (n - u) + "1" * u, (1 << n) - 3**u)[0]
                    control_key = coarse_key(extreme.k, extreme.a, extreme.r2, extreme.r3, u, b, c)
                    control = carriers[control_key]
                    check_equal((control.words, control.proper), (1, False), "extreme-word overdisclosure control")
                    run.emit(
                        {
                            "kind": "overdisclosure_control",
                            "row": [n, u],
                            "key": control_key,
                            "words": control.words,
                            "proper": control.proper,
                        }
                    )
                index, parent_index = g1_index(pool, u, b, c), g1_index(pool, u, b, 0)
                parent_gates: dict[Key, int] = {}
                counts = Counter()
                selected: dict[str, dict] = {}
                run.state.update(phase="answers", case_counts=counts)
                for key, carrier in carriers.items():
                    k, a, r2, r3 = key
                    gate = g0_gate(key, u, b, c, upper)
                    g0, g1 = gate["window"]["count"], len(index.get(key, ()))
                    if g1 > g0:
                        raise ArithmeticError("G1 increased coarse G0 candidates")
                    pkey = k, a, r2, 0
                    if pkey not in parent_gates:
                        parent_gates[pkey] = g0_gate(pkey, u, b, 0, upper)["window"]["count"]
                    pg0, pg1 = parent_gates[pkey], len(parent_index.get(pkey, ()))
                    if g0 > pg0 or g1 > pg1:
                        raise ArithmeticError("ternary refinement increased candidate count")
                    gain0, gain1 = int(c > 0 and not g0 and pg0 > 0), int(c > 0 and not g1 and pg1 > 0)
                    fine, profile, rotation, phase = carrier.representative[:4]
                    if (b, c) == (n, u):
                        actual = (
                            carrier.words,
                            len(carrier.profiles),
                            len(carrier.phases),
                            int(carrier.proper),
                            gate["initial"]["count"],
                            g0,
                        )
                        check_equal(actual, original[n, u, fine], "full-alphabet exact carrier/G0 replay")
                        check_equal(g1, g0, "full prefix makes G1 identical to G0")
                        replayed += 1
                    record = {
                        "row": [n, u],
                        "precision": [b, c],
                        "key": key,
                        "words": carrier.words,
                        "necklaces": len(carrier.profiles),
                        "phases": len(carrier.phases),
                        "proper": carrier.proper,
                        "g0": gate,
                        "g1_candidates": index.get(key, ()),
                        "parent_counts": [pg0, pg1],
                        "phase_gains": [gain0, gain1],
                        "representative": {
                            "profile": profile,
                            "rotation": rotation,
                            "phase": phase,
                            "fine_carrier": fine,
                        },
                    }
                    answers.writerow(
                        [
                            n,
                            u,
                            b,
                            c,
                            k,
                            a,
                            min(b, k),
                            min(c, u - a),
                            r2,
                            r3,
                            carrier.words,
                            len(carrier.profiles),
                            len(carrier.phases),
                            int(carrier.proper),
                            gate["initial"]["count"],
                            g0,
                            g1,
                            pg0,
                            pg1,
                            gain0,
                            gain1,
                            profile,
                            rotation,
                            phase,
                            fine,
                        ]
                    )
                    counts["answers"] += 1
                    counts["words"] += carrier.words
                    counts["proper" if carrier.proper else "nonproper"] += 1
                    for label, retained, gain in (("g0", g0, gain0), ("g1", g1, gain1)):
                        branch = "survivor" if retained else "reject"
                        counts[f"{label}_{branch}"] += 1
                        counts[f"{label}_{branch}_words"] += carrier.words
                        counts[f"{label}_phase_gain"] += gain
                        if carrier.proper:
                            counts[f"proper_{label}_{branch}"] += 1
                            counts[f"proper_{label}_phase_gain"] += gain
                        witness_key = f"{'proper' if carrier.proper else 'nonproper'}_{label}_{branch}"
                        if witness_key not in selected:
                            selected[witness_key] = record
                            witnesses.write(json.dumps({"kind": witness_key, **record}, separators=(",", ":")) + "\n")
                        if gain and f"{label}_phase_gain" not in selected:
                            selected[f"{label}_phase_gain"] = record
                            witnesses.write(
                                json.dumps({"kind": f"{label}_phase_gain", **record}, separators=(",", ":")) + "\n"
                            )
                    for label, metric in (("largest_carrier", carrier.words), ("largest_g1_family", g1)):
                        if metric > counts[label]:
                            counts[label] = metric
                            selected[label] = record
                            witnesses.write(json.dumps({"kind": label, **record}, separators=(",", ":")) + "\n")
                    if not carrier.proper and (
                        "least_nonproper" not in selected or carrier.words < selected["least_nonproper"]["words"]
                    ):
                        selected["least_nonproper"] = record
                        witnesses.write(json.dumps({"kind": "least_nonproper", **record}, separators=(",", ":")) + "\n")
                    run.tick()
                check_equal(counts["words"], len(members), "complete coarse partition")
                all_proper = counts["nonproper"] == 0
                summary = {
                    "row": [n, u],
                    "precision": [b, c],
                    "upper": upper,
                    "counts": dict(counts),
                    "all_answers_proper": all_proper,
                    "all_proper_g0_phase_gain": all_proper and counts["g0_phase_gain"] > 0,
                    "all_proper_g1_phase_gain": all_proper and counts["g1_phase_gain"] > 0,
                    "all_g0_reject": counts["g0_survivor"] == 0,
                    "all_g1_reject": counts["g1_survivor"] == 0,
                }
                cases.write(json.dumps(summary, separators=(",", ":")) + "\n")
                run.emit({"kind": "case_complete", **summary})
                run.state["cases_done"] = run.state.get("cases_done", 0) + 1
                run.tick(True)
            prefix_limits.cache_clear()
        check_equal(replayed, len(original), "complete full-alphabet class replay")
        run.state["replayed_original_classes"] = replayed
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
