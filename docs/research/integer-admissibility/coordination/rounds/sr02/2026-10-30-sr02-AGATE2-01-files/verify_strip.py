"""Fixed scalar and saved-E64 checks for AGATE2's determinant-strip lemma.

No Collatz orbit is generated and no native-history certificate is rebuilt.
The complete E64 set is an explicit imported premise from canonical SRNP-R3.
"""

from __future__ import annotations

import hashlib
import json
import platform
import resource
import signal
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
START = time.monotonic()


def emit(event: dict[str, Any]) -> None:
    event = {"elapsed_seconds": time.monotonic() - START, **event}
    line = json.dumps(event, sort_keys=True)
    with (ROOT / "strip-events.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(line + "\n")
        stream.flush()
    print(line, flush=True)


def require(predicate: bool, name: str, **details: Any) -> None:
    if not predicate:
        emit({"status": "FAIL", "predicate": name, **details})
        raise ValueError(name)


def main() -> None:
    signal.alarm(15)
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    emit({"status": "START", "domain": "fixed h=64, K=0..4; published E64 only"})
    raw_input = (ROOT / "e64-input.json").read_bytes()
    source = json.loads(raw_input)
    entrances: list[int] = source["survivors"]
    require(len(entrances) == 70, "E64 count")
    require(entrances == sorted(set(entrances)), "E64 sorted distinct")
    require(all(605 <= x <= 68052 and x % 4 == 3 and x % 3 != 0 for x in entrances), "E64 ambient admission")
    require(entrances[-1] == 67583, "E64 maximum")

    emit({"status": "PHASE", "phase": "short determinant gap"})
    contractions = [
        (665 * k - 1054 * b, k, b)
        for k in range(1, 65)
        for b in range(k + 1)
        if 2**k > 3**b
    ]
    gap = min(row[0] for row in contractions)
    gap_witnesses = [row for row in contractions if row[0] == gap]
    require(gap == 24, "short contraction determinant minimum", gap=gap, witnesses=gap_witnesses)
    emit({"status": "PASS", "phase": "short determinant gap", "gap": gap, "witnesses": gap_witnesses})

    emit({"status": "PHASE", "phase": "five fixed strip scalar guards and deadline slots"})
    slots: list[dict[str, int]] = []
    for depth in range(5):
        first_j = (-485 * depth) % 1054
        if first_j == 0:
            first_j = 1054
        for j in range(first_j, 10456, 1054):
            a, remainder = divmod(665 * j + depth, 1054)
            require(remainder == 0 and 0 < a < 6597, "slot count equation", depth=depth, j=j, a=a)
            require((3**a).bit_length() - 1 == j, "slot is exact odd deadline", depth=depth, j=j, a=a)
            slots.append({"depth": depth, "j": j, "a": a})
    require(len(slots) == 49 and len({row["a"] for row in slots}) == 49, "49 distinct deadline indices")
    require(min(row["j"] for row in slots) > 64, "no head slot inside 64 bits")
    require(all(row["j"] + 64 < 10456 for row in slots), "each slot leaves more than 64 steps")
    ratio = Fraction(40703, 40655)
    actual_ratio = min(Fraction(y, x) for i, x in enumerate(entrances) for y in entrances[i + 1:])
    require(actual_ratio == ratio, "published ratio reproduced from supplied set")
    scalar_guards = []
    for depth in range(5):
        power = 2 ** (depth + 2)
        require(depth + 2 < gap, "native transfer gap", depth=depth)
        top_guard = power * entrances[-1] ** 665 < 68052**665
        ratio_guard = 40703 ** ((depth + 2) * 665) > power * 40655 ** ((depth + 2) * 665)
        require(top_guard, "interval top guard", depth=depth)
        require(ratio_guard, "ratio packing guard", depth=depth)
        scalar_guards.append({"depth": depth, "top_guard": top_guard, "ratio_power": depth + 2, "ratio_guard": ratio_guard})
    emit({"status": "PASS", "phase": "scalar guards and slots", "slot_count": len(slots), "guards": scalar_guards})

    emit({"status": "PHASE", "phase": "static occupancy of supplied E64"})
    occupancy = []
    for depth in range(5):
        power = 2 ** (depth + 2)
        windows = [
            [y for y in entrances if y >= x and y**665 < power * x**665]
            for x in entrances
        ]
        maximum = max(map(len, windows))
        maximizers = [window for window in windows if len(window) == maximum]
        occupancy.append({"depth": depth, "maximum_total_states_including_source": maximum, "maximum_proper_anchors": maximum - 1, "maximizers": maximizers})
        emit({"status": "PASS", "phase": "static occupancy", **occupancy[-1]})

    receipt = {
        "status": "PASS_FIXED_SCALARS_AND_IMPORTED_SET_COMPOSITION",
        "scope": "No new trajectories; no independent E64 coverage reconstruction; conditional analytic proof obligations reviewed separately.",
        "row": [10456, 6597],
        "short_horizon": 64,
        "short_count_pairs_checked": sum(k + 1 for k in range(1, 65)),
        "short_contracting_count_pairs": len(contractions),
        "short_determinant_gap": gap,
        "gap_witnesses": gap_witnesses,
        "scalar_guards": scalar_guards,
        "slots": slots,
        "static_occupancy": occupancy,
        "source": source["provenance"],
        "input_sha256": hashlib.sha256(raw_input).hexdigest(),
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python": sys.version,
        "platform": platform.platform(),
        "elapsed_seconds": time.monotonic() - START,
        "peak_resident_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    }
    (ROOT / "strip-receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    emit({"status": "COMPLETE", "receipt": "strip-receipt.json", "elapsed_seconds": receipt["elapsed_seconds"]})


if __name__ == "__main__":
    try:
        main()
    except BaseException as error:
        emit({"status": "ABORTED", "exception": type(error).__name__, "message": str(error)})
        raise
