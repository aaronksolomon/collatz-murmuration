#!/usr/bin/env python3
"""ONYX1/08: a fixed saved-cover diagnostic, not a trajectory or row search.

Read archived first-contraction words. Invert their affine maps, recover the
already certified finite sets, and compare exact short-history correlations.
All numerical checking in this file is author validation, not peer review.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import gzip
import hashlib
from itertools import product
import json
from pathlib import Path
import resource
import signal
import sys
import time

LOW, HIGH, MHI, HMAX = 605, 68052, 68028, 64
GAPS = (4, 8, 12, 16, 20, 24)
HORIZONS = (3, 4, 5, 8, 16, 24, 35, 40, 45, 51, 58, 60, 61, 64)
LEAF_GZ_HASH = '29a316b300d291514965a642efe240aa1ef6ac4e0c73dc4c15890a5629259620'
LEAF_HASH = '5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8'
SPACING_HASH = '0b6f51e81bc46c2732512a2ae542499b5a5d31934996a53184813a94910e0769'
LIMIT = 1_000_000
operations = 0
POW3 = [3 ** k for k in range(65)]


def need(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def tick(amount: int = 1) -> None:
    global operations
    operations += amount
    need(operations <= LIMIT, 'preregistered scalar/membership accounting ceiling')


def rational(value: Fraction) -> dict:
    return dict(numerator=value.numerator, denominator=value.denominator,
                decimal=float(value))


def progression_count(residue: int, modulus: int, lo: int, hi: int) -> int:
    tick(5)
    first = residue + modulus * ((lo - residue + modulus - 1) // modulus)
    return 0 if first > hi else 1 + (hi - first) // modulus


def word_data(word: str) -> tuple[int, int, int]:
    """Compose formal affine coefficients; evaluate no native successor."""
    weight = 0
    numerator = 0
    for j, bit in enumerate(word):
        tick(4)
        if bit == '1':
            numerator = 3 * numerator + (1 << j)
            weight += 1
    modulus = 1 << len(word)
    tick(3)
    residue = (-numerator * pow(POW3[weight], -1, modulus)) % modulus
    return weight, numerator, residue


def expanding(word: str) -> bool:
    weight = 0
    for j, bit in enumerate(word, 1):
        tick(3)
        weight += bit == '1'
        if (1 << j) >= POW3[weight]:
            return False
    return True


def pair_counts(values: set[int]) -> dict[int, int]:
    answer = {d: 0 for d in GAPS}
    for x in values:
        tick()
        if x > MHI:
            continue
        for d in GAPS:
            tick()
            answer[d] += x + d in values
    return answer


def recover(leaves: list[dict]) -> tuple[dict[int, int], dict[int, str]]:
    death: dict[int, int] = {}
    words: dict[int, str] = {}
    last = ''
    total = 0
    for leaf in sorted(leaves, key=lambda z: z['word']):
        word = leaf['word']
        depth = len(word)
        need(2 <= depth <= HMAX and word.startswith('11') and set(word) <= {'0', '1'}, 'word domain')
        need(not last or not word.startswith(last), 'prefix-free words')
        last = word
        a, p, address = word_data(word)
        need(expanding(word[:-1]), 'all proper prefixes expanding')
        if leaf['action'] == 'contract':
            need((1 << depth) > POW3[a], 'first contraction label')
            loss_at = depth
        else:
            need(leaf['action'] == 'survive' and depth == HMAX and expanding(word), 'survival label')
            loss_at = HMAX + 1
        step = 1 << depth
        first = address + step * ((LOW - address + step - 1) // step)
        amount = 0
        for x in range(first, HIGH + 1, step):
            tick(4)
            if x % 3 == 0:
                continue
            need(x % 4 == 3 and x not in death, 'native residue and disjoint coverage')
            death[x] = loss_at
            words[x] = word
            amount += 1
        need(amount == leaf['count'] > 0, 'exact saved leaf cardinality')
        if loss_at == HMAX + 1:
            need(amount == 1 and leaf['x'] == first, 'exact singleton survivor')
        total += amount
    expected = sum(progression_count(r, 12, LOW, HIGH) for r in (7, 11))
    need(total == len(death) == expected == 11242, 'complete original entrance domain')
    return death, words


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    signal.alarm(30)
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 ** 2, 256 * 1024 ** 2))
    args.out.mkdir(exist_ok=False)
    log = (args.out / 'progress.log').open('x', encoding='utf-8')

    def note(text: str) -> None:
        print(f'{time.monotonic() - started:.6f}s {text}', file=log, flush=True)
        print(text, flush=True)

    packed = (args.inputs / 'expansion-leaves.jsonl.gz').read_bytes()
    need(hashlib.sha256(packed).hexdigest() == LEAF_GZ_HASH, 'compressed leaf source hash')
    raw = gzip.decompress(packed)
    need(hashlib.sha256(raw).hexdigest() == LEAF_HASH, 'canonical leaf source hash')
    old_raw = (args.inputs / 'spacing.json').read_bytes()
    need(hashlib.sha256(old_raw).hexdigest() == SPACING_HASH, 'previous spacing source hash')
    old = json.loads(old_raw)
    leaves = [json.loads(line) for line in raw.splitlines()]
    need(len(leaves) == 2077, 'original leaf count')
    death, words = recover(leaves)
    note('Validated the unchanged 2077-leaf cover; assigned 11242 saved contraction depths; zero tree nodes or T-edges generated.')

    # The complete five-input language conditioned on the two forced odd inputs.
    five_words = []
    residues = set()
    for tail in product('01', repeat=3):
        w = '11' + ''.join(tail)
        a, p, r = word_data(w)
        keep = expanding(w)
        five_words.append(dict(word=w, odds=a, numerator=p, residue_mod32=r,
                               all_prefixes_expanding=keep))
        if keep:
            residues.add(r)
    need(residues == {7, 15, 27, 31}, 'analytic five-bit residue list')
    E5 = {x for x, k in death.items() if k > 5}
    tick(len(death))
    need(all((x in E5) == (x % 32 in residues) for x in death), 'five-bit residue criterion covers saved domain')
    tick(len(death))
    sizes5 = Counter(x % 32 for x in E5)
    tick(len(E5))
    base_edges = {}
    early_pairs = {}
    for d in GAPS:
        pair_residues = sorted(r for r in residues if (r + d) % 32 in residues)
        tick(len(residues))
        counts = {}
        allowed96 = []
        for r in sorted(residues):
            counts[r] = 0
            if r not in pair_residues:
                continue
            for t in range(3):
                q = r + 32 * t
                tick(3)
                if q % 3 and (q + d) % 3:
                    allowed96.append(q)
                    counts[r] += progression_count(q, 96, LOW, min(MHI, HIGH - d))
        base_edges[d] = counts
        early_pairs[d] = dict(residues_mod32=pair_residues,
                              native_pair_residues_mod96=sorted(allowed96),
                              count_by_first_residue=counts, total=sum(counts.values()))
        need(sum(counts.values()) == old['table'][5]['allowed_pairs'][str(d)], 'five-bit CRT count vs old table')
    need(dict(zip(GAPS, [early_pairs[d]['total'] for d in GAPS])) == pair_counts(E5), 'independent CRT vs saved-data edge count')
    note('Five-bit expanding residues exactly {7,15,27,31}; all six arithmetic-progression pair counts agree with the old diagnostic.')

    sets = {}
    table = []
    for h in HORIZONS:
        S = {x for x, k in death.items() if k > h}
        tick(len(death))
        sets[h] = S
        counts = pair_counts(S)
        need(len(S) == old['table'][h]['eligible'], 'previous population at selected depth')
        need(all(counts[d] == old['table'][h]['allowed_pairs'][str(d)] for d in GAPS), 'previous pairs at selected depth')
        item = dict(h=h, eligible=len(S), observed_by_gap=counts,
                    observed_total=sum(counts.values()),
                    residue_mod32_counts=dict(sorted(Counter(x % 32 for x in S).items())))
        tick(len(S))
        if h >= 5:
            cell_sizes = item['residue_mod32_counts']
            uniform = {}
            stratified = {}
            for d in GAPS:
                uniform[d] = Fraction(early_pairs[d]['total'] * len(S) * (len(S) - 1), len(E5) * (len(E5) - 1))
                expectation = Fraction()
                for r, edges in base_edges[d].items():
                    rp = (r + d) % 32
                    if not edges:
                        continue
                    need(r != rp, 'these six gaps join distinct mod32 cells')
                    expectation += edges * Fraction(cell_sizes.get(r, 0), sizes5[r]) * Fraction(cell_sizes.get(rp, 0), sizes5[rp])
                    tick(12)
                stratified[d] = expectation
            item.update(uniform_from_E5_by_gap={d: rational(v) for d, v in uniform.items()},
                        uniform_from_E5_total=rational(sum(uniform.values())),
                        mod32_stratified_by_gap={d: rational(v) for d, v in stratified.items()},
                        mod32_stratified_total=rational(sum(stratified.values())))
        table.append(item)
    note('Selected saved-horizon populations and pairs agree; exact conditional and residue-stratified expectations computed.')

    # A completely specified fixed-height alias for the declared observations.
    actual = sets[61]
    envelope = sets[60]
    need(703 in actual and 34303 not in actual and 34303 in envelope and 34279 in actual, 'fixed alias prerequisites')
    other = (actual - {703}) | {34303}
    tick(4 * len(envelope))
    hist_a = Counter(x % 96 for x in actual)
    hist_b = Counter(x % 96 for x in other)
    need(len(actual) == len(other) == 83 and hist_a == hist_b, 'same cardinality and every mod96 count')
    need(actual <= envelope and other <= envelope, 'both sets are subsets of the exact E60')
    actual_pairs, other_pairs = pair_counts(actual), pair_counts(other)
    need(sum(actual_pairs.values()) == 0 and other_pairs[24] >= 1, 'opposite close-pair labels')
    alternate_examples = [(x, x + d, d) for x in sorted(other) if x <= MHI for d in GAPS if x + d in other]
    tick(len(other) * len(GAPS))
    alias = dict(removed=703, inserted=34303, common_residue_mod96=703 % 96,
                 same_size=83, same_histogram_mod96=dict(sorted(hist_a.items())),
                 both_subsets_of='E60', actual_pairs=actual_pairs,
                 alternate_pairs=other_pairs, alternate_pair_examples=alternate_examples,
                 inserted_first_contraction=death[34303], removed_first_contraction='not through64',
                 scope='The alternate set does not satisfy E61. This distinguishes observation labels, not genuine cycle populations.')
    need(703 % 96 == 34303 % 96, 'explicit identical residue')
    note('Fixed-height observation alias verified: replace703 by34303; all mod96 counts unchanged, but gap24 reappears.')

    last_pairs = []
    for record in old['global_last_pairs']:
        x, y = record['m'], record['c']
        d = y - x
        s = (d & -d).bit_length() - 1
        wx, wy = words[x], words[y]
        need(wx[:s] == wy[:s] and wx[s] != wy[s], 'saved pair first fork')
        a = wx[:s].count('1')
        entry = dict(m=x, c=y, gap=d, first_fork_source=s, common_word=wx[:s],
                     common_odds=a, reserve_numerator=POW3[a],
                     required_reserve_denominator=1 << (s + 1),
                     fork_passes=POW3[a] > 1 << (s + 1), endpoints=[])
        for z, w in ((x, wx), (y, wy)):
            prefix = w[:61]
            odd, numerator, _ = word_data(prefix)
            value, rem = divmod(POW3[odd] * z + numerator, 1 << 61)
            need(rem == 0, 'saved word affine endpoint is integral')
            entry['endpoints'].append(dict(x=z, odds_at60=w[:60].count('1'),
                       source_bit60=int(w[60]), odds_at61=odd, state_at61=value,
                       first_contract=death[z] if death[z] <= 64 else 'not through64'))
        last_pairs.append(entry)
    need((1 << 60) < POW3[38] < (1 << 61), 'exact terminal coefficient threshold')
    note('Both last gap24 pairs pass their first fork (27>16); their later first-contraction data remain explicit.')

    result = dict(status='PASS_SAVED_COVER_PAIR_MECHANISM', author='ONYX1',
                  independent_noncoauthor_review=False,
                  scope=dict(row=[10456,6597], low=LOW, high=HIGH, branch_m_high=MHI,
                             gaps=GAPS, selected_horizons=HORIZONS,
                             new_native_edges=0, new_prefix_nodes=0),
                  source_hashes=dict(compressed_leaves=LEAF_GZ_HASH, leaves=LEAF_HASH,
                                     old_spacing=SPACING_HASH),
                  formal_five_bit_words=five_words, expanding_residues_mod32=sorted(residues),
                  E5_cell_sizes=dict(sorted(sizes5.items())), five_bit_pairs=early_pairs,
                  selected_horizons=table, observation_alias=alias,
                  last_pairs=last_pairs)
    with (args.out / 'results.json').open('x', encoding='utf-8') as f:
        json.dump(result, f, indent=2, sort_keys=True); f.write('\n')
    display = ['# ONYX1/08 selected saved-depth comparisons', '',
               '| h | Eligible | Actual pairs | Uniform from E5 | Fixed mod32 cell counts |',
               '|---:|---:|---:|---:|---:|']
    for q in table:
        if q['h'] >= 5:
            display.append(f"| {q['h']} | {q['eligible']} | {q['observed_total']} | {q['uniform_from_E5_total']['decimal']:.6f} | {q['mod32_stratified_total']['decimal']:.6f} |")
    (args.out / 'comparison.md').write_text('\n'.join(display)+'\n', encoding='utf-8')
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    need(rss <= 262144, 'resident-memory guard')
    bytes_out = sum(p.stat().st_size for p in args.out.iterdir() if p.is_file())
    need(bytes_out < 2 * 1024 ** 2, 'output guard')
    validation = dict(status='PASS_AUTHOR_CHECK', python=sys.version, command='python3 -S -u paired_history.py --inputs inputs --out results',
                      source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      results_sha256=hashlib.sha256((args.out / 'results.json').read_bytes()).hexdigest(),
                      old_leaves=2077, recovered_entrances=len(death),
                      new_native_edges=0, new_prefix_nodes=0,
                      additional_counted_operations=operations,
                      elapsed_seconds=time.monotonic()-started, peak_resident_kib=rss,
                      output_bytes_before_final_receipt=bytes_out,
                      independent_noncoauthor_review=False)
    with (args.out / 'validation.json').open('x') as f:
        json.dump(validation, f, indent=2, sort_keys=True); f.write('\n')
    note(f'PASS; {operations} counted operations, {rss}KiB peak RSS. Zero additional history generation.')
    log.close()
    signal.alarm(0)


if __name__ == '__main__':
    main()
