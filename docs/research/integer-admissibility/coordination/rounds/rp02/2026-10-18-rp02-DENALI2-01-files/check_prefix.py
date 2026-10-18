"""Bounded preregistered diagnostic for DENALI2/01, not a formal proof."""
import itertools
import json
import math
from pathlib import Path
import platform
import signal
import sys
import time

COUNTERS = {"rows": 0, "legal_bridges": 0, "phase_word_instances": 0,
            "actual_prefix_instances": 0, "incidence_instances": 0}
START = time.monotonic()
RESULT = {"status": "running", "python": sys.version,
          "platform": platform.platform(), "counters": COUNTERS}

def require(condition, detail):
    if not condition:
        raise AssertionError(detail)

def limits():
    require(COUNTERS["legal_bridges"] <= 10000, "legal-bridge cap")
    require(COUNTERS["actual_prefix_instances"] <= 5000000, "actual-prefix cap")
    require(COUNTERS["phase_word_instances"] <= 5000000, "phase-word cap")
    require(time.monotonic() - START <= 60, "wall cap")

def timeout_handler(_signum, _frame):
    raise TimeoutError("60-second wall cap")

def compositions(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for tail in compositions(total - first, parts - 1):
                yield (first,) + tail

def mechanical_positions(u, z, r, b):
    return tuple(i + (r + i*z)//u for i in range(b+1))

def direct_prefixes(u, z, r, b):
    found = set()
    def walk(i, height, before):
        a = (r+(i+1)*z)//u - (r+i*z)//u
        for gap in range(a+height+1):
            text = before + "1" + "0"*gap
            if len(text) >= b:
                found.add(text[:b])
            else:
                walk(i+1, a+height-gap, text)
    walk(0, 0, "")
    return found

def formula_prefixes(u, z, r, b):
    positions = mechanical_positions(u, z, r, b)
    found = set()
    for tail in itertools.product("01", repeat=b-1):
        word = "1" + "".join(tail)
        odd_positions = [j for j, bit in enumerate(word) if bit == "1"]
        k = len(odd_positions)
        feasible = (all(positions[i] >= j for i, j in enumerate(odd_positions))
                    and b <= positions[k])
        COUNTERS["phase_word_instances"] += 1
        if feasible:
            found.add(word)
    return found

try:
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(60)
    cert = {
        "three_power_12": 3**12, "two_power_19": 2**19,
        "seven_power_26": 7**26, "two_power_73": 2**73,
        "entropy_rational_cross_difference": 791*5-3952,
    }
    require(3**12 > 2**19, cert)
    require(7**26 < 2**73, cert)
    require(791*5 > 3952, cert)
    RESULT["integer_certificates"] = cert
    for u in range(2, 9):
        for z in range(1, u):
            n = u+z
            if math.gcd(u, z) != 1 or 2**n-3**u <= 1:
                continue
            COUNTERS["rows"] += 1
            cache = {}
            for b in range(1, min(6, n)+1):
                cuts = sorted({0, u} | {(-i*z) % u for i in range(b+1)})
                for lo, hi in zip(cuts, cuts[1:]):
                    expected = mechanical_positions(u, z, lo, b)
                    for r in range(lo, hi):
                        require(mechanical_positions(u, z, r, b) == expected,
                                ("phase-cell", u, z, b, lo, hi, r))
                for r in range(u):
                    direct = direct_prefixes(u, z, r, b)
                    formula = formula_prefixes(u, z, r, b)
                    require(direct == formula,
                            ("prefix-class", u, z, r, b,
                             sorted(direct-formula), sorted(formula-direct)))
                    cache[b, r] = formula
            a = [((t+1)*z)//u-(t*z)//u for t in range(u)]
            for gaps in compositions(z, u):
                heights = [0]
                for t in range(u):
                    heights.append(heights[-1]+a[t]-gaps[t])
                if min(heights) < 0:
                    continue
                require(heights[-1] == 0, ("endpoint", u, z, gaps))
                COUNTERS["legal_bridges"] += 1
                word = "".join("1"+"0"*g for g in gaps)
                odd = [j for j, bit in enumerate(word) if bit == "1"]
                require(len(word) == n and len(odd) == u, "physical size")
                roots = [t for t in range(u) if heights[t] == 0]
                for t in roots:
                    require(odd[t] == (t*n)//u,
                            ("common mechanical root", u, z, t, gaps))
                for b in range(1, min(6, n)+1):
                    for t in roots:
                        prefix = (word+word)[odd[t]:odd[t]+b]
                        require(prefix in cache[b, (t*z) % u],
                                ("actual inclusion", u, z, gaps, t, b, prefix))
                        COUNTERS["actual_prefix_instances"] += 1
                    upper = (b*u+n-1)//n
                    for j in odd:
                        incident = sum((j-odd[t]) % n < b for t in roots)
                        require(incident <= upper,
                                ("incidence", u, z, gaps, b, j, incident, upper))
                        COUNTERS["incidence_instances"] += 1
                limits()
            limits()
    RESULT["status"] = "passed"
except Exception as exc:
    RESULT["status"] = "failed"
    RESULT["failure"] = repr(exc)
finally:
    signal.alarm(0)
    RESULT["elapsed_seconds"] = time.monotonic()-START
    Path("check_results.json").write_text(json.dumps(RESULT, indent=2)+"\n",
                                          encoding="utf-8")
    print(json.dumps(RESULT, indent=2))
if RESULT["status"] != "passed":
    raise SystemExit(1)
