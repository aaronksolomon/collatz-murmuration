import itertools
import mpmath as mp

mp.mp.dps = 60


def meets(u, v, sgn):
    """Does a u + b v (a, b >= 0, not both 0) enter the open quadrant {sgn*x>0, sgn*y>0}?"""
    def inq(w):
        return sgn * w[0] > 0 and sgn * w[1] > 0
    if inq(u) or inq(v):
        return True
    # the cone spanned by u, v (angle < pi) contains the quadrant's interior direction iff the quadrant's
    # boundary rays are separated by the cone; test the diagonal and both axes' interior via LP on a grid of t
    for k in range(1, 2000):
        t = mp.mpf(k) / 2000
        w = (t * u[0] + (1 - t) * v[0], t * u[1] + (1 - t) * v[1])
        if inq(w):
            return True
    return False


for n in (3, 4, 5, 18):
    coeffs = [1, -2] + [0] * (n - 3) + [-2, 2]
    roots = mp.polyroots(coeffs, maxsteps=400, extraprec=400)
    others = [z for z in roots if not (abs(mp.im(z)) < mp.mpf(10) ** -40 and 2 < mp.re(z) < 3)]
    assert len(others) == n - 1
    vecs = [(mp.log(1 / abs(z)), mp.log(abs(z - 1) / abs(z))) for z in others]
    single_c = sum(1 for u in vecs if u[0] < 0 and u[1] < 0)
    single_e = sum(1 for u in vecs if u[0] > 0 and u[1] > 0)
    pair_c = any(meets(u, v, -1) for u, v in itertools.combinations(vecs, 2))
    pair_e = any(meets(u, v, +1) for u, v in itertools.combinations(vecs, 2))
    print(f"n={n}: places other than b_n: {len(others)}; single both-contract {single_c}, single both-expand {single_e}; "
          f"pair both-contract {pair_c}; pair both-expand {pair_e}")
