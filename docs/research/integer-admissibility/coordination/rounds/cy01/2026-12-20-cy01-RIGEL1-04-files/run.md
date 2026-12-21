# RIGEL1/04 · Exact checks

[Work](../2026-12-20-cy01-RIGEL1-04-work.md). 2026-12-20 Pacific, CY01. Each run is a single local process, macOS Python 3.9.6 standard library, 600 seconds by alarm, 1 GiB RSS budget with bounded tables and checkpoints. Exact integer and rational arithmetic. Command `/usr/bin/python3 -u - <<'PY'` then the listed code and `PY`. Candidate author checks only.

## A · Matched critical populations

All starts of (8) with odd endpoints (including the start), $g=3,5$ with constants as in §5, $u=8,32,100,306,512$ odds, $n=\lceil u\log_2g\rceil$. Enumerate by gap classes and the preceding success flag. Count the unrestricted population, the nonempty-visit population and the charges (6)–(7), including zero reads. Cross-check the latter population for three via matching up failures to preceding successes. Bound the asymptotic stationary point of the resulting binomial sum with a rational enclosure for $\log_2(3/2)$ from integer bit length and 48 bisections on each side. RSS checks at each row. Print rates rounded down in units of $10^{-7}$ and the full counts at $u=306$.

```python
import signal,resource
from math import comb
from fractions import Fraction as F
from itertools import groupby
signal.alarm(600)
def check():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<2**30
def rate(x):
    return x.numerator*10**7//x.denominator
def rows(g,u):
    n=(g**u).bit_length()
    e=n-u
    h=[0]+[(g**i).bit_length()-i for i in range(1,u+1)]
    h=[y-x for x,y in zip(h,h[1:])]
    b={3:2,5:4}[g]
    def dp():
        d={(0,False):(1,0,0)}
        for a in h:
            nxt={}
            for (used,prev),(cnt,charge,M) in d.items():
                for s in range(a+2):
                    if used+s>e or s<a and not prev: continue
                    key=used+s,s==a
                    q,r,t=nxt.get(key,(0,0,0))
                    nxt[key]=(q+cnt,r+charge+cnt*int(g==3 and a==1 and s!=1),t+M+cnt*(1+s//b))
            d=nxt
        return [sum(v[i] for k,v in d.items() if k[0]==e) for i in range(3)]
    cnt,charge,M=dp()
    if g==3:
        assert h[:3]==[1,1,0]
        runs=[len(list(v)) for a,v in groupby(h[2:]) if a]
        assert max(runs)<=2
        A,D=runs.count(1),runs.count(2)
        count=twice=0
        for f in (0,1):
            for i in range(A+1):
                for j in range(D+1):
                    k=f+i+j
                    m=u-2*k
                    if k>m: continue
                    z=comb(A,i)*comb(D,j)*2**j
                    r=z*comb(m,k)
                    count+=r
                    twice+=2*k*r
                    if k: twice+=z*comb(m-1,k-1)*(2*(e-k-f)-j)
        assert (count,twice)==(cnt,2*charge)
    allcnt=comb(n-1,u-1)
    allM=u*sum(comb(n-1-b*j,u-1) for j in range(e//b+1))
    print('g u n, sizes in bits, M/all, M/admit, H/admit',g,u,n,(allcnt-1).bit_length(),(cnt-1).bit_length(),rate(F(allM,n*allcnt)),rate(F(M,n*cnt)),rate(F(charge,n*cnt)))
    if u==306: print('allcnt allM cnt M H',allcnt,allM,cnt,M,charge)
for g in (3,5):
    for u in (8,32,100,306,512):
        check()
        rows(g,u)
lo=F(0)
hi=F(1,3)
ml=F((3**65536).bit_length()-1,65536)-1
mh=ml+F(1,65536)
def bounds(q):
    t=(1-3*q)**3/(q*(1-2*q)**2)
    return ((2-3*mh)*t/(1+t),(2-3*ml)*t/(1+t),(2*ml-1)*2*t/(1+2*t),(2*mh-1)*2*t/(1+2*t))
def root(i):
    a,b=lo,hi
    for _ in range(48):
        q=(a+b)/2
        if sum(bounds(q)[i::2])>q: a=q
        else: b=q
    return a,b
a=root(0)[0]
b=root(1)[1]
jl,jh=bounds(b)[2],bounds(a)[3]
low=(a+a*(ml-b-jh/2)/(1-2*a))/(1+mh)
high=(b+b*(mh-a-jl/2)/(1-2*b))/(1+ml)
print('scaled enclosing endpoints, add one to upper',rate(a),rate(b),rate(low),rate(high))
```

### A outcome

Exit 0. All matching and gap counts agree. The two bit columns give ceiling base-two logarithms of the population sizes, before transmitting an endpoint. The last line encloses the matching density and the conditional read rate respectively, with directed rounding as specified.

```text
g u n, sizes in bits, M/all, M/admit, H/admit 3 8 13 10 6 7148407 6769230 1790209
g u n, sizes in bits, M/all, M/admit, H/admit 3 32 51 45 31 7267637 6979403 1980715
g u n, sizes in bits, M/all, M/admit, H/admit 3 100 159 147 102 7287847 7023515 2036193
g u n, sizes in bits, M/all, M/admit, H/admit 3 306 485 456 319 7302341 7037353 2035595
allcnt allM cnt M H 116821218402693410872048668852074263743156077876822660689196972269611652985101735306041863043547194228397032472824987755987056240170021168 41373821646424717927098813643832651524401289787213521680223568932758386381976816082835346361962805732010915454723696364222912088564689679184 625944814716003378762024308812827358398264647574669220903370165012626205717396360169710658202235 213642263708186637952937695541473830027185743521002531218553308883365245495461425942586574891409027 61797279898499638086066374942848127831436408477891309612986633293564294756109221142663174839624501
g u n, sizes in bits, M/all, M/admit, H/admit 3 512 812 766 537 7301039 7037019 2040221
g u n, sizes in bits, M/all, M/admit, H/admit 5 8 19 15 8 4680479 4210526 0
g u n, sizes in bits, M/all, M/admit, H/admit 5 32 75 70 39 4768495 4266666 0
g u n, sizes in bits, M/all, M/admit, H/admit 5 100 233 225 128 4796830 4291845 0
g u n, sizes in bits, M/all, M/admit, H/admit 5 306 711 695 399 4808651 4303797 0
allcnt allM cnt M H 139058310831554553003949311446308071098153514014999524065511139861488818378924778686752364450181565875051413507251420909146707439595002843200387131718165933859715740827298371355500395785221206875419055332974960 47543357732072231722589822301508476546704355163875560665383682610607472429719671846157472934737807311088645440021426977737515143755491371966581057089613883187730576612197369863690808053396445171970971738164101632 744251654336200343966190421893753493188800447618830834898135431129088020305915025027697823200518569765682861047980795632 227741006226877305253654269099488568915772936971362235478829441925500934213609997658475533899358682348298955480682123463392 0
g u n, sizes in bits, M/all, M/admit, H/admit 5 512 1189 1166 670 4810966 4306139 0
scaled enclosing endpoints, add one to upper 2076548 2076667 2041016 2041276
```
