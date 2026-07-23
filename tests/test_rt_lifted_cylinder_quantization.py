import math
from fractions import Fraction

from collatz.cylinders import cylinder_pair, word_summary
from tools.probe_constrained_rho_floor_loss import rooted_from_bridge
from tools.probe_rt_reduced_code_fibers import legal_bridges
from tools.probe_rt_sheet_crf_normalization import reduced_weights


def _parity_word(bridge: tuple[int, ...], n0: int, u0: int) -> tuple[int, ...]:
    gaps = rooted_from_bridge(bridge, n0 - u0)
    return tuple(value for gap in gaps for value in (1, *(0,) * gap))


def _legal_envelope(n0: int, u0: int, height: int | None) -> Fraction:
    z0 = n0 - u0
    return sum(
        Fraction(weight)
        * (
            1
            - Fraction(
                1,
                1 << min((phase * z0) // u0, height) if height is not None else 1 << ((phase * z0) // u0),
            )
        )
        for phase, weight in enumerate(reduced_weights(n0, u0))
    )


def _first_surviving_row(height: int | None) -> tuple[int, int]:
    for u0 in range(1, 307):
        n0 = (3**u0).bit_length()
        if math.gcd(n0, u0) != 1:
            continue
        mathsf_u = 1 << n0
        mathsf_v = 3**u0
        d0 = mathsf_u - mathsf_v
        if Fraction(mathsf_u**2, d0) > 2**71 and _legal_envelope(n0, u0, height) >= 4 * (mathsf_u + mathsf_v):
            return n0, u0
    raise AssertionError("declared scan did not find a surviving row")


def test_every_small_legal_cylinder_starts_three_mod_four() -> None:
    for bridge in legal_bridges(13, 8):
        pair = cylinder_pair(word_summary(_parity_word(bridge, 13, 8)))
        assert pair.residue % 4 == 3


def test_exact_envelope_and_first_surviving_rows() -> None:
    observed = max(
        sum(
            Fraction(weight) * (1 - Fraction(1, 1 << bridge[index]))
            for index, weight in enumerate(reduced_weights(13, 8))
        )
        for bridge in legal_bridges(13, 8)
    )
    assert observed == _legal_envelope(13, 8, 2)
    assert _first_surviving_row(2) == (78, 49)
    assert _first_surviving_row(3) == (73, 46)
    assert _first_surviving_row(4) == (65, 41)
    assert _first_surviving_row(None) == (65, 41)


def test_positive_top_layer_peel_on_one_phase_regressions() -> None:
    # a=1 gives G(U)=U.  U=1 is top-layer and U=2 is one level below.
    for value, top_indicator, expected_truncated_source in ((1, 1, 1), (2, 0, 1)):
        peeled = (value - top_indicator) // 2
        correction = top_indicator - 2 * top_indicator
        assert peeled == (0 if value == 1 else 1)
        assert peeled == expected_truncated_source + correction
