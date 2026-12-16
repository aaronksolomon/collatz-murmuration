"""ONEGA1/02 run E: neutral paths from the root and the entries that follow them (base 35)."""
from poly import deg, mod, mul

M = 0b111
TABLE = {(0, 0): (0, 1, 0), (0, 1): (1, 1, 2), (1, 0): (0, 0, 0), (1, 1): (2, 0, 0),
         (2, 0): (1, 1, 1), (2, 1): (3, 1, 2), (3, 0): (4, 0, 0), (3, 1): (0, 0, 0),
         (4, 0): (3, 1, 0), (4, 1): (5, 0, 0), (5, 0): (2, 1, 1), (5, 1): (0, 1, 2)}


def block(S, A):
    S2, e, B = TABLE[(S, A & 1)]
    return S2, (mul(M, A >> 1) if e else A >> 1) ^ B


def path_of(A, n):
    """The first n edges of the run of (S_0, A), or None if the loop is used."""
    S, out = 0, []
    for _ in range(n):
        if (S, A & 1) == (0, 0):
            return None
        out.append((S, A & 1))
        S, A = block(S, A)
    return tuple(out)


def count_paths(n):
    cnt = {0: 1}
    for _ in range(n):
        new = {}
        for S, c in cnt.items():
            for a in (0, 1):
                if (S, a) != (0, 0):
                    S2 = TABLE[(S, a)][0]
                    new[S2] = new.get(S2, 0) + c
        cnt = new
    return sum(cnt.values())


ok = True
print("n  neutral paths  ratio to 3^(n/2)  entries found (degree <= n+1)")
for n in range(1, 15):
    byp = {}
    for A in range(1 << n):
        p = path_of(A, n)
        if p is not None:
            ok &= p not in byp
            byp[p] = A
    ok &= len(byp) == count_paths(n)
    found = 0
    for p, A in byp.items():
        hit = False
        for c in range(4):
            A2 = A ^ (c << n)
            if mod(A2, M) == 0 and A2 and deg(A2) <= n + 1 and path_of(A2, n) == p:
                hit = True
        found += hit
    ok &= found == len(byp)
    print(n, len(byp), round(len(byp) / 3 ** (n / 2), 4), found)
print("ALL OK" if ok else "FAILED")
