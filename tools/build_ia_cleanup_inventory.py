#!/usr/bin/env python3
"""Build the non-destructive Phase A IA cleanup inventories."""

from __future__ import annotations

import argparse
import csv
import io
import re
import subprocess
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from pathlib import Path

ARTIFACT_FIELDS = (
    "path",
    "extension",
    "bytes",
    "tracked",
    "worktree_status",
    "document_type",
    "current_status",
    "owner_module",
    "source_canonical_role",
    "inbound_link_count",
    "unique_content_flag",
    "proposed_disposition",
    "approval_required",
    "rationale",
)

RESULT_FIELDS = (
    "record_key",
    "source_result",
    "source_path",
    "baseline_commit",
    "inventory_population",
    "source_status",
    "family_key",
    "canonical_status",
    "canonical_target",
    "canonical_file_exposure",
    "historical_reference",
    "packet06_priority",
    "proposed_reaudit",
    "notes",
)

STATUS_PATTERN = re.compile(r"^\*{0,2}Status:?\*{0,2}\s*(.*)$", re.IGNORECASE)
MARKDOWN_LINK_PATTERN = re.compile(r"\]\(([^)]+)\)")
SOURCE_RESULT_PATTERN = re.compile(
    r"^#{2,3}\s+((?:RE|RT|CTF)-R\d+[a-z]?)(?:\.| —)\s+(.+)$",
    re.MULTILINE,
)

POST_BASELINE_SOURCE_PATHS = (
    "resonant-extension/resonant-extension-results.md",
    "resonant-transfer/resonant-transfer-results.md",
    "cap-tower-first-return/cap-tower-first-return-results.md",
)

CURRENT_PATHS = {
    "README.md",
    "integer-admissibility-directions.md",
    "ia-current-debt-matrix.md",
    "directions/ia-directions-05.md",
    "state-packets/ia-state-packet-06.md",
    "state-packets/ia-state-provenance-06.md",
    "state-packets/README.md",
    "ia-canonical-results.md",
    "ia-canonical-historical-results.md",
    "ia-canonical-results-provenance.md",
    "ia-canonical-symbol-glossary.md",
    "ia-workspace-cleanup-and-canonicalization-todo.md",
}

PACKET06_PRIORITY = {"CBR-R1", "CBR-C2", "CRF-R23", "CRF-R30", "SP-R13"}

CANONICAL_DURABLE_PATHS = {
    "canonical-results-consolidation/README.md",
    "canonical-results-consolidation/canonical-child-topology.csv",
    "canonical-results-consolidation/canonical-family-dag-and-topology.md",
    "canonical-results-consolidation/canonical-family-dependencies.csv",
    "canonical-results-consolidation/canonical-family-topology.csv",
    "canonical-results-consolidation/canonical-live-numbering.csv",
    "canonical-results-consolidation/canonical-live-symbol-coverage.csv",
    "canonical-results-consolidation/canonical-live-symbol-coverage.md",
    "canonical-results-consolidation/canonical-historical-classification.csv",
    "canonical-results-consolidation/canonical-historical-classification.md",
    "canonical-results-consolidation/canonical-historical-symbol-translation.csv",
    "canonical-results-consolidation/canonical-historical-symbol-translation.md",
    "canonical-results-consolidation/canonical-provenance-crosswalk.md",
    "canonical-results-consolidation/iah-family-register.md",
    "canonical-results-consolidation/stable-result-inventory-report.md",
    "canonical-results-consolidation/stable-result-inventory.csv",
    "ia-historical-result-reference.md",
    "integer-supply-attrition-survey.md",
}

SOURCE_WORKSPACE_PREFIXES = {
    "ab-mechanical-obstruction-proof",
    "abc",
    "central-bridge",
    "constrained-rho-families",
    "manuscript",
    "manuscript-v2",
    "prime-local-coordination",
    "reciprocal-band-norm",
    "resonant-extension",
    "selector-phase",
    "wall-unification",
    "word-floor-exclusion",
}

EXPLICIT_ARCHIVE_CANDIDATES = {
    "cap-tower-first-return/cap-tower-first-return-symbol-audit.md",
    "ia-canonical-results-consolidation-todo.md",
    "resonant-transfer/resonant-transfer-compute-todo.md",
    "resonant-transfer/resonant-transfer-data-plan.md",
    "terminology-cleanup.md",
    "wall-unification/wall-unification-todo.md",
}


@dataclass(frozen=True)
class ArtifactRow:
    path: str
    extension: str
    bytes: int
    tracked: str
    worktree_status: str
    document_type: str
    current_status: str
    owner_module: str
    source_canonical_role: str
    inbound_link_count: int
    unique_content_flag: str
    proposed_disposition: str
    approval_required: str
    rationale: str


@dataclass(frozen=True)
class ResultRow:
    record_key: str
    source_result: str
    source_path: str
    baseline_commit: str
    inventory_population: str
    source_status: str
    family_key: str
    canonical_status: str
    canonical_target: str
    canonical_file_exposure: str
    historical_reference: str
    packet06_priority: str
    proposed_reaudit: str
    notes: str


def run_git(repo_root: Path, *args: str) -> str:
    """Run a read-only git command and return decoded output."""
    completed = subprocess.run(
        ("git", *args),
        cwd=repo_root,
        check=True,
        capture_output=True,
    )
    return completed.stdout.decode("utf-8", errors="surrogateescape")


def csv_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV file as dictionaries."""
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def render_csv(rows: list[object], fields: tuple[str, ...]) -> str:
    """Render dataclass rows as deterministic CSV."""
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(asdict(row) for row in rows)
    return output.getvalue()


def git_path_set(repo_root: Path, *args: str) -> set[str]:
    """Return a NUL-delimited git path result as a set."""
    raw = subprocess.run(
        ("git", *args),
        cwd=repo_root,
        check=True,
        capture_output=True,
    ).stdout
    return {item.decode("utf-8", errors="surrogateescape") for item in raw.split(b"\0") if item}


def git_status_map(repo_root: Path, scope: str) -> dict[str, str]:
    """Return short worktree status by repository-relative path."""
    raw = subprocess.run(
        (
            "git",
            "status",
            "--porcelain=v1",
            "-z",
            "--ignored",
            "--untracked-files=all",
            "--",
            scope,
        ),
        cwd=repo_root,
        check=True,
        capture_output=True,
    ).stdout
    records = [record for record in raw.split(b"\0") if record]
    statuses: dict[str, str] = {}
    index = 0
    while index < len(records):
        record = records[index].decode("utf-8", errors="surrogateescape")
        status = record[:2]
        path = record[3:]
        statuses[path] = status
        if "R" in status or "C" in status:
            index += 1
        index += 1
    return statuses


def document_status(path: Path) -> str:
    """Extract the first explicit status line from a text document."""
    if path.suffix.lower() not in {".md", ".txt"}:
        return ""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()[:45]
    except UnicodeDecodeError:
        return ""
    for line in lines:
        match = STATUS_PATTERN.match(line.strip())
        if match:
            return match.group(1).strip()
    return ""


def document_type(relative: Path) -> str:
    """Classify an IA artifact by filename and location."""
    name = relative.name.lower()
    suffix = relative.suffix.lower()
    rules = (
        (name == ".ds_store" or "__pycache__" in relative.parts or name.endswith(".pyc"), "system-generated"),
        (name == "readme.md", "navigation"),
        ("emp-results" in name, "empirical-results"),
        ("results" in name and name.endswith(".md"), "results"),
        ("proof" in name and name.endswith(".md"), "proof"),
        ("work" in name and name.endswith(".md"), "work-ledger"),
        ("todo" in name or "plan" in name, "todo-plan"),
        ("direction" in name, "directions"),
        ("state-packet" in name, "state-packet"),
        ("provenance" in name or "crosswalk" in name, "provenance"),
        ("snapshot" in relative.parts or "snapshots" in relative.parts, "snapshot"),
        (suffix in {".csv", ".json", ".jsonl"}, "structured-data"),
        (suffix == ".pdf", "generated-pdf"),
        (suffix == ".txt" or "prompt" in relative.parts, "prompt-or-return"),
    )
    return next((value for matches, value in rules if matches), "research-document")


def structural_disposition(
    rel: str,
    kind: str,
) -> tuple[str, str, str, str, str] | None:
    """Classify path-governed artifacts before content heuristics."""
    if kind == "system-generated":
        return (
            "local-generated",
            "generated-local",
            "remove-candidate",
            "yes",
            "Ignored system output; removal remains approval-gated.",
        )
    if rel in CURRENT_PATHS or rel.startswith("cleanup-canonicalization/"):
        return (
            "governing-current",
            "authoritative",
            "keep-live",
            "no",
            "Current direction, state, canonical, navigation, or cleanup authority.",
        )
    if rel.startswith("archive/") or "/archive/" in rel:
        return (
            "existing-archive",
            "provenance",
            "keep-archive",
            "no",
            "Already routed to the IA archive.",
        )
    if rel.startswith("directions/"):
        return (
            "frozen-direction-epoch",
            "provenance",
            "keep-source",
            "no",
            "Sequential direction epochs remain frozen at stable paths.",
        )
    if rel in CANONICAL_DURABLE_PATHS:
        return (
            "canonicalization-authority",
            "authoritative",
            "keep-source",
            "no",
            "Durable topology, numbering, coverage, inventory, or provenance authority.",
        )
    if rel.startswith("canonical-results-consolidation/family-drafts/"):
        return (
            "canonical-build-input",
            "source-provenance",
            "keep-source",
            "no",
            "Deterministic proof-equivalent inputs for the integrated canonical results file.",
        )
    if rel in EXPLICIT_ARCHIVE_CANDIDATES or rel.startswith("prompts/"):
        return (
            "completed-or-superseded-process",
            "provenance",
            "archive-candidate",
            "yes",
            "Completed audit, superseded plan, or inactive root prompt retained for archival provenance.",
        )
    return None


def state_packet_disposition(rel: str) -> tuple[str, str, str, str, str] | None:
    """Classify non-current state-packet artifacts."""
    if not rel.startswith("state-packets/"):
        return None
    if any(
        marker in rel
        for marker in (
            "packet-05",
            "provenance-05",
            "repair-todo",
            "context-audit",
            "compactness-review",
            "broad-results-survey",
        )
    ):
        return (
            "state-process-provenance",
            "provenance",
            "archive-candidate",
            "yes",
            "Abandoned packet generation or completed Packet 06 audit record.",
        )
    if "packet-0" in rel or "provenance-0" in rel or "result-state-packet" in rel:
        return (
            "frozen-state-predecessor",
            "provenance",
            "archive-candidate",
            "yes",
            "Frozen predecessor retained for state genealogy.",
        )
    return None


def resolve_inbound_links(ia_root: Path, paths: list[Path]) -> Counter[str]:
    """Count Markdown links that resolve to files inside the IA workspace."""
    counts: Counter[str] = Counter()
    for source in paths:
        if source.suffix.lower() != ".md":
            continue
        text = source.read_text(encoding="utf-8")
        for raw_target in MARKDOWN_LINK_PATTERN.findall(text):
            target = raw_target.strip().strip("<>")
            if not target or "://" in target or target.startswith(("mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            resolved = (source.parent / target).resolve()
            try:
                relative = resolved.relative_to(ia_root.resolve()).as_posix()
            except ValueError:
                continue
            if resolved.is_file():
                counts[relative] += 1
    return counts


def artifact_disposition(
    relative: Path,
    kind: str,
    status: str,
) -> tuple[str, str, str, str, str]:
    """Return role, uniqueness flag, disposition, approval, and rationale."""
    rel = relative.as_posix()
    lowered_status = status.lower()
    path_disposition = structural_disposition(rel, kind) or state_packet_disposition(rel)
    if path_disposition:
        return path_disposition
    if rel.startswith("canonical-results-consolidation/"):
        return (
            "canonicalization-process",
            "review-required",
            "archive-candidate",
            "yes",
            "Process artifact; retain until final canonical integration validates.",
        )
    if rel.startswith(("cap-tower-first-return/", "resonant-transfer/")) and kind in {
        "navigation",
        "results",
        "empirical-results",
        "work-ledger",
    }:
        return (
            "direction05-active-module",
            "source-provenance",
            "keep-live",
            "no",
            "Active CTF/RT theorem or ledger surface under Direction 05.",
        )
    if rel.startswith(("cap-tower-first-return/", "resonant-transfer/")):
        return (
            "direction05-module-provenance",
            "provenance",
            "keep-source",
            "no",
            "Prompt, snapshot, or supporting provenance for an active Direction 05 module.",
        )
    if kind in {"results", "proof", "empirical-results"}:
        return (
            "source-theorem-library",
            "source-provenance",
            "keep-source",
            "no",
            "Potential canonical source; preserve stable addressability.",
        )
    if kind == "work-ledger":
        return (
            "source-work-provenance",
            "provenance",
            "keep-source",
            "no",
            "Append-only research provenance; status/navigation review may still be needed.",
        )
    if kind == "generated-pdf":
        return (
            "generated-artifact",
            "review-required",
            "review",
            "yes",
            "Generated-looking artifact requires tracked/reproducibility review.",
        )
    if kind == "todo-plan" and any(marker in lowered_status for marker in ("complete", "superseded", "frozen")):
        return (
            "completed-process",
            "provenance",
            "archive-candidate",
            "yes",
            "Completed or superseded process tracker.",
        )
    if relative.parts[0] in SOURCE_WORKSPACE_PREFIXES:
        role = (
            "frozen-source-workspace"
            if relative.parts[0]
            in {
                "ab-mechanical-obstruction-proof",
                "abc",
                "manuscript",
                "selector-phase",
                "word-floor-exclusion",
            }
            else "retained-source-workspace"
        )
        return (
            role,
            "source-provenance",
            "keep-source",
            "no",
            "Retained theorem, proof-development, manuscript, snapshot, or module provenance.",
        )
    if rel.startswith("snapshots/"):
        return (
            "strategy-snapshot",
            "provenance",
            "keep-source",
            "no",
            "Dated strategy snapshot retained at its stable source path.",
        )
    return (
        "unclassified-research",
        "review-required",
        "review",
        "no",
        "Requires content and navigation review before disposition.",
    )


def build_artifact_rows(repo_root: Path, ia_root: Path) -> list[ArtifactRow]:
    """Inventory every file currently present in the IA workspace."""
    repo_prefix = ia_root.relative_to(repo_root).as_posix()
    paths = sorted(path for path in ia_root.rglob("*") if path.is_file())
    tracked = git_path_set(repo_root, "ls-files", "-z", "--", repo_prefix)
    statuses = git_status_map(repo_root, repo_prefix)
    inbound = resolve_inbound_links(ia_root, paths)
    rows: list[ArtifactRow] = []
    for path in paths:
        repo_relative = path.relative_to(repo_root).as_posix()
        relative = path.relative_to(ia_root)
        kind = document_type(relative)
        status = document_status(path)
        role, unique, disposition, approval, rationale = artifact_disposition(
            relative,
            kind,
            status,
        )
        owner = relative.parts[0] if len(relative.parts) > 1 else "ia-root"
        rows.append(
            ArtifactRow(
                path=relative.as_posix(),
                extension=path.suffix.lower(),
                bytes=path.stat().st_size,
                tracked="yes" if repo_relative in tracked else "no",
                worktree_status=statuses.get(repo_relative, ""),
                document_type=kind,
                current_status=status,
                owner_module=owner,
                source_canonical_role=role,
                inbound_link_count=inbound[relative.as_posix()],
                unique_content_flag=unique,
                proposed_disposition=disposition,
                approval_required=approval,
                rationale=rationale,
            )
        )
    return rows


def historical_reference_entries(path: Path, repo_root: Path) -> dict[str, str]:
    """Extract source codes and source paths from the historical-reference table."""
    entries: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^\|\s*([A-Z][A-Z0-9.-]*)\s*\|", line)
        if match and match.group(1) != "Source":
            source_link = re.findall(r"\]\(([^)#]+)", line)
            source_path = ""
            if source_link:
                resolved = (path.parent / source_link[-1]).resolve()
                try:
                    source_path = resolved.relative_to(repo_root.resolve()).as_posix()
                except ValueError:
                    source_path = source_link[-1]
            entries[match.group(1)] = source_path
    return entries


def stable_result_rows(
    stable: list[dict[str, str]],
    children: dict[str, dict[str, str]],
    numbering: dict[str, dict[str, str]],
    historical: dict[str, str],
    canonical_text: str,
) -> list[ResultRow]:
    """Enrich the frozen stable inventory with topology and numbering."""
    rows: list[ResultRow] = []
    for source in stable:
        code = source["source_result"]
        child = children.get(code, {})
        numbered = numbering.get(code, {})
        canonical_target = numbered.get("canonical_code", child.get("role_target", ""))
        canonical_status = child.get("canonical_status", "")
        if numbered:
            population = "62-live-numbered"
        elif canonical_status == "historical":
            population = "47-IAH"
        elif code in historical:
            population = "13-source-historical"
        else:
            population = "stable-inventory-other"
        exposed = "not-applicable"
        if canonical_target.startswith("IA-R"):
            exposed = "yes" if canonical_target in canonical_text else "no"
        rows.append(
            ResultRow(
                record_key=source["inventory_key"],
                source_result=code,
                source_path=source["source_path"],
                baseline_commit=source["baseline_commit"],
                inventory_population=population,
                source_status=source["status_summary"],
                family_key=child.get("family_key", ""),
                canonical_status=canonical_status,
                canonical_target=canonical_target,
                canonical_file_exposure=exposed,
                historical_reference="yes" if code in historical else "no",
                packet06_priority="yes" if code in PACKET06_PRIORITY else "no",
                proposed_reaudit=(
                    "priority"
                    if code in PACKET06_PRIORITY
                    else "yes"
                    if canonical_status == "historical" or code in historical
                    else "no"
                ),
                notes=source["notes"],
            )
        )
    return rows


def append_missing_child_rows(
    rows: list[ResultRow],
    children: dict[str, dict[str, str]],
    historical: dict[str, str],
    baseline_commit: str,
) -> None:
    """Add topology labels omitted from the frozen stable inventory."""
    present_codes = {row.source_result for row in rows}
    for code, child in sorted(children.items()):
        if code in present_codes:
            continue
        population = "47-IAH" if child["canonical_status"] == "historical" else "62-live-numbered"
        rows.append(
            ResultRow(
                record_key=f"canonical-child-topology::{code}",
                source_result=code,
                source_path="",
                baseline_commit=baseline_commit,
                inventory_population=population,
                source_status="See governing source; absent from frozen stable inventory",
                family_key=child["family_key"],
                canonical_status=child["canonical_status"],
                canonical_target=child["role_target"],
                canonical_file_exposure="not-applicable",
                historical_reference="yes" if code in historical else "no",
                packet06_priority="yes" if code in PACKET06_PRIORITY else "no",
                proposed_reaudit="yes" if child["canonical_status"] == "historical" else "no",
                notes="Topology-only delta: source label omitted from stable-result-inventory.csv.",
            )
        )


def append_missing_historical_rows(
    rows: list[ResultRow],
    historical: dict[str, str],
    baseline_commit: str,
) -> None:
    """Add historical-reference labels omitted from the stable inventory."""
    present_codes = {row.source_result for row in rows}
    for code, source_path in sorted(historical.items()):
        if code in present_codes:
            continue
        rows.append(
            ResultRow(
                record_key=f"historical-reference::{code}",
                source_result=code,
                source_path=source_path,
                baseline_commit=baseline_commit,
                inventory_population="13-source-historical",
                source_status="See historical reference and governing source",
                family_key="source-level-historical",
                canonical_status="historical",
                canonical_target="",
                canonical_file_exposure="not-applicable",
                historical_reference="yes",
                packet06_priority="yes" if code in PACKET06_PRIORITY else "no",
                proposed_reaudit="priority" if code in PACKET06_PRIORITY else "yes",
                notes="Historical-reference delta: source label omitted from stable-result-inventory.csv.",
            )
        )


def append_post_baseline_source_rows(
    rows: list[ResultRow],
    repo_root: Path,
    ia_root: Path,
    baseline_commit: str,
) -> None:
    """Add named RE, RT, and CTF results absent from the frozen inventory."""
    present_codes = {row.source_result for row in rows}
    for relative_path in POST_BASELINE_SOURCE_PATHS:
        path = ia_root / relative_path
        for code, title in SOURCE_RESULT_PATTERN.findall(path.read_text(encoding="utf-8")):
            if code in present_codes:
                continue
            family = code.partition("-")[0]
            rows.append(
                ResultRow(
                    record_key=f"{path.relative_to(repo_root).as_posix()}::{code}",
                    source_result=code,
                    source_path=path.relative_to(repo_root).as_posix(),
                    baseline_commit=baseline_commit,
                    inventory_population="post-baseline-source-delta",
                    source_status="See exact status and scope in governing source result",
                    family_key=family,
                    canonical_status="post-canonical-source",
                    canonical_target="",
                    canonical_file_exposure="not-applicable",
                    historical_reference="no",
                    packet06_priority="yes" if family == "CTF" else "no",
                    proposed_reaudit="delta-integration",
                    notes=title.strip(),
                )
            )
            present_codes.add(code)


def apply_phase_c_classification(
    rows: list[ResultRow],
    classification: dict[str, dict[str, str]],
    canonical_historical_text: str,
) -> list[ResultRow]:
    """Overlay the current Phase C treatment and Phase D formalism disposition."""
    updated: list[ResultRow] = []
    for row in rows:
        phase_c = classification.get(row.source_result)
        if phase_c is None:
            updated.append(row)
            continue
        treatment = phase_c["canonical_treatment"]
        exposed = "yes" if f"## {row.source_result} —" in canonical_historical_text else "no"
        note = f"Phase C/D: {phase_c['current_role']}; {treatment}; {phase_c['formalism_relation']}."
        updated.append(
            replace(
                row,
                family_key=phase_c["provenance_family"],
                canonical_status=phase_c["mathematical_status"],
                canonical_target=phase_c["canonical_code"],
                canonical_file_exposure=exposed,
                proposed_reaudit="complete",
                notes=f"{row.notes} {note}".strip(),
            )
        )
    return updated


def build_result_rows(repo_root: Path, ia_root: Path, baseline_commit: str) -> list[ResultRow]:
    """Join the frozen inventory, canonical maps, and named source deltas."""
    workspace = ia_root / "canonical-results-consolidation"
    stable = csv_rows(workspace / "stable-result-inventory.csv")
    children = {row["source_result"]: row for row in csv_rows(workspace / "canonical-child-topology.csv")}
    numbering = {row["source_result"]: row for row in csv_rows(workspace / "canonical-live-numbering.csv")}
    historical = historical_reference_entries(
        ia_root / "ia-historical-result-reference.md",
        repo_root,
    )
    classification = {
        row["source_result"]: row for row in csv_rows(workspace / "canonical-historical-classification.csv")
    }
    canonical_text = (ia_root / "ia-canonical-results.md").read_text(encoding="utf-8")
    canonical_historical_text = (ia_root / "ia-canonical-historical-results.md").read_text(encoding="utf-8")
    rows = stable_result_rows(stable, children, numbering, historical, canonical_text)
    append_missing_child_rows(rows, children, historical, baseline_commit)
    append_missing_historical_rows(rows, historical, baseline_commit)
    append_post_baseline_source_rows(rows, repo_root, ia_root, baseline_commit)
    rows = apply_phase_c_classification(
        rows,
        classification,
        canonical_historical_text,
    )
    return sorted(rows, key=lambda row: (row.inventory_population, row.source_result, row.record_key))


def baseline_markdown(
    branch: str,
    commit: str,
    status_lines: list[str],
    artifacts: list[ArtifactRow],
    results: list[ResultRow],
) -> str:
    """Render the Phase A baseline and non-blocking delta policy."""
    artifact_counts = Counter(row.proposed_disposition for row in artifacts)
    result_counts = Counter(row.inventory_population for row in results)
    lines = [
        "# IA Cleanup Phase A Baseline",
        "",
        "Added 2026-07-27.",
        "",
        "Status: generated non-destructive inventory baseline",
        "",
        f"- Branch: `{branch}`",
        f"- Starting commit: `{commit}`",
        f"- IA artifacts present: `{len(artifacts)}`",
        f"- Result-delta rows: `{len(results)}`",
        "",
        "## Non-Blocking Research Policy",
        "",
        "Direction 05 RT/CTF research may continue while cleanup proceeds. This",
        "baseline freezes only the inventory comparison point. New or modified",
        "theorems are recorded as named deltas before canonical integration;",
        "they do not block current work ledgers, proof audits, or result-file",
        "updates.",
        "",
        "Cleanup must not rewrite or relocate a file modified outside this",
        "initiative. A later inventory regeneration is expected before any move.",
        "",
        "## Inventory Worktree Snapshot",
        "",
    ]
    lines.extend(f"- `{line}`" for line in status_lines)
    lines.extend(
        [
            "",
            "## Artifact Disposition Counts",
            "",
            "| Proposed disposition | Count |",
            "|---|---:|",
        ]
    )
    lines.extend(f"| `{key}` | {artifact_counts[key]} |" for key in sorted(artifact_counts))
    lines.extend(
        [
            "",
            "## Result Population Counts",
            "",
            "| Population | Count |",
            "|---|---:|",
        ]
    )
    lines.extend(f"| `{key}` | {result_counts[key]} |" for key in sorted(result_counts))
    lines.extend(
        [
            "",
            "## Generated Authorities",
            "",
            "- `ia-artifact-inventory.csv`: file-level classification.",
            "- `ia-result-delta-inventory.csv`: result-level join.",
            "- `phase-a-proposed-manifest.md`: approval-gated candidate groups.",
            "",
        ]
    )
    return "\n".join(lines)


def manifest_markdown(artifacts: list[ArtifactRow]) -> str:
    """Render a review manifest without authorizing any move or deletion."""
    grouped: dict[str, list[ArtifactRow]] = defaultdict(list)
    for row in artifacts:
        grouped[row.proposed_disposition].append(row)
    lines = [
        "# IA Cleanup Phase A Proposed Manifest",
        "",
        "Added 2026-07-27.",
        "",
        "Status: proposed classifications only; no move or deletion authorized",
        "",
        "Every classification is regenerated from the current filesystem and",
        "must be rechecked after ongoing RT/CTF work and before execution.",
        "",
    ]
    for disposition in (
        "keep-live",
        "keep-source",
        "keep-archive",
        "archive-candidate",
        "remove-candidate",
        "review",
    ):
        members = grouped.get(disposition, [])
        lines.extend(
            [
                f"## {disposition}",
                "",
                f"Count: `{len(members)}`",
                "",
            ]
        )
        if disposition in {"archive-candidate", "remove-candidate"}:
            for row in members:
                lines.append(f"- `{row.path}` — {row.rationale}")
        else:
            by_role = Counter(row.source_canonical_role for row in members)
            lines.extend(f"- `{role}`: {by_role[role]}" for role in sorted(by_role))
        lines.append("")
    lines.extend(
        [
            "## Execution Gate",
            "",
            "Before acting on this manifest:",
            "",
            "1. regenerate it from the latest worktree;",
            "2. review every inbound link and unique-content flag;",
            "3. complete the canonical integration dependency for the target;",
            "4. repair successor/archive navigation; and",
            "5. obtain explicit user approval for every move or removal batch.",
            "",
        ]
    )
    return "\n".join(lines)


def default_paths(repo_root: Path) -> dict[str, Path]:
    """Return repository-default Phase A paths."""
    ia_root = repo_root / "docs" / "research" / "integer-admissibility"
    output = ia_root / "cleanup-canonicalization"
    return {"ia_root": ia_root, "output": output}


def write_outputs(repo_root: Path, output: Path) -> tuple[int, int]:
    """Build and write all Phase A inventory outputs."""
    ia_root = repo_root / "docs" / "research" / "integer-admissibility"
    output.mkdir(parents=True, exist_ok=True)
    commit = run_git(repo_root, "rev-parse", "HEAD").strip()
    branch = run_git(repo_root, "branch", "--show-current").strip()
    status_lines = run_git(repo_root, "status", "--short").splitlines()
    artifacts = build_artifact_rows(repo_root, ia_root)
    results = build_result_rows(repo_root, ia_root, commit)
    (output / "ia-artifact-inventory.csv").write_text(
        render_csv(artifacts, ARTIFACT_FIELDS),
        encoding="utf-8",
    )
    (output / "ia-result-delta-inventory.csv").write_text(
        render_csv(results, RESULT_FIELDS),
        encoding="utf-8",
    )
    (output / "phase-a-baseline.md").write_text(
        baseline_markdown(branch, commit, status_lines, artifacts, results),
        encoding="utf-8",
    )
    (output / "phase-a-proposed-manifest.md").write_text(
        manifest_markdown(artifacts),
        encoding="utf-8",
    )
    return len(artifacts), len(results)


def main() -> int:
    """Write the current non-destructive Phase A inventory."""
    repo_root = Path(__file__).resolve().parents[1]
    defaults = default_paths(repo_root)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=defaults["output"])
    args = parser.parse_args()
    artifacts, results = write_outputs(repo_root, args.output)
    print(f"wrote {args.output} ({artifacts} artifacts; {results} result rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
