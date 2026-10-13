#!/usr/bin/env python3
"""BIRCH04/27 preregistered exact-source finite audit of ELM04 SS1/HF11/CB10.
No positive-cycle simulation; mathematical inclusion is reviewed separately.
"""
from fractions import Fraction as F
import json

u=137528045312
z=80448749305
F0=F(145893750,17)
H3=F(39975191,1088)
Mhigh=F(9888767,512)
X8=F(8732286107,2176)

HFsum=95*sum((F(8,5)**j for j in range(11)),F(0))
assert HFsum==F(162281022873,5859375)
assert 27695<HFsum<27696
assert 27783-53-34==27696
assert (27783+1)//2==13892
hf_general=H3-13892-Mhigh
assert hf_general==F(30776521,8704)
hf_short_12=H3-((27783+13-1)//13)-Mhigh
assert hf_short_12==F(133083337,8704)
assert (u-1)//50000000==2750
assert (u-1)//20000000==6876
assert (hf_general-1-2750)/2>392
assert (hf_short_12-1-6876)/2>4206

cut_8m=(8000000+47-1)//47
assert cut_8m==170213
Mlow=39+38*44+36*990
assert Mlow==37351
assert 2*z==160897498610
assert F(2*z,300000)<536325
assert (2*z)//300001<=536324
CB_mass=X8-F(cut_8m)-F(Mlow)-F(536325)
assert CB_mass>3269110
assert (7*8000000)//12==4666666
assert 4666666-34-9-300000==4366623

cnt={}
for ell in range(27,45):
    labels=[]
    for r in range(1,48):
        if r+ell<47:continue
        qmax=(3*r+29-2*ell)//5
        labels.extend((r,q) for q in range(3,qmax+1))
    n_direct=len(labels)
    n_sum=sum(max(0,(3*R+29)//5-ell-2)
              for R in range(47,48+ell))
    assert n_sum==n_direct,(ell,n_sum,n_direct)
    lower=max(47,(5*ell-14+2)//3)
    A=max(0,48+ell-lower)
    b=max(0,(3*ell+173)//5-ell-3)
    assert n_direct<=356
    cnt[ell]={"Q_ge3_labels":n_direct,"A_old_positive_terms":A,"new_term":b}
    if ell<44:
        nnext=sum(max(0,(3*R+29)//5-(ell+1)-2)
                  for R in range(47,49+ell))
        assert nnext==n_direct-A+b
        assert A>=24 and b<=20 and nnext<n_direct
assert cnt[27]['Q_ge3_labels']==356
S=sum((F(1,2**h) for h in range(10)),F(0))
assert S==F(1023,512)
coefficient=907337+224*9*356
assert coefficient==1625033
matched_upper=coefficient*S
assert matched_upper<3250066<CB_mass
assert coefficient*2==3250066

result={
 "status":"PASS exact bounded finite arithmetic",
 "hypotheses":"one hypothetical genuine FR04 cycle, one actual ARR-selected length; semantics reviewed separately",
 "HF11_sum_95x_geom":str(HFsum),
 "HF11_general_low_mass_strict_lower":str(hf_general),
 "HF11_ell_ge12_low_mass_strict_lower":str(hf_short_12),
 "SS1_early_weight_8000000_over47":cut_8m,
 "CB10_Q_le2_source_upper":Mlow,
 "CB10_incoming54_total_surplus_2z":2*z,
 "CB10_over300000_count_strict_upper":536325,
 "CB10_retained_mass_strict_lower":str(CB_mass),
 "CB10_retained_mass_minus_3269110":str(CB_mass-F(3269110)),
 "CB10_head_to_ancestor_surplus_floor":4366623,
 "CB10_label_counts":{str(k):v for k,v in cnt.items()},
 "CB10_earlier_full_label_max_Q_ge3":356,
 "CB10_unmatched_and_nine_per_label_weight_strict_upper":str(matched_upper),
 "CB10_weight_gap_over_prohibited_nine_per_label_bound":str(CB_mass-matched_upper),
 "scope_limit":"No occupied matching upper, no original short/captured26 exclusion, no cycle"
}
print(json.dumps(result,indent=2,sort_keys=True))
