#!/usr/bin/env python3
"""AGATE1/08: compare successor barriers on the unchanged accepted E64 set.

Reads saved certified leaves; never constructs a new prefix or native edge.
This is an author check of a reused criterion, not a new exclusion certificate.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import resource
import sys
import time
from zipfile import ZipFile

LEAF_MEMBER = 'SR01_AGATE1_07_exact_evidence/audit-run/accepted-leaves.jsonl'
LEAF_SHA256 = '5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8'


def require(condition: bool, explanation: str) -> None:
    if not condition:
        raise AssertionError(explanation)


def run(archive: Path, out: Path) -> dict:
    with ZipFile(archive) as z:
        raw = z.read(LEAF_MEMBER)
    require(sha256(raw).hexdigest() == LEAF_SHA256, 'immutable accepted leaf input')
    leaves = [json.loads(line) for line in raw.splitlines()]
    values = sorted(row['x'] for row in leaves if row['action'] == 'survive')
    require(len(values) == 70 and len(set(values)) == 70, 'accepted terminal population')
    (out/'accepted-values.json').write_text(json.dumps(values)+'\n', encoding='utf-8')
    sentinel = 68059
    require(sentinel > 68052 and sentinel % 12 == 7, 'correct outside native frontier')
    next_values = values[1:]+[sentinel]
    n, u = 10456, 6597
    core_comparisons = 0
    results = []
    for i in range(10):
        N, K = 485+1054*i, 306+665*i
        L, V = n-N, u-K
        two_L, three_V, two_V = 2**L, 3**V, 2**V
        floor_suffix = three_V-two_V
        for x, successor in zip(values, next_values):
            required_upper_numerator = two_L*x-floor_suffix
            core_comparisons += 1
            require(required_upper_numerator < three_V*successor,
                    f'successor barrier at branch {i}, source {x}')
        results.append({'first_hit_index':i,'prefix_counts':[N,K],
                        'return_counts':[L,V], 'sources':70,'barrier_rejections':70})
    ratios = []
    for x, y in zip(values, values[1:]):
        ratios.append(Fraction(y,x))
    minimum = ratios[0]
    for candidate in ratios:
        core_comparisons += 1
        if candidate < minimum:
            minimum = candidate
    require(core_comparisons <= 800, 'preregistered scalar comparison budget')
    require(minimum == Fraction(40703,40655), 'unchanged R07 ratio input')
    return {'status':'SUCCESSOR_REUSE_NO_NEW_SECTOR',
            'author':'AGATE1','independent_noncoauthor_review':False,
            'source_archive_sha256':sha256(archive.read_bytes()).hexdigest(),
            'accepted_leaf_member':LEAF_MEMBER,'accepted_leaf_sha256':LEAF_SHA256,
            'accepted_values_sha256':sha256((out/'accepted-values.json').read_bytes()).hexdigest(),
            'height_interval':[605,68052], 'outside_frontier':sentinel,
            'sources':len(values),'branches':results,
            'minimum_ratio':[minimum.numerator,minimum.denominator],
            'maximum_source':values[-1], 'scalar_comparisons':core_comparisons,
            'new_native_transitions':0,'new_prefix_nodes':0,'new_integer_starts':0,
            'scope':'Same complete old E64 only; all rejections already follow from reviewed R07. No new sector or high-height claim.',
            'source_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--values', type=Path, required=True, help='Existing AGATE1/07 evidence ZIP')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (256*1024*1024,)*2)
    args.out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    receipt = run(args.values, args.out)
    receipt.update(elapsed_seconds=time.monotonic()-started,
                   peak_resident_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                   python=sys.version.split()[0])
    data = json.dumps(receipt, indent=2, sort_keys=True)+'\n'
    require(len(data.encode()) < 1024*1024, 'output ceiling')
    (args.out/'receipt.json').write_text(data, encoding='utf-8')
    print(data, end='')

if __name__ == '__main__':
    main()
