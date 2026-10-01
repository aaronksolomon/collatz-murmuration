from fractions import Fraction
from decimal import Decimal, getcontext, ROUND_CEILING
from math import gcd

getcontext().prec = 90
LN2 = Decimal(2).ln()
LAM = Decimal(3).ln() / LN2

# Scale-valid F3/r4 witness packet.
d=5
a=4
ells=(9,7)
beta=6
G=16
q=158
u=1_060_000_000_000_000_000_593
z=620_060_250_764_425_552_688
n=1_680_060_250_764_425_553_281

coeff=Fraction(2**(d+5),3**(d+3))
h=coeff*sum(Fraction(1,2**k)*(1-Fraction(2,3)**ell)
            for k,ell in enumerate(ells,1))
w=Fraction(2**(d+4),3**(d+4))
floor=Fraction(19,243)
floorlo=Fraction(G,q+1-G)+Fraction(19,243*(q+1-G))
qhi=Fraction(G,q-G)
lo=max(h-w,floor,floorlo)
hi=min(h,qhi)

assert n==u+z
assert gcd(u,z)==1
assert q%32==30 and q%96==62
assert beta%2==0 and G==2**(beta-2)
assert lo < hi

x=Decimal(u)*LAM
assert int(x.to_integral_value(rounding=ROUND_CEILING))==n
eps=Decimal(n)-x
delta=(LN2*eps).exp()-Decimal(1)
dlo=Decimal(lo.numerator)/Decimal(lo.denominator)
dhi=Decimal(hi.numerator)/Decimal(hi.denominator)
assert dlo < delta < dhi

qr=Decimal(G)*(Decimal(1)+delta)/delta
assert int(qr)==q

# AOP-R2.4 with adopted x_min-1 >= 2^71.
scale_lower=(Decimal(2)**70)*((Decimal(1)+delta)**6-Decimal(1))
assert Decimal(u) > scale_lower

# OAC-R8 plateau margins.
p=d+3
ell={1:ells[0],2:ells[1],3:0}
xsmall=(LN2*eps/Decimal(u)).exp()-Decimal(1)
gamma=(Decimal(1)+Decimal(2)/(Decimal(3)*xsmall)).ln()/LN2
plateaus=[]
for rlev in (2,1):
    length=ell[rlev]-ell[rlev+1]
    if length<=0:
        continue
    s=p+ell[rlev+1]
    U_s=(s*z)//u
    margin=Decimal(U_s-a+rlev)+gamma-Decimal(length-1)
    assert margin >= 0
    plateaus.append((rlev,length,s,U_s,margin))

margin=min(delta-dlo,dhi-delta)
assert margin > Decimal("1e-40")

print("witness",d,ells,beta,G,q,u,z,n)
print("h",h.numerator,h.denominator)
print("w",w.numerator,w.denominator)
print("lo",lo.numerator,lo.denominator)
print("hi",hi.numerator,hi.denominator)
print("delta",delta)
print("quotient",qr)
print("aop_scale_lower",scale_lower)
print("aop_scale_margin",Decimal(u)-scale_lower)
print("interval_margin",margin)
print("gamma",gamma)
print("plateaus",plateaus)
