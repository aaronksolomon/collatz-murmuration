#!/usr/bin/env python3
"""Small exact audit: ELM-HC3 and WILLOW-CN conditioned SPRUCE/HN."""
from fractions import Fraction as F
from math import comb
import json
U=137528045312
Z=80448749305
Fmass=F(145893750,17)
C8=80940545457
T={26:F(191899329,32),27:F(3952293,4),28:F(602147,4),
   29:F(328891,16),30:F(38691,16),31:F(234),32:F(35,2),
   33:F(115,128),34:F(3,128)}
T.update({k:F(0) for k in range(35,45)})
S=F(1023,512)
Cmono=907337*S
def Ncell(k): return comb(30,31-k) if 26<=k<=31 else 0
def Uhigh(k): return F(C8//(62+k),128)
def low_words(k,a):
    return sum(max(0,48-max(1,-((- (2*k+5*j-29))//3))) * comb(k+j-1,j) for j in range(a))
# transparent mathematical ceiling, correct also for negative inputs:
def ceil_div(n,d): return -((-n)//d)
def M(k,a):
    return sum(max(0,48-max(1,ceil_div(2*k+5*j-29,3))) * comb(k+j-1,j) for j in range(a))
def n(k,a):
    return sum(max(0,(3*r+29-2*k)//5-a+1) for r in range(1,48))
def L(k,a,b):
    return Fmass-991-T[k]-Ncell(k)-Uhigh(k)-b-M(k,a)
def Qcut(t): return (U-1)//t
def near(k,b,t):
    low=L(k,3,b)-1-Qcut(t)
    later=low/2
    edges=max(0,later.numerator//later.denominator+1)
    J=1120*n(k,3)
    pairs_per_label=(edges+J-1)//J if J else 0
    return dict(ell=k,b=b,T=t,source_lower=str(L(k,3,b)),
                late_weight_lower=str(low),matching_weight_lower=str(later),
                forced_disjoint_pairs=edges,max_earlier_labels=J,
                forced_common_earlier_label_pairs=pairs_per_label)
assert 190537*Z-111457*U == -12799
assert F(8,5)**10 < 111
assert F(475,3)*110 < 18000-87
assert M(32,3)==18548
assert M(33,3)==19109
assert n(35,3)==267
assert n(37,3)==244
assert M(27,3)==39+38*27+36*comb(28,2)
assert M(27,3)<37351
assert M(44,3)<40000
assert L(32,3,18000)>1817322
assert L(33,3,80000)>1824884
assert all(L(k,3,80000)>343130 for k in range(27,45))
assert all(L(k,3,80000)>1880782 for k in range(34,45))
assert all(L(k,3,80000)>1948862 for k in range(35,45))
assert all(L(k,3,80000)>2082887 for k in range(37,45))
for k in range(32,45):
    b=18000 if k==32 else 80000
    thresh=907337*S
    assert L(k,3,b)>thresh
for k in range(35,45):
    assert L(k,3,80000)>(907337+224*n(k,3))*S
for k in range(37,45):
    assert L(k,3,80000)>(907337+448*n(k,3))*S
assert Qcut(500000)==275056
assert Qcut(200000)==687640
rows=[{"ell":k, "M3":M(k,3),"n3":n(k,3),
       "L3_80000":str(L(k,3,80000)),
       "near500k":near(k,80000,500000)} for k in range(27,45)]
rows200=[near(k,18000 if k==32 else 80000,200000) for k in range(32,45)]
assert min(F(x["near500k"]["late_weight_lower"]) for x in rows)>68073
assert min(x["near500k"]["forced_disjoint_pairs"] for x in rows)>=34037
assert rows200[0]["forced_common_earlier_label_pairs"]>=2
assert all(x["forced_common_earlier_label_pairs"]>=2 for x in rows200)
assert all(x["forced_common_earlier_label_pairs"]>=3 for x in rows200 if x["ell"]>=35)
result={"status":"passed","scope":"exact finite constants only, no cycle or integer-gap search",
        "head_cutoff":{"power_10":str(F(8,5)**10),"upper_nine_excess":str(F(475,3)*110)},
        "q500k":Qcut(500000),"q200k":Qcut(200000),
        "rows":rows, "rows200k":rows200}
print(json.dumps(result,indent=2))
