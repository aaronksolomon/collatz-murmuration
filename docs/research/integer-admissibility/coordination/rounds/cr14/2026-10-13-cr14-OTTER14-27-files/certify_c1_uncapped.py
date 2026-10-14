#!/usr/bin/env python3
"""OTTER14/27 separate preregistered uncapped C1 divisor proof obligation."""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1,sha256
from math import isqrt,prod
from pathlib import Path
import argparse,json,platform,resource,signal,time

R,S,K,H,J0 = 214775,365833,26,54403,1932975
W,Z0 = -23764100,5853328
N = R*W*Z0
TRIALS = 0


def factor(n: int) -> Counter:
    global TRIALS
    n=abs(n); answer=Counter(); d=2
    while d*d<=n:
        TRIALS+=1
        if TRIALS>100000:
            raise RuntimeError('trial-division budget')
        if n%d==0:
            answer[d]+=1; n//=d
        else:
            d=3 if d==2 else d+2
    if n>1:
        answer[n]+=1
    return answer


def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    resource.setrlimit(resource.RLIMIT_AS,(512*1024**2,512*1024**2))
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('15-second bound')))
    signal.alarm(15)
    source=Path(__file__).read_bytes();started=time.monotonic()
    report={'status':'running','python':platform.python_version(),
            'source_sha256':sha256(source).hexdigest(),
            'source_git_blob':sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest(),
            'preregistration_commit':'119b1448e26c29ebde63411c6779ba356655b314',
            'constants':dict(R=R,S=S,K=K,H=H,J0=J0,W=W,Z0=Z0,N=N)}
    try:
        assert N==-29875003172648920000
        factors=Counter()
        components={}
        for v in (R,abs(W),Z0):
            fs=factor(v); assert prod(p**e for p,e in fs.items())==v
            components[str(v)]=dict(sorted(fs.items()));factors.update(fs)
        assert prod(p**e for p,e in factors.items())==abs(N)
        count=prod(e+1 for e in factors.values())
        assert count<=25000,'divisor budget'
        divisors=[1]
        for p,e in sorted(factors.items()):
            divisors=[v*p**j for v in divisors for j in range(e+1)]
        assert len(divisors)==count==len(set(divisors))
        trace=[];solutions=[]
        for d in sorted(divisors):
            if (d+J0)%H:
                continue
            y=(d+J0)//H
            row={'d':d,'y':y};trace.append(row)
            if y<=0 or y%8!=1:
                row['stage']='third_native';continue
            s=F(y-109,2);row['sum']=str(s)
            if s<=0 or s.denominator!=1:
                row['stage']='sum';continue
            p=F(R*(3*int(s)+1)*(3*y+1),d);row['pair_product']=str(p)
            if p<=0 or p.denominator!=1:
                row['stage']='pair_product';continue
            disc=int(s)**2-4*int(p);row['discriminant']=disc
            if disc<0 or isqrt(disc)**2!=disc:
                row['stage']='square';continue
            v=isqrt(disc)
            if (int(s)-v)%2:
                row['stage']='parity';continue
            a,c=(int(s)+v)//2,(int(s)-v)//2
            if a<=0 or c<=0 or a%4!=3 or c%4!=3:
                row['stage']='pair_native';continue
            assert y==2*a+2*c+109
            assert R*(3*a+1)*(3*c+1)*(3*y+1)==16*S*a*c*y
            row['stage']='admitted'
            for aa,cc in sorted({(a,c),(c,a)}):
                solutions.append((aa,cc,y))
        report.update(status='complete',component_factorizations=components,
                      factorization=dict(sorted(factors.items())),divisor_count=count,
                      residue_candidates=trace,solutions=solutions,
                      trial_divisibility_tests=TRIALS)
    except Exception as exc:
        report.update(status='failed',error=repr(exc));raise
    finally:
        report['seconds']=time.monotonic()-started
        args.output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
        print(json.dumps(report,indent=2))
    signal.alarm(0)

if __name__=='__main__':main()
