"""Optional rendering and notebook-controller checks, without a browser or probes."""

import pytest

pytest.importorskip("bokeh")
pytest.importorskip("ipywidgets")

from bokeh.embed import file_html
from bokeh.resources import INLINE

from collatz.mcc import Row, enumerate_ideals, ideal_from_gaps
from collatz.mcc_display import MCCLab, removal_table
from collatz.mcc_plots import build_mcc_view


def test_plot_serializes_exact_tooltips_and_selected_removal() -> None:
    ideals = enumerate_ideals(Row(8, 5))
    child = ideal_from_gaps(ideals[0].row, [1, 4])
    layout = build_mcc_view(ideals[-1], ideals, child=child)
    assert layout.tabs[0].title == "Nested legal removals"
    html = file_html(layout, INLINE, "MCC test")
    assert "Word, cells, and poset" in html
    assert "Removal spectrum" in html
    assert "mass mod D" in html
    assert "removed" in html
    assert len(removal_table(ideals[-1], ideals)) == 5


def test_controller_filters_words_and_row_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(MCCLab, "render", lambda self: None)
    lab = MCCLab()
    assert len(lab.ideals) == 7
    lab.select_word("00101111")  # a rotation of 11110010
    assert lab.parent.word == "11110010"
    assert len(lab.child_picker.options) == 2
    lab.select_heights("0,1,1,0,0")
    assert lab.parent.gaps == {1, 2}
    lab.select_heights("0,0,0,0,1")
    assert "Profile not selected" in lab.error.value
    lab.filter_picker.value = "Full zero"
    assert lab.parent_picker.value is None
    assert lab.parent_picker.disabled
    lab.filter_picker.value = "All"
    lab.load_row(8, 4)
    assert lab.row == Row(8, 5)
    assert "not loaded" in lab.error.value
    lab.load_row(13, 8)
    assert len(lab.ideals) == 99


def test_empty_ideal_plot_and_table() -> None:
    ideals = enumerate_ideals(Row(8, 5))
    html = file_html(build_mcc_view(ideals[0], ideals), INLINE, "Empty ideal")
    assert "Removal spectrum" in html
    assert removal_table(ideals[0], ideals).empty


def test_nested_controller_and_presets(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(MCCLab, "render", lambda self: None)
    lab = MCCLab()
    origin = lab.parent
    lab.take_step()
    assert len(lab.path) == 2
    assert lab.path[-1].gaps < origin.gaps
    assert lab.ideals[lab.child_picker.value] == lab.path[-1]
    lab.back()
    assert lab.path == [origin]
    lab.step_mode.value = "Next threshold"
    lab.take_step()
    assert origin.mass - lab.path[-1].mass >= lab.row.D
    lab.reset_walk()
    assert lab.path == [origin]
    lab.preset.value = "OAC-R21 bottom obstruction"
    assert lab.parent.mass == 1897
    assert lab.n_input.value == 13
    lab.preset.value = "TRA-S98 cap c=2"
    assert all(r["passed"] for r in lab.audit)
    lab.filter_picker.value = "Full zero"
    lab.reset_walk()
    assert not lab.path
    assert lab.step_button.disabled


def test_random_browsing_is_reproducible_and_respects_filter(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(MCCLab, "render", lambda self: None)
    lab = MCCLab(13, 8)
    lab.filter_picker.value = "With removals"
    origin_id = lab.parent_picker.value
    words = []
    for _ in range(8):
        previous = lab.parent
        lab.random_parent()
        assert lab.parent != previous
        assert len(lab.parent.cells) >= 2
        assert lab.path == [lab.parent]
        words.append(lab.parent.word)
    lab.parent_picker.value = origin_id
    lab.reset_random()
    for word in words:
        lab.random_parent()
        assert lab.parent.word == word
    assert lab.random_draws == 8
    lab.filter_picker.value = "Full zero"
    lab.random_parent()
    assert lab.random_button.disabled
    assert lab.random_draws == 8
    assert "no random draw" in lab.random_status.value
