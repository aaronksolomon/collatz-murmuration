"""Exact registered root-local R13 and canonical-endpoint preflight."""

import argparse
import json
from collections import Counter
from pathlib import Path

U = 137_528_045_312
Z = 80_448_749_305
A = 2**71


def valuation_two(value: int) -> int:
    if value <= 0:
        raise ValueError("A positive integer is required")
    return (value & -value).bit_length() - 1


def cylinder(root: int, a: int, h_minus: int, k: int, h_plus: int) -> dict[str, int]:
    """Return the independently checkable adjacent-excursion CRT certificate."""
    binary = 2 ** (k + h_plus + 1)
    ternary = 3**a
    b = (2**k * pow(3**k, -1, binary) * (1 + 2**h_plus) - 1) % binary
    c = (-pow(2**h_minus, -1, ternary)) % ternary
    residue = b + binary * ((c - b) * pow(binary, -1, ternary) % ternary)
    modulus = binary * ternary
    if root % modulus != residue:
        raise ValueError("Surviving root does not match its CRT certificate")
    return {
        "a": a, "h_minus": h_minus, "k": k, "h_plus": h_plus,
        "incoming_height": h_minus - (a * Z + U - 1) // U,
        "outgoing_height": k * Z // U - h_plus,
        "residue": residue, "modulus": modulus,
    }


def screen(root: int) -> dict[str, object]:
    if not (A < root < 10**22 and root % 4 == 3 and root % 3 != 0):
        raise ValueError("Registered root premises failed")
    k = valuation_two(root + 1)
    h_plus = valuation_two(3**k * ((root + 1) // 2**k) - 1)
    result: dict[str, object] = {
        "root": root, "k": k, "h_plus": h_plus, "status": "rejected",
        "first_gate": "", "incoming_tested": 0, "incoming_failures": {}, "types": [],
    }
    if not 2 <= k <= 85:
        result["first_gate"] = "outgoing_length"
        return result
    if not 1 <= h_plus <= 3:
        result["first_gate"] = "outgoing_gap"
        return result
    if h_plus > k * Z // U:
        result["first_gate"] = "outgoing_canonical_height"
        return result
    failures: Counter[str] = Counter()
    types = []
    for a in range(1, 86):
        for h_minus in range(1, 4):
            if h_minus * U < a * Z:
                failures["incoming_canonical_height"] += 1
            elif (2**h_minus * root + 1) % (3**a):
                failures["incoming_ternary_cylinder"] += 1
            else:
                types.append(cylinder(root, a, h_minus, k, h_plus))
    result["incoming_tested"] = 255
    result["incoming_failures"] = dict(failures)
    result["types"] = types
    result["status"] = "local_survivor" if types else "rejected"
    result["first_gate"] = "none" if types else "no_incoming_type"
    return result


def run(output: Path) -> None:
    roots = sorted(A + offset + 12 * j for offset in (3, 11) for j in range(32))
    if len(set(roots)) != 64:
        raise ValueError("Root-panel coverage error")
    counts: Counter[str] = Counter()
    gates: Counter[str] = Counter()
    total_types = total_incoming = 0
    with (output / "roots.jsonl").open("x") as stream:
        for root in roots:
            row = screen(root)
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()
            counts[str(row["status"])] += 1
            gates[str(row["first_gate"])] += 1
            total_types += len(row["types"])
            total_incoming += int(row["incoming_tested"])
            print(f"root={root} status={row['status']} types={len(row['types'])}", flush=True)
    summary = {
        "status": "complete", "row": {"n": U + Z, "u": U, "z": Z},
        "basin_floor": A, "roots_checked": len(roots), "statuses": dict(counts),
        "first_gates": dict(gates), "incoming_pairs_checked": total_incoming,
        "surviving_types": total_types, "neighbor_states_assigned": 0,
        "full_fibers_tested": 0,
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    run(parser.parse_args().output_dir)
