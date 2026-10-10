"""ASPEN03 F-V exact independent 56-cell upper certificate.
Preregistered GLBS review in 19-files/run.md. Uses rational Taylor P4.
"""
from fractions import Fraction as Q
u,z=137528045312,80448749305
assert 2*(Q(1,3)+Q(1,81)+Q(1,1215))>Q(69,100)
cuts=sorted({(j*z)%u for j in range(-1,55)})
assert len(cuts)==56 and cuts[0]==0
def P4(t):return 1-t+t*t/2-t**3/6+t**4/24
S=sum((P4(Q(69*c,100*u)) for c in cuts),Q(0))
assert S<41<Q(1046,25)
print("sum_C 2^(-cut_C/u) < P4sum < 41 < 1046/25")
print("P4sum_less_41",S<41,"cuts",len(cuts),"upper_rounded",float(S))
