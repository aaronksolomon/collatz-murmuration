"""Registered external cap for the two-excursion extension."""

import json
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    source, out = map(Path, sys.argv[1:])
    try:
        result = subprocess.run(
            [sys.executable, "-u", str(Path(__file__).with_name("two_excursions.py")),
             "--input", str(source), "--output-dir", str(out)],
            timeout=10, check=False,
        )
        state = {"status": "finished" if result.returncode == 0 else "failed", "exit_code": result.returncode}
    except subprocess.TimeoutExpired:
        state = {"status": "capped", "exit_code": 124}
    (out / "process_status.json").write_text(json.dumps(state, indent=2) + "\n")
    sys.exit(state["exit_code"])
