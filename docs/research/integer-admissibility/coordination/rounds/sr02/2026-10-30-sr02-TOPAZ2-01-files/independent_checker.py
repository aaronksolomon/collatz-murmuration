"""Independent TOPAZ2 arithmetic verifier.

The certificate uses affine BLOCK composition for the eight heads and direct
integer dynamics for their admitted roots. It neither imports nor executes
the producer. See run.md for the fixed domain and independent preregistration.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import platform
import time
from fractions import Fraction
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
START = time.monotonic()
OUT = HERE / "independent-receipt.json"
ALPHABET = ("1110", "1101")
CAPS = (960407, 68052, 4092)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def checkpoint(receipt: dict[str, Any], message: str) -> None:
    OUT.write_text(json.dumps(receipt, indent=2, sort_keys=True)+"\n",
                   encoding="utf-8")
    print(message, flush=True)
    if time.monotonic()-START > 30:
        raise TimeoutError("Independent preregistered 30-second ceiling reached")


def native_block(x: int) -> tuple[str, int, list[int]]:
    states = [x]
    bits = []
    for _ in range(4):
        bit = x % 2
        bits.append(str(bit))
        x = (3*x+1)//2 if bit else x//2
        states.append(x)
    return "".join(bits), x, states


def threshold_check(cap: int, r: int, s: int) -> dict[str, Any]:
    head = lambda k: 11*27**k*(cap+k)+19*16**k
    tail = lambda k: cap*4**k-2*3**k+2**k
    comparisons = {
        "head_previous_fails": head(r-1) < 16**1369,
        "head_threshold_passes": head(r) >= 16**1369,
        "tail_previous_fails": tail(s-1) < 3**2490,
        "tail_threshold_passes": tail(s) >= 3**2490,
    }
    require(all(comparisons.values()), "Incorrect extent threshold")
    return {"cap": cap, "r": r, "s": s, **comparisons,
            "window_bits_lower_bound": 4*r+2*s}


def capacity(k: int, cap: int, kind: str) -> int:
    if kind == "A":
        upper = Fraction(27, 16)**k*(11*cap+38)-19
        radix = 16
    else:
        upper = Fraction(4, 3)**k*(cap-1)
        radix = 3
    result, power = 0, 1
    while power*radix <= upper:
        power *= radix
        result += 1
    require(Fraction(power) <= upper < power*radix,
            "Incorrect capacity bracket")
    return result


def maximum_reach(cap: int, kind: str) -> dict[str, Any]:
    total = 1369 if kind == "A" else 2490
    k, changed = 0, 0
    rows = []
    while True:
        permitted = capacity(k, cap, kind)
        reach = k+permitted
        rows.append({"after_changed": changed, "run_starts": k,
                     "max_run": permitted, "last_reach": reach})
        if reach >= total:
            return {"cap": cap, "region": kind, "blocks": total,
                    "minimum_required_changes": changed, "schedule": rows}
        k = reach+1
        changed += 1
        require(changed <= 100, "Unexpected envelope cost")


def main() -> None:
    require(not OUT.exists(), "Do not overwrite independent evidence")
    result: dict[str, Any] = {
        "status": "running", "scope": "TOPAZ2/01 fixed independent verification",
        "python": platform.python_version(),
        "independence": "No producer imported or executed; block composition",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "extent_checks": [], "distributed_checks": [],
        "head_table": [], "native_failures": [],
    }
    checkpoint(result, "Independent verification started")
    for args in ((960407,1147,1964), (68052,1148,1966)):
        result["extent_checks"].append(threshold_check(*args))
    checkpoint(result, "Endpoint thresholds independently verified")
    expected_costs = {960407:(21,16), 68052:(22,17), 4092:(23,18)}
    for cap in CAPS:
        for index, kind in enumerate(("A", "B")):
            checked = maximum_reach(cap, kind)
            require(checked["minimum_required_changes"] ==
                    expected_costs[cap][index], "Distributed threshold differs")
            result["distributed_checks"].append(checked)
        checkpoint(result, f"Distributed envelope verified at M={cap}")

    modulus = 16**3
    slope_numerator = 27**3
    inverse = pow(slope_numerator, -1, modulus)
    residues = []
    admitted = []
    for choices in itertools.product((0,1), repeat=3):
        constants = tuple(19+4*bit for bit in choices)
        rho = (27**2*constants[0] +
               27*16*constants[1] + 16**2*constants[2])
        residue = (-inverse*rho) % modulus
        word = "".join(ALPHABET[bit] for bit in choices)
        require((slope_numerator*residue+rho) % modulus == 0,
                "Block composition inverse residue failed")
        x, observed = residue, ""
        for _ in range(3):
            bits, x, _ = native_block(x)
            observed += bits
        require(observed == word, "Block cylinder failed native replay")
        reason = []
        if not 605 <= residue <= 4092:
            reason.append("outside height interval")
        if residue % 4 != 3:
            reason.append("wrong mod-four class")
        if residue % 3 == 0:
            reason.append("multiple of three")
        result["head_table"].append({
            "choices": "".join(map(str,choices)), "word": word,
            "block_constants": constants, "rho": rho,
            "residue_mod4096": residue,
            "admitted": not reason, "exclusion_reasons": reason,
        })
        residues.append(residue)
        if not reason:
            admitted.append(residue)
    require(len(set(residues)) == 8, "Distinct heads must have distinct cylinders")
    require(sorted(admitted) == [743,1115,2215,3239,3739],
            "Three-block admission population differs")
    for root in sorted(admitted):
        x, blocks = root, []
        for block_number in range(1,7):
            word, after, states = native_block(x)
            blocks.append({"number": block_number, "start": x,
                           "word": word, "end": after, "states": states})
            if word not in ALPHABET:
                result["native_failures"].append({
                    "root": root, "first_failing_block": block_number,
                    "failure_word": word, "failure_start": x,
                    "failure_end": after, "blocks": blocks,
                })
                break
            x = after
        else:
            raise ArithmeticError("A root survived the specified six-block grammar")
    result["status"] = "PASS_INDEPENDENT_FIXED_DOMAIN"
    result["grammar_maximum_native_blocks"] = max(
        row["first_failing_block"]-1 for row in result["native_failures"])
    result["elapsed_seconds"] = round(time.monotonic()-START, 6)
    checkpoint(result, "PASS: all eight cylinders checked; all five roots fail by block six")
    print("receipt_sha256=" + hashlib.sha256(OUT.read_bytes()).hexdigest(),
          flush=True)


if __name__ == "__main__":
    main()

