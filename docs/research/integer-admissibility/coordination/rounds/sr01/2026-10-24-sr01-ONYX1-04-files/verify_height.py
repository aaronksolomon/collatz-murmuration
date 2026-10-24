#!/usr/bin/env python3
"""Read-only same-author check of five height bounds from compact repo data."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    data = json.loads((root/'height-bounds.json').read_text())
    certificate = json.loads((root/'certificate.json').read_text())
    n, u = data['row']
    assert (n, u) == (10456, 6597)
    powers = [1]
    for _ in range(u):
        powers.append(3*powers[-1])
    D = (1 << n) - powers[u]
    for row, source in zip(data['bounds'], certificate['profiles'], strict=True):
        h, N, K = row['h'], row['N'], row['K']
        assert [N,K] == [485+1054*h,306+665*h]
        # Direct weighted sum rather than the producer's saved numerator input.
        R = sum(powers[K-1-t] << (powers[t].bit_length()-1) for t in range(K))
        B, A = 1 << N, powers[K]
        r, v = n-N, u-K
        F, C = 1 << r, powers[v]
        loss = 256*powers[K-7]
        denominator = B-A
        old_numerator = R-4*B
        numerator = old_numerator-loss
        height = row['integer_loss_minimum_ceiling']
        assert height*denominator <= numerator < (height+1)*denominator
        assert old_numerator//denominator == row['old_minimum_ceiling']
        assert hashlib.sha256(str(numerator).encode()).hexdigest() == row['height_numerator_sha256']
        assert hashlib.sha256(str(denominator).encode()).hexdigest() == row['height_denominator_sha256']
        E = (F-C)*R-denominator*(C-(1 << v))
        old_gap, new_gap = 4*(E//(4*D)), 4*((E-(F-C)*loss)//(4*D))
        assert old_gap == row['old_multiple_of_four_gap_ceiling']
        assert new_gap == row['integer_loss_multiple_of_four_gap_ceiling']
        assert [h,N,K] == [source['h'],source['N'],source['K']]
    assert max(r['integer_loss_minimum_ceiling'] for r in data['bounds']) == 836618
    report = {'status':'PASS_AUTHOR_HEIGHT_CHECK','noncoauthor_review':False,
              'fixed_expressions_checked':5,'new_trajectories':0,
              'noncanonical_minimum_ceiling':836618,
              'height_bounds_sha256':hashlib.sha256((root/'height-bounds.json').read_bytes()).hexdigest(),
              'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
