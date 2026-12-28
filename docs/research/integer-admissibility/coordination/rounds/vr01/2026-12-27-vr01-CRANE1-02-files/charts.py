"""The primary chart panel of GORGE1/01 section 3.1 (VR01 CRANE1, wave 2, item 15).

Written from GORGE1/01 sections 1, 2.1, 2.3 and 3 only; the author's code and C.csv were not read
before this run.  Over F_p (p = 2, 3), M a positive-degree multiplier with M(0) != 0 (masks in
base p, constant at units).  Conjugated map (section 3): for h with b = h(0),
H(h) = b + M^[b != -M0] * sigma(h), sigma(h) = (h - b)/x.  A chart (K = 1, q = p, 0 <= j < p)
has states (j, beta) for h = M^j A^q + beta.  From a state and a digit a of A(0) in F_p: run H
q times on c = beta + M^j a, counting u steps with b != -M0; write j + u = j' + q e, 0 <= j' < q;
split H^q(c) = beta' + M^j' B^q by the normal representative (remove, descending in i, the
coefficient at position deg(M^j') + i q with multiples of M^j' x^(iq)); the edge goes to
(j', beta').  Root (j, 0).  A chart is closed if breadth-first search ends with at most CAP states.

  python3 charts.py CAP     (first replays the two hand tables of section 1, then the panel)
"""

import sys
from collections import deque


def trim(a: list[int]) -> list[int]:
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)])


def mul(a, b, p):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                r[i + k] = (r[i + k] + x * y) % p
    return trim(r)


def scal(a, c, p):
    return trim([(x * c) % p for x in a])


def from_mask(mask: int, p: int) -> list[int]:
    a = []
    while mask:
        a.append(mask % p)
        mask //= p
    return a


def to_mask(a, p) -> int:
    return sum(x * p**i for i, x in enumerate(a))


def H(h, M, p):
    b = h[0] if h else 0
    s = h[1:]  # sigma(h) = (h - b)/x
    m0 = M[0]
    if b != (-m0) % p:
        return add([b] if b else [], mul(M, s, p), p), True
    return add([b] if b else [], s, p), False


def normal(g, Mj, q, p):
    """Split g = beta + Mj * B(x^q); return beta (normal representative)."""
    g = list(g)
    d0 = len(Mj) - 1
    lead_inv = pow(Mj[-1], p - 2, p)
    i = (len(g) - 1 - d0) // q if len(g) - 1 >= d0 else -1
    while i >= 0:
        pos = d0 + i * q
        if pos < len(g) and g[pos]:
            c = (g[pos] * lead_inv) % p
            shifted = [0] * (i * q) + Mj
            g = add(g, scal(shifted, (-c) % p, p), p)
        i -= 1
    return tuple(g)


def chart(mask: int, p: int, j0: int, cap: int, q: int = 0, K: list[int] | None = None, show: bool = False):
    M = from_mask(mask, p)
    q = q or p
    K = K or [1]
    Mpow = [K]
    for _ in range(q):
        Mpow.append(mul(Mpow[-1], M, p))
    root = (j0, ())
    seen = {root}
    todo = deque([root])
    while todo:
        j, beta = todo.popleft()
        for a in range(p):
            c = add(list(beta), scal(Mpow[j], a, p), p)
            u = 0
            for _ in range(q):
                c, mult = H(c, M, p)
                u += mult
            jj = (j + u) % q
            st = (jj, normal(c, Mpow[jj], q, p))
            if show:
                print(f"  ({j},{to_mask(beta, p)}) digit {a}: u={u} -> ({jj},{to_mask(st[1], p)})")
            if st not in seen:
                seen.add(st)
                if len(seen) > cap:
                    return False, len(seen)
                todo.append(st)
    return True, len(seen)


def main() -> None:
    cap = int(sys.argv[1])
    print("hand check, GORGE1/01 section 1, M = m (mask 7), q = 4, K = 1, root (1, 0):")
    print(" ", chart(7, 2, 1, cap, q=4, show=True))
    print("hand check, M = t^2 (mask 5), q = 2, K = t, root (0, 0):")
    print(" ", chart(5, 2, 0, cap, q=2, K=[1, 1], show=True))
    panel = []
    for mask in range(2, 16):  # binary, degree 1..3, constant term 1
        if mask % 2 == 1:
            panel.append((2, mask))
    for mask in range(3, 27):  # ternary, degree 1..2, constant term nonzero
        if mask % 3 != 0:
            panel.append((3, mask))
    closed, open_ = [], []
    for p, mask in panel:
        for j in range(p):
            ok, n = chart(mask, p, j, cap)
            (closed if ok else open_).append((p, mask, j, n))
    print(f"charts {len(closed) + len(open_)}; closed by {cap}: {len(closed)}; overflowed: {len(open_)}")
    print("closed:", [(p, m, j, n) for p, m, j, n in closed])
    print("overflowed:", [(p, m, j) for p, m, j, _ in open_])


if __name__ == "__main__":
    main()
