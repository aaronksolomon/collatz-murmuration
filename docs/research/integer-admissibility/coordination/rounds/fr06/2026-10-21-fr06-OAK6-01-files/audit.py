#!/usr/bin/env python3
"""OAK6/01 exact bounded arithmetic check; NOT a Collatz-cycle search."""
from fractions import Fraction
from math import comb

u, z = 137528045312, 80448749305
a, b = 53*z-31*u, 24*u-41*z
c, B = 202823518, 384096353
M0, M1 = 4_000_000, 20_000_000_000
failure = []
checks = 0
min_a, min_b, max_R, max_Q = 10**12, 10**12, 0, 0

def check(predicate, tag):
    global checks
    checks += 1
    if not predicate:
        failure.append(tag)

check(306*z-179*u == -c, "phase")
check(c < B < a, "phase bounds")
check(0 < 306 < 20_000_000, "span")
for ell in range(1, 41):
    R = 47 + ell
    G = R*z // u
    Q = G-ell
    ac = 127-R+G
    bc = 179-G
    for pred, tag in [
        (1 <= ell <= G, "selection"),
        (1 <= R <= 87, "R"),
        (Q >= 0, "Q"),
        (2*ell+5*Q <= 170, "cone"),
        (ac >= 12, "connector a"),
        (bc >= 54, "connector b"),
        (ac+bc == 306-R, "connector length"),
        (G+bc == 179, "connector surplus"),
    ]:
        check(pred, (ell, tag))
    for j in range(47, R):
        check(j//2 >= j-47, (ell, "prefix", j))
    min_a, min_b = min(min_a, ac), min(min_b, bc)
    max_R, max_Q = max(max_R, R), max(max_Q, Q)
phase_labels = a-c-1
post_prune = phase_labels-4_003_000
check(phase_labels > 200_000_000, "phase labels")
check(post_prune//2 > 103_738_000, "half")
check((post_prune//2-2000)//1000 > 1020, "tiles")
Lambda_cap = Fraction(2**40+1, 2**40)
weight_lower = Fraction(510)/Lambda_cap
target = Fraction(62980217383,123988480)
check(weight_lower > target, "weighted matching")
P_cap = Lambda_cap * (
    Fraction(M0+M1+1020*(306+87),3)
    + Fraction(1023*2**11*32,9)
)
check(P_cap < 7_000_000_000, "clock upper")
check(Fraction(M1,6) > 2**31+1, "clock lower")
check(7_000_000_000 < 1036078*2**15, "root upper")
check(comb(25,11)>2040, "incoming code variety")
check(M0//6 > 524318, "clock trim")
check(M0//2-34-43>917503, "Gamma trim")

print("checked:", checks, "failures:", len(failure), failure[:20])
print("phase step:", 306*z-179*u, "initial labels:", phase_labels)
print("R maximum:", max_R, "Q maximum:", max_Q,
      "connector first-run minimum:", min_a, "last-run minimum:", min_b)
print("later-weight strict lower:", weight_lower, "target:", target)
print("P_u strict upper:", P_cap, "approximation:", float(P_cap))
print("distinct 54-word templates:", comb(25,11))
assert not failure
