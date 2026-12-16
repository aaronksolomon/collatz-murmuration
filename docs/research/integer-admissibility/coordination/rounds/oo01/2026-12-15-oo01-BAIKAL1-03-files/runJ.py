"""Run J: the neutral dynamics is the linear map L = 1 + shift + shift^2 on the parameter."""
import sys

sys.path.insert(0, "../2026-12-14-oo01-BAIKAL1-01-files")
from f2 import M, divmod2, mul, power  # noqa: E402
from runB import closure  # noqa: E402

states, order, edges, closed = closure((1, 0))
idx = {s: i for i, s in enumerate(order)}
EPS = {0: 1, 2: 0, 4: 0}


def G(i: int, A: int) -> tuple[int, int]:
    t, u, e, q = edges[(order[i], A & 1)]
    return idx[t], mul(power(M, e), A >> 1) ^ q


def L(A: int) -> int:
    return A ^ (A >> 1) ^ (A >> 2)


def par(A: int) -> int:
    return bin(A).count("1") & 1


# (1)
bad = n = 0
for i in (0, 2, 4):
    for A in range(1, 1 << 13):
        if i == 0 and A & 1 == 0:
            continue
        j, B = G(*G(i, A))
        n += 1
        at0 = (par(B) ^ par(A)) == (EPS[i] ^ 1)
        if B != L(A) or j not in (0, 2, 4) or (j == 0) != at0:
            bad += 1
print("(1) two-block checks:", n, "failures:", bad)

# (2)
ref = {}
for line in open("h0_c.txt"):
    a, r, b = line.split()
    ref[int(a)] = (int(r), int(b))
bad = 0
for A, (r, b) in ref.items():
    X, k = L(A), 1
    while par(X) != par(A):
        X, k = L(X), k + 1
    if (X, 2 * k) != (r, b):
        bad += 1
print("(2) first returns compared:", len(ref), "failures:", bad)

# (3)
T1 = 0b11
for d in range(2, 21):
    q = 1
    while q <= d:
        q *= 2
    mask = (1 << (d + 1)) - 1
    us, vs = [], []
    mk = 1
    for k in range(1, q):
        mk = mul(mk, M)
        quo, rem = divmod2(mk ^ 1, T1)
        assert rem == 0
        us.append(mk & mask)
        vs.append(quo & mask)
    cnt = 0
    for Q in range((1 << d) | 1, 2 << d, 2):
        ok = True
        for u, v in zip(us, vs):
            if not (bin(Q & v).count("1") & 1) and not (bin(Q & u).count("1") & 1):
                ok = False
                break
        cnt += ok
    print("(3) degree", d, "q", q, "parameters meeting the criterion:", cnt)
