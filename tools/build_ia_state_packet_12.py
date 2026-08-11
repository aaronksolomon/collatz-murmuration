"""Build IA State Packet 12 as a surgical correction of frozen Packet 11."""

from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = ROOT / "docs/research/integer-admissibility/state-packets"
PACKET_11 = STATE_DIR / "ia-state-packet-11.md"
PACKET_12 = STATE_DIR / "ia-state-packet-12.md"
PACKET_11_SHA256 = "25d1f8baf5132422e58af98cb1fd43322aa68152c41ac5e65c2ce52ad56af29c"

PACKET_11_FRONT_MATTER = """# Integer Admissibility — State Packet 11

Date: 2026-08-08

Revision: canonical-notation successor with integrated adversarial-pseudocycle and sparse-zero-avoidance layers
"""

PACKET_12_FRONT_MATTER = """# Integer Admissibility — State Packet 12

Date: 2026-08-09

Revision: Packet 11 corrigendum separating CTF top entrances from top coordinates
"""

INSERTION_ANCHOR = r"""$[\mathrm P]$ **CTF-R2--CTF-R2a — first-repayment pins.** At a top
entrance, let $\ell\ge1$ be the first positive peeled-source distance and
$\sigma=1$ internally, $\sigma=2$ at exit. Then
"""

CTF_ENTRANCE_REPAIR = r"""**CTF entrance-coordinate convention.** Put
$J_{\mathrm{top}}:=\{t:L_t=H\}$,
$e_t^{\mathrm{top}}:=\mathbf1_{J_{\mathrm{top}}}(t)$, and
$\eta':=(\eta-e^{\mathrm{top}})/2$. A CTF top entrance $t_i$ is the phase
immediately preceding entry into $J_{\mathrm{top}}$:

```math
L_{t_i}=H-1,
\qquad
L_{t_i+1}=H,
\qquad
g_{t_i}=0,
\qquad
x_i:=\eta'_{t_i}=\frac{\eta_{t_i}}2.
\tag{IA-SP12-C1}
```

By contrast, at a top coordinate $t\in J_{\mathrm{top}}$,
$e_t^{\mathrm{top}}=1$ and
$\eta'_t=(\eta_t-1)/2$. A top entrance and a top coordinate must not be
identified.

"""


def _equation_tags(text: str) -> list[str]:
    return re.findall(r"\\tag\{([^{}]+)\}", text)


def build_packet() -> str:
    baseline_bytes = PACKET_11.read_bytes()
    digest = hashlib.sha256(baseline_bytes).hexdigest()
    if digest != PACKET_11_SHA256:
        raise ValueError(f"Packet 11 hash changed: expected {PACKET_11_SHA256}, got {digest}")

    packet = baseline_bytes.decode()
    if packet.count(PACKET_11_FRONT_MATTER) != 1:
        raise ValueError("Packet 11 front matter is not uniquely identifiable")
    packet = packet.replace(PACKET_11_FRONT_MATTER, PACKET_12_FRONT_MATTER)
    packet = packet.replace(
        "indexed in the Packet 11\nprovenance companion.",
        "indexed in the Packet 12\nprovenance companion.",
    )
    if packet.count(INSERTION_ANCHOR) != 1:
        raise ValueError("Packet 11 CTF-R2 insertion anchor is not unique")
    packet = packet.replace(INSERTION_ANCHOR, CTF_ENTRANCE_REPAIR + INSERTION_ANCHOR)
    return packet


def validate(packet: str) -> None:
    required = (
        "# Integer Admissibility — State Packet 12",
        "Revision: Packet 11 corrigendum separating CTF top entrances from top coordinates",
        r"L_{t_i}=H-1",
        r"L_{t_i+1}=H",
        r"e_t^{\mathrm{top}}:=\mathbf1_{J_{\mathrm{top}}}(t)",
        r"x_i:=\eta'_{t_i}=\frac{\eta_{t_i}}2",
        r"\eta'_t=(\eta_t-1)/2",
        "A top entrance and a top coordinate must not be\nidentified.",
        "IA-SP12-C1",
    )
    missing = [text for text in required if text not in packet]
    if missing:
        raise ValueError(f"missing Packet 12 repair content: {missing}")

    forbidden = (
        r"x_i=\frac{\eta_{t_i}-1}{2}",
        r"x_i=(\eta_{t_i}-1)/2",
        r"\eta_{t_i}=2x_i+1",
        r"y_{t_i}=2x_i+1",
    )
    present = [text for text in forbidden if text in packet]
    if present:
        raise ValueError(f"false top-entrance identity remains: {present}")

    tags = _equation_tags(packet)
    duplicates = sorted({tag for tag in tags if tags.count(tag) > 1})
    if duplicates:
        raise ValueError(f"duplicate equation tags: {duplicates}")
    if packet.count("```") % 2:
        raise ValueError("unbalanced fenced code blocks")
    if "](" in packet:
        raise ValueError("state-packet body contains repository-dependent links")
    accepted_status = "Status: accepted for handoff; current task-neutral standalone research-state packet"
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
