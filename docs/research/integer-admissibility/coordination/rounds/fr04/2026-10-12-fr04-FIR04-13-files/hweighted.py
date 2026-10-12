"""FIR04/13 initial no-exit-height weighted low-Q word capacity audit.
Preregistered in FIR04/13-files/run.md; exact rational arithmetic.
"""
from fractions import Fraction
from math import comb

F=Fraction(145_893_750,17)
H3=Fraction(39_975_191,1088)

def m(E): return 1 << max(0,83-E)
def Mh(h,E): return 1 << max(0,h+73-E)
def hcap(E): return sum((Fraction(Mh(h,E),1<<h) for h in range(10)),Fraction(0))
def per_word(E): return min(Fraction(m(E)),hcap(E))
def rmin(ell,q): return max(1,(2*ell+5*q-29+2)//3)
def sumcap(ell):
    parts=[]
    for q in range(3):
        parts.append(comb(ell+q-1,q)*sum((per_word(r+2*ell+q) for r in range(rmin(ell,q),48)),Fraction(0)))
    return Fraction(1)+sum(parts,Fraction(0))

for ell in range(1,45):
    cap=sumcap(ell)
    if ell>=19:
        print(f'ell={ell}, cap={cap}, Fminus={F-cap}, H3minus={H3-cap}')
print('FIRST ell cap<F',next(ell for ell in range(1,45) if sumcap(ell)<F))
print('FIRST ell cap<H3',next(ell for ell in range(1,45) if sumcap(ell)<H3))
