"""Independent finite controls for negative-prefix capture and deletion."""

from fractions import Fraction

from tools.probe_tra_c55_ceil import direct_need, pair
from tools.probe_tra_head import positions
from tools.probe_tra_head_full import admitted_head, decode_head, head_lifts
from tools.probe_tra_negative import audit_head, candidate, magnitude_range, slope, step, terminal_catalogue


def test_catalogue_and_cycle():
    catalogue = terminal_catalogue()
    assert len(catalogue) == 17
    assert catalogue[5] == "01101111"
    assert [sum(w.count("1") == e for w in catalogue.values()) for e in range(2, 9)] == [4, 4, 3, 3, 2, 1, 0]
    assert (step(-7), step(-10), step(-5)) == (-10, -5, -7)


def test_shrinking_slope_exact_bracket():
    for k in (2, 9, 32, 102, 512):
        x = slope(k)
        assert 2**x.numerator > 3**x.denominator
        q = 1 << ((2 * k + 3) - 1).bit_length()
        a = (3**q).bit_length()
        assert 2 ** (a - 1) < 3**q < 2**a
        assert q >= 2 * k + 3


def test_complete_negative_decoder_against_numerators():
    catalogue = terminal_catalogue()
    for k in (2, 4):
        x = slope(k)
        expected = set()
        for value in head_lifts(k):
            word = decode_head(value, k)
            if word is not None and admitted_head(k, value, word) is not None and direct_need(word, x) <= 10:
                expected.add(word)
        lower = positions("101" * k + "1001100")
        found = set()
        for magnitude in magnitude_range(k, x, 10):
            word, _ = candidate(k, magnitude, x, 10, catalogue, lower)
            if word:
                found.add(word)
        assert found == expected


def test_capture_and_exception_controls():
    catalogue = terminal_catalogue()
    x = Fraction(65, 41)
    old = pair(9, 5)[1][:37]
    row = audit_head(9, old, x, Fraction(10), x, Fraction(10), catalogue)
    assert row["terminal_magnitude"] == 5
    assert row["loop_count"] > 0
    assert row["frozen_valid"]
    exception = "0010110010000011101111"
    row = audit_head(4, exception, x, Fraction(20), x, Fraction(20), catalogue)
    assert row["gap"] == 405
    assert row["capture_time"] == ""
    assert row["deletion"] == "avoids"


def test_captured_deletion_terminal_gate():
    catalogue = terminal_catalogue()
    for k, x in ((10, Fraction(51, 32)), (12, Fraction(65, 41))):
        lower = positions("101" * k + "1001100")
        word, kind = candidate(k, 238, x, 6, catalogue, lower)
        assert kind == "accepted"
        row = audit_head(k, word, x, Fraction(6), x, Fraction(6), catalogue)
        terminal = (k - 1) * (3 - 2 * x) + 3 + 3 * x
        assert row["order_facet"] == ""
        assert row["frozen_valid"] == (terminal <= 6)
        previous = row["previous_head"]
        assert direct_need(previous, x) == max(direct_need(previous[:-8], x), terminal)
    assert row["frozen_valid"]


def test_deletion_baseline_identity():
    for k in range(3, 33):
        current = positions("101" * k + "1001100")
        previous = positions("101" * (k - 1) + "1001100")
        assert tuple(p - 3 for p in current[2:]) == previous
