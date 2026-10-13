#!/usr/bin/env python3
"""Fixed 56-cell and five-row FR04 ASPEN04 CELLPAIR rational audit."""
import json
from fractions import Fraction as Q

u,z=137528045312,80448749305
cuts=sorted({(j*z)%u for j in range(-1,55)})
assert len(cuts)==56
widths=[(cuts[(i+1)%56]-cuts[i])%u for i in range(56)]
assert len(widths)==56 and all(w>0 for w in widths) and sum(widths)==u
spectrum={int(w):widths.count(w) for w in sorted(set(widths))}
expected={414308493:3,2274365983:15,2688674476:38}
assert spectrum==expected
assert max(widths)*50<u
assert 53*z-31*u==414308493
assert 24*u-41*z==2274365983
assert 12*z-7*u==2688674476

S=Q(1023,512)
rows=[
 ("all_1_44",Q(145893750,17),20,4000000,Q(3440044857,1088),2824,917503),
 ("ELM_H3_1_44",Q(39975191,1088),10,1000000000,Q(21308477,1088),18,895),
 ("ell25_Q3_m19",Q(21073604627,8704),19,20000000,Q(7529450987,8704),773,458751),
 ("ell25_Q3_m20",Q(21073604627,8704),20,20000000,Q(684346859,8704),71,917503),
 ("ell26_44_Q3_m20",Q(32056005465,4352),20,4000000,Q(8467384893,4352),1738,917503)
]
out=[]
for name,M,m,T,wanted,count,gamma in rows:
 tau=2**(m-1)+30
 Qtime=(u-1)//T
 D=90+3*tau+56*S*(1+Qtime)
 L=M-D
 assert L>0,(name,L)
 assert L==wanted,(name,str(L),str(wanted))
 exact_count=1+(L//1120)
 assert exact_count==count,(name,exact_count,count)
 assert 7*2**(m-3)-1==gamma
 out.append({"name":name,"m":m,"T":T,"time_long_gaps_max":Qtime,
  "tau":tau,"bound":str(L),"matched_pair_count":exact_count,
  "Gamma_minus_Lk_lower":gamma})
print(json.dumps({"status":"PASS","u":u,"z":z,
 "exact_source_cell_widths":spectrum,"max_width":max(widths),
 "max_width_lt_u_50":True,"rows":out,
 "scope":"finite input arithmetic; conditional genuine-cycle source premises not computationally tested"},indent=2))
