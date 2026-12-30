import math
R2=math.sqrt(2.0); LO,HI=24,56; CAP=2.0**60
def fwd(a,b): return (a+b,(a+2*b+1)//2) if a&1 else (b,a//2)
def bwd(a,b): return (2*b,a) if (2*a+1)**2>8*b*b else (2*a-2*b+1,2*b-1-a)
starts=[]; i=0
for b in range(0,int(2**17/(2*R2))+3):
    a0=int(b*R2)-2
    for a in range(a0,a0+5):
        if a<0 or (a==0 and b==0): continue
        if (a+1)**2<2*b*b or 2*a*a>(2*b+1)**2: continue
        s=a+b*R2
        if not (2**16<s<=2**17): continue
        if i%13==0: starts.append((a,b))
        i+=1
tot={"f":[0]*64,"b":[0]*64}; mx={"f":0,"b":0}; und=0; steps={"f":0,"b":0}; hist={"f":{}, "b":{}}
for (a0,b0) in starts:
    for key,st in (("f",fwd),("b",bwd)):
        a,b=a0,b0; cnt=[0]*64; n=0; done=False
        while n<20000:
            a,b=st(a,b); n+=1
            assert a>=0 and b>=0
            s=a+b*R2
            if s>CAP: done=True; break
            cnt[int(math.log2(s))]+=1
        if not done: und+=1
        steps[key]+=n
        for j in range(LO,HI):
            tot[key][j]+=cnt[j]; mx[key]=max(mx[key],cnt[j]); hist[key][cnt[j]]=hist[key].get(cnt[j],0)+1
n=len(starts); nb=HI-LO
print("starts",n,"of",i,"band points; undecided",und)
for key in ("f","b"):
    m=sum(tot[key][LO:HI])/(n*nb)
    print(key,"mean visits per band %.4f"%m,"largest by one start in one band",mx[key],"mean steps %.1f"%(steps[key]/n),
          "share of (start,band) with zero visits %.4f"%(hist[key].get(0,0)/(n*nb)))
    print("  by band:"," ".join("%d:%.2f"%(j,tot[key][j]/n) for j in range(LO,HI,4)))
    print("  tail of the count: "+" ".join("%d:%d"%(k,hist[key][k]) for k in sorted(hist[key]) if k%8==0 or k>=40))
