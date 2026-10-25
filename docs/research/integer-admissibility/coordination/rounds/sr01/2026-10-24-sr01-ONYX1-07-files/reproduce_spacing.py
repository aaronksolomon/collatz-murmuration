#!/usr/bin/env python3
"""Read-only, standard-library reproduction of ONYX1/07's fixed spacing table.

Regenerates exactly the previously reviewed O6.3 prefix-free certificate.
Same-author reproduction, NOT independent peer mathematical verification.
The original executed/checked script, full diagnostics and logs are separately
preserved in the ONYX1/07 exact-evidence bundle.
"""
from collections import defaultdict
import hashlib
import json
from fractions import Fraction

LOW, HIGH, MHI, H = 605, 68052, 68028, 64
GAPS=(4,8,12,16,20,24)
EXPECTED="5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8"

def count(r,k):
    mod=1<<k
    first=r+mod*((LOW-r+mod-1)//mod)
    total=0
    for i in range(3):
        x=first+i*mod
        if x<=HIGH and x%3:
            total += 1+(HIGH-x)//(3*mod)
    return total

def cover():
    powers=[3**a for a in range(H+1)]
    inv=[pow(q,-1,1<<H) for q in powers]
    stack=[("11",2,2,5)]
    leaves=[]
    nodes=0
    while stack:
        w,k,a,p=stack.pop()
        nodes+=1
        assert nodes<=60000
        r=(-p*inv[a])&((1<<k)-1)
        v=count(r,k)
        if v==0:continue
        if (1<<k)>powers[a]:
            leaves.append(dict(word=w, count=v, action="contract"))
        elif k==H:
            lo=r+(1<<k)*((LOW-r+(1<<k)-1)//(1<<k))
            while lo%3==0:lo+=(1<<k)
            assert v==1
            leaves.append(dict(word=w,count=v,action="survive",x=lo))
        else:
            stack.append((w+"1",k+1,a+1,3*p+(1<<k)))
            stack.append((w+"0",k+1,a,p))
    leaves.sort(key=lambda q:q["word"])
    raw=("".join(json.dumps(q,sort_keys=True,separators=(",",":"))+"\n" for q in leaves)).encode()
    assert hashlib.sha256(raw).hexdigest()==EXPECTED
    assert nodes==47327 and len(leaves)==2077
    return leaves,nodes

def main():
    leaves,nodes=cover()
    domain={x for x in range(LOW,HIGH+1) if x%4==3 and x%3}
    assert len(domain)==11242
    death={}
    labels={}
    for q in leaves:
        w=q["word"];k=len(w)
        a=w.count("1")
        p=0
        for j,b in enumerate(w):
            if b=="1":p=3*p+(1<<j)
        r=(-p*pow(3**a,-1,1<<k))%(1<<k)
        initial=r+(1<<k)*((LOW-r+(1<<k)-1)//(1<<k))
        xs=[x for x in range(initial,HIGH+1,1<<k) if x%3]
        assert len(xs)==q["count"]
        for x in xs:
            assert x in domain and x not in death
            death[x]=k if q["action"]=="contract" else H+1
            labels[x]=(w,k,a)
    assert set(death)==domain
    dead=defaultdict(list)
    for x,k in death.items():
        if k<=H:dead[k].append(x)
    active=set(domain)
    pair={d:sum(x<=MHI and x+d in domain for x in domain) for d in GAPS}
    init=dict(pair)
    first_zero=None;first_spacing=None
    rows=[]
    for h in range(H+1):
        for x in dead[h]:
            for d in GAPS:
                if x<=MHI and x+d in active:pair[d]-=1
                if LOW<=x-d<=MHI and x-d in active:pair[d]-=1
            active.remove(x)
        order=sorted(active)
        gap=min((b-a for a,b in zip(order,order[1:])),default=None)
        total=sum(pair.values())
        if first_zero is None and total==0:first_zero=h
        if first_spacing is None and (gap is None or gap>24):first_spacing=h
        n=len(active);N=len(domain)
        exp=Fraction(sum(init.values())*n*(n-1),N*(N-1))
        rows.append((h,n,gap,*[pair[d] for d in GAPS],total,round(float(exp),3)))
    assert first_zero==first_spacing==61
    assert (len(active),gap,total)==(70,48,0)
    assert rows[60][1:3]==(88,24) and rows[60][-2]==2
    assert rows[61][1:3]==(83,48) and rows[61][-2]==0
    print("PASS; sha256", EXPECTED,"nodes",nodes,"leaves",len(leaves))
    print("First no branch pair",first_zero,"First ambient gap>24",first_spacing)
    print("h,N,min_gap,g4,g8,g12,g16,g20,g24,all_pairs,expected_thinning")
    for row in rows:
        print(",".join(map(str,row)))
    print("Last branch pairs at h=60:")
    for x in sorted(domain):
        if death[x]>60:
            for d in GAPS:
                if x<=MHI and x+d in domain and death[x+d]>60:
                    print(x,x+d,"d",d,"contract depths",death[x],death[x+d],
                          "odd counts",labels[x][2],labels[x+d][2])
if __name__=="__main__":main()
