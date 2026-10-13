#!/usr/bin/env python3
"""ASPEN04/15 independent preregistered finite checks of ELM04 S47 arithmetic.

Only finite exact arithmetic, not the original-selected semantic inclusion,
true head/root or attained physical path, is audited by this program.
"""
from fractions import Fraction as F
from math import comb
import json, sys

U = 137528045312
Z = 80448749305
WEIGHT = F(145893750,17)
C8 = 80940545457
T = {32:F(35,2), 33:F(115,128),34:F(3,128)}

def ceildiv(a,b): return -((-a)//b)
def lowq_cap(ell):
    return sum(comb(ell+q-1,q)*max(0,48-max(1,ceildiv(2*ell+5*q-29,3))) for q in range(3))
def fmt(f): return f'{f.numerator}/{f.denominator}'

def main():
    checks={}
    early=ceildiv(80000,47)
    highC=(2*Z)//2000001
    qT=(U-1)//90000
    checks['time_1703']=early==1703
    checks['incoming_80448']=highC==80448
    checks['chronological_1528089']=qT==1528089
    checked=[]
    for ell in range(32,45):
        miss=T.get(ell,F(0))
        cap=F(C8//(62+ell),128)
        C=WEIGHT-991-miss-cap
        N=lowq_cap(ell)
        coarse=1853870 if ell==32 else 1923993 if ell==33 else 1993993
        bound=18548 if ell==32 else 19109 if ell==33 else 33211
        passes=C>coarse and N<=bound
        checks[f'ell{ell}_actual_cap']=passes
        after_age=C-early-N
        D=after_age-highC
        checks[f'ell{ell}_D>1753171']=D>1753171
        checked.append((ell,C,N,after_age,D,coarse,bound))
    Dmin=min(x[4] for x in checked)
    lower=F(1753171)-1-qT
    weight=lower/2
    checks['matching_upper_target']=lower==225081 and weight==F(225081,2) and weight>73392
    checks['pair_count']=int(weight)+1==112541
    summary={
        'source':'ELM04/12 source 1e89ffed43bf03c1c797ef34452b4f0e63441f91',
        'python':sys.version.split()[0],
        'all_pass':all(checks.values()),'pass_count':sum(checks.values()),'test_count':len(checks),
        'early_count':early,'incoming_highC_count':highC,'QT':qT,
        'exact_min_D':fmt(Dmin),'published_uniform_lower_D':1753171,
        'near_later_lower':fmt(lower),'matching_lower':fmt(weight),'min_integer_pairs':int(weight)+1,
        'checks':checks,
    }
    print('SUMMARY '+json.dumps(summary,sort_keys=True))
    print('ELL,EXACT_COARSE_C_LOWER,LOWQ_EXACT_CAP,AFTER_AGE_Q_LOWER,D_EXACT_LOWER,COARSE_SOURCE_BOUND,LOWQ_UNIFORM_CAP')
    for ell,C,N,P,D,coarse,bound in checked:
        print(f'{ell},{fmt(C)},{N},{fmt(P)},{fmt(D)},{coarse},{bound}')
    print('END '+('PASS' if all(checks.values()) else 'FAIL'))
    if not all(checks.values()): sys.exit(1)

if __name__=='__main__': main()
