"""Extract a finite descent certificate from the Lemma F symbolic automaton."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.lemma_f_symbolic_automaton import build_symbolic_automaton, tarjan_scc  # noqa: E402
from tools.probe_floor_phase_selector import compute_row, load_canonical_convergent_rows  # noqa: E402


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write CSV rows to disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)


def longest_path_ranks(graph: dict[str, set[str]]) -> dict[str, int]:
    """Return longest-path ranks on a DAG."""
    memo: dict[str, int] = {}

    def visit(node: str) -> int:
        if node in memo:
            return memo[node]
        children = graph.get(node, set())
        if not children:
            memo[node] = 0
            return 0
        value = 1 + max(visit(child) for child in children)
        memo[node] = value
        return value

    for node in graph:
        visit(node)
    return memo


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=4)
    parser.add_argument("--max-n", type=int, default=10000)
    parser.add_argument("--state-bits", type=int, default=12)
    parser.add_argument("--certificate-bound", type=int, default=12)
    parser.add_argument("--branch", choices=["zero", "top", "both"], default="both")
    parser.add_argument(
        "--terminal-language",
        choices=["beatty-observed-factors", "all-gap-words"],
        default="beatty-observed-factors",
    )
    parser.add_argument("--terminal-radius", default="auto-active-plus-12")
    parser.add_argument("--output-dir", type=Path, default=Path("working_data"))
    return parser.parse_args()


def main() -> None:  # noqa: C901
    """Run the proof extraction."""
    args = parse_args()
    terminal_radius: int | str
    if args.terminal_radius == "auto-active-plus-12":
        terminal_radius = args.terminal_radius
    else:
        terminal_radius = int(args.terminal_radius)

    rows = load_canonical_convergent_rows(max_n=args.max_n, positive_d_only=True)
    rows = [(n, u) for (n, u) in rows if n >= args.min_n]
    records = [compute_row(n, u) for (n, u) in rows]
    branches = {"zero", "top"} if args.branch == "both" else {args.branch}
    data = build_symbolic_automaton(
        records=records,
        state_bits=args.state_bits,
        certificate_bound=args.certificate_bound,
        branches=branches,
        terminal_radius=terminal_radius,
        terminal_language=args.terminal_language,
    )

    bad_graph: dict[str, set[str]] = {}
    for row in data["nodes"]:
        if int(row["bad_full_possible"]) == 1:
            bad_graph.setdefault(str(row["node_id"]), set())

    bad_edge_rows: list[dict[str, object]] = []
    self_loops: set[str] = set()
    for edge in data["edges"]:
        if int(edge["certificate_valid"]) != 1:
            continue
        if int(edge["extends_bad_full_possible"]) != 1:
            continue
        src = str(edge["from_node_id"])
        dst = str(edge["to_node_id"])
        bad_graph.setdefault(src, set()).add(dst)
        if src == dst:
            self_loops.add(src)
        bad_edge_rows.append(edge)

    components = tarjan_scc(bad_graph) if bad_graph else []
    bad_scc_rows: list[dict[str, object]] = []
    bad_cycle_count = 0
    obstructive_bad_scc_count = 0
    for idx, component in enumerate(sorted(components, key=lambda item: (len(item), sorted(item))), start=1):
        has_cycle = int(len(component) > 1 or any(node in self_loops for node in component))
        bad_cycle_count += has_cycle
        obstructive_bad_scc_count += has_cycle
        bad_scc_rows.append(
            {
                "component_id": idx,
                "size": len(component),
                "member_nodes": "|".join(sorted(component)),
                "has_cycle": has_cycle,
            }
        )

    rank_rows: list[dict[str, object]] = []
    rank_map: dict[str, int] = {}
    failure_reason = ""
    if bad_cycle_count == 0:
        rank_map = longest_path_ranks(bad_graph)
        for node_id, rank in sorted(rank_map.items()):
            rank_rows.append(
                {
                    "node_id": node_id,
                    "rank_if_bad": rank,
                }
            )
    else:
        failure_reason = "bad_scc_exists"

    proof_node_rows: list[dict[str, object]] = []
    for row in data["nodes"]:
        node_id = str(row["node_id"])
        proof_node_rows.append(
            {
                **row,
                "bad_full_symbolic_flag": row["bad_full_possible"],
                "rank_if_bad": rank_map.get(node_id, ""),
            }
        )

    proof_edge_rows: list[dict[str, object]] = []
    all_bad_edges_rank_decrease = 1
    for row in data["edges"]:
        src = str(row["from_node_id"])
        dst = str(row["to_node_id"])
        bad_edge = int(int(row["certificate_valid"]) == 1 and int(row["extends_bad_full_possible"]) == 1)
        rank_from = rank_map.get(src, "")
        rank_to = rank_map.get(dst, "")
        rank_decreases = ""
        if bad_edge:
            rank_decreases = int(rank_map[src] > rank_map[dst]) if rank_map else 0
            if rank_decreases != 1:
                all_bad_edges_rank_decrease = 0
        proof_edge_rows.append(
            {
                **row,
                "bad_edge": bad_edge,
                "rank_from": rank_from,
                "rank_to": rank_to,
                "rank_decreases": rank_decreases,
            }
        )

    max_rank = max(rank_map.values(), default=0)
    max_bad_path_q_span = data["summary"][0]["max_bad_path_q_span"]
    certificate_edge_rows = [row for row in proof_edge_rows if int(row["certificate_valid"]) == 1]
    rejected_edge_rows = [row for row in proof_edge_rows if int(row["certificate_valid"]) != 1]
    all_certificate_edges_valid = int(
        all(
            int(row["beta_transition_ok"]) == 1
            and int(row["Delta_transition_ok"]) == 1
            and int(row["terminal_language_ok"]) == 1
            and int(row["active_transition_ok"]) == 1
            for row in certificate_edge_rows
        )
    )
    certificate_pass = int(
        bad_cycle_count == 0
        and all_bad_edges_rank_decrease == 1
        and all_certificate_edges_valid == 1
        and max_rank <= args.certificate_bound
        and int(max_bad_path_q_span) <= args.certificate_bound
    )

    summary_rows = [
        {
            "min_n": args.min_n,
            "max_n": args.max_n,
            "row_source": "load_canonical_convergent_rows",
            "positive_d_only": 1,
            "input_row_count": len(rows),
            "branches": "|".join(sorted(branches)),
            "terminal_radius": args.terminal_radius,
            "terminal_language_mode": args.terminal_language,
            "state_bits": args.state_bits,
            "certificate_bound": args.certificate_bound,
            "nodes_total": len(proof_node_rows),
            "edges_total": len(proof_edge_rows),
            "certificate_edges": len(certificate_edge_rows),
            "rejected_edges": len(rejected_edge_rows),
            "symbolic_only_nodes": sum(int(row["symbolic_only"]) for row in proof_node_rows),
            "symbolic_only_edges": sum(int(row["observed_edge_count"]) == 0 for row in proof_edge_rows),
            "bad_nodes": sum(int(row["bad_full_symbolic_flag"]) for row in proof_node_rows),
            "bad_edges": sum(int(row["bad_edge"]) for row in proof_edge_rows),
            "bad_scc_count": obstructive_bad_scc_count,
            "bad_cycle_count": bad_cycle_count,
            "max_rank": max_rank,
            "max_bad_path_q_span": max_bad_path_q_span,
            "all_bad_edges_rank_decrease": all_bad_edges_rank_decrease,
            "certificate_pass": certificate_pass,
            "failure_reason": failure_reason,
        }
    ]

    certificate_json = {
        "schema_version": 2,
        "generator": "tools/extract_lemma_f_symbolic_proof.py",
        "scope": {
            "min_n": args.min_n,
            "max_n": args.max_n,
            "row_source": "load_canonical_convergent_rows",
            "positive_d_only": True,
            "input_rows": [{"n": n, "u": u} for n, u in rows],
            "branches": sorted(branches),
            "terminal_radius": args.terminal_radius,
        },
        "state_bits": args.state_bits,
        "certificate_bound": args.certificate_bound,
        "terminal_language_mode": args.terminal_language,
        "state_definition": (
            f"branch_type|s_clip|g_to_next|active_flag|beta_mod_{args.state_bits}|Delta_mod_{args.state_bits}"
        ),
        "transition_definition": {
            "beta": f"beta' = 3^{{-1}} beta mod 2^{args.state_bits}",
            "delta_zero": f"Delta = b + 2^g Delta' mod 2^{args.state_bits}",
            "delta_top": f"Delta = (b-(2^g-1)) + 2^g Delta' mod 2^{args.state_bits}",
        },
        "bad_state_definition": "bad_full_symbolic iff node is certified full-bad-capable",
        "nodes": [row["node_id"] for row in proof_node_rows],
        "edges": [
            {"from": row["from_node_id"], "to": row["to_node_id"], "bad_edge": row["bad_edge"]}
            for row in certificate_edge_rows
        ],
        "rejected_edges": [
            {
                "from": row["from_node_id"],
                "to": row["to_node_id"],
                "reason": row["rejection_reason"],
            }
            for row in rejected_edge_rows
        ],
        "bad_nodes": [row["node_id"] for row in proof_node_rows if int(row["bad_full_symbolic_flag"]) == 1],
        "bad_edges": [
            {"from": row["from_node_id"], "to": row["to_node_id"]}
            for row in proof_edge_rows
            if int(row["bad_edge"]) == 1
        ],
        "rank_function": rank_map,
        "max_rank": max_rank,
        "max_bad_path_q_span": max_bad_path_q_span,
        "checks": {
            "all_certificate_edges_valid": all_certificate_edges_valid,
            "all_bad_edges_rank_decrease": all_bad_edges_rank_decrease,
            "bad_scc_count_zero": int(obstructive_bad_scc_count == 0),
            "bad_cycle_count_zero": int(bad_cycle_count == 0),
            "max_rank_le_certificate_bound": int(max_rank <= args.certificate_bound),
            "max_bad_path_q_span_le_certificate_bound": int(int(max_bad_path_q_span) <= args.certificate_bound),
            "certificate_pass": certificate_pass,
        },
    }

    prefix = args.output_dir / "floor_phase_lemma_f_symbolic_proof"
    write_csv(Path(f"{prefix}_nodes_b{args.state_bits}.csv"), proof_node_rows)
    write_csv(Path(f"{prefix}_edges_b{args.state_bits}.csv"), proof_edge_rows)
    write_csv(Path(f"{prefix}_bad_dag_b{args.state_bits}.csv"), bad_scc_rows)
    write_csv(Path(f"{prefix}_rank_b{args.state_bits}.csv"), rank_rows)
    Path(f"{prefix}_certificate_b{args.state_bits}.json").write_text(
        json.dumps(certificate_json, indent=2, sort_keys=True)
    )
    write_csv(Path(f"{prefix}_summary_b{args.state_bits}.csv"), summary_rows)


if __name__ == "__main__":
    main()
