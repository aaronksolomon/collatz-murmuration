import importlib
import subprocess
import sys

import pytest

import collatz.coll_functions as coll_functions
from collatz.maps import (
    accelerated_collatz_sequence,
    accelerated_collatz_step,
    collatz_function,
    generate_iterates,
    inv_collatz_map,
)


def test_coll_functions_import_is_silent(capsys: pytest.CaptureFixture[str]) -> None:
    importlib.reload(coll_functions)

    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_collatz_function_halves_even_values_and_applies_odd_branch() -> None:
    transform = collatz_function(3, 1)

    assert [transform(x) for x in range(1, 8)] == [2, 1, 5, 2, 8, 3, 11]


def test_coll_functions_reexports_core_map_helpers() -> None:
    assert coll_functions.collatz_function is collatz_function
    assert coll_functions.inv_collatz_map is inv_collatz_map
    assert coll_functions.generate_iterates is generate_iterates
    assert coll_functions.coll2 is accelerated_collatz_step
    assert coll_functions.collseq2 is accelerated_collatz_sequence


def test_tree_and_coset_do_not_import_legacy_coll_functions() -> None:
    completed = subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "import sys; "
                "import collatz.ctree; "
                "import collatz.coset; "
                "print('collatz.coll_functions' in sys.modules)"
            ),
        ],
        check=True,
        capture_output=True,
        text=True,
    )

    assert completed.stdout.strip() == "False"


def test_inverse_collatz_map_returns_even_branch_and_valid_odd_branch() -> None:
    inverse = inv_collatz_map(3, 1)

    assert inverse(5) == (10, 3)
    assert inverse(4) == (8, None)


def test_accelerated_collatz_names_replace_coll2_aliases() -> None:
    assert accelerated_collatz_step(3) == 5
    assert accelerated_collatz_step(4) == 2
    assert accelerated_collatz_sequence(3, 4) == [3, 5, 8, 4, 2]


def test_generate_iterates_detects_cycle_before_repeating_value() -> None:
    transform = collatz_function(3, 1)

    iterates, cycle_found = generate_iterates(transform, 1, 10)

    assert iterates == [1, 2]
    assert cycle_found


def test_generate_iterates_respects_iteration_limit_without_cycle() -> None:
    iterates, cycle_found = generate_iterates(lambda x: x + 1, 0, 3)

    assert iterates == [0, 1, 2, 3]
    assert not cycle_found


def test_generalized_inverse_rejects_non_integral_odd_branch() -> None:
    inverse = inv_collatz_map(5, 1)

    assert inverse(3) == (6, 1)
    assert inverse(4) == (8, None)


@pytest.mark.parametrize(
    ("m", "k", "start", "expected"),
    [
        (3, 1, 3, [3, 5, 8, 4]),
        (5, 1, 3, [3, 8, 4, 2]),
    ],
)
def test_generate_iterates_with_generalized_maps(
    m: int,
    k: int,
    start: int,
    expected: list[int],
) -> None:
    transform = collatz_function(m, k)

    iterates, cycle_found = generate_iterates(transform, start, len(expected) - 1)

    assert iterates == expected
    assert not cycle_found
