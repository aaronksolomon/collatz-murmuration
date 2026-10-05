"""OTTR35 fixed regression; see the repository preregistration."""
from fractions import Fraction as F
from itertools import product
from math import gcd, log2
from pathlib import Path
import hashlib
import json
import sys

COUNT = 0

def verify(ok, label):
    global COUNT
    COUNT += 1
    if COUNT > 100000:
        raise RuntimeError("assertion cap")
    if not ok:
        raise AssertionError(label)

def rho(e):
    c, p = 0, 1
    for v in e:
        c, p = 3*c+p, p*2**v
    verify(max(c.bit_length(), p.bit_length()) <= 4096, "integer cap")
    return c

def det(e):
    return 2**sum(e)-3**len(e)

def mass(g):
    w, ans = F(1), F(0)
    for v in g:
        ans += w
        w *= F(2**(v+1), 3)
    return ans

def residual(g):
    u, n = len(g), len(g)+sum(g)
    return 3*F(rho(tuple(v+1 for v in g)))-3**(u+1)-F(3*2**n, 2**(g[-1]+1)-3)

def transition_sum(g):
    def s(v):
        return F(3, 3-2**(v+1))
    w, ans = F(3**len(g)), F(0)
    for j, v in enumerate(g):
        a = F(2**(v+1), 3)
        if j+1 < len(g):
            ans += a*(s(g[j+1])-s(v))*w
        w *= a
    return ans

def main(destination):
    rows, candidates, retained, nonactive = [], 0, 0, 0
    for u in range(2, 11):
        for h in range(1, 5):
            row = dict(u=u, h=h, candidates=0, positive_D=0, nonactive=0,
                       max_nonactive_inversions=None)
            for middle in product((0, h), repeat=u-2):
                g = (0,)+middle+(h,)
                candidates += 1
                row["candidates"] += 1
                e = tuple(v+1 for v in g)
                if det(e) <= 0:
                    continue
                retained += 1
                row["positive_D"] += 1
                a, b, d = g.count(0), g.count(h), 2**(h+1)
                R, S = F(2, 3), F(d, 3)
                lam = F(2**sum(e), 3**u)
                f, fs = mass(g), mass((0,)*a+(h,)*b)
                I = sum(g[i] == h and g[j] == 0
                        for i in range(u) for j in range(i+1, u))
                Z = residual(g)
                verify(f == F(3*rho(e), 3**u), "numerator functional")
                verify(Z == transition_sum(g), "transition identity")
                verify(Z/3**u == f-3-lam/(S-1), "normalization")
                verify(fs == 3+lam/(S-1)-(3+1/(S-1))*R**a, "sorted formula")
                verify(f-fs >= F(I*(d-2), 2)*R**a, "inversion bound")
                for j in range(u-1):
                    if g[j:j+2] == (h, 0):
                        gp = g[:j]+(0, h)+g[j+2:]
                        w = F(2**sum(v+1 for v in g[:j]), 3**j)
                        verify(f-mass(gp) == (S-R)*w, "adjacent exchange")
                if Z <= 0:
                    nonactive += 1
                    row["nonactive"] += 1
                    row["max_nonactive_inversions"] = max(
                        I, row["max_nonactive_inversions"] or 0)
                    p0 = next(i for i, v in enumerate(g) if v == h)
                    verify(I <= F(6, d-3), "nonactive inversion cap")
                    verify(p0 >= a-6//(d-3), "initial run")
            rows.append(row)
    verify(candidates == 2044, "word-domain count")
    reflection = dict(candidates=0, positive_D_odd=0, positive_D_even=0)
    for m in range(1, 4):
        for A in product((1, 2, 3), repeat=m):
            Ar = A[::-1]
            U, V, C, Cs = 2**sum(A), 3**m, rho(A), rho(Ar)
            for c in (1, 2, 3):
                reflection["candidates"] += 1
                e = A+(c,)+Ar
                D = det(e)
                if D > 0:
                    reflection["positive_D_odd"] += 1
                    RA = U*U+3*U*C+3*V*Cs
                    verify(RA == rho(Ar+A+(c,)), "odd rotated numerator")
                    verify(gcd(D, RA) == gcd(D, rho(e)), "odd gcd")
            for a, b in product((1, 2, 3), repeat=2):
                reflection["candidates"] += 1
                e = (a,)+A+(b,)+Ar
                D = det(e)
                if D > 0:
                    reflection["positive_D_even"] += 1
                    q, r = 2**a, 2**b
                    Ra = q*U*U+3*q*U*C+3*U*V+9*V*Cs
                    Rb = r*U*U+3*r*U*Cs+3*U*V+9*V*C
                    verify(Ra == rho(Ar+(a,)+A+(b,)), "even Ra")
                    verify(Rb == rho(A+(b,)+Ar+(a,)), "even Rb")
                    verify(gcd(D, Ra) == gcd(D, Rb) == gcd(D, rho(e)), "even gcd")
    verify(reflection["candidates"] == 468, "reflection-domain count")
    e = (1, 1, 3, 1, 2, 2)
    g = tuple(v-1 for v in e)
    heights = [4*t//6-sum(g[:t]) for t in range(7)]
    verify(heights == [0, 0, 1, 0, 0, 0, 0], "calibration heights")
    verify((rho(e), rho(e[3:]+e[:3]), det(e)) == (1249, 1229, 295), "calibration roots")
    verify(residual(g) == -1512, "calibration residual")
    verify(16384/40 > 13.3*log2(32768)+14, "INV9 endpoint")
    report = dict(object="OTTR35 regression R0", status="passed",
                  candidate_inputs=candidates+reflection["candidates"]+1,
                  positive_D_two_letter=retained, nonactive_two_letter=nonactive,
                  rows=rows, reflections=reflection,
                  calibration=dict(word=e, D=295, rho0=1249, rho3=1229,
                                   heights=heights, Z_seam=-1512),
                  assertions=COUNT, failures=0,
                  scope="finite algebra regression, not independent proof or target-scale verification",
                  code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    data = json.dumps(report, sort_keys=True, separators=(",", ":"))+"\n"
    verify(len(data.encode()) <= 100*1024, "output cap")
    report["assertions"] = COUNT
    Path(destination).write_text(json.dumps(report, sort_keys=True, separators=(",", ":"))+"\n")
    print(json.dumps({k: report[k] for k in ("status", "candidate_inputs", "positive_D_two_letter",
                                          "nonactive_two_letter", "reflections", "assertions",
                                          "failures", "code_sha256")}, sort_keys=True))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check.py OUTPUT.json")
    main(sys.argv[1])
