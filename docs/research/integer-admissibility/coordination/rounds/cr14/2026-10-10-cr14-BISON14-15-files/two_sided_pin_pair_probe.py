#!/usr/bin/env python3
"""BISON14/15 predeclared neighboring-PIN absorption audit of original word domain."""
import contextlib
import io
import json
from collections import defaultdict
import two_sided_pin_probe as orig

extra = defaultdict(int)
paired_examples = []
first = orig.inspect_word

def audited(e, u, n, D, mechanical_rho, floors):
    if orig.stop or orig.stats["words"] >= orig.MAX_WORDS or orig.stats["phase_tests"] >= orig.MAX_PHASES:
        return first(e,u,n,D,mechanical_rho,floors)
    L = []
    E = 0
    for t in range(u):
        L.append(floors[t]-E)
        E += e[t]
    cap = [(1 << (h+1))*mechanical_rho for h in L]
    depths, pins = [], []
    for t in range(u):
        s, power = 1, 3
        while power*D < cap[t]:
            s, power = s+1, power*3
        if s >= u:
            return first(e,u,n,D,mechanical_rho,floors)
        depths.append(s)
        numer = orig.phase_numerator(e, t)
        pins.append((numer*pow(D,-1,power)) % power)
    if any(depths[(t+1)%u] > depths[t]+1 for t in range(u)):
        return first(e,u,n,D,mechanical_rho,floors)
    valid = [x>0 and x%2 == 1 and D*x<cap[t] for t,x in enumerate(pins)]
    for t in range(u):
        nxt = (t+1)%u
        if not valid[nxt]:
            continue
        if (1<<e[t])*D*pins[nxt] < 3*cap[t]+D:
            continue
        extra["source_rejection_total"] += 1
        extra[f"fail_e_{e[t]}"] += 1
        omega = floors[t+1]-floors[t]
        if valid[t]:
            extra["both_adjacent_individual_pin_valid"] += 1
            extra[f"both_valid_e_{e[t]}"] += 1
            if omega == 2 and e[t] == 1:
                extra["both_valid_ordinary_height_rise"] += 1
            if len(paired_examples)<20:
                paired_examples.append({"u":u,"n":n,"e":list(e),
                                        "edge":t,"omega":omega,
                                        "pin_prev":pins[t],
                                        "pin_next":pins[nxt],
                                        "cap_prev_num":cap[t],
                                        "cap_next_num":cap[nxt],
                                        "D":D,
                                        "all_phase_pin_valid":all(valid)})
        else:
            extra["receiver_good_previous_pin_bad"] += 1
            if pins[t] <= 0 or pins[t]%2 == 0:
                extra["previous_pin_nonpositive_or_even"] += 1
            elif D*pins[t] >= cap[t]:
                extra["previous_pin_exceeds_cap"] += 1
    return first(e,u,n,D,mechanical_rho,floors)

orig.inspect_word = audited
with io.StringIO() as output:
    with contextlib.redirect_stdout(output):
        orig.main()
    result = json.loads(output.getvalue())
result["pair_audit"] = {"counts":dict(extra),
                        "paired_valid_examples":paired_examples,
                        "original_source_blob":"a77f7cdf9fab54da8e46f345c2f64981bef93ad9"}
print(json.dumps(result,indent=2,sort_keys=True))
