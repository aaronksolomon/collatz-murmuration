#!/usr/bin/env python3
"""Self-contained HERON13/12 exact bounded reproduction; see run.md prerecord."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
p=Path(__file__).resolve().parent
witnesses=json.loads((p/'witnesses.json').read_text())
rows=[]
for r in witnesses['rows']:
    u,k=r['u'],r['k'];n=u+k
    assert gcd(u,k)==1 and 4*u<7*k and 5*k<3*u
    H=[int(t) for t in r['H_digits']]
    assert len(H)==u+1 and H[0]==H[-1]==0 and max(H)==2
    q=[t*k//u for t in range(u+1)]
    b=[q[t+1]-q[t]+H[t]-H[t+1] for t in range(u)]
    assert ''.join(map(str,b))==r['expected_b'] and set(b)=={0,1} and sum(b)==k
    e=[1+x for x in b]
    E=[0]
    for a in e:E.append(E[-1]+a)
    assert E[-1]==n
    D=2**n-3**u
    assert D>0
    rho=sum(2**E[t]*3**(u-1-t) for t in range(u))
    mechanical=sum(2**(t+t*k//u)*3**(u-1-t) for t in range(u))
    M=Fraction(mechanical,D)
    Xrat=Fraction(rho,D)
    depths=[];collisions=[]
    for h in (0,1,2):
        s=1
        while 3**s*D < 2**(h+1)*mechanical:s+=1
        assert s<u
        factors=[tuple(e[(t-j)%u] for j in range(1,s+1)) for t in range(u) if H[t]<=h]
        depths.append(s)
        collisions.append(len(factors)-len(set(factors)))
    assert collisions==[0,0,0],(u,collisions)
    tests=[]
    for x in r['test_roots']:
        assert 0<x<M and D*x!=rho
        fw=[Fraction(x)]
        for a in e:fw.append((3*fw[-1]+1)/2**a)
        bw=[Fraction(0)]*(u+1)
        bw[u]=Fraction(x)
        for t in range(u-1,-1,-1):bw[t]=(2**e[t]*bw[t+1]-1)/3
        gaps=[];two=[]
        for t in range(u+1):
            gap=bw[t]-fw[t]
            assert gap==Fraction(D*x-rho,2**E[t]*3**(u-t))
            assert Fraction(2**(n-E[t]),3**(u-t))<Fraction(2**(H[t]+1)*2**n,3**u)
            if fw[t].denominator==bw[t].denominator==1:
                two.append(t)
                assert abs(gap)>=1
            if 0<abs(gap)<1:
                assert fw[t].denominator!=1 or bw[t].denominator!=1
            gaps.append(gap)
        if x==42175:
            assert u==306
            obs=[fw[0],fw[1],bw[u-2],bw[u-1]]
            assert all(y.denominator==1 and y>0 and y.numerator%2 and y.numerator%3 for y in obs)
            assert len(set(obs))==4
            # Unique one-step forward plus guarded two-step inverse CRT class.
            d=1;m2=2**(E[d]+1);m3=3**(d+1)
            a=[v for v in range(m2) if v%2 and (3*v+1)%(2**e[0])==0 and ((3*v+1)//2**e[0])%2]
            c=[]
            for v in range(m3):
                y=v;ok=True
                for z in (e[-1],e[-2]):
                    vv=2**z*y-1
                    if vv%3:ok=False;break
                    y=vv//3
                if ok:c.append(v)
            assert a==[3] and c==[1] and x%m2==a[0] and x%m3==c[0]
            assert all(0<z<1 for z in gaps)
        tests.append({'integer_root':str(x),'x_minus_periodic_root_approx':round(float(x-Xrat),9),
            'max_abs_seam_gap_approx':round(float(max(abs(z) for z in gaps)),9),
            'gap_lt_one_cuts':sum(abs(z)<1 for z in gaps),'two_integer_cuts':two,
            'nonclosing':D*x!=rho})
    rows.append({'u':u,'k':k,'s_shells':depths,'collisions':collisions,'root_cap_floor':int(M),
        'Hmax':max(H),'tests':tests})
assert len(rows)==2
out={'source':'exact frozen same-word witnesses','checked_rows':2,'results':rows,'pass':True}
(p/'result.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
