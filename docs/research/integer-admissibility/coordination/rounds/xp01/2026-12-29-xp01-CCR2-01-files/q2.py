"""CCR2/01 run Q2: independent check of GORGE1's certificate F for C58 (3x+1 pair chain)."""
import numpy as np

GO, ZO = 10, 32768          # outer box O
GI, ZI = 8, 8192            # inner box I
D = 20 * 2 ** 40
CD = 11 * 2 ** 40
NZ = 2 * ZO + 1
NS = (2 * GO + 1) * NZ
HIT, FUSE, EXIT = NS, NS + 1, NS + 2


def index(g: np.ndarray, z: np.ndarray) -> np.ndarray:
    return (g + GO) * NZ + (z + ZO)


def successors(g: np.ndarray, z: np.ndarray, e: int) -> np.ndarray:
    u = np.maximum(0, -g)
    v = np.maximum(0, g)
    f = (e + z) & 1
    g2 = g + f - e
    h = np.maximum(u, v)
    h2 = np.maximum(u + e, v + f)
    num = (3 ** (h2 - h)) * z + (3 ** np.maximum(0, -g2)) * f - (3 ** np.maximum(0, g2)) * e
    if np.any(num % 2):
        raise ValueError("odd numerator")
    z2 = num // 2
    out = np.where((np.abs(g2) > GO) | (np.abs(z2) > ZO), EXIT, -1)
    inside = out == -1
    idx = np.where(inside, index(np.clip(g2, -GO, GO), np.clip(z2, -ZO, ZO)), out)
    idx = np.where(inside & (g2 == 0) & (z2 == -1), HIT, idx)
    idx = np.where(inside & (g2 == 0) & (z2 == 0), FUSE, idx)
    return idx


def main() -> None:
    gg, zz = np.meshgrid(np.arange(-GO, GO + 1, dtype=np.int64),
                         np.arange(-ZO, ZO + 1, dtype=np.int64), indexing="ij")
    g = gg.ravel()
    z = zz.ravel()
    n0 = successors(g, z, 0)
    n1 = successors(g, z, 1)
    absorbing = ((g == 0) & (z == -1)) | ((g == 0) & (z == 0))
    ext = np.zeros(NS + 3, dtype=np.int64)
    ext[HIT], ext[FUSE], ext[EXIT] = D, 0, CD
    inI = (np.abs(g) <= GI) & (np.abs(z) <= ZI)
    port = inI & ((np.abs(g) == GI) | (2 * np.abs(z) + 3 ** np.abs(g) > ZI)) & ~absorbing
    start_p = index(np.array([0]), np.array([1]))[0]
    start_m = index(np.array([0]), np.array([-1]))[0]
    W = np.zeros(NS, dtype=np.int64)
    for k in range(1, 1201):
        ext[:NS] = W
        W = (ext[n0] + ext[n1]) // 2
        W[absorbing] = 0          # absorbing states are never entered as states; payoffs sit in HIT/FUSE
        if k in (600, 1000, 1200):
            ext[:NS] = W
            r_low = (ext[n0[start_p]] + ext[n1[start_p]]) // 2
            R_low = (ext[n0[start_m]] + ext[n1[start_m]]) // 2
            minB = int(W[port].min())
            print(f"horizon {k}: minB={minB} cD={CD} minB>cD={minB > CD} "
                  f"r_low={int(r_low)} R_low={int(R_low)} r+R-D={int(r_low + R_low - D)} "
                  f"r~{r_low / D:.9f} R~{R_low / D:.9f} E_low~{(r_low / D) / (1 - R_low / D):.6f} "
                  f"ports={int(port.sum())}")


if __name__ == "__main__":
    main()
