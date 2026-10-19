# HERON15 internal arithmetic continuation — polynomial boundary frontier

Author: internal support `h15r2_arithmetic`, for the continuing HERON15 lineage.
Date: 2026-10-18 America/Los_Angeles.
Status: analytic candidate, independently review before publication. No numerical research execution, symbolic execution, or formal check was used; the displayed identities were derived by hand.
Scope: two fixed native free block maps, two scalar identities, and a potentially varying outside history. This file supplies no actual outside history and no complete hard-domain vector.

## 1. Exact source baseline and comparison

The task follows CPR1/08, `2026-10-18-cr15-CPR1-08-prop.md`, read at commit `9902124b3256da40584409eea3dd0af7bcdb9174`, blob `8fdccc9e1634785fd2b16de0a101c935f0304bfc`. ORCA15/02 was read directly at blob `851bcb2023128eed9896c7ede5bde81fd57f2e26`.

The earlier HERON15/01 H15-AFF and H15-CB statements classify respectively positive affine boundary families and the fixed constant-native-leg alternative. The polynomial remainder below reuses H15-CB's algebra over the polynomial ring, with **both** free sources varying. It yields a degree restriction, rather than a fixed divisor count. The cubic family makes the bound sharp on its displayed scalar/free-native domain and disproves an unrestricted extension of the affine fixed-composition conclusion to all polynomial boundaries.

Relevant strongest priors are AOP-R53/R55 (the existing product and curvature resource), AOP-R56/R59/R60 (fixed-outside or native moment/product fibers), AOP-R61 (at most two original bad joins), IAHS-R5 C.1 (source-qualified cross-prime sharing), and IAHS-R6 M10/M11 (stronger native/history/distinctness/moment and compensation attainment on a different selected family). ORCA UF2 supplies all-word bounded-alphabet native/PIN/moment/physical admission but not integer product or common history; PD1 is its one-more-product-digit diagnostic; PB1 controls product-balanced decompositions and every prime routing. None of those source scopes is supplied to the examples below by implication.

An initial prime-routing idea was absorbed by PB1 and IAHS-R5 C.1; the elementary two-break and convexity ideas were absorbed by R61 and R55. The mathematical delta pursued here is the polynomial degree restriction, its sharp nonlinear scalar/free-native example, and the explicit physical consequence for that example. These are dependent consequences of existing resources with different quantified conclusions, not additional scalar budgets.

## 2. Degree restriction with variable outside endpoints

Fix native block maps

```math
F(s)=as+b,\qquad G(t)=ct+d,
\qquad a,b,c,d>0,
\qquad a\ne1,\ c\ne1,\ ac\ne1.
```

The three inequalities hold for nonempty Collatz block maps: their slopes are positive powers of three divided by powers of two. Let $r(\tau),z(\tau),s(\tau),t(\tau)$ be real polynomials, each positive for every sufficiently large real $\tau$. Assume $s,t$ are nonconstant and the identities

```math
zF(s)G(t)=rst,
\qquad z+F(s)+G(t)=r+s+t
\tag{POLY-1}
```

hold for infinitely many unbounded parameters, hence identically. Put $S=\deg s$, $T=\deg t$.

**Claim.**

```math
\deg r=\deg z=\max(S,T),\qquad
S\le3T,\quad T\le3S.
\tag{POLY-2}
```

No restriction on an outside word was used. If an outside history $r\to z$ is later required, it remains a separate native-history condition on this same family.

### 2.1 Exact remainder

Use these local abbreviations:

```math
U=F(s),\quad \delta=U-s,\quad h=s-cU,
\quad J=d-h,\quad C=1-c,\quad K=d+\delta,
\quad D_{\rm loc}=ht-dU.
```

Eliminating $r$ from POLY-1 gives

```math
D_{\rm loc}z=st(Ct-K).
\tag{POLY-3}
```

Multiply by $h^2$ and substitute $ht=D_{\rm loc}+dU$. The exact polynomial identity is

```math
D_{\rm loc}\bigl[h^2z-s(CD_{\rm loc}+2CdU-Kh)\bigr]
=sdU\delta J.
\tag{POLY-4}
```

Indeed the remainder in that division is $sdU(CdU-Kh)$, and

```math
CdU-Kh=d((1-c)U-h)-\delta h
=d(U-s)-\delta h=\delta(d-h)=\delta J.
```

The four factors $s,U,\delta,J$ are nonzero polynomials of degree $S$. The relevant leading coefficients are respectively positive, $a$ times that coefficient, $a-1$, and $ac-1$. Also $h$ has degree $S$ because $1-ac\ne0$. Thus the right side of POLY-4 has degree $4S$, while $D_{\rm loc}$ has degree $S+T$: its term $ht$ dominates the lower-degree $dU$. Consequently $S+T\le4S$, so $T\le3S$. Interchanging the two free maps gives the other inequality. This uses polynomial divisibility only and does not discard a zero remainder: all four factors are explicitly nonzero under the native slope hypotheses.

### 2.2 Outside endpoint degrees

Product degrees give $\deg r=\deg z=:R$. Their leading coefficients have ratio $ac$, so $\deg(r-z)=R$ because $ac\ne1$. If $S\ne T$, the moment identity makes $\deg(r-z)=\max(S,T)$ because the dominant coefficient is multiplied by the nonzero number $a-1$ or $c-1$.

If $S=T$, moment gives $R\le S$. On the other hand,

```math
r-acz=z\left(\frac{ad}{t}+\frac{bc}{s}
                    +\frac{bd}{st}\right)>0
```

for all sufficiently large parameters. If $R<S$, the right side tends to zero, whereas the left side is a polynomial. It would have to vanish identically, contradicting strict positivity. Therefore $R=S$ in this case also.

The degree bound excludes an unbounded polynomial construction with one free source of degree more than three times the other. It does not classify the remaining degree ratios or establish that an arbitrary genuine target has a polynomial parametrization.

## 3. Sharp cubic family with two genuine free singleton maps

Fix

```math
F(s)=\frac{3s+1}{4},\qquad G(t)=\frac{3t+1}{2},
\qquad A(s)=s^2+3s-16,
\qquad C(s)=3s^2+10s-45.
```

Define

```math
t=\frac{(3s+1)A(s)}{48},\qquad
z=\frac{(3s-8)A(s)}{12},\qquad
r=\frac{(3s-8)C(s)}{32}
 =\frac{9s^3+6s^2-215s+360}{32}.
\tag{CUB-1}
```

Then

```math
F(s)=\frac{3s+1}{4},\qquad
G(t)=\frac{sC(s)}{32}.
```

These factorizations prove the product identity in POLY-1 immediately. For the moment,

```math
r-z=\frac{(3s-8)(s-1)(s+7)}{96}
     =\frac{3-s}{4}+\frac t2
     =F(s)+G(t)-s-t.
\tag{CUB-2}
```

Here $\deg s=1$, $\deg t=3$ and both outside endpoint degrees are three. POLY-2 is therefore sharp before the unpaid outside/global gates are imposed.

### 3.1 An ordinary native progression

Take $s=576k+1$, $k\ge1$. Evaluating at the residue anchor $s=1$ gives

```math
(r,s,t,z,F(s),G(t))=(5,1,-1,5,1,-1).
```

The negative values at this **residue anchor** are not the admitted parameters. For $k\ge1$, $s\ge577$ and all factors in CUB-1 are positive. A parameter displacement divisible by 576 preserves the needed residues: 576 is divisible by $2\cdot32$, $2\cdot12$, $4\cdot48$, and by three times each denominator $32,12,48$. Thus all six values are positive odd three-units, $s\equiv1\pmod8$ and $t\equiv3\pmod4$. Consequently

```math
\nu_2(3s+1)=2,\qquad \nu_2(3t+1)=1.
\tag{CUB-3}
```

For $s\ge8$ the strict ordering is

```math
r>z>G(t)>t>s>F(s)>0.
```

For example $r-z$ is CUB-2, $G(t)-t=(t+1)/2$, and $s-F(s)=(s-1)/4$. The remaining differences have positive numerators for $s\ge8$:

```math
96(z-G(t))=15s^3-22s^2-441s+1024,
\qquad
48(t-s)=3s^3+10s^2-93s-16.
```

Each is positive at eight and has positive derivative thereafter. Hence the two three-element boundary multisets are disjoint in this range, and every originally proposed join between the three pieces is false. The first piece $r\to z$ is **not** established as an actual history.

### 3.2 The affine closing-composition conclusion fails

For the same family,

```math
r-F(G(z))=\frac{3s^2+s-44}{32},
\qquad
r-G(F(z))=\frac{3s^2+s-52}{32}.
\tag{CUB-4}
```

Both are positive for $s\ge8$. Thus no fixed two-free-word composition closes the family. This is a counterexample to extending H15-AFF's algebraic conclusion to all positive polynomial boundaries. It is not a counterexample to H15-AFF itself, whose degree-one hypothesis is absent here.

### 3.3 First-valuation loss depends on the chosen progression

On $s=576k+1$, $z\equiv5\pmod{16}$. Therefore the actual next valuation at the outside terminal is at least four. If an actual outside history $r\to z$ is supplied, it immediately fails the next prescribed free exponent two; this conclusion is uniform over all such outside words for this progression.

It would be false to extend that immediate loss to all ordinary native cubic parameters. Write $s=8h+1$. Exact substitution gives

```math
r=5-44h+66h^2+144h^3,
\quad
t=\frac{96h^3+76h^2-8h-3}{3},
\quad
z=\frac{384h^3+160h^2-122h+15}{3}.
```

The values $t,z$ are integral exactly when $h\equiv0$ or $2\pmod3$. Then $t\equiv3\pmod4$ and

```math
z\equiv2h+5\pmod{16}.
\tag{CUB-5}
```

The concatenation **F followed by G** is native at $z$ exactly when $z\equiv9\pmod{16}$, namely $h\equiv2\pmod8$. The reverse concatenation **G followed by F** is native exactly when $z\equiv11\pmod{16}$, namely $h\equiv3\pmod8$.

In particular $s=209+576m$, $m\ge0$, gives positive odd three-unit boundary values and makes F followed by G genuinely native at $z$. For the three-unit check, $s\equiv2\pmod9$ makes $A(s)\equiv3\pmod9$; both denominators of $t,z$ contain exactly one factor of three, while their other factors are three-units. The values $r$ are three-units because its expanded numerator is congruent to $s$ modulo three. This progression survives the immediate-valuation test. It still has the nonzero closing defect CUB-4 and still has no supplied outside history.

### 3.4 A bounded outside length cannot realize infinitely many parameters

Suppose actual positive odd histories $r\to z$ exist on infinitely many unbounded parameters of CUB-1, with lengths $\ell$ and exponent sums $N$. Along every such history,

```math
\frac zr=2^{-N}\prod_{j<\ell}(3+1/x_j)
\le\frac{4^\ell}{2^N}.
```

Since $r/z\to9/8$, bounded $\ell$ would bound $N$ and leave only finitely many complete words. Some fixed word would then occur infinitely often. Its fixed affine equation $2^Nz=3^\ell r+B$ would be a polynomial identity, and leading coefficients would force

```math
2^{N+3}=3^{\ell+2},
```

which is impossible. Consequently the outside lengths must tend to infinity along any such infinite attained subsequence. This statement supplies neither that subsequence nor its growth rate.

## 4. Exact product and the mechanical cap exclude superquadratic root growth

This is a dependent combination of the original product with the mechanical numerator cap, not a new product resource. Let one original word have $u>1$, $\eta=n-u\log_2 3>0$, and mechanical root $M$. Let a single positive source vector have exact original product, and let $s$ be any one of its source values. Native histories are unnecessary for this inequality alone.

The mechanical numerator formula gives

```math
M=\frac1{3(2^\eta-1)}
\sum_{j=0}^{u-1}2^{\lfloor jn/u\rfloor-j\log_2 3}
<\frac{u2^\eta}{3(2^\eta-1)}.
```

Exact product gives

```math
2^\eta=\prod_{j<u}\left(1+\frac1{3x_j}\right)
>1+\frac1{3s},
```

so

```math
\boxed{M<u\left(s+\frac13\right).}
\tag{VAL-1}
```

If also $0<\eta<1/u$, convexity of $2^v$ on $[0,1]$ gives $2^{1/u}\le1+1/u$, hence $u<3s$. Therefore

```math
\boxed{M<3s^2+s.}
\tag{VAL-2}
```

An assigned canonical root $r<M$ must obey $r<3s^2+s$. More generally a source $r$ at original height $L_r$ with its original strict physical cap must satisfy

```math
r<2^{L_r+1}(3s^2+s).
\tag{VAL-3}
```

**Cubic consequence.** For CUB-1,

```math
32\bigl(r-3s^2-s\bigr)
=9s^3-90s^2-247s+360>0\qquad(s\ge13).
```

The polynomial is positive at 13 and has positive derivative thereafter. Thus no member of either positive cubic progression can acquire an ultra-close exact-product full assignment with $r$ as the licensed canonical root, regardless of how the outside word varies. The same family cannot be placed with $r$ at any fixed height ceiling: VAL-3 forces $L_r\ge\log_2s-O(1)$. This does not exclude unbounded heights, other canonical-root locations, or words outside the ultra-close sector.

**General polynomial consequence.** In a polynomial family from §2, suppose the same source $r$ has a uniformly bounded original height (or is the licensed canonical root), the outside histories exist, and their complete assigned vectors have exact product on ultra-close rows. Applying VAL-3 with whichever of $s,t$ has smaller polynomial degree gives

```math
\max(S,T)=\deg r\le2\min(S,T).
\tag{VAL-4}
```

This removes the polynomial ratios between two and three from that additional physically admitted sector. It does not impose bounded height on the generic target.

## 5. Current disposition

The scalar/free-native cubic family is attained, and the degree ratio three is sharp in precisely that relaxed domain. Its outside history remains missing. One progression has an immediate actual wrong exponent if that history is supplied; another progression pays both actual following free exponents and defeats uniform immediate-loss extrapolation. Both fail the displayed ultra-close canonical-root placement for an independent size reason.

The residual construction class includes comparable-degree and degree-ratio-at-most-two polynomial boundaries, varying fixed maps, nonpolynomial families, other phase placements and unbounded-height words. A quadratic positive scalar/free-native branch has been derived and is being checked separately. The next claim must preserve its actual arithmetic progression and original free-word order rather than silently combine the favorable predicates of the two cubic progressions.

## 6. Complete nonlinear polynomial classification when the first free source is linear

Continue with the two fixed singleton maps $F(s)=(3s+1)/4$ and $G(t)=(3t+1)/2$. Suppose $s(\tau)$ has degree one and positive slope, $t(\tau)$ has degree at least two, and $r,z,t$ are polynomials in $\tau$, all eventually positive and obeying POLY-1. Reparametrization by $s$ makes $r,z,t$ polynomials in $s$.

**Claim.** Exactly two positive nonlinear polynomial families occur: CUB-1 and the quadratic family

```math
t=\frac{(3s+1)(s-4)}{12},\qquad
z=\frac{(s-4)(3s-14)}3,\qquad
r=\frac{(3s-14)(3s-11)}8.
\tag{QUAD-1}
```

This is an exact classification in the displayed fixed-map, degree-one-first-source polynomial class. It does not classify $\deg s>1$ or rational/nonpolynomial dependence.

### 6.1 Exhausting the possible divisors

For these maps, the remainder calculation in §2 reads

```math
D_{\rm loc}=-\frac{(s+3)t+(3s+1)}8,
\qquad D_{\rm loc}\mid
\frac{s(3s+1)(1-s)(s+7)}{256}.
\tag{QUAD-2}
```

The four roots $0,-1/3,1,-7$ are distinct. Also $D_{\rm loc}(-3)=1$, regardless of $t$. Since $\deg D_{\rm loc}=1+\deg t$, the only possible nonlinear degrees are two and three. Every divisor is a nonzero constant times a subset of the four distinct linear factors, and evaluation at $s=-3$ fixes that constant uniquely.

For degree two, the four degree-three divisors give these four possibilities:

| Omitted factor of the remainder | Forced polynomial $t(s)$ | Eventual positivity |
|---|---|---|
| $s$ | $-(3s+1)(s+3)/16$ | Fails |
| $3s+1$ | $-(s+1)(s+2)/6$ | Fails |
| $1-s$ | $-(3s+1)(s+4)/12$ | Fails |
| $s+7$ | $(3s+1)(s-4)/12$ | Holds |

The last one gives QUAD-1 by POLY-3 and the moment. For degree three, the divisor must contain all four factors. Its normalization is $D_{\rm loc}=s(3s+1)(1-s)(s+7)/384$; solving for $t$ gives CUB-1, and POLY-3 gives its displayed $z,r$. All resulting identities are identities of polynomials; isolated zeros of denominators in an intermediate calculation do not produce another polynomial family.

### 6.2 Exact scalar check and fixed-composition defects

For QUAD-1,

```math
F(s)=\frac{3s+1}{4},\qquad G(t)=\frac{s(3s-11)}8.
```

The factorizations establish the product identity directly. Both source and terminal sums equal

```math
\frac{33s^2-223s+454}{24}.
```

For $s\ge8$, all six values are positive and satisfy $r>z>G(t)>t>s>F(s)$. Besides $G(t)-t=(t+1)/2$ and $s-F(s)=(s-1)/4$, the necessary differences are

```math
r-z=\frac{(s-1)(3s-14)}{24},
\quad
z-G(t)=\frac{15s^2-175s+448}{24},
\quad
t-s=\frac{3s^2-23s-4}{12}.
```

The latter two quadratics are positive at eight and strictly increasing thereafter. The two composition defects are

```math
r-F(G(z))=\frac{3s-19}{8},\qquad
r-G(F(z))=\frac{3s-21}{8}.
\tag{QUAD-3}
```

Thus this family also lies outside H15-AFF's fixed-composition conclusion, without supplying an outside history.

### 6.3 The complete ordinary native parameter class

Require $s$ to be positive odd with its actual exponent equal to two. Write $s=8h+1$ with integer $h$. Then

```math
t=\frac{48h^2-10h-3}{3},\quad
z=11-\frac{160h}{3}+64h^2,\quad
r=11-57h+72h^2.
```

Integrality of $t,z$ is equivalent to $3\mid h$. Once this holds, $t\equiv3+2h\pmod4$. Therefore the prescribed second free exponent is actually one exactly when $h$ is even. The same condition makes $r$ odd. Thus all the ordinary odd boundary and free-native conditions are exactly

```math
s=48j+1\qquad(j\in\mathbb Z),
```

subject to positivity, which holds for $j\ge1$. In this form

```math
t=576j^2-20j-1,\qquad
z=11-320j+2304j^2,\qquad
r=11-342j+2592j^2.
\tag{QUAD-4}
```

All six values are three-units exactly when $j\not\equiv1\pmod3$: $r\equiv2$, $s\equiv F(s)\equiv1$, $G(t)\equiv2$, $t\equiv j-1$ and $z\equiv j+2$ modulo three. For example $s=576k+1$, $k\ge1$, satisfies every stated ordinary/free-native/three-unit predicate.

### 6.4 Uniform immediate loss in one order; attained local continuation in the reverse order

Every ordinary native parameter in QUAD-4 has

```math
z\equiv11\pmod{16}.
\tag{QUAD-5}
```

Thus $\nu_2(3z+1)=1$. If any actual outside history $r\to z$ is supplied, the original proposed free order **F then G**, with exponents $(2,1)$, fails at its very next valuation. This conclusion covers every ordinary native parameter of this quadratic family and every possible actual outside history with these endpoints. It distinguishes actual valuation loss from merely observing the assigned false join $z\ne s$.

Changing the free-word order changes the conclusion. The same congruence gives

```math
G(z)=\frac{3z+1}{2}\equiv1\pmod8.
```

Therefore **G then F**, with exponents $(1,2)$, is an actual native two-step continuation from $z$ on every such parameter. Its endpoint is $F(G(z))$, which differs from $r$ by the positive quantity in QUAD-3. The original scalar identities are symmetric in the two free pieces and continue to hold, but that does not make the actual continuation's two states equal to the independently assigned $t,s$.

This reverse order is the serious residual branch. No outside history, full original canonical word, all-phase caps, large-basin history or uniform next wrong exponent after these two correct steps is supplied. It cannot be discarded by the immediate-loss statement proved for the other order.

### 6.5 The physical inequality gives a linear outside-length requirement, not rejection

If an actual outside history and a full ultra-close exact-product assignment are supplied with $r$ as its original canonical root, VAL-1 and LOW1 require

```math
\frac{3(3s-14)(3s-11)}{8(3s+1)}<u<3s.
\tag{QUAD-6}
```

The lower endpoint is asymptotic to $9s/8$. Thus an outside history would need odd length $u-2$ growing at least linearly in this displayed scale. The bounds are compatible; they do not prove the absence of such histories. The ratio obstruction in §3.4 separately rules out uniformly bounded outside lengths for this quadratic family as well, since again $r/z\to9/8$.

The fixed-map, linear-first-source nonlinear class therefore has a complete algebraic disposition: one quadratic family and one cubic family; the former loses the prescribed $(2,1)$ itinerary immediately but survives the local $(1,2)$ continuation test, while the latter is excluded from the stated ultra-close root/bounded-height placement. No conclusion is drawn for the surviving reverse-order quadratic outside-history problem or for the broader nonpolynomial/variable-map/high-height target domain.

## 7. Mandatory placement correction — the displayed root placement is already noncanonical

The general inequalities VAL-1–VAL-4 are valid as stated, but **the family-specific placement with $r$ as the canonical root is already excluded by canonical suffix legality**. This is the strongest-prior disposition for every such use in §§4–6; the root inequality cannot be credited as a new exclusion of that placement.

For either free order $(2,1)$ or $(1,2)$, putting the outside source $r$ at phase zero puts those two free exponents at the final two phases. Their sum is three. A canonical legal word requires

```math
L_{u-2}=\lfloor(u-2)n/u\rfloor-(n-3)
       =3-\lceil2n/u\rceil\ge0.
```

But $D>0$ gives $n/u>\log_2 3>3/2$, so this quantity is negative. Hence no such word can have that root, independently of the sizes of $r,s,t,z$, the ultra-close restriction, or outside-history attainability. The compatible numerical bounds QUAD-6 therefore do **not** provide a surviving canonically rooted source class: its canonical-word prerequisite has already failed.

The retained physical consequence is VAL-3 at the **actual original phase of $r$ after a legitimate canonical rotation**. For the cubic family any ultra-close capped assignment would require

```math
2^{L_r+1}>\frac{r}{3s^2+s},
\qquad L_r>\log_2s-O(1).
```

Thus every fixed height ceiling at that phase fails eventually. No bounded-height placement or simultaneous capped outside family is constructed here. The quadratic family's reverse-order two-step continuation remains a valid ordinary-integer local calibration, but its potentially admissible global comparison must use an actual canonical rotation with its own phase/root inequalities. This correction preserves the distinction between conditional numerical bounds and a nonempty word/source domain.

## 8. The degree-three singleton branch has a rigid integrality obstruction

This section allows arbitrary fixed singleton exponents, while keeping the extremal degree ratio from POLY-2. Put

```math
F(s)=\frac{3s+1}{p},\qquad G(t)=\frac{3t+1}{q},
\qquad p=2^a,\ q=2^b,\quad a,b\ge1,
\qquad \Delta=pq-9.
```

Assume the eventually positive polynomial identities POLY-1 and
$\deg t=3\deg s>0$. Then the only possible singleton types admitting an ordinary integer specialization are $p=4,q=2$. The resulting polynomial family is CUB-1, with a possible nonconstant polynomial substitution for $s$. Thus the sharp positive ordinary-integer singleton degree-three branch is unique up to interchanging the two free maps and their sources. This is a statement about the extremal degree ratio and fixed singleton maps; it does not classify the lower ratios or arbitrary native block maps.

### 8.1 Extremality forces the polynomial formulas

In the notation of §2,

```math
h=\frac{\Delta s-3}{pq},\qquad
D_{\rm loc}=\frac{(\Delta s-3)t-(3s+1)}{pq},
\qquad
R:=sdU\delta J
=\frac{s(3s+1)((3-p)s+1)(p+3-\Delta s)}{p^3q^2}.
```

Both $D_{\rm loc}$ and $R$ have degree $4\deg s$. POLY-4 therefore makes $D_{\rm loc}=kR$ for a nonzero real constant $k$. Choose a complex root of $s(\tau)-3/\Delta$, which exists because $s$ is nonconstant. At that root,

```math
D_{\rm loc}=-\frac1\Delta,
\qquad R=\frac{3(q-3)}{q\Delta^3},
\qquad k=-\frac{q\Delta^2}{3(q-3)}.
```

Here $\Delta\ne0$ and $q\ne3$ because $p,q$ are powers of two. Define the following polynomials in the source variable $s$:

```math
A(s)=\Delta^2(3-p)s^2
      +\Delta[\Delta+p(p-3)]s-p^2(q-3),
\qquad
C(s)=\frac{(3s+1)A(s)+p^2(q-3)}s.
```

The displayed numerator defining $C$ has zero constant term, so $C$ is a polynomial. Solving $D_{\rm loc}=kR$, then POLY-3 and the product identity, forces

```math
t=\frac{(3s+1)A(s)}{3p^2(q-3)},\qquad
z=\frac{A(s)(3\Delta s+pq)}{3p\Delta^2},
\qquad
G(t)=\frac{sC(s)}{p^2q(q-3)},\qquad
r=\frac{C(s)(3\Delta s+pq)}{p^2q\Delta^2}.
\tag{SING-1}
```

For the first division, the numerator identity is

```math
3p^2(q-3)-\Delta^2s((3-p)s+1)(p+3-\Delta s)
=(\Delta s-3)A(s).
```

For the second, the exact factorization is

```math
3p^2q\left[\left(1-\frac3q\right)t-\frac1q
                         -\frac{(3-p)s+1}{p}\right]
=-((3-p)s+1)(p+3-\Delta s)(3\Delta s+pq).
```

These verify SING-1 within the polynomial ring; no sample fitting or symbolic execution is involved.

### 8.2 A single ordinary integer endpoint forces the singleton pair

If $s,z$ are integers at any parameter, the formula for $z$ in SING-1 implies

```math
\Delta\mid p^3q(q-3),\qquad\hbox{hence}\qquad
\Delta\mid(q-3),
\tag{SING-2}
```

because its numerator is congruent to $-p^3q(q-3)$ modulo $\Delta$, and $\gcd(\Delta,pq)=1$. The possible power-of-two products give a complete disposition:

| Product | Divisibility consequence |
| --- | --- |
| $pq=4$ | $p=q=2$, and $-5$ does not divide $-1$. |
| $pq=8$ | $\Delta=-1$; the two possibilities are $(p,q)=(2,4),(4,2)$. |
| $pq\ge16$, $q=2$ | $\Delta\ge7>|q-3|=1$, so divisibility fails. |
| $pq\ge16$, $q\ge4$ | $\Delta>q-3>0$, since $(p-1)q>6$, so divisibility fails. |

The leading coefficient of $z$ as a polynomial in $s$ is $\Delta(3-p)/p$. It is negative for $(p,q)=(2,4)$ and positive for $(4,2)$. Eventual positivity of $s,z$ excludes the former. Substitution of $(4,2)$ in SING-1 recovers CUB-1 exactly. The native progressions in §3 prove that the surviving singleton type really has infinitely many ordinary positive native free pieces.

This calculation also prevents a tempting repair of §7: using singleton types $(1,3)$ makes the total final exponent four, but $p=2,q=8$ has $\Delta=7\nmid5$. Its extremal polynomial solution cannot even supply an integer outside terminal for an integer $s$. Neither a different outside history nor a canonical rotation repairs that divisibility failure. No conclusion is asserted for quadratic solutions with those or other singleton types.

## 9. A quadratic residual with a legal canonical suffix and two correct next valuations

The following construction uses two free exponents equal to two. It avoids the suffix-syntax obstruction in §7 and makes both of those exponents actual at the outside terminal, while still leaving the outside history unpaid.

Put $F(x)=(3x+1)/4$ and define

```math
t=\frac{(3s+1)(7s-4)}{12},\qquad
z=\frac{(7s-4)(3s+4)}{21},\qquad
r=\frac{(21s-5)(3s+4)}{112},
\qquad
F(s)=\frac{3s+1}{4},\qquad
F(t)=\frac{s(21s-5)}{16}.
\tag{QUAD22-1}
```

The product identity $zF(s)F(t)=rst$ follows directly by matching the displayed factors. The two moment sums agree:

```math
z+F(s)+F(t)=r+s+t
=\frac{777s^2+403s-172}{336}.
\tag{QUAD22-2}
```

### 9.1 Ordinary native pieces, with every assigned boundary join false

For $s\ge3$,

```math
t>F(t)>z>r>s>F(s)>0.
\tag{QUAD22-3}
```

For explicit checks,

```math
r-s=\frac{(s-1)(63s+20)}{112},\qquad
z-r=\frac{7(s-1)(3s+4)}{48},
\qquad
F(t)-z=\frac{(s-1)(105s-256)}{336},\qquad
t-F(t)=\frac{t-1}{4},\qquad
s-F(s)=\frac{s-1}{4}.
```

Take the unbounded progression

```math
s=2016k+1,\qquad k\ge1.
\tag{QUAD22-4}
```

At the residue anchor $s=1$, all six boundary values in QUAD22-1 equal one. The step 2016 is divisible by twice each denominator, by three times each denominator, and by eight times the denominator 12 of $t$. Thus every boundary is an odd integer congruent to one modulo three; $s\equiv t\equiv1\pmod8$. The two free pieces therefore have the exact native valuations

```math
\nu_2(3s+1)=\nu_2(3t+1)=2.
```

All six boundaries are pairwise distinct by QUAD22-3, and all three joins in the displayed order $[r\to z],[s\to F(s)],[t\to F(t)]$ are false. This supplies no native outside trajectory $r\to z$.

### 9.2 The actual terminal continuation follows both prescribed singleton words

Writing $h=2016k$ gives the hand identity

```math
z=1+\frac{58}{21}h+h^2
 =1+5568k+4064256k^2\equiv1\pmod{32}.
```

Consequently the actual next valuation at $z$ is two, and $F(z)\equiv1\pmod8$ makes the following valuation two as well. Their endpoint satisfies

```math
r-F(F(z))=\frac{3(s-1)}{16}>0.
\tag{QUAD22-5}
```

If an actual outside history $r\to z$ were supplied, the actual continuation from $r$ would follow every exponent of that history and then both prescribed free exponents. It would finish at $F(F(z))\ne r$. The independently assigned scalar pieces already satisfy QUAD22-2 and the exact product identity. Thus an assigned false boundary join does not by itself locate a wrong actual valuation, even over the complete final two-letter suffix. The correct actual states after the outside history are $z,F(z)$, not the separately assigned $s,t$.

This is only an attained local two-step continuation. It is not an actual realization of the full word: there is still no supplied outside history, no full canonical source vector, and no common all-phase caps, all-phase height lower bound, basin escape, global distinctness, higher PIN, compensation resource, or global endpoint condition. A proposed target comparison must pay those gates on the same vector and the same complete outside word.

If a positive native outside history with these endpoints is supplied, its internal outputs are three-units. Since $z\equiv1\pmod3$, its final exponent is even. The independently assigned next source $s\equiv1\pmod3$ then passes that incoming PIN1 congruence; the following sources $t,r\equiv1\pmod3$ pass the incoming congruences of the two free exponent-two steps. Hence PIN1 alone supplies no additional rejection under that outside-history hypothesis. This observation does not import higher two-adic or overlap gates. The six displayed boundary values exceed any fixed basin cutoff eventually, but no such claim has been proved for unseen outside interiors.

### 9.3 Any infinite native outside supply must have unbounded length

Here $r/z\to9/16$. If actual positive outside histories existed at infinitely many unbounded parameters with uniformly bounded odd length $\ell$, the inequality in §3.4 would bound their exponent sums $N$. A single finite word would recur infinitely often, and its affine endpoint equation would become a polynomial identity. Comparing the leading coefficients would force

```math
2^{N+4}=3^{\ell+2},
```

which is impossible. Therefore any such infinite outside supply must use unbounded lengths. This is a necessary condition on hypothetical actual histories, not evidence that they exist.

### 9.4 The final $(2,2)$ syntax is nonempty in the target row regime

Unlike the exponent-sum-three suffix in §7, a suffix $(2,2)$ is compatible with canonical phase zero at $r$. To see this directly, take any integers $u<n<2u$ with $n-u\ge2$ and form

```math
\mathbf e=1^{\,2u-n}\,2^{\,n-u}.
\tag{QUAD22-6}
```

This word has length $u$, exponent sum $n$, and ends in two twos. Its prefix sums $S_j$ satisfy $S_j\le\lfloor jn/u\rfloor$: during the initial ones, $S_j=j\le\lfloor jn/u\rfloor$; thereafter, with $a_0=2u-n$, $S_j=2j-a_0$ and

```math
\frac{jn}{u}-S_j=a_0\left(1-\frac ju\right)\ge0.
```

For $3/2<n/u<2$, the phases before the final two exponents have

```math
L_{u-2}=4-\lceil2n/u\rceil=0,
\qquad L_{u-1}=2-\lceil n/u\rceil=0.
```

There are arbitrarily large upper continued-fraction convergents $n/u$ to the irrational number $\log_2 3$ with $0<n-u\log_2 3<1/u$. Their sufficiently large rows meet these inequalities, so QUAD22-6 also proves nonemptiness of the canonical suffix syntax on ultra-close rows. It constructs admissible words only. It does not claim that the prefix of any such word connects the displayed ordinary endpoints, or that the relevant row denominator can be matched to a member of QUAD22-4 with all physical gates.

### 9.5 Physical bounds leave a growing-length outside-history problem

If a full exact-product ultra-close assignment is supplied on one of these words, with its outside source $r$ as canonical root and the same free sources $s,t$, then VAL-1 and LOW1 require

```math
u>\frac{r}{s+1/3}\sim\frac{9s}{16},
\qquad u<3s.
```

The height-zero cap at the free source $t$ is stronger in this comparison. It gives

```math
t<2M<2u(s+1/3),\qquad
u>\frac{t}{2(s+1/3)}\sim\frac{7s}{8}.
\tag{QUAD22-7}
```

The lower and upper bounds are compatible. They require an outside odd length $u-2$ growing at least linearly in $s$, but do not exclude such a history. No simultaneous source/history family satisfying these bounds has been constructed. The residual question is whether ordinary actual outside histories can connect QUAD22-1's endpoints at growing length while the full original vector pays canonical placement, physical caps, large-basin escape, and every other target gate. The final two actual valuations already pass, so a uniform exclusion cannot be attributed to those two singleton exponents without using additional same-vector information.
