"""Fixed saved-data Phase C: descent cylinders and canonical suffix bounds."""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
import time

BASE = Path(__file__).resolve().parent
N, U = 65, 41
D = 2**N - 3**U
MECHANICAL = tuple((N*t)//U for t in range(U))
CARRIER = tuple(12*k+r for k in range(96) for r in (7, 11))


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def main() -> None:
    start_time = time.monotonic()
    raw = (BASE / "traces.jsonl").read_bytes()
    rows = [json.loads(line) for line in raw.splitlines()]
    require(tuple(r["minimum"] for r in rows) == CARRIER, "wrong input carrier")
    rho_mech = sum(3**(U-1-t) * 2**p for t, p in enumerate(MECHANICAL))
    require(rho_mech == 364625035073295549935, "peer mechanical sum mismatch")
    require(3**41 < 2**65 and 2**19 < 3**12 and 12*65-19*41 == 1,
            "record-row arithmetic")
    require(86*D < 3**41-2**41 <= 87*D, "lower rounding")
    require(867*D <= rho_mech < 868*D, "upper rounding")
    groups: dict[tuple, dict] = {}
    derived = []
    with (BASE / "cylinders.log").open("x", encoding="utf-8") as log:
        for index, original in enumerate(rows, 1):
            m = original["minimum"]
            states, bits = original["states"], original["bits"]
            descent = original["first"]["descent"]
            if descent:
                k = descent["step"]
                word = bits[:k]
                count = word.count("1")
                rho = 2**k * states[k] - 3**count * m
                gap = 2**k - 3**count
                require(gap > 0 and rho > 0, "invalid descent numerator")
                residue = m % 2**k
                require((-rho * pow(3**count, -1, 2**k)) % 2**k == residue,
                        "cylinder residue mismatch")
                key = (k, residue, count, rho)
                if key not in groups:
                    threshold = rho // gap + 1
                    cover = [x for x in CARRIER if x % 2**k == residue and x >= threshold]
                    groups[key] = {
                        "length": k, "word": word, "odd_count": count,
                        "modulus": 2**k, "residue": residue, "rho": rho,
                        "strict_descent_minimum": threshold,
                        "covered_minima": cover, "first_descent_sources": [],
                    }
                groups[key]["first_descent_sources"].append(m)

            first_geometry = None
            first_envelope = None
            count = 0
            positions = []
            for j, x in enumerate(states):
                if j and bits[j-1] == "1":
                    positions.append(j-1)
                    count += 1
                v, r = U-count, N-j
                if not 0 <= v <= r:
                    continue
                positions_ok = all(pos <= MECHANICAL[t]
                                   for t, pos in enumerate(positions))
                deadline_ok = count == U or j <= MECHANICAL[count]
                geometry_ok = positions_ok and deadline_ok
                count_rule_ok = j == N or 12*j <= 19*count
                require(geometry_ok == count_rule_ok or not positions_ok,
                        "geometry/count rule mismatch")
                if not geometry_ok and first_geometry is None:
                    first_geometry = {
                        "step": j, "odd_count": count, "state": x,
                        "prefix_integer_separation": 12*j-19*count,
                        "positions_ok": positions_ok,
                        "next_odd_deadline": MECHANICAL[count] if count < U else None,
                    }
                if geometry_ok:
                    lower = 3**v - 2**v
                    upper = sum(3**(U-1-t)*2**(MECHANICAL[t]-j)
                                for t in range(count, U))
                    requested = 2**r*m - 3**v*x
                    if (requested < lower or requested > upper) and first_envelope is None:
                        first_envelope = {
                            "step": j, "odd_count": count, "state": x,
                            "remaining": r, "missing_odds": v,
                            "requested": requested, "lower": lower, "upper": upper,
                            "side": "below" if requested < lower else "above",
                        }

            witnesses = [v["step"] for v in (first_geometry, first_envelope)
                         if v is not None]
            derived.append({
                "minimum": m, "first_geometry": first_geometry,
                "first_canonical_envelope": first_envelope,
                "first_combined": min(witnesses) if witnesses else None,
                "in_130_carrier": 87 <= m <= 867,
            })
            if index % 16 == 0:
                message = f"SAVED-DATA C: {index}/192; new trajectories=0"
                print(message, flush=True)
                log.write(message + "\n")
                log.flush()
            require(time.monotonic() - start_time < 60, "time ceiling")

        rules = sorted(groups.values(), key=lambda g: (g["length"], g["residue"]))
        covered = sorted(set(x for rule in rules for x in rule["covered_minima"]))
        expected = sorted(r["minimum"] for r in rows if r["first"]["descent"])
        require(covered == expected, "rule coverage disagreement")
        singleton = [g for g in rules if len(g["covered_minima"]) == 1]
        multi = [g for g in rules if len(g["covered_minima"]) > 1]
        covered_multi = sorted(set(x for rule in multi for x in rule["covered_minima"]))
        envelope_hits = [r for r in derived if r["first_canonical_envelope"]]
        combined = [r for r in derived if r["first_combined"] is not None]
        summary = {
            "status": "complete", "scope": "192 saved traces; no new trajectories",
            "trace_sha256": hashlib.sha256(raw).hexdigest(),
            "peer_source_blob": "f24abdb42fca7d802a8db19aff9706c5b8713e52",
            "rho_mechanical": rho_mech, "narrow_carrier_size": sum(r["in_130_carrier"] for r in derived),
            "descent_rule_count": len(rules), "descent_rule_coverage": len(covered),
            "multi_start_rule_count": len(multi), "multi_start_coverage": len(covered_multi),
            "singleton_rule_count": len(singleton),
            "rules_by_length": dict(sorted(Counter(g["length"] for g in rules).items())),
            "geometry_hits": sum(r["first_geometry"] is not None for r in derived),
            "canonical_envelope_hits": len(envelope_hits),
            "combined_hits": len(combined),
            "combined_latest": max(r["first_combined"] for r in combined),
            "combined_latest_starts": [
                r["minimum"] for r in combined
                if r["first_combined"] == max(x["first_combined"] for x in combined)],
            "combined_histogram": dict(sorted(Counter(r["first_combined"] for r in combined).items())),
            "canonical_envelope_histogram": dict(sorted(Counter(
                r["first_canonical_envelope"]["step"] for r in envelope_hits).items())),
            "combined_nonfiring": [r["minimum"] for r in derived if r["first_combined"] is None],
        }
        output = {"summary": summary, "descent_rules": rules, "prefix_results": derived}
        with (BASE / "cylinders.json").open("x", encoding="utf-8") as handle:
            json.dump(output, handle, indent=2, sort_keys=True)
            handle.write("\n")
        text = json.dumps(summary, sort_keys=True)
        print(text, flush=True)
        log.write(text + "\n")
        log.flush()


if __name__ == "__main__":
    main()
