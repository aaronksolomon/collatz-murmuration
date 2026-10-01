"""External ceiling; preserve a status even if the worker is terminated."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    output = Path(sys.argv[1])
    code = Path(__file__).resolve().parent
    try:
        result = subprocess.run(
            [
                sys.executable,
                "-u",
                str(code / "row_admission.py"),
                "--input",
                str(code.parent / "inputs.json"),
                "--output-dir",
                str(output),
            ],
            timeout=60,
            check=False,
        )
        state = {"status": "finished" if result.returncode == 0 else "failed", "exit_code": result.returncode}
    except subprocess.TimeoutExpired:
        state = {"status": "capped", "exit_code": 124}
    (output / "process_status.json").write_text(json.dumps(state, indent=2) + "\n")
    sys.exit(state["exit_code"])
