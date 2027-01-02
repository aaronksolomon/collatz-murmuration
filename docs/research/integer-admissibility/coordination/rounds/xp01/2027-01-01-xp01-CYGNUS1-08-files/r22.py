import math

import numpy as np

for B in range(4, 14):
    Q = 3**B
    X = np.array([x for x in range(1, Q) if x % 3], dtype=np.int64)
    phi = len(X)
    H = 4 * B
    hits = np.zeros((H + 1, phi), dtype=bool)
    Y = X.copy()
    for t in range(H + 1):
        hits[t] = (4 * Y >= Q) & (4 * Y < 3 * Q)
        Y = (2 * Y) % Q
    d1 = abs(int(hits[0].sum()) / phi - 0.5)
    d2, arg2 = 0.0, None
    for h in range(1, H + 1):
        a, b = hits[0], hits[h]
        for pa in (False, True):
            for pb in (False, True):
                c = int(np.count_nonzero((a == pa) & (b == pb)))
                dev = abs(c / phi - 0.25)
                if dev > d2:
                    d2, arg2 = dev, (h, pa, pb)
    line = f"B={B} phi={phi} Delta1={d1:.3e} Delta2={d2:.3e} at lag,pattern={arg2}"
    if B <= 11:
        d3, arg3 = 0.0, None
        for h1 in range(1, H + 1):
            for h2 in range(h1 + 1, H + 1):
                a, b, c = hits[0], hits[h1], hits[h2]
                for pa in (False, True):
                    ab = a == pa
                    for pb in (False, True):
                        abb = ab & (b == pb)
                        for pc in (False, True):
                            cnt = int(np.count_nonzero(abb & (c == pc)))
                            dev = abs(cnt / phi - 0.125)
                            if dev > d3:
                                d3, arg3 = dev, (h1, h2, pa, pb, pc)
        line += f" Delta3={d3:.3e} at {arg3}"
    line += f"  3^-B={3.0**-B:.3e}"
    print(line, flush=True)
