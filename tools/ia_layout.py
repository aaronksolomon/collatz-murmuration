"""Check IA storage boundaries and resolve paths preserved in historical records."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = Path("docs/research/integer-admissibility/planning/IA-layout.json")


def read_layout(root: Path = ROOT) -> dict:
    """Read the explicit workspace registry and relocation record on demand."""
    return json.loads((root / LAYOUT).read_text())


def mapped_path(relative: str, mapping: dict[str, str]) -> str:
    """Apply an exact or longest-prefix relocation mapping."""
    if relative in mapping:
        return mapping[relative]
    for origin in sorted(mapping, key=len, reverse=True):
        if relative.startswith(origin + "/"):
            return mapping[origin] + relative[len(origin) :]
    return relative


def resolve_path(path: Path, root: Path = ROOT) -> Path:
    """Resolve a repository path recorded before the IA reorganization."""
    absolute = Path(os.path.abspath(path if path.is_absolute() else root / path))
    # A live path in a reused container namespace takes precedence over an
    # older directory-prefix relocation.
    if absolute.exists():
        return absolute
    try:
        relative = str(absolute.relative_to(root.resolve()))
    except ValueError:
        return absolute
    layout = read_layout(root) if (root / LAYOUT).exists() else {}
    destination = mapped_path(relative, layout.get("moves", {}))
    if destination == relative:
        destination = mapped_path(relative, layout.get("directory_moves", {}))
    return root / destination


def resolve_link(source: Path, link: str, root: Path = ROOT) -> Path:
    """Resolve a local link using the original location of an immutable source."""
    source = resolve_path(source, root)
    relative = str(source.relative_to(root))
    origin = read_layout(root)["historical_origin"].get(relative, relative)
    target = unquote(link.partition("#")[0])
    return resolve_path(root / origin if not target else root / Path(origin).parent / target, root)


def relocate_markdown(text: str, original: Path, destination: Path) -> str:
    """Relocate generated Markdown links without changing their labels or prose."""

    def replace(match: re.Match[str]) -> str:
        link = match.group(1)
        wrapped = link.startswith("<") and link.endswith(">")
        bare = link.strip("<>")
        if bare.startswith("#") or re.match(r"[a-zA-Z][\w+.-]*:", bare):
            return match.group(0)
        path, separator, fragment = bare.partition("#")
        target = resolve_path(original.parent / path)
        relative = os.path.relpath(target, destination.parent)
        value = relative + (separator + fragment if separator else "")
        return "](" + ("<" + value + ">" if wrapped else value) + ")"

    return re.sub(r"\]\((<[^>]+>|[^\s)]+)\)", replace, text)


def violations(root: Path = ROOT) -> list[str]:
    """Check root layout, tracked-report policy and preserved historical bytes."""
    layout = read_layout(root)
    errors = []
    for name in layout["workspace_roots"]:
        directory = root / name
        if not directory.is_dir():
            errors.append(f"Missing workspace: {name}")
            continue
        for path in directory.iterdir():
            if not path.is_dir():
                errors.append(f"Loose workspace file: {path.relative_to(root)}")
        if not (directory / "navigation/README.md").is_file():
            errors.append(f"Missing navigation: {name}")
    ia = root / "docs/research/integer-admissibility"
    for directory in ia.rglob("compute-returns"):
        if directory.is_dir() and any(directory.iterdir()):
            errors.append(f"Tracked-tree routine return folder: {directory.relative_to(root)}")
    return errors + historical_violations(root, layout) + link_violations(root, layout)


def historical_violations(root: Path, layout: dict) -> list[str]:
    """Verify immutable bytes, allowing declared append-only continuations."""
    errors = []
    for name, expected in layout["protected"].items():
        path = root / name
        # Local outputs and ignored cache/PDF artifacts need not exist in a clone.
        if not path.exists() and name in layout.get("local_only", []):
            continue
        if not path.is_file():
            errors.append(f"Missing preserved file: {name}")
        elif (
            hashlib.sha256(path.read_bytes()[: layout.get("protected_prefix_bytes", {}).get(name)]).hexdigest()
            != expected
        ):
            errors.append(f"Historical bytes changed: {name}")
    return errors


def local_targets(source: Path) -> list[Path]:
    """Extract local Markdown file targets; fragment-only links need no file lookup."""
    targets = []
    for match in re.finditer(r"\]\((<[^>]+>|[^\s)]+)\)", source.read_text()):
        link = match.group(1).strip("<>")
        if link.startswith(("#", "/")) or re.match(r"[a-zA-Z][\w+.-]*:", link):
            continue
        targets.append(Path(os.path.abspath(source.parent / unquote(link.partition("#")[0]))))
    return targets


def link_violations(root: Path, layout: dict) -> list[str]:
    """Reject new missing targets in active IA Markdown; preserve baseline issues."""
    errors = []
    known = {tuple(item) for item in layout.get("known_missing_links", [])}
    for source in (root / "docs/research/integer-admissibility").rglob("*.md"):
        name = str(source.relative_to(root))
        if name in layout["protected"] or {"archive", "snapshots", "prompts"}.intersection(source.parts):
            continue
        for target in local_targets(source):
            relative = os.path.relpath(target, root)
            if not target.exists() and (name, relative) not in known:
                errors.append(f"Missing link: {name} -> {relative}")
    return errors


def main() -> int:
    """Check the layout or print the current target of a historical path/link."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resolve", type=Path, help="old repository path")
    parser.add_argument("--link", help="local link from the given source document")
    args = parser.parse_args()
    if args.link and args.resolve is None:
        parser.error("--link requires --resolve SOURCE")
    if args.resolve is not None:
        path = resolve_link(args.resolve, args.link) if args.link else resolve_path(args.resolve)
        print(path)
        return 0 if path.exists() else 1
    errors = violations()
    for error in errors:
        print(error)
    print(f"IA layout: {len(errors)} violations")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
