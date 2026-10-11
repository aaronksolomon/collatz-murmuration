#!/usr/bin/env python3
"""Preregistered fixed u=5 catalog union diagnostic; no external dependencies."""
import itertools
import json
import math
import platform
from pathlib import Path

import puma_two_cut_exchange as puma

ROOT = Path(__file__).resolve().parent
MAX_CAP_CASES = 10000
C1_X = [47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125]
C1_E = [1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3]
counters = {"raw_seeds": 0, "inventories": 0, "masks": 0,
            "disjoint": 0, "zero_moment": 0, "cap_cases": 0}
events = (ROOT / "events.jsonl").open("w", encoding="utf-8")


def save(name, value):
    path = ROOT / name
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")
    temp.replace(path)


def event(stage, **detail):
    value = {"stage": stage, "counters": dict(counters), **detail}
    line = json.dumps(value, sort_keys=True)
    events.write(line + "\n")
    events.flush()
    print(line, flush=True)
    save("checkpoint.json", value)


def rotate(seq, shift):
    return seq[shift:] + seq[:shift]


def nexts(X, E):
    Y = []
    for x, e in zip(X, E):
        assert isinstance(x, int) and x > 0 and x % 2 and x % 3
        numerator = 3*x + 1
        assert numerator % (1 << e) == 0
        y = numerator >> e
        assert y > 0 and y % 2
        Y.append(y)
    return Y


def validate(X, E):
    assert len(X) == len(E) == len(set(X))
    Y = nexts(X, E)
    assert math.prod(X) == math.prod(Y)
    return sum(Y) - sum(X)


def cap_audit(X, E):
    u, n = len(X), sum(E)
    D = (1 << n) - 3**u
    assert u < n < 2*u and D > 0
    partial = 0
    scores = []
    for t, e in enumerate(E):
        scores.append(u*partial - n*t)
        partial += e
    shift = scores.index(max(scores))
    X, E = rotate(X, shift), rotate(E, shift)
    partial, L = 0, []
    for t, e in enumerate(E):
        L.append((t*n)//u - partial)
        partial += e
    assert min(L) >= 0
    rho_mech = sum((1 << ((t*n)//u))*3**(u-1-t) for t in range(u))
    margins = [(1 << (l+1))*rho_mech - D*x for x, l in zip(X, L)]
    Y = nexts(X, E)
    true_edges = [t for t in range(u) if Y[t] == X[(t+1) % u]]
    rho, partial = 0, 0
    for e in E:
        rho = 3*rho + (1 << partial)
        partial += e
    return {"u":u,"n":n,"D":D,"X":X,"e":E,"actual_successors":Y,
            "rotation":shift,"L":L,"rho_mech":rho_mech,"rho":rho,
            "cap_ok":min(margins)>0,"cap_margins":margins,
            "first_failed_phase":next((t for t,v in enumerate(margins) if v<=0),None),
            "strict_root_cap":D*X[0]<rho_mech,"root_is_min":X[0]==min(X),
            "root_endpoint_defect":D*X[0]-rho,
            "moment_defect":sum(Y)-sum(X),"true_edges":true_edges,
            "gcd_u_n":math.gcd(u,n),"gap_gcd":math.gcd(*[e-1 for e in E]),
            "basin_pass":min(X)>2**71}


def main():
    event("start", python=platform.python_version(),
          domain={"u_seed":5,"cap_case_limit":MAX_CAP_CASES})
    control = cap_audit(C1_X, C1_E)
    assert validate(C1_X,C1_E) == 120 and control["cap_ok"]
    captured = []
    original = puma.state_witness
    def collecting(*args, **kwargs):
        value = original(*args, **kwargs)
        if value is not None:
            captured.append(value)
        return value
    puma.state_witness = collecting
    summary = puma.run(5,5)
    expected = {"rows":2,"legal_rooted_words":21,"two_cut_configurations":210,
                "exchange_pairs":564,"all_outgoing_exact":13}
    for key, value in expected.items():
        assert summary["counts"][key] == value, (key,summary["counts"])
    assert len(captured) == 13
    inventory_map = {}
    for raw_id, w in enumerate(captured):
        delta = validate(w["X"],w["e"])
        assert w["u"]==5 and w["n"]==8 and not w["cap_ok"]
        key = tuple(sorted(w["X"]))
        entry = inventory_map.setdefault(key, {"X_sorted":list(key),
                                               "delta":delta,"raw_ids":[],
                                               "embedding_set":set()})
        assert entry["delta"] == delta
        entry["raw_ids"].append(raw_id)
        for shift in range(5):
            entry["embedding_set"].add((tuple(rotate(w["X"],shift)),
                                       tuple(rotate(w["e"],shift))))
    inventories = []
    for number, key in enumerate(sorted(inventory_map)):
        entry = inventory_map[key]
        entry["id"] = number
        entry["embeddings"] = [[list(x),list(e)] for x,e in sorted(entry.pop("embedding_set"))]
        inventories.append(entry)
    counters["raw_seeds"],counters["inventories"] = len(captured),len(inventories)
    assert len(inventories) <= 13
    save("seed_catalog.json", {"puma_source_blob":"62b4975cf07752b96412758879f896dc13cae48c",
                              "u5_summary":summary,"raw":captured,
                              "inventories":inventories,"c1_control":control})
    event("catalog_complete")
    disjoint, zero = [], []
    for mask in range(1 << len(inventories)):
        counters["masks"] += 1
        used = set(C1_X)
        selected, defect, valid = [], 120, True
        for i, item in enumerate(inventories):
            if mask & (1 << i):
                states = set(item["X_sorted"])
                if used.intersection(states):
                    valid = False
                    break
                used.update(states)
                selected.append(i)
                defect += item["delta"]
        if not valid:
            continue
        counters["disjoint"] += 1
        row = {"inventory_ids":selected,"moment_defect":defect}
        disjoint.append(row)
        if defect == 0:
            counters["zero_moment"] += 1
            zero.append(selected)
    save("result.json", {"status":"subset_complete_caps_pending" if zero else "complete_no_zero_subset",
                         "counters":dict(counters),"disjoint_subsets":disjoint,
                         "zero_moment_subsets":zero,"cap_failures":[],"witness":None})
    event("subsets_complete",zero_moment_subsets=zero)
    cap_failures, witness, cap_complete = [], None, True
    for selected in zero:
        for order in itertools.permutations(selected):
            pools = [inventories[i]["embeddings"] for i in order]
            for cshift in range(17):
                for combination in itertools.product(*pools):
                    if counters["cap_cases"] >= MAX_CAP_CASES:
                        cap_complete = False
                        break
                    X, E = rotate(C1_X,cshift), rotate(C1_E,cshift)
                    for bx, be in combination:
                        X += bx
                        E += be
                    assert validate(X,E) == 0
                    result = cap_audit(X,E)
                    counters["cap_cases"] += 1
                    result["inventory_order"] = list(order)
                    result["c1_rotation"] = cshift
                    result["packet_count"] = len(order)+1
                    assert len(result["true_edges"]) >= len(X)-3*result["packet_count"]
                    if result["cap_ok"] and len(result["true_edges"]) < len(X):
                        witness = result
                        break
                    if len(cap_failures) < 3:
                        cap_failures.append(result)
                    if counters["cap_cases"] % 500 == 0:
                        save("result.json",{"status":"partial_cap_scan",
                             "counters":dict(counters),"disjoint_subsets":disjoint,
                             "zero_moment_subsets":zero,"cap_failures":cap_failures,
                             "witness":None})
                        event("cap_progress")
                if witness or not cap_complete:
                    break
            if witness or not cap_complete:
                break
        if witness or not cap_complete:
            break
    status = ("witness_found" if witness else
              "complete_no_zero_subset" if not zero else
              "complete_no_capped_union" if cap_complete else "partial_cap_limit")
    save("result.json",{"status":status,"counters":dict(counters),
                       "disjoint_subsets":disjoint,"zero_moment_subsets":zero,
                       "cap_scan_complete":cap_complete and witness is None,
                       "cap_failures":cap_failures,"witness":witness})
    event("complete",status=status)


try:
    main()
except BaseException as exc:
    event("error",error_type=type(exc).__name__,error=str(exc))
    raise
finally:
    events.close()
