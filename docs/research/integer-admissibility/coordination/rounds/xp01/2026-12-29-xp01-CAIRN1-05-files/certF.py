"""Run M6: independent recomputation of GORGE1's certificate F (fm01 GORGE1/05 21:44)."""
import numpy as np

GM, ZM = 10, 32768
GI, ZI = 8, 8192
DEN = 20 * 2 ** 40
CEX = 11 * 2 ** 40
LAYERS = 1200
TARGET, FUSE, EXIT = -1, -2, -3

gs = np.arange(-GM, GM + 1, dtype=np.int64)
zs = np.arange(-ZM, ZM + 1, dtype=np.int64)
G, Z = np.meshgrid(gs, zs, indexing="ij")
G = G.ravel()
Z = Z.ravel()
NZ = 2 * ZM + 1


def successor(g, z, e):
    f = (e + z) & 1
    g2 = g + f - e
    gp = np.maximum(g, 0)
    gn = np.maximum(-g, 0)
    dh = np.maximum(e - gp, f - gn)
    t = (3 ** dh) * z + (3 ** np.maximum(-g2, 0)) * f - (3 ** np.maximum(g2, 0)) * e
    assert np.all(t % 2 == 0)
    return g2, t // 2


def code(g2, z2):
    out = np.where((np.abs(g2) > GM) | (np.abs(z2) > ZM), EXIT,
                   (g2 + GM) * NZ + (z2 + ZM))
    out = np.where((g2 == 0) & (z2 == -1), TARGET, out)
    out = np.where((g2 == 0) & (z2 == 0), FUSE, out)
    return out


codes = [code(*successor(G, Z, np.int64(e))) for e in (0, 1)]


def val(c, W):
    safe = np.where(c >= 0, c, 0)
    return np.where(c >= 0, W[safe], np.where(c == TARGET, DEN, np.where(c == EXIT, CEX, 0)))


W = np.zeros(G.size, dtype=np.int64)
for _ in range(LAYERS):
    W = (val(codes[0], W) + val(codes[1], W)) // 2

inB = (np.abs(G) <= GI) & (np.abs(Z) <= ZI) & ((np.abs(G) == GI) | (2 * np.abs(Z) + 3 ** np.abs(G) > ZI))
print("min_B W numerator", int(W[inB].min()), "cD", CEX, "states in B", int(inB.sum()))
for z0 in (1, -1):
    s = 0
    for e in (0, 1):
        g2, z2 = successor(np.array([0]), np.array([z0]), np.int64(e))
        s += int(val(code(g2, z2), W)[0])
    print(f"start (0,{z0:+d}) numerator", s // 2, "share", (s // 2) / DEN)
