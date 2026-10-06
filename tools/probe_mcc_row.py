"""Execute a prepared MCC row probe; normally launched by its screen script."""

from __future__ import annotations

import argparse
import json
import signal
from pathlib import Path

from collatz.mcc_probe import run_probe


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args()

    def interrupted(signum: int, frame: object) -> None:
        raise KeyboardInterrupt(f"Received signal {signum}")

    signal.signal(signal.SIGTERM, interrupted)

    def timed_out(signum: int, frame: object) -> None:
        raise TimeoutError("Configured wall-time ceiling reached")

    seconds = json.loads(args.config.read_text())["config"]["seconds"]
    signal.signal(signal.SIGALRM, timed_out)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        run_probe(args.config)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


if __name__ == "__main__":
    main()
