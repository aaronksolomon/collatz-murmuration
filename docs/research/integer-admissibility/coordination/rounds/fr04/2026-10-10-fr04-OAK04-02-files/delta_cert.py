#!/usr/bin/env python3
"""OAK04/02 exact-rational small certificate; stdlib only, bounded N=100."""
from fractions import Fraction as F

n=217976794617
u=137528045312
z=80448749305
Bstar=F(21218888209,10)
N=100

def log_bounds(q):
    part=sum((2*q**(2*j+1)/F(2*j+1) for j in range(N)), F(0))
    rem=(2*q**(2*N+1))/((2*N+1)*(1-q*q))
    return part,part+rem

ln2_lo,ln2_hi=log_bounds(F(1,3))
ln3_lo,ln3_hi=log_bounds(F(1,2))
dlo=n*ln2_lo-u*ln3_hi
dhi=n*ln2_hi-u*ln3_lo
assert 0<dlo<dhi<F(1,10**6)
# d=ln Lambda > dlo, and delta=exp(d)-1 > d > dlo.
s=1000
x=2**74+3
assert x%2==1 and x%3!=0
assert dlo*x>Bstar
def U(j): return j*z//u
d=U(s+2)-U(s)
assert d in (1,2)
h=6-d
A=F(3**s*2**h, 2**(s+U(s)))
assert A>2**h
# Restrict to t==1 mod 6, so X=9187+49152*j.
target=A*(x+dlo*x/F(3))
j=(target-9187)//49152+1
t=1+6*j
X=995+8192*t
P=F(X,A)-x
assert t>0 and t%6==1
assert F(1,A)<P and P<dlo*x/F(2)
X1=1493+12288*t
Y=35+288*t
Y1=53+432*t
Y2=10+81*t
assert min(X,X1,Y,Y1,Y2)>=2**71
assert all(v>0 and v%2==1 for v in (X,X1,Y,Y1,Y2))
assert all(v%3!=0 for v in (X,X1,Y,Y1,Y2))
assert 2*X1==3*X+1
assert 2**7*Y==3*X1+1
assert 2*Y1==3*Y+1
assert 2**4*Y2==3*Y1+1
assert X%4==3 and Y%4==3
assert (Y+1)%8==4
assert (3*Y1+1)%(2**5)==2**4
# P at Y from the exact 2-edge numerator C2=3+2=5.
PY=P+F(5,9*A)
assert F(1,A)<P<PY<dlo*x
# Last forced positive exponent exceeds all available legal height.
L_s=h
L_s1=h+U(s+1)-U(s)
L_s2=h+U(s+2)-U(s)-6
L_s3=L_s2+U(s+3)-U(s+2)
L_s4=L_s3+U(s+4)-U(s+3)-3
assert L_s1>=0 and L_s2==0 and L_s3>=0 and L_s4<0
assert 2*1+5*5<=3*1+29
print("EXACT RATIONAL CERTIFICATE: PASS")
print("term_count",N,"lnLambda_positive",dlo>0,"delta*x>Bstar",dlo*x>Bstar)
print("s",s,"h",h,"DeltaU2",d)
print("x",x,"t",t,"t_mod6",t%6)
print("source_bits",X.bit_length(),"next_reset_bits",Y.bit_length(),"floor_all",min(X,X1,Y,Y1,Y2)>=2**71)
print("source_3unit",X%3!=0,"root_3unit",x%3!=0)
print("local_exponents",(1,7,1,4),"canonical_heights",(L_s,L_s1,L_s2,L_s3,L_s4))
print("P corridor",F(1,A)<P<PY<dlo*x)
print("delta_lo_times_x_gt_Bstar",dlo*x>Bstar)
print("lnLambda rational interval decimal approximation (display only):",format(float(dlo),'.15e'),format(float(dhi),'.15e'))
