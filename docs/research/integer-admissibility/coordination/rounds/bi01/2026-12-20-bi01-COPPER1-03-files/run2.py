import numpy as np
from scipy.optimize import linprog
from digitsub import matrices

lam = 1.5213797068045676
M = [np.array(m, dtype=float) for m in matrices(0b1011)]
N = [m / lam for m in M]
# left eigenvector of M_0: digits 1..7 = 1, x, x+1, x^2, x^2+1, x^2+x, x^2+x+1
mu = lam * lam - 1
u = np.array([0, 1, 1, lam, lam, mu, mu])
assert np.allclose(u @ M[0], lam * u)
TOL = 1e-9

def dominated(y, nodes):
    """Is y >= some convex combination of nodes?"""
    Y = np.array(nodes)
    k = len(nodes)
    res = linprog(np.zeros(k), A_ub=Y.T, b_ub=y + TOL, A_eq=np.ones((1, k)), b_eq=[1.0], bounds=[(0, None)] * k, method="highs")
    return res.status == 0, (res.x if res.status == 0 else None)

nodes = [u]
words = [""]
depth = [0]
queue = [0]
closed = True
while queue:
    i = queue.pop(0)
    for b in (0, 1):
        y = nodes[i] @ N[b]
        ok, t = dominated(y, nodes)
        if not ok:
            nodes.append(y)
            words.append(words[i] + str(b))
            depth.append(depth[i] + 1)
            queue.append(len(nodes) - 1)
            if len(nodes) > 400 or depth[-1] > 40:
                closed = False
                queue = []
                break
print("closed:", closed, "nodes:", len(nodes), "max depth:", max(depth))
for w, y in zip(words, nodes):
    print(f"  word(low bit first)={w or '-':12s} row={np.round(y, 5).tolist()}")
print("least coordinate on the digit x over nodes:", min(y[1] for y in nodes), " lambda^-2 =", lam ** -2)
