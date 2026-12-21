import numpy as np
from digitsub import matrices, start_vector, apply, pdivmod

h = 0b11000
Ms = [np.array(M, dtype=np.int64) for M in matrices(h)]
level = np.array([start_vector(h)], dtype=np.int64)
print("(a),(b) x^4+x^3: k, least count, floor(k^2/4)+1, count at 2^k, minimising n (binary, up to 4)")
ok = True
at = []
for k in range(0, 21):
    w = level.sum(axis=1)
    m = int(w.min())
    idx = np.nonzero(w == m)[0][:4]
    ok &= m == k * k // 4 + 1
    at.append(int(w[0]))
    print(f"  {k:2d} {m:4d} {k * k // 4 + 1:4d} {int(w[0]):5d} {[bin((1 << k) + int(i))[2:] for i in idx]}")
    if k < 20:
        nxt = np.empty((2 * level.shape[0], level.shape[1]), dtype=np.int64)
        nxt[0::2] = level @ Ms[0].T
        nxt[1::2] = level @ Ms[1].T
        level = nxt
print("  agreement with floor(k^2/4)+1 for all k <= 20:", ok)
d1 = [at[i + 1] - at[i] for i in range(len(at) - 1)]
d2 = [d1[i + 1] - d1[i] for i in range(len(d1) - 1)]
print("  count at 2^k:", at)
print("  first differences:", d1)
print("  second differences:", d2)

h2 = 0b11110
M2 = matrices(h2)
bad = 0
v = start_vector(h2)
for j in range(0, 41):
    bad += sum(v) != j + 1
    v = apply(M2[1], apply(M2[0], v))  # n -> 4n + 1: append the bits 0 then 1
print("(c) x^4+x^3+x^2+x: counts at n=(4^(j+1)-1)/3, j<=40, disagreements with j+1:", bad)
bad = 0
for j in range(0, 7):
    n = (4 ** (j + 1) - 1) // 3
    a = 1 << n
    digs = []
    while a:
        a, r = pdivmod(a, h2)
        digs.append(r)
    want = {0: 0b10}
    for i in range(1, j + 1):
        want[(4 ** i - 1) // 3] = 0b11
    got = {i: d for i, d in enumerate(digs) if d}
    bad += got != want
print("    digit formula x + (x+1) * sum h^((4^i-1)/3), j<=6, disagreements:", bad)
