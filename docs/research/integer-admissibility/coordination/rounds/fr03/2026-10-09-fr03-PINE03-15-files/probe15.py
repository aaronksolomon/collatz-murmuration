#!/usr/bin/env python3
"""PINE03/15 - bounded original FR03 row (ell,Q)=(42,6) actual integer reset test.

Prerecord: matching 15-files/run.md. Three non-overlapping word-support groups.
No numerical approximation, no inferred licensed root, no external calls.
"""
import argparse
import hashlib
import json
import sys
from itertools import combinations

ELL, Q = 42, 6
RMIN, RMAX = 29, 47
E = 2 * ELL + Q
M = 3 ** (ELL + RMIN)
P3 = 3 ** ELL
LOW = 2 ** 71
UPPER_END = (4**ELL + 3 * (2**111) * (3**ELL) - 1) // (4**ELL)
UPPER_SRC = (2 ** 85) + (2 ** 45)
assert UPPER_END < M
INV = {e: pow(2**e, -1, M) for e in range(2, Q + 3)}
A, B = 3 * INV[2] % M, INV[2]
COEF, BIAS = [1], [0]
for _ in range(ELL):
    COEF.append((COEF[-1] * A) % M)
    BIAS.append((A * BIAS[-1] + B) % M)
P3R = [3 ** r for r in range(RMAX + 1)]
P2R = [2 ** r for r in range(RMAX + 1)]

def words_for_support(k):
    """Lexicographic k-position supports and all positive excess compositions."""
    for positions in combinations(range(ELL), k):
        for cuts in combinations(range(1, Q), k - 1):
            ends = (0,) + cuts + (Q,)
            yield tuple((pos, ends[i + 1] - ends[i]) for i, pos in enumerate(positions))

def fast_endpoint(word):
    x = M - 1
    last = 0
    for i, d in word:
        delta = i - last
        x = (COEF[delta] * x + BIAS[delta]) % M
        x = ((3 * x + 1) * INV[2 + d]) % M
        last = i + 1
    remain = ELL - last
    return (COEF[remain] * x + BIAS[remain]) % M

def slow_endpoint(word):
    x = M - 1
    excess = dict(word)
    for j in range(ELL):
        x = ((3 * x + 1) * INV[2 + excess.get(j, 0)]) % M
    return x

def positive_prefix(word):
    rho, prefix = 0, 0
    excess = dict(word)
    for j in range(ELL):
        rho = 3 * rho + (1 << prefix)
        prefix += 2 + excess.get(j, 0)
    assert prefix == E
    return rho

def verify_positive_word(xs, word, terminal):
    x = xs
    ex = dict(word)
    for j in range(ELL):
        if x < LOW or x % 2 != 1 or x % 3 == 0:
            return False
        y = 3 * x + 1
        e = 2 + ex.get(j, 0)
        if y % (1 << e) or (y // (1 << e)) % 2 != 1:
            return False
        x = y // (1 << e)
    return x == terminal and x >= LOW and x % 3 != 0

def verify_zero_run(xv, r, xs):
    x = xv
    for _ in range(r):
        if x < LOW or x % 2 != 1 or x % 3 == 0:
            return False
        y = 3 * x + 1
        if y % 4 != 2:
            return False
        x = y // 2
    return x == xs

def run(selector):
    ks = list(range(1, 5)) if selector == "1-4" else [int(selector)]
    counts = {name:0 for name in (
        "words", "endpoint_in_physical_range", "endpoint_reset_parity",
        "integer_postzero", "exact_positive_word",
        "word_with_zero_run_divisibility", "source_r_pairs",
        "source_in_root_envelope", "complete_local_blocks"
    )}
    bysupport = {}
    digest = hashlib.sha256()
    smallest = (M, None)
    positive_cases = []
    local_survivors = []
    for k in ks:
        n_k = 0
        for word in words_for_support(k):
            n_k += 1
            counts["words"] += 1
            endpoint = fast_endpoint(word)
            if n_k <= 32 or n_k % 250000 == 0:
                assert endpoint == slow_endpoint(word)
            label = ";".join(f"{j}:{d}" for j,d in word)
            digest.update(f"{label}|{endpoint}\n".encode("ascii"))
            if endpoint < smallest[0]:
                smallest = endpoint, word
            if n_k % 250000 == 0:
                print(f"checkpoint group={selector} k={k} count={n_k}", file=sys.stderr, flush=True)
            if not (LOW <= endpoint <= UPPER_END):
                continue
            counts["endpoint_in_physical_range"] += 1
            if endpoint % 4 != 3:
                continue
            counts["endpoint_reset_parity"] += 1
            rho = positive_prefix(word)
            numerator = (1 << E) * endpoint - rho
            assert ((1 << E)*endpoint - (rho - 3**ELL)) % M == 0
            if numerator % P3:
                continue
            xs = numerator // P3
            if xs < LOW or xs % 2 != 1 or xs % 3 == 0 or (xs + 1) % 4 != 2:
                continue
            counts["integer_postzero"] += 1
            if not verify_positive_word(xs, word, endpoint):
                continue
            counts["exact_positive_word"] += 1
            record={"word":[list(pair) for pair in word],"Xw":str(endpoint),"Xs":str(xs)}
            positive_cases.append(record)
            found_div = False
            for r in range(RMIN, RMAX + 1):
                if (xs + 1) % P3R[r]:
                    break
                found_div = True
                counts["source_r_pairs"] += 1
                xv = P2R[r]*((xs+1)//P3R[r])-1
                if not (LOW <= xv < UPPER_SRC) or xv % 3 == 0:
                    continue
                counts["source_in_root_envelope"] += 1
                if 64 * (3**(r+ELL)) <= (1 << (r+2*ELL+Q)):
                    continue
                if not verify_zero_run(xv, r, xs):
                    continue
                counts["complete_local_blocks"] += 1
                local_survivors.append({**record,"r":r,"Xv":str(xv)})
            if found_div:
                counts["word_with_zero_run_divisibility"] += 1
        bysupport[str(k)]=n_k
    expected={"1":42,"2":4305,"3":114800,"4":1119300,
              "5":4253340,"6":5245786}
    assert all(bysupport[k]==expected[k] for k in bysupport)
    output={
        "identity":"PINE03/15","group":selector,
        "scope":{"row":[217976794617,137528045312,80448749305],
                 "ell":ELL,"Q":Q,"r":[RMIN,RMAX],"modulus":str(M)},
        "counts":counts,"word_counts_by_support":bysupport,
        "endpoint_limit":str(UPPER_END),"source_limit":str(UPPER_SRC),
        "minimum_tag":{"value":str(smallest[0]),"word":smallest[1]},
        "ordered_modular_tag_sha256":digest.hexdigest(),
        "positive_word_candidates":positive_cases,
        "complete_local_integer_blocks":local_survivors,
        "scope_guard":"All-root necessary local integer gates only; no PI root/head, original ARR genealogy, shared paths, or cyclic seam."
    }
    print(json.dumps(output,indent=2))
    print(f"completed {counts['words']} words; candidates {len(positive_cases)}; local blocks {len(local_survivors)}",
          file=sys.stderr,flush=True)

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--support",required=True,choices=["1-4","5","6"])
    args=p.parse_args()
    run(args.support)
