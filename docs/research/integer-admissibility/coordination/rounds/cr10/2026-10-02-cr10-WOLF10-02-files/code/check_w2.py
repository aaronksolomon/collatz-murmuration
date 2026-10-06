#!/usr/bin/env python3
"""Bounded exact sublemma checks for CR10 WOLF10/02.

Graph cases are typed relaxations, not Collatz cycles. Row tests compare only
stated packing inequalities. Rational controls do not realize positive zeros.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-nodes', type=int, default=100000)
    parser.add_argument('--max-a', type=int, default=10)
    parser.add_argument('--max-word-n', type=int, default=12)
    parser.add_argument('--max-u', type=int, default=80)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if not (1 <= args.max_nodes <= 100000 and 2 <= args.max_a <= 10
            and 5 <= args.max_word_n <= 12 and 2 <= args.max_u <= 80):
        raise SystemExit('Requested bounds exceed the preregistered domain.')
    visited = 0
    counters: dict[str, int] = {}
    report: dict[str, object] = {
        'scope': 'Exact sublemma checks; no actual nontrivial integer cycle is supplied.',
        'parameters': {k: str(v) if isinstance(v, Path) else v
                       for k, v in vars(args).items()},
        'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }

    def tick(label: str) -> None:
        nonlocal visited
        if visited >= args.max_nodes:
            raise RuntimeError('Preregistered node ceiling reached; run incomplete.')
        visited += 1
        counters[label] = counters.get(label, 0) + 1

    def require(ok: bool, context: object) -> None:
        if not ok:
            raise AssertionError(context)

    try:
        alias_examples: list[dict[str, object]] = []
        for a in range(2, args.max_a + 1):
            for mask in range(1, 1 << a):
                sources = [j for j in range(a) if (mask >> j) & 1]
                source_set = set(sources)
                for split in range(len(sources) + 1):
                    tick('graph_orientation')
                    nxt = {x: x + (1 if j < split else -1)
                           for j, x in enumerate(sources)}
                    if any(y < 0 or y >= a for y in nxt.values()):
                        continue
                    if any(nxt.get(y) == x for x, y in nxt.items()):
                        counters['graph_with_two_cycle'] = counters.get('graph_with_two_cycle', 0) + 1
                        continue
                    counters['graph_acyclic_admitted'] = counters.get('graph_acyclic_admitted', 0) + 1
                    starts = [x for x in sources if x - 1 not in source_set]
                    exits = [y for y in nxt.values() if y not in source_set]
                    require(len(exits) == len(starts), ('one_exit_per_run', a, sources, split))
                    targets = set(exits)
                    eps = len(exits) - len(targets)
                    require(0 <= eps <= min(1, len(starts) - 1), ('alias', a, sources, split))
                    complement = set(range(a)) - source_set
                    parent_labels = [set(), complement, {x for x in complement if x % 2 == 0}, targets]
                    for parent in parent_labels:
                        tick('graph_parent_label')
                        vacancies = complement - parent
                        hits = targets & parent
                        require(len(hits) >= max(0, len(starts) - eps - len(vacancies)),
                                ('vacancy_bound', a, sources, split, sorted(parent)))
                    if eps and len(alias_examples) < 3:
                        alias_examples.append({'a': a, 'sources': sources,
                                               'split': split, 'targets': sorted(targets)})
        report['alias_examples'] = alias_examples
        tick('negative_graph_control')
        trapped = {1: 2, 2: 1}
        require(all(y in trapped for y in trapped.values()), 'trapped control')
        report['negative_graph_control'] = {
            'sources': [1, 2], 'returns': trapped,
            'exits': 0, 'runs': 1,
            'omitted_hypothesis': 'acyclicity / W2.5 actual-cycle exclusion',
        }

        def rho(word: tuple[int, ...]) -> int:
            total = 0
            suffix_ones = 0
            for j in range(len(word) - 1, -1, -1):
                if word[j]:
                    total += (1 << j) * 3 ** suffix_ones
                    suffix_ones += 1
            return total

        def legal(word: tuple[int, ...]) -> bool:
            n, u = len(word), sum(word)
            positions = [j for j, bit in enumerate(word) if bit]
            if positions[0] != 0:
                return False
            heights = [t * n // u - j for t, j in enumerate(positions)] + [0]
            increments = [(t + 1) * (n - u) // u - t * (n - u) // u
                          for t in range(u)]
            return (heights[0] == 0 and min(heights) >= 0
                    and all(heights[t + 1] <= heights[t] + increments[t]
                            for t in range(u)))

        for n in range(5, args.max_word_n + 1):
            for u in range(n // 2 + 1, n):
                if (1 << n) - 3 ** u <= 1:
                    continue
                for positions in itertools.combinations(range(n), u):
                    occupied = set(positions)
                    word = tuple(int(j in occupied) for j in range(n))
                    found: list[int] = []
                    prefix_ones = 0
                    scores: list[int] = []
                    for j, bit in enumerate(word):
                        scores.append(n * prefix_ones - u * j)
                        prefix_ones += bit
                    minima = {j for j, score in enumerate(scores) if score == min(scores)}
                    for j in range(n):
                        tick('word_rotation')
                        rotated = word[j:] + word[:j]
                        is_legal = legal(rotated)
                        require(is_legal == (j in minima), ('rooting_equivalence', n, u, word, j))
                        if is_legal:
                            found.append(j)
                    require(bool(found), ('no_legal_root', n, u, word))
                    require(len(found) <= math.gcd(n, u), ('too_many_tied_roots', n, u, word))

        mechanical_checks: list[dict[str, object]] = []
        for n, u in [(5, 3), (8, 5), (13, 8), (27, 17), (65, 41)]:
            word_list: list[int] = []
            for t in range(u):
                gap = (t + 1) * (n - u) // u - t * (n - u) // u
                word_list.extend([1] + [0] * gap)
            word = tuple(word_list)
            root = Fraction(rho(word), (1 << n) - 3 ** u)
            for sheets in range(1, 5):
                tick('mechanical_sheet')
                repeated = word * sheets
                new_root = Fraction(rho(repeated), (1 << (n * sheets)) - 3 ** (u * sheets))
                require(root == new_root, ('mechanical_root_changes', n, u, sheets))
            mechanical_checks.append({'n': n, 'u': u, 'root': str(root), 'sheets_checked': 4})
        report['mechanical_sheet_checks'] = mechanical_checks

        first = tuple(map(int, '11010'))
        second = tuple(map(int, '11100'))
        control = first + second
        tick('rational_sheet_control')
        root0 = Fraction(rho(control), (1 << 10) - 3 ** 6)
        root5 = Fraction(rho(second + first), (1 << 10) - 3 ** 6)
        require(root0 == Fraction(1229, 295) and root5 == Fraction(1249, 295), 'rational roots')
        require(legal(control) and legal(second + first), 'rational root legality')
        require(all(control != control[:period] * (10 // period)
                    for period in (1, 2, 5)), 'rational word not primitive')
        state = root0
        for bit in control:
            tick('rational_orbit_step')
            parity = (state.numerator * pow(state.denominator, -1, 2)) % 2
            require(parity == bit, ('rational parity', state, bit))
            state = (3 * state + 1) / 2 if bit else state / 2
        require(state == root0, 'rational orbit not closed')
        report['rational_sheet_control'] = {
            'word': ''.join(map(str, control)), 'root0': str(root0), 'root5': str(root5),
            'primitive': True, 'actual_integer_zero': False,
            'scope': 'Positive rational two-sheet control; canonical roots need not be unique.',
        }

        def passes(n: int, u: int, k: int, floor: int) -> bool:
            # Lambda^(9k) < 1 + 3uk/(floor-5/2), exactly, with no floating point.
            return ((2 * floor - 5) * (1 << (9 * k * n))
                    < (2 * floor - 5 + 6 * u * k) * 3 ** (9 * k * u))

        row_records: list[dict[str, object]] = []
        summaries: dict[str, dict[str, int]] = {}
        for floor in (5, 1 << 71):
            summary = {'rows': 0, 'single_pass': 0, 'double_pass': 0, 'joint_pass': 0,
                       'separate_pass_joint_fail': 0}
            for u in range(2, args.max_u + 1):
                for n in range(u + 1, 2 * u):
                    if math.gcd(n, u) != 1 or (1 << n) - 3 ** u <= 1:
                        continue
                    tick('row_comparison')
                    tests = [passes(n, u, k, floor) for k in (1, 2, 3)]
                    summary['rows'] += 1
                    for label, passed in zip(('single_pass', 'double_pass', 'joint_pass'), tests):
                        summary[label] += int(passed)
                    if tests[0] and tests[1] and not tests[2]:
                        summary['separate_pass_joint_fail'] += 1
                        row_records.append({'n': n, 'u': u, 'z': n - u, 'floor': str(floor)})
            summaries[str(floor)] = summary
        tick('specified_row_control')
        require(passes(51, 32, 1, 5) and passes(51, 32, 2, 5)
                and not passes(51, 32, 3, 5), 'specified strictness row')
        near = []
        for n, u in [(8, 5), (27, 17), (65, 41), (485, 306)]:
            tick('near_critical_row_control')
            near.append({'n': n, 'u': u, 'D_positive': (1 << n) > 3 ** u,
                         'B5_tests_K123': [passes(n, u, k, 5) for k in (1, 2, 3)]})
        report['row_panel'] = summaries
        report['strictness_rows'] = row_records
        report['near_critical_controls'] = near
        report['row_panel_scope'] = ('Arithmetic comparisons only. The B=2^71 panel reuses the '
                                     'pinned AOP floor, not a new or refreshed basin claim. '
                                     'No row is asserted to realize an actual positive cycle.')
        report['completed'] = True
    except Exception as exc:
        report['completed'] = False
        report['failure'] = repr(exc)
        raise
    finally:
        report['visited_nodes'] = visited
        report['counters'] = counters
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + '\n')
        print(json.dumps({'completed': report.get('completed', False), 'visited_nodes': visited,
                          'output': str(args.output)}, sort_keys=True))


if __name__ == '__main__':
    main()
