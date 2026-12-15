"""Run A: orbit of b in the h coordinate; statistics; reduction modulo alpha_0 m^i F_2[x^4]."""
import sys

from f2 import A0, B, M, components, deg, divmod2, from_components, mul, power, show, step_f, step_h, to_h

N = int(sys.argv[1])


def reduce_mod(h: int, alpha: int) -> tuple[int, int]:
    """Least-degree representative of h + alpha F_2[x^4]: divide in the component where alpha has top degree."""
    ac = components(alpha)
    j = max(range(4), key=lambda k: (4 * deg(ac[k]) + k) if ac[k] else -1)
    hc = components(h)
    q, _ = divmod2(hc[j], ac[j])
    r = h ^ mul(alpha, from_components([q, 0, 0, 0]))
    return r, q


f = B
h = to_h(B)
assert h == to_h(f)
odd = 0
run_even = 0
max_even = 0
alphas = [mul(A0, power(M, i)) for i in range(4)]
seen: dict[tuple[int, int, int], int] = {}
for n in range(N + 1):
    if n % 4 == 0 and n <= 200:
        best = min(((deg(reduce_mod(h, a)[0]), i) for i, a in enumerate(alphas)))
        r, q = reduce_mod(h, alphas[best[1]])
        print(n, "deg h", deg(h), "| i", best[1], "| residue", show(r) if deg(r) < 40 else f"deg {deg(r)}")
    if n % 1000 == 0:
        print("step", n, "deg f", deg(f), "odd", odd, "max even run", max_even)
    for i, a in enumerate(alphas):
        r, _ = reduce_mod(h, a)
        if deg(r) < 16:
            key = (n % 4, i, r)
            seen[key] = seen.get(key, 0) + 1
    f2, p = step_f(f)
    h2, p2 = step_h(h)
    assert p == p2 and h2 == to_h(f2)
    odd += p
    run_even = 0 if p else run_even + 1
    max_even = max(max_even, run_even)
    f, h = f2, h2
print("small residues (phase, i, residue): count")
for key, c in sorted(seen.items(), key=lambda kv: -kv[1])[:40]:
    print(key[0], key[1], show(key[2]), c)
