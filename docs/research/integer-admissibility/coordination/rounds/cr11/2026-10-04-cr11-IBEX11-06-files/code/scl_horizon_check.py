import sys
from decimal import Decimal, getcontext, ROUND_FLOOR
sys.path.insert(0, "/mnt/data")
from ibex11_control_search import phase2, Hs_fast

getcontext().prec = 80
LN2 = Decimal(2).ln()
LN3 = Decimal(3).ln()
CSTAR = Decimal(1) - LN2/LN3
CONST = (Decimal(1000)/Decimal(3)).ln()/LN3

def scl_k0(u, n):
    x = CSTAR*Decimal(u) + Decimal("13.3")*Decimal(n).ln()/LN3 + CONST
    return int(x.to_integral_value(rounding=ROUND_FLOOR)) + 1

base = phase2()["all_coprime"]
proper = 0
survivors = []
for u, kb, A in base:
    bits = tuple([1]*A + [0]*kb + [1]*kb + [0])
    z = sum(bits)
    n = u + z
    K0 = scl_k0(u, n)
    if K0 >= u:
        continue
    proper += 1
    e = tuple(1+b for b in bits)
    hs = Hs_fast(e, K0)
    if all(h == 1 for h in hs):
        survivors.append((u, kb, A, K0))

print("base_all_coprime", len(base))
print("proper_SCL_horizon", proper)
print("survivor_count", len(survivors))
print("survivors", survivors)
