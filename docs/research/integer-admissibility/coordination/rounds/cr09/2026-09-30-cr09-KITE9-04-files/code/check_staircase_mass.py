from fractions import Fraction
from decimal import Decimal, getcontext, ROUND_CEILING
from math import gcd
from itertools import product

getcontext().prec = 90
LN2 = Decimal(2).ln()
LAM = Decimal(3).ln() / LN2
U0 = 137_500_000_000
ROW_CAP = 250_000
ELL_CAP = 24
BETA_MAX = 20
FLOOR = Fraction(19,243)

def h_w(d, ells):
    coeff = Fraction(2**(d+5), 3**(d+3))
    total = sum(Fraction(1,2**k) * (1 - Fraction(2,3)**ell)
                for k,ell in enumerate(ells, start=1))
    h = coeff * total
    w = Fraction(2**(d+4), 3**(d+4))
    return h,w

def rr_class(beta,q):
    if beta % 2 == 0:
        return q % 96 in (30,62)
    return q % 96 == 94

def plateau_ok(u,z,n,d,ells):
    a=4
    p=d+3
    eps = Decimal(n) - Decimal(u)*LAM
    x = (LN2*eps/Decimal(u)).exp() - Decimal(1)
    gamma = (Decimal(1) + Decimal(2)/(Decimal(3)*x)).ln()/LN2
    ell = {k+1:v for k,v in enumerate(ells)}
    ell[len(ells)+1]=0
    min_margin = Decimal("1e999")
    for r in range(len(ells),0,-1):
        length = ell[r]-ell[r+1]
        if length <= 0:
            continue
        s = p + ell[r+1]
        U_s = (s*z)//u
        rhs = Decimal(U_s - a + r) + gamma
        margin = rhs - Decimal(length-1)
        if margin < min_margin:
            min_margin = margin
        if margin < 0:
            return False,min_margin
    return True,min_margin

def row_hit(lo,hi,d,ells,beta,q):
    dlo = Decimal(lo.numerator)/Decimal(lo.denominator)
    dhi = Decimal(hi.numerator)/Decimal(hi.denominator)
    for u in range(U0,U0+ROW_CAP):
        x = Decimal(u)*LAM
        n = int(x.to_integral_value(rounding=ROUND_CEILING))
        eps = Decimal(n)-x
        delta = (LN2*eps).exp()-Decimal(1)
        if not (dlo < delta < dhi):
            continue
        z=n-u
        if gcd(u,z) != 1:
            continue
        G=1<<(beta-2)
        qr = Decimal(G)*(Decimal(1)+delta)/delta
        qcalc=int(qr)
        if qcalc != q:
            continue
        ok,pm=plateau_ok(u,z,n,d,ells)
        if not ok:
            continue
        margin=min(delta-dlo,dhi-delta)
        if margin < Decimal("1e-40"):
            continue
        return {
            "u":u,"z":z,"n":n,"delta":str(delta),
            "interval_margin":str(margin),"plateau_margin":str(pm),
            "quotient_value":str(qr)
        }
    return None

analytic=[]
for d in (4,5,6):
    coeff=Fraction(2**(d+5),3**(d+3))
    for r0 in (1,2,3):
        hmax=coeff*(1-Fraction(1,2**r0))
        if hmax <= FLOOR:
            analytic.append((d,r0,hmax))

print("analytic_max_mass_exclusions")
for x in analytic:
    print(x[0],x[1],f"{x[2].numerator}/{x[2].denominator}")

tested_intervals=0
for d in (4,5,6):
  for r0 in (1,2,3):
    if any(dd==d and rr==r0 for dd,rr,_ in analytic):
        continue
    for vals in product(range(1,ELL_CAP+1), repeat=r0):
        if any(vals[i] < vals[i+1] for i in range(r0-1)):
            continue
        h,w=h_w(d,vals)
        if h <= FLOOR:
            continue
        for beta in range(4,BETA_MAX+1):
            G=1<<(beta-2)
            base_lo=max(h-w,FLOOR)
            base_hi=h
            if base_lo >= base_hi:
                continue
            qmin=max(G+1, int(Fraction(G,1)/base_hi)+G-2)
            qmax=int(Fraction(G,1)/base_lo)+G+2
            for q in range(qmin,qmax+1):
                if q%32 != 30 or not rr_class(beta,q) or q<=G:
                    continue
                qlo=Fraction(G, q+1-G)
                floorlo=Fraction(G, q+1-G)+Fraction(19,243*(q+1-G))
                qhi=Fraction(G, q-G)
                lo=max(h-w,FLOOR,qlo,floorlo)
                hi=min(h,qhi)
                if lo>=hi:
                    continue
                tested_intervals += 1
                hit=row_hit(lo,hi,d,vals,beta,q)
                if hit:
                    print("tested_intervals",tested_intervals)
                    print("HIT",d,r0,vals,beta,G,q)
                    print("h",f"{h.numerator}/{h.denominator}")
                    print("w",f"{w.numerator}/{w.denominator}")
                    print("lo",f"{lo.numerator}/{lo.denominator}")
                    print("hi",f"{hi.numerator}/{hi.denominator}")
                    for k,v in hit.items(): print(k,v)
                    raise SystemExit(0)

print("NO_HIT",tested_intervals)
