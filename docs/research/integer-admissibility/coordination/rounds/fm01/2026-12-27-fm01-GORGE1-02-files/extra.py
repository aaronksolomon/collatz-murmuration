from pathlib import Path
import subprocess
from csv import reader
from math import gcd
from totals import count,fmt
from fractions import Fraction as F

src=Path('match.cpp').read_text()
src=src.replace('"match_hits.csv"','"extra_hits.csv"').replace('"match.csv"','"extra.csv"')
src=src[:src.index('    for(string s:{"T+","T-"})')]
for v in range(11,17):
    m=(pow(3,2*v).bit_length())//2
    assert 2**(2*m-1)<3**(2*v)<2**(2*m+1)
    src+=f'    run("I",{m},{v});\n'
src+='\n}\n'
Path('extra.cpp').write_text(src)
subprocess.run('clang++ -std=c++17 -O3 -ftrapv extra.cpp -o extra'.split(),check=True)
subprocess.run(['./extra'],check=True)

def rows(f):
    with open(f) as t:
        r=reader(t);next(r)
        yield from r

for name in ['full.csv','extra.csv']:
    for s,m,v,*t in rows(name):
        m,v=int(m),int(v)
        if name=='extra.csv':
            f,g,allw,reps,lc,rc,lr,rr,P,L,R,J,h,h0,h1=map(int,t)
            assert P*2*m==count(2*m,2*v) and R*2*m==rc-rr and L*2*m==lc-lr
        else:f,g,P,L,R,J=map(int,t[:6])
        if s=='I' and (v<7 or not 2**(2*m-1)<3**(2*v)<2**(2*m+1)):continue
        if s!='I' and m<26:continue
        print(s,m,v,'L ratio',fmt(F(L*f,P)),'R ratio',fmt(F(R*g,P)),'joint',J,'product',fmt(F(L*R,P)), 'in R band',P<=2*R*g<=4*P)
for s,m,v,h,w in rows('extra_hits.csv'):
    n=2*int(m);v=int(v)
    assert len(w)==n and w.count('1')==2*v
    rots=[w[i:]+w[:i] for i in range(n)]
    splits=[x for x in rots if x[:n//2].count('1')==v]
    assert len(set(rots))==n and min(splits)==w and len(splits)==int(h)
    assert s=='I'
    if s=='I':
        c=0
        for j,t in enumerate(w):
            if t=='1':c=3*c+(1<<j)
        assert c%(2**n-3**(2*v))==0
        continue
