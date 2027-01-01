import math
import numpy as np

def popcount64(a):
    a = a - ((a >> 1) & 0x5555555555555555)
    a = (a & 0x3333333333333333) + ((a >> 2) & 0x3333333333333333)
    a = (a + (a >> 4)) & 0x0F0F0F0F0F0F0F0F
    return (a * 0x0101010101010101) >> 56

for j in range(8, 25):
    D = math.ceil(0.64 * j)
    M = np.uint64((1 << j) - 1)
    inner = np.uint64((1 << (j - 1)) - 1)
    N = np.arange(1, 1 << j, 2, dtype=np.uint64)
    x = N.copy()
    T = np.zeros(len(N), dtype=np.int64)
    for t in range(D):
        T += popcount64((x ^ (x >> np.uint64(1))) & inner).astype(np.int64)
        x = (x * np.uint64(3)) & M
    cells = D * (j - 1)
    m = T.min()
    arg = N[T == m]
    pm = [int(v) for v in arg[:4]]
    tag = ["1" if v == 1 else ("-1" if v == (1 << j) - 1 else hex(v)) for v in pm]
    print(f"j={j:2d} D={D:2d} cells {cells:4d} mean/cells {T.mean()/cells:.4f} least {m} "
          f"({m/cells:.3f}) at {tag} (count {len(arg)}); T(1)={T[0]} T(-1)={T[-1]}")
