# FM01 COBALT1/04. Fourth-root tower: the candidates that tube4 left undecided, walked backward again
# with integers of any size. usage: python3 resolve.py run3.out
# Branch of the inverse, "below the start" and the cone are decided by exact integer arithmetic
# (the sign of c0 + c1 p + c2 p^2 + c3 p^3 through signs in Z[sqrt2]); the envelope |v| (s0+1) > c1 (s+1)
# is tested with 120 digits and stops a walk only when it holds by a relative margin of 1e-30.
import sys
from mpmath import mp, mpf, sqrt
mp.dps = 120
P = mpf(2) ** (mpf(1) / 4); C1 = 1 / (1 + P - sqrt(1 + P * P))
def sgn2(x, y):
    if x >= 0 and y >= 0: return 1 if (x or y) else 0
    if x <= 0 and y <= 0: return -1
    return (1 if x * x > 2 * y * y else -1) if x > 0 else (1 if 2 * y * y > x * x else -1)
def sgn4(c0, c1, c2, c3):
    sU, sV = sgn2(c0, c2), sgn2(c1, c3)
    if sU == 0 or sV == 0 or sU == sV: return sU if sU else sV
    t = sgn2(c0 * c0 + 2 * c2 * c2 - 4 * c1 * c3, 2 * c0 * c2 - c1 * c1 - 2 * c3 * c3)
    return sU if t > 0 else sV
def val(z, sg): return z[0] + sg * z[1] * P + z[2] * P ** 2 + sg * z[3] * P ** 3
cnt = dict(env=0, notmin=0, cone=0, ret=0); maxk = 0; maxbits = 0; n = 0
for line in open(sys.argv[1]):
    if not line.startswith("undecided "): continue
    f = line.split(); z0 = tuple(int(x) for x in f[1:5]); n += 1
    S0 = val(z0, 1) + 1; y = z0; k = 0
    while True:
        if sgn4(2 * y[2] + 1, -2 * y[3], y[0], -y[1]) > 0: y = (2 * y[3], y[0], y[1], y[2])
        else:
            t = (2 * y[3] - 1, y[0], y[1], y[2]); x0 = 2 * (t[3] - t[2] + t[1]) - t[0]
            y = (x0, t[1] - x0, t[2] - t[1] + x0, t[3] - t[2] + t[1] - x0)
        k += 1
        if y == z0: cnt["ret"] += 1; print("cycle length %d least point %s" % (k, z0)); break
        if min(y) < 0: cnt["cone"] += 1; break
        if sgn4(y[0] - z0[0], y[1] - z0[1], y[2] - z0[2], y[3] - z0[3]) < 0: cnt["notmin"] += 1; break
        ur = y[0] - y[2] * P ** 2; ui = y[1] * P - y[3] * P ** 3
        if sqrt(ur * ur + ui * ui) * S0 > C1 * (val(y, 1) + 1) * (1 + mpf(10) ** -30): cnt["env"] += 1; break
    maxk = max(maxk, k); maxbits = max(maxbits, max(y).bit_length())
print("undecided candidates read %d: %s; longest walk %d steps; largest coefficient %d bits" % (n, cnt, maxk, maxbits))
