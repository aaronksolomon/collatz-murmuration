"""Stream the exact all-answer-proper frontier of the typed coarse alphabet."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from collections.abc import Callable
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_coarse import (
    ROWS,
    Candidate,
    Carrier,
    Key,
    Member,
    coarse_key,
    critical_candidate,
    g0_gate,
    g1_index,
    load_sources,
    pin_source,
    prefix_limits,
)
from tools.probe_tra_cover import BASE, Run, check_equal, root_inventory

PREFIX = "TRA-frontier-01"
PREREG = (
    Path(__file__).resolve().parents[1]
    / "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-frontier-01.md"
)
OLD_CASES = BASE / "TRA-coarse-01-cases.jsonl"
OLD_CASES_HASH = "815fa0f41e650e4b48cdda63f39b42dbe0bba60742ee3070194844e052927223"
OLD_CANDIDATES = BASE / "TRA-coarse-01-candidates.csv"
OLD_CANDIDATES_HASH = "d795fc773b69576023b6a688b772162cf0f77b7c39caa8b2f610212d7e7110ba"


def disclosure_threshold(n: int, u: int) -> int:
    denominator = (1 << n) - 3**u
    if denominator <= 1 or not 0 < n - u < u:
        raise ValueError("invalid positive row")
    charge = n + u - (denominator.bit_length() - 1)
    beta = (charge - (n - u)) // 2
    if not 0 <= beta <= u:
        raise ValueError("invalid disclosure threshold")
    return beta


def disclosure_control(n: int, u: int) -> tuple[str, Key]:
    beta = disclosure_threshold(n, u)
    word = "1" * beta + "0" * (n - u) + "1" * (u - beta)
    root = root_inventory(word, (1 << n) - 3**u)[0]
    return word, coarse_key(root.k, root.a, root.r2, root.r3, u, beta, 0)


def aggregate(
    members: list[Member],
    u: int,
    b: int,
    c: int,
    progress: Callable[[int, int], None] | None = None,
) -> dict[Key, Carrier]:
    carriers: dict[Key, Carrier] = {}
    for scanned, member in enumerate(members, 1):
        key = coarse_key(*member[4:], u, b, c)
        if key not in carriers:
            carriers[key] = Carrier(member)
        carriers[key].add(member)
        if progress is not None and scanned % 1000 == 0:
            progress(scanned, len(carriers))
    return carriers


def load_controls(run: Run) -> tuple[dict[tuple[int, int], list[Candidate]], dict[tuple[int, int], dict]]:
    pin_source(run, OLD_CASES, OLD_CASES_HASH)
    pin_source(run, OLD_CANDIDATES, OLD_CANDIDATES_HASH)
    type_only = {}
    with OLD_CASES.open() as handle:
        rows = [json.loads(line) for line in handle]
    check_equal(len(rows), 21, "completed coarse panel size")
    for record in rows:
        if record["precision"] == [0, 0]:
            type_only[tuple(record["row"])] = record
    check_equal(set(type_only), set(ROWS), "both type-only controls")
    pools: dict[tuple[int, int], list[Candidate]] = {row: [] for row in ROWS}
    run.state.update(phase="candidate_replay", candidate_replays=0)
    with OLD_CANDIDATES.open(newline="") as handle:
        for rec in csv.DictReader(handle):
            row = int(rec["n"]), int(rec["u"])
            if row not in ROWS:
                raise ArithmeticError("unexpected candidate row")
            candidate = Candidate(
                int(rec["x"]),
                int(rec["k"]),
                int(rec["A"]),
                rec["prefix"],
                tuple(json.loads(rec["states"])),
                bool(int(rec["prefix_inside"])),
                bool(int(rec["row_type"])),
            )
            check_equal(
                candidate, critical_candidate(candidate.x, *row, ROWS[row][0]), "pinned candidate prefix replay"
            )
            pools[row].append(candidate)
            run.state["candidate_replays"] += 1
            run.tick()
    for row, pool in pools.items():
        check_equal([candidate.x for candidate in pool], list(range(1, ROWS[row][0] + 1)), "complete candidate panel")
    return pools, type_only


def main() -> int:  # noqa: C901
    run = Run(PREFIX, 120, 64 * 1024**2)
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
            "gates_evaluated",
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
    cases, witnesses, frontier = run.open("cases.jsonl"), run.open("witnesses.jsonl"), run.open("frontier.jsonl")
    try:
        run.emit(
            {
                "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                "coarse_helper_sha256": hashlib.sha256(
                    Path(__file__).with_name("probe_tra_coarse.py").read_bytes()
                ).hexdigest(),
                "preregistration": str(PREREG),
                "preregistration_sha256": hashlib.sha256(PREREG.read_bytes()).hexdigest(),
                "membership_recovery": "Filter the pinned root membership source by row and exact coarse key.",
                "stopping_rule": (
                    "For each b below the proved beta threshold, scan c=0..u through the first nonproper answer."
                ),
            }
        )
        run.tick(True)
        source, original = load_sources(run)
        del original
        pools, type_only = load_controls(run)
        for (n, u), members in source.items():
            beta, upper = disclosure_threshold(n, u), ROWS[n, u][0]
            word, control_key = disclosure_control(n, u)
            control_members = []
            run.state.update(phase="beta_control", row=[n, u], beta=beta)
            for scanned, member in enumerate(members, 1):
                if coarse_key(*member[4:], u, beta, 0) == control_key:
                    control_members.append(member)
                if scanned % 1000 == 0:
                    run.state["control_scanned"] = scanned
                    run.tick()
            check_equal(len(control_members), 1, "beta singleton source control")
            witnesses.write(
                json.dumps(
                    {
                        "kind": "beta_singleton",
                        "row": [n, u],
                        "beta": beta,
                        "word": word,
                        "key": control_key,
                        "words": 1,
                        "proper": False,
                        "members": control_members,
                        "not_computed_region": "all b>=beta, all c>=0",
                    },
                    separators=(",", ":"),
                )
                + "\n"
            )
            previous_bad: int | None = None
            previous_unbounded = True
            for b in range(beta):
                first_bad, passed = None, []
                for c in range(u + 1):
                    run.state.update(
                        phase="aggregate", row=[n, u], precision=[b, c], aggregated=0, answer_count=0, case_counts={}
                    )

                    def progress(scanned: int, size: int) -> None:
                        run.state.update(aggregated=scanned, answer_count=size)
                        run.tick()

                    carriers = aggregate(members, u, b, c, progress)
                    offenders = [key for key, carrier in carriers.items() if not carrier.proper]
                    all_proper = not offenders
                    evaluate_gates = all_proper or (b, c) == (0, 0)
                    index = g1_index(pools[n, u], u, b, c) if evaluate_gates else {}
                    parent_index = g1_index(pools[n, u], u, b, 0) if evaluate_gates else {}
                    parent_gates: dict[Key, int] = {}
                    counts = Counter()
                    selected: dict[str, dict] = {}
                    run.state.update(phase="answers", case_counts=counts)
                    least_offender = min(offenders, key=lambda key: (carriers[key].words, key)) if offenders else None
                    for key, carrier in carriers.items():
                        k, a, r2, r3 = key
                        fine, profile, rotation, phase = carrier.representative[:4]
                        record = {
                            "row": [n, u],
                            "precision": [b, c],
                            "key": key,
                            "words": carrier.words,
                            "necklaces": len(carrier.profiles),
                            "phases": len(carrier.phases),
                            "proper": carrier.proper,
                            "gates_evaluated": evaluate_gates,
                            "representative": {
                                "profile": profile,
                                "rotation": rotation,
                                "phase": phase,
                                "fine_carrier": fine,
                            },
                        }
                        gate_fields: list[int | str] = [""] * 7
                        counts["answers"] += 1
                        counts["words"] += carrier.words
                        counts["proper" if carrier.proper else "nonproper"] += 1
                        counts["largest_carrier"] = max(counts["largest_carrier"], carrier.words)
                        if evaluate_gates:
                            gate = g0_gate(key, u, b, c, upper)
                            g0, g1 = gate["window"]["count"], len(index.get(key, ()))
                            pkey = k, a, r2, 0
                            if pkey not in parent_gates:
                                parent_gates[pkey] = g0_gate(pkey, u, b, 0, upper)["window"]["count"]
                            pg0, pg1 = parent_gates[pkey], len(parent_index.get(pkey, ()))
                            if g1 > g0 or g0 > pg0 or g1 > pg1:
                                raise ArithmeticError("candidate refinement monotonicity failure")
                            gain0, gain1 = int(c > 0 and not g0 and pg0 > 0), int(c > 0 and not g1 and pg1 > 0)
                            gate_fields = [gate["initial"]["count"], g0, g1, pg0, pg1, gain0, gain1]
                            record.update(
                                g0=gate,
                                g1_candidates=index.get(key, ()),
                                parent_counts=[pg0, pg1],
                                phase_gains=[gain0, gain1],
                            )
                            counts["largest_g1_family"] = max(counts["largest_g1_family"], g1)
                            previous = selected.get("strongest_g1_survivor")
                            if g1 and (
                                previous is None
                                or (g1, carrier.words) > (len(previous["g1_candidates"]), previous["words"])
                            ):
                                selected["strongest_g1_survivor"] = record
                                witnesses.write(
                                    json.dumps({"kind": "strongest_g1_survivor", **record}, separators=(",", ":"))
                                    + "\n"
                                )
                            for label, retained, gain in (("g0", g0, gain0), ("g1", g1, gain1)):
                                disposition = "survivor" if retained else "reject"
                                counts[f"{label}_{disposition}"] += 1
                                counts[f"{label}_{disposition}_words"] += carrier.words
                                counts[f"{label}_phase_gain"] += gain
                                if carrier.proper:
                                    counts[f"proper_{label}_{disposition}"] += 1
                                    counts[f"proper_{label}_phase_gain"] += gain
                                name = f"{label}_{'phase_gain' if gain else disposition}"
                                if name not in selected:
                                    selected[name] = record
                                    witnesses.write(json.dumps({"kind": name, **record}, separators=(",", ":")) + "\n")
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
                                int(evaluate_gates),
                                *gate_fields,
                                profile,
                                rotation,
                                phase,
                                fine,
                            ]
                        )
                        if key == least_offender:
                            witnesses.write(
                                json.dumps(
                                    {"kind": "first_bad_precision_counteranswer", **record}, separators=(",", ":")
                                )
                                + "\n"
                            )
                        run.tick()
                    check_equal(counts["words"], len(members), "complete frontier partition")
                    if (b, c) == (0, 0):
                        old_counts = type_only[n, u]["counts"]
                        check_equal(Counter(counts), Counter(old_counts), "exact type-only coarse control counts")
                    summary = {
                        "row": [n, u],
                        "precision": [b, c],
                        "counts": dict(counts),
                        "all_answers_proper": all_proper,
                        "gates_evaluated": evaluate_gates,
                        "all_proper_g0_phase_gain": all_proper and counts["g0_phase_gain"] > 0,
                        "all_proper_g1_phase_gain": all_proper and counts["g1_phase_gain"] > 0,
                        "all_g0_reject": counts["g0_survivor"] == 0 if evaluate_gates else None,
                        "all_g1_reject": counts["g1_survivor"] == 0 if evaluate_gates else None,
                    }
                    cases.write(json.dumps(summary, separators=(",", ":")) + "\n")
                    run.emit({"kind": "case_complete", **summary})
                    run.state["cases_done"] = run.state.get("cases_done", 0) + 1
                    run.tick(True)
                    if not all_proper:
                        first_bad = c
                        break
                    passed.append(c)
                if not previous_unbounded and (first_bad is None or first_bad > previous_bad):
                    raise ArithmeticError("all-answer-proper downset monotonicity failed")
                previous_bad, previous_unbounded = first_bad, first_bad is None
                boundary = {
                    "row": [n, u],
                    "b": b,
                    "beta": beta,
                    "first_nonproper_c": first_bad,
                    "passed_c": passed,
                    "all_c_through_u_proper": first_bad is None,
                    "larger_c_disposition": "same clipped alphabet as c=u"
                    if first_bad is None
                    else "nonproper by refinement",
                    "b_ge_beta_disposition": "nonproper by proved singleton; not enumerated",
                }
                frontier.write(json.dumps(boundary, separators=(",", ":")) + "\n")
                run.emit({"kind": "frontier_complete", **boundary})
                run.tick(True)
            prefix_limits.cache_clear()
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
