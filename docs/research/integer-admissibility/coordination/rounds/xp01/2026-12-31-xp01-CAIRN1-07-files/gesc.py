"""Run N2: independent recomputation of GORGE1's run G (first signed cut or fusion, fair 3x+1 pairs)."""
import time
import numpy as np

GM, ZM = 13, 131072
GI, ZI = 10, 32768
DEN = 2 ** 31
STEPS = 1600
NEG, POS, FUS, EXIT = -1, -2, -3, -4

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
    out = np.where((h == 0) & (z2 == -1), NEG, out)
    out = np.where((h == 0) & (z2 == 1), POS, out)
    out = np.where((h == 0) & (z2 == 0), FUS, out)
    return out


def face(h, z2):
    return np.where(np.abs(h) > GM, 1, np.where(np.abs(z2) > ZM, 2, 0))


t0 = time.time()
codes = [code(*successor(G, Z, np.int64(e))) for e in (0, 1)]
safe = [np.where(c >= 0, c, 0) for c in codes]
events = (NEG, POS, FUS, EXIT)


def val(i, c, W, ev):
    inner = W[safe[i]]
    return np.where(c >= 0, inner, np.where(c == ev, DEN, 0))


W = {ev: np.zeros(G.size, dtype=np.int64) for ev in events}
for layer in range(STEPS - 1):
    W = {ev: (val(0, codes[0], W[ev], ev) + val(1, codes[1], W[ev], ev)) // 2 for ev in events}
print(f"layers done t={time.time() - t0:.0f}s", flush=True)

start = {}
for ev in events:
    s = 0
    for e in (0, 1):
        h, z2 = successor(np.array([0]), np.array([1]), np.int64(e))
        c = code(h, z2)
        s += int(np.where(c >= 0, W[ev][np.where(c >= 0, c, 0)], np.where(c == ev, DEN, 0))[0])
    start[ev] = s // 2
print("start numerators neg,pos,fus,exit:", start[NEG], start[POS], start[FUS], start[EXIT],
      "sum", sum(start.values()), "D", DEN)

inB = (np.abs(G) <= GI) & (np.abs(Z) <= ZI) & ((np.abs(G) == GI) | (2 * np.abs(Z) + 3 ** np.abs(G) > ZI))
den = DEN - W[EXIT][inB]
if np.any(den <= 0):
    raise ValueError("nonpositive denominator on the shell")
price = {}
for ev, others in ((NEG, (POS, FUS)), (FUS, (NEG, POS)), (POS, (NEG, FUS))):
    s_ = W[ev][inB]
    t_ = W[others[0]][inB] + W[others[1]][inB]
    lo = int(np.min((s_ * DEN) // den))
    hi = DEN - int(np.min((t_ * DEN) // den))
    price[ev] = (lo, hi)
    print(f"event {ev}: bin interval {lo} to {hi}")
e0 = start[EXIT]
b_lo = start[NEG] + (e0 * price[NEG][0]) // DEN
b_hi = start[NEG] + (e0 * price[NEG][1] + DEN - 1) // DEN
q_lo = start[FUS] + (e0 * price[FUS][0]) // DEN
q_hi = start[FUS] + (e0 * price[FUS][1] + DEN - 1) // DEN
print("b interval", b_lo, b_hi, "q interval", q_lo, q_hi)
bl, bh, ql, qh = b_lo / DEN, b_hi / DEN, q_lo / DEN, q_hi / DEN
print(f"E in [{bl / (qh * (qh + 2 * bl)):.6f}, {bh / (ql * (ql + 2 * bh)):.6f}]")

# exit mass from the start split by face: rerun the exit array per face
for fc, name in ((1, "gap"), (2, "displacement")):
    cf = [np.where((codes[i] == EXIT) & (face(*successor(G, Z, np.int64(i))) == fc), -9, codes[i]) for i in (0, 1)]
    X = np.zeros(G.size, dtype=np.int64)
    for layer in range(STEPS - 1):
        X = (np.where(cf[0] >= 0, X[safe[0]], np.where(cf[0] == -9, DEN, 0))
             + np.where(cf[1] >= 0, X[safe[1]], np.where(cf[1] == -9, DEN, 0))) // 2
    s = 0
    for e in (0, 1):
        h, z2 = successor(np.array([0]), np.array([1]), np.int64(e))
        c = code(h, z2)
        s += int(np.where(c >= 0, X[np.where(c >= 0, c, 0)], 0)[0])
    print(f"exit by {name}: {s // 2} ({(s // 2) / DEN:.6f})", flush=True)
print(f"total t={time.time() - t0:.0f}s")
