from tools.probe_tra_sync_prefix import prefix_window


def test_known_prefix_window_can_reject_surviving_base() -> None:
    outcome = prefix_window("11010110111", 107, 4478976, 312, 107)
    assert outcome["first_failure"]["j"] == 11
    assert outcome["first_failure"]["state"] == 350
    assert outcome["prefix_progression"]["count"] == 0


def test_expanded_window_retains_known_prefix() -> None:
    outcome = prefix_window("11010110111", 107, 4478976, 400, 107)
    assert outcome["first_failure"] is None
    assert outcome["prefix_progression"]["count"] == 1


def test_short_even_prefix() -> None:
    outcome = prefix_window("00", 4, 8, 10, 4)
    assert [r["state"] for r in outcome["states"]] == [4, 2, 1]
    assert outcome["prefix_progression"]["count"] == 1
