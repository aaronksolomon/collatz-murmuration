"""Bounded RUTILE3 mechanism diagnostics; official witness semantics unchanged."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import sys
import time
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[6]
EVALUATOR = REPO / "docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py"
ALPHA = math.log2(3)
ETA = Fraction(1, 2)
KAPPA = Fraction(1, 2)
MAX_SECONDS = 40
MAX_DIAGNOSTICS = 150000


def encode(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def decode(value: dict[str, str]) -> Fraction:
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def log_fraction(value: Fraction) -> float:
    if value <= 0:
        raise ValueError("Require positive rational.")
    return math.log1p(float(value - 1))


def psi(endpoint: int, runs: int) -> float:
    if runs == 0:
        return 0.0
    shifted = endpoint + 1
    exponent = ALPHA ** (-runs)
    return math.log1p(-1 / shifted) - math.log(-math.expm1(-exponent * math.log(shifted)))


def high_precision_slack(endpoint: int, runs: int, correction: Fraction) -> str:
    with localcontext() as ctx:
        ctx.prec = 80
        alpha = Decimal(3).ln() / Decimal(2).ln()
        shifted = Decimal(endpoint + 1)
        t = alpha ** (-runs)
        cap = (1 - 1 / shifted).ln() - (1 - (-t * shifted.ln()).exp()).ln()
        actual = (Decimal(correction.numerator) / Decimal(correction.denominator)).ln()
        return str(cap - actual)


def request(seed: int, length: int, name: str, reason: str, expected_row=None) -> dict:
    row = {
        "seed": str(seed),
        "offset": 0,
        "length": length,
        "provenance": {
            "generator": name,
            "phase": "original chronological entrance",
            "reason": reason,
            "prior_coverage": "RUTILE3/01 exact native-run and endpoint bounds; no global alignment claim",
            "contrast": "bounded mechanism control or selected actual-history branch",
        },
    }
    if expected_row is not None:
        row["expected_row"] = expected_row
    return row


def run_starts(word: str) -> list[int]:
    return [i for i, bit in enumerate(word) if bit == "1" and (i == 0 or word[i - 1] == "0")]


def analyze_record(record: dict) -> dict:
    obj = record["observed_or_lifted"] or record["least"]
    states = list(map(int, obj["states"]))
    word = obj["word"]
    starts = run_starts(word)
    correction = decode(obj["correction_product"])
    omega = log_fraction(correction)
    share = decode(obj["root_share"])
    theta = decode(obj["theta"])
    threshold = log_fraction(1 + KAPPA * (1 / theta - 1))
    tails = []
    for b in (1, 2, 3):
        if b > len(starts):
            continue
        cut = starts[-b]
        subword = word[cut:]
        subu = subword.count("1")
        ctail = Fraction(states[-1] * 2 ** len(subword), 3 ** subu * states[cut])
        logtail = log_fraction(ctail)
        cap = psi(states[-1], b)
        run_ends = []
        for start in starts[-b:]:
            end = start
            while end < len(word) and word[end] == "1":
                end += 1
            crun = Fraction(states[end] * 2 ** (end - start), states[start] * 3 ** (end - start))
            run_ends.append((log_fraction(crun), start, end, crun))
        max_run = max(run_ends)
        tails.append({
            "b": b,
            "cut": cut,
            "source_at_cut": str(states[cut]),
            "suffix_length": len(subword),
            "suffix_odd_count": subu,
            "correction_product": encode(ctail),
            "log_correction": logtail,
            "psi_bound": cap,
            "cap_slack": cap - logtail,
            "threshold_L": threshold,
            "late_fraction_of_L": logtail / threshold,
            "cutoff_condition_eta_half": cap <= 0.5 * threshold - 1e-12,
            "ru3_l_applies_eta_half": obj["survives_above_two"] and Fraction(1, 2) <= share <= Fraction(3, 2) and cap <= 0.5 * threshold - 1e-12,
            "earlier_log_correction": omega - logtail,
            "heavy_run_start": max_run[1],
            "heavy_run_root": str(states[max_run[1]]),
            "heavy_run_end": max_run[2],
            "heavy_run_correction": encode(max_run[3]),
        })
    return {
        "request_generator": record["request"]["provenance"]["generator"],
        "word_id": obj["word_id"],
        "start": obj["start"],
        "end": obj["end"],
        "n": obj["n"],
        "u": obj["u"],
        "observed_linear_odd_runs": len(starts),
        "least_address": obj["least_positive_address"],
        "actual_lift": obj["lift"],
        "least_survives": record["least"]["survives_above_two"],
        "actual_survives": obj["survives_above_two"],
        "in_lr03_population": obj["survives_above_two"],
        "actual_exact_closure": obj["exact_closure"],
        "root_share": obj["root_share"],
        "root_relative_error": obj["root_relative_error"],
        "retains_one_raw_bit": Fraction(1, 2) <= share <= Fraction(3, 2),
        "log_correction": omega,
        "full_psi_bound": psi(states[-1], len(starts)),
        "full_cap_slack": psi(states[-1], len(starts)) - omega,
        "tails": tails,
    }


def main() -> None:
    start_time = time.monotonic()
    outputs = ["requests-01.jsonl", "witnesses-01.jsonl", "diagnostic-summary.json", "selected-analysis.json", "progress.jsonl"]
    if any((HERE / name).exists() for name in outputs):
        raise FileExistsError("Preserve prior output: run paths must be new.")
    spec = importlib.util.spec_from_file_location("rutile3_frozen_evaluator", EVALUATOR)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load frozen evaluator.")
    evaluator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(evaluator)

    summary = {
        "source_evaluator_sha256": hashlib.sha256(EVALUATOR.read_bytes()).hexdigest(),
        "source_cycles_sha256": hashlib.sha256((REPO / "collatz/cycles.py").read_bytes()).hexdigest(),
        "source_word_alignment_sha256": hashlib.sha256((REPO / "collatz/word_alignment.py").read_bytes()).hexdigest(),
        "python": sys.version,
        "domain": "seed sample 3..1024 plus 6171, prefixes <=128, stop at first state<=2",
        "max_seconds": MAX_SECONDS,
        "max_diagnostics": MAX_DIAGNOSTICS,
        "completed_seeds": 0,
        "prefixes_diagnosed": 0,
        "contracting_positive_odd_prefixes": 0,
        "one_bit_retained_prefixes": 0,
        "ru3_l_firing_pairs": 0,
        "concentrated_tail_pairs": 0,
        "minimum_full_cap_slack": None,
        "minimum_tail_cap_slack": None,
        "high_precision_rechecks": [],
        "violation": None,
        "status": "running",
    }
    selected: dict[str, tuple[tuple[int, int], dict]] = {}
    progress = (HERE / "progress.jsonl").open("x")

    def save_progress() -> None:
        summary["elapsed_seconds"] = time.monotonic() - start_time
        (HERE / "diagnostic-summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
        progress.write(json.dumps({
            "elapsed_seconds": summary["elapsed_seconds"],
            "completed_seeds": summary["completed_seeds"],
            "prefixes_diagnosed": summary["prefixes_diagnosed"],
            "one_bit_retained_prefixes": summary["one_bit_retained_prefixes"],
            "status": summary["status"],
        }, sort_keys=True) + "\n")
        progress.flush()

    def consider(key: str, seed: int, n: int, u: int, reason: str) -> None:
        rank = (n, -seed)
        if key not in selected or rank > selected[key][0]:
            selected[key] = (rank, request(seed, n, "selected-" + key, reason, [n, u]))

    save_progress()
    for seed in list(range(3, 1025)) + [6171]:
        if time.monotonic() - start_time > MAX_SECONDS or summary["prefixes_diagnosed"] >= MAX_DIAGNOSTICS:
            summary["status"] = "partial-budget-stop"
            break
        states = [seed]
        bits: list[str] = []
        starts: list[int] = []
        odds_before = [0]
        value = seed
        u = 0
        pow3 = 1
        for n in range(1, 129):
            bit = value % 2
            if bit and (not bits or bits[-1] == "0"):
                starts.append(n - 1)
            bits.append(str(bit))
            if bit:
                u += 1
                pow3 *= 3
            value = (3 * value + 1) // 2 if bit else value // 2
            states.append(value)
            odds_before.append(u)
            if value <= 2:
                break
            if u == 0:
                continue
            summary["prefixes_diagnosed"] += 1
            c = Fraction(value * 2 ** n, pow3 * seed)
            omega = log_fraction(c)
            slack = psi(value, len(starts)) - omega
            old = summary["minimum_full_cap_slack"]
            summary["minimum_full_cap_slack"] = slack if old is None else min(old, slack)
            if slack < -2e-12:
                hp = high_precision_slack(value, len(starts), c)
                summary["high_precision_rechecks"].append({"seed": seed, "n": n, "slack": hp})
                if Decimal(hp) < Decimal("-1e-60"):
                    summary["violation"] = {"seed": seed, "n": n, "word": "".join(bits), "states": states.copy(), "slack": hp}
                    summary["status"] = "violation"
                    save_progress()
                    raise ArithmeticError("Potential inequality violation preserved.")
            determinant = 2 ** n - pow3
            if determinant <= 0:
                continue
            summary["contracting_positive_odd_prefixes"] += 1
            share = Fraction(value * 2 ** n - pow3 * seed, determinant * seed)
            if not Fraction(1, 2) <= share <= Fraction(3, 2):
                continue
            summary["one_bit_retained_prefixes"] += 1
            threshold = log_fraction(1 + Fraction(determinant, 2 * pow3))
            for b in (1, 2, 3):
                if b > len(starts):
                    continue
                cut = starts[-b]
                tailu = u - odds_before[cut]
                ctail = Fraction(value * 2 ** (n - cut), 3 ** tailu * states[cut])
                tailomega = log_fraction(ctail)
                cap = psi(value, b)
                tailslack = cap - tailomega
                old = summary["minimum_tail_cap_slack"]
                summary["minimum_tail_cap_slack"] = tailslack if old is None else min(old, tailslack)
                if tailslack < -2e-12:
                    hp = high_precision_slack(value, b, ctail)
                    summary["high_precision_rechecks"].append({"seed": seed, "n": n, "b": b, "slack": hp})
                    if Decimal(hp) < Decimal("-1e-60"):
                        summary["violation"] = {"seed": seed, "n": n, "b": b, "word": "".join(bits), "states": states.copy(), "slack": hp}
                        summary["status"] = "violation"
                        save_progress()
                        raise ArithmeticError("Suffix inequality violation preserved.")
                if tailomega >= 0.5 * threshold:
                    summary["concentrated_tail_pairs"] += 1
                    consider("late-b" + str(b), seed, n, u, "Longest sampled one-bit path with eta=1/2 threshold correction in final b runs.")
                if cap <= 0.5 * threshold - 1e-12:
                    summary["ru3_l_firing_pairs"] += 1
                    consider("early-b" + str(b), seed, n, u, "Longest sampled one-bit path where endpoint/run bound forces correction earlier than final b runs.")
        summary["completed_seeds"] += 1
        if summary["completed_seeds"] % 64 == 0:
            save_progress()
            print(json.dumps({"seeds": summary["completed_seeds"], "prefixes": summary["prefixes_diagnosed"], "retained": summary["one_bit_retained_prefixes"]}), flush=True)
    else:
        summary["status"] = "completed"

    requests = [
        request(28, 5, "exact-aligned-sharpness", "One-bit retained equality for the one-run convex potential.", [5, 3]),
        request(11750041759, 485, "published-onyx-control", "Published weak-alignment actual path; inspect suffix bound without selecting for retention.", [485, 306]),
        request(1, 2, "excluded-trivial-closure-guard", "Positive-path theorem covers repeats/closure; survival guard excludes this from LR03.", [2, 1]),
    ]
    for k in (2, 3, 5, 8, 13, 21):
        requests.append(request(2 ** k * (2 ** k - 1), 2 * k, "one-run-fixed-ratio-k" + str(k), "Sharp local exponent with elementary raw-alignment decay.", [2 * k, k]))
        n = (3 ** k).bit_length()
        requests.append(request(2 ** (n - k) * (2 ** k - 1), n, "one-run-minimal-contraction-k" + str(k), "Native same-tail control at closest contracting length; no asymptotic retained-band claim.", [n, k]))
    for k in (0, 1, 2, 4, 8, 12):
        requests.append(request(5 * 2 ** k, k + 2, "lifted-fixed-source-k" + str(k), "Observed lift survives; least representative enters trivial cycle. Preserve both.", [k + 2, 1]))
    requests.extend(item[1] for _, item in sorted(selected.items()))
    if len(requests) > 64:
        raise RuntimeError("Witness ceiling exceeded.")
    analyses = []
    with (HERE / "requests-01.jsonl").open("x") as req_out, (HERE / "witnesses-01.jsonl").open("x") as wit_out:
        for req in requests:
            req_out.write(json.dumps(req, sort_keys=True) + "\n")
            req_out.flush()
            record = evaluator.evaluate_request(req)
            wit_out.write(json.dumps(record, sort_keys=True) + "\n")
            wit_out.flush()
            analyses.append(analyze_record(record))
    (HERE / "selected-analysis.json").write_text(json.dumps(analyses, indent=2, sort_keys=True) + "\n")
    summary["official_witness_records"] = len(analyses)
    summary["selected_branches"] = {key: value[1] for key, value in sorted(selected.items())}
    summary["fixed_controls"] = 21
    summary["elapsed_seconds"] = time.monotonic() - start_time
    summary["total_output_bytes"] = sum((HERE / name).stat().st_size for name in outputs if (HERE / name).exists())
    if summary["total_output_bytes"] > 16 * 1024 * 1024:
        raise RuntimeError("Output ceiling exceeded.")
    save_progress()
    progress.close()
    print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

