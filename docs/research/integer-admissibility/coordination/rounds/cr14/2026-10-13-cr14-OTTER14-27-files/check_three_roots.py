#!/usr/bin/env python3
"""OTTER14/27: four preregistered saved-fiber checks; exact arithmetic only.
Validation indexes the third block by its actual moment, independently of the
new divisor/discriminant formulas. No trajectory search or external packages.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from math import ceil, isqrt, prod
from pathlib import Path
import json
import platform
import resource
import signal
import time

C1_X = (47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)
C1_E = (1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
Q_X = (7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,481,361,271,143,215,323,485,221,83,125,17)
Q_E = (1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,2,2,1,1,1,1,4,3,1,3,2)
CASES = (
    ('C1_1_5_4', C1_X, C1_E, ((1,), (5,), (4,)), None),
    ('Q27_1_3_5', Q_X, Q_E, ((1,), (3,), (5,)), (11,71,161)),
    ('Q27_5_6_4', Q_X, Q_E, ((5,), (6,), (4,)), (161,121,107)),
    ('Q27_two_11_blocks', Q_X, Q_E, ((2,3), (7,8), (6,)), (47,175,121)),
)


def affine(exponents: tuple[int, ...]) -> tuple[int, int, int]:
    a, b, p = 1, 0, 1
    for e in exponents:
        a, b, p = 3*a, 3*b+p, p*(1 << e)
    return a, b, p


def walk(root: int, exponents: tuple[int, ...]):
    states, v = [], root
    for e in exponents:
        if v <= 0 or v % 2 == 0:
            return None
        states.append(v)
        numerator = 3*v+1
        if numerator % (1 << e):
            return None
        v = numerator // (1 << e)
        if v % 2 == 0:
            return None
    return tuple(states), v


def profile(x, e):
    u, n = len(e), sum(e)
    d = (1 << n)-3**u
    assert d > 0
    rm = sum((1 << (n*t//u))*3**(u-1-t) for t in range(u))
    m = F(rm,d)
    prefix = 0
    heights = []
    for t in range(u):
        heights.append(n*t//u-prefix)
        prefix += e[t]
    assert min(heights) >= 0
    caps = [m*(1 << (h+1)) for h in heights]
    caps[0] = m
    assert all(0 < v < cap for v,cap in zip(x,caps))
    assert all(walk(v,(ee,)) is not None for v,ee in zip(x,e))
    return d,rm,m,heights,caps


def full_values(x, blocks, entries):
    v = list(x)
    for indices, (root,states,terminal) in zip(blocks,entries):
        for i,value in zip(indices,states):
            v[i] = value
    return tuple(v)


def scalars(v,e):
    # Direct original normalization and full assigned-vector first moment.
    den = 1 << max(e)
    moment_num = sum((3*t+1)*(den//(1 << ee))-t*den for t,ee in zip(v,e))
    numerator = prod(3*t+1 for t in v)
    denominator = (1 << sum(e))*prod(v)
    return F(numerator,denominator), F(moment_num,den)


def describe(v,e,roots):
    pi,mo = scalars(v,e)
    return {'roots':roots, 'product':str(pi), 'moment':str(mo),
            'distinct':len(set(v))==len(v), 'three_units':all(t%3 for t in v),
            'true_edges':sum((3*t+1)//(1 << ee)==v[(i+1)%len(v)]
                             for i,(t,ee) in enumerate(zip(v,e))), 'vector':v}


def prepare(case):
    name,x,e,blocks,expected = case
    d,rm,m,heights,caps = profile(x,e)
    covered = [i for block in blocks for i in block]
    assert len(covered)==len(set(covered))
    for block in blocks:
        assert all(b==a+1 for a,b in zip(block,block[1:]))
    words = [tuple(e[i] for i in block) for block in blocks]
    assert words[0]==words[1]
    grids = []
    for indices,word in zip(blocks,words):
        grid = []
        for root in range(1,ceil(caps[indices[0]])):
            result = walk(root,word)
            if result is not None:
                states,terminal = result
                if all(state < caps[i] for i,state in zip(indices,states)):
                    grid.append((root,states,terminal))
        assert grid
        grids.append(grid)
    fixed = [i for i in range(len(x)) if i not in covered]
    outs = [(3*x[i]+1)//(1 << e[i]) for i in fixed]
    assert all(x[i]%3 for i in fixed)
    ratio = F(prod(outs), prod(x[i] for i in fixed))
    r,s = ratio.numerator, ratio.denominator
    k = sum(out-x[i] for i,out in zip(fixed,outs))
    a,b,p = affine(words[0])
    c,ee,q = affine(words[2])
    alpha, beta = q*(a-p), p*(c-q)
    gamma = 2*q*b+p*ee+p*q*k
    h,j0 = p*p*q*s-a*a*c*r, a*a*ee*r
    uu,v0 = -a*beta, alpha*b-a*gamma
    w = uu*j0+v0*h
    z0 = c*j0+ee*h
    nn = r*b*w*z0
    assert alpha and nn and w%3
    constants = dict(A=a,B=b,P=p,C=c,E=ee,Q=q,R=r,S=s,K=k,
                     alpha=alpha,beta=beta,gamma=gamma,H=h,J0=j0,
                     U=uu,V0=v0,W=w,Z0=z0,N=nn)
    record = {'case':name, 'blocks':blocks, 'words':words,
              'source_X':x,'source_E':e,'D':d,'rho_mech':rm,'M':str(m),
              'heights':heights,'caps':[str(t) for t in caps],
              'grids':[[v[0] for v in g] for g in grids],
              'grid_sizes':[len(g) for g in grids],
              'implicit_cartesian_points':prod(map(len,grids)),
              'validation_pairs':len(grids[0])*len(grids[1]),
              'constants':constants, 'expected_control':expected}
    return case, grids, record


def run_case(prepared):
    case,grids,rec = prepared
    name,x,e,blocks,expected = case
    cc = rec['constants']
    alpha,beta,gamma,h,j0,nn = [cc[key] for key in ('alpha','beta','gamma','H','J0','N')]
    divisor_trace, classified = [], set()
    dictionaries = [{entry[0]:entry for entry in grid} for grid in grids]
    if h > 0:
        for y,_,_ in grids[2]:
            dd = h*y-j0
            if dd<=0 or nn%dd:
                continue
            item = {'y':y,'d':dd}
            divisor_trace.append(item)
            ss = F(-beta*y-gamma,alpha)
            item['s']=str(ss)
            if ss.denominator!=1 or ss<=0:
                item['stage']='sum'; continue
            pp = F(cc['R']*cc['B']*(cc['A']*int(ss)+cc['B'])*(cc['C']*y+cc['E']),dd)
            item['p']=str(pp)
            if pp.denominator!=1 or pp<=0:
                item['stage']='pair_product'; continue
            discr = int(ss)**2-4*int(pp)
            item['discriminant']=discr
            if discr<0 or isqrt(discr)**2!=discr:
                item['stage']='square'; continue
            vv = isqrt(discr)
            if (int(ss)-vv)%2:
                item['stage']='parity'; continue
            xx,zz = (int(ss)+vv)//2,(int(ss)-vv)//2
            kept = []
            for aa,bb in {(xx,zz),(zz,xx)}:
                if aa in dictionaries[0] and bb in dictionaries[1]:
                    classified.add((aa,bb,y)); kept.append((aa,bb,y))
            item['stage']='admitted' if kept else 'native_or_cap'
            item['admitted']=sorted(kept)
    # Independent full moment join, with no O27 constants except fixed K.
    moment_index = {}
    for entry in grids[2]:
        delta = entry[2]-entry[0]
        assert delta not in moment_index
        moment_index[delta]=entry
    brute = set(); feasible=0; low=high=None; lowvec=highvec=None
    for first,second in product(grids[0],grids[1]):
        required = -cc['K']-(first[2]-first[0])-(second[2]-second[0])
        third = moment_index.get(required)
        if third is None:
            continue
        feasible += 1
        v = full_values(x,blocks,(first,second,third))
        pi,mo = scalars(v,e)
        assert mo==0
        roots = (first[0],second[0],third[0])
        if low is None or pi<low:
            low,lowvec=pi,describe(v,e,roots)
        if high is None or pi>high:
            high,highvec=pi,describe(v,e,roots)
        if pi==1:
            brute.add(roots)
    rec.update(divisor_candidates=divisor_trace,moment_points=feasible,
               minimum=lowvec,maximum=highvec,classified=sorted(classified),
               independent_equality=sorted(brute),agree=classified==brute)
    rec['completions'] = [describe(full_values(x,blocks,tuple(dictionaries[i][root]
                           for i,root in enumerate(roots))),e,roots)
                          for roots in sorted(classified)]
    assert classified==brute, f'{name}: classifier disagreement'
    assert expected is None or expected in classified, f'{name}: missed known control'
    if low is not None:
        rec['range_straddles_one'] = low<1<high
    return rec


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS,(512*1024**2,512*1024**2))
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('45-second bound')))
    signal.alarm(45)
    started=time.monotonic(); source=Path(__file__).read_bytes()
    report={'python':platform.python_version(),'source_sha256':sha256(source).hexdigest(),
            'source_git_blob':sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest(),
            'preregistration_commit':'8b4c621a453b26eb05b0540e13b3b0d726b7daa4',
            'cases':[],'status':'running'}
    try:
        prepared=[prepare(c) for c in CASES]
        assert sum(p[2]['validation_pairs'] for p in prepared)<=250000,'pair budget'
        assert all(len(p[1][2])<=10000 for p in prepared),'third-grid budget'
        for case in prepared:
            report['cases'].append(run_case(case))
        report['status']='complete'
    except Exception as exc:
        report['status']='failed'; report['error']=repr(exc)
        raise
    finally:
        report['seconds']=time.monotonic()-started
        args.output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({k:v for k,v in report.items() if k!='cases'},indent=2))
        for c in report['cases']:
            print(c['case'], 'grids',c['grid_sizes'],'moment_points',c['moment_points'],
                  'min',None if c['minimum'] is None else c['minimum']['product'],
                  'max',None if c['maximum'] is None else c['maximum']['product'],
                  'd_candidates',len(c['divisor_candidates']),'solutions',c['classified'])
    signal.alarm(0)

if __name__=='__main__':
    main()
