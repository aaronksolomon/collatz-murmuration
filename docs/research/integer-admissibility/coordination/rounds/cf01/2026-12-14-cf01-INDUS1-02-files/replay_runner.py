"""Operational wrapper for unchanged, published TIBER1 scripts; no new probe."""
from __future__ import annotations

import json
import resource
import selectors
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COMMANDS = {
    "run3": [sys.executable, "-I", "-u", "long_orbits.py"],
    "run6": [sys.executable, "-I", "-u", "verify_cycles.py", "out-run2.txt"],
    "run7": ["./census", "long", "0x75", "10000000", "1500"],
}
LIMITS = {"run3": 600, "run6": 300, "run7": 1560}


def main() -> None:
    mode = sys.argv[1]
    command = COMMANDS[mode]
    resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
    started = time.monotonic()
    process = subprocess.Popen(
        command, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, bufsize=1,
    )
    if process.stdout is None:
        raise RuntimeError("No child output pipe")
    selector = selectors.DefaultSelector()
    selector.register(process.stdout, selectors.EVENT_READ)
    next_heartbeat = started + 5
    with (ROOT / f"replay-{mode}.txt").open("w") as output, (ROOT / f"monitor-{mode}.jsonl").open("w") as monitor:
        monitor.write(json.dumps({"event": "start", "command": command, "wall_limit": LIMITS[mode]}) + "\n")
        monitor.flush()
        while True:
            for key, _ in selector.select(timeout=1):
                line = key.fileobj.readline()
                if line:
                    output.write(line)
                    output.flush()
                    print(line, end="", flush=True)
            now = time.monotonic()
            if now >= next_heartbeat:
                event = {"event": "heartbeat", "elapsed_seconds": round(now - started, 3)}
                monitor.write(json.dumps(event) + "\n")
                monitor.flush()
                print(json.dumps(event), flush=True)
                next_heartbeat = now + 5
            if now - started > LIMITS[mode] and process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                monitor.write(json.dumps({"event": "outer_timeout"}) + "\n")
                monitor.flush()
            if process.poll() is not None:
                for line in process.stdout:
                    output.write(line)
                    print(line, end="", flush=True)
                output.flush()
                break
        event = {"event": "end", "returncode": process.returncode, "elapsed_seconds": round(time.monotonic() - started, 3)}
        monitor.write(json.dumps(event) + "\n")
        monitor.flush()
        print(json.dumps(event), flush=True)
    raise SystemExit(process.returncode)


if __name__ == "__main__":
    main()
