"""Bound one LEAN01 command; receipts are local operational evidence, not proof."""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import signal
import subprocess
import sys
import time
import uuid
from contextlib import contextmanager
from pathlib import Path
from typing import IO, Iterator

LIMITS = {"researcher": (600, 4096), "integrator": (1800, 6144)}
POLL_SECONDS = 0.25


@contextmanager
def command_slot(root: Path) -> Iterator[int | None]:
    directory = root / "working_data/lean01/command-slots"
    directory.mkdir(parents=True, exist_ok=True)
    locked: IO[str] | None = None
    slot = None
    try:
        for number in range(2):
            handle = (directory / f"{number}.lock").open("a")
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                handle.close()
                continue
            locked, slot = handle, number
            break
        yield slot
    finally:
        if locked is not None:
            locked.close()


def group_rss_kib(pgid: int) -> int:
    output = subprocess.run(["ps", "-axo", "pgid=,rss="], capture_output=True, text=True, check=True, timeout=5).stdout
    return sum(int(rss) for group, rss in (line.split() for line in output.splitlines()) if int(group) == pgid)


def kill_group(pgid: int) -> None:
    try:
        os.killpg(pgid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def interrupted(_signum: int, _frame: object) -> None:
    raise KeyboardInterrupt


def supervise(child: subprocess.Popen, seconds: float, mib: int, record: dict) -> int:
    started = time.monotonic()
    heartbeat = started + 15
    try:
        while child.poll() is None:
            now = time.monotonic()
            rss = group_rss_kib(child.pid)
            record["peak_rss_kib"] = max(record["peak_rss_kib"], rss)
            if now - started >= seconds:
                record["reason"] = "timeout"
                return 124
            if rss > mib * 1024:
                record["reason"] = "rss-limit"
                return 137
            if now >= heartbeat:
                print(f"LEAN01 heartbeat: {now - started:.1f}s, group RSS {rss / 1024:.1f} MiB", flush=True)
                heartbeat = now + 15
            time.sleep(POLL_SECONDS)
        record["reason"] = "completed" if child.returncode == 0 else "child-failed"
        return child.returncode if child.returncode >= 0 else 128 - child.returncode
    finally:
        kill_group(child.pid)
        child.wait()


def run_command(root: Path, workdir: Path, role: str, command: list[str]) -> int:
    seconds, mib = LIMITS[role]
    root, workdir = root.resolve(), workdir.resolve(strict=True)
    if not root.is_dir() or not workdir.is_dir() or not command:
        raise ValueError("root/workdir must be directories and command argv must be nonempty")
    directory = root / "working_data/lean01/command-runs"
    directory.mkdir(parents=True, exist_ok=True)
    receipt = directory / f"{uuid.uuid4().hex}.json"
    started = time.monotonic()
    record = {
        "command": command,
        "root": str(root),
        "workdir": str(workdir),
        "role": role,
        "started_unix": time.time(),
        "timeout_seconds": seconds,
        "rss_limit_mib": mib,
        "peak_rss_kib": 0,
        "reason": "starting",
    }
    receipt.write_text(json.dumps(record) + "\n")
    previous = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGINT, signal.SIGTERM)}
    code = 125
    try:
        with command_slot(root) as slot:
            record["slot"] = slot
            if slot is None:
                record["reason"] = "slots-busy"
                print("LEAN01: both command slots busy; retry later.", file=sys.stderr, flush=True)
                code = 75
            else:
                environment = dict(os.environ, LEAN_NUM_THREADS="1", MATHLIB_NO_CACHE_ON_UPDATE="1")
                child = subprocess.Popen(command, cwd=workdir, env=environment, start_new_session=True)
                record["pid"] = child.pid
                code = supervise(child, seconds, mib, record)
    except KeyboardInterrupt:
        record["reason"] = "interrupted"
        code = 130
    except (OSError, subprocess.SubprocessError) as exc:
        record.update(reason="supervisor-error", error=str(exc))
    finally:
        for sig, handler in previous.items():
            signal.signal(sig, handler)
        record.update(exit_code=code, elapsed_seconds=time.monotonic() - started)
        receipt.write_text(json.dumps(record, indent=2) + "\n")
        print(
            f"LEAN01: {record['reason']}; {record['elapsed_seconds']:.2f}s; "
            f"peak group RSS {record['peak_rss_kib'] / 1024:.1f} MiB; receipt {receipt}",
            flush=True,
        )
    return code


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="canonical repository root shared across worktrees")
    parser.add_argument("--workdir", required=True, type=Path)
    parser.add_argument("--role", required=True, choices=tuple(LIMITS))
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("provide -- followed by command argv")
    try:
        return run_command(args.root, args.workdir, args.role, command)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
