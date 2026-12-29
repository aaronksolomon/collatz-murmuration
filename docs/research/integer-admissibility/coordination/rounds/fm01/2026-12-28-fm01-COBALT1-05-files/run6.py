# FM01 COBALT1/05 run 6. The integers, shortcut map x -> x/2 (x even), (5x+1)/2 (x odd).
# Along an orbit x_0, x_1, ... with u_t odd steps among the first t, the quantity
#   h_t = x_t 2^t / 5^{u_t} = x_0 + sum over odd steps j < t of 2^j / 5^{u_j + 1}
# never decreases. On a cycle it tends to infinity. Printed: h_t at marked times, to 30 figures.
import sys
from mpmath import mp, mpf, log, exp
mp.dps = 40
K = int(sys.argv[1]); marks = {10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, K}
for x0 in (7, 9, 11, 1, 13, 17):
    x = x0; u = 0; seen = None; out = []
    for t in range(1, K + 1):
        if x & 1: x = (5 * x + 1) // 2; u += 1
        else: x //= 2
        if x == x0 and seen is None: seen = t
        if t in marks:
            out.append((t, u, exp(log(mpf(x)) + t * log(mpf(2)) - u * log(mpf(5)))))
    print("x0 = %d: %s; odd steps %d of %d" % (x0, "returns to its start after %d steps" % seen if seen else "no return in %d steps" % K, u, K))
    for t, uu, h in out: print("    t = %d: h = %s" % (t, mp.nstr(h, 30)))
