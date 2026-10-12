#!/usr/bin/env python3
"""CR14 PUMA14/15: exact bounded odd 3-unit equal-sum/product triple filter."""
import argparse,json
from collections import Counter
from fractions import Fraction

def norm(r,s):return r*r+r*s+s*s

def tri(r,s):return (r,s,-r-s)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--t-min',type=int,required=True)
    ap.add_argument('--t-max',type=int,required=True)
    ap.add_argument('--shift',type=int,required=True)
    ap.add_argument('--output',required=True)
    args=ap.parse_args()
    assert (args.t_min,args.t_max,args.shift)==(20,150,16)
    c=Counter(); examples=[]; first_by_params={};best=None
    for a in range(-16,17):
     for b in range(-16,17):
      for cc in range(-16,17):
       numerator=7*(2*a+b)-11*cc
       if numerator%13:continue
       d=numerator//13
       if not -16<=d<=16:continue
       c['linear_matched_quads']+=1
       delta=norm(cc,d)-norm(a,b)
       if delta==0:continue
       c['nonzero_delta_quads']+=1
       for t in range(20,151):
        c['t_checked']+=1
        A=tri(7*t+a,b);B=tri(3*t+cc,5*t+d)
        if sorted(A)==sorted(B):continue
        gamma=A[0]*A[1]*A[2]-B[0]*B[1]*B[2]
        if gamma%delta:continue
        n=-gamma//delta
        if n<=0:continue
        c['positive_integer_center']+=1
        X=tuple(n+x for x in A);Y=tuple(n+y for y in B)
        if min(X+Y)<1:continue
        c['positive_entries']+=1
        if not all(x&1 for x in X+Y):continue
        c['odd_entries']+=1
        if not all(x%3 for x in X+Y):continue
        c['odd_three_unit_entries']+=1
        assert sum(X)==sum(Y)
        assert X[0]*X[1]*X[2]==Y[0]*Y[1]*Y[2]
        assert sorted(X)!=sorted(Y)
        low=min(X+Y);w=max(X+Y)-low
        assert 54*low<=w**3, ('W3S contradiction',a,b,cc,d,t,X,Y)
        c['verified_w3s_spread']+=1
        ex={'a':a,'b':b,'c':cc,'d':d,'t':t,'center':n,'N':low,'W':w,'X':X,'Y':Y,'ratio':float(Fraction(low,w**3)),'delta_e2':delta,'delta_e3':gamma}
        if len(examples)<8:examples.append(ex)
        first_by_params.setdefault((a,b,cc,d),ex)
        if best is None or ex['ratio']>best['ratio']:best=ex
    data={'domain':vars(args),'counts':dict(c),'parameter_families':len(first_by_params),'examples':examples,'best_ratio_example':best}
    with open(args.output,'w',encoding='utf8') as f:json.dump(data,f,indent=2,sort_keys=True)
    print(json.dumps({'counts':dict(c),'parameter_families':len(first_by_params),'first':examples[:2],'best':best},indent=2))
if __name__=='__main__':main()
