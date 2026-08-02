from tools.probe_sdn_sheet_core import (
    PanelRow,
    add_polynomials,
    audit_bridge,
    flat_transversal_core,
    legal_bridges,
    multiply_by_bracket,
    sheet_cores,
    sheet_transversal,
)


def test_flat_transversal_core_is_exact_and_flat() -> None:
    transversal = {-12: 1, -8: 1, -4: 1}
    core = flat_transversal_core(transversal, 3)
    assert set(core.values()) <= {-1, 1}
    assert sum(core.values()) == 1
    assert multiply_by_bracket(core, 3) == transversal


def test_sheet_cores_sum_to_d_and_respect_coefficient_bound() -> None:
    bridge = (0, 1, 1, 0, 1, 1, 0)
    cores = sheet_cores(bridge, n=10, u=6)
    total = add_polynomials(*cores)
    assert len(cores) == 2
    assert all(sum(core.values()) == 1 for core in cores)
    assert sum(total.values()) == 2
    assert max(abs(value) for value in total.values()) <= 2


def test_outer_boundary_detects_literal_repetition() -> None:
    repeated = (0, 1, 1, 0, 1, 1, 0)
    heterogeneous = (0, 1, 1, 0, 1, 0, 0)
    assert audit_bridge(repeated, n=10, u=6)["repeat_boundary_ok"]
    assert audit_bridge(heterogeneous, n=10, u=6)["repeat_boundary_ok"]
    assert audit_bridge(repeated, n=10, u=6)["outer_zero"]
    assert not audit_bridge(heterogeneous, n=10, u=6)["outer_zero"]


def test_small_panel_has_no_structural_identity_failures() -> None:
    row = PanelRow(10, 6, 2)
    records = [audit_bridge(bridge, n=row.n, u=row.u) for bridge in legal_bridges(row.n, row.u, height=row.height)]
    assert records
    for record in records:
        assert record["flat_ok"]
        assert record["coefficient_bound_ok"]
        assert record["repeat_boundary_ok"]
        assert record["full_implies_reduced"]


def test_sheet_transversal_uses_each_reduced_residue_once() -> None:
    bridge = (0, 1, 1, 0, 1, 0, 0)
    for sheet in range(2):
        transversal = sheet_transversal(bridge, n=10, u=6, sheet=sheet)
        assert sorted(exponent % 3 for exponent in transversal) == [0, 1, 2]
