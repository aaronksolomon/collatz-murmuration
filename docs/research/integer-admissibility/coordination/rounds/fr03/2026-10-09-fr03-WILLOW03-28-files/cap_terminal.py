"""WILLOW03/28: exact CAP27 uncaptured genuine-ARR mass with a same-word
terminal-height necessity. Execution preregistered on GitHub beforehand.
Pure finite integer/rational arithmetic, no physical-cycle enumeration.
"""
from __future__ import annotations
from fractions import Fraction
from math import comb
import json

U=137_528_045_312
Z=80_448_749_305
F=Fraction(145_893_750,17)

def ceildiv(a:int,b:int)->int:
    return -(-a//b)

def cap27_closed(ell:int)->Fraction:
    out=Fraction(0)
    for Q in range(35):
        rmin=max(1,ceildiv(2*ell+5*Q-29,3))
        hmin=rmin+Q+2*ell-74
        if hmin>9:break
        out+=comb(ell+Q-1,Q)*Fraction(10-max(0,hmin),2**hmin) if hmin>=0 else comb(ell+Q-1,Q)*(10-max(0,hmin))*(2**(-hmin))
    return out

def one(ell:int):
    term=Fraction(0)
    base=Fraction(0)
    per_r={}
    contrib=[]
    code_types=0
    for r in range(1,48):
        qmax=(3*r+29-2*ell)//5
        if qmax<0:continue
        c=ceildiv((r+ell)*Z,U)
        for Q in range(qmax+1):
            E=r+2*ell+Q
            nwords=comb(ell+Q-1,Q)
            hfloor=max(0,ell+Q-c)
            for h in range(10):
                if E>=h+75:continue
                n_lifts=2**max(0,h+73-E)
                mass=Fraction(nwords*n_lifts,2**h)
                base+=mass
                if h < hfloor:continue
                term+=mass
                per_r[r]=per_r.get(r,Fraction(0))+mass
                contrib.append((mass,r,Q,h,n_lifts,nwords,c))
                code_types += nwords
    assert term<=base
    top=sorted(contrib,reverse=True)[:5]
    return dict(ell=ell,term=str(term),cap_base=str(base),
                terminal_approx=float(term),cap_base_approx=float(base),
                compared_to_F=str(term-F),cap_lower=str(F-1-term),
                positive_capture=term+1<F,
                eligible_count_with_word_multiplicity=code_types,
                top=[dict(mass=str(mass),r=r,Q=Q,h=h,lifts=lifts,words=words,C_upper=c)
                    for mass,r,Q,h,lifts,words,c in top],
                renewal_caps=[dict(r=r, cap=str(val)) for r,val in sorted(per_r.items())])

def main():
    rows=[one(ell) for ell in range(1,45)]
    assert cap27_closed(27)==Fraction(14_580_805,8),cap27_closed(27)
    for row in rows:
        if row['ell']>=27:
            assert Fraction(row['cap_base'])==cap27_closed(row['ell']),(row['ell'],row['cap_base'],cap27_closed(row['ell']))
    assert all(Fraction(r['term'])==0 for r in rows if r['ell']>=35)
    print(json.dumps(dict(row={'u':U,'z':Z}, compulsory=str(F),cap27_at27=str(cap27_closed(27)),
                          interpretation='strict upper on true original selected uncaptured nonroot weight; no actual mass or cycle existence asserted',
                          rows=rows),sort_keys=True,indent=2))
if __name__=='__main__':main()
