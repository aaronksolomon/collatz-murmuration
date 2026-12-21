"""VEGA1/05 Run 4: Proposition 5 for 3x + c with the cut placed in the gap; letters of Q_{g,c} on cycles."""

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


for c in (1, 5, 7, 11, 13, 25):
    Qf = make_Q(3, c)
    big = bad_big = small = bad_small = fails = nbits = 0
    ent = ent_bad = 0
    for x in range(8, 1 << 14):
        ev = parse(x, c, 40)
        for m in range(1, len(ev) + 1):
            pre = ev[:m]
            states = [x] + [e[2] for e in pre]
            n = sum(e[3] for e in pre)
            bits = [Qf(2 * src) for kind, src, tgt, _ in pre if kind != "S" and needs_bit(tgt, c)]
            nf = sum(1 for e in pre if e[0] != "S")
            assert len(bits) <= nf
            bits.reverse()
            out, used = decode(states[-1], n, bits, c, Qf)
            ok = out is not None and used == len(bits) and out[::-1] == states
            if min(base(s) for s in states) >= 4 * c:
                big += 1
                bad_big += not ok
                fails += nf
                nbits += len(bits)
            else:
                small += 1
                bad_small += not ok
        for kind, src, tgt, _ in ev:
            if kind != "S" and base(src) >= 4 * c and base(tgt) >= 4 * c:
                ent += 1
                k = pred_k(tgt, c)
                if k:
                    y = ((1 << k) * tgt - c) // 3
                    if block(y, c) == (tgt, k):
                        ent_bad += 1
    assert bad_big == 0 and ent_bad == 0, (c, bad_big, ent_bad)
    print(f"E1 3x+{c}: {big} segments with all bases >= {4 * c}: all recovered; failures {fails}, bits {nbits}. Segments visiting a smaller base: {small}, of which {bad_small} not recovered")
    print(f"E2 3x+{c}: {ent} entries with both bases >= {4 * c}: none has a native predecessor")


def cycles(g, c, starts, cap=10**30):
    found = {}
    for x0 in starts:
        x = x0
        seen = {}
        i = 0
        while x not in seen and 0 < x < cap and i < 5000:
            seen[x] = i
            x = T(x, g, c)
            i += 1
        if x in seen:
            cyc = [y for y, j in sorted(seen.items(), key=lambda t: t[1]) if j >= seen[x]]
            m = min(cyc)
            if m not in found:
                k = cyc.index(m)
                found[m] = cyc[k:] + cyc[:k]
    return found


for g, c, starts in ((3, 1, [1, 27]), (3, -1, [1, 5, 17]), (3, 5, range(1, 20000)), (5, 1, [1, 13, 17])):
    Qf = make_Q(g, c)
    for m, cyc in sorted(cycles(g, c, starts).items()):
        word = "".join(str(Qf(y)) for y in cyc)
        tau = max(0, -c)
        par = "".join(str(y & 1) for y in cyc)
        ok = all((cyc[i] & 1) == Qf(4 * cyc[(i + 1) % len(cyc)]) ^ Qf(cyc[i - 1]) for i in range(len(cyc)))
        print(f"E3 ({g}, {c}) cycle through {m}, length {len(cyc)}: parity word {par}, Q word {word}, nonzero letters {word.count('1')}, rule (8) around the cycle: {ok}")
print(f"wall time {time.time() - T0:.1f} s")
