#!/usr/bin/env python3
"""Preregistered OTTER14/25 exact rank validation and saved C1 panel.
No third-party packages, network, trajectory search, or floating-point predicates.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import itertools
import json
import math
from pathlib import Path
import random
import resource
import signal
import sys
import time
from fractions import Fraction as F

X = (47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)
E = (1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
HEIGHT = (0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1)
D, RM = 5077565, 548440271


def product(values):
    return math.prod(values, start=F(1))


def factor(x):
    if x <= 0:
        raise ValueError('Nonpositive assigned state')
    return 3 + F(1, x)


def pi(states):
    return product(factor(x) for x in states) / (1 << sum(E))


def moment(states):
    return sum((F(3*x+1, 1 << e) - x for x,e in zip(states,E)), F(0))


def valuation(x):
    n=3*x+1
    if not isinstance(n,int) or n<=0:
        raise ValueError('Expected a positive integer')
    return (n & -n).bit_length()-1


def rank_allocate(a, capacities, step, target):
    """Return exact optimal increment counts on a same-step sign class."""
    if not len(a)==len(capacities) or step<=0:
        raise ValueError('Invalid progression specification')
    if any(v<0 for v in capacities) or not 0<=target<=sum(capacities):
        raise ValueError('Infeasible increment target')
    if target==0:
        return [0]*len(a), None
    if target==sum(capacities):
        return list(capacities), None
    active=[i for i,c in enumerate(capacities) if c]
    lo=min(a[i] for i in active)
    hi=max(a[i]+step*(capacities[i]-1) for i in active)
    def count(v):
        return sum(min(c,max(0,(v-z)//step+1)) for z,c in zip(a,capacities))
    while lo<hi:
        mid=(lo+hi)//2
        if count(mid)>=target:
            hi=mid
        else:
            lo=mid+1
    theta=lo
    counts=[min(c,max(0,(theta-1-z)//step+1)) for z,c in zip(a,capacities)]
    needed=target-sum(counts)
    for i in active:
        if needed and counts[i]<capacities[i] and a[i]+step*counts[i]==theta:
            counts[i]+=1
            needed-=1
    assert needed==0 and sum(counts)==target
    return counts,theta


def integer_minimum(a, capacities, exps, q, target):
    """Minimize product under sum(k[e=1])-sum(k[e=2])=target."""
    if not len(a)==len(capacities)==len(exps) or set(exps)!={1,2}:
        raise ValueError('Both binary free types are required')
    if q<1 or any(c<0 for c in capacities):
        raise ValueError('Invalid lattice')
    plus=[i for i,e in enumerate(exps) if e==1]
    minus=[i for i,e in enumerate(exps) if e==2]
    hp=sum(capacities[i] for i in plus)
    hn=sum(capacities[i] for i in minus)
    if not isinstance(target,int) or not -hn<=target<=hp:
        return None
    if target==hp-hn:
        counts=list(capacities); theta=None; residual=[]
    else:
        residual,saturated,need=(plus,minus,target+hn) if target<hp-hn else (minus,plus,hp-target)
        counts=[0]*len(a)
        for i in saturated:
            counts[i]=capacities[i]
        delta=(1 << (exps[residual[0]]+1))*q
        alloc,theta=rank_allocate([a[i] for i in residual],[capacities[i] for i in residual],delta,need)
        for i,k in zip(residual,alloc):
            counts[i]=k
        # Independent boundary form of the progression rank certificate.
        last=[a[i]+delta*(counts[i]-1) for i in residual if counts[i]>0]
        first=[a[i]+delta*counts[i] for i in residual if counts[i]<capacities[i]]
        if last and first:
            assert max(last)<=min(first)
    states=[v+(1 << (e+1))*q*k for v,e,k in zip(a,exps,counts)]
    assert all(0<=k<=c for k,c in zip(counts,capacities))
    assert sum(k if e==1 else -k for k,e in zip(counts,exps))==target
    assert all(valuation(x)==e for x,e in zip(states,exps))
    return states,product(factor(x) for x in states),counts,theta


def clipped_equalizer(caps,total):
    if not 0<total<=sum(caps):
        raise ValueError('Invalid positive real sum')
    order=sorted(range(len(caps)), key=lambda i:caps[i])
    result=[F(0)]*len(caps)
    remaining=F(total)
    for j,i in enumerate(order):
        level=remaining/(len(caps)-j)
        if level<=caps[i]:
            for h in order[j:]: result[h]=level
            break
        result[i]=caps[i]
        remaining-=caps[i]
    assert sum(result)==total and all(0<x<=u for x,u in zip(result,caps))
    return result


def real_minimum(indices,caps):
    plus=[i for i in indices if E[i]==1]
    minus=[i for i in indices if E[i]==2]
    c=sum((F(3,1<<E[i])-1)*X[i] for i in indices)-120
    ap=sum(caps[i] for i in plus)/2
    bn=sum(caps[i] for i in minus)/4
    if not -bn<c<ap:
        return None
    states=[F(x) for x in X]
    if c==ap-bn:
        for i in indices: states[i]=caps[i]
    elif c<ap-bn:
        for i in minus: states[i]=caps[i]
        vals=clipped_equalizer([caps[i] for i in plus],2*(c+bn))
        for i,x in zip(plus,vals): states[i]=x
    else:
        for i in plus: states[i]=caps[i]
        vals=clipped_equalizer([caps[i] for i in minus],4*(ap-c))
        for i,x in zip(minus,vals): states[i]=x
    assert moment(states)==0
    return pi(states),states


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    out=args.output
    out.mkdir(parents=True,exist_ok=True)
    resource.setrlimit(resource.RLIMIT_AS,(512*1024**2,512*1024**2))
    def expired(signum,frame):
        raise TimeoutError('Preregistered 45-second limit')
    signal.signal(signal.SIGALRM,expired);signal.alarm(45)
    start=time.monotonic()
    summary={'status':'running','python':sys.version.split()[0],
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'tiny_cases':0,'grid_points':0,'moment_targets':0,'panel_rows':0,
      'seed':1425,'counts':{},'separators':[]}
    try:
        rng=random.Random(1425)
        for case in range(240):
            size=rng.randint(2,5)
            exps=[1,2]+[rng.choice((1,2)) for _ in range(size-2)]
            rng.shuffle(exps)
            q=rng.choice((1,3,5))
            a=[(3 if e==1 else 1)+(1<<(e+1))*(rng.randrange(q)+q*rng.randrange(4)) for e in exps]
            capacities=[rng.randrange(5) for _ in exps]
            brute={}
            for k in itertools.product(*(range(c+1) for c in capacities)):
                summary['grid_points']+=1
                assert summary['grid_points']<=800000
                b=sum(j if e==1 else -j for j,e in zip(k,exps))
                vals=[v+(1<<(e+1))*q*j for v,e,j in zip(a,exps,k)]
                objective=product(factor(x) for x in vals)
                if b not in brute or objective<brute[b]: brute[b]=objective
            hp=sum(c for c,e in zip(capacities,exps) if e==1)
            hn=sum(c for c,e in zip(capacities,exps) if e==2)
            for b in range(-hn-1,hp+2):
                got=integer_minimum(a,capacities,exps,q,b)
                summary['moment_targets']+=1
                if (None if got is None else got[1])!=brute.get(b):
                    fail={'case':case,'a':a,'capacities':capacities,'exps':exps,'q':q,'target':b,
                          'got':None if got is None else str(got[1]),'expected':str(brute.get(b))}
                    (out/'failure.json').write_text(json.dumps(fail,indent=2)+'\n')
                    raise AssertionError('Rank disagreement; see failure.json')
            summary['tiny_cases']+=1
        assert D==(1<<sum(E))-3**len(E)
        assert pi(X)==1 and moment(X)==120
        assert all(valuation(x)==e for x,e in zip(X,E))
        m=F(RM,D)
        caps=[(1<<(h+1))*m for h in HEIGHT]
        caps[0]=m
        assert all(0<x<u for x,u in zip(X,caps))
        summary['baseline_verified']=True
        eligible=[i for i,e in enumerate(E) if e in (1,2)]
        fields=['free','size','real_moment_feasible','real_infimum','real_joint_feasible',
                'integer_moment_feasible','integer_minimum','integer_free_states','rank_threshold',
                'classification','minimizer_distinct','minimizer_three_free']
        with (out/'panel.csv').open('w',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=fields)
            writer.writeheader()
            for size in (3,4):
                for indices in itertools.combinations(eligible,size):
                    exps=[E[i] for i in indices]
                    if set(exps)!={1,2}: continue
                    real=real_minimum(indices,caps)
                    a=[3 if e==1 else 1 for e in exps]
                    capacity=[math.ceil((caps[i]-v)/(1<<(e+1)))-1 for i,v,e in zip(indices,a,exps)]
                    baseline=list(X)
                    for i,v in zip(indices,a): baseline[i]=v
                    target=-moment(baseline)/2
                    got=None if target.denominator!=1 or min(capacity)<0 else integer_minimum(a,capacity,exps,1,int(target))
                    integ=None;states=None
                    if got is not None:
                        states=list(X)
                        for i,v in zip(indices,got[0]): states[i]=v
                        assert all(0<v<u for v,u in zip(states,caps))
                        assert all(valuation(x)==e for x,e in zip(states,E))
                        assert moment(states)==0
                        integ=pi(states)
                    rfeasible=real is not None and real[0]<1
                    if not rfeasible:
                        label='real_rejected'
                    elif integ is None:
                        label='integer_moment_only_rejection'
                    elif integ>1:
                        label='integer_product_only_rejection'
                    elif integ==1:
                        label='attained_integer_minimum_one'
                    else:
                        label='minimum_below_one_undecided'
                    if real is not None and integ is not None:
                        assert real[0]<integ  # real infimum is on forbidden upper caps
                    row={'free':','.join(map(str,indices)),'size':size,
                         'real_moment_feasible':real is not None,
                         'real_infimum':'' if real is None else str(real[0]),
                         'real_joint_feasible':rfeasible,'integer_moment_feasible':got is not None,
                         'integer_minimum':'' if integ is None else str(integ),
                         'integer_free_states':'' if got is None else ','.join(map(str,got[0])),
                         'rank_threshold':'' if got is None or got[3] is None else got[3],
                         'classification':label,
                         'minimizer_distinct':'' if states is None else len(set(states))==len(states),
                         'minimizer_three_free':'' if states is None else all(v%3 for v in states)}
                    writer.writerow(row)
                    summary['counts'][label]=summary['counts'].get(label,0)+1
                    summary['counts'][f'size_{size}']=summary['counts'].get(f'size_{size}',0)+1
                    summary['panel_rows']+=1
                    if label.startswith('integer_'):
                        summary['separators'].append(row)
        assert summary['panel_rows']==1030
        summary['status']='complete'
    except Exception as exc:
        summary['status']='failed_or_partial'
        summary['error']=repr(exc)
        raise
    finally:
        summary['seconds']=round(time.monotonic()-start,6)
        (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
        signal.alarm(0)
        print(json.dumps({k:v for k,v in summary.items() if k!='separators'},indent=2))
        if summary['separators']:
            print('FIRST_SEPARATOR',json.dumps(summary['separators'][0]))

if __name__=='__main__':
    main()
