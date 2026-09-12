"""Assemble the Integer Admissibility v3 manuscript from its source parts."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/archive/manuscripts/manuscript-v3"
COMPONENTS = (
    "collatz_manuscript_abstract_section_1_draft.md",
    "collatz_manuscript_sections_2_3_draft.md",
    "collatz_manuscript_sections_4_5_draft.md",
    "collatz_manuscript_sections_6_7_appendix_A_draft.md",
)
OUTPUT = WORKSPACE / "manuscript-draft.md"


def main() -> None:
    """Join the ordered components with one blank line between parts."""
    component_dir = WORKSPACE / "components"
    parts = [(component_dir / name).read_text(encoding="utf-8").strip() for name in COMPONENTS]
    OUTPUT.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    print(OUTPUT)


if __name__ == "__main__":
    main()
