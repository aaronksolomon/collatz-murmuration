#!/usr/bin/env python3
"""Exact, bounded LYNX2/03 audit. No full cyclic R1 witness is claimed.

Run from the parent files directory with assertions enabled:
    python code/port_visible_audit.py --output data/port-visible-audit.json
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path
import platform
import sys
import time

N, U = 24727, 15601
DEMANDS = (9, 9, 9, -9, -9, -6, -6)
START = time.monotonic()
REPORT: dict = {"python": platform.python_version(), "status": "running",
                "scope": "one-root OPEN prefix; NOT cyclic R1 admission"}
OUT: Path


def qstr(q: F | int) -> str:
    return str(q)


def checkpoint(name: str, value: dict) -> None:
    REPORT[name] = value
    REPORT["elapsed_seconds"] = time.monotonic() - START
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(REPORT, indent=2) + "\n", encoding="utf-8")
    assert time.monotonic() - START < 40, "registered 40-second block limit"


def local_audit() -> None:
    tested = ports = units = old_bad = 0
    examples = {}
    for c0 in (2, 4):
        for d in range(-20, 10):
            b = 27 + c0 * (49 + d)
            den = 64 * c0
            for x in range(1, 4096, 2):
                tested += 1
                num = 81 * x + b
                if num % den:
                    continue
                y = num // den
                if y <= 0 or y % 2 == 0:
                    continue
                ports += 1
                assert y % 3 == (1 + d) % 3
                if y % 3:
                    units += 1
                    if d in DEMANDS and x % 3:
                        examples.setdefault(f"{c0},{d}", [x, y])
                if d == -10:
                    old_bad += 1
                    assert y % 3 == 0
    checkpoint("local", {"combinations": tested, "odd_positive_port_pairs": ports,
                           "unit_right_port_pairs": units,
                           "old_half_target_nonunit_pairs": old_bad,
                           "unit_examples": examples})


def source_audit() -> list[tuple[int, ...]]:
    labels = (9, 0, -20)
    legal = [s for s in itertools.product(range(3), repeat=7)
             if s.count(0) == 2 * s.count(2)]
    assert len(legal) == 211
    values = [F(sum(labels[s[i]] for i in range(3)), 9)
              + F(sum(labels[t] for t in s), 2) for s in legal]
    assert max(values) == 1
    p = [F(1)] * 3 + [F(0)] * 4
    q = [F(0)] * 3 + [F(9, 20), F(9, 20), F(3, 10), F(3, 10)]
    z = [a+b for a, b in zip(p, q)]
    assert sum(p) == 2*sum(q) == 3
    assert tuple(9*a-20*b for a, b in zip(p, q)) == DEMANDS
    # A fixed, B either empty or exactly three active: five codewords.
    mixture = [(F(1, 2), (1, 1, 1, 0, 0, 0, 0))]
    for missing, weight in enumerate((F(1, 20), F(1, 20), F(1, 5), F(1, 5))):
        word = tuple([1, 1, 1] + [int(j != missing) for j in range(4)])
        mixture.append((weight, word))
    assert sum(w for w, _ in mixture) == 1
    assert all(sum(word) % 3 == 0 for _, word in mixture)
    assert [sum(w*word[i] for w, word in mixture) for i in range(7)] == z
    weak_value = F(sum(DEMANDS[:3]), 9) + F(sum(DEMANDS), 2)
    assert weak_value == F(3, 2)
    checkpoint("seven_component", {
        "assignments": 3**7, "legal_profiles": len(legal),
        "demands": DEMANDS, "negative_marginals": list(map(qstr, p)),
        "positive_marginals": list(map(qstr, q)),
        "activation_code_mixture": [{"weight": qstr(w), "word": word}
                                    for w, word in mixture],
        "cut_maximum_on_legal_profiles": qstr(max(values)),
        "weak_cut_value": qstr(weak_value), "exact_gap": "1/2"})
    return legal


def row_and_root(legal: list[tuple[int, ...]]) -> None:
    assert __debug__, "do not use python -O"
    m = [t*N//U for t in range(U+1)]
    a = [m[t+1]-m[t]-1 for t in range(U)]
    R = (U-9)//8
    active = 3*((R-1)//3)
    rises = [next(t for t in (8*j+1, 8*j+2) if a[t] == 1)
             for j in range(R)]
    found = [j for j in range(min(active, 128))
             if tuple(a[rises[j]+2:rises[j]+6]) == (1, 1, 0, 1)]
    assert len(found) >= 7, "no enlargement of the registered window scan"
    chosen = found[:7]
    selected = [rises[j] for j in chosen]
    end = rises[chosen[-1]+1]+2
    L = [0]*(U+1)
    for j, t in enumerate(rises):
        L[t+1] = 1
        if j < active:
            L[t+2] = L[t+3] = 1
    y = [F(1, 2**h) for h in L[:-1]]
    for t, d in zip(selected, DEMANDS):
        v = t+3
        if d == 9:
            y[v:v+3] = [F(1)]*3
        else:
            q = F(-d, 20)
            y[v:v+3] = [F(1, 2), 1-q/2, 1-q/2]
    blocks = {t+2: d for t, d in zip(selected, DEMANDS)}
    transitions = []
    t = 0
    while t < end:
        if t in blocks:
            d = blocks[t]
            assert tuple(2**(1+a[j]) for j in range(t, t+4)) == (4, 4, 2, 4)
            assert L[t] == 1 and L[t+4] == 0
            tr = {"start": t, "end": t+4, "odd_steps": 4, "exponent": 8,
                  "A": 81, "B": 27+4*(49+d), "demand": d}
        else:
            assert y[t] == F(1, 2**L[t])
            e = 1+a[t]+L[t]-L[t+1]
            assert e >= 1
            tr = {"start": t, "end": t+1, "odd_steps": 1,
                  "exponent": e, "A": 3, "B": 1}
        transitions.append(tr)
        t = tr["end"]
    AA, BB, EE = 1, 0, 0
    affine = {0: (F(1), F(0))}
    for tr in transitions:
        BB = tr["A"]*BB + tr["B"]*(1 << EE)
        AA *= tr["A"]
        EE += tr["exponent"]
        affine[tr["end"]] = (F(AA, 1 << EE), F(BB, 1 << EE))
    assert AA == 3**end and EE == m[end]-L[end]
    modulus2 = 1 << (EE+1)
    residue2 = (((1 << EE)-BB)*pow(AA, -1, modulus2)) % modulus2
    base = residue2 + modulus2*((10-residue2)*pow(modulus2, -1, 27) % 27)
    modulus = 27*modulus2
    assert base > 0 and base % 108 == 91
    # A progression tail is injective for every outside-port pair.
    crossing_bound = F(0)
    for (ai, bi), (aj, bj) in itertools.combinations(affine.values(), 2):
        assert ai != aj
        crossing_bound = max(crossing_bound, (bj-bi)/(ai-aj))
    k0 = max(0, int((crossing_bound-base)//modulus)+1)
    first = base+k0*modulus
    root_certificates = []
    anchors = {0, 1}
    for r in rises:
        if r <= end: anchors.add(r)
        if r+1 <= end: anchors.add(r+1)
    inside = {i for t in selected for i in range(t+3, t+6)}
    outside = set(range(end+1))-inside
    assert outside == set(affine)
    demanded = set(anchors)
    demanded.update(t-1 for t in anchors if t > 0)
    demanded.update(t+1 for t in anchors if t < end)
    assert demanded <= outside
    total_equations = total_neighbor_tests = 0
    for k in range(3):
        x = first+k*modulus
        v = [F(x)]
        for t in range(end):
            v.append((3*v[-1]+y[t])/(1 << (1+a[t])))
        states = {t: v[t]*(1 << L[t]) for t in outside}
        assert all(s.denominator == 1 and s > 0 and s.numerator % 2 == 1
                   and s.numerator % 3 for s in states.values())
        assert len(set(states.values())) == len(states)
        assert x % 108 == 91
        for tr in transitions:
            lhs = (1 << tr["exponent"])*states[tr["end"]]
            rhs = tr["A"]*states[tr["start"]]+tr["B"]
            assert lhs == rhs
            total_equations += 1
        for t in anchors:
            if t < end:
                nxt = states[t+1]
                exp = 1+a[t]+L[t]-L[t+1]
                assert (1 << exp)*nxt == 3*states[t]+1
                num = int(3*states[t]+1)
                assert (num & -num).bit_length()-1 == exp
                total_neighbor_tests += 1
            if t > 0:
                exp = 1+a[t-1]+L[t-1]-L[t]
                assert int((1 << exp)*states[t]) % 9 in (4, 7)
                total_neighbor_tests += 1
        for r in rises:
            if r+1 <= end:
                assert L[r] == 0 and L[r+1] == 1
                assert states[r] % 4 == 3
                assert 2*states[r+1] == 3*states[r]+1
        for t, d in zip(selected, DEMANDS):
            v0 = t+3
            sig = [2*y[i] for i in range(v0, v0+3)]
            assert 9*sig[0]+12*sig[1]+8*sig[2] == 49+d
        root_certificates.append({"root": str(x), "prefix_end_state": str(states[end]),
                                  "unit_port_count": len(states),
                                  "original_anchor_count": len(anchors)})
        if k == 0:
            root_certificates[-1]["original_anchors_and_neighbors"] = [
                {"t": t, "height": L[t], "state": str(states[t])}
                for t in sorted(demanded)]
    checkpoint("open_root", {
        "row": [N, U], "inspected_active_corridors": min(active, 128),
        "selected_corridor_indices": chosen, "selected_rise_starts": selected,
        "prefix_end": end, "compressed_transitions": transitions,
        "total_odd_steps": end, "total_physical_exponent": EE,
        "composite_A": str(AA), "composite_B": str(BB),
        "root_residue_before_injection_tail": str(base), "root_modulus": str(modulus),
        "injection_crossing_upper_bound": str(crossing_bound),
        "tail_start_index": k0, "certificates": root_certificates,
        "checked_transition_equations": total_equations,
        "checked_original_neighbor_tests": total_neighbor_tests,
        "all_original_prefix_ports_fixed_across_support": True})
    c1 = R+2*active
    n0s = []
    for syms in legal:
        prof = L.copy()
        for t, sym in zip(selected, syms):
            length = (0, 1, 3)[sym]
            prof[t+3:t+6] = [int(j < length) for j in range(3)]
        assert sum(prof) == c1
        assert prof[0] == prof[1] == prof[U-1] == prof[U] == 0
        assert all(prof[t+1] <= prof[t]+a[t] for t in range(U))
        assert [t for t in range(U) if prof[t+1] > prof[t]] == rises
        assert all(prof[t] == L[t] for t in demanded)
        n0s.append(sum(1+a[t-1] for t in range(U) if prof[t] == 0))
    # Exact mechanical numerator and full weak-source root: negative control.
    mech_num = weak_num40 = 0
    for t in range(U):
        mech_num = 3*mech_num+(1 << m[t])
        yy40 = 40*y[t]
        assert yy40.denominator == 1
        weak_num40 = 3*weak_num40+int(yy40)*(1 << m[t])
    determinant = (1 << N)-3**U
    assert determinant > 1 and __import__('math').gcd(N, U) == 1
    assert U*determinant <= 3**U
    mechanical_floor = mech_num//determinant
    assert mechanical_floor == 206178386
    assert first > mechanical_floor
    assert weak_num40 != first*40*determinant
    assert 100*(1 << 65) > 101*3**41
    checkpoint("embedding_and_negative_control", {
        "full_legal_profiles_checked": len(legal), "row_rise_count": R,
        "row_active_count": active, "common_height_one_count": c1,
        "physical_low_count_min": min(n0s), "physical_low_count_max": max(n0s),
        "global_screens": "inherited analytic SG3 theorem; not independently reimplemented",
        "mechanical_root_floor": mechanical_floor,
        "weak_cyclic_root_floor": weak_num40//(40*determinant),
        "open_root_exceeds_mechanical_window": True,
        "open_root_fails_cyclic_weak_source_closure": True,
        "ottr_O8_integer_inequality": True,
        "conclusion": "Exact common-source separator survives one open integer-root port chain. This is NOT a cyclic R1 survivor or whole-record exclusion."})


def main() -> None:
    global OUT
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    OUT = parser.parse_args().output
    try:
        local_audit()
        legal = source_audit()
        row_and_root(legal)
        REPORT["status"] = "completed"
    except Exception as exc:
        REPORT["status"] = "failed"
        REPORT["error"] = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        REPORT["elapsed_seconds"] = time.monotonic()-START
        REPORT["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(REPORT, indent=2)+"\n", encoding='utf-8')
    print(json.dumps({"status": REPORT["status"], "elapsed_seconds": REPORT["elapsed_seconds"],
                      "selected": REPORT['open_root']['selected_rise_starts'],
                      "prefix_end": REPORT['open_root']['prefix_end'],
                      "first_root": REPORT['open_root']['certificates'][0]['root'],
                      "modulus": REPORT['open_root']['root_modulus']}, indent=2))

if __name__ == '__main__':
    main()
