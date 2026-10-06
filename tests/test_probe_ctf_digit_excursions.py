from tools.probe_ctf_digit_excursions import (
    Excursion,
    primitive_excursions,
    trace_digit_path,
)


def test_trace_digit_path_reproduces_forced_departure_and_return() -> None:
    path = trace_digit_path(
        11,
        (0, 1),
        increments=(0, 1),
        source=(1, 1),
        codistances=(0, 0),
        base=16,
    )
    assert path is not None
    assert path.eta == (11, 17, 13)
    assert path.low == (11, 1, 13)
    assert path.high == (0, 1, 0)
    assert path.carries == (2, -3)


def test_primitive_excursions_preserve_order_and_classify_elementary() -> None:
    assert primitive_excursions((0, 1, 0, 0, 2, 1, 0)) == (
        Excursion(0, 2, (0, 1, 0)),
        Excursion(3, 6, (0, 2, 1, 0)),
    )
    assert primitive_excursions((0, 1, 0))[0].elementary
    assert not primitive_excursions((0, 2, 1, 0))[0].elementary
