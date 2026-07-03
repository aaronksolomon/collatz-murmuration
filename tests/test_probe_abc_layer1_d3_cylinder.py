"""Tests for the cheap ABC Layer 1 D.3 parent-cylinder probe."""

from tools.probe_abc_layer1_d3_cylinder import (
    CatalogRow,
    TARGET_CYLINDER,
    analyze_row,
    infer_parent,
)


def test_infer_parent_uses_same_level_convergent_for_semiconvergent() -> None:
    convergents = {
        8: CatalogRow(
            row_type="convergent",
            k=8,
            j=0,
            n=1054,
            u=665,
            positive_d=True,
            ab_supported=True,
            notes="C_8",
        )
    }
    row = CatalogRow(
        row_type="semiconvergent",
        k=8,
        j=1,
        n=1539,
        u=971,
        positive_d=True,
        ab_supported=True,
        notes="C_8 + C_7",
    )

    assert infer_parent(row, convergents=convergents) == (1054, 665)


def test_analyze_row_recovers_exact_family_certificate_for_1539_971() -> None:
    row = CatalogRow(
        row_type="semiconvergent",
        k=8,
        j=1,
        n=1539,
        u=971,
        positive_d=True,
        ab_supported=True,
        notes="C_8 + C_7",
    )

    analyzed = analyze_row(row, parent=(1054, 665))

    assert analyzed["determinant_Qn_minus_Pu"] == 1
    assert analyzed["support_point_qj"] == 1055
    assert analyzed["predicted_phase_P_plus_2"] == 1056
    assert analyzed["cylinder_margin_8u_minus_5n"] == 73
    assert analyzed["local_gap_context_at_predicted_phase"] == TARGET_CYLINDER
    assert analyzed["target_cylinder_flag"] == 1
