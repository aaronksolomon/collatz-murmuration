#!/usr/bin/env python3
"""BIRCH04/08 preregistered exact S129-head prefix scan for fixed B5 source."""
from fractions import Fraction
from collections import Counter
import json

U=137528045312
Z=80448749305
N=U+Z
T=900
H=6
SOURCE=208768560647047556890619
A=Fraction(3**T,2**(T+(T*Z)//U-H))
MINS=2**71
XMIN=2**71+3
XMAX=2**75
PREF=1568693

def floorfrac(q): return q.numerator//q.denominator

def ceilfrac(q): return -floorfrac(-q)

def Uof(j): return j*Z//U

def m(j): return j*N//U

def v2(v):return (v & -v).bit_length()-1

V=Fraction(SOURCE,1)/A
lo=max(XMIN,floorfrac(V-300)+1)
hi=min(XMAX-1,ceilfrac(V)-1)
assert 0<hi-lo+1<=301
eligible={m(r)-1:r for r in range(1,29) if Uof(r)-Uof(r-1)==1}
assert len(eligible)==16
assert len(set(eligible.values()))==16

prefix_failure=Counter()
first_support_mismatch=Counter()
survivors=[]
ages=[]
for x in range(lo,hi+1):
    if x%2!=1: continue
    p=V-x
    assert 0<p<300 and XMIN<=x<XMAX
    ages.append(x)
    mismatch=v2(7153*x+PREF)
    if mismatch not in eligible:
        first_support_mismatch['not_in_S129_first_support']+=1
    else:
        first_support_mismatch['in_S129_first_support']+=1
    t=x
    h=0
    total_e=0
    first_r=None
    cross=None
    bad=None
    for j in range(34):
        if t<MINS:
            bad=('min_at_source',j)
            break
        e=v2(3*t+1)
        nxt=(3*t+1)//(2**e)
        newh=h+Uof(j+1)-Uof(j)-(e-1)
        total_e+=e
        if cross is None and total_e>=34:
            cross=j+1
        if newh<0:
            bad=('canonical_height_negative',j+1)
            break
        if first_r is None and newh>0:
            first_r=j+1
        h=newh
        t=nxt
    if bad is None and t<MINS:
        bad=('min_at_endpoint',34)
    if bad is None and first_r is None:
        bad=('no_first_support_by_28',34)
    if bad is None and first_r>28:
        bad=('first_support_after_28',first_r)
    if bad is None and first_r!=eligible.get(mismatch):
        bad=('mismatch_vs_first_support',first_r)
    if bad is None and cross is None:
        bad=('missing_exponent34_crossing',34)
    if bad is None:
        survivors.append({'x':str(x),'first_support_r':first_r,'first_shift_bit':mismatch,'head_cross_at_odd_step':cross,'head_prefix_exponent_total_34':total_e,'height_after_34':h,'state_after_34':str(t),'source_age_floor':floorfrac(p)})
    else:
        prefix_failure[bad[0]]+=1

assert len(ages)<=151
assert sum(prefix_failure.values())+len(survivors)==len(ages)
# Every surviving candidate must have passed S129 first-support as an independently checked necessary gate.
assert all(d['first_shift_bit'] in eligible and eligible[d['first_shift_bit']]==d['first_support_r'] for d in survivors)
result={
 'source_phase':T,'source_h':H,'source':str(SOURCE),
 'root_numeric_lower':str(lo),'root_numeric_upper':str(hi),
 'root_interval_integer_count':hi-lo+1,
 'odd_root_candidate_count':len(ages),
 'S129_possible_first_support_bits':list(sorted(eligible)),
 'S129_possible_first_support_count':len(eligible),
 'first_support_bit_precheck':dict(first_support_mismatch),
 'actual_head_failure_counts':dict(prefix_failure),
 'necessary_prefix_survivor_count':len(survivors),
 'necessary_prefix_survivors':survivors,
 'scope':'One fixed B5 source at index900; never assert licensed heads or actual root-to-source path',
 'test_status':'PASS exact finite head-prefix enumeration'
}
print(json.dumps(result,indent=2,sort_keys=True))
