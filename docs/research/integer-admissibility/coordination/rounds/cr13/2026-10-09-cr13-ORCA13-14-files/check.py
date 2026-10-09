#!/usr/bin/env python3
"""ORCA13/14 exact three-word same-root genuine middle-valuation check."""
from hashlib import sha256
from math import ceil, log
from random import Random

U,K,N,A,X=1836,358,2910,3,18151
B=ceil(log(U)**3)
count=U//B
lengths=[U//count+(j<U%count) for j in range(count)]
ends=[0]
for length in lengths:
    ends.append(ends[-1]+length)
quotas=[K*ends[j+1]//U-K*ends[j]//U for j in range(count)]
h0=int((K/U)*B/4)
quotas[0]-=h0
quotas[-1]+=h0
D=(1<<N)-3**U
assert D>0 and D%7==0 and sum(quotas)==K
hashes={
  2:"b7431db538439b2273f023d134731ca8910d772451ea8d37d3bc5c5e7f5be2e6",
  39:"64fc4820ca72b5f625e24b5b57d44c42cd389400a8ef37b6e88936f45067f376",
  41:"ab0b88035935110273d9aa90add56c7797a9ee56edf71f6771c6fc80f3bcb079"
}

def draw(rng):
    out=[]
    for length,quota in zip(lengths,quotas):
        selected=set(rng.sample(range(length),quota))
        out.extend(int(j in selected) for j in range(length))
    return out

def canonical(word):
    walk=best=shift=0
    for t,bit in enumerate(word):
        if walk>best:
            best,shift=walk,t
        walk+=U*bit-K
    assert walk==0
    b=word[shift:]+word[:shift]
    H=[0]
    ones=0
    for t,bit in enumerate(b,1):
        ones+=bit
        H.append(t*K//U-ones)
    assert min(H)>=0 and H[-1]==0
    return b,shift

def rho(b):
    total,exponent,p3=0,0,3**(U-1)
    for bit in b:
        total+=(1<<exponent)*p3
        exponent+=1+A*bit
        p3//=3
    assert exponent==N
    return total

def bigint_sha(value):
    return sha256(value.to_bytes(max(1,(value.bit_length()+7)//8),"big")).hexdigest()

def true_trajectory(x):
    exponents=[]
    first_one=None
    for t in range(U):
        if x==1 and first_one is None:
            first_one=t
        z=3*x+1
        v=(z&-z).bit_length()-1
        exponents.append(v)
        x=z>>v
    return exponents,x,first_one

def main():
    actual,terminal,hit1=true_trajectory(X)
    print("Python stdlib; row", (U,N,K,A),"root",X,
          "actual_first8",actual[:8],"first_hit_1",hit1,
          "terminal",terminal,"closed",terminal==X,flush=True)
    rng=Random(130513)
    for index in range(42):
        raw=draw(rng)
        if index not in hashes:
            continue
        b,shift=canonical(raw)
        assert bigint_sha(rho(b)%D)==hashes[index],index
        e=[1+3*bit for bit in b]
        mism=[t for t in range(U) if e[t]!=actual[t]]
        mid=[t for t in range(U)
             if ends[1]<=(shift+t)%U<ends[-2]]
        mid_set=set(mid)
        errors=[t for t in mism if t in mid_set]
        assert e[:2]==actual[:2]
        print("index",index,"rotation",shift,"word_sha256",
              sha256(bytes(b)).hexdigest(),"all_wrong",len(mism),
              "middle_sites",len(mid),"middle_wrong",len(errors),
              "first_bad",mism[0] if mism else None,
              "first_middle_bad",errors[0] if errors else None,flush=True)
    print("COMPLETE",flush=True)

if __name__=="__main__":
    main()
