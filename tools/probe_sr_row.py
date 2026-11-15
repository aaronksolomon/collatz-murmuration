"""Bounded low-recovery anchored SR row search; see sr-row-search-prereg.md."""

from __future__ import annotations

import argparse
import json
import random
import time
from dataclasses import asdict
from pathlib import Path

from collatz.sr_row_search import (
    LOW_CAP_EXCLUSIVE,
    MAX_START_BITS,
    N,
    U,
    endpoint_gate,
    source_interval,
    trace,
    verify_finite_caps,
    verify_word,
)


def main() -> None:  # noqa: C901 — bounded streaming phase orchestration
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(2026111403)
    begin = time.monotonic()
    counters = dict(
        anchors=0,
        endpoints=0,
        attached_attempts=0,
        row_matches=0,
        main_successes=0,
        controls=0,
        control_row_matches=0,
        hit_one=0,
    )
    best = None
    verify_finite_caps()
    events = (out / "events.jsonl").open("x")
    attempts = (out / "attempts.jsonl").open("x")
    witnesses = (out / "witnesses.jsonl").open("x")

    def emit(kind: str, **fields) -> None:
        events.write(json.dumps({"kind": kind, "seconds": time.monotonic() - begin, **fields}) + "\n")
        events.flush()

    def checkpoint(status: str, phase: str) -> None:
        attempts.flush()
        witnesses.flush()
        state = dict(status=status, phase=phase, counters=counters, best_control=best, seconds=time.monotonic() - begin)
        temp = out / "status.tmp"
        temp.write_text(json.dumps(state, indent=2) + "\n")
        temp.replace(out / "status.json")
        print(json.dumps(dict(status=status, phase=phase, **counters)), flush=True)
        emit("checkpoint", **state)

    def deadline() -> bool:
        return time.monotonic() - begin > 180

    anchors = [3, 7, 27, 97, 6171, 837799]
    anchors += [rng.randrange(1, LOW_CAP_EXCLUSIVE // 2) * 2 + 1 for _ in range(250)]
    endpoint_records = {}
    for m in anchors:
        if deadline():
            checkpoint("partial-time-cap", "anchors")
            return
        r = trace(m)
        x = m
        peak = m
        at = 0
        ones = 0
        peak_ones = 0
        for j, bit in enumerate(r.word, 1):
            ones += int(bit)
            x = (3 * x + 1) // 2 if bit == "1" else x // 2
            if x > peak:
                peak, at, peak_ones = x, j, ones
        counters["anchors"] += 1
        record = dict(
            anchor=m,
            endpoint=peak,
            tail_steps=at,
            tail_ones=peak_ones,
            reached_one=r.hit_one,
            observed_steps=len(r.word),
            gain=peak / m,
        )
        emit("anchor", **record)
        if peak > m and at < N and peak_ones < U:
            endpoint_records.setdefault(peak, record)
        if counters["anchors"] % 32 == 0:
            checkpoint("running", "anchors")
    records = sorted(endpoint_records.values(), key=lambda r: r["gain"], reverse=True)
    # Retain the largest recovery ratios and a deterministic spread of the rest.
    selected = records[:32]
    remainder = records[32:]
    if remainder:
        selected += rng.sample(remainder, min(32, len(remainder)))
    counters["endpoints"] = len(selected)
    (out / "selected-endpoints.json").write_text(json.dumps(selected, indent=2) + "\n")
    seen = set()
    for rec in selected:
        if deadline():
            checkpoint("partial-time-cap", "attachment")
            return
        lo, hi = source_interval(rec["endpoint"])
        if hi < lo:
            continue
        if hi - lo + 1 <= 256:
            sources = list(range(lo, hi + 1))
        else:
            sources = [lo, hi, rec["endpoint"]] + rng.sample(range(lo + 1, hi), 253)
        emit("source-window", **rec, lower=lo, upper=hi, sampled=len(sources), exhaustive=hi - lo + 1 <= 256)
        for x in sources:
            if x in seen or x.bit_length() > MAX_START_BITS:
                continue
            seen.add(x)
            r = trace(x)
            counters["attached_attempts"] += 1
            counters["hit_one"] += int(r.hit_one)
            row = len(r.word) == N and r.odd_count == U and not r.hit_one
            counters["row_matches"] += int(row)
            successful = row and endpoint_gate(x, r.end) and r.minimum_odd < LOW_CAP_EXCLUSIVE
            p, q = r.precision
            attempts.write(
                json.dumps(
                    dict(
                        panel="anchored",
                        start=str(x),
                        end=str(r.end),
                        steps=len(r.word),
                        ones=r.odd_count,
                        intended_endpoint=str(rec["endpoint"]),
                        hit_one=r.hit_one,
                        row_match=row,
                        success=successful,
                        p_end=p,
                        q_end=q,
                    )
                )
                + "\n"
            )
            if successful:
                # Check the selected actual anchor/tail, not merely the endpoint.
                cut = N - rec["tail_steps"]
                z = x
                for bit in r.word[:cut]:
                    z = (3 * z + 1) // 2 if bit == "1" else z // 2
                verified = verify_word(r)
                counters["main_successes"] += 1
                witnesses.write(
                    json.dumps(
                        dict(
                            panel="anchored",
                            **asdict(r),
                            **verified,
                            intended_endpoint_match=r.end == rec["endpoint"],
                            anchor_attached=z == rec["anchor"],
                        )
                    )
                    + "\n"
                )
            if counters["attached_attempts"] % 128 == 0:
                checkpoint("running", "attachment")
        checkpoint("running", "attachment")
    # Controls are deliberately NOT eligible successes. They test exact row recovery.
    for i in range(512):
        if deadline():
            checkpoint("partial-time-cap", "controls")
            return
        a = 2738 + rng.randrange(-192, 193)
        cofactor = rng.getrandbits(16) | 1 | (1 << 15)
        x = (cofactor << a) - 1
        r = trace(x)
        counters["controls"] += 1
        row = len(r.word) == N and r.odd_count == U and not r.hit_one
        p, q = r.precision
        attempts.write(
            json.dumps(
                dict(
                    panel="forced-rise-control",
                    start=str(x),
                    end=str(r.end),
                    steps=len(r.word),
                    ones=r.odd_count,
                    run=a,
                    cofactor=cofactor,
                    row_match=row,
                    hit_one=r.hit_one,
                    p_end=p,
                    q_end=q,
                )
            )
            + "\n"
        )
        if row:
            counters["control_row_matches"] += 1
            verified = verify_word(r)
            record = dict(
                panel="forced-rise-control",
                run=a,
                cofactor=cofactor,
                **asdict(r),
                **verified,
                low_gate=r.minimum_odd < LOW_CAP_EXCLUSIVE,
                precision_gate=endpoint_gate(x, r.end),
            )
            witnesses.write(json.dumps(record) + "\n")
            if best is None or q > best["q_end"]:
                best = record
        if (i + 1) % 32 == 0:
            checkpoint("running", "controls")
    checkpoint("completed", "finished")
    events.close()
    attempts.close()
    witnesses.close()


if __name__ == "__main__":
    main()
