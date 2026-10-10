"""Exercise resource supervision using tiny local child processes, not Lean jobs."""

from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.run_lean_command import command_slot, run_command


class LeanCommandTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def receipt(self) -> dict:
        paths = list((self.root / "working_data/lean01/command-runs").glob("*.json"))
        self.assertEqual(len(paths), 1)
        return json.loads(paths[0].read_text())

    def test_argv_and_environment_are_forwarded_without_shell(self) -> None:
        output = self.root / "received.json"
        code = (
            "import json,os,sys;open(sys.argv[1],'w').write(json.dumps([sys.argv[2:],"
            "os.getenv('LEAN_NUM_THREADS'),os.getenv('MATHLIB_NO_CACHE_ON_UPDATE'),os.getcwd()]))"
        )
        argv = [sys.executable, "-c", code, str(output), "space argument", "$(not_a_command)"]
        self.assertEqual(run_command(self.root, self.root, "researcher", argv), 0)
        self.assertEqual(
            json.loads(output.read_text()), [["space argument", "$(not_a_command)"], "1", "1", str(self.root.resolve())]
        )
        record = self.receipt()
        self.assertEqual(record["timeout_seconds"], 600)
        self.assertEqual(record["rss_limit_mib"], 4096)
        self.assertEqual(record["reason"], "completed")

    def test_slots_exclude_other_process_and_release(self) -> None:
        code = (
            "from pathlib import Path;from tools.run_lean_command import command_slot;import sys\n"
            "with command_slot(Path(sys.argv[1])) as slot: print(slot)"
        )
        with command_slot(self.root) as first, command_slot(self.root) as second:
            self.assertEqual((first, second), (0, 1))
            child = subprocess.run(
                [sys.executable, "-c", code, str(self.root)], capture_output=True, text=True, check=True
            )
            self.assertEqual(child.stdout.strip(), "None")
            self.assertEqual(run_command(self.root, self.root, "researcher", ["never-launch-this"]), 75)
        with command_slot(self.root) as released:
            self.assertEqual(released, 0)
        self.assertEqual(self.receipt()["reason"], "slots-busy")

    def test_timeout_kills_descendant_group(self) -> None:
        pidfile = self.root / "pid"
        code = (
            "import subprocess,sys,time; p=subprocess.Popen([sys.executable,'-c','import time;time.sleep(30)']);"
            "open(sys.argv[1],'w').write(str(p.pid));time.sleep(30)"
        )
        with patch("tools.run_lean_command.LIMITS", {"researcher": (0.4, 4096)}):
            result = run_command(self.root, self.root, "researcher", [sys.executable, "-c", code, str(pidfile)])
        self.assertEqual(result, 124)
        self.assertEqual(self.receipt()["reason"], "timeout")
        pid = int(pidfile.read_text())
        self.addCleanup(self.kill_if_alive, pid)
        for _ in range(20):
            state = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True, text=True).stdout.strip()
            if not state or state.startswith("Z"):
                break
            time.sleep(0.05)
        self.assertTrue(not state or state.startswith("Z"), f"descendant remains running: {state}")

    @staticmethod
    def kill_if_alive(pid: int) -> None:
        try:
            os.kill(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass

    def test_memory_limit_reports_peak_and_stops(self) -> None:
        with patch("tools.run_lean_command.group_rss_kib", return_value=6144 * 1024 + 1):
            result = run_command(
                self.root, self.root, "integrator", [sys.executable, "-c", "import time;time.sleep(30)"]
            )
        self.assertEqual(result, 137)
        record = self.receipt()
        self.assertEqual(record["reason"], "rss-limit")
        self.assertEqual(record["peak_rss_kib"], 6144 * 1024 + 1)
        self.assertEqual(record["timeout_seconds"], 1800)

    def test_process_inspection_failure_kills_child(self) -> None:
        error = subprocess.CalledProcessError(1, ["ps", "-axo", "pgid=,rss="])
        with patch("tools.run_lean_command.group_rss_kib", side_effect=error):
            result = run_command(
                self.root, self.root, "researcher", [sys.executable, "-c", "import time;time.sleep(30)"]
            )
        self.assertEqual(result, 125)
        record = self.receipt()
        self.assertEqual(record["reason"], "supervisor-error")
        self.assertIn("ps", record["error"])
        with self.assertRaises(ProcessLookupError):
            os.kill(record["pid"], 0)

    def test_child_failure_preserves_exit_code(self) -> None:
        self.assertEqual(
            run_command(self.root, self.root, "researcher", [sys.executable, "-c", "raise SystemExit(7)"]), 7
        )
        self.assertEqual(self.receipt()["reason"], "child-failed")


if __name__ == "__main__":
    unittest.main()
