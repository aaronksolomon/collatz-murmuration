import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = ROOT / "docs/research/integer-admissibility/state-packets"
PACKET = STATE_DIR / "archive/packet-12.3/ia-state-packet-12.3.md"
PROVENANCE = STATE_DIR / "archive/packet-12.3/ia-state-provenance-12.3.md"
PROMPT = (
    ROOT
    / "docs/research/integer-admissibility/prompts"
    / "2026-08-14-IA-D10-exact-identity-prompt.md"
)
FROZEN_12_2 = STATE_DIR / "archive/packet-12.2/ia-state-packet-12.2.md"
FROZEN_12_2_SHA256 = "0620634957077baa14531378f2fbd06dc288f5a4491f049b5a22da841c183f00"
FROZEN_12_3_SHA256 = "b7bf11875c992a4da99336817b23828240f356e9b1b87d97d043fb76ad3e5d87"
FROZEN_PROMPT_SHA256 = "cb6058742a92e5b1a546a670b1af28a5824e35af6f2700a5853a0ba739cf370c"


def test_packet_12_3_has_reduced_aop_backbone() -> None:
    text = PACKET.read_text()

    required = (
        r"\mathcal M_K",
        r"\Delta_K^{\mathrm{mech}}(w)",
        r"\operatorname{Lift}_K(w)",
        r"x_{\max}^{\mathrm{FH}}(w)",
        r"\ell_{\mathrm{even}}",
        r":=n-\lceil u\lambda_3\rceil",
        r"e_{\mathrm{FH}}",
        r"=(2^{\ell_{\mathrm{even}}}-1)x_{\min}",
        r"\mathcal C_R",
        r"Z_R(h)",
    )
    assert all(statement in text for statement in required)

    retired = (
        r"\operatorname{MatchCap}_{x_\star}(\mathcal S)",
        r"\tau_{\mathrm{tr}}:=N_{\mathsf{AB}}=N_{\mathsf{BA}}",
        r"\vartheta_{\mathrm{pair}}",
        r"\delta_X:=2f_X(2)-f_X(1)-f_X(3)",
        r"D_{\max}:=\max_jd_j",
        r"e_{\mathrm{FH}}=(2^r-1)x_{\min}",
    )
    assert all(statement not in text for statement in retired)


def test_packet_12_3_contains_refreshed_aop_boundary() -> None:
    text = PACKET.read_text()

    required = (
        r"K\ge72{,}057{,}431{,}991",
        "(`AOP-R41`--`AOP-R43`)",
        r"\lim_{R\to\infty}Z_R(h)^{1/R}=\frac12",
        r"x\equiv r_{h,\mathbf k}\pmod{M_{h,\mathbf k}}",
        r"2q_\star<1",
        r"Z_R^{(\le4)}(h)",
        r"3^{-K}\rho(w)\pmod{D_K}",
        r"\mathscr U_R^{(4)}",
        "Reduced AOP scope and stopping boundary",
        "profile-independent residue-gap",
        "over the full coefficient-ballot delay cone",
    )
    assert all(statement in text for statement in required)

    retired = (
        "Neither eventual exclusion for every fixed block count",
        "Fixed-block $\\mathsf A/\\mathsf B$ exclusion beyond two blocks",
        "$[\\mathrm P]$ The exact least-lift witness",
        "Optimizer quotas, transition floor, and critical scale",
        "Global raw-profile gap and its transfer boundary",
        "Profile depth, matching stability, and delay cone",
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


def test_packet_12_3_and_prompt_remain_at_frozen_handoff_identity() -> None:
    assert hashlib.sha256(PACKET.read_bytes()).hexdigest() == FROZEN_12_3_SHA256
    assert hashlib.sha256(PROMPT.read_bytes()).hexdigest() == FROZEN_PROMPT_SHA256
