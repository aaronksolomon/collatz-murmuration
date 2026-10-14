#!/usr/bin/env python3
"""Fixed, preregistered 1..2_000_000 modular dual candidate audit.
Not a root search, generator, Collatz evidence, or universal optimization.
"""
import json
from fractions import Fraction
import hashlib
import sys
U=137528045312
Z=80448749305
S=Fraction(1023,512)
H8=3269110
H7=1753171
A_MAX=2000000
best=[]
for A in range(1,A_MAX+1):
    B=(A*Z)%U
    if not B: continue
    score=A+56*(B+1)
    if len(best)<10 or score<best[-1][0]:
        best.append((score,A,B))
        best.sort()
        best=best[:10]
ans=[]
for score,A,B in best:
    bound=S*score
    ans.append({"A":A,"B":B,"score":score,"cap_fraction":f"{bound.numerator}/{bound.denominator}","cap_decimal":float(bound),"k":(A*Z-B)//U,"identity":A*Z-B==((A*Z-B)//U)*U})
A0=190537
negB=(U-(A0*Z)%U)%U
assert (A0*Z+negB)%U==0
assert all(x['identity'] for x in ans)
result={"u":U,"z":Z,"A_bound":A_MAX,"cells":56,"S10":"1023/512","H8":H8,"H7":H7,"best":ans,"best_less_H8":S*best[0][0]<H8,"best_less_H7":S*best[0][0]<H7,"opposite_sign_known_190537":{"negative_remainder_B":negB,"A_z_plus_B_mod_u":(A0*Z+negB)%U},"python":sys.version.split()[0],"status":"finite exact tested A range; no root/cycle statements"}
print(json.dumps(result,indent=2,sort_keys=True))
