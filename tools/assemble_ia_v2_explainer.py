"""Assemble the expanded IA V2 explainer from reviewed standalone sections."""

from __future__ import annotations

import argparse
import os
import re
import shutil
import stat
import tempfile
from pathlib import Path

try:
    from tools.unwrap_markdown import unwrap_markdown
except ModuleNotFoundError:
    from unwrap_markdown import unwrap_markdown

REPO_ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = REPO_ROOT / "docs" / "explanations" / "ia-v2-explainer"
CANONICAL_PATH = WORKSPACE / "ia-v2-explainer.md"
ARCHIVE_PATH = WORKSPACE / "archive" / "ia-v2-explainer-compact-2026-07-30.md"
ARCHIVE_BUNDLE = WORKSPACE / "archive" / "ia-v2-explainer-compact-2026-07-30"
ARCHIVE_FIGURES = ARCHIVE_BUNDLE / "figures"
ARCHIVE_GENERATOR = ARCHIVE_BUNDLE / "generate_figures.py"
FIGURE_GENERATOR = WORKSPACE / "generate_figures.py"
PILOT_PATH = WORKSPACE / "pilots" / "2026-07-29-snf-cokernel-primer-codex.md"
PRIMER_DIR = WORKSPACE / "primers"

SECTION_PATHS = {
    1: PRIMER_DIR / "section-01-orientation-and-v1-handoff.md",
    2: PILOT_PATH,
    3: PRIMER_DIR / "section-03-monodromy-splitting.md",
    4: PRIMER_DIR / "section-04-knight-ring.md",
    5: PRIMER_DIR / "section-05-bridge-gauge.md",
    6: PRIMER_DIR / "section-06-six-realizations.md",
    7: PRIMER_DIR / "section-07-boundary-polynomial.md",
    8: PRIMER_DIR / "section-08-integral-factorization.md",
    9: PRIMER_DIR / "section-09-gap-packing.md",
    10: PRIMER_DIR / "section-10-low-rank-exclusions.md",
    11: PRIMER_DIR / "section-11-twisted-sheet-ring.md",
    12: PRIMER_DIR / "section-12-green-factorization.md",
    13: PRIMER_DIR / "section-13-two-boundary-complex.md",
    14: PRIMER_DIR / "section-14-scope-status-notation.md",
}

HEADER = """\
# Integer Admissibility: A Second Look

## Resonant Extension, Polynomial Obstructions, and Transverse Connections

**Author:** Aaron Kyle Solomon

---

> **How to read this document.** This is a sequel to the V1 explainer
> *Collatz Cycle Obstructions via Integer Admissibility*, but §1 reconstructs
> the definitions needed here. The assumed background is ordinary linear
> algebra, elementary divisibility and modular arithmetic, and the basic ideas
> of groups and rings. Later algebraic objects are introduced before they are
> used.
>
> The document explains proved identities, conditional consequences, and open
> boundaries in the RE, V2, and RT frameworks. It does not claim a proof of the
> Collatz conjecture. Figures are generated from `generate_figures.py` and the
> companion scripts under `tools/`.
"""

PART_I = """\
## Part I — Resonant Extension: the unified obstruction

Part I moves the integer-admissibility obstruction through physical,
monodromy, quotient-ring, odd-phase, bridge, and Laurent coordinates. The
maps are exact; the distinguished representatives retain different geometric
information. Sections 2–3 apply to every rooted positive-$D$ word. Section 4
assumes coprimality; the full legal-bridge comparison in §§5–6 is made only
on the common legal, canonical, coprime overlap.
"""

PART_II = """\
## Part II — The polynomial realization

Part II selects the coprime bridge coordinate and develops its lossless
boundary polynomial, two integral quotients, orbit recovery, packing bounds,
and the proved low-rank exclusions. Sections 7–9 use one standing coprime,
nonzero legal-bridge scope; §10 explicitly resets to every positive-$D$ row.
"""

PART_III = """\
## Part III — Resonant Transfer: transverse connections

Part III removes the coprimality restriction by retaining a formal sheet
coordinate. It develops the all-row integral transfer, Green factorization,
and the coupled position and sheet boundaries, while keeping the
legal-positive scope boundary explicit. Here $d=\\gcd(n,u)$ is the scalar
sheet count, distinct from the dyadic entries $d_r$, and $Y$ is a
reduced-position variable that is not generally invertible.
"""

RELATED_DOCUMENTS = """\
## Related documents

- [V1 explainer](../integer-admissibility-explainer.md) — parity-word
  formalism, the AB mechanical construction, triangular address, and shadow
  decomposition.
- [Resonant Extension results](../../research/integer-admissibility/resonant-extension/resonant-extension-results.md)
- [V2 manuscript](../../research/integer-admissibility/manuscript-v2/manuscript-draft.md)
- [Resonant Transfer results](../../research/integer-admissibility/resonant-transfer/resonant-transfer-results.md)
- [Canonical IA results](../../research/integer-admissibility/ia-canonical-results.md)
  — the frozen nine-family consolidation; it predates RE-R4a and RT-R14a, so
  the named source files and theorem index remain authoritative for later
  results.
- [Theory result index](../../research/theory-result-index.md) — stable labels,
  proof status, and source locations.
- [Project symbol glossary](../../research/symbol-glossary.md)
- [Current integer-admissibility directions](../../research/integer-admissibility/directions/ia-directions-05.md)
  — current strategy, not a theorem source.
- [Archived compact draft](archive/ia-v2-explainer-compact-2026-07-30.md)
"""


def read_section(section_number: int) -> str:
    """Read and validate one reviewed section source."""
    section_path = SECTION_PATHS[section_number]
    text = section_path.read_text(encoding="utf-8").strip()
    expected_heading = f"## §{section_number}."
    if not text.startswith(expected_heading):
        raise ValueError(f"{section_path} must start with {expected_heading!r}")
    return text.replace("](../figures/", "](figures/").replace(
        "](../ia-v2-explainer.md#section-",
        "](#section-",
    )


def anchored_section(section_number: int) -> str:
    """Return a section with its stable HTML anchor."""
    return f'<a id="section-{section_number}"></a>\n\n{read_section(section_number)}'


def build_document() -> str:
    """Compose the canonical explainer in final reading order."""
    blocks = [
        HEADER.strip(),
        anchored_section(1),
        PART_I.strip(),
        anchored_section(2),
        anchored_section(3),
        anchored_section(4),
        anchored_section(5),
        anchored_section(6),
        PART_II.strip(),
        anchored_section(7),
        anchored_section(8),
        anchored_section(9),
        anchored_section(10),
        PART_III.strip(),
        anchored_section(11),
        anchored_section(12),
        anchored_section(13),
        anchored_section(14),
        RELATED_DOCUMENTS.strip(),
    ]
    return unwrap_markdown("\n\n---\n\n".join(blocks) + "\n")


def archive_current_document() -> None:
    """Archive the pre-assembly canonical draft without overwriting history."""
    if ARCHIVE_PATH.exists():
        return
    original = CANONICAL_PATH.read_text(encoding="utf-8")
    archive_note = (
        "<!-- Archived on 2026-07-30 immediately before expanded assembly. "
        "Relative figure paths point to the accompanying dated snapshot. -->\n\n"
    )
    readable_archive = original.replace(
        "](figures/",
        f"]({ARCHIVE_BUNDLE.name}/figures/",
    )
    snapshot_archive_assets(readable_archive)
    atomic_write(ARCHIVE_PATH, archive_note + readable_archive)


def snapshot_archive_assets(archive_text: str) -> None:
    """Preserve the figures and generator used by the compact draft."""
    prefix = f"{ARCHIVE_BUNDLE.name}/figures/"
    figure_names = sorted(set(re.findall(rf"\]\({re.escape(prefix)}([^)]+)\)", archive_text)))
    if not figure_names:
        raise ValueError("compact archive has no figure links to snapshot")

    ARCHIVE_FIGURES.mkdir(parents=True, exist_ok=True)
    for figure_name in figure_names:
        source = WORKSPACE / "figures" / figure_name
        destination = ARCHIVE_FIGURES / figure_name
        if not source.is_file():
            raise FileNotFoundError(source)
        if not destination.exists():
            shutil.copy2(source, destination)

    if not ARCHIVE_GENERATOR.exists():
        shutil.copy2(FIGURE_GENERATOR, ARCHIVE_GENERATOR)


def migrate_live_archive_links() -> None:
    """Make the first assembled archive independent of later live figures."""
    if not ARCHIVE_PATH.exists():
        return
    archive_text = ARCHIVE_PATH.read_text(encoding="utf-8")
    live_prefix = "](../figures/"
    if live_prefix not in archive_text:
        return
    snapshotted_text = archive_text.replace(
        live_prefix,
        f"]({ARCHIVE_BUNDLE.name}/figures/",
    )
    snapshotted_text = snapshotted_text.replace(
        "Only relative figure paths were adjusted.",
        "Relative figure paths point to the accompanying dated snapshot.",
    )
    snapshot_archive_assets(snapshotted_text)
    atomic_write(ARCHIVE_PATH, snapshotted_text)


def atomic_write(destination: Path, text: str) -> None:
    """Write text atomically, creating only the explicit parent directory."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    output_mode = stat.S_IMODE(destination.stat().st_mode) if destination.exists() else 0o644
    file_descriptor, temporary_name = tempfile.mkstemp(
        dir=destination.parent,
        prefix=f".{destination.name}.",
        suffix=".tmp",
        text=True,
    )
    temporary_path = Path(temporary_name)
    try:
        with os.fdopen(file_descriptor, "w", encoding="utf-8") as handle:
            handle.write(text)
        temporary_path.chmod(output_mode)
        temporary_path.replace(destination)
    except BaseException:
        temporary_path.unlink(missing_ok=True)
        raise


def validate_document(text: str) -> None:
    """Check structural properties that assembly must preserve."""
    for section_number in range(1, 15):
        heading = f"## §{section_number}."
        anchor = f'<a id="section-{section_number}"></a>'
        if text.count(heading) != 1:
            raise ValueError(f"expected exactly one {heading!r}")
        if text.count(anchor) != 1:
            raise ValueError(f"expected exactly one {anchor!r}")
    if text.count("## Part I ") != 1:
        raise ValueError("Part I heading is missing or duplicated")
    if text.count("## Part II ") != 1:
        raise ValueError("Part II heading is missing or duplicated")
    if text.count("## Part III ") != 1:
        raise ValueError("Part III heading is missing or duplicated")
    if "](../figures/" in text:
        raise ValueError("standalone figure path remains in canonical document")


def validate_archive() -> None:
    """Check that the archived compact draft is a self-contained snapshot."""
    archive_text = ARCHIVE_PATH.read_text(encoding="utf-8")
    if "](../figures/" in archive_text:
        raise ValueError("compact archive still points to live figures")
    prefix = f"{ARCHIVE_BUNDLE.name}/figures/"
    figure_names = set(re.findall(rf"\]\({re.escape(prefix)}([^)]+)\)", archive_text))
    if not figure_names:
        raise ValueError("compact archive has no snapshotted figure links")
    for figure_name in figure_names:
        if not (ARCHIVE_FIGURES / figure_name).is_file():
            raise FileNotFoundError(ARCHIVE_FIGURES / figure_name)
    if not ARCHIVE_GENERATOR.is_file():
        raise FileNotFoundError(ARCHIVE_GENERATOR)


def parse_args() -> argparse.Namespace:
    """Parse command-line options."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate sources and report whether the canonical file matches",
    )
    return parser.parse_args()


def main() -> None:
    """Archive once, assemble, and either check or write the canonical file."""
    args = parse_args()
    assembled = build_document()
    validate_document(assembled)

    if args.check:
        if not CANONICAL_PATH.exists():
            raise SystemExit(f"missing canonical file: {CANONICAL_PATH}")
        if CANONICAL_PATH.read_text(encoding="utf-8") != assembled:
            raise SystemExit("canonical explainer does not match section sources")
        if not ARCHIVE_PATH.exists():
            raise SystemExit(f"missing archive: {ARCHIVE_PATH}")
        validate_archive()
        print(CANONICAL_PATH)
        print(ARCHIVE_PATH)
        return

    archive_current_document()
    migrate_live_archive_links()
    atomic_write(CANONICAL_PATH, assembled)
    print(CANONICAL_PATH)
    print(ARCHIVE_PATH)


if __name__ == "__main__":
    main()
