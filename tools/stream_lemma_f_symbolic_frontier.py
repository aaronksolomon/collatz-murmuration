"""Stream the theorem-facing Lemma F symbolic frontier with row checkpoints."""

from __future__ import annotations

import argparse
import csv
import json
import shutil
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.extract_lemma_f_symbolic_proof import longest_path_ranks  # noqa: E402
from tools.lemma_f_symbolic_automaton import SymbolicAutomatonAccumulator, tarjan_scc  # noqa: E402
from tools.probe_floor_phase_selector import (  # noqa: E402
    TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
    compute_row,
    load_canonical_convergent_rows,
    write_lemma_f_bad_edge_explain_report,
)


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write CSV rows to disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)


def build_proof_artifacts(
    *,
    data: dict[str, list[dict[str, object]]],
    state_bits: int,
    certificate_bound: int,
    terminal_language: str,
) -> tuple[list[dict[str, object]], list[dict[str, object]], list[dict[str, object]], list[dict[str, object]], dict[str, object]]:
    """Build proof rows and JSON certificate from finalized symbolic data."""
    bad_graph: dict[str, set[str]] = {}
    for row in data["nodes"]:
        if int(row["bad_full_possible"]) == 1:
            bad_graph.setdefault(str(row["node_id"]), set())

    self_loops: set[str] = set()
    for edge in data["edges"]:
        if int(edge["certificate_valid"]) != 1 or int(edge["extends_bad_full_possible"]) != 1:
            continue
        src = str(edge["from_node_id"])
        dst = str(edge["to_node_id"])
        bad_graph.setdefault(src, set()).add(dst)
        if src == dst:
            self_loops.add(src)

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
            rank_rows.append({"node_id": node_id, "rank_if_bad": rank})
    else:
        failure_reason = "bad_scc_exists"

    proof_node_rows: list[dict[str, object]] = []
    for row in data["nodes"]:
        node_id = str(row["node_id"])
        proof_node_rows.append({**row, "bad_full_symbolic_flag": row["bad_full_possible"], "rank_if_bad": rank_map.get(node_id, "")})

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
        proof_edge_rows.append({**row, "bad_edge": bad_edge, "rank_from": rank_from, "rank_to": rank_to, "rank_decreases": rank_decreases})

    max_rank = max(rank_map.values(), default=0)
    max_bad_path_q_span = data["summary"][0]["max_bad_path_q_span"]
    certificate_pass = int(
        bad_cycle_count == 0
        and all_bad_edges_rank_decrease == 1
        and max_rank <= certificate_bound
        and int(max_bad_path_q_span) <= certificate_bound
    )

    summary_rows = [
        {
            "terminal_language_mode": terminal_language,
            "state_bits": state_bits,
            "certificate_bound": certificate_bound,
            "nodes_total": len(proof_node_rows),
            "edges_total": len(proof_edge_rows),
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
        "state_bits": state_bits,
        "certificate_bound": certificate_bound,
        "terminal_language_mode": terminal_language,
        "state_definition": "branch_type|s_clip|g_to_next|active_flag|beta_mod_12|Delta_mod_12",
        "transition_definition": {
            "beta": "beta' = 3^{-1} beta mod 2^12",
            "delta_zero": "Delta = b + 2^g Delta' mod 2^12",
            "delta_top": "Delta = (b-(2^g-1)) + 2^g Delta' mod 2^12",
        },
        "bad_state_definition": "bad_full_symbolic iff node is certified full-bad-capable",
        "nodes": [row["node_id"] for row in proof_node_rows],
        "edges": [
            {"from": row["from_node_id"], "to": row["to_node_id"], "bad_edge": row["bad_edge"]}
            for row in proof_edge_rows
            if int(row["certificate_valid"]) == 1
        ],
        "bad_nodes": [row["node_id"] for row in proof_node_rows if int(row["bad_full_symbolic_flag"]) == 1],
        "bad_edges": [
            {"from": row["from_node_id"], "to": row["to_node_id"]}
            for row in proof_edge_rows
            if int(row["bad_edge"]) == 1
        ],
        "rank_function": rank_map,
        "max_rank": max_rank,
        "checks": {
            "all_edges_transition_valid": 1,
            "all_bad_edges_rank_decrease": all_bad_edges_rank_decrease,
            "bad_scc_count_zero": int(obstructive_bad_scc_count == 0),
            "bad_cycle_count_zero": int(bad_cycle_count == 0),
            "max_rank_le_certificate_bound": int(max_rank <= certificate_bound),
            "certificate_pass": certificate_pass,
        },
    }
    return proof_node_rows, proof_edge_rows, bad_scc_rows, rank_rows, {"summary": summary_rows, "certificate": certificate_json}


def write_canonical_proof_outputs(
    *,
    proof_node_rows: list[dict[str, object]],
    proof_edge_rows: list[dict[str, object]],
    bad_scc_rows: list[dict[str, object]],
    rank_rows: list[dict[str, object]],
    meta: dict[str, object],
    state_bits: int,
) -> None:
    """Write canonical theorem-facing proof outputs."""
    prefix = "working_data/floor_phase_lemma_f_symbolic_proof"
    write_csv(Path(f"{prefix}_nodes_b{state_bits}.csv"), proof_node_rows)
    write_csv(Path(f"{prefix}_edges_b{state_bits}.csv"), proof_edge_rows)
    write_csv(Path(f"{prefix}_bad_dag_b{state_bits}.csv"), bad_scc_rows)
    write_csv(Path(f"{prefix}_rank_b{state_bits}.csv"), rank_rows)
    Path(f"{prefix}_certificate_b{state_bits}.json").write_text(
        json.dumps(meta["certificate"], indent=2, sort_keys=True)
    )
    write_csv(Path(f"{prefix}_summary_b{state_bits}.csv"), meta["summary"])


def snapshot_checkpoint(*, checkpoint_dir: Path, current_n: int, state_bits: int) -> None:
    """Snapshot the current canonical proof/explain outputs with an n-tag."""
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    copies = {
        Path(f"working_data/floor_phase_lemma_f_symbolic_proof_summary_b{state_bits}.csv"):
            checkpoint_dir / f"floor_phase_lemma_f_symbolic_proof_summary_n{current_n}_b{state_bits}.csv",
        Path(f"working_data/floor_phase_lemma_f_symbolic_proof_certificate_b{state_bits}.json"):
            checkpoint_dir / f"floor_phase_lemma_f_symbolic_proof_certificate_n{current_n}_b{state_bits}.json",
        Path(f"working_data/floor_phase_lemma_f_bad_edge_explain_summary_b{state_bits}.md"):
            checkpoint_dir / f"floor_phase_lemma_f_bad_edge_explain_summary_n{current_n}_b{state_bits}.md",
        Path(f"working_data/floor_phase_lemma_f_bad_edge_explain_edges_b{state_bits}.csv"):
            checkpoint_dir / f"floor_phase_lemma_f_bad_edge_explain_edges_n{current_n}_b{state_bits}.csv",
        Path(f"working_data/floor_phase_lemma_f_bad_edge_explain_nodes_b{state_bits}.csv"):
            checkpoint_dir / f"floor_phase_lemma_f_bad_edge_explain_nodes_n{current_n}_b{state_bits}.csv",
    }
    for src, dst in copies.items():
        if src.exists():
            shutil.copy2(src, dst)


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=4)
    parser.add_argument("--max-n", type=int, required=True)
    parser.add_argument("--state-bits", type=int, default=12)
    parser.add_argument("--certificate-bound", type=int, default=12)
    parser.add_argument("--branch", choices=["zero", "top", "both"], default="both")
    parser.add_argument(
        "--terminal-language",
        choices=["beatty-observed-factors", "all-gap-words"],
        default="beatty-observed-factors",
    )
    parser.add_argument("--terminal-radius", default=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)
    parser.add_argument("--checkpoint-every", type=int, default=1)
    parser.add_argument("--snapshot-dir", default="working_data/checkpoints")
    return parser.parse_args()


def main() -> None:
    """Run the checkpointed symbolic frontier stream."""
    args = parse_args()
    if args.checkpoint_every <= 0:
        raise ValueError("checkpoint_every must be positive")

    terminal_radius: int | str
    if args.terminal_radius == TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12:
        terminal_radius = args.terminal_radius
    else:
        terminal_radius = int(args.terminal_radius)

    branches = {"zero", "top"} if args.branch == "both" else {args.branch}
    rows = load_canonical_convergent_rows(max_n=args.max_n, positive_d_only=True)
    rows = [(n, u) for (n, u) in rows if n >= args.min_n]
    total_rows = len(rows)
    checkpoint_dir = Path(args.snapshot_dir)

    print(
        f"STREAM start total_rows={total_rows} max_n={args.max_n} state_bits={args.state_bits} "
        f"certificate_bound={args.certificate_bound} branch={args.branch} terminal_language={args.terminal_language}",
        flush=True,
    )

    accumulator = SymbolicAutomatonAccumulator(
        state_bits=args.state_bits,
        certificate_bound=args.certificate_bound,
        branches=branches,
        terminal_radius=terminal_radius,
    )
    records: list[object] = []

    for idx, (n, u) in enumerate(rows, start=1):
        rec = compute_row(n, u)
        records.append(rec)
        accumulator.add_record(rec)
        print(
            f"ROW {idx}/{total_rows} n={n} u={u} p*={rec.p_star} h={rec.h} L={rec.L} F>0={rec.F_positive}",
            flush=True,
        )
        if idx % args.checkpoint_every != 0 and idx != total_rows:
            continue

        data = accumulator.finalize(terminal_language=args.terminal_language)
        proof_node_rows, proof_edge_rows, bad_scc_rows, rank_rows, meta = build_proof_artifacts(
            data=data,
            state_bits=args.state_bits,
            certificate_bound=args.certificate_bound,
            terminal_language=args.terminal_language,
        )
        write_canonical_proof_outputs(
            proof_node_rows=proof_node_rows,
            proof_edge_rows=proof_edge_rows,
            bad_scc_rows=bad_scc_rows,
            rank_rows=rank_rows,
            meta=meta,
            state_bits=args.state_bits,
        )
        write_lemma_f_bad_edge_explain_report(
            records,
            max_n=n,
            state_bits=args.state_bits,
            certificate_bound=args.certificate_bound,
            branch=args.branch,
            terminal_language=args.terminal_language,
            terminal_radius=terminal_radius,
        )
        snapshot_checkpoint(checkpoint_dir=checkpoint_dir, current_n=n, state_bits=args.state_bits)
        summary_row = meta["summary"][0]
        print(
            f"CHECKPOINT n={n} rows={idx} bad_nodes={summary_row['bad_nodes']} bad_edges={summary_row['bad_edges']} "
            f"max_rank={summary_row['max_rank']} max_bad_path_q_span={summary_row['max_bad_path_q_span']} "
            f"certificate_pass={summary_row['certificate_pass']}",
            flush=True,
        )

    print("STREAM complete", flush=True)


if __name__ == "__main__":
    main()
