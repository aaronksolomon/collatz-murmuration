"""FIR04-13 source-height weighted + actual exit-height necessary cap;
prerecord in /13-files/run.md. Exact Python 3 standard library only.
"""
from math import comb
from fractions import Fraction

U=137528045312
Z=80448749305
F=Fraction(145893750,17)
H3=Fraction(39975191,1088)

def ceildiv(a,b): return -(-a//b)
def rmin(ell,q): return max(1,ceildiv(2*ell+5*q-29,3))
def h0(r,ell,q): return max(0, ell+q-ceildiv((r+ell)*Z,U))
def M(h,E): return 1<<max(0,h+73-E)
def m(E): return 1<<max(0,83-E)
def perword(r,ell,q,exit_gate):
    e=r+2*ell+q
    lo=h0(r,ell,q) if exit_gate else 0
    if lo>9: return Fraction(0)
    v=sum((Fraction(M(h,e), 1<<h) for h in range(lo,10)),Fraction(0))
    return min(Fraction(m(e)),v)
def count(ell,exit_gate):
    terms=[]
    for q in range(3):
        terms.append(comb(ell+q-1,q)*sum((perword(r,ell,q,exit_gate) for r in range(rmin(ell,q),48)),Fraction(0)))
    return Fraction(1)+sum(terms,Fraction(0)),tuple(terms)

def fmt(z): return str(z.numerator) if z.denominator==1 else f'{z.numerator}/{z.denominator}'
firstF=firstH=None
for ell in range(1,45):
    initial,_=count(ell,False)
    total,parts=count(ell,True)
    assert total<=initial,ell
    if firstF is None and total<F: firstF=ell
    if firstH is None and total<H3: firstH=ell
    if ell>=17:
        print(f'ell={ell:2d}, exitB={fmt(total)} (~{float(total):.5f}), initB={fmt(initial)}, parts=[{",".join(map(fmt,parts))}], Fminus={fmt(F-total)}, H3minus={fmt(H3-total)}')
print('FIRST firing F',firstF,'FIRST firing H3',firstH)
print('CERTIFICATE: all heights h in h0..9, exact ceil(R*z/u); root charge <=1')
