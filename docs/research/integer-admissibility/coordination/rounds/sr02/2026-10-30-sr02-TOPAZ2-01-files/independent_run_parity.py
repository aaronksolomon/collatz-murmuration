"""Independent static predicates on the already accepted 70-entry E64 list.

No Collatz trajectory is generated. The source copy is checked against the
immutable Git blob after removing its one extra final newline.
"""
from __future__ import annotations

import hashlib
import json
import platform
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
INPUT = HERE / "e64-input.json"
OUTPUT = HERE / "independent-run-parity.json"
PINNED_BLOB = "9472ec3c754365fe9c0eee1031b03d1dbf0d1868"
PINNED_SHA256 = "7806679411c5342266346260079a8f4f8d40169911f3107cf512773e865ffacd"
CERTIFICATE = "5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8"
START = time.monotonic()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ArithmeticError(message)


def git_blob(data: bytes) -> str:
    framed = b"blob "+str(len(data)).encode("ascii")+b"\0"+data
    return hashlib.sha1(framed).hexdigest()


def two_valuation(number: int) -> tuple[int, int]:
    require(number > 0, "Valuation requires positive input")
    count = 0
    while number % 2 == 0:
        number //= 2
        count += 1
    return count, number


def checkpoint(result: dict[str, Any], label: str) -> None:
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n",
                      encoding="utf-8")
    print(label, flush=True)
    if time.monotonic()-START > 30:
        raise TimeoutError("Preregistered ceiling reached")


def main() -> None:
    require(not OUTPUT.exists(), "Do not overwrite independent evidence")
    raw = INPUT.read_bytes()
    pinned_bytes = raw.rstrip(b"\n")+b"\n"
    require(raw == pinned_bytes+b"\n",
            "Expected exactly one extra newline in the saved source copy")
    require(git_blob(pinned_bytes) == PINNED_BLOB, "Pinned Git blob differs")
    require(hashlib.sha256(pinned_bytes).hexdigest() == PINNED_SHA256,
            "Pinned source digest differs")
    source = json.loads(raw)
    require(source == json.loads(pinned_bytes), "Parsed source differs")
    require(source["certificate_sha256"] == CERTIFICATE,
            "Accepted E64 certificate identity differs")
    roots = source["survivors"]
    require(len(roots) == 70 and roots == sorted(set(roots)),
            "Source is not the complete sorted distinct 70-list")
    require(all(isinstance(x, int) and 605 <= x <= 68052 and
                x % 4 == 3 and x % 3 != 0 for x in roots),
            "Accepted ambient list has wrong static domain")
    result: dict[str, Any] = {
        "status": "running",
        "verification_class": "static prior-certificate composition",
        "new_trajectory_updates": 0,
        "source_count": len(roots),
        "source_certificate_sha256": CERTIFICATE,
        "pinned_git_blob": PINNED_BLOB,
        "pinned_raw_sha256": PINNED_SHA256,
        "pinned_raw_bytes": len(pinned_bytes),
        "copy_sha256": hashlib.sha256(raw).hexdigest(),
        "copy_git_blob": git_blob(raw),
        "copy_bytes": len(raw),
        "source_provenance_note": (
            "Copy has one added trailing newline; all other bytes match pinned blob."
        ),
        "source_json_equal_to_pinned": True,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python": platform.python_version(),
    }
    checkpoint(result, "Pinned E64 source verified; one extra copy newline disclosed")

    mod1440 = []
    mod30_rows = []
    odd_valuation = []
    for root in roots:
        if root % 1440 == 1351:
            mod1440.append(root)
        if root % 30 == 1:
            valuation, odd_part = two_valuation(root+1)
            require(2**valuation*odd_part == root+1 and odd_part % 2 == 1,
                    "Repeated-division valuation reconstruction failed")
            row = {"root": root, "nu2_m_plus_1": valuation,
                   "odd_part_m_plus_1": odd_part}
            mod30_rows.append(row)
            if valuation % 2 == 1:
                odd_valuation.append(root)
    result["mod1440_hits"] = mod1440
    result["mod30_members"] = mod30_rows
    result["odd_valuation_hits"] = odd_valuation
    result["prefix_through_5456"] = [x for x in roots if x <= 5456]
    require(not mod1440, "Static m=1351mod1440 intersection is nonempty")
    require(not odd_valuation, "Static mod30/odd-valuation intersection is nonempty")
    checkpoint(result, "Both static intersections are empty")

    terminals = []
    for s in range(1,9):
        admissible_t = [t for t in range(1,17) if (3**s*t-13) % 16 == 0]
        require(len(admissible_t) == 1, "Terminal residue is not unique")
        t = admissible_t[0]
        terminals.append({"terminal_B_blocks": s, "least_t": t,
                          "root_floor": 1+30*3**s*t})
    result["terminal_bounds"] = terminals
    v_max = (960407-1)//30
    k_max = (11*v_max+1)//16**4
    candidates = []
    for k in range(1,k_max+1):
        numerator = 16**4*k-1
        if numerator % 11 == 0:
            v = numerator//11
            candidates.append({"k": k, "v": v, "v_mod3": v % 3})
    result["four_initial_A"] = {
        "v_max": v_max, "k_max": k_max, "candidates": candidates,
        "candidates_with_v_divisible_by3": [c for c in candidates if c["v_mod3"] == 0],
    }
    require(candidates == [{"k": 5, "v": 29789, "v_mod3": 2}],
            "Initial-four-A arithmetic differs")
    result["status"] = "PASS_INDEPENDENT_STATIC_PREDICATES"
    result["elapsed_seconds"] = round(time.monotonic()-START, 6)
    checkpoint(result, "PASS: fixed static intersections and endpoint scalars verified")
    print("receipt_sha256="+hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
          flush=True)


if __name__ == "__main__":
    main()

