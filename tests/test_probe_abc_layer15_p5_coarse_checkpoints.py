from tools.probe_abc_layer15_p5_coarse_checkpoints import parse_args  # noqa: F401
from tools.probe_abc_layer15_p5_normalized_interface import (
    local_word_for_support_index,
    parse_h_values,
)
from tools.probe_ab_sturmian_layer import transport_data_to_entrance


def test_parse_h_values() -> None:
    assert parse_h_values("0,1,2,4") == (0, 1, 2, 4)


def test_coarse_word_and_transport_on_known_row() -> None:
    n = 149
    u = 94
    phase = 86
    word = tuple(int(((j + 1) * n) // u - (j * n) // u) - 1 for j in range(u))
    # `uniform_ab_parity_vector` is not needed here; just check transport helper shape.
    assert local_word_for_support_index(n, u, support_index=54) == "2-2-1-2-1-2-1"
    ell, odd, offset = transport_data_to_entrance(word, start=phase, entrance=phase)
    assert (ell, odd, offset) == (0, 0, 0)
