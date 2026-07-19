from tools.probe_paired_norm_killer_sets import (
    classify_cap,
    gcd_relation,
    iter_cap_groups,
)


def _record(
    *,
    cap_index: int,
    prime_index: int,
    prime: int,
    exponent: int,
    two: int,
    three: int,
    prime_count: int = 2,
) -> dict[str, str]:
    return {
        "n": "18",
        "u": "11",
        "z": "7",
        "denominator": "129901",
        "cap_index": str(cap_index),
        "a1": "1",
        "b1": "1",
        "a2": "3",
        "b2": "5",
        "prime": str(prime),
        "exponent": str(exponent),
        "prime_index": str(prime_index),
        "prime_count": str(prime_count),
        "resultant_two_depth": str(two),
        "resultant_three_depth": str(three),
    }


def test_cap_classifier_records_common_and_separate_killers() -> None:
    group = [
        _record(cap_index=0, prime_index=0, prime=7, exponent=2, two=0, three=1),
        _record(cap_index=0, prime_index=1, prime=11, exponent=1, two=1, three=0),
    ]
    cap = classify_cap(group)
    assert cap["killer_two"] == "7^2"
    assert cap["killer_three"] == "7^2;11^1"
    assert cap["killer_common"] == "7^2"
    assert cap["killer_three_only"] == "11^1"
    assert cap["killer_common_count"] == 1
    assert cap["two_mod_p_killer_count"] == 1
    assert cap["three_hensel_killer_count"] == 1
    assert cap["gcd_relation"] == "incomparable"


def test_gcd_relations_cover_all_four_cases() -> None:
    equal = [
        _record(cap_index=0, prime_index=0, prime=7, exponent=1, two=0, three=0),
        _record(cap_index=0, prime_index=1, prime=11, exponent=1, two=1, three=1),
    ]
    g2_divides = [
        _record(cap_index=0, prime_index=0, prime=7, exponent=1, two=0, three=1),
        _record(cap_index=0, prime_index=1, prime=11, exponent=1, two=0, three=0),
    ]
    g3_divides = [
        _record(cap_index=0, prime_index=0, prime=7, exponent=1, two=1, three=0),
        _record(cap_index=0, prime_index=1, prime=11, exponent=1, two=0, three=0),
    ]
    incomparable = [
        _record(cap_index=0, prime_index=0, prime=7, exponent=1, two=0, three=1),
        _record(cap_index=0, prime_index=1, prime=11, exponent=1, two=1, three=0),
    ]
    assert gcd_relation(equal) == "equal"
    assert gcd_relation(g2_divides) == "g2_proper_divides_g3"
    assert gcd_relation(g3_divides) == "g3_proper_divides_g2"
    assert gcd_relation(incomparable) == "incomparable"


def test_contiguous_groups_are_validated_and_yielded() -> None:
    records = [
        _record(cap_index=0, prime_index=0, prime=7, exponent=1, two=0, three=0),
        _record(cap_index=0, prime_index=1, prime=11, exponent=1, two=1, three=1),
        _record(cap_index=1, prime_index=0, prime=7, exponent=1, two=0, three=0),
        _record(cap_index=1, prime_index=1, prime=11, exponent=1, two=1, three=1),
    ]
    groups = list(iter_cap_groups(records))
    assert len(groups) == 2
    assert [group[0]["cap_index"] for group in groups] == ["0", "1"]
