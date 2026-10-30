"""Static, preregistered run-parity composition of the adopted E64 list."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def valuation_two(value: int) -> int:
    if value <= 0:
        raise ValueError("Positive valuation input required")
    return (value & -value).bit_length() - 1


def main() -> None:
    raw = (HERE / "e64-input.json").read_bytes()
    data = json.loads(raw)
    roots = data["survivors"]
    if len(roots) != 70 or roots != sorted(set(roots)):
        raise ArithmeticError("Wrong static source shape")
    native_mod30 = [
        {"root": m, "nu2_m_plus_1": valuation_two(m + 1)}
        for m in roots if m % 30 == 1
    ]
    odd_run_hits = [
        item["root"] for item in native_mod30 if item["nu2_m_plus_1"] % 2 == 1
    ]
    ab_hits = [m for m in roots if m % 1440 == 1351]
    endpoint_bounds = [
        {
            "terminal_B_blocks": s,
            "least_t": (13 * pow(3**s, -1, 16)) % 16,
            "root_floor": 1 + 30 * 3**s * ((13 * pow(3**s, -1, 16)) % 16),
        }
        for s in range(1, 9)
    ]
    k_candidates = [
        k for k in range(1, 6) if (65536*k - 1) % 11 == 0
    ]
    result = {
        "status": "complete_static_composition",
        "source_git_blob": "9472ec3c754365fe9c0eee1031b03d1dbf0d1868",
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "source_certificate_sha256": data["certificate_sha256"],
        "source_count": len(roots),
        "prefix_through_5456": [m for m in roots if m <= 5456],
        "mod30_candidates": native_mod30,
        "odd_run_parity_hits": odd_run_hits,
        "ab_mod1440_hits": ab_hits,
        "terminal_bounds": endpoint_bounds,
        "initial_four_A_k_candidates": k_candidates,
        "initial_four_A_v_candidates": [(65536*k - 1)//11 for k in k_candidates],
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "new_trajectory_updates": 0,
    }
    output = HERE / "run-parity-receipt.json"
    if output.exists():
        raise FileExistsError("Preserve earlier static receipt")
    output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

