import inspect
import json
from pathlib import Path

import pytest

import tools.probe_ctf_return_patch_motifs as step5
from tools.probe_ctf_first_return_refinement import (
    CAP_NAMESPACE,
    ROOTED_NAMESPACE,
    Endpoint,
    RowSpec,
    analyze_endpoint,
    analyze_transition,
)
from tools.probe_ctf_root_phase_transport import canonical_root


def _row5() -> RowSpec:
    return RowSpec(
        row_id=1,
        n=5,
        u=3,
        denominator=5,
        increments=(0, 1, 1),
        weights=(9, 6, 8),
        m4b_row_id=1,
        m4c_row_id=1,
    )


def _endpoint(
    levels: tuple[int, ...],
    *,
    namespace: str = CAP_NAMESPACE,
    input_id: int = 1,
) -> Endpoint:
    row = _row5()
    analysis = analyze_endpoint(row, levels)
    return Endpoint(
        endpoint_id=input_id,
        namespace=namespace,
        input_vertex_id=input_id,
        row=row,
        levels=tuple(analysis["levels"]),
        height=int(analysis["height"]),
        source=tuple(analysis["source"]),
        response=tuple(analysis["response_numerators"]),
        character=int(analysis["character"]),
        residue=int(analysis["residue"]),
        integral_response=bool(analysis["integral_response"]),
        return_scope=str(analysis["return_scope"]),
        top_indicator=(tuple(analysis["top_indicator"]) if analysis["top_indicator"] is not None else None),
        peeled_source=(tuple(analysis["peeled_source"]) if analysis["peeled_source"] is not None else None),
        peeled_response=(
            tuple(analysis["peeled_response_numerators"])
            if analysis["peeled_response_numerators"] is not None
            else None
        ),
        boundaries=tuple(analysis["boundaries"]),
        arcs=list(analysis["arcs"]),
        integral_scope=str(analysis["integral_scope"]),
    )


def test_frozen_cap_and_cell_rewrite_formulas() -> None:
    cap_source = _endpoint((2, 0, 1))
    below = step5.rewrite_cap_top_indicator(
        cap_source,
        height_threshold=1,
    )
    top = step5.rewrite_cap_top_indicator(
        cap_source,
        height_threshold=2,
    )
    assert below.branch == "below_top_preserves"
    assert below.indicator == (1, 0, 0)
    assert top.branch == "top_delete_expands"
    assert top.indicator == (1, 0, 1)

    fixed_source = _endpoint((0, 0, 1))
    fixed = step5.rewrite_cell_top_indicator(
        fixed_source,
        edited_phase=0,
        sign=1,
    )
    assert fixed.branch == "fixed_height"
    assert fixed.indicator == (1, 0, 1)

    height_source = _endpoint((1, 0, 1))
    upward = step5.rewrite_cell_top_indicator(
        height_source,
        edited_phase=0,
        sign=1,
    )
    assert upward.branch == "height_up"
    assert upward.indicator == (1, 0, 0)

    downward = step5.rewrite_cell_top_indicator(
        cap_source,
        edited_phase=0,
        sign=-1,
    )
    assert downward.branch == "height_down"
    assert downward.indicator == (1, 0, 1)
    assert downward.required_causal_width == cap_source.row.u


def test_rooted_hierarchical_codec_lifts_edits_and_reroots() -> None:
    source = _endpoint(
        (0, 0, 1),
        namespace=ROOTED_NAMESPACE,
    )
    result = step5.endpoint_codec(
        step5.ROOTED_FAMILY,
        source,
        {
            "source_lift_phase": 2,
            "edited_phase": 0,
            "sign": -1,
        },
    )
    assert result.auxiliary["source_normalized_levels"] == (2, 0, 1)
    assert result.auxiliary["target_normalized_levels"] == (1, 0, 1)
    target_root = canonical_root(source.row.increments, (1, 0, 1))
    assert result.analysis["levels"] == target_root.rooted_levels
    assert result.auxiliary["target_inverse_phase"] == target_root.inverse_phase
    assert result.auxiliary["flat_motif_eligible"] is False
    assert len(result.auxiliary["derived_source_root_signature"]) == 64
    assert len(result.auxiliary["derived_target_root_signature"]) == 64
    assert result.auxiliary["derived_parallel_class"] == tuple(
        sorted(
            (
                result.auxiliary["derived_source_root_signature"],
                result.auxiliary["derived_target_root_signature"],
            )
        )
    )
    assert len(result.auxiliary["derived_occurrence_key"]) == 64
    assert (
        step5.predict_top_indicator(
            step5.ROOTED_FAMILY,
            source,
            {
                "source_lift_phase": 2,
                "edited_phase": 0,
                "sign": -1,
            },
        )
        is None
    )


def test_rooted_parallel_audit_reconstructs_bijection_and_multiplicity() -> None:
    source_signature = "a" * 64
    target_signature = "b" * 64
    parallel_class = (source_signature, target_signature)

    def record(
        occurrence_key: str,
        *,
        stored_key: str = "5:3:17:23",
        multiplicity: int = 2,
    ) -> dict[str, object]:
        return {
            "n": 5,
            "u": 3,
            "family": step5.ROOTED_FAMILY,
            "layer": step5.ROOTED_BASELINE_LAYER,
            "rooted_shift_audit": {
                "derived_source_root_signature": source_signature,
                "derived_target_root_signature": target_signature,
                "derived_parallel_class": parallel_class,
                "derived_occurrence_key": occurrence_key,
                "derived_self_loop": False,
                "derived_mapping_exact": True,
                "stored_parallel_key": stored_key,
                "stored_parallel_multiplicity": multiplicity,
            },
        }

    records = (record("c" * 64), record("d" * 64))
    audit = step5._validate_rooted_parallel_audit(records)
    assert audit["status"] == "passed"
    assert audit["derived_parallel_classes"] == 1
    assert audit["stored_parallel_keys"] == 1
    assert audit["mappings"][0]["observed_class_count"] == 2
    assert audit["mappings"][0]["stored_parallel_multiplicity"] == 2

    with pytest.raises(
        step5.ProbeInvariantError,
        match="multiple stored parallel keys",
    ):
        step5._validate_rooted_parallel_audit((record("c" * 64), record("d" * 64, stored_key="5:3:17:29")))
    with pytest.raises(
        step5.ProbeInvariantError,
        match="does not equal stored parallel multiplicity",
    ):
        step5._validate_rooted_parallel_audit((record("c" * 64, multiplicity=3), record("d" * 64, multiplicity=3)))


def test_return_decoder_has_no_target_geometry_dependency(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    source = _endpoint((2, 0, 1))
    parameters = {"edited_phase": 0, "sign": -1}
    prediction = step5.predict_top_indicator(
        step5.NORMALIZED_FAMILY,
        source,
        parameters,
    )
    assert prediction is not None
    codec = step5.endpoint_codec(
        step5.NORMALIZED_FAMILY,
        source,
        parameters,
    )
    signature = inspect.signature(step5.decode_return_history)
    assert tuple(signature.parameters) == ("source", "target_core", "prediction")
    monkeypatch.setattr(
        step5,
        "analyze_endpoint",
        lambda *_args, **_kwargs: (_ for _ in ()).throw(AssertionError("generic target analyzer was called")),
    )
    decoded = step5.decode_return_history(
        source,
        codec.core,
        prediction,
    )
    assert decoded["target"]["top_indicator"] == (1, 0, 1)
    assert decoded["refinement"]["top_indicator_correction_valid"]
    assert decoded["refinement"]["weighted_native_refinement_valid"]

    truth_target = _endpoint((1, 0, 1), input_id=2)
    truth_analysis = analyze_endpoint(source.row, truth_target.levels)
    truth_transition = analyze_transition(source, truth_target)
    expected = {
        "target": {
            "top_indicator": truth_analysis["top_indicator"],
            "boundaries": truth_analysis["boundaries"],
            "peeled_source": truth_analysis["peeled_source"],
            "peeled_response_numerators": truth_analysis["peeled_response_numerators"],
            "native_arcs": tuple(
                {
                    "start": arc["start"],
                    "length": arc["length"],
                    "dense_theta": arc["dense_theta"],
                    "peeled_theta": arc["peeled_theta"],
                    "factor_numerator": arc["factor_numerator"],
                    "factor_denominator": arc["factor_denominator"],
                }
                for arc in truth_analysis["arcs"]
            ),
            "divided_product_numerator": truth_analysis["divided_product_numerator"],
            "divided_product_denominator": truth_analysis["divided_product_denominator"],
            "divided_closure_valid": truth_analysis["divided_closure_valid"],
            "integral_scope": truth_analysis["integral_scope"],
        },
        "refinement": {
            "partition_edit_type": truth_transition["partition_edit_type"],
            "boundaries_removed": truth_transition["boundaries_removed"],
            "boundaries_added": truth_transition["boundaries_added"],
            "common_boundaries": truth_transition["common_boundaries"],
            "intervals": tuple(
                {
                    "start": interval["start"],
                    "length": interval["length"],
                    "delta_dense_theta": interval["delta_dense_theta"],
                    "delta_peeled_theta": interval["delta_peeled_theta"],
                }
                for interval in truth_transition["intervals"]
            ),
            "dense_holonomy_lhs": truth_transition["dense_holonomy_lhs"],
            "dense_holonomy_rhs": truth_transition["dense_holonomy_rhs"],
            "peeled_holonomy_lhs": truth_transition["peeled_holonomy_lhs"],
            "peeled_holonomy_rhs": truth_transition["peeled_holonomy_rhs"],
            "top_indicator_correction_valid": truth_transition["top_indicator_correction_valid"],
            "weighted_native_refinement_valid": truth_transition["weighted_native_refinement_valid"],
        },
    }
    assert decoded == expected


def _occurrence(
    family: str,
    *,
    transition_id: int,
) -> step5.Occurrence:
    source = _endpoint((2, 0, 1), input_id=transition_id)
    target = _endpoint((1, 0, 1), input_id=100 + transition_id)
    parameters = (
        {"height_threshold": 2}
        if family == step5.CAP_FAMILY
        else (
            {"edited_phase": 0, "sign": -1}
            if family == step5.NORMALIZED_FAMILY
            else {
                "source_lift_phase": 2,
                "edited_phase": 0,
                "sign": -1,
            }
        )
    )
    return step5.Occurrence(
        transition_id=transition_id,
        input_transition_id=transition_id,
        row=source.row,
        family=family,
        source=source,
        target=target,
        parameters=parameters,
        return_scope="applicable_positive_endpoints",
        endpoint_truth={},
        return_truth={"target": transition_id},
        mapping_truth={},
    )


def _evaluation(
    family: str,
    *,
    transition_id: int,
    exact: bool | None,
) -> step5.CandidateEvaluation:
    occurrence = _occurrence(family, transition_id=transition_id)
    prediction = (
        step5.predict_top_indicator(
            family,
            occurrence.source,
            occurrence.parameters,
        )
        if family != step5.ROOTED_FAMILY
        else None
    )
    return step5.CandidateEvaluation(
        occurrence=occurrence,
        prediction=prediction,
        candidate_attempted=exact is not None,
        candidate_payload={"decoded": True} if exact is not None else None,
        candidate_exact=exact,
        candidate_failure_stage=None,
        prediction_nanoseconds=3,
        kernel_nanoseconds=7,
        end_to_end_decoder_nanoseconds=10,
        prediction_python_tracemalloc_peak_bytes=30,
        kernel_python_tracemalloc_peak_bytes=70,
        declared_auxiliary_growth_law=step5.RETURN_AUXILIARY_GROWTH_LAW,
        materialized_output_deep_size_bytes_proxy=20,
        selected_sequence_slot_proxy=(
            step5._return_selected_sequence_slot_proxy(occurrence.row.u)
            if exact is not None
            else step5._inactive_return_selected_sequence_slot_proxy(
                occurrence.row.u,
                scope="test inactive candidate",
            )
        ),
    )


def test_nested_activation_keeps_rooted_cold_start_inactive() -> None:
    row5 = (
        _evaluation(step5.CAP_FAMILY, transition_id=1, exact=True),
        _evaluation(step5.NORMALIZED_FAMILY, transition_id=2, exact=True),
    )
    active = step5.activate_row5_dictionary(row5)
    assert active == frozenset((step5.CAP_FAMILY, step5.NORMALIZED_FAMILY))
    rooted_row7 = _evaluation(
        step5.ROOTED_FAMILY,
        transition_id=3,
        exact=None,
    )
    augmented = step5.augment_after_row7(active, (rooted_row7,))
    assert augmented == active
    assert step5.ROOTED_FAMILY not in augmented

    normalized_only = step5.augment_after_row7(
        frozenset((step5.CAP_FAMILY,)),
        (_evaluation(step5.NORMALIZED_FAMILY, transition_id=4, exact=True),),
    )
    assert normalized_only == frozenset((step5.CAP_FAMILY, step5.NORMALIZED_FAMILY))


def test_canonical_byte_accounting_and_score_charges() -> None:
    value = {"b": 1, "a": [2]}
    assert step5.canonical_json_bytes(value) == b'{"a":[2],"b":1}'
    assert step5.length_delimited_json_bytes(value) == b'15:{"a":[2],"b":1}'
    assert step5.canonical_byte_count(value) == 18

    evaluation = _evaluation(
        step5.CAP_FAMILY,
        transition_id=1,
        exact=True,
    )
    score = step5._score_evaluation(
        evaluation,
        active_families=frozenset((step5.CAP_FAMILY,)),
        dictionary_sha256="a" * 64,
        nested_stage="test",
    )
    assert score["residual"] is False
    assert score["per_use_bytes"] == (score["motif_reference_bytes"] + score["parameter_bytes"])
    assert score["charged_bytes_excluding_dictionary"] == score["per_use_bytes"]
    assert score["cyclic_causal_radius"] == score["u"] // 2
    assert score["prediction_nanoseconds"] == 3
    assert score["kernel_nanoseconds"] == 7
    assert score["end_to_end_decoder_nanoseconds"] == 10
    assert score["timing_scope"] == step5.RETURN_TIMING_SCOPE
    assert score["prediction_python_tracemalloc_peak_bytes"] == 30
    assert score["kernel_python_tracemalloc_peak_bytes"] == 70
    assert score["python_allocation_trace_scope"] == step5.PYTHON_ALLOCATION_TRACE_SCOPE
    assert score["declared_auxiliary_growth_law"] == step5.RETURN_AUXILIARY_GROWTH_LAW
    assert "auxiliary_memory_bytes" not in score
    assert score["materialized_output_deep_size_bytes_proxy"] == 20
    assert score["declared_selected_sequence_growth_law"] == "O(u)"
    assert score["selected_sequence_scalar_slot_count"] == 8 * score["u"]
    sequence_proxy = step5._return_selected_sequence_slot_proxy(score["u"])
    assert sequence_proxy["selected_sequence_scalar_slot_count"] == 8 * score["u"]
    assert (
        "neither an auxiliary-memory measurement nor a bound on working memory"
        in sequence_proxy["interpretation_boundary"]
    )

    cold = step5._score_evaluation(
        _evaluation(step5.ROOTED_FAMILY, transition_id=2, exact=None),
        active_families=frozenset((step5.CAP_FAMILY,)),
        dictionary_sha256="a" * 64,
        nested_stage="test",
    )
    assert cold["residual"] is True
    assert cold["residual_bytes"] == cold["raw_bytes"]
    assert cold["per_use_bytes"] == 0
    snapshot = step5.dictionary_snapshot(
        (step5.CAP_FAMILY,),
        dependency_manifest_sha256="b" * 64,
    )
    assert snapshot["family_bytes"][step5.CAP_FAMILY] > 0
    assert snapshot["family_bytes"][step5.NORMALIZED_FAMILY] == 0
    assert snapshot["family_bytes"][step5.ROOTED_FAMILY] == 0


def test_endpoint_baseline_metrics_keep_strata_unpooled() -> None:
    common = {
        "family": step5.NORMALIZED_FAMILY,
        "layer": step5.ENDPOINT_LAYER,
        "exact": True,
        "parameters": {"edited_phase": 0, "sign": 1},
        "free_integer_parameters": 2,
        "raw_bytes": 100,
        "opcode_bytes": 20,
        "decoder_nanoseconds": 10,
        "decoder_python_tracemalloc_peak_bytes": 40,
        "python_allocation_trace_scope": step5.PYTHON_ALLOCATION_TRACE_SCOPE,
        "declared_auxiliary_growth_law": (step5.ENDPOINT_AUXILIARY_GROWTH_LAW),
        "materialized_payload_deep_size_bytes_proxy": 30,
        "materialized_payload_role": "test_payload_proxy",
        "selected_sequence_scalar_slot_count": 3,
        "declared_selected_sequence_growth_law": "O(u)",
        "pointwise_formula_width": 3,
        "guard_provenance_width": 3,
        "end_to_end_width": 3,
        "required_causal_width": 3,
        "cyclic_causal_radius": 1,
        "source_dependence_row_global": True,
    }
    metrics = step5._aggregate_baseline_metrics(
        (
            {
                **common,
                "n": 5,
                "u": 3,
                "stratum": "positive_accepted",
            },
            {
                **common,
                "n": 5,
                "u": 3,
                "stratum": "rejected_control",
                "parameters": {"edited_phase": 2, "sign": -1},
            },
        ),
        family_codec_bytes={
            step5.CAP_FAMILY: 40,
            step5.NORMALIZED_FAMILY: 50,
            step5.ROOTED_FAMILY: 60,
        },
    )
    assert len(metrics["cells"]) == 2
    assert {cell["stratum"] for cell in metrics["cells"]} == {
        "positive_accepted",
        "rejected_control",
    }
    assert sum(cell["codec_dictionary_allocated_bytes"] for cell in metrics["cells"]) == 50
    assert all(cell["cyclic_causal_radius"] == 1 for cell in metrics["cells"])
    assert all(cell["flat_motif_gate_role"] == "diagnostic_only_excluded" for cell in metrics["cells"])
    assert all(cell["ambiguity_count"] == 0 for cell in metrics["cells"])
    assert all(cell["residual_count"] == 0 for cell in metrics["cells"])
    assert all(cell["codec_ratio_role"] == "baseline_not_motif" for cell in metrics["cells"])
    assert all("auxiliary_memory_bytes_max" not in cell for cell in metrics["cells"])
    assert all(cell["materialized_payload_deep_size_bytes_proxy_max"] == 30 for cell in metrics["cells"])
    assert all(cell["declared_selected_sequence_growth_laws"] == ("O(u)",) for cell in metrics["cells"])
    assert all(cell["decoder_python_tracemalloc_peak_bytes_max"] == 40 for cell in metrics["cells"])
    assert metrics["timing_scope"] == step5.ENDPOINT_TIMING_SCOPE
    assert all(cell["timing_scope"] == step5.ENDPOINT_TIMING_SCOPE for cell in metrics["cells"])
    assert all(
        cell["declared_auxiliary_growth_laws"] == (step5.ENDPOINT_AUXILIARY_GROWTH_LAW,) for cell in metrics["cells"]
    )


def test_indicator_event_precedes_target_core_expansion(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    source = _endpoint((2, 0, 1), input_id=1)
    target = _endpoint((1, 0, 1), input_id=2)
    parameters = {"edited_phase": 0, "sign": -1}
    prediction = step5.predict_top_indicator(
        step5.NORMALIZED_FAMILY,
        source,
        parameters,
    )
    assert prediction is not None
    codec = step5.endpoint_codec(
        step5.NORMALIZED_FAMILY,
        source,
        parameters,
    )
    return_truth = step5.decode_return_history(
        source,
        codec.core,
        prediction,
    )
    occurrence = step5.Occurrence(
        transition_id=1,
        input_transition_id=1,
        row=source.row,
        family=step5.NORMALIZED_FAMILY,
        source=source,
        target=target,
        parameters=parameters,
        return_scope="applicable_positive_endpoints",
        endpoint_truth=codec.payload,
        return_truth=return_truth,
        mapping_truth={},
    )
    events: list[str] = []
    original_codec = step5.endpoint_codec

    def guarded_codec(*args, **kwargs):
        assert events == ["prediction"]
        return original_codec(*args, **kwargs)

    monkeypatch.setattr(step5, "endpoint_codec", guarded_codec)
    evaluation = step5._evaluate_occurrence(
        occurrence,
        persist_prediction=lambda _record: events.append("prediction"),
        persist_endpoint=lambda _record: events.append("endpoint"),
        persist_candidate=lambda _record: events.append("candidate"),
    )
    assert evaluation.candidate_exact is True
    assert evaluation.end_to_end_decoder_nanoseconds == (
        evaluation.prediction_nanoseconds + evaluation.kernel_nanoseconds
    )
    assert events == ["prediction", "endpoint", "candidate"]


def test_source_only_prediction_failure_is_durable_residual(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    source = _endpoint((2, 0, 1), input_id=1)
    target = _endpoint((1, 0, 1), input_id=2)
    parameters = {"edited_phase": 0, "sign": -1}
    original_prediction = step5.predict_top_indicator(
        step5.NORMALIZED_FAMILY,
        source,
        parameters,
    )
    assert original_prediction is not None
    codec = step5.endpoint_codec(
        step5.NORMALIZED_FAMILY,
        source,
        parameters,
    )
    occurrence = step5.Occurrence(
        transition_id=1,
        input_transition_id=1,
        row=source.row,
        family=step5.NORMALIZED_FAMILY,
        source=source,
        target=target,
        parameters=parameters,
        return_scope="applicable_positive_endpoints",
        endpoint_truth=codec.payload,
        return_truth=step5.decode_return_history(
            source,
            codec.core,
            original_prediction,
        ),
        mapping_truth={},
    )
    events: list[tuple[str, dict[str, object]]] = []

    def fail_prediction(*_args, **_kwargs):
        raise step5.ProbeInvariantError("synthetic source-only domain failure")

    monkeypatch.setattr(step5, "predict_top_indicator", fail_prediction)
    evaluation = step5._evaluate_occurrence(
        occurrence,
        persist_prediction=lambda record: events.append(("prediction", dict(record))),
        persist_endpoint=lambda record: events.append(("endpoint", dict(record))),
        persist_candidate=lambda record: events.append(("candidate", dict(record))),
    )
    assert [name for name, _record in events] == [
        "prediction",
        "endpoint",
        "candidate",
    ]
    failure_record = events[0][1]
    assert failure_record["record_type"] == "indicator_prediction_failure"
    assert failure_record["failure_stage"] == "source_only_prediction"
    assert failure_record["target_fields_exposed"] == ()
    assert "raw_target_sha256" not in failure_record
    assert failure_record["python_allocation_trace_scope"] == step5.PYTHON_ALLOCATION_TRACE_SCOPE
    assert failure_record["prediction_python_tracemalloc_peak_bytes"] >= 0
    assert evaluation.candidate_attempted
    assert evaluation.candidate_exact is False
    assert evaluation.candidate_failure_stage == "source_only_prediction"

    score = step5._score_evaluation(
        evaluation,
        active_families=frozenset((step5.NORMALIZED_FAMILY,)),
        dictionary_sha256="a" * 64,
        nested_stage="test",
    )
    assert score["false_reconstruction"] is True
    assert score["residual"] is True
    assert score["residual_reason"] == "candidate_failure_source_only_prediction"


def test_post_barrier_kernel_failure_is_durable_residual(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    source = _endpoint((2, 0, 1), input_id=1)
    target = _endpoint((1, 0, 1), input_id=2)
    parameters = {"edited_phase": 0, "sign": -1}
    prediction = step5.predict_top_indicator(
        step5.NORMALIZED_FAMILY,
        source,
        parameters,
    )
    assert prediction is not None
    codec = step5.endpoint_codec(
        step5.NORMALIZED_FAMILY,
        source,
        parameters,
    )
    return_truth = step5.decode_return_history(
        source,
        codec.core,
        prediction,
    )
    occurrence = step5.Occurrence(
        transition_id=1,
        input_transition_id=1,
        row=source.row,
        family=step5.NORMALIZED_FAMILY,
        source=source,
        target=target,
        parameters=parameters,
        return_scope="applicable_positive_endpoints",
        endpoint_truth=codec.payload,
        return_truth=return_truth,
        mapping_truth={},
    )
    events: list[tuple[str, dict[str, object]]] = []

    def fail_kernel(*_args, **_kwargs):
        raise step5.ProbeInvariantError("synthetic CTF-R10 failure")

    monkeypatch.setattr(step5, "decode_return_history", fail_kernel)
    evaluation = step5._evaluate_occurrence(
        occurrence,
        persist_prediction=lambda record: events.append(("prediction", dict(record))),
        persist_endpoint=lambda record: events.append(("endpoint", dict(record))),
        persist_candidate=lambda record: events.append(("candidate", dict(record))),
    )
    assert [name for name, _record in events] == [
        "prediction",
        "endpoint",
        "candidate",
    ]
    failure_record = events[-1][1]
    assert failure_record["failure_stage"] == "post_barrier_return_kernel"
    assert failure_record["candidate_exact"] is False
    assert failure_record["declared_auxiliary_growth_law"] == step5.RETURN_AUXILIARY_GROWTH_LAW
    assert failure_record["kernel_python_tracemalloc_peak_bytes"] >= 0
    assert evaluation.candidate_attempted
    assert evaluation.candidate_exact is False
    assert evaluation.candidate_failure_stage == "post_barrier_return_kernel"
    assert evaluation.end_to_end_decoder_nanoseconds == (
        evaluation.prediction_nanoseconds + evaluation.kernel_nanoseconds
    )

    score = step5._score_evaluation(
        evaluation,
        active_families=frozenset((step5.NORMALIZED_FAMILY,)),
        dictionary_sha256="a" * 64,
        nested_stage="test",
    )
    assert score["false_reconstruction"] is True
    assert score["residual"] is True
    assert score["residual_reason"] == "candidate_failure_post_barrier_return_kernel"


def test_durable_store_flushes_and_reconciles_partial_state(
    tmp_path: Path,
) -> None:
    paths = {
        "record_path": tmp_path / "records.jsonl",
        "dictionary_path": tmp_path / "dictionaries.jsonl",
        "failure_path": tmp_path / "failures.jsonl",
        "checkpoint_path": tmp_path / "checkpoint.json",
        "metadata_path": tmp_path / "metadata.json",
        "summary_path": tmp_path / "summary.md",
    }
    metadata: dict[str, object] = {
        "schema_version": step5.SCHEMA_VERSION,
        "status": "running / partial",
        "operations_processed": 7,
        "sampling": "none_exhaustive_m4d_panel",
        "random_seed": None,
    }
    store = step5.DurableRunStore(metadata=metadata, **paths)
    store.append_record({"record_type": "indicator_prediction", "value": 1})
    store.append_dictionary({"record_type": "dictionary_snapshot", "value": 2})
    store.append_failure({"record_type": "failure", "value": 3})
    store.reconcile()
    store.checkpoint(stage="test-partial", summary_text="# partial\n")
    store.close()

    assert paths["record_path"].read_bytes().endswith(b"\n")
    checkpoint = json.loads(paths["checkpoint_path"].read_text(encoding="utf-8"))
    assert checkpoint["record_stream_records"] == 1
    assert checkpoint["dictionary_stream_records"] == 1
    assert checkpoint["failure_stream_records"] == 1
    assert checkpoint["stage"] == "test-partial"
    assert checkpoint["operations_processed"] == 7
    assert checkpoint["sampling"] == "none_exhaustive_m4d_panel"
    assert checkpoint["random_seed"] is None
    assert paths["summary_path"].read_text(encoding="utf-8") == "# partial\n"

    with pytest.raises(FileExistsError):
        step5.DurableRunStore(
            metadata={"status": "running / partial"},
            **paths,
        )


def test_external_hashes_reject_same_path_input_mutation(
    tmp_path: Path,
) -> None:
    database_path = tmp_path / "m4d.sqlite"
    metadata_path = tmp_path / "m4d_metadata.json"
    database_path.write_bytes(b"authoritative database bytes")
    metadata_path.write_bytes(b'{"status":"complete"}\n')
    expected_database = step5._sha256(database_path)
    expected_metadata = step5._sha256(metadata_path)

    assert step5.validate_m4d_input_hashes(
        database_path=database_path,
        metadata_path=metadata_path,
        expected_database_sha256=expected_database,
        expected_metadata_sha256=expected_metadata,
    ) == (expected_database, expected_metadata)

    database_path.write_bytes(b"same path, mutated database bytes")
    with pytest.raises(ValueError, match="M4d database SHA-256 mismatch"):
        step5.validate_m4d_input_hashes(
            database_path=database_path,
            metadata_path=metadata_path,
            expected_database_sha256=expected_database,
            expected_metadata_sha256=expected_metadata,
        )

    database_path.write_bytes(b"authoritative database bytes")
    metadata_path.write_bytes(b'{"status":"mutated"}\n')
    with pytest.raises(ValueError, match="M4d metadata SHA-256 mismatch"):
        step5.validate_m4d_input_hashes(
            database_path=database_path,
            metadata_path=metadata_path,
            expected_database_sha256=expected_database,
            expected_metadata_sha256=expected_metadata,
        )


def test_hard_gates_are_evaluated_per_family_and_increment() -> None:
    score_records = []
    family_rows = []
    for n, u in ((7, 4), (8, 5)):
        for family in step5.FAMILIES:
            rooted = family == step5.ROOTED_FAMILY
            score_records.append(
                {
                    "n": n,
                    "u": u,
                    "family": family,
                    "false_reconstruction": False,
                    "residual": rooted,
                    "motif_active": not rooted,
                    "required_causal_width": u,
                }
            )
            family_rows.append(
                {
                    "n": n,
                    "u": u,
                    "family": family,
                    "positive_transitions": 20,
                    "false_reconstructions": 0,
                    "residual_fraction": 1.0 if rooted else 0.0,
                    "dictionary_to_transition_ratio": (0.0 if rooted else 0.05),
                    "free_integer_parameters": 0 if rooted else 2,
                    "raw_bytes": 1_000,
                    "total_charged_bytes": 1_010 if rooted else 500,
                    "required_causal_width": u,
                    "cyclic_causal_radius": u // 2,
                }
            )
    metrics = {
        "family_rows": family_rows,
        "row_totals": [
            {
                "raw_bytes": 3_000,
                "total_charged_bytes": 2_000,
            }
            for _row in step5.DEFAULT_ROWS
        ],
    }
    snapshots = {
        row: {
            "active_families": (
                step5.CAP_FAMILY,
                step5.NORMALIZED_FAMILY,
            )
        }
        for row in step5.DEFAULT_ROWS
    }
    gates = step5._hard_gates(
        score_records,
        metrics,
        snapshots_by_row=snapshots,
    )
    assert gates["flat_candidate_pass"] is False
    assert gates["failed_cells"] == [
        f"7:4:{step5.ROOTED_FAMILY}",
        f"8:5:{step5.ROOTED_FAMILY}",
    ]
    rooted_cells = [cell for cell in gates["gate_cells"] if cell["family"] == step5.ROOTED_FAMILY]
    assert all(not cell["cell_pass"] for cell in rooted_cells)
    assert all(cell["residual_fraction"] == 1.0 for cell in rooted_cells)
    assert all(cell["required_causal_width"] == cell["u"] for cell in rooted_cells)
    assert all(cell["cyclic_causal_radius"] == cell["u"] // 2 for cell in rooted_cells)
