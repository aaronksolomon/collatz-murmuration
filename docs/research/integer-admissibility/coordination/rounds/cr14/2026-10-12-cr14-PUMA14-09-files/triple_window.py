#!/usr/bin/env python3
"""CR14 PUMA14/09 bounded odd-integer equal-sum/product triple search."""
import argparse, json
from collections import Counter
from fractions import Fraction

def norm(r,s): return r*r+r*s+s*s

def offsets(v,s,t):
    r=v[0]*t+s[0]
    z=v[1]*t+s[1]
    return (r,z,-r-z)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--t-min',type=int,required=True)
    ap.add_argument('--t-max',type=int,required=True)
    ap.add_argument('--shift',type=int,required=True)
    ap.add_argument('--output',required=True)
    x=ap.parse_args()
    assert (x.t_min,x.t_max,x.shift)==(20,150,16), 'outside preregistered limits'
    counts=Counter()
    results=[]
    best=None
    for a in range(-x.shift,x.shift+1):
      for b in range(-x.shift,x.shift+1):
       for c in range(-x.shift,x.shift+1):
        div=7*(2*a+b)-11*c
        if div%13: continue
        d=div//13
        if abs(d)>x.shift: continue
        counts['linear_matched_quads']+=1
        delta=norm(c,d)-norm(a,b)
        if not delta: continue
        counts['nonzero_delta_quads']+=1
        for t in range(x.t_min,x.t_max+1):
         counts['t_checked']+=1
         A=offsets((7,0),(a,b),t)
         B=offsets((3,5),(c,d),t)
         if A==B or sorted(A)==sorted(B): continue
         gamma=A[0]*A[1]*A[2]-B[0]*B[1]*B[2]
         if gamma%delta: continue
         n=-gamma//delta
         if n<=0: continue
         counts['positive_integer_n']+=1
         X=[n+z for z in A]
         Y=[n+z for z in B]
         if min(X+Y)<1: continue
         counts['positive_triples']+=1
         if not all(v%2 for v in X+Y): continue
         counts['all_odd_triples']+=1
         assert sum(X)==sum(Y)
         assert X[0]*X[1]*X[2]==Y[0]*Y[1]*Y[2]
         if sorted(X)==sorted(Y): continue
         low=min(X+Y); high=max(X+Y); W=high-low
         row={'a':a,'b':b,'c':c,'d':d,'t':t,'center':n,'N':low,'W':W,
              'X':X,'Y':Y,'ratio_N_W3':float(Fraction(low,W**3)),
              'delta_e2':delta,'delta_e3':gamma}
         counts['nonpermutation_odd_equalpairs']+=1
         if low>W**3: counts['theorem_counterexamples']+=1
         if best is None or row['ratio_N_W3']>best['ratio_N_W3']:best=row
         if len(results)<6: results.append(row)
    out={'bounds':vars(x),'counts':dict(counts),'first_examples':results,'best_ratio_example':best}
    with open(x.output,'w',encoding='utf8') as f:json.dump(out,f,indent=2,sort_keys=True)
    print(json.dumps({'counts':dict(counts),'first':results[:2],'best':best},indent=2,sort_keys=True))
if __name__=='__main__':main()
