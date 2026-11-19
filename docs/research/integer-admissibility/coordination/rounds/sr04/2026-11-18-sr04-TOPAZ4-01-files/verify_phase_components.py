"""Seven preregistered W1 phase/merger paths; no candidate search."""

from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
N, U = 485, 306
TWO, THREE = 1 << N, 3**U
D = TWO - THREE
X, Y = 3846146139368441511935, 3842216467152293957969
SAVED = HERE / "peer-verification.json"
W = next(r["word"] for r in json.loads(SAVED.read_text())["records"]
         if r["label"] == "AGATE4-W1")
assert len(W) == N and W.startswith("1" * 63 + "0") and W.endswith("1100")
assert (8 * X - 1) % 3 == (8 * Y - 1) % 3 == 0
P, R = (8 * X - 1) // 3, (8 * Y - 1) // 3
CASES = (
    ("phase-minus3", -3, P, R, "100" + W[:-3], 2, P - 1),
    ("phase-minus2", -2, 4 * X, 4 * Y, "00" + W[:-2], 2, 4 * X),
    ("phase-minus1", -1, 2 * X, 2 * Y, "0" + W[:-1], 1, 2 * X),
    ("phase-zero", 0, X, Y, W, 1, X),
    ("phase-plus1", 1, (3 * X + 1) // 2, (3 * Y + 1) // 2,
     W[1:] + "1", 1, (3 * X + 1) // 2),
    ("minus3-normal-neighbor", None, P - 1, R, "001" + W[:-3], 2, P - 1),
    ("minus2-left-neighbor", None, 4 * X + 1, 4 * Y,
     "100" + W[1:-2], 2, 4 * X),
)
START = time.monotonic()
records, paths = [], {}


def numerator(word):
    positions = [j for j, bit in enumerate(word) if bit == "1"]
    return sum((1 << p) * 3 ** (len(positions) - i - 1)
               for i, p in enumerate(positions))


with (HERE / "phase-verification.jsonl").open("w") as journal:
    for label, phase, source, expected_endpoint, expected_word, size, expected_normal in CASES:
        try:
            assert time.monotonic() - START < 15
            states, bits = [source], []
            for _ in range(N):
                value = states[-1]
                bits.append(str(value % 2))
                states.append((3 * value + 1) // 2 if value % 2 else value // 2)
            word = "".join(bits)
            endpoint, error = states[-1], source - states[-1]
            assert endpoint == expected_endpoint and word == expected_word
            assert len(word) == N and word.count("1") == U
            assert min(states) > 2 and 0 < error < source < (1 << 74)
            margin = source**9 - error**10
            assert margin > 0
            rho = numerator(word)
            assert TWO * endpoint == THREE * source + rho
            assert source == (-rho * pow(THREE, -1, TWO)) % TWO
            positions = [j for j, bit in enumerate(word) if bit == "1"]
            gaps = [positions[i + 1] - p - 1 if i + 1 < U else N - p - 1
                    for i, p in enumerate(positions)]
            residues = [z % (2 * 3**i) for i, z in enumerate(gaps)]
            free_zeros = N - U - sum(residues)
            assert free_zeros in (0, 1, 2)
            normal_word = "0" * free_zeros + "".join("1" + "0" * z for z in residues)
            normal_source = (-numerator(normal_word) * pow(THREE, -1, TWO)) % TWO
            assert normal_source == expected_normal
            # With free budget at most two and moduli 2,6,18,..., the only
            # possible extra is one rank-zero move when the budget is two.
            assert size == 1 + (free_zeros == 2)
            longest = max(map(len, word.split("0")))
            assert longest <= 64 < 144
            root = Fraction(rho, D)
            record = {
                "label": label, "phase": phase, "status": "passed",
                "source": str(source), "endpoint": str(endpoint), "error": str(error),
                "n": N, "u": U, "word": word, "odd_positions": positions,
                "initial_zeros": positions[0], "gaps": gaps, "gap_residues": residues,
                "normal_initial_zeros": free_zeros, "normal_word": normal_word,
                "normal_source": str(normal_source), "component_size": size,
                "longest_odd_run": longest, "minimum": str(min(states)),
                "minimum_clock": states.index(min(states)),
                "maximum": str(max(states)),
                "first_below_source": next((i for i, v in enumerate(states) if v < source), None),
                "first_three_states": [str(s) for s in states[:4]],
                "rho": str(rho), "determinant": str(D),
                "root_numerator": str(root.numerator), "root_denominator": str(root.denominator),
                "root_descriptive": float(root),
                "exact_quality_margin": str(margin), "quality_above_one_tenth": True,
                "quality_descriptive": (math.log2(source) - math.log2(error)) / math.log2(source),
                "source_below_two_to_74": True, "survival": True,
            }
            records.append(record)
            paths[label] = states
            journal.write(json.dumps(record, sort_keys=True) + "\n")
            journal.flush()
            print(f"{label}: target PASS, component size={size}, longest odd run={longest}", flush=True)
        except Exception as exc:
            journal.write(json.dumps({"failed_case": label, "source": str(source),
                                      "error": repr(exc)}) + "\n")
            journal.flush()
            raise

    pairs = []
    lookup = {r["label"]: r for r in records}
    for low, high, expected_state in (
        ("minus3-normal-neighbor", "phase-minus3", X),
        ("phase-minus2", "minus2-left-neighbor", (3 * X + 1) // 2),
    ):
        left, right = lookup[low], lookup[high]
        first = next(i for i, (a, b) in enumerate(zip(paths[low], paths[high])) if a == b)
        assert first == 3 and paths[low][3] == expected_state
        assert paths[low][3:] == paths[high][3:]
        assert int(right["source"]) - int(left["source"]) == 1
        assert int(left["rho"]) - int(right["rho"]) == THREE
        assert left["endpoint"] == right["endpoint"]
        pairs.append({"smaller_source_case": low, "larger_source_case": high,
                      "source_gap": 1, "common_endpoint": left["endpoint"],
                      "first_synchronized_merger": first, "merger_state": str(expected_state),
                      "normal_root_increase_numerator": str(THREE),
                      "normal_root_increase_denominator": str(D),
                      "EDIT1_M": 1, "EDIT1_N": 0})
    summary = {
        "status": "passed", "python": sys.version,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "saved_input_sha256": hashlib.sha256(SAVED.read_bytes()).hexdigest(),
        "phase_source_work_blob": "62f48cece05ee65e5bff161dc5c6dc8f1866dc4f",
        "path_replays": 7, "native_steps_checked": 3395,
        "qualifying_witnesses": 7, "merger_pairs": 2,
        "phase_component_sizes": [r["component_size"] for r in records[:5]],
        "elapsed_seconds": time.monotonic() - START,
        "scope": "five supplied phases plus two analytically forced neighbors; no search",
    }
    journal.write(json.dumps({"pairs": pairs, "summary": summary}, sort_keys=True) + "\n")
    journal.flush()
(HERE / "phase-verification.json").write_text(
    json.dumps({"summary": summary, "pairs": pairs, "records": records}, indent=2) + "\n")
print(json.dumps(summary, sort_keys=True), flush=True)
