"""Preregistered RM47: one fixed 74613-code stratum, no orbit search."""
from __future__ import annotations
import argparse
import csv
import hashlib
import itertools
import json
import platform
import time
from fractions import Fraction
from math import comb
from pathlib import Path

H, RENEWAL, ELL = 85, 44, 47
MODULUS, THRESHOLD = 2**H, 2**76
FLOOR = Fraction(145893750, 17)
B47 = Fraction(98364933254824358543730625386330794967033101785906813,
               11417981541647679048466287755595961091061972992)
START = time.monotonic()
COUNTERS = {"tuples": 0, "forward_updates": 0, "reverse_updates": 0}


def guard() -> None:
    if time.monotonic()-START > 25:
        raise RuntimeError("25-second internal wall cap")
    if COUNTERS["tuples"] > 74613:
        raise RuntimeError("tuple limit")
    if max(COUNTERS["forward_updates"], COUNTERS["reverse_updates"]) > 2000000:
        raise RuntimeError("affine update limit")


def pack(value: Fraction | int) -> dict:
    value = Fraction(value)
    if max(value.numerator.bit_length(), value.denominator.bit_length()) > 4096:
        raise RuntimeError("4096-bit arithmetic limit")
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def inventory(length: int, budget: int) -> int:
    if budget < 0:
        return 0
    low = max(1, -(-(length-budget)//2))
    return sum(comb(min(budget,length-2*j+1)+j-1,j-1)
               for j in range(low,(length+1)//2+1))


def witness(ds: list[int], residue: int) -> dict:
    return {"prefix_excess": ds.copy(), "source_residue": str(residue),
            "above_threshold": residue >= THRESHOLD}


def main(output: Path, rows_path: Path) -> None:
    output.parent.mkdir(parents=True,exist_ok=True)
    rows_path.parent.mkdir(parents=True,exist_ok=True)
    result = {"status": "partial", "H": H, "r": RENEWAL, "ell": ELL,
              "minimum_excess": 6, "recorded_positive_letters": 17,
              "threshold": str(THRESHOLD), "counts": {"high": 0,"low": 0},
              "magnitude_histogram": [0]*10, "witnesses": {}}
    try:
        expected = comb(22,6)
        assert expected == 74613 == inventory(41,6)-inventory(41,5)
        assert min(Fraction(1),Fraction(3**91,2**144)) == 1
        inv3 = pow(3,-1,MODULUS)
        coefficient = -pow(3**62,-1,MODULUS) % MODULUS
        prefix_inverse = (2**44 * pow(3**44,-1,MODULUS)) % MODULUS
        initial_numerator = 3**44-2**44
        seen = set()
        with rows_path.open('w',newline='',encoding='utf-8') as handle:
            writer = csv.writer(handle,lineterminator='\n')
            writer.writerow(['row','prefix_excess','source_residue','high','magnitude_bin'])
            for placements in itertools.combinations_with_replacement(range(17),6):
                ds = [0]*17
                for index in placements:
                    ds[index] += 1
                cumulative, affine = 44, initial_numerator
                for excess in ds:
                    affine = 3*affine+(1<<cumulative)
                    cumulative += 2+excess
                    COUNTERS['forward_updates'] += 1
                    assert cumulative < H
                assert cumulative == 84 and sum(ds) == 6
                capture = 3*affine+(1<<84)
                COUNTERS['forward_updates'] += 1
                residue = (coefficient*capture) % MODULUS
                # Independently reverse the minimal capturing letter and prefix.
                reverse = ((4*1-1)*inv3) % MODULUS
                COUNTERS['reverse_updates'] += 1
                for excess in reversed(ds):
                    reverse = (((1<<(2+excess))*reverse-1)*inv3) % MODULUS
                    COUNTERS['reverse_updates'] += 1
                reverse = (prefix_inverse*(reverse+1)-1) % MODULUS
                assert residue == reverse
                assert 0 < residue < MODULUS and residue & 1
                assert ((residue+1)&-(residue+1)).bit_length()-1 == 45
                assert residue not in seen
                seen.add(residue)
                COUNTERS['tuples'] += 1
                high = residue >= THRESHOLD
                key = 'high' if high else 'low'
                result['counts'][key] += 1
                k = max(0,residue.bit_length()-1-75)
                assert 0 <= k <= 9
                result['magnitude_histogram'][k] += 1
                record = witness(ds,residue)
                result['witnesses'].setdefault('first_'+key,record)
                if 'minimum' not in result['witnesses'] or residue < int(result['witnesses']['minimum']['source_residue']):
                    result['witnesses']['minimum'] = record
                if 'maximum' not in result['witnesses'] or residue > int(result['witnesses']['maximum']['source_residue']):
                    result['witnesses']['maximum'] = record
                writer.writerow([COUNTERS['tuples'],''.join(map(str,ds)),residue,int(high),k])
                if COUNTERS['tuples'] % 2048 == 0:
                    guard()
        assert COUNTERS['tuples'] == expected == sum(result['counts'].values())
        assert sum(result['magnitude_histogram']) == expected
        high = result['counts']['high']
        binary_cap = B47-Fraction(high,2)
        dyadic_cost = sum((Fraction(count,1<<k) for k,count in enumerate(result['magnitude_histogram'])),Fraction(0))
        dyadic_cap = B47-expected+dyadic_cost
        result['old_capacity'] = pack(B47)
        result['compulsory_floor'] = pack(FLOOR)
        result['binary_capacity'] = pack(binary_cap)
        result['binary_slack'] = pack(FLOOR-binary_cap)
        result['binary_fires'] = binary_cap < FLOOR
        result['declared_sufficient_count_passes'] = high >= 65859
        assert not (high >= 65859) or result['binary_fires']
        result['dyadic_subset_cost'] = pack(dyadic_cost)
        result['dyadic_capacity'] = pack(dyadic_cap)
        result['dyadic_slack'] = pack(FLOOR-dyadic_cap)
        result['dyadic_fires'] = dyadic_cap < FLOOR
        guard()
        result['status'] = 'complete'
    except Exception as exc:
        result['error'] = {'type':type(exc).__name__,'detail':str(exc)}
        raise
    finally:
        result['counters'] = COUNTERS.copy()
        result['elapsed_seconds'] = time.monotonic()-START
        result['environment'] = {'python':platform.python_version(),'platform':platform.platform()}
        result['source_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        if rows_path.exists():
            result['rows_sha256'] = hashlib.sha256(rows_path.read_bytes()).hexdigest()
            result['rows_bytes'] = rows_path.stat().st_size
        output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--rows',type=Path,required=True)
    args = parser.parse_args()
    main(args.output,args.rows)
