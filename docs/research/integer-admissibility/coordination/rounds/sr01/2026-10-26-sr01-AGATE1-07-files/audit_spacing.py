#!/usr/bin/env python3
"""Independent AGATE1 audit of ONYX1/07, using accepted, saved leaf data only.

No peer code is imported; no old cover is reconstructed; no unseen trajectory
edge is evaluated. The multiplicative comparison is AGATE's new application,
not an independent review of its own mathematics.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import signal
import sys
import time
from zipfile import ZipFile

LOW, HIGH, ROOT_HIGH = 605, 68052, 68028
GAPS = (4, 8, 12, 16, 20, 24)
LEAF_PATH = 'SR01_AGATE1_06_exact_evidence/peer-gap-review/isolated-run/leaves.jsonl'
LEAF_SHA = '5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8'


def require(ok: bool, label: str) -> None:
    if not ok:
        raise ValueError(label)


def save(path: Path, obj: object) -> None:
    with path.open('x', encoding='utf-8') as f:
        json.dump(obj, f, indent=2, sort_keys=True)
        f.write('\n')


def frac(f: Fraction) -> dict:
    return {'numerator': f.numerator, 'denominator': f.denominator,
            'approximate_only': float(f)}


def cylinder(word: str) -> int:
    a = 0
    rho = 0
    for j, digit in enumerate(word):
        b = int(digit)
        rho = (3 if b else 1) * rho + b * (1 << j)
        a += b
    mod = 1 << len(word)
    return (-rho * pow(3**a, -1, mod)) % mod


def compare(row: dict, expected: list[str]) -> None:
    values = [row['h'], row['eligible'], row['minimum_gap'],
              *[row['pairs_by_gap'][str(d)] for d in GAPS], row['pairs']]
    require(values == list(map(int, expected[:-1])),
            f"integer table mismatch at h={row['h']}")
    e = Fraction(row['expected_pairs']['numerator'], row['expected_pairs']['denominator'])
    require(abs(e-Fraction(expected[-1])) <= Fraction(1, 2000),
            f"printed expectation mismatch at h={row['h']}")


def existing_word_states(root: int, word: str) -> list[dict]:
    """Affine evaluation of the already supplied word, not an unknown edge."""
    a, rho = 0, 0
    states = [{'depth': 0, 'state': root, 'odd_sources': 0}]
    for j, digit in enumerate(word):
        b = int(digit)
        require(states[-1]['state'] % 2 == b, 'saved source parity')
        a += b
        rho = (3 if b else 1) * rho + b*(1 << j)
        numerator = 3**a*root+rho
        require(numerator % (1 << (j+1)) == 0, 'saved endpoint integrality')
        states.append({'depth': j+1, 'state': numerator // (1 << (j+1)), 'odd_sources': a})
    return states


def audit(archive: Path, expected: Path, out: Path) -> dict:
    start = time.monotonic()
    signal.alarm(30)
    resource.setrlimit(resource.RLIMIT_AS, (256*1024*1024,)*2)
    out.mkdir(exist_ok=False)
    with ZipFile(archive) as z:
        raw = z.read(LEAF_PATH)
    require(hashlib.sha256(raw).hexdigest() == LEAF_SHA, 'accepted leaf identity')
    leaves = [json.loads(line) for line in raw.splitlines()]
    require(len(leaves) == 2077, 'leaf count')
    (out/'accepted-leaves.jsonl').write_bytes(raw)
    death: dict[int, int] = {}
    words: dict[int, str] = {}
    assigned = 0
    for leaf in leaves:
        word, k = leaf['word'], len(leaf['word'])
        r = cylinder(word)
        step = 1 << k
        first = r + step*((LOW-r+step-1)//step)
        found = 0
        for x in range(first, HIGH+1, step):
            if x % 3 == 0:
                continue
            require(x % 4 == 3 and x not in death, 'unique native entrance')
            death[x] = k if leaf['action'] == 'contract' else 65
            words[x] = word
            found += 1
        require(found == leaf['count'], 'saved cylinder population')
        assigned += found
    require(assigned == len(death) == 11242, 'accepted population')
    exp = [line.split() for line in expected.read_text().splitlines() if line.strip()]
    require(len(exp) == 65 and all(len(r) == 11 for r in exp), 'expected table format')
    all_roots = sorted(death)
    rows = []
    membership_checks = 0
    q = Fraction(1 << 485, 3**306)
    pair_at60 = []
    for h in range(65):
        roots = [x for x in all_roots if death[x] > h]
        alive = set(roots)
        counts = {}
        for d in GAPS:
            pairs = [(x, x+d) for x in roots if x <= ROOT_HIGH and x+d in alive]
            membership_checks += sum(x <= ROOT_HIGH for x in roots)
            counts[str(d)] = len(pairs)
            if h == 60:
                pair_at60.extend(pairs)
        adjacent = list(zip(roots, roots[1:]))
        gap = min(y-x for x, y in adjacent)
        rx, ry = min(adjacent, key=lambda p: Fraction(p[1], p[0]))
        rmin = Fraction(ry, rx)
        row = {'h': h, 'eligible': len(roots), 'minimum_gap': gap,
               'pairs_by_gap': counts, 'pairs': sum(counts.values()),
               'expected_pairs': frac(Fraction(44952*len(roots)*(len(roots)-1), 11242*11241)),
               'minimum_ratio': frac(rmin), 'ratio_pair': [rx, ry],
               'maximum_root': roots[-1], 'ratio_above_Q': rmin > q,
               'top_guard': q*roots[-1] < HIGH}
        compare(row, exp[h])
        rows.append(row)
    require(membership_checks < 10000000, 'work limit')
    require(pair_at60 == [(34279,34303),(64231,64255)], 'last h60 pairs')
    deaths = {str(d): next(row['h'] for row in rows if row['pairs_by_gap'][str(d)] == 0)
              for d in GAPS}
    require(deaths == {'4':45,'8':40,'12':58,'16':51,'20':31,'24':61}, 'per-gap deaths')
    witnesses = []
    recorded_updates = 0
    for root in (34279,34303,64231,64255,40655,40703):
        states = existing_word_states(root, words[root])
        recorded_updates += len(states)-1
        witnesses.append({'root': root, 'saved_word': words[root], 'states': states})
    require(recorded_updates <= 384, 'saved-word update bound')
    state_at61 = {w['root']: w['states'][61] for w in witnesses}
    require(state_at61[34303]['state'] == 20098 and state_at61[34303]['odd_sources'] == 38, 'witness34303')
    require(state_at61[64231]['state'] == 37630 and state_at61[64231]['odd_sources'] == 38, 'witness64231')
    require(state_at61[34279]['odd_sources'] == 41 and state_at61[64255]['odd_sources'] == 43, 'retained counterparts')
    require((1<<60) < 3**38 < (1<<61), '61-step threshold')
    for x, y in pair_at60:
        require(words[x][:3] == words[y][:3] == '111' and words[x][3] == '0' and words[y][3] == '1', 'pair synchronization')
    negatives = {}
    for name, index, replacement in [('wrong_count',1,'11243'), ('wrong_expectation',10,'44953.000')]:
        corrupt = exp[0].copy(); corrupt[index] = replacement
        try:
            compare(rows[0],corrupt)
        except ValueError:
            negatives[name+'_rejected'] = True
        else:
            raise ValueError('failed negative control')
    final = rows[64]
    require(final['ratio_pair'] == [40655,40703] and final['maximum_root'] == 67583,
            'declared ratio extremizers')
    scalar_guards = {
        'Q_less_than_R': (1<<485)*40655 < (3**306)*40703,
        'Q_times_max_below_old_upper': (1<<485)*67583 < (3**306)*68052,
        'lower_neighbor': (1<<1054) < 3**665,
        'positive_row': 3**6597 < (1<<10456),
    }
    require(all(scalar_guards.values()), 'ratio transfer scalar guard failed')
    ratio_receipt = {'status': 'PASS_RATIO_COMPARISON_AUTHOR_CHECK',
                     'E64_size': final['eligible'], 'E64_max': final['maximum_root'],
                     'minimum_ratio': final['minimum_ratio'], 'attaining_pair': final['ratio_pair'],
                     'Q': frac(q), 'Q_times_max': frac(q*67583), 'exact_guards': scalar_guards,
                     'first_existing_horizon_ratio_above_Q': next(r['h'] for r in rows if r['ratio_above_Q']),
                     'first_existing_horizon_ratio_and_top_guards': next(r['h'] for r in rows if r['ratio_above_Q'] and r['top_guard']),
                     'theorem_status': 'New same-row proper-first-hit low-height application requires noncoauthor proof review; not full-row exclusion.'}
    save(out/'ratio-comparison.json', ratio_receipt)
    save(out/'all-horizons.json', rows)
    save(out/'recorded-witnesses.json', witnesses)
    result = {
        'status': 'PASS_NONCOAUTHOR_ONYX07_DIAGNOSTIC_AUDIT', 'reviewer':'AGATE1',
        'independently_authored_program': True, 'imports_peer_producer_or_checker': False,
        'reconstructed_cover_nodes': 0, 'new_roots_or_unknown_native_edges': 0,
        'leaf_sha256':LEAF_SHA, 'leaves':len(leaves), 'original_entrances':len(death),
        'checked_table_rows':len(rows), 'membership_checks':membership_checks,
        'recorded_affine_updates':recorded_updates, 'last_pairs':pair_at60, 'first_zero_by_gap':deaths,
        'expectation_h61': rows[61]['expected_pairs'], 'negative_controls':negatives,
        'scope': 'Exact arithmetic/interpretation of published h0..64 old-domain diagnostic; no stochastic or all-row conclusion.',
        'ratio_application':ratio_receipt,
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'expected_transcription_sha256':hashlib.sha256(expected.read_bytes()).hexdigest(),
        'elapsed_seconds':time.monotonic()-start,
        'peak_resident_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'python_version':sys.version.split()[0]}
    save(out/'review-receipt.json',result)
    signal.alarm(0)
    return result


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--archive',type=Path,required=True)
    ap.add_argument('--expected',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    a = ap.parse_args()
    print(json.dumps(audit(a.archive,a.expected,a.out), indent=2))

if __name__ == '__main__':
    main()
