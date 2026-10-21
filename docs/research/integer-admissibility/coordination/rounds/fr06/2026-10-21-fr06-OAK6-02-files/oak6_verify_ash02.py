#!/usr/bin/env python3
"""OAK6 independent finite verification of ASH6/02's conditional root caps.

Preregistered in 2026-10-21-fr06-OAK6-02-files/run.md before execution.
Only exact rational/integer arithmetic; counts saturated crossing codes by a
prefix-surplus dynamic program independent of the authors' binomial evaluator.
"""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
import json

U, Z = 137528045312, 80448749305
C0 = F(23343 * 1036078, 5440000 * 2**20 * (2**40 + 1))
DYADIC = 2**32
THRESHOLDS = {32: F(15779,1000), 33: F(12772,1000),
              34: F(10334,1000), 35: F(8361,1000),
              36: F(5027,1000), 37: F(4067,1000),
              38: F(2460,1000), 39: F(1481,1000),
              40: F(1193,1000)}

@lru_cache(None)
def crossing(L, q):
    """Saturated final-letter codes, total surplus <= q, by prefix DP."""
    if q < 0: return 0
    ways = {0: 1}   # prior surplus --> number of prefix words of length k
    tally = 0
    for k in range((L + 1)//2):
        next_ways = defaultdict(int)
        for a, count in ways.items():
            if 2*k + a >= L: continue
            need = max(0, L-2*k-a-2)
            if a + need <= q:
                tally += count     # saturated terminal letter (one code)
            for d in range(max(0,min(q-a, L-1-2*(k+1)-a)+1)):
                next_ways[a+d] += count
        ways = dict(next_ways)
        if not ways: break
    return tally

def secant(v):
    return 1-F(4,7)*v if 2*v<=1 else F(13,14)-F(3,7)*v

def ceil_ratio(x):
    return -(-x.numerator // x.denominator)

def dyadic_ceil(x):
    return F(ceil_ratio(DYADIC*x),DYADIC)

def positional_coeffs(K, v):
    gamma=(1+F(2,3)*v)/(1+F(1,2**40))
    assert 1<gamma<2
    m=ceil_ratio(K*(2-gamma))
    assert 1 <= m <= K
    g=sum((dyadic_ceil(F(K,K+i)) for i in range(K)), F(0))
    h=min(K*secant(v),sum((dyadic_ceil(1/(gamma+F(i,K))) for i in range(m)),F(0)))
    return g,h

def capacity(ell,J):
    adaptive=F(0)
    position=F(0) if ell>=34 else None
    old=F(0) if ell>=34 else None
    viable=0; nonuniform=0; maxK=1
    for r in range(1,48):
        R=r+ell
        k,t=divmod(R*Z,U)
        v=F(U-t,U)
        b=secant(v)
        qc=(3*r+29-2*ell)//5
        for h in range(10):
            H=min(h+J,r+2*ell)
            L=H-r
            K=2**(h+J-H)
            assert r<H<=r+2*ell
            low=min(qc,h+k-ell)
            high=min(qc,h+k+1-ell)
            nlow=crossing(L,low)
            nhigh=crossing(L,high)
            assert 0<=nlow<=nhigh
            # Compare with best valid earlier FR05 transcript stop.
            if old is not None:
                h_old=h+72 if ell==34 else h+J
                k_old=2**(J-72) if ell==34 else 1
                nlo_old=crossing(h_old-r,low)
                nhi_old=crossing(h_old-r,high)
                old+=F(k_old,2**h)*(nlo_old+b*(nhi_old-nlo_old))
            if nhigh == 0: continue
            viable+=1
            maxK=max(maxK,K)
            if K>1: nonuniform+=1
            if ell>=35: assert H == h+J and K==1
            if ell==34 and J==72: assert H==h+72 and K==1
            adaptive+=F(K,2**h)*(nlow+b*(nhigh-nlow))
            if position is not None:
                g,hcoef=positional_coeffs(K,v)
                assert g*nlow+hcoef*(nhigh-nlow)<=K*(nlow+b*(nhigh-nlow))
                position+=F(1,2**h)*(g*nlow+hcoef*(nhigh-nlow))
    if ell>=35 or (ell==34 and J==72):
        assert old==adaptive
    if position is not None: assert position<=adaptive
    B=position if position is not None else adaptive
    return {'ell':ell,'J':J,'B':B,'adaptive':adaptive,
            'old':old,'viable':viable,'mixed':nonuniform,'maxK':maxK,
            'ratio':(1+B)/(C0*2**71),
            'band_emptied':1+B<=C0*2**(J-1)}

if __name__=='__main__':
    rows=[capacity(ell,J) for ell in range(31,41) for J in range(72,76)]
    checks=[]
    exact_anchors={
        (32,75,'adaptive'):F(8851717082969595534341,61612564299776),
        (33,75,'adaptive'):F(7164636441121534179869,61612564299776),
        (34,75,'adaptive'):F(2899384173399510922025,30806282149888),
        (34,75,'B'):F(389030998577834535823684552569,4134749198284922814464),
        (34,75,'old'):F(2390164644104456904351,7701570537472),
    }
    for (ell,J,key),expected in exact_anchors.items():
        observed=next(z[key] for z in rows if z['ell']==ell and z['J']==J)
        assert observed==expected, f'anchor mismatch {ell},{J},{key}: {observed} != {expected}'
        checks.append([ell,J,key,'PASS'])
    caps=[]
    for ell,threshold in THRESHOLDS.items():
        particular=[p for p in rows if p['ell']==ell]
        # Implication: for every band, x>=threshold*2^71 impossible.
        for p in particular:
            J=p['J']
            left=max(F(2**(J-1)), threshold*2**71)
            allowed=(left < 2**J and 1+p['B']>C0*left)
            assert not allowed, f'false global ceiling at ell{ell}, J{J}'
        caps.append([ell,str(threshold),max((p['ratio'] for p in particular if not p['band_emptied']),default=F(0))])
    evidence={'anchors':checks,'caps':[{'ell':ell,'threshold':t,'max_active_ratio':str(mx)} for ell,t,mx in caps],
              'rows':[{'ell':p['ell'],'J':p['J'],'B':str(p['B']),
                       'adaptive':str(p['adaptive']),'old':str(p['old']),
                       'ratio':str(p['ratio']),'viable':p['viable'],
                       'mixed':p['mixed'],'maxK':p['maxK'],
                       'band_emptied':p['band_emptied']} for p in rows],
              'unique_dp_inputs':crossing.cache_info().currsize}
    with open('/mnt/data/oak6_ash02_exact_results.json','w') as f:
        json.dump(evidence,f,indent=2);f.write('\n')
    print('verified rows',len(rows),'potential strata',len(rows)*470,
          'DP calls',crossing.cache_info().currsize,'anchors',len(checks),
          'ceilings',len(caps))
    for ell, t, mx in caps:
        print(f'ell {ell:2d}: cutoff coefficient <{t}; strongest active ratio approx {float(mx):.9f}')
    print('ell34 J75 mixed feasible',next(p['mixed'] for p in rows if p['ell']==34 and p['J']==75))
