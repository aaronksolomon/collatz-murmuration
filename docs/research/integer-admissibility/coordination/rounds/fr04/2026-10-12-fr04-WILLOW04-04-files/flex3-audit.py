"""Preregistered FLEX3 exact rational certificate audit; no source enumeration."""
from __future__ import annotations
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

U, Z = 137528045312, 80448749305
K_LO, K_HI = 2**43 + 1, 2**45
S = K_HI - K_LO + 1
LOW_Q, HIGH_Q = 2**27, 2**40
M = 2**35
WIDTH = 2**21
F = Fraction(145893750, 17)
records: list[dict] = []
steps = 0

def encode(item):
    if isinstance(item, Fraction):
        return {"numerator": str(item.numerator), "denominator": str(item.denominator)}
    if isinstance(item, int) and abs(item) >= 2**53:
        return str(item)
    if isinstance(item, dict):
        return {key: encode(value) for key, value in item.items()}
    if isinstance(item, list):
        return [encode(value) for value in item]
    return item

def convergent(num: int, den: int) -> tuple[int, int, list[int]]:
    global steps
    p0, p1, q0, q1 = 0, 1, 1, 0
    terms = []
    while den != 0:
        steps += 1
        if steps > 600:
            raise RuntimeError("fixed Euclidean step limit")
        quotient, remainder = divmod(num, den)
        terms.append(quotient)
        p0, p1 = p1, quotient * p1 + p0
        q0, q1 = q1, quotient * q1 + q0
        if q1 >= LOW_Q:
            return p1, q1, terms
        num, den = den, remainder
    raise ArithmeticError("continued fraction ends before requested q")

def run():
    check_count = 0
    paths = [Path("flex3-audit.json"), Path("flex3-stdout.jsonl")]
    if any(p.exists() for p in paths):
        raise FileExistsError("exclusive evidence outputs already exist")
    summary = {"status": "failed", "error": None}
    with paths[1].open("x", encoding="utf-8") as stream:
        def emit(r):
            line = json.dumps(encode(r), sort_keys=True)
            print(line, flush=True)
            stream.write(line+"\\n")
            stream.flush()
        def check(name, ok, **detail):
            nonlocal check_count
            check_count += 1
            record = {"check": name, "passed": bool(ok), **detail}
            records.append(record)
            emit(record)
            if not ok:
                raise ArithmeticError(name)
        emit({"event":"start", "python":sys.version.split()[0],
              "scope":"six fixed FLEX3 source-ratio continued fractions"})
        try:
            check("integer_interval", S == 3*2**43 and K_LO == 2**43+1)
            check("base_row", U+Z == 217976794617 and 0<Z<U)
            grid = S//WIDTH + 3*S//LOW_Q + HIGH_Q//WIDTH + 3
            count_bound = 2**26 + 6*grid
            check("uniform_strip_constant", grid == 13697027, grid=grid)
            check("calendar_upper", count_bound == 149291026, N=count_bound)
            check("uniform_mass_below_F", 7*count_bound*17 < 128*145893750,
                  designated_mass_upper=Fraction(7*count_bound,128),
                  required=F, margin=F-Fraction(7*count_bound,128))
            for phase_gap in (300,301,302):
                mechanical_floor = phase_gap*Z//U
                assert mechanical_floor in (175,176,177)
                for a in (phase_gap+mechanical_floor, phase_gap+mechanical_floor+1):
                    num, den = 3**phase_gap, 2**a
                    p,q,terms = convergent(num,den)
                    residual = abs(num*q-den*p)
                    good = math.gcd(p,q)==1 and LOW_Q<=q<=HIGH_Q and residual*q<den
                    check(f"ratio_{phase_gap}_{a}",good,
                          phase_gap=phase_gap,a=a,p=p,q=q,terms=terms,
                          residual=residual,residual_times_q=residual*q,
                          denominator=den)
            check("six_ratios", len([v for v in records if v["check"].startswith("ratio_")])==6)
            check("Euclidean_limit",steps<=600,steps=steps)
            summary.update({"status":"passed","count_upper":count_bound,
                            "mass_upper":Fraction(7*count_bound,128),
                            "grid_upper_per_ratio":grid})
        except Exception as exc:
            summary["error"]=f"{type(exc).__name__}: {exc}"
            emit({"event":"failure","message":summary["error"]})
        finally:
            summary.update({"python":sys.version.split()[0],
                            "checks":records,"check_count":check_count,
                            "Euclidean_steps":steps,
                            "no_sources_or_orbits_enumerated":True})
            with paths[0].open("x",encoding="utf-8") as f:
                json.dump(encode(summary),f,sort_keys=True,indent=2)
                f.write("\\n")
            emit({"event":"finish","status":summary["status"],"Euclidean_steps":steps})
    return 0 if summary["status"]=="passed" else 1

if __name__ == "__main__":
    raise SystemExit(run())
