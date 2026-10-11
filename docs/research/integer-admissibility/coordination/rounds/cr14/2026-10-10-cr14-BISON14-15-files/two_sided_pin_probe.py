#!/usr/bin/env python3
"""BISON14/15: preregistered exact one-sided chronological PIN / source-cap test."""
import json
from collections import defaultdict
from math import gcd

MAX_WORDS = 120000
MAX_PHASES = 1400000
MAX_EXAMPLES = 20
stats = defaultdict(int)
examples = []
stop = False

def phase_numerator(e, t):
    u = len(e)
    total = 0
    exponent_prefix = 0
    for j in range(u):
        total += (1 << exponent_prefix) * 3 ** (u - 1 - j)
        exponent_prefix += e[(t+j) % u]
    return total

def inspect_word(e, u, n, D, mechanical_rho, floor_list):
    global stop
    if stats["words"] >= MAX_WORDS or stats["phase_tests"] >= MAX_PHASES:
        stop = True
        return
    stats["words"] += 1
    L = []
    E = 0
    for t in range(u):
        L.append(floor_list[t] - E)
        E += e[t]
    cap = [(1 << (h+1)) * mechanical_rho for h in L]
    sdepth = []
    pins = []
    for t in range(u):
        depth = 1
        power = 3
        while power * D < cap[t]:
            depth += 1
            power *= 3
        if depth >= u:
            stats["unlicensed_words"] += 1
            return
        numer = phase_numerator(e, t)
        pin = (numer * pow(D, -1, power)) % power
        sdepth.append(depth)
        pins.append(pin)
    if any(sdepth[(t+1)%u] > sdepth[t]+1 for t in range(u)):
        stats["incompatible_depth_words"] += 1
        return
    stats["licensed_words"] += 1
    in_cap = [pin > 0 and (pin % 2 == 1) and (D * pin < cap[t])
              for t, pin in enumerate(pins)]
    if all(in_cap):
        stats["all_phase_individual_pin_valid_words"] += 1
    for t in range(u):
        if stats["phase_tests"] >= MAX_PHASES:
            stop = True
            break
        stats["phase_tests"] += 1
        nxt = (t + 1) % u
        if not in_cap[nxt]:
            continue
        stats["receiver_pin_valid_phase_tests"] += 1
        if (1 << e[t]) * D * pins[nxt] < 3*cap[t] + D:
            continue
        stats["one_sided_source_cap_failures"] += 1
        if all(in_cap):
            stats["all_phase_individually_valid_but_source_failures"] += 1
        omega = floor_list[t+1] - floor_list[t]
        stats[f"omega_{omega}_fails"] += 1
        if len(examples) < MAX_EXAMPLES:
            examples.append({
                "u": u, "n": n, "D": D, "e": list(e),
                "failure_edge": t, "omega": omega,
                "L": L, "depths": sdepth, "pi_prev": pins[t],
                "pi_receiver": pins[nxt], "source_cap_num": cap[t],
                "receiver_cap_num": cap[nxt],
                "all_phase_pin_valid": all(in_cap),
                "source_bound_left": (1 << e[t]) * D * pins[nxt],
                "source_bound_right": 3*cap[t] + D,
            })

def main():
    global stop
    inspected_rows = []
    for u in range(5, 12):
        if stop:
            break
        for n in range(u+1, min(2*u, 22)):
            if stop:
                break
            D = (1 << n) - 3**u
            if D <= 0 or gcd(u, n-u) != 1:
                continue
            floor_list = [(t*n)//u for t in range(u+1)]
            mechanical_rho = sum((1 << floor_list[j]) * 3**(u-1-j)
                                 for j in range(u))
            stats["rows"] += 1
            inspected_rows.append([u,n])
            es = []
            def visit(t, exponent_total):
                global stop
                if stop:
                    return
                if t == u:
                    if exponent_total == n:
                        inspect_word(tuple(es), u, n, D,
                                     mechanical_rho, floor_list)
                    return
                max_e = min(floor_list[t+1]-exponent_total,
                            n-exponent_total-(u-t-1))
                for exp in range(1, max_e+1):
                    es.append(exp)
                    visit(t+1, exponent_total+exp)
                    es.pop()
                    if stop:
                        return
            visit(0,0)
    print(json.dumps({"domain":{"u":[5,11],"n_max":21,"coprime":True,
                                 "word_cap":MAX_WORDS,"phase_cap":MAX_PHASES},
                      "stopped_early":stop,"rows_visited":inspected_rows,
                      "stats":dict(stats), "examples":examples},
                     indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
