#!/usr/bin/env python3
"""Exact, bounded whole-profile periodic CR03-R1 discriminator (HAWK2/05)."""
from __future__ import annotations
from fractions import Fraction as F
from itertools import product
from collections import Counter
import json, sys, time

N, U = 65, 41
D = 2**N - 3**U
M = [t*N//U for t in range(U+1)]
A = [M[t+1]-M[t]-1 for t in range(U)]
C = [2**(1+a) for a in A]
RHO_MECH = sum(2**M[t]*3**(U-1-t) for t in range(U))
SCHEDULES = [(1,20,25),(1,10,13),(1,17,20)]
COUNTS = [20,18,24,14,28,10,32]
COUNTER = Counter()
START = time.monotonic()

def enc(v):
    if isinstance(v,F): return str(v.numerator) if v.denominator==1 else f'{v.numerator}/{v.denominator}'
    if isinstance(v,dict): return {str(k):enc(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)): return [enc(x) for x in v]
    return v

def checkpoint(o):
    print(json.dumps(enc(o),sort_keys=True),flush=True)

def tick(kind):
    COUNTER[kind]+=1
    if COUNTER['tuples']>200000 or COUNTER['geometry_ops']>5000000 or COUNTER['profiles']>1000:
        raise RuntimeError('registered operation cap reached')
    if time.monotonic()-START>43: raise RuntimeError('registered time checkpoint reached')

def v2(x):
    assert x>0
    return (x & -x).bit_length()-1

def oddnext(x): return (3*x+1)//(1<<v2(3*x+1))
def ceil(q): return -((-q.numerator)//q.denominator)
def ceil_ratio(a,b): return -((-a)//b)
def pow_horizon(mult, half=False):
    k=1
    while ((2**(k+1)*D < 2*mult*RHO_MECH+D) if half else (2**k*D < mult*RHO_MECH)):
        k+=1
    return k
B = pow_horizon(3,True)
ELL_H = pow_horizon(6,True)
ELL_0 = pow_horizon(2)

def entropy_pass(count,rise,b):
    assert count>0 and b>=1
    if 3*rise>=count: return count <= (2*b+1)*3**b
    # Exact clearing of the entropy exponent after raising to count.
    return rise**(2*rise*b)*(count-2*rise)**((count-2*rise)*b) <= (2*b+1)**count*count**(count*(b-1))

def profile_data(L,second):
    tick('profiles')
    assert len(L)==U and L[0]==L[1]==L[-1]==0
    assert all(L[(t+1)%U]<=L[t]+A[t] for t in range(U))
    rho=sum(2**(M[t]-L[t])*3**(U-1-t) for t in range(U))
    wn=[2*rho]
    for t in range(U):
        num=3*wn[-1]+D*(2-L[t])
        assert num%C[t]==0
        wn.append(num//C[t])
    assert wn[-1]==wn[0] and wn[second]%2==0
    rise=sum(max(0,L[(t+1)%U]-L[t]) for t in range(U))
    chi=sum(L[(t+1)%U]!=L[t] for t in range(U))
    lows=[sum(1+A[(t-1)%U] for t in range(U) if L[t]<=h) for h in (0,1)]
    gates={'G1': ELL_H>=N or N<=ELL_H+1+rise+(ELL_H-1)*chi}
    for h,low in enumerate(lows):
        gates[f'G17_{h}']=low<=h+B+1+rise+(h+B-1)*chi
        gates[f'G18_{h}']=2*(h+B)>=N or entropy_pass(low,rise,h+B)
    return {'L':L,'point':(rho,wn[second]//2),'low':lows,'chi':chi,'gates':gates}

def cross(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def hull(profiles):
    by={p['point']:p for p in profiles}
    pts=sorted(by)
    if len(pts)<2: return [(p,by[p]) for p in pts]
    lower=[];upper=[]
    for seq,out in [(pts,lower),(reversed(pts),upper)]:
        for p in seq:
            while len(out)>=2 and cross(out[-2],out[-1],p)<=0: out.pop()
            out.append(p)
    return [(p,by[p]) for p in lower[:-1]+upper[:-1]]

def slice_y(poly,x):
    if not poly:return None
    vals=[]
    for i,(p,_) in enumerate(poly):
        q=poly[(i+1)%len(poly)][0];tick('geometry_ops')
        if p[0]==x: vals.append(F(p[1]))
        if min(p[0],q[0])<x<max(p[0],q[0]):
            vals.append(F(p[1])+F(x-p[0],q[0]-p[0])*(q[1]-p[1]))
    return (min(vals),max(vals)) if vals else None

def convex_witness(poly,p):
    if not poly:return None
    if len(poly)==1:return [(F(1),poly[0][1])] if poly[0][0]==p else None
    if len(poly)==2:
        a,b=poly[0][0],poly[1][0]
        if cross(a,b,p):return None
        j=0 if a[0]!=b[0] else 1
        w=F(p[j]-a[j],b[j]-a[j])
        return [(1-w,poly[0][1]),(w,poly[1][1])] if 0<=w<=1 else None
    aa=poly[0][0]
    for i in range(1,len(poly)-1):
        tick('geometry_ops')
        bb,cc=poly[i][0],poly[i+1][0]
        det=cross(aa,bb,cc)
        wb=F(cross(aa,p,cc),det);wc=F(cross(aa,bb,p),det);wa=1-wb-wc
        if min(wa,wb,wc)>=0:
            return [(w,z) for w,z in [(wa,poly[0][1]),(wb,poly[i][1]),(wc,poly[i+1][1])] if w]
    return None

def make_tuple(x,s,sched):
    p,q=sched[1:]
    # The reviewed short-corridor theorem makes this actual middle trace necessary.
    xx=s;hh=0;kmid=0
    for t in range(p,q):
        e=v2(3*xx+1);hn=hh+1+A[t]-e
        if hn not in (0,1) or ((hn>hh)!=(t==p)):return None
        xx=(3*xx+1)//2**e;hh=hn
        if t+1<q: kmid+=hh
    if hh!=0:return None
    d={0:F(x),1:F(3*x+1,2),2:F(9*x+5,4),p:F(s),p+1:F(3*s+1,2),q:F(xx),q+1:F(3*xx+1,2),40:F(4*x-1,3)}
    if any(v.denominator!=1 or v<=0 or v.numerator%2!=1 or v.numerator%3==0 for v in d.values()):return None
    d={k:int(v) for k,v in d.items()}
    if len(set(d.values()))!=len(d):return None
    if any(d[t]%4!=3 for t in sched):return None
    if len({oddnext(v) for v in d.values()})!=len(d):return None
    return d,kmid

def profile_support_ok(prof,states,heights,x):
    L=prof['L']
    floors={19:3,31:2,55:1,67:4,91:0,103:1}
    if x%108 not in floors or max(L[38:40])<floors[x%108]:return False
    for t,X in states.items():
        hh=heights[t]+1+A[t]-v2(3*X+1)
        if hh!=L[(t+1)%U]:return False
        i=(t-1)%U;k=1+A[i]+L[i]-heights[t]
        if k<1 or (pow(2,k,9)*X)%9 not in (4,7):return False
    return True

def check_complete(mix,states,sched,c1):
    heights={t:int(t in {p+1 for p in sched}) for t in states}
    x=states[0]
    assert sum(w for w,p in mix)==1 and all(w>0 for w,p in mix)
    sigma=[sum(w*(2-p['L'][i]) for w,p in mix) for i in range(U)]
    ws=[F(2*x)]
    for i in range(U): ws.append((3*ws[-1]+sigma[i])/C[i])
    assert ws[-1]==ws[0]
    assert all(ws[t]*F(2**heights[t],2)==X for t,X in states.items())
    loss=RHO_MECH-D*x
    assert 12*loss>c1*3**U and 9*loss>3*3**U
    assert 2*ELL_0>=N or entropy_pass(U-c1,3,ELL_0)
    ext=dict(heights)
    for t,X in states.items():
        j=(t+1)%U;h=heights[t]+1+A[t]-v2(3*X+1)
        assert h>=0 and (j not in ext or ext[j]==h)
        ext[j]=h
        assert sigma[j]==F(2,2**h)
        assert ws[j]*F(2**h,2)==oddnext(X)
    ids=sorted(ext)
    var=0
    for i,p in enumerate(ids):
        q=ids[(i+1)%len(ids)];d=(q-p)%U
        assert ext[q]-ext[p]<=sum(A[(p+j)%U] for j in range(d))
        var+=max(0,ext[q]-ext[p])
    assert var<=3
    obs=Counter(ext[t] for t in ext if t not in states)
    fixed=Counter(heights.values())
    assert all(obs[h]<={0:U-c1,1:c1}[h]-fixed[h] for h in obs)
    assert len({(9*states[t]+5)//4 for t in sched})==3
    for w,p in mix:
        L=p['L']
        assert sum(L)==c1 and {t for t in range(U) if L[(t+1)%U]>L[t]}==set(sched)
        assert all(p['gates'].values()) and profile_support_ok(p,states,heights,x)
        # Caps, selected factors, and whole-profile legality are direct here.
        assert all(L[(t+2)%U]<=M[t+2]-M[t]-2 for t in sched)
    assert all(entropy_pass(1,3,d) for d in (1,2))
    return {'row':[N,U],'D':D,'rho_mechanical':RHO_MECH,'mechanical_root':F(RHO_MECH,D),
      'schedule':sched,'c1':c1,'anchors':states,'heights':heights,
      'extended_heights':ext,'extended_variation':var,'source_sigma':sigma,
      'normalized_green':ws[:-1],'b':B,'ell_H':ELL_H,'ell_0':ELL_0,
      'profiles':[{'weight':w,'high_positions':[i for i,h in enumerate(p['L']) if h],
        'point':p['point'],'low_counts':p['low'],'chi':p['chi'],'gates':p['gates']} for w,p in mix],
      'non_deterministic_positions':[i for i,s in enumerate(sigma) if s not in (1,2)],
      'oddnext':{t:oddnext(X) for t,X in states.items()},'cyclic_closure':True,
      'all_checked_R1_clauses':True}

def main():
    checkpoint({'type':'start','python':sys.version,'row':[N,U],'D':D,'mechanical_root':F(RHO_MECH,D),
       'b':B,'ell_H':ELL_H,'ell_0':ELL_0,'preregistered_records':21})
    assert D>1 and N<2*U and 0<N-U<U
    b=N-4;v=U-3;cg=5*3**(U-2)+2**(N-2)
    rho_lo=cg+12*(3**v-2**v)
    rho_hi=cg+12*sum(2**min(M[i+2]-2,b-v+i)*3**(v-1-i) for i in range(v))
    for sched in SCHEDULES:
      assert all(A[t]==1 for t in sched)
      bounds=[sched[1]-sched[0]-1,sched[2]-sched[1]-1,40-sched[2]-1]
      for c1 in COUNTS:
        fails=Counter();raw=[]
        for ks in product(*(range(1,b+1) for b in bounds)):
          if sum(ks)!=c1:continue
          L=[0]*U
          for p,k in zip(sched,ks):L[p+1:p+k+1]=[1]*k
          pr=profile_data(L,sched[1]);pr['ks']=ks;raw.append(pr)
        good=[p for p in raw if all(p['gates'].values())]
        if not good:
          checkpoint({'type':'record','schedule':sched,'c1':c1,'profiles':len(raw),'global_survivors':0,'counters':dict(COUNTER)})
          continue
        poly=hull(good)
        xmin=max(1,ceil_ratio(rho_lo,D),ceil_ratio(min(p['point'][0] for p in good),D))
        xmax=min(10000,RHO_MECH//D,rho_hi//D,max(p['point'][0] for p in good)//D)
        for x in range(xmin+(7-xmin)%24,xmax+1,24):
          tick('roots')
          loss=RHO_MECH-D*x
          if 12*loss<=c1*3**U or 9*loss<=3*3**U:fails['root_loss']+=1;continue
          if not (2*ELL_0>=N or entropy_pass(U-c1,3,ELL_0)):fails['old_entropy']+=1;continue
          sy=slice_y(poly,D*x)
          if sy is None:continue
          lo=ceil(sy[0]/D);hi=(sy[1]/D).__floor__()
          for s in range(lo+(3-lo)%4,hi+1,4):
            tick('tuples')
            if s<=0 or s%3==0:fails['second_unit']+=1;continue
            data=make_tuple(x,s,sched)
            if data is None:fails['anchor_or_middle']+=1;continue
            states,kmid=data
            heights={t:int(t in {p+1 for p in sched}) for t in states}
            supported=[p for p in good if p['ks'][1]==kmid and profile_support_ok(p,states,heights,x)]
            if not supported:fails['joint_support']+=1;continue
            mix=convex_witness(hull(supported),(D*x,D*s))
            if mix is None:fails['supported_polygon']+=1;continue
            cert=check_complete(mix,states,sched,c1)
            cert.update(type='first_complete_candidate',counters=dict(COUNTER),elapsed=time.monotonic()-START)
            checkpoint(cert)
            return
        checkpoint({'type':'record','schedule':sched,'c1':c1,'profiles':len(raw),'global_survivors':len(good),'failures':dict(fails),'counters':dict(COUNTER)})
    checkpoint({'type':'terminal_no_candidate','counters':dict(COUNTER),'elapsed':time.monotonic()-START})

if __name__=='__main__':
    try:main()
    except Exception as e:
        checkpoint({'type':'failure','error':repr(e),'counters':dict(COUNTER),'elapsed':time.monotonic()-START})
        raise
