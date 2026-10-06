"""Exact replay of CFOX1's CR02-R0 two-site common witness.

This is a fixed proof-fixture audit, not a Collatz-cycle search. The convex
combination of two legal sources is the certificate of all signed hull cuts.
Only standard-library exact integers and Fraction are used.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import resource
import time
from fractions import Fraction
from pathlib import Path

ROWS = ((8, 5), (65, 41), (485, 306), (24727, 15601))
BASELINE = "76a9d49d71cefe1cbd4a37b30a2c19ca5bd34c2a"
START = time.process_time()
COUNTERS = {"rows_completed": 0, "eligible_witnesses": 0, "green_edges": 0,
            "rotated_odd_edges": 0, "actual_shortcut_steps": 0}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def limits() -> None:
    require(time.process_time() - START <= 60, "CPU limit reached")
    require(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss <= 256 * 1024,
            "resident-memory limit reached")
    require(COUNTERS["green_edges"] + COUNTERS["rotated_odd_edges"] <= 200000,
            "recurrence limit reached")


def digest_int(value: int) -> str:
    require(value >= 0, "digest expects nonnegative integer")
    return hashlib.sha256(value.to_bytes(max(1, (value.bit_length()+7)//8), "big")).hexdigest()


def emit(out: Path, event: dict) -> None:
    with (out / "checkpoints.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, sort_keys=True) + "\n")
        stream.flush()
    print(json.dumps(event, sort_keys=True), flush=True)


def rho(positions: list[int]) -> int:
    total = 0
    for pos in positions:
        total = 3 * total + (1 << pos)
    return total


def shortcut(value: int) -> int:
    COUNTERS["actual_shortcut_steps"] += 1
    return (3 * value + 1) // 2 if value & 1 else value // 2


def odd_next(value: int) -> int:
    require(value > 0 and value & 1 == 1, "odd_next input")
    numerator = 3 * value + 1
    return numerator // (numerator & -numerator)


def observed_word(value: int, depth: int) -> tuple[str, int]:
    bits: list[str] = []
    for _ in range(depth):
        bits.append(str(value & 1))
        value = shortcut(value)
    return "".join(bits), value


def audit_row(n: int, u: int, out: Path) -> dict:
    limits()
    z = n - u
    alpha, beta = 3**u, 1 << n
    D = beta - alpha
    require(max(alpha.bit_length(), beta.bit_length()) <= 50000, "input bit cap")
    require(math.gcd(n, u) == 1 and 0 < z < u and D > 1, "core row")
    result: dict = {"n": n, "u": u, "z": z, "D_bits": D.bit_length(),
                    "source_defined": u >= 9 and 5*n < 8*u,
                    "theorem_domain": u >= 9 and 5*n < 8*u and 4096*D <= alpha}
    if not result["source_defined"]:
        result.update(status="outside_domain_control", failed_gates=["u>=9", "n/u<8/5"])
        return result
    m = [(t*n)//u for t in range(u+1)]
    a = [m[t+1]-m[t]-1 for t in range(u)]
    require(a[4:9] == [0, 1, 1, 0, 1], "local mechanical pattern")
    require(not any(a[t] == a[(t+1) % u] == 0 for t in range(u)), "zero adjacency")
    E = {t for t in range(u) if a[t] == 0}
    S = E - {0, 7}
    k = u-z-1
    L6 = [int(t in S or t == 6) for t in range(u)] + [0]
    L7 = [int(t in S or t == 7) for t in range(u)] + [0]
    numerators: list[int] = []
    for label, L in (("6", L6), ("7", L7)):
        require(all(L[t+1] <= L[t]+a[t] for t in range(u)), "legal source " + label)
        require(L[0] == L[1] == L[u-1] == L[u] == 0, "anchor source " + label)
        require(sum(L) == k, "histogram source " + label)
        rise = sum(max(0, L[t+1]-L[t]) for t in range(u))
        require(rise == k, "rise source " + label)
        positions = [m[t]-L[t] for t in range(u)]
        require(all(positions[t] < positions[t+1] for t in range(u-1)), "positions")
        word = set(positions)
        require([int(j in word) for j in (0,1,n-2,n-1)] == [1,1,1,0], "observations")
        require(L[2] <= 1, "OBS next-odd cap")
        numerators.append(rho(positions))
    rho6, rho7 = numerators
    mech = rho(m[:-1])
    gap = rho6-rho7
    require(gap == 256*3**(u-8), "two-site root-width identity")
    result.update(k=k, c0=z+1, rise=k, width_floor=gap//D,
                  sources_legal=True, exact_common_record=True)
    if not result["theorem_domain"]:
        result.update(status="outside_domain_control", failed_gates=["D/3^u<=1/4096"])
        return result
    x = 31 + 72 * ((rho7-31*D)//(72*D) + 1)
    require(rho7 < D*x < rho6 and gap > 72*D, "strict root interpolation")
    raw_p = D*x-rho7
    divisor = math.gcd(raw_p, gap)
    p, q = raw_p//divisor, gap//divisor
    require(0 < p < q, "interpolation coefficient")
    require(x % 72 == 31 and x % 4 == 3 and (4*x-1) % 3 == 0, "root CRT")
    lower = alpha + beta//4 - 3*(1 << (u-1))
    require(lower <= D*x <= mech, "PS stratum hull")
    require(1 <= k <= z-1 and 3*k >= z+1, "basic/rise/entropy gate")
    require(9*(mech-D*x) > k*alpha, "strict rise root-loss gate")
    require(12*(mech-D*x) > k*alpha, "strict support root-loss gate")
    ell0 = max(1, ((2*mech)//D).bit_length()-1)
    while (1 << ell0)*D < 2*mech:
        ell0 += 1
    require((1 << ell0)*D >= 2*mech > u*D, "zero-height capacity envelope")
    if 2*ell0 < n:
        require(z+1 <= (2*ell0+1)*3**ell0, "DX-R18.4")
    require(all(2 <= (2*d+1)*3**d for d in (1,2)), "observed entropy gates")
    # Independent rotated-state recurrences for both actual rational sources.
    # M=2D*v is integral for either source because heights are zero or one.
    N6, N7 = rho6, rho7
    source6, source7 = L6, L7
    denominator = 2*q*D
    anchors: dict[int, int] = {}
    for t in range(u):
        Z = (q-p)*(N7 << (1-source7[t])) + p*(N6 << (1-source6[t]))
        if t in (0,1,u-1):
            require(Z % denominator == 0, f"integer anchor {t}")
            anchors[t] = Z//denominator
        g6 = a[t]+source6[t]-source6[t+1]
        g7 = a[t]+source7[t]-source7[t+1]
        v6, rem6 = divmod(3*N6+D, 1 << (1+g6))
        v7, rem7 = divmod(3*N7+D, 1 << (1+g7))
        require(rem6 == rem7 == 0, f"rotated numerator divisibility at {t}")
        Znext = (q-p)*(v7 << (1-source7[t+1])) + p*(v6 << (1-source6[t+1]))
        Yscaled = (q-p)*(2-source7[t]) + p*(2-source6[t])
        require((Znext << (1+a[t])) - 3*Z == D*Yscaled, f"common Green edge {t}")
        COUNTERS["green_edges"] += 1
        COUNTERS["rotated_odd_edges"] += 2
        N6, N7 = v6, v7
        if t % 2048 == 0:
            limits()
            emit(out, {"event":"progress", "row":[n,u], "odd_phase":t,
                       "cpu_seconds":round(time.process_time()-START,6)})
    require(N6 == rho6 and N7 == rho7, "cyclic rational-profile closure")
    expected = {0:x, 1:(3*x+1)//2, u-1:(4*x-1)//3}
    require(anchors == expected, "common anchored formulas")
    require(len(set(anchors.values())) == 3, "distinct anchors")
    require(all(v > 0 and v % 2 == 1 and v % 3 != 0 for v in anchors.values()), "odd/unit anchors")
    w0, end0 = observed_word(x,2)
    wtail, endtail = observed_word(anchors[u-1],2)
    require((w0,wtail) == ("11","10") and end0 != endtail, "actual observed segments")
    require(end0 == (9*x+5)//4 and endtail == x, "actual endpoint formulas")
    odd_images = {t:odd_next(v) for t,v in anchors.items()}
    require(len(set(odd_images.values())) == 3, "OddNext injectivity on ALL anchors")
    require(odd_images == {0:anchors[1],1:end0,u-1:x}, "OddNext formulas")
    # All source choices at this fixed root have the same mandatory anchors.
    # This feasible tuple attains each fixed integer ceiling. Monotonicity is
    # the analytic proof of the exact demand minimum, not a numeric optimizer.
    repayment = Fraction(3*x+1,3*x) * Fraction(4*x,4*x-1)
    require(repayment < Fraction(beta,alpha), "proper repayment budget")
    require(q < 2*q-p < 2*q and q < q+p < 2*q, "two fractional source sites")
    # A length-two observation at phase 5 forces y6=1 or y6=1/2.
    require(source6[5] == source7[5] == 0 and a[5] == 1, "first missing observation")
    require(2*q-p not in (q,2*q), "displayed witness removed by either observed bit")
    COUNTERS["eligible_witnesses"] += 1
    result.update(status="verified_CR02_R0_common_witness", x=x,
                  anchors={str(t):v for t,v in anchors.items()},
                  oddnext={str(t):v for t,v in odd_images.items()},
                  endpoints={"0":end0,"last":endtail}, ell0=ell0,
                  tau_numerator_bits=p.bit_length(), tau_denominator_bits=q.bit_length(),
                  tau_numerator_sha256=digest_int(p),tau_denominator_sha256=digest_int(q),
                  root_loss_margin_positive=True, all_green_equations=True,
                  exact_demand_budget_equality_by_fixed_anchor_proof=True,
                  repayment_product=[str(repayment.numerator),str(repayment.denominator)],
                  first_extra_observation_removes_displayed_source=True)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("data"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    receipt: dict = {"shared_model":"CR02-R0", "shared_commit":BASELINE,
                     "python":platform.python_version(), "rows":[], "status":"running"}
    try:
        for n,u in ROWS:
            emit(args.out, {"event":"start_row", "row":[n,u]})
            row = audit_row(n,u,args.out)
            receipt["rows"].append(row)
            COUNTERS["rows_completed"] += 1
            emit(args.out, {"event":"completed_row", "row":[n,u], "status":row["status"]})
            receipt["counters"] = dict(COUNTERS)
            (args.out/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
        receipt["status"] = "completed"
    except Exception as error:
        receipt["status"] = "failed_or_limited"
        receipt["error"] = {"type":type(error).__name__, "message":str(error)}
        raise
    finally:
        receipt["counters"] = dict(COUNTERS)
        receipt["cpu_seconds"] = round(time.process_time()-START,6)
        receipt["peak_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (args.out/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
        emit(args.out, {"event":"terminal", "status":receipt["status"],
                       "counters":COUNTERS,"cpu_seconds":receipt["cpu_seconds"]})


if __name__ == "__main__":
    main()
