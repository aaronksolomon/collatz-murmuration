import csv
from pathlib import Path

import pytest

from tools.probe_paired_norm_nonzero_gcd_census import classify_record, depth_layer

PRIME_PATH = Path("working_data/prime_local_coordination/two_knight_prime_local_n60_20260718_primes.csv")


def _first_record(*, diagonal: bool) -> dict[str, str]:
    with PRIME_PATH.open(newline="") as handle:
        for record in csv.DictReader(handle):
            two_depth = int(record["resultant_two_depth"])
            three_depth = int(record["resultant_three_depth"])
            if (two_depth > 0 or three_depth > 0) and (int(record["direct_depth"]) > 0) == diagonal:
                return record
    raise AssertionError("expected a matching canonical source record")


def test_depth_layers() -> None:
    assert depth_layer(0, 3) == "mod_p_killer"
    assert depth_layer(2, 3) == "hensel_depth_killer"
    assert depth_layer(3, 3) == "full_prime_power_depth"
    with pytest.raises(ValueError):
        depth_layer(4, 3)


@pytest.mark.parametrize("diagonal", [False, True])
def test_canonical_record_gcds_match_source_depths(diagonal: bool) -> None:
    record = _first_record(diagonal=diagonal)
    profile = classify_record(record)
    assert (profile["g2_degree"] > 0) == (int(record["resultant_two_depth"]) > 0)
    assert (profile["g3_degree"] > 0) == (int(record["resultant_three_depth"]) > 0)
    assert bool(profile["diagonal_flag"]) is diagonal
    assert profile["shared_gcd_degree"] == (1 if diagonal else 0)


def test_both_zero_record_is_rejected() -> None:
    with PRIME_PATH.open(newline="") as handle:
        record = next(csv.DictReader(handle))
    with pytest.raises(ValueError, match="nonzero resultant depth"):
        classify_record(record)
