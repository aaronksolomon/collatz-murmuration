from __future__ import annotations

from tools.probe_tra_c01 import capacity, mechanical_rho, missing_runs, positive_cell_mass


def test_mass_adapters_match_small_row() -> None:
    assert mechanical_rho(3, 2) == 23
    assert positive_cell_mass(1, 3, 2) == 1


def test_capacity_has_two_bands() -> None:
    assert [capacity(t, 12, 5) for t in range(5)] == [3, 3, 3, 2, 2]
    assert [capacity(t, 2, 5) for t in range(5)] == [1, 1, 1, 0, 0]


def test_missing_runs_are_exact_cut_classes() -> None:
    masses = [0, 2, 7, 12]
    runs = missing_runs([0, 2], width=12, denominator=5, masses=masses)
    assert [(r["start"], r["end"], r["capacity"]) for r in runs] == [(1, 1, 3), (3, 4, 2)]
    assert runs[0]["cut_ranks"] == [1, 2, 3]
    assert runs[1]["cut_ranks"] == [2, 3]
