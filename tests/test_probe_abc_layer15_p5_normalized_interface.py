from tools.probe_abc_layer15_p5_normalized_interface import (
    branch_label,
    local_word_for_support_index,
    parse_cases_spec,
)


def test_parse_cases_spec() -> None:
    cases = parse_cases_spec("149:94:84:53,485:306:84:53")
    assert len(cases) == 2
    assert cases[0].n == 149
    assert cases[1].parent_j == 53


def test_local_word_matches_known_main_cylinder() -> None:
    assert local_word_for_support_index(149, 94, support_index=54) == "2-2-1-2-1-2-1"


def test_branch_label() -> None:
    assert branch_label(defect=1, margin=7, parent_j=53, u=94) == "cf-small"
    assert branch_label(defect=85, margin=87, parent_j=53, u=1259) == "wide-window"
    assert branch_label(defect=85, margin=83, parent_j=53, u=1206) == "outside-cylinder"
