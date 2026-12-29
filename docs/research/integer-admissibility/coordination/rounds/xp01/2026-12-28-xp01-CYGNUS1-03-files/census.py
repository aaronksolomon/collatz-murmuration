import itertools
import sys
import time
sys.path.insert(0, ".")
from ok import Divider, add, conj, mul, norm

BETA = (-1, -1, 0, 1)
U = (2, -1, -1, -1)
B2C = mul(conj(BETA), conj(BETA))
SYSTEMS = [("crit mu=+conj(beta)^2", B2C), ("crit mu=-conj(beta)^2", tuple(-v for v in B2C)),
           ("sub mu=u", U), ("sup mu=3u", tuple(3 * v for v in U))]
STEPS, CAP = 10 ** 5, 10 ** 40
dv = Divider(BETA)
A = dv.adj
ONE = (1, 0, 0, 0)


def make_step(mu):
    m = [[mul(mu, e)[i] for e in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))] for i in range(4)]
    # combined: (mu z + 1)/beta = (2M^{-1} (Mmu z + e1)) / 2
    C = [[sum(A[i][k] * m[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    c0 = [A[i][0] for i in range(4)]

    def step(z):
        a, b, c, d = z
        w0 = A[0][0] * a + A[0][1] * b + A[0][2] * c + A[0][3] * d
        w1 = A[1][0] * a + A[1][1] * b + A[1][2] * c + A[1][3] * d
        w2 = A[2][0] * a + A[2][1] * b + A[2][2] * c + A[2][3] * d
        w3 = A[3][0] * a + A[3][1] * b + A[3][2] * c + A[3][3] * d
        if not ((w0 | w1 | w2 | w3) & 1):
            return (w0 >> 1, w1 >> 1, w2 >> 1, w3 >> 1), 0
        v = [C[i][0] * a + C[i][1] * b + C[i][2] * c + C[i][3] * d + c0[i] for i in range(4)]
        return (v[0] >> 1, v[1] >> 1, v[2] >> 1, v[3] >> 1), 1
    return step


t0 = time.time()
for name, mu in SYSTEMS:
    step = make_step(mu)
    # self-check against the slow path on a few points
    for z in ((1, 0, 0, 0), (0, 1, 0, 0), (2, 3, -1, 5)):
        slow = dv.div(add(mul(mu, z), ONE)) if dv.odd(z) else dv.div(z)
        assert step(z)[0] == slow, (name, z)
    cycles = {}
    seenR = {}
    for R in (1, 2, 3):
        if R == 3 and name.startswith("crit") and time.time() - t0 > 600:
            print(f"{name}: R=3 skipped by the stop rule")
            break
        fates = {"cycle": 0, "escape": 0, "undecided": 0}
        tR = time.time()
        for z0 in itertools.product(range(-R, R + 1), repeat=4):
            if max(abs(v) for v in z0) != R and R > 1 or z0 == (0, 0, 0, 0):
                continue
            z, seen, t, fate = z0, {}, 0, "undecided"
            while t < STEPS:
                if z in seen:
                    fate = "cycle"
                    break
                if max(abs(v) for v in z) > CAP:
                    fate = "escape"
                    break
                seen[z] = t
                z = step(z)[0]
                t += 1
            fates[fate] += 1
            if fate == "cycle":
                cyc, y, odd = [], z, 0
                while True:
                    cyc.append(y)
                    y, o = step(y)
                    odd += o
                    if y == z:
                        break
                key = min(cyc, key=lambda w: (abs(norm(w)), w)) if len(cyc) < 3000 else min(cyc)
                if key not in cycles:
                    cycles[key] = (R, len(cyc), odd, max(abs(norm(w)) for w in cyc) if len(cyc) < 3000 else None)
        seenR[R] = (dict(fates), sum(1 for v in cycles.values() if v[0] <= R), round(time.time() - tR, 1))
        print(f"{name}: R<={R} fates {fates}, cycles reached so far {seenR[R][1]}, {seenR[R][2]} s", flush=True)
    for key, (R, k, odd, mx) in sorted(cycles.items(), key=lambda kv: (kv[1][1], kv[0])):
        print(f"   cycle len {k} odd {odd} first R {R} least point {key} N={abs(norm(key))} max N {mx}")
    print(flush=True)
print("total time", round(time.time() - t0, 1))
