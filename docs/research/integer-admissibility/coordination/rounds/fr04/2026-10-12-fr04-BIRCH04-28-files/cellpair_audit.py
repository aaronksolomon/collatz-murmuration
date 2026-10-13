#!/usr/bin/env python3
"""BIRCH04/28 preregistered exact arithmetic review of ASPEN04 CELLPAIR."""
from fractions import Fraction as F
import json
u=137528045312
z=80448749305
S=F(1023,512)
dmax=12*z-7*u
b=24*u-41*z
a=53*z-31*u
assert (a,b,dmax)==(414308493,2274365983,2688674476)
assert 38*dmax+15*b+3*a==u
assert 50*dmax<u

rows=[
 ('original_all',20,4000000,F(145893750,17),F(3440044857,1088),2824,917503),
 ('ELM_hard_all',10,1000000000,F(39975191,1088),F(21308477,1088),18,895),
 ('ell25_Q_ge3_m19',19,20000000,F(21073604627,8704),F(7529450987,8704),773,458751),
 ('ell25_Q_ge3_m20',20,20000000,F(21073604627,8704),F(684346859,8704),71,917503),
 ('ell26_44_Q_ge3',20,4000000,F(32056005465,4352),F(8467384893,4352),1738,917503)
]
out=[]
for name,m,T,M,expected_L,expected_pairs,expected_gamma in rows:
    tau=2**(m-1)+30
    QT=(u-1)//T
    loss=90+3*tau+56*S*(1+QT)
    L=M-loss
    assert L==expected_L and L>0,(name,L,expected_L)
    pair_weight=L/1120
    forced_count=pair_weight.numerator//pair_weight.denominator+1
    assert forced_count==expected_pairs
    gamma=7*2**(m-3)-1
    assert gamma==expected_gamma
    out.append({'source':name,'m':m,'tau':tau,'phase_T':T,'Q_T':QT,
                'clock_plus_55cell_weight_deletion':str(loss),
                'near_later_weight_strict_lower':str(L),
                'one_height_cell_parity_matching_weight_strict_lower':str(pair_weight),
                'at_least_one_fixed_height_cell_matched_pair_count':forced_count,
                'same_head_actual_Gamma_at_both_endpoints':f'>=L_k+{gamma}'})
print(json.dumps({'status':'PASS','source':'ASPEN04 CELLPAIR/r1 original selected one-cycle conditional',
 'source_width_triple':{'a':a,'b':b,'a_plus_b':dmax,'multiplicities':'3,15,38'},
 'S_10':str(S),'fixed_type_parity_slots':1120,'rows':out,
 'not_proved':'No integer-cycle realization, exact same-head occupied matching upper, or additive carrier populations'
},indent=2,sort_keys=True))
