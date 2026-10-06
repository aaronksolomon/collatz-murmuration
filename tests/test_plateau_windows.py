from __future__ import annotations

import pytest

from collatz.plateau_windows import analyze_plateau_windows, bridge_defect


def test_modular_windows_recover_knight_plateau_count() -> None:
    diagnostics = analyze_plateau_windows((0, 0, 1, 0, 1, 0), u=5, z=3)

    assert diagnostics.step == 2
    assert diagnostics.defect == (0, 1, -1, 1, -1)
    assert diagnostics.window_starts == (0, 2, 4, 1)
    assert diagnostics.window_sums == (1, 0, -1, 0)
    assert diagnostics.local_support_count == 4
    assert diagnostics.active_window_count == 4
    assert diagnostics.cancellation_count == 2
    assert diagnostics.window_l1 == 2
    assert diagnostics.plateau_count == 3


def test_same_native_run_count_can_have_different_window_cancellation() -> None:
    low_k = analyze_plateau_windows((0, 0, 0, 1, 0, 0, 1, 0), u=7, z=5)
    high_k = analyze_plateau_windows((0, 0, 0, 1, 1, 1, 1, 0), u=7, z=5)

    assert low_k.step == high_k.step == 3
    assert (low_k.local_support_count, low_k.active_window_count, low_k.cancellation_count) == (4, 6, 4)
    assert (high_k.local_support_count, high_k.active_window_count, high_k.cancellation_count) == (2, 5, 0)
    assert low_k.plateau_count == 3
    assert high_k.plateau_count == 6


@pytest.mark.parametrize(
    ("bridge", "u", "z"),
    [
        ((0, 1, 0), 2, 0),
        ((0, 1, 0), 2, 1),
        ((0, 1, 0, 0), 3, 0),
        ((0, 1, 0, 0), 3, 2),
    ],
)
def test_invalid_bridge_or_row_is_rejected(bridge: tuple[int, ...], u: int, z: int) -> None:
    if (u, z) in {(2, 1), (3, 2)}:
        bridge = (*bridge[:-1], 1)
    with pytest.raises(ValueError):
        analyze_plateau_windows(bridge, u=u, z=z)


def test_bridge_defect_rejects_negative_height() -> None:
    with pytest.raises(ValueError, match="nonnegative"):
        bridge_defect((0, -1, 0))
