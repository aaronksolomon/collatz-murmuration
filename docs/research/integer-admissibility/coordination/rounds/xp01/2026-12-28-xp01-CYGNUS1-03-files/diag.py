import cmath
import itertools
import math
import sys
import time
sys.path.insert(0, ".")
from census import SYSTEMS, make_step

S7 = cmath.sqrt(-7)


def logabs4(z, place):
    k = max(max(abs(v) for v in z).bit_length() - 60, 0)
    a, b, c, d = (v / 2 ** k if k else v for v in z)
    t = (1 + S7) / 2 if place == "A" else (1 - S7) / 2
    w = a + b * 1j + c * t + d * 1j * t
    return math.log(abs(w)) + k * math.log(2) if w != 0 else float("-inf")


def step_tau(z):
    a, b = z  # a + b tau, tau^2 = tau - 2; odd iff a odd; mu = conj(tau)^2 = (1-tau)^2 = -1 - tau
    if a & 1:
        # mu z + 1 = (-1 - tau)(a + b tau) + 1 = -a - (a+b) tau - b(tau - 2) + 1
        a, b = -a + 2 * b + 1, -a - 2 * b
    # divide by tau: z * conj(tau) / 2, conj(tau) = 1 - tau: (a + b tau)(1 - tau) = a + (b - a) tau - b(tau - 2)
    a, b = a + 2 * b, b - a - b
    assert a % 2 == 0 and b % 2 == 0
    return (a // 2, b // 2), 0


def logabs2(z):
    k = max(max(abs(v) for v in z).bit_length() - 60, 0)
    a, b = (v / 2 ** k if k else v for v in z)
    w = a + b * (1 + S7) / 2
    return math.log(abs(w)) + k * math.log(2) if w != 0 else float("-inf")


CHK = (10 ** 3, 10 ** 4, 10 ** 5)
t0 = time.time()


def run(name, step, starts, logs, steps=10 ** 5):
    print("##", name, flush=True)
    rows = []
    for z0 in starts:
        z, seen, odd, out = z0, {}, 0, []
        periodic = None
        for t in range(1, steps + 1):
            if periodic is None and len(seen) < 200000:
                if z in seen:
                    periodic = t - 1
                seen[z] = t
            nz = step(z)
            if name.startswith("tau"):
                a, b = z
                odd += a & 1
                z = nz[0]
            else:
                odd += nz[1]
                z = nz[0]
            if t in CHK:
                out.append((t, round(odd / t, 4), [round(x, 1) for x in logs(z)]))
            if periodic is not None and t > max(CHK[0], periodic):
                break
        rows.append((z0, periodic, out))
        tag = f"periodic after {periodic}" if periodic is not None else "not periodic"
        print(f"  start {z0}: {tag}; checkpoints {out}", flush=True)
    return rows


starts4 = [z for z in itertools.product((-1, 0, 1), repeat=4) if any(z)]
for name, mu in SYSTEMS[:2]:
    if time.time() - t0 > 1400:
        break
    run(name, make_step(mu), starts4, lambda z: (logabs4(z, "A"), logabs4(z, "B")))
starts2 = [z for z in itertools.product(range(-4, 5), repeat=2) if any(z)]
run("tau T+ (mu=conj(tau)^2)", step_tau, starts2, lambda z: (logabs2(z),))
print("total", round(time.time() - t0, 1))
