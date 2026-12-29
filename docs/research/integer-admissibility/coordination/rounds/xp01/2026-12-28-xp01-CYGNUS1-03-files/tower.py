"""T(z) = z/alpha or (mu z + 1)/alpha on Z[alpha], alpha^4 = alpha^2 - 2 (alpha^2 = tau)."""
import cmath
import itertools
import math
import time

SQT = cmath.sqrt((1 + cmath.sqrt(-7)) / 2)
TAU = (1 + cmath.sqrt(-7)) / 2


def times_alpha(z):
    a0, a1, a2, a3 = z  # alpha^4 = alpha^2 - 2
    return (-2 * a3, a0, a1 + a3, a2)


def div_alpha(z):
    a0, a1, a2, a3 = z
    assert a0 % 2 == 0
    c = a0 // 2
    return (a1, a2 + c, a3, -c)


def mu_times(z, sign):
    a0, a1, a2, a3 = z  # (1 - alpha^2) z
    w = (a0 + 2 * a2, a1 + 2 * a3, -a0, -a1)
    return w if sign > 0 else tuple(-v for v in w)


def make_step(sign):
    def step(z):
        if z[0] & 1:
            w = mu_times(z, sign)
            return div_alpha((w[0] + 1, w[1], w[2], w[3])), 1
        return div_alpha(z), 0
    return step


def zt_norm(x, y):
    return x * x + x * y + 2 * y * y


def norm(z):
    a0, a1, a2, a3 = z
    # X0 = a0 + a2 tau, X1 = a1 + a3 tau; relative norm X0^2 - tau X1^2 in Z[tau] (tau^2 = tau - 2)
    def sq(x, y):
        return (x * x - 2 * y * y, 2 * x * y + y * y)
    p, q = sq(a0, a2), sq(a1, a3)
    tq = (-2 * q[1], q[0] + q[1])  # tau * (q0 + q1 tau)
    return zt_norm(p[0] - tq[0], p[1] - tq[1])


def logsize(z, place):
    k = max(max(abs(v) for v in z).bit_length() - 60, 0)
    a0, a1, a2, a3 = (v / 2 ** k if k else v for v in z)
    s = SQT if place == "A" else -SQT
    w = a0 + a1 * s + a2 * TAU + a3 * TAU * s
    return math.log(abs(w)) + k * math.log(2) if w else float("-inf")


# self-checks
for z in itertools.product(range(-2, 3), repeat=4):
    assert div_alpha(times_alpha(z)) == z
    assert norm(times_alpha(z)) == 2 * norm(z)
    for s in (1, -1):
        y, odd = make_step(s)(z)
        lhs = times_alpha(y)
        rhs = tuple(a + (1 if i == 0 and odd else 0) for i, a in enumerate(mu_times(z, s) if odd else z))
        assert lhs == rhs
assert norm((1, 0, -1, 0)) == 4 and norm((0, 1, 0, 0)) == 2
print("self-checks passed: alpha*(z/alpha)=z, N(alpha z)=2N(z), steps exact, N(mu)=4, N(alpha)=2", flush=True)

STEPS, CAP = 10 ** 5, 10 ** 60
t0 = time.time()
for sign in (1, -1):
    step = make_step(sign)
    cycles, escodd = {}, []
    print(f"## mu = {'+' if sign > 0 else '-'}(1 - alpha^2)", flush=True)
    for R in (1, 2, 3):
        if time.time() - t0 > 1500:
            print("stop rule reached")
            break
        fates = {"cycle": 0, "escape": 0, "undecided": 0}
        tR = time.time()
        for z0 in itertools.product(range(-R, R + 1), repeat=4):
            if z0 == (0, 0, 0, 0) or (R > 1 and max(abs(v) for v in z0) != R):
                continue
            z, seen, t, odd, fate = z0, {}, 0, 0, "undecided"
            while t < STEPS:
                if z in seen:
                    fate = "cycle"
                    break
                if max(abs(v) for v in z) > CAP:
                    fate = "escape"
                    break
                seen[z] = t
                z, o = step(z)
                odd += o
                t += 1
            fates[fate] += 1
            if fate != "cycle":
                escodd.append(round(odd / max(t, 1), 4))
                continue
            cyc, y, oc = [], z, 0
            while True:
                cyc.append(y)
                y, o = step(y)
                oc += o
                if y == z:
                    break
            key = min(cyc, key=lambda w: (norm(w), w))
            if key not in cycles:
                cycles[key] = (R, len(cyc), oc, norm(key), max(norm(w) for w in cyc))
        print(f"  R<={R} shell fates {fates}, cycles so far {len(cycles)}, {time.time() - tR:.1f} s", flush=True)
    for key, (R, k, oc, n0, nmax) in sorted(cycles.items(), key=lambda kv: (kv[1][1], kv[1][3])):
        print(f"   cycle length {k} odd {oc} {'BALANCED' if 2 * oc == k else 'unbalanced'} first R {R} least point {key} N={n0} max N {nmax}")
    if escodd:
        print(f"   non-periodic: {len(escodd)}, odd fraction min {min(escodd)} max {max(escodd)}")
print("total", round(time.time() - t0, 1))
