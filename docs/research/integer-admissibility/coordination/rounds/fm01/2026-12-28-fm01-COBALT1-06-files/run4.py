# FM01 COBALT1/06 run 4. The drift of a member of the frame, summed over the places other than the tiling
# one, with fair parities: claimed to be (1/2) log( |N(M)| b^2 / (4 (b-1)) ), b = |sigma_1(B)|.
# Checked place by place on the towers, the two cubics of run 2, and the family x^n - 2x^(n-1) - 2x + 2.
import sympy as sp, mpmath as mp
mp.mp.dps = 40
x = sp.symbols("x")
def report(name, poly, sh, pick):
    P = sp.Poly(poly, x); n = P.degree()
    irr = P.is_irreducible
    roots = mp.polyroots([mp.mpf(int(c)) for c in P.all_coeffs()], maxsteps=500, extraprec=400)
    real = [r.real for r in roots if abs(r.imag) < mp.mpf(10) ** -25]
    b1 = pick(real); NM = abs(int(P.eval(-sh))); NB = abs(int(P.eval(0)))
    tot = mp.mpf(0); kinds = []
    for r in roots:
        if abs(r - b1) < mp.mpf(10) ** -20: continue
        e = 1 / abs(r); o = abs(r + sh) / abs(r)
        tot += (mp.log(e) + mp.log(o)) / 2
        if r.imag >= -mp.mpf(10) ** -25:
            kinds.append("%s%s" % ("E" if e > 1 else "e", "O" if o > 1 else "o"))
    b = abs(b1); formula = mp.log(NM * b * b / (4 * (b - 1))) / 2
    print("%-34s irreducible %s, |N(B)| %d, |N(M)| %d, b = %s, tiling sum %s, drift by places %s, by formula %s, other places %s" % (
        name, irr, NB, NM, mp.nstr(b, 10), mp.nstr(1 / b + abs(b1 + sh) / b, 12), mp.nstr(tot, 10), mp.nstr(formula, 10), " ".join(kinds)))
report("x^2-2, M=B+1 (square root)", x**2 - 2, 1, min)
report("x^4-2, M=B+1 (fourth root)", x**4 - 2, 1, min)
report("x^6-2, M=B+1", x**6 - 2, 1, min)
report("x^8-2, M=B+1", x**8 - 2, 1, min)
report("x^2-4x+2, M=B-1", x**2 - 4*x + 2, -1, max)
report("x^3-4x^2+2, M=B-1", x**3 - 4*x**2 + 2, -1, max)
report("x^3+4x^2+2x-2, M=B+1 (root in (-2,-1))", x**3 + 4*x**2 + 2*x - 2, 1, lambda rs: [r for r in rs if -2 < r < -1][0])
report("x^2-2x-2, M=B-1 (not a unit)", x**2 - 2*x - 2, -1, max)
for n in range(3, 13):
    report("x^%d-2x^%d-2x+2, M=B-1" % (n, n - 1), x**n - 2*x**(n-1) - 2*x + 2, -1, max)
