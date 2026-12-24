"""Review checks of CYGNUS1/01, written independently from its statements."""
import itertools, sys
from math import comb

def mul(a, b, M):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % M
    return r

def trimz(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def quotrem(a, h, M):
    a = list(a); D = len(h) - 1; q = [0] * max(len(a) - D, 0)
    for s in range(len(a) - 1 - D, -1, -1):
        c = a[s + D] % M
        if c:
            q[s] = c
            for t in range(D + 1):
                a[s + t] = (a[s + t] - c * h[t]) % M
    return trimz(q), trimz([x % M for x in a[:D]])

def count_digits(a, h, M):
    n = 0; a = trimz([x % M for x in a])
    while a:
        a, r = quotrem(a, h, M)
        n += 1 if r else 0
    return n

print("== (a) w_j(1+y+y^2)")
ws = []
for j in range(1, 13):
    p = [1]
    for _ in range(2 ** (j - 1)):
        p = mul(p, [1, 1, 1], 2 ** j)
    ws.append(sum(1 for c in p if c % 2 ** j))
print(ws, ws == [3, 5, 7, 13, 27, 51, 103, 203, 407, 811, 1623, 3243])
sys.stdout.flush()

print("== (b) s_h(x^(2^k)) modulo 2^j, h = x^2+x")
for j, K in ((1, 11), (2, 11), (3, 11), (4, 9)):
    M = 2 ** j
    got = [count_digits([0] * (2 ** k) + [1], [0, 1, 1], M) for k in range(1, K + 1)]
    pred = [1 + sum(comb(k - 1, i) for i in range(j + 1)) for k in range(1, K + 1)]
    print(f"j={j}", got, "CYG-2 formula:", pred, got == pred)
    if j == 2:
        print("   Prop Q 2+k(k-1)/2:", got == [2 + k * (k - 1) // 2 for k in range(1, K + 1)])
    sys.stdout.flush()

print("== (c) Proposition S on the model over Z/4 (h = x, g_1 = m)")
def T2(a):  # F_2 map on ints: bit i = coeff of x^i
    if a & 1:
        b = a ^ (a << 1) ^ (a << 2)  # m a
        return (b ^ 1) >> 1  # quot(ma, x) = (ma - ma(0))/x ; ma(0)=1
    return a >> 1

def Tt(A):  # Z/4 lift; A list of coefficients mod 4; branch from lower layer
    A = trimz([x % 4 for x in A])
    if not A:
        return []
    if A[0] % 2:
        B = mul(A, [1, 1, 1], 4)
    else:
        B = A
    return trimz(B[1:])

def lift(a, b):
    n = max(a.bit_length(), b.bit_length())
    return trimz([((a >> i) & 1) + 2 * ((b >> i) & 1) for i in range(n)])

def layers(A):
    a = b = 0
    for i, c in enumerate(A):
        a |= (c & 1) << i; b |= ((c >> 1) & 1) << i
    return a, b

def Lr(r, b):  # F_2 linear part quot(g_r b, x)
    return ((b ^ (b << 1) ^ (b << 2)) >> 1) if r else (b >> 1)

def kappa(a):
    A = lift(a, 0); Tl = layers(Tt(A)); return Tl[1]

fails = 0
for a in range(64):
    for b in range(64):
        na, nb = layers(Tt(lift(a, b)))
        if na != T2(a) or nb != (Lr(a & 1, b) ^ kappa(a)):
            fails += 1
print("identity (1): pairs", 64 * 64, "failures", fails)

def fate(step, x, key, nsteps=3000, big=200):
    seen = {}
    for t in range(nsteps):
        k = key(x)
        if k in seen:
            return "periodic"
        seen[k] = t
        x = step(x)
        if (x.bit_length() if isinstance(x, int) else len(x)) > big:
            return "escape"
    return "undecided"

mism = 0
for a in range(64):
    fa = fate(T2, a, lambda v: v)
    for b in range(64):
        fA = fate(Tt, lift(a, b), tuple)
        if fa != fA:
            mism += 1
print("fates (2): pairs", 64 * 64, "mismatches", mism)

cycles = set()
for a in range(1, 128):
    x, seen = a, []
    for t in range(4000):
        if x in seen:
            i = seen.index(x); cyc = seen[i:]; cycles.add(tuple(cyc[cyc.index(min(cyc)):] + cyc[:cyc.index(min(cyc))])); break
        seen.append(x); x = T2(x)
        if x.bit_length() > 200:
            break
cycles = {c for c in cycles if c != (0,)}
bad = 0; maxper = 0
for C in cycles:
    a0 = min(C, key=lambda v: (v.bit_length(), v))
    i = C.index(a0); C2 = C[i:] + C[:i]
    def Phi(b, C2=C2):
        for a in C2:
            b = Lr(a & 1, b) ^ kappa(a)
        return b
    n = 9
    for b in range(1 << (n + 1)):
        y, per = Phi(b), 1
        while y != b and per <= 64:
            y, per = Phi(y), per + 1
        bound = 1
        while bound < max(n, a0.bit_length() - 1) + 2:
            bound *= 2
        if y != b or per > bound or (per & (per - 1)):
            bad += 1
        maxper = max(maxper, per)
print("Prop S(3): cycles", len(cycles), "lengths", sorted(len(c) for c in cycles), "fiber points per cycle", 1 << 10, "violations", bad, "max period", maxper)
sys.stdout.flush()

print("== (d) T_j on Z[alpha], alpha^j = -2, model rule")
def tj_step(c, j):
    c = list(c)
    if c[0] % 2:
        # m c = c + alpha c + alpha^2 c ; then + 1
        def mula(v):
            return [-2 * v[-1]] + v[:-1] if j > 1 else [-2 * v[0]]
        a1 = mula(c); a2 = mula(a1)
        c = [c[i] + a1[i] + a2[i] for i in range(j)]
        c[0] += 1
    # divide by alpha: c_0 even
    assert c[0] % 2 == 0
    return tuple(c[1:] + [-c[0] // 2]) if j > 1 else (-c[0] // 2,)

for j in (1, 2, 3, 4):
    cyc = {}; esc = und = 0
    for L in range(1, 15):
        for bits in itertools.product((0, 1), repeat=L - 1):
            eps = list(bits) + [1]
            c = [0] * j
            for i, e in enumerate(eps):
                if e:
                    c[i % j] += (-2) ** (i // j)
            x = tuple(c); seen = {}
            for t in range(3000):
                if x in seen:
                    order = list(seen)
                    loop = order[seen[x]:]
                    key = min(loop)
                    cyc[key] = len(loop); break
                seen[x] = t
                x = tj_step(x, j)
                if max(abs(v) for v in x) > 2 ** 100:
                    esc += 1; break
            else:
                und += 1
    print(f"j={j}: starts {2**14-1}, cycles {len(cyc)} lengths {sorted(cyc.values())}, escaped {esc}, undecided {und}")
    sys.stdout.flush()
