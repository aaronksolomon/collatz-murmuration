"""Stream exact critical single-root carriers and their proper coverage."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Root, Run, check_equal, crt, load_profiles, progression, root_inventory
from tools.probe_tra_sync_prefix import prefix_window

PREFIX = "TRA-root-01"


def root_key(root: Root) -> tuple:
    return root.k, root.a, root.r2, root.r3


def root_states(root: Root, upper: int) -> dict:
    remaining = root.word.count("1") - root.a
    modulus = (1 << root.k) * 3**remaining
    residue = crt(root.r2, 1 << root.k, root.r3, 3**remaining)
    initial = progression(residue, modulus, 1, upper)
    if not initial["count"]:
        return {"initial": initial, "retained": 0, "branch": "crt_reject"}
    prefix = prefix_window(root.prefix, residue, modulus, upper, initial["first"])
    retained = prefix["prefix_progression"]["count"]
    if retained > initial["count"]:
        raise ArithmeticError("prefix gate increased candidate count")
    return {
        "initial": initial,
        "prefix": prefix,
        "retained": retained,
        "branch": "prefix_reject" if not retained else "survivor",
    }


@dataclass(slots=True)
class RootCarrier:
    identifier: int
    root: Root
    members: list[tuple[int, int, int]] = field(default_factory=list)


def main() -> int:  # noqa: C901
    run = Run(PREFIX, 180, 384 * 1024**2)
    members = csv.writer(run.open("members.csv"))
    members.writerow(["n", "u", "carrier", "profile", "rotation", "phase", "k", "A", "r2", "r3"])
    classes = csv.writer(run.open("classes.csv"))
    classes.writerow(["n", "u", "carrier", "words", "necklaces", "phases", "proper", "branch", "initial", "retained"])
    witnesses = run.open("witnesses.jsonl")
    necklace_out = run.open("necklaces.jsonl")
    row_out = run.open("rows.jsonl")
    try:
        run.tick(True)
        records = load_profiles(run)
        prior_source = BASE / "TRA-cover-01-proper.jsonl"
        prior_checkpoint = json.loads((BASE / "TRA-cover-01-checkpoint.json").read_text())
        check_equal(prior_checkpoint["status"], "complete", "coverage source complete")
        prior_hash = hashlib.sha256()
        prior = []
        with prior_source.open("rb") as handle:
            for line in handle:
                prior_hash.update(line)
                record = json.loads(line)
                if record["states"]["branch"] == "g2_reject":
                    prior.append(record)
                run.tick()
        run.emit(
            {
                "source": str(prior_source),
                "sha256": prior_hash.hexdigest(),
                "expected_projection_checks": len(prior),
                "root_tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            }
        )
        for key, profiles in records.items():
            n, u, z = key
            denominator = (1 << n) - 3**u
            upper = ((1 << z) * (3**u - (1 << u))) // denominator
            run.state.update(phase="root_carriers", row=key)
            carriers: dict[tuple, RootCarrier] = {}
            roots_by_profile = {}
            flags = {}
            reverse = {}
            for profile, word, phase in profiles:
                roots = root_inventory(word, denominator)
                roots_by_profile[profile] = roots
                flags[profile] = {
                    "row": key,
                    "profile": profile,
                    "word": word,
                    "phase": phase,
                    "proper": 0,
                    "reject": 0,
                    "survive": 0,
                    "nonproper": 0,
                    "any_state_survivor": 0,
                }
                for rotation, root in enumerate(roots):
                    full = root_key(root)
                    reduced = root.k, root.a, root.prefix, root.r3
                    if reduced in reverse:
                        check_equal(reverse[reduced], full, "prefix key implies residues")
                    else:
                        reverse[reduced] = full
                    if full not in carriers:
                        carriers[full] = RootCarrier(len(carriers), root)
                    carrier = carriers[full]
                    check_equal(carrier.root.prefix, root.prefix, "dyadic decoder")
                    carrier.members.append((profile, rotation, phase))
                    members.writerow([n, u, carrier.identifier, profile, rotation, phase, *full])
                    run.state["queries"] += 1
                run.tick()
            counts = Counter()
            decisions = {}
            run.state.update(phase="complete_carriers", row_counts=counts)
            worst_words, worst_states = 0, -1
            for full, carrier in carriers.items():
                necklaces = {p for p, _, _ in carrier.members}
                phases = {p for _, _, p in carrier.members}
                proper = len(necklaces) >= 2 and len(phases) >= 2
                decision = root_states(carrier.root, upper)
                decisions[full] = proper, decision["branch"]
                branch = decision["branch"]
                counts["carriers"] += 1
                counts["proper" if proper else "nonproper"] += 1
                counts[("proper_" if proper else "nonproper_") + branch] += 1
                counts["max_words"] = max(counts["max_words"], len(carrier.members))
                counts["max_states"] = max(counts["max_states"], decision["retained"])
                classes.writerow(
                    [
                        n,
                        u,
                        carrier.identifier,
                        len(carrier.members),
                        len(necklaces),
                        len(phases),
                        int(proper),
                        branch,
                        decision["initial"]["count"],
                        decision["retained"],
                    ]
                )
                if proper or decision["retained"]:
                    record = {
                        "row": key,
                        "carrier": carrier.identifier,
                        "k": carrier.root.k,
                        "A": carrier.root.a,
                        "r2": carrier.root.r2,
                        "r3": carrier.root.r3,
                        "prefix": carrier.root.prefix,
                        "proper": proper,
                        "members": carrier.members,
                        "states": decision,
                        "upper": upper,
                    }
                    witnesses.write(json.dumps(record, separators=(",", ":")) + "\n")
                    if proper and (len(carrier.members) > worst_words or decision["retained"] > worst_states):
                        worst_words, worst_states = (
                            max(worst_words, len(carrier.members)),
                            max(worst_states, decision["retained"]),
                        )
                        run.emit({"kind": "worst_proper", **record})
                for profile in necklaces:
                    flags[profile]["proper" if proper else "nonproper"] += 1
                    if proper:
                        flags[profile]["survive" if decision["retained"] else "reject"] += 1
                    if decision["retained"]:
                        flags[profile]["any_state_survivor"] += 1
                run.tick()
            run.state["phase"] = "projection_replay"
            projection_checks = 0
            for previous in prior:
                if tuple(previous["row"]) != key:
                    continue
                obs = previous["observation"]
                i = next(i for i, count in enumerate(previous["states"]["g2_counts"]) if count == 0)
                offset = (0, obs["lengths"][0], sum(obs["lengths"][:2]))[i]
                for profile, rotation, _ in previous["members"]:
                    root = roots_by_profile[profile][(rotation + offset) % n]
                    check_equal(decisions[root_key(root)], (True, "crt_reject"), "proper projection certificate")
                projection_checks += 1
                run.tick()
            dispositions = Counter()
            for record in flags.values():
                branch = (
                    "proper_reject"
                    if record["reject"]
                    else "proper_survive"
                    if record["survive"]
                    else "all_roots_nonproper"
                )
                record["disposition"] = branch
                dispositions[branch] += 1
                necklace_out.write(json.dumps(record, separators=(",", ":")) + "\n")
            summary = {
                "row": key,
                "counts": dict(counts),
                "necklaces": dict(dispositions),
                "proper_covered": sum(bool(f["proper"]) for f in flags.values()),
                "survivor_covered": sum(bool(f["survive"]) for f in flags.values()),
                "state_surviving_necklaces": sum(bool(f["any_state_survivor"]) for f in flags.values()),
                "projection_checks": projection_checks,
            }
            row_out.write(json.dumps(summary) + "\n")
            run.emit({"kind": "row_complete", **summary})
            run.state["rows_done"] = run.state.get("rows_done", 0) + 1
            run.tick(True)
        check_equal(run.state["queries"], 700910, "root domain complete")
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
