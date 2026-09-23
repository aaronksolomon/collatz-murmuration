"""Independent arbitrary-precision check of a reference-head root panel.

Default: the complete common 59-bit panel (65,536 roots).
Examples:
  python verify_small.py
  python verify_small.py --exact-shift 67
  python verify_small.py --exact-shift 65

The C++ verifier is supplied for the complete 48-bit panel.
"""
from __future__ import annotations
import argparse
import json
from collections import Counter


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--bits', type=int, default=59)
    group.add_argument('--exact-shift', type=int)
    args = parser.parse_args()
    s = args.exact_shift
    b = s + 1 if s is not None else args.bits
    if not 48 <= b <= 75:
        parser.error('The supported precision range is 48 through 75.')
    modulus = 1 << b
    target = (1 << s) if s is not None else 0
    entrance = (target - 1568693) * pow(7153, -1, modulus) % modulus
    if entrance <= 0:
        raise AssertionError('Expected a nonzero entrance residue.')
    histogram: Counter[int] = Counter()
    count = 0
    for x in range(entrance, 1 << 75, modulus):
        value, score = x, 0
        for depth in range(1, 483):
            odd = value & 1
            score += 65 * odd - 41
            value = (3 * value + 1) // 2 if odd else value // 2
            if score <= 0:
                histogram[depth] += 1
                break
        else:
            raise AssertionError(f'Unrejected root {x}')
        count += 1
    expected = 1 << (75 - b)
    if count != expected or sum(histogram.values()) != count:
        raise AssertionError('Incomplete root coverage.')
    print(json.dumps({'status': 'PASS', 'common_bits': None if s is not None else b,
                      'exact_shift': s, 'entrance': entrance, 'modulus': modulus,
                      'count': count, 'max_depth': max(histogram),
                      'histogram': dict(sorted(histogram.items()))}, indent=2))


if __name__ == '__main__':
    main()
