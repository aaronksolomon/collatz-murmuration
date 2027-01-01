"""Run N3: profile of the port prices for q (fusion before any later signed equal cut) on F's shell."""
import numpy as np

GM, ZM = 10, 32768
GI, ZI = 8, 8192
DEN = 2 ** 40
LAYERS = 1200
TGT, FUS, EXIT = -1, -3, -4

gs = np.arange(-GM, GM + 1, dtype=np.int64)
zs = np.arange(-ZM, ZM + 1, dtype=np.int64)
G, Z = np.meshgrid(gs, zs, indexing="ij")
G = G.ravel()
Z = Z.ravel()
NZ = 2 * ZM + 1


def successor(g, z, e):
    f = (e + z) & 1
    h = g + f - e
    k = np.maximum(e - np.maximum(g, 0), f - np.maximum(-g, 0))
    t = (3 ** k) * z + (3 ** np.maximum(-h, 0)) * f - (3 ** np.maximum(h, 0)) * e
    if np.any(t % 2 != 0):
        raise ValueError("odd numerator")
    return h, t // 2


def code(h, z2):
    out = np.where((np.abs(h) > GM) | (np.abs(z2) > ZM), EXIT, (h + GM) * NZ + (z2 + ZM))
    out = np.where((h == 0) & (np.abs(z2) == 1), TGT, out)
    out = np.where((h == 0) & (z2 == 0), FUS, out)
    return out


codes = [code(*successor(G, Z, np.int64(e))) for e in (0, 1)]
safe = [np.where(c >= 0, c, 0) for c in codes]
pay = np.array([TGT, FUS, EXIT])[:, None]          # rows: sign, fusion, exit


def contrib(i, W):
    c = codes[i][None, :]
    return np.where(c >= 0, W[:, safe[i]], np.where(c == pay, DEN, 0))


W = np.zeros((3, G.size), dtype=np.int64)
for _ in range(LAYERS):
    W = (contrib(0, W) + contrib(1, W)) // 2

start = np.zeros(3, dtype=np.int64)
for e in (0, 1):
    h, z2 = successor(np.array([0]), np.array([1]), np.int64(e))
    c = code(h, z2)[0]
    start += W[:, c] if c >= 0 else (pay[:, 0] == c) * DEN
start //= 2
print("start sign,fusion,exit:", [int(v) for v in start], [round(int(v) / DEN, 6) for v in start])

inB = (np.abs(G) <= GI) & (np.abs(Z) <= ZI) & ((np.abs(G) == GI) | (2 * np.abs(Z) + 3 ** np.abs(G) > ZI))
sg, fu, ex = W[0][inB], W[1][inB], W[2][inB]
den = DEN - ex
if np.any(den <= 0):
    raise ValueError("nonpositive denominator")
lo_f = fu.astype(np.float64) / den.astype(np.float64)
up_f = 1.0 - sg.astype(np.float64) / den.astype(np.float64)
i0, i1 = int(np.argmin(lo_f)), int(np.argmax(up_f))
exact_lo = min(int(fu[i]) * DEN // int(den[i]) for i in np.argsort(lo_f)[:50])
exact_up = DEN - min(int(sg[i]) * DEN // int(den[i]) for i in np.argsort(-up_f)[:50])
print(f"q port interval exact [{exact_lo / DEN:.6f}, {exact_up / DEN:.6f}] numerators {exact_lo} {exact_up}")
print(f"  extremes at (g,z)=({int(G[inB][i0])},{int(Z[inB][i0])}) and ({int(G[inB][i1])},{int(Z[inB][i1])})")
lo, up = lo_f * DEN, up_f * DEN
gB, zB = np.abs(G[inB]), np.abs(Z[inB])
for gg in range(0, GI + 1):
    m = gB == gg
    if m.any():
        i_lo = np.argmin(np.where(m, lo, np.iinfo(np.int64).max))
        i_up = np.argmax(np.where(m, up, -1))
        print(f"|g|={gg}: states {int(m.sum())} min lower {lo[i_lo] / DEN:.6f} at z={int(Z[inB][i_lo])} "
              f"max upper {up[i_up] / DEN:.6f} at z={int(Z[inB][i_up])} exit range [{ex[m].min() / DEN:.4f},{ex[m].max() / DEN:.4f}]")
band = np.ceil(np.log2(1 + zB)).astype(int)
for bb in sorted(set(band.tolist())):
    m = band == bb
    print(f"z band {bb}: states {int(m.sum())} lower [{lo[m].min() / DEN:.6f},{lo[m].max() / DEN:.6f}] "
          f"upper [{up[m].min() / DEN:.6f},{up[m].max() / DEN:.6f}]")
