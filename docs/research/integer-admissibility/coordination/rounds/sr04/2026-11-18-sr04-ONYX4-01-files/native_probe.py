"""Bounded native-construction discriminator; see run.md before running."""
from __future__ import annotations

import json
import time
from pathlib import Path

N, U = 485, 306
D = (1 << N) - 3**U
OUT = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[7]


def trajectory(start: int) -> tuple[list[int], str]:
    states = [start]
    bits = []
    for _ in range(N):
        v = states[-1]
        b = v & 1
        bits.append(str(b))
        states.append((3 * v + 1) // 2 if b else v // 2)
    return states, "".join(bits)


def event(data: dict) -> None:
    with (OUT / "progress.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(data) + "\n")
    print(json.dumps(data), flush=True)


def save(name: str, data: dict) -> None:
    (OUT / name).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    control_data = json.loads((ROOT / "data/sr-sawtooth-returns/witnesses.json").read_text())
    control = next(w for w in control_data["witnesses"] if w["id"] == 275)
    cx = int(control["start"], 0)
    cs, cw = trajectory(cx)
    if cw != control["word"] or cs[-1] != int(control["end"], 0) or cw.count("1") != U:
        raise ValueError("Published control replay failed")
    if abs(cs[-1] - cx) ** 10 < cx**9:
        raise ValueError("Published negative-quality control unexpectedly qualifies")
    event({"event": "control_pass", "id": 275})
    started = time.monotonic()
    attempts = 0
    minimum_odds = N + 1
    maximum_odds = -1
    closest = None
    status = "complete_without_target"
    for q in range(1, 1024, 2):
        for a in range(99, 0, -1):
            x = (q << a) - 1
            if x <= 2 or D**10 * x > (1 << 4850):
                continue
            if time.monotonic() - started > 90:
                status = "partial_resource_stop"
                break
            states, word = trajectory(x)
            attempts += 1
            odds = word.count("1")
            minimum_odds = min(minimum_odds, odds)
            maximum_odds = max(maximum_odds, odds)
            if closest is None or abs(odds - U) < abs(closest["odds"] - U):
                closest = {"a": a, "q": q, "x": str(x), "odds": odds}
                event({"event": "closest_count", "attempts": attempts, **closest})
            if odds != U:
                continue
            y = states[-1]
            error = abs(y - x)
            record = {
                "a": a, "q": q, "start": str(x), "end": str(y),
                "n": N, "u": odds, "word": word,
                "states": [str(v) for v in states],
                "minimum": str(min(states)), "maximum": str(max(states)),
                "minimum_at": states.index(min(states)),
                "maximum_at": states.index(max(states)),
                "first_below": next((j for j, v in enumerate(states[1:], 1) if v < x), None),
                "error": str(error), "survival": min(states) > 2,
                "descending": y < x, "strict_quality": 0 < error and error**10 < x**9,
                "scale_test": D**10 * x <= (1 << 4850),
                "attempts_to_witness": attempts
            }
            if error == 0 or (record["survival"] and record["strict_quality"]):
                status = "exact_closure_requires_audit" if error == 0 else "target_found"
                save("witness.json", record)
                event({"event": status, "a": a, "q": q, "start": str(x), "end": str(y), "attempts": attempts})
                break
            event({"event": "signature_without_quality", "a": a, "q": q, "x": str(x)})
        event({"event": "checkpoint", "q": q, "attempts": attempts, "elapsed": time.monotonic() - started})
        if status != "complete_without_target":
            break
    summary = {
        "status": status, "attempts": attempts, "transitions": attempts * N,
        "minimum_odds": minimum_odds, "maximum_odds": maximum_odds,
        "closest": closest, "elapsed_seconds": time.monotonic() - started,
        "domain": {"odd_q": [1, 1023], "a_descending": [99, 1], "scale": "D^10*x<=2^4850"},
        "exhaustive": status == "complete_without_target"
    }
    save("summary.json", summary)
    event({"event": "terminal", **summary})


if __name__ == "__main__":
    main()

