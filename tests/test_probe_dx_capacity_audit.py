from tools.probe_dx_capacity_audit import score_representative
from tools.probe_dx_family_lab import Row, word_from_bridge
from tools.probe_dx_small_atlas import cylinder_filters


def test_representative_scoring_replays_the_same_bridge():
    row = Row(13, 8)
    bridge = (0,) * 9
    word = word_from_bridge(row, bridge)
    record = score_representative(row, 5, word)
    assert record["rho"] == row.rho_mech
    assert record["phase"] == row.rho_mech % row.d
    assert record["capacity_depth"] == cylinder_filters(row, bridge, 5)["capacity_depth"]
