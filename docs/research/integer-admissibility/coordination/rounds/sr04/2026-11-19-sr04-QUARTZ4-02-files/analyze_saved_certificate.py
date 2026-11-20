"""Q4B-CERT1: exact gap analysis of one pinned, already verified certificate.

No trajectory generation, seed search, or certificate-producer import.
The saved native-prefix validity is an inherited input dependency.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import resource
import sys
import time
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path


PIN = "882654bd950fb558248b582fd7cec50ba8070880620a405355feb75468d76b7f"
N, U, CAP, EXPECTED = 485, 306, 99476, 16579
EXPECTED_REASONS = {"geometry": 11647, "upper": 4650, "lower": 282}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def decimal_text(value: Fraction) -> str:
    with localcontext() as ctx:
        ctx.prec = 50
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def fraction_record(value: Fraction) -> dict:
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
        "decimal_descriptive": decimal_text(value),
    }


def write_json(path: Path, data: dict) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def run(certificate: Path, output: Path) -> None:
    resource.setrlimit(resource.RLIMIT_AS, (512 * 1024**2, 512 * 1024**2))
    resource.setrlimit(resource.RLIMIT_CPU, (60, 60))
    resource.setrlimit(resource.RLIMIT_FSIZE, (10 * 1024**2, 10 * 1024**2))
    started = time.monotonic()
    output.mkdir(parents=True, exist_ok=True)
    require(not (output / "summary.json").exists(), "Final output already exists")
    require(hashlib.sha256(certificate.read_bytes()).hexdigest() == PIN, "Input hash")
    two_n, three_u = 1 << N, 3**U
    determinant = two_n - three_u
    tail = [0] * (U + 1)
    for rank in range(U - 1, -1, -1):
        tail[rank] = tail[rank + 1] + 3 ** (U - 1 - rank) * (1 << (N * rank // U))
    mechanical = tail[0]
    counts: Counter = Counter()
    minima: dict[str, Fraction] = {}
    witnesses: dict[str, list[dict]] = {"descending": [], "ascending": []}
    processed = 0
    maximum_depth = 0
    expected_carrier = (m for m in range(3, CAP + 1) if m % 12 in (7, 11))
    progress_path = output / "progress.jsonl"

    def snapshot(status: str, error: str | None = None) -> dict:
        data = {
            "status": status,
            "run_id": "Q4B-CERT1",
            "input_sha256": PIN,
            "analyzer_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "python": sys.version.split()[0],
            "counts": {"total": processed, "reasons": dict(counts)},
            "max_saved_depth": maximum_depth,
            "elapsed_seconds": time.monotonic() - started,
            "min_bounds": {key: rows[0] for key, rows in witnesses.items() if rows},
            "min_ties": {key: rows for key, rows in witnesses.items() if rows},
            "scope": "Saved 485/306 carrier; native history and carrier gates remain required",
        }
        if error:
            data["error"] = error
        return data

    def checkpoint(status: str) -> None:
        data = snapshot(status)
        with progress_path.open("a") as stream:
            stream.write(json.dumps(data, sort_keys=True) + "\n")
            stream.flush()
        write_json(output / "partial.json", data)
        print(f"Q4B-CERT1 {status}: {processed}/{EXPECTED}", flush=True)

    checkpoint("running")
    try:
        with gzip.open(certificate, "rt", newline="") as stream:
            for row in csv.DictReader(stream):
                require(time.monotonic() - started < 60, "60-second ceiling")
                require(processed < EXPECTED, "Too many saved rows")
                m, j, s, z = (int(row[key]) for key in ("m", "j", "s", "x"))
                require(next(expected_carrier, None) == m, f"Carrier order/coverage at {m}")
                word, reason = row["word"], row["reason"]
                require(reason in EXPECTED_REASONS, f"Unknown label {reason}")
                require(0 <= j <= 129 and len(word) == j, f"Saved horizon {m}")
                require(set(word) <= {"0", "1"} and word.count("1") == s, f"Word/count {m}")
                new_minimum = False
                if reason in ("upper", "lower"):
                    v = U - s
                    require(0 <= v <= N - j, f"Infeasible interval label {m}")
                    lower = 3**v - (1 << v)
                    require(tail[s] % (1 << j) == 0, f"Upper sum integrality {m}")
                    upper = tail[s] // (1 << j)
                    needed = (1 << (N - j)) * m - 3**v * z
                    distance = needed - upper if reason == "upper" else lower - needed
                    require(distance > 0, f"Interval direction {m}")
                    bound = Fraction((1 << j) * distance, determinant * m)
                    direction = "descending" if reason == "upper" else "ascending"
                    witness = dict(
                        m=m, j=j, s=s, z=z, reason=reason, word=word,
                        **fraction_record(bound),
                    )
                    previous = minima.get(direction)
                    if previous is None or bound < previous:
                        minima[direction] = bound
                        witnesses[direction] = [witness]
                        new_minimum = True
                    elif bound == previous:
                        witnesses[direction].append(witness)
                        new_minimum = True
                counts[reason] += 1
                processed += 1
                maximum_depth = max(maximum_depth, j)
                if new_minimum:
                    write_json(output / "partial.json", snapshot("running"))
                if processed % 256 == 0:
                    checkpoint("running")

        require(next(expected_carrier, None) is None, "Missing final carrier rows")
        require(processed == EXPECTED and dict(counts) == EXPECTED_REASONS, "Count mismatch")
        require(maximum_depth == 129 and len(minima) == 2, "Incomplete minima")

        common_b, phase_a_f = 78533882356, 8601188876
        common_miss_allowance = Fraction(determinant * common_b, 4 * two_n)
        phase_a_miss_allowance = Fraction(determinant * phase_a_f, 4 * three_u)
        phase_a_max_integer_miss = (phase_a_miss_allowance.numerator - 1) // phase_a_miss_allowance.denominator
        phase_a_max_v2 = phase_a_max_integer_miss.bit_length() - 1
        exact_tests = {
            "canonical_root_floor_72058": mechanical // determinant == 72058,
            "mechanical_less_than_75_times_3u": mechanical < 75 * three_u,
            "25_times_3pow78_less_than_2pow129": 25 * 3**78 < (1 << 129),
            "quarter_common_miss_less_than_2pow25": common_miss_allowance < (1 << 25),
            "row_order_guard_1plusg_less_than_c": (two_n + determinant) * (1 << 84) < two_n * 3**53,
            "quarter_below_common_alignment_guard": 256 * determinant < two_n,
            "phase_a_odd_inventory_R_at_most170": 3**172 > (1 << 239) * phase_a_f,
            "quarter_phase_a_miss_less_than_2pow22": phase_a_miss_allowance < (1 << 22),
            "phase_a_source_less_than_2pow34": phase_a_f * two_n < three_u * (1 << 34),
        }
        require(all(exact_tests.values()), "A preregistered exact diagnostic failed")
        final = snapshot("PASS")
        final["constants"] = {
            "n": N, "u": U, "D": str(determinant), "C_mechanical": str(mechanical),
            "canonical_root": fraction_record(Fraction(mechanical, determinant)),
            "quarter_history_factor": fraction_record(Fraction(mechanical, 3 * three_u)),
            "quarter_common_miss_allowance": fraction_record(common_miss_allowance),
            "quarter_phase_a_miss_allowance_strict": fraction_record(phase_a_miss_allowance),
            "phase_a_max_integer_miss": phase_a_max_integer_miss,
            "phase_a_max_v2": phase_a_max_v2,
            "phase_a_latest_cut_for_129_native_branches": N + phase_a_max_v2 - 129,
        }
        final["exact_tests"] = exact_tests
        final["limitations"] = [
            "No native trajectory was generated or replayed.",
            "Saved row native validity and carrier completeness inherit the adopted certificate.",
            "The bound uses m, not an invented original-prefix correction b.",
            "Application requires matching endpoint direction, carrier and j_m <= h.",
            "Minimizing certificate states are not attained aligned full-row paths.",
        ]
        write_json(output / "summary.json", final)
        with (output / "minima.csv").open("w", newline="") as stream:
            fields = ["direction", "m", "j", "s", "z", "reason", "numerator", "denominator", "decimal_descriptive", "word"]
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            for direction in ("ascending", "descending"):
                for witness in witnesses[direction]:
                    writer.writerow({"direction": direction, **witness})
        checkpoint("completed")
        print(json.dumps({"status": "PASS", "counts": final["counts"], "min_bounds": final["min_bounds"], "exact_tests": exact_tests}, indent=2), flush=True)
    except BaseException as exc:
        write_json(output / "partial.json", snapshot("FAILED_OR_INTERRUPTED", repr(exc)))
        with progress_path.open("a") as stream:
            stream.write(json.dumps(snapshot("FAILED_OR_INTERRUPTED", repr(exc)), sort_keys=True) + "\n")
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    run(args.certificate, args.output_dir)


if __name__ == "__main__":
    main()
