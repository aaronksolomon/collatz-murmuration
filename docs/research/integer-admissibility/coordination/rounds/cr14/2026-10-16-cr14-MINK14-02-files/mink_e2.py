#!/usr/bin/env python3
"""MINK14 E2: finite actual odd-block, exact two-scalar / indexed-join probe.

Author-built producer; empirical configs require independent review and Codex run.
No third-party imports, no floating-point mathematical predicates.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import product
import json
from math import gcd, prod
from pathlib import Path
import signal
import sys
import time


@dataclass(frozen=True)
class Block:
    word: tuple[int, ...]
    a: int
    b: int
    p: int
    native: int
    modulus: int
    base_end: int


@dataclass(frozen=True)
class Choice:
    root: int
    terminal: int
    states: tuple[int, ...]
    k: int


def block(word: tuple[int, ...]) -> Block:
    if not word or any(type(e) is not int or e < 1 for e in word):
        raise ValueError('positive integral exponent word required')
    a, b, p = 1, 0, 1
    for e in word:
        a, b, p = 3 * a, 3 * b + p, p << e
    modulus = 2 * p
    native = ((p - b) * pow(a, -1, modulus)) % modulus
    assert native % 2 and native > 0
    base_end, rem = divmod(a * native + b, p)
    assert rem == 0 and base_end % 2
    return Block(word, a, b, p, native, modulus, base_end)


def replay(root: int, word: tuple[int, ...]) -> tuple[tuple[int, ...], int] | None:
    v = root
    states = []
    for e in word:
        if v <= 0 or v % 2 != 1:
            return None
        states.append(v)
        q, rem = divmod(3 * v + 1, 1 << e)
        if rem or q % 2 != 1:
            return None
        v = q
    return tuple(states), v


def strict_integer_cap(numerator: int, denominator: int) -> int:
    """Largest integer x with x < numerator / denominator."""
    return (numerator - 1) // denominator


def canonical_caps(slots: list[dict]) -> list[int]:
    exps = [e for slot in slots for e in slot['word']]
    u, n = len(exps), sum(exps)
    d = (1 << n) - 3 ** u
    if d <= 0:
        raise ValueError('canonical cap requires D>0')
    rho = sum((1 << (n * t // u)) * 3 ** (u - t - 1) for t in range(u))
    caps = []
    prefix = 0
    for t, e in enumerate(exps):
        height = n * t // u - prefix
        if height < 0:
            raise ValueError('canonical cap requires maximum-walk legal exponent word')
        num = rho if t == 0 else rho * (1 << (height + 1))
        caps.append(strict_integer_cap(num, d))
        prefix += e
    return caps


def word_options(cfg: dict) -> list[tuple[int, ...]]:
    exps, lengths = cfg['exponents'], cfg['block_lengths']
    if not exps or not lengths:
        raise ValueError('nonempty exponents and block_lengths required')
    if any(type(e) is not int or e < 1 for e in exps + lengths):
        raise ValueError('all exponents and lengths must be positive integers')
    return sorted(set(w for length in lengths for w in product(exps, repeat=length)))


def cases(config: dict):
    if config['mode'] == 'family':
        words = word_options(config['family'])
        for triple in product(words, repeat=3):
            yield {'name': 'family:' + '|'.join(','.join(map(str, w)) for w in triple),
                   'slots': [{'word': list(w), 'start': None} for w in triple],
                   'selected_joins': [0, 1, 2], 'source': 'independent finite word choice'}
    elif config['mode'] == 'presets':
        for case in config['cases']:
            yield case
    else:
        raise ValueError('mode must be family or presets')


class Limits:
    def __init__(self, config: dict):
        lim = config['limits']
        self.max_cases = min(int(lim['max_cases']), 100000)
        self.max_pairs = min(int(lim['max_pairs']), 1000000)
        self.max_roots = min(int(lim['max_roots']), 2048)
        self.max_transitions = min(int(lim['max_transitions']), 2000000)
        self.max_output_bytes = min(int(lim['max_output_bytes']), 256 * 1024 * 1024)
        self.max_state_bits = min(int(lim['max_state_bits']), 512)
        self.max_exponent_sum = min(int(lim['max_exponent_sum']), 4096)
        self.max_seconds = min(float(lim['max_seconds']), 300.0)
        self.heartbeat_pairs = max(1, int(lim['heartbeat_pairs']))
        if min(self.max_cases, self.max_pairs, self.max_roots,
               self.max_transitions, self.max_output_bytes,
               self.max_state_bits, self.max_exponent_sum) <= 0 or self.max_seconds <= 0:
            raise ValueError('nonpositive limit')
        self.start = time.monotonic()
        self.pairs = 0
        self.transitions = 0
        self.roots: set[tuple[tuple[int, ...], int]] = set()
        self.stop_requested = False

    def timed_out(self) -> bool:
        return self.stop_requested or time.monotonic() - self.start >= self.max_seconds

    def count_replay(self, w: tuple[int, ...], root: int):
        if len(w) > 2048:
            raise RuntimeError('2048 odd-transitions-per-root ceiling')
        key = w, root
        if key not in self.roots:
            if len(self.roots) >= self.max_roots:
                raise RuntimeError('max_roots reached while building a case')
            self.roots.add(key)
        if self.transitions + len(w) > self.max_transitions:
            raise RuntimeError('max_transitions reached while building a case')
        self.transitions += len(w)


def bounds_for_case(case: dict, cfg: dict) -> list[int]:
    max_state = cfg['max_state']
    if type(max_state) is not int or max_state < 1 or max_state.bit_length() > cfg['limits']['max_state_bits']:
        raise ValueError('invalid physical maximum')
    if case.get('cap_mode', cfg.get('cap_mode', 'uniform')) == 'canonical':
        return [min(max_state, v) for v in canonical_caps(case['slots'])]
    return [max_state] * sum(len(s['word']) for s in case['slots'])


def grid(b: Block, caps: list[int], offset: int, config: dict, lim: Limits) -> dict[int, Choice]:
    bounds = caps[offset:offset + len(b.word)]
    if not bounds:
        raise ValueError('empty block')
    max_state = config['max_state']
    terminal_bound = caps[(offset + len(b.word)) % len(caps)] if config.get('terminal_canonical_cap') else max_state
    result: dict[int, Choice] = {}
    k = 0
    while True:
        root = b.native + b.modulus * k
        if root > bounds[0]:
            break
        if lim.timed_out():
            raise RuntimeError('time/stop reached during grid construction')
        lim.count_replay(b.word, root)
        step = replay(root, b.word)
        assert step is not None
        states, terminal = step
        if max(root.bit_length(), terminal.bit_length(), *(v.bit_length() for v in states)) > lim.max_state_bits:
            raise RuntimeError('state bit ceiling')
        if all(1 <= v <= cap for v, cap in zip(states, bounds)) and 1 <= terminal <= terminal_bound:
            result[k] = Choice(root, terminal, states, k)
        # Each phase is strictly increasing in the root on its native cylinder.
        if terminal > terminal_bound or any(v > cap for v, cap in zip(states, bounds)):
            break
        k += 1
    return result


def validation(case: dict, cfg: dict, lim: Limits):
    slots = case['slots']
    if len(slots) < 3 or sum(s.get('start') is None for s in slots) != 3:
        raise ValueError('exactly three variable blocks are required')
    if not all('word' in s and len(s['word']) for s in slots):
        raise ValueError('every slot needs a word')
    exps = tuple(e for s in slots for e in s['word'])
    u, n = len(exps), sum(exps)
    if n > lim.max_exponent_sum:
        raise ValueError('exponent-sum budget exceeded')
    dd = (1 << n) - 3 ** u
    caps = bounds_for_case(case, cfg)
    blocks = [block(tuple(s['word'])) for s in slots]
    positions = []
    offset = 0
    for b in blocks:
        positions.append(offset)
        offset += len(b.word)
    selections = []
    fixed_delta, fixed_start_prod, fixed_terminal_prod = 0, 1, 1
    for i, (s, b) in enumerate(zip(slots, blocks)):
        if s.get('start') is None:
            selections.append(grid(b, caps, positions[i], cfg, lim))
        else:
            root = s['start']
            if type(root) is not int or root <= 0 or root.bit_length() > lim.max_state_bits:
                raise ValueError('invalid fixed root')
            lim.count_replay(b.word, root)
            step = replay(root, b.word)
            if step is None:
                raise ValueError(f'invalid fixed itinerary at block {i}')
            states, terminal = step
            start_idx = positions[i]
            end_cap = caps[(start_idx + len(b.word)) % len(caps)] if cfg.get('terminal_canonical_cap') else cfg['max_state']
            if not all(1 <= v <= caps[j] for j, v in enumerate(states, start_idx)) or not 1 <= terminal <= end_cap:
                raise ValueError(f'fixed history outside physical caps at block {i}')
            selections.append({0: Choice(root, terminal, states, 0)})
            fixed_delta += terminal - root
            fixed_start_prod *= root
            fixed_terminal_prod *= terminal
    free = [i for i, slot in enumerate(slots) if slot.get('start') is None]
    chosen = case.get('selected_joins', free)
    if not chosen or len(chosen) > 6 or len(set(chosen)) != len(chosen) or any(type(j) is not int or j < 0 or j >= len(slots) for j in chosen):
        raise ValueError('selected_joins must have 1..6 distinct block indices')
    return {'name': case['name'], 'source': case.get('source'), 'slots': slots, 'blocks': blocks,
            'free': free, 'grids': selections, 'n': n, 'u': u, 'D': dd, 'caps': caps,
            'fixed_delta': fixed_delta, 'fixed_start_prod': fixed_start_prod,
            'fixed_terminal_prod': fixed_terminal_prod, 'chosen': chosen,
            'max_state': cfg['max_state'], 'terminal_canonical_cap': cfg.get('terminal_canonical_cap', False),
            'positions': positions}


def witness(instance: dict, choices: list[Choice], mask: int) -> dict:
    sources = [c.root for c in choices]
    outputs = [c.terminal for c in choices]
    bad = [i for i, z in enumerate(outputs) if z != sources[(i + 1) % len(sources)]]
    return {'source_roots': sources, 'terminal_roots': outputs,
            'selected_join_mask': mask, 'bad_join_indices': bad,
            'sum_sources': sum(sources), 'sum_terminals': sum(outputs),
            'product_sources': str(prod(sources)), 'product_terminals': str(prod(outputs))}


def activation(instance: dict, row: dict) -> dict:
    if len(instance['slots']) != 3:
        return {'theorem': 'AOP-R57', 'status': 'unobserved', 'reason': 'not three complete blocks'}
    nums = row['source_roots'] + row['terminal_roots']
    lo, hi = min(nums), max(nums)
    width = hi - lo
    margin = 4608 * lo - width ** 3
    units = all(x % 3 for x in nums)
    residues = [x % 9 for x in row['source_roots']]
    receiver_paid = all(row['terminal_roots'][i] % 9 == row['source_roots'][(i + 1) % 3] % 9 for i in range(3))
    return {'theorem': 'AOP-R57.F1/F3', 'status': 'measured', 'three_units': units,
            'distinct_start_residues_mod9': len(set(residues)) == 3,
            'all_receivers_mod9': receiver_paid, 'N': lo, 'W': width,
            'margin_4608N_minus_Wcubed': margin, 'window_activated': units and margin >= 0,
            'full_labeled_criterion_activated': units and margin >= 0 and len(set(residues)) == 3 and receiver_paid}


def ceil_div(x: int, d: int) -> int:
    if d <= 0:
        raise ValueError('positive divisor required')
    return -((-x) // d)


def join_components(size: int, active: set[int]) -> tuple[list[list[int]], bool]:
    """Cyclic directed path components of the exact active indexed joins."""
    if size <= 0 or any(j < 0 or j >= size for j in active):
        raise ValueError('invalid cyclic join labels')
    if len(active) == size:
        return [list(range(size))], True
    paths = []
    for start in range(size):
        if (start - 1) % size in active:
            continue
        path = [start]
        while path[-1] in active:
            path.append((path[-1] + 1) % size)
        paths.append(path)
    assert len({j for path in paths for j in path}) == size
    return paths, False


def component_cylinder(instance: dict, chain: list[int], closes: bool = False) -> dict:
    """Closed-form native-cylinder/interval count, WITHOUT scalar coupling.

    The true indexed joins concatenate a component into one complete odd
    itinerary. Positivity and every phase/fixed-source/terminal cap pull back
    to an integral interval on its first source, then the one native class
    intersects that interval exactly (LYRA16 component null).
    """
    slots, blocks, caps = instance['slots'], instance['blocks'], instance['caps']
    complete = block(tuple(e for i in chain for e in blocks[i].word))
    lo, hi = 1, instance['max_state']
    a, b, p = 1, 0, 1
    for i in chain:
        fixed = slots[i].get('start')
        if fixed is not None:
            numer = p * fixed - b
            value, rem = divmod(numer, a)
            if rem:
                return {'count': '0', 'interval': None, 'native': complete.native,
                        'modulus': complete.modulus, 'cause': 'inconsistent fixed source'}
            lo = max(lo, value)
            hi = min(hi, value)
        for j, exp in enumerate(blocks[i].word):
            upper = caps[instance['positions'][i] + j]
            lo = max(lo, ceil_div(p - b, a))
            hi = min(hi, (p * upper - b) // a)
            a, b, p = 3 * a, 3 * b + p, p << exp
    last = chain[-1]
    final_phase = (instance['positions'][last] + len(blocks[last].word)) % len(caps)
    terminal_bound = (caps[final_phase] if instance['terminal_canonical_cap']
                      else instance['max_state'])
    lo = max(lo, ceil_div(p - b, a))
    hi = min(hi, (p * terminal_bound - b) // a)
    if closes:
        # Every cyclic join, including the last-to-first one, is imposed.
        den = p - a
        if den <= 0 or b % den:
            return {'count': '0', 'interval': None, 'native': complete.native,
                    'modulus': complete.modulus, 'cause': 'positive periodic-root/denominator failure'}
        root = b // den
        lo = max(lo, root)
        hi = min(hi, root)
    if hi < lo:
        count = 0
        k0 = None
    else:
        k0 = max(0, ceil_div(lo - complete.native, complete.modulus))
        k1 = (hi - complete.native) // complete.modulus
        count = max(0, k1 - k0 + 1)
    return {'count': str(count), 'interval': [lo, hi], 'native': complete.native,
            'modulus': complete.modulus, 'first_root': complete.native + k0 * complete.modulus if count else None,
            'cause': None if count else 'empty capped native cylinder'}


def analytic_components(instance: dict) -> dict:
    """All proper join subsets before product/moment; no marginal multiplication after scalars."""
    joins = instance['chosen']
    n = len(instance['slots'])
    output = {}
    for mask in range(1 << len(joins)):
        active = {j for bit, j in enumerate(joins) if mask & (1 << bit)}
        paths, closes = join_components(n, active)
        entries = [{'slots': path, **component_cylinder(instance, path, closes=closes)} for path in paths]
        output[str(mask)] = {'count': str(prod(int(e['count']) for e in entries)),
                             'component_counts': entries,
                             'scope': 'native, fixed-source, physical windows, selected joins only; no scalar coupling'}
    return output


def subset_results(counts: Counter[int], representatives: dict[int, dict], chosen: list[int]):
    length = len(chosen)
    feasibility = {}
    cores = []
    for subset in range(1 << length):
        num = sum(n for mask, n in counts.items() if mask & subset == subset)
        example = next((representatives[m] for m in sorted(representatives) if m & subset == subset), None)
        feasibility[str(subset)] = {'count': num, 'witness': example}
    if sum(counts.values()) > 0:
        for subset in range(1, 1 << length):
            if feasibility[str(subset)]['count'] != 0:
                continue
            deletions = [subset ^ (1 << j) for j in range(length) if subset & (1 << j)]
            if all(feasibility[str(d)]['count'] > 0 for d in deletions):
                cores.append({'predicate_indices': [chosen[j] for j in range(length) if subset & (1 << j)],
                              'bitmask': subset,
                              'removal_witnesses': {str(chosen[j]): feasibility[str(subset ^ (1 << j))]['witness']
                                                    for j in range(length) if subset & (1 << j)}})
    return feasibility, cores


def observed_repair(representatives: dict[int, dict]) -> dict:
    options = []
    for m, from_w in representatives.items():
        for mm, to_w in representatives.items():
            gain = mm.bit_count() - m.bit_count()
            if gain <= 0 or (m & mm) != m:
                continue
            old_bad, new_bad = set(from_w['bad_join_indices']), set(to_w['bad_join_indices'])
            if not new_bad.issubset(old_bad):
                continue
            before, after = from_w['source_roots'], to_w['source_roots']
            changed = [i for i, (x, y) in enumerate(zip(before, after)) if x != y]
            if changed:
                options.append({'old_mask': m, 'new_mask': mm, 'added_joins': gain,
                                'preserved_join_mask': m, 'newly_satisfied_bits': mm ^ m,
                                'changed_blocks': changed, 'changed_count': len(changed),
                                'newly_true_original_joins': sorted(old_bad - new_bad),
                                'lost_true_original_joins': [],
                                'coordination_cyclic_distance': max(
                                    (min(abs(i-j), len(before)-abs(i-j))
                                     for i in changed for j in changed if i < j), default=0),
                                'largest_abs_root_shift': max(abs(after[i] - before[i]) for i in changed),
                                'before': before, 'after': after, 'cost_status': 'observed representatives only'})
    if not options:
        return {'status': 'no observed scalar-preserving representative repair; no impossibility claimed'}
    options.sort(key=lambda x: (x['changed_count'], x['largest_abs_root_shift'], -x['added_joins']))
    nondominated = []
    for r in options:
        if not any(q['changed_count'] <= r['changed_count'] and q['largest_abs_root_shift'] <= r['largest_abs_root_shift'] and q['added_joins'] >= r['added_joins'] for q in nondominated):
            nondominated.append(r)
    return {'status': 'observed only; not a certified minimum', 'examples': nondominated[:5],
            'retained': 'same block words, native cylinders, bounds, exact sum and product'}


def run_case(instance: dict, lim: Limits, emit_survivor) -> dict:
    slots = instance['slots']; free = instance['free']; grids = instance['grids']
    d = instance['D']
    row = {'name': instance['name'], 'source': instance['source'], 'n': instance['n'],
           'u': instance['u'], 'D': str(d), 'cycle_facing_window': instance['u'] < instance['n'] < 2 * instance['u'] and d > 0,
           'coprime_row': gcd(instance['u'], instance['n']) == 1,
           'repeated_complete_maps': len(set(tuple(b.word) for b in instance['blocks'])) < len(instance['blocks']),
           'original_target_coverage': 'unproved: bounded finite calibration only',
           'words': [list(b.word) for b in instance['blocks']], 'free_indices': free,
           'selected_join_indices': instance['chosen'],
           'grid_sizes': [len(grid) for grid in grids],
           'physical_assignments': str(prod(len(grid) for grid in grids)),
           'method': 'third native index eliminated by exact first moment'}
    row['analytic_component_counts'] = analytic_components(instance)
    assert int(row['analytic_component_counts']['0']['count']) == int(row['physical_assignments'])
    if any(not g for g in grids):
        row.update(status='complete; empty physical/native grid', earliest_empty='native/physical')
        return row
    if d <= 0:
        row.update(status='complete; analytic scalar exclusion', earliest_empty='product by D<=0',
                   reason='for every positive block start, z_i/x_i > 3**u_i / 2**n_i, so product > 3**u/2**n >= 1')
        return row
    j0, j1, j2 = free
    b0, b1, b2 = [instance['blocks'][i] for i in free]
    const = instance['fixed_delta'] + sum(b.base_end - b.native for b in (b0,b1,b2))
    h0, h1, h2 = [2 * (b.a - b.p) for b in (b0,b1,b2)]
    if h2 == 0:
        raise AssertionError('a nonempty block cannot have 3^u==2^n')
    mask_hist = Counter(); reps: dict[int, dict] = {}
    moment_count = scalar_count = indexed_all = 0
    checked = 0
    truncated = False
    # Sparse physical source alternatives; full native cap lists already verified.
    fixed = [next(iter(g.values())) if i not in free else None for i, g in enumerate(grids)]
    for c0 in grids[j0].values():
        for c1 in grids[j1].values():
            if lim.pairs >= lim.max_pairs or lim.timed_out():
                truncated = True
                break
            lim.pairs += 1
            checked += 1
            if lim.pairs % lim.heartbeat_pairs == 0:
                print(f"heartbeat case={instance['name']} pairs={lim.pairs} moments={moment_count} scalars={scalar_count}", flush=True)
            k_num = -const - h0 * c0.k - h1 * c1.k
            if k_num % h2:
                continue
            k2 = k_num // h2
            c2 = grids[j2].get(k2)
            if c2 is None:
                continue
            moment_count += 1
            chosen = fixed.copy()
            chosen[j0], chosen[j1], chosen[j2] = c0, c1, c2
            assert all(x is not None for x in chosen)
            starts = [x.root for x in chosen]; terminals = [x.terminal for x in chosen]
            assert sum(starts) == sum(terminals)
            if prod(starts) != prod(terminals):
                continue
            scalar_count += 1
            mask = sum((1 << j) for j, i in enumerate(instance['chosen']) if terminals[i] == starts[(i + 1) % len(starts)])
            mask_hist[mask] += 1
            exact = witness(instance, chosen, mask)
            exact['activation'] = activation(instance, exact)
            if mask not in reps:
                reps[mask] = exact
            if not exact['bad_join_indices']:
                indexed_all += 1
            emit_survivor({'case': instance['name'], 'roots': starts, 'mask': mask,
                           'bad_join_indices': exact['bad_join_indices']})
        if truncated:
            break
    row.update(status='partial; budget/stop' if truncated else 'complete',
               counted_pair_trials=checked, moment_points=moment_count,
               exact_scalar_points=scalar_count, all_actual_indexed_joins=indexed_all,
               mask_histogram=dict(sorted(mask_hist.items())),
               exact_witnesses={str(k): v for k, v in sorted(reps.items())})
    if truncated:
        row['earliest_empty'] = 'undetermined: incomplete search'
        row['core_status'] = 'not certified: incomplete pair enumeration'
    elif not scalar_count:
        row['earliest_empty'] = 'exact product on nonempty moment/native/physical fiber' if moment_count else 'exact moment on nonempty native/physical grid'
        row['core_status'] = 'not defined: scalar baseline empty'
    else:
        row['earliest_empty'] = None
        feasibility, cores = subset_results(mask_hist, reps, instance['chosen'])
        row['joint_predicate_feasibility'] = feasibility
        row['inclusion_minimal_cores'] = cores
        row['core_status'] = 'certified relative to fully enumerated case and scalar baseline'
        row['repair_comparison'] = observed_repair(reps)
        row['prior_scope'] = 'AOP-R61 controls at most two wrong original joins; AOP-R59 repeated maps; R57 receiver/window; R60 scalar moment baseline'
    return row


def atomic_json(path: Path, data: dict):
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(data, sort_keys=True, indent=2) + '\n', encoding='utf-8')
    temp.replace(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--config', required=True, type=Path)
    ap.add_argument('--output-dir', required=True, type=Path)
    args = ap.parse_args()
    src = args.config.read_bytes()
    config = json.loads(src)
    lim = Limits(config)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    out = args.output_dir
    sig = lambda *_: setattr(lim, 'stop_requested', True)
    signal.signal(signal.SIGINT, sig)
    signal.signal(signal.SIGTERM, sig)
    summary = {'status': 'running', 'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
               'configuration_sha256': sha256(src).hexdigest(),
               'scope': config.get('scope'), 'mode': config['mode'], 'cases_completed': 0,
               'case_count': 0, 'pair_trials': 0, 'forward_transitions': 0,
               'root_instances': 0, 'physical_assignments_completed_cases': '0',
               'scalar_points_completed_cases': 0,
               'limits': config['limits'], 'evidence': ['cases.jsonl', 'survivors.jsonl', 'summary.json']}
    atomic_json(out / 'summary.json', summary)
    bytes_out = 0
    stop_reason = None
    all_physical = all_scalar = 0
    with (out / 'cases.jsonl').open('w', encoding='utf-8') as caseout, (out / 'survivors.jsonl').open('w', encoding='utf-8') as witnessout:
        def emit(dest, record):
            nonlocal bytes_out
            raw = json.dumps(record, separators=(',', ':'), sort_keys=True) + '\n'
            nbytes = len(raw.encode('utf-8'))
            if bytes_out + nbytes > lim.max_output_bytes:
                raise RuntimeError('output-byte budget hit before write')
            dest.write(raw)
            dest.flush()
            bytes_out += nbytes
        try:
            for i, case in enumerate(cases(config)):
                if i >= lim.max_cases or lim.timed_out():
                    stop_reason = 'case/time/interrupt limit'; break
                instance = validation(case, config, lim)
                result = run_case(instance, lim, lambda item: emit(witnessout, item))
                emit(caseout, result)
                summary['case_count'] += 1
                if result['status'].startswith('complete'):
                    summary['cases_completed'] += 1
                    all_physical += int(result['physical_assignments'])
                    all_scalar += result.get('exact_scalar_points', 0)
                summary.update(pair_trials=lim.pairs, forward_transitions=lim.transitions,
                               root_instances=len(lim.roots),
                               physical_assignments_completed_cases=str(all_physical),
                               scalar_points_completed_cases=all_scalar,
                               output_bytes=bytes_out)
                atomic_json(out / 'summary.json', summary)
                print(f"checkpoint case={i + 1} status={result['status']} pairs={lim.pairs} scalars={all_scalar}", flush=True)
                if result['status'].startswith('partial'):
                    stop_reason = 'pair/time/interrupt limit in a case'; break
        except Exception as exc:
            stop_reason = f'error: {type(exc).__name__}: {exc}'
            print(stop_reason, file=sys.stderr, flush=True)
            summary['error'] = stop_reason
        finally:
            summary['status'] = 'partial' if stop_reason else 'complete'
            summary.update(pair_trials=lim.pairs, forward_transitions=lim.transitions,
                           root_instances=len(lim.roots), output_bytes=bytes_out)
            summary['stop_reason'] = stop_reason
            summary['elapsed_seconds'] = time.monotonic() - lim.start
            atomic_json(out / 'summary.json', summary)
            print('final:', json.dumps({k: summary[k] for k in ('status', 'case_count', 'pair_trials', 'stop_reason')}), flush=True)
    if summary.get('error'):
        sys.exit(2)
    if stop_reason:
        sys.exit(3)


if __name__ == '__main__':
    main()
