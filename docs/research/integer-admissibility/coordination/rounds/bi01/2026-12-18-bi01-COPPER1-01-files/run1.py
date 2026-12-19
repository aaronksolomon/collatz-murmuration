"""BI01 COPPER1 run 1: exact checks for COPPER1/01. Python 3, integers only, no dependencies."""
import sys
from itertools import product


def digits(n: int, b: int) -> list[int]:
    out = []
    while n:
        n, d = divmod(n, b)
        out.append(d)
    return out


def nz(n: int, b: int) -> int:
    return sum(1 for d in digits(n, b) if d)


def changes(n: int, b: int) -> int:
    d = digits(n, b)
    return sum(1 for i in range(len(d) - 1) if d[i] != d[i + 1])


def window_bound(n: int, rho_num: tuple[int, int], tau: int) -> int:
    """Number of scales j_1=1, j_{t+1}=ceil(j_t/rho) with j_t*tau <= n; rho = log b1/log b given as integers (b1, b)."""
    b1, b = rho_num
    t, j = 0, 1
    while j * tau <= n:
        t += 1
        # smallest j' with floor(j' * rho) >= j, i.e. b1^{j'} >= b^{j}
        jj = j + 1
        while b1 ** jj < b ** j:
            jj += 1
        j = jj
    return t


def part_a(nmax: int) -> None:
    print("A. Lemma 1 over the integers: least nonzero-digit count per doubling range, and the proved bound")
    for a, b, b1 in ((2, 10, 2), (2, 6, 2), (3, 6, 3)):
        viol = 0
        mins = {}
        p = 1
        for n in range(1, nmax + 1):
            p *= a
            s = nz(p, b)
            if s < window_bound(n, (b1, b), 1):
                viol += 1
            k = n.bit_length() - 1
            mins[k] = min(mins.get(k, s), s)
        print(f"  a={a} b={b}: violations={viol}; min over [2^k,2^(k+1)), k=0..: {[mins[k] for k in sorted(mins)]};"
              f" bound at n=2^k: {[window_bound(2 ** k, (b1, b), 1) for k in sorted(mins)]}")


def poly_weights(h: int, nmax: int, g_is_x_plus_1: bool = False):
    """Yield (n, weight) for g^n in base h over F_2, g = x or x+1. Digit i has coefficient bit-planes P[t]."""
    D = h.bit_length() - 1
    hb = [(h >> t) & 1 for t in range(D)]
    P = [0] * D
    P[0] = 1  # the polynomial 1
    for n in range(1, nmax + 1):
        top = P[D - 1]
        Q = [0] * D
        Q[0] = (top << 1) ^ (top if hb[0] else 0)
        for t in range(1, D):
            Q[t] = P[t - 1] ^ (top if hb[t] else 0)
        if g_is_x_plus_1:
            Q = [Q[t] ^ P[t] for t in range(D)]
        P = Q
        occ = 0
        for t in range(D):
            occ |= P[t]
        yield n, bin(occ).count("1")


def pstr(h: int) -> str:
    return "+".join(("x^%d" % i if i > 1 else ("x" if i == 1 else "1")) for i in range(h.bit_length() - 1, -1, -1) if (h >> i) & 1)


def part_b(kmax: int) -> None:
    print("B. F_2[x], multiplier x: least weight of x^n in base h per doubling range [2^k,2^(k+1)), k=0..%d" % kmax)
    nmax = 2 ** (kmax + 1) - 1
    for D in (2, 3, 4, 5):
        for low in range(2 ** D):
            h = (1 << D) | low
            mins, at_pow = {}, {}
            for n, w in poly_weights(h, nmax):
                k = n.bit_length() - 1
                mins[k] = min(mins.get(k, w), w)
                if n == 1 << k:
                    at_pow[k] = w
            print(f"  h={pstr(h)}: min={[mins[k] for k in sorted(mins)]} at2^k={[at_pow[k] for k in sorted(at_pow)]}")
    print("B'. multiplier x+1, selected bases")
    for h in (0b111, 0b1011, 0b1101, 0b10011):
        mins = {}
        for n, w in poly_weights(h, nmax, True):
            k = n.bit_length() - 1
            mins[k] = min(mins.get(k, w), w)
        print(f"  h={pstr(h)}: min={[mins[k] for k in sorted(mins)]}")
    # Lemma 1 in F_2[x]: base x(x+1)
    bad = sum(1 for n, w in poly_weights(0b110, nmax) if w < n.bit_length())
    eq = all(w == n.bit_length() for n, w in poly_weights(0b110, nmax) if n & (n - 1) == 0)
    print(f"  base x^2+x: violations of weight >= floor(log2 n)+1: {bad}; equality at every n=2^k: {eq}")


def part_c(kmax: int) -> None:
    print("C. Gap ancestry in the binary digits of 3^k, 2 <= k <= %d, zero runs [a,b) of length >= 6" % kmax)
    p = 3
    runs = born = persist = bad = 0
    for k in range(2, kmax + 1):
        prev, p = p, p * 3
        bits = bin(p)[2:][::-1]
        i, L = 0, len(bits)
        while i < L:
            if bits[i] == "0":
                j = i
                while j < L and bits[j] == "0":
                    j += 1
                a, b = i, j
                if b - a >= 6:
                    runs += 1
                    r = p % (1 << b)
                    if r % 3 == 0:
                        persist += 1
                        # then 3^(k-1) = r/3 modulo 2^b: zeros on [a, b)
                        if (prev % (1 << b)) != r // 3:
                            bad += 1
                    else:
                        born += 1
                        w = (prev >> (a + 2)) & ((1 << (b - a - 2)) - 1)
                        alt1 = int("01" * (b - a), 2) & ((1 << (b - a - 2)) - 1)
                        alt2 = int("10" * (b - a), 2) & ((1 << (b - a - 2)) - 1)
                        if w not in (alt1, alt2):
                            bad += 1
                i = j
            else:
                i += 1
    print(f"  runs={runs} born_from_alternation={born} continued_from_row_above={persist} failures={bad}")


def part_d(nbits: int) -> None:
    print("D. Join identities of GCR1/01 section 3.2, every odd start n < 2^%d with n = 2^r a - 1" % nbits)
    bad = cnt = 0
    for n in range(1, 1 << nbits, 2):
        r = ((n + 1) & -(n + 1)).bit_length() - 1
        a = (n + 1) >> r
        U = 3 ** r * a
        m = U - 1
        e = (m & -m).bit_length() - 1
        n2 = m >> e
        r2 = ((n2 + 1) & -(n2 + 1)).bit_length() - 1
        a2 = (n2 + 1) >> r2
        cnt += 1
        ok = U == 1 + (1 << e) * ((1 << r2) * a2 - 1)
        ok &= nz(U, 3) + nz(U, 2) == nz(a, 3) + 1 + r2 + nz(a2 - 1, 2)
        ok &= changes(U, 3) + changes(U, 2) == changes(a, 3) + changes(a2 - 1, 2) + (a % 3 != 0) + (a2 > 1) + 2 * (e > 1)
        ok &= changes(U, 2) == changes(n2, 2) + 2 * (e > 1)
        bad += not ok
    print(f"  joins={cnt} failures={bad}")


def part_e(kmax: int) -> None:
    print("E. Small cases: k <= %d with s_2(3^k) <= 3; k with s_3(2^k) <= 2; and v_2(3^k-1)" % kmax)
    p3, p2 = 1, 1
    l3, l2, badv = [], [], 0
    for k in range(1, kmax + 1):
        p3 *= 3
        p2 *= 2
        if nz(p3, 2) <= 3:
            l3.append((k, nz(p3, 2)))
        if nz(p2, 3) <= 2:
            l2.append((k, nz(p2, 3)))
        v = ((p3 - 1) & -(p3 - 1)).bit_length() - 1
        vk = (k & -k).bit_length() - 1
        badv += v != (1 if k % 2 else vk + 2)
    print(f"  s_2(3^k)<=3: {l3}; s_3(2^k)<=2: {l2}; valuation formula failures: {badv}")


if __name__ == "__main__":
    part_a(2047)
    part_b(13)
    part_c(1500)
    part_d(17)
    part_e(3000)
