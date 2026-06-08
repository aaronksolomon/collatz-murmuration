from random import Random

from tools.probe_cylinder_extension_tail import (
    CylinderSpec,
    random_completion,
    random_matched_spec,
    score_spec,
)


def test_random_completion_preserves_row_and_cylinder() -> None:
    spec = CylinderSpec(
        label="case",
        row=(12, 6),
        incoming=(1, 0),
        outgoing=(1, 1, 0),
    )

    word = random_completion(spec, rng=Random(1))

    assert len(word) == 12
    assert sum(word) == 6
    assert word[:3] == spec.outgoing
    assert word[-2:] == spec.incoming


def test_random_matched_spec_preserves_block_one_counts() -> None:
    spec = CylinderSpec(
        label="case",
        row=(20, 10),
        incoming=(1, 0, 0, 1),
        outgoing=(1, 1, 0, 0, 1),
    )

    control = random_matched_spec(spec, rng=Random(2), label="control")

    assert control.row == spec.row
    assert len(control.incoming) == len(spec.incoming)
    assert len(control.outgoing) == len(spec.outgoing)
    assert sum(control.incoming) == sum(spec.incoming)
    assert sum(control.outgoing) == sum(spec.outgoing)


def test_score_spec_returns_rates() -> None:
    spec = CylinderSpec(
        label="case",
        row=(20, 10),
        incoming=(1, 0),
        outgoing=(1, 0, 1),
    )

    stats = score_spec(spec, samples=10, rng=Random(3))

    assert stats.samples == 10
    assert 0.0 <= stats.root_min_rate <= 1.0
    assert 0.0 <= stats.loss3_rate <= 1.0
