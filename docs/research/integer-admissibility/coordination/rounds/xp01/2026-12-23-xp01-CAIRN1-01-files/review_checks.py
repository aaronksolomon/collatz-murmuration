"""Run 5 (a)-(c): independent checks of CYGNUS1/01 statements."""
from math import comb

def poly_pow_count(base, e, mod):
    """Number of coefficients of base(y)^e over Z not divisible by mod; base as coefficient list."""
    r = [1]
    p = list(base)
    while e:
        if e & 1:
            r = [sum(r[i] * p[k - i] for i in range(max(0, k - len(p) + 1), min(k, len(r) - 1) + 1)) % (mod * mod) for k in range(len(r) + len(p) - 1)]
        e >>= 1
        if e:
            p = [sum(p[i] * p[k - i] for i in range(max(0, k - len(p) + 1), min(k, len(p) - 1) + 1)) % (mod * mod) for k in range(2 * len(p) - 1)]
    return sum(1 for c in r if c % mod)

print("(a) w_j(1+y+y^2):", [poly_pow_count([1, 1, 1], 2 ** (j - 1), 2 ** j) for j in range(1, 11)])
print("(a) w_j(1+y) == 2^(j-1)+1:", all(poly_pow_count([1, 1], 2 ** (j - 1), 2 ** j) == 2 ** (j - 1) + 1 for j in range(1, 11)))

def digits_z4(a, h):
    """base-h digits of a over Z/4; a, h coefficient lists, low first; h monic."""
    d = len(h) - 1
    out = []
    a = [c % 4 for c in a]
    while any(a):
        q = [0] * max(1, len(a) - d)
        r = list(a)
        for i in range(len(r) - 1, d - 1, -1):
            c = r[i] % 4
            if c:
                q[i - d] = c
                for j in range(d + 1):
                    r[i - d + j] = (r[i - d + j] - c * h[j]) % 4
        out.append(tuple(r[:d]))
        a = q
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        if a == [0]:
            break
    return out

h = [0, 1, 1]  # x^2 + x
res = []
for k in range(1, 12):
    a = [0] * (2 ** k) + [1]
    s = sum(1 for dg in digits_z4(a, h) if any(dg))
    res.append((k, s, 2 + k * (k - 1) // 2))
print("(b) Prop Q (k, computed, formula):", res, "all equal:", all(s == f for _, s, f in res))

def run_ring(j, maxdig=14, steps=3000, esc=240):
    """T_j on Z[alpha], alpha^j = -2; elements as tuples of j integers (coefficients of 1..alpha^{j-1})."""
    def mulalpha(v):  # alpha * v
        return tuple([-2 * v[-1]] + list(v[:-1])) if j > 1 else (-2 * v[0],)
    def divalpha(v):  # v / alpha, v divisible by alpha (v[0] even)
        assert v[0] % 2 == 0
        if j == 1:
            return (v[0] // -2,)
        return tuple(list(v[1:]) + [v[0] // -2])
    def add(u, v): return tuple(a + b for a, b in zip(u, v))
    one = tuple([1] + [0] * (j - 1))
    def m_times(v):  # (1 + alpha + alpha^2) v
        a1 = mulalpha(v); a2 = mulalpha(a1)
        return add(add(v, a1), a2)
    def size(v): return max(abs(c) for c in v)
    def from_digits(bits):
        v = tuple([0] * j); p = one
        for b in bits:
            if b: v = add(v, p)
            p = mulalpha(p)
        return v
    fates = {"periodic": 0, "escape": 0, "undecided": 0}
    cycles = set()
    for n in range(1, 2 ** maxdig):
        bits = [(n >> i) & 1 for i in range(maxdig)]
        x = from_digits(bits)
        seen = {}
        for t in range(steps):
            if x in seen:
                # cycle found: collect it
                cyc = []; y = x
                while True:
                    cyc.append(y)
                    y = divalpha(add(m_times(y), one)) if y[0] % 2 else divalpha(y)
                    if y == x: break
                cycles.add(min(cyc)); fates["periodic"] += 1; break
            seen[x] = t
            if size(x) > 2 ** (esc / j):
                fates["escape"] += 1; break
            x = divalpha(add(m_times(x), one)) if x[0] % 2 else divalpha(x)
        else:
            fates["undecided"] += 1
    return fates, len(cycles)

for j in (1, 2):
    print(f"(c) T_{j}:", run_ring(j))
