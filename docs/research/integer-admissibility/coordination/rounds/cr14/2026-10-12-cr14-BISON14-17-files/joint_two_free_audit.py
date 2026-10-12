#!/usr/bin/env python3
"""BISON14/17: exact preregistered C1 and Q27 scalar-completion audit."""
import json
from math import isqrt
from math import prod

def v2(y): return (y & -y).bit_length()-1

def calc(name,x,e,lengths):
    assert len(x)==len(e)==sum(lengths)
    assert all(v>0 and v%2 and v%3 for v in x)
    assert all(v2(3*v+1)==a for v,a in zip(x,e))
    u,n=len(x),sum(e)
    assert (1<<n)>3**u
    blocks=[];start=0
    for r in lengths:
        xx=x[start:start+r]; ee=e[start:start+r]; start+=r
        assert all((3*xx[i]+1)//(1<<ee[i])==xx[i+1] for i in range(r-1))
        P=1<<sum(ee); A=3**r; E=0;B=0
        for j,a in enumerate(ee):
            B+=(1<<E)*3**(r-j-1);E+=a
        z=(3*xx[-1]+1)//(1<<ee[-1])
        assert P*z==A*xx[0]+B
        blocks.append(dict(P=P,A=A,B=B,x=xx[0],z=z,length=r))
    R=prod(z["z"] for z in blocks[2:]); S=prod(z["x"] for z in blocks[2:])
    T=sum(z["z"]-z["x"] for z in blocks[2:])
    a,b=blocks[0],blocks[1]
    L=S*a["P"]*b["P"]-R*a["A"]*b["A"]
    assert L>0
    M=R*S*a["B"]*b["B"]
    alpha=a["P"]-a["A"]; beta=b["P"]-b["A"]
    C=a["B"]*(S*b["P"]-R*b["A"])+b["B"]*(S*a["P"]-R*a["A"])+L*T
    d=S*b["P"]*a["x"]-R*b["A"]*a["z"]
    dp=S*a["P"]*b["x"]-R*a["A"]*b["z"]
    assert d>0 and dp>0 and d%2 and dp%2 and d*dp==M
    assert (a["P"]*d+R*b["A"]*a["B"])%L==0
    assert (b["P"]*dp+R*a["A"]*b["B"])%L==0
    assert (a["P"]*d+R*b["A"]*a["B"])//L==a["x"]
    assert (b["P"]*dp+R*a["A"]*b["B"])//L==b["x"]
    assert prod(z["z"] for z in blocks)==prod(z["x"] for z in blocks)
    mom=sum(z["z"]-z["x"] for z in blocks)
    assert C-alpha*d-beta*dp==L*mom
    disc=C*C-4*alpha*beta*M
    assert disc>=0
    sq=isqrt(disc)
    if mom==0:
        assert sq*sq==disc and sq==abs(alpha*d-beta*dp)
    return dict(name=name,u=u,n=n,D=(1<<n)-3**u,blocks=blocks,
                R=R,S=S,T=T,Lambda=L,M=M,alpha=alpha,beta=beta,C=C,
                discriminant=disc,root_floor=sq,is_square=(sq*sq==disc),
                lower_square=sq*sq,upper_square=(sq+1)**2,
                observed_d=d,observed_dprime=dp,
                observed_moment=mom,
                observed_quadratic=alpha*d*d-C*d+beta*M)
def main():
    c1x=[175,263,395,593,445,167,251,377,283,221,83,125,47,71,107,161,121]
    c1e=[1,1,1,2,3,1,1,2,1,3,1,3,1,1,1,2,2]
    qx=[7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,
        481,361,271,143,215,323,485,221,83,125,17]
    qe=[1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,2,2,1,1,1,1,4,3,1,3,2]
    print(json.dumps([calc("C1",c1x,c1e,[9,1,7]),
                      calc("Q27",qx,qe,[2,5,9,3,4,3,1])],indent=2,sort_keys=True))
if __name__=="__main__":main()
