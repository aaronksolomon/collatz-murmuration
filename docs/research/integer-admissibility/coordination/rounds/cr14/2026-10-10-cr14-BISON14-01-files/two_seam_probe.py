#!/usr/bin/env python3
"""BISON14 preregistered exact two-seam product test (standard library)."""
from fractions import Fraction
from collections import defaultdict
from math import gcd

MAX_ROOT = 50_000
MAX_LEN = 12
MAX_TOTAL = 24
BUCKET = 12
OUTPUT_LIMIT = 20

def step(x):
    y = 3*x + 1
    e = (y & -y).bit_length()-1
    return y >> e, e

def fragments():
    bins = defaultdict(list)
    segments = 0
    for a in range(5, MAX_ROOT+1, 2):
        if a % 3 == 0:
            continue
        path = [a]
        es = []
        x = a
        for k in range(1, MAX_LEN+1):
            x,e = step(x)
            if x <= 1 or x % 3 == 0:
                break
            es.append(e)
            ratio = Fraction(x,a)
            # Include the first k source states, but not the actual outgoing endpoint.
            item = (a, k, sum(es), tuple(es), tuple(path), x)
            if len(bins[ratio]) < BUCKET:
                bins[ratio].append(item)
            segments += 1
            path.append(x)
    return bins, segments

def canonical_rotations(es):
    u=len(es); n=sum(es)
    for shift in range(u):
        er=es[shift:]+es[:shift]
        L=[0]; E=0
        ok=True
        for t in range(1,u+1):
            E+=er[t-1]
            h=(t*n)//u-E
            if h<0:
                ok=False; break
            L.append(h)
        if ok and L[-1]==0:
            yield shift,er,L

def cap_check(es, xs, shift, L):
    u=len(es); n=sum(es); D=(1<<n)-pow(3,u)
    mech=[((t+1)*n)//u-(t*n)//u for t in range(u)]
    rho=0; E=0
    for t,e in enumerate(mech):
        rho += (1<<E)*pow(3,u-1-t)
        E+=e
    xx=xs[shift:]+xs[:shift]
    return all(x*D < (1<<(h+1))*rho for x,h in zip(xx,L))

def main():
    bins,seg_count=fragments()
    drifts = len(bins)
    stats=defaultdict(int); samples=[]
    visited=set()
    for ratio, segs1 in bins.items():
        if ratio == 1:
            continue
        opposite=1/ratio
        if opposite not in bins:
            continue
        key=tuple(sorted((ratio,opposite)))
        if key in visited:
            continue
        visited.add(key)
        for a in segs1:
            for b in bins[opposite]:
                stats['paired_records']+=1
                u=a[1]+b[1]; n=a[2]+b[2]
                if u>MAX_TOTAL or not (u<n<2*u):
                    continue
                D=(1<<n)-pow(3,u)
                if D<=0 or gcd(u,n-u)!=1:
                    continue
                stats['window_coprime_positive']+=1
                # Exactly the r and s outgoing edges from fragments; two are unmatched.
                xs=list(a[4]+b[4])
                es=list(a[3]+b[3])
                bad=[t for t in range(u) if step(xs[t])[0] != xs[(t+1)%u]]
                if len(bad)!=2:
                    continue
                stats['two_bad']+=1
                if ratio * opposite != 1: raise AssertionError('drift')
                # Full product equality, independently from ratio.
                left=1; right=1
                for x,e in zip(xs,es):
                    left *= 3*x+1
                    right *= (1<<e)*x
                assert left == right
                rotations=list(canonical_rotations(es))
                if not rotations:
                    continue
                stats['canonically_legal']+=1
                distinct=(len(set(xs))==len(xs))
                stats['pairwise_distinct' if distinct else 'nondistinct']+=1
                caps=any(cap_check(es,xs,s,L) for s,er,L in rotations)
                stats['cap_pass' if caps else 'cap_fail']+=1
                if len(samples)<OUTPUT_LIMIT:
                    samples.append({'A':a[0],'B':b[0],'r':a[1],'s':b[1],
                                    'u':u,'n':n,'D':D,'drift':str(ratio),
                                    'word':''.join(map(str,es)),'xs':xs,
                                    'bad':bad,'min':min(xs),'distinct':distinct,
                                    'cap':caps,'canonical_shifts':[s for s,_,_ in rotations][:5]})
    print({'roots_up_to':MAX_ROOT,'fragment_count':seg_count,
           'unique_drift_buckets':drifts,'bucket_cap':BUCKET,
           'stats':dict(stats)})
    for sample in samples:
        print(sample)

if __name__=='__main__':
    main()
