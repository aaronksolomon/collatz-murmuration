"""Five fixed root-branch envelopes; four new rational words, no integer census."""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import signal
import sys
import time
from pathlib import Path
import root_probe as base


def main(phase_a: Path, output: Path) -> None:
    signal.alarm(30)
    sys.set_int_max_str_digits(100000)
    started = time.monotonic()
    output.mkdir(parents=True, exist_ok=False)
    n, u = base.N, base.U
    powers = [1]
    for _ in range(u):
        powers.append(3*powers[-1])
    D = (1 << n)-powers[u]
    b = [(n*t)//u for t in range(u)]
    C = sum(powers[u-1-t] << b[t] for t in range(u))
    base.require((1 << 1054) < powers[665], "lower-neighbor bracket")
    base.require(665*n-1054*u == 2, "determinant-two row")
    base.require(665*485-1054*306 == 1, "unimodular solution basis")
    old = [json.loads(line) for line in (phase_a/'evidence.jsonl').read_text().splitlines()]
    saved = next(x for x in old if x.get('name') == 'first_hit_B_then_grouped_G')
    rows = []
    with (output/'branch-evidence.jsonl').open('x') as stream:
        for i in range(5):
            j, a = 485+1054*i, 306+665*i
            ell, v = n-j, u-a
            DP, DS = (1 << j)-powers[a], (1 << ell)-powers[v]
            positions = [powers[t].bit_length()-1 for t in range(a)]
            P = base.word_from_positions(j, positions)
            G = [1]*v + [0]*(ell-v)
            CP, CS = base.affine_numerator(P), powers[v]-(1 << v)
            # Direct composition cross-check for the two affine polynomials.
            base.require(CP == sum(powers[a-1-t] << positions[t] for t in range(a)),
                         'prefix affine mismatch')
            base.require(CS == base.affine_numerator(G), 'grouped suffix mismatch')
            base.require(DP > 0 and DS > 0, 'subblock is not subcritical')
            gap_numerator = DS*CP-DP*CS
            root_numerator = powers[v]*CP+(1 << j)*CS
            canonical_numerator = root_numerator+gap_numerator
            base.require(gap_numerator > 0, 'missing attained minimum hypothesis')
            base.require(u*j-n*a == 9-2*i, 'wrong canonical-walk excess')
            odds = 0
            for k, bit in enumerate(P, 1):
                odds += bit
                if k < j:
                    base.require(powers[odds] > (1 << k), 'not first crossing')
            if i == 4:
                # Reuse the exact saved Phase A profile; do not generate it again.
                evidence = saved
                summary = saved['summary']
                base.require(saved['bits'] == ''.join(map(str, P+G)), 'saved word changed')
                base.require(int(saved['root_numerator']) == root_numerator, 'saved root changed')
                checked = 0
            else:
                summary, evidence = base.check_profile('branch_'+str(i), P+G, D, C, b)
                checked = n
            base.require(summary['minimum_phase'] == 0 and summary['canonical_phase'] == j,
                         'root-branch placement')
            base.require(int(evidence['minimum_numerator']) == root_numerator,
                         'minimum numerator')
            base.require(int(evidence['canonical_numerator']) == canonical_numerator,
                         'sharp gap not attained')
            base.require(summary['minimum_rooted_canonical_cap_violations'] == [[a,j,b[a]]],
                         'more than one cap violation')
            multiple_four_max = 4*(gap_numerator//(4*D))
            row = {
                'i': i, 'prefix_steps': j, 'prefix_odds': a,
                'centered_walk_excess': 9-2*i,
                'sharp_gap_approx': base.approximate(gap_numerator, D),
                'sharp_gap_floor': gap_numerator//D,
                'ordinary_integer_gap_max_multiple_of_four': multiple_four_max,
                'ordinary_integer_gap_choices': multiple_four_max//4,
                'AOP_R21_nonnegative_suffix_gap_approx': base.approximate(DS*CP, D),
                'AOP_R21_nonnegative_suffix_gap_floor': (DS*CP)//D,
                'minimum_positive_suffix_correction_approx': base.approximate(DP*CS, D),
                'integer_noncanonical_minimum_ceiling': (CP-4*(1 << j))//DP,
                'integer_unit_gap_only_minimum_ceiling': (CP-(1 << j))//DP,
                'attaining_rational_minimum_approx': base.approximate(root_numerator, D),
                'attaining_rational_canonical_root_approx': base.approximate(canonical_numerator, D),
                'root_is_integer': math.gcd(root_numerator, D) == D,
                'new_profile_transitions': checked,
                'source_word_sha256': summary['word_sha256'],
                'phase_numerators_sha256': summary['phase_numerators_sha256'],
            }
            stream.write(json.dumps({'row': row, 'gap_numerator': str(gap_numerator),
                                     'prefix_numerator_max': str(CP),
                                     'suffix_numerator_min': str(CS),
                                     'profile': evidence if checked else 'reuse Phase A BG'},
                                    sort_keys=True)+'\n')
            stream.flush()
            rows.append(row)
            print(json.dumps(row, sort_keys=True), flush=True)
    summary = {
        'status': 'PASS: all five rational sharp endpoints attained',
        'author_check_not_independent_review': True,
        'n': n, 'u': u, 'lower_neighbor': [1054,665], 'neighbor_determinant': 2,
        'rows': rows,
        'maximum_ordinary_integer_noncanonical_gap': max(x['ordinary_integer_gap_max_multiple_of_four'] for x in rows),
        'maximum_integer_noncanonical_minimum': max(x['integer_noncanonical_minimum_ceiling'] for x in rows),
        'work': {'new_rational_profile_transitions': sum(x['new_profile_transitions'] for x in rows),
                 'reused_saved_profiles': 1, 'ordinary_integer_starts': 0,
                 'elapsed_seconds': round(time.monotonic()-started, 6)},
        'sha256': {'branch_probe.py': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   'root_probe.py_imported': hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest(),
                   'phase_A_evidence.jsonl': hashlib.sha256((phase_a/'evidence.jsonl').read_bytes()).hexdigest(),
                   'branch-evidence.jsonl': hashlib.sha256((output/'branch-evidence.jsonl').read_bytes()).hexdigest()},
    }
    with (output/'branch-summary.json').open('x') as stream:
        json.dump(summary, stream, indent=2)
        stream.write('\n')
    print('PASS '+str(output/'branch-summary.json'), flush=True)
    signal.alarm(0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--phase-a', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    main(args.phase_a, args.out)
