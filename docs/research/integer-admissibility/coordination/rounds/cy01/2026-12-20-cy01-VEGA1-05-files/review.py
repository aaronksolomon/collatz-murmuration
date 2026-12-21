"""VEGA1/05 Run 1: review of RIGEL1/03 sections 5-8 for 3x+1."""

import math
import time

from qlib import Q, T, cstat

T0 = time.time()

# R1
for v in range(1, 300000):
    assert Q(3 * v + 1) == Q(v)
    assert Q(6 * v + 2) == Q(2 * v) ^ 1
    assert Q(2 * T(v)) == Q(v)
    assert Q(4 * T(v)) == Q(2 * v) ^ (v & 1)
n8 = 0
for x0 in range(3, 20000):
    a, b = x0, T(x0)
    for _ in range(200):
        nx = T(b)
        assert (b & 1) == Q(4 * nx) ^ Q(a)
        n8 += 1
        a, b = b, nx
        if b == 1:
            break
print(f"R1 appending identities and (9) for v < 300000, (8) at {n8} orbit indices: PASS")

# R2
for v in range(1, 3**11):
    assert cstat(v) == Q(2 * v), v
print("R2 (11) c(v) = Q(2v) for v < 3^11: PASS")

# R3
img = [{}, {}]
for v in range(1, 1 << 18):
    e = Q(2 * v)
    t = T(v)
    assert t not in img[e], (v, img[e].get(t))
    img[e][t] = v
for z in range(5, 100000, 3):
    assert z % 3 == 2
    a, b = 2 * z, (2 * z - 1) // 3
    assert T(a) == z and T(b) == z and Q(2 * a) != Q(2 * b)
assert (Q(20), Q(6), Q(10), Q(3)) == (1, 0, 0, 0)
print("R3 injectivity on D_0, D_1 for v < 2^18; one predecessor in each at every merger below 10^5; stated values: PASS")

# R4
def B(z):
    if Q(4 * z) == 0:
        return 2 * z
    if z % 3 == 2:
        return (2 * z - 1) // 3
    return None

na = nb = 0
for x0 in range(3, 20000):
    xs = [x0]
    for s in range(1, 13):
        if Q(xs[-1]) != 0:
            break
        xs.append(T(xs[-1]))
        if min(xs) <= 2:
            break
        assert Q(2 * xs[s]) == 0
        z = xs[s]
        for i in range(s - 1, 0, -1):
            z = B(z)
            assert z == xs[i], (x0, s, i)
        na += 1
for z0 in range(3, 3000):
    if Q(2 * z0) != 0:
        continue
    z = z0
    for s in range(1, 13):
        if s > 1:
            z = B(z)
            if z is None or z <= 2:
                break
        preds = [2 * z] + ([(2 * z - 1) // 3] if z % 3 == 2 else [])
        for x0 in preds:
            if x0 <= 2:
                continue
            y = x0
            for i in range(s):
                assert Q(y) == 0 and y > 2, (z0, s, x0)
                y = T(y)
            assert y == z0
            nb += 1

def silent(v):
    s, y = 0, v
    while Q(y) == 0 and T(y) > 2:
        y = T(y)
        s += 1
    return s, y

assert silent(27) == (16, 233), silent(27)
assert silent(725024) == (26, 1916), silent(725024)
print(f"R4 silent test: {na} forward segments reproduced by the walk, {nb} walk outputs silent; the two stated examples: PASS")

# R5
def H2(t):
    return -t * math.log2(t) - (1 - t) * math.log2(1 - t)

worst = 0.0
for L in range(1, 15):
    words = {v: 0 for v in range(1, 1 << L)}
    cur = {v: v for v in range(1, 1 << L)}
    for s in range(1, L + 1):
        cnt = {}
        for v in cur:
            words[v] = (words[v] << 1) | Q(cur[v])
            cur[v] = T(cur[v])
            cnt[words[v]] = cnt.get(words[v], 0) + 1
        big = max(cnt.values())
        bound = min(2.0 ** (L - s) * (2 * 3 ** math.floor(th * s) + 2 ** (s * H2(th))) for th in [k / 100 for k in range(51, 100)])
        assert big <= bound, (L, s, big, bound)
        worst = max(worst, big / bound)
print(f"R5 (13) for L <= 14, all s: PASS; largest count / bound = {worst:.3f}")

# R6
nseg = 0
for x0 in range(3, 20000):
    xs = [x0]
    for _ in range(60):
        xs.append(T(xs[-1]))
    z = xs[-1]
    for i in range(59, -1, -1):
        if z % 3 != 2:
            y = 2 * z
        else:
            y = 2 * z if cstat(xs[i]) == Q(4 * z) else (2 * z - 1) // 3
        assert y == xs[i], (x0, i)
        z = y
    nseg += 1
print(f"R6 backward decoding with the merger bits: {nseg} segments of 60 steps: PASS")

# R7
def base(z):
    return 1 << (z.bit_length() - 1)

def parse(x, maxev):
    """events: list of (kind, source, target, shortcuts). kind 'S' success block, 'D' down failure, 'U' up failure."""
    ev = []
    prev_ok = False
    while len(ev) < maxev:
        Bz = base(x)
        if Bz < 2:
            break
        if x & 1:
            v = 3 * x + 1
            k = 2 if v >= 4 * Bz else 1
            if v % (1 << k) == 0:
                y = v >> k
                assert Bz <= y < 2 * Bz
                ev.append(("S", x, y, k))
                prev_ok = True
                x = y
                continue
            if not prev_ok:
                break
            y = v >> 1
            ev.append(("U", x, y, 1))
        else:
            if not prev_ok:
                break
            y = x >> 1
            ev.append(("D", x, y, 1))
        prev_ok = False
        x = y
    return ev

def decode(z, n, bits):
    """Proposition 5 as stated. bits in reverse order. Returns the list of states from the end back to the start."""
    out = [z]
    bi = 0
    while n > 0:
        Bz = base(z)
        low = 2 * z < 3 * Bz
        if z % 3 == (1 if low else 2):
            k = 2 if low else 1
            y = ((1 << k) * z - 1) // 3
            n -= k
        else:
            if not (z & 1 and low and z % 3 == 2):
                y = 2 * z
            else:
                bit = bits[bi]
                bi += 1
                y = 2 * z if bit == Q(4 * z) else (2 * z - 1) // 3
            n -= 1
        out.append(y)
        z = y
    assert n == 0
    return out, bi

segs = maxbits = fails_tot = bits_tot = 0
for x in range(8, 1 << 14):
    ev = parse(x, 40)
    for m in range(1, len(ev) + 1):
        pre = ev[:m]
        n = sum(e[3] for e in pre)
        bits = []
        nf = 0
        for kind, src, tgt, _ in pre:
            if kind != "S":
                nf += 1
                Bt = base(tgt)
                if tgt & 1 and 2 * tgt < 3 * Bt and tgt % 3 == 2:
                    bits.append(cstat(src))
        bits.reverse()
        out, used = decode(pre[-1][2], n, bits)
        assert used == len(bits) <= nf
        assert out[::-1] == [x] + [e[2] for e in pre], (x, m)
        segs += 1
        fails_tot += nf
        bits_tot += len(bits)
print(f"R7 Proposition 5: {segs} segments decoded exactly; failures in them {fails_tot}, bits read {bits_tot}; never more bits than failures: PASS")
e1, e2 = parse(173, 2), parse(57, 2)
assert [e[2] for e in e1] == [130, 65] and [e[2] for e in e2] == [43, 65]
assert cstat(130) != cstat(43)
print("   173 -> 130 -> 65 and 57 -> 43 -> 65: same endpoint and length, bits", cstat(130), cstat(43))
z = 4
print("   8 -> 4: 4 passes the test of step 1:", z % 3 == (1 if 2 * z < 3 * base(z) else 2), "; the block inverted there starts at", (4 * z - 1) // 3)
print(f"wall time {time.time() - T0:.1f} s")
