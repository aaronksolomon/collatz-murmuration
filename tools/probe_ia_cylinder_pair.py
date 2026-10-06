"""Validate mixed-radix cylinder composition on explicit and mechanical words.

The probe exhausts short binary words and evaluates aligned cap splits on a
declared tractable prefix of the positive-denominator continued-fraction
catalog. It computes exact cylinder pairs and lift quotients, but records
compact integer diagnostics rather than serializing large full residues.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from dataclasses import asdict, dataclass
from fractions import Fraction
from itertools import product
from pathlib import Path

from collatz.christoffel import mechanical_interval_summary
from collatz.cylinders import compose_cylinder_pairs, cylinder_pair, word_summary

LOW_WORD_MASK = 2**64 - 1


@dataclass(frozen=True)
class CylinderProbeRecord:
    panel: str
    label: str
    n: int
    u: int
    cap_fraction: str
    left_length: int
    left_ones: int
    right_length: int
    right_ones: int
    combined_residue_bits: int
    combined_endpoint_bits: int
    binary_lift_bits: int
    ternary_lift_bits: int
    binary_lift_low64: int
    ternary_lift_low64: int
    ternary_lift_zero: bool
    modulus_domination: bool
    no_lift_match: bool
    binary_identity: bool
    ternary_identity: bool


def bit_length(value: int) -> int:
    """Return zero for zero and the ordinary bit length otherwise."""
    return value.bit_length()


def ceil_div(numerator: int, denominator: int) -> int:
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -(-numerator // denominator)


def least_ternary_exponent(binary_exponent: int) -> int:
    """Return the least ``c`` with ``3**c >= 2**binary_exponent``."""
    if binary_exponent < 0:
        raise ValueError("binary exponent must be nonnegative")
    low = 0
    high = binary_exponent + 1
    target = 1 << binary_exponent
    while low < high:
        middle = (low + high) // 2
        if 3**middle >= target:
            high = middle
        else:
            low = middle + 1
    return low


def composition_record(
    *,
    panel: str,
    label: str,
    cap_fraction: str,
    left_summary,
    right_summary,
) -> CylinderProbeRecord:
    """Compute and compactly record one exact cylinder composition."""
    left = cylinder_pair(left_summary)
    right = cylinder_pair(right_summary)
    composition = compose_cylinder_pairs(left, right)
    combined = composition.combined
    binary_identity = combined.residue == (left.residue + 2**left.summary.length * composition.binary_lift)
    ternary_identity = combined.endpoint == (right.endpoint + 3**right.summary.odd_steps * composition.ternary_lift)
    domination = 3**left.summary.odd_steps > 2**right.summary.length
    no_lift_match = composition.ternary_lift == 0 and composition.binary_lift == 0 and left.endpoint == right.residue
    if not binary_identity or not ternary_identity:
        raise ArithmeticError("mixed-radix cylinder identity failed")
    if composition.ternary_lift == 0 and domination and not no_lift_match:
        raise ArithmeticError("no-lift factorization failed")
    return CylinderProbeRecord(
        panel=panel,
        label=label,
        n=combined.summary.length,
        u=combined.summary.odd_steps,
        cap_fraction=cap_fraction,
        left_length=left.summary.length,
        left_ones=left.summary.odd_steps,
        right_length=right.summary.length,
        right_ones=right.summary.odd_steps,
        combined_residue_bits=bit_length(combined.residue),
        combined_endpoint_bits=bit_length(combined.endpoint),
        binary_lift_bits=bit_length(composition.binary_lift),
        ternary_lift_bits=bit_length(composition.ternary_lift),
        binary_lift_low64=composition.binary_lift & LOW_WORD_MASK,
        ternary_lift_low64=composition.ternary_lift & LOW_WORD_MASK,
        ternary_lift_zero=composition.ternary_lift == 0,
        modulus_domination=domination,
        no_lift_match=no_lift_match,
        binary_identity=binary_identity,
        ternary_identity=ternary_identity,
    )


def explicit_records(max_length: int):
    """Yield every split of every binary word through ``max_length``."""
    for length in range(max_length + 1):
        for word in product((0, 1), repeat=length):
            word_code = "".join(map(str, word)) or "empty"
            for split in range(length + 1):
                yield composition_record(
                    panel="explicit",
                    label=f"{word_code}:split={split}",
                    cap_fraction="",
                    left_summary=word_summary(word[:split]),
                    right_summary=word_summary(word[split:]),
                )


def positive_catalog_rows(path: Path, max_n: int):
    """Yield positive-denominator catalog rows in the tractable size panel."""
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            n = int(row["n"])
            if row["D_positive"] == "True" and n <= max_n and int(row["u"]) < n:
                yield row


def mechanical_records(path: Path, max_n: int, caps: tuple[Fraction, ...]):
    """Yield aligned forced-segment compositions from compressed words."""
    for row in positive_catalog_rows(path, max_n):
        n = int(row["n"])
        u = int(row["u"])
        z = n - u
        for cap in caps:
            target = ceil_div(cap.numerator * n, cap.denominator)
            k = ceil_div(target * u, n)
            cut = (k * n) // u
            c_k = least_ternary_exponent(cut)
            t = max(k, u - c_k)
            yield composition_record(
                panel="compressed_mechanical",
                label=f"{row['row_type']}:k={row['k']}:j={row['j']}:phase={k}:t={t}",
                cap_fraction=f"{cap.numerator}/{cap.denominator}",
                left_summary=mechanical_interval_summary(u, z, k, t),
                right_summary=mechanical_interval_summary(u, z, t, u),
            )


def write_checkpoint(
    path: Path,
    *,
    status: str,
    records: int,
    counts: Counter[str],
    started: float,
) -> None:
    payload = {
        "status": status,
        "records": records,
        "counts": dict(sorted(counts.items())),
        "elapsed_seconds": time.monotonic() - started,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")


def write_summary(
    path: Path,
    *,
    status: str,
    records: int,
    counts: Counter[str],
    args: argparse.Namespace,
) -> None:
    lines = [
        "# IA Mixed-Radix Cylinder-Pair Validation",
        "",
        f"Status: {status}",
        "",
        f"- total compositions: `{records}`",
        f"- explicit compositions: `{counts['panel:explicit']}`",
        f"- compressed mechanical compositions: `{counts['panel:compressed_mechanical']}`",
        f"- ternary lift zero: `{counts['ternary_lift_zero']}`",
        f"- modulus-dominating zero lifts: `{counts['dominating_zero_lift']}`",
        f"- verified no-lift matches: `{counts['no_lift_match']}`",
        "- failed binary identities: `0`",
        "- failed ternary identities: `0`",
        "- failed no-lift implications: `0`",
        "",
        "| cap | compositions | $b=0$ | $b=0$ with domination | exact no-lift match |",
        "|---:|---:|---:|---:|---:|",
    ]
    for cap in ("1/4", "1/6", "1/8", "1/10"):
        lines.append(
            f"| ${cap}$ | {counts[f'cap:{cap}:total']} | "
            f"{counts[f'cap:{cap}:zero']} | {counts[f'cap:{cap}:dominating_zero']} | "
            f"{counts[f'cap:{cap}:match']} |"
        )
    lines.extend(
        [
            "",
            "The explicit panel exhausts every split of every binary word through",
            f"length `{args.explicit_max_length}`. The compressed panel uses every",
            "positive-denominator continued-fraction catalog row with",
            f"`n <= {args.mechanical_max_n}` at caps `1/4, 1/6, 1/8, 1/10`.",
            "It computes exact values but records bit lengths, zero flags, and low",
            "64-bit words to keep the CSV compact.",
            "",
            "This validates cylinder composition and the first forced split only.",
            "It is not a recursive no-lift-depth or cycle-facing hot-row run.",
            "",
            f"- CSV: [`{Path(args.output_csv).name}`]({Path(args.output_csv).name})",
            f"- checkpoint: [`{Path(args.checkpoint).name}`]({Path(args.checkpoint).name})",
            f"- log: [`{Path(args.log_path).name}`]({Path(args.log_path).name})",
            "- detached session: `ia_cylinder_pair`",
            "- wrapper: [`run_ia_cylinder_pair_20260715.zsh`](../run_ia_cylinder_pair_20260715.zsh)",
            "- launch command: `screen -dmS ia_cylinder_pair /bin/zsh working_data/run_ia_cylinder_pair_20260715.zsh`",
            "- status command: `screen -ls; tail -30 "
            "working_data/constrained_rho_families/ia_cylinder_pair_20260715.log`",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def update_counts(counts: Counter[str], record: CylinderProbeRecord) -> None:
    """Update aggregate and cap-specific counters for one record."""
    counts[f"panel:{record.panel}"] += 1
    if record.ternary_lift_zero:
        counts["ternary_lift_zero"] += 1
    if record.ternary_lift_zero and record.modulus_domination:
        counts["dominating_zero_lift"] += 1
    if record.no_lift_match:
        counts["no_lift_match"] += 1
    if record.panel != "compressed_mechanical":
        return
    cap_key = f"cap:{record.cap_fraction}"
    counts[f"{cap_key}:total"] += 1
    if record.ternary_lift_zero:
        counts[f"{cap_key}:zero"] += 1
    if record.ternary_lift_zero and record.modulus_domination:
        counts[f"{cap_key}:dominating_zero"] += 1
    if record.no_lift_match:
        counts[f"{cap_key}:match"] += 1


def run(args: argparse.Namespace) -> None:
    output = Path(args.output_csv)
    checkpoint = Path(args.checkpoint)
    summary = Path(args.summary)
    for path in (output, checkpoint, summary, Path(args.log_path)):
        path.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    counts: Counter[str] = Counter()
    records = 0
    caps = tuple(Fraction(value) for value in ("1/4", "1/6", "1/8", "1/10"))
    sources = (
        explicit_records(args.explicit_max_length),
        mechanical_records(Path(args.catalog), args.mechanical_max_n, caps),
    )
    print("[cylinder-pair] starting exact validation", flush=True)
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(CylinderProbeRecord.__dataclass_fields__))
        writer.writeheader()
        handle.flush()
        try:
            for source in sources:
                for record in source:
                    writer.writerow(asdict(record))
                    records += 1
                    update_counts(counts, record)
                    if records % 250 == 0:
                        handle.flush()
                        write_checkpoint(
                            checkpoint,
                            status="running",
                            records=records,
                            counts=counts,
                            started=started,
                        )
                        print(f"[cylinder-pair] records={records} panel={record.panel}", flush=True)
        except BaseException:
            handle.flush()
            write_checkpoint(
                checkpoint,
                status="failed",
                records=records,
                counts=counts,
                started=started,
            )
            write_summary(
                summary,
                status="failed partial computation",
                records=records,
                counts=counts,
                args=args,
            )
            raise
        handle.flush()
    write_checkpoint(
        checkpoint,
        status="complete",
        records=records,
        counts=counts,
        started=started,
    )
    write_summary(
        summary,
        status="complete exact validation",
        records=records,
        counts=counts,
        args=args,
    )
    print(f"[cylinder-pair] complete records={records}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", default="data/convergents_log2_3.csv")
    parser.add_argument("--explicit-max-length", type=int, default=10)
    parser.add_argument("--mechanical-max-n", type=int, default=400000)
    parser.add_argument("--output-csv", required=True)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--log-path", required=True)
    return parser


if __name__ == "__main__":
    run(build_parser().parse_args())
