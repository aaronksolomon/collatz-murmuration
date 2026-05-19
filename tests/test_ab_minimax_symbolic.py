import sympy as sp


def _boundary_run_map(one_run, zero_run, value):
    return sp.Integer(3) ** one_run / sp.Integer(2) ** (one_run + zero_run) * value + (
        1 - sp.Integer(1) / sp.Integer(2) ** zero_run
    )


def _isolated_zero_map(one_run, value):
    return _boundary_run_map(one_run, 1, value)


def test_zero_defect_split_identity() -> None:
    r, s, y = sp.symbols("r s y", integer=True, positive=True)

    old = _boundary_run_map(r, s, y)
    new = _boundary_run_map(1, s - 1, _boundary_run_map(r - 1, 1, y))

    assert sp.simplify(new - old - sp.Integer(2) ** (-(s + 1))) == 0


def test_zero_defect_transport_identity() -> None:
    r, s, k, y = sp.symbols("r s k y", integer=True, positive=True)

    def a_power(iterations, value):
        return 2 + (sp.Rational(3, 4) ** iterations) * (value - 2)

    old = _boundary_run_map(1, s, a_power(k, _boundary_run_map(r, 1, y)))
    new = _boundary_run_map(1, s - 1, a_power(k + 1, _boundary_run_map(r - 1, 1, y)))
    expected = sp.Integer(2) ** (-s) * (16 - 9 * sp.Rational(3, 4) ** k) / 8

    assert sp.simplify(new - old - expected) == 0


def test_long_run_transfer_identity_for_symbolic_template() -> None:
    r, q1, q2, q3, y = sp.symbols("r q1 q2 q3 y", integer=True, positive=True)

    def compose(run_lengths):
        value = y
        for run_length in run_lengths:
            value = _isolated_zero_map(run_length, value)
        return value

    old = compose((r, q1, q2, q3, 1))
    new = compose((r - 1, q1, q2, q3, 2))
    expected = sp.Rational(3, 16) * (
        1
        + sp.Integer(3) ** q3 / sp.Integer(2) ** (q3 + 1)
        + sp.Integer(3) ** (q2 + q3) / sp.Integer(2) ** (q2 + q3 + 2)
        + sp.Integer(3) ** (q1 + q2 + q3) / sp.Integer(2) ** (q1 + q2 + q3 + 3)
    )

    assert sp.simplify(new - old - expected) == 0
