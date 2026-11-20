"""One preregistered native inverse attachment, with exact interval pruning."""

from __future__ import annotations

import hashlib
import json
import time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = 1 << 485
D = A - 3**306
TAIL_START = 1723519
END = 23285935970
FLOOR = 191069
H = 3 * FLOOR
LOW_NUM = HIGH_NUM = 10 * A * END
LOW_DEN = 10 * A + 9 * D
HIGH_DEN = 10 * A - 9 * D
POW3 = [3**p for p in range(222)]
POWH = [H**p for p in range(222)]
POWH1 = [(H + 1)**p for p in range(222)]


def advance(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def interval_possible(z: int, k: int, p: int) -> bool:
    scaled = (1 << k) * z
    if scaled * LOW_DEN < LOW_NUM * POW3[p]:
        return False
    if scaled * POWH[p] * HIGH_DEN > HIGH_NUM * POW3[p] * POWH1[p]:
        return False
    return True


def verify_attachment(z: int, k: int, exponents: tuple[int, ...]) -> dict:
    x = (1 << k) * z
    expected = "0" * k + "".join("1" + "0" * (e - 1) for e in reversed(exponents))
    if len(expected) != 364 or expected.count("1") != 221:
        raise ValueError("Inverse clock or odd inventory failed")
    states = [x]
    word = ""
    for _ in range(485):
        word += str(states[-1] & 1)
        states.append(advance(states[-1]))
    if word[:364] != expected or states[364] != TAIL_START or states[-1] != END:
        raise ValueError("Native prefix/suffix attachment failed")
    if word.count("1") != 306 or min(states) <= 2:
        raise ValueError("Target eligibility failed")
    if 10 * A * abs(END - x) > 9 * D * x:
        raise ValueError("Alignment predicate failed")
    return {"x": str(x), "y": str(END), "prefix_length": 364,
            "prefix_odds": 221, "initial_evens": k,
            "reverse_exponents": exponents, "word": word,
            "states": [str(v) for v in states],
            "rho": str(A * END - 3**306 * x),
            "delta_numerator": str(A * abs(END - x)),
            "delta_denominator": str(D * x)}


def main() -> None:
    wall = time.monotonic()
    cpu = time.process_time()
    state = TAIL_START
    odds = 0
    for _ in range(121):
        odds += state & 1
        state = advance(state)
    if state != END or odds != 85:
        raise ValueError("Fixed recovery tail does not match the receipt")
    initial_ok = interval_possible(TAIL_START, 364, 221)
    counts = {"layers": 0, "attempted_choices": 0, "noninteger": 0,
              "clock_rejected": 0, "floor_rejected": 0,
              "nonunit_rejected": 0, "interval_rejected": 0,
              "duplicate_states": 0, "beam_discarded": 0,
              "admitted_children": 0, "tail_replay_transitions": 121,
              "attachment_replay_transitions": 0}
    frontier = [(TAIL_START, 364, ())] if initial_ok else []
    status = "running" if initial_ok else "initial_interval_rejection"
    hits = []
    selected = []
    with (HERE / "attachment-progress.jsonl").open("w", encoding="utf-8") as progress:
        progress.write(json.dumps({"event": "initial", "tail_verified": True,
                                   "initial_interval_intersects": initial_ok}) + "\n")
        progress.flush()
        for depth in range(1, 222):
            if not frontier:
                if initial_ok:
                    status = "exhausted_retained_grammar"
                break
            if time.monotonic() - wall > 60 or time.process_time() - cpu > 30 or progress.tell() > 16 * 1024**2:
                status = "partial_resource_stop"
                break
            p = 221 - depth
            children: dict[int, dict[int, tuple[int, ...]]] = defaultdict(dict)
            for z, k, exponents in frontier:
                for e in range(1, 9):
                    counts["attempted_choices"] += 1
                    remaining_k = k - e
                    if remaining_k < p:
                        counts["clock_rejected"] += 1
                        continue
                    numerator = (1 << e) * z - 1
                    if numerator % 3:
                        counts["noninteger"] += 1
                        continue
                    ancestor = numerator // 3
                    if ancestor < FLOOR:
                        counts["floor_rejected"] += 1
                        continue
                    if p and ancestor % 3 == 0:
                        counts["nonunit_rejected"] += 1
                        continue
                    if ancestor.bit_length() > 4096:
                        status = "partial_integer_limit"
                        break
                    if not interval_possible(ancestor, remaining_k, p):
                        counts["interval_rejected"] += 1
                        continue
                    route = exponents + (e,)
                    if ancestor in children[remaining_k]:
                        counts["duplicate_states"] += 1
                        continue
                    children[remaining_k][ancestor] = route
                    counts["admitted_children"] += 1
            if status == "partial_integer_limit":
                break
            frontier = []
            for k in sorted(children):
                bucket = children[k]
                if p == 0:
                    for z, route in sorted(bucket.items()):
                        x = (1 << k) * z
                        if 10 * A * abs(END - x) <= 9 * D * x:
                            hits.append({"x": str(x), "initial_evens": k, "reverse_exponents": route})
                            if len(selected) < 8:
                                selected.append(verify_attachment(z, k, route))
                                counts["attachment_replay_transitions"] += 485
                kept = sorted(bucket)[:4]
                counts["beam_discarded"] += max(0, len(bucket) - 4)
                frontier.extend((z, k, bucket[z]) for z in kept)
            counts["layers"] = depth
            record = {"event": "layer", "depth": depth, "remaining_odds": p,
                      "retained": len(frontier), "clock_buckets": len(children),
                      "minimum_state": str(min((v[0] for v in frontier), default=0)),
                      "counters": counts.copy(),
                      "representative": {"z": str(frontier[0][0]), "K": frontier[0][1],
                                         "reverse_exponents": frontier[0][2]} if frontier else None}
            progress.write(json.dumps(record, separators=(",", ":")) + "\n")
            progress.flush()
            if depth % 16 == 0 or not frontier or p == 0:
                print(json.dumps({"depth": depth, "retained": len(frontier),
                                  "attempted": counts["attempted_choices"], "hits": len(hits)}), flush=True)
            if p == 0:
                status = "completed_retained_grammar"
        else:
            status = "completed_retained_grammar"
    if counts["attempted_choices"] > 1018368:
        raise ValueError("Preregistered inverse-choice ceiling exceeded")
    summary = {"status": status, "tail": {"start": TAIL_START, "n": 121, "u": odds, "end": END},
               "initial_interval_intersects": initial_ok, "counts": counts,
               "hits": hits, "selected_replays": len(selected),
               "grammar_max_exponent": 8, "beam_per_remaining_clock": 4,
               "elapsed_wall_seconds": time.monotonic() - wall,
               "elapsed_cpu_seconds": time.process_time() - cpu,
               "producer_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE / "attachment-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (HERE / "attachment-witnesses.json").write_text(json.dumps(selected, indent=2) + "\n")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
