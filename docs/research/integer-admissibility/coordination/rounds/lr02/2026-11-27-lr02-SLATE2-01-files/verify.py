"""SLATE2 bounded fixed-record replay and common-history audit; no search."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
import sys
import time

OWN = Path(__file__).resolve().parent
ROUND = OWN.parent
SHARED = ROUND / "2026-11-26-lr02-CPR1-01-files"
sys.path.insert(0, str(SHARED))
from evaluate import evaluate_request, evaluate_word

def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

arrival = load_module("slate2_original_arrival", ROUND / "2026-11-26-lr02-RUTILE2-01-files/arrival.py")

def rat(x: F) -> str:
    return f"{x.numerator}/{x.denominator}"

def frac(d: dict) -> F:
    return F(int(d["numerator"]), int(d["denominator"]))

def trajectory(x: int, n: int) -> list[int]:
    out = [x]
    for _ in range(n):
        x = (3*x+1)//2 if x % 2 else x//2
        out.append(x)
    return out

def independent(v: dict):
    word = v["word"]
    x = int(v["start"])
    values = trajectory(x, len(word))
    if [str(z) for z in values] != v["states"]:
        raise ArithmeticError("Independent native states mismatch")
    if "".join(str(z % 2) for z in values[:-1]) != word:
        raise ArithmeticError("Native parity mismatch")
    coefficient = 1
    rho = 0
    for j, bit in enumerate(word):
        if bit == "1":
            rho = 3*rho + 2**j
            coefficient *= 3
    modulus = 2**len(word)
    address = (-rho*pow(coefficient, -1, modulus)) % modulus or modulus
    if address != int(v["least_positive_address"]):
        raise ArithmeticError("Independent least address mismatch")
    if rho != int(v["rho"]):
        raise ArithmeticError("Independent affine offset mismatch")
    if F(rho, (modulus-coefficient)*x) != frac(v["root_share"]):
        raise ArithmeticError("Independent root share mismatch")

def dump(path: Path, data):
    with path.open("x") as f:
        json.dump(data, f, indent=2, sort_keys=True)
        f.write("\n")

def main():
    began = time.monotonic()
    groups = [
        ("controls", SHARED / "controls.jsonl"),
        ("CHERT2", ROUND / "2026-11-26-lr02-CHERT2-01-files/witnesses-01.jsonl"),
        ("MICA2", ROUND / "2026-11-26-lr02-MICA2-01-files/witnesses-01.jsonl"),
        ("RUTILE2", ROUND / "2026-11-26-lr02-RUTILE2-01-files/witnesses-02.jsonl"),
    ]
    records = {}
    count = 0
    with (OWN / "replay-checks.jsonl").open("x") as out:
        for owner, path in groups:
            rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
            records[owner] = rows
            for i, old in enumerate(rows):
                now = evaluate_request(old["request"])
                if now != old:
                    raise ArithmeticError(f"All-field mismatch: {owner}:{i}")
                independent(now["least"])
                if now["observed_or_lifted"]:
                    independent(now["observed_or_lifted"])
                record = {
                    "source": str(path.relative_to(ROUND)), "record": i,
                    "word_id": now["least"]["word_id"], "status": "PASS",
                    "all_fields_equal": True, "independent_native_affine_check": True,
                    "has_separate_observation": now["observed_or_lifted"] is not None,
                }
                out.write(json.dumps(record, sort_keys=True) + "\n")
                out.flush()
                count += 1
            print(f"Replayed {owner}: {len(rows)} records; cumulative {count}", flush=True)
    if count != 24:
        raise ArithmeticError("Unexpected fixed-record count")
    if (OWN / "controls-replay.jsonl").read_bytes() != (SHARED / "controls.jsonl").read_bytes():
        raise ArithmeticError("Control bytes mismatch")

    histories = []
    specs = [
        ("MICA2-overshoot", 157, 8, 5, 11, [7, 8]),
        ("RUTILE2-485", 67691672297, 485, 306, 36, [12]),
        ("RUTILE2-62", 9257, 62, 39, 68, [36]),
    ]
    derived = []
    diagnostics = []
    envelope_count = 0
    for label, x, n, u, shift, interior in specs:
        values = trajectory(x, n+shift)
        bits = [z % 2 for z in values[:-1]]
        if sum(bits[:n]) != u or sum(bits[shift:shift+n]) != u:
            raise ArithmeticError("Joined-history row mismatch")
        if min(values) <= 2:
            raise ArithmeticError("Joined history does not survive")
        trace = []
        p = q = 0
        for j in range(shift+1):
            d = p-q
            X, Y = values[j], values[n+j]
            Z = X-3**d*Y
            trace.append({"shift": j, "X": str(X), "Y": str(Y), "depth": d, "Z": str(Z),
                          "incoming_evens": j-q, "outgoing_odds": p, "incoming_odds": q})
            if j < shift:
                p += bits[j]
                q += bits[n+j]
        if any(t["depth"] <= 0 for t in trace[1:-1]):
            raise ArithmeticError("Excursion is not strict lower")
        base = evaluate_word("".join(map(str,bits[:n])))
        returned = evaluate_word("".join(map(str,bits[shift:shift+n])))
        if int(base["start"]) != x or int(returned["start"]) != values[shift]:
            raise ArithmeticError("Original or returned phase is not least")
        first_negative = next((t["shift"] for t in trace if int(t["Z"]) < 0), None)
        history = {
            "label": label, "n": n, "u": u, "return_shift": shift,
            "states": list(map(str, values)), "complete_word": "".join(map(str,bits)),
            "all_combined_sources_distinct": len(set(values[:-1])) == len(values)-1,
            "survival_including_endpoint": min(values) > 2,
            "first_negative_shift": first_negative, "max_depth": max(t["depth"] for t in trace),
            "base": {"word_id":base["word_id"],"start":base["start"],"end":base["end"],
                     "root_share":rat(frac(base["root_share"])),"error":rat(frac(base["root_relative_error"]))},
            "returned": {"word_id":returned["word_id"],"start":returned["start"],"end":returned["end"],
                         "root_share":rat(frac(returned["root_share"])),"error":rat(frac(returned["root_relative_error"]))},
            "trace": trace, "fixed_windows": []
        }
        for j in interior:
            t = trace[j]
            d = t["depth"]
            word = "".join(map(str, bits[j:j+n]))
            request = {
                "word":word, "expected_row":[n,u-d],
                "provenance":{"generator":"SLATE2 fixed published-history verification",
                              "phase":f"{label} shift {j}",
                              "reason":"same-window minimum/crossing/recovery audit",
                              "prior_coverage":"M2-C/T/L; RU2-Cross; fixed published records",
                              "contrast":label}
            }
            record = evaluate_request(request)
            v = record["least"]
            if int(v["start"]) != values[j]:
                raise ArithmeticError("Fixed interior phase is not least; cannot substitute")
            derived.append(record)
            minimum = min(values[j:j+n+1])
            k = values[j:j+n+1].index(minimum)
            odds = [(int(v["states"][i]),i) for i in v["odd_source_positions"]]
            odd_m, odd_i = min(odds)
            a = v["word"][:k].count("1")
            q0 = F(2**k,3**a)
            B = minimum-F(values[j])/q0
            threshold = minimum-F(3**d*values[j+n])/q0
            strip_lo = threshold-F(3**(d-1))/q0
            env = arrival.envelope(v,16)
            envelope_count += 1
            lo, hi = F(env["b_lo"]), F(env["b_hi"])
            detail = {
                "shift":j,"row":[n,u-d],"X":v["start"],"Y":v["end"],
                "depth":d,"Z":t["Z"],"least":v["least_positive_address"],"lift":v["lift"],
                "word_id":v["word_id"],"first_minimum":str(minimum),"first_minimum_at":k,
                "minimum_odd_source":str(odd_m),"minimum_odd_at":odd_i,
                "q":rat(q0),"B":rat(B),"negative_gap_threshold":rat(threshold),
                "positive_crossing_strip":[rat(strip_lo),rat(threshold)],
                "own_row_share":rat(frac(v["root_share"])),
                "base_normalized_correction":rat(F(3**u,2**n)*frac(v["correction_product"])),
                "recovery_suffix":v["states"][k:],
                "first_minimum_is_endpoint":k==n,
                "source_parities":[values[j]%2,values[j+n]%2],
                "sparse_envelope":env,
                "sparse_excludes_positive_strip":hi<=strip_lo or lo>=threshold,
                "sparse_excludes_negative":hi<=threshold,
            }
            if (int(t["Z"])<0) != (B>threshold):
                raise ArithmeticError("RU2-Cross negative equivalence failure")
            if (0<int(t["Z"])<3**(d-1)) != (strip_lo<B<threshold):
                raise ArithmeticError("RU2-Cross strip equivalence failure")
            history["fixed_windows"].append(detail)
        histories.append(history)
    if len(derived) != 4:
        raise ArithmeticError("Unexpected derived count")
    with (OWN/"fixed-windows.jsonl").open("x") as out:
        for rec in derived:
            out.write(json.dumps(rec,sort_keys=True)+"\n")
            out.flush()

    for row in records["controls"][1:4]:
        v=row["least"]
        envs=[]
        for stride in (max(1,v["minimum_observed_at"]),64,16):
            envs.append(arrival.envelope(v,stride))
            envelope_count += 1
        diagnostics.append({"label":row["request"]["provenance"]["label"],"word_id":v["word_id"],"envelopes":envs})
    chert=records["CHERT2"]
    for index in (0,1,3,4):
        v=chert[index]["least"]
        diagnostics.append({"label":f"CHERT2-{index}","word_id":v["word_id"],"envelopes":[arrival.envelope(v,16)]})
        envelope_count += 1
    if envelope_count > 20:
        raise ArithmeticError("Envelope limit exceeded")
    comparisons=[]
    for i,j in ((0,1),(0,2),(3,4)):
        a=chert[i]["least"];b=chert[j]["least"]
        dx=int(b["start"])-int(a["start"]);dy=int(b["end"])-int(a["end"])
        drho=int(b["rho"])-int(a["rho"])
        if 2**a["n"]*dy != 3**a["u"]*dx+drho:
            raise ArithmeticError("Affine difference failure")
        meetings=[t for t,(xx,yy) in enumerate(zip(a["states"],b["states"])) if xx==yy]
        comparison={"indices":[i,j],"dx":str(dx),"dy":str(dy),
                    "first_meeting":meetings[0] if meetings else None,
                    "root_share_change":rat(frac(b["root_share"])-frac(a["root_share"]))}
        if dy==0:
            theta=F(3**a["u"],2**a["n"]);g=1-theta
            if frac(b["root"])-frac(a["root"]) != -theta*dx/g:
                raise ArithmeticError("CH2-M root shift failure")
            if frac(b["root_share"])-frac(a["root_share"]) != F(int(a["end"]),1)/g*(F(1,int(b["start"]))-F(1,int(a["start"]))):
                raise ArithmeticError("CH2-M share shift failure")
        comparisons.append(comparison)
    M=2**485
    if int(chert[2]["least"]["start"])-int(chert[0]["least"]["start"]) != (2*M-1)//3:
        raise ArithmeticError("Corrected ordinary carry failure")
    onyx=records["controls"][3]["least"]["word"]
    if onyx[5:7]!="01" or onyx[483:485]!="01":
        raise ArithmeticError("Proposed two-ended edit positions absent")
    residue=(2**5*pow(3,-6,M)+2**483*pow(3,-306,M))%M
    if (729*residue)%M != 32+2**483:
        raise ArithmeticError("Two-ended residue identity failure")
    if not (32+2**483)*2 < M:
        raise ArithmeticError("Least absolute residue premise failure")
    lower_gap=F(32+2**483,729)
    if not lower_gap>2**473 or not lower_gap>11750041759:
        raise ArithmeticError("Specific displacement bound failure")
    root_cap=F(2**179*(3**306-2**306),2**485-3**306)
    if not root_cap<2**190:
        raise ArithmeticError("Existing row root cap failure")

    dump(OWN/"joined-histories.json",histories)
    dump(OWN/"envelopes.json",diagnostics)
    summary={
        "status":"PASS","source_snapshot":"014ca91db0179c8f70b1ef5cee4d52a3a6d04817",
        "frozen_records":count,"all_field_mismatches":0,"control_bytes_equal":True,
        "fixed_derived_windows":len(derived),"joined_histories":len(histories),
        "envelope_evaluations":envelope_count,"comparisons":comparisons,
        "two_ended_onyx_residue_check":"PASS; analytic prediction, no new candidate evaluation",
        "candidate_searches":0,"whole_generators_rerun":0,
        "elapsed_seconds":round(time.monotonic()-began,4),
    }
    dump(OWN/"verification.json",summary)
    print(json.dumps(summary,indent=2),flush=True)
    for h in histories:
        print(json.dumps({"label":h["label"],"first_negative":h["first_negative_shift"],
                          "fixed_windows":[{k:v for k,v in z.items() if k not in ("sparse_envelope","recovery_suffix")} for z in h["fixed_windows"]]},indent=2),flush=True)

if __name__=="__main__":
    main()
