"""FIR04/21 exact finite falsifier for the primitive-reset-block price bound."""
from fractions import Fraction as F
from itertools import product
def bound(d,m):return 1+F(2,3)**(d-2*m+2)*(9-10*F(8,9)**(m-1))
def price(w):
 c=0;v=F(0)
 for j,e in enumerate(w):
  v+=F(2,3)**j*2**c/3;c+=e-1
 return v
checked={}
for d in range(2,13):
 for inside in product((1,2),repeat=d-2):
  w=(1,)+inside+(2,)
  m=1+sum(w[i-1]==2 and w[i]==1 for i in range(1,d))
  assert d>=2*m
  val=price(w);lo=bound(d,m)
  assert val>=lo,(d,m,w)
  a=checked.setdefault((d,m),[0,0])
  a[0]+=1
  a[1]+=int(val==lo)
for (d,m),(count,equalities) in sorted(checked.items()):
 w=(1,)*(d-2*m+1)+(2,)+(1,2)*(m-1)
 assert price(w)==bound(d,m) and equalities==1
 if m>=2:assert bound(d,m)>1
 if d in (2,4,6,8,10,12):
  print("d",d,"m",m,"tested",count,"equal",equalities,"lower",bound(d,m))
print("PASS binary",sum(x[0] for x in checked.values()),"words",len(checked),"d,m strata")
d,m=54,15
actual=F(259551139597142877556442873,58149737003040059690390169)
lo=bound(d,m)
assert actual>lo>1
print("P0112 d=54 m=15 normalized lower",lo,"actual",actual,"slack",actual-lo)
print("PASS exact renewal count and P0112 replay")
