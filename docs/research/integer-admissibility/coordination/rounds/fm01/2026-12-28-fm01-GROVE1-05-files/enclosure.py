"""FM01 GROVE1/05. Integer enclosures, all interval endpoints scaled by D."""
import resource
import signal
from math import isqrt


def guard(sig, frame):
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 2_000_000_000:
        raise MemoryError


assert __debug__
signal.signal(signal.SIGALRM, guard)
signal.setitimer(signal.ITIMER_REAL, 0.5, 0.5)
D = 10**44


def up(x, y):
    return -(-x//y)


def lg(a):
    """log(a/D) for 1 <= a/D <= 5/2 using 2 atanh z."""
    z, den = a-D, a+D
    assert 0 <= 2*z <= den and den > 0
    s = sum(2*D*z**k//(k*den**k) for k in range(1, 180, 2))
    # 90 floors plus tail <= (8/3)D/2^181 < 1.
    return s, s+91


def constants(m):
    p = isqrt(2*D**2) if m == 2 else isqrt(isqrt(2*D**4))
    assert p**m < 2*D**m < (p+1)**m
    return p, lg(p)[0], lg(p+1)[1], lg(D+p)[0], lg(D+p+1)[1]


def show(x):
    return f"{x//D}.{x%D:044}"


p, a, b, c, e = constants(4)
M = D+p
q = isqrt(D**2+p*p)
Q = isqrt(D**2+(p+1)**2)+1
clo = D*D//(M+1-q)
chi = up(D*D, M-Q)
assert chi*10000 < 15738*D
lo = hi = last = 0
lterm = hterm = D
gap = D
for i in range(1, 300):
    k = up(i*c, b)
    assert k == up(i*e, a)
    gap = min(gap, i*c-(k-1)*b, k*a-i*e)
    if i <= 120:
        if i > 1:
            lterm, hterm = lterm*q//D, up(hterm*Q, D)
        for _ in range(k-last):
            lterm, hterm = lterm*D//(p+1), up(hterm*D, p)
        lo += lterm
        hi += hterm
    last = k
hi += up(chi*Q**120, M**120)
assert hi*10000 < 14115*D
print("fourth c0", show(lo), show(hi), "c1", show(clo), show(chi))
print("min gap to adjacent log multiples (terms 1..299) >=", show(gap))

X = 10**10
minimum = D
for u in range(1, 73890):
    n = up(u*c, b)
    assert n == up(u*e, a)
    low, high = n*a-u*e, n*b-u*c
    assert low > 0
    if u < 73889:
        # log(1+1/(MX)) < 1/(MX) with M in real units
        minimum = min(minimum, low-up(u*D**2, M*X))
    else:
        assert n == 334099 and high*((M+1)*X+D) < u*D**2
assert minimum > 0
print("first surviving weight, length", u, n, "earlier gap >=", show(minimum))

p, a, b, c, e = constants(2)
M = D+p
minimum = D
bottom = best = (0, 0, 0)
for n in range(1, 6001):
    u = n*a//e
    assert u == n*b//c
    if not u:
        continue
    t = n*a-u*e
    minimum = min(minimum, t, (u+1)*c-n*b)
    assert t > 0
    # exp(delta/u)-1 >= delta/u + (delta/u)^2/2
    bound = up(2*u*u*D**4, M*t*(2*u*D+t))
    best = max(best, (bound, n, u))
    h = n*b-u*c
    assert 0 < t <= h < u*D
    lower = 2*u*D**3*(u*D-h)//((M+1)*h*(2*u*D-h))
    assert lower <= bound
    bottom = max(bottom, (lower, n, u))
print("square lower bound", show(bottom[0]), "length, weight", bottom[1:])
print("endpoints less than 1944375.7", 10*bottom[0] < D*19443757,
      10*best[0] < D*19443757)
assert minimum > 0 and bottom[1:] == best[1:]
print("square upper bound", show(best[0]), "length, weight", best[1:])
print("min gap to adjacent weight log multiples >=", show(minimum))
print("rss bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
