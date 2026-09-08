"""Audit licensed state windows on prefixes already present in TRA carriers."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import resource
import sys
import time
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_sync import BASE, ceil_div, check_equal, progression

PREFIX = "TRA-sync-prefix"


def prefix_window(known: str, residue: int, modulus: int, upper: int, candidate: int) -> dict:
    if not known or any(bit not in "01" for bit in known) or modulus % (1 << len(known)):
        raise ValueError("invalid known word or dyadic precision")
    ones, numerator, lower, last = 0, 0, 1, upper
    states = []
    previous = candidate
    for j in range(len(known) + 1):
        if j:
            bit = int(known[j - 1])
            check_equal(previous % 2, bit, "observed parity")
            ones += bit
            numerator = 3**bit * numerator + (1 << (j - 1)) * bit
        value, remainder = divmod(3**ones * candidate + numerator, 1 << j)
        check_equal(remainder, 0, "known state integrality")
        if j:
            check_equal(value, (3 * previous + 1) // 2 if bit else previous // 2, "known transfer")
        states.append({"j": j, "ones": ones, "numerator": numerator, "state": value, "inside": 1 <= value <= upper})
        lower = max(lower, ceil_div((1 << j) - numerator, 3**ones))
        last = min(last, ((1 << j) * upper - numerator) // 3**ones)
        previous = value
    return {
        "known": known,
        "states": states,
        "first_failure": next((row for row in states if not row["inside"]), None),
        "prefix_progression": progression(residue, modulus, lower, last),
    }


def main() -> int:  # noqa: C901
    started, last_tick = time.monotonic(), 0.0
    source = BASE / "TRA-sync-01-carriers.jsonl"
    state = {"status": "running", "scanned": 0, "carriers": 0, "rejected": 0, "survivors": 0}
    with (
        (BASE / f"{PREFIX}-witnesses.jsonl").open("x") as out,
        (BASE / f"{PREFIX}-classes.csv").open("x", newline="") as table,
    ):
        writer = csv.DictWriter(
            table,
            fieldnames=[
                "n",
                "u",
                "z",
                "carrier",
                "rooted_count",
                "canonical_phases",
                "original_states",
                "retained_states",
                "first_failed_j",
                "failed_state",
                "upper",
            ],
        )
        writer.writeheader()

        def tick(force: bool = False) -> None:
            nonlocal last_tick
            now = time.monotonic()
            if not force and now - last_tick < 1.5:
                return
            last_tick = now
            for handle in (out, table):
                handle.flush()
                os.fsync(handle.fileno())
            state["elapsed"] = round(now - started, 3)
            temporary = BASE / f"{PREFIX}-checkpoint.tmp"
            temporary.write_text(json.dumps(state) + "\n")
            temporary.replace(BASE / f"{PREFIX}-checkpoint.json")
            print(json.dumps(state), flush=True)
            rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if sys.platform == "darwin" else 1024)
            if (
                now - started > 30
                or rss > 1024**3
                or sum(os.fstat(h.fileno()).st_size for h in (out, table)) > 16 * 1024**2
            ):
                raise TimeoutError("resource cap")

        tick(True)
        try:
            digest = hashlib.sha256()
            with source.open("rb") as handle:
                for chunk in iter(lambda: handle.read(1 << 20), b""):
                    digest.update(chunk)
                    tick()
            out.write(json.dumps({"source": str(source), "sha256": digest.hexdigest()}) + "\n")
            tick(True)
            with source.open() as handle:
                for line in handle:
                    record = json.loads(line)
                    state["scanned"] += 1
                    if record["branch"] != "g3_survivors":
                        if state["scanned"] % 1000 == 0:
                            tick()
                        continue
                    check_equal(record["proper"], True, "proper input carrier")
                    if record["necklaces"] < 2 or record["canonical_phases"] < 2:
                        raise ArithmeticError("reconstructed input carrier")
                    states = record["states"]
                    # Preserve all prior distinctness restrictions as well as the new interval.
                    prog = states["g3"]
                    candidate = states["survivor_examples"][0][0]
                    result = prefix_window(
                        record["Q"], prog["residue"], prog["modulus"], record["state_upper"], candidate
                    )
                    new = result["prefix_progression"]
                    fixed = [
                        x
                        for x in states["fixed_points"]
                        if new["lower"] <= x <= new["upper"] and (x - new["residue"]) % new["modulus"] == 0
                    ]
                    retained = new["count"] - len(fixed)
                    if retained > states["g3_count"]:
                        raise ArithmeticError("strengthened count increased")
                    result.update(
                        row=record["row"],
                        carrier=record["carrier"],
                        canonical_phases=record["canonical_phases"],
                        retained=retained,
                        removed_fixed=fixed,
                    )
                    out.write(json.dumps(result) + "\n")
                    failure = result["first_failure"] or {}
                    writer.writerow(
                        dict(
                            zip(("n", "u", "z"), record["row"]),
                            carrier=record["carrier"],
                            rooted_count=record["rooted_count"],
                            canonical_phases=record["canonical_phases"],
                            original_states=states["g3_count"],
                            retained_states=retained,
                            first_failed_j=failure.get("j"),
                            failed_state=failure.get("state"),
                            upper=record["state_upper"],
                        )
                    )
                    state["carriers"] += 1
                    state["rejected" if not retained else "survivors"] += 1
                    tick(True)
            state["status"] = "complete" if state["carriers"] else "nonfiring"
        except Exception as error:
            state.update(status="partial" if isinstance(error, TimeoutError) else "invalid", error=repr(error))
            out.write(json.dumps(state) + "\n")
            tick(True)
            raise
        tick(True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
