#!/usr/bin/env python3
"""PUMA13 bounded legal-word endpoint-residue collision probe (exact arithmetic)."""
from collections import defaultdict
from functools import reduce
from itertools import combinations
from math import gcd
import json

CASES = [(7, 5), (10, 6), (13, 8)]
MAX_WORDS_PER_ROW = 300_000
MAX_ALIAS_PAIRS_PER_ROW = 2_000_000

def enumerate_b(u, z):
    q = [t * z // u for t in range(u + 1)]
    b = [0] * u
    def go(t, total):
        if t == u:
            if total == z:
                yield tuple(b)
            return
        top = min(z - total, q[t + 1] - total)
        for inc in range(top + 1):
            b[t] = inc
            yield from go(t + 1, total + inc)
    yield from go(0, 0)

def numerator(e):
    u = len(e)
    val, E = 0, 0
    prefixes = []
    for t, et in enumerate(e):
        prefixes.append(E)
        val += (1 << E) * pow(3, u - 1 - t)
        E += et
    return val, prefixes

def valuation2(n):
    n = abs(n)
    assert n
    return (n & -n).bit_length() - 1

def row(u, z):
    n, D = u + z, (1 << (u + z)) - 3 ** u
    assert D > 0
    rho_mech = sum((1 << (t * n // u)) * pow(3, u - 1 - t)
                   for t in range(u))
    by_residue = defaultdict(list)
    count = 0
    for b in enumerate_b(u, z):
        if reduce(gcd, b) != 1:
            continue # exact a=1, not merely divisor-a lattice
        e = tuple(1 + j for j in b)
        rho, E = numerator(e)
        assert 0 < rho < 2 * rho_mech # TRA-S135 at canonical L_0=0
        by_residue[rho % D].append((e, rho, E))
        count += 1
        assert count <= MAX_WORDS_PER_ROW
    alias_pairs = 0
    witness = None
    max_class = 0
    for res, bucket in by_residue.items():
        max_class = max(max_class, len(bucket))
        for (ea, ra, Ea), (eb, rb, Eb) in combinations(bucket, 2):
            alias_pairs += 1
            assert alias_pairs <= MAX_ALIAS_PAIRS_PER_ROW
            delta = ra - rb
            assert delta and delta % D == 0
            shift = abs(delta // D)
            first = next(i for i in range(1, u) if Ea[i] != Eb[i])
            assert valuation2(delta) == min(Ea[first], Eb[first])
            r = 0
            while r < u and ea[r] == eb[r]:
                r += 1
            s = 0
            while s < u and ea[u - 1 - s] == eb[u - 1 - s]:
                s += 1
            bound = (1 << sum(ea[:r])) * (3 ** s)
            assert shift % bound == 0
            assert bound * D < 2 * rho_mech
            if witness is None:
                witness = dict(residue=res, e1=ea, e2=eb, root_shift=shift,
                               common_prefix=r, common_suffix=s,
                               forced_divisor=bound, first_prefix_divergence=first)
    return dict(u=u,z=z,n=n,D=D,legal_exact_a1=count,
                occupied_residues=len(by_residue),zero_fiber=len(by_residue.get(0,[])),
                alias_pairs=alias_pairs,max_residue_fiber=max_class,
                mechanical_root_numerator=rho_mech,root_bound_num=2 * rho_mech,
                first_nonzero_alias=witness)

if __name__ == "__main__":
    for u,z in CASES:
        print(json.dumps(row(u,z), separators=(",", ":")))
