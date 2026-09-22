"""Focused exactness and interruption tests, using reduced deterministic panels."""

import csv
import json
from pathlib import Path

import pytest

from collatz.mcc import Ideal, Row
from tools import probe_mcc_barrier as probe


def full_parent() -> Ideal:
    row = Row(8, 5)
    return Ideal(row, row.U[:-1] + (0,))


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()]


def test_complete_small_catalog_preserves_all_targets_and_boundaries(tmp_path: Path) -> None:
    parent = full_parent()
    result = probe.run_probe(tmp_path, panel=(probe.ParentSpec("fixed", parent),), growth_sizes=())
    assert result["status"] == "complete"
    assert result["parents_complete"] == 1
    children = read_jsonl(tmp_path / "children.jsonl")
    assert len(children) == 7
    assert {child["removed_mass"] for child in children if child["proper"]} == {4, 10, 12, 18, 19}
    assert children[0]["empty"] and children[-1]["unchanged"]
    assert all(not child["neutral"] for child in children)
    summary = result["parent_summaries"][0]
    assert summary["all_targets_fail"] is True
    assert summary["primary_witness"] is False
    assert summary["empty_child_same_phase"] == (children[0]["phase"] == parent.phase)
    assert summary["empty_child_removed_mass"] == parent.mass
    target = summary["target_records"]["1"]
    assert target["target"] == 13 and target["hits"] == 0
    assert target["below"]["mass"] == 12 and target["above"]["mass"] == 18
    assert target["below"]["signed_defect"] == -1
    with (tmp_path / "targets.csv").open() as handle:
        targets = list(csv.DictReader(handle))
    assert len(targets) == 1
    assert json.loads(targets[0]["above"])["mass"] == 18
    selections = [record for record in read_jsonl(tmp_path / "parents.jsonl") if record["event"] == "selection"]
    assert selections[0]["phase"] == parent.phase
    assert selections[0]["panel_phase"] == "P0"
    assert (tmp_path / "odd_levels.jsonl").exists()
    assert json.loads((tmp_path / "config.json").read_text())["test_override"]


def test_per_parent_limit_continues_other_parents_without_absence_claim(tmp_path: Path) -> None:
    parent = full_parent()
    empty = Ideal(parent.row, (0,) * (parent.row.u + 1))
    result = probe.run_probe(
        tmp_path,
        probe.Config(max_children=1),
        panel=(probe.ParentSpec("truncated", parent), probe.ParentSpec("empty", empty)),
        growth_sizes=(),
    )
    assert result["status"] == "partial"
    assert result["parents_complete"] == result["parents_incomplete"] == 1
    partial, complete = result["parent_summaries"]
    assert partial["reason"] == "parent_child_limit"
    assert partial["all_targets_fail"] is None
    assert not partial["primary_witness"]
    assert complete["status"] == "complete" and complete["child_ordinal"] == 1
    assert result["total_children"] == 2
    assert len((tmp_path / "targets.csv").read_text().splitlines()) == 1


def test_global_limit_and_interrupt_keep_durable_prefix(tmp_path: Path) -> None:
    def interrupt_after_three(writer: probe.Collector) -> None:
        # Accepted records are flushed before user code can interrupt the run.
        assert len(read_jsonl(writer.output / "children.jsonl")) == writer.state["total_children"]
        if writer.state["total_children"] == 3:
            raise KeyboardInterrupt

    result = probe.run_probe(
        tmp_path / "interrupted",
        panel=(probe.ParentSpec("fixed", full_parent()),),
        growth_sizes=(),
        after_child=interrupt_after_three,
    )
    assert result["status"] == "partial" and result["reason"] == "interrupted"
    checkpoint = json.loads((tmp_path / "interrupted/checkpoint.json").read_text())
    current = checkpoint["current_parent"]
    assert current["child_ordinal"] == 3
    assert current["child_profile"] is not None
    assert current["target_records"]["1"]["above"] is not None
    assert current["all_targets_fail"] is None
    assert not (tmp_path / "interrupted/targets.csv").exists()
    limited = probe.run_probe(
        tmp_path / "limited",
        probe.Config(max_total_children=2),
        panel=(probe.ParentSpec("fixed", full_parent()),),
        growth_sizes=(),
    )
    assert limited["reason"] == "total_child_limit"
    assert limited["total_children"] == 2
    assert limited["parent_summaries"][0]["all_targets_fail"] is None


def test_duplicates_preserve_selection_labels_and_cap_role(tmp_path: Path) -> None:
    parent = full_parent()
    result = probe.run_probe(
        tmp_path,
        panel=(probe.ParentSpec("first", parent), probe.ParentSpec("second", parent, cap_control=True)),
        growth_sizes=(),
    )
    assert result["parents_complete"] == 1 and result["distinct_parents"] == 1
    assert result["parent_summaries"][0]["cap_control"]
    labels = [row["label"] for row in read_jsonl(tmp_path / "parents.jsonl") if row["event"] == "selection"]
    assert labels == ["first", "second"]


def test_p1_runs_all_registered_attempts_after_first_witness(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # This override tests scheduler control flow, not the mathematical predicate.
    actual = probe.parent_diagnostics

    def diagnostics(parent: Ideal, caps: tuple) -> tuple[dict, list]:
        record, levels = actual(parent, caps)
        record["eligible"] = bool(parent.cells)
        return record, levels

    monkeypatch.setattr(probe, "parent_diagnostics", diagnostics)
    row = Row(8, 5)
    empty = Ideal(row, (0,) * (row.u + 1))
    result = probe.run_probe(
        tmp_path,
        panel=(probe.ParentSpec("empty", empty),),
        growth_sizes=(4,) * 12,
    )
    assert result["attempts"] == 12
    assert result["primary_witnesses"] == [1]
    assert result["parents_complete"] == 2
    records = read_jsonl(tmp_path / "parents.jsonl")
    assert len([record for record in records if record["event"] == "growth_attempt"]) == 12
    assert len([record for record in records if record.get("duplicate")]) == 11
    assert result["rng_state"] is not None


def test_physical_levels_use_actual_cyclic_factors() -> None:
    parent = full_parent()
    record, levels = probe.parent_diagnostics(parent, probe.certified_caps(parent.row))
    assert record["phase"] != 0
    for level in levels + record["odd_levels"]:
        if not level["tested"]:
            continue
        expected: dict[int, list[int]] = {}
        for start in level["starts"]:
            bits = "".join(parent.word[(start + j) % parent.row.n] for j in range(level["length"]))
            # Existing DX helper uses the initial bit as the most significant bit.
            expected.setdefault(int(bits, 2), []).append(start)
        assert {group["value"]: group["starts"] for group in level["factor_groups"]} == expected
        assert level["active"] == (len(level["starts"]) >= 2)


def test_registered_pair_control_is_exact() -> None:
    panel = probe.fixed_panel()
    assert panel[0].expected_child == panel[1].parent
    assert panel[0].parent.mass - panel[1].parent.mass == 5 * panel[0].parent.row.D
    assert panel[-1].cap_control


@pytest.mark.parametrize(
    "filename",
    [
        "config.json",
        "checkpoint.json",
        "summary.json",
        "children.jsonl",
        "parents.jsonl",
        "dx_levels.jsonl",
        "odd_levels.jsonl",
        "targets.csv",
    ],
)
def test_no_prior_artifact_is_overwritten(tmp_path: Path, filename: str) -> None:
    path = tmp_path / filename
    path.write_text("preserve\n")
    with pytest.raises(FileExistsError):
        probe.run_probe(tmp_path, panel=(probe.ParentSpec("fixed", full_parent()),), growth_sizes=())
    assert path.read_text() == "preserve\n"


@pytest.mark.parametrize(
    "kwargs",
    [
        {"seed": 1},
        {"max_children": 100001},
        {"max_total_children": 1000001},
        {"max_parents": 16},
        {"seconds": 301},
        {"seconds": 0},
    ],
)
def test_resource_limits_cannot_expand_registration(kwargs: dict) -> None:
    with pytest.raises(ValueError):
        probe.Config(**kwargs).validate()
