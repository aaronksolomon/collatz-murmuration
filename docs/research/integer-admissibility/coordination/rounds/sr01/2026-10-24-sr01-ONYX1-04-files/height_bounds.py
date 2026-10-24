#!/usr/bin/env python3
"""Five preregistered height expressions; no words or trajectories generated."""
from __future__ import annotations
import hashlib
import json
import signal
import time
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    def expired(*_: object) -> None:
        raise TimeoutError('Phase C 25-second guard')
    signal.signal(signal.SIGALRM, expired)
    signal.alarm(25)
    started = time.monotonic()
    saved = json.loads((ROOT / 'evidence.json').read_text())
    loss = json.loads((ROOT / 'head-loss.json').read_text())
    n, u = saved['row']
    alpha = Fraction(*loss['minimum_normalized_loss'])
    D = 2**n - 3**u
    expected = [68143, 234580, 416561, 616368, 836756]
    rows = []
    for h, source in enumerate(saved['profiles']):
        N, K = source['first_hit_length'], source['first_hit_odd_count']
        R = int(source['prefix_maximum_numerator'])
        r, v = n - N, u - K
        A, B, C, F = 3**K, 2**N, 3**v, 2**r
        dp, ds = B - A, F - C
        L = C - 2**v
        decrement = alpha * A
        assert decrement.denominator == 1
        old_numerator = R - 4*B
        new_numerator = old_numerator - decrement.numerator
        old_height, new_height = old_numerator // dp, new_numerator // dp
        assert old_height == expected[h]
        assert new_height*dp <= new_numerator < (new_height+1)*dp
        assert old_height*dp <= old_numerator < (old_height+1)*dp
        old_gap_numerator = ds*R - dp*L
        new_gap_numerator = old_gap_numerator - ds*decrement.numerator
        old_gap = 4*(old_gap_numerator // (4*D))
        new_gap = 4*(new_gap_numerator // (4*D))
        assert new_gap <= old_gap
        rows.append({'h': h, 'N': N, 'K': K,
                     'old_minimum_ceiling': old_height,
                     'integer_loss_minimum_ceiling': new_height,
                     'ceiling_reduction': old_height-new_height,
                     'old_multiple_of_four_gap_ceiling': old_gap,
                     'integer_loss_multiple_of_four_gap_ceiling': new_gap,
                     'exact_height_floor_checks': 'PASS',
                     'height_numerator_sha256': hashlib.sha256(str(new_numerator).encode()).hexdigest(),
                     'height_denominator_sha256': hashlib.sha256(str(dp).encode()).hexdigest()})
    result = {'status': 'HEIGHT_GAIN_AUTHOR_CHECKED', 'row': [n,u],
              'alpha': [alpha.numerator, alpha.denominator], 'bounds': rows,
              'noncanonical_minimum_upper': max(x['integer_loss_minimum_ceiling'] for x in rows),
              'maximum_nonzero_root_gap': max(x['integer_loss_multiple_of_four_gap_ceiling'] for x in rows),
              'new_integer_transitions': 0, 'new_rational_transitions': 0,
              'new_words': 0, 'noncoauthor_review': False,
              'source_evidence_sha256': hashlib.sha256((ROOT/'evidence.json').read_bytes()).hexdigest(),
              'source_head_loss_sha256': hashlib.sha256((ROOT/'head-loss.json').read_bytes()).hexdigest(),
              'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'elapsed_seconds': time.monotonic()-started}
    with (ROOT/'height-bounds.json').open('x', encoding='utf-8') as f:
        json.dump(result, f, indent=2); f.write('\n')
    signal.alarm(0)
    print(json.dumps(result, indent=2), flush=True)

if __name__ == '__main__':
    main()
