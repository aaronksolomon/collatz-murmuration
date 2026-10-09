#!/usr/bin/env python3
"""PINE03/10 fixed-point interval certificate. See matching preregistered run.md."""
from itertools import combinations_with_replacement
import hashlib
U=137528045312
R,E,M=53,90,1<<92
S,F=10**40,10**20
N=30
LOG_ERR=10**13  # 1e-27 at scale S: series tail + 30/S <1e-27
CENTER_ERR=10**10  # 1e-10 full-circle fraction, deliberately generous
ARC=F//4+2*CENTER_ERR+1

def ln_lower(a,b):
    assert 0<=3*a<=b
    num,den=a,b
    total=0
    for j in range(N):
        total+=(2*S*num)//((2*j+1)*den)
        num*=a*a
        den*=b*b
    return total

ln2=ln_lower(1,3)
assert 6*S//10<ln2<7*S//10

def phase_center(x):
    k=x.bit_length()-1
    lm=ln_lower(x-(1<<k),x+(1<<k))
    low=U*lm*F//(ln2+LOG_ERR)
    high=(U*(lm+LOG_ERR)*F+ln2-1)//ln2
    assert 0<=high-low<CENTER_ERR
    return ((low+high)//2)%F, high-low

def word_residues():
    out=[]
    inv=pow(pow(3,R),-1,M)
    all_count=0
    for pos in combinations_with_replacement(range(33),4):
        all_count+=1
        d=[0]*33
        for i in pos:d[i]+=1
        word=[1]*20+[2+v for v in d]
        bit,rho=0,0
        for e in word:
            rho=3*rho+(1<<bit)
            bit+=e
        assert bit==E and len(word)==R
        x=((3<<E)-rho)*inv%M
        out.append((x,pos))
    assert all_count==58905 and len(set(x for x,_ in out))==58905
    return sorted((x,p) for x,p in out if ((1<<76)-(1<<36)-1)<x<(1<<85)+(1<<45))

def arc_best(items):
    q=sorted((v,x,p) for x,v,p in items)
    n=len(q)
    if not n:return 0,[]
    q+= [(v+F,x,p) for v,x,p in q]
    j=0
    best=(0,[])
    for i in range(n):
        j=max(i,j)
        while j<i+n and q[j][0]-q[i][0]<ARC:j+=1
        if j-i>best[0]:best=(j-i,[(x,p) for _,x,p in q[i:j]])
    return best

def main():
    a=word_residues()
    digest=hashlib.sha256("".join(str(x)+"\n" for x,_ in a).encode()).hexdigest()
    phase={}
    errmax=0
    for x,_ in a:
        phase[x],e=phase_center(x)
        errmax=max(errmax,e)
    print("word_vectors",58905,"distinct_dyadic_residues",58905,
          "outer_source_candidates",len(a),"sha256",digest)
    print("fixedpoint_ln_scale",S,"phase_scale",F,
          "max_phase_interval_width",errmax,"inflated_arc",ARC)
    for h in range(5,10):
        lo=(1<<(71+h))-(1<<(31+h))
        hi=(1<<(76+h))+(1<<(36+h))
        w=[(x,p) for x,p in a if lo<x<hi]
        span=(1<<(75+h))//34+1
        j=0
        widthmax=0
        phasebest=(0,[])
        for i in range(len(w)):
            j=max(j,i)
            while j<len(w) and w[j][0]-w[i][0]<span:j+=1
            subset=w[i:j]
            widthmax=max(widthmax,len(subset))
            if len(subset)>=phasebest[0]:
                cand=arc_best([(x,phase[x],p) for x,p in subset])
                if cand[0]>phasebest[0]:phasebest=cand
        print("height",h,"eligible",len(w),"span",span,
              "max_window",widthmax,"max_joint_certified_outer",phasebest[0])
        print("witness_sources",[x for x,_ in phasebest[1]])
        print("witness_word_position_vectors",[list(p) for _,p in phasebest[1]])
    print("error_certificate N=30, t<=1/3, floor_error<N/S,")
    print("remainder <=9/(4*(2N+1)*3**(2N+1))<1e-27, hence")
    print("ln_bounds [L/S,(L+1e13)/S], verified phase widths")
    print("<1e-10, true arc<1/4 implies center arc<1/4+2e-10.")

if __name__=="__main__":main()
