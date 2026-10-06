from fractions import Fraction
from math import comb
import json

u, z = 27, 16
n = u + z
D = (1 << n) - 3**u
lam = Fraction(1 << n, 3**u)

p3 = 3**(u - 1)
rho = 0
for t in range(u):
    mt = t + (t*z)//u
    rho += (1 << mt) * p3
    p3 //= 3
m_mech = Fraction(rho, D)

def ceil_frac(q):
    return -(-q.numerator // q.denominator)

def word_budget(k, h):
    lo = max(k, (k*n)//u - h)
    hi = (k*n + u - 1)//u + h
    return sum(comb(E - 1, k - 1) for E in range(lo, hi + 1))

def d_h(h):
    return Fraction((1 << (h + 1)) - 1, 1 << (h + 1)) / (12*(lam - 1))

# Candidate O2/O3 activation from ORCA8/01.
h, k = 0, 1
c = ceil_frac(Fraction(1 << h, 3**k) * m_mech)
kappa = c - c // (1 << (h + 2))
W = word_budget(k, h)
G = W * kappa
U_o3 = m_mech - d_h(h) * (u - G)
ell_o2 = Fraction(c * 3**k, 1 << h) / lam

# Accepted pre-O2 same-chain comparator.
k0 = 3
c0 = ceil_frac(Fraction(1, 3**k0) * m_mech)
W0 = word_budget(k0, 0)
G0 = W0 * c0
U_old = m_mech - d_h(0) * (u - G0)

# Canonical CBR-R31.7 row-only root ceiling.
# Since epsilon=n-u*log_2(3), 2^(9 epsilon)=Lambda^9 exactly.
U31 = lam * (Fraction(5, 2) + Fraction(3*u, 1)/(lam**9 - 1))

assert (W, c, kappa, G) == (2, 16, 12, 24)
assert (W0, c0, G0) == (9, 2, 18)
assert U_o3 > 45
assert ell_o2 < U_o3
assert U31 < 39
assert U31 < U_old < U_o3

out = {
    "row": {
        "u": u, "z": z, "n": n, "D": D,
        "Lambda": str(lam), "m_mech": str(m_mech)
    },
    "candidate_O3": {
        "h": h, "k": k, "W": W, "c_mech": c,
        "kappa": kappa, "G": G,
        "root_upper": str(U_o3),
        "O2_ell": str(ell_o2),
        "O2_forbidden_band_ordered": U_o3 <= ell_o2
    },
    "old_same_chain": {
        "h": 0, "k": k0, "W": W0, "c_mech": c0, "G": G0,
        "root_upper": str(U_old),
        "strictly_stronger_than_candidate": U_old < U_o3
    },
    "CBR_R31_7": {
        "root_upper": str(U31),
        "lt_39": U31 < 39,
        "strictly_stronger_than_old_same_chain": U31 < U_old,
        "strictly_stronger_than_candidate": U31 < U_o3
    },
    "exact_short_certificate": {
        "U31_lt_39": U31 < 39,
        "39_lt_45": True,
        "45_lt_candidate_upper": 45 < U_o3
    }
}
print(json.dumps(out, indent=2))
