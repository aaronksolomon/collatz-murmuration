"""Exact dual-address diagnostics for mechanical IA contact cuts.

The probe records the R20 ternary carry address, the R21 cap-forced zero
interval, and the R22 cross-radix pin.  It reports exact outcomes without
selecting a proof route or interpreting program priority.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import multiprocessing
import sys
import time
from collections import Counter
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any, Callable

from collatz.christoffel import mechanical_ab_numerator, mechanical_interval_weight_sum
from tools.probe_ia_contact_cut import mechanical_word, rho_prefixes, rho_suffixes
from tools.probe_ia_width_band import VERIFIED_BASIN, parse_rows, positive_ab_rows

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

LOG2_3 = math.log2(3)


@dataclass(frozen=True)
class SuffixState:
    cut_b: int
    suffix_length: int
    suffix_ones: int
    numerator: int
    residue: int
    endpoint: int


@dataclass(frozen=True)
class DualContactRecord:
    n: int
    u: int
    z: int
    catalog_family: str
    evidence_class: str
    k: int
    cut_b: int
    suffix_length: int
    suffix_ones: int
    suffix_residue: int
    suffix_endpoint_h: int
    endpoint_bit_length: int
    cap_valid: bool
    above_verified_basin: bool
    gap_witness: bool
    q_k: int
    q_matches_ternary_address: bool
    first_nonzero_offset_z: int
    carry_word_all_zero: bool
    ternary_tail_length: int
    first_nonzero_digit: int
    c_k: int
    t_k: int
    interval_length_l: int
    cut_t: int
    segment_length_d: int
    suffix_length_t: int
    forced_zero_run_holds: bool
    zero_run_excess: int
    ternary_modulus_dominates: bool
    binary_residue_t: int
    ternary_pinned_residue: int
    zero_run_congruence_valid: bool
    cross_radix_exact_agreement: bool
    endpoint_h_t: int
    endpoint_equality: bool
    disposition: str


def least_ternary_exponent(binary_exponent: int) -> int:
    """Return the least ``c`` with ``3**c >= 2**binary_exponent`` exactly."""
    if binary_exponent < 0:
        raise ValueError("binary exponent must be nonnegative")
    if binary_exponent == 0:
        return 0
    exponent = max(0, int(binary_exponent / LOG2_3))
    target = 1 << binary_exponent
    while 3**exponent < target:
        exponent += 1
    while exponent and 3 ** (exponent - 1) >= target:
        exponent -= 1
    return exponent


def ternary_digit_length(value: int) -> int:
    """Return the exact number of base-3 digits of a nonnegative integer."""
    if value < 0:
        raise ValueError("value must be nonnegative")
    if value == 0:
        return 0
    exponent = max(0, int((value.bit_length() - 1) / LOG2_3))
    while 3 ** (exponent + 1) <= value:
        exponent += 1
    while 3**exponent > value:
        exponent -= 1
    return exponent + 1


def suffix_state_from_numerator(n: int, u: int, k: int, numerator: int) -> SuffixState:
    """Build the exact binary residue and dual endpoint for suffix ``k``."""
    if not 0 <= k <= u:
        raise ValueError("suffix phase must satisfy 0 <= k <= u")
    cut_b = (k * n) // u
    suffix_length = n - cut_b
    suffix_ones = u - k
    if suffix_length == 0:
        return SuffixState(cut_b, 0, 0, 0, 0, 0)
    modulus = 1 << suffix_length
    residue = (-numerator * pow(3, -suffix_ones, modulus)) % modulus
    endpoint = (3**suffix_ones * residue + numerator) // modulus
    return SuffixState(cut_b, suffix_length, suffix_ones, numerator, residue, endpoint)


def catalog_families(path: Path) -> dict[tuple[int, int], str]:
    """Return compact continued-fraction family labels keyed by row."""
    if not path.exists():
        return {}
    result: dict[tuple[int, int], str] = {}
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            result[(int(row["n"]), int(row["u"]))] = (
                f"{row['row_type']}:k={row['k']}:j={row['j']}:{row['ab_envelope_est']}"
            )
    return result


def evidence_class(
    *,
    cut_b: int,
    mechanical_numerator: int,
    denominator: int,
    catalog_family: str,
) -> str:
    """Return the requested mutually exclusive evidence stratum."""
    if cut_b <= 71:
        return "b_at_most_71"
    if mechanical_numerator < VERIFIED_BASIN * denominator:
        return "mechanical_ceiling_below_basin"
    if catalog_family:
        return "near_critical_catalog_family"
    return "other_ab_row"


def validate_dual_components(
    *,
    derived_next_residue: int,
    expected_next_residue: int,
    endpoint: int,
    suffix_ones: int,
    cut_b: int,
    forced_zero_run: bool,
    interval_length: int,
    endpoint_equality: bool,
    congruence_valid: bool,
    modulus_dominates: bool,
    exact_agreement: bool,
) -> None:
    """Check the exact R20--R22 invariants used by one record."""
    failures = (
        (derived_next_residue == expected_next_residue, "backward block recurrence gives the wrong next residue"),
        (endpoint < 3**suffix_ones, "dual endpoint is outside its ternary cylinder"),
        (not (endpoint < 2**cut_b) or forced_zero_run, "cap-valid endpoint violates the forced zero run"),
        (
            not (forced_zero_run and interval_length > 0) or endpoint_equality,
            "zero carry run does not preserve the endpoint",
        ),
        (
            not (forced_zero_run and interval_length > 0) or congruence_valid,
            "zero carry run violates the ternary congruence",
        ),
        (
            not (forced_zero_run and modulus_dominates) or exact_agreement,
            "dominating ternary modulus fails exact pinning",
        ),
    )
    for valid, message in failures:
        if not valid:
            raise ArithmeticError(message)


def build_dual_record(
    n: int,
    u: int,
    k: int,
    *,
    state_at: Callable[[int], SuffixState],
    segment_numerator: Callable[[int, int], int],
    mechanical_numerator: int,
    catalog_family: str,
) -> DualContactRecord:
    """Return all exact dual-address fields for one contact cut."""
    state = state_at(k)
    denominator = 2**n - 3**u
    next_cut = ((k + 1) * n) // u
    block_length = next_cut - state.cut_b
    block_output, remainder = divmod(3 * state.residue + 1, 2**block_length)
    if remainder:
        raise ArithmeticError("mechanical residue does not traverse its first block")
    next_suffix_length = n - next_cut
    q_k, derived_next_residue = divmod(block_output, 2**next_suffix_length)
    if q_k not in (0, 1, 2):
        raise ArithmeticError("dual carry digit is outside {0,1,2}")

    tail_length = ternary_digit_length(state.endpoint)
    first_nonzero_offset = state.suffix_ones - tail_length
    all_zero = tail_length == 0
    first_nonzero_digit = 0 if all_zero else state.endpoint // 3 ** (tail_length - 1)
    q_matches = q_k == (0 if first_nonzero_offset else first_nonzero_digit)

    c_k = least_ternary_exponent(state.cut_b)
    t_k = u - c_k
    interval_length = t_k - k
    cut_t = (t_k * n) // u if 0 <= t_k <= u else -1
    suffix_length_t = n - cut_t if cut_t >= 0 else -1
    forced_zero_run = interval_length <= 0 or first_nonzero_offset >= interval_length
    zero_run_excess = first_nonzero_offset - max(0, interval_length)

    if interval_length > 0:
        state_t = state_at(t_k)
        segment_length = state_t.cut_b - state.cut_b
        segment_rho = segment_numerator(k, t_k)
        ternary_modulus = 3**interval_length
        ternary_pinned = (pow(2, -segment_length, ternary_modulus) * segment_rho) % ternary_modulus
        modulus_dominates = ternary_modulus > 2**state_t.suffix_length
        congruence_valid = (state_t.residue - ternary_pinned) % ternary_modulus == 0
        exact_agreement = modulus_dominates and state_t.residue == ternary_pinned
        endpoint_equality = state.endpoint == state_t.endpoint
        binary_residue_t = state_t.residue
        endpoint_h_t = state_t.endpoint
    else:
        segment_length = 0
        modulus_dominates = False
        binary_residue_t = state.residue
        ternary_pinned = state.residue
        congruence_valid = True
        exact_agreement = False
        endpoint_h_t = state.endpoint
        endpoint_equality = True

    validate_dual_components(
        derived_next_residue=derived_next_residue,
        expected_next_residue=state_at(k + 1).residue,
        endpoint=state.endpoint,
        suffix_ones=state.suffix_ones,
        cut_b=state.cut_b,
        forced_zero_run=forced_zero_run,
        interval_length=interval_length,
        endpoint_equality=endpoint_equality,
        congruence_valid=congruence_valid,
        modulus_dominates=modulus_dominates,
        exact_agreement=exact_agreement,
    )

    cap_valid = state.endpoint < 2**state.cut_b
    above_basin = state.endpoint >= VERIFIED_BASIN
    gap_witness = cap_valid and above_basin
    if gap_witness:
        disposition = "cross_radix_gap_witness"
    elif cap_valid:
        disposition = "cap_valid_below_basin"
    else:
        disposition = "not_below_cut_cap"

    return DualContactRecord(
        n=n,
        u=u,
        z=n - u,
        catalog_family=catalog_family,
        evidence_class=evidence_class(
            cut_b=state.cut_b,
            mechanical_numerator=mechanical_numerator,
            denominator=denominator,
            catalog_family=catalog_family,
        ),
        k=k,
        cut_b=state.cut_b,
        suffix_length=state.suffix_length,
        suffix_ones=state.suffix_ones,
        suffix_residue=state.residue,
        suffix_endpoint_h=state.endpoint,
        endpoint_bit_length=state.endpoint.bit_length(),
        cap_valid=cap_valid,
        above_verified_basin=above_basin,
        gap_witness=gap_witness,
        q_k=q_k,
        q_matches_ternary_address=q_matches,
        first_nonzero_offset_z=first_nonzero_offset,
        carry_word_all_zero=all_zero,
        ternary_tail_length=tail_length,
        first_nonzero_digit=first_nonzero_digit,
        c_k=c_k,
        t_k=t_k,
        interval_length_l=interval_length,
        cut_t=cut_t,
        segment_length_d=segment_length,
        suffix_length_t=suffix_length_t,
        forced_zero_run_holds=forced_zero_run,
        zero_run_excess=zero_run_excess,
        ternary_modulus_dominates=modulus_dominates,
        binary_residue_t=binary_residue_t,
        ternary_pinned_residue=ternary_pinned,
        zero_run_congruence_valid=congruence_valid,
        cross_radix_exact_agreement=exact_agreement,
        endpoint_h_t=endpoint_h_t,
        endpoint_equality=endpoint_equality,
        disposition=disposition,
    )


def expanded_row_records(
    n: int,
    u: int,
    *,
    catalog_family: str,
) -> tuple[DualContactRecord, ...]:
    """Return every ``3B<n`` contact record using one expanded row context."""
    word = mechanical_word(n, u)
    prefixes = rho_prefixes(word)
    suffixes = rho_suffixes(word)
    cache: dict[int, SuffixState] = {}

    def state_at(phase: int) -> SuffixState:
        if phase not in cache:
            cut = (phase * n) // u
            cache[phase] = suffix_state_from_numerator(n, u, phase, suffixes[cut])
        return cache[phase]

    def segment_numerator(start: int, stop: int) -> int:
        cut_start = (start * n) // u
        cut_stop = (stop * n) // u
        return (prefixes[cut_stop] - 3 ** (stop - start) * prefixes[cut_start]) // 2**cut_start

    records: list[DualContactRecord] = []
    for k in range(1, u):
        if 3 * ((k * n) // u) >= n:
            break
        records.append(
            build_dual_record(
                n,
                u,
                k,
                state_at=state_at,
                segment_numerator=segment_numerator,
                mechanical_numerator=prefixes[n],
                catalog_family=catalog_family,
            )
        )
    return tuple(records)


def compressed_record(n: int, u: int, k: int, *, catalog_family: str) -> DualContactRecord:
    """Return one aligned-cut record without expanding the mechanical word."""
    z = n - u
    cache: dict[int, SuffixState] = {}

    def state_at(phase: int) -> SuffixState:
        if phase not in cache:
            if phase == u:
                numerator = 0
            else:
                cut = (phase * n) // u
                numerator = mechanical_interval_weight_sum(u, z, phase, u) // 2**cut
            cache[phase] = suffix_state_from_numerator(n, u, phase, numerator)
        return cache[phase]

    def segment_numerator(start: int, stop: int) -> int:
        if start == stop:
            return 0
        cut = (start * n) // u
        weight_sum = mechanical_interval_weight_sum(u, z, start, stop)
        return weight_sum // (2**cut * 3 ** (u - stop))

    return build_dual_record(
        n,
        u,
        k,
        state_at=state_at,
        segment_numerator=segment_numerator,
        mechanical_numerator=mechanical_ab_numerator(u, z),
        catalog_family=catalog_family,
    )


def write_checkpoint(
    path: Path,
    *,
    status: str,
    rows_attempted: int,
    cuts_recorded: int,
    last_row: tuple[int, int] | None,
    dispositions: Counter[str],
    evidence: Counter[str],
    started: float,
) -> None:
    payload = {
        "status": status,
        "rows_attempted": rows_attempted,
        "cuts_recorded": cuts_recorded,
        "last_row": last_row,
        "dispositions": dict(sorted(dispositions.items())),
        "evidence_classes": dict(sorted(evidence.items())),
        "elapsed_seconds": time.monotonic() - started,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")


def heartbeat_process(
    stopped: Any,
    interval_seconds: float,
    checkpoint: Path,
    rows_attempted: int,
    cuts_recorded: int,
    row: tuple[int, int],
    dispositions: Counter[str],
    evidence: Counter[str],
    started: float,
    k: int,
) -> None:
    """Refresh the log and checkpoint independently of exact arithmetic."""
    while not stopped.wait(interval_seconds):
        write_checkpoint(
            checkpoint,
            status="running",
            rows_attempted=rows_attempted,
            cuts_recorded=cuts_recorded,
            last_row=row,
            dispositions=dispositions,
            evidence=evidence,
            started=started,
        )
        print(
            f"[heartbeat] row={row} k={k} cuts={cuts_recorded} elapsed={time.monotonic() - started:.2f}s",
            flush=True,
        )


def compressed_record_with_heartbeat(
    n: int,
    u: int,
    k: int,
    *,
    catalog_family: str,
    interval_seconds: float,
    checkpoint: Path,
    rows_attempted: int,
    cuts_recorded: int,
    dispositions: Counter[str],
    evidence: Counter[str],
    started: float,
) -> DualContactRecord:
    """Evaluate one compressed record with a separate heartbeat process."""
    stopped = multiprocessing.Event()
    process = multiprocessing.Process(
        target=heartbeat_process,
        args=(
            stopped,
            interval_seconds,
            checkpoint,
            rows_attempted,
            cuts_recorded,
            (n, u),
            dispositions,
            evidence,
            started,
            k,
        ),
        daemon=True,
    )
    process.start()
    try:
        return compressed_record(n, u, k, catalog_family=catalog_family)
    finally:
        stopped.set()
        process.join()


def write_summary(
    path: Path,
    *,
    status: str,
    domain: str,
    rows: int,
    cuts: int,
    dispositions: Counter[str],
    evidence: Counter[str],
    max_zero_run: int,
    max_zero_fraction: float,
    output_csv: Path,
    checkpoint: Path,
    log_path: Path,
) -> None:
    lines = [
        "# IA Dual-Address Contact Diagnostic",
        "",
        f"Status: {status}",
        "",
        f"- domain: {domain}",
        f"- rows processed: `{rows}`",
        f"- cuts recorded: `{cuts}`",
        f"- maximum first-nonzero carry offset: `{max_zero_run}`",
        f"- maximum recorded offset divided by row odd count: `{max_zero_fraction:.17g}`",
        "",
        "## Dispositions",
        "",
    ]
    lines.extend(f"- `{key}`: `{value}`" for key, value in sorted(dispositions.items()))
    lines.extend(("", "## Evidence classes", ""))
    lines.extend(f"- `{key}`: `{value}`" for key, value in sorted(evidence.items()))
    lines.extend(
        (
            "",
            "## Artifacts",
            "",
            f"- raw records: [`{output_csv.name}`]({output_csv.name})",
            f"- checkpoint: [`{checkpoint.name}`]({checkpoint.name})",
            f"- log: [`{log_path.name}`]({log_path.name})",
            "",
            "All predicates are exact. The evidence classes separate small caps,",
            "rows whose mechanical ceiling is below the verified basin, cataloged",
            "near-critical families, and other AB rows. This diagnostic makes no",
            "research-program recommendation.",
            "",
        )
    )
    path.write_text("\n".join(lines))


def resolve_domain(args: argparse.Namespace) -> tuple[tuple[tuple[int, int], ...], Fraction | None, str]:
    """Resolve rows and cut selection."""
    if args.rows:
        fraction = Fraction(args.cap_fraction)
        if not 0 < fraction < Fraction(1, 3):
            raise ValueError("cap fraction must satisfy 0 < alpha < 1/3")
        return parse_rows(args.rows), fraction, f"declared rows at aligned cap `{fraction}`"
    return tuple(positive_ab_rows(args.max_n)), None, f"all positive-D AB rows through `n={args.max_n}`"


def run(args: argparse.Namespace) -> None:
    """Run the streaming dual-address diagnostic."""
    output_csv = Path(args.output_csv)
    checkpoint = Path(args.checkpoint)
    summary = Path(args.summary)
    log_path = Path(args.log_path)
    for path in (output_csv, checkpoint, summary, log_path):
        path.parent.mkdir(parents=True, exist_ok=True)

    rows, cap_fraction, domain = resolve_domain(args)
    families = catalog_families(Path(args.catalog))
    dispositions: Counter[str] = Counter()
    evidence: Counter[str] = Counter()
    started = time.monotonic()
    cuts_recorded = 0
    rows_attempted = 0
    max_zero_run = 0
    max_zero_fraction = 0.0
    print(f"[dual-contact] rows={len(rows)} domain={domain} output={output_csv}", flush=True)

    with output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(DualContactRecord.__dataclass_fields__))
        writer.writeheader()
        handle.flush()
        write_checkpoint(
            checkpoint,
            status="running",
            rows_attempted=0,
            cuts_recorded=0,
            last_row=None,
            dispositions=dispositions,
            evidence=evidence,
            started=started,
        )
        try:
            for n, u in rows:
                rows_attempted += 1
                family = families.get((n, u), "")
                if cap_fraction is None:
                    records = expanded_row_records(n, u, catalog_family=family)
                else:
                    target = -(-(cap_fraction.numerator * n) // cap_fraction.denominator)
                    k = -(-(target * u) // n)
                    records = (
                        compressed_record_with_heartbeat(
                            n,
                            u,
                            k,
                            catalog_family=family,
                            interval_seconds=args.progress_seconds,
                            checkpoint=checkpoint,
                            rows_attempted=rows_attempted,
                            cuts_recorded=cuts_recorded,
                            dispositions=dispositions,
                            evidence=evidence,
                            started=started,
                        ),
                    )
                for record in records:
                    writer.writerow(asdict(record))
                    cuts_recorded += 1
                    dispositions[record.disposition] += 1
                    evidence[record.evidence_class] += 1
                    max_zero_run = max(max_zero_run, record.first_nonzero_offset_z)
                    max_zero_fraction = max(
                        max_zero_fraction,
                        record.first_nonzero_offset_z / record.u,
                    )
                handle.flush()
                write_checkpoint(
                    checkpoint,
                    status="running",
                    rows_attempted=rows_attempted,
                    cuts_recorded=cuts_recorded,
                    last_row=(n, u),
                    dispositions=dispositions,
                    evidence=evidence,
                    started=started,
                )
                now = time.monotonic()
                print(
                    f"[dual-contact] rows={rows_attempted}/{len(rows)} cuts={cuts_recorded} "
                    f"row=({n},{u}) elapsed={now - started:.2f}s",
                    flush=True,
                )
        except BaseException:
            write_checkpoint(
                checkpoint,
                status="failed",
                rows_attempted=rows_attempted,
                cuts_recorded=cuts_recorded,
                last_row=rows[rows_attempted - 1] if rows_attempted else None,
                dispositions=dispositions,
                evidence=evidence,
                started=started,
            )
            write_summary(
                summary,
                status="failed partial computation",
                domain=domain,
                rows=rows_attempted,
                cuts=cuts_recorded,
                dispositions=dispositions,
                evidence=evidence,
                max_zero_run=max_zero_run,
                max_zero_fraction=max_zero_fraction,
                output_csv=output_csv,
                checkpoint=checkpoint,
                log_path=log_path,
            )
            raise

    write_checkpoint(
        checkpoint,
        status="complete",
        rows_attempted=rows_attempted,
        cuts_recorded=cuts_recorded,
        last_row=rows[-1] if rows else None,
        dispositions=dispositions,
        evidence=evidence,
        started=started,
    )
    write_summary(
        summary,
        status="complete exact computation",
        domain=domain,
        rows=rows_attempted,
        cuts=cuts_recorded,
        dispositions=dispositions,
        evidence=evidence,
        max_zero_run=max_zero_run,
        max_zero_fraction=max_zero_fraction,
        output_csv=output_csv,
        checkpoint=checkpoint,
        log_path=log_path,
    )
    print(f"[dual-contact] complete rows={rows_attempted} cuts={cuts_recorded}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    domain = parser.add_mutually_exclusive_group(required=True)
    domain.add_argument("--max-n", type=int)
    domain.add_argument("--rows")
    parser.add_argument("--cap-fraction", default="1/4")
    parser.add_argument("--catalog", default="data/convergents_log2_3.csv")
    parser.add_argument("--output-csv", required=True)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--log-path", required=True)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    return parser


if __name__ == "__main__":
    run(build_parser().parse_args())
