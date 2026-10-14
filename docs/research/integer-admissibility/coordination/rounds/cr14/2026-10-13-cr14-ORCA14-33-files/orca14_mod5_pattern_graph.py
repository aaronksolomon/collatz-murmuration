#!/usr/bin/env python3
"""ORCA14/33 preregistered exact 10-state modulo-five incoming-pattern graph."""
from hashlib import sha256
from pathlib import Path
import sympy as sp

x=sp.Symbol('X')
states=[(v,p) for v in range(5) for p in (1,2)]
idx={a:i for i,a in enumerate(states)}

def transition(v,e):
    if e == 1: return (4*v+3)%5
    if e == 2: return (2*v+4)%5
    raise ValueError(e)

def build(which):
    A=sp.zeros(10,10)
    for i,(v,prev) in enumerate(states):
        for e in (1,2):
            if which==1 and (prev==2 and e==1 and v in (1,2,4)):
                continue
            if which==2 and (prev==1 and e==2 and v in (1,2)):
                continue
            dest=(transition(v,e),e)
            A[i,idx[dest]]+=1
    return A

def audit(which):
    A=build(which)
    p=sp.Poly(A.charpoly(x).as_expr(),x)
    print(f'GRAPH H{which}: states=',states)
    print('MATRIX_ROWS=')
    for row in A.tolist(): print(' ', ' '.join(str(a) for a in row))
    print('CHAR_POLY=',p.as_expr())
    print('FACTORIZATION=',sp.factor(p.as_expr()))
    pos=[]
    for f,mult in sp.factor_list(p.as_expr())[1]:
        poly=sp.Poly(f,x)
        print('FACTOR=',f,'MULTIPLICITY=',mult)
        for interval,n in poly.intervals(eps=sp.Rational(1,10**7)):
            lo,hi=interval
            print(' REAL_ROOT_INTERVAL=',(lo,hi),'multiplicity=',n,'square_upper_lt_3=',bool(hi>0 and hi*hi<3))
            if hi>0:
                pos.append((lo,hi))
    assert pos
    rho_lo=max(lo for lo,hi in pos)
    rho_hi=max(hi for lo,hi in pos)
    print('SPECTRAL_RADIUS_RATIONAL_BRACKET=',(rho_lo,rho_hi))
    print('SPECTRAL_RADIUS_STRICTLY_BELOW_SQRT3=',bool(rho_hi*rho_hi<3))
    print('SPECTRAL_RADIUS_STRICTLY_BELOW_5_OVER_3=',bool(rho_hi<sp.Rational(5,3)))
    print('')

if __name__=='__main__':
    print('EXECUTED_SOURCE_SHA256=',sha256(Path(__file__).read_bytes()).hexdigest())
    audit(1)
    audit(2)
    print('COMPLETE')
