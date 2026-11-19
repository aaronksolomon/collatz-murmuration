"""Two supplied witnesses only: native replay and exact gap normal forms."""

import hashlib
import json
import math
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
N, U = 485, 306
MODULUS, THREE = 1 << N, 3**U
DETERMINANT = MODULUS - THREE
CASES = (
    ("AGATE4-W1", 417 * (1 << 63) - 1, 3842216467152293957969,
     "9dfbee1472904c646717dc2d819354d2dfcf63d2"),
    ("ONYX4-W1", 23 * (1 << 94) - 1, 455096479164449038872094717496,
     "663c9b1745befaf9d47ccdf95ddd53786953b6aa"),
)
START = time.monotonic()
records = []


def numerator(word):
    positions = [j for j, bit in enumerate(word) if bit == "1"]
    return sum((1 << p) * 3 ** (len(positions) - i - 1)
               for i, p in enumerate(positions))


with (HERE / "peer-verification.jsonl").open("w") as journal:
    for label, source, expected, work_blob in CASES:
        assert time.monotonic() - START < 15
        values = [source]
        bits = []
        for _ in range(N):
            value = values[-1]
            bits.append(str(value % 2))
            values.append((3 * value + 1) // 2 if value % 2 else value // 2)
        word = "".join(bits)
        endpoint = values[-1]
        error = abs(endpoint - source)
        assert endpoint == expected and word.count("1") == U
        assert min(values) > 2 and 0 < error and error**10 < source**9
        assert source < (1 << 100)
        rho = numerator(word)
        assert MODULUS * endpoint == THREE * source + rho
        assert source == (-rho * pow(THREE, -1, MODULUS)) % MODULUS
        positions = [i for i, b in enumerate(word) if b == "1"]
        gaps = [positions[i + 1] - p - 1 if i + 1 < U else N - p - 1
                for i, p in enumerate(positions)]
        residues = [z % (2 * 3**i) for i, z in enumerate(gaps)]
        initial_zeros = N - U - sum(residues)
        normal_word = "0" * initial_zeros + "".join("1" + "0" * r for r in residues)
        normal_rho = numerator(normal_word)
        normal_source = (-normal_rho * pow(THREE, -1, MODULUS)) % MODULUS
        singleton = word == normal_word and initial_zeros == 0
        record = {
            "label": label, "status": "passed", "source_work_blob": work_blob,
            "source": str(source), "endpoint": str(endpoint), "word": word,
            "n": N, "u": U, "minimum": str(min(values)),
            "maximum": str(max(values)), "error": str(error),
            "exact_quality_margin": str(source**9 - error**10),
            "survival": True, "quality_above_one_tenth": True,
            "source_log2_descriptive": math.log2(source),
            "precision_descriptive": math.log2(source) - math.log2(error),
            "quality_descriptive": (math.log2(source) - math.log2(error)) / math.log2(source),
            "first_below": next((i for i, v in enumerate(values) if v < source), None),
            "initial_odd_run": word.find("0"),
            "rho": str(rho), "determinant": str(DETERMINANT),
            "gap_residues": residues, "normal_initial_zeros": initial_zeros,
            "normal_word": normal_word, "normal_source": str(normal_source),
            "already_normal": word == normal_word,
            "singleton_residue_class": singleton,
        }
        records.append(record)
        journal.write(json.dumps(record, sort_keys=True) + "\n")
        journal.flush()
        print(f"{label}: exact target PASS; normal={record['already_normal']}; singleton={singleton}", flush=True)
    summary = {
        "status": "passed", "python": sys.version,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "path_replays": 2, "native_steps_checked": 970,
        "qualifying_witnesses": 2,
        "singleton_classes": sum(r["singleton_residue_class"] for r in records),
        "elapsed_seconds": time.monotonic() - START,
        "scope": "supplied AGATE4/ONYX4 objects only; no search",
    }
    journal.write(json.dumps({"summary": summary}, sort_keys=True) + "\n")
    journal.flush()
(HERE / "peer-verification.json").write_text(json.dumps({"summary": summary, "records": records}, indent=2) + "\n")
print(json.dumps(summary, sort_keys=True), flush=True)
