from tools import build_ia_state_packet_11 as builder


def test_packet_11_matches_deterministic_build() -> None:
    expected = builder.build_packet()

    builder.validate(expected)
    assert builder.PACKET_11.read_text() == expected


def test_packet_11_is_current_standalone_and_complete() -> None:
    text = builder.PACKET_11.read_text()

    status = "Status: accepted for handoff; current task-neutral standalone research-state packet"
    assert status in text
    assert all(f"APS-R{number}" in text for number in range(1, 25))
    assert all(code in text for code in ("APS-R10a", "APS-R16a", "APS-R16b", "APS-R17a"))
    assert all(code in text for code in ("APS-E1", "APS-E2", "APS-C1", "APS-C4"))
    assert all(f"SZA-R{number}" in text for number in range(1, 6))
    assert all(tag in text for tag in ("SZA-R1.1", "SZA-R2.4", "SZA-R5.5"))
    assert "### 7.1 Exact Target Cancellation" in text
    assert all(f"IA-SP11-O{number}" in text for number in range(1, 6))
    assert "ordinary equidistribution" in text
    assert "### Relationship among the interfaces" not in text
    assert "### 7.2 Exact-carry existence" not in text
    assert "The following interfaces remain conjectural" not in text
    assert text.count("## 7. Unresolved Theoretical Interfaces") == 1
    assert text.count("## 8. Closed, False, Or Insufficient Routes") == 1
    empirical_entry = r"$[\mathrm E]$ **APS-E1"
    assert text.index("## 9. Finite And Empirical Retention") < text.index(empirical_entry)
    assert all(term not in text for term in (":quad", r"s_{+,\mathrm{row}}=\kappa"))
    assert all(
        term not in text for term in (r"D_{\mathrm{red}}:=D_{\mathrm{red}}", r"D_{\mathrm{cof}}:=D_{\mathrm{cof}}")
    )
    assert all(term not in text for term in ("## 8. Immediate Work Order", "IA-08/D1", "P0 —"))
    assert "](" not in text
    assert text.count("```") % 2 == 0
