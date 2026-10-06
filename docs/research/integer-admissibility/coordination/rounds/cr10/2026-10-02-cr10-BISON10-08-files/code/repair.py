#!/usr/bin/env python3
"""NI-repair: frozen analytic witnesses and three exact pair rectangles."""
from __future__ import annotations
import argparse, hashlib, json, math, resource, time
from fractions import Fraction
from pathlib import Path
from nonincidence import step, certificate, atomic

E = (1, 2, 1, 1, 3)
OLD = (11, 17, 247, 371, 557)
DISJOINT = (7, 121, 247, 1855, 253)
DEPTH2 = (11, 17, 247, 227, 11501)

class Budget:
    def __init__(self): self.ops=0; self.candidates=0; self.start=time.monotonic()
    def tick(self,n=1):
        if self.ops+n>2_000_000: raise RuntimeError('operation cap')
        self.ops+=n
        if self.candidates>5000 or time.monotonic()-self.start>10: raise RuntimeError('cap')

def factors(n,b):
    out={}; d=2
    while d*d<=n:
        b.tick()
        while n%d==0:
            b.tick(); out[d]=out.get(d,0)+1; n//=d
        d=3 if d==2 else d+2
    if n>1: out[n]=out.get(n,0)+1
    return out

def audit(s):
    cert=certificate(list(s)); y=cert['successors']
    assert tuple(cert['exponents'])==E
    err=[y[t]-s[(t+1)%5] for t in range(5)]
    depths=[]
    for a in err:
        if a:
            v=0
            while a%3==0: a//=3; v+=1
            depths.append(v)
    cert['seam_errors']=err
    cert['max_incoming_depth']=min(depths) if depths else None
    n,u=8,5; D=2**n-3**u; m=[n*t//u for t in range(u)]
    j=[0]
    for e in E: j.append(j[-1]+e)
    L=[m[t]-j[t] for t in range(u)]
    P=sum(2**m[t]*3**(u-1-t) for t in range(u))
    cert.update(D=D,heights=L,mechanical_numerator=P,
                root_below_mechanical=s[0]*D<P,
                source_ceiling_failures=[t for t in range(u)
                     if s[t]*3**u >= 2**(L[t]+1)*2**n*s[0]])
    return cert

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args(); resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,)*2)
    b=Budget(); out={'run':'NI-repair','status':'working',
        'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    try:
        original,disjoint,depth2=map(audit,(OLD,DISJOINT,DEPTH2))
        assert all(v['source_product']==v['successor_product'] for v in (original,disjoint,depth2))
        assert not disjoint['incidence'] and disjoint['successors_distinct']
        assert depth2['incidence']==[17] and depth2['max_incoming_depth']==2
        out.update(original=original,disjoint=disjoint,depth2=depth2)
        families=[]
        for i,j in ((1,2),(1,3),(1,4)):
            ratio=Fraction(step(DEPTH2[i])[0]*step(DEPTH2[j])[0],DEPTH2[i]*DEPTH2[j])
            A,B=ratio.numerator,ratio.denominator; m=E[i]+E[j]
            d=(1<<m)*A-9*B; K=(1<<m)*A*B
            assert d>0 and K.bit_length()<=256
            fac={2:m}
            for p,e in factors(A,b).items(): fac[p]=fac.get(p,0)+e
            for p,e in factors(B,b).items(): fac[p]=fac.get(p,0)+e
            assert math.prod(p**e for p,e in fac.items())==K
            ds=[1]
            for p,e in sorted(fac.items()):
                ds=[v*p**a for v in ds for a in range(e+1)]
                b.tick(len(ds))
            survivors=[]; integral=0
            for t in sorted(ds):
                b.candidates+=1; b.tick()
                x,rem=divmod(3*B+t,d); z,rem2=divmod(3*B+K//t,d)
                if rem or rem2 or x<=1 or z<=1: continue
                integral+=1
                if math.gcd(x,6)!=1 or math.gcd(z,6)!=1: continue
                if step(x)[1]!=E[i] or step(z)[1]!=E[j]: continue
                s=list(DEPTH2); s[i]=x; s[j]=z
                if len(set(s))!=5: continue
                cert=audit(s)
                if not cert['successors_distinct']: continue
                assert cert['source_product']==cert['successor_product']
                survivors.append({'divisor':t,'sources':s,'successors':cert['successors'],
                     'incidence':cert['incidence'],'max_incoming_depth':cert['max_incoming_depth'],
                     'ceiling_failures':cert['source_ceiling_failures']})
            families.append({'coordinates':[i,j],'A':A,'B':B,'total_exponent':m,
                             'Dpair':d,'K':K,'divisors_visited':len(ds),
                             'integral_pairs':integral,'survivors':survivors})
            atomic(args.output.with_name('repair.checkpoint.json'),
                   dict(families=families,candidates=b.candidates,operations=b.ops))
        out.update(status='complete',families=families,exhaustive_registered_families=True,
                   depth2_no_incidence_repairs=[s for f in families for s in f['survivors']
                       if not s['incidence'] and (s['max_incoming_depth'] is None or s['max_incoming_depth']>=2)])
    except Exception as exc:
        out.update(status='incomplete',error=repr(exc),exhaustive_registered_families=False)
    out.update(candidates=b.candidates,operations=b.ops,seconds=time.monotonic()-b.start)
    atomic(args.output,out); print(json.dumps(out,sort_keys=True))
    return 0 if out['status']=='complete' else 2
if __name__=='__main__': raise SystemExit(main())
