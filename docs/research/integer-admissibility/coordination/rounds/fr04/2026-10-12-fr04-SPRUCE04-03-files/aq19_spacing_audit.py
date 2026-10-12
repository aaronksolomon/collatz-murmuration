#!/usr/bin/env python3
"""Exact constants for original-source AQ19 early captured-spacing revision R2."""
from fractions import Fraction as F
from math import comb
import json

u, z = 137528045312, 80448749305
Fmass = F(145893750, 17)
Tmiss = {27:F(3952293,4),28:F(602147,4),29:F(328891,16),
         30:F(38691,16),31:F(234),32:F(35,2)}
Ncell = {27:27405,28:4060,29:435,30:30,31:1,32:0}
S = F(1023,512)
b = 1785000
early = (b+46)//47
Cmax = (2*z)//300001
assert early == 37979
assert Cmax == 536323
def ceildiv(n,d): return -((-n)//d)
def lowq(k):
    return sum(max(0,48-max(1,ceildiv(2*k+5*j-29,3)))*
               comb(k+j-1,j) for j in range(3))
def labels(k):
    return sum(max(0,(3*r+29-2*k)//5-2) for r in range(1,48))
def L(k):
    return (Fmass - 1 - Tmiss[k] - early - 91 -
            Cmax - Ncell[k] - 37351)
def threshold(t): return (u-1)//t
def near(k,t):
    q = threshold(t)
    later = (L(k)-1-q)/2
    pairs = later.numerator//later.denominator+1
    J=1120*labels(k)
    return {"T":t,"long_gap_bound":q,"later_weight_lower":str(later),
            "disjoint_actual_pairs_at_least":pairs,
            "full_earlier_labels_at_most":J,
            "common_earlier_label_pairs_at_least":(pairs+J-1)//J}
rows=[]
for ell in range(27,33):
    m=lowq(ell)
    n=labels(ell)
    assert m <= 37351
    rows.append({"ell":ell, "missed_weight_upper":str(Tmiss[ell]),
                 "exceptional_face_upper":Ncell[ell],
                 "lowQ_word_upper":m, "earlier_label_rQ_count":n,
                 "source_weight_lower":str(L(ell)),
                 "near20000":near(ell,20000),
                 "near25000":near(ell,25000)})
assert rows[0]["earlier_label_rQ_count"]==371
assert rows[1]["earlier_label_rQ_count"]==357
assert rows[2]["earlier_label_rQ_count"]==343
assert all(L(k)>L(k-1) for k in range(28,33))
assert L(27)>6954762
assert L(28)>7815643
assert L(29)>7949249
assert threshold(20000)==6876402
assert threshold(25000)==5501121
for k,m in ((27,30),(28,37),(29,39)):
    assert L(k)>(907337+224*m*labels(k))*S
assert rows[0]["near20000"]["disjoint_actual_pairs_at_least"]==39180
assert rows[1]["near20000"]["disjoint_actual_pairs_at_least"]==469621
assert rows[2]["near20000"]["disjoint_actual_pairs_at_least"]==536424
assert rows[0]["near25000"]["disjoint_actual_pairs_at_least"]==726821
assert rows[1]["near25000"]["disjoint_actual_pairs_at_least"]==1157261
assert rows[2]["near25000"]["disjoint_actual_pairs_at_least"]==1224064
assert rows[0]["near25000"]["common_earlier_label_pairs_at_least"]>=2
assert rows[1]["near25000"]["common_earlier_label_pairs_at_least"]>=3
assert rows[2]["near25000"]["common_earlier_label_pairs_at_least"]>=4
assert F(8,5)**10 < 111
assert F(8,5)**9 < 70
assert F(8,5)**19 < 7770
assert F(475,3)*7769 < 1785000-87
out={"status":"passed","scope":"finite exact constant audit only; genuine-cycle statements conditional",
     "captured_early_sources_at_most":early,
     "original_incoming54_high_cost_sources_at_most":Cmax,
     "root_singleton_extra_charge":1,
     "strict_head_duration_upper_if_Gamma_at_most_18":str(F(475,3)*7769),
     "true_head_duration_lower":1785000-87,
     "rows":rows}
print(json.dumps(out,indent=2,sort_keys=True))
