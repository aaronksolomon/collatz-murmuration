#!/usr/bin/env python3
"""BIRCH03/26: necessary exact root-to-source genealogy on fixed three scalar roots.

Only tests fixed local witness roots. Never claims or constructs a genuine cycle.
Runs only after matching run.md is preregistered and source published.
"""
from collections import deque
import json,sys

n,u,z=217976794617,137528045312,80448749305
floor_state=1<<71
TARGET_PHASE=1000
OLD_PHASE=946
ROOTS=[
{"name":"A","x":16098196493149089077939,"target_X":16061598777924485457641471,
 "oldest":[105823043125110997402193691796025530941479212002231341,
 26455760781277749350548422949006382735235854233316653,
 3229462985995819012518118035762414039692185248689,
 105823043125110997402193691795862783595128507030719157]},
{"name":"B","x":28792157307465274138629,"target_X":28726701082335394589048831,
 "oldest":[5914625486365692733225108001476110695959804518331573,
 23104005806115987239160578130766057405155049634053,
 24226305992153877435290042374046435865224231251835935429,
 12113152996076938717645021187023217932612099072180135117]},
{"name":"C","x":8604359057155670349563,"target_X":8584797867018748235350015,
 "oldest":[441887358680997212185486023661644006087201190647493,
 226246327644670572638968844114761731201712413766878469,
 1726122494847645360099554779920594597997810581293,
 107882655927977835006222173745037157272629441581]}
]

def v2(a):
    assert a>0
    return (a&-a).bit_length()-1
def M(t):
    return t+((t*z)//u)

def verify(root):
    x=root["x"]
    current=x; total_e=0
    trace=deque(maxlen=8)
    result={"name":root["name"],"scalar_root_x":str(x),
            "expected_phase_1000_integer":str(root["target_X"]),
            "expected_phase_1000_height":9,
            "not_S129_head_certified":True,
            "not_original_ARR_selected_mass":True,
            "no_global_cyclic_closure":True}
    if current%2==0 or current%3==0 or current<floor_state:
        result.update({"status":"invalid_at_root","first_failed_phase":0,
                       "first_failed_gate":("root_divisible_by_three" if current%3==0
                        else "even_root" if current%2==0 else "physical_floor"),
                       "first_failed_state":str(current)})
        return result
    result["root_three_unit"]=True
    at_946=None
    for t in range(TARGET_PHASE):
        e=v2(3*current+1)
        next_state=(3*current+1)//(1<<e)
        total_e+=e
        height=M(t+1)-total_e
        trace.append({"phase":t,"state":str(current),"true_e":e,
                      "next_state":str(next_state),"next_height":height})
        if next_state.bit_length()>10000:
            result.update({"status":"resource_bit_cap","phase":t+1})
            break
        reasons=[]
        if next_state%2!=1:reasons.append("even_successor")
        if next_state%3==0:reasons.append("divisible_by_three")
        if next_state<floor_state:reasons.append("physical_floor")
        if height<0:reasons.append("negative_canonical_height")
        if reasons:
            result.update({"status":"genuine_target_necessary_gate_failed",
                           "first_failed_phase":t+1,"first_failed_gates":reasons,
                           "first_failed_state":str(next_state),
                           "first_failed_height":height,
                           "first_failed_transition_exponent":e,
                           "failure_inside_initial_129":t+1<=129})
            break
        current=next_state
        if t+1==OLD_PHASE:
            at_946={"actual_integer":str(current),
                    "actual_height":height,
                    "matches_any_fixed_incoming_ancestor":current in root["oldest"],
                    "matching_choice_indices":[i for i,v in enumerate(root["oldest"]) if v==current]}
    else:
        result.update({"status":"reached_phase_1000",
                       "actual_integer":str(current),
                       "actual_height":M(TARGET_PHASE)-total_e,
                       "integer_matches_fixed_source":current==root["target_X"],
                       "height_matches_fixed_source":M(TARGET_PHASE)-total_e==9})
    result["visited_946"]=at_946
    result["trailing_verified_states"]=list(trace)
    return result

def main():
    assert n==u+z
    checks=[verify(root) for root in ROOTS]
    print(json.dumps({"run":"BIRCH03/26","python":sys.version.split()[0],
                      "fixed_roots":3,"max_odd_transitions_per_root":1000,
                      "root_to_source_true_attachments":[v["name"] for v in checks
                        if v["status"]=="reached_phase_1000"
                        and v["integer_matches_fixed_source"]
                        and v["height_matches_fixed_source"]],
                      "results":checks},indent=2,sort_keys=True))
if __name__=="__main__": main()
