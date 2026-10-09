"""CR13 RAVEN13/13: bounded exact sparse-seam all-phase guards check."""
from __future__ import annotations
from fractions import Fraction
from math import floor, ceil
from collections import Counter

ROWS=((41,65),(306,485))
WIDTHS=(500,1000,2000,4000,8000)
MAX_CANDIDATES=500

def word(u,n,mode):
    k=n-u
    q=lambda t:(t*k)//u
    c=[q(t+1)-q(t) for t in range(u)]
    H=[0]*(u+1)
    if mode=='pulses':
        eligible=[s for s in range(1,u-2) if c[s]==1 and c[s+1]==0]
        # well separated; 12 pulses
        for s in eligible[::max(1,len(eligible)//12)][:12]:
            H[s+1]=1
    elif mode=='plateau':
        first=next(i for i in range(u-2) if c[i]==1)
        last=max(i for i in range(first+2,u-1) if c[i]==0)
        for t in range(first+1,last+1):H[t]=1
    else:raise ValueError(mode)
    b=[c[t]+H[t]-H[t+1] for t in range(u)]
    assert all(v in (0,1) for v in b), (mode,b)
    assert sum(b)==k and max(H)<=1 and H[0]==H[u]==0
    return tuple(1+v for v in b),tuple(H),sum(h>0 for h in H[:-1])

def calc(u,n,mode):
    e,H,sigma=word(u,n,mode)
    D=(1<<n)-pow(3,u)
    assert D>0
    rho=0;E=0
    for t in range(u):
        rho += (1<<E)*pow(3,u-1-t); E+=e[t]
    assert E==n
    q0=Fraction(rho,D)
    qs=[q0]
    for t in range(u): qs.append((3*qs[-1]+1)/(1<<e[t]))
    assert qs[-1]==q0
    mrho=sum((1<<((t*n)//u))*pow(3,u-1-t) for t in range(u))
    M=Fraction(mrho,D)
    minmargin=min( (1<< (H[t]+1))*M-qs[t] for t in range(u))
    return e,H,D,qs,M,sigma,minmargin

def crt(r2,m2,r3,m3):
    return (r2 + m2*((r3-r2)*pow(m2,-1,m3)%m3))%(m2*m3)

def residue(e,u,a,m,b):
    Es=0;A=0
    for k in range(a,a+m):
        A=3*A+(1<<Es); Es+=e[k]
    m2=1<<(Es+1)
    r2=((1<<Es)-A)*pow(3,-m,m2)%m2
    Fs=0;B=0
    for j in range(1,b+1):
        ee=e[(a-j)%u]
        B=(1<<ee)*B+pow(3,j-1);Fs+=ee
    m3=pow(3,b)
    r3=B*pow(2,-Fs,m3)%m3
    return crt(r2,m2,r3,m3),m2*m3

def successors(e,x,a,m):
    vals=[x]
    for t in range(a,a+m):
        v=3*vals[-1]+1
        ee=e[t]
        if v%(1<<ee): return None
        v//=1<<ee
        if v<=0 or v%2==0:return None
        vals.append(v)
    return vals

def backwards(e,x,u,a,b):
    vals=[x]
    for j in range(1,b+1):
        v=((1<<e[(a-j)%u])*vals[-1]-1)
        if v%3:return None
        v//=3
        if v<=0 or v%2==0:return None
        vals.append(v)
    return vals

def candidate_in_interval(res,mod,low,high):
    # low,high Fractions, open
    first=(low.numerator//low.denominator)+1
    # find first value >= first in progression
    start=first+((res-first)%mod)
    curr=start
    n=0
    while Fraction(curr)<high and n<MAX_CANDIDATES:
        yield curr
        curr+=mod;n+=1

def test(u,n,mode,W,b=1,m=2,first_div=100):
    e,H,D,qs,M,sigma,minmargin=calc(u,n,mode)
    seen=set();states=[None]*u
    seam_by_prev=[];starts=[];mods=[]
    blocks=[(a,min(m,u-a)) for a in range(0,u,m)]
    for block_i,(a,mcur) in enumerate(blocks):
        r,mod=residue(e,u,a,mcur,b)
        mods.append(mod)
        if block_i==0:
            low=qs[a];high=qs[a]+Fraction(W,first_div)
        else:
            low=qs[a]+Fraction(W,2);high=qs[a]+W
        selected=None
        for x in candidate_in_interval(r,mod,low,high):
            path=successors(e,x,a,mcur)
            back=backwards(e,x,u,a,b)
            if path is None or back is None:continue
            if any(not (qs[t]<y<(1<<(H[t]+1))*M) for t,y in zip(range(a,a+mcur),path[:-1])):continue
            # Genuine (detached) seam successor and guard predecessors must
            # separately respect the same phase-specific physical caps.
            nextphase=(a+mcur)%u
            if not (qs[nextphase]<path[-1]<(1<<(H[nextphase]+1))*M):continue
            if any(not (qs[(a-j)%u]<v<(1<<(H[(a-j)%u]+1))*M)
                   for j,v in enumerate(back)):continue
            if any(y in seen for y in path[:-1]):continue
            if len(set(path[:-1]))<mcur:continue
            if block_i>0 and x==seam_by_prev[-1]:continue
            if block_i==len(blocks)-1 and path[-1]==states[0]:continue
            selected=(x,path,back)
            break
        if selected is None:
            return {'success':False,'block':block_i,'blocks':len(blocks),'a':a,'mod':mod,
                    'W':W,'M':float(M),'root':float(qs[0]),'sigma':sigma,
                    'minmargin':float(minmargin)}
        x,path,back=selected
        starts.append(x)
        for t,y in zip(range(a,a+mcur),path[:-1]):
            states[t]=y;seen.add(y)
        seam_by_prev.append(path[-1])
    assert len(seen)==u and all(v is not None for v in states)
    seams=[]
    for block_i,(a,mcur) in enumerate(blocks):
        t=a+mcur-1; t_next=(t+1)%u
        d=(1<<e[t])*states[t_next]-3*states[t]-1
        assert d !=0, (a,mcur)
        assert d%((1<<(e[t]+1))*3**b)==0,(a,mcur,d)
        assert abs(d)<56*W
        seams.append(d)
    for t in range(u):
        y=3*states[t]+1
        assert ((y & -y).bit_length()-1)==e[t],(t,e[t])
        assert states[t]%2 and states[t]%3
    return {'success':True,'u':u,'n':n,'D':D,'W':W,'mode':mode,'sigma':sigma,
            'M':float(M),'minmargin':float(minmargin),'q0':float(qs[0]),
            'num_blocks':len(blocks),'max_mod':max(mods),'min_mod':min(mods),
            'x0':states[0],'x0_min':states[0]==min(states),
            'max_defect':max(abs(d) for d in seams),
            'min_defect':min(abs(d) for d in seams),
            'positive_defects':sum(d>0 for d in seams),
            'all_distinct':True,'first_block_root':starts[0],
            'first10_e':''.join(map(str,e[:10])),
            'first10_H':''.join(map(str,H[:10]))}

if __name__=='__main__':
    for u,n in ROWS:
        for mode in ['pulses','plateau']:
            e,H,D,qs,M,sigma,mm=calc(u,n,mode)
            print('row',u,n,mode,'sigma',sigma,'M',float(M),'q0',float(qs[0]),'minmargin',float(mm))
            for W in WIDTHS:
                result=test(u,n,mode,W)
                print(' ',W,result if result['success'] else {k:result[k] for k in ('success','block','a','mod','minmargin')})
                if result['success']:break

if __name__=='__main__':
    print('STRONGER PRE-REGISTERED b=2 CASES')
    for W in (10000,20000):
        r=test(306,485,'plateau',W,b=2,m=3,first_div=10)
        print('b=2', W, r if r['success'] else {k:r[k] for k in ('success','block','a','mod','minmargin')}
