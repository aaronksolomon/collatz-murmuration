#!/usr/bin/env python3
"""Independent SPRUCE03/16 arithmetic check of BIRCH03/12 GCW85-r1."""
import argparse
import json
from fractions import Fraction
from math import comb

U,Z=137528045312,80448749305
MASS=Fraction(583575000,68)

def cd(a,b):
    return -(-a//b)

def count(L,Q):
    if Q<0:return 0
    total=0
    for j in range(max(1,cd(L-Q,2)),(L+1)//2+1):
        available=min(Q,L-2*j+1)
        if available>=0:
            total+=comb(available+j-1,j-1)
    return total

def audit(lo,hi):
    assert count(41,7)==353630
    assert count(41,8)==843944
    assert count(38,10)==2153308
    rows=[]
    for ell in range(lo,hi+1):
        upper=Fraction(0)
        raw=0
        terms=[]
        unrecorded=[]
        for r in range(max(1,cd(2*ell-29,3)),48):
            qcone=(3*r+29-2*ell)//5
            if qcone<0:continue
            if r+2*ell<85 or cd(85-r,2)>ell:
                unrecorded.append(r)
                continue
            C=cd((r+ell)*Z,U)
            raw+=count(85-r,qcone)
            for Q in range(qcone+1):
                hmin=max(0,ell+Q-C)
                val=count(85-r,Q)
                upper+=Fraction(val,1<<hmin)
                if ell in (49,50):terms.append([r,Q,hmin,val])
        rows.append({'ell':ell,'upper':[upper.numerator,upper.denominator],
          'raw':raw,'uncovered':unrecorded,'excluded':not unrecorded and upper<MASS,
          'r_q_h_count':terms if ell in (49,50) else None})
    assert next(r for r in rows if r['ell']==49)['upper']==[190107935,16]
    assert next(r for r in rows if r['ell']==50)['upper']==[1073201355,128]
    return {'threshold':[MASS.numerator,MASS.denominator],
       'rows':rows,'checks':{'N41_7':count(41,7),'N41_8':count(41,8),'N38_10':count(38,10)}}

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--ell-min',type=int,default=49)
    a.add_argument('--ell-max',type=int,default=63)
    o=a.parse_args()
    assert 49<=o.ell_min<=o.ell_max<=63
    print(json.dumps(audit(o.ell_min,o.ell_max),sort_keys=True,indent=2))
