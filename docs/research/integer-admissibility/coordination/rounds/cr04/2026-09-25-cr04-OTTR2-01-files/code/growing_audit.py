#!/usr/bin/env python3
"""Exact bounded checks for OTTR2 O5/O6; no row or original-root search."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from math import comb
from pathlib import Path
import platform
import sys
from typing import Any

RATIOS = (F(10, 19), F(14, 23), F(20, 29), F(28, 37))


def save(path: Path, result: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    temporary.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result: dict[str, Any] = {
        'object': 'OTTR2/01 OAF3K-R0; O5/O6', 'status': 'running',
        'python': sys.version, 'platform': platform.platform(),
        'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Count classes and coefficient inventories; not selected SG3 rows or integer root tuples.',
    }
    save(args.output, result)
    try:
        count_rows = []
        for K in range(2, 13):
            A, N = 2*K-1, K+1
            classes = 0
            lower_min: F | None = None
            upper_min: F | None = None
            for Q in range(K+1):
                P = 2*Q
                for aneg in range(min(P, A)+1):
                    for apos in range(min(Q, A-aneg)+1):
                        acent = A-aneg-apos
                        bneg, bpos = P-aneg, Q-apos
                        bcent = N-bneg-bpos
                        if bcent < 0:
                            continue
                        assert acent+bcent == 3*(K-Q)
                        emin = acent + apos/(1-RATIOS[0])
                        smin = bneg + bcent*RATIOS[0]
                        smax = bneg + bcent*RATIOS[-1]
                        lower, upper = smin-1, 1+2*emin-smax
                        assert lower >= 0 and upper >= 0
                        lower_min = lower if lower_min is None else min(lower_min, lower)
                        upper_min = upper if upper_min is None else min(upper_min, upper)
                        classes += 1
            count_rows.append({'K': K, 'components': 3*K, 'count_classes': classes,
                               'minimum_lower_slack': str(lower_min),
                               'minimum_upper_slack': str(upper_min)})
        result['count_class_cuts'] = {
            'K_min': 2, 'K_max': 12, 'rows': count_rows,
            'total_classes': sum(r['count_classes'] for r in count_rows),
            'method': 'Exact separable coefficient extrema for each six-count class.', 'failures': 0,
        }
        save(args.output, result)
        print('count classes checked:', result['count_class_cuts']['total_classes'], flush=True)

        inventory_rows = []
        for K in range(2, 13):
            m, N = 3*K, K+1
            gamma = F(2*K-1, 2*N)
            assert gamma == F(1, 2) + F(N-3, 2*N)
            assert 2*N*gamma == 2*K-1
            inventories = 0
            smallest: F | None = None
            for n0 in range(m+1):
                for n1 in range(m-n0+1):
                    for n2 in range(m-n0-n1+1):
                        n3 = m-n0-n1-n2
                        ns = (n0, n1, n2, n3)
                        below = n0+n1 >= N
                        candidates = (0, 1) if below else (2, 3)
                        assert sum(ns[i] for i in candidates) >= N
                        need = N
                        theta_sum = F(0)
                        for i in candidates:
                            take = min(need, ns[i])
                            theta_sum += take*RATIOS[i]
                            need -= take
                        assert need == 0
                        score = F(3, 2*N)*theta_sum
                        gap = 1-score if below else score-1
                        assert gap >= F(1, 29)
                        if below:
                            assert gap >= F(2, 23)
                        smallest = gap if smallest is None else min(smallest, gap)
                        inventories += 1
            assert inventories == comb(m+3, 3)
            inventory_rows.append({'K': K, 'components': m, 'inventories': inventories,
                                   'minimum_normalized_violation': str(smallest)})
        result['coefficient_inventory_targets'] = {
            'K_min': 2, 'K_max': 12, 'rows': inventory_rows,
            'total_inventories': sum(r['inventories'] for r in inventory_rows),
            'failures': 0,
        }
        save(args.output, result)
        print('coefficient inventories checked:', result['coefficient_inventory_targets']['total_inventories'], flush=True)

        K, N, U = 80, 81, 9
        gamma = F(53, 54)
        V = [14]*23 + [20]*58
        theta = [F(v, U+v) for v in V]
        weights = [F(3, 2*N)*t for t in theta]
        assert sum(theta) == 54 and sum(weights) == 1
        assert N == 27*sum((F(1, U+v) for v in V), F(0))
        for i, v in enumerate(V):
            reconstructed = sum((w*(U if i == j else -v)
                                 for j, w in enumerate(weights)), F(0))
            assert reconstructed == -gamma*v
        assert 159+sum(weights) == 160
        assert sum((1-w for w in weights), F(0)) == 80
        result['projection_cancellation_certificate'] = {
            'K': K, 'components': 240, 'A_size': 159, 'B_size': N,
            'gamma': str(gamma), 'theta_sum': str(sum(theta)),
            'atoms': 81, 'per_atom_negative_count': 160, 'per_atom_positive_count': 80,
            'atom_definition': 'All A negative; exactly indexed B component negative, all other B positive.',
            'groups': [
                {'B_indices_inclusive': [0, 22], 'U': U, 'V': 14, 'atom_weight': str(weights[0])},
                {'B_indices_inclusive': [23, 80], 'U': U, 'V': 20, 'atom_weight': str(weights[23])},
            ],
            'reconstructed_B_coordinates': 81, 'failures': 0,
            'boundary': 'Permitted local coefficient inventory; no globally selected record or root is asserted.',
        }
        result['status'] = 'completed'
        result['total_failures'] = 0
        save(args.output, result)
        print('81-atom exact projection cancellation checked; completed', flush=True)
    except Exception as exc:
        result['status'] = 'failed'
        result['error'] = f'{type(exc).__name__}: {exc}'
        save(args.output, result)
        raise


if __name__ == '__main__':
    main()
