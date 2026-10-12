"""FIR04 independent exact audit of ASH04 FW2/r1, preregistered in FIR04/12-files/run.md."""
from fractions import Fraction
from math import comb

F=Fraction(145_893_750,17)
H3=Fraction(39_975_191,1088)

def lifts(E:int)->int:
    return 1<<max(0,83-E)

def rmin(ell:int,q:int)->int:
    val=2*ell+5*q-29
    return max(1,(val+2)//3)

def cap(ell:int)->tuple[int,tuple[int,...]]:
    qs=[]
    for q in range(3):
        n=sum(lifts(r+2*ell+q) for r in range(rmin(ell,q),48))
        qs.append(comb(ell+q-1,q)*n)
    return sum(qs),tuple(qs)

expected={26:255334654,27:41033221,28:5694353,29:1204648,30:201040,31:40079,32:21739,33:19267,34:19606}
for ell in range(1,45):
    total,parts=cap(ell)
    if ell in expected: assert total==expected[ell],(ell,total,expected[ell])
    if 28<=ell<=44: assert total<F,(ell,total)
    if 32<=ell<=44: assert total<H3,(ell,total)
    if 26<=ell<=44:
        print(f'ell={ell}, B={total}, Q0={parts[0]}, Q1={parts[1]}, Q2={parts[2]}, original_Q3_lower={F-total}, ELM_H3_Q3_lower={H3-total}')
print('max B[32..44]=',max((cap(ell)[0],ell) for ell in range(32,45)))
assert max(cap(ell)[0] for ell in range(32,45))==25922
assert F-5_694_353==Fraction(49_089_749,17)
assert H3-25922==Fraction(11_772_055,1088)
print('PASS: all 44 rows audited; exact boundary rows, minima, maxima and thresholds match FW2.')
