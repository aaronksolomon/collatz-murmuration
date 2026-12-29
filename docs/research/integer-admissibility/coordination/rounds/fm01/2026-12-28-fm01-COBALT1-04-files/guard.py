# FM01 COBALT1/04. For every line "undecided ... after k steps" of run3.out: replay k backward steps exactly
# and report whether the largest coefficient then exceeds 2^60, which is the guard of tube4.cpp.
import sys
def sgn2(x, y):
    if x >= 0 and y >= 0: return 1 if (x or y) else 0
    if x <= 0 and y <= 0: return -1
    return (1 if x * x > 2 * y * y else -1) if x > 0 else (1 if 2 * y * y > x * x else -1)
def sgn4(c0, c1, c2, c3):
    sU, sV = sgn2(c0, c2), sgn2(c1, c3)
    if sU == 0 or sV == 0 or sU == sV: return sU if sU else sV
    t = sgn2(c0 * c0 + 2 * c2 * c2 - 4 * c1 * c3, 2 * c0 * c2 - c1 * c1 - 2 * c3 * c3)
    return sU if t > 0 else sV
n = guard = 0; ks = []
for line in open(sys.argv[1]):
    if not line.startswith("undecided "): continue
    f = line.split(); y = tuple(int(x) for x in f[1:5]); k = int(f[6]); n += 1; ks.append(k)
    for _ in range(k):
        if sgn4(2 * y[2] + 1, -2 * y[3], y[0], -y[1]) > 0: y = (2 * y[3], y[0], y[1], y[2])
        else:
            t = (2 * y[3] - 1, y[0], y[1], y[2]); x0 = 2 * (t[3] - t[2] + t[1]) - t[0]
            y = (x0, t[1] - x0, t[2] - t[1] + x0, t[3] - t[2] + t[1] - x0)
    if max(abs(c) for c in y) > (1 << 60): guard += 1
print("undecided lines %d; stopped with a coefficient above 2^60: %d; steps at the stop from %d to %d" % (n, guard, min(ks), max(ks)))
