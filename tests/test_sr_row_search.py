from collatz.sr_row_search import endpoint_gate, source_interval, trace, verify_finite_caps, verify_word


def test_finite_caps_are_exact():
    verify_finite_caps()


def test_interval_matches_integer_predicate():
    for y in (1, 3, 999_999, 1_000_000, 2_000_001, 10**12):
        lo, hi = source_interval(y)
        for x in range(max(3, lo - 2), min(hi + 3, lo + 10)):
            assert (lo <= x <= hi) == (abs(x - y) * 1_000_000 <= x)
        assert abs(hi + 1 - y) * 1_000_000 > hi + 1


def test_native_replay_and_stopping():
    r = trace(3, 5)
    v = verify_word(trace(3, 5))
    assert v["native_residue"] == 3
    assert (r.word, r.end, r.odd_count) == ("11000", 1, 2)
    assert trace(3, 100).hit_one
    assert endpoint_gate(10**10, 10**10 + 1)
    assert not endpoint_gate(10**10, 10**10 + 10**5)
