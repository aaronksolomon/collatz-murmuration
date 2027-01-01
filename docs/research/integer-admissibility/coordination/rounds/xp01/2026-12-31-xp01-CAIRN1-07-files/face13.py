"""Run N4: every port on the gap face |g| = 13 of G's outer box exits with certainty."""
import numpy as np

GM, ZM = 13, 131072


def successor(g, z, e):
    f = (e + z) & 1
    h = g + f - e
    k = np.maximum(e - np.maximum(g, 0), f - np.maximum(-g, 0))
    t = (3 ** k) * z + (3 ** np.maximum(-h, 0)) * f - (3 ** np.maximum(h, 0)) * e
    if np.any(t % 2 != 0):
        raise ValueError("odd numerator")
    return h, t // 2


zs = np.arange(-ZM, ZM + 1, dtype=np.int64)
g = np.concatenate([np.full(zs.size, GM), np.full(zs.size, -GM)]).astype(np.int64)
z = np.concatenate([zs, zs])
keep = z != 0
g, z = g[keep], z[keep]
alive_g, alive_z = g, z
longest = 0
absorbed = 0
for step in range(1, 41):
    ng, nz = [], []
    for e in (0, 1):
        h, z2 = successor(alive_g, alive_z, np.int64(e))
        inside = (np.abs(h) <= GM) & (np.abs(z2) <= ZM)
        absorbed += int(np.count_nonzero(inside & (h == 0) & (np.abs(z2) <= 1)))
        ng.append(h[inside])
        nz.append(z2[inside])
    alive_g = np.concatenate(ng)
    alive_z = np.concatenate(nz)
    if alive_g.size:
        longest = step
        if np.any(np.abs(alive_g) != GM):
            print("a surviving path left the gap face at step", step)
    else:
        break
print("excluding z = 0:")
print(f"ports {g.size}; absorbed paths {absorbed}; still inside after 40 steps {alive_g.size}; longest survival {longest} steps")
