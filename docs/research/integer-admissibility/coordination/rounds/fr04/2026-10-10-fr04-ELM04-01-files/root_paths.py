"""Bounded ELM04 root-connected integer prefix generator; see run.md."""
from __future__ import annotations

import json
import platform
import sys
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

N = 217976794617
U = 137528045312
Z = 80448749305
LOW = 2**71 + 3
HIGH = 2**74
HEAD_EXPONENT = 68
MAX_STEPS = 2048
MAX_ROOTS = 1024
MAX_BITS = 4096
MAX_SECONDS = 120
OUT = Path(__file__).resolve().parent


def mechanical(t: int) -> int:
    return N * t // U


def v2(value: int) -> int:
    if value <= 0:
        raise ValueError("valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def designed_head(first_support: int) -> list[int]:
    word = [mechanical(t + 1) - mechanical(t) for t in range(first_support - 1)]
    word.extend([1] * (HEAD_EXPONENT - sum(word)))
    return word


def odd_terminal_residue(word: list[int]) -> tuple[int, int]:
    total, numerator = 0, 0
    for exponent in word:
        numerator = 3 * numerator + (1 << total)
        total += exponent
    modulus = 1 << (total + 1)
    residue = ((1 << total) - numerator) * pow(3 ** len(word), -1, modulus) % modulus
    return residue, modulus


def ratio_json(value: Fraction) -> list[str]:
    return [str(value.numerator), str(value.denominator)]


def trace(root: int, first_support: int) -> dict:
    states = [root]
    exponents: list[int] = []
    totals = [0]
    heights = [0]
    seen = {root}
    failure = None
    for t in range(MAX_STEPS):
        numerator = 3 * states[-1] + 1
        exponent = v2(numerator)
        successor = numerator >> exponent
        total = totals[-1] + exponent
        height = mechanical(t + 1) - total
        if successor.bit_length() > MAX_BITS:
            raise RuntimeError("state-size prerecord ceiling exceeded")
        if height < 0:
            failure = {"kind": "first_negative_height", "phase": t + 1,
                       "state": str(successor), "exponent": exponent,
                       "total_exponent": total, "height": height}
            break
        if successor in seen:
            raise RuntimeError("unexpected repeated state in a legal short prefix")
        exponents.append(exponent)
        states.append(successor)
        totals.append(total)
        heights.append(height)
        seen.add(successor)
    expected = designed_head(first_support)
    if exponents[:len(expected)] != expected:
        raise RuntimeError("designed head failed")
    if next(t for t, h in enumerate(heights) if h > 0) != first_support:
        raise RuntimeError("first-support head failed")
    k = next(t for t, total in enumerate(totals) if total >= 34)
    return {"root": root, "first_support": first_support, "head_end": k,
            "states": states, "exponents": exponents, "totals": totals,
            "heights": heights, "failure": failure}


def packets(data: dict) -> list[dict]:
    es = data["exponents"]
    totals = data["totals"]
    heights = data["heights"]
    states = data["states"]
    root = data["root"]
    found = []
    for s in range(data["head_end"] + 55, len(es)):
        if not (es[s] == 1 and es[s - 1] >= 2 and 0 <= heights[s] <= 9):
            continue
        j = s
        while j < len(es) and es[j] == 1:
            j += 1
        if j == len(es):
            continue
        r = j - s
        v = j
        while v < len(es) and es[v] >= 2:
            v += 1
        if v == len(es):
            continue
        ell = v - j
        excess = sum(exponent - 2 for exponent in es[j:v])
        total = totals[v] - totals[s]
        if not (1 <= r <= 47 and 1 <= ell <= 25):
            continue
        if (3 ** (r + ell) << 6) <= 1 << total:
            continue
        if 2 * ell + 5 * excess > 3 * r + 29:
            continue
        changes = sum(heights[t + 1] != heights[t] for t in range(s - 54, s))
        if changes < 2:
            continue
        clock = Fraction((1 << totals[s]) * states[s], 3 ** s) - root
        inv_scale = Fraction(1 << totals[s], 3 ** s)
        if not 0 < clock < Fraction(s, 3):
            raise RuntimeError("prefix clock identity failed")
        found.append({"s": s, "v": v, "h": heights[s], "r": r, "ell": ell,
                      "Q": excess, "E": total, "incoming_changes": changes,
                      "clock": ratio_json(clock), "clock_gt30": clock > 30,
                      "phase_ge666": s >= 666,
                      "clock_gt_inverse_scale": clock > inv_scale,
                      "scaled_weight": ratio_json(inv_scale),
                      "source": str(states[s]), "image": str(states[v])})
    return found


def grouping(items: list[dict], require_clock: bool = False, require_late: bool = False) -> dict[int, list[dict]]:
    groups: dict[int, list[dict]] = defaultdict(list)
    for packet in items:
        if (not require_clock or packet["clock_gt30"]) and (not require_late or packet["phase_ge666"]):
            groups[packet["ell"]].append(packet)
    return dict(groups)


def candidate(data: dict, group: list[dict]) -> dict:
    scaled_weight = sum((Fraction(*map(int, packet["scaled_weight"])) for packet in group), Fraction())
    return {"root": str(data["root"]), "first_support": data["first_support"],
            "head_end": data["head_end"], "ell": group[0]["ell"],
            "packet_count": len(group), "packets": group,
            "scaled_weight": ratio_json(scaled_weight),
            "weight_lower": ratio_json(scaled_weight * Fraction(2**40, 2**40 + 1)),
            "weight_upper": ratio_json(scaled_weight),
            "last_phase": len(data["exponents"]),
            "exponents": data["exponents"], "failure": data["failure"]}


def score(item: dict) -> tuple[int, int, int]:
    return item["packet_count"], -int(item["root"]), -item["ell"]


def write_snapshot(record: dict, filename: str) -> None:
    target = OUT / filename
    temporary = target.with_suffix(".tmp")
    temporary.write_text(json.dumps(record, indent=2) + "\n")
    temporary.replace(target)


def main() -> None:
    start = time.monotonic()
    heads = [d for d in range(2, 29)
             if mechanical(d) - mechanical(d - 1) == 2]
    if len(heads) != 16:
        raise RuntimeError("S129 head count is not sixteen")
    record = {"schema": "ELM04-root-paths-r1", "row": [N, U, Z],
              "root_interval": [str(LOW), str(HIGH)],
              "head_exponent": HEAD_EXPONENT, "max_steps": MAX_STEPS,
              "python": platform.python_version(), "heads": heads,
              "processed_roots": 0, "total_legal_edges": 0,
              "best_by_head": {}, "best_clock30_by_head": {}, "best_clock30_phase666_by_head": {},
              "completion": "partial"}
    print(json.dumps({"event": "start", "python": record["python"], "heads": heads}), flush=True)
    with (OUT / "scan.jsonl").open("a", buffering=1) as stream:
        for first_support in heads:
            residue, modulus = odd_terminal_residue(designed_head(first_support))
            first = residue + max(0, (LOW - residue + modulus - 1) // modulus) * modulus
            head_roots = 0
            best = None
            best_clock = None
            best_clock_late = None
            for root in range(first, HIGH, modulus):
                if root % 3 == 0:
                    continue
                if record["processed_roots"] >= MAX_ROOTS or time.monotonic() - start > MAX_SECONDS:
                    write_snapshot(record, "witnesses.partial.json")
                    raise RuntimeError("bounded probe ceiling reached")
                data = trace(root, first_support)
                found = packets(data)
                groups = grouping(found)
                clock_groups = grouping(found, True)
                clock_late_groups = grouping(found, True, True)
                for ell in sorted(groups):
                    item = candidate(data, groups[ell])
                    if best is None or score(item) > score(best):
                        best = item
                for ell in sorted(clock_groups):
                    item = candidate(data, clock_groups[ell])
                    if best_clock is None or score(item) > score(best_clock):
                        best_clock = item
                for ell in sorted(clock_late_groups):
                    item = candidate(data, clock_late_groups[ell])
                    if best_clock_late is None or score(item) > score(best_clock_late):
                        best_clock_late = item
                row = {"first_support": first_support, "root": str(root),
                       "legal_edges": len(data["exponents"]),
                       "failure_phase": (data["failure"] or {}).get("phase"),
                       "packets_by_ell": {ell: len(group) for ell, group in groups.items()},
                       "clock30_by_ell": {ell: len(group) for ell, group in clock_groups.items()},
                       "phase666_packets": sum(p["phase_ge666"] for p in found)}
                stream.write(json.dumps(row) + "\n")
                stream.flush()
                record["processed_roots"] += 1
                record["total_legal_edges"] += len(data["exponents"])
                head_roots += 1
            record["best_by_head"][str(first_support)] = best
            record["best_clock30_by_head"][str(first_support)] = best_clock
            record["best_clock30_phase666_by_head"][str(first_support)] = best_clock_late
            write_snapshot(record, "witnesses.partial.json")
            print(json.dumps({"event": "head_complete", "first_support": first_support,
                              "roots": head_roots,
                              "best_count": best["packet_count"] if best else 0,
                              "best_ell": best["ell"] if best else None,
                              "clock30_count": best_clock["packet_count"] if best_clock else 0,
                              "total_roots": record["processed_roots"]}), flush=True)
    record["completion"] = "complete"
    record["elapsed_seconds"] = time.monotonic() - start
    write_snapshot(record, "witnesses.json")
    print(json.dumps({"event": "complete", "roots": record["processed_roots"],
                      "legal_edges": record["total_legal_edges"],
                      "elapsed_seconds": record["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()

