"""Exact finite illustrations of reviewed SR03 constructions, not a search.

Source: commit 9e822206196c2e87bf8872ee62d14cf8d2bbc6a8, TOPAZ3/02
Entries 2, 5, 6 and ONYX3/02 Entry 8. Integers own admission and errors;
floating point is used only for displayed coordinates and target proportions.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt, log, log1p, log2

from collatz.cycles import affine_for_parity_vector

MAX_STEPS = 32768
MAX_START_BITS = 65536
LAMBDA = log2(3)
BETA = LAMBDA - 1


@dataclass(frozen=True)
class TrajectoryExample:
    """A verified native finite history with exact construction provenance."""

    name: str
    word: str
    values: tuple[int, ...]
    seams: tuple[int, ...]
    source: str

    @property
    def start(self) -> int:
        return self.values[0]

    @property
    def error(self) -> int:
        return abs(self.values[-1] - self.start)

    @property
    def root(self) -> Fraction:
        return affine_for_parity_vector(tuple(map(int, self.word))).fixed_point()

    @property
    def endpoint_precision(self) -> tuple[float, float]:
        return return_precision(self.start, self.values[-1])


def return_precision(start: int, endpoint: int) -> tuple[float, float]:
    """Selected P and Q; infinity marks exact closure, never a clipped epsilon."""
    if start <= 1:
        raise ValueError("Precision requires a start greater than one.")
    error = abs(endpoint - start)
    if error == 0:
        return float("inf"), float("inf")
    height = log2(start)
    p = height - log2(error)
    return p, p / height


def _check_word(word: str) -> None:
    if not word or len(word) > MAX_STEPS or set(word) - {"0", "1"}:
        raise ValueError(f"Use a binary word of length 1..{MAX_STEPS}.")


def native_residue(word: str) -> tuple[int, int]:
    """Least nonnegative entrance modulo 2^n, with exact affine arithmetic."""
    _check_word(word)
    a = affine_for_parity_vector(tuple(map(int, word)))
    modulus = a.denominator
    return (-a.offset * pow(a.coefficient, -1, modulus)) % modulus, modulus


def verify_path(name: str, word: str, start: int, source: str) -> TrajectoryExample:
    """Replay every parity and integer step; fail on any incorrect construction."""
    _check_word(word)
    if start <= 1 or start.bit_length() > MAX_START_BITS:
        raise ValueError(f"Use 1 < start with at most {MAX_START_BITS} bits.")
    values = [start]
    for i, bit in enumerate(word):
        x = values[-1]
        if x % 2 != int(bit):
            raise ValueError(f"{name}: prescribed/native parity mismatch at step {i}.")
        values.append((3 * x + 1) // 2 if x % 2 else x // 2)
    seams = tuple(i for i in range(1, len(word)) if word[i] != word[i - 1])
    return TrajectoryExample(name, word, tuple(values), seams, source)


def _run_word(odd_runs: tuple[int, ...], separators: tuple[int, ...]) -> str:
    if len(odd_runs) != len(separators) + 1 or any(n < 1 for n in odd_runs + separators):
        raise ValueError("Use positive odd runs and one positive separator between runs.")
    if sum(odd_runs) + sum(separators) >= MAX_STEPS:
        raise ValueError("The word and its terminal parity guard exceed the fixture limit.")
    return "".join("1" * a + ("0" * separators[i] if i < len(separators) else "") for i, a in enumerate(odd_runs))


def _lifted_runs(name: str, odd_runs: tuple[int, ...], separators: tuple[int, ...], source: str) -> TrajectoryExample:
    word = _run_word(odd_runs, separators)
    # The extra zero fixes the final peak as even, making the last odd run maximal.
    residue, modulus = native_residue(word + "0")
    return verify_path(name, word, residue + modulus, source)


def overlapping_runs(scale: int) -> TrajectoryExample:
    """TOPAZ T3.62: (alpha0,alpha1,alpha2) -> (0,1,0), on one path."""
    if not isinstance(scale, int) or not 4 <= scale <= 30000:
        raise ValueError("Use an integer scale in 4..30000.")
    small = isqrt(scale)
    return _lifted_runs(f"shared run · M={scale}", (small, scale + small, small), (1, 1), "TOPAZ3/02 §2.3, T3.62")


def critical_return(length: int, ones: int, placement: str) -> TrajectoryExample:
    """Three explicit allocations of the same near-critical two-run counts.

    Early/late cases approach corners of T3.83; the balanced case uses its
    interior. These are one-lift starts, not a claim about the least entrance.
    """
    if not 4 <= ones < length < MAX_STEPS or length - ones < 1:
        raise ValueError("Use 4 <= ones < length < MAX_STEPS.")
    choices = {"early descent": isqrt(ones), "balanced": ones // 2, "late descent": ones - isqrt(ones)}
    if placement not in choices:
        raise ValueError(f"Placement must be one of {tuple(choices)}.")
    a0 = choices[placement]
    return _lifted_runs(
        f"{placement} · ({length},{ones})", (a0, ones - a0), (length - ones,), "TOPAZ3/02 §§5.3–5.4, T3.83–T3.90"
    )


def merger_pair(
    length: int, ones: int, spacing: int = 6, lift: int = 0
) -> tuple[TrajectoryExample, TrajectoryExample, int]:
    """ONYX W2.37–46: five-run equal-count paths with a common endpoint.

    lift=0 uses both least positive full-word sources. No later continuation
    beyond the specified endpoint is generated.
    """
    if not isinstance(spacing, int) or spacing < 2 or spacing % 2 or spacing > 128:
        raise ValueError("Use even spacing in 2..128.")
    if not isinstance(lift, int) or not 0 <= lift <= 8:
        raise ValueError("Use lift in 0..8.")
    c, exponent = 2**spacing - 1, 0
    while c % 3 == 0:
        c //= 3
        exponent += 1
    core_length = spacing + exponent + 2
    p, b = ones - exponent, length - ones - spacing - 2
    if p < 1 or b < 1 or not 1 <= length <= MAX_STEPS:
        raise ValueError("The chosen counts do not leave a positive rise and halving tail.")
    tail = "1" * p + "0" * b
    wa = "0" * (spacing + 1) + "1" * exponent + "0" + tail
    wb = "0" + "1" * exponent + "0" * (spacing + 1) + tail
    a, modulus = native_residue(wa)
    a = (a or modulus) + lift * modulus
    gap = 2 * c * (3**exponent - 2**exponent)
    source = "ONYX3/02 §8, W2.37–W2.46; fork in §5.5"
    pa = verify_path(f"fork A · ({length},{ones})", wa, a, source)
    pb = verify_path(f"fork B · ({length},{ones})", wb, a + gap, source)
    merger = core_length - 1
    if pa.values[merger:] != pb.values[merger:]:
        raise ValueError("The advertised common suffix did not merge.")
    if any(x == y for x, y in zip(pa.values[:merger], pb.values[:merger])):
        raise ValueError("The paths merged before the advertised first merger.")
    return pa, pb, merger


def balanced_fraction(run_count: int, *, returning: bool) -> float:
    """Sigma_r or tau_r from TOPAZ T3.73/T3.100, for display/construction."""
    if not isinstance(run_count, int) or not 2 <= run_count <= 32:
        raise ValueError("Use an integer run count in 2..32.")
    sigma = (LAMBDA ** (1 / run_count) - 1) / BETA
    if not returning:
        return sigma
    lo, hi = 0.0, sigma
    for _ in range(64):
        mid = (lo + hi) / 2
        value = log1p(LAMBDA * BETA * mid) + (run_count - 1) * log1p(BETA * mid)
        if value < log(LAMBDA):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def growing_return(run_count: int, length: int = 24727, ones: int = 15601) -> TrajectoryExample:
    """Numerical T3.103 targets, exact integer count reservoirs and native replay.

    Target proportions use floats; identity with every exact-real floor in the
    source formula is not asserted. The b>=r^6 guard is checked exactly.
    """
    tau = balanced_fraction(run_count, returning=True)
    if not 1 <= ones < length < MAX_STEPS or ones < run_count**6:
        raise ValueError("Use ones>=run_count^6 and ones<length<MAX_STEPS.")
    mu, padding = 1 + BETA * tau, isqrt(ones)
    later = tuple(int(LAMBDA * tau * mu ** (-(run_count - i)) * ones) + padding for i in range(1, run_count))
    runs = (ones - sum(later), *later)
    separators = (length - ones - (run_count - 2) * padding, *((padding,) * (run_count - 2)))
    return _lifted_runs(
        f"growing-count construction · r={run_count}", runs, separators, "TOPAZ3/02 §6.3, T3.102–T3.105"
    )


def odd_run_fractions(example: TrajectoryExample) -> tuple[float, ...]:
    """Actual maximal odd-run lengths divided by log2(entrance+1)."""
    fractions = []
    i = 0
    while i < len(example.word):
        j = i + 1
        while j < len(example.word) and example.word[j] == example.word[i]:
            j += 1
        if example.word[i] == "1":
            if example.values[j] % 2:
                raise ValueError("The selected odd run is not known to end at an even peak.")
            fractions.append((j - i) / log2(example.values[i] + 1))
        i = j
    return tuple(fractions)


def rational_profile(example: TrajectoryExample) -> tuple[Fraction, ...]:
    """Exact positive rational comparison for short chosen histories only."""
    if len(example.word) > 2048 or example.root <= 0:
        raise ValueError("Use a positive-root example of at most 2048 steps.")
    values = [example.root]
    for bit in example.word:
        x = values[-1]
        values.append((3 * x + 1) / 2 if bit == "1" else x / 2)
    if values[0] != values[-1]:
        raise ValueError("Rational comparison failed to close.")
    return tuple(values)


def example_summary(example: TrajectoryExample) -> dict[str, str | int | float]:
    """Small replayable record; huge integers remain exact hexadecimal strings."""
    p, q = example.endpoint_precision
    errors = [abs(x - example.start) for x in example.values[1:]]
    best_step = min(range(1, len(example.values)), key=lambda j: errors[j - 1])
    _, window_q = return_precision(example.start, example.values[best_step])
    return {
        "name": example.name,
        "source": example.source,
        "word": example.word,
        "start_hex": hex(example.start),
        "endpoint_hex": hex(example.values[-1]),
        "length": len(example.word),
        "ones": example.word.count("1"),
        "height_bits": log2(example.start),
        "precision_bits": p,
        "q_end": q,
        "best_observed_step": best_step,
        "q_window": window_q,
        "minimum_height_ratio": log2(min(example.values)) / log2(example.start),
    }
