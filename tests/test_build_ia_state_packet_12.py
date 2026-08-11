from tools import build_ia_state_packet_12 as builder


def test_packet_12_matches_deterministic_build() -> None:
    expected = builder.build_packet()

    builder.validate(expected)
    assert builder.PACKET_12.read_text() == expected


def test_packet_12_is_packet_11_plus_only_the_corrigendum() -> None:
    packet_11 = builder.PACKET_11.read_text()
    packet_12 = builder.PACKET_12.read_text()

    reconstructed = packet_12.replace(builder.PACKET_12_FRONT_MATTER, builder.PACKET_11_FRONT_MATTER)
    reconstructed = reconstructed.replace(
        "indexed in the Packet 12\nprovenance companion.",
        "indexed in the Packet 11\nprovenance companion.",
    )
    reconstructed = reconstructed.replace(builder.CTF_ENTRANCE_REPAIR, "")
    assert reconstructed == packet_11


def test_packet_12_distinguishes_top_entrance_from_top_coordinate() -> None:
    text = builder.PACKET_12.read_text()

    assert r"L_{t_i}=H-1" in text
    assert r"L_{t_i+1}=H" in text
    assert r"x_i:=\eta'_{t_i}=\frac{\eta_{t_i}}2" in text
    assert r"\eta'_t=(\eta_t-1)/2" in text
    assert r"y_{t_i}=2x_i+1" not in text
