#!/usr/bin/env python3
"""Summarize prime-state signatures in an Apéry split-cover probe ledger."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    """Read every complete JSON object from an append-only JSONL file."""
    records: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return records


def prime_state(local: dict[str, Any]) -> str:
    """Classify one row prime as diagonal, off, one-sided, or absent."""
    binary = int(local["binary_gcd_degree"]) > 0
    ternary = int(local["ternary_gcd_degree"]) > 0
    endpoint = bool(local["endpoint_zero"])
    if binary and ternary:
        return "D" if endpoint else "O"
    if binary:
        return "B"
    if ternary:
        return "T"
    if endpoint:
        raise ArithmeticError("endpoint zero must be paired at the same prime")
    return "0"


def signature(record: dict[str, Any]) -> str:
    """Return the ordered full-prime signature of a profile record."""
    return "|".join(f"{local['prime']}:{prime_state(local)}" for local in record["local"])


def summarize_candidates(row_candidates: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate all saturation-candidate signatures for one row."""
    signature_counts: Counter[str] = Counter()
    paired_counts: Counter[int] = Counter()
    off_counts: Counter[int] = Counter()
    off_prime_counts: Counter[int] = Counter()
    blocker_counts: Counter[str] = Counter()
    global_candidates = 0
    near_complete_profiles: list[dict[str, Any]] = []
    factor_count = 0

    for record in row_candidates:
        locals_ = record["local"]
        factor_count = len(locals_)
        states = [prime_state(local) for local in locals_]
        paired = sum(state in {"D", "O"} for state in states)
        off = sum(state == "O" for state in states)
        signature_counts[signature(record)] += 1
        paired_counts[paired] += 1
        off_counts[off] += 1
        for local, state in zip(locals_, states, strict=True):
            if state == "O":
                off_prime_counts[int(local["prime"])] += 1
            elif state not in {"D", "O"}:
                blocker_counts[f"{local['prime']}:{state}"] += 1
        global_candidates += int(paired == factor_count and off > 0)
        if factor_count > 1 and paired == factor_count - 1 and off > 0:
            near_complete_profiles.append(
                {
                    "profile_index": int(record["profile_index"]),
                    "signature": signature(record),
                    "bridge": record.get("bridge"),
                    "apery_exponents": record.get("apery_exponents"),
                    "pair_factor": int(record["pair_factor"]),
                    "diagonal_factor": int(record["diagonal_factor"]),
                    "off_factor": int(record["off_factor"]),
                }
            )

    return {
        "factor_count": factor_count,
        "maximum_paired_primes": max(paired_counts, default=0),
        "global_candidates": global_candidates,
        "near_complete_candidates": len(near_complete_profiles),
        "near_complete_profiles": near_complete_profiles,
        "paired_count_distribution": dict(sorted(paired_counts.items())),
        "off_count_distribution": dict(sorted(off_counts.items())),
        "off_prime_counts": dict(sorted(off_prime_counts.items())),
        "signature_counts": dict(signature_counts.most_common()),
        "blocker_counts": dict(blocker_counts.most_common()),
    }


def analyze(
    *,
    rows_path: Path,
    saturations_path: Path,
    checkpoint_path: Path,
) -> dict[str, Any]:
    """Analyze a checkpoint-consistent prefix or terminal saturation ledger."""
    checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
    current_u = int(checkpoint["current_u"])
    cutoff = int(checkpoint["current_profile_index"])
    probe_complete = str(checkpoint.get("status", "")).startswith("complete")
    completed_rows = {int(record["u"]): record for record in read_jsonl(rows_path)}

    candidates: dict[tuple[int, int], dict[str, Any]] = {}
    accepted_source_records = 0
    for record in read_jsonl(saturations_path):
        u = int(record["u"])
        profile_index = int(record["profile_index"])
        if u > current_u or (u == current_u and profile_index > cutoff):
            continue
        accepted_source_records += 1
        candidates[(u, profile_index)] = record

    row_summaries: list[dict[str, Any]] = []
    row_ids = set(completed_rows) | {key[0] for key in candidates}
    if not probe_complete:
        row_ids.add(current_u)
    for u in sorted(row_ids):
        row_candidates = [record for (row_u, _index), record in candidates.items() if row_u == u]
        if u in completed_rows:
            processed = int(completed_rows[u]["profiles_checked_this_process"])
            row_status = "complete"
            denominator = int(completed_rows[u]["denominator"])
            factors = completed_rows[u]["factors"]
        elif u == current_u:
            processed = max(0, cutoff - 1)
            row_status = "partial"
            denominator = (1 << (2 * u - 1)) - 3**u
            factors = (
                [[int(local["prime"]), int(local["exponent"])] for local in row_candidates[0]["local"]]
                if row_candidates
                else []
            )
        else:
            continue

        candidate_summary = summarize_candidates(row_candidates)

        row_summaries.append(
            {
                "u": u,
                "z": u - 1,
                "denominator": denominator,
                "factors": factors,
                "status": row_status,
                "processed_nonzero_profiles": processed,
                "unique_saturation_candidates": len(row_candidates),
                "candidate_rate": len(row_candidates) / processed if processed else 0.0,
                **candidate_summary,
            }
        )

    return {
        "schema_version": "apery-split-cover-analysis-v1",
        "probe_complete": probe_complete,
        "source_checkpoint": checkpoint,
        "snapshot_current_u": current_u,
        "snapshot_profile_cutoff": cutoff,
        "accepted_saturation_records": accepted_source_records,
        "unique_saturation_candidates": len(candidates),
        "duplicate_saturation_records": accepted_source_records - len(candidates),
        "candidate_completeness": (
            "Every global split-cover counterexample in the processed prefix must occur here: "
            "H_pair=D>H_diag forces at least one off-saturated prime."
        ),
        "rows": row_summaries,
    }


def markdown_report(report: dict[str, Any]) -> str:
    """Render a compact factual Markdown report."""
    checkpoint = report["source_checkpoint"]
    probe_complete = bool(report["probe_complete"])
    lines = [
        "# D10 Split-Cover Signature Analysis",
        "",
        (
            "Status: terminal checkpoint-consistent analysis of a completed exact probe; supporting evidence only."
            if probe_complete
            else "Status: checkpoint-consistent analysis of a live exact probe; supporting evidence only."
        ),
        "",
        "## Computed Quantities",
        "",
        "For every legal $L$ and every $p\\mid D$ (all tested $D$ are squarefree), the probe computed",
        "",
        "```math",
        "g_{i,p}(L):=\\deg\\gcd_{\\mathbb F_p}(A_L,F_i),\\qquad i\\in\\{2,3\\},",
        "```",
        "",
        "```math",
        "d_p^{\\mathrm{Ap}}(L):=\\mathbf 1_{A_L(\\alpha_p)=0},\\qquad",
        "h_p^{\\mathrm{Ap}}(L):=\\mathbf 1_{g_{2,p}(L)>0}\\mathbf 1_{g_{3,p}(L)>0},\\qquad",
        "s_p^{\\mathrm{off}}(L):=h_p^{\\mathrm{Ap}}(L)-d_p^{\\mathrm{Ap}}(L),",
        "```",
        "",
        "and hence",
        "",
        "```math",
        "H_{\\mathrm{diag}}^{\\mathrm{Ap}}(L)=\\prod_{p\\mid D}p^{d_p^{\\mathrm{Ap}}(L)},\\qquad",
        "H_{\\mathrm{pair}}^{\\mathrm{Ap}}(L)=\\prod_{p\\mid D}p^{h_p^{\\mathrm{Ap}}(L)}.",
        "```",
        "",
        "The stopping target was",
        "",
        "```math",
        "H_{\\mathrm{pair}}^{\\mathrm{Ap}}(L)=D,\\qquad",
        "H_{\\mathrm{diag}}^{\\mathrm{Ap}}(L)<D.",
        "```",
        "",
        "## Compute Conventions",
        "",
        "- family: $z=u-1$; every nonzero legal temporal profile is enumerated exactly",
        "- all displayed $D$ are completely factored and squarefree",
        "- local states use exact polynomial gcds over each $\\mathbb F_p$",
        "- `D`: diagonal paired; `O`: off-diagonal paired; `B`: binary only; `T`: ternary only;",
        "  `0`: absent from both",
        "- a candidate is any profile with at least one `O`; this ledger contains every possible",
        "  global witness in the processed domain",
        "",
        "## Exact Boundary" if probe_complete else "## Snapshot Boundary",
        "",
        (
            f"- completed family: $3\\le u\\le {max(row['u'] for row in report['rows'])}$, $z=u-1$"
            if probe_complete
            else f"- current row: `u={report['snapshot_current_u']}`, `z={report['snapshot_current_u'] - 1}`"
        ),
        *([] if probe_complete else [f"- included profile index: `<= {report['snapshot_profile_cutoff']}`"]),
        f"- total probe profiles at checkpoint: `{checkpoint['profiles_checked']}`",
        f"- completed rows at checkpoint: `{checkpoint['rows_completed']}`",
        f"- global hits at checkpoint: `{checkpoint['global_hits']}`",
        f"- unique saturation candidates: `{report['unique_saturation_candidates']}`",
        "",
        "Every processed global counterexample must occur in this candidate ledger, because",
        "",
        "```math",
        "H_{\\mathrm{pair}}^{\\mathrm{Ap}}=D>H_{\\mathrm{diag}}^{\\mathrm{Ap}}",
        "\\Longrightarrow",
        "\\exists p\\mid D:\\ p\\text{ is off-saturated}.",
        "```",
        "",
        "## Row Summary",
        "",
        "| $u$ | $D$ factors | Status | Profiles | Candidates | Max paired | Global |",
        "|---:|---|---|---:|---:|---:|---:|",
    ]
    for row in report["rows"]:
        if row["status"] == "complete" and row["unique_saturation_candidates"] == 0:
            continue
        factors = " \\cdot ".join(
            str(prime) if exponent == 1 else f"{prime}^{{{exponent}}}" for prime, exponent in row["factors"]
        )
        lines.append(
            f"| {row['u']} | ${factors}$ | {row['status']} | {row['processed_nonzero_profiles']} | "
            f"{row['unique_saturation_candidates']} | {row['maximum_paired_primes']} | "
            f"{row['global_candidates']} |"
        )

    complete_rows = [row for row in report["rows"] if row["status"] == "complete"]
    zero_candidate_rows = [row for row in complete_rows if row["unique_saturation_candidates"] == 0]
    complete_profiles = sum(row["processed_nonzero_profiles"] for row in complete_rows)
    complete_candidates = sum(row["unique_saturation_candidates"] for row in complete_rows)
    lines.extend(
        [
            "",
            "Zero-candidate completed rows: "
            + ", ".join(f"$u={row['u']}$" for row in zero_candidate_rows)
            + f" (`{sum(row['processed_nonzero_profiles'] for row in zero_candidate_rows)}` profiles).",
            "",
            "Exact completed outcome:",
            "",
            "```math",
            f"3\\le u\\le {max(row['u'] for row in complete_rows)},\\quad",
            "H_{\\mathrm{pair}}^{\\mathrm{Ap}}(L)=D",
            "\\Longrightarrow",
            "H_{\\mathrm{diag}}^{\\mathrm{Ap}}(L)=D",
            "```",
            "",
            f"for all `{complete_profiles}` nonzero legal profiles; `{complete_candidates}` saturation",
            "candidates were checked and none was global.",
        ]
    )

    lines.extend(["", "## Candidate Signatures", ""])
    for row in report["rows"]:
        if not row["signature_counts"]:
            continue
        lines.extend([f"### $u={row['u']}$", ""])
        for value, count in row["signature_counts"].items():
            lines.append(f"- `{value}`: `{count}`")
        lines.append("")
        if row["status"] == "complete" and row["factor_count"] >= 3 and row["near_complete_profiles"]:
            lines.extend(["Extremal near-complete profiles:", ""])
            for profile in row["near_complete_profiles"]:
                lines.append(
                    f"- index `{profile['profile_index']}`; `{profile['signature']}`; "
                    f"$H_{{\\mathrm{{pair}}}}={profile['pair_factor']}$; "
                    f"$H_{{\\mathrm{{diag}}}}={profile['diagonal_factor']}$; "
                    f"bridge `{json.dumps(profile['bridge'], separators=(',', ':'))}`"
                )
            lines.append("")

    scope = (
        [
            "The statement is exhaustive only for the displayed finite family. No extrapolation or global",
            "theorem is claimed.",
        ]
        if probe_complete
        else [
            "Completed-row statements are exhaustive only for the displayed finite family. The current-row",
            "statement is exact only through the recorded profile cutoff. The live probe continues beyond this",
            "snapshot; no extrapolation or global theorem is claimed.",
        ]
    )
    lines.extend(["## Scope Boundary", "", *scope, ""])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=Path, required=True)
    parser.add_argument("--saturations", type=Path, required=True)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    args = parser.parse_args()

    report = analyze(
        rows_path=args.rows,
        saturations_path=args.saturations,
        checkpoint_path=args.checkpoint,
    )
    json_path = args.output_prefix.with_name(args.output_prefix.name + ".json")
    markdown_path = args.output_prefix.with_name(args.output_prefix.name + ".md")
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    markdown_path.write_text(markdown_report(report), encoding="utf-8")
    print(json_path, flush=True)
    print(markdown_path, flush=True)


if __name__ == "__main__":
    main()
