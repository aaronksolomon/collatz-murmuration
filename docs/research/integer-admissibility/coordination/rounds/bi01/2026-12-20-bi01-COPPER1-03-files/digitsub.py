"""BI01 COPPER1: digit substitutions for powers of x in a polynomial base h over F_2.

A polynomial over F_2 is a Python int (bit i = coefficient of x^i).  A digit is a nonzero int below 2^D, D = deg h.
sigma_b(c) = base-h digits (place 0, place 1) of x^b * c^2, b in {0,1}.  Since deg(x^b c^2) <= 2D-1 there are two places.
"""
from fractions import Fraction


def clsq(c: int) -> int:
    r, i = 0, 0
    while c:
        if c & 1:
            r |= 1 << (2 * i)
        c >>= 1
        i += 1
    return r


def pdivmod(a: int, h: int) -> tuple[int, int]:
    D = h.bit_length() - 1
    q = 0
    while a.bit_length() - 1 >= D:
        s = a.bit_length() - 1 - D
        q |= 1 << s
        a ^= h << s
    return q, a


def substitution(h: int) -> list[dict[int, tuple[int, int]]]:
    D = h.bit_length() - 1
    out = []
    for b in (0, 1):
        m = {}
        for c in range(1, 1 << D):
            q, r = pdivmod(clsq(c) << b, h)
            if q >> D:
                raise ValueError("more than two places")
            m[c] = (r, q)
        out.append(m)
    return out


def matrices(h: int) -> list[list[list[int]]]:
    """M_b[d][c] = number of times the digit d+1 occurs in sigma_b(c+1)."""
    D = h.bit_length() - 1
    N = (1 << D) - 1
    sub = substitution(h)
    Ms = []
    for b in (0, 1):
        M = [[0] * N for _ in range(N)]
        for c, (r, q) in sub[b].items():
            for d in (r, q):
                if d:
                    M[d - 1][c - 1] += 1
        Ms.append(M)
    return Ms


def apply(M: list[list[int]], v: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(M[i][j] * v[j] for j in range(len(v)) if v[j]) for i in range(len(v)))


def start_vector(h: int) -> tuple[int, ...]:
    D = h.bit_length() - 1
    v = [0] * ((1 << D) - 1)
    v[2 - 1] = 1  # the digit x, valid for D >= 2
    return tuple(v)


def weight_by_matrices(h: int, n: int) -> int:
    Ms = matrices(h)
    v = start_vector(h)
    for ch in bin(n)[3:]:
        v = apply(Ms[int(ch)], v)
    return sum(v)


def direct_weights(h: int, nmax: int):
    """Independent route: multiply by x digit-wise (run 1 of wave 1)."""
    D = h.bit_length() - 1
    hb = [(h >> t) & 1 for t in range(D)]
    P = [0] * D
    P[0] = 1
    for n in range(1, nmax + 1):
        top = P[D - 1]
        Q = [0] * D
        Q[0] = (top << 1) ^ (top if hb[0] else 0)
        for t in range(1, D):
            Q[t] = P[t - 1] ^ (top if hb[t] else 0)
        P = Q
        occ = 0
        for t in range(D):
            occ |= P[t]
        yield n, bin(occ).count("1")


def pstr(h: int) -> str:
    return "+".join(("x^%d" % i if i > 1 else ("x" if i == 1 else "1")) for i in range(h.bit_length() - 1, -1, -1) if (h >> i) & 1)


def certificate(h: int, p: int, q: int, max_nodes: int = 20000):
    """Search for a finite set of nodes (v, L), v a reachable count vector after L digits, such that for every node and
    every b the image M_b v, at level L+1, dominates some node after normalisation by (p/q)^level.
    Returns (nodes, edges) or None.  edges[(i, b)] = index of the node dominated by the image of node i under b."""
    Ms = matrices(h)
    nodes = [(start_vector(h), 0)]
    edges = {}
    i = 0
    while i < len(nodes):
        v, L = nodes[i]
        for b in (0, 1):
            w = apply(Ms[b], v)
            tgt = None
            for j, (u, Lu) in enumerate(nodes):
                # w / (p/q)^(L+1) >= u / (p/q)^Lu  <=>  w * q^(L+1) * p^Lu >= u * p^(L+1) * q^Lu
                a = q ** (L + 1) * p ** Lu
                c = p ** (L + 1) * q ** Lu
                if all(w[t] * a >= u[t] * c for t in range(len(w))):
                    tgt = j
                    break
            if tgt is None:
                nodes.append((w, L + 1))
                tgt = len(nodes) - 1
                if len(nodes) > max_nodes:
                    return None
            edges[(i, b)] = tgt
        i += 1
    return nodes, edges


def verify_certificate(h: int, p: int, q: int, nodes, edges) -> Fraction:
    """Independent exact check of a certificate; returns the constant c with weight >= c * (p/q)^L."""
    Ms = matrices(h)
    lam = Fraction(p, q)
    assert nodes[0] == (start_vector(h), 0)
    for i, (v, L) in enumerate(nodes):
        for b in (0, 1):
            w = apply(Ms[b], v)
            u, Lu = nodes[edges[(i, b)]]
            for t in range(len(w)):
                assert Fraction(w[t]) / lam ** (L + 1) >= Fraction(u[t]) / lam ** Lu
    return min(Fraction(sum(v)) / lam ** L for v, L in nodes)
