"""Saved-data check via direct modular cylinders, without probe imports."""

import json
import sys
from collections import Counter
from pathlib import Path


def require(condition: bool, label: str) -> None:
    if not condition:
        raise ValueError(label)


def direct_outgoing(root: int) -> list[tuple[int, int]]:
    found = []
    for k in range(2, 86):
        for h in range(1, 4):
            modulus = 1 << (k + h + 1)
            rhs = ((1 << k) * pow(3, -k, modulus) * (1 + (1 << h)) - 1) % modulus
            if root % modulus == rhs:
                found.append((k, h))
    return found


def direct_incoming(root: int, u: int, z: int, k: int, h: int) -> tuple[list[tuple[int, int, int, int]], Counter[str]]:
    found = []
    failures: Counter[str] = Counter()
    for a in range(1, 86):
        for h_minus in range(1, 4):
            if h_minus < -(-a * z // u):
                failures["incoming_canonical_height"] += 1
            elif root % pow(3, a) != -pow(2, -h_minus, pow(3, a)) % pow(3, a):
                failures["incoming_ternary_cylinder"] += 1
            else:
                found.append((a, h_minus, k, h))
    return found, failures


def verify(folder: Path) -> dict[str, object]:
    u, z, basin = 137_528_045_312, 80_448_749_305, 1 << 71
    rows = [json.loads(line) for line in (folder / "roots.jsonl").read_text().splitlines()]
    expected_roots = sorted(basin + b + 12 * j for j in range(32) for b in (3, 11))
    require([row["root"] for row in rows] == expected_roots, "root coverage")
    process = json.loads((folder / "process_status.json").read_text())
    require(process == {"status": "finished", "exit_code": 0}, "process outcome")
    statuses: Counter[str] = Counter()
    gates: Counter[str] = Counter()
    incoming_count = type_count = 0
    for row in rows:
        root = row["root"]
        require(basin < root < 10**22 and root % 4 == 3 and root % 3, "root premises")
        outgoing = direct_outgoing(root)
        require(len(outgoing) <= 1, "outgoing uniqueness")
        k, h = row["k"], row["h_plus"]
        require((root + 1) % (1 << (k + 1)) == 1 << k, "reported outgoing length")
        shifted = pow(3, k) * ((root + 1) // (1 << k)) - 1
        require(shifted % (1 << (h + 1)) == 1 << h, "reported outgoing gap")
        reason = "none"
        expected_types = []
        failures: Counter[str] = Counter()
        checked = 0
        if not 2 <= k <= 85:
            reason = "outgoing_length"
        elif not 1 <= h <= 3:
            reason = "outgoing_gap"
        elif h * u > k * z:
            reason = "outgoing_canonical_height"
        else:
            require(outgoing == [(k, h)], "direct outgoing cylinder")
            checked = 255
            expected_types, failures = direct_incoming(root, u, z, k, h)
            if not expected_types:
                reason = "no_incoming_type"
        if reason in ("outgoing_length", "outgoing_gap"):
            require(not outgoing, "exhaustive outgoing rejection")
        require(row["first_gate"] == reason, "first gate")
        require(row["incoming_tested"] == checked and row["incoming_failures"] == dict(failures), "incoming coverage")
        actual_types = [(t["a"], t["h_minus"], t["k"], t["h_plus"]) for t in row["types"]]
        require(actual_types == expected_types, "full type list")
        for t in row["types"]:
            a, hm = t["a"], t["h_minus"]
            binary, ternary = 1 << (k + h + 1), pow(3, a)
            residue = t["residue"]
            require(t["modulus"] == binary * ternary and 0 <= residue < binary * ternary, "CRT normalization")
            require(root % (binary * ternary) == residue, "CRT membership")
            require(t["incoming_height"] == hm - (-(-a * z // u)), "incoming height")
            require(t["outgoing_height"] == k * z // u - h, "outgoing height")
        status = "local_survivor" if expected_types else "rejected"
        require(row["status"] == status, "status")
        statuses[status] += 1
        gates[reason] += 1
        incoming_count += checked
        type_count += len(expected_types)
    expected_summary = {
        "status": "complete", "row": {"n": u + z, "u": u, "z": z},
        "basin_floor": basin, "roots_checked": 64, "statuses": dict(statuses),
        "first_gates": dict(gates), "incoming_pairs_checked": incoming_count,
        "surviving_types": type_count, "neighbor_states_assigned": 0, "full_fibers_tested": 0,
    }
    require(json.loads((folder / "summary.json").read_text()) == expected_summary, "summary")
    return {"status": "pass", "roots_checked": 64, "direct_outgoing_cylinders_checked": 64 * 84 * 3,
            "surviving_types_checked": type_count, "root_values_kept_separate": True}


if __name__ == "__main__":
    print(json.dumps(verify(Path(sys.argv[1])), sort_keys=True))
