import re
from math import sqrt
from model import E  # model.py prints its forecast on import; harmless
found = {"+": {}, "-": {}}
for s, f in (("+", "W1plus.out"), ("-", "W1minus.out")):
    for line in open(f):
        if line.startswith("cycle"):
            ln = int(re.search(r"length (\d+)", line).group(1)); u = int(re.search(r"odd (\d+)", line).group(1))
            if ln == 2 * u: found[s][u] = found[s].get(u, 0) + 1
U, T = 9000, 10.0
for s in "+-":
    e = {u: E(u, s) for u in range(2, 4 * U + 1)}
    prim = {u for u in range(2, U + 1) if e[u] >= 0.2}
    mult = {j * q for q in prim for j in (2, 3, 4) if j * q <= U} - prim
    cls = {"primary (E>=0.2)": prim, "multiple 2-4 x primary": mult, "other": set(range(2, U + 1)) - prim - mult}
    print(f"T_{s}, rows u <= {U} with E*sqrt(u) <= {T}:")
    for name, S in cls.items():
        R = [u for u in S if e[u] * sqrt(u) <= T]
        n = sum(found[s].get(u, 0) for u in R); x = sum(e[u] for u in R)
        print(f"   {name:24s} rows {len(R):5d}  found {n:3d}  baseline {x:7.3f}  ratio {n/x if x else float('nan'):.2f}")
