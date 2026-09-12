"""Check the canonical v5 manuscript or reconstruct its frozen assembly."""

import argparse
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs" / "research" / "integer-admissibility" / "manuscript-v5"
CANONICAL = WORKSPACE / "source/manuscript-review.md"
RECONSTRUCTION = ROOT / "tmp" / "ia-v5-reassembled.md"


@dataclass(frozen=True)
class SourcePart:
    """One selected working source and the heading that begins manuscript text."""

    filename: str
    start_heading: str


SOURCES = (
    SourcePart(
        "abstract-draft.md",
        "# Boundary Factorization and Plateau Complexity for Collatz Parity Cycles",
    ),
    SourcePart("new-introduction-v2.md", "## 1. Introduction"),
    SourcePart("section2-v2.md", "## 2. Canonical rooting and bridge reconstruction"),
    SourcePart("section3-v2.md", "## 3. Residue reindexing and boundary compression"),
    SourcePart("section4-v2.md", "## 4. Exact factorization and orbit recovery"),
    SourcePart("section5-v2.md", "## 5. Boundary gaps and plateau complexity"),
    SourcePart("section6-draft.md", "## 6. Mechanical and singleton bridge exclusions"),
    SourcePart("section7-draft.md", "## 7. Discussion and outlook"),
    SourcePart("appendix-a-draft.md", "## Appendix A. Explicit logarithmic estimates"),
)

CANONICAL_HEADINGS = (
    "# Polynomial Boundary Coordinates for Collatz Cycles",
    "## 1. Introduction",
    "## 2. Canonical rooting and bridge reconstruction",
    "## 3. Residue order and boundary compression",
    "## 4. Exact factorization and orbit recovery",
    "## 5. Boundary gaps and plateau complexity",
    "## 6. Mechanical and one-swap exclusions",
    "## 7. Discussion and outlook",
    "## Appendix A. Explicit logarithmic estimates",
)


def manuscript_part(source: SourcePart) -> str:
    """Extract manuscript text beginning at the selected heading."""
    path = WORKSPACE / "archive/assembly" / source.filename
    text = path.read_text(encoding="utf-8")
    marker = f"{source.start_heading}\n"
    if marker not in text:
        raise ValueError(f"missing manuscript heading {marker.strip()!r} in {path}")
    return marker + text.split(marker, maxsplit=1)[1].strip()


def assembled_text() -> str:
    """Reconstruct the historical assembly from its now-frozen source parts."""
    return "\n\n".join(manuscript_part(source) for source in SOURCES) + "\n"


def write_reconstruction() -> None:
    """Write a disposable reconstruction without touching the canonical file."""
    RECONSTRUCTION.parent.mkdir(parents=True, exist_ok=True)
    RECONSTRUCTION.write_text(assembled_text(), encoding="utf-8")
    print(RECONSTRUCTION)


def check_canonical() -> None:
    """Check the standalone structure of the canonical working manuscript."""
    if not CANONICAL.exists():
        raise SystemExit(f"missing canonical manuscript: {CANONICAL}")
    text = CANONICAL.read_text(encoding="utf-8")
    headings = list(CANONICAL_HEADINGS)
    missing = [heading for heading in headings if heading not in text]
    if missing:
        raise SystemExit(f"canonical manuscript is missing headings: {missing}")
    positions = [text.index(heading) for heading in headings]
    if positions != sorted(positions):
        raise SystemExit("canonical manuscript sections are out of order")
    if "\\Needspace{" in text or "\\label{" in text:
        raise SystemExit("canonical manuscript contains renderer-unsafe commands")
    print(f"canonical: {CANONICAL}")


def main() -> None:
    """Check the canonical manuscript, or reconstruct the frozen assembly."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--reconstruct",
        action="store_true",
        help="write the frozen sectional assembly to tmp for provenance comparison",
    )
    args = parser.parse_args()
    write_reconstruction() if args.reconstruct else check_canonical()


if __name__ == "__main__":
    main()
