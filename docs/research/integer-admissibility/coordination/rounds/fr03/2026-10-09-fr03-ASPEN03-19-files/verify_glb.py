"""Independent F-V verifier for WILLOW03 GLB44/GLBS452.
The ASPEN03/19 prerecord precedes execution. Counts 2-adic stopped-code
prefixes by an independent dynamic program, not WILLOW's binomial N.
"""
from fractions import Fraction as Fr
from heapq import heappush, heappop
from hashlib import sha256
from math import gcd
from collections import Counter
import sys,json

u,z=137528045312,80448749305
ell,d=44,112
F=Fr(145893750,17)
grid=(u-1)//d
assert u%d==0 and gcd(u,z)==1

def count(L,q):
    if q<0: return 0
    dp={(0,0):1}
    accepted=0
    for e in range(L):
        for used in range(q+1):
            ways=dp.get((e,used),0)
            if not ways:continue
            if used+max(0,L-e-2)<=q:accepted+=ways
            for t in range(q-used+1):
                nxt=e+2+t
                if nxt>=L:break
                dp[nxt,used+t]=dp.get((nxt,used+t),0)+ways
    return accepted

def powers(a,b):
    s=lambda n:n*(n+1)//2
    s2=lambda n:n*(n+1)*(2*n+1)//6
    one=b-a+1
    A=(a+b)*one//2
    B=s2(b)-s2(a-1)
    C=s(b)**2-s(a-1)**2
    t=Fr(7*d,10*u)
    return one-t*A+t*t*B/2-t*t*t*C/6

jobs=[]
for r in range(1,48):
    cone=(3*r+29-2*ell)//5
    if cone<0:continue
    R=r+ell
    tau=u-(R*z)%u
    c=(R*z)//u
    for h in range(10):
        lo=count(h+75-r,min(cone,h+c-ell))
        hi=count(h+75-r,min(cone,h+c+1-ell))
        assert hi>=lo
        if lo:jobs.append([1,h,r,"low",lo])
        if hi>lo:jobs.append([(tau+d-1)//d,h,r,"high",hi-lo])
jobs.sort(key=lambda x:(x[0],x[1],x[2],x[3]))
nlabels=sum(g[4] for g in jobs)
assert nlabels==903697215
heap=[]
j=1; ix=0; done=0
blocks=[]; lower=Fr(0); heights=Counter()
while done<nlabels:
    if not heap and j<jobs[ix][0]:j=jobs[ix][0]
    assert j<=grid
    while ix<len(jobs) and jobs[ix][0]<=j:
        g=jobs[ix]
        heappush(heap,(g[1],g[0],g[2],g[3],ix))
        ix+=1
    h,release,r,kind,id=heappop(heap)
    future=jobs[ix][0] if ix<len(jobs) else grid+1
    n=min(jobs[id][4],future-j,grid-j+1)
    assert n>0
    last=j+n-1
    lower+=(1-Fr(1,2**40))*Fr(1,2**h)*powers(j,last)
    blocks.append([j,last,r,h,kind,n])
    heights[h]+=n
    jobs[id][4]-=n
    if jobs[id][4]:heappush(heap,(h,release,r,kind,id))
    done+=n
    j=last+1
assert len(blocks)==417 and j-1==1200223771
P=sum(1+(3*r+29-2*ell)//5 for r in range(1,48)
      if (3*r+29-2*ell)//5>=0)
assert P==249
cell=Fr(1071,25)*sum(Fr(1,2**h) for h in range(10))*P
assert cell==Fr(272812617,12800)
assert lower>F and lower>451*cell
print(json.dumps(dict(
 python=sys.version.split()[0],jobs=len(jobs),
 labels=nlabels,blocks=len(blocks),last=j-1,
 allocation_sha256=sha256(json.dumps(blocks,separators=(',',':')).encode()).hexdigest(),
 height_counts=dict(heights),
 exact_weight=str(lower),above_compulsory=str(lower-F),
 GLBS452_margin=str(lower-451*cell),P44=P,
 first=blocks[:3],final=blocks[-3:],
 status="INDEPENDENT EXACT FORMAL REPLAY; NO PHYSICAL INTEGER SOURCES"),
 sort_keys=True,indent=2))
