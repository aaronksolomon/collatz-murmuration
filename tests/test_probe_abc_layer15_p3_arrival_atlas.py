from tools.probe_abc_layer15_p3_arrival_atlas import (
    RaySpec,
    branch_label,
    local_word_for_support_index,
    predicted_k_cfsmall_min,
    predicted_k_cyl_min,
    row_for,
)


def test_threshold_formulas_match_document_example() -> None:
    ray = RaySpec(parent_p=1054, parent_j=665, seed_a=485, seed_b=306)
    assert predicted_k_cyl_min(ray=ray, delta=4) == 85
    assert predicted_k_cfsmall_min(ray=ray, delta=4) == 4217


def test_local_word_matches_main_cylinder_at_known_row() -> None:
    ray = RaySpec(parent_p=1054, parent_j=665, seed_a=485, seed_b=306)
    n, u, _ = row_for(ray, delta=0, k=4)
    support_index = ray.parent_j + 1
    assert (n, u) == (4701, 2966)
    assert local_word_for_support_index(n, u, support_index=support_index) == "2-2-1-2-1-2-1"


def test_branch_label_distinguishes_wide_window() -> None:
    ray = RaySpec(parent_p=1054, parent_j=665, seed_a=485, seed_b=306)
    n, u, _ = row_for(ray, delta=4, k=85)
    defect = ray.parent_j * n - ray.parent_p * u
    margin = 8 * u - 5 * n
    assert defect == 4217
    assert branch_label(defect=defect, margin=margin, parent_j=ray.parent_j, u=u) == "wide-window"
