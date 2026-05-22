from pathlib import Path

import pytest

from collatz.coset import (
    PowerCoset,
    affine_transform_coset_list,
    coset_iterates,
    coset_list_expand,
    coset_parity_list,
    coset_split_list,
    fill_coset_table,
    load_coset_seqlist,
    save_coset_seqlist,
)


def coset_key(coset: PowerCoset) -> tuple[int, int, int]:
    return coset.base, coset.exponent, coset.affine_constant


def row_keys(cosets: list[PowerCoset]) -> list[tuple[int, int, int]]:
    return [coset_key(coset) for coset in cosets]


def test_power_coset_membership_evaluation_and_formatting() -> None:
    coset = PowerCoset(3, 2, 5)

    assert coset.modulus == 9
    assert coset.pair == (9, 5)
    assert coset.eval(4) == 41
    assert 41 in coset
    assert 42 not in coset
    assert coset.q_index(41) == 4
    assert str(coset) == "3^2Z+5"
    assert f"{coset:t}" == "(3, 2, 5)"
    assert f"{coset:b}" == "2+5"

    with pytest.raises(ValueError, match="not in"):
        coset.q_index(42)


def test_power_coset_affine_transform_tracks_even_and_odd_branches() -> None:
    even_coset = PowerCoset(3, 1, 2)
    odd_coset = PowerCoset(3, 1, 1)

    assert coset_key(even_coset.affine_transform(1)) == (3, 1, 1)
    assert coset_key(odd_coset.affine_transform(1)) == (3, 2, 2)
    assert coset_key(PowerCoset(3, 2, 5).affine_transform(1)) == (3, 3, 8)


def test_power_coset_split_transform_preserves_left_and_offsets_right() -> None:
    coset = PowerCoset(3, 2, 5)
    left, right = coset.split_transform()

    assert coset_key(left) == (3, 2, 5)
    assert coset_key(right) == (3, 2, 14)
    assert left.eval(2) == 23
    assert right.eval(1) == 23


def test_coset_list_helpers_expand_one_power_coset_by_rows() -> None:
    rows = coset_list_expand([PowerCoset(3, 0, 0)], 1, 3)

    assert [row_keys(row) for row in rows] == [
        [(3, 0, 0)],
        [(3, 0, 0), (3, 1, 2)],
        [(3, 0, 0), (3, 1, 1), (3, 1, 2), (3, 2, 8)],
        [
            (3, 0, 0),
            (3, 2, 2),
            (3, 1, 1),
            (3, 2, 4),
            (3, 1, 2),
            (3, 1, 2),
            (3, 2, 8),
            (3, 3, 26),
        ],
    ]
    assert coset_parity_list(rows[2]) == [0, 1, 0, 0]

    left, right = coset_split_list(rows[1])
    assert row_keys(left) == [(3, 0, 0), (3, 1, 2)]
    assert row_keys(right) == [(3, 0, 1), (3, 1, 5)]
    assert row_keys(affine_transform_coset_list(left, 1)) == [(3, 0, 0), (3, 1, 1)]


def test_fill_coset_table_repeats_short_rows_to_final_width() -> None:
    rows = coset_list_expand([PowerCoset(3, 0, 0)], 1, 2)
    filled = fill_coset_table(rows)

    assert [len(row) for row in filled] == [4, 4, 4]
    assert row_keys(filled[0]) == [(3, 0, 0)] * 4
    assert row_keys(filled[1]) == [(3, 0, 0), (3, 1, 2)] * 2


def test_coset_iterates_apply_affine_transform_repeatedly() -> None:
    iterates = coset_iterates(PowerCoset(3, 1, 1), 1, 3)

    assert row_keys(iterates) == [
        (3, 1, 1),
        (3, 2, 2),
        (3, 2, 1),
        (3, 3, 2),
    ]


def test_save_and_load_coset_sequence_lists_round_trip(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    rows = coset_list_expand([PowerCoset(3, 0, 0)], 1, 2)
    monkeypatch.chdir(tmp_path)

    save_coset_seqlist(rows, "cosets.json")
    loaded = load_coset_seqlist("cosets.json")

    assert [[coset_key(coset) for coset in row] for row in loaded] == [
        row_keys(row) for row in rows
    ]
