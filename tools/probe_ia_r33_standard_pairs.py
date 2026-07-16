"""Exact bounded audit of R33 on ordered standard-pair grammar nodes."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from collatz.christoffel import AffineWordSummary, concatenate_summaries, ordered_christoffel_grammar_trace
from collatz.cylinders import compose_cylinder_pairs, cylinder_pair
from tools.probe_ia_width_band import positive_ab_rows


@dataclass(frozen=True)
class R33NodeRecord:
    row_n: int
    row_u: int
    depth: int
    move: str
    n_u: int
    u_u: int
    n_v: int
    u_v: int
    ternary_lift_b: int
    b_zero: bool
    modulus_domination: bool
    odd_count_domination: bool
    r31_hypotheses: bool
    residual_t: int
    coefficient_c: int
    coefficient_allowed: bool
    divisibility_holds: bool
    d_v_negative: bool
    negative_sign_rule_holds: bool
    size_exclusion: bool
    disposition: str


def node_record(
    n: int,
    u: int,
    depth: int,
    move: str,
    left: AffineWordSummary,
    right: AffineWordSummary,
) -> R33NodeRecord:
    left_pair = cylinder_pair(left)
    right_pair = cylinder_pair(right)
    composition = compose_cylinder_pairs(left_pair, right_pair)
    b_zero = composition.ternary_lift == 0
    modulus_domination = 3**left.odd_steps > 2**right.length
    odd_domination = left.odd_steps > right.odd_steps
    hypotheses = b_zero and modulus_domination and odd_domination
    residual = right_pair.residue - right_pair.endpoint
    coefficient = 0
    allowed = False
    divisibility = False
    negative_rule = False
    size_exclusion = False
    d_u = 2**left.length - 3**left.odd_steps
    d_v = 2**right.length - 3**right.odd_steps
    if hypotheses:
        scale = 3 ** (left.odd_steps - 1)
        coefficient, remainder = divmod(residual, scale)
        if remainder:
            raise ArithmeticError("R31 residual is not one ternary digit")
        allowed_set = {1, -2} if left.length % 2 else {2, -1}
        allowed = coefficient in allowed_set
        target = 2 * coefficient * d_u - 1
        divisibility = target % d_v == 0
        negative_rule = d_v >= 0 or coefficient == (-2 if left.length % 2 else -1)
        size_exclusion = 0 < abs(target) < abs(d_v)
        if size_exclusion:
            disposition = "size_exclusion"
        elif divisibility:
            disposition = "r33_divisibility_survives"
        else:
            disposition = "r33_divisibility_failure"
    elif not b_zero:
        disposition = "b_nonzero"
    elif not modulus_domination:
        disposition = "no_modulus_domination"
    else:
        disposition = "no_odd_count_domination"
    return R33NodeRecord(
        row_n=n,
        row_u=u,
        depth=depth,
        move=move,
        n_u=left.length,
        u_u=left.odd_steps,
        n_v=right.length,
        u_v=right.odd_steps,
        ternary_lift_b=composition.ternary_lift,
        b_zero=b_zero,
        modulus_domination=modulus_domination,
        odd_count_domination=odd_domination,
        r31_hypotheses=hypotheses,
        residual_t=residual,
        coefficient_c=coefficient,
        coefficient_allowed=allowed,
        divisibility_holds=divisibility,
        d_v_negative=d_v < 0,
        negative_sign_rule_holds=negative_rule,
        size_exclusion=size_exclusion,
        disposition=disposition,
    )


def write_checkpoint(path: Path, status: str, rows: int, nodes: int, started: float) -> None:
    path.write_text(
        json.dumps(
            {"status": status, "rows": rows, "nodes": nodes, "elapsed_seconds": time.monotonic() - started},
            indent=2,
        )
        + "\n"
    )


def write_summary(
    path: Path,
    *,
    status: str,
    max_n: int,
    rows: int,
    nodes: int,
    counts: Counter[str],
    output_csv: Path,
    checkpoint: Path,
    log_path: Path,
) -> None:
    lines = [
        "# IA R33 Standard-Pair Audit",
        "",
        f"Status: {status}",
        "",
        f"- domain: ordered standard-pair traces for all positive-denominator IA AB rows with `n <= {max_n}`",
        f"- rows: `{rows}`",
        f"- nodes: `{nodes}`",
        "",
        "## Exact dispositions",
        "",
    ]
    lines.extend(f"- `{key}`: `{value}`" for key, value in sorted(counts.items()))
    lines.extend(
        (
            "",
            "## Artifacts",
            "",
            f"- records: [`{output_csv.name}`]({output_csv.name})",
            f"- checkpoint: [`{checkpoint.name}`]({checkpoint.name})",
            f"- log: [`{log_path.name}`]({log_path.name})",
            "",
            "Every standard-orientation node is recorded. R31/R33 tests are applied",
            "only when `b=0` and both size hypotheses hold. This finite audit makes",
            "no claim about intercept-aware quarter factors and no program recommendation.",
            "",
        )
    )
    path.write_text("\n".join(lines))


def run(args: argparse.Namespace) -> None:
    output_csv = Path(args.output_csv)
    checkpoint = Path(args.checkpoint)
    summary = Path(args.summary)
    log_path = Path(args.log_path)
    for path in (output_csv, checkpoint, summary, log_path):
        path.parent.mkdir(parents=True, exist_ok=True)
    rows = tuple(positive_ab_rows(args.max_n))
    started = time.monotonic()
    counts: Counter[str] = Counter()
    nodes = 0
    print(f"[r33] rows={len(rows)} max_n={args.max_n}", flush=True)
    with output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(R33NodeRecord.__dataclass_fields__))
        writer.writeheader()
        handle.flush()
        for row_index, (n, u) in enumerate(rows, start=1):
            if n - u == u:
                counts["edge_row_z_equals_u_not_in_standard_trace"] += 1
                write_checkpoint(checkpoint, "running", row_index, nodes, started)
                continue
            left = AffineWordSummary(1, 1, 1)
            right = AffineWordSummary(2, 1, 1)
            for step in ordered_christoffel_grammar_trace(u, n - u):
                if step.move == "right_update":
                    right = concatenate_summaries(left, right)
                else:
                    left = concatenate_summaries(left, right)
                record = node_record(n, u, step.depth, step.move, left, right)
                writer.writerow(asdict(record))
                counts[record.disposition] += 1
                nodes += 1
            handle.flush()
            write_checkpoint(checkpoint, "running", row_index, nodes, started)
            if row_index % args.progress_rows == 0 or row_index == len(rows):
                print(
                    f"[r33] rows={row_index}/{len(rows)} nodes={nodes} elapsed={time.monotonic() - started:.2f}s",
                    flush=True,
                )
    write_checkpoint(checkpoint, "complete", len(rows), nodes, started)
    write_summary(
        summary,
        status="complete exact computation",
        max_n=args.max_n,
        rows=len(rows),
        nodes=nodes,
        counts=counts,
        output_csv=output_csv,
        checkpoint=checkpoint,
        log_path=log_path,
    )
    print(f"[r33] complete summary={summary}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, required=True)
    parser.add_argument("--progress-rows", type=int, default=25)
    parser.add_argument("--output-csv", required=True)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--log-path", required=True)
    return parser


if __name__ == "__main__":
    run(build_parser().parse_args())
