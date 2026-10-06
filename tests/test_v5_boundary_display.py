from collatz.v5_boundary import build_v5_boundary_state
from collatz.v5_boundary_display import (
    boundary_latex,
    mechanical_word,
    numerator_latex,
    polynomial_latex,
    unit_latex,
)
from collatz.v5_boundary_plots import build_v5_bridge_plot


def test_mechanical_reference_and_numerator_order() -> None:
    state = build_v5_boundary_state("11101100")
    assert mechanical_word(state) == "11011010"
    temporal = numerator_latex(state)
    reordered = numerator_latex(state, residue_order=True)
    assert temporal.index("2^{1}3^{3}") < temporal.index("2^{2}3^{2}")
    assert reordered.index("2^{2}3^{2}") < reordered.index("2^{1}3^{3}")
    for t in range(state.u):
        term = f"2^{{{state.j[t]}}}3^{{{state.u - 1 - t}}}"
        assert temporal.count(term) == reordered.count(term) == 1


def test_nonzero_evaluation_is_preserved() -> None:
    state = build_v5_boundary_state("11101100")
    assert polynomial_latex(state.Q_L) == "-X^{4} +X^{2} +2"
    assert r"\equiv 11\pmod{13}" in " ".join(unit_latex(state))
    assert r"\equiv 0\pmod{13}" in unit_latex(state)[3]
    assert r"\equiv 3\pmod{13}" in boundary_latex(state)[-1]


def test_canonical_root_need_not_be_largest_binary_rotation() -> None:
    word = "11100011010"
    state = build_v5_boundary_state(word)
    assert max(word[i:] + word[:i] for i in range(len(word))) == word
    assert "".join(map(str, state.w)) == "11010111000"


def test_bridge_plot_uses_exact_paths_without_tools() -> None:
    state = build_v5_boundary_state("11101100")
    plot = build_v5_bridge_plot(state)
    assert not plot.tools
    assert plot.toolbar_location is None
    assert plot.legend[0] in plot.below
    sources = [r.data_source.data for r in plot.renderers]
    assert any(tuple(d.get("y", [])) == state.A for d in sources)
    assert any(tuple(d.get("y", [])) == state.P for d in sources)


def test_residue_alignment_and_common_modular_scaling() -> None:
    from collatz.v5_boundary_display import normalization_latex, residue_alignment_latex, residue_latex

    for word in ("11101100", "1101010111101000"):
        state = build_v5_boundary_state(word)
        blocks = residue_alignment_latex(state)
        assert len(blocks) == (state.u + 2) // 3
        assert r"\xi" in " ".join(blocks)
        assert r"H_r:=L_{t(r)}" in " ".join(residue_latex(state))
        factor = pow(2, state.M, state.D) * pow(state.xi, -(state.n - 1) * (state.u - 1), state.D) % state.D
        for r, t in enumerate(state.t_of_r):
            term = 2 ** state.j[t] * 3 ** (state.u - 1 - t)
            exponent = state.u * state.j[t] + state.n * (state.u - 1 - t)
            assert exponent == state.n * (state.u - 1) - r - state.u * state.H[r]
            assert term % state.D == pow(state.xi, exponent, state.D)
            assert rf"2^{{{state.j[t]}}}\equiv\xi^{{{state.u}\cdot {state.j[t]}}}" in blocks[r // 3]
            assert rf"3^{{{state.u - 1 - t}}}\equiv\xi^{{{state.n}\cdot {state.u - 1 - t}}}" in blocks[r // 3]
            assert rf"{state.n * (state.u - 1)}-{r}-{state.u}\cdot {state.H[r]}" in blocks[r // 3]
            assert factor * term % state.D == state.d[r] * pow(state.xi, state.u - 1 - r, state.D) % state.D
            assert rf"2^{{{state.j[t]}}}3^{{{state.u - 1 - t}}}" in blocks[r // 3]
            assert rf"{state.d[r]}X^{{{state.u - 1 - r}}}" in blocks[r // 3]
        assert factor * state.N_L % state.D == state.V_at_xi
        assert rf"\equiv {factor}" in normalization_latex(state)[-1]


def test_profile_boundary_plot_values_and_no_interactions() -> None:
    from collatz.v5_boundary_plots import build_v5_profile_boundary_plot

    state = build_v5_boundary_state("11101100")
    profile, boundary = build_v5_profile_boundary_plot(state).children
    for plot in (profile, boundary):
        assert not plot.tools
        assert plot.toolbar_location is None
    assert any(tuple(r.data_source.data.get("y", [])) == state.d for r in profile.renderers)
    assert any(tuple(r.data_source.data.get("top", [])) == state.Q_L for r in boundary.renderers)
    assert profile.xaxis[0].major_label_overrides[1] == "1 (t=2)"
