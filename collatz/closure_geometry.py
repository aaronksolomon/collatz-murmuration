"""Exact, bounded mathematical fixtures for the integer-closure notebook.

This is an explainer model, not a search API. Fractions own branch admission
and seams; floating values are only display coordinates.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import log2

from collatz.cycles import affine_for_parity_vector


def bits(word: str) -> tuple[int, ...]:
    """Validate a short chronological parity word."""
    if not word or len(word) > 256 or set(word) - {"0", "1"}:
        raise ValueError("Use a nonempty binary word of at most 256 bits.")
    return tuple(map(int, word))


def address(word: str) -> tuple[int, int]:
    """Return the least nonnegative native entrance and dyadic modulus."""
    affine = affine_for_parity_vector(bits(word))
    return (-affine.offset * pow(affine.coefficient, -1, affine.denominator)) % affine.denominator, affine.denominator


def mechanical_word(length: int = 100, ones: int = 63) -> str:
    """One explicit evenly spaced word, not a search for a good return."""
    if not 1 <= ones < length <= 256:
        raise ValueError("Use 1<=ones<length<=256.")
    ceilings = [(ones * j + length - 1) // length for j in range(length + 1)]
    return "".join(str(b - a) for a, b in zip(ceilings, ceilings[1:]))


def nearest_native_lift(word: str, target: Fraction) -> int:
    """Closest positive entrance in this word's exact cylinder; ties choose lower."""
    residue, modulus = address(word)
    first = residue or modulus
    k = max(0, (target - first) // modulus)
    return min((first + k * modulus, first + (k + 1) * modulus), key=lambda x: (abs(x - target), x))


def prefix_lifts(word: str) -> tuple[int, ...]:
    """Nearest admitted positive starts to the FULL word's fixed rational root."""
    root = rational_cycle(word)[0]
    return tuple(nearest_native_lift(word[:k], root) for k in range(1, len(word) + 1))


def branch_path(word: str, start: int | Fraction) -> tuple[Fraction, ...]:
    """Prescribed branches, which need not be native at an integer entrance."""
    values = [Fraction(start)]
    for bit in bits(word):
        values.append((3 * values[-1] + 1) / 2 if bit else values[-1] / 2)
    return tuple(values)


def rational_cycle(word: str) -> tuple[Fraction, ...]:
    affine = affine_for_parity_vector(bits(word))
    if affine.denominator <= affine.coefficient or affine.offset == 0:
        raise ValueError("Choose a word with positive D and positive offset.")
    return branch_path(word, affine.fixed_point())


@dataclass(frozen=True)
class NativePath:
    values: tuple[int, ...]
    repeated_from: int | None

    @property
    def exhausted(self) -> bool:
        return self.repeated_from is not None

    @property
    def word(self) -> str:
        return "".join(str(x % 2) for x in self.values[:-1])

    @property
    def closest(self) -> tuple[int, int]:
        errors = [abs(x - self.values[0]) for x in self.values[1:]]
        best = min(errors)
        return errors.index(best) + 1, best


def native_path(start: int, limit: int = 512) -> NativePath:
    """One explicit illustrative trajectory; stop at a repeat or the given cap."""
    if not isinstance(start, int) or start < 1 or start.bit_length() > 4096:
        raise ValueError("Use a positive integer with at most 4096 bits.")
    if not 1 <= limit <= 10000:
        raise ValueError("Use 1 <= limit <= 10000; this is not a census.")
    values, seen = [start], {start: 0}
    for _ in range(limit):
        x = values[-1]
        y = (3 * x + 1) // 2 if x % 2 else x // 2
        values.append(y)
        if y in seen:
            return NativePath(tuple(values), seen[y])
        seen[y] = len(values) - 1
    return NativePath(tuple(values), None)


def precision(start: int, error: int) -> tuple[float | None, float | None]:
    """P bits and normalized Q; exact return is (None, None), never epsilon."""
    if start <= 1 or error < 0:
        raise ValueError("Precision requires X>1 and E>=0.")
    if error == 0:
        return None, None
    p = log2(start) - log2(error)
    return p, p / log2(start)


def exact_label(x: int | Fraction, max_chars: int = 120) -> str:
    """Avoid serializing huge integers as lossy JS numbers."""
    value = Fraction(x)
    if value.numerator.bit_length() > 350:
        return f"{value.numerator.bit_length()}-bit numerator / {value.denominator} (see Python object)"
    text = str(value)
    return text if len(text) <= max_chars else text[:max_chars] + "…"


@dataclass(frozen=True)
class BandCell:
    lo: Fraction
    hi: Fraction
    scale: Fraction
    offset: Fraction
    exponents: tuple[int, ...]

    @property
    def word(self) -> str:
        return "".join("1" + "0" * (e - 1) for e in self.exponents) + "1"

    @property
    def image(self) -> tuple[Fraction, Fraction]:
        return self.scale * self.lo + self.offset, self.scale * self.hi + self.offset

    def eligible(self) -> tuple[int, ...]:
        residue, modulus = address(self.word)
        first = residue + ((self.lo - residue).__ceil__() + modulus - 1) // modulus * modulus
        values = range(first, self.hi.__ceil__(), modulus)
        return tuple(x for x in values if x % 3)


def band_cells(minimum: int, depth: int) -> tuple[BandCell, ...]:
    """Exact real word cells, including the final native oddness cylinder."""
    if not 2 <= minimum <= 1_000_000 or not 1 <= depth <= 8:
        raise ValueError("Use 2<=m<=1000000 and 1<=depth<=8.")
    threshold = Fraction(4 * minimum - 1, 3)
    cells = [BandCell(Fraction(minimum), Fraction(2 * minimum), Fraction(1), Fraction(0), ())]
    for _ in range(depth):
        next_cells = []
        for cell in cells:
            cut = (threshold - cell.offset) / cell.scale
            endpoints = [cell.lo] + ([cut] if cell.lo < cut < cell.hi else []) + [cell.hi]
            for lo, hi in zip(endpoints, endpoints[1:]):
                middle = cell.scale * (lo + hi) / 2 + cell.offset
                exponent = 1 if middle < threshold else 2
                next_cells.append(
                    BandCell(
                        lo,
                        hi,
                        3 * cell.scale / 2**exponent,
                        (3 * cell.offset + 1) / 2**exponent,
                        cell.exponents + (exponent,),
                    )
                )
        cells = next_cells
    return tuple(cells)


def fragment_envelopes(a: int, b: int) -> tuple[Fraction, Fraction, int]:
    """SRPF minimum-rooted joint envelopes (not a test of arbitrary cycles)."""
    if not 1 <= a <= 40 or not 1 <= b <= 40:
        raise ValueError("Use positive A/B fragment counts <=40.")
    ua = (180 + 3 * b) * (Fraction(6, 5) ** a - 1) - 9 * a
    ub = Fraction(2951 + 360 * a, 25) * (Fraction(24, 19) ** b - 1) - Fraction(24 * b, 5)
    return ua, ub, 3 * a + 2 * b


def cnr4_start(r: int) -> int:
    if not 2 <= r <= 8:
        raise ValueError("Use 2<=r<=8 for the finite illustrative CNR4 family.")
    k = 2 * 3 ** (r - 1)
    return 1 + 4**r * ((2**k - 1) // 3**r)


def cnr5_start(r: int = 5) -> int:
    if not 2 <= r <= 8:
        raise ValueError("Use 2<=r<=8 for a materialized CNR5 start.")
    k = 3 ** (r - 1)
    return 2**r * ((2**k + 1) // 3**r) - 1


def cnr5_scale(a: int, r: int) -> dict[str, float | int]:
    """Leading-order display coordinates from an exact tiny-tail ratio enclosure.

    Never builds 2**(3**(r-1)); only the short numerator/count powers.
    The displayed bit height B uses its source asymptotic expression.
    P_lo/P_hi are rounded endpoint evaluations, not certified float bounds.
    """
    if not 5 <= r <= 306 or not r < a < 2 * r:
        raise ValueError("Use source-domain approximants with 5<=r<=306 and r<a<2r.")
    if not 2 ** (a * r - 1) < 3 ** (r * r) < 2 ** (a * r + 1):
        raise ValueError("The pair does not satisfy |a-r log2(3)|<1/r.")
    k = 3 ** (r - 1)
    q0 = Fraction(2**a, 3**r)
    tail_bound = Fraction(1, 2**60)  # actual subtraction <2**(a-r-K)<2**-60
    endpoints = (q0 - tail_bound, q0)
    if endpoints[0] <= 1 <= endpoints[1]:
        raise ValueError("The display enclosure straddles equality.")
    p_bounds = [log2(float(q / abs(q - 1))) for q in endpoints]
    b = float(k) + r - r * log2(3)
    return dict(
        a=a,
        r=r,
        B=b,
        P=sum(p_bounds) / 2,
        P_lo=min(p_bounds),
        P_hi=max(p_bounds),
        Q=(sum(p_bounds) / 2) / b,
        family_upper=(a + 1) / b,
    )


def split_integer_pieces(word: str, cut: int) -> tuple[tuple[Fraction, ...], ...]:
    """Local native lifts near one rational profile, with the seams unpaid."""
    if not 0 < cut < len(bits(word)):
        raise ValueError("The split must be strictly inside the word.")
    reference = rational_cycle(word)
    result = []
    for start, piece in [(0, word[:cut]), (cut, word[cut:])]:
        residue, modulus = address(piece)
        lift = max(0, round((reference[start] - residue) / modulus))
        entrance = residue + lift * modulus
        if entrance == 0:
            entrance += modulus
        result.append(branch_path(piece, entrance))
    return tuple(result)
