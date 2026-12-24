import numpy as np

def census(hbits: int, M: int, N: int):
    d = hbits.bit_length() - 1
    hlow = np.array([(hbits >> i) & 1 for i in range(d)], dtype=np.int64)
    L = N // d + 4
    C = np.zeros((L, d), dtype=np.int64)
    C[0, 0] = 1
    tot = np.zeros(N, dtype=np.int64)
    up = np.zeros(N, dtype=np.int64)
    for n in range(1, N):
        a = C[:, d - 1].copy()
        C[:, 1:] = C[:, :-1]
        C[:, 0] = 0
        C -= a[:, None] * hlow
        C[1:, 0] += a[:-1]
        C %= M
        nz = C.any(axis=1)
        tot[n] = nz.sum()
        up[n] = ((C >> 1) & 1).any(axis=1).sum()
    return d, tot, up

N = 1 << 12
print("# columns: k | least count on [2^k,2^(k+1)) | count at 2^k | mean count/places | least upper-layer count")
for D in range(2, 6):
    for low in range(1 << D):
        hb = (1 << D) | low
        hs = "".join(str((hb >> i) & 1) for i in range(D, -1, -1))
        for M in (2, 4):
            d, tot, up = census(hb, M, N)
            rows = []
            for k in range(12):
                lo, hi = 1 << k, 1 << (k + 1)
                if lo >= N:
                    break
                hi = min(hi, N)
                ns = np.arange(lo, hi)
                places = np.ceil((ns + 1) / d)
                rows.append((k, int(tot[lo:hi].min()), int(tot[lo]), round(float((tot[lo:hi] / places).mean()), 3), int(up[lo:hi].min())))
            print(f"h={hs} M={M} least=", [r[1] for r in rows], " at2k=", [r[2] for r in rows],
                  " density=", [r[3] for r in rows], " upperleast=", [r[4] for r in rows] if M == 4 else "")
