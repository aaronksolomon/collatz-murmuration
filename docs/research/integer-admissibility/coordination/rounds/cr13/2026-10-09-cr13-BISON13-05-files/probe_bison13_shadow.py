"""BISON13/05: preregistered closed finite collar and absorption/R4 test."""
from __future__ import annotations
import math
import random
from collections import Counter

SEED = 131305

def mechanical(u, n):
    return sum((1 << (j*n//u))*pow(3,u-j-1) for j in range(u))

def canonical(b, k):
    u=len(b)
    w=best=cut=0
    for t,v in enumerate(b,1):
        w+=u*v-k
        if w>best: best,cut=w,t
    return b[cut:]+b[:cut]

def primitive(b):
    u=len(b)
    return all(not all(b[t]==b[t%d] for t in range(u))
               for d in range(1,u) if u%d==0)

def arrays(b,a,n):
    u=len(b); k=sum(b)
    E=[0]; A=[0]; L=[0]; count=0
    for t,v in enumerate(b,1):
        A.append(3*A[-1]+(1<<E[-1]))
        E.append(E[-1]+1+a*v)
        count+=v
        L.append(t*n//u-E[-1])
        assert L[-1]>=0 and count<=t*k//u
    assert E[-1]==n and L[-1]==0
    F=[0]; B=[0]
    for j in range(1,u+1):
        ev=1+a*b[u-j]
        F.append(F[-1]+ev)
        B.append((1<<ev)*B[-1]+pow(3,j-1))
    assert B[-1]==A[-1]
    return E,A,L,F,B

def r4(b,L,rm,D):
    u=len(b); packed=int(''.join(map(str,b*3)),2)
    s=0; p3=1
    for h in sorted(set(L[:-1])):
        while p3*D < (1<<(h+1))*rm:
            p3*=3; s+=1
        if s>=u: continue
        seen={}; mask=(1<<s)-1
        for t in range(u):
            if L[t]>h: continue
            end=u+t
            pat=(packed>>(3*u-end))&mask
            if pat in seen:
                return False,(h,s,seen[pat],t,format(pat,'0%db'%s))
            seen[pat]=t
    return True,None

def collar(u,n,D,rm,E,A,L,F,B,x):
    delta=A[-1]-D*x
    p3=[1]*(u+1)
    for j in range(1,u+1): p3[j]=p3[j-1]*3
    for j in range(u+1):
        fy=p3[j]*x+A[j]
        ry=(1<<F[u-j])*x-B[u-j]
        if not (8*D*fy > (1<<(j*n//u))*rm and
                D*fy < 2*(1<<(j*n//u))*rm):
            raise AssertionError(('forward band',u,j))
        base=(1<<L[j])*p3[u-j]*rm
        if not (8*D*ry>base and D*ry<2*base):
            raise AssertionError(('backward band',u,j))
        if fy*p3[u-j]-(1<<E[j])*ry != delta:
            raise AssertionError(('seam',u,j))
    return delta

def crt(b,a,E,A,F,B,lo,hi,s,t):
    u=len(b)
    q2=1<<(E[s]+1); q3=3**t
    r2=((1<<E[s])-A[s])*pow(3,-s,q2)%q2
    r3=B[t]*pow(1<<F[t],-1,q3)%q3
    J=q2*q3
    root=(r2+q2*((r3-r2)*pow(q2,-1,q3)%q3))%J
    if root<lo: root+=((lo-root+J-1)//J)*J
    if root>hi: return None
    x=root+((hi-root)//J)*J
    assert x>0 and x%2==1
    y=x
    for j in range(s):
        num=3*y+1; ev=1+a*b[j]
        assert num%(1<<ev)==0
        y=num//(1<<ev)
        assert y>0 and y%2==1
    z=x
    for j in range(t):
        num=(1<<(1+a*b[u-j-1]))*z-1
        assert num%3==0
        z=num//3
        assert z>0 and z%2==1
    return x,J

def absorbed_rows():
    beta=2*(math.log2(3)-1)
    chosen=[]
    for v in range(1,201):
        k=math.floor(beta*v)+1
        u=6*v; z=3*k; n=u+z
        eta=n-u*math.log2(3)
        if not(u>=24 and 0<z<u and 0<eta<1): continue
        D=(1<<n)-3**u
        if D<=0 or D%7: continue
        rm=mechanical(u,n)
        if 3*rm<=8*u*D: continue
        chosen.append((u,n,z,v,k,eta,D,rm))
        if len(chosen)==6: break
    return chosen

def main():
    rng=random.Random(SEED)
    count=Counter()
    for u,n in ((41,65),(306,485)):
        D=(1<<n)-3**u
        rm=mechanical(u,n)
        bits=[1]*(n-u)+[0]*(2*u-n)
        rng.shuffle(bits)
        b=canonical(bits,n-u)
        E,A,L,F,B=arrays(b,1,n)
        lo=(rm+4*D-1)//(4*D); hi=rm//(2*D)
        assert lo<=hi
        collar(u,n,D,rm,E,A,L,F,B,(lo+hi)//2)
        count['control_checked']+=1
    rows=absorbed_rows()
    print('absorbed rows',[(u,n,v,k,round(eta,8))
                          for u,n,z,v,k,eta,D,rm in rows])
    for u,n,z,v,k,eta,D,rm in rows:
        row_r4=row_crt=0
        first_fail=None
        for sample in range(12):
            b=[1]*k+[0]*(u-k)
            rng.shuffle(b)
            b=canonical(b,k)
            E,A,L,F,B=arrays(b,3,n)
            assert primitive(b) and min(L)==0
            lo=(rm+4*D-1)//(4*D); hi=rm//(2*D)
            assert lo<=hi
            for x in sorted(set((lo,(lo+hi)//2,hi))):
                collar(u,n,D,rm,E,A,L,F,B,x)
                count['all_phase_shadows']+=1
            count['absorption_words']+=1
            good,detail=r4(b,L,rm,D)
            if good:
                row_r4+=1;count['r4_pass']+=1
            elif first_fail is None: first_fail=detail
            for s,t in ((1,1),(2,2)):
                outcome=crt(b,3,E,A,F,B,lo,hi,s,t)
                if outcome is None:
                    count['crt_interval_misses']+=1
                    continue
                x,J=outcome
                delta=collar(u,n,D,rm,E,A,L,F,B,x)
                if delta==0: raise AssertionError('unexpected closing root')
                count['crt_pass']+=1
                row_crt+=1
                if good:
                    print('full_r4_and_crt',u,n,sample,s,t,x,J,delta,
                          ''.join(map(str,b)))
        print('row',(u,n,z),'r4_pass',row_r4,'crt_pass',row_crt,
              'first_r4_fail',first_fail)
    print('counts',dict(count))

if __name__ == '__main__':
    main()
