"""Fixed supplied ONYX2/03 native-pair control; no root or basin census."""
from __future__ import annotations

import hashlib
import json
import math
import platform
import sys
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
START = time.monotonic()
LIMIT = 30.0
M = 39582
WORD = {"A": "10", "B": "110"}


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def digest_int(x: int) -> str:
    return hashlib.sha256(x.to_bytes((x.bit_length() + 7) // 8, "big")).hexdigest()


def emit(handle, kind: str, **data: object) -> None:
    require(time.monotonic() - START < LIMIT, "30-second ceiling exceeded")
    line = json.dumps({"kind": kind, **data}, sort_keys=True)
    handle.write(line + "\n")
    handle.flush()
    print(line, flush=True)


def native(start: int, word: str) -> list[int]:
    xs = [start]
    for j, char in enumerate(word):
        x = xs[-1]
        b = int(char)
        require(x >= M and x % 3 != 0, f"state guard: {start=}, {j=}, {x=}")
        require(x % 2 == b, f"native parity: {start=}, {j=}, {x=}, {b=}")
        xs.append((3*x+1)//2 if b else x//2)
    require(xs[-1] >= M and xs[-1] % 3 != 0 and xs[-1] % 2 == 1,
            f"terminal guard: {start=}, endpoint={xs[-1]}")
    return xs


def incoming(x: int, typ: str) -> int:
    numerator, denominator = (4*x-1, 3) if typ == "A" else (8*x-5, 9)
    require(numerator % denominator == 0, f"incoming divisibility: {x=}, {typ=}")
    return numerator//denominator


def main() -> None:
    receipt_path = HERE / "control-receipt.json"
    require(not receipt_path.exists(), "Refuse to overwrite preserved receipt")
    with (HERE / "control-events.jsonl").open("x", encoding="utf-8") as events:
        try:
            emit(events, "start", python=sys.version, platform=platform.platform(), threshold=M)
            candidates_s = [s for s in range(733, 4101) if s % 36 in {5,14,17,23,26,35}]
            candidates_t = [t for t in range(39, 2919) if t % 8 and t % 9 and t % 3 != 2]
            require(len(candidates_s) >= 560 and len(candidates_t) >= 1369, "Supplied list incomplete")
            ss, ts = candidates_s[:560], candidates_t[:1369]
            quarters = [max(ss[140*i:140*(i+1)]) for i in range(4)]
            hs = [1600,2500,3300,4100]
            require(all(s <= h for s,h in zip(quarters, hs)), "quarter height guard")
            emit(events, "indices", s_tested=3368, t_tested=2880,
                 s_eligible=len(candidates_s), t_eligible=len(candidates_t),
                 s_selected=len(ss), t_selected=len(ts), s_min=min(ss), s_max=max(ss),
                 t_min=min(ts), t_max=max(ts), quarter_maxima=quarters)

            # Each tuple is (bundle type, index, assigned local minima, outgoing endpoint).
            bundles = [("AA",s,[1+96*s,1+72*s],1+54*s) for s in ss]
            bundles += [("BB",t,[-5+1152*t,-5+1296*t],-5+1458*t) for t in ts]
            bundles += [("A",2201,[52825],39619)]
            states: list[int] = []
            typed: list[tuple[str,int]] = []
            steps = 0
            min_history = None
            for idx,(types,index,centers,endpoint) in enumerate(bundles):
                out_word = "".join(WORD[z] for z in types)
                for prior in ("A", "B"):
                    p = incoming(centers[0], prior)
                    xs = native(p, WORD[prior] + out_word)
                    steps += len(xs)-1
                    min_history = min(xs) if min_history is None else min(min_history,*xs)
                    offset = len(WORD[prior])
                    require(xs[offset] == centers[0], f"incoming endpoint {idx=}")
                    for j,typ in enumerate(types):
                        require(xs[offset] == centers[j], f"central equation {idx=}, {j=}")
                        offset += len(WORD[typ])
                    require(xs[offset] == endpoint, f"outgoing endpoint {idx=}")
                states.extend(centers)
                typed.extend(zip(types,centers))
                if (idx+1) % 400 == 0:
                    emit(events, "native_progress", bundles=idx+1, source_steps=steps)
            require(len(states) == 3859 and len(set(states)) == 3859, "global central collision")
            require(steps <= 40000, "native-step ceiling")
            starts = [centers[0] for _,_,centers,_ in bundles]
            require(39619 not in starts, "distinguished join unexpectedly attained")
            require(39619 < min(x for x in starts if x != 52825), "singleton output not below other starts")
            counts = {typ: sum(t == typ for t,_ in typed) for typ in ("A","B")}
            n = 2*counts["A"] + 3*counts["B"]
            u = counts["A"] + 2*counts["B"]
            require((counts["A"],counts["B"],n,u)==(1121,2738,10456,6597), "row counts")
            emit(events, "native_complete", bundles=len(bundles), histories=2*len(bundles),
                 source_steps=steps, central_count=len(states), central_distinct=len(set(states)),
                 central_min=min(states), central_max=max(states), history_min=min_history,
                 starts_min=min(starts), singleton_output=39619, all_orderings_have_false_singleton_join=True)

            numerator = math.prod(3*x+1 if t=="A" else 9*x+5 for t,x in typed)
            denominator = math.prod(3*x if t=="A" else 9*x for t,x in typed)
            two_n, three_u = 1<<n, 3**u
            det = two_n-three_u
            require(det>0 and 604*det < three_u, "fixed-row logarithm guard")
            require(numerator*three_u > denominator*two_n, "exact capacity product failed")
            qbounds = []
            for i,h in enumerate(hs):
                exact_quarter_floor = Fraction(140,288*h+4)+Fraction(140,216*h+4)
                simple = Fraction(9,8*h)
                require(exact_quarter_floor > simple, "quarter lower inequality")
                qbounds.append(simple)
            # A deliberately coarser sum used in the written proof.
            component_bounds = [Fraction(7,10000),Fraction(9,20000),Fraction(1,3000),Fraction(1,4000)]
            require(all(a>=b for a,b in zip(qbounds,component_bounds)), "coarse quarter bound")
            coarse = sum(component_bounds)
            require(coarse==Fraction(13,7500) and coarse>Fraction(1,604), "analytic product margin")
            payload = {
                "status":"PASS_SUPPLIED_CONNECTED_PAIR_CAPACITY_CONTROL",
                "scope":"All cyclic bundle orderings, not glued trajectories or exact product equality.",
                "row":[n,u],"threshold":M,"excursion_counts":counts,
                "bundle_counts":{"AA":560,"BB":1369,"A":1},
                "s_candidates":3368,"t_candidates":2880,
                "s_min_max":[min(ss),max(ss)],"t_min_max":[min(ts),max(ts)],
                "s_quarter_maxima":quarters,"quarter_caps":hs,
                "central_count":len(states),"central_distinct":len(set(states)),
                "central_min_max":[min(states),max(states)],"minimum_checked_history_state":min_history,
                "histories_checked":2*len(bundles),"native_shortcut_steps":steps,
                "all_predecessor_types_native_and_three_free":True,
                "all_history_states_at_least_threshold":True,
                "exact_G_gt_row_Lambda":True,"exact_604D_lt_3u":True,
                "analytic_log_G_lower":"13/7500","analytic_log_Lambda_upper":"1/604",
                "false_join":{"singleton_start":52825,"singleton_end":39619,
                              "smallest_other_bundle_start":min(x for x in starts if x!=52825)},
                "product_numerator_bits":numerator.bit_length(),
                "product_denominator_bits":denominator.bit_length(),
                "product_numerator_sha256":digest_int(numerator),
                "product_denominator_sha256":digest_int(denominator),
                "assigned_typed_states_sha256":hashlib.sha256(json.dumps(typed,separators=(",", ":")).encode()).hexdigest(),
                "code_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                "python":sys.version,"platform":platform.platform(),
                "elapsed_seconds":time.monotonic()-START,
                "review":"Author execution; no independent replay or semantic review implied."
            }
            receipt_path.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
            emit(events,"complete",**payload)
        except BaseException as exc:
            line=json.dumps({"kind":"failure","error":repr(exc),"elapsed_seconds":time.monotonic()-START},sort_keys=True)
            events.write(line+"\n");events.flush();print(line,flush=True)
            raise


if __name__ == "__main__":
    main()
