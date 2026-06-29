"""Build the symbolic Lemma F automaton on the certified terminal language."""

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
    load_canonical_convergent_rows,
    power_of_two,
)


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write CSV rows with headers when rows exist."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)


def tarjan_scc(graph: dict[str, set[str]]) -> list[list[str]]:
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


def node_key(row: dict[str, object], *, certificate_bound: int, state_bits: int) -> tuple[object, ...]:
    """Return the theorem-facing symbolic node key."""
    g_value = int(row["g_to_next"]) if row["g_to_next"] != "" else 0
    return (
        str(row["branch_type"]),
        min(int(row["s_i"]), certificate_bound),
        g_value,
        int(row["active_flag"]),
        clipped_mod(int(row["beta_i_mod"]), state_bits),
        clipped_mod(int(row["Delta_i_unsigned"]), state_bits),
    )


def node_id_from_key(key: tuple[object, ...]) -> str:
    """Format a stable symbolic node id."""
    branch_type, s_clip, g_to_next, active_flag, beta_mod, delta_mod = key
    return f"{branch_type}|{s_clip}|{g_to_next}|{active_flag}|{beta_mod}|{delta_mod}"


def exact_transition_possible(
    *,
    branch_type: str,
    g: int,
    delta_from: int,
    delta_to: int,
    state_bits: int,
) -> tuple[bool, int | None]:
    """Return whether an existential b-digit supports the symbolic transition."""
    modulus = power_of_two(state_bits)
    g_modulus = power_of_two(g)
    if branch_type == "zero":
        b_digit = (delta_from - g_modulus * delta_to) % modulus
    else:
        b_digit = (delta_from - g_modulus * delta_to + (g_modulus - 1)) % modulus
    if b_digit < g_modulus:
        return True, b_digit
    return False, None


class SymbolicAutomatonAccumulator:
    """Incrementally accumulate theorem-facing symbolic automaton aggregates."""

    def __init__(
        self,
        *,
        state_bits: int,
        certificate_bound: int,
        branches: set[str],
        terminal_radius: int | str,
    ) -> None:
        self.state_bits = state_bits
        self.certificate_bound = certificate_bound
        self.branches = branches
        self.terminal_radius = terminal_radius
        self.modulus = power_of_two(state_bits)
        self.inv3_modulus = pow(3, -1, self.modulus)
        self.node_aggs: dict[tuple[object, ...], dict[str, object]] = {}
        self.edge_aggs: dict[tuple[tuple[object, ...], tuple[object, ...]], dict[str, object]] = {}

    def _remember_example_row(self, example_rows: set[str], row_id: str) -> None:
        """Keep a bounded set of example rows for display."""
        if row_id in example_rows or len(example_rows) < 8:
            example_rows.add(row_id)

    def add_record(self, rec: object) -> None:
        """Add one row record to the symbolic frontier."""
        analysis = build_branch_repel_core(rec, state_bits=self.state_bits, terminal_radius=self.terminal_radius)
        local_node_key_by_triplet: dict[tuple[str, int, str], tuple[object, ...]] = {}

        for row in analysis["node_rows"]:
            if row["branch_type"] not in self.branches:
                continue
            key = node_key(row, certificate_bound=self.certificate_bound, state_bits=self.state_bits)
            local_node_key_by_triplet[(str(row["row_id"]), int(row["i"]), str(row["branch_type"]))] = key
            aggregate = self.node_aggs.get(key)
            row_id = str(row["row_id"])
            if aggregate is None:
                aggregate = {
                    "observed_support_count": 0,
                    "example_rows": set(),
                    "bad_clipped_flag": 0,
                    "bad_full_possible": 0,
                }
                self.node_aggs[key] = aggregate
            aggregate["observed_support_count"] = int(aggregate["observed_support_count"]) + 1
            self._remember_example_row(aggregate["example_rows"], row_id)
            aggregate["bad_clipped_flag"] = int(
                int(aggregate["bad_clipped_flag"]) == 1 or int(row["bad_cylinder_flag"]) == 1
            )
            aggregate["bad_full_possible"] = int(
                int(aggregate["bad_full_possible"]) == 1 or int(row["bad_cylinder_full_flag"]) == 1
            )

        for row in analysis["edge_rows"]:
            if row["branch_type"] not in self.branches:
                continue
            edge_key = (
                local_node_key_by_triplet[(str(row["row_id"]), int(row["i_from"]), str(row["branch_type"]))],
                local_node_key_by_triplet[(str(row["row_id"]), int(row["i_to"]), str(row["branch_type"]))],
            )
            aggregate = self.edge_aggs.get(edge_key)
            row_id = str(row["row_id"])
            if aggregate is None:
                aggregate = {"observed_edge_count": 0, "example_rows": set()}
                self.edge_aggs[edge_key] = aggregate
            aggregate["observed_edge_count"] = int(aggregate["observed_edge_count"]) + 1
            self._remember_example_row(aggregate["example_rows"], row_id)

    def finalize(self, *, terminal_language: str) -> dict[str, list[dict[str, object]]]:
        """Finalize node/edge/SCC/witness/summary rows from the accumulated state."""
        symbolic_nodes: list[dict[str, object]] = []
        for key, aggregate in sorted(self.node_aggs.items(), key=lambda item: node_id_from_key(item[0])):
            node_id = node_id_from_key(key)
            symbolic_nodes.append(
                {
                    "node_id": node_id,
                    "branch_type": key[0],
                    "s_clip": key[1],
                    "g_to_next": key[2],
                    "active_flag": key[3],
                    "beta_mod_12": key[4],
                    "Delta_mod_12": key[5],
                    "bad_clipped_flag": int(aggregate["bad_clipped_flag"]),
                    "bad_full_possible": int(aggregate["bad_full_possible"]),
                    "terminal_language_mode": terminal_language,
                    "observed_support_count": int(aggregate["observed_support_count"]),
                    "example_rows": "|".join(sorted(aggregate["example_rows"])),
                    "symbolic_only": 0,
                }
            )

        node_id_by_key = {key: node_id_from_key(key) for key in self.node_aggs}
        observed_edge_counts: dict[tuple[str, str], int] = {}
        observed_edge_rows: dict[tuple[str, str], set[str]] = {}
        for (src_key, dst_key), aggregate in self.edge_aggs.items():
            src_id = node_id_by_key[src_key]
            dst_id = node_id_by_key[dst_key]
            observed_edge_counts[(src_id, dst_id)] = int(aggregate["observed_edge_count"])
            observed_edge_rows[(src_id, dst_id)] = aggregate["example_rows"]

        symbolic_edges: list[dict[str, object]] = []
        node_rows_by_id = {row["node_id"]: row for row in symbolic_nodes}
        candidate_dst_ids: dict[tuple[str, int, int, int], list[str]] = defaultdict(list)
        for row in symbolic_nodes:
            candidate_dst_ids[
                (
                    str(row["branch_type"]),
                    int(row["s_clip"]),
                    int(row["active_flag"]),
                    int(row["beta_mod_12"]),
                )
            ].append(str(row["node_id"]))

        edge_id = 0
        for src_id, src in node_rows_by_id.items():
            g = int(src["g_to_next"])
            if g not in (1, 2):
                continue
            beta_next = (self.inv3_modulus * int(src["beta_mod_12"])) % self.modulus
            next_s_clip = max(int(src["s_clip"]) - g, 0)
            for next_active_flag in range(int(src["active_flag"]), 2):
                for dst_id in candidate_dst_ids.get(
                    (str(src["branch_type"]), next_s_clip, next_active_flag, beta_next),
                    [],
                ):
                    dst = node_rows_by_id[dst_id]
                    transition_ok, b_digit = exact_transition_possible(
                        branch_type=str(src["branch_type"]),
                        g=g,
                        delta_from=int(src["Delta_mod_12"]),
                        delta_to=int(dst["Delta_mod_12"]),
                        state_bits=self.state_bits,
                    )
                    if not transition_ok:
                        continue
                    observed = observed_edge_counts.get((src_id, dst_id), 0)
                    terminal_language_ok = int(terminal_language == "all-gap-words" or observed > 0)
                    certificate_valid = int(terminal_language_ok == 1)
                    rejection_reason = "" if certificate_valid == 1 else "unobserved_gap_factor"
                    edge_id += 1
                    symbolic_edges.append(
                        {
                            "edge_id": edge_id,
                            "from_node_id": src_id,
                            "to_node_id": dst_id,
                            "branch_type": src["branch_type"],
                            "g": g,
                            "b_digit": b_digit if b_digit is not None else "",
                            "beta_transition_ok": 1,
                            "Delta_transition_ok": 1,
                            "terminal_language_ok": terminal_language_ok,
                            "active_transition_ok": 1,
                            "extends_bad_clipped": int(int(src["bad_clipped_flag"]) == 1 and int(dst["bad_clipped_flag"]) == 1),
                            "extends_bad_full_possible": int(int(src["bad_full_possible"]) == 1 and int(dst["bad_full_possible"]) == 1),
                            "certificate_valid": certificate_valid,
                            "observed_edge_count": observed,
                            "example_rows": "|".join(sorted(observed_edge_rows.get((src_id, dst_id), set()))),
                            "rejection_reason": rejection_reason,
                        }
                    )

        valid_full_bad_graph: dict[str, set[str]] = defaultdict(set)
        self_loops: set[str] = set()
        for node in symbolic_nodes:
            if int(node["bad_full_possible"]) == 1:
                valid_full_bad_graph.setdefault(str(node["node_id"]), set())
        for edge in symbolic_edges:
            if int(edge["certificate_valid"]) != 1 or int(edge["extends_bad_full_possible"]) != 1:
                continue
            src = str(edge["from_node_id"])
            dst = str(edge["to_node_id"])
            valid_full_bad_graph[src].add(dst)
            if src == dst:
                self_loops.add(src)

        components = tarjan_scc(valid_full_bad_graph) if valid_full_bad_graph else []
        scc_rows: list[dict[str, object]] = []
        bad_full_cycle_count = 0
        for idx, component in enumerate(sorted(components, key=lambda item: (len(item), sorted(item))), start=1):
            has_cycle = int(len(component) > 1 or any(node in self_loops for node in component))
            bad_full_cycle_count += has_cycle
            scc_rows.append(
                {
                    "component_id": idx,
                    "size": len(component),
                    "branch_types": "|".join(sorted({str(node_rows_by_id[node]["branch_type"]) for node in component})),
                    "member_nodes": "|".join(sorted(component)),
                    "has_cycle": has_cycle,
                    "bad_full_member_count": sum(int(node_rows_by_id[node]["bad_full_possible"]) for node in component),
                }
            )

        witness_rows: list[dict[str, object]] = []
        max_bad_path_q_span = max(
            (int(node["s_clip"]) for node in symbolic_nodes if int(node["bad_full_possible"]) == 1),
            default=0,
        )
        for node in symbolic_nodes:
            if int(node["bad_full_possible"]) == 1 and int(node["s_clip"]) == max_bad_path_q_span:
                witness_rows.append(
                    {
                        "witness_type": "max_bad_path_node",
                        "node_id": node["node_id"],
                        "branch_type": node["branch_type"],
                        "s_clip": node["s_clip"],
                        "bad_clipped_flag": node["bad_clipped_flag"],
                        "bad_full_possible": node["bad_full_possible"],
                        "observed_support_count": node["observed_support_count"],
                        "example_rows": node["example_rows"],
                        "reason": "max_bad_path_q_span",
                    }
                )
        for edge in symbolic_edges:
            if int(edge["certificate_valid"]) == 0:
                witness_rows.append(
                    {
                        "witness_type": "rejected_symbolic_edge",
                        "node_id": f"{edge['from_node_id']}->{edge['to_node_id']}",
                        "branch_type": edge["branch_type"],
                        "s_clip": "",
                        "bad_clipped_flag": edge["extends_bad_clipped"],
                        "bad_full_possible": edge["extends_bad_full_possible"],
                        "observed_support_count": edge["observed_edge_count"],
                        "example_rows": edge["example_rows"],
                        "reason": edge["rejection_reason"],
                    }
                )

        summary_rows = [
            {
                "state_bits": self.state_bits,
                "certificate_bound": self.certificate_bound,
                "terminal_language_mode": terminal_language,
                "observed_trace_edges": sum(1 for edge in symbolic_edges if int(edge["observed_edge_count"]) > 0),
                "symbolic_rule_edges": len(symbolic_edges),
                "realisability_pruned_edges": sum(int(edge["certificate_valid"]) == 0 for edge in symbolic_edges),
                "symbolic_only_nodes": sum(int(node["symbolic_only"]) for node in symbolic_nodes),
                "symbolic_only_edges": sum(int(edge["observed_edge_count"]) == 0 for edge in symbolic_edges),
                "bad_clipped_scc_count": len(
                    [component for component in components if any(int(node_rows_by_id[node]["bad_clipped_flag"]) == 1 for node in component)]
                ),
                "bad_full_symbolic_scc_count": len(scc_rows),
                "bad_full_symbolic_cycle_count": bad_full_cycle_count,
                "max_bad_path_q_span": max_bad_path_q_span,
                "certificate_pass_symbolic": int(
                    bad_full_cycle_count == 0 and max_bad_path_q_span <= self.certificate_bound
                ),
            }
        ]

        return {
            "nodes": symbolic_nodes,
            "edges": symbolic_edges,
            "scc": scc_rows,
            "witnesses": witness_rows,
            "summary": summary_rows,
        }


def build_symbolic_automaton(
    *,
    records: list[object],
    state_bits: int,
    certificate_bound: int,
    branches: set[str],
    terminal_radius: int | str,
    terminal_language: str,
) -> dict[str, list[dict[str, object]]]:
    """Build symbolic node/edge/SCC/witness/summary rows."""
    accumulator = SymbolicAutomatonAccumulator(
        state_bits=state_bits,
        certificate_bound=certificate_bound,
        branches=branches,
        terminal_radius=terminal_radius,
    )
    for rec in records:
        accumulator.add_record(rec)
    return accumulator.finalize(terminal_language=terminal_language)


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
    parser.add_argument("--terminal-radius", default=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)
    return parser.parse_args()


def main() -> None:
    """Run the symbolic automaton generator."""
    args = parse_args()
    terminal_radius: int | str
    if args.terminal_radius == TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12:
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

    prefix = "working_data/floor_phase_lemma_f_symbolic"
    write_csv(Path(f"{prefix}_nodes_b{args.state_bits}.csv"), data["nodes"])
    write_csv(Path(f"{prefix}_edges_b{args.state_bits}.csv"), data["edges"])
    write_csv(Path(f"{prefix}_scc_b{args.state_bits}.csv"), data["scc"])
    write_csv(Path(f"{prefix}_witnesses_b{args.state_bits}.csv"), data["witnesses"])
    write_csv(Path(f"{prefix}_summary_b{args.state_bits}.csv"), data["summary"])


if __name__ == "__main__":
    main()
