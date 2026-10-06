"""Run the preregistered CE-01 32-root density certificate."""

from __future__ import annotations

import argparse
import json
import signal
import threading
from pathlib import Path

from tools.probe_mcc_pinned import Config, run_probe

PREREG = "docs/research/integer-admissibility/descent-completion/preregistrations/CE01-head-cert-01.md"
GPT_RETURN = "docs/research/integer-admissibility/coordination/rounds/ce01/2026-09-21-03-first-edit-return.md"
GPT_DISPOSITION = "docs/research/integer-admissibility/coordination/rounds/ce01/2026-09-21-05-ce01-disposition.md"
TRA_SOURCE = (
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/results/tra-head-closure-results.md"
)
SOURCES = (
    "tools/probe_mcc_pinned.py",
    "tools/probe_ce01_head.py",
    "tools/check_ce01_head.py",
    "tools/run_ce01_head.zsh",
    "tests/test_probe_mcc_pinned.py",
    "tests/test_probe_ce01_head.py",
    PREREG,
    GPT_RETURN,
    GPT_DISPOSITION,
    TRA_SOURCE,
)
DOMAIN = "CE-01 exceptional head H: exact 32-root list, N <= 512"


def exceptional_roots() -> tuple[int, ...]:
    """Verify CE-e's exact entrance and return all roots below 2^75."""
    entrance, remainder = divmod(5969 * 2**67 - 1568693, 7153)
    roots = tuple(entrance + index * 2**70 for index in range(32))
    if (
        remainder
        or not 0 < entrance < 2**70
        or len(set(roots)) != 32
        or roots[-1] >= 2**75
        or entrance + 32 * 2**70 < 2**75
    ):
        raise ValueError("CE-01 exceptional-root arithmetic failed")
    return roots


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cancel = threading.Event()
    for signum in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(signum, lambda _signum, _frame: cancel.set())
    result = run_probe(
        args.output,
        Config(max_per_root=512, max_total=16384, max_bits=4096, seconds=30),
        registered_roots=exceptional_roots(),
        domain=DOMAIN,
        sources=SOURCES,
        cancel=cancel,
    )
    print(
        json.dumps({key: result[key] for key in ("status", "reason", "transitions", "certified_root_indices")}),
        flush=True,
    )
    return 0 if result["status"] == "complete" else (2 if result["status"] == "model_audit" else 1)


if __name__ == "__main__":
    raise SystemExit(main())
