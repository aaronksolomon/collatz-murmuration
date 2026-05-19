import sympy as sp

from collatz.coset import PowerCosetSymbolic


def test_power_coset_symbolic_builds_simple_representation() -> None:
    x = sp.Symbol("x")

    coset = PowerCosetSymbolic(x, p=2, a=1)

    assert coset.rep == [(sp.Tuple(x, 2, 1), [])]
    assert coset.exponent_list == [2]
    assert coset.affine_list == [1]


def test_power_coset_symbolic_affine_transform_branches_on_symbolic_parity() -> None:
    x = sp.Symbol("x")

    transformed = PowerCosetSymbolic(3, p=1, a=x).affine_transform(1)

    assert transformed.rep == [
        ((3, 1, x / 2), [(x, 0)]),
        ((3, 2, (3 * x + 1) / 2), [(x, 1)]),
    ]


def test_power_coset_symbolic_display_can_return_latex() -> None:
    latex = PowerCosetSymbolic(3, p=0, a=0).display(latex=True)

    assert r"\mathbb{Z}" in latex
    assert r"\begin{cases}" in latex
