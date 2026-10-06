"""Survivor funnel ledger probe for the Integer Admissibility Program.

For a given row (n, u), enumerates low-entry singleton records (integers
x in [1, 2^B) that generate an n-step orbit with exactly u odd steps) and
tracks how many candidates survive each filter stage of the proof funnel.

Funnel stages (all 10 implemented)
------------------------------------
Stages 1-4: exact Fraction arithmetic for n ≤ PROFILE_N_LIMIT=5000; NaN otherwise.
Stages 5-8: block-certificate + absorber/ridge/shield (fires only when hse > 0).
Stages 9-10: selector active-cell intervals + harmful-middle audit (fires only when
             shield_no_ridge > 0 or for all HSE survivors).

  1. low_entry_singleton_records  -- all cap-B starts with u odd steps
  2. floor_pass                   -- floor_ratio >= floor_gate (hard floor)
  3. stability_pass               -- nG_A^- <= centered_gate (subset of all records)
  4. hse                          -- passes BOTH gates → theorem-gate hard cases
  5. terminal_deficit_1           -- block cert has 1+ non-strict block (deficit)
  6. terminal_absorber            -- all bad motifs absorbed
  7. positive_ridge               -- ridge_count > 0, some motif not absorbed
  8. shield_no_ridge              -- no ridges, some motif not absorbed → L5-main hard case
  9. selector_active_cells        -- total count of non-None active-cell intervals across
                                     all HSE survivors (summed)
 10. harmful_middle_hits          -- count of HSE survivors where shadow[B] ∈ harmful middle

All outputs carry:
  implementation_mode = explicit
  proof_status        = diagnostic_only

Usage
-----
  uv run python tools/probe_survivor_funnel.py --row 89 56 --B 20
  uv run python tools/probe_survivor_funnel.py --row 233 147 --B 24
  uv run python tools/probe_survivor_funnel.py --row 1569221 989944 --B 12

Output
------
  working_data/survivor_ledgers/survivor_funnel_{n}_{u}_B{B}_L{L}.csv
  working_data/survivor_ledgers/survivor_funnel_{n}_{u}_B{B}_L{L}.json
  working_data/survivor_ledgers/survivor_funnel_{n}_{u}_B{B}_L{L}.md
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from dataclasses import asdict, dataclass
from fractions import Fraction
from math import isfinite, log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import cyclic_numerator, uniform_ab_parity_vector
from tools.probe_l1b_hse_block_certificates import (
    BAD_MOTIFS,
    _block_forcing,
    _find_partition,
    _ridge_phases,
    _segment_word,
)
from tools.probe_l5_adversarial_cap_residue import (
    active_cell_interval_for_root,
    affine_data,
    harmful_middle_audit,
    interval_rank,
    transport_data_to_entrance_fast,
)
from tools.probe_l5_centered_corridor import ActiveInterval, ceil_div, prefix_affine_data


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

LOG2_3: float = log2(3)

# Profile computation uses the exact integer rho recurrence (GMP-backed Python bignum).
# No hard n limit; timing scales as O(n^2 / 64) GMP word-operations:
#   n=10^3  →  <1 ms        n=10^4  →  ~10 ms
#   n=10^5  →  ~30 s        n=10^6  →  ~3000 s (warn user)
PROFILE_N_LIMIT: int = 10**9  # effectively unlimited; kept for compatibility

DEFAULT_FLOOR_GATE: float = 0.15
DEFAULT_CENTERED_GATE: float = 10.0
DEFAULT_B: int = 20
DEFAULT_L: int = 0  # 0 = auto = row.v


# ---------------------------------------------------------------------------
# Data models
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Row:
    n: int
    u: int

    @property
    def v(self) -> int:
        return self.n - self.u

    def validate(self) -> None:
        if self.n <= 0 or self.u <= 0:
            raise ValueError(f"row requires n > 0 and u > 0; got ({self.n}, {self.u})")
        if self.u >= self.n:
            raise ValueError(f"row requires u < n; got ({self.n}, {self.u})")
        denom = 2**self.n - 3**self.u
        if denom <= 0:
            raise ValueError(
                f"row ({self.n}, {self.u}) has non-positive denominator "
                f"2^{self.n} - 3^{self.u} <= 0; no positive cycle candidates exist"
            )


@dataclass(frozen=True)
class FunnelParams:
    B: int
    L: int             # max block length for stages 5-8; 0 = row.v
    floor_gate: float
    centered_gate: float
    b_policy: str = "manual"
    b_center: int = 0
    b_offset: int = 0
    l_policy: str = "manual"
    l_offset: int = 0


@dataclass(frozen=True)
class HseSurvivorClass:
    """Stages 5-8 classification for one HSE survivor."""
    certificate_found: bool    # block cert found → record excluded by cert
    block_count: int
    strict_count: int          # blocks with forcing > 0
    non_strict_count: int      # blocks with forcing = 0 (the "deficit")
    terminal_deficit_1: bool   # non_strict_count == 1 (one uncertified block)
    ridge_count: int
    bad_motif_count: int
    absorbed_count: int
    terminal_absorber: bool    # all bad motifs have absorbers
    positive_ridge: bool       # ridge > 0, some motif not absorbed
    shield_no_ridge: bool      # ridge = 0, some motif not absorbed → hard


@dataclass
class RecordObservables:
    start: int
    terminal: int
    floor_ratio: float
    centered_scaled_n: float


@dataclass
class FunnelCounts:
    # Row metadata
    n: int
    u: int
    v: int
    epsilon_interval: str
    log2_m_env_interval: str
    cold_hot_status: str
    continued_fraction_label: str
    # Parameters
    B: int
    L: int
    floor_gate: float
    centered_gate: float
    b_policy: str
    b_center: int
    b_offset: int
    l_policy: str
    l_offset: int
    # Funnel branch counts
    low_entry_singleton_records: int
    floor_pass: int
    stability_pass: int
    hse: int
    terminal_deficit_1: int
    terminal_absorber: int
    positive_ridge: int
    shield_no_ridge: int
    selector_active_cells: int
    harmful_middle_hits: int
    # Minimum gap statistics
    min_nG_A_minus: str | None
    min_tau_over_W: str | None
    min_tau_minus_W: str | None
    # Implementation metadata
    implementation_mode: str
    proof_status: str
    runtime_seconds: float
    notes: str


# ---------------------------------------------------------------------------
# Row metadata helpers
# ---------------------------------------------------------------------------


def compute_epsilon(n: int, u: int) -> float:
    return n - u * LOG2_3


def compute_log2_D(epsilon: float, n: int, u: int) -> float:
    """Return log₂|2^n - 3^u| (float approx, NOT the AB minimax envelope)."""
    if epsilon <= 0:
        return u * LOG2_3
    if epsilon < 50:
        try:
            return n + math.log2(1.0 - 2.0 ** (-epsilon))
        except ValueError:
            return float("nan")
    return float(n)


def cold_hot_status_for_row(n: int, epsilon: float) -> str:
    # First post-Hercher hot row is at n ≈ 2.18×10^11 ≈ 2^37.7.
    if n < (1 << 34):
        return "cold_hercher (n << first_hot_row)"
    if epsilon > 200:
        return "cold_generic (large_epsilon)"
    return "hot_candidate (AB_envelope_check_required)"


def cf_label_for_row(n: int, u: int, epsilon: float) -> str:
    delta = abs(n / u - LOG2_3) if u > 0 else float("inf")
    # Check if (n, u) is a CF convergent of log₂3.
    alpha = LOG2_3
    p_prev, p_curr = 1, int(alpha)
    q_prev, q_curr = 0, 1
    rem = alpha - int(alpha)
    for _ in range(60):
        if abs(rem) < 1e-13:
            break
        rem = 1.0 / rem
        a = int(rem)
        rem -= a
        p_prev, p_curr = p_curr, a * p_curr + p_prev
        q_prev, q_curr = q_curr, a * q_curr + q_prev
        if q_curr > u + 1:
            break
        if p_curr == n and q_curr == u:
            return f"cf_convergent(n={n},u={u})"
    if delta < 1e-6:
        return f"near_convergent_tight(delta={delta:.2e})"
    if delta < 1e-3:
        return f"near_convergent(delta={delta:.2e})"
    if delta < 1e-2:
        return f"semiconvergent(delta={delta:.2e})"
    return f"generic(delta={delta:.4f})"


# ---------------------------------------------------------------------------
# Low-entry enumeration
# ---------------------------------------------------------------------------


def first_window_for_row(
    start: int,
    *,
    length: int,
    odd_steps: int,
) -> tuple[tuple[int, ...], int] | None:
    """Run length accelerated Collatz steps from start; return (word, terminal).

    Early-exits when the running count can't possibly reach exactly odd_steps.
    This makes the scan over x in [1, 2^B) fast even for large n.
    """
    value = start
    bits: list[int] = []
    ones = 0
    for step in range(length):
        bit = value & 1
        bits.append(bit)
        ones += bit
        remaining = length - step - 1
        if ones > odd_steps or ones + remaining < odd_steps:
            return None
        value = (3 * value + 1) // 2 if bit else value // 2
    if ones != odd_steps:
        return None
    return tuple(bits), value


# ---------------------------------------------------------------------------
# Profile observables — exact integer rho recurrence (GMP-backed, any n)
# ---------------------------------------------------------------------------
#
# The cyclic fixed-point profile is computed via the recurrence
#   rho_{t+1} = ((1 + 2*bit_t) * rho_t + bit_t * D) // 2
# where D = 2^n - 3^u and rho_0 = cyclic_numerator(word) (exact integers).
# floor_ratio = min(word_rho) / min(ab_rho)   (exact ratio, returned as float)
# centered_scaled_n = n * max_t[(ab_rho_t - ab_min) - (word_rho_t - word_min)] / ab_min
# Two streaming passes; stores only current rho values and running min/max.
# Complexity: O(n^2 / 64) GMP word-ops.  Typical wall times:
#   n ≤ 10^4  → ms-range     n ~ 10^5 → ~30 s      n ~ 10^6 → ~3000 s


class _RhoProfile:
    """Pre-computed rho_min and D for one (word, ab_word) pair."""

    __slots__ = ("D", "word_rho_min", "ab_rho_min", "word", "ab_word")

    def __init__(
        self,
        D: int,
        word_rho_min: int,
        ab_rho_min: int,
        word: tuple[int, ...],
        ab_word: tuple[int, ...],
    ) -> None:
        self.D = D
        self.word_rho_min = word_rho_min
        self.ab_rho_min = ab_rho_min
        self.word = word
        self.ab_word = ab_word

    @property
    def floor_coordinate(self) -> "Fraction":
        from fractions import Fraction
        return Fraction(self.word_rho_min, self.D)

    @property
    def ab_floor_coordinate(self) -> "Fraction":
        from fractions import Fraction
        return Fraction(self.ab_rho_min, self.D)


def _rho_pass_min(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    D: int,
) -> tuple[int, int]:
    """Return (word_rho_min, ab_rho_min) via one streaming pass."""
    w_rho = cyclic_numerator(word)
    a_rho = cyclic_numerator(ab_word)
    w_min, a_min = w_rho, a_rho
    for wb, ab in zip(word[:-1], ab_word[:-1], strict=True):
        w_rho = ((1 + 2 * wb) * w_rho + wb * D) // 2
        a_rho = ((1 + 2 * ab) * a_rho + ab * D) // 2
        if w_rho < w_min:
            w_min = w_rho
        if a_rho < a_min:
            a_min = a_rho
    return w_min, a_min


def _rho_pass_defect(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    D: int,
    w_min: int,
    a_min: int,
) -> int:
    """Return max_t[(a_rho_t - a_min) - (w_rho_t - w_min)] via one streaming pass."""
    w_rho = cyclic_numerator(word)
    a_rho = cyclic_numerator(ab_word)
    max_def: int = 0
    for wb, ab in zip(word, ab_word, strict=True):
        d = (a_rho - a_min) - (w_rho - w_min)
        if d > max_def:
            max_def = d
        w_rho = ((1 + 2 * wb) * w_rho + wb * D) // 2
        a_rho = ((1 + 2 * ab) * a_rho + ab * D) // 2
    return max_def


def compute_row_D_and_ab_mins(
    n: int, u: int, ab_word: tuple[int, ...]
) -> tuple[int, int]:
    """Return (D, ab_rho_min) — precomputed once per row run."""
    D = (1 << n) - 3**u
    if D <= 0:
        raise ValueError(f"non-positive denominator for ({n},{u})")
    ab_rho = cyclic_numerator(ab_word)
    a_min = ab_rho
    for ab in ab_word[:-1]:
        ab_rho = ((1 + 2 * ab) * ab_rho + ab * D) // 2
        if ab_rho < a_min:
            a_min = ab_rho
    return D, a_min


def compute_observables(
    word: tuple[int, ...],
    start: int,
    terminal: int,
    *,
    D: int,
    ab_rho_min: int,
    ab_word: tuple[int, ...],
) -> tuple[RecordObservables, None]:
    """Return (RecordObservables, None) using the exact integer rho recurrence.

    Computes floor_ratio and centered_scaled_n without Fraction objects.
    Works for any n via GMP-backed Python bignum.
    """
    n = len(word)
    w_min, a_min = _rho_pass_min(word, ab_word, D)
    # a_min here is re-derived from word perspective; use caller's ab_rho_min
    # (they should agree since ab_word is the same — but use the passed value
    #  so that ab profile is consistent across records in one run).
    floor_ratio = float(w_min) / float(ab_rho_min)
    max_def = _rho_pass_defect(word, ab_word, D, w_min, ab_rho_min)
    centered_scaled_n = n * float(max_def) / float(ab_rho_min)
    return (
        RecordObservables(
            start=start,
            terminal=terminal,
            floor_ratio=floor_ratio,
            centered_scaled_n=centered_scaled_n,
        ),
        None,  # word_profile object not needed by integer path
    )


# ---------------------------------------------------------------------------
# Stages 5-8: block-certificate + absorber/ridge/shield classification
# ---------------------------------------------------------------------------


def classify_hse_survivor(
    word: tuple[int, ...],
    start: int,
    terminal: int,
    word_profile: object,
    ab_profile: object,
    ab_word: tuple[int, ...],
    *,
    L: int,
) -> HseSurvivorClass:
    """Apply block-certificate analysis and classify the HSE survivor.

    Implements the same psi/gap/odd construction as _score_row in
    probe_l1b_hse_block_certificates, but called directly on a
    (word, profile, ab_profile) triple rather than a CSV dict row.

    L = max_block_length for _find_partition (0 means no block search).
    """
    n = len(word)
    D = word_profile.denominator
    ab_floor: Fraction = ab_profile.floor_coordinate
    m_num = int(ab_floor * D)

    ab_heights = tuple(v - ab_floor for v in ab_profile.fixed_points)
    ridges = _ridge_phases(ab_word, ab_heights)
    ridge_count = len(ridges)

    ab_nums = tuple(int(v * D) for v in ab_profile.fixed_points)
    word_nums = tuple(int(v * D) for v in word_profile.fixed_points)
    psi = tuple(
        20 * n * (ab_nums[p] - word_nums[p]) - (17 * n + 200) * m_num
        for p in ridges
    )

    gaps: list[int] = []
    odds: list[int] = []
    segments: list[str] = []
    for idx, ridge in enumerate(ridges):
        next_ridge = ridges[(idx + 1) % len(ridges)]
        seg = _segment_word(ab_word, ridge, next_ridge)
        gaps.append(len(seg))
        odds.append(sum(seg))
        segments.append("".join(str(b) for b in seg))

    # Block certificate search.
    if ridge_count == 0 or L == 0:
        partition = None
    else:
        partition = _find_partition(tuple(psi), tuple(gaps), tuple(odds), max_block_length=L)

    if partition is None:
        cert_found = False
        block_count = 0
        strict_count = 0
    else:
        _cut, block_count, _max_len, _min_block, strict_count = partition
        cert_found = True

    non_strict_count = block_count - strict_count

    # Bad motif and absorber counting.
    bad_count = 0
    absorbed_count = 0
    if ridge_count > 0:
        size = len(ridges)
        psi_ext = [psi[i % size] for i in range(2 * size + 1)]
        gap_ext = [gaps[i % size] for i in range(2 * size)]
        odd_ext = [odds[i % size] for i in range(2 * size)]
        gap_prefix = [0]
        odd_prefix = [0]
        for g, o in zip(gap_ext, odd_ext, strict=True):
            gap_prefix.append(gap_prefix[-1] + g)
            odd_prefix.append(odd_prefix[-1] + o)

        for idx in range(size):
            motif = (segments[idx], segments[(idx + 1) % size])
            if motif not in BAD_MOTIFS:
                continue
            bad_count += 1
            for block_len in range(2, size + 1):
                forcing = _block_forcing(psi_ext, gap_prefix, odd_prefix, idx, idx + block_len)
                if forcing > 0:
                    absorbed_count += 1
                    break

    # Stage 5: terminal_deficit_1 — no full certificate (all non-strict)
    # or certificate found but with exactly 1 non-strict block.
    # Empirically: all HSE failures reduce to this case (L24-L28 evidence).
    terminal_deficit_1 = not cert_found or non_strict_count == 1

    # Stages 6-8: absorber / ridge / shield classification.
    all_absorbed = bad_count > 0 and absorbed_count == bad_count
    terminal_absorber = (not cert_found) and all_absorbed
    positive_ridge = (not cert_found) and (not all_absorbed) and (ridge_count > 0)
    shield_no_ridge = (not cert_found) and (not all_absorbed) and (ridge_count == 0)

    return HseSurvivorClass(
        certificate_found=cert_found,
        block_count=block_count,
        strict_count=strict_count,
        non_strict_count=non_strict_count,
        terminal_deficit_1=terminal_deficit_1,
        ridge_count=ridge_count,
        bad_motif_count=bad_count,
        absorbed_count=absorbed_count,
        terminal_absorber=terminal_absorber,
        positive_ridge=positive_ridge,
        shield_no_ridge=shield_no_ridge,
    )


# ---------------------------------------------------------------------------
# Stages 9-10: selector active cells + harmful-middle audit
# ---------------------------------------------------------------------------

# Number of root candidates to probe per record (matches existing cap-residue probe default).
_ACTIVE_ROOTS = 4


def _shadow_at(start: int, word: tuple[int, ...], step: int) -> int:
    """Return T^step(start) under the accelerated Collatz map."""
    value = start
    for i, bit in enumerate(word):
        if i == step:
            break
        value = (3 * value + 1) // 2 if bit else value // 2
    return value


def classify_selector_stages(
    word: tuple[int, ...],
    start: int,
    word_profile: object,
    ab_profile: object,
    *,
    B: int,
    floor_gate: float,
    centered_gate: float,
) -> tuple[int, bool]:
    """Run stages 9-10 (selector active cells, harmful-middle hits) for one HSE survivor.

    Mirrors the active-cell interval pipeline of probe_l5_adversarial_cap_residue.score_word:
      entrance = B
      transports  = transport_data_to_entrance_fast(word, entrance=B)
      affine      = affine_data(transports)
      root_candidates = up to _ACTIVE_ROOTS phases with lowest word fixed points
      For each root: compute active_cell_interval_for_root
      For best interval: check harmful_middle_audit against shadow[B]

    Returns
    -------
    (selector_active_cells, harmful_hit) where:
      selector_active_cells  = count of non-None active-cell intervals
      harmful_hit            = True if shadow[B] falls in the harmful middle
    """
    n = len(word)
    ab_floor: Fraction = ab_profile.floor_coordinate
    formal_values = word_profile.fixed_points
    ab_values = ab_profile.fixed_points

    entrance = B % n
    transports = transport_data_to_entrance_fast(word, entrance=entrance)
    affine = affine_data(transports)

    floor_gate_frac = Fraction(str(floor_gate))
    epsilon = Fraction(str(centered_gate)) / n

    # Root candidates: phases with lowest word fixed points (most likely minimizers).
    root_candidates = sorted(
        range(n), key=lambda i: (formal_values[i], i)
    )[:_ACTIVE_ROOTS]

    intervals: list[object] = []
    for root in root_candidates:
        iv = active_cell_interval_for_root(
            minimizer=root,
            affine=affine,
            ab_values=ab_values,
            ab_floor=ab_floor,
            floor_gate=floor_gate_frac,
            epsilon=epsilon,
        )
        if iv is not None:
            intervals.append(iv)

    selector_active_cells = len(intervals)
    if not intervals:
        return 0, False

    # Compute prefix_base_q — the canonical fiber entry value.
    # For a start x, shadow[B] = (3^s × x + A) // 2^B.
    # Using the modular formula from score_word gives the canonical representative
    # of the singleton fiber, which equals shadow[B] for our specific record x.
    prefix = word[:B] if B <= n else word
    prefix_modulus = 1 << len(prefix)
    prefix_odd_steps, prefix_offset = prefix_affine_data(prefix)

    if prefix_odd_steps > 0 and prefix_modulus > 1:
        pow3s = pow(3, prefix_odd_steps, prefix_modulus)
        inv_pow3s = pow(pow3s, -1, prefix_modulus)
        canonical_start = (-inv_pow3s * prefix_offset) % prefix_modulus
        prefix_base_q = (
            pow(3, prefix_odd_steps) * canonical_start + prefix_offset
        ) // prefix_modulus
    else:
        # Degenerate prefix: use shadow value directly.
        prefix_base_q = _shadow_at(start, word, len(prefix))

    # Suffix parameters (for interval_rank danger sort).
    suffix_length = n - len(prefix)
    suffix_modulus = 1 << suffix_length

    # Best (most dangerous) interval by interval_rank.
    best_interval = sorted(
        intervals,
        key=lambda iv: interval_rank(
            iv, prefix_base_q=prefix_base_q, suffix_modulus=suffix_modulus
        ),
    )[0]

    transport = transports[best_interval.index]
    audit = harmful_middle_audit(
        interval=best_interval,
        q_value=prefix_base_q,
        transport=transport,
    )

    harmful_hit = bool(audit.prefix_in_harmful_middle)
    return selector_active_cells, harmful_hit


# ---------------------------------------------------------------------------
# Core funnel runner
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RowProfile:
    """Pre-computed row-level data shared across all (B, L) runs for the same row.

    Build once with ``build_row_profile(row)`` and pass to ``run_funnel`` via
    ``row_profile=`` to avoid recomputing the O(n²/64) GMP rho recurrence for
    every (B, L) combination in a sweep.
    """

    ab_word: tuple[int, ...]
    D: int
    ab_rho_min: int


def build_row_profile(row: Row, *, out: object = sys.stderr) -> RowProfile:
    """Compute the shared row-level profile (AB word, D, ab_rho_min).

    This is the expensive O(n²/64) GMP step.  Run once per row; reuse across all
    (B, L) sweep iterations via ``run_funnel(..., row_profile=profile)``.
    """
    n, u = row.n, row.u
    _N_WARN = 50_000
    if n > _N_WARN:
        _est_s = (n / 125_743) ** 2 * 27
        print(
            f"[funnel] NOTE: n={n} large; profile will take ~{_est_s:.0f}s. "
            "Cache this RowProfile object across (B,L) sweep runs.",
            file=out,
        )
    print(f"[funnel] building AB word n={n} u={u}...", file=out)
    ab_word = uniform_ab_parity_vector(n, u)
    print(f"[funnel] computing D and ab_rho_min...", file=out)
    t0 = time.perf_counter()
    D, ab_rho_min = compute_row_D_and_ab_mins(n, u, ab_word)
    print(f"[funnel] D/ab_rho_min ready ({time.perf_counter()-t0:.2f}s).", file=out)
    return RowProfile(ab_word=ab_word, D=D, ab_rho_min=ab_rho_min)


def run_funnel(
    row: Row,
    params: FunnelParams,
    *,
    row_profile: RowProfile | None = None,
    progress_every: int = 100_000,
    out: object = sys.stderr,
) -> tuple[FunnelCounts, list[RecordObservables]]:
    """Enumerate low-entry records and apply all funnel stages.

    Pass ``row_profile=build_row_profile(row)`` to skip the expensive profile
    computation when sweeping multiple (B, L) values for the same row.

    Returns (FunnelCounts, list[RecordObservables]) where the list holds
    observables for every floor-pass record.
    """
    n, u = row.n, row.u
    v = row.v
    t_start = time.perf_counter()

    epsilon = compute_epsilon(n, u)
    log2_D = compute_log2_D(epsilon, n, u)
    cf_label = cf_label_for_row(n, u, epsilon)
    cold_hot = cold_hot_status_for_row(n, epsilon)

    # Effective L: 0 → use v (row suffix length).
    L_eff = params.L if params.L > 0 else v

    _N_BLOCK_STAGES_58 = 10_000  # Fraction profile (stages 5-10) only for small n

    # Use pre-computed profile if supplied; otherwise build now.
    if row_profile is not None:
        ab_word = row_profile.ab_word
        D = row_profile.D
        ab_rho_min = row_profile.ab_rho_min
    else:
        _N_WARN = 50_000
        if n > _N_WARN:
            _est_s = (n / 125_743) ** 2 * 27
            print(
                f"[funnel] NOTE: n={n} large; profile will take ~{_est_s:.0f}s. "
                f"Use build_row_profile() to cache across (B,L) runs.",
                file=out,
            )
        print(f"[funnel] building AB word n={n} u={u}...", file=out)
        ab_word = uniform_ab_parity_vector(n, u)
        print(f"[funnel] computing D and ab_rho_min...", file=out)
        t_prof = time.perf_counter()
        D, ab_rho_min = compute_row_D_and_ab_mins(n, u, ab_word)
        print(f"[funnel] D/ab_rho_min ready ({time.perf_counter()-t_prof:.2f}s).", file=out)

    # Fraction-based ab_profile (needed for stages 5-10 classify functions):
    # computed lazily only when an HSE survivor is found, and only for small n.
    _ab_profile_fraction: object | None = None
    profile_blocked_reason = ""
    if n > _N_BLOCK_STAGES_58:
        profile_blocked_reason = (
            f"n={n} > {_N_BLOCK_STAGES_58}: Fraction ab_profile skipped; "
            "stages 5-10 will be 0 if hse>0 (record this finding)"
        )

    scan_limit = 1 << params.B

    # Runtime cost warning: 2^B × u ≈ expected inner-loop iterations.
    _expected_steps = scan_limit * u
    _WARN_STEPS = 5_000_000_000
    if _expected_steps > _WARN_STEPS:
        _est_min = _expected_steps / 8_000_000 / 60
        print(
            f"[funnel] WARNING: expected ~{_expected_steps:.2e} steps "
            f"(est. {_est_min:.0f} min). "
            f"Consider B <= {max(1, params.B - 4)} for interactive use "
            f"or run detached via screen.",
            file=out,
        )

    print(
        f"[funnel] row=({n},{u}) B={params.B} L={L_eff} "
        f"scan=[1,{scan_limit}) eps={epsilon:.4f} status={cold_hot}",
        file=out,
    )

    # Funnel counters.
    low_entry_count = 0
    floor_pass_count = 0
    stability_pass_count = 0
    hse_count = 0
    td1_count = 0
    absorber_count = 0
    ridge_count_total = 0
    shield_no_ridge_count = 0
    # Stages 9-10: stubs.
    selector_cells_total = 0
    harmful_hits_total = 0

    min_nG_A_minus: float | None = None
    floor_pass_observables: list[RecordObservables] = []

    for x in range(1, scan_limit + 1):
        if progress_every > 0 and x % progress_every == 0:
            elapsed = time.perf_counter() - t_start
            print(
                f"[funnel] x={x}/{scan_limit} "
                f"low={low_entry_count} floor={floor_pass_count} "
                f"hse={hse_count} elapsed={elapsed:.1f}s",
                file=out,
            )

        result = first_window_for_row(x, length=n, odd_steps=u)
        if result is None:
            continue

        word, terminal = result
        low_entry_count += 1

        obs, _word_profile_unused = compute_observables(
            word, x, terminal, D=D, ab_rho_min=ab_rho_min, ab_word=ab_word
        )

        if isfinite(obs.centered_scaled_n):
            if min_nG_A_minus is None or obs.centered_scaled_n < min_nG_A_minus:
                min_nG_A_minus = obs.centered_scaled_n

        floor_ok = obs.floor_ratio >= params.floor_gate
        stability_ok = obs.centered_scaled_n <= params.centered_gate

        if floor_ok:
            floor_pass_count += 1
            floor_pass_observables.append(obs)
        if stability_ok:
            stability_pass_count += 1

        if floor_ok and stability_ok:
            hse_count += 1
            print(
                f"[funnel] HSE SURVIVOR start={x} "
                f"floor={obs.floor_ratio:.4f} nG={obs.centered_scaled_n:.2f}",
                file=out,
            )
            # Stages 5-10 require the Fraction ab_profile — compute lazily.
            if n <= _N_BLOCK_STAGES_58:
                if _ab_profile_fraction is None:
                    print("[funnel] computing Fraction ab_profile for stages 5-10...", file=out)
                    _ab_profile_fraction = cyclic_cocycle_profile(ab_word)
                word_profile_frac = cyclic_cocycle_profile(word)
                cls = classify_hse_survivor(
                    word, x, terminal, word_profile_frac, _ab_profile_fraction, ab_word, L=L_eff
                )
                if cls.terminal_deficit_1:
                    td1_count += 1
                if cls.terminal_absorber:
                    absorber_count += 1
                if cls.positive_ridge:
                    ridge_count_total += 1
                if cls.shield_no_ridge:
                    shield_no_ridge_count += 1
                    print(
                        f"[funnel] SHIELD+NO-RIDGE (L5-main hard case!): start={x}",
                        file=out,
                    )
                sel_cells, harm_hit = classify_selector_stages(
                    word, x, word_profile_frac, _ab_profile_fraction,
                    B=params.B,
                    floor_gate=params.floor_gate,
                    centered_gate=params.centered_gate,
                )
                selector_cells_total += sel_cells
                if harm_hit:
                    harmful_hits_total += 1
                    print(
                        f"[funnel] HARMFUL-MIDDLE HIT (L5-main hard case!): start={x}",
                        file=out,
                    )
            else:
                print(
                    f"[funnel] HSE survivor at n={n} > {_N_BLOCK_STAGES_58}: "
                    "stages 5-10 blocked (Fraction profile not computed for large n)",
                    file=out,
                )

    elapsed = time.perf_counter() - t_start
    print(
        f"[funnel] done: low={low_entry_count} floor={floor_pass_count} "
        f"stab={stability_pass_count} hse={hse_count} "
        f"td1={td1_count} absorber={absorber_count} "
        f"ridge={ridge_count_total} shield_nr={shield_no_ridge_count} "
        f"sel_cells={selector_cells_total} harm_hits={harmful_hits_total} "
        f"elapsed={elapsed:.2f}s",
        file=out,
    )

    notes_parts: list[str] = []
    if profile_blocked_reason:
        notes_parts.append(profile_blocked_reason)
    if hse_count == 0:
        notes_parts.append(
            "hse=0: funnel empty at this cap; stages 5-10 trivially 0"
        )
    if harmful_hits_total > 0:
        notes_parts.append(
            f"ALERT: {harmful_hits_total} harmful-middle hits — L5-main hard case realized"
        )
    notes = "; ".join(notes_parts)

    counts = FunnelCounts(
        n=n, u=u, v=v,
        epsilon_interval=f"{epsilon:.8f} (float approx)",
        log2_m_env_interval=(
            f"log2_D={log2_D:.6f} (float approx; NOT ab_minimax_envelope)"
        ),
        cold_hot_status=cold_hot,
        continued_fraction_label=cf_label,
        B=params.B,
        L=L_eff,
        floor_gate=params.floor_gate,
        centered_gate=params.centered_gate,
        b_policy=params.b_policy,
        b_center=params.b_center,
        b_offset=params.b_offset,
        l_policy=params.l_policy,
        l_offset=params.l_offset,
        low_entry_singleton_records=low_entry_count,
        floor_pass=floor_pass_count,
        stability_pass=stability_pass_count,
        hse=hse_count,
        terminal_deficit_1=td1_count,
        terminal_absorber=absorber_count,
        positive_ridge=ridge_count_total,
        shield_no_ridge=shield_no_ridge_count,
        selector_active_cells=selector_cells_total,
        harmful_middle_hits=harmful_hits_total,
        min_nG_A_minus=f"{min_nG_A_minus:.6f}" if min_nG_A_minus is not None else None,
        min_tau_over_W=None,
        min_tau_minus_W=None,
        implementation_mode="explicit",
        proof_status="diagnostic_only",
        runtime_seconds=elapsed,
        notes=notes,
    )
    return counts, floor_pass_observables


# ---------------------------------------------------------------------------
# Output writers
# ---------------------------------------------------------------------------


def _stem(n: int, u: int, B: int, L: int) -> str:
    return f"survivor_funnel_{n}_{u}_B{B}_L{L}"


def write_csv(counts: FunnelCounts, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    row_dict = asdict(counts)
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(row_dict.keys()))
        writer.writeheader()
        writer.writerow(row_dict)


def write_json(counts: FunnelCounts, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as fh:
        json.dump(asdict(counts), fh, indent=2)
        fh.write("\n")


def write_markdown(
    counts: FunnelCounts,
    path: Path,
    floor_pass_records: list[RecordObservables],
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    def fmt(value: object) -> str:
        if value is None:
            return "—"
        if isinstance(value, float) and not isfinite(value):
            return "NaN"
        return str(value)

    lines: list[str] = [
        "# Survivor Funnel Ledger",
        "",
        "> **This is a diagnostic ledger. It is not a row-exclusion certificate.**",
        f"> `implementation_mode = {counts.implementation_mode}` | "
        f"`proof_status = {counts.proof_status}`",
        "",
        "## Row Metadata",
        "",
        "| Field | Value |",
        "|-------|-------|",
        f"| n | {counts.n} |",
        f"| u | {counts.u} |",
        f"| v = n − u | {counts.v} |",
        f"| ε | {counts.epsilon_interval} |",
        f"| log₂(m_env) | {counts.log2_m_env_interval} |",
        f"| cold/hot | {counts.cold_hot_status} |",
        f"| CF label | {counts.continued_fraction_label} |",
        "",
        "## Parameter Choices",
        "",
        "| Parameter | Value |",
        "|-----------|-------|",
        f"| B (cap bits) | {counts.B} |",
        f"| L (max block length) | {counts.L} |",
        f"| floor_gate | {counts.floor_gate} |",
        f"| centered_gate | {counts.centered_gate} |",
        f"| b_policy | {counts.b_policy} |",
        f"| l_policy | {counts.l_policy} |",
        "",
        "## Funnel Count Table",
        "",
        "| Stage | Count | Status |",
        "|-------|-------|--------|",
        f"| 1. low-entry singleton records | {counts.low_entry_singleton_records} | "
        f"starts in [1,2^B) with u odd steps |",
        f"| 2. floor pass | {counts.floor_pass} | "
        f"floor_ratio ≥ {counts.floor_gate} |",
        f"| 3. stability pass | {counts.stability_pass} | "
        f"nG_A^- ≤ {counts.centered_gate} (from all records) |",
        f"| 4. HSE | {counts.hse} | "
        f"floor AND stability (theorem-gate hard cases) |",
        f"| 5. terminal-deficit-1 | {counts.terminal_deficit_1} | "
        f"block cert has 1 non-strict block |",
        f"| 6. terminal absorber | {counts.terminal_absorber} | "
        f"all bad motifs absorbed |",
        f"| 7. positive ridge | {counts.positive_ridge} | "
        f"ridge > 0, motif unabsorbed |",
        f"| 8. shield + no ridge | {counts.shield_no_ridge} | "
        f"**L5-main hard case** |",
        f"| 9. selector active cells | {counts.selector_active_cells} | "
        f"stub |",
        f"| 10. harmful-middle hits | {counts.harmful_middle_hits} | "
        f"stub |",
        "",
        "## Minimum Gap Quantities",
        "",
        "| Quantity | Value |",
        "|----------|-------|",
        f"| min nG_A^- | {fmt(counts.min_nG_A_minus)} |",
        f"| min τ/W | {fmt(counts.min_tau_over_W)} |",
        f"| min τ − W | {fmt(counts.min_tau_minus_W)} |",
        "",
    ]

    if counts.shield_no_ridge > 0:
        lines += [
            "## ⚠ Nonzero L5-Main Hard-Case Bucket",
            "",
            f"**{counts.shield_no_ridge} records reached shield+no-ridge.**",
            "Stage 9-10 selector/harmful-middle analysis required.",
            "",
        ]
    elif counts.hse > 0:
        lines += [
            "## Nonzero Hard-Case Buckets",
            "",
            f"- HSE: {counts.hse}",
            f"- terminal-deficit-1: {counts.terminal_deficit_1}",
            f"- terminal absorber: {counts.terminal_absorber}",
            f"- positive ridge: {counts.positive_ridge}",
            "",
        ]
    else:
        lines += [
            "## Nonzero Hard-Case Buckets",
            "",
            "None. All records eliminated before HSE gate at this cap.",
            "",
        ]

    if floor_pass_records:
        lines += [
            "## Floor-Pass Records (up to 50)",
            "",
            "| start | terminal | floor_ratio | nG_A^- |",
            "|-------|----------|-------------|--------|",
        ]
        for obs in floor_pass_records[:50]:
            lines.append(
                f"| {obs.start} | {obs.terminal} "
                f"| {obs.floor_ratio:.6f} | {obs.centered_scaled_n:.4f} |"
            )
        if len(floor_pass_records) > 50:
            lines.append(f"| … ({len(floor_pass_records) - 50} more) | | | |")
        lines.append("")

    lines += [
        "## Notes",
        "",
        f"- runtime: {counts.runtime_seconds:.2f} s",
        f"- {counts.notes}",
        "",
        "---",
        "> Diagnostic ledger — `tools/probe_survivor_funnel.py`",
    ]

    path.write_text("\n".join(lines) + "\n")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Survivor funnel ledger probe (IAP diagnostic)"
    )
    parser.add_argument("--row", nargs=2, type=int, metavar=("N", "U"), required=True)
    parser.add_argument("--B", type=int, default=DEFAULT_B,
                        help=f"Cap bits (default {DEFAULT_B})")
    parser.add_argument("--L", type=int, default=DEFAULT_L,
                        help="Max block length for stages 5-8 (0 = v = n-u)")
    parser.add_argument("--floor-gate", type=float, default=DEFAULT_FLOOR_GATE)
    parser.add_argument("--centered-gate", type=float, default=DEFAULT_CENTERED_GATE)
    parser.add_argument("--out-dir", type=Path,
                        default=Path("working_data/survivor_ledgers"))
    parser.add_argument("--progress-every", type=int, default=500_000)
    parser.add_argument("--allow-negative-denom", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    n, u = args.row
    row = Row(n=n, u=u)
    try:
        row.validate()
    except ValueError as exc:
        if args.allow_negative_denom and "non-positive denominator" in str(exc):
            print(f"[funnel] WARNING: {exc}", file=sys.stderr)
        else:
            print(f"[funnel] ERROR: {exc}", file=sys.stderr)
            sys.exit(1)

    params = FunnelParams(
        B=args.B,
        L=args.L,
        floor_gate=args.floor_gate,
        centered_gate=args.centered_gate,
        b_policy="manual",
        b_center=args.B,
        b_offset=0,
        l_policy="manual",
        l_offset=0,
    )

    counts, floor_records = run_funnel(row, params, progress_every=args.progress_every)

    out_dir = args.out_dir
    stem = _stem(n, u, counts.B, counts.L)
    csv_path = out_dir / f"{stem}.csv"
    json_path = out_dir / f"{stem}.json"
    md_path = out_dir / f"{stem}.md"

    write_csv(counts, csv_path)
    write_json(counts, json_path)
    write_markdown(counts, md_path, floor_records)

    print(f"[funnel] CSV  → {csv_path}", file=sys.stderr)
    print(f"[funnel] JSON → {json_path}", file=sys.stderr)
    print(f"[funnel] MD   → {md_path}", file=sys.stderr)

    c = counts
    print(
        f"\n=== Survivor Funnel: ({c.n},{c.u}) B={c.B} L={c.L} ===\n"
        f"  low-entry       : {c.low_entry_singleton_records}\n"
        f"  floor pass      : {c.floor_pass}\n"
        f"  stability pass  : {c.stability_pass}\n"
        f"  hse             : {c.hse}\n"
        f"  terminal-def-1  : {c.terminal_deficit_1}\n"
        f"  terminal absorb : {c.terminal_absorber}\n"
        f"  positive ridge  : {c.positive_ridge}\n"
        f"  shield+no-ridge : {c.shield_no_ridge}\n"
        f"  min nG_A^-      : {c.min_nG_A_minus}\n"
        f"  proof_status    : {c.proof_status}\n"
        f"  runtime         : {c.runtime_seconds:.2f}s\n"
    )


if __name__ == "__main__":
    main()
