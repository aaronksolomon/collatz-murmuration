"""Run N5: exact checks of the critical-phase algebra in GLADE1/02 23:38."""
import itertools
import math
import numpy as np

# Z[i, tau]: coordinates (a, b, c, d) for a + b i + c tau + d i tau
def mul_o(x, y):
    a1, b1, c1, d1 = x
    a2, b2, c2, d2 = y
    # products of basis elements, with i^2 = -1, tau^2 = tau - 2
    # (p + q tau)(r + s tau) = pr - 2qs + (ps + qr + qs) tau, with p, q, r, s in Z[i]
    def zi_mul(u, v):
        return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])
    def zi_add(*us):
        return (sum(u[0] for u in us), sum(u[1] for u in us))
    p, q, r, s = (a1, b1), (c1, d1), (a2, b2), (c2, d2)
    qs = zi_mul(q, s)
    const = zi_add(zi_mul(p, r), (-2 * qs[0], -2 * qs[1]))
    tcoef = zi_add(zi_mul(p, s), zi_mul(q, r), qs)
    return (const[0], const[1], tcoef[0], tcoef[1])


def embed_o(x, place):
    a, b, c, d = x
    tau = (1 + 1j * math.sqrt(7)) / 2 if place == 0 else (1 - 1j * math.sqrt(7)) / 2
    return a + b * 1j + c * tau + d * 1j * tau


def norm_o(x):
    return round(abs(embed_o(x, 0)) ** 2 * abs(embed_o(x, 1)) ** 2)


def coords_o(value_pair):
    """Solve for real coordinates from the two complex embeddings."""
    rows, rhs = [], []
    for place in (0, 1):
        basis = [embed_o(e, place) for e in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
        rows.append([v.real for v in basis]); rhs.append(value_pair[place].real)
        rows.append([v.imag for v in basis]); rhs.append(value_pair[place].imag)
    return np.linalg.solve(np.array(rows), np.array(rhs))


beta = (-1, -1, 0, 1)          # -1 + i(tau - 1) = -1 - i + i tau
bbar = (-1, 0, 0, 1)           # -1 + i tau
# check bbar is the image of beta under i -> i, tau -> 1 - tau
img = (beta[0] + beta[2], beta[1] + beta[3], -beta[2], -beta[3])
print("bbar is the image of beta:", img == bbar)
print("N(beta) =", norm_o(beta), " N(bbar) =", norm_o(bbar))
q = [(embed_o(bbar, v) - 1) / embed_o(beta, v) for v in (0, 1)]
cq = coords_o(q)
print("(bbar - 1)/beta coordinates:", np.round(cq, 9), "integral:", bool(np.allclose(cq, np.round(cq), atol=1e-9)))
for v in (0, 1):
    print(f"place {v}: |beta|={abs(embed_o(beta, v)):.12f} |bbar|={abs(embed_o(bbar, v)):.12f}")
for zeta in ((1, 0, 0, 0), (-1, 0, 0, 0), (0, 1, 0, 0), (0, -1, 0, 0)):
    mu = mul_o(zeta, mul_o(bbar, bbar))
    ok = all(abs(abs(embed_o(mu, v)) - abs(embed_o(beta, v)) ** 2) < 1e-12 for v in (0, 1))
    qq = coords_o([(embed_o(mu, v) - 1) / embed_o(beta, v) for v in (0, 1)])
    print(f"zeta={zeta}: |mu|_v = |beta|_v^2 at both places: {ok}; (mu - 1)/beta integral: "
          f"{bool(np.allclose(qq, np.round(qq), atol=1e-9))}")
u = (2, -1, -1, -1)
b2 = mul_o(beta, beta)
tu = mul_o((0, 0, 1, 0), u)
print("beta^2 =", b2, " tau*u =", tu, " equal:", b2 == tu, " N(u) =", norm_o(u))
big = max(abs(embed_o(beta, v)) for v in (0, 1))
small = min(abs(embed_o(beta, v)) for v in (0, 1))
a, b = math.log(big), -math.log(small)
print(f"a={a:.12f} b={b:.12f} a-b={a - b:.12f} (log 2)/2={math.log(2) / 2:.12f}")

# T: Z[alpha], alpha^4 = alpha^2 - 2; roots are +-sqrt(tau), +-sqrt(tau-bar)
roots = []
for t in ((1 + 1j * math.sqrt(7)) / 2, (1 - 1j * math.sqrt(7)) / 2):
    roots.append(np.sqrt(t))
for k, al in enumerate(roots):
    assert abs(al ** 4 - al ** 2 + 2) < 1e-12
    for sign in (1, -1):
        mu = sign * (1 - al ** 2)
        print(f"T place {k} sign {sign:+d}: |mu|={abs(mu):.12f} |alpha|^2={abs(al) ** 2:.12f}")
# (mu - 1)/alpha in Z[alpha]: for mu = 1 - alpha^2 it is -alpha; for mu = -(1 - alpha^2) it is (alpha^2 - 2)/alpha
# alpha^2 - 2 = alpha^4 / ... use alpha^4 = alpha^2 - 2, so (alpha^2 - 2)/alpha = alpha^3
for k, al in enumerate(roots):
    print(f"T place {k}: (mu+ - 1)/alpha + alpha = {abs((1 - al ** 2 - 1) / al + al):.2e}; "
          f"(mu- - 1)/alpha - alpha^3 = {abs((-(1 - al ** 2) - 1) / al - al ** 3):.2e}")
print("N(alpha) =", round(np.prod([abs(r) ** 2 for r in roots])))
