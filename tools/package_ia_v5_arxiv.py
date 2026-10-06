"""Create and independently verify the minimal v5 arXiv source archive."""

from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/manuscript-v5"
BUILD_DIR = ROOT / "tmp/pdfs/ia-v5"
GENERATED_TEX = BUILD_DIR / "manuscript-production.tex"
PRODUCTION_PDF = ROOT / "output/pdf/ia-v5-review.pdf"
OUTPUT_DIR = ROOT / "output/arxiv"
ARCHIVE = OUTPUT_DIR / "ia-v5-source.zip"
MANIFEST = OUTPUT_DIR / "ia-v5-hashes.sha256"

FIGURES = [
    WORKSPACE / "source/new-introduction-v2/fig01_canonical_bridge.png",
    WORKSPACE / "source/new-introduction-v2/fig02_profile_boundary.png",
]


def sha256(path: Path) -> str:
    """Return the lowercase SHA-256 digest of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run(command: list[str], cwd: Path) -> str:
    """Run a command and return combined output, failing on any error."""
    completed = subprocess.run(
        command,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    if completed.returncode:
        raise subprocess.CalledProcessError(
            completed.returncode, command, output=completed.stdout
        )
    return completed.stdout


def main() -> None:
    """Build, archive, extract, and compile the minimal arXiv source set."""
    run(["python3", "tools/build_ia_v5_manuscript.py"], ROOT)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    members = {
        "manuscript.tex": GENERATED_TEX,
        "new-introduction-v2/fig01_canonical_bridge.png": FIGURES[0],
        "new-introduction-v2/fig02_profile_boundary.png": FIGURES[1],
    }
    with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, path in members.items():
            archive.write(path, arcname=name)

    with tempfile.TemporaryDirectory(prefix="ia-v5-arxiv-") as temp_name:
        clean_dir = Path(temp_name)
        with zipfile.ZipFile(ARCHIVE) as archive:
            archive.extractall(clean_dir)
        latex_command = [
            "xelatex",
            "-interaction=nonstopmode",
            "-halt-on-error",
            "manuscript.tex",
        ]
        first = run(latex_command, clean_dir)
        second = run(latex_command, clean_dir)
        latex_log = (clean_dir / "manuscript.log").read_text(
            encoding="utf-8", errors="replace"
        )
        forbidden = [
            "There were undefined references",
            "Citation `",
            "Overfull \\hbox",
            "not found on input line",
        ]
        found = [token for token in forbidden if token in latex_log]
        if found:
            raise ValueError(f"clean arXiv build warnings: {found}")
        if "Output written on" not in first or "Output written on" not in second:
            raise ValueError("clean arXiv build did not report a PDF on both passes")
        clean_pdf = clean_dir / "manuscript.pdf"
        clean_info = run(["pdfinfo", str(clean_pdf)], clean_dir)
        production_info = run(["pdfinfo", str(PRODUCTION_PDF)], ROOT)
        clean_pages = re.search(r"^Pages:\s+(\d+)$", clean_info, re.MULTILINE)
        production_pages = re.search(
            r"^Pages:\s+(\d+)$", production_info, re.MULTILINE
        )
        if clean_pages is None or production_pages is None:
            raise ValueError("could not read PDF page counts")
        if clean_pages.group(1) != production_pages.group(1):
            raise ValueError("clean arXiv build did not reproduce the production pages")

    manifest_lines = [
        f"{sha256(ARCHIVE)}  {ARCHIVE.name}",
        f"{sha256(PRODUCTION_PDF)}  ../pdf/{PRODUCTION_PDF.name}",
    ]
    for name, path in members.items():
        manifest_lines.append(f"{sha256(path)}  {name}")
    MANIFEST.write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")

    print(f"archive: {ARCHIVE}")
    print(f"manifest: {MANIFEST}")
    print(f"clean build: passed ({production_pages.group(1)} pages, two XeLaTeX passes)")


if __name__ == "__main__":
    main()
