"""Exact registered ZIRCON3/03 native controls, evaluated only under main."""

import argparse
import hashlib
import importlib.util
import json
import math
import signal
import sys
import time
from fractions import Fraction
from pathlib import Path


EVALUATOR = Path("docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py")
DIGEST = "944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae"
SECONDS = 15
BYTE_CAP = 128 * 1024
REQUESTS = (
    {
        "seed": "255", "offset": 0, "length": 20, "lift": 0, "expected_row": [20, 11],
        "provenance": {
            "generator": "one hand-specified actual window from the MICA3/02 section 7 entrance",
            "phase": "observed entrance 255 through the first minimum 29 and its terminal odd step",
            "reason": "Verify signed shifted arithmetic-derivative defects and the native first-minimum obstruction to the proposed 31-middle.",
            "prior_coverage": "MICA3/02 section 7 already supplies the 31-control failure and initial reset. No rediscovery claim for that comparison.",
            "contrast": "The actual primitive triple is (256,45,211). The inexpensive boundary derivative has positive and negative defects on the actual middle.",
        },
    },
    {
        "seed": "15395", "offset": 0, "length": 12, "lift": 3, "expected_row": [12, 4],
        "provenance": {
            "generator": "one hand-constructed pair of consecutive odd-state returns for prime 5",
            "phase": "actual lift three of least address 3107",
            "reason": "Verify a same-row one-position substitution with two chronological returns to the same prime and nontrivial multiplicative order.",
            "prior_coverage": "LR02 ZIRCON2 positional edit identity, applied at two actual p-return connectors. Finite weak-alignment example.",
            "contrast": "A positive control for the conditional order divisor. The prime 5 occurs at the boundary, so the example asserts no critical fresh-prime supply.",
        },
    },
)


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def ratio(value):
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def fraction(field):
    return Fraction(int(field["numerator"]), int(field["denominator"]))


def load_evaluator(repo):
    path = repo / EVALUATOR
    require(hashlib.sha256(path.read_bytes()).hexdigest() == DIGEST, "Frozen LR02 evaluator hash mismatch.")
    spec = importlib.util.spec_from_file_location("lr02_zircon3_wave3", path)
    if spec is None or spec.loader is None:
        raise ImportError("Could not import the frozen evaluator.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(module.VERSION == "lr02-v1", "Unexpected LR02 version.")
    return module


def derivative(number):
    """Only the two supplied nonzero prime weights enter this derivative."""
    result = 0
    for prime, weight in ((5, 1), (211, -9)):
        cofactor = number
        while cofactor % prime == 0:
            result += weight * (number // prime)
            cofactor //= prime
    return result


def affine(word):
    coefficient, offset, denominator = 1, 0, 1
    for bit in word:
        if bit == "1":
            coefficient *= 3
            offset = 3 * offset + denominator
        denominator *= 2
    return coefficient, offset, denominator


def check_common(record, request, states):
    require(record["schema"] == "lr02-v1" and record["evaluator_sha256"] == DIGEST, "Wrong witness provenance.")
    require(record["request"] == request, "Evaluator request changed.")
    least = record["least"]
    observed = record["observed_or_lifted"]
    require((observed is None) == (request["lift"] == 0), "Unexpected observed/least representation.")
    actual = least if observed is None else observed
    require(int(actual["start"]) == int(request["seed"]) and int(actual["lift"]) == request["lift"], "Actual lift lost.")
    require(actual["states"] == list(map(str, states)) and actual["source_distinct"], "Wrong chronological path.")
    require(actual["survives_above_two"] and actual["full_native_join"] and not actual["exact_closure"], "Wrong native guards.")
    return actual


def seed255(record):
    states = [255, 383, 575, 863, 1295, 1943, 2915, 4373, 6560, 3280, 1640, 820, 410, 205, 308, 154, 77, 116, 58, 29, 44]
    actual = check_common(record, REQUESTS[0], states)
    middle = "00000100100"
    require(actual["word"] == "1" * 8 + middle + "1", "Wrong middle or terminal run.")
    require(int(actual["minimum_source"]) == 29 and actual["minimum_source_at"] == 19, "Wrong first minimum.")
    require(actual["least_positive_address"] == "255", "Wrong least address.")
    require((actual["rho"], actual["determinant"]) == ("964859", "871429"), "Wrong full affine data.")
    require(fraction(actual["root_share"]) == Fraction(964859, 871429 * 255), "Wrong actual raw alignment.")
    require(fraction(actual["correction_product"]) < Fraction(88, 87)**3, "Actual minimum dominance failed.")
    a, b, c = 256, 45, 211
    require(a == states[0] + 1 and b == states[-1] + 1 and c == a-b and math.gcd(a, b) == 1, "Wrong primitive boundary.")
    require(tuple(map(derivative, (a, b, c))) == (0, 9, -9), "Wrong boundary derivatives.")
    wronskian = b * derivative(c) - c * derivative(b)
    require(wronskian == -2304, "Wrong oriented Wronskian W(Q,E).")

    resets = []
    for index in range(8, 19):
        x = states[index]
        if x % 2 == 0:
            s = x + 1
            numerator = derivative(s + 1) - derivative(s)
            resets.append({"cut": index, "ordinary_source": x, "shifted_source": s,
                           "defect": numerator, "denominator": s + 1})
    require([row["ordinary_source"] for row in resets] == [6560, 3280, 1640, 820, 410, 308, 154, 116, 58], "Wrong shifted reset sources.")
    require([row["defect"] for row in resets] == [0, 0, 0, 0, 0, 62, -31, 0, 12], "Wrong signed defects.")
    normalized = sum((Fraction(row["defect"], row["denominator"]) for row in resets), Fraction(0))
    require(normalized == Fraction(157, 780), "Wrong total normalized defect.")
    coefficient, offset, denominator = affine(middle)
    shifted_offset = offset + denominator - coefficient
    require((coefficient, offset, denominator, shifted_offset) == (9, 352, 2048, 2391), "Wrong middle denominator or defect.")
    require(denominator * (states[19] + 1) == coefficient * (states[8] + 1) + shifted_offset, "Shifted middle join failed.")

    # Evaluate the published counterfactual only at its supplied scalar parameters.
    proxy_m = 31
    initial_correction = Fraction(states[8] * 2**8, states[0] * 3**8)
    proxy_tail_correction = Fraction(242 * 2**5, proxy_m * 3**5)
    proxy_ceiling = Fraction(94, 93)**3
    proxy_slack = proxy_ceiling / (initial_correction * proxy_tail_correction)
    first_middle = Fraction(3 * states[13] + 1, 3 * states[13])
    require(1 < proxy_slack < first_middle == Fraction(616, 615), "MICA 31-proxy correction comparison failed.")
    require(31 not in states[:20] and states[19] == 29 < 31, "First-hit obstruction to 31 failed.")
    return {"case": "native255", "actual_root_share": actual["root_share"], "middle_word": middle,
            "middle_positions": [8, 19], "middle_odd_sources": [205, 77], "first_minimum": 29,
            "middle_affine": {"coefficient": coefficient, "rho": offset, "denominator": denominator, "shifted_offset": shifted_offset},
            "primitive_boundary_P_Q_E": [a, b, c], "weights": {"5": 1, "211": -9},
            "boundary_derivatives": [0, 9, -9], "wronskian_Q_E": wronskian, "actual_even_resets": resets,
            "normalized_defect_sum": ratio(normalized), "MICA31_proxy": {"proposed_m": 31, "proposed_y": 242,
                "remaining_multiplicative_slack": ratio(proxy_slack), "first_odd_factor": ratio(first_middle),
                "first_odd_factor_exceeds_slack": True, "actual_first_smaller_cut": 19}}


def seed15395(record):
    states = [15395, 23093, 34640, 17320, 8660, 4330, 2165, 3248, 1624, 812, 406, 203, 305]
    actual = check_common(record, REQUESTS[1], states)
    least = record["least"]
    require((least["start"], least["end"], least["lift"]) == ("3107", "62", "0"), "Wrong comparison lift.")
    require((actual["rho"], actual["determinant"]) == ("2285", "4015"), "Wrong return-path affine data.")
    require(fraction(actual["root_share"]) == Fraction(2285, 4015 * 15395), "Wrong actual root share.")
    odd_positions = [i for i, value in enumerate(states) if value % 2]
    require(odd_positions == [0, 1, 6, 11, 12], "Wrong odd-index chronology including endpoint.")
    hits = [i for i in odd_positions if states[i] % 5 == 0]
    require(hits == [0, 6, 12], "Wrong odd-cut first-return structure.")
    word = actual["word"]
    first, second = word[:6], word[6:]
    require((first, second) == ("110000", "100001"), "Wrong return connectors.")
    first_affine, second_affine = affine(first), affine(second)
    require(first_affine == (9, 5, 64) and second_affine == (9, 35, 64), "Wrong return offsets.")
    require(64*states[6] == 9*states[0] + 5 and 64*states[12] == 9*states[6] + 35, "Wrong actual joins.")
    delta = second.rfind("1") - first.rfind("1")
    offset_difference = second_affine[1] - first_affine[1]
    require(delta == 4 and offset_difference == 2*(2**delta-1) == 30, "Wrong same-row position edit.")
    require(pow(2, 4, 5) == 1 and pow(2, 2, 5) != 1, "Incorrect order 4 modulo 5.")
    return {"case": "native15395", "actual_root_share": actual["root_share"], "least_address": 3107, "actual_lift": 3,
            "odd_positions_including_endpoint": odd_positions, "odd_states": [states[i] for i in odd_positions],
            "prime": 5, "actual_odd_cut_hits": hits, "first_return_words": [first, second],
            "return_offsets": [5, 35], "offset_difference": offset_difference,
            "moved_odd_position_zero_based": [1, 5], "position_difference": delta, "order_5_of_2": 4,
            "prime_is_boundary_fresh": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    args = parser.parse_args()
    destination = Path(__file__).resolve().parent
    files = {name: destination / name for name in ("witnesses-01.jsonl", "certificates.json", "verification.json")}
    if any(path.exists() for path in files.values()):
        raise FileExistsError("A registered output exists. Refusing to overwrite it.")
    size = 0
    def write(handle, value):
        nonlocal size
        line = json.dumps(value, sort_keys=True) + "\n"
        count = len(line.encode("ascii"))
        if size + count > BYTE_CAP:
            raise RuntimeError("Registered artifact byte ceiling reached.")
        handle.write(line)
        handle.flush()
        size += count

    def timeout(_signum, _frame):
        raise TimeoutError("Registered 15-second wall-clock ceiling reached.")

    started = time.monotonic()
    error = None
    requests = 0
    evaluated_steps = 0
    evaluated_cuts = 0
    certificates = []
    signal.signal(signal.SIGALRM, timeout)
    signal.setitimer(signal.ITIMER_REAL, SECONDS)
    try:
        evaluator = load_evaluator(args.repo.resolve())
        with files["witnesses-01.jsonl"].open("x", encoding="ascii") as out:
            for request, checker in zip(REQUESTS, (seed255, seed15395), strict=True):
                requests += 1
                record = evaluator.evaluate_request(request)
                evaluated_steps += request["length"]
                evaluated_cuts += request["length"] + 1
                write(out, record)
                certificates.append(checker(record))
                print(json.dumps({"verified_seed": request["seed"], "length": request["length"]}), flush=True)
        with files["certificates.json"].open("x", encoding="ascii") as out:
            write(out, {"fixed_native_cases": certificates})
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"[:1200]
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    report = {"status": "completed" if error is None else "failed_or_capped", "failure": error,
              "requests_attempted": requests, "cases_verified": len(certificates), "observed_steps_evaluated": evaluated_steps,
              "observed_cuts_evaluated": evaluated_cuts,
              "wall_seconds": time.monotonic()-started, "caps": {"requests": 2, "observed_steps": 32, "observed_cuts": 34,
              "wall_seconds": SECONDS, "artifact_bytes": BYTE_CAP}, "artifact_bytes_before_report": size,
              "python_version": sys.version.split()[0], "probe_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "frozen_evaluator_sha256": DIGEST, "scientific_search": False}
    with files["verification.json"].open("x", encoding="ascii") as out:
        write(out, report)
    return int(error is not None)


if __name__ == "__main__":
    raise SystemExit(main())
