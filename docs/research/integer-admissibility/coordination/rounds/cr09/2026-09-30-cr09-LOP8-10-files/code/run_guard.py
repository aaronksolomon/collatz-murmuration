"""External wall guard for the detached finite preflight."""

import json
import subprocess
import sys
from pathlib import Path

raw = Path(sys.argv[1])
raw.mkdir(parents=True, exist_ok=True)
script = Path(__file__).with_name("row_preflight.py")
try:
    result = subprocess.run([sys.executable, "-u", str(script), "--output-dir", str(raw)], timeout=10, check=False)
    status = {"status": "finished" if result.returncode == 0 else "failed", "exit_code": result.returncode}
except subprocess.TimeoutExpired:
    status = {"status": "capped", "reason": "10-second external wall limit", "exit_code": 124}
(raw / "process_status.json").write_text(json.dumps(status, indent=2) + "\n")
print(json.dumps(status), flush=True)
sys.exit(status["exit_code"])
