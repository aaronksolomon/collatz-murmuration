from __future__ import annotations

from sympy.matrices.normalforms import hermite_normal_form

from tools.probe_eis_relative_polynomial import (
    D,
    N,
    evaluate,
    lattice_certificate,
    legal_cells,
    legal_matrix,
    pascal_column,
    primitive_integer_vector,
)


def test_legal_cell_matrix_and_evaluation() -> None:
    cells = legal_cells()
    matrix = legal_matrix(cells)
    assert len(cells) == 42
    assert matrix.shape == (21, 42)
    assert matrix.rank() == 17
    a, b, _, mass = cells[0]
    assert evaluate(pascal_column(a, b), 2) == 24 * mass


def test_hnf_accepts_every_generator() -> None:
    cells = legal_cells()
    matrix = legal_matrix(cells)
    hermite = hermite_normal_form(matrix)
    nullspace = tuple(primitive_integer_vector(vector) for vector in matrix.T.nullspace())
    source = tuple(int(matrix[row, 0]) for row in range(N))
    certificate = lattice_certificate(source, hermite=hermite, left_nullspace=nullspace)
    assert certificate["member"] == 1


def test_same_evaluation_perturbation_preserves_value() -> None:
    source = [0] * N
    source[2] = 24 * D
    perturbed = source.copy()
    perturbed[4] -= 2
    perturbed[5] += 1
    assert evaluate(perturbed, 2) == evaluate(source, 2)
