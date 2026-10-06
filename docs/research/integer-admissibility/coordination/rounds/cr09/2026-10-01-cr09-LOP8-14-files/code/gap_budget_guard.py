"""External ten-second cap for the registered saved-type budget pass."""

import json
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    source, output = map(Path, sys.argv[1:])
    try:
        result = subprocess.run(
            [sys.executable, "-u", str(Path(__file__).with_name("gap_budget.py")),
             str(source), str(output)], timeout=10, check=False,
        )
        status = dict(status="completed" if result.returncode == 0 else "failed",
                      exit_code=result.returncode)
    except subprocess.TimeoutExpired:
        status = dict(status="capped", exit_code=124)
    (output / "process_status.json").write_text(json.dumps(status, indent=2) + "\n")
    sys.exit(status["exit_code"])
