"""Focused study agrees with independent complete-row enumeration and preserves evidence."""

import json
from pathlib import Path

import pytest

from collatz.mcc import Ideal, Row, contained, enumerate_ideals, removals
from collatz.mcc_experiments import StudyConfig, analyze_parent, prepare_study, read_study, run_study


def test_focused_spectrum_matches_full_row_catalog() -> None:
    ideals = enumerate_ideals(Row(8, 5))
    parent = ideals[-1]
    data = analyze_parent(parent, "fixture")
    moves = removals(parent, ideals)
    assert len(data.subsets) == 2 ** len(parent.cells)
    assert {s["mass"] for s in data.subsets if s["proper"] and s["legal"]} == {m.mass for m in moves}
    assert {n["word"] for n in data.nodes} == {i.word for i in ideals if i.cells and contained(i, parent)}
    assert data.summary["max_carry"] == 1
    assert data.targets[0]["branch"] == "excluded by seam"
    assert data.summary["admitted_targets"] == 0
    by_id = {n["id"]: n for n in data.nodes}
    for e in data.edges:
        a, b = by_id[e["source"]], by_id[e["target"]]
        assert set(b["retained_gaps"]) < set(a["retained_gaps"])
        assert e["mass"] == b["mass"] - a["mass"]
        if e["threshold"] and e["corners"] >= 2:
            assert e["shifted_bound"] is True


def test_small_row_cannot_probe_higher_carries() -> None:
    row = Row(13, 8)
    parent = Ideal(row, row.U[:-1] + (0,))
    assert parent.exposure // row.D == 1
    row = Row(27, 17)
    parent = Ideal(row, row.U[:-1] + (0,))
    assert parent.exposure // row.D == 19


def test_streaming_round_trip_and_exhausted_selection(tmp_path: Path) -> None:
    config = StudyConfig(n=8, u=5, samples=1, cells=3, attempts=2)
    path = prepare_study(tmp_path, config)
    run_study(path)
    data = read_study(path.parent)
    assert data.status["status"] == "complete"
    assert data.status["selection_complete"] is False
    assert data.status["attempts"] == 2
    assert len(data.parents) == 1
    assert data.parents[0].summary["word"] == data.parents[0].parent.word
    assert len(data.parents[0].subsets) == 2 ** len(data.parents[0].parent.cells)
    assert (path.parent / "subsets.csv").exists()
    with pytest.raises(FileExistsError):
        run_study(path)


def test_configuration_mutation_rejected(tmp_path: Path) -> None:
    path = prepare_study(tmp_path, StudyConfig())
    package = json.loads(path.read_text())
    package["config"]["seed"] += 1
    path.write_text(json.dumps(package))
    with pytest.raises(ValueError, match="Sources changed"):
        run_study(path)


def test_interrupted_analysis_streams_subsets() -> None:
    rows = []

    def emit(stream, record):
        rows.append((stream, record))
        if len(rows) == 5:
            raise KeyboardInterrupt

    parent = enumerate_ideals(Row(8, 5))[-1]
    with pytest.raises(KeyboardInterrupt):
        analyze_parent(parent, "partial", emit=emit)
    assert len(rows) == 5
    assert all(stream == "subsets" for stream, _ in rows)


def test_plot_data_round_trip(tmp_path: Path) -> None:
    pytest.importorskip("bokeh")
    from bokeh.embed import file_html
    from bokeh.resources import INLINE

    from collatz.mcc_study_display import study_gallery, study_tables

    path = prepare_study(tmp_path, StudyConfig(n=8, u=5, samples=1, cells=3, attempts=1))
    run_study(path)
    data = read_study(path.parent)
    tables = study_tables(data)
    assert len(tables["parents"]) == 1
    html = file_html(study_gallery(data), INLINE, "Focused study")
    assert "Carry / defect" in html
    assert "Illegal removed subsets" in html
