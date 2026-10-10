# Integer moments, reversal and arithmetic state inventories

Date: 2026-10-09. Status: reviewed analytic results, AOP-R47–AOP-R54.
This file follows the [results standard](../../../../results-file-standard.md).
It extends [AOP-R1–R46](actual-orbit-packing-results.md); source/review selection
is recorded in [PACG1/03](../../../coordination/rounds/cr11/2026-10-05-cr11-PACG1-03-int.md).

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
