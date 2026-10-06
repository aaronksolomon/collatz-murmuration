#!/usr/bin/env python3
"""Build the accepted 62-row live IA canonical numbering map."""

from __future__ import annotations

import argparse
import csv
import io
import re
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

FIELDS = (
    "canonical_code",
    "canonical_family",
    "global_live_order",
    "source_result",
    "source_family_key",
    "family_child_order",
    "dependency_tier",
    "source_map_order",
    "principal_prerequisites",
    "retention_rationale",
)

TAG_PATTERN = re.compile(r"\\tag\{(IA-R([1-6])\.(\d+)([a-z]?))\}")
REFERENCE_PATTERN = re.compile(r"(?<![\w-])(IA-R[1-6]\.\d+[a-z]?)(?![\w.])")
RESULT_HEADING_PATTERN = re.compile(
    r"^### (IA-R[1-6]\.\d+[a-z]?)\b",
    re.MULTILINE,
)


@dataclass(frozen=True)
class NumberingRule:
    canonical_family: str
    family_order: int
    suffix_offset: int


@dataclass(frozen=True)
class NumberingRow:
    canonical_code: str
    canonical_family: str
    global_live_order: int
    source_result: str
    source_family_key: str
    family_child_order: int
    dependency_tier: int
    source_map_order: int
    principal_prerequisites: str
    retention_rationale: str


NUMBERING_RULES = {
    "IA-R1": NumberingRule("IA-R1", 1, 6),
    "IA-R2": NumberingRule("IA-R2", 2, 11),
    "IA-R3": NumberingRule("IA-R3", 3, 33),
    "IA-R4": NumberingRule("IA-R4", 4, 17),
    "IA-R5": NumberingRule("IA-R5", 5, 12),
    "IA-R6": NumberingRule("IA-R6", 6, 19),
    "new-family:direct-row-floor-bounds": NumberingRule("IA-R7", 7, -1),
    "new-family:boundary-complexity-exclusion": NumberingRule("IA-R8", 8, -1),
    "new-standalone:external-cycle-length-bound": NumberingRule("IA-R9", 9, -1),
}

EXPECTED_INTEGER_TAGS = {
    1: set(range(1, 7)),
    2: set(range(1, 12)),
    3: set(range(1, 34)),
    4: set(range(1, 18)),
    5: set(range(1, 13)) | {17},
    6: set(range(1, 20)),
}

EXPECTED_ALPHA_REFINEMENTS = {
    1: set(),
    2: {"IA-R2.10a"},
    3: set(),
    4: {"IA-R4.8a", "IA-R4.10a"},
    5: {
        "IA-R5.13a",
        "IA-R5.13b",
        "IA-R5.13c",
        "IA-R5.13d",
        "IA-R5.13e",
        "IA-R5.14a",
        "IA-R5.14b",
        "IA-R5.14c",
        "IA-R5.14d",
        "IA-R5.14e",
        "IA-R5.14f",
        "IA-R5.15a",
        "IA-R5.15b",
        "IA-R5.15c",
        "IA-R5.15d",
        "IA-R5.15e",
        "IA-R5.15f",
        "IA-R5.16a",
        "IA-R5.16b",
        "IA-R5.16c",
    },
    6: {"IA-R6.1a", "IA-R6.7a", "IA-R6.9a", "IA-R6.14a", "IA-R6.17a"},
}


def csv_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV as dictionaries."""
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def audit_existing_labels(text: str) -> tuple[str, ...]:
    """Validate the occupied IA-R1--IA-R6 component labels and references."""
    matches = list(TAG_PATTERN.finditer(text))
    tags = [match.group(1) for match in matches]
    duplicates = sorted(tag for tag, count in Counter(tags).items() if count > 1)
    if duplicates:
        raise ValueError(f"duplicate canonical result-component tags: {duplicates}")

    defined_codes = set(tags) | set(RESULT_HEADING_PATTERN.findall(text))
    references = set(REFERENCE_PATTERN.findall(text))
    unknown_references = sorted(references - defined_codes)
    if unknown_references:
        raise ValueError(f"unresolved canonical result-component references: {unknown_references}")

    for family, expected_integers in EXPECTED_INTEGER_TAGS.items():
        family_matches = [match for match in matches if int(match.group(2)) == family]
        integer_tags = {int(match.group(3)) for match in family_matches if not match.group(4)}
        if integer_tags != expected_integers:
            missing = sorted(expected_integers - integer_tags)
            extra = sorted(integer_tags - expected_integers)
            raise ValueError(f"IA-R{family} integer-tag mismatch: missing={missing}, extra={extra}")
        alpha_tags = {match.group(1) for match in family_matches if match.group(4)}
        if alpha_tags != EXPECTED_ALPHA_REFINEMENTS[family]:
            missing = sorted(EXPECTED_ALPHA_REFINEMENTS[family] - alpha_tags)
            extra = sorted(alpha_tags - EXPECTED_ALPHA_REFINEMENTS[family])
            raise ValueError(f"IA-R{family} alpha-tag mismatch: missing={missing}, extra={extra}")

    return tuple(tags)


def build_rows(children: list[dict[str, str]]) -> list[NumberingRow]:
    """Assign accepted canonical codes to the 62 live promotion rows."""
    live = [row for row in children if row["canonical_status"] == "live"]
    unknown_families = sorted({row["family_key"] for row in live} - set(NUMBERING_RULES))
    if unknown_families:
        raise ValueError(f"live families lack numbering rules: {unknown_families}")

    ordered = sorted(
        live,
        key=lambda row: (
            NUMBERING_RULES[row["family_key"]].family_order,
            int(row["family_child_order"]),
        ),
    )
    result: list[NumberingRow] = []
    for global_live_order, child in enumerate(ordered, start=1):
        rule = NUMBERING_RULES[child["family_key"]]
        suffix = int(child["family_child_order"]) + rule.suffix_offset
        if suffix < 0:
            raise ValueError(f"negative canonical suffix for {child['source_result']}")
        result.append(
            NumberingRow(
                canonical_code=f"{rule.canonical_family}.{suffix}",
                canonical_family=rule.canonical_family,
                global_live_order=global_live_order,
                source_result=child["source_result"],
                source_family_key=child["family_key"],
                family_child_order=int(child["family_child_order"]),
                dependency_tier=int(child["dependency_tier"]),
                source_map_order=int(child["source_map_order"]),
                principal_prerequisites=child["principal_prerequisites"],
                retention_rationale=child["retention_rationale"],
            )
        )

    codes = [row.canonical_code for row in result]
    sources = [row.source_result for row in result]
    if len(result) != 62 or len(set(codes)) != 62 or len(set(sources)) != 62:
        raise ValueError("live numbering must contain exactly 62 unique codes and source results")
    return result


def render_csv(rows: list[NumberingRow]) -> str:
    """Render numbering rows as deterministic CSV text."""
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(asdict(row) for row in rows)
    return output.getvalue()


def default_paths(repo_root: Path) -> dict[str, Path]:
    """Return repository-default input and output paths."""
    ia_root = repo_root / "docs" / "research" / "integer-admissibility"
    workspace = ia_root / "canonical-results-consolidation"
    return {
        "children": workspace / "reference/canonical-child-topology.csv",
        "canonical_results": ia_root / "results/ia-canonical-results.md",
        "output": workspace / "reference/canonical-live-numbering.csv",
    }


def main() -> int:
    """Write or verify the accepted live canonical numbering map."""
    repo_root = Path(__file__).resolve().parents[1]
    defaults = default_paths(repo_root)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--children", type=Path, default=defaults["children"])
    parser.add_argument(
        "--canonical-results",
        type=Path,
        default=defaults["canonical_results"],
    )
    parser.add_argument("--output", type=Path, default=defaults["output"])
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the tracked output differs from the generated table",
    )
    args = parser.parse_args()

    tags = audit_existing_labels(args.canonical_results.read_text(encoding="utf-8"))
    rows = build_rows(csv_rows(args.children))
    rendered = render_csv(rows)
    if args.check:
        if not args.output.exists() or args.output.read_text(encoding="utf-8") != rendered:
            raise SystemExit(f"{args.output} is not up to date")
        print(f"verified {args.output} ({len(rows)} live results; {len(tags)} existing component tags)")
        return 0

    args.output.write_text(rendered, encoding="utf-8")
    print(f"wrote {args.output} ({len(rows)} live results; {len(tags)} existing component tags)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
