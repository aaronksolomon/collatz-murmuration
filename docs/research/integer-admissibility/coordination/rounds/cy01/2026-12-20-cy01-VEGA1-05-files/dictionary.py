"""VEGA1/05 Run 2: the inverse rule for g x + c with its own digit statistic."""

import hashlib
import time

from qlib import Q, T, make_Q

T0 = time.time()
DOMAIN = [(3, c) for c in range(-25, 26) if c % 2 and c % 3] + [(5, c) for c in (1, -1, 3, 7, -3)] + [(7, c) for c in (1, -1, 3, 5)]


def orbit_check(g, c, Qf, tau):
    """(8) along orbits. Returns (indices checked in the predicted domain, failures there, indices outside it, failures outside)."""
    n_in = f_in = n_out = f_out = 0
    for x0 in range(1, 5001):
        a = x0
        b = T(a, g, c)
        if b <= 0:
            continue
        for _ in range(80):
            nx = T(b, g, c)
            if nx <= 0 or nx > 10**40:
                break
            ok = (b & 1) == Qf(4 * nx) ^ Qf(a)
            if (not b & 1) or 2 * b > tau:
                n_in += 1
                f_in += not ok
            else:
                n_out += 1
                f_out += not ok
            a, b = b, nx
    return n_in, f_in, n_out, f_out


# D1
tot = 0
for g, c in DOMAIN:
    Qf = make_Q(g, c)
    tau = max(0, -c)
    exc = []
    for v in range(1, 20001):
        if g * v + c <= 0:
            continue
        assert Qf(g * v + c) == Qf(v), (g, c, v)
        ind = 1 if 2 * v > tau else 0
        assert Qf(2 * g * v + 2 * c) == Qf(2 * v) ^ ind, (g, c, v)
        if v & 1 and not ind:
            exc.append(v)
    n_in, f_in, n_out, f_out = orbit_check(g, c, Qf, tau)
    assert f_in == 0, (g, c, f_in)
    tot += n_in
    if c in (-1, 5, 7, -5, -25, 25) or g > 3:
        print(f"D1 (g, c) = ({g}, {c}): identities PASS; odd v where the second identity has no flip: {exc}; (8) holds at all {n_in} indices of the predicted domain; outside it {n_out} indices, {f_out} failures")
print(f"D1: PASS for all {len(DOMAIN)} maps; (8) checked at {tot} indices in all")

# D2
for c in (-1, 5, 7):
    n_in, f_in, n_out, f_out = orbit_check(3, c, Q, 0)
    print(f"D2 3x{c:+d} with RIGEL1's Q unchanged: (8) fails at {f_in} of {n_in} indices ({f_in / n_in:.3f})")

# D3
for g, c in DOMAIN:
    if g != 3:
        continue
    Qf = make_Q(3, c)
    tau = max(0, -c)
    cinv = pow(c, -1, 3)
    for v in range(1, 20001):
        q, x, sig, pw = 0, v, 0, 1
        while 2 * x + c * (1 if 2 * sig >= pw else 0) > tau:
            e = (x * cinv) % 3
            x = (x - e * c) // 3
            if e == 1 and 2 * sig < pw and 2 * x > tau:
                q ^= 1
            sig += e * pw
            pw *= 3
        assert q == Qf(2 * v), (c, v)
print("D3 analogue of (11) for g = 3, every c of the domain, v <= 20000: PASS")

# D4
def base(z):
    return 1 << (z.bit_length() - 1)

def block(x, c):
    Bz = base(x)
    if not x & 1:
        return None
    v = 3 * x + c
    k = 2 if v >= 4 * Bz else 1
    if v % (1 << k):
        return None
    y = v >> k
    return (y, k) if Bz <= y < 2 * Bz else None

def parse(x, c, maxev):
    ev, prev_ok = [], False
    while len(ev) < maxev and x >= 4:
        b = block(x, c)
        if b is not None:
            ev.append(("S", x, b[0], b[1]))
            prev_ok, x = True, b[0]
            continue
        if not prev_ok:
            break
        y = (3 * x + c) >> 1 if x & 1 else x >> 1
        if y < 4:
            break
        ev.append(("U" if x & 1 else "D", x, y, 1))
        prev_ok, x = False, y
    return ev

def needs_bit(z, c):
    Bz = base(z)
    return bool(z & 1) and 2 * z < 3 * Bz and (z - 2 * c) % 3 == 0

def decode(z, n, bits, c, Qf):
    out, bi = [z], 0
    while n > 0:
        Bz = base(z)
        low = 2 * z < 3 * Bz
        if (z - (c if low else 2 * c)) % 3 == 0:
            k = 2 if low else 1
            y = ((1 << k) * z - c) // 3
            n -= k
        else:
            if not needs_bit(z, c):
                y = 2 * z
            else:
                if bi >= len(bits):
                    return None, bi
                bit = bits[bi]
                bi += 1
                y = 2 * z if bit == Qf(4 * z) else (2 * z - c) // 3
            n -= 1
        out.append(y)
        z = y
    return (out if n == 0 else None), bi

for c in (1, -1, 5, 7):
    Qf = make_Q(3, c)
    segs = bad = fails_tot = bits_tot = 0
    worst_base = 0
    for x in range(8, 1 << 14):
        ev = parse(x, c, 40)
        for m in range(1, len(ev) + 1):
            pre = ev[:m]
            n = sum(e[3] for e in pre)
            bits = [Qf(2 * src) for kind, src, tgt, _ in pre if kind != "S" and needs_bit(tgt, c)]
            nf = sum(1 for e in pre if e[0] != "S")
            bits.reverse()
            out, used = decode(pre[-1][2], n, bits, c, Qf)
            segs += 1
            fails_tot += nf
            bits_tot += len(bits)
            if out is None or used != len(bits) or out[::-1] != [x] + [e[2] for e in pre]:
                bad += 1
                worst_base = max(worst_base, min(base(e[2]) for e in pre))
    if c in (1, -1):
        assert bad == 0, (c, bad)
    print(f"D4 decoder for 3x{c:+d} with Q_(3,{c}): {segs} segments, {bad} not recovered; failures {fails_tot}, bits read {bits_tot}" + (f"; every unrecovered segment visits a level of base at most {worst_base}" if bad else ""))

# D5
for g, c in DOMAIN:
    for y in range(1, 100000):
        a = (y - c) % g == 0 and ((y - c) // g) & 1 and (y - c) // g >= 1
        b = y % 2 == 0 and (y // 2 - c) % g == 0 and ((y // 2 - c) // g) & 1 and (y // 2 - c) // g >= 1
        assert not (a and b), (g, c, y)
print("D5 no integer below 10^5 is both g v + c and 2 (g v' + c) with v, v' odd, for every map of the domain: PASS")

def make_random_solution(g, c):
    memo = {}

    def Qr(y):
        if y in memo:
            return memo[y]
        if (y - c) % g == 0 and (y - c) // g >= 1 and ((y - c) // g) & 1:
            r = Qr((y - c) // g)
        elif y % 2 == 0 and (y // 2 - c) % g == 0 and (y // 2 - c) // g >= 1 and ((y // 2 - c) // g) & 1:
            r = Qr(2 * ((y // 2 - c) // g)) ^ 1
        else:
            r = hashlib.sha256(f"VEGA1/05 {g} {c} {y}".encode()).digest()[0] & 1
        memo[y] = r
        return r

    return Qr

for g, c in ((3, 1), (3, 5)):
    Qr = make_random_solution(g, c)
    Qf = make_Q(g, c)
    n_in, f_in, n_out, f_out = orbit_check(g, c, Qr, 0)
    assert f_in == 0 and n_out == 0
    diff = sum(1 for y in range(1, 20000) if Qr(y) != Qf(y)) / 19999
    assert 0.4 <= diff <= 0.6
    print(f"D5 ({g}, {c}): a pseudo-random solution satisfies (8) at all {n_in} indices and differs from Q_({g},{c}) on {diff:.3f} of the integers below 20000: PASS")
print(f"wall time {time.time() - T0:.1f} s")
