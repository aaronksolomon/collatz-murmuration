#!/usr/bin/env python3
"""Independent finite arithmetic audit of FR04 ELM04/10 HF11/CB10."""
from fractions import Fraction as Q
from math import comb, ceil
import json

u, z = 137528045312, 80448749305
hf = 95 * sum((Q(8, 5) ** j for j in range(11)), Q(0))
assert hf == Q(162281022873, 5859375), "HF11 quoted fraction wrong"
assert 27695 < hf < 27696
assert 27783 - 87 == 27696
assert ceil(Q(27783, 2)) == 13892
assert ceil(Q(27783, 13)) == 2138
assert ceil(Q(8000000, 47)) == 170213
assert 12*z-7*u == 2688674476 > 0
S = Q(1023, 512)
assert Q(39975191,1088)-13892-Q(9888767,512) == Q(30776521,8704)
assert Q(39975191,1088)-2138-Q(9888767,512) == Q(133083337,8704)
assert Q(8732286107,2176)>4012999
assert 39+38*44+36*comb(45,2) == 37351
max_bad=(2*z)//300001
assert max_bad <= 536324 and Q(2*z,300000)<536325
assert 4012999-170213-37351-536325 == 3269110
n_by_r=[]
for ell in range(27,45):
    nr = sum(max(0, (3*r+29-2*ell)//5-2)
             for r in range(1,48) if r+ell>=47)
    nR = sum(max(0, (3*R+29)//5-ell-2)
             for R in range(47,48+ell))
    assert nr == nR, (ell,nr,nR)
    n_by_r.append({"ell":ell,"n_ge3":nr})
assert n_by_r[0]["n_ge3"] == 356
assert all(n_by_r[i+1]["n_ge3"]<=n_by_r[i]["n_ge3"]
           for i in range(len(n_by_r)-1))
for ell in range(27,45):
    assert sum(max(0, (3*r+29-2*ell)//5-2)
               for r in range(1,48) if r+ell>=47) <=356
C= (907337+224*9*356)*S
assert C < 3269110
assert C < 3250066
print(json.dumps({
 "u":u,"z":z,"HF11_series":str(hf),"HF11_s_cut":27783,
 "HF11_low_mass":str(Q(30776521,8704)),
 "HF11_low_mass_ell12":str(Q(133083337,8704)),
 "CB10_time_trim":170213,"CB10_low_Q_word_bound":37351,
 "CB10_global_incoming_54_cost":2*z,
 "CB10_max_high_cost_selected_count":max_bad,
 "CB10_mass_lower":3269110,"CB10_label_inventory":n_by_r,
 "CB10_forbidden_upper_exact":str(C),
 "CB10_forbidden_upper_lt_3250066":True,
 "CB10_strict_margin":str(Q(3269110)-C),
 "status":"PASS"
},indent=2))
