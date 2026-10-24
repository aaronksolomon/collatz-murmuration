"""One exact IA-R2.22 threshold comparison; no trajectory or parameter search."""
from __future__ import annotations
import argparse
import hashlib
import json
import signal
import time
from pathlib import Path


def integer_hash(value: int) -> str:
    return hashlib.sha256(value.to_bytes((value.bit_length()+7)//8, 'big')).hexdigest()


def main(phase_a: Path, output: Path) -> None:
    signal.alarm(30)
    started = time.monotonic()
    with (phase_a/'evidence.jsonl').open() as stream:
        data = json.loads(next(stream))
    n, u, j, a, bound = 10456, 6597, 4701, 2966, 960484
    C, D = int(data['C']), int(data['D'])
    if data['n'] != n or data['u'] != u or (n*a)//u+1 != j:
        raise ValueError('Wrong row or candidate prefix')
    if not 0 < C < bound*D or not 3**a < 2**j:
        raise ValueError('Required source cap/candidate positivity failed')
    left = (3*bound+1)**a
    right = (1 << j)*bound**a
    verdict = left > right
    result = {
        'status': 'CONFIRMED' if verdict else 'INCONCLUSIVE',
        'author_check_not_independent_review': True,
        'n': n, 'u': u, 't': a, 'floor_nt_u_plus_one': j,
        'comparison_height': bound,
        'canonical_cap_strictly_below_height': C < bound*D,
        'exact_predicate': '(3*960484+1)^2966 > 2^4701 * 960484^2966',
        'predicate_true': verdict,
        'conclusion': 'IA-R2.22 exact threshold > 960484 > C/D' if verdict else 'No threshold conclusion from this single comparison',
        'operand_bit_lengths': [left.bit_length(), right.bit_length()],
        'operand_sha256': [integer_hash(left), integer_hash(right)],
        'work': {'integer_comparisons': 1, 'transitions': 0,
                 'elapsed_seconds': round(time.monotonic()-started, 6)},
        'sha256': {'prior_compare.py': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   'phase_A_evidence.jsonl': hashlib.sha256((phase_a/'evidence.jsonl').read_bytes()).hexdigest()}
    }
    with output.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2), flush=True)
    signal.alarm(0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--phase-a', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    main(args.phase_a, args.out)
