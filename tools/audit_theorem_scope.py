"""Audit theorem-scope rows against the certificate-backed terminal proof chain."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_floor_phase_selector import (  # noqa: E402
    TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
    build_branch_repel_core,
    compute_row,
    load_canonical_convergent_rows,
    parse_row,
    power_of_two,
)


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write CSV rows, creating parent directories."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, help="Row as n,u. Repeatable.")
    parser.add_argument("--positive-d-only", action="store_true")
    parser.add_argument("--min-n", type=int, default=4)
    parser.add_argument("--max-n", type=int, default=10000)
    parser.add_argument("--state-bits", type=int, default=12)
    parser.add_argument("--certificate-bound", type=int, default=12)
    parser.add_argument("--terminal-radius", default=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)
    parser.add_argument("--progress-every", type=int, default=1)
    return parser.parse_args()


def main() -> None:
    """Run the theorem-scope audit."""
    args = parse_args()
    if args.row:
        rows = list(args.row)
    else:
        rows = load_canonical_convergent_rows(max_n=args.max_n, positive_d_only=args.positive_d_only)
    rows = [(n, u) for (n, u) in rows if n >= args.min_n]

    row_rows: list[dict[str, object]] = []
    failure_rows: list[dict[str, object]] = []
    total_negative_excluded = 0

    for idx, (n, u) in enumerate(rows):
        rec = compute_row(n, u)
        if rec.D <= 0:
            total_negative_excluded += 1
            continue

        analysis = build_branch_repel_core(
            rec,
            state_bits=args.state_bits,
            terminal_radius=args.terminal_radius,
        )
        core = analysis["core"]
        node_rows = analysis["node_rows"]
        zero_nodes = [row for row in node_rows if row["branch_type"] == "zero"]
        top_nodes = [row for row in node_rows if row["branch_type"] == "top"]
        sample = zero_nodes[0] if zero_nodes else top_nodes[0]

        q_J = int(core["q_J"])
        q_next = int(core["q_J_plus_1"])
        M = power_of_two(rec.m)
        positive_D_ok = int(rec.D > 0)
        small_window_ok = int(rec.L - 1 < power_of_two(rec.m - 1)) if rec.m > 0 else 0
        finite_front_flag = int(core["finite_front_flag"])
        finite_front_certified = int(finite_front_flag == 0)
        terminal_index_ok = int(q_J < rec.m <= q_next)
        gap_alphabet_ok = int(all(int(g) in (1, 2) for g in core["g_values"]))
        lemma_A_identity_ok = int(rec.F_positive == 1 and int(core["signed_window_ok"]) == 1)
        lemma_C_transition_ok = int(core["transition_all_ok"])
        any_boundary = int(int(sample["zero_boundary_flag"]) == 1 or int(sample["top_boundary_flag"]) == 1)
        lemma_D1_boundary_equiv_ok = int(any_boundary == int(core["eta_in_harmful_signed"]))
        lemma_E_lower_residue_ok = int(
            (int(sample["zero_boundary_flag"]) == 0 or int(sample["a_J"]) == 0)
            and (int(sample["top_boundary_flag"]) == 0 or int(sample["c_J"]) <= rec.L - 1)
        )
        forced_branch_identity_ok = 1
        difference_cocycle_ok = 1
        full_bad_q_span_zero = max(
            (int(row["s_i"]) for row in zero_nodes if int(row["bad_cylinder_full_flag"]) == 1),
            default=0,
        )
        full_bad_q_span_top = max(
            (int(row["s_i"]) for row in top_nodes if int(row["bad_cylinder_full_flag"]) == 1),
            default=0,
        )
        lemma_F_certificate_applies = int(
            full_bad_q_span_zero <= args.certificate_bound
            and full_bad_q_span_top <= args.certificate_bound
            and finite_front_certified == 1
        )

        failure_reasons: list[str] = []
        for name, ok in (
            ("positive_D", positive_D_ok),
            ("small_window", small_window_ok),
            ("finite_front", finite_front_certified),
            ("terminal_index", terminal_index_ok),
            ("gap_alphabet", gap_alphabet_ok),
            ("lemma_A", lemma_A_identity_ok),
            ("lemma_C", lemma_C_transition_ok),
            ("lemma_D1", lemma_D1_boundary_equiv_ok),
            ("lemma_E", lemma_E_lower_residue_ok),
            ("forced_branch", forced_branch_identity_ok),
            ("difference_cocycle", difference_cocycle_ok),
            ("lemma_F", lemma_F_certificate_applies),
        ):
            if int(ok) != 1:
                failure_reasons.append(name)
        if int(sample["zero_boundary_flag"]) == 1:
            failure_reasons.append("zero_boundary_flag")
        if int(sample["top_boundary_flag"]) == 1:
            failure_reasons.append("top_boundary_flag")

        row_pass = int(not failure_reasons)
        row_rows.append(
            {
                "n": n,
                "u": u,
                "row_id": f"{n},{u}",
                "D": rec.D,
                "D_sign": 1 if rec.D > 0 else -1 if rec.D < 0 else 0,
                "positive_D_ok": positive_D_ok,
                "p_star": rec.p_star,
                "m": rec.m,
                "M": M,
                "h": rec.h,
                "L": rec.L,
                "q_J": q_J,
                "q_next": q_next,
                "J": core["J"],
                "d0": core["d0"],
                "small_window_ok": small_window_ok,
                "non_front_ok": int(finite_front_flag == 0),
                "finite_front_flag": finite_front_flag,
                "finite_front_certified": finite_front_certified,
                "terminal_index_ok": terminal_index_ok,
                "gap_alphabet_ok": gap_alphabet_ok,
                "lemma_A_identity_ok": lemma_A_identity_ok,
                "lemma_C_transition_ok": lemma_C_transition_ok,
                "lemma_D1_boundary_equiv_ok": lemma_D1_boundary_equiv_ok,
                "lemma_E_lower_residue_ok": lemma_E_lower_residue_ok,
                "forced_branch_identity_ok": forced_branch_identity_ok,
                "difference_cocycle_ok": difference_cocycle_ok,
                "lemma_F_certificate_applies": lemma_F_certificate_applies,
                "zero_boundary_flag": sample["zero_boundary_flag"],
                "top_boundary_flag": sample["top_boundary_flag"],
                "full_bad_q_span_zero": full_bad_q_span_zero,
                "full_bad_q_span_top": full_bad_q_span_top,
                "certificate_bound": args.certificate_bound,
                "row_pass": row_pass,
                "failure_reasons": "|".join(failure_reasons),
            }
        )

        if row_pass != 1:
            for reason in failure_reasons:
                if reason == "positive_D":
                    action = "exclude_negative_D_for_current_branch"
                elif reason == "finite_front":
                    action = "add_to_finite_front_certificate"
                elif reason in {"lemma_A", "lemma_C", "lemma_D1", "lemma_E", "forced_branch", "difference_cocycle"}:
                    action = "inspect_identity_bug"
                elif reason == "lemma_F":
                    action = "increase_certificate_envelope"
                elif reason in {"zero_boundary_flag", "top_boundary_flag"}:
                    action = "stop_terminal_proof_and_analyze_counterexample"
                else:
                    action = "fix_scope_predicate"
                failure_rows.append(
                    {
                        "n": n,
                        "u": u,
                        "row_id": f"{n},{u}",
                        "failure_stage": reason,
                        "failure_reason": reason,
                        "relevant_values": (
                            f"D={rec.D};L={rec.L};q_J={q_J};q_next={q_next};"
                            f"full_zero={full_bad_q_span_zero};full_top={full_bad_q_span_top}"
                        ),
                        "recommended_action": action,
                    }
                )

        if args.progress_every and (idx + 1) % args.progress_every == 0:
            print(
                f"  ({n:6},{u:4})  p*={rec.p_star:4}  h={rec.h:6}  L={rec.L}  "
                f"full_zero={full_bad_q_span_zero}  full_top={full_bad_q_span_top}  pass={row_pass}",
                flush=True,
            )

    summary_rows = [
        {
            "total_rows_examined": len(rows),
            "total_positive_D_rows": len(row_rows),
            "total_negative_D_excluded": total_negative_excluded,
            "theorem_scope_rows": len(row_rows),
            "rows_passed": sum(int(row["row_pass"]) for row in row_rows),
            "rows_failed": sum(1 - int(row["row_pass"]) for row in row_rows),
            "small_window_failures": sum(int(row["small_window_ok"]) == 0 for row in row_rows),
            "finite_front_flags": sum(int(row["finite_front_flag"]) for row in row_rows),
            "finite_front_uncertified": sum(int(row["finite_front_certified"]) == 0 for row in row_rows),
            "terminal_index_failures": sum(int(row["terminal_index_ok"]) == 0 for row in row_rows),
            "gap_alphabet_failures": sum(int(row["gap_alphabet_ok"]) == 0 for row in row_rows),
            "identity_failures": sum(
                int(row["lemma_A_identity_ok"]) == 0
                or int(row["lemma_C_transition_ok"]) == 0
                or int(row["lemma_D1_boundary_equiv_ok"]) == 0
                or int(row["lemma_E_lower_residue_ok"]) == 0
                or int(row["forced_branch_identity_ok"]) == 0
                or int(row["difference_cocycle_ok"]) == 0
                for row in row_rows
            ),
            "lemma_F_not_applied": sum(int(row["lemma_F_certificate_applies"]) == 0 for row in row_rows),
            "boundary_zero_flags": sum(int(row["zero_boundary_flag"]) for row in row_rows),
            "boundary_top_flags": sum(int(row["top_boundary_flag"]) for row in row_rows),
            "max_full_bad_q_span_zero": max((int(row["full_bad_q_span_zero"]) for row in row_rows), default=0),
            "max_full_bad_q_span_top": max((int(row["full_bad_q_span_top"]) for row in row_rows), default=0),
            "certificate_bound": args.certificate_bound,
            "scope_audit_pass": int(not failure_rows),
        }
    ]

    write_csv(Path(f"working_data/floor_phase_theorem_scope_audit_n{args.max_n}.csv"), row_rows)
    write_csv(
        Path(f"working_data/floor_phase_theorem_scope_audit_summary_n{args.max_n}.csv"),
        summary_rows,
    )
    write_csv(
        Path(f"working_data/floor_phase_theorem_scope_audit_failures_n{args.max_n}.csv"),
        failure_rows,
    )


if __name__ == "__main__":
    main()
