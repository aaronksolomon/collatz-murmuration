#!/usr/bin/env python3
"""Bounded, fully exhaustive CR14/PUMA14 two-cut product-exchange check.

The experiment was preregistered in the repository before its first run.
"""
import argparse
import json
from collections import Counter, defaultdict
from functools import lru_cache
from math import gcd, isqrt


def legal_words(u, n):
    m = [(t * n) // u for t in range(u + 1)]
    def rec(t, sum_e, prefix):
        if t == u:
            if sum_e == n:
                yield tuple(prefix)
            return
        upper = min(m[t + 1] - sum_e, n - sum_e - (u - t - 1))
        for e in range(1, upper + 1):
            prefix.append(e)
            yield from rec(t + 1, sum_e + e, prefix)
            prefix.pop()
    yield from rec(0, 0, [])


@lru_cache(maxsize=None)
def divisors(N):
    assert N > 0
    d = []
    for v in range(1, isqrt(N) + 1):
        if N % v == 0:
            d.append(v)
            if v != N // v:
                d.append(N // v)
    return sorted(d)


def segment(e, edges):
    length = len(edges)
    assert length > 0
    E, P = 0, 0
    for t in edges:
        P = 3 * P + (1 << E)
        E += e[t]
    # P = sum_{j}3^(k-1-j)*2^(sum_{h<j}e_h)
    return length, E, P


def rational_mech_numerator(u, n):
    return sum((1 << ((t*n)//u)) * 3 ** (u-1-t) for t in range(u))


def state_witness(u, n, e, i, j, p, q, A, B, a, b, P, Q):
    seq1 = list(range(i + 1, j + 1))
    seq2 = [(j + 1 + r) % u for r in range(u - (j - i))]
    X = [None] * u
    nexts = [None] * u
    valuation_ok = True
    for init, seq, expected in [(A, seq1, p * b), (B, seq2, q * a)]:
        x = init
        for t in seq:
            if X[t] is not None:
                raise AssertionError("overlapping segments")
            X[t] = x
            v = 3*x + 1
            factor = 1 << e[t]
            if v % factor:
                valuation_ok = False
                break
            y = v // factor
            if y % 2 == 0 or y < 1:
                valuation_ok = False
                break
            nexts[t] = y
            x = y
        if not valuation_ok:
            break
        assert x == expected, (e, i, j, p, q, init, expected, x)
    if not valuation_ok:
        return None
    if any(x is None or x <= 0 or (x % 2 == 0) for x in X):
        raise AssertionError("state assignment invalid")
    if any(y is None or y <= 0 or (y % 2 == 0) for y in nexts):
        raise AssertionError("outgoing assignment invalid")
    D = (1 << n) - 3 ** u
    assert D > 0
    assert X[(i+1)%u] == A and X[(j+1)%u] == B
    assert nexts[j] == p*b and nexts[i] == q*a
    assert all(nexts[t] == X[(t+1)%u] for t in range(u) if t not in (i,j))
    assert nexts[i] != A and nexts[j] != B
    product_a = 1
    product_b = 1
    for x, y in zip(X, nexts):
        product_a *= x
        product_b *= y
    assert product_a == product_b
    rho_mech = rational_mech_numerator(u, n)
    m = [(t * n)//u for t in range(u+1)]
    E = [0]
    for et in e:
        E.append(E[-1]+et)
    L = [mt-Et for mt,Et in zip(m,E)]
    cap = [D * X[t] < (1 << (L[t]+1))*rho_mech for t in range(u)]
    residual = [((1 << e[t])*X[(t+1)%u] - 3*X[t]-1) for t in range(u)]
    assert residual[i] == (1 << e[i])*(p-q)*a
    assert residual[j] == (1 << e[j])*(q-p)*b
    assert all(residual[t] == 0 for t in range(u) if t not in (i,j))
    return {
        "u":u,"n":n,"D":D,"e":list(e),"cut_edges":[i,j],
        "k":j-i,"l":u-(j-i),"P":P,"Q":Q,"p":p,"q":q,"a":a,"b":b,
        "A":A,"B":B,"X":X,"actual_successors":nexts,
        "residual":residual,"L":L,"cap_ok":all(cap),"cap_by_phase":cap,
        "all_distinct":len(set(X))==u,"three_coprime":all(x%3 for x in X),
        "primitive_word":all(any(e[t]!=e[(t+shift)%u] for t in range(u)) for shift in range(1,u)),
        "small_basin_guard_applicable":u>=512,
        "product":str(product_a),"gcd_u_z":gcd(u,n-u),
        "gap_gcd":gcd(*[et-1 for et in e]),
    }


def run(u_min,u_max):
    counts=Counter()
    by_u=defaultdict(Counter)
    examples={}
    smallest_by_type = {}
    for u in range(u_min,u_max+1):
        for n in range(u+1,2*u):
            D=(1<<n)-3**u
            if D<=0:
                continue
            counts['rows']+=1
            by_u[str(u)]['rows']+=1
            for e in legal_words(u,n):
                counts['legal_rooted_words']+=1
                by_u[str(u)]['legal_rooted_words']+=1
                for i in range(u):
                    for j in range(i+1,u):
                        counts['two_cut_configurations']+=1
                        by_u[str(u)]['two_cut_configurations']+=1
                        k,E,P = segment(e, list(range(i+1,j+1)))
                        l,F,Q = segment(e, [(j+1+r)%u for r in range(u-k)])
                        assert k+l==u and E+F==n and P%2==Q%2==1
                        for p in divisors(P):
                            for q in divisors(Q):
                                if p==q or gcd(p,q)!=1:
                                    continue
                                counts['exchange_pairs']+=1
                                by_u[str(u)]['exchange_pairs']+=1
                                NA=3**l*(P//p)+(1<<E)*(Q//q)
                                NB=(1<<F)*(P//p)+3**k*(Q//q)
                                if NA % D or NB % D:
                                    continue
                                a=NA//D; b=NB//D
                                assert a>=1 and b>=1
                                counts['integral_a_b']+=1
                                by_u[str(u)]['integral_a_b']+=1
                                if not (a%2 and b%2):
                                    continue
                                counts['odd_a_b']+=1
                                by_u[str(u)]['odd_a_b']+=1
                                A=p*a; B=q*b
                                w=state_witness(u,n,e,i,j,p,q,A,B,a,b,P,Q)
                                if w is None:
                                    continue
                                counts['all_outgoing_exact']+=1
                                by_u[str(u)]['all_outgoing_exact']+=1
                                for label,cond in [('cap_ok',w['cap_ok']),('distinct',w['all_distinct']),('three_coprime',w['three_coprime']),('cap_distinct',w['cap_ok'] and w['all_distinct']),('full_joint',w['cap_ok'] and w['all_distinct'] and w['three_coprime'])]:
                                    if cond:
                                        counts[label]+=1
                                        by_u[str(u)][label]+=1
                                        examples.setdefault(label,w)
                                if 'all_outgoing_exact' not in examples:
                                    examples['all_outgoing_exact']=w
    return {"domain":{"u_min":u_min,"u_max":u_max,"every_legal_rooted_e":True,"all_two_cut_configurations":True,"all_coprime_divisor_pairs":True,"no_basins_for_u_under_512":True},
            "counts":dict(sorted(counts.items())),
            "by_u":{k:dict(sorted(v.items())) for k,v in sorted(by_u.items(),key=lambda z:int(z[0]))},
            "first_examples":examples}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--u-min',type=int,required=True)
    ap.add_argument('--u-max',type=int,required=True)
    ap.add_argument('--output',required=True)
    args=ap.parse_args()
    assert 3<=args.u_min<=args.u_max<=9, "Exceeding preregistered upper bound"
    out=run(args.u_min,args.u_max)
    with open(args.output,'w',encoding='utf-8') as f:
        json.dump(out,f,indent=2,sort_keys=True)
    print('COUNTS',json.dumps(out['counts'],sort_keys=True))
    print('BY_U',json.dumps(out['by_u'],sort_keys=True))
    for key,w in out['first_examples'].items():
        print('EXAMPLE',key,'u',w['u'],'n',w['n'],'p/q',f"{w['p']}/{w['q']}",
              'cuts',w['cut_edges'],'cap',w['cap_ok'],'distinct',w['all_distinct'],'three_coprime',w['three_coprime'],
              'e',w['e'],'X',w['X'])

if __name__=='__main__':
    main()
