"""Audit block-positive ridge forcing certificates for L1B HSE records."""
# ruff: noqa: C901, E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import integer_shadow_values, parse_word, prefix_multipliers

BAD_MOTIFS = {
    ("00", "11"),
    ("00", "111"),
    ("001", "11"),
    ("010", "11"),
    ("100", "11"),
}


@dataclass(frozen=True)
class BlockCertificateRecord:
    """One block-positive certificate audit row."""

    length: int
    odd_steps: int
    start: int
    ridge_count: int
    lambda_value: float
    mu_value: float
    lower_window_slack: float
    upper_window_slack: float
    in_coefficient_window: int
    certificate_found: int
    certificate_cut_ridge: int
    certificate_blocks: int
    certificate_max_block_length: int
    certificate_min_block_scaled: float
    certificate_strict_blocks: int
    bad_motif_count: int
    bad_motif_absorbed_count: int
    bad_motif_max_absorber_length: int
    bad_motif_min_absorber_scaled: float
    max_psi_scaled_n: float
    word: str


@dataclass(frozen=True)
class BadMotifRecord:
    """One bad adjacent motif and its shortest positive right absorber."""

    length: int
    odd_steps: int
    start: int
    motif_index: int
    motif: str
    absorber_length: int
    absorber_scaled: float
    absorber_segments: str


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    if not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.6f}"


def _quantile(values: list[float], fraction: float) -> float:
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def _ridge_phases(ab_word: tuple[int, ...], ab_heights: tuple[Fraction, ...]) -> tuple[int, ...]:
    local_max = {
        phase
        for phase in range(len(ab_word))
        if ab_heights[phase] >= ab_heights[(phase - 1) % len(ab_word)]
        and ab_heights[phase] >= ab_heights[(phase + 1) % len(ab_word)]
    }
    block_ends = {phase for phase, bit in enumerate(ab_word) if bit == 0 and ab_word[(phase - 1) % len(ab_word)] == 1}
    if local_max != block_ends:
        raise ValueError(f"AB ridge descriptions disagree: {sorted(local_max ^ block_ends)[:8]}")
    return tuple(sorted(local_max))


def _segment_word(word: tuple[int, ...], start: int, stop: int) -> tuple[int, ...]:
    length = len(word)
    distance = (stop - start) % length
    return tuple(word[(start + offset) % length] for offset in range(distance))


def _block_forcing(
    psi_ext: list[int],
    gap_prefix: list[int],
    odd_prefix: list[int],
    start: int,
    stop_exclusive: int,
) -> int:
    """Return F for source segments [start, stop_exclusive)."""
    length_sum = gap_prefix[stop_exclusive] - gap_prefix[start]
    odd_sum = odd_prefix[stop_exclusive] - odd_prefix[start]
    return (2**length_sum) * psi_ext[stop_exclusive] - (3**odd_sum) * psi_ext[start]


def _find_partition(
    psi: tuple[int, ...],
    gaps: tuple[int, ...],
    odds: tuple[int, ...],
    *,
    max_block_length: int,
) -> tuple[int, int, int, int, int] | None:
    """Return cut, block count, max length, min block, strict count if found."""
    size = len(psi)
    psi_ext = [psi[index % size] for index in range(2 * size + 1)]
    gaps_ext = [gaps[index % size] for index in range(2 * size)]
    odds_ext = [odds[index % size] for index in range(2 * size)]
    gap_prefix = [0]
    odd_prefix = [0]
    for gap, odd in zip(gaps_ext, odds_ext, strict=True):
        gap_prefix.append(gap_prefix[-1] + gap)
        odd_prefix.append(odd_prefix[-1] + odd)

    for cut in range(size):
        end = cut + size
        # dp[pos] = (block_count, max_block_len, min_block, strict_count)
        dp: dict[int, tuple[int, int, int, int]] = {cut: (0, 0, 0, 0)}
        for pos in range(cut, end):
            if pos not in dp:
                continue
            block_count, max_len_seen, min_block_seen, strict_count = dp[pos]
            for nxt in range(pos + 1, min(end, pos + max_block_length) + 1):
                forcing = _block_forcing(psi_ext, gap_prefix, odd_prefix, pos, nxt)
                if forcing < 0:
                    continue
                new_min = forcing if block_count == 0 else min(min_block_seen, forcing)
                candidate = (
                    block_count + 1,
                    max(max_len_seen, nxt - pos),
                    new_min,
                    strict_count + int(forcing > 0),
                )
                previous = dp.get(nxt)
                if previous is None or (candidate[1], candidate[0], -candidate[2]) < (
                    previous[1],
                    previous[0],
                    -previous[2],
                ):
                    dp[nxt] = candidate
        result = dp.get(end)
        if result is not None and result[3] > 0:
            return (cut, *result)
    return None


def _score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
    max_block_length: int,
) -> tuple[BlockCertificateRecord | None, tuple[BadMotifRecord, ...]]:
    word = parse_word(row["word"])
    n = int(row["length"])
    u = int(row["odd_steps"])
    cap_bits = int(row["cap_bits"])
    suffix_stop = n - deficit_cap
    if suffix_stop <= cap_bits:
        raise ValueError("suffix window is empty")

    profile = cyclic_cocycle_profile(word)
    ab_word = uniform_ab_parity_vector(n, u)
    ab_profile = cyclic_cocycle_profile(ab_word)
    d_big = profile.denominator
    if d_big != ab_profile.denominator:
        raise AssertionError("row denominator mismatch")
    ab_floor = ab_profile.floor_coordinate
    m_num = int(ab_floor * d_big)
    if profile.floor_coordinate < floor_gate * ab_floor:
        return None, ()
    suffix_min_x = min(profile.fixed_points[index] for index in range(cap_bits, suffix_stop))
    if suffix_min_x <= upper_gate * ab_floor:
        return None, ()

    start = int(row["start"])
    terminal = int(row["terminal"])
    endpoint_delta = terminal - start
    shadow = integer_shadow_values(start, word)
    multipliers = prefix_multipliers(word)
    alpha = Fraction(endpoint_delta, 1) / (1 - profile.linear_part) / ab_floor
    q_values = tuple(Fraction(value, 1) / ab_floor for value in shadow[:-1])
    z_values = tuple(q + c * alpha for q, c in zip(q_values, multipliers[:-1], strict=True))
    if z_values != tuple(value / ab_floor for value in profile.fixed_points):
        raise AssertionError("shadow chart does not reconstruct fixed points")

    ab_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    ridges = _ridge_phases(ab_word, ab_heights)
    ab_nums = tuple(int(value * d_big) for value in ab_profile.fixed_points)
    word_nums = tuple(int(value * d_big) for value in profile.fixed_points)
    psi = tuple(20 * n * (ab_nums[phase] - word_nums[phase]) - (17 * n + 200) * m_num for phase in ridges)
    gaps: list[int] = []
    odds: list[int] = []
    segments: list[str] = []
    for index, ridge in enumerate(ridges):
        next_ridge = ridges[(index + 1) % len(ridges)]
        segment = _segment_word(word, ridge, next_ridge)
        gaps.append(len(segment))
        odds.append(sum(segment))
        segments.append("".join(str(bit) for bit in segment))

    partition = _find_partition(psi, tuple(gaps), tuple(odds), max_block_length=max_block_length)
    scale = 20 * m_num
    lambda_value = Fraction(d_big, m_num)
    mu_value = Fraction(17 * n + 200, 20 * n)
    lower_slack = lambda_value - Fraction(5, 27) * mu_value
    upper_slack = Fraction(17, 90) * mu_value - lambda_value

    bad_records: list[BadMotifRecord] = []
    bad_count = 0
    absorbed = 0
    max_absorber = 0
    min_absorber: int | None = None
    size = len(ridges)
    psi_ext = [psi[index % size] for index in range(2 * size + 1)]
    gap_ext = [gaps[index % size] for index in range(2 * size)]
    odd_ext = [odds[index % size] for index in range(2 * size)]
    gap_prefix = [0]
    odd_prefix = [0]
    for gap, odd in zip(gap_ext, odd_ext, strict=True):
        gap_prefix.append(gap_prefix[-1] + gap)
        odd_prefix.append(odd_prefix[-1] + odd)
    for index in range(size):
        motif = (segments[index], segments[(index + 1) % size])
        if motif not in BAD_MOTIFS:
            continue
        bad_count += 1
        absorber_length = 0
        absorber_value = 0
        for block_len in range(2, size + 1):
            forcing = _block_forcing(psi_ext, gap_prefix, odd_prefix, index, index + block_len)
            if forcing > 0:
                absorber_length = block_len
                absorber_value = forcing
                break
        if absorber_length:
            absorbed += 1
            max_absorber = max(max_absorber, absorber_length)
            min_absorber = absorber_value if min_absorber is None else min(min_absorber, absorber_value)
        bad_records.append(
            BadMotifRecord(
                length=n,
                odd_steps=u,
                start=start,
                motif_index=index,
                motif=f"{motif[0]}->{motif[1]}",
                absorber_length=absorber_length,
                absorber_scaled=float(Fraction(absorber_value, scale)) if absorber_length else float("nan"),
                absorber_segments=",".join(segments[(index + offset) % size] for offset in range(absorber_length)),
            )
        )

    if partition is None:
        cut = -1
        block_count = 0
        cert_max_len = 0
        min_block = 0
        strict_count = 0
    else:
        cut, block_count, cert_max_len, min_block, strict_count = partition

    return (
        BlockCertificateRecord(
            length=n,
            odd_steps=u,
            start=start,
            ridge_count=size,
            lambda_value=float(lambda_value),
            mu_value=float(mu_value),
            lower_window_slack=float(lower_slack),
            upper_window_slack=float(upper_slack),
            in_coefficient_window=int(lower_slack > 0 and upper_slack > 0),
            certificate_found=int(partition is not None),
            certificate_cut_ridge=ridges[cut] if cut >= 0 else -1,
            certificate_blocks=block_count,
            certificate_max_block_length=cert_max_len,
            certificate_min_block_scaled=float(Fraction(min_block, scale)) if partition is not None else float("nan"),
            certificate_strict_blocks=strict_count,
            bad_motif_count=bad_count,
            bad_motif_absorbed_count=absorbed,
            bad_motif_max_absorber_length=max_absorber,
            bad_motif_min_absorber_scaled=float(Fraction(min_absorber, scale))
            if min_absorber is not None
            else float("nan"),
            max_psi_scaled_n=float(Fraction(max(psi), scale)),
            word=row["word"],
        ),
        tuple(bad_records),
    )


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
    max_block_length: int,
) -> tuple[tuple[BlockCertificateRecord, ...], tuple[BadMotifRecord, ...]]:
    records: list[BlockCertificateRecord] = []
    motifs: list[BadMotifRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                record, motif_records = _score_row(
                    row,
                    deficit_cap=deficit_cap,
                    floor_gate=floor_gate,
                    upper_gate=upper_gate,
                    max_block_length=max_block_length,
                )
                if record is not None:
                    records.append(record)
                    motifs.extend(motif_records)
    return tuple(records), tuple(motifs)


def _write_csv(path: Path, records: tuple[object, ...], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def print_summary(records: tuple[BlockCertificateRecord, ...], motifs: tuple[BadMotifRecord, ...]) -> None:
    print("# L1B HSE Block Certificate Audit")
    print()
    print(f"Records: `{len(records)}`")
    print(f"Bad motif instances: `{len(motifs)}`")
    print()
    if not records:
        return
    print("## Global Checks")
    print()
    print(f"records without certificate: `{sum(1 for record in records if not record.certificate_found)}`")
    print(f"records outside coefficient window: `{sum(1 for record in records if not record.in_coefficient_window)}`")
    print(f"unabsorbed bad motifs: `{sum(1 for motif in motifs if motif.absorber_length == 0)}`")
    print()
    print("## By Row")
    print()
    print(
        "| row | records | cert fail | max block q50/q90/max | min block q50/min | "
        "bad motifs q50/q90 | absorber len q50/q90/max | lambda | window slack lower/upper |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row_key in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [record for record in records if (record.length, record.odd_steps) == row_key]
        max_lens = [float(record.certificate_max_block_length) for record in selected if record.certificate_found]
        min_blocks = [record.certificate_min_block_scaled for record in selected if record.certificate_found]
        bad_counts = [float(record.bad_motif_count) for record in selected]
        absorber_lens = [
            float(record.bad_motif_max_absorber_length) for record in selected if record.bad_motif_max_absorber_length
        ]
        first = selected[0]
        max_len_summary = (
            f"{_fmt(_quantile(max_lens, 0.5))}/"
            f"{_fmt(_quantile(max_lens, 0.9))}/"
            f"{_fmt(max(max_lens) if max_lens else 0)}"
        )
        absorber_summary = (
            f"{_fmt(_quantile(absorber_lens, 0.5))}/"
            f"{_fmt(_quantile(absorber_lens, 0.9))}/"
            f"{_fmt(max(absorber_lens) if absorber_lens else 0)}"
        )
        print(
            f"| {row_key} | {len(selected)} | {sum(1 for record in selected if not record.certificate_found)} | "
            f"{max_len_summary} | "
            f"{_fmt(_quantile(min_blocks, 0.5))}/{_fmt(min(min_blocks) if min_blocks else 0)} | "
            f"{_fmt(_quantile(bad_counts, 0.5))}/{_fmt(_quantile(bad_counts, 0.9))} | "
            f"{absorber_summary} | "
            f"{_fmt(first.lambda_value)} | {_fmt(first.lower_window_slack)}/{_fmt(first.upper_window_slack)} |"
        )
    print()
    print("## Bad Motif Counts")
    print()
    print(f"`{Counter(motif.motif for motif in motifs).most_common()}`")
    print()
    print("## Weakest Certificate Rows")
    print()
    print("| row | start | max Psi*n | cut ridge | blocks | max len | min block | bad/absorbed | max absorber |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for record in sorted(records, key=lambda item: item.certificate_min_block_scaled)[:16]:
        print(
            f"| ({record.length},{record.odd_steps}) | {record.start} | {_fmt(record.max_psi_scaled_n)} | "
            f"{record.certificate_cut_ridge} | {record.certificate_blocks} | {record.certificate_max_block_length} | "
            f"{_fmt(record.certificate_min_block_scaled)} | "
            f"{record.bad_motif_count}/{record.bad_motif_absorbed_count} | {record.bad_motif_max_absorber_length} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="+")
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=Fraction, default=Fraction(3, 20))
    parser.add_argument("--upper-gate", type=Fraction, default=Fraction(1, 4))
    parser.add_argument("--max-block-length", type=int, default=8)
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--motif-csv", type=Path)
    args = parser.parse_args()
    records, motifs = read_records(
        tuple(args.csv),
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        upper_gate=args.upper_gate,
        max_block_length=args.max_block_length,
    )
    print_summary(records, motifs)
    if args.record_csv is not None:
        _write_csv(args.record_csv, records, list(BlockCertificateRecord.__dataclass_fields__))
    if args.motif_csv is not None:
        _write_csv(args.motif_csv, motifs, list(BadMotifRecord.__dataclass_fields__))


if __name__ == "__main__":
    main()
