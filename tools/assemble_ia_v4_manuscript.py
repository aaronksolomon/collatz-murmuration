"""Assemble the Integer Admissibility v4 manuscript from its source parts."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/archive/manuscripts/manuscript-v4"
COMPONENTS = (
    "collatz_manuscript_abstract_section_1_draft.md",
    "collatz_manuscript_sections_2_3_draft.md",
    "collatz_manuscript_sections_4_5_draft.md",
    "collatz_manuscript_sections_6_7_appendix_A_draft.md",
)
OUTPUT = WORKSPACE / "manuscript-draft.md"


def assembled_text() -> str:
    """Return the manuscript assembled in authoritative component order."""
    component_dir = WORKSPACE / "components"
    parts = [(component_dir / name).read_text(encoding="utf-8").strip() for name in COMPONENTS]
    return "\n\n".join(parts) + "\n"


def write_draft() -> None:
    """Write the assembled manuscript draft."""
    OUTPUT.write_text(assembled_text(), encoding="utf-8")
    print(OUTPUT)


def check_draft() -> None:
    """Fail if the generated draft is absent or stale."""
    if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != assembled_text():
        raise SystemExit(f"stale generated manuscript: {OUTPUT}")
    print(f"current: {OUTPUT}")


def main() -> None:
    """Assemble the draft or verify that the generated copy is current."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if manuscript-draft.md does not match the components",
    )
    args = parser.parse_args()
    check_draft() if args.check else write_draft()


if __name__ == "__main__":
    main()
