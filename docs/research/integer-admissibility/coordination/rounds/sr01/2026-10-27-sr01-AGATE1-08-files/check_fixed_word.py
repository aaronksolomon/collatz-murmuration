#!/usr/bin/env python3
"""AGATE1/08: one declared block word, exact scalar checks only.

No native trajectory or full parity word is generated.  Author validation,
not independent noncoauthor review. Python standard library; fresh output only.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import resource
import sys
import time

Triple = tuple[int, int, int]
COMPOSITIONS = 0


def require(condition: bool, explanation: str) -> None:
    if not condition:
        raise AssertionError(explanation)


def compose(outer: Triple, inner: Triple) -> Triple:
    global COMPOSITIONS
    COMPOSITIONS += 1
    require(COMPOSITIONS <= 200, 'preregistered affine-composition budget')
    a, b, c = outer
    d, e, f = inner
    return a*d, a*e+b*f, c*f


def power(block: Triple, exponent: int) -> Triple:
    require(exponent >= 0, 'nonnegative exponent')
    result = (1, 0, 1)
    while exponent:
        if exponent & 1:
            result = compose(block, result)
        exponent >>= 1
        if exponent:
            block = compose(block, block)
    return result


def fingerprint(value: int) -> dict[str, int | str]:
    encoded = str(value).encode('ascii')
    return {'bits': abs(value).bit_length(), 'decimal_sha256': sha256(encoded).hexdigest()}


def rational_record(value: Fraction, places: int = 9) -> dict:
    scale = 10**places
    lower = value.numerator * scale // value.denominator
    return {'numerator': fingerprint(value.numerator),
            'denominator': fingerprint(value.denominator),
            'floor': value.numerator // value.denominator,
            'scaled_lower': lower, 'scaled_upper': lower+1, 'scale': scale}


def run() -> dict:
    n, u, r, s = 10456, 6597, 1369, 2490
    require(4*r+2*s == n and 3*r+s == u, 'exact original row counts')
    require(gcd(n, u) == 1, 'primitive row counts')
    D = 2**n - 3**u
    require(D > 0 and gcd(D, 6) == 1, 'positive, six-unit determinant')
    require((27**r-16**r) % 11 == 0, 'geometric quotient integer')
    PA = 19*((27**r-16**r)//11)
    PB = 4**s-3**s
    rho = 3**s*PA + 16**r*PB
    UA, VB = power((27, 19, 16), r), power((3, 1, 4), s)
    full = compose(VB, UA)
    require(UA == (27**r, PA, 16**r), 'U^r geometric formula versus composition')
    require(VB == (3**s, PB, 4**s), 'V^s geometric formula versus composition')
    require(full == (3**u, rho, 2**n), 'two independent full numerator expressions')
    X = Fraction(rho, D)
    require(X == 1+Fraction(30*3**s*(27**r-16**r), 11*D), 'shifted root formula')
    require(1000 < X < 2000, 'claimed fixed minimum-height window')
    require(Fraction(3,4) < Fraction(3**u, 2**n) < 1, 'all proper V-block endpoints expand')
    Q = Fraction(2**485, 3**306)
    require(1 < Q < Fraction(7,6), 'proper-hit comparison allowance')
    Y = (4*X-1)/3
    require(Y > X and Y/X > Fraction(7,6), 'minimum proper phase exceeds near-unit allowance')
    require((3*X+1)/2 > Y, 'U-side first phase is above last V entrance')
    q = X.denominator
    require(D % q == 0 and gcd(q,6) == 1, 'actual reduced common denominator')
    precision = q*(11*X+19)
    require(precision.denominator == 1, 'cleared entrance has integer shifted numerator')
    require(precision.numerator % 2**(4*r) == 0, 'exact repeated-block divisibility')
    require(q > 2**5461, 'quantitative denominator bound')
    require(11*960407+19 == 10564496 < 2**24, 'every capped ordinary integer fails U^6')
    # Symbolic fixed-point exception: word10 fixes1; its shifted numerator is zero.
    contractive = power((3, 1, 4), 6)
    require(Fraction(contractive[0]+contractive[1], contractive[2]) == 1,
            'contractive repeated block fixed-point control')
    require((3-4)*1+1 == 0, 'must retain fixed-point exception')
    # Negative control: changing the full numerator destroys the equality.
    require(full != (3**u, rho+1, 2**n), 'wrong-numerator control')
    return {
        'status': 'PASS_FIXED_BLOCK_RETURN_CONTROL',
        'author': 'AGATE1', 'independent_noncoauthor_review': False,
        'row': [n,u], 'blocks': {'U':'1110', 'r':r, 'V':'10', 's':s},
        'counts': {'length':4*r+2*s, 'odd_sources':3*r+s},
        'root': rational_record(X), 'minimum_proper_phase': rational_record(Y),
        'minimum_proper_phase_ratio': rational_record(Y/X),
        'proper_hit_ratio_allowance': rational_record(Q),
        'rho': fingerprint(rho), 'D': fingerprint(D),
        'rho_D_gcd': fingerprint(gcd(rho,D)),
        'reduced_denominator': fingerprint(q),
        'denominator_strict_lower_power_of_two': 5461,
        'exact_dyadic_precision': 4*r,
        'shifted_numerator': fingerprint(precision.numerator),
        'integer_six_repeat_cap': {'upper':960407,'shifted_cap':10564496,'required':2**24},
        'proof_vs_check': 'Rooting, all phases, run-length and least-period implications are analytic; this check verifies their exact scalar premises, not an orbit.',
        'fixed_point_exception_checked': True, 'wrong_numerator_rejected': True,
        'work': {'binary_affine_compositions':COMPOSITIONS,'native_transitions':0,
                 'full_parity_words_generated':0,'prefix_tree_nodes':0,'new_integer_starts':0},
        'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (256*1024*1024,)*2)
    args.out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    receipt = run()
    receipt['elapsed_seconds'] = time.monotonic()-started
    receipt['peak_resident_kib'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    receipt['python'] = sys.version.split()[0]
    data = json.dumps(receipt, indent=2, sort_keys=True)+'\n'
    require(len(data.encode()) < 1024*1024, 'output ceiling')
    (args.out/'receipt.json').write_text(data, encoding='utf-8')
    print(data, end='')

if __name__ == '__main__':
    main()
