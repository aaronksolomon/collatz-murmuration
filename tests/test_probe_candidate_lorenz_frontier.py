from tools.probe_candidate_lorenz_frontier import (
    LorenzRecord,
    frontier_records,
    residual_records,
    selected_lorenz,
)


def record(word_int: int, floor: float, prefixes: tuple[float, ...]) -> LorenzRecord:
    return LorenzRecord(
        word=(1, 0, 1),
        word_int=word_int,
        floor_ratio=floor,
        effective_support=2.0,
        lorenz_prefixes=prefixes,
        local_minima=3,
        max_one_run=2,
        max_zero_run=1,
        ab_hamming_distance=0,
        low_count_1_1=1,
        low_count_1_5=2,
        low_count_2=3,
    )


def test_selected_lorenz_saturates_at_available_prefixes() -> None:
    item = record(1, 0.5, (0.4, 0.7, 1.0))

    assert selected_lorenz(item, 1) == 0.4
    assert selected_lorenz(item, 5) == 1.0


def test_frontier_records_track_max_and_floor_weighted_max() -> None:
    ab = record(10, 1.0, (0.2, 0.4, 1.0))
    records = (
        record(1, 0.4, (0.8, 1.0)),
        record(2, 0.9, (0.5, 0.9, 1.0)),
        ab,
    )

    frontiers = frontier_records(
        records,
        ab_record=ab,
        thresholds=(0.5,),
        prefix_sizes=(1,),
    )

    assert len(frontiers) == 1
    assert frontiers[0].max_lorenz_word_int == 2
    assert frontiers[0].max_floor_lorenz_word_int == 2
    assert frontiers[0].ab_lorenz == 0.2


def test_residual_records_track_positive_and_high_floor_negative_witnesses() -> None:
    ab = record(10, 1.0, (0.4, 0.8, 1.0))
    positive = record(1, 0.9, (0.7, 0.9, 1.0))
    negative = record(2, 0.8, (0.3, 0.6, 1.0))

    groups = residual_records(
        (positive, negative, ab),
        ab_record=ab,
        prefix_sizes=(1,),
        top=3,
        high_floor_threshold=0.75,
    )

    assert groups[0][0] == "k=1 positive residual"
    assert groups[0][1][0].word_int == 1
    assert abs(groups[0][1][0].residual - 0.23) < 1e-12
    assert groups[1][0] == "k=1 negative residual floor>=0.75"
    assert {item.word_int for item in groups[1][1]} == {2, 10}
