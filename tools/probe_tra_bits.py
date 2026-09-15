"""Exact proper physical-bit policies on saved pinned-candidate carriers."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections.abc import Callable
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_coarse import coarse_key, critical_candidate, g1_index
from tools.probe_tra_couple import CHARGE, load_words, physical_observation, step
from tools.probe_tra_cover import BASE, Run, check_equal

PREFIX = "TRA-bits-01"
PREREG = Path("docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-bits-01.md")
LIMIT = 10**6


def trajectory_word(value: int, length: int) -> str:
    if value < 1 or length < 1:
        raise ValueError("positive state and length required")
    bits = []
    for _ in range(length):
        bits.append(str(value % 2))
        value = step(value)
    return "".join(bits)


class BitPolicy:
    """One surviving answer per query: every opposite answer rejects the pin."""

    def __init__(
        self,
        words: list[str],
        profiles: list[int],
        phases: list[int],
        target: str,
        emit: Callable[[dict], None] | None = None,
    ):
        if not words or len(words) != len(profiles) or len(words) != len(phases):
            raise ValueError("incomplete physical members")
        if set(target) - {"0", "1"} or any(len(w) != len(target) or set(w) - {"0", "1"} for w in words):
            raise ValueError("inconsistent binary words")
        self.words, self.profiles, self.phases, self.target = words, profiles, phases, target
        self.emit = emit or (lambda _record: None)
        self.full = (1 << len(words)) - 1
        self.match = [sum(1 << i for i, word in enumerate(words) if word[j] == bit) for j, bit in enumerate(target)]
        self.memo: dict[int, tuple[int | None, tuple[int, ...]]] = {}
        self.proper_cache: dict[int, bool] = {}
        self.nodes = 0
        exact = self.full
        for mask in self.match:
            exact &= mask
        self.exact_match = exact

    def proper(self, mask: int) -> bool:
        if mask in self.proper_cache:
            return self.proper_cache[mask]
        if mask.bit_count() < 2:
            return False
        first = (mask & -mask).bit_length() - 1
        profile, phase = self.profiles[first], self.phases[first]
        different_profile = different_phase = False
        rest = mask & (mask - 1)
        while rest:
            bit = rest & -rest
            i = bit.bit_length() - 1
            different_profile |= self.profiles[i] != profile
            different_phase |= self.phases[i] != phase
            if different_profile and different_phase:
                self.proper_cache[mask] = True
                return True
            rest ^= bit
        self.proper_cache[mask] = False
        return False

    def queries(self, mask: int) -> list[dict]:
        result = []
        for j, allowed in enumerate(self.match):
            match = mask & allowed
            reject = mask ^ match
            proper = all(self.proper(child) for child in (match, reject) if child)
            result.append(
                dict(
                    position=j,
                    match=match,
                    reject=reject,
                    proper=proper,
                    informative=bool(reject),
                    closes=not match and proper,
                )
            )
        return result

    def solve(self, mask: int | None = None) -> tuple[int | None, tuple[int, ...]]:
        mask = self.full if mask is None else mask
        if mask in self.memo:
            return self.memo[mask]
        if not self.proper(mask):
            raise ValueError("policy starts on a nonproper carrier")
        self.nodes += 1
        self.emit(dict(kind="state", mask=hex(mask), members=mask.bit_count()))
        queries = self.queries(mask)
        if mask & self.exact_match:
            answer = (None, ())
            reason = "matching_physical_word"
        elif any(q["closes"] for q in queries):
            answer = (1, (next(q["position"] for q in queries if q["closes"]),))
            reason = "winning"
        else:
            answer: tuple[int | None, tuple[int, ...]] = (None, ())
            reason = "all_queries_fail"
            for query in queries:
                if query["proper"] and query["informative"]:
                    depth, path = self.solve(query["match"])
                    if depth is not None and (answer[0] is None or depth + 1 < answer[0]):
                        answer = (depth + 1, (query["position"],) + path)
                        reason = "winning"
                        if answer[0] == 2:
                            break  # all one-step wins were already excluded
        self.memo[mask] = answer
        self.emit(
            dict(
                kind="decision",
                mask=hex(mask),
                depth=answer[0],
                path=answer[1],
                reason=reason,
                queries=[dict(q, match=hex(q["match"]), reject=hex(q["reject"])) for q in queries],
            )
        )
        return answer

    def replay(self, path: tuple[int, ...]) -> list[dict]:
        members = list(range(len(self.words)))
        certificate = []
        for j in path:
            children = {bit: [i for i in members if self.words[i][j] == bit] for bit in "01"}
            for branch in children.values():
                if branch and (
                    len({self.profiles[i] for i in branch}) < 2 or len({self.phases[i] for i in branch}) < 2
                ):
                    raise ArithmeticError("nonproper branch in independent policy replay")
            matching = children[self.target[j]]
            rejected = children[str(1 - int(self.target[j]))]
            certificate.append(dict(position=j, before=len(members), matching=len(matching), rejected=len(rejected)))
            members = matching
        if members:
            raise ArithmeticError("policy does not close")
        return certificate


def main() -> int:  # noqa: C901 -- sequential auditable phases
    run = Run(PREFIX, 180, 256 * 1024**2)
    out = csv.DictWriter(
        run.open("cases.csv"),
        (
            "child parent candidate words profiles phases target target_weight "
            "cover_missing root_safe root_closing depth policy nodes"
        ).split(),
    )
    out.writeheader()
    carriers = run.open("carriers.jsonl")
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path("tools/run_tra_bits.zsh"),
            Path("tools/probe_tra_couple.py"),
            Path("tools/probe_tra_coarse.py"),
            BASE / "TRA-couple-01-cases.csv",
            BASE / "TRA-couple-01-children.jsonl",
        ):
            run.emit(dict(source=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
            run.tick()
        words_by_profile = load_words(run)
        with (BASE / "TRA-couple-01-cases.csv").open() as handle:
            admissible = {int(row["parent"]) for row in csv.DictReader(handle) if int(row["admissible"])}
        candidates = [critical_candidate(x, 22, 13, 312) for x in range(1, 313)]
        index = {(b, c): g1_index(candidates, 13, b, c) for b, c in ((2, 5), (1, 4), (1, 5), (1, 6))}
        totals: dict[str, int] = {"carriers": 0, "winning": 0, "losing": 0, "nodes": 0, "members": 0}
        with (BASE / "TRA-couple-01-children.jsonl").open() as handle:
            for line in handle:
                rec = json.loads(line)
                if rec["parent"] not in admissible or not rec["joint_candidates"]:
                    continue
                check_equal(len(rec["joint_candidates"]), 1, "one candidate")
                candidate = rec["joint_candidates"][0]
                check_equal(
                    index[2, 5].get(tuple(rec["baseline_key"]), ()),
                    tuple(rec["baseline_candidates"]),
                    "baseline candidates",
                )
                first_candidates = index[1, 4].get(tuple(rec["first_key"]), ())
                second_candidates = index[1, rec["second_c"]].get(tuple(rec["second_key"]), ())
                check_equal([x for x in first_candidates if step(x) in second_candidates], [candidate], "shared pin")
                rooted, profiles, phases = [], [], []
                for profile, rotation, phase, _, _ in rec["members"]:
                    word, saved_phase = words_by_profile[profile]
                    check_equal(saved_phase, phase, "phase join")
                    word = word[rotation:] + word[:rotation]
                    k, a, r2, r3 = physical_observation(word, 13, CHARGE)
                    check_equal(coarse_key(k, a, r2, r3, 13, 1, 4), tuple(rec["first_key"]), "physical first key")
                    k, a, r2, r3 = physical_observation(word[1:] + word[:1], 13, CHARGE)
                    check_equal(
                        coarse_key(k, a, r2, r3, 13, 1, rec["second_c"]),
                        tuple(rec["second_key"]),
                        "physical second key",
                    )
                    rooted.append(word)
                    profiles.append(profile)
                    phases.append(phase)
                check_equal(
                    (len(rooted), len(set(profiles)), len(set(phases))),
                    (rec["words"], rec["necklaces"], rec["phases"]),
                    "complete child members",
                )
                check_equal(len(set(rooted)), len(rooted), "unique rooted words")
                target = trajectory_word(candidate, 22)
                child_id = rec["child"]

                def emit(record: dict) -> None:
                    run.emit(dict(child=child_id, **record))
                    if record["kind"] == "state":
                        totals["nodes"] += 1
                        run.state.update(phase="policy", child=child_id, queries=totals["nodes"], totals=totals.copy())
                        if totals["nodes"] > LIMIT:
                            raise TimeoutError("policy state cap")
                    run.tick()

                game = BitPolicy(rooted, profiles, phases, target, emit)
                check_equal(game.proper(game.full), True, "proper starting carrier")
                carriers.write(
                    json.dumps(
                        dict(
                            child=child_id,
                            parent=rec["parent"],
                            candidate=candidate,
                            target=target,
                            members=rec["members"],
                            rooted_words=rooted,
                        )
                    )
                    + "\n"
                )
                run.tick(True)
                root_queries = game.queries(game.full)
                cover = 0
                for query in root_queries:
                    if query["reject"] and game.proper(query["reject"]):
                        cover |= query["reject"]
                depth, path = game.solve()
                if depth is not None:
                    run.emit(dict(child=child_id, certificate=game.replay(path)))
                row = dict(
                    child=child_id,
                    parent=rec["parent"],
                    candidate=candidate,
                    words=len(rooted),
                    profiles=len(set(profiles)),
                    phases=len(set(phases)),
                    target=target,
                    target_weight=target.count("1"),
                    cover_missing=(game.full ^ cover).bit_count(),
                    root_safe=sum(q["proper"] and q["informative"] for q in root_queries),
                    root_closing=sum(q["closes"] for q in root_queries),
                    depth=depth if depth is not None else "",
                    policy=json.dumps(path),
                    nodes=game.nodes,
                )
                out.writerow(row)
                totals["carriers"] += 1
                totals["winning" if depth is not None else "losing"] += 1
                totals["members"] += len(rooted)
                run.state.update(totals=totals.copy(), completed_child=child_id)
                run.tick(True)
        check_equal(totals["carriers"], 40, "complete admissible survivor panel")
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
