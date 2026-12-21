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

## B · Direct shortcut comparison

Same limits and wrapper. For $g,a=(3,1),(3,-1),(3,5),(3,7),(5,1)$, odd starts $4097\le x<65536$, $n=8,16,24$ actual shortcuts, keep odd endpoints and all states at least 16. Check (6) and, when the gap rules permit decoding, reconstruct every whole action in reverse. Supply the numerical carry statistic $Q(2v)$ at a tie for $3x+1$, an explicit branch label in the changed-constant controls, no label for five. Compare (7) against actual reads. Print $g,a,n$, population, sum of $M$, admitted count, admitted sum of $M$, sum of $H$. Also lift every matched word of (8) for seven odds, endpoints odd, and repeat the direct check there. Print the same except for admitted sum of $M$. Memory check every 2048 starts or 1024 lifted words. No asymptotic inference from the low-height panel.

```python
import signal,resource
from collections import Counter
from itertools import combinations
signal.alarm(600)
def budget():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<2**30
def base(z):
    return 1<<(z.bit_length()-1)
def Q(x):
    q=0
    while x>=3:
        q^=x%6==2
        x//=3
    return q
def T(x,g,a):
    return (g*x+a)//2 if x%2 else x//2
def examine(x,n,g,a):
    v=x
    gaps=[]
    M=0
    for _ in range(n):
        if v%2:
            z=T(v,g,a)
            gaps.append([z.bit_length()-v.bit_length(),0])
        else:
            z=v//2
            gaps[-1][1]+=1
        if z<16: return
        M+=(2*z-a)%g==0
        v=z
    if not v%2: return
    b=2 if g==3 else 4
    assert M==sum(1+s//b for h,s in gaps)
    ok=True
    prev=False
    H=0
    for h,s in gaps:
        if s>h+1 or s<h and not prev: ok=False
        prev=(s==h)
        H+=int(g==3 and h==1 and s!=1)
    if not ok: return M,None
    # Reverse using only endpoint, duration and the supplied bit on a tie.
    route=[x]
    t=0
    while t<n:
        y=route[-1]
        if not y%2:
            y//=2
            t+=1
        else:
            p=g*y+a
            k=(p.bit_length()-y.bit_length())
            r=min((p&-p).bit_length()-1,k)
            y=p>>r
            t+=r
        route.append(y)
    assert route[-1]==v and n==t
    reads=0
    while t:
        B=base(v)
        P=[]
        for k in ((1,2) if g==3 else (2,3)):
            y,r=divmod((v<<k)-a,g)
            if not r and B<=y<2*B: P.append((y,k))
        assert len(P)<=1
        if P: y,k=P[0]
        elif g==3:
            k=1
            y=2*v
            alt,r=divmod(2*v-a,3)
            if v%2 and not r and B//2<=alt<B:
                reads+=1
                if a==1:
                    bit=Q(2*route[-2])
                    take=Q(4*v)^bit
                else:
                    take=route[-2]%2
                if take: y=alt
        else:
            k=next(j for j in range(1,5) if ((v<<j)-1)%5==0)
            if k<=2: y=((v<<k)-1)//5
            else: y,k=2*v,1
        t-=k
        route.pop()
        assert route[-1]==y
        v=y
    assert v==x and t==0 and reads==H
    return M,H
for g,a in [(3,1),(3,-1),(3,5),(3,7),(5,1)]:
    for n in (8,16,24):
        pop=S=N=m=h=0
        for x in range(4097,65536,2):
            if x%4096==1: budget()
            q=examine(x,n,g,a)
            if q is None: continue
            M,H=q
            pop+=1
            S+=M
            if H is not None:
                N+=1
                m+=M
                h+=H
        print('small',g,a,n,pop,S,N,m,h)
    u=7
    n=(g**u).bit_length()
    L=2*n+10
    count=admit=M=H=0
    for odds in combinations(range(1,n),u-1):
        if count%1024==0: budget()
        x=0
        for i in range(n+1):
            v=x
            for _ in range(i): v=T(v,g,a)
            if v%2!=int(i==0 or i==n or i in odds): x+=2**i
        x+=2**L-2**(n+1)
        q=examine(x,n,g,a)
        assert q is not None
        count+=1
        M+=q[0]
        if q[1] is not None:
            admit+=1
            H+=q[1]
    print('lift',g,a,n,count,M,admit,H)
```

### B outcome

Exit 0. Every direct check passed. Each small row includes only the specified whole observation, without truncating to a shorter visit. In the lift panel all four multiplier-three checks have 462 paths, 36 admissible and 84 total tie bits.

```text
small 3 1 8 15360 85320 2378 13118 3517
small 3 1 16 15260 166379 382 4231 1173
small 3 1 24 14539 237213 68 1129 340
lift 3 1 12 462 3871 36 84
small 3 -1 8 15360 85320 2389 13191 3552
small 3 -1 16 15302 166672 394 4383 1245
small 3 -1 24 14623 238541 86 1416 374
lift 3 -1 12 462 3871 36 84
small 3 5 8 15360 85320 2387 13184 3545
small 3 5 16 15321 166937 357 3945 1110
small 3 5 24 14633 238628 64 1069 303
lift 3 5 12 462 3871 36 84
small 3 7 8 15360 85320 2387 13166 3533
small 3 7 16 15336 167168 381 4246 1200
small 3 7 24 14652 238947 59 981 278
lift 3 7 12 462 3871 36 84
small 5 1 8 15360 71520 897 3309 0
small 5 1 16 15350 137031 95 691 0
small 5 1 24 15298 202007 7 80 0
lift 5 1 17 8008 62720 88 0
```

## C · Silent partial inverse

Same wrapper and limits. Every $z$ with $3\le z<2^{18}$ and $Q(2z)=0$ for the $3x+1$ inverse, at most 256 reverse steps. Stop on the first illegal odd decision, a state below three or a repeat. No interpolation across a failure. For every defined distinct prefix check the forward edge, silence, (2) as an exact product, and (5). Print checkpoints at lengths 8, 16, 24, 32, 64, 128, 256 if reached. Record the longest prefix and longest string of odd inverses, the largest correction factor $2^{\mathcal E}$ and, over prefixes with at least 16 steps, least $\log_2(w)/r$ by exact powering and greatest $z/w$. Records give $(z,r,u,w,\text{reverse word})$ with one for the odd inverse. Memory check every 4096 starts. This is a terminal-height-selected population and may not be pooled with the forward scan of 03.

```python
import signal,resource
from collections import Counter
from fractions import Fraction
signal.alarm(600)
def budget():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<2**30
def Q(x):
    q=0
    while x>=3:
        q^=x%6==2
        x//=3
    return q
def T(v):
    return (3*v+1)//2 if v%2 else v//2
stats=Counter()
slow=None
drop=Fraction(0)
err=Fraction(1)
longest=(0,)
oddmax=(0,)
for z in range(3,2**18):
    if z%4096==0: budget()
    if Q(2*z): continue
    stats['admitted']+=1
    seen={z}
    v=z
    a=b=1
    u=streak=0
    word=''
    for r in range(1,257):
        p=Q(4*v)
        if p and v%3!=2:
            stats['bad residue']+=1
            break
        if p:
            x=(2*v-1)//3
            if x<=2:
                stats['small']+=1
                break
            a*=2*v-1
            b*=2*v
        else: x=2*v
        if x in seen:
            stats['repeat']+=1
            break
        seen.add(x)
        assert T(x)==v and not Q(2*x) and not Q(x)
        v=x
        word+=str(p)
        streak=streak+1 if p else 0
        u+=p
        assert v*3**u*b==(z<<r)*a
        assert v>>r==z//3**u
        stats['prefixes']+=1
        stats['doublings']+=1-p
        stats['odd']+=p
        if r in (8,16,24,32,64,128,256):
            stats['r'+str(r)]+=1
            stats['zero'+str(r)]+=z<3**u
        record=(z,r,u,v,word)
        if r>=16:
            stats['long']+=1
            stats['longzero']+=z<3**u
            if slow is None or v**slow[1]<slow[3]**r: slow=record
            if z*drop.denominator>v*drop.numerator:
                drop=Fraction(z,v)
                falling=record
        if b*err.denominator>a*err.numerator:
            err=Fraction(b,a)
            errorrecord=record
        longest=max(longest,(r,-z,record))
        oddmax=max(oddmax,(streak,-r,-z,record))
    else: stats['capped']+=1
print(sorted(stats.items()))
print('longest',longest,'oddmax',oddmax)
print('slow',slow,'falling',falling,drop)
print('largest correction factor',errorrecord,err)
```

### C outcome

Exit 0. All exact checks passed. Every tested inverse stopped at a one of the decision test with incompatible modulo-three class. There was no length cap or repeated-state stop.

```text
[('admitted', 138058), ('bad residue', 138058), ('doublings', 207875), ('long', 1106), ('longzero', 156), ('odd', 97931), ('prefixes', 305806), ('r16', 378), ('r24', 9), ('r8', 6924), ('zero16', 37), ('zero24', 3), ('zero8', 18)]
longest (27, -53605, (53605, 27, 7, 3289763946, '000110010010000010001000010')) oddmax (8, -8, -32804, (32804, 8, 8, 1279, '11111111'))
slow (233, 16, 12, 27, '1101101011111011') falling (1367, 17, 13, 111, '10011111101101111') 1367/111
largest correction factor (8, 2, 2, 3, '11') 32/27
```

## D · Independent review of VEGA1/05

Same command, interpreter and limits as A, RSS checked after each map, cycle and length. No search for cycles. Check the two digit identities of Theorem 2.1 and the carry count of Proposition 2.2 for $g=3,5,7,9$, odd $|c|\le25$ coprime to $g$, $1\le v\le4096$, including the predicted exception. Reproduce the thirteen supplied control words of §2.5. For (13) of RIGEL1/03 on $3x+c$, $c=-1$ or admissible positive $c\le25$, test a sufficient inequality for the finite part $1\le s<40$, $\lfloor s/2\rfloor\le k<s$, $t=k+1$. Either $2\cdot3^k+2^{sH_2(t/s)}\ge2^s$ or $2^{sH_2(t/s)}$ pays for the exact upper parity tail and $50(3/2)^k$ more. Check by integer powers. The bound concerns every $L\ge s$ and every prescribed word.

```python
import signal,resource
from math import comb,gcd
signal.alarm(600)
def budget():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<2**30
def num(g,c,v):
    tau=max(0,-c)
    x=v
    q=h=0
    s=0
    r=1
    while x>tau:
        d=x*pow(c,-1,g)%g
        x=(x-c*d)//g
        q^=int(d==2 and x>tau and x%2==0)
        h^=int(d==1 and 2*s<r and 2*x>tau)
        s+=r*d
        r*=g
    return q,h
total=maps=0
for g in (3,5,7,9):
    for c in range(-25,26,2):
        if gcd(c,g)>1: continue
        maps+=1
        Q=lambda v:num(g,c,v)[0]
        T=lambda v:(g*v+c)//2 if v%2 else v//2
        for v in range(1,4097):
            assert Q(2*T(v))==Q(v)
            assert Q(4*T(v))==Q(2*v)^(v%2 and 2*v>max(0,-c))
            assert Q(2*v)==num(g,c,v)[1]
            total+=1
        budget()
print('maps,states',maps,total)
for g,c,v,length in ((3,1,1,2),(3,-1,1,1),(3,-1,5,3),(3,-1,17,11),
                     (3,5,1,3),(3,5,5,2),(3,5,19,5),(3,5,23,5),
                     (3,5,187,27),(3,5,347,27),(5,1,1,5),(5,1,13,7),(5,1,17,7)):
    w=v
    a=b=''
    for i in range(length):
        a+=str(w%2)
        b+=str(num(g,c,w)[0])
        w=(g*w+c)//2 if w%2 else w//2
        assert (w==v)==(i==length-1)
    print(g,c,v,a,b)
    budget()
trivial=slack=0
left=[]
for s in range(1,40):
    for k in range(s//2,s):
        t=k+1
        # 2^(s H_2(t/s)) >= z, by taking s-th powers
        def covers(z):
            return z<=0 or s**s>=z**s*t**t*(s-t)**(s-t)
        if covers(2**s-2*3**k):
            trivial+=1
            continue
        # subtract the exact upper parity tail and pay the extra endpoint term
        tail=sum(comb(s,i) for i in range(t,s+1))
        if s**s*2**(k*s)>=(tail*2**k+50*3**k)**s*t**t*(s-t)**(s-t):
            slack+=1
        else: left.append((s,k))
    budget()
print('trivial,slack,unresolved',trivial,slack,left)
assert not left
```

**Pre-execution amendment.** D has not run. In `num` replace `while x>tau:` by `while 2*x>tau:`. The count for the doubled input can use a prefix with $\tau/2<x\le\tau$ for negative constants. The long scan is finite because below $\tau$ a negative-constant prefix can stay at or below $\tau$ without descending, so implement the stopping test below instead of relying on strict descent there.

The final replacement line for D, superseding both earlier loop guards before execution, is `while x>tau or 2*x+c*int(2*s>=r)>tau:`. Those are the two actual prefixes $P^jv$ and $P^j(2v)$, each decreasing strictly while above $\tau$ and staying below or at $\tau$ thereafter. The guard `2*x>tau` by itself could loop indefinitely, e.g. at $x=\tau>0$. All other lines and limits unchanged. No execution of either earlier version.

### D outcome

Exit 1, final assertion failed. The 319488 state checks passed, and all supplied control words were reproduced. I raised the right sides of both counting comparisons to an extra power $s$ in the code. The unresolved list below is from that error, so it does not test the intended inequalities.

```text
maps,states 78 319488
3 1 1 10 00
3 -1 1 1 0
3 -1 5 110 000
3 -1 17 11110111000 00000001100
3 5 1 100 000
3 5 5 10 00
3 5 19 11100 00000
3 5 23 11010 00001
3 5 187 111111011101101001011110000 000000100111000001000100100
3 5 347 111110011111010100011011010 000001001000001001110000001
5 1 1 11000 00000
5 1 13 1110000 0000010
5 1 17 1100100 0000000
trivial,slack,unresolved 294 0 [(3, 1), (5, 2), (6, 3), (7, 3), (8, 4), (9, 4), (9, 5), (10, 5), (11, 5), (11, 6), (12, 6), (13, 6), (13, 7), (14, 7), (14, 8), (15, 7), (15, 8), (16, 8), (16, 9), (17, 8), (17, 9), (17, 10), (18, 9), (18, 10), (19, 9), (19, 10), (19, 11), (20, 10), (20, 11), (21, 10), (21, 11), (21, 12), (22, 11), (22, 12), (22, 13), (23, 11), (23, 12), (23, 13), (24, 12), (24, 13), (24, 14), (25, 12), (25, 13), (25, 14), (25, 15), (26, 13), (26, 14), (26, 15), (27, 13), (27, 14), (27, 15), (27, 16), (28, 14), (28, 15), (28, 16), (28, 17), (29, 14), (29, 15), (29, 16), (29, 17), (30, 15), (30, 16), (30, 17), (30, 18), (31, 15), (31, 16), (31, 17), (31, 18), (32, 16), (32, 17), (32, 18), (32, 19), (33, 16), (33, 17), (33, 18), (33, 19), (33, 20), (34, 17), (34, 18), (34, 19), (34, 20), (35, 17), (35, 18), (35, 19), (35, 20), (35, 21), (36, 18), (36, 19), (36, 20), (36, 21), (36, 22), (37, 18), (37, 19), (37, 20), (37, 21), (37, 22), (38, 19), (38, 20), (38, 21), (38, 22), (38, 23), (39, 19), (39, 20), (39, 21), (39, 22), (39, 23)]
Traceback (most recent call last):
  File "<stdin>", line 64, in <module>
AssertionError
```

## E · Correct only the finite comparisons of D

Same command, interpreter, limits, every $1\le s<40$ and $\lfloor s/2\rfloor\le k<s$, all the constants and both tests of D. With $t=k+1$, the exponential $2^{sH_2(t/s)}$ already equals $s^s/(t^t(s-t)^{s-t})$ exactly, taking $0^0=1$. Compare by clearing denominators once. RSS check after each length. No repeat of the digit and control tests.

```python
import signal,resource
from math import comb,gcd
signal.alarm(600)
def budget():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<2**30
trivial=slack=0
left=[]
for s in range(1,40):
    for k in range(s//2,s):
        t=k+1
        # 2^(s H_2(t/s)) >= z, after clearing the denominator
        def covers(z):
            return z<=0 or s**s>=z*t**t*(s-t)**(s-t)
        if covers(2**s-2*3**k):
            trivial+=1
            continue
        # subtract the exact upper parity tail and pay the extra endpoint term
        tail=sum(comb(s,i) for i in range(t,s+1))
        if s**s*2**k>=(tail*2**k+50*3**k)*t**t*(s-t)**(s-t):
            slack+=1
        else: left.append((s,k))
    budget()
print('trivial,slack,unresolved',trivial,slack,left)
assert not left
```

### E outcome

Exit 0. All 400 comparisons covered. There were 337 cases where the trivial count suffices and 63 covered by the exact parity tail plus extra endpoint allowance.

```text
trivial,slack,unresolved 337 63 []
```
