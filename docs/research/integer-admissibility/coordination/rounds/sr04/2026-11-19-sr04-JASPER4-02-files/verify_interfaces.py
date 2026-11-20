#!/usr/bin/env python3
"""One preregistered fixed-interface validation; no source search.

See run.md, preregistration A. Deliberately refuses to replace evidence.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import platform
import sys
import time


HERE = Path(__file__).resolve().parent
EVENTS = HERE / "interfaces.jsonl"
SUMMARY = HERE / "interfaces-summary.json"
MAX_SECONDS = 20
MAX_TRANSITIONS = 10000
MAX_BYTES = 1024 * 1024
N, U = 485, 306
MA, MB = 191069, 2256663
FA, FB, B = 8601188876, 78457189112, 78533882356
AA, AB = 1 + F(1, 3 * MA), 1 + F(1, 3 * MB)
THETA = F(3**U, 2**N)
G = 1 - THETA


def exact(q):
    q = F(q)
    return {"numerator": str(q.numerator), "denominator": str(q.denominator),
            "decimal_for_orientation_only": format(float(q), ".17g")}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def valuation(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def main():
    if EVENTS.exists() or SUMMARY.exists():
        raise SystemExit("Existing fixed-run evidence: refuse an automatic rerun")
    start = time.monotonic()
    transitions = 0
    total_bytes = 0
    check_count = 0
    records = []
    status = "running"
    error = None

    def within_limits():
        if time.monotonic() - start > MAX_SECONDS:
            raise RuntimeError("wall-time limit")
        if transitions > MAX_TRANSITIONS:
            raise RuntimeError("transition limit")

    with EVENTS.open("x", encoding="utf-8") as stream:
        def emit(record):
            nonlocal total_bytes, check_count
            within_limits()
            blob = json.dumps(record, sort_keys=True) + "\n"
            total_bytes += len(blob.encode())
            if total_bytes > MAX_BYTES - 65536:
                raise RuntimeError("output limit (summary reserve retained)")
            stream.write(blob)
            stream.flush()
            records.append({"case": record["case"], "pass": all(record["checks"].values())})
            check_count += len(record["checks"])
            print(json.dumps({"case": record["case"], "pass": all(record["checks"].values()),
                              "transitions": transitions}), flush=True)
            if not all(record["checks"].values()):
                raise AssertionError("fixed predicate failed: " + record["case"])

        def trace(x, length):
            nonlocal transitions
            source = x
            states = [x]
            word = []
            correction = F(1)
            for _ in range(length):
                within_limits()
                if transitions >= MAX_TRANSITIONS:
                    raise RuntimeError("transition limit")
                odd = x % 2
                word.append(str(odd))
                if odd:
                    correction *= 1 + F(1, 3 * x)
                    x = (3 * x + 1) // 2
                else:
                    x //= 2
                states.append(x)
                transitions += 1
            odd_count = word.count("1")
            assert F(x, source) == F(3**odd_count, 2**length) * correction
            return {"source": source, "length": length, "odd_count": odd_count,
                    "endpoint": x, "minimum": min(states), "maximum": max(states),
                    "peak_first_time": states.index(max(states)), "word": "".join(word),
                    "states": states, "correction": exact(correction)}, correction

        try:
            saved, saved_c = trace(1988859, 83)
            emit({"case": "saved_phase_B_peak", "path": saved, "checks": {
                "endpoint": saved["endpoint"] == FB,
                "signature": saved["odd_count"] == 62,
                "peak_at_selected_endpoint": saved["maximum"] == FB and saved["peak_first_time"] == 83,
                "trim_prefix": saved["states"][:4] == [1988859, 2983289, 4474934, 2237467],
                "seed_divisible_by_three": 1988859 % 3 == 0,
                "all_states_above_two": saved["minimum"] > 2,
            }})
            trimmed, tail_c = trace(2237467, 80)
            emit({"case": "trimmed_native_tail", "path": trimmed, "checks": {
                "same_actual_suffix": trimmed["states"] == saved["states"][3:],
                "endpoint": trimmed["endpoint"] == FB,
                "signature": trimmed["odd_count"] == 60,
                "anchor_is_three_unit": 2237467 % 3 != 0,
                "correction_identity": tail_c == F(2**80 * FB, 3**60 * 2237467),
                "all_states_above_two": trimmed["minimum"] > 2,
            }})
            for t in [0, 1, 2, 10]:
                m = 64 * t + 27
                path, correction = trace(m, 6)
                a = valuation(m + 1, 2)
                v = F(3, 2)**a * (m + 1) - 1
                assert v.denominator == 1
                b = valuation(v.numerator, 2)
                reset_floor = (1 + (1 - F(2, 3)**5) / m
                               + (2**b - 1) * (1 - F(2, 3)**(5 - a)) / (F(3, 2)**a * m))
                relaxed_endpoint = 243 * t + 105 + F(13, 16)
                ordinary_ceiling = -(-relaxed_endpoint.numerator // relaxed_endpoint.denominator)
                parity_ceiling = ordinary_ceiling + ((path["endpoint"] - ordinary_ceiling) % 2)
                offset = F(path["endpoint"]) - F(3**5, 2**6) * m
                emit({"case": "forced_reset_t_" + str(t), "path": path,
                      "relaxed_endpoint": exact(relaxed_endpoint),
                      "ordinary_ceiling": ordinary_ceiling, "parity_ceiling": parity_ceiling,
                      "reset_floor": exact(reset_floor), "checks": {
                    "word": path["word"] == "110111",
                    "signature": path["odd_count"] == 5,
                    "endpoint": path["endpoint"] == 243 * t + 107,
                    "actual_minimum": path["minimum"] == m,
                    "native_first_reset": (a, b) == (2, 1),
                    "exact_correction": correction == 1 + F(287, 243 * m),
                    "sharp_reset_floor": correction == reset_floor,
                    "one_above_plain_ceiling": path["endpoint"] - ordinary_ceiling == 1,
                    "parity_rounding_absorbs_example": parity_ceiling == path["endpoint"],
                    "endpoint_valuation": valuation(path["endpoint"] + 1, 3) == 3,
                    "prior_endpoint_upper_meets": offset == (F(3, 2)**5 + F(3, 2)**3) / 2 - 1,
                }})
            prefix_c_bound = AB**76 * AA**170
            kappa = THETA / G * (tail_c * prefix_c_bound - 1)
            guard_r = 1 - 1 / (1024 * G)
            margins = {
                "early_inventory": F(2**138 * MA) - (3 * AB)**75 * B,
                "remaining_odd_count": F(3**153 - 2**241),
                "kappa_below_one_third": F(1, 3) - kappa,
                "kappa_above_guard_r": kappa - guard_r,
            }
            emit({"case": "selected_exact_comparisons",
                  "theta": exact(THETA), "g": exact(G), "tail_c": exact(tail_c),
                  "prefix_c_bound": exact(prefix_c_bound), "kappa": exact(kappa),
                  "inherited_guard_root_ratio": exact(guard_r),
                  "conditional_entrance_lower": exact(FB / (THETA * tail_c * prefix_c_bound)),
                  "conditional_entrance_strict_upper": exact(FB / (THETA * tail_c)),
                  "margins": {k: exact(v) for k, v in margins.items()},
                  "checks": {k: v > 0 for k, v in margins.items()}})
            status = "pass"
        except Exception as exc:
            status = "failed_or_limited"
            error = type(exc).__name__ + ": " + str(exc)
            stream.write(json.dumps({"event": "failure", "error": error,
                                     "transitions": transitions}) + "\n")
            stream.flush()

    summary = {"status": status, "error": error, "source_search": False,
               "elapsed_seconds": time.monotonic() - start, "transitions": transitions,
               "cases": records, "check_count": check_count,
               "python": sys.version, "platform": platform.platform(),
               "limits": {"seconds": MAX_SECONDS, "transitions": MAX_TRANSITIONS,
                          "output_bytes": MAX_BYTES},
               "sha256": {"code": digest(Path(__file__)), "run_md_before_run": digest(HERE / "run.md"),
                          "events": digest(EVENTS)}}
    payload = json.dumps(summary, sort_keys=True, indent=2) + "\n"
    if len(payload.encode()) + EVENTS.stat().st_size > MAX_BYTES:
        raise RuntimeError("summary unexpectedly exceeds reserved output budget")
    SUMMARY.write_text(payload, encoding="utf-8")
    print(json.dumps({"status": status, "transitions": transitions, "checks": check_count,
                      "summary": SUMMARY.name}), flush=True)
    return 0 if status == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
