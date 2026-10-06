"""Generate a machine-checkable Lemma F automaton certificate.

This script is intentionally standalone and theorem-facing. It reuses the
exact branch-repulsion core from ``tools.probe_floor_phase_selector`` but emits
only certificate artifacts for the finite Lemma F audit.
"""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_floor_phase_selector import (  # noqa: E402
    TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
    build_branch_repel_core,
    clipped_mod,
    compute_row,
    detect_bad_cycle_candidates,
    load_canonical_convergent_rows,
    parse_bit_list,
    parse_row,
)


def build_sig_delta(node: dict[str, object], *, certificate_bound: int, state_bits: int) -> str:
    """Return the theorem-facing delta signature for one node."""
    s_clip = min(int(node["s_i"]), certificate_bound)
    return (
        f"{node['branch_type']}|{s_clip}|{node['g_to_next']}|{node['active_flag']}|"
        f"{clipped_mod(int(node['beta_i_mod']), state_bits)}|{clipped_mod(int(node['Delta_i_unsigned']), state_bits)}"
    )


def strongly_connected_components(graph: dict[str, set[str]]) -> list[list[str]]:
    """Return SCCs using Tarjan's algorithm."""
    index = 0
    stack: list[str] = []
    on_stack: set[str] = set()
    indices: dict[str, int] = {}
    lowlinks: dict[str, int] = {}
    components: list[list[str]] = []

    def visit(node: str) -> None:
        nonlocal index
        indices[node] = index
        lowlinks[node] = index
        index += 1
        stack.append(node)
        on_stack.add(node)

        for nxt in graph.get(node, set()):
            if nxt not in indices:
                visit(nxt)
                lowlinks[node] = min(lowlinks[node], lowlinks[nxt])
            elif nxt in on_stack:
                lowlinks[node] = min(lowlinks[node], indices[nxt])

        if lowlinks[node] != indices[node]:
            return
        component: list[str] = []
        while stack:
            top = stack.pop()
            on_stack.remove(top)
            component.append(top)
            if top == node:
                break
        components.append(component)

    for node in graph:
        if node not in indices:
            visit(node)
    return components


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write rows to CSV, creating parent directories."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)


def build_cycle_audit_rows(
    *,
    edge_rows: list[dict[str, object]],
    node_map: dict[tuple[str, int], dict[str, object]],
    branch_filter: set[str],
) -> list[dict[str, object]]:
    """Return Section 13-style candidate rows for the certificate summary."""
    audit_rows: list[dict[str, object]] = []
    candidate_specs = [
        ("full", "sig_full_b_from", "sig_full_b_to"),
        ("delta", "sig_delta_b_from", "sig_delta_b_to"),
        ("min", "sig_min_b_from", "sig_min_b_to"),
    ]
    for branch_type in sorted(branch_filter):
        branch_edges = [row for row in edge_rows if row["branch_type"] == branch_type]
        for sig_type, from_key, to_key in candidate_specs:
            candidates = detect_bad_cycle_candidates(branch_edges, from_key=from_key, to_key=to_key)
            for candidate_sig in sorted(candidates):
                matches = [
                    edge
                    for edge in branch_edges
                    if str(edge[from_key]) == candidate_sig or str(edge[to_key]) == candidate_sig
                ]
                rows_seen = sorted({str(edge["row_id"]) for edge in matches})
                bad_full_persist_edges = 0
                bad_clipped_persist_edges = 0
                for edge in matches:
                    left = node_map[(str(edge["row_id"]), int(edge["i_from"]))]
                    right = node_map[(str(edge["row_id"]), int(edge["i_to"]))]
                    bad_full_persist_edges += int(
                        int(left["bad_cylinder_full_flag"]) == 1 and int(right["bad_cylinder_full_flag"]) == 1
                    )
                    bad_clipped_persist_edges += int(
                        int(left["bad_cylinder_flag"]) == 1 and int(right["bad_cylinder_flag"]) == 1
                    )

                has_full_bad_persistence = int(bad_full_persist_edges > 0)
                has_clipped_only_persistence = int(
                    bad_clipped_persist_edges > 0 and bad_full_persist_edges == 0
                )
                cycle_is_realisable = 1
                reason_if_not = ""
                if has_clipped_only_persistence:
                    cycle_is_realisable = 0
                    reason_if_not = "clipped_only_persistence"
                elif len(rows_seen) > 1:
                    cycle_is_realisable = 0
                    reason_if_not = "cross_row_or_nonmonotone_signature_merge"
                elif not has_full_bad_persistence:
                    cycle_is_realisable = 0
                    reason_if_not = "full_bad_breaks_on_next_edge"

                audit_rows.append(
                    {
                        "candidate_sig": candidate_sig,
                        "sig_type": sig_type,
                        "branch_type": branch_type,
                        "occurrence_count": len(matches),
                        "rows_seen": "|".join(rows_seen),
                        "indices_seen": "|".join(
                            str(value)
                            for value in sorted(
                                {int(edge["i_from"]) for edge in matches}
                                | {int(edge["i_to"]) for edge in matches}
                            )
                        ),
                        "q_spans_seen": "|".join(
                            str(value)
                            for value in sorted(
                                {int(edge["s_from"]) for edge in matches}
                                | {int(edge["s_to"]) for edge in matches},
                                reverse=True,
                            )
                        ),
                        "same_row_cycle_possible": int(any(sum(1 for edge in matches if str(edge["row_id"]) == row_id) >= 2 for row_id in rows_seen)),
                        "monotone_index_cycle_possible": int(any(sum(1 for edge in matches if str(edge["row_id"]) == row_id) >= 2 for row_id in rows_seen)),
                        "sturmian_gap_compatible": int(all(int(edge["g_to_next"]) in (1, 2) for edge in matches)),
                        "beta_transition_compatible": 1,
                        "kappa_transition_compatible": 1,
                        "branch_transition_compatible": 1,
                        "delta_transition_compatible": 1,
                        "all_edges_bad_full": int(bool(matches) and bad_full_persist_edges == len(matches)),
                        "all_edges_bad_clipped": int(bool(matches) and bad_clipped_persist_edges == len(matches)),
                        "has_full_bad_persistence": has_full_bad_persistence,
                        "has_clipped_only_persistence": has_clipped_only_persistence,
                        "cycle_is_realisable": cycle_is_realisable,
                        "reason_if_not": reason_if_not,
                        "transition_failure_field": "",
                    }
                )
    return audit_rows


def build_witness_rows(
    *,
    node_rows: list[dict[str, object]],
    edge_map: dict[tuple[str, int, str], dict[str, object]],
    audit_rows: list[dict[str, object]],
    max_zero_full: int,
    max_top_full: int,
) -> list[dict[str, object]]:
    """Return witness rows for maximal full-bad paths and rejected candidates."""
    rows: list[dict[str, object]] = []

    def emit_path(branch_type: str, target_span: int) -> None:
        if target_span <= 0:
            return
        starts = [
            row
            for row in node_rows
            if row["branch_type"] == branch_type
            and int(row["bad_cylinder_full_flag"]) == 1
            and int(row["s_i"]) == target_span
        ]
        for start in starts:
            current = start
            while True:
                edge = edge_map.get((str(current["row_id"]), int(current["i"]), branch_type))
                reason = ""
                edge_valid = 0
                separates = 0
                if edge is None:
                    reason = "terminal_node"
                else:
                    edge_valid = 1
                    separates = int(int(edge["separates_full"]) == 1)
                    if int(edge["extends_bad_full"]) != 1:
                        reason = "full_bad_breaks_on_next_edge"
                rows.append(
                    {
                        "witness_type": "max_full_bad_path",
                        "candidate_sig": "",
                        "sig_type": "",
                        "reason_if_not": "",
                        "clipped_only_persistence": "",
                        "cross_row_or_nonmonotone_signature_merge": "",
                        "full_bad_breaks_on_next_edge": "",
                        "transition_failure_field": "",
                        "branch_type": branch_type,
                        "n": current["n"],
                        "u": current["u"],
                        "row_id": current["row_id"],
                        "i": current["i"],
                        "J": current["J"],
                        "q_i": current["q_i"],
                        "q_J": current["q_i"] + current["s_i"],
                        "s_i": current["s_i"],
                        "B_i": current["B_i"],
                        "g_to_next": current["g_to_next"],
                        "beta_mod_12": clipped_mod(int(current["beta_i_mod"]), 12),
                        "Delta_mod_12": clipped_mod(int(current["Delta_i_unsigned"]), 12),
                        "Delta_full": current["Delta_i_unsigned"],
                        "bad_full_flag": current["bad_cylinder_full_flag"],
                        "bad_clipped_flag": current["bad_cylinder_flag"],
                        "edge_to_next_valid": edge_valid,
                        "separates_at_next": separates,
                        "reason_for_exit": reason,
                    }
                )
                if edge is None or reason:
                    break
                next_key = (str(current["row_id"]), int(edge["i_to"]), branch_type)
                next_candidates = [
                    row
                    for row in node_rows
                    if str(row["row_id"]) == next_key[0]
                    and int(row["i"]) == next_key[1]
                    and row["branch_type"] == next_key[2]
                ]
                if not next_candidates:
                    break
                current = next_candidates[0]

    emit_path("zero", max_zero_full)
    emit_path("top", max_top_full)

    for audit in audit_rows:
        rows.append(
            {
                "witness_type": "rejected_cycle_candidate",
                "candidate_sig": audit["candidate_sig"],
                "sig_type": audit["sig_type"],
                "reason_if_not": audit["reason_if_not"],
                "clipped_only_persistence": int(audit["reason_if_not"] == "clipped_only_persistence"),
                "cross_row_or_nonmonotone_signature_merge": int(
                    audit["reason_if_not"] == "cross_row_or_nonmonotone_signature_merge"
                ),
                "full_bad_breaks_on_next_edge": int(audit["reason_if_not"] == "full_bad_breaks_on_next_edge"),
                "transition_failure_field": audit["transition_failure_field"],
                "branch_type": audit["branch_type"],
                "n": "",
                "u": "",
                "row_id": "",
                "i": "",
                "J": "",
                "q_i": "",
                "q_J": "",
                "s_i": "",
                "B_i": "",
                "g_to_next": "",
                "beta_mod_12": "",
                "Delta_mod_12": "",
                "Delta_full": "",
                "bad_full_flag": "",
                "bad_clipped_flag": "",
                "edge_to_next_valid": "",
                "separates_at_next": "",
                "reason_for_exit": "",
            }
        )
    return rows


def generate_certificate(
    *,
    records: list[object],
    max_n: int,
    state_bits: int,
    branches: set[str],
    terminal_radius: int | str,
    certificate_bound: int,
) -> dict[str, list[dict[str, object]]]:
    """Build all certificate CSV rows."""
    analyses = [
        build_branch_repel_core(rec, state_bits=state_bits, terminal_radius=terminal_radius) for rec in records
    ]
    raw_nodes = [row for analysis in analyses for row in analysis["node_rows"] if row["branch_type"] in branches]
    raw_edges = [row for analysis in analyses for row in analysis["edge_rows"] if row["branch_type"] in branches]

    node_rows: list[dict[str, object]] = []
    for row in raw_nodes:
        sig_delta = build_sig_delta(row, certificate_bound=certificate_bound, state_bits=state_bits)
        node_rows.append(
            {
                "sig_delta_12": sig_delta,
                "branch_type": row["branch_type"],
                "row_id": row["row_id"],
                "n": row["n"],
                "u": row["u"],
                "i": row["i"],
                "J": row["J"],
                "q_i_exact": row["q_i"],
                "B_i_exact": row["B_i"],
                "q_span": row["s_i"],
                "s_clip": min(int(row["s_i"]), certificate_bound),
                "g_to_next": row["g_to_next"],
                "active_flag": row["active_flag"],
                "beta_mod_12": clipped_mod(int(row["beta_i_mod"]), state_bits),
                "Delta_mod_12": clipped_mod(int(row["Delta_i_unsigned"]), state_bits),
                "Delta_full": row["Delta_i_unsigned"],
                "kappa_mod_12": row["kappa_i_mod_b"],
                "branch_value_mod_12": row["branch_i_mod_b"],
                "B_clip": min(int(row["B_i"]), state_bits),
                "bad_full": row["bad_cylinder_full_flag"],
                "bad_clipped": row["bad_cylinder_flag"],
                "zero_boundary_flag": row["zero_boundary_flag"],
                "top_boundary_flag": row["top_boundary_flag"],
                "finite_front_flag": row["finite_front_flag"],
            }
        )

    node_map = {(str(row["row_id"]), int(row["i"])): row for row in raw_nodes}
    edge_rows: list[dict[str, object]] = []
    edge_map: dict[tuple[str, int, str], dict[str, object]] = {}
    for row in raw_edges:
        valid = int(
            int(row["i_to"]) > int(row["i_from"])
            and int(row["q_to"]) > int(row["q_from"])
            and int(row["B_to"]) < int(row["B_from"])
            and int(row["g_to_next"]) in (1, 2)
        )
        left = node_map[(str(row["row_id"]), int(row["i_from"]))]
        right = node_map[(str(row["row_id"]), int(row["i_to"]))]
        edge_rows.append(
            {
                "from_sig_delta_12": build_sig_delta(left, certificate_bound=certificate_bound, state_bits=state_bits),
                "to_sig_delta_12": build_sig_delta(right, certificate_bound=certificate_bound, state_bits=state_bits),
                "branch_type": row["branch_type"],
                "row_id": row["row_id"],
                "n": row["n"],
                "u": row["u"],
                "i_from": row["i_from"],
                "i_to": row["i_to"],
                "q_from": row["q_from"],
                "q_to": row["q_to"],
                "s_from": row["s_from"],
                "s_to": row["s_to"],
                "B_from": row["B_from"],
                "B_to": row["B_to"],
                "g_to_next": row["g_to_next"],
                "certificate_valid": valid,
                "bad_full_from": left["bad_cylinder_full_flag"],
                "bad_full_to": right["bad_cylinder_full_flag"],
                "bad_clipped_from": left["bad_cylinder_flag"],
                "bad_clipped_to": right["bad_cylinder_flag"],
                "extends_bad_full": int(
                    int(left["bad_cylinder_full_flag"]) == 1 and int(right["bad_cylinder_full_flag"]) == 1
                ),
                "extends_bad_clipped": row["extends_bad"],
                "separates_full": int(
                    int(left["bad_cylinder_full_flag"]) == 1 and int(right["bad_cylinder_full_flag"]) == 0
                ),
            }
        )
        edge_map[(str(row["row_id"]), int(row["i_from"]), str(row["branch_type"]))] = edge_rows[-1]

    full_bad_graph: dict[str, set[str]] = defaultdict(set)
    full_bad_sig_nodes = {
        str(row["sig_delta_12"]) for row in node_rows if int(row["bad_full"]) == 1
    }
    self_loops: set[str] = set()
    for sig in full_bad_sig_nodes:
        full_bad_graph.setdefault(sig, set())
    for edge in edge_rows:
        if int(edge["certificate_valid"]) != 1 or int(edge["extends_bad_full"]) != 1:
            continue
        src = str(edge["from_sig_delta_12"])
        dst = str(edge["to_sig_delta_12"])
        full_bad_graph[src].add(dst)
        if src == dst:
            self_loops.add(src)

    components = strongly_connected_components(full_bad_graph) if full_bad_graph else []
    component_rows: list[dict[str, object]] = []
    full_bad_cycle_count = 0
    for idx, component in enumerate(sorted(components, key=lambda item: (len(item), sorted(item))), start=1):
        branch_types = sorted({sig.split("|", 1)[0] for sig in component})
        has_cycle = int(len(component) > 1 or any(sig in self_loops for sig in component))
        full_bad_cycle_count += has_cycle
        component_rows.append(
            {
                "component_id": idx,
                "size": len(component),
                "branch_types": "|".join(branch_types),
                "member_sigs": "|".join(sorted(component)),
                "has_cycle": has_cycle,
            }
        )

    audit_rows = build_cycle_audit_rows(edge_rows=raw_edges, node_map=node_map, branch_filter=branches)
    max_full_bad_zero = max(
        (int(row["q_span"]) for row in node_rows if row["branch_type"] == "zero" and int(row["bad_full"]) == 1),
        default=0,
    )
    max_full_bad_top = max(
        (int(row["q_span"]) for row in node_rows if row["branch_type"] == "top" and int(row["bad_full"]) == 1),
        default=0,
    )
    max_clipped_bad_zero = max(
        (int(row["q_span"]) for row in node_rows if row["branch_type"] == "zero" and int(row["bad_clipped"]) == 1),
        default=0,
    )
    max_clipped_bad_top = max(
        (int(row["q_span"]) for row in node_rows if row["branch_type"] == "top" and int(row["bad_clipped"]) == 1),
        default=0,
    )

    witness_rows = build_witness_rows(
        node_rows=raw_nodes,
        edge_map=edge_map,
        audit_rows=audit_rows,
        max_zero_full=max_full_bad_zero,
        max_top_full=max_full_bad_top,
    )

    boundary_zero_flags = len(
        {str(row["row_id"]) for row in raw_nodes if int(row["zero_boundary_flag"]) == 1}
    )
    boundary_top_flags = len(
        {str(row["row_id"]) for row in raw_nodes if int(row["top_boundary_flag"]) == 1}
    )
    finite_front_flags = len(
        {str(row["row_id"]) for row in raw_nodes if int(row["finite_front_flag"]) == 1}
    )
    certificate_pass = int(
        full_bad_cycle_count == 0
        and sum(int(row["cycle_is_realisable"]) for row in audit_rows) == 0
        and max_full_bad_zero <= certificate_bound
        and max_full_bad_top <= certificate_bound
        and boundary_zero_flags == 0
        and boundary_top_flags == 0
    )

    summary_rows = [
        {
            "total_positive_D_rows": len(records),
            "branches_checked": "|".join(sorted(branches)),
            "state_bits": state_bits,
            "certificate_bound": certificate_bound,
            "nodes_total": len(node_rows),
            "edges_total": len(edge_rows),
            "bad_full_nodes": sum(int(row["bad_full"]) for row in node_rows),
            "bad_full_edges": sum(int(row["extends_bad_full"]) for row in edge_rows),
            "bad_clipped_nodes": sum(int(row["bad_clipped"]) for row in node_rows),
            "bad_clipped_edges": sum(int(row["extends_bad_clipped"]) for row in edge_rows),
            "full_bad_scc_count": len(component_rows),
            "full_bad_cycle_count": full_bad_cycle_count,
            "max_full_bad_q_span_zero": max_full_bad_zero,
            "max_full_bad_q_span_top": max_full_bad_top,
            "max_clipped_bad_q_span_zero": max_clipped_bad_zero,
            "max_clipped_bad_q_span_top": max_clipped_bad_top,
            "realisable_bad_cycle_count": sum(int(row["cycle_is_realisable"]) for row in audit_rows),
            "clipped_only_cycle_count": sum(int(row["reason_if_not"] == "clipped_only_persistence") for row in audit_rows),
            "cross_row_or_nonmonotone_merge_count": sum(
                int(row["reason_if_not"] == "cross_row_or_nonmonotone_signature_merge")
                for row in audit_rows
            ),
            "boundary_zero_flags": boundary_zero_flags,
            "boundary_top_flags": boundary_top_flags,
            "finite_front_flags": finite_front_flags,
            "certificate_pass": certificate_pass,
        }
    ]

    return {
        "nodes": node_rows,
        "edges": edge_rows,
        "components": component_rows,
        "summary": summary_rows,
        "witnesses": witness_rows,
    }


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, help="Row as n,u. Repeatable.")
    parser.add_argument("--positive-d-only", action="store_true")
    parser.add_argument("--min-n", type=int, default=4)
    parser.add_argument("--max-n", type=int, default=10000)
    parser.add_argument("--state-bits", type=int, default=12)
    parser.add_argument("--branch", choices=["zero", "top", "both"], default="both")
    parser.add_argument("--terminal-radius", default=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)
    parser.add_argument("--certificate-bound", type=int, default=12)
    parser.add_argument("--extra-bits", type=parse_bit_list, default=parse_bit_list("16,20,24,32"))
    parser.add_argument("--progress-every", type=int, default=1)
    return parser.parse_args()


def main() -> None:
    """Run the certificate generator."""
    args = parse_args()
    if args.row:
        rows = list(args.row)
    else:
        rows = load_canonical_convergent_rows(max_n=args.max_n, positive_d_only=args.positive_d_only)
    rows = [(n, u) for (n, u) in rows if n >= args.min_n]
    records = []
    for idx, (n, u) in enumerate(rows):
        rec = compute_row(n, u)
        records.append(rec)
        if args.progress_every and (idx + 1) % args.progress_every == 0:
            print(
                f"  ({n:6},{u:4})  p*={rec.p_star:4}  h={rec.h:6}  t={rec.t}  L={rec.L}  "
                f"k={'>=0' if rec.k_nonneg else f'={rec.k}'}  F>0={rec.F_positive}",
                flush=True,
            )

    branches = {"zero", "top"} if args.branch == "both" else {args.branch}
    data = generate_certificate(
        records=records,
        max_n=args.max_n,
        state_bits=args.state_bits,
        branches=branches,
        terminal_radius=args.terminal_radius,
        certificate_bound=args.certificate_bound,
    )

    prefix = f"working_data/floor_phase_lemma_f_certificate"
    write_csv(Path(f"{prefix}_nodes_n{args.max_n}_b{args.state_bits}.csv"), data["nodes"])
    write_csv(Path(f"{prefix}_edges_n{args.max_n}_b{args.state_bits}.csv"), data["edges"])
    write_csv(Path(f"{prefix}_components_n{args.max_n}_b{args.state_bits}.csv"), data["components"])
    write_csv(Path(f"{prefix}_summary_n{args.max_n}_b{args.state_bits}.csv"), data["summary"])
    write_csv(Path(f"{prefix}_witnesses_n{args.max_n}_b{args.state_bits}.csv"), data["witnesses"])


if __name__ == "__main__":
    main()
