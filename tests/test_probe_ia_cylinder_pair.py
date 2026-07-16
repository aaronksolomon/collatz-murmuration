from fractions import Fraction

from collatz.christoffel import mechanical_interval_summary
from collatz.cylinders import word_summary
from tools.probe_ia_cylinder_pair import (
    composition_record,
    mechanical_records,
)


def test_composition_record_detects_no_lift_match() -> None:
    record = composition_record(
        panel="test",
        label="10+1",
        cap_fraction="",
        left_summary=word_summary((1, 0)),
        right_summary=word_summary((1,)),
    )

    assert record.binary_identity
    assert record.ternary_identity
    if record.ternary_lift_zero and record.modulus_domination:
        assert record.no_lift_match


def test_mechanical_record_matches_direct_compressed_split(tmp_path) -> None:
    catalog = tmp_path / "rows.csv"
    catalog.write_text("row_type,k,j,n,u,D_positive\nconvergent,4,0,29,18,True\nconvergent,5,0,46,29,False\n")

    records = list(mechanical_records(catalog, 100, (Fraction(1, 4),)))

    assert len(records) == 1
    record = records[0]
    assert record.panel == "compressed_mechanical"
    assert record.binary_identity
    assert record.ternary_identity
    assert record.n == mechanical_interval_summary(18, 11, 5, 18).length
