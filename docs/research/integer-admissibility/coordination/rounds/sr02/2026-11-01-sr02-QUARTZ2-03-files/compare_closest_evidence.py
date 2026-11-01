#!/usr/bin/env python3
"""Saved-evidence comparison only; no native generator is imported or called."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / name).read_text())


def file_hash(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def main():
    output = ROOT / "independent-comparison.json"
    if output.exists():
        raise RuntimeError("Comparison evidence already exists")
    primary = load("probe-report.json")
    independent = load("independent-report.json")
    primary_traces = load("probe-traces.json")
    independent_traces = load("independent-traces.json")
    frozen = load("independent-evidence-hashes.json")
    counts, differences, case_pairs = {}, [], []
    maximum_Q_difference = 0.0

    def same(category, where, left, right):
        counts[category] = counts.get(category, 0) + 1
        if left != right:
            differences.append({"category": category, "field": where,
                                "primary": left, "independent": right})

    for name, digest in frozen["files"].items():
        same("frozen_independent_file_hashes", name, digest, file_hash(name))
    for name, digest in frozen["full_state_arrays"].items():
        same("frozen_full_array_file_hashes", name, digest, file_hash(name))

    same("case_counts", "report_count", len(primary["cases"]), len(independent["cases"]))
    same("case_counts", "trace_count", len(primary_traces["cases"]),
         len(independent_traces["cases"]))
    same("global_scalar", "native_updates", primary["counters"]["native_updates"],
         independent["native_updates"])
    same("global_scalar", "failure", primary["failure_case"], independent["fatal_failure"])
    same("global_scalar", "registration_blob", primary["preregistered_run_blob"],
         independent["registration_blob"])
    case_fields = [
        ("kind", "kind"), ("start", "start"), ("start_bits", "start_bits"),
        ("updates", "updates"), ("target", "target_time"),
        ("all_time_certified", "all_time_certified"),
        ("exact_return_to_start", "exact_return_observed"),
        ("observed_minimum", "complete_path_minimum"),
        ("observed_minimum_first_time", "complete_path_minimum_first_time"),
        ("observed_peak", "complete_path_peak"),
        ("observed_peak_bits", "complete_path_peak_bits"),
        ("observed_peak_first_time", "complete_path_peak_first_time"),
        ("closest_strictly_after_first_descent", "best_strictly_after_first_descent"),
        ("state_stream_sha256", "state_stream_sha256"),
        ("error_message", "failure"),
    ]
    point_names = [
        ("selected_endpoint", "selected_endpoint"),
        ("constructed_prefix_minimum", "constructed_prefix_minimizer"),
        ("first_descent", "first_descent"),
        ("observed_closest", "observed_minimizer"),
    ]
    point_fields = [
        ("time", "time"), ("state", "state"), ("error", "absolute_residual"),
        ("signed_residual", "signed_residual"), ("odd_count", "odd_count"),
        ("affine_power", "power_three"), ("affine_rho", "rho"),
        ("minimum_before", "path_minimum"),
        ("minimum_first_time", "path_minimum_first_time"),
        ("peak_before", "path_peak"), ("peak_first_time", "path_peak_first_time"),
        ("peak_bits", "path_peak_bits"),
    ]
    stop_map = {"first_repeated_state": "first_repeat",
                "per_case_update_limit": "per_case_update_limit"}

    for p, v, pt, vt in zip(primary["cases"], independent["cases"],
                            primary_traces["cases"], independent_traces["cases"]):
        where = p["label"]
        case_pairs.append({"primary": p["label"], "independent": v["label"]})
        for pkey, vkey in case_fields:
            same("case_exact_fields", where + "." + pkey, p[pkey], v[vkey])
        same("case_exact_fields", where + ".censored", p["censored"],
             not v["all_time_certified"])
        same("case_exact_fields", where + ".stop_reason",
             stop_map.get(p["stop_reason"], p["stop_reason"]), v["stop_reason"])
        same("case_repeat_presence", where, p["repeated"] is None,
             v["repeat"] is None)
        if p["repeated"] is not None and v["repeat"] is not None:
            for pkey, vkey in [("value", "value"), ("previous_time", "previous_index"),
                               ("repeated_time", "repeat_index"), ("period", "cycle_length")]:
                same("repeat_exact_fields", where + "." + pkey,
                     p["repeated"][pkey], v["repeat"][vkey])
        for pname, vname in point_names:
            pp, vp = p[pname], v["points"][vname]
            point_where = where + "." + pname
            same("point_presence", point_where, pp is None, vp is None)
            if pp is None or vp is None:
                continue
            counts["nonnull_named_points"] = counts.get("nonnull_named_points", 0) + 1
            for pkey, vkey in point_fields:
                same("point_exact_fields", point_where + "." + pkey, pp[pkey], vp[vkey])
            for pbase, vbase in [
                ("detuning", "detuning"), ("affine_root", "affine_root"),
                ("root_distance_scaled", "normalized_root_distance"),
            ]:
                for component in ("numerator", "denominator"):
                    same("point_exact_fields", point_where + "." + pbase + "." + component,
                         pp[pbase + "_" + component], vp[vbase][component])
            for pkey, vkey in [
                ("q_ge_half", "at_least_one_half"),
                ("q_ge_three_quarters", "at_least_three_quarters"),
            ]:
                same("point_exact_fields", point_where + "." + pkey,
                     pp[pkey], vp["positive_error_Q_thresholds"][vkey])
            same("point_exact_fields", point_where + ".status",
                 pp["status"] == "NONZERO", vp["status"] == "nonzero_residual")
            q_difference = abs(pp["Q"] - vp["display_only"]["Q"])
            maximum_Q_difference = max(maximum_Q_difference, q_difference)
            same("display_Q_tolerance_only", point_where + ".Q", True,
                 q_difference <= 1e-12)
        for pkey, vkey in [
            ("start", "start"), ("updates", "updates"),
            ("branches", "parity"), ("state_stream_sha256", "state_stream_sha256"),
        ]:
            same("lossless_trace_fields", where + "." + pkey, pt[pkey], vt[vkey])
        same("trace_report_consistency", where + ".primary_hash",
             pt["state_stream_sha256"], p["state_stream_sha256"])
        same("trace_report_consistency", where + ".independent_hash",
             vt["state_stream_sha256"], v["state_stream_sha256"])
        same("trace_report_consistency", where + ".state_count",
             pt["updates"] + 1, vt["state_count"])
        if p["kind"] == "balanced":
            pc, vc = p["word_data"], v["construction"]
            for pkey, vkey in [
                ("A", "A"), ("N", "N"), ("positions", "odd_positions"),
                ("residue", "least_residue"), ("rho", "rho"), ("word", "word"),
            ]:
                same("balanced_construction", where + "." + pkey, pc[pkey], vc[vkey])
            same("balanced_construction", where + ".mode", p["mode"], vc["lift"])
            same("balanced_construction", where + ".lift", p["lift"], vc["z"] or 0)
            pb, vb = p["balanced_checks"], v["checks"]
            same("balanced_check_fields", where + ".B1", pb["B1"], vb["satisfies_B1"])
            same("balanced_check_fields", where + ".N_reached", pb["N_reached"],
                 v["target_reached"])
            if pb["B1"]:
                same("balanced_check_fields", where + ".envelope_pass",
                     pb["envelope_pass"], vb["B4_B5_status"] == "passed")
                for component in ("numerator", "denominator"):
                    same("balanced_check_fields", where + ".Delta." + component,
                         pb["detuning_min_" + component], vb["Delta"][component])
                same("balanced_check_fields", where + ".Delta_source_present",
                     True, any(s["type"] == pb["detuning_min_side"]
                               and s["time"] == pb["detuning_min_time"]
                               for s in vb["Delta_sources"]))
        elif p["kind"] == "power_target":
            for key in ("a", "q", "b", "K", "Z", "Y"):
                same("power_construction", where + "." + key, str(p[key]),
                     v["construction"][key])
            same("power_check_fields", where + ".all_time_check",
                 p["power_target_pass"], v["checks"]["status"] == "all_time_passed")

    result = {
        "status": "MATCH" if not differences else "DISPUTE",
        "scope": "Saved evidence only; no trajectory generator imported, called, or replayed",
        "native_updates_executed_by_comparison": 0,
        "primary_files": {name: file_hash(name) for name in (
            "probe-report.json", "probe-traces.json", "probe-run.log")},
        "independent_files_frozen_before_primary_inspection": frozen["files"],
        "frozen_manifest_sha256": file_hash("independent-evidence-hashes.json"),
        "comparison_source_sha256": file_hash("compare_closest_evidence.py"),
        "counts": counts, "mismatches": differences, "case_label_mapping": case_pairs,
        "maximum_display_Q_difference": maximum_Q_difference,
        "display_tolerance_is_not_a_proof_input": True,
        "extra_independent_terminal_points_have_no_primary_counterpart": True,
        "nonshared_thresholds_not_compared": {
            "primary_only": "Q>=1/4", "independent_only": "Q>=2/3"},
    }
    output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "counts": counts,
                      "mismatch_count": len(differences),
                      "maximum_display_Q_difference": maximum_Q_difference,
                      "comparison_sha256": file_hash(output.name)}, sort_keys=True))


if __name__ == "__main__":
    main()
