from decimal import Decimal, getcontext, ROUND_CEILING
from fractions import Fraction
from math import gcd
import sys

getcontext().prec=100
LN2=Decimal(2).ln()
LAM=Decimal(3).ln()/LN2
ALPHA=LAM-1

U0=809_000_000_000_000_000_000
CAP=5_000_000
G=4096
q=49182
h=Fraction(704,6561)
w=Fraction(256,6561)
floorlo=Fraction(G*243+19,243*(q+1-G))
qhi=Fraction(G,q-G)
lo=max(h-w,Fraction(19,243),floorlo)
hi=min(h,qhi)

assert lo == Fraction(995347,10956141)
assert hi == Fraction(2048,22543)

print("python",sys.version.split()[0])
print("interval",lo,hi)
dlo=Decimal(lo.numerator)/Decimal(lo.denominator)
dhi=Decimal(hi.numerator)/Decimal(hi.denominator)

epslo=(Decimal(1)+dlo).ln()/LN2
epshi=(Decimal(1)+dhi).ln()/LN2
rlo=Decimal(1)-epshi
rhi=Decimal(1)-epslo

x0=Decimal(U0)*LAM
frac=x0-Decimal(int(x0))

def plateau_margins(u,z,n):
    eps=Decimal(n)-Decimal(u)*LAM
    small=(LN2*eps/Decimal(u)).exp()-Decimal(1)
    gamma=(Decimal(1)+Decimal(2)/(Decimal(3)*small)).ln()/LN2
    ell={1:2,2:2,3:1,4:0}
    out=[]
    for r in (3,2,1):
        length=ell[r]-ell[r+1]
        if length<=0:
            continue
        s=7+ell[r+1]
        U_s=(s*z)//u
        margin=Decimal(U_s-4+r)+gamma-Decimal(length-1)
        if margin<0:
            return None,gamma
        out.append((r,length,s,U_s,margin))
    return out,gamma

for off in range(CAP):
    if rlo < frac < rhi:
        u=U0+off
        x=Decimal(u)*LAM
        n=int(x.to_integral_value(rounding=ROUND_CEILING))
        eps=Decimal(n)-x
        delta=(LN2*eps).exp()-Decimal(1)
        if dlo < delta < dhi:
            z=n-u
            if gcd(u,z)==1:
                qr=Decimal(G)*(Decimal(1)+delta)/delta
                if int(qr)==q:
                    scale=(Decimal(2)**70)*((Decimal(1)+delta)**6-Decimal(1))
                    if Decimal(u)>scale:
                        plats,gamma=plateau_margins(u,z,n)
                        if plats is not None:
                            margin=min(delta-dlo,dhi-delta)
                            if margin>Decimal("1e-50"):
                                print("HIT")
                                print("offset",off)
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
    frac += ALPHA
    if frac>=1:
        frac-=1
else:
    print("NO_HIT",CAP)
