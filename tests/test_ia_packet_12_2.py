import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = ROOT / "docs/research/integer-admissibility/state-packets"
PACKET = STATE_DIR / "archive/packet-12.2/ia-state-packet-12.2.md"
PROVENANCE = STATE_DIR / "archive/packet-12.2/ia-state-provenance-12.2.md"
FROZEN_SHA256 = "0620634957077baa14531378f2fbd06dc288f5a4491f049b5a22da841c183f00"


def test_packet_12_2_retains_corrected_aop_statements() -> None:
    text = PACKET.read_text()

    assert "Every primitive cyclic skeleton formed from these" in text
    assert r"\varepsilon_j=O(1/u_j)\Longrightarrow R=\Omega(\log u_j)" in text
    assert r"\prod_{i=a}^{b-1}\left(1+\frac{c_i}{x_i^{\mathrm{loc}}}\right)" in text
    assert r"q_j:=\frac13 2^{-\{(j-1)\lambda_3\}}" in text
    assert r"Every row with $\varepsilon_{n,u}\ge1$ has a proper first hit." in text

    assert "O(1/u_j)Longrightarrow" not in text
    assert r"\prod_{i=a}^{b-1}left" not in text
    assert r"q_j:=\frac13,2" not in text


def test_packet_12_2_integrates_symbolic_aop_r25_through_r27() -> None:
    text = PACKET.read_text()

    required = (
        "compression (`AOP-R25`)",
        r"\#\mathcal N_{a,b}^{\mathrm{prim}}",
        r"N_{\mathsf{AB}}=N_{\mathsf{BA}}=t",
        r"M_{pq}^{\mathrm{adj}}&=2^{q+2}3^p",
        "Scale-aware bounded-cylinder matching loss (`AOP-R26`)",
        r"\frac{Mr_{\mathrm{def}}^2}{X^2}",
        r"=O(M\varepsilon_{n,u}^2)",
        "Terminal-even first-hit classification (`AOP-R27`)",
        r"e_{\mathrm{FH}}=(2^r-1)x_{\min}",
        r"e_{\mathrm{FH}}<\mathcal B_{K;n,u}",
    )
    assert all(statement in text for statement in required)

    assert r"(u,z)=(17,10)" not in text
    assert r"(u,z)=(29,17)" not in text


def test_packet_12_2_orients_recent_aop_probe_outcomes() -> None:
    text = PACKET.read_text()

    assert "mixed survival and exclusion" in text
    assert r"$34{,}813$ preregistered first-hit-shell records" in text
    assert r"$840$ eligible $K$ values" in text
    assert "neither is promoted as an empirical result" in text


def test_packet_12_2_frozen_identity() -> None:
    packet_bytes = PACKET.read_bytes()
    text = packet_bytes.decode()

    assert "Status: frozen handoff artifact" in text
    assert hashlib.sha256(packet_bytes).hexdigest() == FROZEN_SHA256


def test_packet_12_2_provenance_matches_artifact() -> None:
    packet_bytes = PACKET.read_bytes()
    packet_text = packet_bytes.decode()
    provenance = PROVENANCE.read_text()

    expected = {
        "line count": f"{len(packet_text.splitlines()):,}",
        "byte count": f"{len(packet_bytes):,}",
        "SHA-256": hashlib.sha256(packet_bytes).hexdigest(),
    }
    for label, value in expected.items():
        match = re.search(rf"^- {re.escape(label)}: `([^`]+)`$", provenance, re.MULTILINE)
        assert match is not None
        assert match.group(1) == value

    fence_match = re.search(
        r"balanced fenced blocks: passed \(`([0-9,]+)` fences\);",
        provenance,
    )
    assert fence_match is not None
    assert int(fence_match.group(1).replace(",", "")) == packet_text.count("```")
