"""Stream the exact one-bit connected coarse-query audit on row 22."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from functools import cache
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_coarse import (
    CLASSES,
    CLASSES_HASH,
    MEMBERS,
    MEMBERS_HASH,
    Candidate,
    Carrier,
    Key,
    Member,
    coarse_key,
    critical_candidate,
    g1_index,
    pin_source,
)
from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_sync import first_critical, numerator

PREFIX = "TRA-couple-01"
PREREG = (
    Path(__file__).resolve().parents[1]
    / "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-couple-01.md"
)
FRONTIER = BASE / "TRA-frontier-01-answers.csv"
FRONTIER_HASH = "ab34e6157f2c22b46e9d7c008a46253237e0a51c339bca52feb67fef00f9d179"
NECKLACES = BASE / "TRA-root-01-necklaces.jsonl"
NECKLACES_HASH = "373af0b1dae91695c7f7befe1ad67f0dcf931ab2ff9eb3be90485282299006bb"
N, U, UPPER, FIRST_C = 22, 13, 312, 4
CHARGE = N + U - ((2**N - 3**U).bit_length() - 1)


def step(value: int) -> int:
    if value < 1:
        raise ValueError("positive integer state required")
    return (3 * value + 1) // 2 if value % 2 else value // 2


def boundary_jet(first: tuple[int, int], second: tuple[int, int], bit: int, charge: int) -> str:
    """Decode the physical suffix past the first critical endpoint."""
    k, a = first
    k1, a1 = second
    if bit not in (0, 1) or min(k, k1) < 1 or not bit <= a <= k or not 0 <= a1 <= k1:
        raise ValueError("invalid critical types or connecting bit")
    overshoot = k + a - charge
    if overshoot not in (0, 1):
        raise ValueError("invalid first-critical overshoot")
    deficit = 1 + bit - overshoot
    choices = (("",), ("0", "1"), ("1", "00", "01"))[deficit]
    matches = [word for word in choices if (len(word), word.count("1")) == (k1 - k + 1, a1 - a + bit)]
    if len(matches) != 1:
        raise ValueError("second type is not a connected first-critical extension")
    return matches[0]


def baseline_from_pair(first: Key, second: Key, u: int, first_c: int) -> Key:
    """Pull back the two unclipped answers to same-root precision (2,c+1)."""
    k, a, bit, r3 = first
    k1, a1, next_bit, r31 = second
    if (
        first_c < 0
        or min(k, k1) < 1
        or bit not in (0, 1)
        or next_bit not in (0, 1)
        or u - a < first_c + 1
        or u - a1 < first_c + 1 + bit
    ):
        raise ValueError("the baseline decoder requires unclipped precisions")
    ternary, remainder = divmod(2 * r31 - bit, 3**bit)
    if remainder:
        raise ValueError("second ternary residue is incompatible with the connecting bit")
    ternary %= 3 ** (first_c + 1)
    if ternary % (3**first_c) != r3:
        raise ValueError("inconsistent first-root ternary residue")
    dyadic = pow(3**bit, -1, 4) * (2 * next_bit - bit) % 4
    return k, a, dyadic, ternary


def transported_candidates(first: tuple[int, ...], second: tuple[int, ...]) -> tuple[int, ...]:
    second_set = set(second)
    return tuple(x for x in first if step(x) in second_set)


def query_status(nonproper: int, survivors: int, endpoint_reject: int, baseline_reject: int) -> tuple[bool, bool, str]:
    """Every physical child counts, including an arithmetically rejected one."""
    if min(nonproper, survivors, endpoint_reject, baseline_reject) < 0:
        raise ValueError("negative query counter")
    admissible = nonproper == 0
    winning = admissible and survivors == 0
    disposition = (
        "inadmissible"
        if not admissible
        else "winning"
        if winning
        else "endpoint_gain_survivor"
        if endpoint_reject
        else "baseline_rejection_survivor"
        if baseline_reject
        else "nonfiring"
    )
    return admissible, winning, disposition


def jet_check(candidate: Candidate, jet: str, upper: int) -> dict:
    """Independent endpoint-bit/window test, without second-root lookup."""
    if upper < 1 or set(jet) - {"0", "1"}:
        raise ValueError("invalid endpoint jet or window")
    value = candidate.states[-1]
    bits, states = [], [value]
    for _ in jet:
        bits.append(str(value % 2))
        value = step(value)
        states.append(value)
    actual = "".join(bits)
    type_pass = actual == jet
    window_pass = all(1 <= x <= upper for x in states)
    return {
        "x": candidate.x,
        "actual_jet": actual,
        "extra_states": states,
        "type_pass": type_pass,
        "window_pass": window_pass,
        "disposition": "type" if not type_pass else "window" if not window_pass else "survivor",
    }


@cache
def inverse(value: int, modulus: int) -> int:
    return pow(value, -1, modulus)


def physical_observation(word: str, u: int, charge: int) -> Key:
    if set(word) - {"0", "1"} or word.count("1") != u:
        raise ValueError("invalid fixed-composition word")
    k, a = first_critical(word, charge)
    return (
        k,
        a,
        -inverse(3**a, 2**k) * numerator(word[:k]) % (2**k),
        inverse(2 ** (len(word) - k), 3 ** (u - a)) * numerator(word[k:]) % (3 ** (u - a)),
    )


@dataclass(slots=True)
class Child:
    identifier: int
    parent: Key
    second: Key
    baseline: Key
    jet: str
    carrier: Carrier
    members: list[tuple[int, int, int, int, int]] = field(default_factory=list)

    def add(self, first: Member, second: Member) -> None:
        self.carrier.add(first)
        self.members.append((first[1], first[2], first[3], first[0], second[0]))


def load_panel(run: Run) -> dict[Key, dict[str, int]]:
    pin_source(run, FRONTIER, FRONTIER_HASH)
    panel: dict[Key, dict[str, int]] = {}
    partition_count = 0
    with FRONTIER.open(newline="") as handle:
        for scanned, rec in enumerate(csv.DictReader(handle), 1):
            if tuple(int(rec[k]) for k in ("n", "u", "b", "c")) == (N, U, 1, FIRST_C):
                partition_count += 1
                check_equal(int(rec["proper"]), 1, "first partition properness")
                if int(rec["g1_retained"]):
                    key = tuple(int(rec[k]) for k in ("k", "A", "r2", "r3"))
                    if key in panel:
                        raise ArithmeticError("duplicate first-answer key")
                    panel[key] = {k: int(rec[k]) for k in ("words", "necklaces", "phases", "g1_retained")}
            if scanned % 1000 == 0:
                run.state.update(phase="frontier_panel", source_cursor=scanned)
                run.tick()
    check_equal((partition_count, len(panel)), (604, 70), "locked first-answer panel")
    check_equal(sum(rec["words"] for rec in panel.values()), 71940, "locked selected words")
    return panel


def load_members(run: Run) -> dict[tuple[int, int], Member]:
    pin_source(run, MEMBERS, MEMBERS_HASH)
    pin_source(run, CLASSES, CLASSES_HASH)
    members: dict[tuple[int, int], Member] = {}
    counts: Counter[tuple[int, int]] = Counter()
    with MEMBERS.open(newline="") as handle:
        for scanned, rec in enumerate(csv.DictReader(handle), 1):
            row = int(rec["n"]), int(rec["u"])
            counts[row] += 1
            if row == (N, U):
                member = tuple(int(rec[k]) for k in ("carrier", "profile", "rotation", "phase", "k", "A", "r2", "r3"))
                identity = member[1], member[2]
                if identity in members:
                    raise ArithmeticError("duplicate physical rooted source word")
                members[identity] = member
            if scanned % 1000 == 0:
                run.state.update(phase="load_members", source_cursor=scanned, selected_row_records=len(members))
                run.tick()
    check_equal(dict(counts), {(21, 13): 203490, (22, 13): 497420}, "complete rooted source")
    return members


def load_words(run: Run) -> dict[int, tuple[str, int]]:
    pin_source(run, NECKLACES, NECKLACES_HASH)
    words = {}
    counts: Counter[tuple[int, ...]] = Counter()
    with NECKLACES.open() as handle:
        for scanned, line in enumerate(handle, 1):
            rec = json.loads(line)
            row = tuple(rec["row"])
            counts[row] += 1
            if row == (N, U, N - U):
                if rec["profile"] in words:
                    raise ArithmeticError("duplicate canonical profile")
                words[rec["profile"]] = rec["word"], rec["phase"]
            if scanned % 1000 == 0:
                run.state.update(phase="load_necklaces", source_cursor=scanned)
                run.tick()
    check_equal(dict(counts), {(21, 13, 8): 9690, (22, 13, 9): 22610}, "complete necklace source")
    return words


def main() -> int:  # noqa: C901
    run = Run(PREFIX, 120, 128 * 1024**2)
    members_out = csv.writer(run.open("members.csv"))
    members_out.writerow(["parent", "child", "profile", "rotation", "phase", "fine_first", "fine_second"])
    cases_out = csv.writer(run.open("cases.csv"))
    case_fields = [
        "parent",
        "key",
        "words",
        "children",
        "nonproper",
        "baseline_reject",
        "endpoint_reject",
        "second_empty",
        "raw_joint_only",
        "endpoint_joint_only",
        "survivors",
        "admissible",
        "winning",
        "disposition",
    ]
    cases_out.writerow(case_fields)
    child_out = run.open("children.jsonl")
    prefix_out = run.open("candidate-prefixes.jsonl")
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path(__file__).with_name("probe_tra_coarse.py"),
            Path(__file__).with_name("probe_tra_cover.py"),
            Path(__file__).with_name("probe_tra_sync.py"),
        ):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        run.emit(
            {
                "row": [N, U],
                "upper": UPPER,
                "first_precision": [1, FIRST_C],
                "second_precision": "(1,5+first_bit)",
                "baseline": [2, FIRST_C + 1],
                "member_schema": ["profile", "rotation", "phase", "fine_first", "fine_second"],
            }
        )
        run.tick(True)
        panel = load_panel(run)
        source, words = load_members(run), load_words(run)
        pool = [critical_candidate(x, N, U, UPPER) for x in range(1, UPPER + 1)]
        by_x = {candidate.x: candidate for candidate in pool}
        for candidate in pool:
            prefix_out.write(json.dumps(asdict(candidate), separators=(",", ":")) + "\n")
            run.tick()
        first_index = g1_index(pool, U, 1, FIRST_C)
        baseline_index = g1_index(pool, U, 2, FIRST_C + 1)
        second_indices = {c: g1_index(pool, U, 1, c) for c in (5, 6)}
        parent_ids = {key: i for i, key in enumerate(sorted(panel))}
        parents: dict[Key, Carrier] = {}
        children: dict[tuple[Key, Key], Child] = {}
        alternate_keys: dict[tuple[Key, str], tuple[Key, Key]] = {}
        selected = 0
        for scanned, first in enumerate(source.values(), 1):
            first_key = coarse_key(*first[4:], U, 1, FIRST_C)
            if first_key not in panel:
                if scanned % 1000 == 0:
                    run.state.update(phase="join_members", source_cursor=scanned, comparisons=selected)
                    run.tick()
                continue
            profile, rotation = first[1:3]
            second = source[profile, (rotation + 1) % N]
            canonical, phase = words[profile]
            check_equal(
                (len(canonical), canonical.count("1"), first[3], second[3]), (N, U, phase, phase), "word source"
            )
            word = canonical[rotation:] + canonical[:rotation]
            shifted = word[1:] + word[:1]
            check_equal(physical_observation(word, U, CHARGE), first[4:], "first physical observation")
            check_equal(physical_observation(shifted, U, CHARGE), second[4:], "second physical observation")
            bit = int(word[0])
            check_equal(bit, first_key[2], "physically disclosed connecting bit")
            check_equal(
                2 * numerator(shifted) - 3**bit * numerator(word), (2**N - 3**U) * bit, "rooted affine transport"
            )
            second_c = 5 + bit
            check_equal(min(second_c, U - second[5]), second_c, "unclipped second ternary precision")
            second_key = coarse_key(*second[4:], U, 1, second_c)
            baseline = coarse_key(*first[4:], U, 2, 5)
            check_equal(baseline_from_pair(first_key, second_key, U, FIRST_C), baseline, "same-root pullback")
            jet = boundary_jet(first_key[:2], second_key[:2], bit, CHARGE)
            check_equal((word + word)[first[4] : first[4] + len(jet)], jet, "physical endpoint-jet decoder")
            full_key, alternate = (first_key, second_key), (baseline, jet)
            previous = alternate_keys.setdefault(alternate, full_key)
            check_equal(previous, full_key, "baseline-plus-jet determines full child")
            if full_key not in children:
                children[full_key] = Child(len(children), first_key, second_key, baseline, jet, Carrier(first))
                if len(children) > 1260:
                    raise ArithmeticError("theoretical child budget exceeded")
                run.emit(
                    {
                        "kind": "child_discovered",
                        "child": children[full_key].identifier,
                        "parent": parent_ids[first_key],
                        "first_key": first_key,
                        "second_key": second_key,
                        "baseline": baseline,
                        "jet": jet,
                    }
                )
            child = children[full_key]
            check_equal((child.baseline, child.jet), alternate, "full child determines baseline-plus-jet")
            child.add(first, second)
            parents.setdefault(first_key, Carrier(first)).add(first)
            members_out.writerow(
                [parent_ids[first_key], child.identifier, profile, rotation, phase, first[0], second[0]]
            )
            selected += 1
            run.state.update(
                phase="join_members",
                source_cursor=scanned,
                comparisons=selected,
                last_profile=profile,
                last_rotation=rotation,
                children=len(children),
                queries=selected,
            )
            run.tick()
        check_equal(selected, 71940, "complete selected physical population")
        check_equal(set(parents), set(panel), "all selected first answers")
        parent_counts: dict[Key, Counter] = {key: Counter() for key in panel}
        total = Counter()
        for child in children.values():
            parent, second = child.parent, child.second
            first_candidates = first_index.get(parent, ())
            baseline_candidates = baseline_index.get(child.baseline, ())
            second_candidates = second_indices[5 + parent[2]].get(second, ())
            joint = transported_candidates(first_candidates, second_candidates)
            check_equal(
                joint, transported_candidates(baseline_candidates, second_candidates), "shared-baseline transport"
            )
            checks = [jet_check(by_x[x], child.jet, UPPER) for x in baseline_candidates]
            jet_candidates = tuple(check["x"] for check in checks if check["disposition"] == "survivor")
            check_equal(jet_candidates, joint, "independent endpoint-jet predicate")
            if not child.jet:
                check_equal(joint, baseline_candidates, "zero-deficit null control")
            if len(joint) > 1:
                raise ArithmeticError("child candidate pinning budget exceeded")
            flags = {
                "children": 1,
                "words": child.carrier.words,
                "nonproper": int(not child.carrier.proper),
                "baseline_reject": int(not baseline_candidates),
                "endpoint_reject": int(bool(baseline_candidates) and not joint),
                "second_empty": int(not second_candidates),
                "raw_joint_only": int(bool(first_candidates) and bool(second_candidates) and not joint),
                "endpoint_joint_only": int(bool(baseline_candidates) and bool(second_candidates) and not joint),
                "survivors": int(bool(joint)),
            }
            parent_counts[parent].update(flags)
            total.update(flags)
            child_out.write(
                json.dumps(
                    {
                        "child": child.identifier,
                        "parent": parent_ids[parent],
                        "first_key": parent,
                        "second_key": second,
                        "second_c": 5 + parent[2],
                        "baseline_key": child.baseline,
                        "jet": child.jet,
                        "words": child.carrier.words,
                        "necklaces": len(child.carrier.profiles),
                        "phases": len(child.carrier.phases),
                        "proper": child.carrier.proper,
                        "first_candidates": first_candidates,
                        "baseline_candidates": baseline_candidates,
                        "second_candidates": second_candidates,
                        "joint_candidates": joint,
                        "jet_checks": checks,
                        "flags": flags,
                        "members": child.members,
                    },
                    separators=(",", ":"),
                )
                + "\n"
            )
            run.state.update(phase="child_gates", last_child=child.identifier, child_totals=dict(total))
            run.tick()
        query_totals = Counter()
        for parent in sorted(panel):
            carrier, expected, counts = parents[parent], panel[parent], parent_counts[parent]
            check_equal(
                (carrier.words, len(carrier.profiles), len(carrier.phases)),
                (expected["words"], expected["necklaces"], expected["phases"]),
                "complete parent membership",
            )
            check_equal(len(first_index.get(parent, ())), expected["g1_retained"], "first gate replay")
            check_equal(counts["words"], carrier.words, "child partition exhausts parent")
            deficit = 1 + parent[2] - (parent[0] + parent[1] - CHARGE)
            if counts["children"] > 6 * (deficit + 1) or counts["survivors"] > 2:
                raise ArithmeticError("parent branching/candidate budget exceeded")
            admissible, winning, disposition = query_status(
                counts["nonproper"], counts["survivors"], counts["endpoint_reject"], counts["baseline_reject"]
            )
            result = {
                "parent": parent_ids[parent],
                "key": json.dumps(parent),
                **dict(counts),
                "admissible": int(admissible),
                "winning": int(winning),
                "disposition": disposition,
            }
            cases_out.writerow([result.get(name, 0) for name in case_fields])
            query_totals[disposition] += 1
            run.emit({"kind": "parent_complete", **result})
            run.state.update(
                phase="parent_cases", parents_done=sum(query_totals.values()), query_totals=dict(query_totals)
            )
            run.tick(True)
        check_equal(sum(query_totals.values()), 70, "complete parent-query panel")
        run.emit(
            {
                "kind": "complete_summary",
                "parents": 70,
                "physical_words": selected,
                "child_totals": dict(total),
                "query_totals": dict(query_totals),
            }
        )
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
