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
