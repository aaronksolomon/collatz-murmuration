from tools.probe_rt_reduced_code_fibers import (
    bridge_loss,
    find_heterogeneous_cycles,
    legal_bridges,
)
from tools.probe_rt_sheet_crf_normalization import reduced_weights


def test_legality_aware_generator_matches_first_crossing_language() -> None:
    bridges = tuple(legal_bridges(23, 14))
    weights = reduced_weights(23, 14)

    assert len(bridges) == 11_169
    assert len({bridge_loss(bridge, weights=weights) for bridge in bridges}) == 11_169
    assert all(bridge[0] == bridge[-1] == 0 for bridge in bridges)


def test_bounded_cycle_search_recovers_exact_affine_two_cycle() -> None:
    cycles = find_heterogeneous_cycles(
        defects=(3, 62),
        mathsf_u=32,
        mathsf_v=27,
        carry_bound=1,
        max_length=4,
    )

    assert any(set(cycle["defects"]) == {3, 62} for cycle in cycles)
