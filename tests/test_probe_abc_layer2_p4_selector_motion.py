from tools.probe_abc_layer2_p4_selector_motion import build_rows


def test_build_rows_smoke() -> None:
    rows = build_rows(
        cases_spec="149:94:84:53",
        h_values=(0, 1, 2),
        include_rows=None,
    )

    assert len(rows) == 3
    first = rows[0]
    second = rows[1]

    assert first["Delta"] == 0
    assert first["delta"] == 1
    assert first["selector_hit"] == 1
    assert first["residue_state"].startswith("q:")
    assert first["Pi"] == 1
    assert second["Pi"] == 3
    assert second["Delta_h_tau"] == int(second["tau"]) - int(first["tau"])
    assert second["Delta_h_W"] == int(second["W"]) - int(first["W"])
    assert second["Delta_h_G"] == int(second["G=tau-W"]) - int(first["G=tau-W"])


def test_build_rows_nonconsecutive_h_leaves_delta_blank() -> None:
    rows = build_rows(
        cases_spec="149:94:84:53",
        h_values=(0, 2),
        include_rows=None,
    )

    assert len(rows) == 2
    assert rows[1]["Delta_h_tau"] == ""
    assert rows[1]["Delta_h_W"] == ""
    assert rows[1]["Delta_h_G"] == ""
