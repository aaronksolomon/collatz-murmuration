from random import Random

from tools.probe_cylinder_extension_tail import CylinderSpec, named_h6_specs
from tools.probe_extension_tail_survey import (
    _ARM_MATCHED,
    _ARM_NAMED,
    _ARM_RANDOM,
    SurveyArm,
    SurveyStats,
    build_arms,
    format_stat_row,
    random_symbolic_spec,
    run_survey,
    score_arm,
)


def test_random_symbolic_spec_has_correct_row_and_depths() -> None:
    spec = random_symbolic_spec(
        (20, 12),
        incoming_depth=4,
        outgoing_depth=6,
        rng=Random(1),
        label="test",
    )

    assert spec.row == (20, 12)
    assert len(spec.incoming) == 4
    assert len(spec.outgoing) == 6


def test_random_symbolic_spec_bits_are_binary() -> None:
    spec = random_symbolic_spec(
        (20, 12),
        incoming_depth=4,
        outgoing_depth=6,
        rng=Random(2),
        label="test",
    )

    assert all(b in (0, 1) for b in spec.incoming)
    assert all(b in (0, 1) for b in spec.outgoing)


def test_build_arms_count_and_types() -> None:
    named = named_h6_specs()[:2]
    arms = build_arms(
        named,
        matched_controls=2,
        random_baselines=1,
        incoming_depth=6,
        outgoing_depth=10,
        rng=Random(3),
    )

    assert len(arms) == 2 * (1 + 2 + 1)
    named_arms = [a for a in arms if a.arm_type == _ARM_NAMED]
    matched_arms = [a for a in arms if a.arm_type == _ARM_MATCHED]
    random_arms = [a for a in arms if a.arm_type == _ARM_RANDOM]
    assert len(named_arms) == 2
    assert len(matched_arms) == 4
    assert len(random_arms) == 2


def test_build_arms_parent_label_matches_named_spec() -> None:
    named = named_h6_specs()[:1]
    arms = build_arms(
        named,
        matched_controls=1,
        random_baselines=1,
        incoming_depth=6,
        outgoing_depth=10,
        rng=Random(4),
    )

    parent = named[0].label
    assert all(a.parent_label == parent for a in arms)


def test_score_arm_rates_in_unit_interval() -> None:
    spec = CylinderSpec(
        label="test",
        row=(20, 12),
        incoming=(1, 0, 1, 0),
        outgoing=(1, 0, 1, 0, 1, 0),
    )
    arm = SurveyArm(_ARM_NAMED, 0, "test", spec)
    stats = score_arm(
        arm,
        samples=50,
        rng=Random(5),
        global_offset=0,
        global_total=50,
        progress_interval=10,
    )

    assert stats.samples == 50
    for rate in (
        stats.root_min_rate,
        stats.canonical_rate,
        stats.loss2_rate,
        stats.loss25_rate,
        stats.loss3_rate,
        stats.loss35_rate,
        stats.floor10_rate,
        stats.floor15_rate,
        stats.floor20_rate,
        stats.loss3_floor15_rate,
    ):
        assert 0.0 <= rate <= 1.0


def test_score_arm_loss_thresholds_are_nested() -> None:
    spec = CylinderSpec(
        label="test",
        row=(20, 12),
        incoming=(1, 0),
        outgoing=(1, 1, 0),
    )
    arm = SurveyArm(_ARM_NAMED, 0, "test", spec)
    stats = score_arm(
        arm,
        samples=200,
        rng=Random(6),
        global_offset=0,
        global_total=200,
        progress_interval=100,
    )

    assert stats.loss2_rate <= stats.loss25_rate
    assert stats.loss25_rate <= stats.loss3_rate
    assert stats.loss3_rate <= stats.loss35_rate
    assert stats.floor20_rate <= stats.floor15_rate
    assert stats.floor15_rate <= stats.floor10_rate


def test_run_survey_returns_one_stat_per_arm() -> None:
    named = named_h6_specs()[:1]
    arms = build_arms(
        named,
        matched_controls=1,
        random_baselines=1,
        incoming_depth=6,
        outgoing_depth=10,
        rng=Random(7),
    )
    stats = run_survey(
        arms,
        samples=20,
        rng=Random(8),
        progress_interval=10,
        output=None,
    )

    assert len(stats) == len(arms)
    assert all(isinstance(s, SurveyStats) for s in stats)


def test_format_stat_row_contains_arm_type() -> None:
    spec = CylinderSpec(
        label="parent",
        row=(20, 12),
        incoming=(1, 0),
        outgoing=(1, 0, 1),
    )
    arm = SurveyArm(_ARM_MATCHED, 2, "parent", spec)
    stats = score_arm(
        arm,
        samples=10,
        rng=Random(9),
        global_offset=0,
        global_total=10,
        progress_interval=10,
    )
    row = format_stat_row(stats)

    assert "matched-2" in row
    assert "parent" in row
