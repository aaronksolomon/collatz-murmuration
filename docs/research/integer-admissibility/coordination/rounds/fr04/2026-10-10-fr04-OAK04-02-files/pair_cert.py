#!/usr/bin/env python3
"""OAK04/02: exact rational two-source, same-outgoing-word phase-exit audit."""
from fractions import Fraction as F

n,u,z=217976794617,137528045312,80448749305
N=100
def log_bounds(q):
    p=sum((2*q**(2*j+1)/F(2*j+1) for j in range(N)),F(0))
    return p,p+2*q**(2*N+1)/((2*N+1)*(1-q*q))
l2,h2=log_bounds(F(1,3)); l3,h3=log_bounds(F(1,2))
dlo=n*l2-u*h3
dhi=n*h2-u*l3
assert 0<dlo<dhi<F(1,10**6)
U=lambda j:j*z//u
s=1000; x=2**74+3
d=U(s+2)-U(s); h=6-d
assert d==2 and h==4
A=F(3**s*2**h,2**(s+U(s)))
assert A>1 and dlo*x>F(21218888209,10)
target=A*(x+dlo*x/F(3))
t=1+6*((target-9187)//49152+1)
Xbad=995+8192*t
assert t%9==1
assert Xbad%9==7
prev_data=[]
for tag,X,ein,should_pass in (
   ("BAD",Xbad,4,False),
   ("GOOD",Xbad+6144,2,True)):
    assert X%1024 == Xbad%1024
    assert X%3!=0 and X%4==3
    assert (2**ein*X-1)%3==0
    V=(2**ein*X-1)//3
    assert V>2**71 and V%2==1 and V%3!=0
    assert 3*V+1==2**ein*X
    Lprev=h+ein-1-(U(s)-U(s-1))
    assert Lprev>=0
    P=F(X,A)-x
    Pprev=P-F(1,2**ein*A)
    assert 0<Pprev<P<dlo*x
    states=[X]; ee=[1,7,1]
    for e in ee:
        Xn=(3*states[-1]+1)//2**e
        assert 3*states[-1]+1==2**e*Xn and Xn%2==1
        assert (3*states[-1]+1)%(2**(e+1))==2**e
        states.append(Xn)
    Y=states[2]
    assert Y%4==3 and Y%3!=0
    val=(3*states[-1]+1)&-(3*states[-1]+1)
    elast=val.bit_length()-1
    Z=(3*states[-1]+1)//2**elast
    assert Z%2==1 and Z%3!=0
    assert min(states+[Z])>=2**71
    assert elast==(4 if not should_pass else 2)
    heights=[h]
    for j,e in enumerate(ee+[elast]):
        heights.append(heights[-1]+U(s+j+1)-U(s+j)-(e-1))
    assert heights[:4]==[4,5,0,0]
    assert (heights[4]>=0)==should_pass
    assert (Z%4==3)==should_pass
    assert U(s+4)-U(s+2)==1
    assert ((Y+1)//4)%4==(1 if not should_pass else 3)
    # Same phase and incoming reset marker: both have a legal s-1 predecessor.
    assert 0<Lprev<=U(s-1)
    assert all(state%2==1 for state in states+[Z])
    prev_data.append((tag,X,Y,elast,heights,V,Lprev,Z))
    print(tag,"X_bits",X.bit_length(),"Y_bits",Y.bit_length(),
          "incoming_exponent",ein,"source3unit",X%3!=0,
          "exponents",tuple(ee+[elast]),"heights",heights,
          "first-exit",("PASS" if should_pass else "REJECT"),
          "first_reset_return",Z%4==3,
          "image_div4_mod4",((Y+1)//4)%4)
assert prev_data[1][1]-prev_data[0][1]==6144
assert prev_data[1][2]-prev_data[0][2]==216
print("EXACT TWO-SOURCE CERTIFICATE: PASS")
print("same_outgoing_word",(1,7),"same_phase",s,
      "same_source_height",h,"scalar_root",x,
      "root_corridor_both",True,"terminal_class_mod1024",Xbad%1024)
