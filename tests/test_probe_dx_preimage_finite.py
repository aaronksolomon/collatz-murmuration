import io
import time

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_preimage_cover import PreimageMap, TernaryCover
from tools.probe_dx_preimage_finite import forest_panel, lower_survives


def test_lower_barrier_is_not_finite_weight_completion():
    assert lower_survives(1023, 8, 5, 3)


def test_complete_small_forest_counts_all_representatives(tmp_path):
    cover = TernaryCover()
    cover.insert(PreimageMap("1", 1, 1, 2))
    cover.insert(PreimageMap("110", 2, 3, 4))
    output = Stream(tmp_path, {"test": True})
    try:
        row = forest_panel(100, 63, 10, {3: cover}, output, io.StringIO(), time.monotonic() + 10)[0]
    finally:
        output.close("test_done")
    roots = [x for x in range(3, 1024, 4) if lower_survives(x, 10, 100, 63)]
    primitives = [x for x in roots if cover.lookup(x) is None]
    assert row["survivors"] == len(roots)
    assert row["primitives"] == len(primitives)
    assert row["covered"] + row["primitives"] == row["survivors"]
    assert all(x in primitives for x in roots if x % 3 == 0)
