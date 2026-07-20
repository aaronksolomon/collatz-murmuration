import csv

from tools.probe_cbr_r7_factor_conditioned import (
    bounded_factorization,
    primes_up_to,
    select_factor_conditioned_rows,
    write_manifest,
)


def test_bounded_factorization_retains_unresolved_cofactor() -> None:
    factors, cofactor = bounded_factorization(2**3 * 3**2 * 17, primes_up_to(11))

    assert factors == {2: 3, 3: 2}
    assert cofactor == 17


def test_row_selection_is_band_stratified_and_deterministic() -> None:
    screens, targets = select_factor_conditioned_rows(
        min_n=40,
        max_n=49,
        band_width=5,
        rows_per_band=2,
        prime_limit=100,
    )
    repeated, repeated_targets = select_factor_conditioned_rows(
        min_n=40,
        max_n=49,
        band_width=5,
        rows_per_band=2,
        prime_limit=100,
    )

    assert screens == repeated
    assert targets == repeated_targets
    assert len(targets) == 4
    assert sum(40 <= target <= 44 for target in targets) == 2
    assert sum(45 <= target <= 49 for target in targets) == 2


def test_manifest_contains_complete_screen(tmp_path) -> None:
    screens, _ = select_factor_conditioned_rows(
        min_n=40,
        max_n=44,
        band_width=5,
        rows_per_band=2,
        prime_limit=100,
    )
    path = tmp_path / "selection.csv"
    write_manifest(path, screens)

    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 5
    assert sum(row["selected"] == "1" for row in rows) == 2
    assert all(row["small_factorization"] for row in rows)
