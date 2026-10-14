#!/usr/bin/env python3
"""DENALI01/32: deterministic bounded preregistered template-count sanity checks."""
import json,math,sys
ROWS=[(65,41,24),(485,306,179)]
LENS=(8,16,32,64)

def priority(r):
    return ((137*r+19)%997, r)

def rank_sets(C):
    R=range(1,C)
    def localmin(r):
        return all(priority(r)<priority(s) for s in (r-1,r+1) if 1<=s<C)
    return {
        'empty':[],
        'alternating':[r for r in R if r%2==1],
        'third':[r for r in R if r%3==1],
        'priority_local_min':[r for r in R if localmin(r)],
    }

def all_windows_count(centers,n,b):
    # candidates have five consecutive circular physical coordinates
    maxcount=-1;where=-1
    for start in range(n):
        active=set((start+i)%n for i in range(b))
        count=sum(any((p+j)%n in active for j in range(5)) for p in centers)
        if count>maxcount:
            maxcount=count;where=start
    return maxcount,where

def rows():
    results=[]
    for n,u,z in ROWS:
        assert math.gcd(u,z)==1 and n==u+z and 2*z>u and 5*z<=3*u and (1<<n)>3**u
        C=2*z-u
        inv=pow(z,-1,u)
        a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
        mech=''.join('1'+'0'*g for g in a)
        assert len(mech)==n and mech.count('1')==u
        eligible={}
        for r in range(1,C):
            t=(r*inv)%u
            assert 2<=t<u
            assert (a[t-2],a[t-1],a[t])==(1,1,0),(n,u,z,r,t,a[t-2:t+1])
            start=(t-2)+((t-2)*z)//u
            assert mech[start:start+5]=='10101',(r,t,start,mech[start:start+5])
            eligible[r]=(t,start)
        # universal template count checks independent of gadget selection
        ecounts={}
        for b in LENS:
            maxcount,start=all_windows_count([s for t,s in eligible.values()],n,b)
            assert maxcount <= b//8+8,(n,u,b,maxcount,start)
            ecounts[str(b)]={'maximum':maxcount,'start':start,'bound':b//8+8}
        configs=[]
        for name,S in rank_sets(C).items():
            assert all(abs(r-s)>1 for r,s in zip(S,S[1:])),(name,S)
            L=[0]*(u+1)
            for r in S:
                t,start=eligible[r]
                assert L[t-1]==0 and L[t]==0
                L[t-1]=1;L[t]=2
            g=[a[t]+L[t]-L[t+1] for t in range(u)]
            assert all(x>=0 for x in g) and sum(g)==z
            bits=''.join('1'+'0'*x for x in g)
            assert len(bits)==n and bits.count('1')==u
            expected_odd_positions=[t+((t*z)//u)-L[t] for t in range(u)]
            actual_positions=[i for i,b in enumerate(bits) if b=='1']
            assert actual_positions==expected_odd_positions,(n,u,name)
            for r in S:
                t,start=eligible[r]
                assert bits[start:start+5]=='11100',(name,r,t,start,bits[start:start+5])
            hamming=sum(x!=y for x,y in zip(bits,mech))
            assert hamming==2*len(S),(name,hamming,S)
            pf={}
            for b in LENS:
                nfact=len({''.join(bits[(i+j)%n] for j in range(b)) for i in range(n)})
                bound=(b+9)*2**(math.ceil(b/8)+8)
                assert nfact<=bound,(n,name,b,nfact,bound)
                pf[str(b)]=nfact
            omega=[(1<<(t+(t*z)//u))*3**(u-1-t) for t in range(u)]
            rho=sum(omega[t]//(1<<L[t]) for t in range(u))
            D=(1<<n)-3**u
            configs.append(dict(name=name,selected=len(S),hamming=hamming,nonzero_height_sites=sum(x>0 for x in L),
                                factor_counts=pf,exact_D_divisibility=(rho%D==0)))
        results.append(dict(row=[n,u,z],C=C,eligible=len(eligible),all_window_eligible_counts=ecounts,configurations=configs))
    return results

if __name__=='__main__':
    print(json.dumps({'script':'rp01_template_count_probe.py','python':sys.version.split()[0],
                      'tested_rows':ROWS,'results':rows(),
                      'domain_note':'Finite sanity check of original-root legal templates; no asymptotic/Collatz inference'},indent=2))
