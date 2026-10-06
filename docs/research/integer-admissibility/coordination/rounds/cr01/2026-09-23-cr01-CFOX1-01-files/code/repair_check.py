#!/usr/bin/env python3
"""Exact fixed-family checks for CFOX1's collision-repair inequality."""
from __future__ import annotations

import hashlib
import itertools
import json
import sys
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def check(value: bool, message: str) -> None:
    if not value:
        raise ArithmeticError(message)


def transfer(x: int, depth: int = 9) -> tuple[str, int]:
    bits = []
    for _ in range(depth):
        bit = x & 1
        bits.append(str(bit))
        x = (3 * x + 1) // 2 if bit else x // 2
    return ''.join(bits), x


def product(values: tuple[int, ...]) -> Fraction:
    result = Fraction(1)
    for value in values:
        result *= Fraction(3 * value + 1, 3 * value)
    return result


def encoded(value: Fraction | None) -> str | None:
    return None if value is None else f'{value.numerator}/{value.denominator}'


def repair_bound(grids: tuple[tuple[int, ...], ...], count: int) -> dict:
    maxima = tuple(tuple(grid[-count:]) for grid in grids)
    inventory = tuple(x for group in maxima for x in group)
    weights: dict[int, Fraction | None] = {}
    for grid, group in zip(grids, maxima):
        for value in group:
            rank = grid.index(value)
            weights[value] = None if rank == 0 else (
                Fraction(3 * grid[rank - 1] + 1, 3 * grid[rank - 1]) /
                Fraction(3 * value + 1, 3 * value))
    fibers: dict[int, list[int]] = defaultdict(list)
    for value in inventory:
        fibers[transfer(value)[1]].append(value)
    penalty = Fraction(1)
    impossible = False
    for values in fibers.values():
        forced = [value for value in values if weights[value] is None]
        if len(forced) >= 2:
            impossible = True
            break
        retained = forced[0] if forced else max(values, key=lambda x: weights[x])
        for value in values:
            if value != retained:
                weight = weights[value]
                check(weight is not None, 'removed forced value')
                penalty *= weight
    return {'maxima': maxima, 'inventory': inventory, 'fibers': fibers,
            'base': product(inventory), 'penalty': penalty,
            'impossible': impossible, 'deficit': len(inventory) - len(fibers)}


def main() -> None:
    started = time.process_time()
    out = Path(sys.argv[1]) if len(sys.argv) == 2 else Path('data')
    out.mkdir(parents=True, exist_ok=True)
    path = out / 'repair.json'
    records = {'status': 'active', 'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'python': sys.version, 'odd_unit_diamond_parameters': 0,
               'inventories_checked': 0, 'cases': []}

    def save() -> None:
        temporary = path.with_suffix('.tmp')
        temporary.write_text(json.dumps(records, indent=2, sort_keys=True) + '\n')
        temporary.replace(path)

    try:
        for h in range(1000):
            a, b, target = 305 + 1536 * h, 307 + 1536 * h, 49 + 243 * h
            check(a % 2 == b % 2 == 1 and a % 3 and b % 3, 'not odd units')
            check(transfer(a) == ('101000110', target), 'first odd-unit diamond')
            check(transfer(b) == ('110010010', target), 'second odd-unit diamond')
            records['odd_unit_diamond_parameters'] += 1
        save()
        print(json.dumps({'stage': 'odd_unit_diamond', 'parameters': 1000}), flush=True)
        for cap in (3, 6, 9):
            grids = tuple(tuple(r + 512 * k for k in range(cap + 1) if (r + 512 * k) % 3)
                          for r in (305, 307))
            for count in (1, 2, 3):
                bound = repair_bound(grids, count)
                old_min = None
                new_min = None
                best = None
                combinations = 0
                for first in itertools.combinations(grids[0], count):
                    for second in itertools.combinations(grids[1], count):
                        values = first + second
                        current = product(values)
                        old_min = current if old_min is None else min(old_min, current)
                        endpoints = [transfer(x)[1] for x in values]
                        if len(set(endpoints)) == len(values):
                            if new_min is None or current < new_min:
                                new_min, best = current, values
                        combinations += 1
                check(old_min == bound['base'], 'maximal inventory not minimum product')
                lower = bound['base'] * bound['penalty']
                if bound['impossible']:
                    check(new_min is None, 'forced-fiber rejection unsound')
                elif new_min is not None:
                    check(lower <= new_min, 'collision-repair bound exceeds exact optimum')
                records['inventories_checked'] += combinations
                records['cases'].append({'cap_quotient': cap, 'count_per_factor': count,
                    'grids': grids, 'maximal_inventory': bound['inventory'],
                    'endpoint_fibers': {str(k): v for k, v in bound['fibers'].items()},
                    'deficit': bound['deficit'], 'forced_collision': bound['impossible'],
                    'base_product': encoded(bound['base']),
                    'repair_lower': None if bound['impossible'] else encoded(lower),
                    'exact_nonmerging_minimum': encoded(new_min),
                    'minimizing_nonmerging_inventory': best, 'inventories_checked': combinations})
                save()
                print(json.dumps({'stage': 'repair_case', 'cap': cap, 'count': count,
                                  'deficit': bound['deficit'], 'inventories': combinations,
                                  'exact_nonmerging_exists': new_min is not None}), flush=True)
        check(records['inventories_checked'] == 1959, 'fixed-family counter mismatch')
        records['status'] = 'complete'
    except BaseException as error:
        records['status'] = 'partial_or_failed'
        records['error'] = f'{type(error).__name__}: {error}'
        raise
    finally:
        records['cpu_seconds'] = round(time.process_time() - started, 6)
        save()
        print(json.dumps({'stage': 'terminal', 'status': records['status'],
                          'inventories_checked': records['inventories_checked'],
                          'cpu_seconds': records['cpu_seconds']}), flush=True)


if __name__ == '__main__':
    main()
