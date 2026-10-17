"""One detached, supervised CPR1/23 saved-replay and finite E2 series."""

import hashlib
import importlib.util
import json
import os
import resource
import signal
import subprocess
import sys
import time
from pathlib import Path

import audit_e2

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
OWNED = Path(__file__).resolve().parent
ROUNDS = OWNED.parent.parent
RAW = ROOT / "working_data/CPR1/joint-compatibility-20261016"
MINK = ROUNDS / "cr14/2026-10-16-cr14-MINK14-02-files/mink_e2.py"
ROWAN = ROUNDS / "fr04/2026-10-16-fr04-ROWAN04-03-files/rowan04_checker.py"
WITNESSES = ROUNDS / "cr14/2026-10-13-cr14-CPR1-14-files/witnesses.json"
MEMORY = 1024**3


def atomic(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    tmp.replace(path)


def child_rss(child) -> int:
    ps = subprocess.run(["/bin/ps", "-o", "rss=", "-p", str(child.pid)], capture_output=True, text=True, timeout=1)
    if ps.returncode == 0 and ps.stdout.strip():
        rss = int(ps.stdout.strip()) * 1024
        if rss > MEMORY:
            raise RuntimeError("child memory ceiling")
        return rss
    if child.poll() is None and ps.returncode not in (0, 1):
        raise RuntimeError("RSS supervision unavailable")
    return 0


def limited_process(command, label, seconds):
    """Keep stdout, a timed heartbeat and final exit/RSS evidence for each child."""
    log = RAW / "logs" / f"{label}.log"
    start = time.monotonic()
    record = {"command": command, "status": "running", "rss_bytes_peak_observed": 0}
    receipt = RAW / f"{label}-process.json"
    atomic(receipt, record)
    with log.open("x") as stream:
        child = subprocess.Popen(command, stdout=stream, stderr=subprocess.STDOUT, start_new_session=True, cwd=ROOT)
        try:
            while child.poll() is None:
                elapsed = time.monotonic() - start
                rss = child_rss(child)
                record["rss_bytes_peak_observed"] = max(record["rss_bytes_peak_observed"], rss)
                if elapsed >= seconds:
                    raise TimeoutError(f"{label} wall ceiling")
                record["elapsed_seconds"] = elapsed
                atomic(receipt, record)
                print(
                    json.dumps(
                        {
                            "heartbeat": label,
                            "seconds": round(elapsed, 2),
                            "rss_bytes": record["rss_bytes_peak_observed"],
                        }
                    ),
                    flush=True,
                )
                time.sleep(0.2)
        except BaseException:
            if child.poll() is None:
                os.killpg(child.pid, signal.SIGTERM)
                try:
                    child.wait(timeout=1)
                except subprocess.TimeoutExpired:
                    os.killpg(child.pid, signal.SIGKILL)
                    child.wait()
            record["status"] = "partial: supervisor stop"
            raise
        finally:
            record["returncode"] = child.poll()
            record["elapsed_seconds"] = time.monotonic() - start
            if record["status"] == "running":
                record["status"] = "complete" if child.returncode == 0 else "failed or partial"
            atomic(receipt, record)
    if child.returncode != 0:
        raise RuntimeError(f"{label} exit {child.returncode}; retained {log}")


def load_rowan():
    spec = importlib.util.spec_from_file_location("rowan_independent", ROWAN)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    # Darwin may reject RLIMIT_DATA despite reporting an unlimited hard bound.
    # Child RSS supervision and the small preflight input domain remain enforced.
    heap_limit = "enforced"
    try:
        resource.setrlimit(resource.RLIMIT_DATA, (MEMORY, MEMORY))
    except (ValueError, OSError) as exc:
        heap_limit = f"unavailable: {exc}; RSS supervision active"

    source_hash = hashlib.sha256(MINK.read_bytes()).hexdigest()
    if source_hash != "a3d0af29b0946d2fb53f30da963a24e4655882b868f73c4837cb1856ee18c668":
        raise ValueError("MINK final reviewed source changed")
    state = {
        "status": "running",
        "baseline": "26d2524d9",
        "python": sys.version,
        "mink_sha256": source_hash,
        "heap_limit": heap_limit,
        "runs": {},
        "audits": {},
    }
    path = RAW / "series.json"
    atomic(path, state)
    start = time.monotonic()
    producer_pairs = producer_transitions = producer_roots = output_bytes = 0

    def timeout(*_):
        raise TimeoutError("E2 aggregate wall ceiling")

    signal.signal(signal.SIGALRM, timeout)
    try:
        limited_process(
            [
                sys.executable,
                str(OWNED / "e1_joint_probe.py"),
                "--witnesses",
                str(WITNESSES),
                "--output-dir",
                str(RAW / "e1"),
            ],
            "e1",
            30,
        )
        checker = load_rowan()
        state["e1_audit"] = checker.check_e1_files(WITNESSES, RAW / "e1/results.jsonl")
        atomic(path, state)
        signal.alarm(240)
        e2_start = time.monotonic()
        for label in ("tiny", "q27", "heterogeneous"):
            config = OWNED / f"e2-{label}.json"
            output = RAW / f"e2-{label}"
            limited_process(
                [sys.executable, str(MINK), "--config", str(config), "--output-dir", str(output)], f"e2-{label}", 60
            )
            summary = json.loads((output / "summary.json").read_text())
            state["runs"][label] = summary
            atomic(path, state)
            state["audits"][label] = audit_e2.audit(config, output)
            producer_pairs += summary["pair_trials"]
            producer_transitions += summary["forward_transitions"]
            producer_roots += summary["root_instances"]
            output_bytes += sum(p.stat().st_size for p in output.iterdir() if p.is_file())
            state["resources"] = {
                "producer_pairs": producer_pairs,
                "independent_pairs": audit_e2.PAIRS,
                "producer_transitions": producer_transitions,
                "independent_transitions": audit_e2.TRANSITIONS,
                "producer_root_instances_sum": producer_roots,
                "independent_word_root_pairs": len(audit_e2.REPLAY_ROOTS),
                "e2_output_bytes": output_bytes,
                "e2_seconds": time.monotonic() - e2_start,
            }
            # Include grid construction and independent rejected-root work conservatively.
            if producer_pairs + audit_e2.PAIRS + producer_transitions + audit_e2.TRANSITIONS > 1000000:
                raise RuntimeError("aggregate scored-work ceiling")
            if producer_transitions + audit_e2.TRANSITIONS + 662 > 2000000:
                raise RuntimeError("aggregate transition ceiling")
            # Preflight gives 1,602 possible word/root pairs across all cases.
            # Each producer native-grid input is in this same direct-audit domain;
            # repeated replay of a shared input is not a new input root.
            if len(audit_e2.REPLAY_ROOTS) + 3 > 2048:
                raise RuntimeError("aggregate distinct input-root ceiling")
            if output_bytes > 256 * 1024**2:
                raise RuntimeError("aggregate output ceiling")
            atomic(path, state)
            print(json.dumps({"verified": label, "totals": state["audits"][label]["totals"]}), flush=True)
        signal.alarm(0)
        state["status"] = "complete and independently checked"
    except BaseException as exc:
        state["status"] = "partial or failed"
        state["error"] = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        signal.alarm(0)
        state["elapsed_seconds"] = time.monotonic() - start
        state["driver_peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        atomic(path, state)
        print(json.dumps({"series_status": state["status"], "seconds": state["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
