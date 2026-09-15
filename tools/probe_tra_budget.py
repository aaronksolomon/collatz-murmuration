"""Costed forward-envelope versus proper prefix-bit policies on saved answers."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from collections import Counter
from collections.abc import Callable
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_bits import BitPolicy
from tools.probe_tra_coarse import coarse_key, critical_candidate, g1_index, pin_source
from tools.probe_tra_couple import CHARGE, load_members, load_words, physical_observation, step
from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_horizon import scan

PREFIX = "TRA-budget-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-budget-01.md"
)
ANSWERS = BASE / "TRA-scalar-01-answers.csv"
ANSWERS_HASH = "58ab0081cd6dd8a67f0e4b1b7cd635d42e7f26422936b709127d7f03b10993f1"


def scalar_trace(x: int, n: int, u: int, upper: int) -> list[dict]:
    """Keep all depths, including the first failure and its exact inequality."""
    if min(x, upper) < 1 or not 0 < u < n or math.gcd(n, u) != 1:
        raise ValueError("positive state, window and coprime row required")
    value, ones, bits = x, 0, ""
    seen: set[int] = set()
    records = []
    for t in range(n + 1):
        length, weight = n - t, u - ones
        failures = []
        if not 1 <= value <= upper:
            failures.append("window")
        residual = low = high = None
        if not 0 <= weight <= length:
            failures.append("weight")
        else:
            residual = (1 << length) * x - 3**weight * value
            low = 3**weight - (1 << weight)
            high = (1 << (length - weight)) * low
            if not low <= residual <= high:
                failures.append("envelope")
        if value in seen and not (t == n and value == x):
            failures.append("repeat")
        records.append(
            dict(
                t=t,
                value=value,
                ones=ones,
                bits=bits,
                length=length,
                weight=weight,
                residual=residual,
                low=low,
                high=high,
                failures=failures,
            )
        )
        seen.add(value)
        if t < n:
            bit = value % 2
            bits += str(bit)
            ones += bit
            value = step(value)
    return records


class PrefixPolicy:
    """Exact minimax with possibly two live answers and prefix-only predictions."""

    def __init__(
        self,
        words: list[str],
        profiles: list[int],
        phases: list[int],
        targets: list[str],
        emit: Callable[[dict], None] | None = None,
    ) -> None:
        if not targets or len(set(map(len, targets))) != 1:
            raise ValueError("nonempty equal-length candidate prefixes required")
        self.horizon = len(targets[0])
        if any(set(t) - {"0", "1"} for t in targets):
            raise ValueError("binary candidate prefixes required")
        self.base = BitPolicy(words, profiles, phases, "1" * self.horizon)
        self.targets = targets
        self.candidates = (1 << len(targets)) - 1
        self.candidate_ones = [
            sum(1 << i for i, target in enumerate(targets) if target[j] == "1") for j in range(self.horizon)
        ]
        self.emit = emit or (lambda _record: None)
        self.memo: dict[tuple[int, int], tuple[int | None, int | None]] = {}
        self.nodes = 0

    def solve(  # noqa: C901 -- exact two-mask minimax with explicit audited branches
        self, members: int | None = None, candidates: int | None = None
    ) -> tuple[int | None, int | None]:
        members = self.base.full if members is None else members
        candidates = self.candidates if candidates is None else candidates
        if not candidates:
            return 0, None
        key = members, candidates
        if key in self.memo:
            return self.memo[key]
        if not self.base.proper(members):
            raise ValueError("nonproper live carrier")
        self.nodes += 1
        self.emit(dict(kind="game_state", members=hex(members), candidates=candidates))
        # A matching available prefix survives every possible query order.
        for i, target in enumerate(self.targets):
            if candidates & (1 << i):
                match = members
                for j, bit in enumerate(target):
                    ones = self.base.match[j]
                    match &= ones if bit == "1" else self.base.full ^ ones
                if match:
                    self.memo[key] = (None, None)
                    self.emit(
                        dict(
                            kind="game_decision",
                            members=hex(members),
                            candidates=candidates,
                            depth=None,
                            reason="matching_prefix",
                            candidate=i,
                            witness=(match & -match).bit_length() - 1,
                        )
                    )
                    return self.memo[key]
        best: tuple[int | None, int | None] = None, None
        decisions = []
        for j in range(self.horizon):
            children = []
            for bit in (0, 1):
                m = members & (self.base.match[j] if bit else self.base.full ^ self.base.match[j])
                c = candidates & (self.candidate_ones[j] if bit else self.candidates ^ self.candidate_ones[j])
                if m:
                    children.append((m, c))
            proper = all(self.base.proper(m) for m, _ in children)
            noop = any((m, c) == key for m, c in children)
            costs = []
            if proper and not noop:
                costs = [self.solve(m, c)[0] for m, c in children]
                if all(d is not None for d in costs):
                    depth = 1 + max(d for d in costs if d is not None)
                    if best[0] is None or depth < best[0]:
                        best = depth, j
            decisions.append(
                dict(position=j, proper=proper, noop=noop, children=[(hex(m), c) for m, c in children], costs=costs)
            )
            if best[0] == 1:
                break  # Positive depth cannot improve on one.
        self.memo[key] = best
        self.emit(
            dict(
                kind="game_decision",
                members=hex(members),
                candidates=candidates,
                depth=best[0],
                position=best[1],
                reason="minimax",
                decisions=decisions,
            )
        )
        return best

    def replay(self) -> list[dict]:
        """Check every policy answer using explicit lists, not mask partitions."""
        certificates = []

        def visit(members: list[int], candidates: list[int]) -> int:
            if not candidates:
                return 0
            key = sum(1 << i for i in members), sum(1 << i for i in candidates)
            depth, j = self.memo[key]
            if depth is None or j is None:
                raise ArithmeticError("replay entered a losing state")
            costs = []
            for bit in "01":
                child = [i for i in members if self.base.words[i][j] == bit]
                if not child:
                    continue
                if len({self.base.profiles[i] for i in child}) < 2 or len({self.base.phases[i] for i in child}) < 2:
                    raise ArithmeticError("nonproper attained policy answer")
                pins = [i for i in candidates if self.targets[i][j] == bit]
                certificates.append(dict(position=j, bit=bit, members=child, candidates=pins))
                costs.append(visit(child, pins))
            check_equal(1 + max(costs), depth, "independent minimax depth")
            return depth

        visit(list(range(len(self.base.words))), list(range(len(self.targets))))
        return certificates


def main() -> int:  # noqa: C901 -- sequential gated audit
    run = Run(PREFIX, 180, 256 * 1024**2)
    out = csv.DictWriter(
        run.open("answers.csv"), "answer key words pins k scalar_depth raw_scalar_depths alive_at_k disposition".split()
    )
    out.writeheader()
    levels = run.open("candidates.jsonl")
    carrierout = run.open("carriers.jsonl")
    horizons = csv.DictWriter(run.open("horizons.csv"), "answer horizon pins depth nodes disposition".split())
    horizons.writeheader()
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path("tools/run_tra_budget.zsh"),
            Path("tools/probe_tra_horizon.py"),
            Path("tools/probe_tra_bits.py"),
            Path("tools/probe_tra_coarse.py"),
            Path("tools/probe_tra_couple.py"),
        ):
            run.emit(dict(source=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        pin_source(run, ANSWERS, ANSWERS_HASH)
        index = g1_index([critical_candidate(x, 22, 13, 312) for x in range(1, 313)], 13, 1, 4)
        panel, counts = [], Counter()
        with ANSWERS.open() as handle:
            for row in csv.DictReader(handle):
                key = tuple(json.loads(row["key"]))
                pins = json.loads(row["g1_candidates"])
                check_equal(tuple(pins), index.get(key, ()), "G1 list")
                check_equal(int(row["proper"]), 1, "all-proper partition")
                counts["answers"] += 1
                counts["words"] += int(row["words"])
                if not pins:
                    continue
                answer = len(panel)
                traces, deaths = {}, {}
                for x in pins:
                    trace = scalar_trace(x, 22, 13, 312)
                    failure = next((r for r in trace if r["failures"]), None)
                    levels.write(json.dumps(dict(answer=answer, key=key, x=x, depths=trace)) + "\n")
                    if failure is None:
                        raise ArithmeticError("B4: full-lap scalar survivor; audit required")
                    independent = scan(x, 22, 13, 312, critical=False)
                    check_equal(
                        (failure["t"], failure["failures"]),
                        (independent["step"], independent["failures"]),
                        "independent scalar failure",
                    )
                    traces[x], deaths[x] = trace, failure["t"]
                    run.state["queries"] += 1
                    run.tick()
                k = key[0]
                alive = [x for x in pins if deaths[x] > k]
                tau = max(k, max(deaths.values()))
                rec = dict(
                    answer=answer,
                    key=key,
                    words=int(row["words"]),
                    pins=pins,
                    k=k,
                    scalar_depth=tau,
                    raw_scalar_depths=deaths,
                    alive_at_k=alive,
                    disposition="B0" if not alive else "pending_policy",
                )
                out.writerow({k: json.dumps(v) if isinstance(v, (dict, list, tuple)) else v for k, v in rec.items()})
                panel.append(dict(rec, traces=traces))
                counts["initial_survivors"] += bool(alive)
                counts["selected_words"] += int(row["words"])
                counts["pins"] += len(pins)
                run.state.update(phase="scalar", counts=dict(counts))
                run.tick()
        check_equal(
            (counts["answers"], counts["words"], len(panel), counts["selected_words"], counts["pins"]),
            (604, 497420, 70, 71940, 72),
            "complete input domain",
        )
        run.emit(dict(kind="scalar_complete", counts=dict(counts)))
        run.tick(True)
        active = {tuple(rec["key"]): rec for rec in panel if rec["alive_at_k"]}
        if not active:
            run.state.update(disposition="B0", physical_generation="not_needed")
            return run.finish()

        words, members = load_words(run), load_members(run)
        carriers: dict[tuple, list[tuple]] = {key: [] for key in active}
        for cursor, member in enumerate(members.values(), 1):
            _, profile, rotation, phase, k, a, r2, r3 = member
            key = coarse_key(k, a, r2, r3, 13, 1, 4)
            if key in active:
                word, saved_phase = words[profile]
                check_equal(phase, saved_phase, "canonical phase join")
                rooted = word[rotation:] + word[:rotation]
                obs = physical_observation(rooted, 13, CHARGE)
                check_equal(coarse_key(*obs, 13, 1, 4), key, "physical-key replay")
                carriers[key].append((profile, rotation, phase, rooted))
                carrierout.write(
                    json.dumps(
                        dict(answer=active[key]["answer"], profile=profile, rotation=rotation, phase=phase, word=rooted)
                    )
                    + "\n"
                )
            if cursor % 1000 == 0:
                run.state.update(phase="physical_join", source_cursor=cursor)
                run.tick()
        total_nodes = 0
        for key, rec in active.items():
            physical = carriers[key]
            check_equal(len(physical), rec["words"], "complete conditional carrier")
            profiles = [m[0] for m in physical]
            phases = [m[2] for m in physical]
            first_win = None
            for h in range(rec["k"], rec["scalar_depth"]):
                pins = [x for x in rec["pins"] if rec["raw_scalar_depths"][x] > h]

                def emit(event: dict) -> None:
                    nonlocal total_nodes
                    total_nodes += event["kind"] == "game_state"
                    run.emit(dict(answer=rec["answer"], horizon=h, **event))
                    run.state.update(phase="policy", answer=rec["answer"], horizon=h, nodes=total_nodes)
                    run.tick()
                    if total_nodes > 10**6:
                        raise TimeoutError("game-state cap")

                game = PrefixPolicy(
                    [m[3][:h] for m in physical], profiles, phases, [rec["traces"][x][h]["bits"] for x in pins], emit
                )
                depth, _ = game.solve()
                if depth is not None:
                    first_win = h if first_win is None else first_win
                    run.emit(
                        dict(
                            kind="policy_certificate",
                            answer=rec["answer"],
                            horizon=h,
                            pins=pins,
                            branches=game.replay(),
                        )
                    )
                horizons.writerow(
                    dict(
                        answer=rec["answer"],
                        horizon=h,
                        pins=json.dumps(pins),
                        depth=depth,
                        nodes=game.nodes,
                        disposition="B1" if depth is not None else "B2",
                    )
                )
                run.tick(True)
            counts["strict_advantage"] += first_win is not None
            counts["no_advantage"] += first_win is None
            run.emit(
                dict(
                    kind="answer_complete",
                    answer=rec["answer"],
                    first_winning_horizon=first_win,
                    scalar_depth=rec["scalar_depth"],
                    disposition="B1" if first_win is not None else "B2",
                )
            )
        run.state.update(disposition="B3", counts=dict(counts), nodes=total_nodes)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
