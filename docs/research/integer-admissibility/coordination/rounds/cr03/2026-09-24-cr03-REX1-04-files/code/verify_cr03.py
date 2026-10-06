#!/usr/bin/env python3
"""Independent exact verification of fixed CR03 claims; no network or search expansion."""
from __future__ import annotations
import argparse, hashlib, itertools as it, json, math, sys, time
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

COUNTS=Counter()
OUT=Path('.')

def ck(value: bool, label: str) -> None:
    COUNTS[label]+=1
    if not value: raise AssertionError(label)

def emit(kind: str, **values):
    row={'event':kind, **values}
    with (OUT/'progress.jsonl').open('a') as f:
        f.write(json.dumps(row,sort_keys=True)+'\n'); f.flush()
    print(json.dumps(row,sort_keys=True),flush=True)

def norm(value):
    if isinstance(value,F):
        if max(value.numerator.bit_length(),value.denominator.bit_length())<500:
            return str(value)
        return {'numerator_bits':value.numerator.bit_length(),'denominator_bits':value.denominator.bit_length(),
                'sha256':hashlib.sha256((hex(value.numerator)+'/'+hex(value.denominator)).encode()).hexdigest()}
    if isinstance(value,dict): return {str(k):norm(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)): return [norm(v) for v in value]
    return value

def row(n,u):
    m=[t*n//u for t in range(u+1)]
    a=[m[t+1]-m[t]-1 for t in range(u)]
    return m,a,(1<<n)-3**u

def legal(L,n):
    u=len(L); m,a,D=row(n,u)
    return L[0]==0 and all(v>=0 for v in L) and all(L[(t+1)%u]<=L[t]+a[t] for t in range(u))

def metadata(L,n):
    u=len(L); m,a,D=row(n,u)
    O=tuple(t for t in range(u) if L[(t+1)%u]>L[t])
    A=tuple(sorted({0,1,u-1}|set(O)|{(t+1)%u for t in O}))
    return tuple(sorted(Counter(L).items())), O,A, tuple(L[t] for t in A)

@lru_cache(maxsize=32)
def rho(L,n):
    u=len(L); val=0
    for t,h in enumerate(L): val=3*val+(1<<(t*n//u-h))
    return val

def numerators(L,n,need):
    """Cyclic odd numerators via exact affine recurrence, independently of a Green sum."""
    u=len(L); m,a,D=row(n,u); N=rho(L,n); initial=N; got={}
    if u>20000:
        # This fixture requires only a fixed head/tail neighborhood. Evaluate
        # those exactly; no claim of checking every unobserved cyclic edge.
        early={t for t in need if t<20};late=need-early
        if any(t<u-20 for t in late):raise ValueError('sparse fixture outside registered arcs')
        got[0]=N
        for t in range(max(early,default=0)):
            k=1+a[t]+L[t]-L[t+1];Q=3*N+D
            ck(Q%(1<<k)==0,'sparse_forward_numerator');N=Q>>k;got[t+1]=N
        N=initial
        for t in range(u-1,min(late,default=u)-1,-1):
            k=1+a[t]+L[t]-L[(t+1)%u];Q=(N<<k)-D
            ck(Q%3==0,'sparse_backward_numerator');N=Q//3;got[t]=N
        emit('sparse_numerators',n=n,u=u,checked_positions=len(got))
        return {t:got[t] for t in need}
    for t,h in enumerate(L):
        if t in need: got[t]=N
        k=1+a[t]+h-L[(t+1)%u]; Q=3*N+D
        ck(Q%(1<<k)==0,'cyclic_integer_numerators')
        N=Q>>k
    ck(N==initial,'cyclic_closure_numerator')
    return got

def rotated_sum(L,n,t):
    u=len(L); start=t*n//u-L[t]; val=0
    for j in range(u):
        s=(t+j)%u; pos=s*n//u-L[s]+(n if s<t else 0)-start
        val=3*val+(1<<pos)
    return val

def source(L): return tuple(F(1,1<<h) for h in L)
def mix(sources,weights):
    # Only finitely many source-level patterns occur; reuse their exact means.
    cache={}; ans=[]
    for t in range(len(sources[0])):
        key=tuple(s[t] for s in sources)
        if key not in cache:cache[key]=sum((w*v for w,v in zip(weights,key)),F(0))
        ans.append(cache[key])
    return tuple(ans)
def dotroot(y,n):
    v=F(0); u=len(y)
    # For our fixed fixtures all source entries have a common rational denominator.
    den=math.lcm(*(p.denominator for p in y)); N=0
    for t,p in enumerate(y): N=3*N+(1<<(t*n//u))*(p.numerator*(den//p.denominator))
    return F(N,den*((1<<n)-3**u))
def val2(q):
    if q<=0: raise ValueError('positive valuation argument required')
    return (q&-q).bit_length()-1

def word_num(w):
    N=0
    for j,b in enumerate(w):
        if b=='1': N=3*N+(1<<j)
    return N

def entrance(w): return (-word_num(w)*pow(3,-w.count('1'),1<<len(w)))%(1<<len(w))
def crt2(a,m,b,n): return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n)
def step(x): return (3*x+1)//2 if x%2 else x//2

def affine_arc(P,V):
    a=F(1<<len(V),3**V.count('1')); b=F(-word_num(V),3**V.count('1')); arr=[(a,b)]
    for bit in V+P:
        a,b=(3*a/2,(3*b+1)/2) if bit=='1' else (a/2,b/2)
        arr.append((a,b))
    threshold=max([F(0)]+[-b/a for a,b in arr]+[abs(d-b)/abs(c-a) for i,(a,b) in enumerate(arr) for c,d in arr[i+1:]])+1
    return arr,threshold

def actual_arc(P,V,x):
    q=F((1<<len(V))*x-word_num(V),3**V.count('1'))
    ck(q.denominator==1,'arc_integral_start'); cur=int(q); vals=[cur]
    for bit in V+P:
        ck(cur%2==int(bit),'arc_parity'); cur=step(cur); vals.append(cur)
    ck(vals[len(V)]==x,'arc_seam'); ck(all(q>0 and q%3 for q in vals),'arc_positive_units')
    ck(len(vals)==len(set(vals)),'arc_distinct')
    return vals

def lower_upper(y,heights):
    pts=sorted({F(1,1<<h) for h in heights})
    if not pts or y<pts[0] or y>pts[-1]: return None
    if len(pts)==1: return y*y,y*y
    lo=next(((a+b)*y-a*b for a,b in zip(pts,pts[1:]) if a<=y<=b))
    hi=(pts[0]+pts[-1])*y-pts[0]*pts[-1]
    return lo,hi

def profile_tigr(n,u,tri):
    L=[0]*u
    for t,h in zip((0,1,2,3,4,8,9,10,11,u-1),(0,0,1,1,2,0,1,1,2,0)):L[t]=h
    L[5:8]=tri
    rem=Counter({0:5,1:1,2:u-16}); rem.subtract(tri)
    L[12:u-1]=[h for h in (2,1,0) for _ in range(rem[h])]
    return tuple(L)

def profile_rabt(n,u,k):
    L=[1]*u; L[0]=L[1]=L[-1]=0
    for t in (4,5,12,13,19,20):L[t]=2
    for t in (6,7,14,15,21,22):L[t]=3
    for t in (16,17)[:k]:L[t]=2
    for t in (23,24)[:2-k]:L[t]=2
    return tuple(L)

def profile_cfox1(n,u,d): return tuple(int(2<=t<d or 9<=t<u+3-d) for t in range(u))

def profile_cfox2(n,u,s,d,blocks,b1,b2):
    A1,A2,B1,B2=blocks; p1=A1+b1*d; p2=A2+b2*d; q1=B1+(1-b1)*d; q2=B2+(1-b2)*d
    L=[0,0,1,1,2,2,3]+[0]*(u-7)
    for t in range(7,u-1):
        if t<=s: L[t]=3 if t<p1 else 2 if t<p2 else 1
        elif t==s+1:L[t]=2
        else:L[t]=3 if t<q1 else 2 if t<q2 else 1
    return tuple(L)

def scalar_gates(Ls,weights,n,x):
    u=len(Ls[0]); m,a,D=row(n,u); C,O,A,ha=metadata(Ls[0],n); c=dict(C); sigma=u-c.get(0,0); R=len(O)
    M=rho((0,)*u,n)
    ck((F(M)-D*x)*12>sigma*3**u,'rootloss_sigma');ck((F(M)-D*x)*9>R*3**u,'rootloss_rise')
    ell=((2*M+D-1)//D-1).bit_length()
    ck(c[0] <= (2*ell+1)*(3**ell) if F(R,c[0])>=F(1,3) else c[0]<2*ell+1,'entropy_sufficient')
    ck(x.denominator==1 and int(x)%4==3 and (4*int(x)-1)%3==0,'root_integral_pins')
    # Convex combination of actual legal stratum sources establishes the PS hull.
    ck(all(legal(L,n) and metadata(L,n)==metadata(Ls[0],n) for L in Ls),'same_record_support')
    ck(all(w>=0 for w in weights) and sum(weights)==1,'positive_hull_weights')
    ck(sum(w*F(rho(L,n),D) for L,w in zip(Ls,weights))==x,'hull_root')
    return M,ell

def verify_seed(Ls,weights,n,x,Y_target=None,s=None):
    u=len(Ls[0]); m,a,D=row(n,u); C,O,A,ha=metadata(Ls[0],n); h=dict(zip(A,ha)); y=mix([source(L) for L in Ls],weights)
    need=set(A)|{(t-1)%u for t in A}|{(t+1)%u for t in A}
    nums=[numerators(L,n,need) for L in Ls]
    # Fixed height at each original anchor makes actual odd-state numerators linear.
    xs={t:sum(w*F(ns[t],D) for w,ns in zip(weights,nums)) for t in A}
    ck(xs[0]==x,'shared_root')
    if s is not None: ck(xs[s]==Y_target,'shared_middle')
    ck(all(v.denominator==1 and int(v)>0 and int(v)%2 and int(v)%3 for v in xs.values()),'anchor_integer_odd_units')
    xi={t:int(v) for t,v in xs.items()}; ck(len(set(xi.values()))==len(A),'anchor_distinct')
    end=[]; nxt=[]; preds=[]; succs=[]
    for t in A:
        p=(t-1)%u; j=(t+1)%u
        ck(len({L[p] for L in Ls})==1,'fixed_predecessor_source')
        hp=Ls[0][p]; k=1+a[p]+hp-h[t]
        ck(k>=1 and (pow(2,k,9)*xi[t])%9 in (4,7),'predecessor_unit_filter')
        ck(y[p]==F(1,1<<hp),'predecessor_source')
        e=val2(3*xi[t]+1); hj=h[t]+1+a[t]-e; xj=(3*xi[t]+1)>>e
        ck(hj>=0,'successor_nonnegative');ck(y[j]==F(1,1<<hj),'successor_source')
        ck(all(L[j]==hj for L in Ls),'joint_supported_successors')
        if j in h: ck(h[j]==hj and xi[j]==xj,'anchored_successor_agreement')
        nxt.append(xj);preds.append((p,hp));succs.append((j,hj))
    ck(len(nxt)==len(set(nxt)),'oddnext_injection')
    for t in O:
        a0=xi[t]; ck(a0%2==1 and step(a0)%2==1,'observed_11')
        end.append(step(step(a0)))
    ck(len(end)==len(set(end)),'observed_end_injection')
    M,ell=scalar_gates(Ls,weights,n,x)
    # All selected profiles obey all neighbor filters, giving a shared legal support distribution.
    fixed={i for i in range(u) if len({L[i] for L in Ls})==1}
    ck(all(p in fixed for p,_ in preds+succs),'common_conditioned_distribution')
    # Every varying position uses adjacent levels; the quadratic lower hull is exactly attained.
    lower=F(0); moment=sum(F(count,1<<(2*height)) for height,count in C)
    patterns=Counter(tuple(L[t] for L in Ls) for t in range(u))
    for pat,count in patterns.items():
        hs=set(pat); ck(max(hs)-min(hs)<=1,'adjacent_varying_levels')
        mean=sum((w*F(1,1<<h) for w,h in zip(weights,pat)),F(0))
        lower+=count*lower_upper(mean,hs)[0]
    ck(lower==moment,'lower_moment_saturation')
    return {'anchors':[(t,xi[t]) for t in A],'endpoints':end,'original_rises':O,'histogram':C,'tau':weights,'ell0':ell,'M':M,'D':D,'xi':xi,'source':y}

def small():
    total=0; ngroups=0; conditions=0; narrow=0
    for n in range(5,17):
      for u in range(n//2+1,n):
        m,a,D=row(n,u)
        if math.gcd(n,u)!=1 or D<=1:continue
        profiles=[]
        def rec(L):
            if len(L)==u: profiles.append(tuple(L));return
            t=len(L)-1
            for q in range(L[-1]+a[t]+1):rec(L+[q])
        rec([0]); ck(len(profiles)*n==math.comb(n,u),'legal_count')
        total+=len(profiles); groups=defaultdict(list)
        for L in profiles:groups[metadata(L,n)].append(L)
        for key,ls in groups.items():
            C,O,A,ha=key
            if not O:continue
            ngroups+=1; h=dict(zip(A,ha)); H=max(dict(C)); c=Counter(dict(C));c.subtract(ha)
            cors=[]
            for p,q in zip(A,A[1:]+(u,)):
                if q-p>1: cors.append((p,q,h[p],h.get(q,0)))
            for L in ls:
                rebuilt=list(L)
                for p,q,hi,lo in cors:
                    cc=Counter(L[p+1:q]); ck(all(lo<=v<=hi for v in cc),'corridor_height_range')
                    rebuilt[p+1:q]=sorted(cc.elements(),reverse=True)
                ck(tuple(rebuilt)==L,'corridor_reconstruction')
            # Exact boundary-pair capacity check; each singleton corridor is counted once.
            choices=[]
            for p,q,hi,lo in cors:
                choices.append([(s,r) for s in range(lo,hi+1) for r in range(lo,s+1) if q-p-1>1 or s==r])
            expected={tuple((L[p+1],L[q-1]) for p,q,_,_ in cors) for L in ls}
            for sr in it.product(*choices):
                rem=c.copy(); demands=[]
                for (p,q,hi,lo),(s,r) in zip(cors,sr):
                    d=q-p-1;rem[s]-=1
                    if d>1:rem[r]-=1; demands.append((r,s,d-2))
                good=all(v>=0 for v in rem.values())
                if good:
                    good=all(sum(v for r,s,v in demands if aa<=r<=s<=bb)<=sum(rem[t] for t in range(aa,bb+1)) for aa in range(H+1) for bb in range(aa,H+1))
                ck(good==(sr in expected),'conditional_interval_hall');conditions+=1
            if all(hi-lo<=1 for p,q,hi,lo in cors):
                narrow+=1; cp=c.copy(); G=defaultdict(list)
                for j,(p,q,hi,lo) in enumerate(cors):
                    if hi==lo:cp[hi]-=q-p-1
                    else:G[hi].append((j,q-p-1))
                DD={hh:sum(d for j,d in cc) for hh,cc in G.items()}
                TT={hh:sum(DD.get(k,0) for k in range(1,hh+1))-sum(cp.get(k,0) for k in range(hh)) for hh in range(1,H+1)}
                for hh,cc in G.items():
                    for j,d in cc:
                        p,q,_,_=cors[j]; vals={sum(v==hh for v in L[p+1:q]) for L in ls}
                        lo=max(0,TT[hh]-sum(e for i,e in cc if i!=j));hi=min(d,TT[hh])
                        ck(vals==set(range(lo,hi+1)),'narrow_count_projection')
        emit('small_row',n=n,u=u,profiles=len(profiles),groups=len(groups))
    return {'profiles':total,'positive_rise_records':ngroups,'endpoint_assignments':conditions,'narrow_records':narrow}

def identities():
    paths=[('CFOX1','111101100101111','1010',27,1,478063),('TIGR1','111110100101111101','11010',81,10,3100447)]
    # RABT's P is generated from its exact published one-position list.
    pos={0,1,2,3,4,5,6,8,11,13,14,16,17,18,19,20,23,25,27,28,29,30,31}
    paths.append(('RABT1',''.join('1' if j in pos else '0' for j in range(32)),'110010',81,49,35134371967))
    results=[]
    for name,P,V,mod,res,xi in paths:
        ck(crt2(entrance(P),1<<len(P),res,mod)==xi,'crt_exact')
        arr,thr=affine_arc(P,V); actual=actual_arc(P,V,xi)
        ck(all(a*xi+b==v for (a,b),v in zip(arr,actual)),'affine_arc_exact')
        results.append({'name':name,'entrance':entrance(P),'rhoP':word_num(P),'rhoV':word_num(V),'CRT':xi,'Q':(1<<len(P))*mod,'threshold':thr,'states':len(actual)})
    w1=F(2,1<<17)*(27*(1<<11)+9*(1<<12)+3*(1<<14)+(1<<15))*F(3,8)
    w2=F(2,1<<28)*(9*(1<<23)+3*(1<<25)+(1<<26))*F(3,8)
    ck(w1==F(255,256) and w2==F(87,128),'WF_subunit_widths')
    tris=[(0,0,0),(2,0,0),(2,2,0),(2,2,2),(1,0,0),(2,1,0),(2,2,1)]
    for n,u in ((65,41),(485,306),(24727,15601)):
        m,a,D=row(n,u);Ls=[profile_tigr(n,u,t) for t in tris]; zz=[source(L) for L in Ls]
        ck(all(legal(L,n) and metadata(L,n)==metadata(Ls[0],n) for L in Ls),'TIGR_seven_sources')
        z0,z1,z2=zz[0],zz[4],zz[1];star=mix((z0,z2),(F(1,3),F(2,3)))
        ck(all(star[t]-z1[t]==(F(1,6) if t==u-5 else -F(1,6) if t==u-4 else 0) for t in range(u)),'TIGR_source_cancel')
        ck(dotroot(star,n)-F(rho(Ls[4],n),D)==F(9*(1<<n),512*D),'TIGR_root_width')
        hs=[set(L[t] for L in Ls) for t in range(u)]
        ck(hs[u-4]=={0,1},'TIGR_remote_projection')
        for tau in (F(1,4),F(1,2),F(3,4)):
            y=mix((z1,star),(1-tau,tau));ffs=[set(x) for x in hs]; ffs[5]={1}; ffs[12]={2}
            # Other filtered sites are already fixed for all seven generators or extreme.
            mom=sum(F(ct,1<<(2*h)) for h,ct in Counter(Ls[0]).items())
            bounds=[lower_upper(v,ff) for v,ff in zip(y,ffs)]
            ck(mom-sum(b[1] for b in bounds)==tau/24,'TIGR_upper_moment_gap')
            ck(sum(b[0] for b in bounds)<=mom,'TIGR_lower_passes')
        LR=[profile_rabt(n,u,k) for k in range(3)];zs=[source(L) for L in LR];zstar=mix((zs[0],zs[2]),(F(2,5),F(3,5)))
        ck(all(legal(L,n) and metadata(L,n)==metadata(LR[0],n) for L in LR),'RABT_three_sources')
        alt=list(LR[0]); A=set(metadata(LR[0],n)[2])
        for t in range(u):
            if t not in A:alt[t]=1
        for t in (15,16,17):alt[t]=3
        alt[7]=alt[8]=2
        ck(legal(alt,n) and metadata(alt,n)==metadata(LR[0],n) and alt[17]==3,'RABT_geometric_third_height')
        ck(dotroot(zstar,n)-F(rho(LR[1],n),D)==F((1<<36)*3**(u-24),60*D),'RABT_root_width')
        for tau in (F(1,4),F(1,2),F(3,4)):
            y=mix((zs[1],zstar),(1-tau,tau));mom=sum(F(ct,1<<(2*h)) for h,ct in Counter(LR[0]).items())
            low=sum(lower_upper(v,range(4))[0] for v in y)
            ck(low==mom,'RABT_zero_unfiltered_slack')
            low+=lower_upper(y[17],{1,3})[0]-lower_upper(y[17],range(4))[0]
            ck(low-mom==3*tau/160,'RABT_lower_moment_gap')
            ck(F(1,2)-y[17]==3*tau/20,'RABT_forbidden_mean')
        emit('identity_row',n=n,u=u,mixtures=6,full_integer_seed=False)
    return {'finite_paths':results,'WF_widths':[w1,w2],'rows':3,'rational_mixtures':18,'integer_row_witnesses':0}

def wide():
    n,u=24727,15601;s=7802;d=487;blocks=(354,6781,10771,12324);x=57888895;Y=212697263
    Ls=[profile_cfox2(n,u,s,d,blocks,*beta) for beta in ((0,0),(1,0),(0,1),(1,1))]
    m,a,D=row(n,u);Ns=[rho(L,n) for L in Ls];Zs=[rotated_sum(L,n,s) for L in Ls]
    ck(Ns[3]==Ns[1]+Ns[2]-Ns[0] and Zs[3]==Zs[1]+Zs[2]-Zs[0],'two_moment_rectangle')
    P,Q=Ns[1]-Ns[0],Ns[2]-Ns[0];U,V=Zs[1]-Zs[0],Zs[2]-Zs[0];det=P*V-Q*U
    t1=F((D*x-Ns[0])*V-Q*(D*Y-Zs[0]),det);t2=F(P*(D*Y-Zs[0])-(D*x-Ns[0])*U,det)
    ck(0<t1<1 and 0<t2<1,'Cramer_interior');w=[(1-t1)*(1-t2),t1*(1-t2),(1-t1)*t2,t1*t2]
    res=verify_seed(Ls,w,n,F(x),F(Y),s)
    expected=[57888895,86833343,130250015,195375023,293062535,439593803,659390705,212697263,319045895,478568843,77185193]
    ck([v for t,v in res['anchors']]==expected,'wide_published_anchors')
    ck(res['endpoints']==[195375023,439593803,989086058,478568843,717853265],'wide_published_endpoints')
    x7=(3*res['xi'][6]+1)>>val2(3*res['xi'][6]+1); e=val2(3*x7+1); h8=3+1+a[7]-e
    ck((x7,e,h8)==(494543029,5,-1),'wide_second_generation_failure')
    M=res.pop('M'); ell=((48*M+D+2*D-1)//(2*D)-1).bit_length()
    ck(ell==33 and n>11*ell-4,'wide_omitted_global_rejection')
    res.pop('xi');res.pop('source');res.pop('D');res['parameters']=[t1,t2];res['n']=n;res['u']=u;res['first_failure']={'x7':x7,'valuation':e,'height8':h8};res['global_ell']=ell
    return res

def narrow():
    n,u=301994,190537;x=F(355125545839);m,a,D=row(n,u)
    Ls=[profile_cfox1(n,u,d) for d in (5,6,7)];rs=[F(rho(L,n),D) for L in Ls];rstar=(4*rs[0]+3*rs[2])/7;tau=(x-rstar)/(rs[1]-rstar)
    ck(0<tau<1,'narrow_direct_CRT_fit');w=[4*(1-tau)/7,tau,3*(1-tau)/7]
    res=verify_seed(Ls,w,n,x)
    ck([v for t,v in res['anchors']]==[355125545839,532688318759,799032478139,568842457583,853263686375,473500727785],'narrow_published_anchors')
    ck(res['endpoints']==[1198548717209,1279895529563],'narrow_published_endpoints')
    ck(x>rstar>rs[0],'narrow_all_source_rejection_root')
    # Second backward support forces the d=5 completion; test finite arithmetic.
    Z=(16*int(x)-7)//9;ck(Z%3==1,'narrow_second_backwards_mod3')
    ck(F(D,3**u)>F(9,512*884736),'narrow_sufficient_gate_false')
    for key in ('M','D','xi','source'):res.pop(key)
    res['n']=n;res['u']=u;res['tau']=tau;res['sufficient_gate']=False;res['direct_fit']=True
    return res

def spacer():
    patterns=((0,0,0),(0,0,1),(1,0,0),(1,0,1),(1,1,0),(1,1,1))
    ck(sorted(9*a+6*b+8*c for a,b,c in patterns)==[0,8,9,15,17,23],'spacer_terminal_alphabet')
    rows=[]
    for n,u in ((65,41),(485,306),(24727,15601)):
        m,a,D=row(n,u);M=rho((0,)*u,n);ell=4
        while 3**ell*D<=64*M+23*D:ell+=1
        q=u-ell-1;ck(q>=2,'spacer_cutoff')
        U=[j-t for t,j in enumerate(m)]
        ceiling=tuple(U[t] if t<=q else 1 if t>=u-3 else 0 for t in range(u));ck(legal(ceiling,n),'spacer_ceiling')
        mods=3**ell;win=[]
        for tail in ((0,0,1),(1,1,1)):
            L=[0]*u;L[-3:]=tail
            rem=sum((1<<(m[t]-L[t]))*3**(u-1-t) for t in range(q+1,u))%mods
            c=rem*pow(2,-n,mods)%mods
            win.append(c>0 and c*D<=M)
        ck(not all(win),'spacer_two_windows_not_both')
        i=0 if not win[0] else 1;tail=((0,0,1),(1,1,1))[i]
        optional=[t for t in range(3,q+1) if a[t-1]]
        ck(len(optional)==U[q]-1,'spacer_cube_exponent')
        for mode in range(3):
            L=[0]*u
            for t in range(2,q+1): L[t]=1
            for j,t in enumerate(optional):L[t]+=int(mode==1 or mode==2 and j%2==0)
            L[-3:]=tail;L=tuple(L);N=rho(L,n)
            ck(legal(L,n) and all(h<=cap for h,cap in zip(L,ceiling)),'spacer_legal_contained')
            ck(N%D!=0,'spacer_nonzero_phase')
            ck(math.gcd(3**(u-3),1<<(n-5))==1,'spacer_unit_cell_gcd')
            S=F(M-N,4);E=S-3**(u-3);sig=sum(h>0 for h in L)
            ck(E>F((sig-4)*3**u,48),'spacer_exposure_bound')
            ck(sig==q+2*i and max(L)<=2,'spacer_count_height')
            ck(max(1+a[t]+L[t]-L[(t+1)%u] for t in range(u))<=4,'spacer_gap_bound')
            ck((N*pow(D,-1,8))%8==7,'spacer_three_parent_bits')
        rows.append({'n':n,'u':u,'ell':ell,'q':q,'cube_exponent':len(optional),'tail_index':i,'windows':win})
        emit('spacer_row',**rows[-1])
    return {'rows':rows,'profile_controls':9,'full_downset_enumeration':False}

def solve3(A,b):
    M=[list(map(F,r))+[F(v)] for r,v in zip(A,b)]
    for i in range(3):
        j=next(j for j in range(i,3) if M[j][i]);M[i],M[j]=M[j],M[i];s=M[i][i];M[i]=[q/s for q in M[i]]
        for j in range(3):
            if j!=i:
                s=M[j][i];M[j]=[a-s*b for a,b in zip(M[j],M[i])]
    return [r[-1] for r in M]

def moments():
    ds=[F(1),F(1,2),F(1,4)];A=[[1]*3,ds,[d*d for d in ds]];configs=[]
    for mask in range(1,8):
      hs={i for i in range(3) if mask>>i&1}
      for j in range(2,9):
        y=F(j,8);b=lower_upper(y,hs)
        if b:configs.append((hs,y,b))
    tested=0;feasible=0
    for (h0,y0,(l0,u0)),(h1,y1,(l1,u1)) in it.product(configs,repeat=2):
      for c0 in range(3):
       for c1 in range(3-c0):
        c=[c0,c1,2-c0-c1]
        if sum(F(k)*d for k,d in zip(c,ds))!=y0+y1:continue
        tested+=1;M2=sum(k*d*d for k,d in zip(c,ds))
        if l0+l1<=M2<=u0+u1:
            feasible+=1;v0=max(l0,M2-u1);v1=M2-v0
            pp=[solve3(A,[1,y0,v0]),solve3(A,[1,y1,v1])]
            ck(all(p>=0 for row in pp for p in row),'T3_nonnegative_rows')
            ck(all(not p or i in h for row,h in zip(pp,(h0,h1)) for i,p in enumerate(row)),'T3_allowed_support')
            ck(all(pp[0][i]+pp[1][i]==c[i] for i in range(3)),'T3_exact_column_counts')
    return {'row_configurations':len(configs),'first_moment_matched_cases':tested,'feasible_cases_constructed':feasible}


def main():
    global OUT
    ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['small','identities','wide','narrow','spacer','moments']);ap.add_argument('outdir',type=Path);args=ap.parse_args();OUT=args.outdir;OUT.mkdir(parents=True,exist_ok=True)
    sys.set_int_max_str_digits(0);start=time.monotonic();emit('start',stage=args.stage,python=sys.version.split()[0])
    try:
        result=globals()[args.stage]();status='passed'
    except Exception as exc:
        result={'error':repr(exc)};status='failed'
    report=norm({'stage':args.stage,'status':status,'seconds':time.monotonic()-start,'checks':dict(COUNTS),'result':result,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
    (OUT/(args.stage+'.json')).write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');emit('finished',stage=args.stage,status=status,seconds=report['seconds'],checks=sum(COUNTS.values()))
    if status!='passed':raise SystemExit(1)
if __name__=='__main__':main()
