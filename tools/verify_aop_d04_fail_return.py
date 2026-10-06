#!/usr/bin/env python3
"""Verify the numerical and finite claims in the AOP fail-first return."""

from __future__ import annotations

import json
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import gmpy2

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_d04_root_window import (  # noqa: E402
    full_return_upper_floor_interval,
)
from tools.verify_aop_dir04 import (  # noqa: E402
    first_possible_miss_radius,
    log2_three_interval,
    verify_profile_depth_bound,
)

ROWS = (
    (114_208_327_604, 72_057_431_991, 25, 34, 34),
    (217_976_794_617, 137_528_045_312, 27, 36, 36),
    (1_411_629_234_715, 890_638_885_193, 28, 38, 38),
    (2_605_281_674_813, 1_643_749_725_074, 29, 38, 38),
    (3_798_934_114_911, 2_396_860_564_955, 29, 39, 38),
    (4_992_586_555_009, 3_149_971_404_836, 29, 39, 38),
)


@dataclass(frozen=True)
class RowAudit:
    n: int
    u: int
    scaled_error_lower: str
    scaled_error_upper: str
    return_upper: int
    interval_size: int
    ballot_persistence_radius: int
    unrestricted_persistence_radius: int
    reported_exclusion_radius: int


def scaled_error_interval(n: int, u: int, precision: int = 384) -> tuple[gmpy2.mpfr, gmpy2.mpfr]:
    """Enclose u(n-u log_2(3)) with directed rounding."""
    lambda_interval = log2_three_interval(precision)
    base = gmpy2.get_context().copy()
    base.precision = precision
    lower_context = base.copy()
    lower_context.round = gmpy2.RoundDown
    upper_context = base.copy()
    upper_context.round = gmpy2.RoundUp
    with gmpy2.context(lower_context):
        lower = gmpy2.mpfr(u) * (gmpy2.mpfr(n) - gmpy2.mpfr(u) * lambda_interval.upper)
    with gmpy2.context(upper_context):
        upper = gmpy2.mpfr(u) * (gmpy2.mpfr(n) - gmpy2.mpfr(u) * lambda_interval.lower)
    return lower, upper


def main() -> int:
    output_directory = Path("working_data/actual-orbit-packing/d04-fail-verify-01")
    output_directory.mkdir(parents=True, exist_ok=True)
    checkpoint_path = output_directory / "verification.jsonl"
    run_id = time.time_ns()
    audits = []
    with checkpoint_path.open("a", encoding="utf-8") as checkpoint:
        checkpoint.write(json.dumps({"event": "start", "run_id": run_id}) + "\n")
        checkpoint.flush()
        for n, u, expected_ballot, expected_unrestricted, reported in ROWS:
            floor_lower, floor_upper = full_return_upper_floor_interval(n, u, 384)
            assert floor_lower == floor_upper
            interval_size = floor_upper - 2**71 + 1
            ballot = first_possible_miss_radius(interval_size, ballot=True)
            unrestricted = first_possible_miss_radius(interval_size, ballot=False)
            assert (ballot, unrestricted) == (expected_ballot, expected_unrestricted)
            assert reported >= ballot
            error_lower, error_upper = scaled_error_interval(n, u)
            audit = RowAudit(
                n=n,
                u=u,
                scaled_error_lower=str(error_lower),
                scaled_error_upper=str(error_upper),
                return_upper=floor_upper,
                interval_size=interval_size,
                ballot_persistence_radius=ballot,
                unrestricted_persistence_radius=unrestricted,
                reported_exclusion_radius=reported,
            )
            audits.append(audit)
            checkpoint.write(
                json.dumps({"event": "row", "run_id": run_id, **asdict(audit)}, sort_keys=True)
                + "\n"
            )
            checkpoint.flush()
            print(
                f"[row] u={u} ballot={ballot} unrestricted={unrestricted} reported={reported}",
                flush=True,
            )

    profile_checks = {
        "u8_z5": verify_profile_depth_bound(8, 5, 174),
        "u11_z7": verify_profile_depth_bound(11, 7, 174),
    }
    payload = {
        "status": "verified",
        "rows": [asdict(audit) for audit in audits],
        "profile_partition_checks": profile_checks,
        "radius_convention": "literal optimizer-prefix word length",
        "unrestricted_warning": "B A^(R-1) is excluded by the coefficient-ballot condition",
    }
    with checkpoint_path.open("a", encoding="utf-8") as checkpoint:
        checkpoint.write(
            json.dumps(
                {
                    "event": "complete",
                    "profile_partition_checks": profile_checks,
                    "run_id": run_id,
                },
                sort_keys=True,
            )
            + "\n"
        )
        checkpoint.flush()
    output = output_directory / "verification.json"
    temporary = output.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(output)
    print(f"[complete] {json.dumps(payload, sort_keys=True)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
