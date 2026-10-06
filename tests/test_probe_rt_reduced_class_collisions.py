from tools.probe_rt_reduced_class_collisions import legal_prefix_count


def test_legal_prefix_count_matches_small_direct_language() -> None:
    assert legal_prefix_count(n=5, u=3, height=1, prefix_length=3) == 2
    assert legal_prefix_count(n=65, u=41, height=1, prefix_length=21) == 52_488
