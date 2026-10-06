import random

from tools.probe_symbolic_floor_structure import (
    random_fixed_row_word,
    run_probe,
    threshold_summaries,
)


def test_random_fixed_row_word_has_requested_weight() -> None:
    word = random_fixed_row_word((10, 6), random.Random(1))

    assert len(word) == 10
    assert sum(word) == 6


def test_threshold_summaries_counts_selected_records() -> None:
    class Dummy:
        def __init__(self, floor: float, loss: float = 1.0) -> None:
            self.floor_ratio = floor
            self.local_minima = 1
            self.weighted_loss_bits = loss
            self.deficit_area = 0.1 + floor
            self.share32 = floor
            self.candidate_top1_share = 0.2 + floor
            self.candidate_top5_share = 0.5 + floor
            self.dominant_rel_haar_root = 0
            self.low_count_1_1 = 1
            self.low_count_1_5 = 2
            self.low_count_2 = 3
            self.max_one_run = 2
            self.max_zero_run = 3

    summaries = threshold_summaries(
        (Dummy(0.1, 3.0), Dummy(0.3, 2.0), Dummy(0.5, 1.0)),
        thresholds=(0.25, 0.4),
        max_losses=(2.0,),
        max_deficits=(0.4,),
        max_share32s=(0.3,),
    )

    assert summaries[0].label == "all"
    assert summaries[0].count == 3
    assert summaries[1].count == 2
    assert summaries[2].count == 1
    assert summaries[3].label == "loss<=2"
    assert summaries[3].count == 2
    assert summaries[4].label == "deficit<=0.4"
    assert summaries[4].count == 2
    assert summaries[5].label == "share32<=0.3"
    assert summaries[5].count == 2


def test_run_probe_includes_ab_and_all_cohorts() -> None:
    summaries = run_probe(
        row=(12, 7),
        samples=20,
        thresholds=(0.2,),
        rng=random.Random(2),
    )

    assert summaries[0].label == "AB"
    assert summaries[1].label == "all"
    assert summaries[1].count == 20
