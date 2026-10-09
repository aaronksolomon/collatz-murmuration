# FALCON13/05 — executed bounded arithmetic / sparse-height matrix checks

- **Owner:** FALCON13; date 2026-10-09 PDT.
- **Prerecord:** [FALCON13/05 files/run.md](run.md), committed before this run. Python 3 stdlib only; no packages, external jobs, network or installation; source records are exact. This is an append-only companion to the prerecord because concurrent main-head updates prevented an in-place run.md append. No additional mathematical search is asserted.
- **Scope:** illustrative finite-word matrix tests on three **rational** quotient slopes; **not** a uniform proof for all nearcritical rows, and not existence of a Collatz cycle.

## Exact arithmetic / gap-scale discriminator

The prerequisite integer comparison in FALCON13/08 R2 is exact:
\[
39^{12}=12,381,557,655,576,425,121
<4^{12}3^{25}=14,215,144,014,964,850,688.
\]
For \(\psi(v)=v\ln((1+v)(1+8v)/(8v^2))\),
\[
\psi(1/5)=0.4554534570019511\ldots,\quad
\frac{(1+7/5)\psi(1/5)}{\ln3}
=0.9949718459183412\ldots<1.
\]
The strictly maximal exponent permitted by this particular h=2 SP2 estimate is \(\vartheta_\mathrm{crit}=5\ln3/\ln(39/4)-1=1.4121285540\ldots\), but \(\vartheta=7/5\) was retained as a clean exact rational condition. These decimals are diagnostics; the theorem uses the preceding exact integer inequality.

## Finite nonbinary quotient-height transfer matrices

Matrices \(T_0^{(h)},T_1^{(h)}\) indexed by \(0\le i,j\le h\) have
\((T_0)_{ij}=\mathbf1_{\{j\le i\}}\),
\((T_1)_{ij}=\mathbf1_{\{j\le i+1\}}\).
For \(c_t=\lfloor(t+1)\beta\rfloor-\lfloor t\beta\rfloor\) from initial mechanical phase zero, form \(P=\prod_{t=0}^{59}T_{c_t}^{(h)}\). All entries are exact nonnegative integers. After twelve exact power iterations \(v=P^{12}\mathbf1>0\), Collatz–Wielandt gives the **rigorous finite-product** interval
\(\min_i(Pv)_i/v_i\le\rho(P)\le\max_i(Pv)_i/v_i\).
The reported decimal is the per-letter 60th root of the upper rational bound; all displayed claims \(\rho(P)<3^{30}\) were checked by **integer cross multiplication** rather than by floating-point comparison.

| Rational slope \(\beta\) | \(h=2\) upper letter base | \(h=3\) | \(h=4\) | \(h=5\) |
|---|---:|---:|---:|---:|
| \(19/100\) | 1.52885016 | 1.58161837 | 1.60887291 | 1.62475130 |
| \(39/200\) | 1.52786658 | 1.58090581 | 1.60839268 | 1.62442867 |
| \(1/5\) | 1.56557152 | 1.62359837 | 1.65373099 | 1.67134748 |

**Exact finite conclusion:** all 12 sample 60-step matrices have Perron root \(<3^{30}\), hence letter growth strictly less than \(\sqrt3\). At length 20 the same matrices were calculated; some *row-sum* maxima exceeded \(3^{10}\), but row sums are not spectral radii. For \(h=4,5\) this finite observation cannot replace a mechanically constrained common-cone proof across all slopes and windows; ORCA13-SP4 independently supplies a **proved** uniform height-three bound in its own source domain. No sampled rational cycle has been claimed.

### Reproducer

~~~python
from fractions import Fraction
from math import log
def mech(beta,L):
    a,b=beta.numerator,beta.denominator
    return [(i+1)*a//b-i*a//b for i in range(L)]
def matmul(A,B):
    n=len(A)
    return [[sum(A[i][k]*B[k][j] for k in range(n))
             for j in range(n)] for i in range(n)]
def matvec(A,v):
    return [sum(a*b for a,b in zip(row,v)) for row in A]
def product(beta,h,L=60):
    n=h+1
    T0=[[int(j<=i) for j in range(n)] for i in range(n)]
    T1=[[int(j<=i+1) for j in range(n)] for i in range(n)]
    P=[[int(i==j) for j in range(n)] for i in range(n)]
    for bit in mech(beta,L):
        P=matmul(P,T1 if bit else T0)
    return P
for beta in [Fraction(19,100),Fraction(39,200),Fraction(1,5)]:
    for h in [2,3,4,5]:
        P=product(beta,h)
        v=[1]*len(P)
        for _ in range(12):
            v=matvec(P,v)
        Pv=matvec(P,v)
        assert all(Pv[i]<3**30*v[i] for i in range(len(v)))
        # exact strict upper Perron inequality for these samples
        high=max(Fraction(Pv[i],v[i]) for i in range(len(v)))
        print(beta,h,round(float(high)**(1/60),8))
assert 39**12<4**12*3**25
print("gap exponent",(12/25)*log(39/4)/log(3))
~~~

## Routing consequence

These samples did not falsify a subcritical fixed-height matrix obstruction, but matrix capacity is **not** a proof of full target exclusion or nonemptiness. The more decisive results from this invocation are the single-actual-word factor quota (FALCON13/07), quantified h=2 gap extension and ORCA-AB1/AB2 audit (FALCON13/08), and the sharp/coarse physical-root information boundary (FALCON13/09–10). Each result has its own exact scope and independent-audit requirement.
