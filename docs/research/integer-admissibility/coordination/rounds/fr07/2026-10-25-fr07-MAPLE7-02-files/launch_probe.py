#!/usr/bin/env python3
"""Synchronous resource and evidence wrapper for the fixed MAPLE7/02 probe."""
import argparse
import datetime
import hashlib
import json
import pathlib
import resource
import subprocess
import sys
import time

WALL_SECONDS = 45
CPU_SECONDS = 40
ADDRESS_BYTES = 256 * 1024 * 1024
OUTPUT_BYTES = 8 * 1024 * 1024


def child_limits():
    resource.setrlimit(resource.RLIMIT_CPU, (CPU_SECONDS, CPU_SECONDS))
    resource.setrlimit(resource.RLIMIT_AS, (ADDRESS_BYTES, ADDRESS_BYTES))
    resource.setrlimit(resource.RLIMIT_FSIZE, (OUTPUT_BYTES, OUTPUT_BYTES))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("producer", "checker"))
    args = parser.parse_args()
    base = pathlib.Path(__file__).resolve().parent
    if args.mode == "producer":
        source = "profile_capacity.py"
        data_dir = "profile-capacity"
        command = [sys.executable, "-S", source, data_dir]
    else:
        gate = json.loads((base / "producer-launch.json").read_text())
        if gate.get("status") != "SUCCESS" or gate.get("exit_code") != 0:
            raise SystemExit("checker blocked: producer did not finish successfully")
        source = "profile_capacity_check.py"
        data_dir = "profile-capacity-check"
        command = [sys.executable, "-S", source, "profile-capacity",
                   "--output", data_dir + "/check.json"]
    if (base / data_dir).exists():
        raise SystemExit("refusing to overwrite an existing run directory")
    stem = args.mode + "-launch"
    for suffix in (".json", ".stdout.txt", ".stderr.txt"):
        if (base / (stem + suffix)).exists():
            raise SystemExit("refusing to overwrite existing launch evidence")
    source_bytes = (base / source).read_bytes()
    started = time.monotonic()
    report = {
        "mode": args.mode,
        "command": command,
        "cwd": str(base),
        "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "python": sys.version,
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "limits": {"wall_seconds": WALL_SECONDS, "cpu_seconds": CPU_SECONDS,
                   "address_space_bytes": ADDRESS_BYTES, "output_bytes": OUTPUT_BYTES},
        "status": "ERROR",
    }
    with (base / (stem + ".stdout.txt")).open("xb") as stdout, \
            (base / (stem + ".stderr.txt")).open("xb") as stderr:
        try:
            result = subprocess.run(command, cwd=base, stdout=stdout, stderr=stderr,
                                    timeout=WALL_SECONDS, preexec_fn=child_limits,
                                    check=False)
            report["exit_code"] = result.returncode
            report["status"] = "SUCCESS" if result.returncode == 0 else "CHILD_FAILURE"
        except subprocess.TimeoutExpired:
            report["exit_code"] = None
            report["status"] = "WALL_LIMIT"
        except OSError as exc:
            report["exit_code"] = None
            report["reason"] = str(exc)
    usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    report["wall_seconds"] = round(time.monotonic() - started, 6)
    report["cpu_user_seconds"] = usage.ru_utime
    report["cpu_system_seconds"] = usage.ru_stime
    report["max_rss_kib"] = usage.ru_maxrss
    paths = sorted((base / data_dir).rglob("*")) if (base / data_dir).exists() else []
    paths += [base / (stem + ".stdout.txt"), base / (stem + ".stderr.txt")]
    report["output_files"] = {
        str(path.relative_to(base)): {
            "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }
        for path in paths if path.is_file()
    }
    report["output_bytes_before_report"] = sum(
        value["bytes"] for value in report["output_files"].values())
    provisional = (json.dumps(report, indent=2, sort_keys=True) + "\n").encode()
    if report["output_bytes_before_report"] + len(provisional) > OUTPUT_BYTES:
        report["status"] = "OUTPUT_LIMIT"
    with (base / (stem + ".json")).open("x") as handle:
        json.dump(report, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print(json.dumps({"mode": args.mode, "status": report["status"],
                      "exit_code": report["exit_code"], "wall_seconds": report["wall_seconds"],
                      "output_bytes_before_report": report["output_bytes_before_report"]}))
    return 0 if report["status"] == "SUCCESS" else 1


if __name__ == "__main__":
    sys.exit(main())
