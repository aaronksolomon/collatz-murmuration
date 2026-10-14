#!/usr/bin/env python3
"""RAVEN14/31; exact 470-mask BISON-C1 phase-lattice audit. See run.md."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
import json

E=(1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
L=(0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1,0)
X=(47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)
M=F(548440271,5077565)
V=[2**(L[i]+1)*M for i in range(17)]
V[0]=M
BASE=(9,14,16)
REST=tuple(i for i in range(17) if i not in BASE)

def ff(x): return 3+1/x
def ww(x): return 1/(x*(3*x+1))
def curv(x): return (6*x+1)/(x*x*(3*x+1)**2)
def ceil(x): return -((-x.numerator)//x.denominator)

def water(group,s):
    remaining=s; order=sorted(group,key=lambda i:V[i]); out={}
    for pos,i in enumerate(order):
        avg=remaining/(len(order)-pos)
        if avg<=V[i]:
            out.update({j:avg for j in order[pos:]});break
        out[i]=V[i];remaining-=V[i]
    assert len(out)==len(group) and sum(out.values(),F(0))==s
    return out

def gaps(i,optimum):
    residue,step=(3,4) if E[i]==1 else (1,8)
    assert E[i] in (1,2)
    kmax=ceil((V[i]-residue)/step)-1
    if kmax<0:return None
    point=(optimum-residue)/step
    kfloor=point.numerator//point.denominator
    trial={max(0,min(kmax,k)) for k in (0,kmax,kfloor,kfloor+1)}
    d=min(abs(F(residue+step*k)-optimum) for k in trial)
    return d,V[i]-residue-step*kmax

def run(fixed):
    fixed=set(fixed)
    one=[i for i in range(17) if i not in fixed and E[i]==1]
    two=[i for i in range(17) if i not in fixed and E[i]==2]
    assert one and two and all(0<X[i]<V[i] for i in fixed)
    mf=sum((F(3*X[i]+1,2**E[i])-X[i] for i in fixed),F(0))
    assert mf.denominator==1 and mf.numerator%2==0
    c=4*mf+2*len(one)+len(two)
    a=sum((V[i] for i in one),F(0));b=sum((V[i] for i in two),F(0))
    lo=max(F(0),-c/2);hi=min(a,(b-c)/2)
    if lo>=hi:return 'moment_infeasible',None
    s=hi;t=2*s+c
    v={**water(one,s),**water(two,t)}
    assert sum((F(3*v[i]+1,2**E[i])-v[i] for i in v),F(0))+mf==0
    if s<a:mu=2*ww(next(v[i] for i in one if v[i]<V[i]))
    elif t<b:mu=-4*ww(next(v[i] for i in two if v[i]<V[i]))
    else:mu=F(0)
    gap=F(0);ncaps=0
    for i,vi in v.items():
        pair=gaps(i,vi)
        if pair is None:return 'lattice_empty',None
        d,g=pair
        gap+=curv(V[i])*d*d/2
        tangent=-ww(vi)+mu*(F(3,2**E[i])-1)
        if vi==V[i]:
            assert tangent<=0
            gap-=tangent*g;ncaps+=1
        else:assert tangent==0
    assert ncaps>=1 and gap>0
    P=F(1)
    for i in range(17):P*=ff(F(X[i]) if i in fixed else v[i])
    real=P/(2**27); quant=real*(1+gap)
    if real>=1:return 'real_joint_infeasible',None
    return ('real_feasible_QL_reject' if quant>=1 else 'real_feasible_QL_nonreject'),(real,quant,gap)

def main():
    assert len(E)==len(X)==17 and len(L)==18 and sum(E)==27
    assert all(0<=z<=2 for z in L) and L[0]==L[-1]==0
    assert len(REST)==14 and sum(comb(14,k) for k in range(4))==470
    assert all(0<X[i]<V[i] for i in range(17))
    counts={};most=None;least=None;maxgap=None
    for k in range(4):
        for extra in combinations(REST,k):
            fixed=tuple(sorted(BASE+extra));label,vals=run(fixed)
            counts[label]=counts.get(label,0)+1
            if vals is None:continue
            rec=(fixed,*vals)
            if most is None or vals[1]>most[2]:most=rec
            if least is None or vals[1]<least[2]:least=rec
            if maxgap is None or vals[2]>maxgap[3]:maxgap=rec
    assert sum(counts.values())==470
    def detail(rec):
        if rec is None:return None
        fixed,real,quant,gap=rec
        return {'fixed_indices':fixed,'real_product_over_target':str(real),
                'QL_product_over_target':str(quant),'QL_log_penalty':str(gap)}
    result={'status':'completed_exact_470_masks','source':'BISON14-C1 canonical saved vector',
            'u':17,'n':27,'base_fixed':BASE,'optional_fixed_count':'0..3',
            'candidate_optional_indices':REST,'root_cap_at_zero':str(M),
            'counts':counts,'all_cases_same':len(counts)==1,
            'max_QL_ratio':detail(most),'min_QL_ratio':detail(least),
            'max_QL_penalty':detail(maxgap),'mask_order':'combinations of REST in ascending size and lex order',
            'calculation':'Fraction exact sharp binary waterfill and RAVEN-QL1 cap/KKT lattice test'}
    path=Path(__file__).with_name('results.json')
    path.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print('470 cases:',counts)
    print('max QL ratio mask',most[0], 'approx',float(most[2]))
    print('result bytes',path.stat().st_size)

if __name__=='__main__':main()
