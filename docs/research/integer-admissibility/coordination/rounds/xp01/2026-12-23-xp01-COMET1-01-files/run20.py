"""Run 20 (wave 5, live): least full-period mean weight of f^t G mod x^q over units G, f = 1+x and f = 1+x+x^2.

For q = 2, 4, 8, 16: for every unit G of length q (G(0)=1), compute S(G) = sum over 0 <= t < q of wt(f^t G mod x^q)
(the period divides q for both f, by Frobenius). Report min S, the number of minimizers, whether the minimizers are
exactly the orbit of 1 ({f^m mod x^q}), and min over G of the peak for comparison.
Polynomials over F_2 as Python ints, bit i = coefficient of x^i.
"""


def mul(a, b, q):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1; b >>= 1
    return r & ((1 << q) - 1)


for name, f in (("1+x", 0b11), ("1+x+x^2", 0b111)):
    for a in range(1, 5):
        q = 1 << a
        orbit = set(); g = 1
        for _ in range(q):
            orbit.add(g); g = mul(g, f, q)
        best = None; arg = []; minpeak = None
        for G in range(1, 1 << q, 2):
            S = 0; peak = 0; g = G
            for _ in range(q):
                w = bin(g).count("1"); S += w; peak = max(peak, w); g = mul(g, f, q)
            assert g == G
            if best is None or S < best:
                best, arg = S, [G]
            elif S == best:
                arg.append(G)
            minpeak = peak if minpeak is None else min(minpeak, peak)
        print(f"f={name} q={q}: min S={best} (3^a={3**a}), minimizers={len(arg)}, "
              f"equal to orbit of 1: {set(arg) == orbit} (orbit size {len(orbit)}), min peak={minpeak}", flush=True)
