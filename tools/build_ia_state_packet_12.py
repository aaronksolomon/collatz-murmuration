"""Build the refreshed IA State Packet 12 from ordered section fragments."""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = ROOT / "docs/research/integer-admissibility/state-packets"
PACKET_12 = STATE_DIR / "archive/packet-12/ia-state-packet-12.md"
FRAGMENT_DIR = STATE_DIR / "archive/packet-12/packet-12-sections"
FRAGMENT_NAMES = (
    "00-front-matter.md",
    "01-fast-orientation.md",
    "02-exact-setting-and-dictionary.md",
    "03-universal-theorem-spine.md",
    "04-positive-fixed-row-endpoint.md",
    "05-canonical-reconstruction-and-noncompression.md",
    "06-developed-analytic-boundary.md",
    "07-retained-positive-geometry.md",
    "08-open-interfaces.md",
    "09-closed-routes-and-empirical-boundary.md",
    "10-interpretation-boundary.md",
)


def _equation_tags(text: str) -> list[str]:
    return re.findall(r"\\tag\{([^{}]+)\}", text)


def build_packet() -> str:
    discovered = tuple(path.name for path in sorted(FRAGMENT_DIR.glob("[0-9][0-9]-*.md")))
    if discovered != FRAGMENT_NAMES:
        raise ValueError(
            "Packet 12 fragment inventory differs from the declared order: "
            f"expected {FRAGMENT_NAMES}, got {discovered}"
        )

    fragments: list[str] = []
    for name in FRAGMENT_NAMES:
        text = (FRAGMENT_DIR / name).read_text().strip()
        if not text:
            raise ValueError(f"empty Packet 12 fragment: {name}")
        fragments.append(text)
    return "\n\n".join(fragments) + "\n"


def validate(packet: str) -> None:
    required = (
        "# Integer Admissibility — State Packet 12",
        "## 1. Fast Orientation",
        "### 3.5 Positive noncoprime sheet layer",
        "## 4. The Common Positive Fixed-Row Zero Fiber",
        "## 8. Open Interfaces",
        "## 10. Interpretation Boundary",
        r"K_{t_i}=H-2",
        r"K_{t_i+1}=H-1",
        r"g_{t_i}(K)=0",
        r"\mathbf1_{\{K_{t_i}=H-1\}}=0",
        "IA-SP12-C1",
        "IA-SP12R-3.19",
        r"U_t:=\left\lfloor\frac{tz}{u}\right\rfloor",
        r"\Phi:\mathcal T_{u,z}\xrightarrow{\sim}",
        r"G_0(n,u)",
        r"\operatorname{plat}_{\mathrm K}(L)\bigl(H+\log u\bigr)=\Omega(u)",
        "Q_L^{\\mathrm K}\n"
        r"=(2X^z-3)\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]",
        r"\left(\sqrt{\log_2 3}-o(1)\right)\sqrt u",
        r"\sigma(L):=|\{t:L_t>0\}|\ge1867",
        r"b_{\min}(I(L))\ge934",
        "Complete singleton-bridge exclusion",
        "Complete coprime signed rank-three exclusion",
        r"n_0\ge114{,}208{,}327{,}604",
        r"u>9.48\times10^{20}",
        r"2.6111890\times10^{22}",
        r"m\not\equiv1\pmod8",
        "IA-SP12R-O1",
        "IA-SP12R-O7",
    )
    missing = [text for text in required if text not in packet]
    if missing:
        raise ValueError(f"missing Packet 12 repair content: {missing}")

    forbidden = (
        r"x_i=\frac{\eta_{t_i}-1}{2}",
        r"x_i=(\eta_{t_i}-1)/2",
        r"\eta_{t_i}=2x_i+1",
        r"y_{t_i}=2x_i+1",
        r"X_*(n,u)",
        r"G:=\frac{\rho_{\mathrm{mech}}(n,u)-DX_",
        "State Packet 11",
        "Packet 11",
    )
    present = [text for text in forbidden if text in packet]
    if present:
        raise ValueError(f"false top-entrance identity remains: {present}")

    tags = _equation_tags(packet)
    duplicates = sorted(tag for tag, count in Counter(tags).items() if count > 1)
    if duplicates:
        raise ValueError(f"duplicate equation tags: {duplicates}")
    if packet.count("```") % 2:
        raise ValueError("unbalanced fenced code blocks")
    if "](" in packet:
        raise ValueError("state-packet body contains repository-dependent links")
    if not packet.endswith("\n"):
        raise ValueError("Packet 12 must end with one newline")
    accepted_status = (
        "Status: accepted for handoff; current task-neutral standalone "
        "research-state packet"
    )
    if accepted_status not in packet:
        raise ValueError("Packet 12 is not in its accepted handoff state")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    packet = build_packet()
    validate(packet)
    if args.check:
        if not PACKET_12.exists() or PACKET_12.read_text() != packet:
            raise SystemExit("ia-state-packet-12.md is stale; rebuild it")
        print(f"verified {PACKET_12.relative_to(ROOT)}")
        return 0
    PACKET_12.write_text(packet)
    print(f"wrote {PACKET_12.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
