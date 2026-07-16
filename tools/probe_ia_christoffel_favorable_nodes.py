"""Audit favorable nodes in ordered Christoffel grammar metadata.

The probe never constructs cylinder representatives. It tracks only standard-
pair dimensions and the exact valuations of the R28 cross determinant, then
compares each abstract grammar pair with the R21 cap-forced factor dimensions.
An exact dimension match is recorded separately from actual factor alignment;
the latter requires an intercept-aware parse and is not inferred here.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path

from collatz.christoffel import OrderedGrammarStep, ordered_christoffel_grammar_trace
from collatz.cycle_bounds import log2_three_bounds

CAPS = (Fraction(1, 4), Fraction(1, 6), Fraction(1, 8), Fraction(1, 10))
_LAMBDA_BOUNDS: dict[int, tuple[Fraction, Fraction]] = {}


@dataclass(frozen=True)
class ForcedCapShape:
    cap: str
    contact_phase: int
    contact_cut: int
    terminal_phase: int
    segment_length: int
    segment_ones: int
    tail_length: int
    tail_ones: int


@dataclass(frozen=True)
class FavorableNodeRecord:
    row_type: str
    catalog_k: int
    catalog_j: int
    n: int
    u: int
    cap: str
    depth: int
    move: str
    batch_index: int
    within_batch: int
    batch_size: int
    orientation: str
    n_u: int
    u_u: int
    n_v: int
    u_v: int
    omega_v2: int
    omega_v3: int
    modulus_domination: bool
    odd_count_domination: bool
    valuation_domination: bool
    favorable: bool
    cap_dimension_match: bool
    factor_alignment_certified: bool


@dataclass(frozen=True)
class FavorableCaseRecord:
    row_type: str
    catalog_k: int
    catalog_j: int
    n: int
    u: int
    evidence_class: str
    cap: str
    contact_phase: int
    contact_cut: int
    terminal_phase: int
    forced_segment_length: int
    forced_segment_ones: int
    terminal_tail_length: int
    terminal_tail_ones: int
    grammar_steps: int
    directive_runs: str
    abstract_favorable_count: int
    first_favorable_depth: int
    first_favorable_orientation: str
    dimension_aligned_count: int
    dimension_aligned_favorable_count: int
    prior_exact_b_zero: bool
    disposition: str


def lambda_bounds(terms: int) -> tuple[Fraction, Fraction]:
    """Return cached rigorous rational bounds for ``log2(3)``."""
    if terms not in _LAMBDA_BOUNDS:
        _, _, lower, upper = log2_three_bounds(terms)
        _LAMBDA_BOUNDS[terms] = (lower, upper)
    return _LAMBDA_BOUNDS[terms]


def compare_three_two(three_exponent: int, two_exponent: int) -> int:
    """Compare ``3**three_exponent`` with ``2**two_exponent`` rigorously."""
    if three_exponent < 0 or two_exponent < 0:
        raise ValueError("exponents must be nonnegative")
    if three_exponent == two_exponent == 0:
        return 0
    for terms in (32, 64, 128, 256):
        lower, upper = lambda_bounds(terms)
        if three_exponent * lower > two_exponent:
            return 1
        if three_exponent * upper < two_exponent:
            return -1
    raise ArithmeticError("log2(3) bounds did not resolve exponent comparison")


def least_ternary_exponent(binary_exponent: int) -> int:
    """Return the least ``c`` satisfying ``3**c >= 2**binary_exponent``."""
    if binary_exponent < 0:
        raise ValueError("binary exponent must be nonnegative")
    low = 0
    high = binary_exponent + 1
    while low < high:
        middle = (low + high) // 2
        if compare_three_two(middle, binary_exponent) >= 0:
            high = middle
        else:
            low = middle + 1
    return low


def ceil_div(numerator: int, denominator: int) -> int:
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -(-numerator // denominator)


def forced_cap_shape(n: int, u: int, cap: Fraction) -> ForcedCapShape:
    """Return exact R21 dimensions at one aligned cap."""
    target = ceil_div(cap.numerator * n, cap.denominator)
    contact_phase = ceil_div(target * u, n)
    contact_cut = (contact_phase * n) // u
    tail_ones = least_ternary_exponent(contact_cut)
    terminal_phase = u - tail_ones
    if terminal_phase < contact_phase:
        terminal_phase = contact_phase
        tail_ones = u - terminal_phase
    terminal_cut = (terminal_phase * n) // u
    return ForcedCapShape(
        cap=f"{cap.numerator}/{cap.denominator}",
        contact_phase=contact_phase,
        contact_cut=contact_cut,
        terminal_phase=terminal_phase,
        segment_length=terminal_cut - contact_cut,
        segment_ones=terminal_phase - contact_phase,
        tail_length=n - terminal_cut,
        tail_ones=tail_ones,
    )


def directive_runs(trace: tuple[OrderedGrammarStep, ...]) -> str:
    """Return the batched L/R directive word for a trace."""
    if not trace:
        return ""
    labels = {"left_update": "L", "right_update": "R"}
    runs: list[str] = []
    for step in trace:
        if step.within_batch == 1:
            runs.append(f"{labels[step.move]}^{step.batch_size}")
    return " ".join(runs)


def oriented_dimensions(
    step: OrderedGrammarStep,
    orientation: str,
) -> tuple[int, int, int, int]:
    if orientation == "left_right":
        return step.left_length, step.left_ones, step.right_length, step.right_ones
    if orientation == "right_left":
        return step.right_length, step.right_ones, step.left_length, step.left_ones
    raise ValueError("unknown grammar-pair orientation")


def node_record(
    row: dict[str, str],
    shape: ForcedCapShape,
    step: OrderedGrammarStep,
    orientation: str,
) -> FavorableNodeRecord:
    """Return one orientation of one ordered grammar node."""
    n_u, u_u, n_v, u_v = oriented_dimensions(step, orientation)
    modulus_domination = compare_three_two(u_u, n_v) > 0
    odd_domination = u_u > u_v
    valuation_domination = step.omega_v3 >= u_u
    favorable = modulus_domination and odd_domination and valuation_domination
    dimension_match = (
        n_u == shape.segment_length
        and u_u == shape.segment_ones
        and n_v == shape.tail_length
        and u_v == shape.tail_ones
    )
    return FavorableNodeRecord(
        row_type=row["row_type"],
        catalog_k=int(row["k"]),
        catalog_j=int(row["j"]),
        n=int(row["n"]),
        u=int(row["u"]),
        cap=shape.cap,
        depth=step.depth,
        move=step.move,
        batch_index=step.batch_index,
        within_batch=step.within_batch,
        batch_size=step.batch_size,
        orientation=orientation,
        n_u=n_u,
        u_u=u_u,
        n_v=n_v,
        u_v=u_v,
        omega_v2=step.omega_v2,
        omega_v3=step.omega_v3,
        modulus_domination=modulus_domination,
        odd_count_domination=odd_domination,
        valuation_domination=valuation_domination,
        favorable=favorable,
        cap_dimension_match=dimension_match,
        factor_alignment_certified=False,
    )


def prior_zero_keys(path: Path) -> set[tuple[str, int, int, str]]:
    """Return catalog/cap keys having exact ``b=0`` in the prior tractable run."""
    if not path.exists():
        return set()
    result: set[tuple[str, int, int, str]] = set()
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["panel"] != "compressed_mechanical" or row["ternary_lift_zero"] != "True":
                continue
            parts = row["label"].split(":")
            result.add(
                (
                    parts[0],
                    int(parts[1].split("=", 1)[1]),
                    int(parts[2].split("=", 1)[1]),
                    row["cap_fraction"],
                )
            )
    return result


def classify_case(
    row: dict[str, str],
    shape: ForcedCapShape,
    trace: tuple[OrderedGrammarStep, ...],
    zero_keys: set[tuple[str, int, int, str]],
) -> tuple[FavorableCaseRecord, tuple[FavorableNodeRecord, ...]]:
    """Return a cap case and all of its oriented node records."""
    nodes = tuple(
        node_record(row, shape, step, orientation) for step in trace for orientation in ("left_right", "right_left")
    )
    favorable = [node for node in nodes if node.favorable]
    aligned = [node for node in nodes if node.cap_dimension_match]
    aligned_favorable = [node for node in aligned if node.favorable]
    if aligned_favorable:
        disposition = "dimension_aligned_favorable"
    elif aligned:
        disposition = "dimension_aligned_not_favorable"
    elif favorable:
        disposition = "abstract_favorable_unaligned"
    else:
        disposition = "no_abstract_favorable_node"
    first = min(favorable, key=lambda node: (node.depth, node.orientation)) if favorable else None
    key = (row["row_type"], int(row["k"]), int(row["j"]), shape.cap)
    case = FavorableCaseRecord(
        row_type=row["row_type"],
        catalog_k=int(row["k"]),
        catalog_j=int(row["j"]),
        n=int(row["n"]),
        u=int(row["u"]),
        evidence_class=row["ab_envelope_est"],
        cap=shape.cap,
        contact_phase=shape.contact_phase,
        contact_cut=shape.contact_cut,
        terminal_phase=shape.terminal_phase,
        forced_segment_length=shape.segment_length,
        forced_segment_ones=shape.segment_ones,
        terminal_tail_length=shape.tail_length,
        terminal_tail_ones=shape.tail_ones,
        grammar_steps=len(trace),
        directive_runs=directive_runs(trace),
        abstract_favorable_count=len(favorable),
        first_favorable_depth=first.depth if first else -1,
        first_favorable_orientation=first.orientation if first else "",
        dimension_aligned_count=len(aligned),
        dimension_aligned_favorable_count=len(aligned_favorable),
        prior_exact_b_zero=key in zero_keys,
        disposition=disposition,
    )
    return case, nodes


def positive_rows(path: Path):
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["D_positive"] == "True":
                yield row


def write_checkpoint(
    path: Path,
    *,
    status: str,
    cases: int,
    nodes: int,
    counts: Counter[str],
    started: float,
) -> None:
    payload = {
        "status": status,
        "cases": cases,
        "nodes": nodes,
        "counts": dict(sorted(counts.items())),
        "elapsed_seconds": time.monotonic() - started,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")


def write_summary(
    path: Path,
    *,
    status: str,
    cases: int,
    nodes: int,
    counts: Counter[str],
    args: argparse.Namespace,
) -> None:
    lines = [
        "# IA Ordered-Christoffel Favorable-Node Coverage Audit",
        "",
        f"Status: {status}",
        "",
        f"- row-cap cases: `{cases}`",
        f"- oriented grammar nodes: `{nodes}`",
        f"- cases with an abstract favorable node: `{counts['cases_abstract_favorable']}`",
        f"- cases with an exact dimension-aligned grammar pair: `{counts['cases_dimension_aligned']}`",
        f"- cases with a dimension-aligned favorable pair: `{counts['cases_aligned_favorable']}`",
        f"- prior exact `b=0` cases represented: `{counts['prior_b_zero_cases']}`",
        f"- nodes with modulus domination: `{counts['nodes_modulus']}`",
        f"- nodes with $u_U>u_V$: `{counts['nodes_odd_domination']}`",
        f"- nodes with $v_3(\\Omega)\\ge u_U$: `{counts['nodes_valuation']}`",
        f"- nodes with modulus and odd-count domination: `{counts['nodes_modulus_odd']}`",
        f"- nodes with odd-count and valuation domination: `{counts['nodes_odd_valuation']}`",
        "",
        "| cap | cases | abstract favorable | dimension aligned | aligned favorable |",
        "|---:|---:|---:|---:|---:|",
    ]
    for cap in ("1/4", "1/6", "1/8", "1/10"):
        lines.append(
            f"| ${cap}$ | {counts[f'cap:{cap}:cases']} | "
            f"{counts[f'cap:{cap}:abstract']} | {counts[f'cap:{cap}:aligned']} | "
            f"{counts[f'cap:{cap}:aligned_favorable']} |"
        )
    lines.extend(
        (
            "",
            "The abstract trace is the exact R28 ordered standard-pair grammar.",
            "A dimension match is only a necessary alignment check. This probe",
            "does not certify that the standard pair occurs at the cap-selected",
            "intercept, so `factor_alignment_certified` is false on every node.",
            "No R29 certificate is assigned without that factor alignment.",
            "",
            "This is the single bounded metadata round specified in Entry 22.",
            "It computes no cylinder representatives and makes no program-level",
            "direction recommendation.",
            "",
            f"- case CSV: [`{Path(args.case_csv).name}`]({Path(args.case_csv).name})",
            f"- node CSV: [`{Path(args.node_csv).name}`]({Path(args.node_csv).name})",
            f"- checkpoint: [`{Path(args.checkpoint).name}`]({Path(args.checkpoint).name})",
            f"- log: [`{Path(args.log_path).name}`]({Path(args.log_path).name})",
            "- detached session: `ia_christoffel_nodes`",
            "- wrapper: [`run_ia_christoffel_favorable_nodes_20260715.zsh`]"
            "(../run_ia_christoffel_favorable_nodes_20260715.zsh)",
            "- launch command: `screen -dmS ia_christoffel_nodes /bin/zsh "
            "working_data/run_ia_christoffel_favorable_nodes_20260715.zsh`",
            "- status command: `screen -ls; tail -30 "
            "working_data/constrained_rho_families/"
            "ia_christoffel_favorable_nodes_20260715.log`",
            "",
        )
    )
    path.write_text("\n".join(lines))


def update_counts(counts: Counter[str], case: FavorableCaseRecord) -> None:
    cap_key = f"cap:{case.cap}"
    counts[f"{cap_key}:cases"] += 1
    if case.abstract_favorable_count:
        counts["cases_abstract_favorable"] += 1
        counts[f"{cap_key}:abstract"] += 1
    if case.dimension_aligned_count:
        counts["cases_dimension_aligned"] += 1
        counts[f"{cap_key}:aligned"] += 1
    if case.dimension_aligned_favorable_count:
        counts["cases_aligned_favorable"] += 1
        counts[f"{cap_key}:aligned_favorable"] += 1
    if case.prior_exact_b_zero:
        counts["prior_b_zero_cases"] += 1


def update_node_counts(
    counts: Counter[str],
    nodes: tuple[FavorableNodeRecord, ...],
) -> None:
    """Update the exact node-predicate intersection census."""
    for node in nodes:
        if node.modulus_domination:
            counts["nodes_modulus"] += 1
        if node.odd_count_domination:
            counts["nodes_odd_domination"] += 1
        if node.valuation_domination:
            counts["nodes_valuation"] += 1
        if node.modulus_domination and node.odd_count_domination:
            counts["nodes_modulus_odd"] += 1
        if node.odd_count_domination and node.valuation_domination:
            counts["nodes_odd_valuation"] += 1
        if node.favorable:
            counts["nodes_favorable"] += 1


def run(args: argparse.Namespace) -> None:
    case_path = Path(args.case_csv)
    node_path = Path(args.node_csv)
    checkpoint = Path(args.checkpoint)
    summary = Path(args.summary)
    for path in (case_path, node_path, checkpoint, summary, Path(args.log_path)):
        path.parent.mkdir(parents=True, exist_ok=True)
    zero_keys = prior_zero_keys(Path(args.prior_cylinder_csv))
    counts: Counter[str] = Counter()
    cases = 0
    node_count = 0
    started = time.monotonic()
    print("[favorable-nodes] starting metadata audit", flush=True)

    with case_path.open("w", newline="") as case_handle, node_path.open("w", newline="") as node_handle:
        case_writer = csv.DictWriter(case_handle, fieldnames=list(FavorableCaseRecord.__dataclass_fields__))
        node_writer = csv.DictWriter(node_handle, fieldnames=list(FavorableNodeRecord.__dataclass_fields__))
        case_writer.writeheader()
        node_writer.writeheader()
        for row in positive_rows(Path(args.catalog)):
            n = int(row["n"])
            u = int(row["u"])
            zero_steps = n - u
            trace = (
                ordered_christoffel_grammar_trace(
                    u,
                    zero_steps,
                    max_unit_steps=args.max_unit_steps,
                )
                if 0 < zero_steps < u
                else ()
            )
            for cap in CAPS:
                shape = forced_cap_shape(n, u, cap)
                case, nodes = classify_case(row, shape, trace, zero_keys)
                case_writer.writerow(asdict(case))
                for node in nodes:
                    node_writer.writerow(asdict(node))
                cases += 1
                node_count += len(nodes)
                update_counts(counts, case)
                update_node_counts(counts, nodes)
                case_handle.flush()
                node_handle.flush()
                write_checkpoint(
                    checkpoint,
                    status="running",
                    cases=cases,
                    nodes=node_count,
                    counts=counts,
                    started=started,
                )
                print(
                    f"[favorable-nodes] cases={cases} nodes={node_count} "
                    f"row=({n},{u}) cap={shape.cap} disposition={case.disposition}",
                    flush=True,
                )

    write_checkpoint(
        checkpoint,
        status="complete",
        cases=cases,
        nodes=node_count,
        counts=counts,
        started=started,
    )
    write_summary(
        summary,
        status="complete exact metadata audit",
        cases=cases,
        nodes=node_count,
        counts=counts,
        args=args,
    )
    print(f"[favorable-nodes] complete cases={cases} nodes={node_count}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", default="data/convergents_log2_3.csv")
    parser.add_argument(
        "--prior-cylinder-csv",
        default="working_data/constrained_rho_families/ia_cylinder_pair_20260715.csv",
    )
    parser.add_argument("--max-unit-steps", type=int, default=100_000)
    parser.add_argument("--case-csv", required=True)
    parser.add_argument("--node-csv", required=True)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--log-path", required=True)
    return parser


if __name__ == "__main__":
    run(build_parser().parse_args())
