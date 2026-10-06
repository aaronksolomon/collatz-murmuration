from tools.probe_rt_legal_loss_wall import (
    closest_positive_row,
    exact_height_two_maximum,
    short_code_collisions,
)


def test_exact_legal_wall_starts_after_21_13() -> None:
    maximum4, witness = exact_height_two_maximum(21, 13)

    assert closest_positive_row(13) == (21, 13)
    assert maximum4 == 13_971_120
    assert maximum4 < 4 * ((1 << 21) + 3**13)
    assert witness == (0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0)

    crossing4, _ = exact_height_two_maximum(23, 14)
    assert crossing4 == 54_729_744
    assert crossing4 > 4 * ((1 << 23) + 3**14)


def test_first_crossing_short_code_pairs_are_exhaustive_and_rejected() -> None:
    language, collisions, statistics = short_code_collisions(23, 14)

    assert len(language) == 11_169
    assert statistics == {
        "legal_bridges": 11_169,
        "distinct_losses": 11_169,
        "distinct_codes": 11_169,
        "max_code_multiplicity": 1,
        "short_candidate_pairs": 12,
        "decoder_reaching_pairs": 12,
        "decoder_acceptances": 0,
        "carry_bound": 1,
    }
    assert {record["loss_chord"] for record in collisions} == {2_354_660}
    assert {record["intercept_oscillation"] for record in collisions} == {10_816_917}
