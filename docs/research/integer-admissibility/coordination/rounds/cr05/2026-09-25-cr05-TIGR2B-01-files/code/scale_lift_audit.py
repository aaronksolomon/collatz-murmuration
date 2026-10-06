#!/usr/bin/env python3
"""Exact bounded CR05/TIGR2B audit. Not a periodic R1 or cycle search."""
from __future__ import annotations
import argparse, hashlib, itertools, json, math
from datetime import datetime
from fractions import Fraction as F
from pathlib import Path
from zoneinfo import ZoneInfo

def now(): return datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length()-1

def cylinder(es: tuple[int,...]):
    E = C = 0
    for e in es:
        assert e >= 1
        C = 3*C+2**E
        E += e
    P = 2**(E+1)
    r = ((2**E-C)*pow(3**len(es),-1,P)) % P
    assert 0 < r < P and r % 2
    return r,P,C

def trajectory(r: int, es: tuple[int,...]):
    xs=[r]
    for e in es:
        a=3*xs[-1]+1
        assert a % 2**e == 0 and v2(a)==e
        z=a//2**e
        assert z>0 and z%2 and z%3
        xs.append(z)
    return xs

def first_distinct_unit(es):
    r0,P,_=cylinder(es)
    q=len(es); forbidden=q*(q+1)//2
    for k in range(3*(forbidden+1)):
        r=r0+k*P; xs=trajectory(r,es)
        if r%3 and len(set(xs))==q+1:
            assert r < 3*(forbidden+1)*P
            return r,xs,k+1,P
    raise AssertionError('Constructive OL2 bound failed')

def audit_words():
    digest=hashlib.sha256(); words=visits=maximum=0; example=None; counts={}
    for q in range(1,9):
        count=0
        for es in itertools.product((1,2,3),repeat=q):
            r,xs,tried,P=first_distinct_unit(es)
            visits+=tried; assert visits<=3_000_000
            words+=1; count+=1
            if tried>maximum: maximum=tried; example={'e':es,'r':r,'tried':tried}
            ys=trajectory(r+3*P,es); E=0
            for i,(x,y) in enumerate(zip(xs,ys)):
                assert y-x==3*P*3**i//2**E and y%2 and y%3
                if i<q: E+=es[i]
            digest.update(json.dumps([es,r,tried],separators=(',',':')).encode()+b'\n')
        counts[str(q)]=count
    assert words==9840
    return {'words':words,'translated_candidates':visits,'max_candidates':maximum,
            'max_example':example,'by_length':counts,'stream_sha256':digest.hexdigest()}

def audit_motif():
    word='101011010110101011010110101011010110101011'
    a=tuple(map(int,word)); q=len(a); assert q==42
    rises=(0,9,16,24,33,40); L=[0]*(q+1)
    for p in rises:
        assert a[p]==1; L[p+1]=1
    assert tuple(i for i in range(q) if L[i+1]>L[i])==rises
    es=tuple(1+a[i]+L[i]-L[i+1] for i in range(q)); assert min(es)>=1
    r,xs,tried,P=first_distinct_unit(es); step=3*P
    A=sorted(set(rises)|{p+1 for p in rises}); E=[0]
    for e in es: E.append(E[-1]+e)
    slopes=[step*3**i//2**E[i] for i in range(q+1)]; collisions=[]
    for i,j in itertools.combinations(range(q+1),2):
        assert slopes[i]!=slopes[j]
        k=F(xs[j]-xs[i],slopes[i]-slopes[j])
        if k.denominator==1 and k>=0: collisions.append({'i':i,'j':j,'k':int(k)})
    assert not collisions
    checks={'pre':0,'suc':0,'observed':0}
    def check(zs):
        assert len({zs[i] for i in A})==len(A)
        images=[]; obs=[]
        for i in A:
            assert zs[i]>0 and zs[i]%2 and zs[i]%3
            if i:
                e=1+a[i-1]+L[i-1]-L[i]
                assert (pow(2,e,9)*zs[i])%9 in (4,7)
                assert (2**e*zs[i]-1)//3==zs[i-1]
                checks['pre']+=1
            e=v2(3*zs[i]+1)
            assert e==es[i] and L[i]+1+a[i]-e==L[i+1]
            assert (3*zs[i]+1)//2**e==zs[i+1]
            images.append(zs[i+1]); checks['suc']+=1
        assert len(set(images))==len(images)
        for i in rises:
            assert zs[i]%4==3
            out=F(9*zs[i]+5,4); assert out.denominator==1
            obs.append(out)
            assert 3+a[i+1]-v2(9*zs[i]+5)==L[i+2]==0
            checks['observed']+=1
        assert len(set(obs))==len(obs)
    check(xs); shifts=[]
    for k in (0,1,2,17,1000):
        zs=trajectory(r+k*step,es)
        assert zs==[x+k*s for x,s in zip(xs,slopes)]
        check(zs); shifts.append({'k':k,'entrance':zs[0],'exit':zs[-1]})
    assert r>2**30
    m=[0]
    for bit in a: m.append(m[-1]+1+bit)
    expected={9:[120382,114550,106774,101590,94678,85462,79318,71126],
              7:[12638,11342,10478,9326,8558,7534],
              8:[46106,42218,39626,36170,33866,30794,26698]}
    tables=[]
    for p,t in zip(rises,rises[1:]):
        d=t-p
        cs=[sum(2**(m[i]-m[p])*3**(t-1-i)*2**(1-int(p+1<=i<=p+K))
                for i in range(p,t)) for K in range(1,d)]
        assert cs==expected[d]
        Pj,Qj=2*3**d,2**(m[t]-m[p]+1)
        assert Qj*xs[t]==Pj*xs[p]+cs[0]
        tables.append({'p':p,'q':t,'P':Pj,'Q':Qj,'C':cs})
    H=1; T=27*2**(m[-1]+L[0]+H+3)
    vs=[F(x,2**h) for x,h in zip(xs,L)]; y=[F(1,2**h) for h in L[:-1]]
    tv=[v+F(3**i*T,2**(m[i]+L[0])) for i,v in enumerate(vs)]
    for i in range(q): assert 2**(1+a[i])*tv[i+1]-3*tv[i]==y[i]
    tx=[v*2**h for v,h in zip(tv,L)]; assert all(z.denominator==1 for z in tx)
    check([int(z) for z in tx])
    return {'mechanical_word':word,'rises':rises,'heights':L,'exponents':es,
            'physical_depth':E[-1],'root_residue':cylinder(es)[0],
            'dyadic_period':P,'selected_entrance':r,'selection_candidates':tried,
            'all_parameter_step':step,'states':xs,'original_anchors':A,
            'anchor_states':[xs[i] for i in A],
            'integer_collisions_k_ge_0':collisions,'translations':shifts,'tables':tables,
            'checks':checks,'OL1_period':T,'local_only':True,'cyclic_closure_supplied':False}

def green(n,u,y):
    m=[i*n//u for i in range(u+1)]; D=2**n-3**u; assert D!=0
    x=sum(F(2**m[i]*3**(u-1-i))*y[i] for i in range(u))/D; vs=[x]
    for i in range(u): vs.append((3*vs[-1]+y[i])/2**(m[i+1]-m[i]))
    assert vs[-1]==vs[0]
    return vs

def audit_seams():
    results=[]; rejected=[]
    for n,u in ((5,3),(8,5),(13,8),(19,12)):
        D=2**n-3**u
        if not (u<n<2*u and math.gcd(n,u)==1 and D>1):
            rejected.append({'row':[n,u],'D':D,'reason':'outside positive core; no replacement'})
            continue
        m=[i*n//u for i in range(u+1)]; Lambda=F(2**n,3**u)
        y0=[F(1)]*u; v0=green(n,u,y0)
        partitions=[[0,u],[0,1,u],[0,u//2,u],[0,1,u-1,u]]
        for pattern in (1,2):
            y1=[F(1,2**((i+pattern)%3)) for i in range(u)]; v1=green(n,u,y1)
            dy=[b-a for a,b in zip(y0,y1)]; dv=[b-a for a,b in zip(v0,v1)]
            moment=sum(F(2**m[i],3**(i+1))*dy[i] for i in range(u))
            assert moment==(Lambda-1)*dv[0]
            for points in partitions:
                coeff=[]; innov=[]
                for p,q in zip(points,points[1:]):
                    a=F(3**(q-p),2**(m[q]-m[p]))
                    b=sum(F(3**(q-1-i),2**(m[q]-m[i]))*dy[i] for i in range(p,q))
                    assert dv[q]==a*dv[p]+b
                    coeff.append(a); innov.append(b)
                tail=F(1); total=F(0)
                for a,b in reversed(list(zip(coeff,innov))): total+=tail*b; tail*=a
                assert tail==1/Lambda and total==(1-1/Lambda)*dv[0]
                ports=[F(j+1,j+2) for j in range(len(points)-1)]; ports.append(ports[0])
                residuals=[ports[j+1]-a*ports[j] for j,a in enumerate(coeff)]
                tail=F(1); defect=F(0)
                for a,j in reversed(list(zip(coeff,residuals))): defect+=tail*j; tail*=a
                assert defect==(1-1/Lambda)*ports[0] and any(residuals)
                results.append({'row':[n,u],'pattern':pattern,'partition':points,
                                'root_change':str(dv[0]),'source_moment':str(moment),
                                'same_source_seam_defect':str(defect)})
    assert len(results)<=32
    return {'tests':len(results),'rejected_input_rows':rejected,'evidence':results}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(); out={'owner':'cr05/TIGR2B/01','started':now(),'status':'running'}
    out['P1']=audit_words(); out['P2']=audit_motif(); out['P3']=audit_seams()
    out['status']='passed'; out['finished']=now()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':out['status'],'P1':out['P1'],
                      'motif_entrance':out['P2']['selected_entrance'],
                      'motif_period':out['P2']['all_parameter_step'],
                      'depth':out['P2']['physical_depth'],'P3_tests':out['P3']['tests'],
                      'rejected_input_rows':out['P3']['rejected_input_rows']},indent=2))
if __name__=='__main__': main()
