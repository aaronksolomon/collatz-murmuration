#!/usr/bin/env python3
"""BOBCAT14/01: exhaustive finite two-seam factor search; Python stdlib only."""
from itertools import product
from math import gcd
from collections import Counter
import json, time

LIMIT_SECONDS = 28
START = time.monotonic()
counts = Counter()
examples = []
capped = []
truncated = False

def fact(n):
    r = {}
    k = 2
    while k * k <= n:
        while n % k == 0:
            r[k] = r.get(k, 0) + 1
            n //= k
        k = 3 if k == 2 else k + 2
    if n > 1: r[n] = r.get(n, 0) + 1
    return r

def divisors_power2_times_b1b2(n, b1, b2):
    f = {2: n}
    for val in (b1, b2):
        for k,v in fact(val).items():
            f[k] = f.get(k, 0) + v
    ds = [1]
    for prime, exponent in f.items():
        ds = [d*prime**j for d in ds for j in range(exponent + 1)]
    return ds

def numerator(word):
    m, pref, s = len(word), 0, 0
    for j, e in enumerate(word):
        s += (2**pref) * (3**(m-1-j))
        pref += e
    return s

def expanded(start, seq):
    x = start
    values = []
    for e in seq:
        if x <= 1 or x % 2 == 0: return None
        value = 3*x + 1
        if value % (2**e) != 0 or value % (2**(e+1)) == 0: return None
        values.append(x)
        x = value // (2**e)
    return values, x

for u in range(5,10):
  if time.monotonic()-START > LIMIT_SECONDS: truncated=True; break
  for e in product((1,2,3),repeat=u):
    n=sum(e)
    if not (u < n < 2*u and 2**n>3**u and gcd(u,n-u)==1): continue
    E=[0]
    for v in e: E.append(E[-1]+v)
    m=[t*n//u for t in range(u+1)]
    if any(E[t]>m[t] for t in range(u+1)): continue
    counts['legal_words'] += 1
    D=2**n-3**u
    rho=numerator(e)
    rho_mech=sum(2**m[t]*3**(u-1-t) for t in range(u))
    for p in range(1,u):
      counts['cut_pairs'] += 1
      A=sum(e[:p]); B=sum(e[p:])
      a=3**p; c=3**(u-p)
      b=numerator(e[:p]); d=numerator(e[p:])
      N=2**n*b*d
      for f in divisors_power2_times_b1b2(n,b,d):
        for sign in (1,-1):
          F=sign*f; G=sign*(N//f)
          counts['divisor_sign_pairs'] += 1
          xxnum=F+c*b; yynum=G+a*d
          if xxnum % D or yynum % D: continue
          x=xxnum//D; y=yynum//D
          if x<=1 or y<=1 or x%2==0 or y%2==0: continue
          counts['odd_integer_starts'] += 1
          first=expanded(x,e[:p]); second=expanded(y,e[p:])
          if first is None or second is None: continue
          counts['all_actual_valns'] += 1
          vals=first[0]+second[0]
          # A defect is measured against the *assigned* next phase.
          if first[1]==y or second[1]==x: continue
          counts['both_seams_broken'] += 1
          if len(set(vals))!=u or any(v%3==0 for v in vals): continue
          counts['distinct_3free'] += 1
          lhs=1
          rhs=2**n
          for v in vals:
            lhs*=3*v+1
            rhs*=v
          assert lhs==rhs
          cap_all=all(vals[t]*D < 2**(m[t]-E[t]+1)*rho_mech for t in range(u))
          if cap_all: counts['under_physical_caps'] += 1
          rec={
            'u':u,'n':n,'D':D,'p':p,'word':''.join(map(str,e)),
            'x':x,'y':y,'states':vals,'actual_successors':[ (3*v+1)//(2**ee) for v,ee in zip(vals,e) ],
            'seam_defects':[2**e[p-1]*y-3*vals[p-1]-1,2**e[-1]*x-3*vals[-1]-1],
            'rho_minus_Dx':rho-D*x,'cap':cap_all,
            'phase_caps_ceil':[ (2**(m[t]-E[t]+1)*rho_mech+D-1)//D for t in range(u) ],
            'basin':min(vals)>2**71
          }
          if len(examples)<8: examples.append(rec)
          if cap_all and len(capped)<8: capped.append(rec)
      if time.monotonic()-START > LIMIT_SECONDS:
        truncated=True;break
    if truncated:break
  if truncated:break

print(json.dumps({
  'scope':'u=5..9 canonical legal gcd-one e in {1,2,3}, two fixed seams',
  'elapsed':round(time.monotonic()-START,3),
  'truncated':truncated, 'counts':dict(counts),
  'first_examples':examples, 'first_capped_examples':capped
}, indent=2))
