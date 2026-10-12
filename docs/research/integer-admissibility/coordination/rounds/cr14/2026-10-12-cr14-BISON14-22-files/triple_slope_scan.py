#!/usr/bin/env python3
"""BISON14/22 prerecorded finite slope-lift census; scalar triples only."""
import json
from math import isqrt

counts = {"slope_triples": 0, "feasible_slope_pairs": 0,
          "shifts": 0, "linear_cancel": 0, "positive_K": 0,
          "K_divisible_72": 0, "t_tests": 0,
          "integral_odd_3unit_N": 0, "all_six_3unit": 0}
found = []
STOP = 5
for P in range(1, 11):
    if len(found) >= STOP:
        break
    for Q in range(1, P+1):
        if len(found) >= STOP:
            break
        for V in range(1, Q+1):
            counts["slope_triples"] += 1
            total = P+Q+V
            disc = total*total-4*(P*Q+P*V+Q*V)
            if disc < 0:
                continue
            rt = isqrt(disc)
            if rt*rt != disc or (total+rt)%2 != 0:
                continue
            R = (total+rt)//2
            S = (total-rt)//2
            if S < 1 or R <= S:
                continue
            counts["feasible_slope_pairs"] += 1
            for a in range(-12, 13):
                if len(found) >= STOP:
                    break
                for b in range(-12, 13):
                    if len(found) >= STOP:
                        break
                    for c in range(-12, 13):
                        counts["shifts"] += 1
                        rhs = P*(b+c)+Q*(a+c)+V*(a+b)
                        numer = rhs-R*(a+b+c)
                        denom = S-R
                        if numer%denom:
                            continue
                        d = numer//denom
                        e = a+b+c-d
                        counts["linear_cancel"] += 1
                        K = d*e-a*b-a*c-b*c
                        if K <= 0:
                            continue
                        counts["positive_K"] += 1
                        if K%72:
                            continue
                        counts["K_divisible_72"] += 1
                        for t in range(50, 301):
                            pp,qq,vv = P*t+a,Q*t+b,V*t+c
                            rr,ss = R*t+d,S*t+e
                            if min(pp,qq,vv,rr,ss) <= 0:
                                continue
                            counts["t_tests"] += 1
                            num = 2*pp*qq*vv
                            if num%K:
                                continue
                            n = num//K
                            if n<=0 or n%2==0 or n%3==0:
                                continue
                            counts["integral_odd_3unit_N"] += 1
                            valuesA = (n, n+2*rr, n+2*ss)
                            valuesB = (n+2*pp, n+2*qq, n+2*vv)
                            if any(x%3==0 for x in valuesA+valuesB):
                                continue
                            counts["all_six_3unit"] += 1
                            assert rr+ss == pp+qq+vv
                            assert rr*ss - (pp*qq+pp*vv+qq*vv) == K
                            assert sum(valuesA)==sum(valuesB)
                            assert valuesA[0]*valuesA[1]*valuesA[2] == valuesB[0]*valuesB[1]*valuesB[2]
                            width=max(valuesA+valuesB)-n
                            assert width==2*max(rr,ss,pp,qq,vv)
                            lead_ratio = (P*Q*V, 4*K*max(R,S,P,Q,V)**3)
                            found.append({"slopes": {"p":P,"q":Q,"v":V,"r":R,"s":S},
                                          "shifts":{"a":a,"b":b,"c":c,"d":d,"e":e},
                                          "K":K,"t0":t,"N":n,"W":width,
                                          "A":valuesA,"B":valuesB,
                                          "progression_step":6*K,
                                          "asymptotic_ratio_N_over_W_cubed":lead_ratio})
                            if len(found)>=STOP:
                                break
                        if len(found)>=STOP:
                            break

print(json.dumps({"domain":{"slopes":"P=1..10,Q<=P,V<=Q",
                            "distinct_positive_R_S":True,
                            "shifts":"a,b,c=-12..12",
                            "t":"50..300","stop_at":STOP},
                  "counts":counts, "stopped_at_result_limit":len(found)>=STOP,
                  "witnesses":found},indent=2,sort_keys=True))
