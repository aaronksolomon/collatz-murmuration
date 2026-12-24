import sys
from collections import Counter
sys.path.insert(0, ".")
from z4 import add, clmul, deg, f2_quotrem, mul_lift, quotrem

SYSTEMS = {
    "model h=x g=m": (0b10, {1: 0b111}),
    "provisional h=x^3+x+1": (0b1011, {r: (1 << (4 if r in (1, 2, 4) else 3)) | r for r in range(1, 8)}),
}
CAP, STEPS = 64, 4000

def T(a, h, G):
    q, r = f2_quotrem(a, h)
    if r == 0:
        return q
    return f2_quotrem(clmul(G[r], a), h)[0]

def Tl(X, h, G):
    r = f2_quotrem(X[0], h)[1]
    g = 1 if r == 0 else G[r]
    return quotrem(mul_lift(X, g), h)[0]

def L(r, b, h, G):
    g = 1 if r == 0 else G[r]
    return f2_quotrem(clmul(g, b), h)[0]

def fate(x, step, degf):
    seen = {}
    for t in range(STEPS):
        if x in seen:
            return ("cycle", t - seen[x])
        if degf(x) > CAP:
            return ("escape", None)
        seen[x] = t
        x = step(x)
    return ("undecided", None)

for name, (h, G) in SYSTEMS.items():
    print("##", name)
    fails = 0
    for a in range(1 << 7):
        Ta = T(a, h, G)
        base = Tl((a, 0), h, G)
        r = f2_quotrem(a, h)[1]
        for b in range(1 << 7):
            Y = Tl((a, b), h, G)
            if Y[0] != Ta or (Y[1] ^ base[1]) != L(r, b, h, G):
                fails += 1
    print("(a) skew-product identity, deg a,b <= 6: failures", fails)
    cnt = Counter()
    mism = 0
    for a in range(1 << 8):
        fa = fate(a, lambda y: T(y, h, G), lambda y: y.bit_length() - 1)[0]
        for b in range(1 << 8):
            fl = fate((a, b), lambda Y: Tl(Y, h, G), deg)[0]
            cnt[(fa, fl)] += 1
            mism += fa != fl
    print("(b) fates (base, lift) for deg a,b <= 7:", dict(cnt), "mismatches", mism)
    cycles = {}
    for a0 in range(1, 1 << 11):
        x, seen = a0, {}
        while x not in seen and x.bit_length() - 1 <= CAP:
            seen[x] = len(seen)
            x = T(x, h, G)
        if x in seen:
            cyc = []
            y = x
            while True:
                cyc.append(y)
                y = T(y, h, G)
                if y == x:
                    break
            key = min(cyc)
            cycles[key] = cyc[cyc.index(key):] + cyc[: cyc.index(key)]
    print("(c) base cycles from starts deg<=10:", len(cycles), "lengths", sorted(len(c) for c in cycles.values()))
    for key, cyc in sorted(cycles.items(), key=lambda kv: (len(kv[1]), kv[0]))[:12]:
        p = len(cyc)
        def Phi(b):
            X = (cyc[0], b)
            for _ in range(p):
                X = Tl(X, h, G)
            assert X[0] == cyc[0]
            return X[1]
        row = []
        for n in (4, 7, 10, 13):
            N = 1 << (n + 1)
            img = [Phi(b) for b in range(N)]
            if max(img).bit_length() > n + 1:
                row.append((n, "leaves V_n"))
                continue
            per, periods = 0, Counter()
            for b in range(N):
                y, k = img[b], 1
                while y != b and k <= N:
                    y, k = img[y], k + 1
                if y == b:
                    per += 1
                    periods[k] += 1
            row.append((n, per, dict(sorted(periods.items()))))
        print("  cycle len", p, "min", bin(key), "fiber periodic points/periods:", row)
