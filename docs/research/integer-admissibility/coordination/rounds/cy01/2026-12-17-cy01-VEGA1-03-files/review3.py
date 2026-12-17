"""Independent exact checks of the later sections of RIGEL1/02 (CY01), for VEGA1/03 section 3."""

import random
import time

random.seed(20261221)
T0 = time.time()


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def trits(x):
    out = []
    while x:
        x, r = divmod(x, 3)
        out.append(r)
    return out


def gf2_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def gf2_divmod(a, b):
    q = 0
    db = b.bit_length()
    while a.bit_length() >= db:
        s = a.bit_length() - db
        q |= 1 << s
        a ^= b << s
    return q, a


def fourth(a):
    r = 0
    i = 0
    while a:
        if a & 1:
            r |= 1 << (4 * i)
        a >>= 1
        i += 1
    return r


def encode_s0(A):
    num = gf2_mul(0b100011, fourth(A)) ^ 1  # (x^5 + x + 1) A^4 + 1
    q, rem = gf2_divmod(num, 0b101)
    assert rem == 0
    return q


def x1():
    for v in range(1, 10**6):
        if v % 4 in (1, 2):
            assert T(T(v)) == v - v // 4
    for v in range(10**5):
        L = v.bit_length() + 3
        b = lambda j: (v >> j) & 1  # noqa: E731
        bor = 0
        out = 0
        for j in range(L):
            out |= (b(j) ^ b(j + 2) ^ bor) << j
            bor = 1 if b(j) < b(j + 2) + bor else 0
        assert out == v - v // 4, v
    sq = [97, 101, 105, 109]
    assert sq[0] ^ sq[1] ^ sq[2] ^ sq[3] == 0 and all(s % 4 == 1 for s in sq)
    o = [T(T(s)) for s in sq]
    assert o == [73, 76, 79, 82] and o[0] ^ o[1] ^ o[2] ^ o[3] == 24
    sq = [33, 35, 37, 39]
    o = [T(s) for s in sq]
    assert sq[0] ^ sq[1] ^ sq[2] ^ sq[3] == 0 and o == [50, 53, 56, 59] and o[0] ^ o[1] ^ o[2] ^ o[3] == 4
    img = sorted(v - v // 4 for v in range(1, 10**5) if v % 4 in (1, 2))
    assert img == [w for w in range(1, img[-1] + 1) if w % 3]
    assert (3 * 5 + 1) // 4 == (3 * 6 + 1) // 4 == 4 and T(T(5)) == 4 and T(T(6)) == 5
    print("X1 section 5.1 and the pair of section 12: PASS")


def x2():
    A = 0b1101  # 1 + x^2 + x^3
    f = encode_s0(A)
    assert f == 44810
    path = [44810]
    for _ in range(8):
        path.append(T(path[-1]))
    assert path == [44810, 22405, 33608, 16804, 8402, 4201, 6302, 3151, 4727]
    h = gf2_mul(0b101, 4727) ^ 1
    print(f"X2 the example of section 5.2: PASS; degree of the new encoded h = {h.bit_length() - 1}")


def x3():
    tot = 0
    for d in range(1, 14):
        outs = {}
        lens = set()
        for A in range(1 << d, 1 << (d + 1)):
            if not A & 1 or bin(A).count("1") % 2 == 0:
                continue
            v = encode_s0(A)
            lens.add(v.bit_length())
            assert v % 16 == 10, (d, A)
            y = v
            for _ in range(8):
                y = T(y)
            assert y not in outs, (d, A, outs.get(y))
            outs[y] = A
            tot += 1
        if d == 1:
            assert not lens  # the only odd polynomial of degree 1 is 1 + x, with value 0 at 1
            continue
        assert len(lens) == 1 and lens.pop() == 4 + 4 * d
    print(f"X3 Proposition 3 on S_0: PASS, {tot} parameters of degree 1..13")


def Q(v):
    tr = trits(v)
    acc = 0
    x = v
    for j in range(len(tr) - 1):
        if x % 6 == 2:
            acc ^= 1
        x //= 3
    return acc


def carry_parity_and_bottom(x):
    tr = trits(x)
    M = len(tr)
    C = 0
    p = 1
    bottom_carry = False
    for j, d in enumerate(tr):
        if d == 1 and j < M - 1:
            if 2 * (x % p) < p:
                C += 1
                if j == 0:
                    bottom_carry = True
        p *= 3
    return C & 1, bottom_carry


def x4_x6():
    for v in range(3, 10**5):
        assert Q(v) == Q(v // 3) ^ (1 if v % 6 == 2 else 0), v
    cols = blocks = 0
    for _ in range(1000):
        x0 = random.getrandbits(63) | (1 << 63)
        L0 = x0.bit_length()
        xs = [x0]
        for _ in range(L0 + 302):
            xs.append(T(xs[-1]))
        for t in range(L0, L0 + 300):
            if min(xs[t], xs[t + 1], xs[t + 2]) <= 2:
                break
            c_next, _ = carry_parity_and_bottom(xs[t + 1])
            assert c_next == Q(xs[t]), (x0, t)
            cols += 1
            if xs[t] & 1 and not xs[t + 1] & 1:
                _, bc = carry_parity_and_bottom(xs[t + 2])
                assert bc and xs[t + 1] % 3 == 2 and xs[t + 2] % 3 == 1
                blocks += 1
    print(f"X4 (35): PASS on {cols} columns; X6 the block 10 writes a carry-origin one in the last place: PASS on {blocks} blocks")


def x5():
    P = 0x2D20
    for d in (1, 2, 3):
        ks = [3 + 5 * i for i in range(d + 1)]
        def member(bits):  # bits: list of (s_i, t_i)
            B = 1 << ks[d]
            for i, (s, t) in enumerate(bits):
                B ^= (s << ks[i]) ^ (t << (ks[i] + 1))
            A = 1 ^ gf2_mul(0b11, B)
            assert A & 1 and bin(A).count("1") % 2 == 1 and A.bit_length() - 1 == 4 + 5 * d
            v = encode_s0(A)
            assert v % 256 == 10
            D = v >> 8
            y = v
            for _ in range(8):
                y = T(y)
            assert y == 2 + 27 * D
            return y
        outs = {}
        for code in range(1 << (2 * d)):
            bits = [((code >> (2 * i)) & 1, (code >> (2 * i + 1)) & 1) for i in range(d)]
            y = member(bits)
            assert y not in outs
            outs[y] = code
        inv = {c: y for y, c in outs.items()}
        # squares in coordinate directions: defect of (base, +u, +v, +u+v)
        defects = set()
        for base in range(1 << (2 * d)):
            for u in range(2 * d):
                for w in range(u + 1, 2 * d):
                    a, b_, c_, e = base, base ^ (1 << u), base ^ (1 << w), base ^ (1 << u) ^ (1 << w)
                    df = inv[a] ^ inv[b_] ^ inv[c_] ^ inv[e]
                    if u // 2 == w // 2:
                        assert df == P << (4 * ks[u // 2] - 8), (d, u, w)
                    else:
                        assert df == 0
                    defects.add(df)
        # rank of the nonzero defects over F_2
        basis = []
        for df in defects:
            x = df
            for bb in basis:
                x = min(x, x ^ bb)
            if x:
                basis.append(x)
        assert len(basis) == d
        allflip = inv[0] ^ inv[sum(1 << (2 * i) for i in range(d))] ^ inv[sum(1 << (2 * i + 1) for i in range(d))] ^ inv[(1 << (2 * d)) - 1]
        assert bin(allflip).count("1") == 5 * d
    print("X5 Proposition 7: PASS for d = 1, 2, 3 (outputs 2 + 27 D, defects 0x2D20 at the stated shifts, rank d, weight 5d, injective)")


if __name__ == "__main__":
    x1()
    x2()
    x3()
    x4_x6()
    x5()
    print(f"wall time {time.time() - T0:.1f} s")
