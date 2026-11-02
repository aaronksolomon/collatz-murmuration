#!/usr/bin/env python3
"""Saved-evidence comparison only; never imports either research checker.

Reads the two frozen scalar receipts, normalizes exact representations,
and compares common fields and predicate groupings. It does not construct
C or D, evaluate a new depth/cap, or execute a native transition.
"""

from fractions import Fraction
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PRIMARY = HERE / "scalar-primary.json"
INDEPENDENT = HERE / "scalar-independent.json"
OUTPUT = HERE / "scalar-comparison.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalize(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, dict) and set(value) == {"numerator", "denominator"}:
        return Fraction(int(value["numerator"]), int(value["denominator"]))
    if isinstance(value, str) and value.lstrip("-").isdigit():
        return int(value)
    if isinstance(value, list):
        return [normalize(item) for item in value]
    return value


def portable(value):
    value = normalize(value)
    if isinstance(value, Fraction):
        return {"numerator": str(value.numerator), "denominator": str(value.denominator)}
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return str(value)
    if isinstance(value, list):
        return [portable(item) for item in value]
    return value


def main():
    p = json.loads(PRIMARY.read_text())
    i = json.loads(INDEPENDENT.read_text())
    pv, iv = p["values"], i["results"]
    ic = {record["id"]: record for record in i["checks"]}
    comparisons = []

    def compare(label, primary, independent):
        comparisons.append({
            "id": label,
            "primary": portable(primary),
            "independent": portable(independent),
            "equal": normalize(primary) == normalize(independent),
        })

    compare("status", p["status"], i["status"])
    for pkey, ikey in (("canonical_summands", "canonical_summands"),
                       ("max_integer_bits", "maximum_integer_bits"),
                       ("native_updates", "native_updates"),
                       ("root_candidates", "native_roots_enumerated"),
                       ("word_candidates", "native_words_enumerated")):
        compare("counter." + pkey, p["counters"][pkey], i["counters"][ikey])

    for index, key in enumerate(("n", "u", "z")):
        compare("row." + key, pv["row"][key], i["row"][index])
    for prefix, independent_key in (("C", "C"), ("D", "D"), ("power3", "three_to_u")):
        compare("row." + prefix + ".bits", pv["row"][prefix + "_bits"],
                iv["canonical"][independent_key]["bit_length"])
        compare("row." + prefix + ".hash", pv["row"][prefix + "_sha256"],
                iv["canonical"][independent_key]["sha256_decimal_lf"])
    compare("row.lower_envelope_ceiling", pv["row"]["lower_envelope_ceiling"],
            iv["canonical"]["lower_envelope_ceiling"])

    for pkey, ikey in (("R", "fixed_point_strict_cap"), ("anchor_floor", "anchor_floor"),
                       ("equality_short_blocks", "equality_short_blocks"),
                       ("short_counts", "equality_short_counts")):
        compare("compression." + pkey, pv["compression"][pkey], iv["compression"][ikey])

    for pkey, ikey in (("K", "K"), ("T", "T"), ("b", "depth"),
                       ("high_min", "high_count"), ("modulus", "modulus")):
        compare("v2_band." + pkey, pv["v2_band"][pkey], iv["revision2"][ikey])

    # Normalize the independent's stored strict cross-product at threshold 33
    # to the primary's stored threshold ratio. No new bound is evaluated.
    for pvalue, check_id, label in (
        (pv["v2_band"]["rank_threshold_upper"], "v2.exceptional_rank_threshold", "v2_rank_ratio"),
        (pv["v3_rank_threshold_upper"], "v3_image.exceptional_rank_threshold", "v3_rank_ratio"),
    ):
        record = ic[check_id]
        stored_ratio = Fraction(int(record["lhs"]) * 33, int(record["rhs"]))
        compare(label, pvalue, stored_ratio)

    for pkey, ikey in (("L_max", "L_cap"), ("high_min", "high_count"),
                       ("upper", "strict_L_upper_bound")):
        compare("source_b6." + pkey, pv["source_cell_b6"][pkey],
                iv["revision3_source_only"][ikey])

    image_keys = ("revision3_image", "one_feedback", "registered_plateau_check")
    for index, key in enumerate(image_keys):
        for pkey, ikey in (("cap", "cap_input"), ("L_max", "L_cap"),
                           ("high_min", "high_count"), ("upper", "strict_L_upper_bound")):
            compare("image_b5." + str(index) + "." + pkey,
                    pv["image_b5"][index][pkey], iv[key][ikey])

    for index, key in enumerate(("revision2", "revision3_image", "one_feedback")):
        price = pv["canonical_prices"][index]
        for pkey, ikey in (("advanced_high_count", "advanced_count"),
                           ("price", "defect_lower_bound"), ("excess", "exact_price_excess"),
                           ("strict_c_upper", "strict_root_upper_bound"),
                           ("native_c_cap", "native_cap")):
            compare("canonical_price." + str(index) + "." + pkey, price[pkey], iv[key][ikey])
        compare("canonical_price." + str(index) + ".rank_endpoint_sum",
                price["rank_endpoint_sum"], int(iv[key]["rank_first"]) + int(iv[key]["rank_last"]))

    compare("gap.old", pv["gaps"]["old_gap"], iv["old_gap"]["four_unit_gap_cap"])
    compare("gap.final", pv["gaps"]["final_gap"], iv["final_caps"]["proper_gap_cap"])
    compare("gap.proper_endpoint_cap", pv["gaps"]["proper_endpoint_cap"],
            iv["final_caps"]["uniform_proper_y_cap"])
    # The denominators below recover the stored ratios from the already
    # checked cross-products, using only their registered integer thresholds.
    for pkey, check_id, threshold in (("old_upper", "gap.old_cap_cross_product", 956),
                                     ("final_upper", "gap.final_cross_product", 940)):
        record = ic[check_id]
        stored_ratio = Fraction(int(record["lhs"]) * threshold, int(record["rhs"]))
        compare("gap." + pkey, pv["gaps"][pkey], stored_ratio)

    for pkey, ikey in (("comparison_left", "left_cross_product"), ("h", "high_count"),
                       ("lower_denominator", "right_cross_product"),
                       ("lower_numerator", "comparison_numerator"),
                       ("middle_count", "remaining_coefficient")):
        compare("nonfiring." + pkey, pv["nonfiring_companion"][pkey],
                iv["nonfiring_companion"][ikey])

    groups = {
        "R400_case_negative": ["C1.negative_t_root_bound"],
        "R400_case_zero": ["C1.zero_t_root_bound"],
        "adopted_Q_width": ["gap.imported_Q_bound"],
        "anchor_determinant": ["C4.count_determinant"],
        "anchor_equality_counts": ["C4.equality_length", "C4.equality_odds"],
        "canonical_ceiling_641": ["v2.native_ceiling"],
        "canonical_ceiling_853": ["v3_image.native_ceiling"],
        "canonical_ceiling_857": ["feedback.native_ceiling"],
        "canonical_envelope": ["row.canonical_ratio_bound"],
        "companion_coefficients": ["nonfiring.remaining_coefficient", "nonfiring.remaining_positive", "nonfiring.z_positive"],
        "companion_nonfiring": ["nonfiring.strict_cross_product"],
        "eta_upper": ["row.eta_bound"],
        "final_gap_below940": ["gap.final_cross_product"],
        "final_gap_lattice": ["gap.final_lattice_bound"],
        "image_b5_915263": ["plateau.L_unchanged", "plateau.high_count_unchanged"],
        "image_b5_915479": ["feedback.L", "feedback.high_count"],
        "image_b5_933143": ["v3_image.L", "v3_image.high_count"],
        "lower_envelope_ceiling": ["row.lower_envelope_ceiling"],
        "lower_short_approximant": ["C1.lower_slope"],
        "old_gap_below956": ["gap.old_cap_cross_product"],
        "old_gap_lattice": ["gap.old_lattice_bound"],
        "positive_determinant": ["row.positive_D"],
        "price_excess_641": ["v2.price_excess"],
        "price_excess_853": ["v3_image.price_excess"],
        "price_excess_857": ["feedback.price_excess"],
        "price_positive_641": ["v2.positive_excess"],
        "price_positive_853": ["v3_image.positive_excess"],
        "price_positive_857": ["feedback.positive_excess"],
        "proper_endpoint_cap": ["gap.uniform_proper_y"],
        "row_content": ["row.counts"],
        "row_coprime": ["row.coprimality"],
        "short_contraction_bound": ["C1.ratio_41_over_40"],
        "short_expansion_bound": ["C1.ratio_81_over_80"],
        "short_odd_count_bound": ["C1.odd_count_cap"],
        "source_cell_display": ["v3_source.exact_bound"],
        "source_cell_fixed_b6": ["v3_source.strict_bound", "v3_source.L", "v3_source.high_count"],
        "v2_capacity_and_tail": ["v2.K", "v2.T", "v2.high_count"],
        "v2_exceptional_ranks": ["v2.exceptional_rank_threshold"],
        "v2_rounded_modulus": ["v2.modulus"],
        "v3_exceptional_ranks": ["v3_image.exceptional_rank_threshold"],
    }
    if set(groups) != set(p["checks"]):
        raise ValueError("The primary predicate mapping does not cover exactly its saved checks")
    predicate_comparisons = []
    used_independent = set()
    for primary_id, independent_ids in groups.items():
        used_independent.update(independent_ids)
        independent_pass = all(ic[key]["passed"] for key in independent_ids)
        predicate_comparisons.append({
            "primary_id": primary_id,
            "independent_ids": independent_ids,
            "primary_passed": p["checks"][primary_id],
            "independent_passed": independent_pass,
            "equal": p["checks"][primary_id] == independent_pass,
        })

    all_saved_predicates_pass = all(p["checks"].values()) and all(record["passed"] for record in i["checks"])
    all_equal = all(record["equal"] for record in comparisons + predicate_comparisons)
    report = {
        "status": "PASS" if all_equal and all_saved_predicates_pass else "DISAGREEMENT",
        "scope": "saved receipt normalization and comparison only; no canonical arithmetic or trajectory replay",
        "source_receipts": {
            "primary": {"filename": PRIMARY.name, "sha256": sha(PRIMARY)},
            "independent": {"filename": INDEPENDENT.name, "sha256": sha(INDEPENDENT)},
        },
        "comparison_source_sha256": sha(Path(__file__)),
        "exact_common_field_comparisons": len(comparisons),
        "primary_predicate_groups_compared": len(predicate_comparisons),
        "primary_saved_predicates": len(p["checks"]),
        "independent_saved_predicates": len(i["checks"]),
        "all_saved_predicates_pass": all_saved_predicates_pass,
        "extra_independent_predicates": sorted(set(ic) - used_independent),
        "field_comparisons": comparisons,
        "predicate_comparisons": predicate_comparisons,
        "integer_hash_encoding": i["hash_encoding"]["integer"],
    }
    with OUTPUT.open("x", encoding="utf-8") as output:
        json.dump(report, output, sort_keys=True, separators=(",", ":"))
        output.write("\n")
    print(report["status"], "common_fields", len(comparisons),
          "primary_groups", len(predicate_comparisons),
          "saved_checks", len(p["checks"]), len(i["checks"]))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
