from random import Random

from tools.probe_cylinder_extension_tail import CylinderSpec
from tools.probe_cylinder_scale_cap_tail import (
    expand_specs,
    random_root_visible_matched_spec,
    row_context,
    run_probe,
    score_spec,
    summarize_records,
)


def test_summarize_records_handles_empty_cohort() -> None:
    summary = summarize_records((), gap_bits=(4.0, 8.0))

    assert summary.count == 0
    assert summary.floor == (None, None, None)
    assert summary.gap_bounds == ((None, None, None), (None, None, None))


def test_expand_specs_adds_matched_controls() -> None:
    spec = CylinderSpec("case", (20, 10), (1, 0, 1), (1, 1, 0, 0))

    expanded = expand_specs((spec,), matched_controls=2, rng=Random(1))

    assert len(expanded) == 3
    assert expanded[0] == spec
    assert all(control.row == spec.row for control in expanded[1:])
    assert all(sum(control.incoming) == sum(spec.incoming) for control in expanded[1:])
    assert all(sum(control.outgoing) == sum(spec.outgoing) for control in expanded[1:])


def test_root_visible_control_accepts_zero_minimum_requirement() -> None:
    spec = CylinderSpec("case", (20, 10), (1, 0, 1), (1, 1, 0, 0))

    control = random_root_visible_matched_spec(
        spec,
        rng=Random(2),
        label="control",
        pilot_samples=2,
        min_root_hits=0,
        max_attempts=1,
    )

    assert control.row == spec.row
    assert sum(control.incoming) == sum(spec.incoming)
    assert sum(control.outgoing) == sum(spec.outgoing)
    assert "root-visible" in control.label


def test_score_spec_buckets_raw_root_and_canonical_records() -> None:
    spec = CylinderSpec("case", (20, 10), (1, 0), (1, 0, 1))

    records = score_spec(
        spec,
        samples=10,
        rng=Random(2),
        context=row_context(spec.row),
        gap_bits=(4.0, 8.0),
    )

    assert records.samples == 10
    assert len(records.raw) == 10
    assert len(records.root_min) <= len(records.raw)
    assert len(records.canonical) <= len(records.raw)


def test_run_probe_returns_named_row_results(tmp_path) -> None:
    output = tmp_path / "report.md"

    results = run_probe(
        row=(317, 190),
        samples=2,
        matched_controls=0,
        root_visible_controls=False,
        control_pilot_samples=2,
        control_min_root_hits=0,
        control_max_attempts=1,
        gap_bits=(4.0,),
        seed=3,
        output=output,
        progress_every=0,
    )

    assert results
    assert output.read_text(encoding="utf-8").startswith(
        "# Cylinder-Conditioned Scale/Cap Tail Probe"
    )
