#!/usr/bin/env python3
"""Build the frozen IA stable-result inventory and disposition coverage report."""

from __future__ import annotations

import argparse
import csv
import re
import subprocess
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

FIELDS = (
    "baseline_commit",
    "inventory_key",
    "source_result",
    "normalized_result",
    "source_path",
    "source_anchor",
    "heading_level",
    "record_kind",
    "status_summary",
    "coverage_state",
    "disposition_wave",
    "notes",
)

CODE_RE = re.compile(
    r"^(?:\d+\.\s+)?("
    r"[A-Z][A-Z0-9]*-(?:R|F|C|W|N|E|ER)\d+(?:\.\d+)?[A-Za-z]?"
    r"|L0\.\d+"
    r"|[RCE]\d+"
    r")\b"
)
ANY_CODE_RE = re.compile(
    r"\b("
    r"[A-Z][A-Z0-9]*-(?:R|F|C|W|N|E|ER)\d+(?:\.\d+)?[A-Za-z]?"
    r"|L0\.\d+"
    r")\b"
)
HEADING_RE = re.compile(r"^(#{2,4})\s+(.+?)\s*$", re.MULTILINE)
STATUS_PATTERNS = (
    re.compile(r"\*\*Status:\*\*\s*(.+?)(?:\n|$)"),
    re.compile(r"\*\*Status:\s*(.+?)\*\*", re.DOTALL),
    re.compile(r"\*\*Status\*\*:\s*(.+?)(?:\n|$)"),
    re.compile(r"\*\*Status\*\s*:\s*(.+?)(?:\n|$)"),
)

FAMILY_CONTAINERS = {
    "CBR-R16",
    "CBR-R17",
    "CBR-R18",
    "CBR-R19",
    "RBN-R12",
    "RT-R9",
    "RT-R13",
}

EXTERNAL_THEOREM_PATHS = (
    "docs/research/ab-minimax/ab-minimax-results.md",
    "docs/research/cycle-bounds/cycle-bounds-results.md",
)

DELTA_INVENTORY_COMMITS = (
    ("f8e2309", frozenset({"CC-R7a", "CC-R7b", "CRF-R6a"})),
    ("1cba0f5", frozenset({"CRF-F7.1"})),
    ("06d1497", frozenset({"RBN-R8.6", "RBN-R9.5"})),
)


@dataclass(frozen=True)
class InventoryRow:
    baseline_commit: str
    inventory_key: str
    source_result: str
    normalized_result: str
    source_path: str
    source_anchor: str
    heading_level: str
    record_kind: str
    status_summary: str
    coverage_state: str
    disposition_wave: str
    notes: str


def github_anchor(heading: str) -> str:
    """Return the repository's GitHub-style heading anchor."""
    value = heading.strip().lower()
    value = re.sub(r"[^\w\- ]", "", value)
    return re.sub(r"\s", "-", value)


def normalize_label(source_path: str, source_label: str) -> tuple[str, str]:
    """Normalize locally scoped labels into collision-free inventory labels."""
    if source_path.endswith("constrained-rho-families-results.md") and re.fullmatch(r"C\d+", source_label):
        return f"CRF-{source_label}", f"normalized local {source_label} label"
    if source_path.endswith("constrained-rho-families-emp-results.md") and re.fullmatch(r"E\d+", source_label):
        return f"CRF-{source_label}", f"normalized local {source_label} label"
    if source_path.endswith("closure-gap-results.md") and re.fullmatch(r"R\d+", source_label):
        return f"CG-{source_label}", f"normalized closure-gap {source_label} label"
    if source_path.endswith("abc-layer1-results.md") and re.fullmatch(r"R\d+", source_label):
        return f"L1-{source_label}", f"normalized ABC Layer 1 {source_label} label"
    if source_path.endswith("word-floor-exclusion-emp-results.md") and re.fullmatch(r"E\d+", source_label):
        return f"WFE-{source_label}", f"normalized local {source_label} label"
    return source_label, ""


def section_status(text: str) -> str:
    """Extract the first compact status marker from one result section."""
    for pattern in STATUS_PATTERNS:
        match = pattern.search(text)
        if match:
            return " ".join(match.group(1).split())
    return ""


def disposition_map(workspace: Path) -> dict[str, str]:
    """Return stable label -> disposition wave from every authoritative CSV."""
    result: dict[str, str] = {}
    process_archive = workspace / "archive/process-through-2026-07-27"
    for path in sorted(process_archive.glob("*dispositions.csv")):
        wave = path.stem.removesuffix("-dispositions")
        with path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                label = row["source_result"]
                if label in result:
                    raise ValueError(f"duplicate disposed label {label}: {result[label]}, {wave}")
                result[label] = wave
    return result


def git_text(repo_root: Path, baseline_commit: str, relative_path: str) -> str:
    """Read one UTF-8 file from the frozen baseline rather than the worktree."""
    completed = subprocess.run(
        ["git", "show", f"{baseline_commit}:{relative_path}"],
        cwd=repo_root,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout


def source_paths(repo_root: Path, baseline_commit: str) -> tuple[Path, ...]:
    """Return result sources present in the frozen baseline plus external imports."""
    completed = subprocess.run(
        [
            "git",
            "ls-tree",
            "-r",
            "--name-only",
            baseline_commit,
            "docs/research/integer-admissibility",
        ],
        cwd=repo_root,
        check=True,
        capture_output=True,
        text=True,
    )
    relative_paths = {
        line
        for line in completed.stdout.splitlines()
        if line.endswith("results.md") and not line.endswith("ia-canonical-results.md")
    }
    relative_paths.update(EXTERNAL_THEOREM_PATHS)
    return tuple(repo_root / relative for relative in sorted(relative_paths))


def indexed_codes(repo_root: Path, baseline_commit: str) -> set[str]:
    """Return globally coded labels mentioned by the frozen theorem index."""
    text = git_text(repo_root, baseline_commit, "docs/research/theory-result-index.md")
    return set(ANY_CODE_RE.findall(text))


def is_empirical_code(source_label: str) -> bool:
    """Return whether a coded heading is an empirical-result label."""
    return bool(re.fullmatch(r"E\d+", source_label) or re.search(r"-(?:E|ER)\d+", source_label))


def section_end(headings: list[re.Match[str]], index: int, text_length: int) -> int:
    """Return the next heading boundary at the same or higher level."""
    level = len(headings[index].group(1))
    for later in headings[index + 1 :]:
        if len(later.group(1)) <= level:
            return later.start()
    return text_length


def container_statuses(
    *,
    text: str,
    headings: list[re.Match[str]],
    source_path: str,
) -> dict[str, str]:
    """Return family-container status text for child-result inheritance."""
    result: dict[str, str] = {}
    for index, heading_match in enumerate(headings):
        code_match = CODE_RE.match(heading_match.group(2))
        if not code_match:
            continue
        normalized, _ = normalize_label(source_path, code_match.group(1))
        if normalized not in FAMILY_CONTAINERS:
            continue
        end = section_end(headings, index, len(text))
        result[normalized] = section_status(text[heading_match.end() : end])
    return result


def inherited_status(
    *,
    normalized: str,
    status: str,
    parent_statuses: dict[str, str],
    index_codes: set[str],
) -> str:
    """Fill status from an explicit family parent or theorem-index entry."""
    if status:
        return status
    parent = normalized.rsplit(".", 1)[0] if "." in normalized else ""
    if parent in parent_statuses:
        return f"Inherited from {parent}: {parent_statuses[parent]}"
    if re.fullmatch(r"RBN-R12[a-d]", normalized):
        return f"Inherited from RBN-R12: {parent_statuses.get('RBN-R12', '')}"
    if normalized in index_codes:
        return "Indexed theorem status; exact scope requires disposition audit"
    return ""


def classification(
    *,
    empirical_file: bool,
    normalized: str,
    status: str,
    disposed: dict[str, str],
) -> tuple[str, str, str]:
    """Return record kind, coverage state, and disposition wave."""
    if empirical_file:
        return "empirical_result", "excluded_empirical", ""
    if normalized in FAMILY_CONTAINERS:
        return "family_container", "resolved_container", ""
    if not status:
        return "unparsed_candidate", "needs_review", ""
    wave = disposed.get(normalized, "")
    return "disposition_theorem", ("disposed" if wave else "unresolved"), wave


def extract_rows(
    *,
    repo_root: Path,
    baseline_commit: str,
    disposed: dict[str, str],
    include_deltas: bool = True,
) -> tuple[InventoryRow, ...]:
    """Extract and classify the baseline registry plus named source deltas."""
    rows: list[InventoryRow] = []
    index_codes = indexed_codes(repo_root, baseline_commit)
    for path in source_paths(repo_root, baseline_commit):
        relative = path.relative_to(repo_root).as_posix()
        text = git_text(repo_root, baseline_commit, relative)
        headings = list(HEADING_RE.finditer(text))
        empirical_file = path.name.endswith("-emp-results.md")
        parent_statuses = container_statuses(
            text=text,
            headings=headings,
            source_path=relative,
        )

        for index, heading_match in enumerate(headings):
            heading = heading_match.group(2)
            code_match = CODE_RE.match(heading)
            if not code_match:
                continue
            source_label = code_match.group(1)
            if empirical_file and not is_empirical_code(source_label):
                continue
            normalized, normalization_note = normalize_label(relative, source_label)
            end = section_end(headings, index, len(text))
            status = section_status(text[heading_match.end() : end])
            status = inherited_status(
                normalized=normalized,
                status=status,
                parent_statuses=parent_statuses,
                index_codes=index_codes,
            )
            kind, coverage, wave = classification(
                empirical_file=empirical_file,
                normalized=normalized,
                status=status,
                disposed=disposed,
            )

            inventory_key = f"{relative}::{source_label}"
            rows.append(
                InventoryRow(
                    baseline_commit=baseline_commit,
                    inventory_key=inventory_key,
                    source_result=source_label,
                    normalized_result=normalized,
                    source_path=relative,
                    source_anchor=github_anchor(heading),
                    heading_level=str(len(heading_match.group(1))),
                    record_kind=kind,
                    status_summary=status,
                    coverage_state=coverage,
                    disposition_wave=wave,
                    notes=normalization_note,
                )
            )

    if include_deltas:
        for delta_commit, delta_labels in DELTA_INVENTORY_COMMITS:
            delta_rows = extract_rows(
                repo_root=repo_root,
                baseline_commit=delta_commit,
                disposed=disposed,
                include_deltas=False,
            )
            selected = [row for row in delta_rows if row.normalized_result in delta_labels]
            found = {row.normalized_result for row in selected}
            if found != delta_labels:
                raise ValueError(
                    f"delta inventory mismatch at {delta_commit}: "
                    f"expected {sorted(delta_labels)}, found {sorted(found)}"
                )
            rows.extend(selected)

    keys = [row.inventory_key for row in rows]
    if len(keys) != len(set(keys)):
        duplicates = sorted(key for key, count in Counter(keys).items() if count > 1)
        raise ValueError(f"duplicate inventory keys: {duplicates}")
    return tuple(sorted(rows, key=lambda row: (row.normalized_result, row.source_path)))


def write_csv(path: Path, rows: tuple[InventoryRow, ...]) -> None:
    """Write the authoritative inventory CSV."""
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)


def render_report(rows: tuple[InventoryRow, ...], baseline_commit: str) -> str:
    """Render the inventory and disposition coverage summary."""
    kinds = Counter(row.record_kind for row in rows)
    states = Counter(row.coverage_state for row in rows)
    unresolved = [row for row in rows if row.coverage_state == "unresolved"]
    review = [row for row in rows if row.coverage_state == "needs_review"]
    review_summary = (
        f"The `{states['needs_review']}` unparsed coded candidates must be classified before final equality can pass."
        if review
        else "There are no unparsed coded candidates at this baseline."
    )
    complete = not unresolved and not review
    status = (
        "Status: frozen baseline plus named source delta; theoretical disposition coverage complete"
        if complete
        else "Status: frozen baseline plus named source delta; canonical disposition coverage incomplete"
    )
    next_wave = (
        [
            "Frozen-baseline theoretical coverage is complete through Wave 29.",
            "The named low-rank delta is reconciled as CRF-F7.1, RBN-R8.6,",
            "and RBN-R9.5; no known post-baseline theorem delta remains before",
            "family clustering.",
            "The original population remains frozen at the baseline commit;",
            "post-baseline additions enter only through an explicit named delta.",
        ]
        if complete
        else [
            "ABC Layer 2 run-skeleton machinery is audited through Wave 28.",
            "The endpoint-root results L2-R26--L2-R33 are the remaining",
            "theoretical disposition population.",
            "The original population remains frozen at the baseline commit;",
            "post-baseline additions enter only through an explicit named delta.",
        ]
    )
    lines = [
        "# IA Stable-Result Inventory And Coverage",
        "",
        "Date: 2026-07-23",
        "",
        status,
        "",
        f"Survey baseline commit: `{baseline_commit}`.",
        "",
        "Named source deltas: `f8e2309` (CC-R7a, CC-R7b, and CRF-R6a),",
        "`1cba0f5` (CRF-F7.1), and `06d1497` (RBN-R8.6 and RBN-R9.5).",
        "",
        "This report is generated from",
        "[`stable-result-inventory.csv`](./stable-result-inventory.csv) by",
        "`tools/build_ia_stable_result_inventory.py`. The inventory covers every",
        "coded heading in the IA theorem and empirical results files plus the AB",
        "minimax and cycle-bounds theorem foundations imported by IA.",
        "",
        "## Classification",
        "",
        "| Record kind | Count |",
        "|---|---:|",
    ]
    for kind in sorted(kinds):
        lines.append(f"| `{kind}` | {kinds[kind]} |")
    lines.extend(["", "## Coverage", "", "| Coverage state | Count |", "|---|---:|"])
    for state in sorted(states):
        lines.append(f"| `{state}` | {states[state]} |")
    lines.extend(
        [
            "",
            f"Disposition-bearing coverage is `{states['disposed']}` disposed and",
            f"`{states['unresolved']}` unresolved.",
            "",
            review_summary,
            "",
            "Family containers, empirical-result labels, and conjectures are excluded",
            "from the verified-result disposition equality. A mixed heading is counted",
            "only for its proved portion; its conjectural tail must be routed to the",
            "current Direction 05 conjecture dispositions. Local labels are normalized in",
            "the `normalized_result` column without changing their source headings.",
            "",
            "## Next Required Wave",
            "",
            *next_wave,
            "",
            "## Unresolved Disposition-Bearing Labels",
            "",
        ]
    )
    for row in unresolved:
        lines.append(f"- `{row.normalized_result}` — `{row.source_path}`")
    if not unresolved:
        lines.append("None.")
    lines.extend(["", "## Coded Candidates Requiring Classification", ""])
    if review:
        for row in review:
            lines.append(f"- `{row.normalized_result}` — `{row.source_path}` (source heading `{row.source_result}`)")
    else:
        lines.append("None.")
    lines.append("")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-commit", required=True)
    parser.add_argument("--output-csv", type=Path, required=True)
    parser.add_argument("--output-report", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[1]
    workspace = repo_root / "docs/research/integer-admissibility/canonical-results-consolidation"
    disposed = disposition_map(workspace)
    rows = extract_rows(
        repo_root=repo_root,
        baseline_commit=args.baseline_commit,
        disposed=disposed,
    )
    write_csv(args.output_csv, rows)
    args.output_report.write_text(render_report(rows, args.baseline_commit), encoding="utf-8")
    print(args.output_csv)
    print(args.output_report)


if __name__ == "__main__":
    main()
