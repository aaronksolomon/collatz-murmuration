from tools import build_ia_state_packet_12 as builder


def test_packet_12_matches_deterministic_build() -> None:
    expected = builder.build_packet()

    builder.validate(expected)
    assert builder.PACKET_12.read_text() == expected


def test_packet_12_is_exact_ordered_fragment_assembly() -> None:
    expected = "\n\n".join(
        (builder.FRAGMENT_DIR / name).read_text().strip()
        for name in builder.FRAGMENT_NAMES
    ) + "\n"

    assert builder.build_packet() == expected


def test_packet_12_distinguishes_top_entrance_from_top_coordinate() -> None:
    text = builder.PACKET_12.read_text()

    assert r"K_{t_i}=H-2" in text
    assert r"K_{t_i+1}=H-1" in text
    assert r"g_{t_i}(K)=0" in text
    assert r"\mathbf1_{\{K_{t_i}=H-1\}}=0" in text
    assert r"\tag{IA-SP12-C1}" in text
    assert r"y_{t_i}=2x_i+1" not in text


def test_packet_12_defines_retained_positive_geometry_notation() -> None:
    text = builder.PACKET_12.read_text()

    u_definition = r"U_t:=\left\lfloor\frac{tz}{u}\right\rfloor"
    assert u_definition in text
    assert text.index(u_definition) < text.index(r"2^{t+U_t}")
    assert r"\Phi:\mathcal T_{u,z}\xrightarrow{\sim}" in text
    assert r"\Phi^{-1}(I(L))\subseteq\mathcal T_{u,z}" in text
    assert r"G_0(n,u)" in text
    assert r"X_\star(n,u)" in text
    assert r"X_*(n,u)" not in text


def test_packet_12_retains_complexity_and_oac_boundaries() -> None:
    text = builder.PACKET_12.read_text()

    assert (
        r"\operatorname{plat}_{\mathrm K}(L)\bigl(H+\log u\bigr)=\Omega(u)"
        in text
    )
    assert r"H=1" in text
    assert (
        "\\operatorname{plat}_{\\mathrm K}(L)\n"
        r"=\Omega\!\left(\frac{u}{\log u}\right)"
        in text
    )
    assert "a no-wrap order-Apéry atom on rung }0\\text{ or }1" in text
    assert r"8\nmid e" in text
    assert r"m\ge2" in text
    assert r"m\not\equiv1\pmod8" in text


def test_packet_12_retains_selected_structural_results_and_bounds() -> None:
    text = builder.PACKET_12.read_text()

    assert (
        "Q_L^{\\mathrm K}\n"
        r"=(2X^z-3)\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]"
        in text
    )
    assert r"\left(\sqrt{\log_2 3}-o(1)\right)\sqrt u" in text
    assert r"\sigma(L):=|\{t:L_t>0\}|\ge1867" in text
    assert r"b_{\min}(I(L))\ge934" in text
    assert "Complete singleton-bridge exclusion" in text
    assert "Complete coprime signed rank-three exclusion" in text
    assert r"n_0\ge114{,}208{,}327{,}604" in text
    assert r"u>9.48\times10^{20}" in text
    assert r"2.6111890\times10^{22}" in text
    assert r"n>4.1386366\times10^{22}" in text
