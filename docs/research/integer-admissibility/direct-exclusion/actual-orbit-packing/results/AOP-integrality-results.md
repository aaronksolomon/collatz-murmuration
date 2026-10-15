# Integer moments, reversal and arithmetic state inventories
2026-10-14 closure supplement: AOP-R59–R61; [adoption and exact review boundaries](../../../coordination/rounds/cr14/2026-10-14-cr14-CPR1-17-int.md). Earlier result identities and domains remain.


Date: 2026-10-12. Status: reviewed analytic results, AOP-R47–AOP-R58; R55–R58 are the CR14 extension.
This file follows the [results standard](../../../../results-file-standard.md).
It extends [AOP-R1–R46](actual-orbit-packing-results.md); source/review selection
is recorded in [PACG1/03](../../../coordination/rounds/cr11/2026-10-05-cr11-PACG1-03-int.md).


The2026-10-12 extension is adopted in [CPR1/13](../../../coordination/rounds/cr14/2026-10-12-cr14-CPR1-13-int.md), including independent changed-export review and exact source identities.

## Common Result Context

An exponent word $e=(e_0,\ldots,e_{u-1})$, $e_i\in\mathbb Z_{\ge1}$, has
$n=\sum_i e_i$, $z=n-u$, $D=2^n-3^u>0$ and positive rational cyclic profile
$2^{e_i}X_{i+1}=3X_i+1$. Indices are cyclic. Where integer admissibility is
assumed, $D\mid\rho(e)$ is the existing
[CC-R5](../../../../cycle-bounds/cycle-bounds-results.md) criterion.
A least-period integer profile has distinct positive odd states. Statements
about arbitrary finite integer sets explicitly override the cycle context.
No theorem below excludes all nontrivial cycles or supplies its own state window.

## AOP-R47 — Exact fixed-sum residue-class moment minimum

**Status: Proved. Bound Result.** Let $N,h\in\mathbb Z_{\ge1}$, $c\in\mathbb Z$,
and let $x_0<\cdots<x_{N-1}$ be integers congruent to $c$ modulo $h$.
Write $s=\sum_i x_i$, $Q=\sum_i x_i^2$ and

```math
T=(s-Nc)/h,\quad K=N(N-1)/2,\quad
 t=\lfloor(T-K)/N\rfloor,\quad r=T-K-Nt\in\{0,\ldots,N-1\}.
\tag{AOP-R47.1}
```

Then the exact attainable minimum is

```math
Q_{\min}=\frac{s^2}{N}+h^2\left[
 \frac{N(N^2-1)}{12}+\frac{(N+1)r(N-r)}{N}\right],\qquad
x_i=c+h\bigl(t+i+\mathbf1_{i\ge N-r}\bigr).
\tag{AOP-R47.2}
```

For $r=0$ the indicator vanishes. If a class-clipped interval
$[\ell,U]=[c+hL,c+hV]$ satisfies

```math
N\ell+hN(N-1)/2\le s\le NU-hN(N-1)/2,
\tag{AOP-R47.3}
```

the minimizer lies in that interval as well.

**Proof.** Normalize $y_i=(x_i-c)/h$. A square-sum minimizer at fixed sum
exists by coercivity. If its occupied interval contains at least two holes,
increase the occupied point immediately before the first hole and decrease
the occupied point immediately after the last hole. Distinctness and sum are
preserved and the square sum decreases by $2(b-a-1)>0$. Thus the minimizer
is consecutive or has one interior hole; its sum determines $t,r$ and the
set in AOP-R47.2. Summation gives the formula. AOP-R47.3 yields $t\ge L$;
its upper bound gives $t\le V-N+1$, strengthened to $t\le V-N$ when $r>0$.
These bounds put the minimizing set in the interval. $\square$

This replaces the unrounded spacing floor; it is not an additional budget.
It does not characterize every attainable larger square sum. Provenance:
PACG1/02 DMF; independent BISON10/21 and corroborating PUMA11/20, LYNX10/21,
RAVN10/02 reviews, ingested by PACG1/03 D01.

## AOP-R48 — One simultaneous residue-aware class-moment relaxation

**Status: Proved.** Assume a least-period integer profile. Let $n_j>0$ count
successors whose predecessor exponent is $j$, and let $s_j,q_j$ be their
first and second moments. Put $S_1=\sum X_i$, $S_2=\sum X_i^2$ and
$c_j=1$ for even $j$, $c_j=5$ for odd $j$. Independently licensed class
windows $[\ell_j,U_j]$ are clipped to $c_j\bmod6$.

```math
\sum_j s_j=S_1,\quad \sum_j2^j s_j=3S_1+u,\qquad
\sum_j q_j=S_2,\quad \sum_j4^j q_j=9S_2+6S_1+u,
\quad s_j\equiv c_jn_j\pmod6,\quad q_j\equiv n_j\pmod{24}.
\tag{AOP-R48.1}
```

With $r_j=((s_j-c_jn_j)/6-n_j(n_j-1)/2)\bmod n_j$,

```math
n_j\ell_j+3n_j(n_j-1)\le s_j\le n_jU_j-3n_j(n_j-1),
\frac{s_j^2}{n_j}+3n_j(n_j^2-1)
 +\frac{36(n_j+1)r_j(n_j-r_j)}{n_j}
 \le q_j\le(\ell_j+U_j)s_j-n_j\ell_jU_j.
\tag{AOP-R48.2}
```

The variables are integers and these conditions hold simultaneously on the
same profile. For exponents $\{1,2\}$, $a=u-z>0$, $b=z>0$,

```math
s_1=(S_1-u)/2,\quad s_2=(S_1+u)/2,\quad
q_1=(7S_2-6S_1-u)/12,\quad q_2=(5S_2+6S_1+u)/12,
\tag{AOP-R48.3}
```

so $S_1\equiv2z-u\pmod{12}$, $S_2\equiv u\pmod{24}$ and
$5S_2+6S_1+u\equiv12z\pmod{288}$.

**Proof.** Sum the recurrence and its square over the incoming exponent
classes. Modulo three and oddness fix $c_j\bmod6$; an odd three-unit has
square one modulo 24. Distinct class spacing gives the sum bounds;
AOP-R47 with $h=6$ gives the exact lower bound. Sum
$(X-\ell_j)(U_j-X)\ge0$ for the upper bound. Solve the two linear equations
at each moment degree for AOP-R48.3. $\square$

**Projection boundary.** Each feasible class mean $\mu_j=s_j/n_j$ and
second moment $v_j=q_j/n_j$ between $\mu_j^2$ and
$(\ell_j+U_j)\mu_j-\ell_jU_j$ is realized by a finite positive measure:
a mixture of a point mass at $\mu_j$ and the two endpoints with that mean.
When $\ell_j=U_j$ use the point mass. Combining these measures with weight
$2^j$ proves the older Cauchy/covariance projections; positive common bounds
also give the squared-state interval projection. Those projections are not
independent resources. Feasible measures need not realize integer states,
cross-class distinctness or cyclic order. Provenance: OTTR10/24 GMC/R2,
PACG1/01 A07; DMF replacement is PACG1/03 D01.

## AOP-R49 — Exponent reversal, equal sums and information boundary

**Status: Proved.** Let $E_t=\sum_{i<t}e_i$, let $e^{\rm rev}$ be exponent
reversal, and let $C_{\rm rev}=\rho(e^{\rm rev})$. Then

```math
2^n\sum_{t=0}^{u-1}3^t2^{-E_t}=D+3C_{\rm rev}.
\tag{AOP-R49.1}
```

For a determinant primary $p^v\Vert D$, reduction gives
$\sum_t3^t2^{-E_t}\equiv3\,2^{-n}C_{\rm rev}\pmod{p^v}$.
Thus a first-layer prefix-centroid coefficient, multiplied by a $p$-unit,
vanishes exactly when $p\mid C_{\rm rev}$. At prime $D$, this is reversed-word
integer admissibility; at composite $D$ it is only prime-local divisibility.

Index the reversed rational profile by
$2^{e_i}Y_i=3Y_{i+1}+1$. Then

```math
X_{i+1}-Y_i=3(X_iY_i-X_{i+1}Y_{i+1}),\qquad
\sum_iX_i=\sum_iY_i.
\tag{AOP-R49.2}
```

**Proof.** Reverse the order of the terms in the standard numerator formula
to obtain AOP-R49.1. Multiply the two oriented recurrences by $Y_i$ and
$X_{i+1}$ respectively and subtract; summing telescopes. $\square$

For a full word, the exact ordinary first moment is
$S_1=A X_0+B$, where $A=\sum_t3^t2^{-E_t}>0$ and $B$ is supplied by its
prefix numerators. Therefore $X_0=(S_1-B)/A$. Full-word exact-moment tests
are reconstructive coordinates; a modular integer on a nonintegral control
is not automatically its rational-profile moment. Reversal equality of first
moments does not assert equality of second moments or refute dual integrality.
Provenance: OTTR10/25 REV1–8, PUMA11/19 correction; PACG1/01 A01/A08.

## AOP-R50 — Chiral paired-integer inventory and difference carrier

**Status: Proved conditional.** Assume both $e$ and $e^{\rm rev}$ are
integer-admissible at least period, and their exponent necklaces are not
rotations. The two positive odd-state sets are disjoint, with common sum $S$.
For $Q_X=\sum X_i^2$, $Q_Y=\sum Y_i^2$,

```math
Q_X+Q_Y-2S^2/u\ge2u(4u^2-1)/3.
\tag{AOP-R50.1}
```

Each incoming class union contains $2n_j$ distinct integers of residue $c_j$
and fixed sum $S_j=s_j^X+s_j^Y$; apply AOP-R47 once to that union. In the
binary case, set $S=2z-u+12h$ and $a=u-z$, $b=z$:

```math
r_1=[2h+a]_{2a},\qquad r_2=[2h+b]_{2b}.
\tag{AOP-R50.2}
```

For odd $u$, at least one class has a positive rounding correction, bounded
below in that class by $18(4n_j^2-1)/n_j$. More generally, both remainders
can vanish only if $\nu_2(a)=\nu_2(b)$; this is compatibility, not attainment.

There are nonzero integers $b_i$ with

```math
X_i-Y_{i+1}=2^{e_i+1}b_i,\quad X_{i+1}-Y_i=6b_i,
\quad\sum_i b_i=\sum_i2^{e_i}b_i=0,
\quad X_iY_i-X_{i+1}Y_{i+1}=2b_i.
\tag{AOP-R50.3}
```

On a run of exponent $c$, put $d_c=2^c-3$, $a_c=2^c/3$,
$U_t=d_cX_t-1$, $V_t=d_cY_t-1$. Then

```math
6d_ca_c^{j+1}b_{t+j}=U_t-a_c^{2j+1}V_t.
\tag{AOP-R50.4}
```

The same run has $2^{c r}\mid U_t$ and $3^r\mid V_t$ for length $r$,
by coprimality in the iterated run equations. These are simultaneous
same-carrier divisibility constraints, not independent inventories.
Signs cross at most once inside the run: $+\to-$ for $c\ge2$,
$-\to+$ for $c=1$. If $u$ is odd, $B=\gcd_i|b_i|$ is odd and

```math
B\mid2^d-1,\qquad d=\gcd\{|e_i-e_j|:e_i\ne e_j\}.
\tag{AOP-R50.5}
```

In particular $B=1$ on the odd-period binary branch.

**Proof.** A shared state would make the two deterministic integer orbits
coincide and their words rotations. The disjoint union gives AOP-R50.1 by
spacing two. AOP-R47 on each step-six union gives the class refinements;
substitution yields AOP-R50.2. Simultaneous zero requires
$2\gcd(a,b)\mid a-b$, equivalent to equal two-adic valuations.
Subtracting the recurrences gives an integer carrier divisible by two,
producing AOP-R50.3; the last equality is AOP-R49.2.
On a constant run $2^cU_{i+1}=3U_i$, $3V_{i+1}=2^cV_i$, proving
AOP-R50.4. For $c\ge2$, $U,V>0$ and its right side decreases; for $c=1$
both are negative, $a_c<1$ and the right side still decreases while the
prefactor is negative, giving the opposite crossing direction.
Modulo a divisor of every $b_i$, AOP-R50.3 makes $X$ two-periodic.
Odd $u$ makes it constant. Chirality excludes the state-one trivial cycle.
The exponent alphabet contains both one and a value at least two: all ones
contradict $D>0$, while all exponents at least two strictly decrease every
state greater than one. If that divisor were even, $X$ would be constant
modulo four; occurrence of exponent one and an exponent at least two
contradicts the recurrence modulo four. For odd $B$, the constant residue
$x$ is a unit since $(2^{e_i}-3)x\equiv1\pmod B$. Subtracting these relations
and removing units shows $B\mid2^{e_i-e_j}-1$; the standard gcd identity
for these powers proves AOP-R50.5. $\square$

Full reversed integrality and chirality are essential. One locally integral
reverse or a reflected necklace does not supply doubled inventory. No global
sign contradiction is proved. Sources: OTTR10/28 DU, LYNX10/17 DDC and /19
DRP; independent PUMA11/21 and RAVN10/02 reviews. DMF refinement, DCG and RSM
are reviewed in PACG1/03 D12–D15.

## AOP-R51 — Equal partition does not raise the DMF minimum

**Status: Proved.** For $m\ge2$, a $2m$-point normalized DMF minimizer with
even total sum splits into two $m$-point sets of equal sum. Therefore that
partition condition alone does not strengthen AOP-R47.

**Proof.** After translation the minimizer is consecutive
$\{0,\ldots,2m-1\}$ or $\{0,\ldots,2m\}\setminus\{j\}$ with
$j\equiv m\pmod2$. In the consecutive case even sum forces even $m$;
pair endpoints and give $m/2$ complete equal-sum pairs to each half.
For the one-hole case use induction in steps of two. At $m=2$, the holes
$0,2,4$ have partitions $\{1,4\}/\{2,3\}$,
$\{0,4\}/\{1,3\}$ and reflection. At $m=3$, holes $1,3,5$ use
$\{0,4,6\}/\{2,3,5\}$, $\{0,4,5\}/\{1,2,6\}$ and reflection.
For $2\le j\le2m-2$, assign $\{0,2m\}$ and $\{1,2m-1\}$ to opposite
halves; the remainder translated by $-2$ is the $(m-2,j-2)$ problem.
For $j=0,2m$ use equal-sum endpoint pairs. For $j=1$, $m\ge5$, assign
$\{0,2m\}$ and $\{2,2m-2\}$; translation by $-3$ leaves the reflected
$(m-2,1)$ problem. Reflect for $j=2m-1$. Equal cardinalities preserve
balance under translation and rescaling. $\square$

This does not realize prescribed separate second moments, recurrences or
cycles. Source: PUMA11/22 BDP1–3; independent PACG1/03 D14.

## AOP-R52 — Pairwise-coprime sieve geometry and incidence boundary

**Status: Proved. Bound Result.** For pairwise-coprime odd positive integers
$x_1<\cdots<x_u$ and a finite set of $m$ odd primes, put
$Q=2\prod p$, $\phi=\varphi(Q)$, $N=u-m-\phi$.

```math
x_j-x_i\ge\frac Q\phi(j-i+1-m-\phi)_+,
\quad
V_X:=\sum_i(x_i-\bar x)^2
\ge\left(\frac Q\phi\right)^2
 \frac{N(N+1)^2(N+2)}{12u}\quad(N>0).
\tag{AOP-R52.1}
```

Taking the largest first-prime product $Q_m\le u^{1/3}$ gives
$V_X/u^3\to\infty$. For $\{3,5,7\}$ and $u>51$,

```math
V_X\ge\frac{1225}{768u}(u-51)(u-50)^2(u-49).
\tag{AOP-R52.2}
```

**Proof.** At most $m$ integers contain any selected prime. An interval of
span $H$ contains at most $\phi(H/Q+1)$ reduced residues. This proves the
rank separation; sum squared separations using
$uV_X=\sum_{i<j}(x_j-x_i)^2$ and
$\sum_{s=1}^N(N+1-s)s^2=N(N+1)^2(N+2)/12$.
For the growing sieve, $m,\phi_m=o(u)$ and
$Q_m/\phi_m\ge\sum_{r\le p_m}1/r\to\infty$, proving the limit. $\square$

On an actual pairwise-coprime odd cycle, with $P_A=\prod_{i\in A}X_i$,

```math
\gcd(P_A,\prod_{j\in B}(3X_j+1))
 =\prod_{i\in A\cap(B+1)}X_i.
\tag{AOP-R52.3}
```

Remove powers of two from the recurrence and use disjoint coprime factors
to prove this identity. In contrast,
$\gcd(3X_t+1,\prod_iX_i)=X_{t+1}$ holds on every odd cycle and supplies no
pairwise-coprime discriminator. Neither incidence identity forces prime
magnitudes or a narrow corridor. Sources: RAVN10/01 JP23–26, independent
LYNX10/18; IBEX11/10 PPM1–2 and PACG1/01 A04 correction.

## Additional common context for R53–R54

**Local override:** no actual integer-cycle, least-period, basin, height, quotient, class-quota or incoming-incidence assumption is inherited unless explicitly imposed below. Fix a positive integer exponent word $e=(e_t)_{t<u}$, $u\ge1$, and

~~~math
E_j=\sum_{t<j}e_t,\quad n=E_u,\quad D=2^n-3^u>0,\quad
\rho(e)=\sum_{t<u}2^{E_t}3^{u-1-t},\quad
2^{e_t}X^*_{t+1}=3X^*_t+1,\quad X^*_0=\rho(e)/D.
\tag{AOP-R53.0a}
~~~

Here $X^*>0$ is the uniquely determined rational periodic profile, with cyclic indices. Let $x_t>0$, $x_u=x_0$, be an arbitrary real assigned vector. Put

~~~math
\Pi(x)=2^{-n}\prod_{t<u}(3+1/x_t),\quad
\mathcal L(x)=\ln\Pi(x),\quad d_t=2^{e_t}x_{t+1}-3x_t-1.
\tag{AOP-R53.0b}
~~~

The existing recurrence/product projections, rederived by cyclic multiplication and telescoping, are

~~~math
\Pi(X^*)=1,\quad
\Pi(x)=\prod_t\left(1-\frac{d_t}{2^{e_t}x_{t+1}}\right),\quad
\sum_t2^{E_t}3^{u-1-t}d_t=Dx_0-\rho(e).
\tag{AOP-R53.0c}
~~~

If $x_t$ are positive odd integers and $e_t=\nu_2(3x_t+1)$ at every phase, then $\Pi(x)=1$ is equivalent to equality of the products of the selected states and their actual odd successors, equivalently equality of every aggregate odd-prime valuation. This is AOP-R44's existing product resource, not a second determinant charge. The same-word integer criterion CC-R5 remains distinct: $Dx_0=\rho(e)$ with positive integral $x_0$ supplies the word's integer periodic orbit, but does not identify an arbitrarily assigned broken vector with that orbit at its other phases. Least period is separate.

**Derivation of the context identities.** Multiplying the periodic reference equations cancels their state products. Substituting $3x_t+1=2^{e_t}x_{t+1}-d_t$ proves the seam product. In the weighted seam sum, adjacent state terms cancel, leaving $(2^n-3^u)x_0-\rho(e)$. For the integer product equivalence, substitute the actual successors and use unique factorization. No integer-genealogy assertion about the arbitrary reference perturbation is used.

<a id="aop-r53"></a>

## AOP-R53 — Exact product compensation and positive-middle rejection

**Status: Proved.**
For positive $m_*\le M_*$ suppose $x_t,X_t^*\in[m_*,M_*]$ and define

~~~math
P_+=\sum_t(x_t-X_t^*)_+,\quad P_-=\sum_t(X_t^*-x_t)_+,\quad
\kappa=\frac{m_*(3m_*+1)}{M_*(3M_*+1)}.
\tag{AOP-R53.1}
~~~

**Bound Result.**

~~~math
\Pi(x)=1\quad\Longrightarrow\quad
P_-\ge\kappa P_+,\qquad P_+\ge\kappa P_-.
\tag{AOP-R53.2}
~~~

Without requiring a shared box, componentwise $x_t\ge X_t^*$, with at least one strict inequality, implies $\Pi(x)<1$; reversing all inequalities implies $\Pi(x)>1$. In the all-above case,

~~~math
\sum_t\frac{x_t-X_t^*}{x_t(3x_t+1)}
\le-\mathcal L(x)
\le\sum_t\frac{x_t-X_t^*}{X_t^*(3X_t^*+1)}.
\tag{AOP-R53.3}
~~~

**Localized corollary.**
**Bound Result.** Let $M\ge1$, $W>0$, $\epsilon\ge0$, and let a boundary index set $\mathcal B$ have cardinality $b<u$. Assume on the same vector

~~~math
x_t,X_t^*\in[M/8,9M]\ (\forall t),\quad
x_t-X_t^*\ge W/32\ (t\notin\mathcal B),\quad
|x_t-X_t^*|\le16\epsilon\ (t\in\mathcal B).
\tag{AOP-R53.4}
~~~

Then

~~~math
16b\epsilon<\frac{(u-b)W}{32\cdot5376}
\quad\Longrightarrow\quad \Pi(x)<1.
\tag{AOP-R53.5}
~~~

This inequality holds eventually along any family satisfying R53.4 with $b=O(\ln u)$, $\epsilon=O((\ln u)^2u^\gamma)$, fixed $\gamma<1$, and $W=u^\omega$ for fixed $\omega>1$.

**Proof.** For $f(v)=\ln(3+1/v)$, $-f'(v)=1/[v(3v+1)]$. Hence the reference product gives exactly

~~~math
-\mathcal L(x)=\sum_t\int_{X_t^*}^{x_t}\frac{dv}{v(3v+1)}.
\tag{AOP-R53.6}
~~~

When $\Pi(x)=1$, positive and negative integral masses agree. The integrand in the common box lies between $1/[M_*(3M_*+1)]$ and $1/[m_*(3m_*+1)]$, proving both inequalities R53.2. Strict monotonicity proves the unboxed statements. Since the integrand decreases, bounding each all-above integral by its endpoint values proves R53.3.

For the corollary the common-box ratio is $(3M+8)/[576(27M+1)]>1/5376$. Positive displacement is at least $(u-b)W/32$; negative displacement is at most $16b\epsilon$. R53.5 makes the positive integral mass strictly larger, so $-\mathcal L>0$. The eventual claim follows from $b\epsilon/[(u-b)W]=O((\ln u)^3u^{\gamma-1-\omega})\to0$. $\square$

**Scope.** Compensation is necessary, not sufficient for product balance. The boundary may include the canonical root with either displacement sign. The corollary proves a conditional rejection for every vector meeting its displayed bounds; it does not assert that such a vector exists, import JS1, or exclude arbitrary sign-mixed middle choices. An existence claim for an occupied sparse-seam carrier retains its own independent proof obligations. The countermodel-only choice $x\ne X^*$ is not a necessary hypothesis on a genuine target. A true cycle passes with zero displacements. Mixed signs of seam defects are not mixed signs of reference displacements. No new arithmetic budget independent of AOP-R44 is created.

**Provenance.** OTTER13/11 PB1/PB2, blob `2d2cad5e927f3ec949b7530a64cae3d424b46037`, and OTTER13/12 PB1, blob `a09e775f08131f7235bc1d2cee08977515ecdbd7`. BISON13/13 source audit, blob `94f06f31cc6fe4b414db19bc44d4cb758ff8c791`, accepts compensation and the conditional collar implication, not JS existence or unseen exports. FALCON13/13, blob `265e4bf397494608783de86b2ef8c6376caa5777`, supplies the AOP prior and consequence review. The finite abstraction R53.4–R53.5 and this assembled v2 are independently accepted by BISON13/14 and FALCON13/14.

<a id="aop-r54"></a>

## AOP-R54 — A minimum five-state product-balanced nonmatching inventory

**Status: Proved.**
For the actual odd map $T(x)=(3x+1)/2^{\nu_2(3x+1)}$, take

~~~math
x=(7,73,715,1073,1265),\quad
(T(x_t))_t=(11,55,1073,805,949),\quad e=(1,2,1,2,2).
\tag{AOP-R54.1}
~~~

The selected states are distinct positive odd integers greater than one, all prime to three, and

~~~math
\prod_t x_t=\prod_t T(x_t)=495926355925,\quad
T(\{x_t\})\ne\{x_t\},\quad
D=13,\quad\rho(e)-Dx_0=319-13\cdot7=228\ne0.
\tag{AOP-R54.2}
~~~

**Bound Result.** Five is the minimum cardinality of a nonempty set of distinct positive odd integers greater than one and prime to three satisfying $\prod T(x)=\prod x$.

~~~math
\min\{|S|:\varnothing\ne S\subseteq\{x\in\mathbb Z_{>1}:x\ \mathrm{odd},\ 3\nmid x\},\quad
\prod_{x\in S}T(x)=\prod_{x\in S}x\}=5.
\tag{AOP-R54.3}
~~~


**Proof.** The five transitions are checked directly by $3x+1=2^eT(x)$ and oddness of the displayed successors. Both products have factorization $5^2\cdot7\cdot11^2\cdot13\cdot23\cdot29\cdot37\cdot73$. The successor 11 is not selected. Here $u=5,n=8$, $E_t=\lfloor8t/5\rfloor$, so $\rho=81+54+72+48+64=319$.

Every allowed state is at least five and $3<3+1/x\le16/5$. For one or two states their product lies respectively in $(3,16/5]$ or $(9,(16/5)^2]$, containing no power of two. For three distinct states the maximum occurs at $5,7,11$ and is $1088/35<32$, whereas the product is greater than 27. For four states it is greater than 81 and at most $(16/5)^4<128$. Those intervals contain no power of two either. Product balance would make the product of these factors equal to $2^{\sum\nu_2(3x+1)}$. Thus fewer than five states are impossible; R54.1 attains five. $\square$

**Prior compatibility and scope.** For $S=\{x_t\}$, $Y=\{T(x_t)\}$, the cumulative histogram difference of AOP-R46 has $H(7)=1$ and $H(55)=-1$. Therefore the control does not satisfy AOP-R46's one-sided histogram premise. No AOP incoming-factor quota, first-moment or physical-cap-restricted separation is proved. The exponent word is primitive, canonical height zero, with gap gcd one and prime determinant 13. Its phase cap is $2M=638/13$, violated by four selected states. Its minimum 7 is below $2^{71}$, and only one displayed indexed edge is true. No smallest-largest-entry, uniqueness, repeated-state, asymptotic or hard-domain survivor conclusion follows. Allowing state one invalidates the minimum-five claim. The optimizer used to discover the tuple is not a proof premise.

**Provenance.** OTTER13/13 PB3/PB3-min, blob `3bd314a091e00ad46ac1f29d13dbeb57bb978b71`; BISON13/13 source proof acceptance and FALCON13/13 prior/histogram comparison at the exact blobs above. R54 is one scoped arithmetic falsifier and minimum-cardinality subresult, not an independent rediscovery of AOP-R44.6.

### Additional open boundary for R53–R54

Product compensation does not supply a product-balanced integer vector in a prescribed physical/root class, and product balance does not supply successor-multiset or indexed primitive closure. R54 is outside the hard capped/basin-valid almost-complete skeleton. The existing AOP quota/incidence/moment and histogram hypotheses remain required wherever used. Exact sign-mixed product balance on the same hard integer skeleton, or an unavoidable full-precision pin failure, remains open.




## CR14 common result context — arbitrary assignments override cyclic-orbit defaults

**Override of an actual-cycle context.** Fix $u\ge1$, an original word $e_t\in\mathbb Z_{\ge1}$, cyclic indices, $E_j=\sum_{t<j}e_t$, $n=E_u$, and

~~~math
D=2^n-3^u>0,\qquad
\rho(e)=\sum_{t<u}2^{E_t}3^{u-1-t},\qquad
q_t=\rho_t(e)/D,\qquad
2^{e_t}q_{t+1}=3q_t+1.
\tag{CR14-C1}
~~~

Thus $q>0$ is the unique rational periodic reference. An assigned vector $x>0$ need not follow the indexed recurrence. Define, with the **original $n$ fixed even under edits**,

~~~math
\Pi(x)=2^{-n}\prod_{t<u}(3+1/x_t),\quad
L(x)=\ln\Pi(x),\quad
\mathcal M(x)=\sum_{t<u}\left(\frac{3x_t+1}{2^{e_t}}-x_t\right).
\tag{CR14-C2}
~~~

The reference has $\Pi(q)=1$ and $\mathcal M(q)=0$. Product and first moment are separately imposed resources. If every $x_t$ is an ordinary positive odd integer with actual outgoing valuation $e_t$, splitting into true blocks telescopes them to $\prod z_i=\prod r_i$ and $\sum(z_i-r_i)=0$. These scalar equations do not identify original indexed joins. Even $Dx_0=\rho(e)$ does not identify an arbitrary broken assignment with $q$ at its other phases.

For the binary constructions write $k=n-u$, $\gcd(u,k)=1$, $c_t=\lfloor(t+1)k/u\rfloor-\lfloor tk/u\rfloor$, $e_t=1+b_t$, and
$b_t=c_t+L_t-L_{t+1}\in\{0,1\}$, $L_0=L_u=0$, $0\le L_t\le2$.
An **R2-good word** has, for $s_0=\lfloor2\log_3u-5\rfloor$, all $u$ cyclic length-$s_0$ factors distinct, maximum height two,

~~~math
\#\{t:L_t=2\}>u/1000,\quad
\sigma:=\#\{t:L_t>0\}>u/100,\quad
C_q:=\#\{t:L_t\ne L_{t+1}\}>u/100.
\tag{CR14-C3}
~~~

Its actual exponent-gap gcd is $a=1$, the quotient branch is $R=1$, and its word is primitive; an actual least-period orbit is not thereby supplied. Put $M=\rho_{\rm mech}/D$ and $U_t=2^{L_t+1}M$ for the **original phase caps**.

| Population and quantified choice | Reference bounds and endpoint selection | Used by |
|---|---|---|
| IAHS-R3 infinite coprime rows, $1/u\le\eta=n-u\log_2 3<6/u$; choose an R2-good word specifically satisfying $D\nmid\rho(e)$ | $u^2/36<M<u^2$; $q_t\ge M/4$ and $q_t<U_t\le8M$ | TWO and its same-history local refinement |
| The same moderate-detuning row sequence; any R2-good word on a sufficiently large row | The same mechanical-scale and cap bounds; the specially nonattaining R3 word is **not required** | M12 |
| Coprime reduced upper convergents, $0<\eta<1/u$; any selected R2-good word on a sufficiently large source row | $q_t\ge M/4$, $M\ge c u^2$ for an absolute $c>0$; **no bound $M<u^2$ is imported** | M10/M11 |

In the first two rows the positive-height identity gives
$U_t-q_t>u^2/7200$ for every phase and $M-q_0>u^2/7200$.
The corresponding upper-convergent margin is
$U_t-q_t,\ M-q_0>\sigma u/(24\ln2)$.
These are original canonical-root margins, not claims that $x_0$ is the numerical minimum. Reusing the algebraic cap identity across rows does not reuse the disjoint detuning hypothesis.

Reviewed CR14 promotion adopted2026-10-12; this additional context does not alter preceding theorem domains. R3, upper-convergent, real, algebraic and ordinary-integer populations stay distinct.


**Legacy equation aliases.** Within these CR14 statements, A1–A7 = AOP-R55.1–7; B1–B8 = AOP-R56.1–8; C1–C8 = IAHS-R5.1–8; D1–D3 = IAHS-R6.1–3; E1–E3 = IAHS-R7.1–3; F1–F9 = AOP-R57.1–9; G1–G3 = IAHS-R8.1–3; H1 = AOP-R58.1. Bare section letters refer to those same groups. Source-derivation appendices retain their explicitly source-local labels.

<a id="aop-r55"></a>

## AOP-R55 — One portable product-potential and completion resource

**Status: Proved.** Source/assembly reviews are retained in the adoption receipt.


**Sources and status:** BOBCAT M12/M13; all-positive strengthening in RAVEN EDIT1, FALCON and BOBCAT M13+; exact capped real threshold in HERON/17. Independently audited in [OTTER/17](../../../coordination/rounds/cr14/2026-10-12-cr14-OTTER14-17-rev.md), with additional source reviews in the register.
### A.1 Curvature and necessary first variation

Let $f(v)=\ln(3+1/v)$, $w(v)=1/[v(3v+1)]$, $\delta_t=x_t-q_t$, $V=\sum\delta_t^2$, and $H=\sum w(q_t)\delta_t$. Then

~~~math
f'=-w,\quad f''(v)=\frac{6v+1}{v^2(3v+1)^2}>0,\qquad
L(x)=-H+\sum_t\delta_t^2\int_0^1(1-s)f''(q_t+s\delta_t)\,ds.
\tag{AOP-R55.1}
~~~

**Bound Result.** If $M\ge16$ and every $x_t,q_t\in[M/16,9M]$, then

~~~math
L(x)=-H+\mathcal C,\qquad
\mathcal C\ge\frac{V}{3888M^3},\qquad
\Pi(x)=1\Longrightarrow H=\mathcal C\ge\frac{V}{3888M^3}.
\tag{AOP-R55.2}
~~~

The bound follows from $f''(v)\ge3/(8v^3)\ge1/(1944M^3)$ on that box and the integral of $1-s$. Both displacement signs are allowed. If $V>0$, exact product forces strictly positive weighted first variation. This refines the same AOP-R53 product identity and adds no conserved quantity.

### A.2 Proper strict-cap envelope: an exact positive-real criterion

Let $F\subsetneq\{0,\ldots,u-1\}$ be fixed phases, $R=F^c\ne\varnothing$, fixed positive values $x_t$ on $F$, and finite positive caps $U_t$ on $R$. Define

~~~math
\mathcal E_U(F;x)=
\sum_{t\in F}f(x_t)+\sum_{t\in R}f(U_t)-n\ln2.
\tag{AOP-R55.3}
~~~

There is a positive-real completion $y$, with $y_t=x_t$ on $F$, $0<y_t<U_t$ on $R$ and $\Pi(y)=1$, **if and only if**

~~~math
\mathcal E_U(F;x)<0.
\tag{AOP-R55.4}
~~~

Indeed every such completion has $L(y)>\mathcal E_U$ by strict monotonicity. Conversely use $y_t=\lambda U_t$ on all free phases: as $\lambda$ runs from $0$ to $1$, its continuous log-product decreases from $+\infty$ to $\mathcal E_U$. Thus $\mathcal E_U\ge0$, including equality, rejects. For rational fixed values and caps the condition is an exact rational product comparison
$2^{-n}\prod_F(3+1/x_t)\prod_R(3+1/U_t)<1$; clear positive denominators for an integer certificate.

Without replacement caps the identical argument, scaling all free values to infinity, replaces each $f(U_t)$ by $\ln3$. This also requires a nonempty free set. Real completion supplies neither integer type, actual valuations, first moment, caps on already fixed phases if not assumed, nor physical selection.

### A.3 All-positive repair cost and exact capped minimum

For an old vector with $L(x)>0$, let $R\ne\varnothing$ contain the changed coordinates and let $y>0$ agree with $x$ off $R$. Put $g(v)=f(v)-\ln3=\ln(1+1/(3v))$. Then

~~~math
L(y)>L(x)-\sum_{t\in R}g(x_t),\qquad
\Pi(y)=1\Longrightarrow\sum_{t\in R}g(x_t)>L(x).
\tag{AOP-R55.5}
~~~

**Bound Result.** If the old values on $R$ are at least $A>0$, every exact-product repair changing $r=|R|$ coordinates satisfies

~~~math
r>\frac{L(x)}{\ln(1+1/(3A))}>3A\,L(x).
\tag{AOP-R55.6}
~~~

Only positivity of replacements is used: $f(y_t)>\ln3$. Conversely, for a prescribed nonempty $R$, $\sum_R g(x_t)>L(x)$ is sufficient for a positive-real repair: set all free values to a common $v>0$ and vary $v$ from zero to infinity. This is also the uncapped exact feasibility criterion of A.2. The strict formula requires $r\ge1$; with zero edits the product is unchanged and already fails. Replacement caps, integer type and original outgoing valuations are unnecessary for this lower bound.

If the old vector also obeys $x_t<U_t$, let $h_t=f(x_t)-f(U_t)>0$. By A.2, repair on a specified nonempty set $R$ within its original strict caps is possible over positive reals exactly when
$\sum_{R}h_t>L(x)$. Sorting $h_{(1)}\ge\cdots\ge h_{(u)}$ gives

~~~math
r_{\min}^{\rm cap,real}=
\min\left\{r\ge1:\sum_{i=1}^r h_{(i)}>L(x)\right\}.
\tag{AOP-R55.7}
~~~

If the set is empty use $+\infty$. For the licensed word caps the full reference $q<U$ makes it nonempty. This is HERON's exact real diagnostic, not an integer attainment theorem. It absorbs weaker collar-only or cap-only repair bounds but does not remove the strict caps from A.2.

<a id="aop-r56"></a>

## AOP-R56 — One fixed-outside integer product fiber and its joint-moment filter

**Status: Proved.** Source/assembly reviews are retained in the adoption receipt.


**Sources and status:** BOBCAT M1, equivalent HERON G1/PB2 normalization; BISON JM3; PUMA/21 exact TWO specialization. Independently accepted source mathematics.
Partition any original word in (CR14-C1) into $k\ge2$ nonempty consecutive blocks. For block $i$ set $\ell_i$ equal to its number of steps, $N_i$ to its exponent sum, $E_{i,j}$ to its prefix sum, and

~~~math
P_i=2^{N_i},\quad A_i=3^{\ell_i},\quad
B_i=\sum_{j<\ell_i}2^{E_{i,j}}3^{\ell_i-1-j}>0,\qquad
P_i z_i=A_i x_i+B_i.
\tag{AOP-R56.1}
~~~

Freeze the **same** genuine positive odd ordinary-integer histories for $i\ge3$. Put $R=\prod_{i\ge3}z_i$, $S=\prod_{i\ge3}x_i$, $T_{\rm out}=\sum_{i\ge3}(z_i-x_i)$, with empty values $1,1,0$. Define

~~~math
\begin{aligned}
\Lambda&=SP_1P_2-RA_1A_2,& M_J&=RSB_1B_2,\\
\alpha&=P_1-A_1,&\beta&=P_2-A_2,\\
C_J&=B_1(SP_2-RA_2)+B_2(SP_1-RA_1)+\Lambda T_{\rm out}.
\end{aligned}
\tag{AOP-R56.2}
~~~

If $\Lambda\le0$, no positive product completion exists. If $\Lambda>0$, product-balanced positive odd integer completions with correct original steps are in bijection with positive odd pairs $d,d'$ satisfying

~~~math
dd'=M_J,\qquad
P_1d+RA_2B_1\equiv0\pmod\Lambda,\qquad
P_2d'+RA_1B_2\equiv0\pmod\Lambda.
\tag{AOP-R56.3}
~~~

Their starts and outputs are

~~~math
x_1=\frac{P_1d+RA_2B_1}{\Lambda},\quad
x_2=\frac{P_2d'+RA_1B_2}{\Lambda},\quad
z_1=\frac{A_1d+SP_2B_1}{\Lambda},\quad
z_2=\frac{A_2d'+SP_1B_2}{\Lambda}.
\tag{AOP-R56.4}
~~~

**Derivation and converse.** Expanding product gives
$\Lambda x_1x_2=R(A_1B_2x_1+A_2B_1x_2+B_1B_2)>0$.
Set $d=(\Lambda x_1-RA_2B_1)/P_1=RB_2z_1/x_2>0$ and analogously $d'$. The original block congruences make them odd integers; multiplication gives (B3). Conversely the two filters make $x_i$ integers; $\Lambda$ is odd, hence coprime to $P_i$, so (B4) also makes $z_i$ odd integers. The block affine identity then gives integral intermediate values: reduce its numerator at each prefix modulo the corresponding power of two. Every intermediate state is odd because its next step is integral, and the terminal is odd; thus all prescribed outgoing valuations are exact. All values are positive. The construction reverses.

**Joint moment.** On precisely that fiber, additionally paying $\mathcal M(x)=0$ is equivalent to

~~~math
\alpha d+\beta d'=C_J,\qquad
\alpha d^2-C_Jd+\beta M_J=0.
\tag{AOP-R56.5}
~~~

This follows by subtracting starts from outputs in (B4) and adding the fixed $T_{\rm out}$. Since $\alpha,\beta$ are nonzero odd integers, the discriminant is
$\Delta_J=C_J^2-4\alpha\beta M_J=(\alpha d-\beta d')^2$ on any passing pair. It must be an even square. **Bound Result:** at most two positive odd integer completions occur per fixed outside fiber, and at most one when $\alpha\beta<0$. A square alone is insufficient: odd divisors and **both** original start congruences remain required.

Distinctness, original phase caps, basin, canonical cut, full indexed joins and actual least period are separate same-vector tests. Product-only M1 is not discarded merely because JM3 adds a moment hypothesis. Existing opposite-slope real uniqueness is its typed corollary; it is not a new arithmetic budget.

### B.1 TWO is the same gate in singleton coordinates

Use the same outside histories as C below, with $A=\prod r_i$, $Z=\prod z_i$, $K=\sum(z_i-r_i)\in2\mathbb Z$, $C=4K+3$. For free exponents $1,2$ the exact equations are
$Z(3s+1)(3t+1)=8Ast$ and $t=2s+C$.
Set $P(s)=Z(3s+1)(3(2s+C)+1)-8As(2s+C)$ and

~~~math
\Lambda=8A-9Z>0,\qquad
g=AC-3Z(3K/2+1)\in\mathbb Z.
\tag{AOP-R56.6}
~~~

PUMAOP-R55's direct expansion and JM3 specialization give

~~~math
\operatorname{Disc}(P)=64(g^2+AZ)=16\Delta_J,\qquad
dd'=AZ,\quad d'-d=2g,
\tag{AOP-R56.7}
~~~

~~~math
2d+3Z\equiv0\pmod\Lambda,\quad
4d'+3Z\equiv0\pmod\Lambda,\qquad
s=\frac{2d+3Z}{\Lambda},\quad t=\frac{4d'+3Z}{\Lambda}.
\tag{AOP-R56.8}
~~~

If $m^2=g^2+AZ$ with $m>0$, the only positive candidate pair is $d=m-g$, $d'=m+g$. It must be odd and pass both congruences. Thus the TWO square and JM3 factor-gap tests are **one global arithmetic gate on one fixed outside history**. Their common formula does not construct an admissible outside history or establish the selected integer root.

<a id="aop-r57"></a>

## AOP-R57 — Strongest scalar windows, static adversaries and paid physical activation

**Status: Proved.** Source/assembly reviews are retained in the adoption receipt.


**Sources and status:** BISON U3W.v2/U3C/PW3; PUMA W3S-E1; BISON UBL and OTTER WIN1. The original source acceptance is recorded in OTTER/18 §§1–6 and the listed receipts. OTTER/18 §7 separately audits U3W.v2 and derives the changed PW3/UBL constants; the independent assembly receipt covers that actual delta. These statements override any default cyclic-profile context.

### F.1 Exact scalar moduli and sufficient six-value windows

Let $A,B$ be triples of positive odd ordinary integers with equal exact sums and products, repetitions allowed. Write $E_2(A)=\sum_{i<j}A_iA_j$ and suppose **all six** entries lie in $[N,N+W]$, where $N>0$, $W\ge0$ are real. Then

~~~math
32\mid E_2(A)-E_2(B).
\tag{AOP-R57.1}
~~~

If every entry is prime to three, the divisor improves to $288$.
**Bound Result:** respectively,

~~~math
512N\ge W^3\Longrightarrow A=B\ \hbox{as multisets};
\qquad
4608N\ge W^3\Longrightarrow A=B\ \hbox{as multisets}
\quad\hbox{in the three-unit case}.
\tag{AOP-R57.2}
~~~

The weak threshold, including equality, is valid. Neither coefficient is asserted optimal and no original indexed ordering is inferred.

**Derivation.** A nonmatching pair shares no value, because a shared value would leave two pairs with the same quadratic roots. Let $m$ be the actual odd minimum and $w$ the actual width. After reordering write
$A=(m,m+2r,m+2s)$, $B=(m+2p,m+2q,m+2v)$, with $p,q,v>0$. Equal scalars imply

~~~math
r+s=p+q+v=:S\le w,\qquad
mK=2pqv,\quad K=rs-pq-pv-qv>0,\qquad
E_2(A)-E_2(B)=4K.
\tag{AOP-R57.3}
~~~

Parity first gives $4\mid K$; if exactly one power of two divided $pqv$, the two possibilities for the odd pair modulo four contradict $r+s=S$. Thus $8\mid K$. In the three-unit case, equal sum/product modulo three fix the number of each unit residue. Relabeling $B_i=A_i+3t_i$ and using product modulo nine gives $9\mid E_2(A)-E_2(B)$ and hence $72\mid K$.

For the stronger geometric step, take $p=\max(p,q,v)$ and $t=q+v$. Since $rs\le(p+t)^2/4$ and $K>0$, we have $(p-t)^2>4qv$. If $p\le t$, maximality gives $0\le t-p\le\min(q,v)\le\sqrt{qv}$, a contradiction. Thus $0<t<p$. Now $qv\le t^2/4$ and $qv<(p-t)^2/4$. The first bound is strictly below $p^2/16$ if $t<p/2$; the second is strictly below or equal to that threshold if $t\ge p/2$. In both cases $qv<p^2/16$. Consequently $pqv<p^3/16\le w^3/128$, because $2p\le w$. Thus $m<w^3/512$, or $m<w^3/4608$ for three-units. Since $m\ge N,w\le W$, F2 follows. OTTER/18 retains the detailed parity cases and the separate v2 geometry audit.

### F.2 Explicit static controls: retain both number domains

For every integer $j\ge0$, let

~~~math
t=67+432j,\quad p=6t-12,\quad q=2t+7,\quad v=t-9,\quad
r=5t-11,\quad s=4t-3,\quad
N=\frac{(t-2)(2t+7)(t-9)}6.
\tag{AOP-R57.4}
~~~

Then $A=(N,N+2r,N+2s)$ and $B=(N+2p,N+2q,N+2v)$ are nonmatching triples of six distinct positive odd three-units with equal exact sums/products,

~~~math
W=12(t-2),\quad
\frac{N}{W^3}\longrightarrow\frac1{5184},\quad
E_2(A)-E_2(B)=288,\quad
\sum B_i^2-\sum A_i^2=576.
\tag{AOP-R57.5}
~~~

Indeed $r+s=p+q+v$, $K=72$ and $N=2pqv/72$; the stated progression makes $N$ an odd integer of residue two modulo three and all six entries units. The exact 288 and 576 gaps are attained.

Retain PUMAOP-R55's **odd-only** family as a separate stronger coefficient control on that larger domain. For $m\ge1$ put $t=12m+3$ and
$C_m=2160m^3+1068m^2+76m-3$,

~~~math
A_m=(C_m+7t-11,C_m-12,C_m-7t+23),\quad
B_m=(C_m+3t-11,C_m+5t-9,C_m-8t+20).
\tag{AOP-R57.6}
~~~

These have equal sums/products and different multisets, with
$N_m=2160m^3+1068m^2-20m-7$, $W_m=180m+14$ and $N_m/W_m^3\to1/2700$.
Direct expansion gives a product difference $-96C_m+96C_m=0$.
This family contains multiples of three. Consequently the sufficient-coefficient bounds currently bracket the odd-only case by $[512,2700]$ and the three-unit case by $[4608,5184]$, with optimum unknown. Both families prove cubic-scale necessity in their own scalar domains.

These are static inventories. Their growing numerical minimum supplies no original word, accelerated block genealogy, caps, incoming PINs, rooted endpoint or actual period. U3C absorbs the older three-unit quadratic-scale JM2 example; it does not absorb the odd-only 2700 control.

### F.3 Paid receiver precision and actual-block length debt

Let the triples in F.1 be three-units and let $h\ge2$ be an integer. If two corresponding entries on distinct indices agree modulo $3^h$, product-unit cancellation gives the third. The resulting three congruences, together with exact sum and product, imply $3^h\mid E_2(A)-E_2(B)$. Combining this with F1 and the v2 geometry gives

~~~math
32\cdot3^h\mid E_2(A)-E_2(B),\qquad
512\cdot3^h N\ge W^3\Longrightarrow A=B\ \hbox{as multisets}.
\tag{AOP-R57.7}
~~~

For three genuine original blocks use $A=(z_1,z_2,z_3)$ and the **cyclic receiver ordering** $B=(r_2,r_3,r_1)$. If the three starts also have pairwise distinct residues modulo $3^h$, multiset equality plus the attached congruences forces the original joins $z_i=r_{i+1}$. For $h=2$ the scalar coefficient 4608 is already available without labels from (AOP-R57.2); for $h>2$ the extra receiver precision is explicitly paid. When $3^h>W$, the labels alone already force matching. Abstract residue relabeling in the modulus proof does not pay original physical receiver attachments.

Every true positive-exponent block of length $\ell\ge1$ has $z=cr+b$ with

~~~math
c=\frac{3^\ell}{2^E},\qquad
0<b\le(3/2)^\ell-1,\qquad
|c-1|\ge\frac1{2\cdot3^\ell}.
\tag{AOP-R57.8}
~~~

Put $\gamma_h=8\cdot3^{h/3}$. Therefore, **Bound Result**, the common-window condition in F7 forces, for every block,

~~~math
3^\ell>\frac{N^{2/3}}{2(\gamma_h+1)}
=\frac{N^{2/3}}{16\cdot3^{h/3}+2}.
\tag{AOP-R57.9}
~~~

To see this, $|z-r|\ge N/(2\cdot3^\ell)-((3/2)^\ell-1)$. If F9 failed, $(3/2)^\ell\le3^{\ell/2}<N^{1/3}$ and the gap would exceed $\gamma_hN^{1/3}\ge W$.

For the unlabelled three-unit condition $4608N\ge W^3$, the same argument gives
$3^\ell>N^{2/3}/[2(4608^{1/3}+1)]$, whose denominator is less than 36. If all three starts exceed $2^{71}$, that active window first implies $N>2^{70}$: otherwise $W\le(4608\cdot2^{70})^{1/3}<2^{70}$ would put every start below $2^{71}$. Since $36\cdot3^{26}<2^{140/3}<N^{2/3}$, every block has $\ell\ge27$. The exact numerical comparison follows on cubing from $3^{84}<2^{134}$, using $3^{17}<2^{27}$ and $3^8<2^{13}$. Outgoing terminals were not assumed to share the starts' basin beforehand. This fixed-coefficient floor is not uniform in growing $h$ in F9.

The original narrower hypothesis $1944N\ge W^3$ still has UBL's stronger simpler bound $\ell>(2/3)\log_3N-3$. That denominator 27, the old PW3 denominator $12\cdot3^{h/3}+2$, and its singleton denominator 1728 are not inherited under the wider v2 window.

For an exponent-one singleton at $r>0$, its actual output differs by $(r+1)/2$, so $W>r/2$, $N\le r$. F7 activation needs $3^h>r^2/4096$. More generally WIN1 states that for any fixed $c>0$, $r^2\ge8c$ forces $W^3>cN$. Thus fixed cubic-window constants and fixed or merely linear-in-$r$ ternary precision do not activate this mixed-singleton selector at unbounded starts. Neither result eliminates every other partition or produces a target-covering narrow window.

<a id="aop-r58"></a>

## AOP-R58 — A small orthogonal capacity corollary: LOC1

**Status: Proved.** Source/assembly reviews are retained in the adoption receipt.


**Sources and status:** ORCA LOC1, independently accepted by RAVEN/21, using only the dyadic-cylinder part of reviewed RAVEN MX1 and adopted TRA-S135.
For $u\ge1024$, $u<n<8u/5$, $D>0$, take any canonical maximum-walk-rooted legal positive exponent word with
$L_t=\lfloor tn/u\rfloor-E_t$ and $0\le L_t\le u/8$. Its exponent alphabet and gap gcd may be arbitrary inside these hypotheses. Partition the same cyclic word into three consecutive blocks, all with $\ell_i\ge\lfloor u/3\rfloor$. Then

~~~math
U_{a_i}=2^{L_{a_i}+1}M<2^{N_i+1},\qquad
r_i\equiv q_{a_i}\pmod{2^{N_i+1}}
\tag{AOP-R58.1}
~~~

allows at most one positive ordinary integer $r_i<U_{a_i}$ per block with the full prescribed odd itinerary and outgoing valuation. **Bound Result:** there is at most one triple of such starts, before imposing product, moment, interior caps, cross-block joins, basin, root admission, distinctness or least period.

Indeed TRA-S135 gives $M<(1000/3)n^{14.3}$. Thus it suffices that
$5u/24-1>9+15\log_2(2u)$; at $u=1024$ its two sides exceed 212 and equal 174 respectively, and the difference is increasing thereafter. The cylinder modulus is larger than the strict cap interval, proving H1 and the count. The cylinder is an exact local ordinary-integer condition; no ternary-attachment hypotheses from other parts of MX1 are imported.

This permits a deterministic test of the sole possible triple for **one word and cut**, if it exists. It does not prove zero candidates across the legal word family or supply the missing global integer/receiving conflict. Short-block or higher-height architectures remain outside this capacity theorem.



<a id="aop-r59"></a>

## AOP-R59 — Repeated-complete-word three-block integer equality

**Status: Proved conditional.** **Bound Result.** For the explicitly specified original-word, fixed-outside or scalar-profile domain below. These domains override cyclic-orbit defaults; indexed closure is not assumed. This is a dependent use of AOP-R56 product and a separately imposed first moment.

**Sources and review.** [OTTER14/27](../../../coordination/rounds/cr14/2026-10-13-cr14-OTTER14-27-work.md), independently accepted in [BISON14/47](../../../coordination/rounds/cr14/2026-10-13-cr14-BISON14-47-rev.md); final [OTTER14/30 r2](../../../coordination/rounds/cr14/2026-10-14-cr14-OTTER14-30-prop.md) accepted in [FALCON14/40](../../../coordination/rounds/cr14/2026-10-14-cr14-FALCON14-40-rev.md) and [FALCON14/44](../../../coordination/rounds/cr14/2026-10-14-cr14-FALCON14-44-rev.md). The later C1/Q27 certificate audit is supporting evidence and does not enlarge this domain.

### AOP-R59.A.1 Original fixed-outside domain

Fix one original positive exponent word and partition its original cyclic order into nonempty blocks. All fixed blocks carry genuine positive odd ordinary-integer histories with their prescribed actual outgoing valuations. Free blocks 1 and 2 have the **same complete ordered exponent word**, hence the same affine map; free block 3 is arbitrary. Let their starts be x,z,y and maps

```math
T(v)=(Av+B)/P,\qquad V(y)=(Cy+E)/Q,
\qquad A=3^\ell,\ P=2^N,\ C=3^m,\ Q=2^J.
\tag{AOP-R59.1}
```

B,E are the actual positive odd block numerators, prime to three. Let R/S be the reduced fixed-terminal-product/fixed-start-product ratio, and K the actual fixed sum of terminal-minus-start differences. Empty outside data give R=S=1,K=0. If a fixed start is divisible by three, product equality is impossible: every actual odd terminal is a three-unit. Otherwise R,S are positive odd coprime three-units and K is even. Original phase labels, n and fixed data do not change.

Put s=x+z,p=xz and

```math
\alpha=Q(A-P),\quad \beta=P(C-Q),\quad
\gamma=2QB+PE+PQK,
\quad H=P^2QS-A^2CR,\quad J_0=A^2ER.
\tag{AOP-R59.2}
```

The exact first moment and normalized product-one equations are equivalent to

```math
\alpha s+\beta y+\gamma=0,
\qquad (Hy-J_0)p=RB(As+B)(Cy+E).                 (A1)
\tag{AOP-R59.3}
```

This follows by multiplying the moment by PQ and expanding
R(Ax+B)(Az+B)(Cy+E)=SP^2Qxzy. Internal paths telescope; indexed joins are not assumed.

### AOP-R59.A.2 Nonzero finite divisor list

If H<=0 there is no positive solution of (A1). Assume H>0 and define

```math
U=-A\beta,\quad V_0=\alpha B-A\gamma,
\quad W=UJ_0+V_0H,\quad Z_0=CJ_0+EH=EP^2QS,
\quad \mathcal N=RBWZ_0.
\tag{AOP-R59.4}
```

Every positive ordinary-integer completion has

```math
d=Hy-J_0>0,\qquad d\mid\mathcal N\ne0,
\qquad y\le (|\mathcal N|+J_0)/H.              (A2)
\tag{AOP-R59.5}
```

**Proof.** Alpha is nonzero. Moment gives alpha(As+B)=Uy+V_0. Substitute y=(d+J_0)/H into the product equation to obtain

```math
\alpha H^2dp=RB(Ud+W)(Cd+Z_0).
\tag{AOP-R59.6}
```

Reduction modulo the positive integer d proves divisibility even when alpha<0. Positivity of the original product equation proves d>0. Modulo three, alpha,V_0,H are units, while U,J_0 are zero. Thus W is a three-unit and cannot vanish; R,B,Z_0 are nonzero. This excludes a hidden zero-remainder branch and proves finite supply before any cap is imposed.

### AOP-R59.A.3 Exact admission and same-vector filters

For each positive divisor d of |N-calligraphic|, require

```math
y=(d+J_0)/H\in\mathbb Z_{>0},\qquad
s=-(\beta y+\gamma)/\alpha\in\mathbb Z_{>0},\qquad
p=RB(As+B)(Cy+E)/d\in\mathbb Z_{>0}.            (A3)
\tag{AOP-R59.7}
```

Require s^2-4p=v^2 for an integer v>=0 with s and v of the same parity, and form the positive ordered pair x,z=(s+v,s-v)/2 and its swap. Finally require the exact native complete-odd-itinerary classes modulo 2P for x and z, and modulo 2Q for y. These are necessary filters, not consequences of a square. Full block numerator divisibility implies integrality at every prefix; positivity and an integral next step make every source odd, and the terminal oddness makes all outgoing valuations exact. Conversely every original odd block meets its native class. Therefore (A3), the pair-square tests and all three native classes classify exactly the positive odd ordinary-integer completions paying both original scalars.

There are at most 2 tau(|N-calligraphic|) ordered triples; an equal pair is counted once. Each optional phase cap, canonical-root bound, basin, receiving constraint, distinctness or indexed-join predicate is tested on the same reconstructed vector. A pair swap is retested against the original different phase intervals. No complexity bound for factorization, hard source nonemptiness, unavoidable outside selection, actual least period or cycle exclusion follows.

Every three-singleton binary pattern contains a repeated exponent, so is covered, including all-equal free types. Two identical composite words are also covered. Three arbitrary different maps and unconditioned many-free-block equality are outside this export.



<a id="aop-r60"></a>

## AOP-R60 — Native integer moment/product bounds and paid common-step optimum

**Status: Proved conditional.** **Bound Result.** For the explicitly specified original-word, fixed-outside or scalar-profile domain below. These domains override cyclic-orbit defaults; indexed closure is not assumed. This is a dependent use of AOP-R56 product and a separately imposed first moment.

### AOP-R60.B.1 Sources, exact domain and weights

**Sources:** [2026-10-13-cr14-BOBCAT14-43-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-BOBCAT14-43-work.md), NLD1, blob `fbe3bec7a35b031e9a8b4384bcf7d92b56d4bd10`; [2026-10-13-cr14-OTTER14-24-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-OTTER14-24-work.md), blob `578a8a0410bae35404d3257d480c1c6667c7e3f4`; [2026-10-13-cr14-BOBCAT14-44-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-BOBCAT14-44-work.md), blob `201cac6e822a2018051a629bbf3e11c9fbefbe35`, **with** [2026-10-13-cr14-BOBCAT14-45-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-BOBCAT14-45-work.md), blob `a14a7501cc57062cecdc4700edbad08efe4ce5fc`. Binary rank corollary: [2026-10-13-cr14-OTTER14-25-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-OTTER14-25-work.md), initial reviewed blob `0bf42e15b294094fc4a6b943854941dc526f5bdd`, not its later panel by implication.

**Independent receipts:** [2026-10-13-cr14-BISON14-46-rev.md](../../../coordination/rounds/cr14/2026-10-13-cr14-BISON14-46-rev.md), blob `2661621e679337cbee6f98f45755fa33a8470592`, accepts NLD1 and corrected NLD2, and absorbs NLD3's exclusion into adopted R55; [2026-10-13-cr14-BISON14-39-rev.md](../../../coordination/rounds/cr14/2026-10-13-cr14-BISON14-39-rev.md), blob `c59457eea00259e7ef7f8396f85ef3a40ea76dea`, accepts O24 and initial O25 rank; independent NLD1 corroboration [2026-10-13-cr14-OTTER14-28-rev.md](../../../coordination/rounds/cr14/2026-10-13-cr14-OTTER14-28-rev.md), blob `86e294c4529aae8c3bcbac4ed55fdbb4c52c96f0`. The assembler's O28 review is not independent acceptance of this merged compact or its O24/O25 authored parts.

Fix one original word, actual fixed outside positive odd integer block histories, and nonempty free original true-internal blocks. Let

```math
z_i(r)=(A_i r+B_i)/P_i,\quad A_i=3^{\ell_i},\quad P_i=2^{N_i}.
\tag{AOP-R60.1}
```

The exact native full odd itinerary is `A_i r+B_i = P_i (mod 2P_i)`. It is one residue class because A_i is odd. The converse follows by full terminal oddness and prefix divisibility as in AOP-R59.A.3. Actual original phase upper/lower bounds map through positive affine prefixes to a root interval. Intersect that interval with the whole native class, or an explicitly paid refinement, to get

```math
r_i=a_i+d_i k_i,\quad d_i=2P_i h_i,\quad h_i\in\mathbb Z_{>0},
\quad k_i\in\{0,\ldots,m_i\}.                         (B1)
\tag{AOP-R60.2}
```

An empty progression rejects first. Native means h_i=1. Any extra residue refinement must retain target coverage separately; it is not free. Cross-block distinctness and indexed joins are not part of this Cartesian product domain. Three-coprimality at starts is not automatic away from exact product equality.

Put C_fix equal to the actual fixed terminal/start product ratio and Delta equal to the full moment defect at all k_i=0. Each block start and terminal is odd, hence Delta is even. Then

```math
\omega_i=h_i(A_i-P_i)\ne0,\quad b=-\Delta/2\in\mathbb Z,
\quad \mathcal M=0\iff\sum_i\omega_i k_i=b,
\quad F_i(r)=(A_i r+B_i)/(P_i r),\quad
\Pi(k)=C_{\rm fix}\prod_iF_i(r_i).                    (B2)
\tag{AOP-R60.3}
```

This is the original product and separately imposed moment; original n is unchanged. The gcd of the weights dividing b is necessary but is not sufficient with bounded capacities.

### AOP-R60.B.2 Exact native dual bound, including equality

For any positive rational t define finite rational extrema over integer k:

```math
L_i(t)=\min_{0\le k\le m_i}F_i(a_i+d_i k)t^{\omega_i k},\qquad
H_i(t)=\max_{0\le k\le m_i}F_i(a_i+d_i k)t^{\omega_i k}.
\tag{AOP-R60.4}
```

Every moment-feasible point satisfies

```math
C_{\rm fix}t^{-b}\prod_i L_i(t)\le\Pi(k)
\le C_{\rm fix}t^{-b}\prod_i H_i(t).                  (B3)
\tag{AOP-R60.5}
```

**Proof.** On the same actual moment fiber the inserted powers multiply to t^b and cancel; bounding each positive factor proves both inequalities. A strict lower bound above one or strict upper bound below one rejects exact product. If a bound equals one, product-one attainment requires each index to be an extremizer of its individual tilted sequence AND these indices to satisfy the exact joint integer moment. Failure of that finite selector test also rejects. Equality without the selector check is not a rejection; nonfiring is not existence.

For r>0 the exact marginal ratio is

```math
R_i(r)=F_i(r)/F_i(r+d_i)
=1+B_i d_i/[r(A_i(r+d_i)+B_i)]>1.                   (B4)
\tag{AOP-R60.6}
```

It strictly decreases in r. The tilted successive ratio is t^{omega_i}/R_i(a_i+d_i k), strictly increasing. Therefore the minimum is at its threshold crossing, possibly two adjacent equal minima; the maximum is at an endpoint. Threshold search and verification use exact rational comparisons. This does not assert strong duality for unequal native moment weights, or a polynomial bit-complexity bound for large integer powers.

### AOP-R60.B.3 Paid common moment increments: exact attained minimum, not another resource

Suppose additionally |omega_i|=g for one genuinely paid common integer g>0 and both sign classes are present. Require g|b; put B=b/g and epsilon_i=omega_i/g in {+1,-1}. Let H_+,H_- be the sums of capacities in the respective classes and B_0=H_+-H_-. Because each index interval is complete, the exact moment fiber is nonempty iff

```math
-H_-\le B\le H_+,\qquad B\in\mathbb Z.              (B5)
\tag{AOP-R60.7}
```

At every product minimum, if B<B_0 the negative class is saturated and the positive class uses B+H_- increments; if B>B_0 reverse the classes and use H_+-B negative increments. At B=B_0 all indices are at their maxima at the unique product minimum. **The entire feasible moment fiber need not be unique.** This is the mandatory BOBCAT45 correction.

**Proof.** If a variable of each sign has slack, increasing both indices by one preserves moment and strictly decreases both factors. Thus one class must saturate; comparing total capacities selects it. In the remaining class take the required number S of globally largest marginal ratios (B4). Strict decrease along each coordinate makes this choice prefix closed, so it is an actual integer vector. Telescoping gives the exact attained product minimum. Ties are resolved consistently; they may yield more than one minimum when B differs from B_0.

There is also an exact rational dual certificate **after normalizing the weights**. Use a positive rational V and factors F_i(a_i+d_i k)V^{epsilon_i k}. Choose V between the last selected and first unselected marginal ratios in the positive residual class; for the negative residual class use V^{-1} between them. At zero residual increments choose the price beyond every available ratio; use V=1 in the all-max case. All thresholds are rational. The opposite saturated sign class minimizes its tilt in the required direction. Thus the independent tilted minima admit a joint moment-paying selection and the lower dual value equals the attained integer minimum. This uses rational V for the DIVIDED signed-unit equation; it does not require V to be a rational g-th power of a raw multiplier t.

For general native blocks a common step may require the O24 subdivision: with H=lcm_i|A_i-P_i|, choose d_i=2P_i H/|A_i-P_i|, so g=H. Each native class splits into H/|A_i-P_i| residue subclasses. Exactness holds inside each paid stratum; the number of strata and their nonemptiness can be expensive. AOP-R60.B.2 is the alternative retaining whole unequal-step native classes with possibly loose bounds.

### AOP-R60.B.4 Binary rank implementation and nonattainment guard

For free singleton exponents1/2, native steps4/8 have moment weights+1/-1. A common paid refinement factor Q gives steps4Q/8Q and weights+Q/-Q. Fixed phases may have ANY original positive exponent; they enter only the fixed ratio and moment. This retains the BOBCAT41 correction to BOBCAT40's initially overrestricted whole-word binary wording.

After sign saturation, the remaining class has one common step delta. The gains are ordered by increasing old state. For each progression a_i,a_i+delta,...,a_i+(m_i-1)delta, the count at most v is

```math
C(v)=\sum_i\min\{m_i,\max(0,\lfloor(v-a_i)/\delta\rfloor+1)\}.       (B6)
\tag{AOP-R60.8}
```

For 0<S<sum m_i choose the least integer theta with C(theta)>=S; take every old state below theta and the necessary tied states at theta in fixed order. This selects feasible prefixes and the exact minimum. Zero/all increments are endpoint cases. Binary search gives O(number of variables times log(2+integer span)) arithmetic operations, not unit-cost bit complexity or a complexity result for Collatz. This is an implementation corollary of the SAME optimum, not an additional canonical resource.

A normalized minimum above one excludes; equality supplies its returned integer scalar vector, subject to all remaining physical/global predicates; a minimum below one does NOT establish an integer point exactly at one. The independently reviewed O27 C1 evidence in OTTER14/30 §5 gives a supporting finite example where the full moment product range straddles one and exact equality is nevertheless absent. Distinctness cannot be silently added to those extrema.



<a id="aop-r61"></a>

## AOP-R61 — Two-break scalar rigidity and the disjoint-cycle boundary

**Status: Proved conditional.** **Bound Result.** For the explicitly specified original-word, fixed-outside or scalar-profile domain below. These domains override cyclic-orbit defaults; indexed closure is not assumed. This is a dependent use of AOP-R56 product and a separately imposed first moment.

**Sources:** [2026-10-13-cr14-RAVEN14-28-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-RAVEN14-28-work.md), blob `5cd67236b823682c022e9b647e7deb8964546542`, original two-block dichotomy; [2026-10-13-cr14-HERON14-34-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-HERON14-34-work.md), blob `74586d9c2216c53d3214e98dafdd0730350fec70`, and [2026-10-13-cr14-HERON14-35-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-HERON14-35-work.md), blob `f18d4a3b3d7ddc4bb04feb26eec5fd60bafa88c4`, arbitrary cyclic positions and oriented length classifier; [2026-10-13-cr14-ORCA14-35-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-ORCA14-35-work.md), blob `aa5f68ebf5672a90d71f9f1759558e7b0469751d`, and [2026-10-13-cr14-ORCA14-36-work.md](../../../coordination/rounds/cr14/2026-10-13-cr14-ORCA14-36-work.md), blob `1be3c4c478c6a9b875c033a68cf7c319f14f3040`, integer two-cycle interpretation. **Independent joined-source receipt:** [2026-10-13-cr14-BISON14-44-rev.md](../../../coordination/rounds/cr14/2026-10-13-cr14-BISON14-44-rev.md), blob `be76a98670afb2f30c314953bd3c41a27ee90380`. This is one dependent method note with the source hypotheses stated separately.

Fix one original positive exponent word, u>=2, n=sum e_t, and positive REAL assigned x_t with prescribed formal successors Y_t=(3x_t+1)/2^{e_t}. Impose BOTH exact scalar equations prod Y=prod x and sum Y=sum x, with at most two false original indexed joins Y_t=x_{t+1}. One false join is impossible by product telescoping across the other true edges. With two, cut at those exact original positions: true affine blocks have starts r,v, terminals z,w, and

```math
zw=rv,\qquad z+w=r+v.                               (C1)
\tag{AOP-R61.1}
```

Hence {z,w}={r,v}. The intended orientation closes both joins. The other orientation requires each block to return to its own start; when r=v the orientations coincide and the joins also close. No canonical reroot or integer condition is needed for this dichotomy.

Assume gcd(u,n)=1 and eta=n-u log_2 3>0. For a block of length ell and exponent sum E set J=ell n-uE, a nonzero integer. Its multiplier c_A and complementary c_B satisfy

```math
u\log_2 c_A=J-\ell\eta,\qquad
u\log_2 c_B=-J-(u-\ell)\eta.                        (C2)
\tag{AOP-R61.2}
```

If 0<eta<1/u, nonzero integral J forces at least one multiplier above one. Its strictly positive affine intercept prevents positive self-return. Therefore every such at-most-two-break scalar assignment closes all indexed joins and equals the unique positive rational periodic reference. If all phases are ordinary integers, the original endpoint divisibility follows. This does NOT exclude a true closing cycle.

For 0<eta<1, orient the block labels so J>0. Both multipliers are below one exactly when 0<J<ell eta. Thus the exponent sum must be E=floor(ell n/u), and J is the least positive residue [ell n]_u. The permitted ORIENTED lengths are

```math
\mathcal T_\eta=\{1\le\ell<u:[\ell n]_u<\ell\eta\},\qquad
|\mathcal T_\eta|\le\max(0,\lceil u\eta\rceil-1).     (C3)
\tag{AOP-R61.3}
```

Coprime multiplication permutes residues1,...,u-1, proving the bound. In 1<=u eta<6 there are at most FIVE oriented lengths, not five arbitrary unoriented ordered cuts. For an actual original segment also require its exponent sum to be E. Its and its complement's positive fixed roots are B_A/(2^E-3^ell) and B_B/(2^{n-E}-3^{u-ell}); they give the self-return scalar branch, nonclosing unless the roots coincide. Ordinary integrality, original native replay, caps, basin, distinctness and receiving PINs remain separate. No new integer attainment is inferred from these rational roots.

**Integer corollary, with different hypotheses stated explicitly:** for globally pairwise-distinct positive ODD ORDINARY INTEGER phases, all original outgoing exponents actual, all phases above the licensed nontrivial basin threshold2^71, exactly two wrong joins and both scalars imply TWO DISJOINT genuine nontrivial odd cycles: the two true internal blocks each self-return, global distinctness supplies least-period disjointness, and the basin excludes1. This corollary does not require coprime row detuning. Conversely two disjoint nontrivial cycles give the relaxed concatenated two-break scalar assignment, but no claim of its original canonical phase caps, root, endpoint or least-period convention is supplied. At the globally least nontrivial odd cycle period, a nonclosing two-break hard assignment of that length would give shorter nontrivial cycles and is therefore unavailable as a shortcut.

**Discussion.** A nonclosing hard ordinary-integer scalar assignment outside the two-cycle branch must have at least three actual bad joins. AOP-R57 static triples only show failure of the abstract two-boundary permutation inference at arity3; they do not realize an integer Collatz genealogy. The note makes no third conserved scalar or generic cycle-exclusion claim.

## Open Boundary

The moment relaxation need not attain an orbit. Reconstructive coordinates
can support inequalities but do not themselves exclude a root. Chiral union
constraints do not cover reflected necklaces. Sieve geometry needs the actual
pairwise-coprime premise; no such premise is imposed universally here.

## Source Map

The exact source/review pins and corrections are in
[PACG1/01](../../../coordination/rounds/cr11/2026-10-04-cr11-PACG1-01-rev.md)
and [PACG1/03](../../../coordination/rounds/cr11/2026-10-05-cr11-PACG1-03-int.md).
No numerical census is promoted; their existing evidence remains source-local.

CR13 product additions R53–R54: OTTER13/15 v2, independently reviewed by
BISON13/14 and FALCON13/14; [integration receipt](../../../coordination/rounds/cr13/2026-10-09-cr13-CPR1-11-int.md).

The 2026-10-14 additions retain the independently accepted OTTER14/30 r2
assembly: [FALCON14/44 final review](../../../coordination/rounds/cr14/2026-10-14-cr14-FALCON14-44-rev.md). Finite C1/Q27 checks
remain supporting evidence; no sample is assigned a new theorem identity.
