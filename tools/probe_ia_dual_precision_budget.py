"""Precision audit for direct backward dual-carry evaluation.

For a cap cut ``k`` and proposed zero interval ending at ``t``, testing the
zero-run congruence needs ``r_t mod 3**(t-k)``.  Computing that residue by the
R20 backward recurrence through the remaining ``u-t`` odd blocks loses one
ternary digit per block, so the direct method needs working exponent
``(t-k) + (u-t) = u-k``.  This probe records that exact exponent and a rigorous
bit-memory lower bound on cataloged positive-denominator rows.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from dataclasses import asdict, dataclass
from decimal import ROUND_FLOOR, Decimal, localcontext
from pathlib import Path


@dataclass(frozen=True)
class PrecisionBudgetRecord:
    row_type: str
    catalog_k: int
    catalog_j: int
    n: int
    u: int
    epsilon: str
    hercher_covered: bool
    ab_envelope_est: str
    cap_numerator: int
    cap_denominator: int
    cap_target_b0: int
    contact_phase_k: int
    aligned_cut_b: int
    suffix_odd_blocks: int
    direct_required_ternary_exponent: int
    rigorous_minimum_state_bits: int
    rigorous_minimum_state_bytes: int
    estimated_exact_state_bits: int
    estimated_state_gib: str


def ceil_div(numerator: int, denominator: int) -> int:
    """Return exact ceiling division for a positive denominator."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -(-numerator // denominator)


def aligned_cap_cut(n: int, u: int, cap_numerator: int, cap_denominator: int) -> tuple[int, int, int]:
    """Return ``(B0, k, B_k)`` for the first one-bit cut above the cap."""
    if not 0 < cap_numerator < cap_denominator:
        raise ValueError("cap fraction must lie strictly between zero and one")
    cap_target = ceil_div(cap_numerator * n, cap_denominator)
    phase = ceil_div(cap_target * u, n)
    aligned_cut = (phase * n) // u
    if aligned_cut < cap_target:
        raise ArithmeticError("aligned mechanical cut lies below cap target")
    return cap_target, phase, aligned_cut


def estimated_state_bits(ternary_exponent: int) -> int:
    """Return a high-precision numerical bit length for ``3**exponent``."""
    with localcontext() as context:
        context.prec = 100
        log2_three = Decimal(3).ln() / Decimal(2).ln()
        return int((Decimal(ternary_exponent) * log2_three).to_integral_value(rounding=ROUND_FLOOR)) + 1


def budget_record(
    row: dict[str, str],
    *,
    cap_numerator: int,
    cap_denominator: int,
) -> PrecisionBudgetRecord:
    """Return the direct-recurrence precision budget for one catalog row."""
    n = int(row["n"])
    u = int(row["u"])
    cap_target, phase, aligned_cut = aligned_cap_cut(n, u, cap_numerator, cap_denominator)
    suffix_blocks = u - phase
    minimum_bits = ceil_div(3 * suffix_blocks, 2)
    minimum_bytes = ceil_div(minimum_bits, 8)
    exact_bits_estimate = estimated_state_bits(suffix_blocks)
    with localcontext() as context:
        context.prec = 40
        gib = Decimal(exact_bits_estimate) / Decimal(8 * 2**30)
    return PrecisionBudgetRecord(
        row_type=row["row_type"],
        catalog_k=int(row["k"]),
        catalog_j=int(row["j"]),
        n=n,
        u=u,
        epsilon=row["epsilon"],
        hercher_covered=row["hercher_covered"] == "True",
        ab_envelope_est=row["ab_envelope_est"],
        cap_numerator=cap_numerator,
        cap_denominator=cap_denominator,
        cap_target_b0=cap_target,
        contact_phase_k=phase,
        aligned_cut_b=aligned_cut,
        suffix_odd_blocks=suffix_blocks,
        direct_required_ternary_exponent=suffix_blocks,
        rigorous_minimum_state_bits=minimum_bits,
        rigorous_minimum_state_bytes=minimum_bytes,
        estimated_exact_state_bits=exact_bits_estimate,
        estimated_state_gib=str(gib),
    )


def write_checkpoint(
    path: Path,
    *,
    status: str,
    attempted: int,
    accepted: int,
    last_row: tuple[int, int] | None,
    classes: Counter[str],
    started: float,
) -> None:
    payload = {
        "status": status,
        "attempted": attempted,
        "accepted": accepted,
        "last_row": last_row,
        "envelope_classes": dict(sorted(classes.items())),
        "elapsed_seconds": time.monotonic() - started,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")


def write_summary(
    path: Path,
    *,
    status: str,
    records: list[PrecisionBudgetRecord],
    output_csv: Path,
    checkpoint: Path,
    log_path: Path,
) -> None:
    hot = [record for record in records if record.ab_envelope_est == "hot_candidate"]
    first_hot = min(hot, key=lambda record: record.n) if hot else None
    lines = [
        "# IA Dual-Carry Direct-Recurrence Precision Audit",
        "",
        f"Status: {status}",
        "",
        f"- positive-denominator catalog rows: `{len(records)}`",
        f"- hot-candidate rows: `{len(hot)}`",
    ]
    if first_hot is not None:
        lines.extend(
            (
                f"- first hot row: `({first_hot.n}, {first_hot.u})`",
                f"- direct quarter-cap working exponent there: `3**{first_hot.direct_required_ternary_exponent}`",
                f"- rigorous state lower bound there: `{first_hot.rigorous_minimum_state_bytes}` bytes",
                f"- numerical full-state estimate there: `{first_hot.estimated_state_gib}` GiB",
            )
        )
    lines.extend(
        (
            "",
            "For the direct R20 backward recurrence, testing a zero interval of",
            "length `L` requires `r_t mod 3**L`; deriving that residue through",
            "the remaining `c` odd blocks requires exponent `L+c=u-k`. A fixed",
            "trial depth therefore does not reduce the direct method's linear",
            "precision requirement. This is a method-specific precision audit,",
            "not an impossibility result for other representations.",
            "",
            f"- raw records: [`{output_csv.name}`]({output_csv.name})",
            f"- checkpoint: [`{checkpoint.name}`]({checkpoint.name})",
            f"- log: [`{log_path.name}`]({log_path.name})",
            "",
        )
    )
    path.write_text("\n".join(lines))


def run(args: argparse.Namespace) -> None:
    """Run the streaming catalog precision audit."""
    catalog = Path(args.catalog)
    output_csv = Path(args.output_csv)
    checkpoint = Path(args.checkpoint)
    summary = Path(args.summary)
    log_path = Path(args.log_path)
    for path in (output_csv, checkpoint, summary, log_path):
        path.parent.mkdir(parents=True, exist_ok=True)

    started = time.monotonic()
    attempted = 0
    records: list[PrecisionBudgetRecord] = []
    classes: Counter[str] = Counter()
    print(f"[dual-precision] catalog={catalog} output={output_csv}", flush=True)

    with catalog.open(newline="") as source, output_csv.open("w", newline="") as target:
        reader = csv.DictReader(source)
        writer = csv.DictWriter(target, fieldnames=list(PrecisionBudgetRecord.__dataclass_fields__))
        writer.writeheader()
        target.flush()
        write_checkpoint(
            checkpoint,
            status="running",
            attempted=0,
            accepted=0,
            last_row=None,
            classes=classes,
            started=started,
        )
        try:
            for row in reader:
                attempted += 1
                if row["D_positive"] != "True":
                    continue
                record = budget_record(
                    row,
                    cap_numerator=args.cap_numerator,
                    cap_denominator=args.cap_denominator,
                )
                writer.writerow(asdict(record))
                target.flush()
                records.append(record)
                classes[record.ab_envelope_est] += 1
                write_checkpoint(
                    checkpoint,
                    status="running",
                    attempted=attempted,
                    accepted=len(records),
                    last_row=(record.n, record.u),
                    classes=classes,
                    started=started,
                )
                print(
                    f"[dual-precision] attempted={attempted} accepted={len(records)} "
                    f"row=({record.n},{record.u}) exponent={record.direct_required_ternary_exponent}",
                    flush=True,
                )
        except BaseException:
            write_checkpoint(
                checkpoint,
                status="failed",
                attempted=attempted,
                accepted=len(records),
                last_row=(records[-1].n, records[-1].u) if records else None,
                classes=classes,
                started=started,
            )
            write_summary(
                summary,
                status="failed partial computation",
                records=records,
                output_csv=output_csv,
                checkpoint=checkpoint,
                log_path=log_path,
            )
            raise

    write_checkpoint(
        checkpoint,
        status="complete",
        attempted=attempted,
        accepted=len(records),
        last_row=(records[-1].n, records[-1].u) if records else None,
        classes=classes,
        started=started,
    )
    write_summary(
        summary,
        status="complete exact integer audit with labeled numerical bit estimate",
        records=records,
        output_csv=output_csv,
        checkpoint=checkpoint,
        log_path=log_path,
    )
    print(f"[dual-precision] complete records={len(records)}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", default="data/convergents_log2_3.csv")
    parser.add_argument("--cap-numerator", type=int, default=1)
    parser.add_argument("--cap-denominator", type=int, default=4)
    parser.add_argument("--output-csv", required=True)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--log-path", required=True)
    return parser


if __name__ == "__main__":
    run(build_parser().parse_args())
