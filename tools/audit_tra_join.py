"""Extract constant-answer reconstruction barriers from exact pinned games."""

from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_join import PinnedGame, merge_states


def constant_core(game: PinnedGame, initial: tuple[int, ...], mask: int | None = None) -> dict:
    mask = game.full if mask is None else mask
    constant, splitting, blocked = [], [], []
    for query in range(game.n):
        children = game.answers(mask, query)
        bad = [child for child in children if not game.proper(child)]
        if bad:
            blocked.append({"query": query, "nonproper_answer": bad[0]})
        elif len(children) > 1:
            splitting.append({"query": query, "children": children})
        else:
            constant.append(query)
    assignment = initial
    first_rejection = None
    for query in constant:
        merged, reason = game.transition(assignment, mask, query)
        if merged is None:
            first_rejection = {"query": query, "reason": reason}
            break
        assignment = merged
    return {
        "constant_queries": constant,
        "splitting_queries": splitting,
        "blocked_queries": blocked,
        "assignment": assignment,
        "first_rejection": first_rejection,
        "closed_core": not splitting and first_rejection is None,
    }


def one_split_core(game: PinnedGame, initial: tuple[int, ...]) -> dict:
    root = constant_core(game, initial)
    children = []
    if root["closed_core"] or root["first_rejection"]:
        return {"root": root, "one_split_core": False, "children": children}
    for split in root["splitting_queries"]:
        for child in split["children"]:
            merged, _ = game.transition(tuple(root["assignment"]), child, split["query"])
            if merged is None:
                continue
            core = constant_core(game, merged, child)
            if core["closed_core"]:
                children.append({"query": split["query"], "child": child, "core": core})
                break
        else:
            return {"root": root, "one_split_core": False, "children": children, "unresolved_query": split["query"]}
    return {"root": root, "one_split_core": True, "children": children}


def main() -> int:
    family_mode = "--one-split" in sys.argv
    run = Run("TRA-join-core-02" if family_mode else "TRA-join-core", 30, 16 * 1024**2)
    output = run.open("certificates.jsonl")
    try:
        run.tick(True)
        checkpoint = json.loads((BASE / "TRA-join-01-checkpoint.json").read_text())
        check_equal(checkpoint["status"], "complete", "complete game source")
        counts = Counter()
        outcomes = {}
        for suffix in ("outcomes", "cases"):
            source = BASE / f"TRA-join-01-{suffix}.jsonl"
            digest = hashlib.sha256()
            with source.open("rb") as handle:
                for line in handle:
                    digest.update(line)
                    record = json.loads(line)
                    key = tuple(record["row"]), record["carrier"]
                    if suffix == "outcomes":
                        outcomes[key] = record
                        continue
                    keys = [[tuple(k) for k in row] for row in record["keys"]]
                    game = PinnedGame(keys, record["responses"], record["initial"]["members"])
                    initial, reason = merge_states((0,) * game.n, record["responses"][0][0], 0)
                    check_equal(reason, "survivor", "initial carrier")
                    family = one_split_core(game, initial) if family_mode else None
                    core = family["root"] if family else constant_core(game, initial)
                    decision = outcomes[key]["win"]
                    if (core["closed_core"] or (family and family["one_split_core"])) and decision:
                        raise ArithmeticError("constant core contradicts winning policy")
                    if core["first_rejection"] and not decision:
                        raise ArithmeticError("constant-query rejection contradicts losing policy")
                    branch = (
                        "closed_core"
                        if core["closed_core"]
                        else "splitting"
                        if core["splitting_queries"]
                        else "constant_reject"
                    )
                    if family and family["one_split_core"]:
                        branch = "one_split_core"
                    counts[branch] += 1
                    output.write(
                        json.dumps(
                            {
                                "row": key[0],
                                "carrier": key[1],
                                "win": decision,
                                "members": record["initial"]["members"],
                                **core,
                                "family": family,
                            }
                        )
                        + "\n"
                    )
                    run.state.update(cases_done=sum(counts.values()), counts=dict(counts))
                    run.tick()
            run.emit({"source": str(source), "sha256": digest.hexdigest()})
        check_equal(sum(counts.values()), 23, "all initial cases audited")
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
