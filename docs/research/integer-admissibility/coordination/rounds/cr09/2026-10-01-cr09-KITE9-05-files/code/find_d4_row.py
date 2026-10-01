from decimal import Decimal, getcontext, ROUND_CEILING
from fractions import Fraction
from math import gcd
import sys

getcontext().prec = 100
LN2=Decimal(2).ln()
LAM=Decimal(3).ln()/LN2

U0=974_000_000_000_000_000_000
CAP=250_000
beta=9
G=128
q=1342
h=Fraction(704,6561)
w=Fraction(256,6561)
floorlo=Fraction(G,q+1-G)+Fraction(19,243*(q+1-G))
qhi=Fraction(G,q-G)
lo=max(h-w,Fraction(19,243),floorlo)
hi=min(h,qhi)

assert lo == Fraction(31123,295245)
assert hi == Fraction(64,607)

dlo=Decimal(lo.numerator)/Decimal(lo.denominator)
dhi=Decimal(hi.numerator)/Decimal(hi.denominator)

def plateau_margins(u,z,n):
    # d=4 => p=7, a=4, ell=(2,2,1)
    eps=Decimal(n)-Decimal(u)*LAM
    x=(LN2*eps/Decimal(u)).exp()-Decimal(1)
    gamma=(Decimal(1)+Decimal(2)/(Decimal(3)*x)).ln()/LN2
    ells={1:2,2:2,3:1,4:0}
    out=[]
    for r in (3,2,1):
        length=ells[r]-ells[r+1]
        if length<=0:
            continue
        s=7+ells[r+1]
        Us=(s*z)//u
        margin=Decimal(Us-4+r)+gamma-Decimal(length-1)
        out.append((r,length,s,Us,margin))
        if margin < 0:
            return None,gamma
    return out,gamma

print("python",sys.version.split()[0])
print("interval",lo,hi)
for u in range(U0,U0+CAP):
    x=Decimal(u)*LAM
    n=int(x.to_integral_value(rounding=ROUND_CEILING))
    eps=Decimal(n)-x
    delta=(LN2*eps).exp()-Decimal(1)
    if not (dlo < delta < dhi):
        continue
    z=n-u
    if gcd(u,z)!=1:
        continue
    qr=Decimal(G)*(Decimal(1)+delta)/delta
    if int(qr)!=q:
        continue
    scale=(Decimal(2)**70)*((Decimal(1)+delta)**6-Decimal(1))
    if Decimal(u) <= scale:
        continue
    plats,gamma=plateau_margins(u,z,n)
    if plats is None:
        continue
    margin=min(delta-dlo,dhi-delta)
    if margin <= Decimal("1e-50"):
        continue
    print("HIT")
    print("u",u)
    print("z",z)
    print("n",n)
    print("gcd",gcd(u,z))
    print("delta",delta)
    print("quotient",qr)
    print("interval_margin",margin)
    print("scale_lower",scale)
    print("scale_margin",Decimal(u)-scale)
    print("gamma",gamma)
    print("plateaus",plats)
    break
else:
    print("NO_HIT",CAP)
