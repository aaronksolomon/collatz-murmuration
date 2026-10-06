"""Small SQLite-backed background job queue for long-running probes."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import os
import re
import shlex
import signal
import sqlite3
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

DEFAULT_DB = Path("working_data/probe_jobs.sqlite")
DEFAULT_LOG_DIR = Path("working_data/probe_job_logs")
PROGRESS_PATTERNS = (
    re.compile(r"\bPROGRESS\s+(?P<current>\d+(?:\.\d+)?)/(?P<total>\d+(?:\.\d+)?)\b"),
    re.compile(r"\bprogress=(?P<percent>\d+(?:\.\d+)?)%?\b", re.IGNORECASE),
    re.compile(r"\b(?P<percent>\d+(?:\.\d+)?)%"),
)


@dataclass(frozen=True)
class Job:
    """One persisted probe job."""

    id: int
    name: str
    command: str
    cwd: str
    status: str
    pid: int | None
    created_at: float
    started_at: float | None
    finished_at: float | None
    log_path: str
    exit_code: int | None
    progress: float | None
    progress_text: str | None


def connect(db_path: Path = DEFAULT_DB) -> sqlite3.Connection:
    """Open the jobs database and ensure its schema exists."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            command TEXT NOT NULL,
            cwd TEXT NOT NULL,
            status TEXT NOT NULL,
            pid INTEGER,
            created_at REAL NOT NULL,
            started_at REAL,
            finished_at REAL,
            log_path TEXT NOT NULL,
            exit_code INTEGER,
            progress REAL,
            progress_text TEXT
        )
        """
    )
    connection.commit()
    return connection


def row_to_job(row: sqlite3.Row) -> Job:
    """Convert a SQLite row to a job value."""
    return Job(
        id=int(row["id"]),
        name=str(row["name"]),
        command=str(row["command"]),
        cwd=str(row["cwd"]),
        status=str(row["status"]),
        pid=int(row["pid"]) if row["pid"] is not None else None,
        created_at=float(row["created_at"]),
        started_at=float(row["started_at"]) if row["started_at"] is not None else None,
        finished_at=float(row["finished_at"]) if row["finished_at"] is not None else None,
        log_path=str(row["log_path"]),
        exit_code=int(row["exit_code"]) if row["exit_code"] is not None else None,
        progress=float(row["progress"]) if row["progress"] is not None else None,
        progress_text=str(row["progress_text"]) if row["progress_text"] is not None else None,
    )


def insert_job(
    connection: sqlite3.Connection,
    *,
    name: str,
    command: str,
    cwd: Path,
    log_dir: Path = DEFAULT_LOG_DIR,
) -> Job:
    """Insert a queued job and return it."""
    log_dir.mkdir(parents=True, exist_ok=True)
    now = time.time()
    cursor = connection.execute(
        """
        INSERT INTO jobs (name, command, cwd, status, created_at, log_path)
        VALUES (?, ?, ?, 'queued', ?, ?)
        """,
        (name, command, str(cwd), now, ""),
    )
    job_id = int(cursor.lastrowid)
    log_path = log_dir / f"job_{job_id:05d}.log"
    connection.execute("UPDATE jobs SET log_path = ? WHERE id = ?", (str(log_path), job_id))
    connection.commit()
    return get_job(connection, job_id)


def get_job(connection: sqlite3.Connection, job_id: int) -> Job:
    """Return one job by id."""
    row = connection.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if row is None:
        raise SystemExit(f"unknown job id {job_id}")
    return row_to_job(row)


def list_jobs(connection: sqlite3.Connection) -> tuple[Job, ...]:
    """Return all jobs newest first."""
    rows = connection.execute("SELECT * FROM jobs ORDER BY id DESC").fetchall()
    return tuple(row_to_job(row) for row in rows)


def update_job(connection: sqlite3.Connection, job_id: int, **fields: object) -> None:
    """Update one job with named fields."""
    if not fields:
        return
    assignments = ", ".join(f"{field} = ?" for field in fields)
    connection.execute(
        f"UPDATE jobs SET {assignments} WHERE id = ?",
        (*fields.values(), job_id),
    )
    connection.commit()


def parse_progress(line: str) -> tuple[float, str] | None:
    """Parse a progress marker from a log line."""
    for pattern in PROGRESS_PATTERNS:
        match = pattern.search(line)
        if not match:
            continue
        if "percent" in match.groupdict() and match.group("percent") is not None:
            percent = max(0.0, min(100.0, float(match.group("percent"))))
            return percent, f"{percent:.1f}%"
        current = float(match.group("current"))
        total = float(match.group("total"))
        if total <= 0:
            continue
        percent = max(0.0, min(100.0, 100.0 * current / total))
        return percent, f"{current:g}/{total:g}"
    return None


def process_alive(pid: int | None) -> bool:
    """Return whether a process id appears alive."""
    if pid is None:
        return False
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


def format_duration(seconds: float | None) -> str:
    """Return compact duration text."""
    if seconds is None:
        return "-"
    if seconds < 60:
        return f"{seconds:.1f}s"
    minutes = seconds / 60
    if minutes < 60:
        return f"{minutes:.1f}m"
    return f"{minutes / 60:.1f}h"


def runtime(job: Job, *, now: float | None = None) -> float | None:
    """Return runtime seconds for a job."""
    if job.started_at is None:
        return None
    end = job.finished_at if job.finished_at is not None else (now or time.time())
    return end - job.started_at


def submit_job(args: argparse.Namespace) -> None:
    """Submit one detached background job."""
    command = args.command
    if not command:
        raise SystemExit("--cmd is required")
    db_path = args.db
    connection = connect(db_path)
    job = insert_job(
        connection,
        name=args.name,
        command=command,
        cwd=Path.cwd(),
        log_dir=args.log_dir,
    )
    runner = Path(__file__).resolve()
    subprocess.Popen(
        [
            sys.executable,
            str(runner),
            "--db",
            str(db_path),
            "run",
            "--job-id",
            str(job.id),
        ],
        cwd=Path.cwd(),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    print(f"submitted job {job.id}: {job.name}")
    print(f"log: {job.log_path}")


def run_job(args: argparse.Namespace) -> None:
    """Internal detached runner for one job."""
    connection = connect(args.db)
    job = get_job(connection, args.job_id)
    started = time.time()
    log_path = Path(job.log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as log_file:
        log_file.write(f"$ {job.command}\n")
        log_file.flush()
        process = subprocess.Popen(
            job.command,
            cwd=job.cwd,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            start_new_session=True,
        )
        update_job(
            connection,
            job.id,
            status="running",
            pid=process.pid,
            started_at=started,
        )
        assert process.stdout is not None
        for line in process.stdout:
            log_file.write(line)
            log_file.flush()
            progress = parse_progress(line)
            if progress is not None:
                percent, text = progress
                update_job(connection, job.id, progress=percent, progress_text=text)
        exit_code = process.wait()
        finished = time.time()
        log_file.write(f"\n[exit {exit_code}]\n")
    update_job(
        connection,
        job.id,
        status="succeeded" if exit_code == 0 else "failed",
        finished_at=finished,
        exit_code=exit_code,
        progress=100.0 if exit_code == 0 else get_job(connection, job.id).progress,
        progress_text="100.0%" if exit_code == 0 else get_job(connection, job.id).progress_text,
    )


def print_job_table(jobs: tuple[Job, ...]) -> None:
    """Print a markdown table of jobs."""
    print("| id | status | progress | runtime | name | log |")
    print("|---:|---|---:|---:|---|---|")
    now = time.time()
    for job in jobs:
        progress = "-" if job.progress is None else (job.progress_text or f"{job.progress:.1f}%")
        print(
            f"| {job.id} | {job.status} | {progress} | "
            f"{format_duration(runtime(job, now=now))} | {job.name} | {job.log_path} |"
        )


def list_jobs_command(args: argparse.Namespace) -> None:
    """List persisted jobs."""
    print_job_table(list_jobs(connect(args.db))[: args.limit])


def show_job(args: argparse.Namespace) -> None:
    """Show one job."""
    job = get_job(connect(args.db), args.job_id)
    print(f"id: {job.id}")
    print(f"name: {job.name}")
    print(f"status: {job.status}")
    print(f"pid: {job.pid}")
    print(f"alive: {process_alive(job.pid)}")
    print(f"runtime: {format_duration(runtime(job))}")
    print(f"progress: {job.progress_text or '-'}")
    print(f"exit_code: {job.exit_code}")
    print(f"cwd: {job.cwd}")
    print(f"log: {job.log_path}")
    print(f"command: {job.command}")


def tail_job(args: argparse.Namespace) -> None:
    """Print the last N lines of a job log."""
    job = get_job(connect(args.db), args.job_id)
    path = Path(job.log_path)
    if not path.exists():
        raise SystemExit(f"log does not exist: {path}")
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    for line in lines[-args.lines :]:
        print(line)


def cancel_job(args: argparse.Namespace) -> None:
    """Terminate a running job process group."""
    connection = connect(args.db)
    job = get_job(connection, args.job_id)
    if job.pid is None or not process_alive(job.pid):
        raise SystemExit(f"job {job.id} is not running")
    os.killpg(job.pid, signal.SIGTERM)
    update_job(
        connection,
        job.id,
        status="cancelled",
        finished_at=time.time(),
        exit_code=-signal.SIGTERM,
    )
    print(f"cancelled job {job.id}")


def quote_command(parts: list[str]) -> str:
    """Return shell command text from remaining CLI tokens."""
    return " ".join(shlex.quote(part) for part in parts)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    subparsers = parser.add_subparsers(dest="command_name", required=True)

    submit = subparsers.add_parser("submit")
    submit.add_argument("--name", required=True)
    submit.add_argument("--cmd", help="Shell command to run.")
    submit.add_argument("--log-dir", type=Path, default=DEFAULT_LOG_DIR)
    submit.add_argument("command_parts", nargs=argparse.REMAINDER)
    submit.set_defaults(func=submit_job)

    run = subparsers.add_parser("run")
    run.add_argument("--job-id", type=int, required=True)
    run.set_defaults(func=run_job)

    list_parser = subparsers.add_parser("list")
    list_parser.add_argument("--limit", type=int, default=20)
    list_parser.set_defaults(func=list_jobs_command)

    show = subparsers.add_parser("show")
    show.add_argument("job_id", type=int)
    show.set_defaults(func=show_job)

    tail = subparsers.add_parser("tail")
    tail.add_argument("job_id", type=int)
    tail.add_argument("--lines", type=int, default=40)
    tail.set_defaults(func=tail_job)

    cancel = subparsers.add_parser("cancel")
    cancel.add_argument("job_id", type=int)
    cancel.set_defaults(func=cancel_job)

    args = parser.parse_args()
    if args.command_name == "submit" and args.cmd is None:
        parts = args.command_parts
        if parts and parts[0] == "--":
            parts = parts[1:]
        args.command = quote_command(parts)
    elif args.command_name == "submit":
        args.command = args.cmd
    args.func(args)


if __name__ == "__main__":
    main()
