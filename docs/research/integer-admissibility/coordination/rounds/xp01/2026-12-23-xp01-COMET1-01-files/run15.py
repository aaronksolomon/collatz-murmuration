"""Run 15 (wave 3): capped-row certificates at the exact Frobenius rate.

A certificate at rate p/r = rho0 proves s_h(x^n) >= c rho0^L (L = base-q length of n minus 1) for all n,
which with Proposition H / H' gives theta = log_q rho0 exactly.
"""
import sys, time
from census import *

T0 = time.time()
cases = []
for q in (3, 5, 7):
    for h in monics(q, 2):
        if not is_clock((0, 1), h, q):
            cases.append((q, h, q + 1, 2))
for c in range(1, 7):
    for d in range(1, 7):
        h = padd(ppow((c, 1), 3, 7), ((-d) % 7,), 7)
        cases.append((7, h, 3, 1))
done = {}
for q, h, p, r in cases:
    if time.time() - T0 > 1500:
        print(f"F_{q} {pstr(h)} | NOT REACHED"); continue
    S = x_system(h, q)
    out = None
    for scale, cap in ((36, 2), (72, 3), (144, 4)):
        res = power_certificate(S, p, r, scale=scale, cap=cap, max_rows=20000)
        if res is not None and res[1] > 0:
            out = (scale, cap, len(res[0]), res[1]); break
    kind = "deg2" if len(h) == 3 else "cubic family"
    done.setdefault((q, kind), []).append(out is not None)
    print(f"F_{q} {pstr(h)} | {kind} | rate {p}/{r} | " + (f"CERTIFIED scale {out[0]} cap {out[1]} rows {out[2]} const {out[3]}" if out else "no certificate"))
    sys.stdout.flush()
for k, v in done.items():
    print(k, f"certified {sum(v)} of {len(v)}")
print(f"wall {time.time() - T0:.1f}s")
