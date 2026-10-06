"""Compact symbolic displays for the manuscript-v5 exploration notebook."""

from __future__ import annotations

from collatz.v5_boundary import V5BoundaryState


def mechanical_word(state: V5BoundaryState) -> str:
    """Reconstruct the mechanical reference from its zero gaps."""
    return "".join("1" + "0" * gap for gap in state.a)


def _vector(values: tuple[int, ...]) -> str:
    return r"\left(" + ",".join(map(str, values)) + r"\right)"


def polynomial_latex(coefficients: tuple[int, ...], variable: str = "X") -> str:
    """Format ascending integer coefficients, retaining exact signs and powers."""
    terms = []
    for degree in reversed(range(len(coefficients))):
        value = coefficients[degree]
        if not value:
            continue
        magnitude = abs(value)
        coefficient = str(magnitude) if degree == 0 or magnitude != 1 else ""
        power = "" if degree == 0 else variable if degree == 1 else rf"{variable}^{{{degree}}}"
        sign = "-" if value < 0 else "+" if terms else ""
        terms.append(sign + coefficient + power)
    return " ".join(terms) or "0"


def numerator_latex(state: V5BoundaryState, *, residue_order: bool = False) -> str:
    """Show each mixed-base summand with its phase and residue labels."""
    order = state.t_of_r if residue_order else tuple(range(state.u))
    terms = [rf"\underbrace{{2^{{{state.j[t]}}}3^{{{state.u - 1 - t}}}}}_{{t={t},\ r={state.r[t]}}}" for t in order]
    # Break long words into short equation lines without truncating terms.
    lines = [" + ".join(terms[i : i + 4]) for i in range(0, len(terms), 4)]
    return r"\begin{aligned}N(L)&=" + r"\\ &\quad+".join(lines) + rf"={state.N_L}\end{{aligned}}"


def residue_latex(state: V5BoundaryState) -> tuple[str, ...]:
    """Expose the permutation, exponent decomposition, and profile weights."""
    return (
        rf"r_t=({state.z}t)\bmod {state.u},\qquad (r_t)_{{t=0}}^{{u-1}}={_vector(state.r)}",
        rf"(t(r))_{{r=0}}^{{u-1}}={_vector(state.t_of_r)}",
        r"H_r:=L_{t(r)},\qquad H=(H_0,\ldots,H_{u-1}),\qquad nt-uj_t=r_t+uL_t",
        rf"(L_t)_{{t=0}}^{{u-1}}={_vector(state.L[:-1])}"
        rf"\quad\longrightarrow\quad H={_vector(state.H)}",
        rf"M={state.M},\qquad d_r=2^{{M-H_r}},\qquad d={_vector(state.d)}",
        rf"V_L(X)=\sum_{{r=0}}^{{u-1}}d_rX^{{u-1-r}}={polynomial_latex(state.V_L)}",
    )


def unit_latex(state: V5BoundaryState) -> tuple[str, ...]:
    """Show the unit construction and exact modular evaluation residues."""
    s = pow(state.u, -1, state.n)
    k = (s * state.u - 1) // state.n
    psi_value = (2 * pow(state.xi, state.z, state.D) - 3) % state.D
    return (
        rf"D=2^{{{state.n}}}-3^{{{state.u}}}={state.D},\qquad "
        rf"{s}\cdot {state.u}-{k}\cdot {state.n}=1",
        rf"\xi=2^{{{s}}}3^{{-{k}}}\equiv {state.xi}\pmod{{{state.D}}}",
        rf"{state.xi}^{{{state.u}}}\equiv {pow(state.xi, state.u, state.D)}\equiv2,\quad "
        rf"{state.xi}^{{{state.n}}}\equiv {pow(state.xi, state.n, state.D)}\equiv3\pmod{{{state.D}}}",
        rf"\Psi_{{n,u}}(\xi)=2\cdot {state.xi}^{{{state.z}}}-3"
        rf"\equiv {psi_value}\pmod{{{state.D}}}",
        rf"V_L({state.xi})={polynomial_latex(state.V_L, f'({state.xi})')}"
        rf"\equiv {state.V_at_xi}\pmod{{{state.D}}}",
        rf"N(L)={state.N_L}\equiv {state.N_L % state.D}\pmod{{{state.D}}}",
    )


def boundary_latex(state: V5BoundaryState) -> tuple[str, ...]:
    """Show wrapped coefficient differences and evaluate the reduced boundary."""
    differences = [rf"2\cdot {state.V_L[-1]}-{state.V_L[0]}"]
    differences.extend(rf"{left}-{right}" for left, right in zip(state.V_L, state.V_L[1:]))
    return (
        r"V_L(X)=\sum_{e=0}^{u-1}v_eX^e,\qquad "
        rf"(v_0,\ldots,v_{{u-1}})={_vector(state.V_L)}",
        r"[X^0]Q_L=2v_{u-1}-v_0,\qquad [X^e]Q_L=v_{e-1}-v_e\quad(1\le e<u)",
        r"([X^e]Q_L)_{e=0}^{u-1}=\left(" + ",".join(differences) + rf"\right)={_vector(state.Q_L)}",
        rf"Q_L(X)=[(X-1)V_L(X)]_{{X^{{{state.u}}}=2}}={polynomial_latex(state.Q_L)}",
        rf"Q_L({state.xi})={polynomial_latex(state.Q_L, f'({state.xi})')}"
        rf"\equiv ({state.xi}-1)\cdot {state.V_at_xi}"
        rf"\equiv {state.Q_at_xi}\pmod{{{state.D}}}",
    )


def residue_alignment_latex(state: V5BoundaryState) -> tuple[str, ...]:
    """Align numerator summands with their residue-indexed profile contributions."""
    blocks = []
    for start in range(0, state.u, 3):
        residues = range(start, min(start + 3, state.u))
        phases = [state.t_of_r[r] for r in residues]
        rows = [
            ("r", [str(r) for r in residues]),
            ("t(r)", [str(t) for t in phases]),
            (r"\text{numerator term}", [rf"2^{{{state.j[t]}}}3^{{{state.u - 1 - t}}}" for t in phases]),
            (
                r"2^{j_t}\equiv\xi^{uj_t}",
                [rf"2^{{{state.j[t]}}}\equiv\xi^{{{state.u}\cdot {state.j[t]}}}" for t in phases],
            ),
            (
                r"3^{u-1-t}\equiv\xi^{n(u-1-t)}",
                [rf"3^{{{state.u - 1 - t}}}\equiv\xi^{{{state.n}\cdot {state.u - 1 - t}}}" for t in phases],
            ),
            (
                r"\text{multiply: add exponents}",
                [
                    rf"\xi^{{{state.u * state.j[t]}+{state.n * (state.u - 1 - t)}}}="
                    rf"\xi^{{{state.u * state.j[t] + state.n * (state.u - 1 - t)}}}"
                    for t in phases
                ],
            ),
            (
                r"\text{exponent}=n(u-1)-r-uH_r",
                [rf"{state.n * (state.u - 1)}-{r}-{state.u}\cdot {state.H[r]}" for r in residues],
            ),
            (r"\text{remove common }\xi^{n(u-1)}", [rf"\xi^{{-{r}}}2^{{-{state.H[r]}}}" for r in residues]),
            (r"H_r=L_{t(r)}", [str(state.H[r]) for r in residues]),
            (r"d_r=2^{M-H_r}", [rf"2^{{{state.M}-{state.H[r]}}}={state.d[r]}" for r in residues]),
            (r"\text{multiply by }2^M\xi^{u-1}", [rf"{state.d[r]}\xi^{{{state.u - 1 - r}}}" for r in residues]),
            (r"\text{term in }V_L", [rf"{state.d[r]}X^{{{state.u - 1 - r}}}" for r in residues]),
        ]
        body = r"\\".join(label + " & " + " & ".join(values) for label, values in rows)
        blocks.append(r"\begin{array}{r|" + "c" * len(phases) + "}" + body + r"\end{array}")
    return tuple(blocks)


def normalization_latex(state: V5BoundaryState) -> tuple[str, ...]:
    """Explain the single common modular scaling from the numerator to V_L."""
    exponent = (state.n - 1) * (state.u - 1)
    factor = (pow(2, state.M, state.D) * pow(state.xi, -exponent, state.D)) % state.D
    return (
        r"2^{j_t}3^{u-1-t}\equiv\xi^{n(u-1)}\xi^{-r_t}2^{-H_{r_t}}\pmod D",
        r"\underbrace{2^M\xi^{-(n-1)(u-1)}}_{\text{same unit for every term}}"
        r"\,2^{j_{t(r)}}3^{u-1-t(r)}\equiv"
        r"\underbrace{2^{M-H_r}}_{d_r}\xi^{u-1-r}\pmod D",
        r"2^M\xi^{-(n-1)(u-1)}N(L)\equiv"
        r"\sum_{r=0}^{u-1}d_r\xi^{u-1-r}=V_L(\xi)\pmod D",
        rf"2^{{{state.M}}}{state.xi}^{{-{exponent}}}\equiv {factor},\qquad "
        rf"{factor}\cdot {state.N_L}\equiv {state.V_at_xi}\pmod{{{state.D}}}",
    )
