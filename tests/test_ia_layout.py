"""Storage boundaries and historical-reference resolution."""

import hashlib
import json
from pathlib import Path

from tools.ia_layout import LAYOUT, resolve_link, resolve_path, violations


def seed(root: Path) -> Path:
    workspace = root / "docs/research/integer-admissibility/example"
    (workspace / "navigation").mkdir(parents=True)
    (workspace / "navigation/README.md").write_text("# Example\n")
    old = str(workspace.relative_to(root) / "work.md")
    new = str(workspace.relative_to(root) / "work/work.md")
    target = workspace / "work/work.md"
    target.parent.mkdir()
    target.write_text("[Source](results.md#theorem)\n")
    (workspace / "results").mkdir()
    (workspace / "results/results.md").write_text("# Theorem\n")
    layout = {
        "workspace_roots": [str(workspace.relative_to(root))],
        "moves": {old: new, old.replace("work.md", "results.md"): new.replace("work/work.md", "results/results.md")},
        "protected": {new: hashlib.sha256(target.read_bytes()).hexdigest()},
        "historical_origin": {new: old},
    }
    (root / LAYOUT).parent.mkdir(parents=True)
    (root / LAYOUT).write_text(json.dumps(layout))
    return workspace


def test_historical_link_uses_original_parent(tmp_path: Path) -> None:
    workspace = seed(tmp_path)
    source = workspace / "work/work.md"
    assert resolve_path(workspace / "work.md", tmp_path) == source
    assert resolve_link(source, "results.md#theorem", tmp_path) == workspace / "results/results.md"
    assert resolve_link(source, "#entry", tmp_path) == source


def test_directory_move_resolves_descendants(tmp_path: Path) -> None:
    workspace = seed(tmp_path)
    layout_path = tmp_path / LAYOUT
    layout = json.loads(layout_path.read_text())
    old = str(workspace.relative_to(tmp_path) / "legacy")
    new = str(workspace.relative_to(tmp_path) / "work")
    layout["directory_moves"] = {old: new}
    layout_path.write_text(json.dumps(layout))

    assert resolve_path(workspace / "legacy/work.md", tmp_path) == workspace / "work/work.md"


def test_live_path_wins_over_directory_move(tmp_path: Path) -> None:
    workspace = seed(tmp_path)
    layout_path = tmp_path / LAYOUT
    layout = json.loads(layout_path.read_text())
    old = str(workspace.relative_to(tmp_path) / "legacy")
    new = str(workspace.relative_to(tmp_path) / "work")
    layout["directory_moves"] = {old: new}
    layout_path.write_text(json.dumps(layout))
    live = workspace / "legacy/current.md"
    live.parent.mkdir()
    live.write_text("current")

    assert resolve_path(live, tmp_path) == live


def test_leaf_files_allowed_but_root_files_rejected(tmp_path: Path) -> None:
    workspace = seed(tmp_path)
    assert violations(tmp_path) == []
    (workspace / "stray.md").write_text("stray")
    assert any("Loose workspace file" in message for message in violations(tmp_path))


def test_historical_edit_detected(tmp_path: Path) -> None:
    workspace = seed(tmp_path)
    (workspace / "work/work.md").write_text("rewritten")
    assert any("Historical bytes changed" in message for message in violations(tmp_path))


def test_routine_return_folder_rejected(tmp_path: Path) -> None:
    workspace = seed(tmp_path)
    (workspace / "compute-returns").mkdir()
    (workspace / "compute-returns/run.md").write_text("report")
    assert any("routine return" in message for message in violations(tmp_path))


def test_new_broken_navigation_link_rejected(tmp_path: Path) -> None:
    workspace = seed(tmp_path)
    (workspace / "navigation/README.md").write_text("[Missing](../results/missing.md)\n")
    assert any("Missing link" in message for message in violations(tmp_path))
