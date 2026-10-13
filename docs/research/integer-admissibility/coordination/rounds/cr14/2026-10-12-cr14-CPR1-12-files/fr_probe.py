"""Bounded FR04 finite-path producer, checked against BIRCH's independent replay.

The numerical root band and S129 shift screen are necessary-condition controls;
no complete licensed head, ARR membership or whole-row occupation is claimed.
"""

from __future__ import annotations

import argparse
import json
import os
import signal
import sys
import time
from collections import Counter
from hashlib import sha256
from pathlib import Path
from typing import Any

STOP_REQUESTED = False


def request_stop(signum: int, frame: Any) -> None:
    global STOP_REQUESTED
    STOP_REQUESTED = True


U = 137528045312
Z = 80448749305
LOW = (1 << 71) + 3
HIGH = 1 << 75
FLOOR = 1 << 71
SHIFTS = {2, 5, 8, 10, 13, 16, 18, 21, 24, 27, 29, 32, 35, 37, 40, 43}


def odd_step(x: int) -> tuple[int, int]:
    if type(x) is not int or x <= 0 or x % 2 == 0:
        raise ValueError("positive odd input required")
    q = 3 * x + 1
    e = 0
    while q % 2 == 0:
        q //= 2
        e += 1
    return e, q


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def necessary_failures(x0: int, y: int, phase: int, cumulative: int) -> list[str]:
    h = phase + phase * Z // U - cumulative
    result = []
    if h < 0:
        result.append("negative_canonical_height")
    if y < FLOOR:
        result.append("cycle_minimum")
    if h >= 0 and not ((1 << h) * x0 < y < (1 << (h + 1)) * x0):
        result.append("canonical_physical_floor")
    return result


def atomic_json(path: Path, value: Any) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(value, f, sort_keys=True, indent=2)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


class Journal:
    def __init__(self, path: Path):
        self.file = path.open("x", encoding="utf-8")

    def emit(self, row: dict[str, Any], *, flush: bool = False) -> None:
        self.file.write(json.dumps(row, sort_keys=True) + "\n")
        if flush:
            self.file.flush()
            os.fsync(self.file.fileno())

    def close(self) -> None:
        self.file.flush()
        os.fsync(self.file.fileno())
        self.file.close()


def validate(manifest: dict[str, Any]) -> dict[str, int]:
    caps = manifest["caps"]
    seeds = manifest["seeds"]
    if not isinstance(seeds, list) or not 1 <= len(seeds) <= 2048:
        raise ValueError("bounded explicit seed list required")
    if len({s["seed_id"] for s in seeds}) != len(seeds):
        raise ValueError("duplicate seed ID")
    for i, s in enumerate(seeds):
        x = int(s["root"])
        if s["ordinal"] != i or not LOW <= x < HIGH or x % 2 != 1:
            raise ValueError("bad ordered root-band seed")
        if not isinstance(s["stratum"], str) or not s["stratum"]:
            raise ValueError("declared stratum required")
    limits = {
        "per_seed": caps["odd_steps_per_seed"],
        "total": caps["total_odd_steps"],
        "bits": caps["bit_length_per_state"],
        "wall": caps["wall_seconds"],
        "flush": caps["flush_every_observed_steps"],
    }
    for key, maximum in [("per_seed", 20000), ("total", 2000000), ("bits", 512), ("wall", 300), ("flush", 128)]:
        if type(limits[key]) is not int or not 1 <= limits[key] <= maximum:
            raise ValueError("bad " + key + " ceiling")
    if any(int(s["root"]).bit_length() > limits["bits"] for s in seeds):
        raise ValueError("initial root exceeds bit ceiling")
    if caps["workers"] != 1:
        raise ValueError("one worker required")
    return limits


def run(manifest_path: Path, out: Path, mode: str) -> dict[str, Any]:  # noqa: C901 - ordered journal state machine
    if mode not in {"strict", "continuation_control"}:
        raise ValueError("unknown measurement mode")
    raw = manifest_path.read_bytes()
    manifest = json.loads(raw)
    caps = validate(manifest)
    out.mkdir(parents=True, exist_ok=False)
    summary: dict[str, Any] = {
        "mode": mode,
        "scope": "numeric-band/necessary-shift finite controls",
        "license": "UNOBSERVED",
        "ARR_membership": "UNOBSERVED",
        "status": "running",
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "manifest_sha256": sha256(raw).hexdigest(),
        "python": sys.version.split()[0],
        "attempted_seeds": 0,
        "rejected_seeds": 0,
        "started_seeds": 0,
        "finalized_seeds": 0,
        "total_odd_steps": 0,
        "first_failures": [],
        "exits": {},
        "limits": caps,
    }
    (out / "input_manifest.json").write_bytes(raw)
    journal = Journal(out / "events.jsonl")
    started = time.monotonic()
    exits: Counter[str] = Counter()
    active: dict[str, Any] | None = None
    atomic_json(out / "summary.json", summary)
    try:
        for seed in manifest["seeds"]:
            if summary["total_odd_steps"] >= caps["total"] or time.monotonic() - started >= caps["wall"]:
                summary["status"] = "partial_global_limit"
                break
            root = int(seed["root"])
            base = {
                "ordinal": seed["ordinal"],
                "seed_id": seed["seed_id"],
                "root": str(root),
                "stratum": seed["stratum"],
            }
            summary["attempted_seeds"] += 1
            j = v2(7153 * root + 1568693)
            if mode == "strict" and j not in SHIFTS:
                journal.emit({"type": "seed_rejected", **base, "reason": "necessary_S129_shift"}, flush=True)
                summary["rejected_seeds"] += 1
                continue
            journal.emit(
                {"type": "seed_start", **base, "start_phase": 0, "claim": "finite_necessary_control"}, flush=True
            )
            summary["started_seeds"] += 1
            x, cumulative = root, 0
            active = {"seed_id": seed["seed_id"], "steps": 0, "state": root}
            first_failure = None
            seen = {x}
            reason = "horizon_censored"
            for t in range(caps["per_seed"]):
                if STOP_REQUESTED:
                    reason = "partial_interrupted"
                    break
                if summary["total_odd_steps"] >= caps["total"] or time.monotonic() - started >= caps["wall"]:
                    reason = "partial_global_limit"
                    break
                e, y = odd_step(x)
                if y.bit_length() > caps["bits"]:
                    reason = "state_bit_limit_censored"
                    break
                cumulative += e
                h = t + 1 + (t + 1) * Z // U - cumulative
                q = (t + 1) * Z % U
                journal.emit(
                    {
                        "type": "step",
                        "seed_id": seed["seed_id"],
                        "step": {"t": t, "x": str(x), "e": e, "next_x": str(y), "height_after": h, "q_after": q},
                    }
                )
                active.update(steps=t + 1, state=y)
                summary["total_odd_steps"] += 1
                bad = necessary_failures(root, y, t + 1, cumulative)
                if bad and first_failure is None:
                    first_failure = {
                        "seed_id": seed["seed_id"],
                        "root": str(root),
                        "phase": t + 1,
                        "state": str(y),
                        "height": h,
                        "gates": bad,
                        "stratum": seed["stratum"],
                    }
                    summary["first_failures"].append(first_failure)
                if (t + 1) % caps["flush"] == 0:
                    journal.emit(
                        {
                            "type": "checkpoint",
                            "seed_id": seed["seed_id"],
                            "committed_steps": t + 1,
                            "last_state": str(y),
                        },
                        flush=True,
                    )
                    atomic_json(out / "summary.json", summary)
                if mode == "strict" and bad:
                    reason = "first_cycle_necessary_failure"
                    break
                if y in seen:
                    reason = "actual_state_repeat"
                    break
                seen.add(y)
                x = y
            journal.emit(
                {"type": "seed_end", "seed_id": seed["seed_id"], "reason": reason, "committed_steps": active["steps"]},
                flush=True,
            )
            exits[reason] += 1
            summary["finalized_seeds"] += 1
            active = None
            summary["exits"] = dict(exits)
            atomic_json(out / "summary.json", summary)
            print(
                json.dumps(
                    {
                        "progress_seed": seed["ordinal"],
                        "odd_steps": summary["total_odd_steps"],
                        "mode": mode,
                        "exit": reason,
                    }
                ),
                flush=True,
            )
            if reason in {"partial_global_limit", "partial_interrupted", "state_bit_limit_censored"}:
                summary["status"] = reason
                break
        else:
            summary["status"] = "completed_declared_finite_panel"
    except KeyboardInterrupt:
        summary["status"] = "partial_interrupted"
    except Exception as exc:
        summary["status"] = "partial_failed"
        summary["error"] = type(exc).__name__ + ": " + str(exc)
        raise
    finally:
        summary["active_seed_at_exit"] = active
        summary["elapsed_seconds"] = time.monotonic() - started
        journal.close()
        atomic_json(out / "summary.json", summary)
    return summary


if __name__ == "__main__":
    signal.signal(signal.SIGINT, request_stop)
    signal.signal(signal.SIGTERM, request_stop)
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--mode", choices=["strict", "continuation_control"], required=True)
    args = p.parse_args()
    print(json.dumps(run(args.manifest, args.out, args.mode), sort_keys=True), flush=True)
