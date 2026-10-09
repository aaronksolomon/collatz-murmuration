#!/usr/bin/env python3
"""FIR03/05 independent bounded closed-form and CRT audit; see preregistered run.md."""
import json
from math import comb

U=(1<<85)+(1<<45)
S59=[1,1,27,351,326,2625,2601,14974,66057,55177,187980,178893,489787,1116785,843944,1580345,1388293,2153308]
S58=[1116785,2151448,1580345,2532359,2153308]

def ceildiv(x,y):
    return -(-x//y)

def N(L,q):
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
               for j in range(ceildiv(L-q,2),(L+1)//2+1))

def stopping_audit():
    entries=[]
    for r,claimed in zip(range(30,48),S59):
        L=85-r
        q=(3*r-89)//5
        actual=N(L,q)
        assert actual==claimed,("S59 entry",r,L,q,actual,claimed)
        entries.append([r,L,q,actual])
    S=sum(row[-1] for row in entries)
    assert S==8081475
    assert 68*S<583575000
    check58=[N(85-r,(3*r-87)//5) for r in range(43,48)]
    assert check58==S58 and sum(check58)==9534245
    return {"entries":entries,"sum":S,"difference_mass_numerator":583575000-68*S,
            "ell58_last5":check58,"status":"MATCH"}

def words(ell,q):
    if q==0:
        yield ()
    elif q==1:
        for i in range(ell):
            yield ((i,1),)
    elif q==2:
        for i in range(ell):
            yield ((i,2),)
            for j in range(i+1,ell):
                yield ((i,1),(j,1))
    else: raise ValueError(q)

def H_incremental(ell,word):
    d=dict(word)
    a=0
    power=1
    for i in range(ell):
        e=d.get(i,0)
        a=3*a+4*power*((1<<e)-1)
        power<<=2+e
    return a

def H_sparse(ell,word):
    return sum(4*3**(ell-1-i)*(1<<(2*i+sum(e for j,e in word if j<i)))*((1<<d)-1)
               for i,d in word)

def crt_audit():
    groups=[]
    total=0
    survivor=None
    for ell in range(52,64):
        for q in range(3):
            E=2*ell+q
            m=1<<(E+2)
            inv3=pow(3**ell,-1,m)
            B=1<<(E+1)
            rmin=max(1,ceildiv(2*ell+5*q-29,3))
            rinfo=[]
            for r in range(rmin,48):
                t3=3**r
                period=m*t3
                bound=(t3*U//(1<<r))-2
                assert 0<bound<period
                rinfo.append((r,t3,period,bound,pow(t3,-1,m)))
            numwords=0
            numtests=0
            for w in words(ell,q):
                numwords+=1
                H=H_incremental(ell,w)
                assert H==H_sparse(ell,w),("H mismatch",ell,q,w)
                b=(H+B)*inv3 % m
                for r,t3,period,bound,inv in rinfo:
                    numtests+=1
                    # Y = -2+3^r t modulo 2^(E+2)3^r; unlike source author's CRT.
                    t=(b+2)*inv%m
                    y=(-2+t3*t)%period
                    assert y%m==b and (y+2)%t3==0
                    if 0<y<=bound:
                        survivor=[ell,q,r,w,y]
                        raise AssertionError(("SJC1 FALSIFIER",survivor))
            assert numwords==comb(ell+q-1,q)
            assert numtests==numwords*(48-rmin)
            groups.append([ell,q,rmin,numwords,numtests,0])
            total+=numtests
    assert total==323954 and len(groups)==36
    return {"groups":groups,"total":total,"survivors":0,"status":"MATCH"}

if __name__=="__main__":
    print(json.dumps({"S59":stopping_audit(),"SJC1":crt_audit()},indent=2))
