"""Independent exact-integer replay/check of FR04 probe JSONL chunks and packets.

Python 3.12, stdlib. This checks finite observed events, NEVER S129 licensing,
original ARR selection, or positive-period closure.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
from typing import Any


def direct_step(x: int) -> tuple[int, int]:
    if x < 1 or x % 2 == 0:
        raise ValueError("not a positive odd input")
    m = 3 * x + 1
    v = 0
    while m % 2 == 0:
        m //= 2
        v += 1
    if v == 0 or m % 2 == 0:
        raise ArithmeticError("invalid odd successor")
    return m, v


def check_events(path: Path, *, allow_partial: bool = True) -> dict[str, int]:
    traces: dict[tuple[int, int], dict[str, Any]] = {}
    finished_attempts: set[int] = set()
    counts = defaultdict(int)
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        try:
            event = json.loads(raw)
        except ValueError as ex:
            raise ValueError(f"line {lineno}: malformed JSONL: {ex}") from ex
        kind = event["type"]
        counts[kind] += 1
        if kind == "seed_begin":
            ident = (event["attempt"], event["epoch"])
            if ident in traces:
                raise ValueError(f"line {lineno}: duplicate seed_begin {ident}")
            root = int(event["seed"])
            traces[ident] = {"states": [root], "exps": [], "B": [0],
                             "head_word": tuple(event["head_word"]), "ended": False}
        elif kind == "chunk":
            ident = event["attempt"], event["epoch"]
            if ident not in traces or traces[ident]["ended"]:
                raise ValueError(f"line {lineno}: chunk without live seed {ident}")
            tr = traces[ident]
            if event["start_phase"] != len(tr["exps"]):
                raise ValueError(f"line {lineno}: chunk phase is noncontiguous")
            if str(tr["states"][-1]) != event["start_integer"]:
                raise ValueError(f"line {lineno}: wrong chunk starting odd integer")
            if tr["B"][-1] != event["start_B"]:
                raise ValueError(f"line {lineno}: wrong chunk exponent prefix")
            for exponent in event["exponents"]:
                state, actual = direct_step(tr["states"][-1])
                if actual != exponent:
                    raise ValueError(f"line {lineno}: bad actual odd exponent {exponent}!={actual}")
                tr["states"].append(state)
                tr["exps"].append(exponent)
                tr["B"].append(tr["B"][-1] + exponent)
        elif kind == "packet":
            ident = event["attempt"], event["epoch"]
            if ident not in traces:
                raise ValueError(f"line {lineno}: packet without trace")
            tr = traces[ident]
            s,v = event["source_phase"],event["next_reset_phase"]
            if v >= len(tr["exps"]) or s < 1 or v <= s:
                raise ValueError(f"line {lineno}: packet without observed full reset")
            if tr["exps"][s-1] < 2 or tr["exps"][s] != 1 or tr["exps"][v] != 1:
                raise ValueError(f"line {lineno}: source or terminal marker missing")
            if event["outgoing_exponents"] != tr["exps"][s:v]:
                raise ValueError(f"line {lineno}: packet word differs from trace")
            if str(tr["states"][s]) != event["source_integer"] or str(tr["states"][v]) != event["next_reset_integer"]:
                raise ValueError(f"line {lineno}: packet integer endpoints differ")
            if event["source_B"] != tr["B"][s] or event["E"] != tr["B"][v] - tr["B"][s]:
                raise ValueError(f"line {lineno}: source exponent sum mismatch")
            if event["incoming54"] != (tr["exps"][s-54:s] if s>=54 else None):
                raise ValueError(f"line {lineno}: literal incoming54 mismatch")
            if event["original_ARR_selection"] != "unobserved_global":
                raise ValueError(f"line {lineno}: unsupported global ARR claim")
        elif kind == "seed_end":
            ident = event["attempt"], event["epoch"]
            tr = traces.get(ident)
            if tr is None or tr["ended"]:
                raise ValueError(f"line {lineno}: duplicate/missing seed end")
            if len(tr["exps"]) != event["steps"]:
                raise ValueError(f"line {lineno}: incomplete final chunk")
            head_observed = len(tr["exps"]) >= len(tr["head_word"])
            head_status = ("not_observed_truncated" if not head_observed
                           else "observed_match" if tuple(tr["exps"][:len(tr["head_word"])]) == tr["head_word"]
                           else "observed_mismatch")
            if event["head_word_status"] != head_status:
                raise ValueError(f"line {lineno}: head prefix observation mismatch")
            tr["ended"] = True
            if event["attempt"] in finished_attempts:
                raise ValueError(f"line {lineno}: multiple completed epochs of an attempt")
            finished_attempts.add(event["attempt"])
        elif kind in ("run_session", "run_blocked", "run_partial", "seed_rejected",
                      "packet_censored", "recovery", "session_end"):
            # Recovery-specific checks are delegated to BIRCH04's independent checker.
            pass
        else:
            raise ValueError(f"line {lineno}: unknown event type {kind}")
    unfinished = sum(not t["ended"] for t in traces.values())
    if not allow_partial and unfinished:
        raise ValueError(f"{unfinished} incomplete seed attempt epochs")
    return {"completed_attempts":len(finished_attempts), "incomplete_attempt_epochs":unfinished,
            "observed_chunk_steps":sum(len(t["exps"]) for t in traces.values()),
            "observed_packets":counts["packet"], "events":sum(counts.values())}


def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("jsonl",type=Path)
    ap.add_argument("--require-complete",action="store_true")
    args=ap.parse_args()
    print(json.dumps(check_events(args.jsonl,allow_partial=not args.require_complete),sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
