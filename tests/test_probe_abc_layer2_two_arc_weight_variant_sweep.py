from fractions import Fraction

from tools.probe_abc_layer2_reflected_two_arc_kernel import prefix_ones
from tools.probe_abc_layer2_two_arc_weight_variant_sweep import WeightVariant, local_weight, weight_variants


def test_weight_variants_cover_expected_grid() -> None:
    assert len(weight_variants()) == 96


def test_local_weight_uses_shift_and_suffix_convention() -> None:
    bits = (1, 0, 1, 0)
    prefix = prefix_ones(bits)
    variant = WeightVariant(
        prefix_source="defect",
        index_shift=1,
        exponent_side="suffix",
        arc_phase_shift=1,
        sign_mode="new_minus_old",
        odd_weight="none",
    )

    assert local_weight(prefix=prefix, bits=bits, variant=variant, n=4, flip_index=0) == Fraction(18, 1)
