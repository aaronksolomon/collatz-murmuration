"""TIBER1/01 run 4: structure probe of the long orbit of x^6+x^2+x+1 (m = x^2+x+1 over F_2)."""
import random
from collections import Counter


def accel(g: int) -> tuple[int, int]:
    h = g ^ (g << 1) ^ (g << 2) ^ 1
    v = (h & -h).bit_length() - 1
    return h >> v, v


def pmod(a: int, b: int) -> int:
    db = b.bit_length()
    while a.bit_length() >= db:
        a ^= b << (a.bit_length() - db)
    return a


def pdivexact(a: int, b: int) -> int:
    q, db = 0, b.bit_length()
    while a.bit_length() >= db:
        sh = a.bit_length() - db
        q ^= 1 << sh
        a ^= b << sh
    assert a == 0
    return q


def val(f: int, p: int) -> int:
    k = 0
    while f and pmod(f, p) == 0:
        f = pdivexact(f, p)
        k += 1
    return k


def main() -> None:
    f = 0x47
    g, c = f, 0
    freq: Counter[int] = Counter()
    marks = {2**a for a in range(17)} | {3 * 2**a for a in range(15)}
    print("c, total steps n, degree, weight, v_t, v_m")
    n = 0
    while c < 2**16:
        g, v = accel(g)
        c += 1
        n += v
        freq[v] += 1
        if c in marks:
            print(c, n, g.bit_length() - 1, bin(g).count("1"), val(g, 0b11), val(g, 0b111))
    print("v frequencies:", sorted(freq.items()))
    print("mean v:", n / c)

    rng = random.Random(7)
    survivors = []
    tried = 0
    while len(survivors) < 200 and tried < 200000:
        tried += 1
        d = rng.randint(15, 40)
        s = (1 << d) | (rng.getrandbits(d - 1) << 1) | 1
        g, c, ok = s, 0, True
        saved, power, lam = s, 1, 0
        while c < 20000:
            g, v = accel(g)
            c += 1
            if g.bit_length() - 1 < d or g == s:
                ok = False
                break
            lam += 1
            if g == saved:
                ok = False
                break
            if lam == power:
                saved, power, lam = g, power * 2, 0
        if ok:
            survivors.append((s, g.bit_length() - 1))
    print(f"random odd starts of degree 15..40 tried: {tried}; survivors of 20000 odd steps: {len(survivors)}")
    degs = sorted(dg for _, dg in survivors)
    if degs:
        print("degree after 20000 odd steps among survivors: min, median, max =", degs[0], degs[len(degs) // 2], degs[-1])
        print("first survivors:", [hex(s) for s, _ in survivors[:10]])


if __name__ == "__main__":
    main()
