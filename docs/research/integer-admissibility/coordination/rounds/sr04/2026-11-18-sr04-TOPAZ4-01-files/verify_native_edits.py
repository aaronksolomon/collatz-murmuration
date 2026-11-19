"""Fixed, preregistered native-edit checks. Standard library; no search."""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
import platform
import sys
import time


HERE = Path(__file__).resolve().parent
ROOT = Path.cwd()
INPUT = ROOT / "data/sr-sawtooth-returns/witnesses.json"
N, U = 485, 306
MODULUS, THREE = 1 << N, 3**U
DETERMINANT = MODULUS - THREE
START = time.monotonic()
RECORDS: list[dict] = []
REPLAYS = 0
JOURNAL = (HERE / "verification.jsonl").open("w", encoding="utf-8")


def emit(record: dict) -> None:
    RECORDS.append(record)
    JOURNAL.write(json.dumps(record, sort_keys=True) + "\n")
    JOURNAL.flush()
    print(f"{record['kind']}: {record.get('label', record.get('status', 'record'))}", flush=True)


def numerator(word: str) -> int:
    value = 0
    for index, bit in enumerate(word):
        if bit == "1":
            value = 3 * value + (1 << index)
    return value


def least_source(word: str) -> int:
    value = (-numerator(word) * pow(3 ** word.count("1"), -1, 1 << len(word))) % (1 << len(word))
    return value or (1 << len(word))


def replay(label: str, source: int, word: str) -> tuple[dict, list[int]]:
    global REPLAYS
    assert time.monotonic() - START < 45, "45-second ceiling"
    REPLAYS += 1
    assert REPLAYS <= 20, "replay ceiling"
    assert len(word) == N and word.count("1") == U
    values = [source]
    current = source
    for index, bit in enumerate(word):
        assert current > 2, (label, index, "survival", current)
        assert current % 2 == int(bit), (label, index, "native", current, bit)
        current = (3 * current + 1) // 2 if current % 2 else current // 2
        values.append(current)
    assert current > 2
    rho = numerator(word)
    assert MODULUS * current == THREE * source + rho
    error = abs(current - source)
    precision = None if error == 0 else math.log2(source) - math.log2(error)
    record = {
        "kind": "path", "label": label, "source": str(source),
        "endpoint": str(current), "word": word, "n": N, "u": U,
        "rho": str(rho), "determinant": str(DETERMINANT),
        "minimum": str(min(values)), "maximum": str(max(values)),
        "native_and_survival": True,
        "source_below_2_100": source < (1 << 100),
        "error": str(error), "exact_closure": error == 0,
        "quality_above_one_tenth": error > 0 and error**10 < source**9,
        "source_log2_descriptive": math.log2(source),
        "precision_descriptive": precision,
        "quality_descriptive": None if precision is None else precision / math.log2(source),
        "first_below": next((j for j, value in enumerate(values[1:], 1) if value < source), None),
    }
    emit(record)
    return record, values


def gaps(word: str) -> tuple[int, list[int]]:
    positions = [i for i, bit in enumerate(word) if bit == "1"]
    values = [positions[i + 1] - p - 1 if i + 1 < len(positions) else len(word) - p - 1
              for i, p in enumerate(positions)]
    return positions[0], values


def residue_signature(word: str) -> list[int]:
    return [z % (2 * 3**i) for i, z in enumerate(gaps(word)[1])]


def reduction(word: str, source: int, rank: int) -> tuple[str, int, int]:
    positions = [i for i, bit in enumerate(word) if bit == "1"]
    j = positions[rank]
    available = gaps(word)[1][rank]
    modulus = 2 * 3**rank
    d = available // modulus * modulus
    assert d > 0, (rank, "null scheduled reduction")
    assert word[j:j + d + 1] == "1" + "0" * d
    amount, remainder = divmod((1 << j) * ((1 << d) - 1), 3 ** (rank + 1))
    assert remainder == 0
    changed = word[:j] + "0" * d + "1" + word[j + d + 1:]
    assert residue_signature(changed) == residue_signature(word)
    return changed, source - amount, amount


try:
    emit({"kind": "environment", "label": "fixed verification",
          "python": sys.version, "platform": platform.platform(),
          "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          "input_sha256": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
          "input_git_blob": "bacfd2520af8260280ea1443d162e58a28c8bcd2"})
    saved = next(w for w in json.loads(INPUT.read_text())["witnesses"] if w["id"] == 275)
    original_source = int(saved["start"], 0)
    original_word = saved["word"]
    replay("saved-id-275", original_source, original_word)
    positions = [original_word.find("10"), original_word.find("01"), original_word.rfind("10")]
    for position in dict.fromkeys(positions):
        assert position >= 0
        changed = original_word[:position] + original_word[position:position + 2][::-1] + original_word[position + 2:]
        source = least_source(changed)
        replay(f"adjacent-swap-at-{position}", source, changed)
        gap = abs(source - original_source)
        assert gap > (1 << 187)
        assert (gap & -gap).bit_length() - 1 == position
        emit({"kind": "swap", "label": f"position-{position}", "gap": str(gap),
              "gap_log2_descriptive": math.log2(gap), "gap_above_2_187": True})

    t = pow(THREE, -1, 1 << 177)
    large = (1 << 308) * t - 3
    small = large - 1
    word_large = "100" + "1" * 305 + "0" * 177
    word_small = "001" + "1" * 305 + "0" * 177
    result_large, values_large = replay("full-row-merger-large", large, word_large)
    result_small, values_small = replay("full-row-merger-small", small, word_small)
    expected_endpoint = (THREE * t - 1) // (1 << 177)
    assert values_large[-1] == values_small[-1] == expected_endpoint
    first_merge = next(i for i, pair in enumerate(zip(values_large, values_small)) if pair[0] == pair[1])
    assert first_merge == 3
    assert numerator(word_small) - numerator(word_large) == THREE
    odd_large = [i for i, b in enumerate(word_large) if b == "1"]
    odd_small = [i for i, b in enumerate(word_small) if b == "1"]
    positive_mass = sum((Fraction(max((1 << q) - (1 << p), 0), 3 ** (i + 1))
                         for i, (p, q) in enumerate(zip(odd_large, odd_small))), Fraction())
    negative_mass = sum((Fraction(max((1 << p) - (1 << q), 0), 3 ** (i + 1))
                         for i, (p, q) in enumerate(zip(odd_large, odd_small))), Fraction())
    assert positive_mass == 1 and negative_mass == 0
    emit({"kind": "merger", "label": "full-row-three-step", "t": str(t),
          "first_merge": first_merge, "source_gap": "1", "M": "1", "N": "0",
          "common_endpoint": str(expected_endpoint), "root_difference_numerator": str(THREE),
          "root_difference_denominator": str(DETERMINANT)})

    base_word = "1001000000" + "1" * 304 + "0" * 171
    base_source = least_source(base_word)
    base, _ = replay("normalization-base", base_source, base_word)
    expected_word = "0" * 8 + "1" * 306 + "0" * 171
    normal_source = least_source(expected_word)
    assert base_source - normal_source == 141
    for label, schedule in [("right-to-left", [1, 0]), ("interleaved", [0, 1, 0])]:
        word, source = base_word, base_source
        decreases = []
        for step, rank in enumerate(schedule, 1):
            word, source, amount = reduction(word, source, rank)
            current, _ = replay(f"{label}-step-{step}", source, word)
            assert current["endpoint"] == base["endpoint"]
            assert source == least_source(word)
            decreases.append(amount)
        assert word == expected_word and source == normal_source
        assert sum(decreases) == 141
        emit({"kind": "normalization", "label": label, "schedule": schedule,
              "decreases": [str(v) for v in decreases], "total_decrease": "141",
              "normal_source": str(normal_source), "normal_word": expected_word,
              "common_endpoint": base["endpoint"], "residue_invariance": True})

    paths = [r for r in RECORDS if r["kind"] == "path"]
    summary = {"kind": "summary", "status": "passed", "path_replays": REPLAYS,
               "native_steps_checked": REPLAYS * N,
               "adjacent_swaps": len(set(positions)), "full_row_merger_pairs": 1,
               "normalization_schedules": 2,
               "qualifying_controls": sum(r["quality_above_one_tenth"] for r in paths),
               "elapsed_seconds": time.monotonic() - START,
               "scope": "fixed controls only; no search or small-target exclusion"}
    emit(summary)
    (HERE / "verification.json").write_text(json.dumps({"summary": summary, "records": RECORDS}, indent=2) + "\n")
except BaseException as error:
    emit({"kind": "failure", "status": "failed", "error": repr(error), "path_replays": REPLAYS})
    raise
finally:
    JOURNAL.close()
