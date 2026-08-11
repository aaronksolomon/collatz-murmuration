from tools.probe_sza_adaptive_windows import parse_arcs
from tools.probe_sza_window_gluing_holonomy import (
    all_proper_windows,
    reconstruct_and_defects,
)

ARCS = (
    '[{"A":256,"B":243,"index":0,"phases":[6,7,8,9,10],"q":347,"start":6,"stop":11},'
    '{"A":8,"B":9,"index":1,"phases":[11,12],"q":5,"start":11,"stop":13},'
    '{"A":8,"B":9,"index":2,"phases":[13,14],"q":5,"start":13,"stop":15},'
    '{"A":8192,"B":6561,"index":3,"phases":[15,16,0,1,2,3,4,5],"q":35293,"start":15,"stop":6}]'
)


def test_target_all_window_intersection_and_holonomy() -> None:
    arcs = parse_arcs(ARCS)
    windows = all_proper_windows(arcs, entrance_index=1, cap=7053)
    assert len(windows) == 3
    common = set(windows[0]["candidates"])
    for window in windows[1:]:
        common.intersection_update(window["candidates"])
    assert common == {251}
    amplitudes, defects = reconstruct_and_defects(arcs, entrance_index=1, amplitude=251)
    assert amplitudes == (263, 251, 283, 319)
    assert defects == (0, 0, 0, 26244)
