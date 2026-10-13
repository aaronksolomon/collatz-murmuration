"""Lossless adapter: flushed ASH04/25 exponent chunks -> BIRCH04/31 trace JSON.

It does not generate odd trajectories, fill absent suffixes, infer S129 licensing,
or interpret original ARR membership. Every interrupted epoch remains separate.
Python 3.12, standard library only. BIRCH's checker is independently authored.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from fr04_replay import direct_step


def _integer(value: object, name: str) -> int:
    if type(value) is int:
        return value
    if isinstance(value, str) and value and value.isascii() and value.isdecimal():
        return int(value)
    raise ValueError(f"{name} must be a nonnegative decimal integer")


def convert(input_jsonl: Path, output_dir: Path) -> dict[str, object]:
    """Convert saved actual chunks; write one BIRCH trace per observed seed epoch.

    Rejected-before-trace attempts are recorded in summary, never fabricated as
    empty seed traces. A resumed attempt yields multiple separately checked docs.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    current: dict[str, Any] | None = None
    accepted: list[dict[str, object]] = []
    rejected: list[dict[str, object]] = []
    seen: set[tuple[int, int]] = set()

    def persist(status: str) -> None:
        nonlocal current
        if current is None:
            return
        steps = current["steps"]
        document = {
            "root": current["root"], "start_phase": 0,
            "claim": "finite_root_indexed_observed_only",
            "steps": steps,
            "termination": {"status": status},
            "checkpoint": {"committed_steps": len(steps)},
            "source_attempt": current["attempt"],
            "source_epoch": current["epoch"],
            "source_declared_authority": current["authority"],
            "license_verified_by_code": False,
            "original_ARR_selected": "UNOBSERVED",
            "observed_chunk_only": True,
        }
        filename = f"attempt-{current['attempt']:06d}-epoch-{current['epoch']:04d}.json"
        destination = output_dir / filename
        data = json.dumps(document, sort_keys=True, indent=2) + "\n"
        if destination.exists():
            if destination.read_text(encoding="utf-8") != data:
                raise FileExistsError(f"refuse differing existing document: {destination}")
        else:
            # Exclusive create avoids replacing independently verified evidence.
            with destination.open("x", encoding="utf-8") as handle:
                handle.write(data)
        accepted.append({"attempt": current["attempt"], "epoch": current["epoch"],
                         "file": filename, "observed_steps": len(steps),
                         "status": status, "authority": current["authority"]})
        current = None

    for lineno, line in enumerate(input_jsonl.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError as ex:
            raise ValueError(f"input JSONL line {lineno} is corrupt; do not infer missing steps") from ex
        typ = event.get("type")
        if typ == "seed_begin":
            persist("INTERRUPTED_OR_RESUMED_UNFINISHED_EPOCH")
            ident = _integer(event.get("attempt"), "attempt"), _integer(event.get("epoch"), "epoch")
            if ident in seen:
                raise ValueError("duplicate seed epoch")
            seen.add(ident)
            root = _integer(event.get("seed"), "seed")
            if root < 1 or root % 2 == 0:
                raise ValueError("root must be a positive odd integer")
            current = {"attempt": ident[0], "epoch": ident[1],
                       "root": str(root), "x": root, "B": 0, "steps": [],
                       "authority": event.get("authority", "UNKNOWN")}
        elif typ == "chunk":
            if current is None:
                raise ValueError("chunk without seed_begin")
            if (_integer(event.get("attempt"), "attempt"),
                _integer(event.get("epoch"), "epoch")) != (current["attempt"], current["epoch"]):
                raise ValueError("chunk belongs to another epoch")
            if _integer(event.get("start_phase"), "start_phase") != len(current["steps"]):
                raise ValueError("unflushed phase gap between chunks")
            if _integer(event.get("start_integer"), "start_integer") != current["x"]:
                raise ValueError("wrong chunk source integer")
            if _integer(event.get("start_B"), "start_B") != current["B"]:
                raise ValueError("wrong chunk exponent prefix")
            exps = event.get("exponents")
            if not isinstance(exps, list) or not exps:
                raise ValueError("empty/nonlist exponent chunk")
            for raw_e in exps:
                e = _integer(raw_e, "exponent")
                y, true_e = direct_step(current["x"])
                if e != true_e:
                    raise ValueError("chunk has a false odd-to-odd exponent")
                t = len(current["steps"])
                current["steps"].append({"t": t, "x": str(current["x"]),
                                         "e": e, "next_x": str(y)})
                current["x"] = y
                current["B"] += e
        elif typ == "seed_end":
            if current is None:
                raise ValueError("seed_end without seed_begin")
            if (_integer(event.get("attempt"), "attempt"),
                _integer(event.get("epoch"), "epoch")) != (current["attempt"],current["epoch"]):
                raise ValueError("seed_end from wrong epoch")
            if _integer(event.get("steps"), "steps") != len(current["steps"]):
                raise ValueError("terminal record contradicts flushed chunks")
            persist("OBSERVED_STOP_" + str(event.get("reason", "unknown")))
        elif typ == "seed_rejected":
            rejected.append({"attempt": event.get("attempt"),
                             "root": str(event.get("seed")),
                             "reason": str(event.get("reason")),
                             "stratum": str(event.get("stratum"))})
        elif typ in ("run_session", "run_partial", "run_blocked", "session_end",
                     "packet", "packet_censored", "recovery"):
            # Packet/recovery source claims are independently rederived by BIRCH.
            continue
        else:
            raise ValueError(f"unexpected ASH event type {typ!r}")
    persist("INTERRUPTED_AT_EOF")
    result = {"status": "converted_flushed_actual_chunks_only",
              "license_verified_by_code": False,
              "trace_documents": accepted, "rejected_before_trace": rejected,
              "original_ARR_selected": "UNOBSERVED",
              "note": "Codex/BIRCH independently replay exact per-step JSON; no closure inferred"}
    summary = output_dir / "conversion-summary.json"
    data = json.dumps(result, sort_keys=True, indent=2) + "\n"
    if summary.exists() and summary.read_text(encoding="utf-8") != data:
        raise FileExistsError("refuse differing prior adapter summary")
    if not summary.exists():
        with summary.open("x", encoding="utf-8") as handle:
            handle.write(data)
    return result


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_jsonl", type=Path)
    parser.add_argument("output_directory", type=Path)
    args=parser.parse_args()
    result=convert(args.input_jsonl, args.output_directory)
    print(json.dumps({"documents":len(result["trace_documents"]),
                      "rejected":len(result["rejected_before_trace"]),
                      "status":result["status"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
