#!/usr/bin/env python3
"""Exact audit of ELM04/10 SS1/HF11/CB10 and ASPEN04/11 CELLPAIR constants.
Author SPRUCE04. Source bounds are treated as hypotheses, not numerically reproved.
This file is executed only after the matching prerecord has been committed.
"""
from fractions import Fraction as F
from math import comb
from json import dumps

U=137528045312
Z=80448749305
W_F=F(145893750,17)
H3=F(39975191,1088)
S=F(1023,512)
CMONO=F(928205751,512)
C8=80940545457
M25=F(21073604627,8704)
M26=F(32056005465,4352)
T={26:F(191899329,32),27:F(3952293,4),28:F(602147,4),29:F(328891,16),30:F(38691,16),31:F(234),32:F(35,2),33:F(115,128),34:F(3,128)}
T.update({e:F(0) for e in range(35,45)})
Ncell=lambda ell:comb(30,31-ell) if ell<=31 else 0
PHI=lambda ell,H: W_F-991-T[ell]-Ncell(ell)-F(C8//(62+ell),2**H)
assert PHI(27,8)==F(8732286107,2176)
assert min(PHI(e,8) for e in range(27,45))==PHI(27,8)
assert (U-1)//50000000==2750 and (U-1)//20000000==6876
head_duration=95*sum((F(8,5)**j for j in range(11)),F(0))
assert head_duration==F(162281022873,5859375)
assert 27695<head_duration<27696
assert (27783-87)==27696
assert (27783+1)//2==13892   # ceil(27783/2)
assert (27783+12)//13==2138  # ceil(27783/13)
G12=F((907337+672*752)*7,512)
assert G12==F(9888767,512)
L11=H3-13892-G12
L12=H3-2138-G12
assert L11==F(30776521,8704) and L11>3535
assert L12==F(133083337,8704) and L12>15289
assert (L11-2751)/2>392
assert (L12-6877)/2>4206
assert (8000000+46)//47==170213
assert 39+38*44+36*comb(45,2)==37351
assert 2*Z==160897498610
assert 536325*300000>2*Z
assert F(2*Z,300000)<536325
nrq={}
for ell in range(27,45):
    rsum=0
    for R in range(47,48+ell):
        rsum+=max(0,(3*R+29)//5-ell-2)
    nrq[ell]=rsum
assert nrq[27]==356 and all(nrq[ell]<=356 for ell in nrq)
assert all(nrq[e+1]<nrq[e] for e in range(27,44))
cb10=PHI(27,8)-170213-37351-536325
assert cb10>3269110
weighted_upper=(907337+224*9*356)*S
assert weighted_upper < 3250066 < 3269110
assert 50*(12*Z-7*U)<U
ms=[('entire', W_F,20,4000000,2824,F(3440044857,1088)),
    ('hard_union',H3,10,1000000000,18,F(21308477,1088)),
    ('ell25_Q3_weak',M25,19,20000000,773,F(7529450987,8704)),
    ('ell25_Q3_strong',M25,20,20000000,71,F(684346859,8704)),
    ('ell26plus_Q3',M26,20,4000000,1738,F(8467384893,4352))]
rows=[]
for name,M,m,span,target,expected in ms:
    tau=2**(m-1)+30
    q=(U-1)//span
    L=M-90-3*tau-56*S*(1+q)
    assert L==expected,(name,L,expected)
    count=L.numerator//(L.denominator*1120)+1
    assert count==target,(name,count,target)
    rows.append(dict(name=name,m=m,tau=tau,span=span,q=q,strict_later_weight=str(L),forced_pairs=count))
print(dumps(dict(status='pass',scope='finite rational arithmetic for pinned source formulas only',
             head_duration_bound=str(head_duration),HF11_low=str(L11),HF11_low_ell12plus=str(L12),
             CB10_ell27_mass_lower=str(cb10),CB10_max_earlier_labels=nrq[27],
             CB10_weight_under_nine=str(weighted_upper),pair_rows=rows,
             n_labels_by_ell=nrq),indent=2))
