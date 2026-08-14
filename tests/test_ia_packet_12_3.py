import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = ROOT / "docs/research/integer-admissibility/state-packets"
PACKET = STATE_DIR / "ia-state-packet-12.3.md"
PROVENANCE = STATE_DIR / "ia-state-provenance-12.3.md"
FROZEN_12_2 = STATE_DIR / "ia-state-packet-12.2.md"
FROZEN_12_2_SHA256 = "0620634957077baa14531378f2fbd06dc288f5a4491f049b5a22da841c183f00"


def test_packet_12_3_has_canonical_aop_symbols_and_units() -> None:
    text = PACKET.read_text()

    required = (
        r"B=(b_k^{\mathrm{tail}})_{k\ge1}",
        r"\operatorname{MatchCap}_{x_\star}(\mathcal S)",
        r"\log\Lambda_{n,u}",
        r"\tau_{\mathrm{tr}}:=N_{\mathsf{AB}}=N_{\mathsf{BA}}",
        r"\sum_kN_{k\ell}=m_\ell^{\mathrm{run}}",
        r"\ell_{\mathrm{even}}:=n-\lceil u\lambda_3\rceil",
        r"e_{\mathrm{FH}}=(2^{\ell_{\mathrm{even}}}-1)x_{\min}",
    )
    assert all(statement in text for statement in required)

    retired = (
        r"N_{\mathsf{AB}}=N_{\mathsf{BA}}=t",
        r"N_{pq}",
        r"\frac{Mr_{\mathrm{def}}^2}{X^2}",
        r"e_{\mathrm{FH}}=(2^r-1)x_{\min}",
    )
    assert all(statement not in text for statement in retired)


def test_packet_12_3_provenance_matches_artifact() -> None:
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


def test_packet_12_2_remains_at_frozen_handoff_identity() -> None:
    assert hashlib.sha256(FROZEN_12_2.read_bytes()).hexdigest() == FROZEN_12_2_SHA256
