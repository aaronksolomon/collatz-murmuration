# LD01 GABBRO1 · bounded exact runs

## 1 · Part A · registered before execution

2026-12-20 Pacific. Darwin arm64, Python 3.9.6 standard library, one process. Save the following block as a.py in scratch and run `timeout 300 python3 -I a.py`. Wall cap 300 s. Budget 8 GB, streaming, no large arrays (only ties retained at base 3, even all 273760 tuples fit). One checkpoint per height and a final check count. No external calls. Exact counts and integer tests, log labels by bit length of the hundredth power.

Integers. Enumerate G4 modulo overall sign and common exponent translation at 20, 30, 40, 60 for 3 and 4. Report maximum valuation, multiplicity and first three base-3 winners (sign of constant followed by signed exponents). Check cutoff identities and LTE through 96, both signed low residues after primitive reduction and the radical estimate through 14. These are identity checks, no new randomness test. The discount for later zero runs excludes binary space with no active summand and any stretch avoidable by separating a low subsum from a divisible upper one. No interior maxima sought here.

```python
from itertools import combinations, product
from math import gcd, comb

def v(x):
    return (x & -x).bit_length()-1

def rad(x):
    d, r = 2, 1
    while d*d <= x:
        if x%d == 0:
            r *= d
            while x%d == 0:
                x //= d
        d += 1
    return r*x

for b in (3, 4):
    for k in (20, 30, 40, 60):
        best, count, winners = -1, 0, []
        for i,j,h in combinations(range(1,k+1),3):
            for a,c,d in product((-1,1),repeat=3):
                n = b**h + d*b**j + c*b**i + a
                assert n>0
                z = v(n)
                count += 1
                if z > best:
                    best, winners = z, []
                if z == best and b==3:
                    winners.append((a,c*i,d*j,h))
        assert count == 8*comb(k,3)
        # certify floor of 100 log2(count)
        print(b,k,count,(count**100).bit_length()-1,best,
              len(winners) if b==3 else count,winners[:3])

tests = [0,0,0,0]
for k in range(1,97):
    n = 3**k
    assert v(n-1)==(1 if k%2 else 2+v(k))
    assert v(n+1)==(2 if k%2 else 1)
    for m in range(1,n.bit_length()+1):
        t, z = 2**m, n%2**m
        for l in range(1,m+1):
            a = m-l
            w = z >> a
            assert (w==0)==(z<2**a)
            assert (w==2**l-1)==(t-z<=2**a)
            assert (min(z,t-z)==2**a)==(l==m and w==2**l-1)
            tests[0]+=1
        if k>=16:
            l = (k**3).bit_length()
            assert (min(z,t-z)*2**l > t) == (m<l or
                (z>>(m-l)) not in (0,2**l-1))
            tests[1]+=1
    for a in range(n.bit_length()):
        for r in (n%2**a,n%2**a-2**a):
            if r==0:
                continue
            h=v(n-r)
            s=(n-r)>>h
            g=gcd(n,abs(r))
            assert g==gcd(n,s) and g%2 and s>0
            assert 2**h * (s//g) == n//g-r//g
            assert g<=abs(r) and s*2**h<=2*n
            tests[2]+=1
            if k<=14:
                assert rad(n//g*abs(r//g)*(s//g)*2**h)<=6*abs(r//g)*(s//g)
                tests[3]+=1
print('cuts,thresholds,reductions,radicals',tests)
```

### Outcome 1

Exit 1, 0.842615219 s.

```text
3 20 9120 1315 13 2 [(1, -2, -13, 19), (1, -7, 16, 18)]
3 30 32480 1498 15 2 [(-1, -1, 3, 26), (-1, 9, -17, 24)]
3 40 79040 1627 16 2 [(1, 22, -25, 34), (-1, -27, 35, 40)]
3 60 273760 1806 20 1 [(1, -46, -49, 59)]
4 20 9120 1315 0 9120 []
4 30 32480 1498 0 32480 []
4 40 79040 1627 0 79040 []
4 60 273760 1806 0 273760 []
```

All enumeration rows printed. The subsequent equality test failed at line 47. At full width the distance can equal one unit on either side. For example 9 modulo 4 is 1, with no two equal low digits. The two directed tests stand, but the auxiliary symmetric assertion omitted that side.

## 2 · Part A · corrected equality check, registered before execution

Same environment, predicates, bounds and checkpoints. Run `timeout 300 python3 -I b.py` with b.py identical to a.py except that line 47 is now

```python
            assert (min(z,t-z)==2**a)==(l==m and z in (1,t-1))
```

### Outcome 2

Exit 0, 1.3796720310000001 s.

```text
3 20 9120 1315 13 2 [(1, -2, -13, 19), (1, -7, 16, 18)]
3 30 32480 1498 15 2 [(-1, -1, 3, 26), (-1, 9, -17, 24)]
3 40 79040 1627 16 2 [(1, 22, -25, 34), (-1, -27, 35, 40)]
3 60 273760 1806 20 1 [(1, -46, -49, 59)]
4 20 9120 1315 0 9120 []
4 30 32480 1498 0 32480 []
4 40 79040 1627 0 79040 []
4 60 273760 1806 0 273760 []
cuts,thresholds,reductions,radicals [383670, 7230, 14760, 334]
```

All corrected assertions passed. No claim about the validity of the conjectures follows.

## 3 · ladder identity and construction checks · registered before execution

Integers. Check the product inequality for splitting minimal zero-sum vectors (four nonzero coordinates of magnitude at most 5, fifth forced, prefix lengths 2 to 4, coefficient check on pairs). For corresponding blocks at bases 2 and 3, test each occurrence against the last stored one through exponent 30, testing the projective product and exact branch only. Test the rectangular positive representation on [0,6^k) through k=6 starting at 3, then five boundary inputs per k at 32,128,512,2048, and both prescribed long-gap witnesses. Check staircase count, oddness and extreme height on the lower critical rows 2 to 16. No residue or orbit test. Output by section, no stored evidence beyond counters, small arrays and dictionary below 100000 keys.

Same Darwin / Python environment and 8 GB ceiling as run 1. Save as c.py and use `timeout 300 python3 -I c.py` (300 s wall). No installations or external jobs.

```python
from itertools import product, combinations
from fractions import Fraction
from math import prod, comb
from collections import Counter

def U(n):
    n=abs(n)
    assert n
    for p in (2,3):
        while n%p==0: n//=p
    return n
def P(z):
    h=max(map(abs,z))
    for p in (2,3):
        y=z
        while all(a%p==0 for a in y):
            y=[a//p for a in y]
            h=Fraction(h,p)
    return Fraction(prod(U(i) for i in z),h)

def minimal(z):
    return not any(sum(j)==0 for n in range(1,len(z))
                   for j in combinations(z,n))
count=0
for z in product((*range(-5,0),*range(1,6)),repeat=4):
    z=z+(-sum(z),)
    if not minimal(z):continue
    for i in (2,3,4):
        A=z[:i]
        B=(sum(A),)+z[i:]
        assert minimal(B) and P(B)*P(A)<=i*P(z)
        if i==2:
            w=(A[0]*A[1],-A[0]*A[1])
            assert P(w)<=5**(i+2)*P(A)
        count+=1
print("splits",count)

for p,q in ((2,3),(3,2)):
    data={}
    checks=Counter()
    for k in range(1,31):
        n=q**k
        j=0
        while p**j<=n:
            l=1
            while p**(j+l-1)<=n:
                key=(l,(n//p**j)%p**l)
                if key in data:
                    z,t=data[key]
                    X,Z=n*p**t,z*p**j
                    E=(n%p**j)*p**t-(z%p**t)*p**j
                    Y=X-Z-E
                    assert Y%p**(j+t+l)==0
                    if E:
                        v=(X,-Z,-E)+((-Y,) if Y else ())
                        assert minimal(v) and P(v)*p**l <= p*2
                        checks['Y' if Y else 'no Y']+=1
                    else:
                        assert j==t and p**l<=4*k
                        checks['exact']+=1
                data[key]=n,j
                l+=1
            j+=1
    print("matches",p,checks)

def encode(n,k,h):
    Q=1<<(k-h)
    C,D=divmod(n//Q,3**k)
    B=n%Q
    ans=[(i+k-h,k) for i in range(h) if (C>>i)&1]
    mod=3
    while 2*mod<=h: mod*=3
    w=0
    while 3**w<mod:w+=1
    digits={pow(2,a,mod):a for a in range(2*mod//3)}
    assert len(digits)==2*mod//3
    for y,offset in ((D,k-h),(B,0)):
        j=0
        while y>=2**h:
            if y%3==0:y//=3;j+=1;continue
            a=digits[y%mod]
            ans.append((offset+a,j))
            assert (y-2**a)%mod==0
            y=(y-2**a)//mod
            j+=w
        while y:
            ans.extend([(offset,j)]*(y%3))
            j+=1
            y//=3
    assert all(0<=i<=k and 0<=j<=k for i,j in ans)
    assert sum(2**i*3**j for i,j in ans)==n
    assert len(ans)<=h+4*h+(2*k//w)+2
    return ans

for k in (3,4,5,6,32,128,512,2048):
    h=max(2,k//max(2,(k.bit_length()-1)**2))
    M=(6**k).bit_length()-1
    hi=6**k
    tests=range(hi) if k<=6 else (0,1,hi-1,hi//2,2**M-1)
    longest=max(len(encode(n,k,h)) for n in tests)
    v=encode(2**M-1,k,h)
    a=encode(2**(M-1)-1,k-1,h)
    assert min(i for i,j in v)==0
    assert 3+2*sum(2**i*3**j for i,j in a)==2**M+1
    print("box",k,h,len(tests),longest,M,len(v)+1,len(a)+1)

for n in range(2,17):
    u=0
    while 3**(u+1)<2**n:u+=1
    r=[sum(3**(u-i-1)*2**a for i,a in enumerate((0,)+p))
       for p in combinations(range(1,n),u-1)]
    assert len(set(r))==comb(n-1,u-1) and all(i%2 for i in r)
    assert max(r)==3**(u-1)+2**(n-u+1)*(3**(u-1)-2**(u-1))
    if n in (8,12,16):print("stair",n,u,len(r),max(r).bit_length())
```

### Outcome 3

Exit 1, 0.36083968 s.

```text
splits 10998
matches 2 Counter({'Y': 5123, 'exact': 5})
matches 3 Counter({'Y': 1015, 'exact': 2, 'no Y': 2})
```

The first interior example failed the sum assertion in encode. Multiplication by 2 reserves one binary exponent. The test also removed a ternary exponent, leaving insufficient capacity already at k=3. Keep the full ternary cap b=k in this call, with binary cap k-1.

## 4 · registered correction before execution

Same domain, environment, checks, limits and checkpoints as the preceding run. Copy c.py to d.py with the following substitutions in order (removed lines together then replacements in corresponding order), then `timeout 300 python3 -I d.py`.

```diff
-def encode(n,k,h):
-    C,D=divmod(n//Q,3**k)
-    ans=[(i+k-h,k) for i in range(h) if (C>>i)&1]
-    assert all(0<=i<=k and 0<=j<=k for i,j in ans)
-    assert len(ans)<=h+4*h+(2*k//w)+2
-    a=encode(2**(M-1)-1,k-1,h)
+def encode(n,k,h,b=None):
+    if b is None:b=k
+    C,D=divmod(n//Q,3**b)
+    ans=[(i+k-h,b) for i in range(h) if (C>>i)&1]
+    assert all(0<=i<=k and 0<=j<=b for i,j in ans)
+    assert len(ans)<=h+4*h+((k+b)//w)+2
+    a=encode(2**(M-1)-1,k-1,h,k)
```

### Outcome 4

Exit 0, 0.940850821 s.

```text
splits 10998
matches 2 Counter({'Y': 5123, 'exact': 5})
matches 3 Counter({'Y': 1015, 'exact': 2, 'no Y': 2})
box 3 2 216 7 7 4 3
box 4 2 1296 9 10 6 6
box 5 2 7776 11 12 9 7
box 6 2 46656 12 15 10 11
box 32 2 5 50 82 40 40
box 128 2 5 180 330 134 142
box 512 6 5 395 1323 347 348
box 2048 16 5 1568 5294 1350 1362
stair 8 5 35 11
stair 12 7 462 16
stair 16 10 5005 22
```

All assertions passed. Box columns are k, h, count tested, largest weight tested, M, weights for the valuation and interior examples respectively. Stair columns are n, u, number of values and largest bit length. These are checks on the reductions, not tests of the underlying Diophantine approximation theorems.

## 5 · Part C enumeration · registered before execution

Part C, integers. Exhaust G at k=20 and F at k=(32,12,7,4,3) respectively for t=2..6 at bases 3 and 4. Allow repeats in F, quotient permutations and sign. F4 here means replace 3 by 4, identify identical binary atoms, require actual odd term. G at base 4 keeps all translated descriptions for the interior test and strips the forced common binary power for valuation. V uses min b=0 at base 3 (and translated G control), all F control multisets already have min effective exponent 0. Eligible means v>0, eliminating parity-forced zeroes. J uses all descriptions, positive total and positive low remainder, internal zeros only, excluding every exact subset remainder per B1. Counts by description and distinct integer, floor 100 log2(description count), maxima and ties by description and integer, first two examples when positive at base 3. Check dependent control upper bounds and stronger zero J prediction. Checkpoint per row. Sequential sweeps, at most a few million integers per set and at most four such sets at once, far below 8 GB.

Same Darwin / Python environment and 8 GB ceiling as run 1. Save as e.py and use `timeout 300 python3 -I e.py` (300 s wall). No installations or external jobs.

```python
from itertools import combinations, combinations_with_replacement, product

def val(n):
    return (n&-n).bit_length()-1

def gap(n,sums):
    # After each 1, inspect the whole next internal zero block.
    low=n&-n
    rest=n-low
    best=0
    while rest:
        bit=rest&-rest
        if bit>2*low and n-rest not in sums:
            best=max(best,bit.bit_length()-low.bit_length()-1)
        low=bit
        rest-=bit
    return best

def sweep(f,b,t,k):
    if f=='G':
        atoms=[(b**j,0 if b==3 else 2*j,j) for j in range(k+1)]
        lists=combinations(atoms,t)
    elif b==3:
        atoms=sorted((2**i*3**j,i,j) for i in range(k+1) for j in range(k+1))
        lists=combinations_with_replacement(atoms,t)
    else:
        # 0 <= a+2b <= 3k. Collapse equal effective binary atoms.
        atoms=[(2**i,i,0) for i in range(3*k+1)]
        lists=((atoms[0],)+w for w in combinations_with_replacement(atoms,t-1))
    signs=[s+(1,) for s in product((1,-1),repeat=t-1)]
    size,canonical,eligible=0,0,0
    totals=set()
    norm=set()
    high=[-1,-1]
    ties=[0,0]
    winners=[set(),set()]
    first=[[],[]]
    for w in lists:
        if f=='F' and not any(u[1]==0 for u in w):continue
        bot=min(u[1] for u in w)
        normal=(w[0][2]==0 if f=='G' else min(u[2] for u in w)==0)
        eq=[j for j in range(t-1) if w[j]==w[j+1]]
        for sig in signs:
            if any(sig[j]!=sig[j+1] for j in eq):continue
            xs=tuple(s*u[0] for s,u in zip(sig,w))
            n=sum(xs)
            if not n:continue
            if n<0:
                n=-n
                xs=tuple(-i for i in xs)
            sums={0}
            for x in xs:
                if -x in sums:break
                sums.update([x+y for y in sums])
            else:
                size+=1
                totals.add(n)
                j=gap(n,sums)
                v=val(n)-bot
                if b==4:assert j==0 and v<=t-1
                if normal:
                    canonical+=1
                    norm.add(n)
                    eligible+=v>0
                for idx,m in enumerate((v,j)):
                    if idx==0 and not normal:continue
                    if m>high[idx]:
                        high[idx]=m
                        ties[idx]=0
                        winners[idx].clear()
                        first[idx].clear()
                    if m==high[idx]:
                        ties[idx]+=1
                        winners[idx].add(n)
                        if len(first[idx])<2:first[idx].append(xs)
    def bits(x):return (x**100).bit_length()-1
    print(f,b,t,k,'V',canonical,len(norm),bits(canonical),eligible,
          high[0],ties[0],len(winners[0]),'J',size,len(totals),bits(size),
          high[1],ties[1],len(winners[1]),flush=True)
    if b==3:
        print("examples",first[0] if high[0] else [],first[1] if high[1] else [],flush=True)

for family in ('G','F'):
    for t in range(2,7):
        for b in (3,4):
            sweep(family,b,t,20 if family=='G' else (32,12,7,4,3)[t-2])
```

### Outcome 5

Exit 1, 0.00004105 s.

```text
G 3 2 20 V 40 40 532 40 6 1 1 J 420 420 871 9 4 4
examples [(-1, 43046721)] [(6561, 59049), (-6561, 531441)]
G 4 2 20 V 40 40 532 0 0 40 40 J 420 420 871 0 420 420
G 3 3 20 V 760 760 956 0 0 760 760 J 5320 5320 1237 12 1 1
examples [] [(81, -177147, 1162261467)]
```

Control falsification at t=3. The extra prediction J=0 fails. For 16−4−1=11 the 2-bit remainder is 3, not a subset, and bit 2 is zero. The negative atom at that bit and a borrow make another borrow. Retain B1’s proved t−1 cap, remove the false assertion and rerun from the beginning. This counts as a run.

## 6 · registered correction before execution

Same domain, environment, checks, limits and checkpoints as the preceding run. Copy e.py to f.py with the following substitutions in order (removed lines together then replacements in corresponding order), then `timeout 300 python3 -I f.py`.

```diff
-                if b==4:assert j==0 and v<=t-1
+                if b==4:assert j<=t-1 and v<=t-1
```

### Outcome 6

Exit 0, within 300 s wall (poll times omitted).

```text
G 3 2 20 V 40 40 532 40 6 1 1 J 420 420 871 9 4 4
examples [(-1, 43046721)] [(6561, 59049), (-6561, 531441)]
G 4 2 20 V 40 40 532 0 0 40 40 J 420 420 871 0 420 420
G 3 3 20 V 760 760 956 0 0 760 760 J 5320 5320 1237 12 1 1
examples [] [(81, -177147, 1162261467)]
G 4 3 20 V 760 760 956 0 0 760 760 J 5320 5320 1237 1 1330 1330
G 3 4 20 V 9120 9120 1315 9120 13 2 2 J 47880 47880 1554 15 1 1
examples [(1, -9, -1594323, 1162261467), (1, -2187, 43046721, 387420489)] [(9, 27, -177147, 1162261467)]
G 4 4 20 V 9120 9120 1315 0 0 9120 9120 J 47880 47880 1554 1 17955 17955
G 3 5 20 V 77520 77520 1624 0 0 77520 77520 J 325584 325584 1831 19 1 1
examples [] [(81, 243, 6561, 1594323, 387420489)]
G 4 5 20 V 77520 77520 1624 0 0 77520 77520 J 325584 325584 1831 1 162792 162792
G 3 6 20 V 496128 496128 1892 496128 20 1 1 J 1736448 1736448 2072 18 8 8
examples [(-1, 81, 243, 6561, 1594323, 387420489)] [(1, 81, 243, 6561, 1594323, 387420489), (-1, 81, -19683, -531441, 43046721, 387420489)]
G 4 6 20 V 496128 496128 1892 0 0 496128 496128 J 1736448 1736448 2072 1 1031016 1031016
F 3 2 32 V 4225 4178 1204 65 7 1 1 J 70785 69114 1611 18 1 1
examples [(-1, 1853020188851841)] [(387420489, 42645432044894552064)]
F 4 2 32 V 193 192 759 1 1 1 1 J 193 192 759 0 193 192
F 3 3 12 V 146637 92667 1716 11252 14 1 1 J 686885 354294 1938 18 1 1
examples [(-1, 81, 2834352)] [(-243, 20736, 725594112)]
F 4 3 12 V 2664 2389 1137 71 2 1 1 J 2664 2389 1137 1 595 595
F 3 4 7 V 956292 74176 1986 165849 15 2 1 J 2308667 119581 2113 16 2 1
examples [(-1, -36, -2187, 34992), (27, -64, -2187, 34992)] [(-3, -144, -8748, 139968), (96, -243, -8748, 139968)]
F 4 4 7 V 13204 8094 1368 841 3 1 1 J 13204 8094 1368 2 171 171
F 3 5 4 V 569578 2898 1911 175263 11 4 1 J 838710 3325 1967 10 47 1
examples [(-1, -3, 108, 648, 1296), (-1, -3, 324, 432, 1296)] [(-1, -2, 108, 648, 1296), (-1, -2, 324, 432, 1296)]
F 4 5 4 V 15803 3369 1394 2026 4 1 1 J 15803 3369 1394 3 36 36
F 3 6 3 V 422013 805 1868 161102 9 39 1 J 501382 882 1893 8 120 1
examples [(1, 1, 6, 72, 216, 216), (1, 1, 24, 54, 216, 216)] [(-1, -2, 12, 72, 216, 216), (-1, -2, -24, 108, 216, 216)]
F 4 6 3 V 18680 1322 1418 3412 5 1 1 J 18680 1322 1418 4 10 10
```

All enumerations completed, including repeated binary atoms. Columns after family, base, t and k are V descriptions, V integers, floor log label in hundredths, eligible, V maximum, V winning descriptions and integers, then J descriptions, J integers, floor log label, J maximum, J winning descriptions and integers. Zero maxima count the full population as formal ties. Examples use signed term values.

## 7 · V4 discriminator and control identities · registered before execution

Integers. Freeze test before extending A3. Conjecture V4: all normalized G4 with height k at least 3 satisfy v2 at most ceil(4 log2 k)+1. Test all caps through 4096. Brute to 32, then hash the low pair mod 2^14 and inspect every match with i<j<h, since the running maximum is already at least 14. Count record changes, ties, first record witness, represented cases, matches and failing caps. Base 4 valuation zero by oddness, function-field failure by the Frobenius family in the return. Check the arithmetic of the sharp dependent borrow example through m=24,t=7 and of balanced ternary powers and powers plus 1 through exponent 100. Less than 20000 low pairs, 4097 exact powers, no large output.

Same Darwin / Python environment and 8 GB ceiling as run 1. Save as g.py and use `timeout 300 python3 -I g.py` (300 s wall). No installations or external jobs.

```python
from itertools import product
from math import comb
def v(n):
    return (n&-n).bit_length()-1

K=4096
mask=2**14-1
x=[3**i for i in range(K+1)]
tab={}
for i in range(1,K-1):
    for a,b in product((1,-1),repeat=2):
        tab.setdefault((a+b*x[i])&mask,[]).append((i,a,b))
best=0
cases,hits,failures=0,0,0
for h in range(3,K+1):
    old=best
    for j in range(2,h):
        for c in (1,-1):
            candidates=tab.get((-x[h]-c*x[j])&mask,())
            if h<=32:
                candidates=[(i,a,b) for i in range(1,j) for a,b in product((1,-1),repeat=2)]
            for i,a,b in candidates:
                if i>=j:continue
                u=v(x[h]+c*x[j]+b*x[i]+a)
                if h>32:assert u>=14
                hits+=u>=14
                if u>best:best,winner,ties=u,(a,b*i,c*j,h),0
                if u==best:ties+=1
    cases+=8*comb(h-1,2)
    assert cases==8*comb(h,3)
    if h>=32:assert best>=14
    if h in (20,30,40,60,128,256,512,1024,2048,4096) or old!=best:
        print(h,best,ties,winner)
    failures+=best>((h**4-1).bit_length()+1)
print('represented,>=14,failures',cases,hits,failures)
for m in range(1,25):
    for t in range(2,8):
        y=2**(m+t-1)-sum(2**i for i in range(m,m+t-2))-1
        assert y==2**(m+t-2)+(2**m-1)
for m in range(2,101):
    for n in (2**m,2**m+1):
        a=n;terms=[];j=0
        while a:
            d=(a+1)%3-1
            a=(a-d)//3
            if d:terms.append(d*3**j)
            j+=1
        assert sum(terms)==n and (n%2==0 or 1 not in terms)
print('borrow, balanced',24*6,99*2)
```

### Outcome 7

Exit 0, within 300 s wall (poll times omitted).

```text
3 5 1 (-1, -1, 2, 3)
4 6 1 (1, 2, -3, 4)
5 8 1 (1, 1, 2, 5)
6 9 1 (-1, 3, -5, 6)
11 10 1 (-1, -1, 2, 11)
12 12 1 (-1, 5, -9, 12)
18 13 1 (1, -7, 16, 18)
20 13 2 (1, -7, 16, 18)
24 15 1 (-1, 9, -17, 24)
30 15 2 (-1, 9, -17, 24)
34 16 1 (1, 22, -25, 34)
40 16 2 (1, 22, -25, 34)
41 17 1 (-1, 14, -19, 41)
48 18 1 (-1, 17, -33, 48)
59 20 1 (1, -46, -49, 59)
60 20 1 (1, -46, -49, 59)
73 21 1 (1, -3, -50, 73)
113 22 1 (1, -42, -67, 113)
128 22 1 (1, -42, -67, 113)
178 24 1 (1, -33, 94, 178)
253 25 1 (-1, 39, 201, 253)
256 25 1 (-1, 39, 201, 253)
384 27 1 (-1, 129, -257, 384)
421 28 1 (1, 219, 420, 421)
512 28 1 (1, 219, 420, 421)
768 30 1 (-1, 257, -513, 768)
1024 30 1 (-1, 257, -513, 768)
1082 33 1 (-1, 615, -741, 1082)
2048 33 2 (-1, 615, -741, 1082)
3004 34 1 (1, -983, 1014, 3004)
3072 36 1 (-1, 1025, -2049, 3072)
3589 37 1 (-1, -592, -1276, 3589)
3727 41 1 (1, -2358, -3213, 3727)
4096 41 1 (1, -2358, -3213, 3727)
represented,>=14,failures 91558871040 11176620 0
borrow, balanced 144 198
```

The first tuple is retained if a tie subsequently appears. Counts include all heights through the cap. All caps passed the V4 test. Rows h=12,24,48,384,768,3072 suggest an exact cube family.

## 8 · structural record test · registered before execution

Integers. Follow-up to run 7. Test the signed dilation families X^r−1−r X^((r−1)/2)(X−1), r=3^e, X=3^d, exponents distinct with ordering 0<i<j<h=rd through 4096. Check predicted valuation for v2(X−1)>v2(e), classify alternating moment solutions after matching the two ternary pairs for slopes up to 32 and coefficients 1..81 powers of 3. Rerun G4 records to 4096 after deleting cubes, and then this complete ordered family. Enumerate all signs to 64 then match mod 2^17, since all running maxima must be at least 17 there. Use low 64 bits, with exact fallback if zero. Same controls as run 7. Small tables and counters at selected heights.

Same Darwin / Python environment and 8 GB ceiling as run 1. Save as h.py and use `timeout 300 python3 -I h.py` (300 s wall). No installations or external jobs.

```python
from itertools import product
from math import comb
def v(n):
    return (n&-n).bit_length()-1
K=4096
family={}
r=3
e=1
while r<=K:
    for d in range(1,K//r+1):
        i=(r-1)*d//2+e
        j=i+d
        h=r*d
        if j>=h:continue
        y=3**d
        w=y**r-1-r*y**((r-1)//2)*(y-1)
        assert w==3**h-3**j+3**i-1
        if v(y-1)>v(e):assert v(w)==3*v(y-1)+v(e)
        family[(-1,i,-j,h)]=(e,d,v(w))
    e+=1
    r*=3
print("family",len(family))
# Check the coefficient classification for slopes 0,a,b,c up to 32.
weights=[3**j for j in range(5)]
matches=[]
for c in range(3,33):
    for a in range(1,c-1):
        for b in range(a+1,c):
            for A,B in product(weights,repeat=2):
                for C,D in {(A,B),(B,A)}:
                    if min(A,B,C,D)>1:continue
                    if B*a-C*b+D*c or B*a*a-C*b*b+D*c*c:continue
                    assert c==a+b and A==D==1 and B==C and B*(b-a)==c
                    matches.append((a,b,c,B))
print("slope checks",len(matches))
mask=2**17-1
x=[pow(3,i,2**64) for i in range(K+1)]
tab={}
for i in range(1,K-1):
    for a,b in product((1,-1),repeat=2):
        tab.setdefault((a+b*x[i])&mask,[]).append((i,a,b))
best=[0,0,0]
ties=[0,0,0]
rec=[[],[],[]]
counts=[0,0,0]
for h in range(3,K+1):
    prev=best[:]
    for j in range(2,h):
        for c in (1,-1):
            target=(-x[h]-c*x[j])&mask
            opts=tab.get(target,())
            if h<=64:
                opts=[(i,a,b) for i in range(1,j) for a,b in product((1,-1),repeat=2)]
            for i,a,b in opts:
                if i>=j:continue
                u0=(x[h]+c*x[j]+b*x[i]+a)%(2**64)
                u=v(u0 or (3**h+c*3**j+b*3**i+a))
                sig=(a,b*i,c*j,h)
                z=family.get(sig)
                idx=0 if z is None else (1 if z[0]==1 else 2)
                counts[idx]+=u>=17
                for l in ([0,1,2] if idx==0 else [0] if idx==1 else [0,1]):
                    if u>best[l]:
                        best[l],ties[l]=u,0
                    if u==best[l]:ties[l]+=1
    for l in range(3):
        if best[l]>prev[l]:rec[l].append((h,best[l]))
    if h>=64:assert min(best)>=17
    if h in (12,24,48,96,192,384,768,1536,3072,4096):
        print(h,best,ties)
print('threshold counts, all records',counts,rec[0])
print('records excluding cubes',rec[1])
print('records excluding classified families',rec[2])
```

### Outcome 8

Exit 0, within 300 s wall (poll times omitted).

```text
family 2042
slope checks 14
12 [12, 11, 11] [1, 1, 1]
24 [15, 13, 13] [1, 2, 2]
48 [18, 17, 17] [1, 1, 1]
96 [21, 21, 21] [2, 1, 1]
192 [24, 24, 24] [2, 1, 1]
384 [27, 25, 25] [1, 2, 2]
768 [30, 28, 28] [1, 7, 7]
1536 [33, 33, 33] [2, 1, 1]
3072 [36, 34, 34] [1, 2, 2]
4096 [41, 41, 41] [1, 1, 1]
threshold counts, all records [1396391, 85, 44] [(3, 5), (4, 6), (5, 8), (6, 9), (11, 10), (12, 12), (18, 13), (24, 15), (34, 16), (41, 17), (48, 18), (59, 20), (73, 21), (113, 22), (178, 24), (253, 25), (384, 27), (421, 28), (768, 30), (1082, 33), (3004, 34), (3072, 36), (3589, 37), (3727, 41)]
records excluding cubes [(3, 5), (4, 6), (5, 8), (9, 9), (11, 10), (12, 11), (18, 13), (26, 15), (34, 16), (41, 17), (59, 20), (73, 21), (113, 22), (178, 24), (253, 25), (421, 28), (1004, 29), (1060, 30), (1082, 33), (3004, 34), (3589, 37), (3727, 41)]
records excluding classified families [(3, 5), (4, 6), (5, 8), (9, 9), (11, 10), (12, 11), (18, 13), (26, 15), (34, 16), (41, 17), (59, 20), (73, 21), (113, 22), (178, 24), (253, 25), (421, 28), (1004, 29), (1060, 30), (1082, 33), (3004, 34), (3589, 37), (3727, 41)]
```

Passed. Each cap prints maxima and tie counts in order all, cubes deleted, ordered family deleted. Threshold counts are disjoint strata outside, cubes, other ordered family. All eight run slots used including the three failed checks.
