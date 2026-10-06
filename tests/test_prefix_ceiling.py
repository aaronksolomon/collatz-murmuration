from fractions import Fraction

from collatz.prefix_ceiling import (
    best_ab_row_ceiling,
    best_ceiling,
    best_effective_ab_row_ceiling,
    best_effective_ceiling,
    best_effective_synthetic_row_ceiling,
    best_synthetic_row_ceiling,
    effective_ending_zero_windows,
    effective_no_drop_ceiling,
    ending_zero_prefixes,
    ending_zero_suffixes,
    ending_zero_windows,
    prefix_no_drop_ceiling,
)


def test_prefix_no_drop_ceiling_matches_affine_fixed_point() -> None:
    ceiling = prefix_no_drop_ceiling((1, 0))

    assert ceiling is not None
    assert ceiling.length == 2
    assert ceiling.odd_steps == 1
    assert ceiling.numerator == 1
    assert ceiling.denominator == 1
    assert ceiling.ceiling == Fraction(1)


def test_prefix_no_drop_ceiling_ignores_supercritical_words() -> None:
    assert prefix_no_drop_ceiling((1,)) is None
    assert prefix_no_drop_ceiling((1, 1)) is None


def test_effective_no_drop_ceiling_uses_internal_prefix_constraints() -> None:
    ceiling = effective_no_drop_ceiling((0, 1, 1, 1, 0))

    assert ceiling is not None
    assert ceiling.word == (0, 1, 1, 1, 0)
    assert ceiling.ceiling == Fraction(0)
    assert ceiling.limiting_prefix.word == (0,)


def test_ending_zero_prefix_and_suffix_scans_are_exact() -> None:
    word = (1, 1, 0, 1, 0)

    prefixes = tuple(ending_zero_prefixes(word))
    suffixes = tuple(ending_zero_suffixes(word))

    assert [(item.start, item.stop, item.ceiling.word) for item in prefixes] == [
        (0, 5, (1, 1, 0, 1, 0)),
    ]
    assert [(item.start, item.stop, item.ceiling.word) for item in suffixes] == [
        (0, 5, (1, 1, 0, 1, 0)),
        (1, 5, (1, 0, 1, 0)),
        (2, 5, (0, 1, 0)),
        (3, 5, (1, 0)),
        (4, 5, (0,)),
    ]


def test_ending_zero_windows_can_be_limited_by_length() -> None:
    word = (1, 1, 0, 1, 0)

    windows = tuple(ending_zero_windows(word, max_length=2))

    assert [(item.start, item.stop, item.ceiling.word) for item in windows] == [
        (1, 3, (1, 0)),
        (2, 3, (0,)),
        (3, 5, (1, 0)),
        (4, 5, (0,)),
    ]


def test_best_ceiling_uses_exact_fraction_ordering() -> None:
    windows = tuple(ending_zero_windows((1, 0, 0), max_length=2))

    best = best_ceiling(windows)

    assert best is not None
    assert best.ceiling.word == (1, 0)
    assert best.ceiling.ceiling == Fraction(1)


def test_best_effective_ceiling_rejects_front_loaded_zero_boundary_artifact() -> None:
    windows = tuple(effective_ending_zero_windows((0, 1, 1, 1, 0), max_length=5))

    best = best_effective_ceiling(windows)

    assert best is not None
    assert best.ceiling.ceiling == Fraction(1)
    assert best.ceiling.word == (1, 0)


def test_best_synthetic_row_and_ab_row_are_comparable() -> None:
    synthetic = best_synthetic_row_ceiling(5, 3)
    ab = best_ab_row_ceiling(5, 3)
    synthetic_ending_zero = best_synthetic_row_ceiling(5, 3, ending_zero_only=True)
    ab_ending_zero = best_ab_row_ceiling(5, 3, ending_zero_only=True)
    synthetic_effective = best_effective_synthetic_row_ceiling(5, 3, ending_zero_only=True)
    ab_effective = best_effective_ab_row_ceiling(5, 3, ending_zero_only=True)

    assert synthetic is not None
    assert ab is not None
    assert synthetic_ending_zero is not None
    assert ab_ending_zero is not None
    assert synthetic_effective is not None
    assert ab_effective is not None
    assert synthetic.ceiling.ceiling >= ab.ceiling.ceiling
    assert synthetic.ceiling.denominator == ab.ceiling.denominator
    assert synthetic_ending_zero.ceiling.word[-1] == 0
    assert ab_ending_zero.ceiling.word[-1] == 0
    assert synthetic_effective.ceiling.ceiling >= ab_effective.ceiling.ceiling
    assert synthetic_effective.ceiling.word[-1] == 0
    assert ab_effective.ceiling.word[-1] == 0
