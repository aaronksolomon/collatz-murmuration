"""VEGA1/05 Run 7: the decoder of Run 4 at bases between 2c and 4c. Functions copied unchanged from decoder.py."""

import time

from qlib import T, make_Q

T0 = time.time()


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


def pred_k(z, c):
    """Exponent of the native block ending at z according to the zone test, or 0."""
    Bz = base(z)
    if 4 * z < 6 * Bz + c:
        return 2 if (z - c) % 3 == 0 else 0
    if 2 * z >= 3 * Bz + c:
        return 1 if (z - 2 * c) % 3 == 0 else 0
    return 0


def needs_bit(z, c):
    return bool(z & 1) and (z - 2 * c) % 3 == 0 and 2 * z < 3 * base(z) + c


def decode(z, n, bits, c, Qf):
    out, bi = [z], 0
    while n > 0:
        k = pred_k(z, c)
        if k:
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


for c in (5, 7, 11, 13, 25):
    Qf = make_Q(3, c)
    big = bad_big = 0
    ent = ent_bad = 0
    lost = []
    for x in range(8, 1 << 14):
        ev = parse(x, c, 40)
        for m in range(1, len(ev) + 1):
            pre = ev[:m]
            states = [x] + [e[2] for e in pre]
            n = sum(e[3] for e in pre)
            bits = [Qf(2 * src) for kind, src, tgt, _ in pre if kind != "S" and needs_bit(tgt, c)]
            bits.reverse()
            out, used = decode(states[-1], n, bits, c, Qf)
            ok = out is not None and used == len(bits) and out[::-1] == states
            mb = min(base(s) for s in states)
            if mb >= 2 * c:
                big += 1
                bad_big += not ok
            if not ok:
                lost.append((x, m, mb))
        for kind, src, tgt, _ in ev:
            if kind != "S" and base(src) >= 2 * c and base(tgt) >= 2 * c:
                ent += 1
                k = pred_k(tgt, c)
                if k and block(((1 << k) * tgt - c) // 3, c) == (tgt, k):
                    ent_bad += 1
    print(f"3x+{c}: {big} segments with all bases >= {2 * c}, {bad_big} not recovered; {ent} entries with both bases >= {2 * c}, {ent_bad} with a native predecessor; unrecovered segments (start, events, smallest base): {lost}")
    assert bad_big == 0 and ent_bad == 0
print(f"wall time {time.time() - T0:.1f} s")
