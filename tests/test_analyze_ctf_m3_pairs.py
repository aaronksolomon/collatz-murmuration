import csv
import json

import pytest

from tools.analyze_ctf_m3_pairs import (
    ConformalIndex,
    ambient_decomposition,
    analyze,
    support_minimality,
)


def _pair_row(
    pair_id: int,
    delta: tuple[int, int, int],
    *,
    domain: str = "positive",
) -> dict[str, object]:
    support = tuple(index for index, value in enumerate(delta) if value)
    sign = "".join("+" if value > 0 else "-" if value < 0 else "0" for value in delta)
    interval = {
        "length": 3,
        "delta_theta": sum(delta),
    }
    history_record = {
        "delta_debt": delta,
        "delta_bits": tuple(value & 1 for value in delta),
    }
    closure = "not_applicable" if domain == "height_zero_control" else True
    return {
        "pair_id": pair_id,
        "domain": domain,
        "n": 5,
        "u": 3,
        "delta_l": json.dumps(delta),
        "delta_v": json.dumps(delta),
        "delta_y": json.dumps(delta),
        "source_support": json.dumps(support),
        "source_support_size": len(support),
        "source_support_span": len(support),
        "profile_l1": sum(abs(value) for value in delta),
        "response_sign_pattern": sign,
        "response_l1": sum(abs(value) for value in delta),
        "response_linf": max(abs(value) for value in delta),
        "delta_height": 1,
        "height_direction": "up",
        "cap_tree_symmetric_difference": len(support),
        "return_boundary_edit_count": 0,
        "common_refinement_intervals": json.dumps([interval]),
        "nonzero_interval_changes": 1,
        "rational_contraction_valid": 1,
        "full_lap_holonomy_valid": 1,
        "one_interval_divisibility": 1,
        "endpoint1_rational_divided_closure_valid": closure,
        "endpoint2_rational_divided_closure_valid": True,
        "endpoint1_modular_certificate": json.dumps(
            {"cycle_period": 4, "cycle_entry_scale": 6}
        ),
        "endpoint2_modular_certificate": json.dumps(
            {"cycle_period": 4, "cycle_entry_scale": 7}
        ),
        "signed_digit_debt_history": json.dumps(
            {"records": [history_record], "common_tail_scale": 8}
        ),
    }


def _write_inputs(tmp_path):
    pairs = [
        _pair_row(1, (1, 0, 0)),
        _pair_row(2, (0, 1, 0)),
        _pair_row(3, (1, 1, 0)),
        _pair_row(4, (2, 0, 0)),
        _pair_row(5, (-1, 0, 0)),
    ]
    controls = [_pair_row(1, (1, 0, 0), domain="height_zero_control")]
    fields = tuple(pairs[0])
    pair_path = tmp_path / "m3_pairs.csv"
    control_path = tmp_path / "m3_controls.csv"
    for path, rows in ((pair_path, pairs), (control_path, controls)):
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
    metadata_path = tmp_path / "m3_metadata.json"
    metadata_path.write_text(
        json.dumps(
            {
                "status": "complete",
                "written_positive_pairs": len(pairs),
                "control_incidences": len(controls),
            }
        ),
        encoding="utf-8",
    )
    return pair_path, control_path, metadata_path


def test_support_and_conformal_helpers_are_exact() -> None:
    assert support_minimality({1, 2, 3}, dimension=3) == {
        1: True,
        2: True,
        3: False,
    }
    index = ConformalIndex({(1, 0), (0, 1), (1, 1), (2, 0)})
    assert index.decomposition((1, 0)) is None
    assert index.decomposition((1, 1)) == ((0, 1), (1, 0))
    assert index.decomposition((2, 0)) == ((1, 0), (1, 0))
    assert ambient_decomposition((1, 0)) is None
    assert ambient_decomposition((2, 0)) == ((1, 0), (1, 0))


def test_analyzer_deduplicates_sign_and_writes_exact_witnesses(tmp_path) -> None:
    pair_path, control_path, probe_metadata_path = _write_inputs(tmp_path)
    prefix = tmp_path / "analysis"
    metadata = analyze(
        pair_path=pair_path,
        control_path=control_path,
        probe_metadata_path=probe_metadata_path,
        output_prefix=prefix,
        checkpoint_every=2,
        progress_seconds=3,
        command="pytest M3 analyzer",
    )

    assert metadata["status"] == "complete"
    assert metadata["positive_pair_records"] == 5
    assert metadata["control_records"] == 1
    assert metadata["unique_symmetric_exchanges"] == 4
    assert metadata["support_inclusion_minimal_exchanges"] == 3
    assert metadata["minimum_cardinality_exchanges"] == 3
    assert metadata["realized_conformally_indecomposable"] == 2
    assert metadata["ambient_conformally_indecomposable"] == 2
    assert metadata["validation_failures"] == 0

    with (tmp_path / "analysis_minimal_exchanges.csv").open(
        newline="", encoding="utf-8"
    ) as handle:
        exchanges = {
            tuple(json.loads(row["delta_y"])): row for row in csv.DictReader(handle)
        }
    assert len(exchanges) == 4
    assert exchanges[(1, 0, 0)]["pair_occurrences"] == "2"
    assert exchanges[(1, 1, 0)]["support_inclusion_minimal"] == "0"
    assert exchanges[(1, 1, 0)]["realized_conformally_indecomposable"] == "0"
    left = tuple(json.loads(exchanges[(1, 1, 0)]["realized_decomposition_left"]))
    right = tuple(json.loads(exchanges[(1, 1, 0)]["realized_decomposition_right"]))
    assert tuple(a + b for a, b in zip(left, right, strict=True)) == (1, 1, 0)
    assert exchanges[(2, 0, 0)]["ambient_conformally_indecomposable"] == "0"

    with (tmp_path / "analysis_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    positive = next(row for row in rows if row["domain"] == "positive")
    control = next(row for row in rows if row["domain"] == "height_zero_control")
    assert positive["unique_symmetric_exchanges"] == "4"
    assert positive["minimum_support_cardinality"] == "1"
    assert control["unique_symmetric_exchanges"] == "0"
    assert json.loads(positive["modular_period_histogram"]) == {"4": 5}
    assert json.loads(positive["cycle_entry_scale_histogram"]) == {"7": 5}
    assert (tmp_path / "analysis_signatures.csv").exists()
    assert (tmp_path / "analysis_signatures.json").exists()
    assert "not a frozen motif dictionary" in (
        tmp_path / "analysis_summary.md"
    ).read_text(encoding="utf-8")

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        analyze(
            pair_path=pair_path,
            control_path=control_path,
            probe_metadata_path=probe_metadata_path,
            output_prefix=prefix,
            checkpoint_every=2,
            progress_seconds=3,
            command="pytest overwrite",
        )
