from math import gcd

from collatz.sr03_wave3_examples import reuse_sharpness, signed_floor_pair


def test_reuse_crt_divisor_and_exact_central_descent():
    for exponent in (2, 8, 20):
        example = reuse_sharpness(exponent)
        odds = [v for v in example.values if v % 2]
        assert len(odds) == 4
        assert len(set(odds)) == 4
        assert (3 * odds[1] + 1) // 2**exponent == odds[2]
        assert gcd(odds[1], odds[3]) % (2**exponent + 3) == 0


def test_signed_pair_sharpness_native_merger():
    for exponent in (2, 8, 20):
        a, b = signed_floor_pair(exponent)
        assert len(a.word) == len(b.word) == exponent + 5
        assert a.word.count("1") == b.word.count("1") == 3
        assert a.values[-1] == b.values[-1] == 11
        assert all(x != y for x, y in zip(a.values[:-1], b.values[:-1]))
        assert a.values[-2] == 7
