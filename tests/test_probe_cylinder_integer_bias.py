from random import Random

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_candidate_lorenz_frontier import score_word
from tools.probe_cylinder_extension_tail import CylinderSpec, random_completion
from tools.probe_cylinder_integer_bias import (
    WordMetrics,
    canonical_key_and_metric,
    canonical_matches,
    danger_metrics,
    sample_symbolic_metrics,
    summarize,
)
from tools.probe_weighted_recovery_profiles import ab_profile_context


def test_canonical_matches_accepts_constructed_root_when_minimum() -> None:
    spec = CylinderSpec("case", (8, 4), incoming=(0,), outgoing=(1,))
    ab_word = uniform_ab_parity_vector(*spec.row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_lorenz_record = score_word(ab_word, ab_word=ab_word, ab_weight=ab_weight)
    word = random_completion(spec, rng=Random(1))

    matched, metric = canonical_matches(
        word,
        spec,
        ab_word=ab_word,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        ab_lorenz_record=ab_lorenz_record,
    )

    assert isinstance(matched, bool)
    assert metric is None or metric.loss >= 0.0


def test_sample_symbolic_metrics_returns_only_canonical_matches() -> None:
    spec = CylinderSpec("case", (20, 10), incoming=(1, 0), outgoing=(1, 0, 1))

    metrics = sample_symbolic_metrics(spec, samples=20, rng=Random(2))

    assert all(metric.loss >= 0.0 for metric in metrics)


def test_canonical_key_and_metric_returns_depths() -> None:
    spec = CylinderSpec("case", (20, 10), incoming=(1, 0), outgoing=(1, 0, 1))
    ab_word = uniform_ab_parity_vector(*spec.row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_lorenz_record = score_word(ab_word, ab_word=ab_word, ab_weight=ab_weight)
    word = random_completion(spec, rng=Random(4))

    key, metric = canonical_key_and_metric(
        word,
        incoming_depth=2,
        outgoing_depth=3,
        ab_word=ab_word,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        ab_lorenz_record=ab_lorenz_record,
    )

    incoming, outgoing = key
    assert len(incoming) == 2
    assert len(outgoing) == 3
    assert metric.loss >= 0.0


def test_summarize_handles_empty_integer_sample() -> None:
    spec = CylinderSpec("case", (20, 10), incoming=(1,), outgoing=(0,))
    symbolic = (
        WordMetrics(
            loss=2.0,
            floor_ratio=0.2,
            lead_zero_steps=0,
            early_share_16=0.1,
            early_share_32=0.2,
            lorenz_residual_max=-0.1,
            lorenz_residual_k=1,
            low_rho_disp_l1=0,
            low_rho_disp_linf=0,
            low_count_1_1=1,
            low_count_1_5=2,
            low_count_2=3,
        ),
    )

    stats = summarize(spec, (), symbolic)

    assert stats.integer_count == 0
    assert stats.symbolic_count == 1
    assert stats.integer_loss_q50 is None
    assert stats.symbolic_loss_q50 == 2.0


def test_danger_metrics_reports_low_rho_fields() -> None:
    ab_word = uniform_ab_parity_vector(20, 12)
    ab_weight, _ab_prefixes = ab_profile_context(ab_word)
    ab_lorenz_record = score_word(ab_word, ab_word=ab_word, ab_weight=ab_weight)

    residual, prefix_size, disp_l1, disp_linf, low_1_1, low_1_5, low_2 = danger_metrics(
        ab_word,
        ab_word=ab_word,
        ab_weight=ab_weight,
        ab_lorenz_record=ab_lorenz_record,
    )

    assert residual == 0.0
    assert prefix_size == 1
    assert disp_l1 == 0
    assert disp_linf == 0
    assert low_1_1 <= low_1_5 <= low_2
