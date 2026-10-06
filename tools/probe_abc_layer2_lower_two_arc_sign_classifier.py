"""Classify lower two-arc sign and source-support domination after L2-F26."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import fraction_text, parse_fraction_text
from tools.probe_abc_layer2_reflected_ab_boundary import (
    local_bits,
)
from tools.probe_abc_layer2_reflected_two_arc_kernel import (
    flip_weight,
    in_forward_open_closed,
    interval_product,
    prefix_ones,
    shifted_word,
)
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton

DEFAULT_INPUTS = (
    "working_data/abc_layer2/word_perturbation_obstruction_lower_to_7205_h64_20260704_rows.csv,"
    "working_data/abc_layer2/word_perturbation_obstruction_cross_parent_1054_h64_20260704_rows.csv"
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/lower_two_arc_sign_classifier_20260706")


def read_rows(paths: tuple[Path, ...]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                row["source_file"] = path.name
                rows.append(row)
    return rows


def write_rows(path: Path, rows: list[dict[str, object]], *, fieldnames: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        if not rows and fieldnames is None:
            return
        writer = csv.DictWriter(handle, fieldnames=fieldnames or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def sign_text(value: Fraction) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


def next_record_index(phases: tuple[int, ...], phase: int, n: int) -> int:
    return min(range(len(phases)), key=lambda idx: ((phases[idx] - phase) % n, idx))


def classify_anchor(bits: tuple[int, ...], *, p: int, q_h: int) -> tuple[dict[str, object], int | None]:
    records = transition_skeleton(bits)
    phases = tuple(int(record["phase"]) for record in records)
    phase_to_index = {phase: index for index, phase in enumerate(phases)}
    if q_h not in phase_to_index:
        return {
            "q_h_is_AtoB": 0,
            "i_h": "",
            "p_is_AtoB": int(p in phase_to_index),
            "p_plus": "",
            "p_plus_offset": "",
            "anchor_class": "q_h_not_AtoB",
            "local_bits_at_p": local_bits(bits, p, radius=2),
            "local_bits_at_p_plus": "",
        }, None
    i_h = phase_to_index[q_h]
    p_is_atob = p in phase_to_index
    p_plus_index = phase_to_index[p] if p_is_atob else next_record_index(phases, p, len(bits))
    p_plus = phases[p_plus_index]
    return {
        "q_h_is_AtoB": 1,
        "i_h": i_h,
        "p_is_AtoB": int(p_is_atob),
        "p_plus": p_plus,
        "p_plus_offset": (p_plus - p) % len(bits),
        "anchor_class": "direct_AtoB_anchor" if p_is_atob else "next_AtoB_local_correction",
        "local_bits_at_p": local_bits(bits, p, radius=2),
        "local_bits_at_p_plus": local_bits(bits, p_plus, radius=2),
    }, i_h


def classify(source_rows: list[dict[str, str]]) -> list[dict[str, object]]:  # noqa: C901
    sys.set_int_max_str_digits(0)
    word_cache: dict[tuple[int, int], tuple[int, ...]] = {}
    out: list[dict[str, object]] = []
    total = len(source_rows)
    last_heartbeat = time.monotonic()
    for idx, source in enumerate(source_rows, start=1):
        n = int(source["n"])
        u = int(source["u"])
        baseline_u = int(source["baseline_u"])
        delta = int(source["Delta"])
        parent_p = int(source["parent_P"])
        parent_q = int(source["parent_Q"])
        h = int(source["h"])
        p = int(source["p"])
        b = int(source["b"])
        s_h = int(source["rDelta"])
        q_h = s_h

        baseline_word = word_cache.setdefault((n, baseline_u), uniform_ab_parity_vector(n, baseline_u))
        defect_word = word_cache.setdefault((n, u), uniform_ab_parity_vector(n, u))
        baseline_bits = shifted_word(baseline_word, shift=b)
        defect_bits = shifted_word(defect_word, shift=b)
        defect_prefix = prefix_ones(defect_bits)

        mu_delta = parse_fraction_text(source["mu_delta"])
        a_delta = Fraction(3 ** (u - delta), 1 << n)
        a_word = Fraction(3**u, 1 << n)
        r_2_to_s = interval_product(defect_prefix, n=n, start=2, stop=s_h)
        b_h = mu_delta * r_2_to_s
        c_i = 1 - b_h
        c_ii = a_delta / r_2_to_s - mu_delta
        lower_sign = a_delta < b_h

        m_plus = Fraction(0)
        m_minus = Fraction(0)
        support_count = 0
        positive_support = 0
        negative_support = 0
        zero_support = 0
        arc_i_support = 0
        arc_ii_support = 0

        if not lower_sign:
            for k, (old_bit, new_bit) in enumerate(zip(baseline_bits, defect_bits, strict=True)):
                now = time.monotonic()
                if now - last_heartbeat >= 5:
                    print(f"[heartbeat] row={idx}/{total} n={n} h={h} k={k}/{n}", flush=True)
                    last_heartbeat = now
                if old_bit == new_bit:
                    continue
                support_count += 1
                weight = flip_weight(defect_prefix=defect_prefix, n=n, index=k)
                forcing = Fraction(new_bit - old_bit, 1) * weight
                phase = (k + 1) % n
                if in_forward_open_closed(start=2, stop=s_h, phase=phase, n=n):
                    arc_i_support += 1
                    kernel = interval_product(defect_prefix, n=n, start=phase, stop=2) * c_i
                else:
                    arc_ii_support += 1
                    kernel = interval_product(defect_prefix, n=n, start=phase, stop=s_h) * c_ii
                contribution = kernel * forcing
                if contribution > 0:
                    positive_support += 1
                    m_plus += contribution
                elif contribution < 0:
                    negative_support += 1
                    m_minus -= contribution
                else:
                    zero_support += 1

        m_net = m_plus - m_minus
        if lower_sign:
            anchor_info = {
                "q_h_is_AtoB": "",
                "i_h": "",
                "p_is_AtoB": "",
                "p_plus": "",
                "p_plus_offset": "",
                "anchor_class": "not_classified_lower_sign_success",
                "local_bits_at_p": "",
                "local_bits_at_p_plus": "",
            }
            contact = "not_classified_lower_sign_success"
        else:
            anchor_info, _ = classify_anchor(defect_bits, p=p, q_h=q_h)
            contact = ""
            if anchor_info["i_h"] != "":
                m = len(transition_skeleton(defect_bits))
                contact = "terminal" if int(anchor_info["i_h"]) == m - 1 else "nonterminal"

        row = {
            "source_file": source["source_file"],
            "n": n,
            "u": u,
            "baseline_u": baseline_u,
            "parent_P": parent_p,
            "parent_Q": parent_q,
            "Delta": source["Delta"],
            "h": h,
            "p": p,
            "b": b,
            "s_h": s_h,
            "q_h": q_h,
            "q_h_eq_rDelta": int(q_h == s_h),
            "A_Delta": fraction_text(a_delta),
            "A_word": fraction_text(a_word),
            "B_h": fraction_text(b_h),
            "B_h_lt_1": int(b_h < 1),
            "A_Delta_lt_B_h": int(lower_sign),
            "C_I_sign": sign_text(c_i),
            "C_II_sign": sign_text(c_ii),
            "support_count": support_count,
            "positive_support_count": positive_support,
            "negative_support_count": negative_support,
            "zero_support_count": zero_support,
            "arc_I_support_count": arc_i_support,
            "arc_II_support_count": arc_ii_support,
            "M_plus": fraction_text(m_plus),
            "M_minus": fraction_text(m_minus),
            "M_net": fraction_text(m_net),
            "M_net_positive": int(m_net > 0),
            "remaining_obstruction": (
                "scalar_lower_sign_proof"
                if lower_sign
                else ("source_mass_domination_positive" if m_net > 0 else "source_mass_domination_failure")
            ),
            "contact_status": contact,
            **anchor_info,
        }
        out.append(row)
        if idx % 5 == 0:
            print(f"[progress] {idx}/{total} row=({n},{u}) h={h}", flush=True)
            last_heartbeat = time.monotonic()
    return out


def summary(rows: list[dict[str, object]], prefix: Path) -> str:
    total = len(rows)
    lower_ok = sum(int(row["A_Delta_lt_B_h"]) for row in rows)
    lower_fail = total - lower_ok
    fail_rows = [row for row in rows if not int(row["A_Delta_lt_B_h"])]
    fail_net_pos = sum(int(row["M_net_positive"]) for row in fail_rows)
    obstruction = Counter(str(row["remaining_obstruction"]) for row in rows)
    anchor_fail = Counter(str(row["anchor_class"]) for row in fail_rows)
    contact_fail = Counter(str(row["contact_status"]) for row in fail_rows)
    q_fail = Counter(str(row["q_h_eq_rDelta"]) for row in fail_rows)
    offsets = Counter(str(row["p_plus_offset"]) for row in fail_rows)
    if lower_fail == 0:
        interpretation = (
            "`A_Delta < B_h` holds on every sampled row. The remaining lower-sign task is "
            "therefore a scalar product inequality proof, not a finite exception table or "
            "source-mass domination branch on these panels."
        )
    elif fail_net_pos == lower_fail:
        interpretation = (
            "`A_Delta < B_h` fails in this panel, but every failure has `M_net > 0`; "
            "the fallback target is source-support domination."
        )
    else:
        interpretation = (
            "`A_Delta < B_h` fails and the signed source-support net is not uniformly "
            "positive; remaining cases need a finer exception or mass-domination analysis."
        )
    lines = [
        "# Lower Two-Arc Sign Classifier",
        "",
        f"Rows: [{prefix.name}_rows.csv]({prefix.name}_rows.csv)",
        f"Failures: [{prefix.name}_lower_sign_failures.csv]({prefix.name}_lower_sign_failures.csv)",
        f"Summary: [{prefix.name}_summary.md]({prefix.name}_summary.md)",
        f"Log: [{prefix.name}.log]({prefix.name}.log)",
        "",
        f"- samples: `{total}`",
        f"- B_h < 1: `{sum(int(row['B_h_lt_1']) for row in rows)}/{total}`",
        f"- A_Delta < B_h: `{lower_ok}/{total}`",
        f"- lower-sign failures: `{lower_fail}`",
        f"- failures with M_net > 0: `{fail_net_pos}/{lower_fail}`",
        f"- obstruction classes: `{dict(sorted(obstruction.items()))}`",
        f"- failure anchor classes: `{dict(sorted(anchor_fail.items()))}`",
        f"- failure contact classes: `{dict(sorted(contact_fail.items()))}`",
        f"- failure q_h==rDelta: `{dict(sorted(q_fail.items()))}`",
        f"- failure p_plus offsets: `{dict(sorted(offsets.items(), key=lambda kv: kv[0]))}`",
        "",
        f"Interpretation: {interpretation}",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", default=DEFAULT_INPUTS)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    args = parser.parse_args()
    paths = tuple(Path(item) for item in args.inputs.split(",") if item)
    print(f"[start] inputs={len(paths)}", flush=True)
    source_rows = read_rows(paths)
    print(f"[source] rows={len(source_rows)}", flush=True)
    rows = classify(source_rows)
    rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))
    failures = [row for row in rows if not int(row["A_Delta_lt_B_h"])]
    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    failures_csv = args.output_prefix.parent / f"{args.output_prefix.name}_lower_sign_failures.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_rows(rows_csv, rows)
    write_rows(failures_csv, failures, fieldnames=list(rows[0]) if rows else None)
    summary_md.write_text(summary(rows, args.output_prefix))
    print(f"[done] rows={rows_csv}", flush=True)
    print(f"[done] failures={failures_csv} count={len(failures)}", flush=True)
    print(f"[done] summary={summary_md}", flush=True)


if __name__ == "__main__":
    main()
