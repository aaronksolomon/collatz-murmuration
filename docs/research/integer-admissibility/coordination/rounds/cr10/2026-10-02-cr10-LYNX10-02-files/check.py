#!/usr/bin/env python3
"""SC-1: fixed-input exact checks; see the preregistered run.md."""
from __future__ import annotations
import hashlib
import json
import resource
import signal
import sys
import time
from fractions import Fraction
from pathlib import Path

ROWS = [(5, 3), (8, 5), (13, 8), (17, 10)]
H = 256
CAP = 10_000
VISITS = 0
START = time.monotonic()


def visit() -> None:
    global VISITS
    VISITS += 1
    if VISITS > CAP or time.monotonic() - START > 20:
        raise RuntimeError("Preregistered resource ceiling reached")


def gap(u: int, z: int, t: int) -> int:
    return ((t + 1) * z) // u - (t * z) // u


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("Positive numerator required")
    return (n & -n).bit_length() - 1


def frac_json(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def balanced(word: list[int]) -> bool:
    p = len(word)
    return all(
        max(sum(word[(i+j) % p] for j in range(length)) for i in range(p))
        - min(sum(word[(i+j) % p] for j in range(length)) for i in range(p)) <= 1
        for length in range(1, p+1)
    )


def main() -> dict:
    integer_cases = 0
    pair_cases = 0
    equal_pairs = 0
    row_results = []
    failures = []
    for u, z in ROWS:
        n = u + z
        h = (H-1).bit_length()
        k = (h*u+n-1)//n
        m = 2*k+1
        if m > 50:
            raise RuntimeError("Step ceiling")
        best_nontrivial = {"steps": -1}
        row_equal = 0
        for phase in range(u):
            factors = [tuple(gap(u,z,phase+i+j) for j in range(k)) for i in range(k+2)]
            for i in range(k+2):
                for j in range(i+1,k+2):
                    visit()
                    pair_cases += 1
                    if factors[i] != factors[j]:
                        continue
                    equal_pairs += 1
                    row_equal += 1
                    p = j-i
                    word = [gap(u,z,phase+i+t) for t in range(p)]
                    assert p+k >= 2*p-1
                    assert all(gap(u,z,phase+i+t) == word[t % p] for t in range(2*p-1))
                    assert balanced(word), (u,z,phase,i,j,word)
            for initial in range(1,H,2):
                visit()
                integer_cases += 1
                x = initial
                states = [x]
                stop = "completed"
                for t in range(m):
                    value = 3*x+1
                    a = v2(value)
                    if a != 1+gap(u,z,phase+t):
                        stop = "gap_mismatch"
                        break
                    nxt = value >> a
                    if nxt > H:
                        stop = "state_bound"
                        break
                    x = nxt
                    states.append(x)
                steps = len(states)-1
                if x > 2 and steps > best_nontrivial["steps"]:
                    best_nontrivial = {"steps":steps,"phase":phase,"states":states,"stop":stop}
                if steps == m and x > 2:
                    failures.append({"u":u,"z":z,"phase":phase,"states":states})
        row_results.append({"u":u,"z":z,"k":k,"tested_steps":m,
                            "equal_factor_pairs":row_equal,"best_nontrivial":best_nontrivial})
    assert integer_cases == 5504
    assert not failures, failures

    # Negative control: an actual long integer shadow with the state bound removed.
    visit()
    u,z = 5,3
    n = u+z
    k = (8*u+n-1)//n
    m = 2*k+1
    positions = []
    N = 0
    for t in range(m):
        positions.append(N)
        N += 1+gap(u,z,t)
    rho = sum(2**positions[t]*3**(m-1-t) for t in range(m))
    modulus = 2**(N+1)
    residue = ((2**N-rho)*pow(3**m,-1,modulus)) % modulus
    x = residue+modulus
    large_states = [x]
    for t in range(m):
        value = 3*x+1
        exponent = v2(value)
        assert exponent == 1+gap(u,z,t)
        x = value >> exponent
        large_states.append(x)
    assert min(large_states)>H and x>2 and len(set(large_states))==len(large_states)
    unbounded = {"u":u,"z":z,"phase":0,"k":k,"steps":m,"N":N,
                 "modulus":modulus,"entrance_residue":residue,"states":large_states,
                 "ordinary_integer":True,"bounded_by_256":False,
                 "prescribed_gaps":True,"terminal_above_2":True}

    # Negative control: a bounded positive rational mechanical fixed cycle.
    visit()
    u,z = 17,10
    n = u+z
    D = 2**n-3**u
    positions = [(t*n)//u for t in range(u)]
    rho = sum(2**positions[t]*3**(u-1-t) for t in range(u))
    x0 = Fraction(rho,D)
    x = x0
    rational_states = [x]
    for t in range(2*u):
        value = 3*x+1
        exponent = 1+gap(u,z,t)
        assert value.denominator % 2 == 1 and v2(value.numerator) == exponent
        x = value/(2**exponent)
        rational_states.append(x)
    assert rational_states[u] == x0 == rational_states[2*u]
    assert all(x>0 and x.denominator>1 for x in rational_states)
    maximum = max(rational_states)
    Hrat = (maximum.numerator+maximum.denominator-1)//maximum.denominator
    hrat = (Hrat-1).bit_length()
    krat = (hrat*u+n-1)//n
    assert krat+1 < u
    collision = None
    for i in range(krat+2):
        for j in range(i+1,krat+2):
            if [gap(u,z,i+t) for t in range(krat)] != [gap(u,z,j+t) for t in range(krat)]:
                continue
            d = sum(1+gap(u,z,i+t) for t in range(krat))
            difference = rational_states[j]-rational_states[i]
            quotient = difference/(2**d)
            assert difference != 0 and abs(difference)<2**d
            assert quotient.denominator % 2 == 1 and quotient.denominator > 1
            collision = {"i":i,"j":j,"physical_length":d,
                         "states":[frac_json(rational_states[i]),frac_json(rational_states[j])],
                         "difference_over_2d":frac_json(quotient)}
            break
        if collision is not None:
            break
    assert collision is not None
    rational = {"u":u,"z":z,"D":D,"rho":rho,"root":frac_json(x0),
                "H_rat":Hrat,"k_rat":krat,"steps":2*u,
                "ordinary_integer":False,"positive_bounded":True,
                "localized_parity_matches":True,"rational_closure":True,
                "collision":collision}
    return {"status":"passed","inputs":{"rows":ROWS,"H":H},
            "integer_cases":integer_cases,"pair_cases":pair_cases,
            "equal_factor_pairs":equal_pairs,"candidate_visits":VISITS,
            "bound_violations":failures,"rows":row_results,
            "unbounded_integer_control":unbounded,"rational_control":rational,
            "actual_zero_or_GL_witness_supplied":False}


if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_AS,(128*1024*1024,128*1024*1024))
    signal.alarm(20)
    output = Path(sys.argv[1]) if len(sys.argv)>1 else Path("evidence.json")
    try:
        result = main()
    except BaseException as exc:
        result = {"status":"failed","error":repr(exc),"candidate_visits":VISITS}
        output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
        raise
    result["code_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result["elapsed_seconds"] = round(time.monotonic()-START,6)
    output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
