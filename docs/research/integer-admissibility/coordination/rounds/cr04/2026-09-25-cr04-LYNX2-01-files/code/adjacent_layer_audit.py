#!/usr/bin/env python3
"""Exact LYNX2 L2/L3 certificates; SciPy proposes splits, Fraction verifies them."""
from __future__ import annotations
import argparse, json, math, platform, random, time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import linprog
from asymmetric_code_audit import CASES, legal

SEED=7432026

def decision(p,q,r,s,V):
    m=len(p);z=[a+b for a,b in zip(p,q)]
    assert all(a>=0 and b>=0 and a+b<=1 for a,b in zip(p,q))
    assert s*sum(p)==r*sum(q)
    tau=sum(p)/r;ell=tau.numerator//tau.denominator;lam=tau-ell
    if tau>m//(r+s):
        c=[1]*(2*m);rhs=(r+s)*(m//(r+s));kind='layer_cap'
    elif not lam:
        return True,None
    else:
        for kind,v,k in [('p',p,r),('q',q,s),('z',z,r+s)]:
            if sum(min(x,lam) for x in v)>=lam*k*(ell+1): continue
            inds=[i for i,x in enumerate(v) if x>lam];h=len(inds)
            assert k*ell<h<k*(ell+1)
            cv=[k*(ell+1)-h if i in inds else -(h-k*ell) for i in range(m)]
            rhs=k*ell*(k*(ell+1)-h)
            c=(cv+[0]*m) if kind=='p' else ([0]*m+cv) if kind=='q' else cv+cv
            break
        else: return True,None
    attained=int(np.max(V@np.asarray(c,dtype=np.int64)))
    value=sum((a*b for a,b in zip(c,p+q)),F(0))
    assert attained<=rhs and value>rhs
    return False,{'kind':kind,'coefficients':c,'rhs':rhs,'legal_max':attained,
                  'target_value':str(value),'gap':str(value-rhs)}

def decompose_table(p,q,P,Q):
    """Exact finite decomposition of a 3-by-m transportation table."""
    m=len(p);M=[p.copy(),q.copy(),[1-a-b for a,b in zip(p,q)]]
    counts=[P,Q,m-P-Q];seats=[c for c,k in enumerate(counts) for _ in range(k)]
    gamma=F(1);out=[];steps=0
    while gamma:
        matched=[-1]*m
        def augment(i,seen):
            for j,c in enumerate(seats):
                if j in seen or not M[c][i]: continue
                seen.add(j)
                if matched[j]<0 or augment(matched[j],seen):
                    matched[j]=i;return True
            return False
        for i in range(m): assert augment(i,set()),'transportation matching failure'
        colors=[-1]*m
        for j,i in enumerate(matched): colors[i]=seats[j]
        delta=min(M[colors[i]][i] for i in range(m))
        assert 0<delta<=gamma
        for i in range(m): M[colors[i]][i]-=delta
        gamma-=delta;steps+=1
        assert steps<=3*m
        row=tuple([int(c==0) for c in colors]+[int(c==1) for c in colors])
        out.append((delta,row))
    assert all(x==0 for row in M for x in row)
    return out

def construct(p,q,r,s):
    m=len(p);z=[a+b for a,b in zip(p,q)];tau=sum(p)/r
    ell=tau.numerator//tau.denominator;lam=tau-ell
    if not lam: dist=decompose_table(p,q,r*ell,s*ell)
    else:
        lower=[max(F(0),x-(1-lam)) for x in z]
        upper=[min(x,lam) for x in z]
        E=np.zeros((2,2*m));E[0,:m]=1;E[1,m:]=1
        d=[lam*r*(ell+1),lam*s*(ell+1)]
        A=np.zeros((2*m,2*m));b=[]
        for i in range(m):
            A[2*i,i]=A[2*i,m+i]=1
            A[2*i+1,i]=A[2*i+1,m+i]=-1
            b.extend([float(upper[i]),-float(lower[i])])
        res=linprog(np.zeros(2*m),A_ub=A,b_ub=b,A_eq=E,b_eq=list(map(float,d)),
                    bounds=[(0,float(x)) for x in p+q],method='highs')
        assert res.success,'shared-layer LP failed'
        denom=math.lcm(*(x.denominator for x in p+q+[lam]))
        exact=[F(round(float(x)*denom),denom) for x in res.x]
        a,bp=exact[:m],exact[m:]
        assert sum(a)==d[0] and sum(bp)==d[1]
        for i in range(m):
            assert 0<=a[i]<=p[i] and 0<=bp[i]<=q[i]
            assert lower[i]<=a[i]+bp[i]<=upper[i]
        high=decompose_table([x/lam for x in a],[x/lam for x in bp],r*(ell+1),s*(ell+1))
        low=decompose_table([(x-y)/(1-lam) for x,y in zip(p,a)],
                            [(x-y)/(1-lam) for x,y in zip(q,bp)],r*ell,s*ell)
        dist=[(lam*w,v) for w,v in high]+[((1-lam)*w,v) for w,v in low]
    merged={}
    for w,v in dist: merged[v]=merged.get(v,F(0))+w
    assert all(w>0 for w in merged.values()) and sum(merged.values())==1
    mean=[F(0)]*(2*m);layers=set()
    for v,w in merged.items():
        P=sum(v[:m]);Q=sum(v[m:]);assert P%r==0 and Q%s==0 and P//r==Q//s
        assert all(v[i]+v[m+i]<=1 for i in range(m))
        layers.add(P//r)
        for i,x in enumerate(v): mean[i]+=w*x
    assert mean==p+q and layers<={ell,ell+int(bool(lam))}
    return {'tau':str(tau),'layers':sorted(layers),
            'distribution':[{'weight':str(w),'p':''.join(map(str,v[:m])),
                             'q':''.join(map(str,v[m:]))} for v,w in sorted(merged.items())]}

def targets(m,r,s,V,rng):
    for _ in range(40):
        rows=[V[rng.randrange(len(V))] for _ in range(3)]
        ws=[rng.randint(1,8) for _ in range(3)];total=sum(ws)
        x=[sum((F(w*int(row[i]),total) for w,row in zip(ws,rows)),F(0)) for i in range(2*m)]
        yield 'legal_mixture',x[:m],x[m:]
    for _ in range(60):
        p=[];q=[]
        for i in range(m):
            a=rng.randint(0,16);b=rng.randint(0,16-a)
            p.append(F(a,16));q.append(F(b,16))
        if s*sum(p)>r*sum(q):
            scale=r*sum(q)/(s*sum(p));p=[x*scale for x in p]
        elif s*sum(p)<r*sum(q):
            scale=s*sum(p)/(r*sum(q));q=[x*scale for x in q]
        yield 'balanced_simplex',p,q
    if (m,r,s)==(6,2,1):
        yield 'published_counterexample',list(map(F,[1,1,1,0,0,0])),[F(0)]*3+[F(1,2)]*3

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True);args=ap.parse_args()
    dest=Path(args.output);dest.parent.mkdir(parents=True,exist_ok=True)
    report={'seed':SEED,'environment':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__},'cases':[]}
    start=time.monotonic();rng=random.Random(SEED);stop=False
    for m,r,s in CASES:
        V=legal(m,r,s);E=np.vstack([np.ones(len(V)),V.T])
        case={'m':m,'r':r,'s':s,'targets':0,'exact_positive_distributions':0,'exact_negative_separators':0,
              'lp_comparisons':0,'mismatches':0,'failures':0,'max_distribution_support':0}
        for kind,p,q in targets(m,r,s,V,rng):
            if time.monotonic()-start>40: stop=True;case['status']='time_limit_checkpoint';break
            case['targets']+=1
            try:
                accept,cut=decision(p,q,r,s,V)
                res=linprog(np.zeros(len(V)),A_eq=E,b_eq=[1]+list(map(float,p+q)),bounds=(0,None),method='highs')
                case['lp_comparisons']+=1
                assert res.success or res.status==2,'unexpected membership solver status'
                if bool(res.success)!=accept:
                    case['mismatches']+=1;raise AssertionError('vertex LP / exact criterion disagreement')
                if accept:
                    cert=construct(p,q,r,s);case['exact_positive_distributions']+=1
                    case['max_distribution_support']=max(case['max_distribution_support'],len(cert['distribution']))
                    if 'positive_sample' not in case and len(cert['layers'])==2:
                        case['positive_sample']={'p':list(map(str,p)),'q':list(map(str,q)),**cert}
                else:
                    case['exact_negative_separators']+=1
                    if 'negative_sample' not in case or kind=='published_counterexample':
                        case['negative_sample']={'p':list(map(str,p)),'q':list(map(str,q)),**cut}
            except Exception as exc:
                case['failures']+=1;case['failure']={'error':repr(exc),'kind':kind,
                     'p':list(map(str,p)),'q':list(map(str,q))};stop=True;break
        else: case['status']='completed'
        report['cases'].append(case);report['elapsed_seconds']=time.monotonic()-start
        dest.write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps({k:case[k] for k in ('m','r','s','targets','exact_positive_distributions','exact_negative_separators','mismatches','failures')}),flush=True)
        if stop: break
    report['completed']=not stop and len(report['cases'])==len(CASES)
    report['totals']={k:sum(c[k] for c in report['cases']) for k in ('targets','exact_positive_distributions','exact_negative_separators','lp_comparisons','mismatches','failures')}
    report['elapsed_seconds']=time.monotonic()-start
    dest.write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__': main()
