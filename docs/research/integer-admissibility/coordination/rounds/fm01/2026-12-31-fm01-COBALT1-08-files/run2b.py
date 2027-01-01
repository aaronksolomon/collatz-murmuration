import math
from fractions import Fraction
p=math.sqrt(2); M=1+p; r=1-1/p
def tail(b,k):
    k=max(k,0)
    return sum(math.comb(b,j)*r**j*(1-r)**(b-j) for j in range(k,b+1))
allok=True
for line in open("run2.out"):
    K,g,N,P=map(int,line.split()); b=K+g
    ks=(K*math.log(2)+b*math.log(p)-(K+g)*math.log(2))/math.log(M)
    km=math.ceil(ks-math.log(2)/math.log(M)); k0=math.ceil(ks); kp=math.ceil(ks+math.log(2)/math.log(M))
    F=P/N; lo=tail(b,kp); hi=tail(b,km); e=b**-0.5
    ok=(lo-e<=F<=hi+e); allok=allok and ok
    print("K %2d g %d b %2d k* %6.3f | F %.4f | tail at k+ %.4f, at ceil k* %.4f, at k- %.4f | b^-1/2 %.3f | inside %s | band %d passing %d"%(K,g,b,ks,F,lo,tail(b,k0),hi,e,ok,N,P))
print("clause holds for every row:",allok)
