from tools.probe_rt_legal_source_inventory import inventory_cases, legal_source_record
from tools.probe_rt_sheet_crf_normalization import legal_reduced_bridges


def test_inventory_case_domain_is_exact() -> None:
    cases = inventory_cases()
    counts: dict[str, int] = {}
    for label, _, _, _ in cases:
        counts[label] = counts.get(label, 0) + 1
    assert counts == {
        "d2_exhaustive": 6614,
        "d3_exhaustive": 8,
        "d5_single_replacement": 217,
        "d13_wild_single_replacement": 553,
    }
    assert len(cases) == 7392


def test_decorated_source_identities_hold_in_tame_and_wild_cases() -> None:
    bridges = legal_reduced_bridges(8, 5)
    for d in (2, 13):
        blocks = (bridges[0], bridges[-1], *(bridges[0],) * (d - 2))
        record = legal_source_record(case="test", n0=8, u0=5, blocks=blocks)
        assert record["rooted_numerator"] == record["mechanical_numerator"] - record["scalar_defect"]
        assert record["rooted_numerator"] % record["D"] == record["obstruction_class_mod_D"]
        assert record["scalar_defect"] % record["Sd"] == record["cofactor_defect_class_mod_Sd"]
        assert len(record["sheet_boundary_y"]) == record["u"]
        assert len(record["sheet_boundary_s"]) == record["u"]
    assert not legal_source_record(case="test", n0=8, u0=5, blocks=(bridges[0],) * 2)["is_wild"]
    assert legal_source_record(case="test", n0=8, u0=5, blocks=(bridges[0],) * 13)["is_wild"]
