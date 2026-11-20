from fractions import Fraction

from collatz.sr04_alignment import alignment_bits, alignment_example, phase_windows, seam_paths


def test_published_witness_and_exact_seam():
    e = alignment_example()
    assert (e.states[-1], e.cut, e.seam) == (11738036600, 439, 46)
    assert e.roots[e.cut] == min(e.roots)
    assert e.states[e.cut] == min(e.states)
    assert Fraction(46, 10**7) < e.ratio < Fraction(48, 10**7)
    assert 6.77e-6 < e.bonus < 6.78e-6
    actual, formal = seam_paths(e)
    assert tuple(map(Fraction, actual[:47])) == formal[:47]
    assert actual[47] != formal[47]
    assert formal[47].denominator == 2


def test_native_unit_depth_returns_keep_row_scope_and_strict_direction():
    rows = phase_windows()
    assert [r["count"] for r in rows[5:8]] == [306, 307, 306]
    assert [r["count"] for r in rows[12:15]] == [306, 305, 306]
    assert rows[7]["bonus_microbits"] < rows[5]["bonus_microbits"]
    assert rows[14]["bonus_microbits"] > rows[12]["bonus_microbits"]
    assert rows[6]["bonus_microbits"] is None
    assert rows[13]["bonus_microbits"] is None


def test_tiny_root_ratio_precision_does_not_round_to_zero():
    assert alignment_bits(Fraction(1, 10**30)) > 0
    assert alignment_bits(Fraction(1, 2)) == 1
    assert alignment_bits(Fraction(3)) == -1


def test_transported_profile_ratio_moves_only_at_odd_correction_steps():
    e = alignment_example()
    for x, xp, root, rp in zip(e.states[:-1], e.states[1:], e.roots[:-1], e.roots[1:], strict=True):
        ratio = root / x
        expected = (1 - ratio) / (3 * x + 1) if x % 2 else 0
        assert rp / xp - ratio == expected
