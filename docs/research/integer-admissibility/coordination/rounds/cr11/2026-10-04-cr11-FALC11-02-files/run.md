# FALC11/02 bounded word-level adversary check

Prerecorded: 2026-10-04 (America/Los_Angeles), before execution.

## Purpose

Test one narrow discriminator suggested by LGP/R0:

> Does high cyclic factor complexity / phase uniqueness at the one-third odd-step
> horizon already force nontrivial complementary-numerator gcd content?

This is an adversarial **word-level** check only. A sampled word is not called an
integer cycle unless the full root divisibility condition is separately verified.
The check is intended to find controls or sharpen the next analytic predicate,
not to prove generic existence/nonexistence.

## Domain and exact predicates

- Odd-step counts: integers `15 <= u <= 30`.
- Gap alphabet: `g_t in {0,1}`, so exponents `e_t=g_t+1 in {1,2}`.
- Require `0<z=sum g_t<u`, `D=2^(u+z)-3^u>0`, and cyclic gap word primitive.
- Horizon: `k=floor(u/3)`.
- Require all cyclic length-k gap factors pairwise distinct for the strongest
  searched control. Also retain the best result if full uniqueness is absent.
- For every phase t, compute exact positive block numerators
  `C_t^(k)` and `C_(t+k)^(u-k)`, then
  `H_t=gcd(C_t^(k),C_(t+k)^(u-k))`.
- Record count `N1=#{t:H_t=1}`, the complete H_t list for any
  all-coprime fixture, and best `N1/u` among phase-unique fixtures.

## Numerical / resource limits

- Python standard library only; exact integer arithmetic.
- Deterministic PRNG seed: 11042026.
- At most 5,000 sampled words per u, `15 <= u <= 30`.
- Stop early at a given u if a primitive, positive-D, fully
  length-k-unique word with `H_t=1` for every phase is found.
- No dependency installation, external service, central run, paid call or worker.

## Environment / command

Run in the chat Python environment, Python standard library only. Executed logic:

    import math, random
    SEED=11042026; SAMPLES=5000; rng=random.Random(SEED)
    def primitive(a):
        u=len(a)
        for d in range(1,u):
            if u%d==0 and all(a[i]==a[i%d] for i in range(u)): return False
        return True
    def factor(a,t,k):
        u=len(a); return tuple(a[(t+j)%u] for j in range(k))
    def numerator_from_gaps(a,t,k):
        u=len(a); S=0; C=0
        for j in range(k):
            C += pow(3,k-1-j)*pow(2,S)
            S += 1+a[(t+j)%u]
        return C
    for u in range(15,31):
        k=u//3; best=None; found=None
        for _ in range(SAMPLES):
            a=[rng.randrange(2) for _ in range(u)]; z=sum(a)
            if not (0<z<u): continue
            if pow(2,u+z) <= pow(3,u): continue
            if not primitive(a): continue
            fs=[factor(a,t,k) for t in range(u)]
            unique=(len(set(fs))==u)
            H=[]
            for t in range(u):
                A=numerator_from_gaps(a,t,k)
                B=numerator_from_gaps(a,(t+k)%u,u-k)
                H.append(math.gcd(A,B))
            n1=sum(h==1 for h in H)
            if unique and (best is None or n1>best[0]): best=(n1,a,H)
            if unique and n1==u: found=(a,H); break
        print(u,k,found,best)

## Outcomes

Executed exactly within the preregistered bounds with Python standard-library
integer arithmetic and seed 11042026.

For **every** \(u=15,\ldots,30\), the search found a primitive positive-\(D\)
gap word whose \(k=\lfloor u/3\rfloor\) cyclic factors are all pairwise distinct
and for which
\[
\gcd(C_t^{(k)},C_{t+k}^{(u-k)})=1
\qquad\text{for every phase }t.
\]
The first such fixture at each size appeared after at most 81 eligible
primitive positive-\(D\) sampled words. This is finite adversarial evidence,
not an asymptotic existence theorem and not an integer-cycle construction.

### Smallest exact fixture

\[
u=15,\qquad k=5,\qquad z=9,\qquad
D=2^{24}-3^{15}=2{,}428{,}309.
\]

Cyclic gap word:
\[
\mathbf g=110101100011011.
\]

Its 15 cyclic length-five factors are
\[
\begin{array}{lllll}
11010,&10101,&01011,&10110,&01100,\\
11000,&10001,&00011,&00110,&01101,\\
11011,&10111,&01111,&11110,&11101,
\end{array}
\]
all distinct.

The local/complement numerator pairs
\((C_t^{(5)},C_{t+5}^{(10)})\) are
\[
\begin{array}{r|r|r}
t&C_t^{(5)}&C_{t+5}^{(10)}\\\hline
0&557&191095\\
1&421&144943\\
2&319&110329\\
3&485&168737\\
4&367&256349\\
5&493&420535\\
6&341&333407\\
7&227&268061\\
8&283&438103\\
9&367&346583\\
10&557&261559\\
11&485&189599\\
12&431&135629\\
13&781&190303\\
14&653&136157
\end{array}
\]
and the gcd of every displayed pair is exactly one.

The full rooted numerator at phase zero is
\[
\rho_0=81{,}810{,}613,
\qquad
\rho_0\bmod D=1{,}676{,}416\ne0.
\]
Thus this fixture deliberately fails integer admissibility \(D\mid\rho_0\).
It is a control for the **word-level** implication only.

A useful structural feature visible in the certificate is that distinct
length-five factors can share the same local numerator; e.g.
\(01100\) and \(01101\) both have numerator 367. This prompted the analytic
last-exponent-invisibility observation recorded in FALC11/02.


## Preregistered extension — partial root-integrality adversary

Prerecorded after the first outcome and before this extension is executed.

### Purpose

Among the same binary-gap word-level controls, test whether the all-coprime,
maximally length-\(\lfloor u/3\rfloor\)-complex branch can also have
nontrivial full-root denominator cancellation
\[
g_{\rm root}:=\gcd(D,\rho_0)>1.
\]
Record the reduced cofactor
\[
q_{\rm root}:=D/g_{\rm root}.
\]
This does not substitute \(q_{\rm root}<D\) for integer admissibility; it asks
how much of the determinant congruence can be retained by the adversary.

### Limits

- Same \(15\le u\le30\), binary gaps, primitivity, \(D>0\), and exact numerator
  definitions as above.
- New deterministic seed: 11042027.
- At most 5,000 sampled words per \(u\).
- Retain only words with all cyclic length-\(k\) factors distinct and
  \(H_t=1\) for every phase.
- Among those, minimize \(q_{\rm root}=D/\gcd(D,\rho_0)\); record any case with
  \(\gcd(D,\rho_0)>1\).
- Standard-library exact integer arithmetic only; no external service,
  installation, worker or central run.

### Outcomes

Pending execution.


## Preregistered extension — prime-D word-level control

Prerecorded before execution.

### Purpose

Test the hard prime-\(D\) branch at the same finite word-relaxation level.
Seek a primitive positive-\(D\) binary-gap word with

1. prime \(D=2^{u+z}-3^u\);
2. all cyclic length-\(k\), \(k=\lfloor u/3\rfloor\), factors distinct; and
3. \(\gcd(C_t^{(k)},C_{t+k}^{(u-k)})=1\) for every phase.

Such a fixture would not be an integer cycle unless \(D\mid\rho\); it would
only show that prime determinant + maximal word complexity does not by itself
force complementary content.

### Limits / method

- Same \(15\le u\le30\), binary gaps, primitivity and exact numerator formulas.
- New deterministic seed: 11042028.
- At most 5,000 sampled words per \(u\).
- Deterministic trial-division primality test for these finite \(D\) values,
  Python standard library only.
- Stop at the first prime-\(D\) all-coprime/maximally-complex fixture.
- No external service, installation, worker or central run.

### Outcomes

A prime-\(D\) control was found within the preregistered domain:

\[
u=25,\qquad k=8,\qquad z=17,
\]
\[
\mathbf g=1110101011110110111001011,
\]
\[
D=2^{42}-3^{25}=3{,}550{,}757{,}901{,}661,
\]
verified prime by the preregistered deterministic trial-division test.

All 25 cyclic length-eight factors are pairwise distinct, and
\[
\gcd(C_t^{(8)},C_{t+8}^{(17)})=1
\qquad(0\le t<25).
\]

The full rooted numerator is
\[
\rho_0=21{,}440{,}335{,}903{,}453,
\qquad
\rho_0\bmod D=135{,}788{,}493{,}487\ne0.
\]
So the fixture is **not** integer-admissible.

This finite exact control preserves the hard prime-\(D\) condition, positive
determinant, primitivity, maximal factor complexity at the tested horizon and
trivial complementary content. It therefore rules out any word-only implication
from those predicates to \(H_A>1\); full integer admissibility remains the
missing target predicate.


## Preregistered reproduction — IBEX FGC u=890 exact-SCL certificate

Prerecorded before execution.

### Purpose

Independently reproduce the strongest published IBEX11/08 FGC certificate:
\[
(u,k_b,A,K_0)=(890,329,231,422),
\]
for the structured cyclic gap word
\[
W_{A,k_b}=1^A0^{k_b}1^{k_b}0.
\]

This is a fixed-certificate reproduction, not a search. Verify exactly:

1. \(u=A+2k_b+1=890\), \(z=A+k_b=560\), \(n=1450\), \(D>0\).
2. PUMA/FALC SCL horizon
   \[
   K_0=\left\lfloor c_*u+13.3\log_3 n+\log_3(1000/3)\right\rfloor+1
   \]
   equals 422.
3. All cyclic length-\(K_0\) gap factors are distinct.
4. For every phase \(t\),
   \[
   \gcd(C_t^{(K_0)},C_{t+K_0}^{(u-K_0)})=1.
   \]
5. The full rooted numerator satisfies
   \[
   \gcd(D,\rho_0)=1.
   \]

### Method / resource limits

- Python standard library only, exact integer arithmetic.
- One fixed word; no sampling, optimization, external service, installation,
  worker or central run.
- Compute one initial block numerator directly, then all cyclic shifts using
  the exact sliding identity
  \[
  2^{e_t}C_{t+1}^{(\ell)}-3C_t^{(\ell)}
  =
  2^{E_t^{(\ell)}}-3^\ell,
  \]
  while updating
  \(E_{t+1}^{(\ell)}=E_t^{(\ell)}-e_t+e_{t+\ell}\).
- Verify every sliding division is exact.
- Compute full \(\rho_0\) directly once.
- Also verify the length-\(K_0\) factors by exact tuple/set comparison.
- Stop after this one certificate.

### Outcomes

Reproduced exactly.

For
\[
(u,k_b,A)=(890,329,231),
\qquad
W=1^{231}0^{329}1^{329}0,
\]
one has
\[
z=560,\qquad n=1450,\qquad D=2^{1450}-3^{890}>0.
\]

The independently evaluated SCL expression is
\[
c_*u+13.3\log_3n+\log_3(1000/3)
=
421.88498572094005\ldots,
\]
so
\[
\boxed{K_0=422}.
\]

Exact tuple comparison gives
\[
\boxed{p_{\mathbf g}(422)=890}.
\]

Using one direct initial block numerator and the preregistered exact sliding
identity for all 890 rotations, with every division checked exact and the final
rotation checked to return to the initial numerator/exponent sum, one obtains
\[
\boxed{
\gcd(C_t^{(422)},C_{t+422}^{(468)})=1
\quad(0\le t<890).
}
\]

The direct full-word numerator has exponent sum 1450 and satisfies
\[
\boxed{\gcd(D,\rho_0)=1}.
\]

Thus the strongest IBEX FGC certificate is independently reproduced. No search,
sampling, approximation-dependent predicate, or external code was used in this
reproduction.


## Preregistered calibration — CIS2 on reproduced FGC u=890 control

Prerecorded before execution.

### Purpose

Evaluate the new FALC CIS2 orbit-product congruence on the already reproduced
fixed IBEX FGC certificate
\[
u=890,\quad k=K_0=422,\quad r=468,
\quad W=1^{231}0^{329}1^{329}0.
\]

The word is known to have all complementary gcds one and
\(\gcd(D,\rho_0)=1\), so it is not integer-admissible. This calibration asks
whether the **compressed** CIS2 necessary condition already detects that
failure.

### Exact predicate

Let \(d=\gcd(u,k)=2\); there are two \(k\)-shift orbits, the even and odd
phase classes. Recompute the exact block numerators via the already
preregistered sliding recurrence and, for each orbit \(a\in\{0,1\}\), test

\[
3^{uk/d}P_{r,a}
\equiv
(-1)^{u/d}3^{ur/d}P_{k,a}
\pmod D.
\]

Record both residual differences modulo \(D\).

### Limits

One fixed certificate, Python standard library exact integers, \(O(u)\) block
updates and modular products only. No search, sampling, external service,
installation, worker or central run.

### Outcomes

The fixed FGC control **fails both** CIS2 orbit congruences.

Here
\[
d=\gcd(890,422)=2,
\qquad
u/d=445,
\qquad
k/d=211.
\]
The two shift orbits are the even and odd phase classes.

After exact sliding reconstruction of the length-422 and length-468 numerator
spectra and modular product accumulation, the CIS2 residual
\[
3^{uk/d}P_{468,a}
-
(-1)^{u/d}3^{u(468)/d}P_{422,a}
\pmod D
\]
is nonzero for both \(a=0,1\).

As a compact exact diagnostic,
\[
\gcd(\text{residual}_0,D)
=
\gcd(\text{residual}_1,D)
=
1925,
\]
so neither residual vanishes modulo \(D\).

Thus CIS2 already distinguishes the strongest reproduced FGC word control from
an integer-admissible target, despite using only the two complete block-numerator
spectra, their phase-orbit grouping and \(D\). It does not use the previously
computed \(\rho_0\) in the predicate.


## Preregistered verification — dihedral k=1 singular / k=2 simple fixture

Prerecorded before execution.

### Purpose

Verify one fixed primitive positive-D exponent word showing that reflection
symmetry can make the k=1 determinant-primary coefficient singular/consistent
while a genuinely noncomplementary k=2 coefficient at the same primary factor
is nonzero.

This is a fixed-fixture strictness check, not a search.

### Fixed input

\[
e=(2,3,5,5,3),\qquad u=5.
\]

Compute exactly:

1. \(n=\sum e_t\), \(D=2^n-3^u\), and factor \(D\).
2. \(\rho(e)\), primitivity, and whether \(e^{\rm rev}\) is a cyclic rotation.
3. Verify a simple determinant primary \(p=23\) satisfies \(p\mid D\),
   \(p^2\nmid D\), and \(p\mid\rho(e)\), while \(D\nmid\rho(e)\).
4. For k=2 compute every block numerator
   \[
   C_t^{(2)}=3+2^{e_t}
   \]
   modulo \(p\), and verify none is zero.
5. Compute prefix slopes
   \[
   a_0=1,\qquad a_{t+1}=3\,2^{-e_t}a_t\pmod p.
   \]
   Since \(\gcd(u,2)=1\), the k=2 shift has one orbit. Evaluate the
   coefficient core
   \[
   S^{\rm core}_2
   :=
   \sum_{t=0}^{u-1}
   a_t\,(C_t^{(2)})^{-1}\pmod p.
   \]
   The DCIL coefficient differs from this only by a nonzero p-unit, so
   \(S^{\rm core}_2\ne0\) certifies \(S_2^{(p)}\ne0\).

### Resource limits / environment

Python standard library only, exact integer arithmetic, one fixed 5-term word,
no sampling or search, no dependency installation, external service, worker or
central run.


### Outcomes — dihedral k=2 strictness fixture

Executed exactly as preregistered on the single fixed word.

For
\[
e=(2,3,5,5,3)
\]
one obtains
\[
u=5,\qquad n=18,\qquad
D=2^{18}-3^5=261901=23\cdot11387,
\]
with
\[
23^2\nmid D.
\]

The word is primitive. Its reversal
\[
(3,5,5,3,2)
\]
is rotation by one position of the original word.

The full rooted numerator is
\[
\rho=36317=23\cdot1579,
\]
so
\[
23\mid\rho,\qquad D\nmid\rho.
\]
Thus the complete simple primary \(23\) is locally integral while the word is
globally nonintegral.

At \(k=2\),
\[
C_t^{(2)}=3+2^{e_t}
\]
has residues
\[
(7,11,12,12,11)\pmod{23},
\]
all nonzero.

The prefix slopes are
\[
(a_0,\ldots,a_4)
=
(1,18,1,8,18)\pmod{23},
\]
and the final step returns to \(a_5=1\), as required by \(23\mid D\).

Since \(\gcd(5,2)=1\), the \(k=2\) shift has one orbit. The exact coefficient
core is
\[
\sum_{t=0}^{4}
a_t(C_t^{(2)})^{-1}
\equiv2\pmod{23}.
\]
Therefore the actual DCIL coefficient satisfies
\[
\boxed{S_2^{(23)}\ne0.}
\]

So this one word has:
- reflection symmetry;
- full-primary \(23\)-local integrality;
- structurally singular/consistent \(k=1\) data;
- but a simple noncomplementary \(k=2\) coefficient.

The fixture is globally nonintegral and is used only as a strictness control.
