"""Independent streaming audit of FR04 probe seed/step/checkpoint JSONL.

Candidate schema adapter for ASH04: no sampling or trajectory search.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable, Mapping

from independent_replay import MAX_STEPS, TraceError, exact_integer, verify_trace


def check_events(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Stream one seed at a time; retain an interpretable interrupted last seed."""
    attempts = 0
    total_steps = 0
    rejected = 0
    completed = 0
    reports: list[dict[str, Any]] = []
    opened: dict[str, Any] | None = None
    last_checkpoint = 0
    last_checkpoint_state: str | None = None
    seen_ids: set[str] = set()

    for serial, event in enumerate(events):
        if not isinstance(event, Mapping):
            raise TraceError(f"event {serial}: JSONL row must be an object")
        kind = event.get("type")
        if kind in {"seed_start", "seed_rejected"}:
            if opened is not None:
                raise TraceError("new seed before prior seed_end/checkpointed resume")
            ordinal = exact_integer(event.get("ordinal"), "ordinal")
            if ordinal != attempts:
                raise TraceError("seed attempts must be consecutive including rejections")
            seed_id = event.get("seed_id")
            stratum = event.get("stratum")
            if not isinstance(seed_id, str) or not seed_id:
                raise TraceError("nonblank string seed_id required")
            if seed_id in seen_ids:
                raise TraceError("duplicate seed_id")
            if not isinstance(stratum, str) or not stratum:
                raise TraceError("explicit source-selection stratum required")
            seen_ids.add(seed_id)
            attempts += 1
            if attempts > 2048:
                raise TraceError("total attempted-seed ceiling violated")
            attempted_root = exact_integer(event.get("root"),"attempted root")
            if attempted_root <= 0 or attempted_root % 2 == 0:
                raise TraceError("attempted root must be positive odd")
            if kind == "seed_rejected":
                if not isinstance(event.get("reason"), str) or not event["reason"]:
                    raise TraceError("rejection must have a reason")
                rejected += 1
                reports.append({"seed_id": seed_id, "stratum":stratum,
                                "root":str(attempted_root),
                                "verdict":"REJECTED_BEFORE_TRACE", "reason":event["reason"]})
            else:
                opened = {"root":event.get("root"),"start_phase":event.get("start_phase"),
                          "claim":event.get("claim"),"steps":[]}
                opened["_id"] = seed_id
                opened["_stratum"] = stratum
                last_checkpoint = 0
                last_checkpoint_state = str(attempted_root)
                checkpoint_seen = False
            continue
        if opened is None:
            raise TraceError(f"event {serial}: {kind!r} outside a seed")
        if event.get("seed_id") != opened["_id"]:
            raise TraceError(f"event {serial}: mismatched seed_id")
        if kind == "step":
            step = event.get("step")
            if not isinstance(step, Mapping):
                raise TraceError("step event must contain the actual complete step object")
            if len(opened["steps"]) >= MAX_STEPS:
                raise TraceError("per-seed odd-step ceiling violated")
            opened["steps"].append(step)
            total_steps += 1
            if total_steps > 2_000_000:
                raise TraceError("global odd-step ceiling violated")
        elif kind in {"checkpoint", "resume"}:
            count=exact_integer(event.get("committed_steps"),"committed_steps")
            last_state = event.get("last_state")
            current_state = opened["steps"][-1]["next_x"] if opened["steps"] else opened["root"]
            if not isinstance(last_state, (str,int)) or str(last_state)!=str(current_state):
                raise TraceError("checkpoint/resume last_state must match exact saved trajectory")
            if kind=="checkpoint":
                if count != len(opened["steps"]):
                    raise TraceError("checkpoint did not commit all prior step records")
                last_checkpoint = count
                last_checkpoint_state = str(last_state)
                checkpoint_seen = True
            elif not checkpoint_seen or count != last_checkpoint or str(last_state) != last_checkpoint_state:
                raise TraceError("resume does not match saved durable checkpoint")
        elif kind == "seed_end":
            if not isinstance(event.get("reason"),str) or not event["reason"]:
                raise TraceError("seed_end needs explicit exit reason")
            if exact_integer(event.get("committed_steps"),"committed_steps")!=len(opened["steps"]):
                raise TraceError("seed_end counters do not match saved steps")
            opened["termination"] = {"status":event["reason"]}
            report = verify_trace(opened)
            report.update({"seed_id": opened["_id"],"stratum":opened["_stratum"],
                           "committed_steps":len(opened["steps"]),"uncommitted_suffix_steps":0})
            reports.append(report)
            completed += 1
            opened = None
        else:
            raise TraceError(f"unrecognized event type: {kind!r}")
    if opened is not None:
        opened["termination"] = {"status":"INTERRUPTED_AT_EOF"}
        report = verify_trace(opened)
        report.update({"seed_id":opened["_id"], "stratum":opened["_stratum"],
                       "committed_steps":last_checkpoint,
                       "uncommitted_suffix_steps":len(opened["steps"])-last_checkpoint})
        reports.append(report)
    return {"attempted_seeds":attempts,"observed_odd_steps":total_steps,"rejected_before_trace":rejected,
            "finalized_traces":completed,"interrupted_trace":opened is not None,
            "reports":reports}


def check_jsonl(path: str | Path) -> dict[str, Any]:
    def records():
        with Path(path).open(encoding="utf-8") as f:
            for line_index, line in enumerate(f,1):
                if not line.strip():
                    continue
                try:
                    yield json.loads(line)
                except json.JSONDecodeError as exc:
                    raise TraceError(f"corrupted JSONL line {line_index}; preserve original") from exc
    return check_events(records())


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description="independent incremental FR04 journal audit")
    parser.add_argument("journal",type=Path)
    args=parser.parse_args()
    print(json.dumps(check_jsonl(args.journal),indent=2,sort_keys=True))
