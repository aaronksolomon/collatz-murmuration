#!/usr/bin/env python3
"""Build the Phase C multi-axis IA historical-result classification."""

from __future__ import annotations

import argparse
import csv
import io
import re
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

try:
    from tools.ia_layout import ROOT as LAYOUT_ROOT
    from tools.ia_layout import relocate_markdown, resolve_path
except ModuleNotFoundError:  # Direct execution from tools/.
    from ia_layout import ROOT as LAYOUT_ROOT
    from ia_layout import relocate_markdown, resolve_path

FIELDS = (
    "source_result",
    "inventory_population",
    "provenance_family",
    "family_treatment",
    "mathematical_status",
    "current_role",
    "canonical_treatment",
    "formalism_relation",
    "canonical_code",
    "source_path",
    "source_anchor",
    "exact_scope",
    "weakest_refuted_implication",
    "classification_reason",
)

PRIORITY_CODES = {"CBR-R1", "CBR-C2", "CRF-R23", "CRF-R30", "SP-R13"}

LINK_PATTERN = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)$")

ROLE_OVERRIDES = {
    "CBR-R1": "negative boundary",
    "CBR-C2": "negative boundary",
    "CRF-R23": "closed mechanism",
    "CRF-R30": "negative boundary",
    "SP-R13": "reusable interface",
    "SP-R29": "diagnostic only",
    "CC-R9": "diagnostic only",
    "CC-R10": "closed mechanism",
    "CRF-C1": "diagnostic only",
    "CRF-C2": "diagnostic only",
    "CBR-C1": "diagnostic only",
    "ML-R7": "provenance only",
    "ML-R8": "provenance only",
    "SP-R10": "diagnostic only",
    "SP-R23": "closed mechanism",
    "L0.4": "provenance only",
    "L2-R5": "provenance only",
    "L2-R16": "provenance only",
    "L2-R18": "provenance only",
    "L2-R26": "diagnostic only",
}

TREATMENT_OVERRIDES = {
    **{code: "full canonical statement" for code in PRIORITY_CODES},
    "L0.4": "archive-only provenance",
    "L2-R5": "archive-only provenance",
    "L2-R16": "archive-only provenance",
    "L2-R18": "archive-only provenance",
}

FORMALISM_OVERRIDES = {
    "CBR-R1": "retained source-form companion",
    "CBR-C2": "retained source-form companion",
    "CRF-R23": "retained source-form companion",
    "CRF-R30": "no lossless translation",
    "SP-R13": "retained source-form companion",
    "ML-R7": "no lossless translation",
    "ML-R8": "no lossless translation",
    "CC-R9": "no lossless translation",
    "CC-R10": "no lossless translation",
    "L0.4": "not applicable",
    "L2-R5": "not applicable",
    "L2-R16": "not applicable",
    "L2-R18": "not applicable",
}

STATUS_OVERRIDES = {
    "CBR-R1": "Falsified (counterfamily proved)",
    "CBR-C2": "Falsified (computer-assisted proved certificate)",
    "L0.4": "Provenance only (no independent theorem)",
    "L2-R26": "Mixed (block counts proved; remaining interface conjectural)",
}

REFUTATION_BOUNDARIES = {
    "CBR-R1": (
        "Nonzero legal bridge does not imply either proposed absolute "
        "loss-versus-complexity lower bound; admissible-only and "
        "high-complexity restrictions are not refuted."
    ),
    "CBR-C2": (
        "Legal low height with positive rational repayment does not imply "
        "the proposed strict span-pin budget inequality on the declared "
        "deterministic population; integer-admissible-only variants are not refuted."
    ),
    "CRF-R23": (
        "Direct backward evaluation by the displayed recurrence cannot keep "
        "a fixed ternary working depth as the remaining block count grows; "
        "other representations are not ruled out."
    ),
    "CRF-R30": (
        "Neighboring ordered standard pairs cannot simultaneously satisfy "
        "the two CRF-R29 favorable-node inequalities; other grammars and "
        "obstructions are not ruled out."
    ),
    "CC-R10": (
        "No mathematical claim is refuted; this effective bound is closed "
        "for current IA use because a stronger explicit positive-D bound is available."
    ),
    "SP-R23": (
        "No theorem is refuted; the sufficient gate has no demonstrated "
        "coverage on its tested theorem-scope rows and is not a general exclusion."
    ),
    "L2-R16": (
        "The minimizer-defined operational law does not imply the desired noncircular reflected-minimizer theorem."
    ),
}


@dataclass(frozen=True)
class FamilyPolicy:
    family_treatment: str
    default_role: str
    default_treatment: str
    formalism_relation: str


FAMILY_POLICIES = {
    "IAH:rho-cylinder-christoffel": FamilyPolicy(
        "canonical companion register",
        "reusable interface",
        "canonical companion register",
        "retained source-form companion",
    ),
    "IAH:sturmian-determinant": FamilyPolicy(
        "source-linked role summary",
        "reusable interface",
        "source-linked role summary",
        "no lossless translation",
    ),
    "IAH:centered-damage-reset": FamilyPolicy(
        "source-linked role summary",
        "reusable interface",
        "source-linked role summary",
        "retained source-form companion",
    ),
    "IAH:run-skeleton-endpoint-clearance": FamilyPolicy(
        "source-linked role summary",
        "reusable interface",
        "source-linked role summary",
        "no lossless translation",
    ),
    "IAH:selector-terminal-arithmetic": FamilyPolicy(
        "canonical companion register",
        "reusable interface",
        "canonical companion register",
        "retained source-form companion",
    ),
    "IAH:universal-loss-counterfamily": FamilyPolicy(
        "canonical negative/closed family",
        "negative boundary",
        "full canonical statement",
        "retained source-form companion",
    ),
    "IAH:span-pin-counterexample-certificate": FamilyPolicy(
        "canonical negative/closed family",
        "negative boundary",
        "full canonical statement",
        "retained source-form companion",
    ),
    "source-level-historical": FamilyPolicy(
        "source-linked role summary",
        "diagnostic only",
        "source-linked role summary",
        "retained source-form companion",
    ),
}


@dataclass(frozen=True)
class HistoricalRow:
    source_result: str
    inventory_population: str
    provenance_family: str
    family_treatment: str
    mathematical_status: str
    current_role: str
    canonical_treatment: str
    formalism_relation: str
    canonical_code: str
    source_path: str
    source_anchor: str
    exact_scope: str
    weakest_refuted_implication: str
    classification_reason: str


@dataclass(frozen=True)
class CrosswalkRow:
    status: str
    scope: str
    reason: str


def csv_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV as dictionaries."""
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def render_csv(rows: list[HistoricalRow]) -> str:
    """Render deterministic classification CSV text."""
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(asdict(row) for row in rows)
    return output.getvalue()


def parse_crosswalk(path: Path) -> dict[str, CrosswalkRow]:
    """Extract status, scope, and relation text from the generated crosswalk."""
    result: dict[str, CrosswalkRow] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ["):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 9:
            continue
        link = LINK_PATTERN.match(cells[0])
        if link is None:
            continue
        result[link.group(1)] = CrosswalkRow(
            status=cells[2],
            scope=cells[3],
            reason=cells[8],
        )
    return result


def source_historical_codes(path: Path) -> list[str]:
    """Return source-level historical codes from the canonical seed register."""
    rows = csv_rows(path)
    if not rows or set(rows[0]) != {"source_result"}:
        raise ValueError("source historical register must contain only source_result")
    codes = [row["source_result"] for row in rows]
    if len(codes) != 13 or len(set(codes)) != 13:
        raise ValueError(f"expected 13 source-level historical codes, found {len(codes)}")
    return codes


def markdown_cell(value: str) -> str:
    """Escape a value for a compact Markdown table cell."""
    return value.replace("|", "\\|").replace("\n", " ")


def normalized_status(code: str, exact_status: str) -> str:
    """Map source status prose to the Phase C mathematical-status axis."""
    if code in STATUS_OVERRIDES:
        return STATUS_OVERRIDES[code]
    lowered = exact_status.lower()
    if "computer-assisted" in lowered or "certified exhaustive" in lowered:
        return "Computer-assisted proved"
    if lowered.startswith("imported proved"):
        return "Imported proved"
    if "conditional" in lowered:
        return "Proved conditional"
    if lowered.startswith("superseded") and "proved" in lowered:
        return "Proved (superseded role)"
    if lowered.startswith("mixed:"):
        return "Mixed (proved and conjectural components)"
    return "Proved"


def build_rows(
    stable: list[dict[str, str]],
    children: list[dict[str, str]],
    crosswalk: dict[str, CrosswalkRow],
    historical_codes: list[str],
) -> list[HistoricalRow]:
    """Build the exact 47-plus-13 Phase C classification."""
    inventory: dict[str, dict[str, str]] = {}
    for row in stable:
        inventory[row["source_result"]] = row
        inventory[row["normalized_result"]] = row

    candidates = [
        (row["source_result"], "47-IAH", row["role_target"])
        for row in children
        if row["canonical_status"] == "historical"
    ]
    candidates.extend((code, "13-source-historical", "source-level-historical") for code in historical_codes)

    result: list[HistoricalRow] = []
    for code, population, family in candidates:
        source = inventory.get(code)
        route = crosswalk.get(code)
        if source is None or route is None:
            raise ValueError(f"missing source or crosswalk metadata for {code}")
        policy = FAMILY_POLICIES[family]
        role = ROLE_OVERRIDES.get(code, policy.default_role)
        treatment = TREATMENT_OVERRIDES.get(code, policy.default_treatment)
        result.append(
            HistoricalRow(
                source_result=code,
                inventory_population=population,
                provenance_family=family,
                family_treatment=policy.family_treatment,
                mathematical_status=normalized_status(code, route.status),
                current_role=role,
                canonical_treatment=treatment,
                formalism_relation=FORMALISM_OVERRIDES.get(
                    code,
                    policy.formalism_relation,
                ),
                canonical_code=code,
                source_path=source["source_path"],
                source_anchor=source["source_anchor"],
                exact_scope=route.scope,
                weakest_refuted_implication=REFUTATION_BOUNDARIES.get(
                    code,
                    "None; this row records a positive, conditional, diagnostic, "
                    "or provenance statement rather than a refuted implication.",
                ),
                classification_reason=route.reason,
            )
        )

    if len(result) != 60 or len({row.source_result for row in result}) != 60:
        raise ValueError("historical classification must contain 60 unique results")
    if {row.source_result for row in result if row.canonical_treatment == "full canonical statement"} != PRIORITY_CODES:
        raise ValueError("full canonical statements must be exactly the five Phase C priorities")
    return result


def render_markdown(rows: list[HistoricalRow]) -> str:
    """Render the human-readable Phase C classification summary."""
    populations = Counter(row.inventory_population for row in rows)
    treatments = Counter(row.canonical_treatment for row in rows)
    families: dict[str, list[HistoricalRow]] = {}
    for row in rows:
        families.setdefault(row.provenance_family, []).append(row)

    lines = [
        "# IA Historical Result Multi-Axis Classification",
        "",
        "Date: 2026-07-27",
        "",
        "Status: complete Phase C classification of 47 legacy `IAH` results and 13 source-level historical entries",
        "",
        "Historical is provenance metadata, not an admission decision. Each row",
        "independently records mathematical status, current role, canonical",
        "treatment, and RT/RE-formalism disposition. The machine-readable",
        "authority is [`canonical-historical-classification.csv`](./canonical-historical-classification.csv).",
        "",
        "No row changes the truth status or label of its source theorem. Every",
        "canonical code retains the already globally unique source code; no",
        "duplicate numeric `IAH-R*` namespace is introduced.",
        "",
        "## Population",
        "",
        "| Population | Count |",
        "|---|---:|",
    ]
    lines.extend(f"| `{key}` | {populations[key]} |" for key in sorted(populations))
    lines.extend(
        [
            "",
            "## Family Treatments",
            "",
            "| Provenance family | Results | Family treatment |",
            "|---|---:|---|",
        ]
    )
    for family, members in families.items():
        lines.append(f"| `{family}` | {len(members)} | {members[0].family_treatment} |")
    lines.extend(
        [
            "",
            "## Canonical Treatments",
            "",
            "| Treatment | Count |",
            "|---|---:|",
        ]
    )
    lines.extend(f"| {key} | {treatments[key]} |" for key in sorted(treatments))
    source_rows = [row for row in rows if row.inventory_population == "13-source-historical"]
    lines.extend(
        [
            "",
            "## Source-Level Historical Entries",
            "",
            "These thirteen entries were routed outside the frozen live-spine topology",
            "at source level. This readable table is generated from the canonical",
            "classification; the CSV remains authoritative for the full multi-axis",
            "record. Historical origin does not change truth status or prevent import",
            "under the globally unique source code.",
            "",
            "| Source result | Exact verified scope | Current role | Classification reason | Source |",
            "|---|---|---|---|---|",
        ]
    )
    for row in source_rows:
        source_link = f"../../../../{row.source_path}#{row.source_anchor}"
        lines.append(
            f"| {row.source_result} | {markdown_cell(row.exact_scope)} | "
            f"{row.current_role} | {markdown_cell(row.classification_reason)} | "
            f"[source]({source_link}) |"
        )
    lines.extend(
        [
            "",
            "## Full Canonical Statements",
            "",
            "The following five source codes are exposed with complete statements and",
            "boundaries in",
            "[`ia-canonical-historical-results.md`](../ia-canonical-historical-results.md):",
            "",
        ]
    )
    for code in sorted(PRIORITY_CODES):
        row = next(item for item in rows if item.source_result == code)
        lines.append(f"- `{code}` — {row.mathematical_status}; {row.current_role}; {row.formalism_relation}.")
    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "A `canonical companion register` treatment preserves discoverability and",
            "stable import by source code but does not claim that the complete",
            "source theorem has been rewritten into RT/RE notation. A",
            "`source-linked role summary` retains the exact source scope without",
            "duplicating its proof. `Archive-only provenance` applies only to",
            "superseded or workflow-only entries and does not authorize moving or",
            "deleting their source artifacts.",
            "",
            "The completed Phase D",
            "[`symbol and RT/RE translation audit`](./canonical-historical-symbol-translation.md)",
            "promotes no theorem-for-theorem equivalence or corollary. Empirical",
            "observations remain outside theorem dependencies; exact finite",
            "certificates retain their computer-assisted-proved status and",
            "declared finite domains.",
            "",
        ]
    )
    original = (
        LAYOUT_ROOT
        / "docs/research/integer-admissibility/canonical-results-consolidation"
        / "canonical-historical-classification.md"
    )
    return relocate_markdown("\n".join(lines), original, resolve_path(original))


def default_paths(repo_root: Path) -> dict[str, Path]:
    """Return repository-default inputs and outputs."""
    ia_root = repo_root / "docs" / "research" / "integer-admissibility"
    workspace = ia_root / "canonical-results-consolidation"
    return {
        "stable": workspace / "reference/stable-result-inventory.csv",
        "children": workspace / "reference/canonical-child-topology.csv",
        "crosswalk": workspace / "reference/canonical-provenance-crosswalk.md",
        "source_historical_codes": workspace / "reference/canonical-source-historical-codes.csv",
        "csv_output": workspace / "reference/canonical-historical-classification.csv",
        "markdown_output": workspace / "reference/canonical-historical-classification.md",
    }


def main() -> int:
    """Write or check the Phase C classification artifacts."""
    repo_root = Path(__file__).resolve().parents[1]
    defaults = default_paths(repo_root)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stable", type=Path, default=defaults["stable"])
    parser.add_argument("--children", type=Path, default=defaults["children"])
    parser.add_argument("--crosswalk", type=Path, default=defaults["crosswalk"])
    parser.add_argument(
        "--source-historical-codes",
        type=Path,
        default=defaults["source_historical_codes"],
    )
    parser.add_argument("--csv-output", type=Path, default=defaults["csv_output"])
    parser.add_argument(
        "--markdown-output",
        type=Path,
        default=defaults["markdown_output"],
    )
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    rows = build_rows(
        csv_rows(args.stable),
        csv_rows(args.children),
        parse_crosswalk(args.crosswalk),
        source_historical_codes(args.source_historical_codes),
    )
    csv_text = render_csv(rows)
    markdown_text = render_markdown(rows)
    if args.check:
        mismatches = [
            path
            for path, expected in (
                (args.csv_output, csv_text),
                (args.markdown_output, markdown_text),
            )
            if not path.exists() or path.read_text(encoding="utf-8") != expected
        ]
        if mismatches:
            raise SystemExit(f"out-of-date Phase C outputs: {mismatches}")
        print(f"verified Phase C historical classification ({len(rows)} results)")
        return 0

    args.csv_output.write_text(csv_text, encoding="utf-8")
    args.markdown_output.write_text(markdown_text, encoding="utf-8")
    print(f"wrote Phase C historical classification ({len(rows)} results)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
