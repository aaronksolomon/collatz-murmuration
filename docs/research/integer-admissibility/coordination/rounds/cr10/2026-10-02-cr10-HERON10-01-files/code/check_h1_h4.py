#!/usr/bin/env python3
"""Fixed finite arithmetic checks for CR10 HERON10/01; not a cycle search."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import time

WEIGHTS = (243, 162, 108, 216, 144, 96, 192)
LABELS = ('c0', 'c1', 'c2', 'e0', 'g0', 'i0', 'j0')
MAX_VISITED = 200
MAX_SECONDS = 10


def fraction_text(value: F) -> str:
    assert value.numerator.bit_length() <= 64
    assert value.denominator.bit_length() <= 64
    return f'{value.numerator}/{value.denominator}'


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    memory_limit = 'unsupported'
    try:
        import resource
        soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        limit = 256 * 1024 * 1024
        if hard != resource.RLIM_INFINITY:
            limit = min(limit, hard)
        resource.setrlimit(resource.RLIMIT_AS, (limit, hard))
        memory_limit = str(limit)
    except (ImportError, OSError, ValueError):
        pass

    started = time.monotonic()
    result = {
        'status': 'partial', 'visited': 0, 'subset_count': 0,
        'depth_case_count': 0, 'memory_limit_bytes': memory_limit,
        'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'fixed arithmetic only; no row, parent or positive-zero witness',
        'pins': {}, 'quotients': {},
    }

    def save() -> None:
        result['elapsed_seconds'] = round(time.monotonic() - started, 6)
        temporary = args.output.with_suffix('.tmp')
        temporary.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
        temporary.replace(args.output)

    def visit() -> None:
        result['visited'] += 1
        assert result['visited'] <= MAX_VISITED, 'candidate cap exceeded'
        assert time.monotonic() - started <= MAX_SECONDS, 'wall cap exceeded'

    try:
        residues: dict[int, int] = {}
        masses: dict[int, int] = {}
        for mask in range(1 << len(WEIGHTS)):
            visit()
            mass = sum(w for i, w in enumerate(WEIGHTS) if mask & (1 << i))
            residue = mass % 128
            assert residue not in residues, (mask, residues.get(residue), residue)
            residues[residue] = mask
            masses[mask] = mass
            result['subset_count'] += 1
            if result['subset_count'] % 32 == 0:
                save()
        expected = {
            510: ('c1', 'c2', 'g0', 'i0'),
            288: ('i0', 'j0'), 96: ('i0',), 0: (),
        }
        for target, labels in expected.items():
            mask = residues[target % 128]
            decoded = tuple(x for i, x in enumerate(LABELS) if mask & (1 << i))
            assert decoded == labels and masses[mask] == target
            result['pins'][str(target)] = list(decoded)
        assert (-(2 * 6561 + 704) - 510) % 128 == 0
        for q, target in ((30, 288), (222, 96), (1342, 0)):
            assert (-(6561 * (q + 2) + 704) - target) % 128 == 0
        result['decoder_sha256'] = hashlib.sha256(
            json.dumps(residues, sort_keys=True).encode()).hexdigest()

        h, a = F(704, 6561), F(19, 243)
        for q in (16414, 49182):
            feasible, rejected = [], []
            for beta in range(2, 21)):
                visit()
                result['depth_case_count'] += 1
                G = 1 << (beta - 2)
                if q <= G:
                    rejected.append(beta)
                    continue
                lower = max(h / 2, (G + a) / (q + 1 - G))
                upper = min(h, F(G, q - G))
                if lower < upper:
                    feasible.append({
                        'beta': beta, 'G': G,
                        'lower': fraction_text(lower),
                        'lower_closed': lower > h / 2,
                        'upper': fraction_text(upper), 'upper_closed': False,
                    })
                else:
                    rejected.append(beta)
            result['quotients'][str(q)] = {
                'feasible_continuous_intervals': feasible,
                'rejected_beta_values': rejected,
            }
            save()
        assert result['quotients']['16414']['feasible_continuous_intervals'] == []
        feasible_49182 = result['quotients']['49182']['feasible_continuous_intervals']
        assert [item['beta'] for item in feasible_49182] == [14]
        assert 49182 % 24 == 6  # R=2, even beta, omitted root residue 2 is licensed.

        assert F(7265, 6561) < F(10, 9)
        assert 1 + 14 * F(13, 243) == F(425, 243) > F(10, 9) ** 5
        assert 3 ** 14 > 2 ** 22
        # All beta: G is a power of 2, hence <=1024 or >=2048.
        assert F(262, 19) * 1024 < 16414
        assert F(7265, 704) * 2048 > 16415
        result['all_depth_q16414_certificate'] = {
            'G_le_1024_upper_Q_over_D': fraction_text(F(262, 19) * 1024),
            'G_ge_2048_lower_Q_over_D': fraction_text(F(7265, 704) * 2048),
        }
        assert result['visited'] == 166
        result['status'] = 'complete'
        result['claims'] = {
            'H1_arithmetic': 'passed; semantic geometry review still required',
            'H2_fixed_inequalities': 'passed',
            'H4_q16414': 'prior-incompatible at every return depth',
            'H4_q49182': 'nonempty continuous interval only; not an actual row',
        }
        save()
        print(json.dumps(result, indent=2, sort_keys=True))
    except BaseException as exc:
        result['status'] = 'failed_or_interrupted'
        result['error'] = f'{type(exc).__name__}: {exc}'
        save()
        raise


if __name__ == '__main__':
    main()
