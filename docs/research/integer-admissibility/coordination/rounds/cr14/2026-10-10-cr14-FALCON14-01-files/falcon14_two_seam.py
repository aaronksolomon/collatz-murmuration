#!/usr/bin/env python3
"""FALCON14 preregistered u<=10 two-seam factor audit, stdlib exact integers."""
from collections import Counter
from itertools import product
from math import isqrt

MAX_U = 10


def numerator(e):
    p = 1
    out = 0
    size = len(e)
    for j, a in enumerate(e):
        out += p * (3 ** (size - 1 - j))
        p <<= a
    return out


def is_primitive(w):
    n = len(w)
    return all(w != w[:d] * (n // d) for d in range(1, n) if n % d == 0)


def v2(x):
    assert x > 0
    return (x & -x).bit_length() - 1


def forward(start, es):
    states = []
    x = start
    for e in es:
        if x <= 0 or x % 2 != 1 or x % 3 == 0:
            return None
        states.append(x)
        y = 3*x + 1
        if v2(y) != e:
            return None
        x = y >> e
    return states, x


def signed_divisors(m):
    for a in range(1, isqrt(m)+1):
        if m % a:
            continue
        for v in (a, m//a):
            yield v
            yield -v
            if v == a and a*a == m:
                break


counts = Counter()
witnesses = {}
for u in range(3, MAX_U+1):
    for e in product((1, 2), repeat=u):
        counts['raw_words'] += 1
        n = sum(e)
        if n>=2*u or (1 << n) <= 3**u or not is_primitive(e):
            continue
        if any((t*n)//u - sum(e[:t]) < 0 for t in range(u+1)):
            continue
        D = (1 << n) - 3**u
        counts['legal_primitive_words'] += 1
        E = [0]
        for ee in e:
            E.append(E[-1]+ee)
        rho_mech = sum((1 << ((t*n)//u)) * (3**(u-1-t)) for t in range(u))
        for r in range(1,u):
            counts['splits'] += 1
            eb1=e[:r]; eb2=e[r:]
            E1=sum(eb1); E2=sum(eb2)
            alpha=3**r; gamma=3**(u-r)
            beta=numerator(eb1); delta=numerator(eb2)
            N=beta*delta
            for A in signed_divisors(N):
                counts['signed_divisors'] += 1
                B=N//A
                xx=gamma*beta + (1 << E1)*A
                zz=alpha*delta + (1 << E2)*B
                if xx%D or zz%D:
                    continue
                x=xx//D; z=zz//D
                counts['integer_root_pairs'] += 1
                if x <= 0 or z <= 0 or x%2==0 or z%2==0:
                    continue
                counts['positive_odd_root_pairs'] += 1
                left=forward(x,eb1)
                right=forward(z,eb2)
                if not left or not right:
                    continue
                states=left[0]+right[0]
                y1=left[1]; y2=right[1]
                assert y1*y2 == x*z
                counts['full_val_edges_product_balanced'] += 1
                isclose=(y1==z and y2==x)
                key='closing' if isclose else 'nonmatching'
                counts[key] += 1
                distinct=len(set(states))==u
                caps=all(states[t]*D < (1 << (((t*n)//u-E[t])+1))*rho_mech for t in range(u))
                counts[key+'_distinct']+=distinct
                counts[key+'_caps']+=caps
                counts[key+'_distinct_caps']+=distinct and caps
                if key not in witnesses:
                    witnesses[key]={'u':u,'e':e,'r':r,'D':D,'A':A,'B':B,
                        'x':x,'z':z,'states':states,'y_seams':(y1,y2),
                        'distinct':distinct,'caps':caps,
                        'root_ref_numer':numerator(e)}
                if distinct and caps and key+'_distinct_caps' not in witnesses:
                    witnesses[key+'_distinct_caps']={ 'u':u,'e':e,'r':r,'D':D,'A':A,'B':B,
                        'x':x,'z':z,'states':states,'y_seams':(y1,y2),
                        'distinct':distinct,'caps':caps, 'root_ref_numer':numerator(e)}

print('MAX_U',MAX_U)
print('COUNTS')
for key in sorted(counts):
    print(key, counts[key])
print('WITNESSES')
for key in sorted(witnesses):
    print(key, repr(witnesses[key]))
