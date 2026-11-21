"""Fixed LR01 source/figure and preparation checks; no trajectory search."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
ROUND = Path(__file__).resolve().parents[1]
BASELINE = "3b69e865cdaf051de3e7298bb9d4c3e507836b25"
SCOUT_COMMIT = "6e5d8170add6e414091a691e0334d4e5bf80dc1a"
SCOUT_PATH = "docs/research/integer-admissibility/coordination/2026-11-20-CSA1-01-rev.md"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT)


def check() -> dict:
    n, u = 485, 306
    h = next(j for j in range(1, u) if (j * n + 1) % u == 0)
    window = (h * n + 1) // u
    tests = {
        "ordinary_upper_parent_253_401": (h, window) == (253, 401),
        "upper_determinant_one": u * window - n * h == 1,
        "positive_row_determinant": 2**n > 3**u,
        "upper_block_contracting": 2**window > 3**h,
        "pP_strictly_less_than_one": 2 ** (n - window) < 3 ** (u - h),
        "minimum_exceeds_three_to_six": 4 * 977 > 5 * 3**6,
        "odd_budget_comparison": 2**241 < 3**153,
        "endpoint_exceeds_two_to_21": 3**u * 2256663 > 2 ** (n + 21),
        "source_cap_below_two_to_34": 8601188876 * 2**n < 2**34 * 3**u,
        "closed_window_exceeds_observed_suffix": h > 146 and window > 219,
        "arrival_count_complements": n - 219 == 266 and u - 146 == 160,
        "generic_zero_run_bound_at_most_four": 12 * 2**4 < u < 12 * 2**5,
        "optional_twelve_twelve_spacing_exceeds_band": 2**12 * 3**3 > 96079,
    }
    for name, passed in tests.items():
        require(passed, name)
    scout = (ROOT / SCOUT_PATH).read_bytes()
    require(scout == git("show", f"{SCOUT_COMMIT}:{SCOUT_PATH}"), "Scout pin drift")
    board = (ROUND / "lr01-role-status.md").read_text()
    for agent in ("CHERT1", "MICA1", "SLATE1"):
        for marker in ("claim", "status"):
            require(board.count(f"<!-- {marker}:{agent} -->") == 1, "Board marker count")
        old_hits = subprocess.run(
            ["git", "grep", "-l", "-F", agent, BASELINE, "--",
             "docs/research/integer-admissibility/coordination"],
            cwd=ROOT, capture_output=True, check=False,
        )
        require(old_hits.returncode == 1, f"Identity already present or search failed: {agent}")
    doc_hashes = {}
    generated_record = Path(__file__).with_name("verification.json")
    deferred_links = []
    for path in sorted(ROUND.rglob("*.md")):
        content = path.read_text()
        require(content.count("```") % 2 == 0, f"Unbalanced fences: {path.name}")
        require(not any(ord(c) < 32 and c not in "\n\t" for c in content), "Control byte")
        for target in re.findall(r"\]\(([^)]+)\)", content):
            if "://" in target or target.startswith("#"):
                continue
            destination = (path.parent / target.split("#")[0]).resolve()
            if destination == generated_record:
                deferred_links.append(destination)
            else:
                require(destination.exists(), f"Missing link: {path.name} -> {target}")
        doc_hashes[str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
    rd01 = "docs/research/integer-admissibility/coordination/rounds/rd01"
    frozen = git("ls-tree", "-r", "--name-only", BASELINE, "--", rd01).decode().splitlines()
    for path in frozen:
        require((ROOT / path).read_bytes() == git("show", f"{BASELINE}:{path}"), f"RD01 changed: {path}")
    record = {
        "baseline": BASELINE,
        "scout_commit": SCOUT_COMMIT,
        "scout_blob": git("rev-parse", f"{SCOUT_COMMIT}:{SCOUT_PATH}").decode().strip(),
        "paper22_version": "https://rstation.ai/problems/collatz/papers/22/v4",
        "paper22_download_sha256": "22b07c917fb6c25249822d97990169e86a3dadb9a1a9594a05f13d122ae91617",
        "fixed_integer_checks": tests,
        "setup_markdown_sha256": doc_hashes,
        "rd01_frozen_files_preserved": len(frozen),
        "fresh_reserved_id_checks": ["CHERT1", "MICA1", "SLATE1"],
        "independent_operations_review": "pending",
        "independent_semantic_review": "pending",
        "scientific_scope": "source comparison and fixed arithmetic checks; finite recovery premises reused, not rerun",
        "workers_launched": 0,
        "research_experiments_run": 0,
        "canonical_promotions": 0,
        "publication": "local preparation only; no push authorized",
    }
    generated_record.write_text(json.dumps(record, indent=2) + "\n")
    for target in deferred_links:
        require(target.exists(), "Missing generated verification record")
    return record


if __name__ == "__main__":
    report = check()
    print(f"PASS: {len(report['fixed_integer_checks'])} exact fixed comparisons; links, IDs, frozen RD01 and source pins")
    print("Independent review and publication remain pending.")
