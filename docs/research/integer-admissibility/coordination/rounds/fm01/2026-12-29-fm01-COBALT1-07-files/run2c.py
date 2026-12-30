from math import sqrt
r2=sqrt(2.0); h=0.9668
def step(a,b):
    return (a+b,(a+2*b+1)//2) if a&1 else (b,a//2)
for a0,b0 in [(1,1),(3,2),(11,8)]:
    pts=[]; a,b=a0,b0
    while True:
        pts.append((a,b)); a,b=step(a,b)
        if (a,b)==(a0,b0): break
    hs=[a+b*r2 for a,b in pts]; P=max(hs); cut=P**h
    low=sum(1/s for s in hs if s<cut); high=sum(1/s for s in hs if s>=cut)
    print("cycle of",(a0,b0),"length",len(pts),"least %.3f peak %.3f P^h %.3f"%(min(hs),P,cut),
          "mass below %.5f above %.5f ratio %.1f"%(low,high,low/high),"phases above",sum(1 for s in hs if s>=cut))
