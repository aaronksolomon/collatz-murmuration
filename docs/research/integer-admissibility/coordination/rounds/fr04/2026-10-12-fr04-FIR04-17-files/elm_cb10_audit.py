from fractions import Fraction as F
from math import ceil
u=137528045312; z=80448749305; H=F(39975191,1088)
q=95*sum((F(8,5)**j for j in range(11)),F(0))
assert q==F(162281022873,5859375) and 27695<q<27696
print("HF11",q,"early losses",ceil(27783/2),ceil(27783/13),
      "remaining",H-ceil(27783/2)-F(9888767,512),
      H-ceil(27783/13)-F(9888767,512))
assert ceil(8_000_000/47)==170213 and F(2*z,300000)<536325
assert F(8732286107,2176)>4012999
assert 4012999-170213-37351-536325==3269110
assert 2*(907337+224*9*356)==3250066
print("CB10 forced 3269110; forbidden 3250066; margin 19044")
prev=10**9
for ell in range(27,45):
 n=sum(max(0,(3*R+29)//5-ell-2) for R in range(47,48+ell))
 direct=sum(max(0,(3*r+29-2*ell)//5-2) for r in range(max(1,47-ell),48))
 counts=[sum(1 for r in range(1,48) if 2*ell+5*Q<=3*r+29) for Q in range(3)]
 A=48+ell-max(47,-(-(5*ell-14)//3))
 append=max(0,(3*ell+173)//5-ell-3)
 assert n==direct and n<=356 and n<prev
 if ell<=43: assert A>=24 and append<=20
 print("ell",ell,"n",n,"low Q counts",counts,"A",A,"app",append)
 prev=n
print("PASS: SS1/HF11/CB10 finite audit")
