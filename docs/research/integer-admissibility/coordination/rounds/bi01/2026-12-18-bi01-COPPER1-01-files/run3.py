"""BI01 COPPER1 run 3: machine checks of Lemma C on [a+1,b), balanced periods, Proposition F, and the second bottom window."""


def changes2(n: int) -> int:
    s = bin(n)[2:]
    return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def part_a(kmax: int) -> None:
    p = 3
    tot = inh = born = bad = 0
    for k in range(2, kmax + 1):
        prev, p = p, p * 3
        bits = bin(p)[2:][::-1]
        L = len(bits)
        i = 0
        while i < L:
            j = i
            while j < L and bits[j] == bits[i]:
                j += 1
            a, b = i, j
            if b - a >= 6 and a >= 3 and b < L:
                tot += 1
                low = p % (1 << b)
                r = low if bits[i] == "0" else (1 << b) - low
                if r % 3 == 0:
                    inh += 1
                    w = (prev >> (a - 1)) & ((1 << (b - a + 1)) - 1)
                    want = 0 if bits[i] == "0" else (1 << (b - a + 1)) - 1
                    bad += w != want
                else:
                    born += 1
                    w = bin((prev >> (a + 1)) & ((1 << (b - a - 1)) - 1))[2:].zfill(b - a - 1)
                    bad += any(w[t] == w[t + 1] for t in range(len(w) - 1))
            i = j
    print(f"(a) runs={tot} inherited={inh} born_from_alternation={born} failures={bad}")


def part_b(cmax: int) -> None:
    bad = cnt = 0
    for c in range(1, cmax + 1):
        P = 2 * 3 ** (c - 1)
        for s in range(1, 3 ** c):
            if s % 3:
                cnt += 1
                block = s * ((1 << P) - 1) // 3 ** c
                bad += (s * ((1 << P) - 1)) % 3 ** c != 0 or bin(block).count("1") != P // 2
    print(f"(b) fractions={cnt} failures={bad}")


def part_c(nbits: int) -> None:
    bad = cnt = sel = 0
    worst = -10 ** 9
    worst_n = 0
    for n1 in range(1, 1 << nbits, 2):
        r1 = v2(n1 + 1)
        a1 = (n1 + 1) >> r1
        U = 3 ** r1 * a1
        e1 = v2(U - 1)
        n2 = (U - 1) >> e1
        r2 = v2(n2 + 1)
        mod = 1 << (e1 + r2)
        cnt += 1
        bad += (a1 * pow(3, r1, mod) - (1 - (1 << e1))) % mod != 0
        if r1 == 1 and e1 % 2 == 1:
            sel += 1
            d = r2 - changes2(n1)
            if d > worst:
                worst, worst_n = d, n1
    print(f"(c) valleys={cnt} congruence_failures={bad}; r'=1 and e' odd: {sel} cases, max of r''-D_2(n') = {worst} at n'={worst_n}")


def part_d() -> None:
    N = 40
    lam = ((pow(3, 1 << N, 1 << (2 * N + 3)) - 1) >> (N + 2)) % (1 << (N + 1))
    bad = cnt = 0
    for v in range(1, 13):
        for j in range(1, 200, 2):
            k = j << v
            p = pow(3, k, 1 << (2 * v + 3))
            cnt += 1
            bad += (p - 1) % (1 << (v + 2)) != 0 or ((p - 1) >> (v + 2)) != (j * lam) % (1 << (v + 1))
    print(f"(d) lambda mod 2^16 = {lam % (1 << 16)}; exponents={cnt} failures={bad}")


if __name__ == "__main__":
    part_a(1500)
    part_b(6)
    part_c(20)
    part_d()
