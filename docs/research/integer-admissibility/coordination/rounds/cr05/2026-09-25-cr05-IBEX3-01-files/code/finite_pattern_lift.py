#!/usr/bin/env python3
"""Exact, bounded CR05 IBEX3 finite-pattern lift checker. Standard library only.

Checks finite OPEN trajectories, not periodic CR03-R1 admission. The all-parameter
claims require the proof in the companion contribution; this script preserves
independently reproducible arithmetic witnesses and exhaustive small-word checks.
"""
from __future__ import annotations
import argparse
import itertools
import json
import platform
import time
from fractions import Fraction
from pathlib import Path

CHECKS = 0

def require(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)

def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("valuation input must be positive")
    return (n & -n).bit_length() - 1

def affine_data(e: list[int]) -> tuple[list[int], list[int]]:
    E, B = [0], [0]
    for exponent in e:
        require(exponent >= 1, "exponents must be positive")
        B.append(3 * B[-1] + (1 << E[-1]))
        E.append(E[-1] + exponent)
    return E, B

def root_residue(e: list[int]) -> tuple[int, int, list[int], list[int]]:
    E, B = affine_data(e)
    Q = 1 << (E[-1] + 1)
    r = ((1 << E[-1]) - B[-1]) * pow(3 ** len(e), -1, Q) % Q
    require(r > 0 and r % 2 == 1, "least residue is positive odd")
    return r, Q, E, B

def direct_word(root: int, e: list[int]) -> bool:
    x = root
    for exponent in e:
        n = 3 * x + 1
        if v2(n) != exponent:
            return False
        x = n >> exponent
    return True

def small_words() -> dict[str, int]:
    words = roots = matches = 0
    for length in range(1, 5):
        for es in itertools.product(range(1, 4), repeat=length):
            e = list(es)
            r, Q, _, _ = root_residue(e)
            words += 1
            passing = []
            for x in range(1, Q, 2):
                roots += 1
                actual = direct_word(x, e)
                require(actual == (x == r), "P1 exhaustive truth-table disagreement")
                if actual:
                    passing.append(x)
                    matches += 1
            require(passing == [r], "not exactly one root class")
    require(words <= 120 and roots <= 50000, "registered small-word cap")
    return {"words": words, "odd_roots": roots, "passing_classes": matches}

WORD = "101011010110101011010110101011010110101011"
RISES = [0, 9, 16, 24, 33, 40]
EXPECTED = {
    "A": (9, 39366, 32768, [120382,114550,106774,101590,94678,85462,79318,71126]),
    "B": (7, 4374, 4096, [12638,11342,10478,9326,8558,7534]),
    "C": (8, 13122, 16384, [46106,42218,39626,36170,33866,30794,26698]),
}
PARAMETERS = [0, 1, 2, 7, 31, 1024, 1 << 30, 1 << 100]

def make_example(canonical: bool) -> dict[str, object]:
    a = [int(c) for c in WORD]
    rises = RISES[:]
    L = [0] * (len(a) + 1)
    for r in rises:
        L[r+1] = L[r+2] = 1
    if canonical:
        a = [0] + a
        L = [0] + L
        rises = [r + 1 for r in rises]
    T = len(a)
    require(T == (43 if canonical else 42), "segment length")
    e = [1+a[t]+L[t]-L[t+1] for t in range(T)]
    require([t for t in range(T) if L[t+1] > L[t]] == rises,
            "exact declared rise set")
    require(all(L[t+1] <= L[t]+a[t] for t in range(T)), "legal local profile")
    residue, Q, E, B = root_residue(e)
    root = residue
    if root % 3 == 0:
        root += Q
    require(root % 3 != 0, "unit initial root")
    period = 3 * (1 << (69 if canonical else 68))
    require(period % (3*Q) == 0, "decoder period contains unit-cylinder period")
    M = [0]
    for bit in a:
        M.append(M[-1] + 1 + bit)
    shifts = [Fraction(3**t*period, 1 << E[t]) for t in range(T+1)]
    require(all(s.denominator == 1 for s in shifts), "integer trajectory translation")
    shifts_int = [int(s) for s in shifts]
    coeffs = []
    for p, q, typ in zip(rises, rises[1:], "ABCAB"):
        d, P, Qd = q-p, 2*3**(q-p), 1 << (M[q]-M[p]+1)
        Cs = []
        for K in range(1, d):
            cs = sum((1 << (M[t]-M[p])) * 3**(q-1-t)
                     * (1 << (1-int(p < t <= p+K))) for t in range(p, q))
            Cs.append(cs)
        require((d,P,Qd,Cs) == EXPECTED[typ], "canonical coefficient mismatch")
        coeffs.append({"type":typ,"p":p,"q":q,"P":P,"Q":Qd,"C":Cs})
        require(Qd * shifts_int[q] == P * shifts_int[p], "source-preserving corridor translation")
    base_states: list[int] = []
    checked_parameters = []
    for k in PARAMETERS:
        r = root + period*k
        x = [r]
        for t in range(T):
            num = 3*x[-1]+1
            require(v2(num) == e[t], "exact prescribed valuation")
            x.append(num >> e[t])
            require(x[-1] > 0 and x[-1] % 2 == 1 and x[-1] % 3 != 0,
                    "positive odd-unit state")
            require(((1 << e[t])*x[t+1]) % 9 in (4,7), "internal original PRE")
            lhs = (1 << (1+a[t])) * Fraction(x[t+1],1 << L[t+1]) - 3*Fraction(x[t],1 << L[t])
            require(lhs == Fraction(1, 1 << L[t]), "single-source mechanical recurrence")
            require((3**(t+1)*r+B[t+1]) == (1 << E[t+1])*x[t+1],
                    "affine state formula")
        require(len(set(x)) == T+1, "all displayed odd states distinct")
        require(x[-1] != x[0], "this fixed prefix is open, not closed")
        if canonical:
            require(x[0] % 8 == 7, "canonical head residue")
            require(x[1] == (3*x[0]+1)//2, "canonical root versus first-rise distinction")
        for p in rises:
            require(x[p] % 4 == 3, "original rise-start residue")
            f = 3+a[p+1]-v2(9*x[p]+5)
            require(f == L[p+2] == 1, "same-plateau SUC agrees with K=2")
        for c in coeffs:
            p,q,P,Qd,Cs = c["p"],c["q"],c["P"],c["Q"],c["C"]
            require(Qd*x[q] == P*x[p]+Cs[1], "SAME deterministic K=2 innovation")
            Kset = [K for K in range(2,q-p)
                    if ((1 << (1+a[q-1]+int(K == q-p-1)))*x[q]) % 9 in (4,7)]
            require(2 in Kset, "joint predecessor/SUC plateau intersection")
            allowed = [Cs[K-1] for K in Kset]
            require(P*x[p]+min(allowed) <= Qd*x[q] <= P*x[p]+max(allowed),
                    "all-source outer decoder interval")
        if k == 0:
            base_states = x
        require(x == [b+s*k for b,s in zip(base_states,shifts_int)], "full exact affine lift")
        checked_parameters.append({"k": k, "root": r, "last_state": x[-1]})
    # Exact all-parameter distinctness: pairwise crossing roots are computed
    # as rationals; no root in the chosen nonnegative progression is a crossing.
    crossings = []
    for i in range(T+1):
        for j in range(i+1,T+1):
            ds = shifts_int[i]-shifts_int[j]
            require(ds != 0, "distinct affine slopes")
            kstar = Fraction(base_states[j]-base_states[i],ds)
            require(kstar.denominator != 1 or kstar < 0,
                    "nonnegative integral lift gives repeated displayed state")
            if kstar >= 0:
                crossings.append({"i":i,"j":j,"k":str(kstar)})
    return {
        "kind":"canonical-open-prefix" if canonical else "released-open-prefix",
        "not_R1_witness":True,"a":"".join(map(str,a)),"L":L,"e":e,
        "rises":rises,"T":T,"E_T":E[-1],"B_T":B[-1],
        "least_parity_residue":residue,"parity_modulus":Q,"unit_root":root,
        "unit_cylinder_period":3*Q,"full_decoder_period":period,
        "base_states":base_states,"rise_states":[base_states[p] for p in rises],
        "rise_shift_coefficients":[shifts_int[p] for p in rises],
        "rise_mechanical_distances":[M[p]-M[rises[0]] for p in rises],
        "checked_parameters":checked_parameters,
        "nonnegative_rational_crossings":crossings,
        "all_integral_k_nonnegative_distinct":True,
        "final_relative_successor_height":L[-1],
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    small = small_words()
    released = make_example(False)
    canonical = make_example(True)
    require(time.monotonic()-start < 30, "registered wall-clock limit")
    data = {"status":"PASS","scope":"open finite trajectories; not full R1 admission",
            "python":platform.python_version(),"small_word_audit":small,
            "released":released,"canonical":canonical,"assertions":CHECKS,
            "elapsed_seconds":round(time.monotonic()-start,6)}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":data["status"],"small_word_audit":small,
                      "assertions":CHECKS,"elapsed_seconds":data["elapsed_seconds"],
                      "released_root":released["unit_root"],"canonical_root":canonical["unit_root"],
                      "output":str(args.output)},indent=2))

if __name__ == "__main__":
    main()
