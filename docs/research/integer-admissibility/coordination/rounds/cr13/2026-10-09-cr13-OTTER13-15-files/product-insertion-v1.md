# Proposed IAQH insertion — product balance and broken integer vectors

Date: 2026-10-09. Status: **draft for independent semantic review; not promoted**.
Proposal-local codes `CR13-CI-P0`–`CR13-CI-P4` are not assigned canonical IDs.
Destination: append a product subfamily to `docs/research/integer-admissibility/results/IA-quotient-closure-results.md`, after its existing named results and before the open boundary/source map. Preserve existing IAQH-R1–R7 and their common context unchanged.

## Common Result Context

**Local context override.** This subfamily does not inherit the quotient-height or actual-cycle assumptions of IAQH-C1–C4. Fix integers $u\ge1$, $e_t\ge1$ ($0\le t<u$), and set

~~~math
E_0=0,\quad E_j=\sum_{t<j}e_t,\quad n=E_u,\quad
D=2^n-3^u>0,\qquad
\rho(e)=\sum_{t<u}2^{E_t}3^{u-1-t}.
\tag{CR13-CI-C1}
~~~

Let $X_t^*>0$ be the unique positive rational periodic profile with
$2^{e_t}X_{t+1}^*=3X_t^*+1$ and $X_0^*=\rho(e)/D$; indices are cyclic.
Existence and uniqueness also follow directly by composing the affine branches and rotating the word. Let $\mathbf x=(x_t)_{t<u}$ be any positive real vector, with $x_u=x_0$, not presumed to satisfy these branches. Define

~~~math
\Pi(\mathbf x)=2^{-n}\prod_{t<u}(3+1/x_t),\quad
\mathcal L(\mathbf x)=\log\Pi(\mathbf x),\quad
d_t=2^{e_t}x_{t+1}-3x_t-1.
\tag{CR13-CI-C2}
~~~

No canonical rooting, height bound, gcd, basin, primality, least-period or integer-vector hypothesis is implicit. A genuine cycle is obtained only when the vector is positive odd integral and all $d_t=0$; its least period must be established separately. The notation $X_t^*$ avoids conflict with IAQH's quotient prefix $q_t$ and $Q=2^a-1$.

## Imported foundations

**Imported proved:** CC-R5 in `docs/research/cycle-bounds/cycle-bounds-results.md` (the unchanged foundation imported by IAQH-R1–R7) supplies the one-root integer-cycle criterion; least period is separate. No unreviewed CR13 construction is an import. P0's product and telescoping identities are rederived below.

## CR13-CI-P0 — exact projections of the recurrence system

**Status: Proved (elementary algebra; proposed text review pending).**

~~~math
\Pi(\mathbf X^*)=1,\qquad
\Pi(\mathbf x)=\prod_{t<u}\left(1-\frac{d_t}{2^{e_t}x_{t+1}}\right),\qquad
\sum_{t<u}2^{E_t}3^{u-1-t}d_t=Dx_0-\rho(e).
\tag{CR13-CI-P0.1}
~~~

If $x_t$ are positive odd integers and $e_t=\nu_2(3x_t+1)$ at every phase, their actual odd successors $y_{t+1}=(3x_t+1)/2^{e_t}$ satisfy

~~~math
\Pi(\mathbf x)=1
\iff \prod_t y_{t+1}=\prod_t x_t
\iff \forall p\text{ odd prime},\quad
\sum_t\nu_p(y_{t+1})=\sum_t\nu_p(x_t).
\tag{CR13-CI-P0.2}
~~~

**Proof.** Multiplication of the rational periodic recurrences cancels their states and proves $\Pi(\mathbf X^*)=1$. Substitute $3x_t+1=2^{e_t}x_{t+1}-d_t$ and cancel $\prod x_{t+1}/\prod x_t$ to obtain the second identity. In the weighted sum of defects, consecutive state terms cancel; the remaining state terms are $2^nx_0-3^ux_0$, and the constant terms sum to $-\rho(e)$. For P0.2 substitute the actual successors; both products are positive odd integers, so unique factorization proves the last equivalence. $\square$

**Scope.** These are projections of one recurrence system, not independent determinant charges. Prime inventory is not successor-multiset equality. Even successor-multiset equality does not by itself specify the proposed cyclic index order. Distinguished equality $Dx_0=\rho(e)$ constructs the word's actual integer cycle when $x_0$ is integral, but does not identify an independently assigned broken vector with that cycle. No converse from product balance to distinguished equality is asserted.

## CR13-CI-P1 — exact displacement compensation and one-sided rejection

**Status: Proved (analytic author proof; proposed text review pending).**
Let $0<m_*\le M_*$ and assume $X_t^*,x_t\in[m_*,M_*]$ at every phase. Put

~~~math
P_+=\sum_t(x_t-X_t^*)_+,\qquad P_-=\sum_t(X_t^*-x_t)_+,\qquad
\kappa=\frac{m_*(3m_*+1)}{M_*(3M_*+1)}.
\tag{CR13-CI-P1.1}
~~~

**Bound Result.**

~~~math
\Pi(\mathbf x)=1\quad\Longrightarrow\quad
P_-\ge\kappa P_+,\qquad P_+\ge\kappa P_-.
\tag{CR13-CI-P1.2}
~~~

Without a shared box, componentwise $x_t\ge X_t^*$ with at least one strict inequality implies $\Pi(\mathbf x)<1$; reversed componentwise inequalities imply $\Pi(\mathbf x)>1$. In the all-above case,

~~~math
\sum_t\frac{x_t-X_t^*}{x_t(3x_t+1)}
\le-\mathcal L(\mathbf x)
\le\sum_t\frac{x_t-X_t^*}{X_t^*(3X_t^*+1)}.
\tag{CR13-CI-P1.3}
~~~

**Proof.** For $f(v)=\log(3+1/v)$, $f'(v)=-1/[v(3v+1)]$. P0 gives the exact identity

~~~math
-\mathcal L(\mathbf x)=\sum_t\int_{X_t^*}^{x_t}\frac{dv}{v(3v+1)}.
\tag{CR13-CI-P1.4}
~~~

The positive and negative integral masses must agree when $\Pi=1$. Their integrands lie between $1/[M_*(3M_*+1)]$ and $1/[m_*(3m_*+1)]$, giving both compensation inequalities. Strict monotonicity proves the componentwise assertions; on each all-above integration interval the integrand is decreasing, giving P1.3. $\square$

**Scope.** Compensation is necessary, not sufficient. Zero displacements are allowed; genuine targets are not removed by a countermodel-only strictness premise. Neither seam-sign changes nor the sign of $x_0-X_0^*$ implies this global compensation.

## CR13-CI-P2 — quantitative rejection with a sign-unrestricted boundary

**Status: Proved (analytic author proof; proposed text review pending).**
Let $M\ge1$, $W>0$, $\varepsilon\ge0$, and let $\mathcal B\subset\{0,\ldots,u-1\}$ have cardinality $b<u$. Suppose

~~~math
X_t^*,x_t\in[M/8,9M]\quad(\forall t),\qquad
x_t-X_t^*\ge W/32\quad(t\notin\mathcal B),\qquad
|x_t-X_t^*|\le16\varepsilon\quad(t\in\mathcal B).
\tag{CR13-CI-P2.1}
~~~

**Bound Result.**

~~~math
16b\varepsilon<\frac{(u-b)W}{32\cdot5376}
\quad\Longrightarrow\quad \Pi(\mathbf x)<1.
\tag{CR13-CI-P2.2}
~~~

In particular P2.2 holds eventually if $b=O(\log u)$, $\varepsilon=O((\log u)^2u^\gamma)$ with fixed $\gamma<1$, and $W=u^\omega$ with fixed $\omega>1$, provided P2.1 holds on the same sequence of vectors.

**Proof.** In P1 take $m_*=M/8$, $M_*=9M$. Then
$\kappa=(3M+8)/[576(27M+1)]>1/5376$.
The positive displacement is at least $(u-b)W/32$, and the negative displacement is at most $16b\varepsilon$. P2.2 therefore makes the positive integral mass in P1.4 strictly larger than the negative mass, proving $-\mathcal L>0$. The eventual assertion follows since $b\varepsilon/[(u-b)W]=O((\log u)^3u^{\gamma-1-\omega})\to0$. $\square$

**Scope.** The boundary may include the root, with either sign of its displacement. This rejects every vector satisfying the displayed bounds; it asserts no nonemptiness of those bounds, no existence theorem for sparse integer vectors, and no generic cycle exclusion. Its application to /11's JS collars requires only their displayed same-vector box/displacement bounds, not acceptance of the full JS construction. Arbitrary sign-mixed middle vectors are outside this rejection.

## CR13-CI-P3 — exact two-block product compatibility

**Status: Proved (elementary algebra; proposed text review pending).**
Consider two variable actual trajectory blocks with formal endpoint maps
$f(X)=(AX+B)/S$ and $g(Y)=(CY+F)/T$, where $A,B,C,F,S,T$ are positive integers. Let the product of endpoint/start ratios for the other fixed blocks be $P/Q>0$ in lowest positive integer terms. Define

~~~math
\Gamma=QST-PAC,\quad \lambda=PAF,\quad \mu=PBC,\quad \nu=PBF.
\tag{CR13-CI-P3.1}
~~~

For positive block starts, exact global product balance is

~~~math
P(AX+B)(CY+F)=QSTXY
\iff \Gamma XY=\lambda X+\mu Y+\nu.
\tag{CR13-CI-P3.2}
~~~

There are no positive solutions if $\Gamma\le0$. If $\Gamma>0$, its positive integer solutions are in bijection with

~~~math
r,s\in\mathbb Z_{>0},\quad rs=PQSTBF,\quad
r\equiv-\mu\pmod\Gamma,\quad s\equiv-\lambda\pmod\Gamma,
\qquad X=(r+\mu)/\Gamma,\quad Y=(s+\lambda)/\Gamma.
\tag{CR13-CI-P3.3}
~~~

**Proof.** Each internal product $\prod(3+1/x_t)/2^{e_t}$ telescopes to its block's endpoint/start ratio. Expand the resulting balance equation to get P3.2; positivity makes $\Gamma>0$ necessary. Multiply P3.2 by $\Gamma$ and complete the product:

~~~math
(\Gamma X-\mu)(\Gamma Y-\lambda)
=\lambda\mu+\Gamma\nu=PQSTBF.
\tag{CR13-CI-P3.4}
~~~

Both factors are positive: for example $\Gamma X-\mu=(\lambda X+\nu)/Y>0$. Set them equal to $r,s$; integer starts give the stated congruences. Conversely P3.3 gives positive integer starts, and expansion of P3.4 recovers P3.2. $\square$

**Scope.** This is the exact algebraic balance test for fixed block maps and fixed other-block ratio. Oddness, exact exponent itineraries, past guards, physical intervals, basin, distinctness and indexed seam matching are separate predicates on recovered starts. No efficient divisor search, successful hard-domain factor pair or cycle existence is implied.

## CR13-CI-P4 — product balance without successor-set closure

**Status: Proved (explicit arithmetic witness and analytic minimality; proposed text review pending).**
For the actual odd Collatz map $T(x)=(3x+1)/2^{\nu_2(3x+1)}$, the distinct positive odd, 3-coprime states

~~~math
\mathbf x=(7,73,715,1073,1265),\qquad
(T(x_t))_t=(11,55,1073,805,949),\qquad
(e_t)_t=(1,2,1,2,2)
\tag{CR13-CI-P4.1}
~~~

satisfy

~~~math
\prod_t x_t=\prod_t T(x_t)=495926355925,\qquad
\{x_t:t<u\}\ne\{T(x_t):t<u\},\qquad
\rho(e)-Dx_0=319-13\cdot7=228\ne0.
\tag{CR13-CI-P4.2}
~~~

**Bound Result.** Five is the minimum cardinality of a nonempty set of distinct positive odd integers $>1$, none divisible by three, satisfying $\prod_{x\in S}T(x)=\prod_{x\in S}x$.

**Proof.** Direct multiplication gives the five transitions in P4.1. Both products in P4.2 have factorization $5^2\cdot7\cdot11^2\cdot13\cdot23\cdot29\cdot37\cdot73$. The true successor 11 is not selected. Here $u=5,n=8,D=13$, and $E_t=\lfloor8t/5\rfloor$; hence $\rho=81+54+72+48+64=319$.

For minimality, each allowed state is at least five, so $3<3+1/x\le16/5$. For one and two states the product lies respectively in $(3,16/5]$ and $(9,(16/5)^2]$, neither containing a power of two. For three distinct allowed states its maximum is at $5,7,11$ and equals $1088/35<32$, while the product is greater than 27. For four states it lies between 81 and $(16/5)^4<128$. Again neither interval contains a power of two. Product balance would make that product equal to the power $2^{\sum\nu_2(3x+1)}$. Thus fewer than five states are impossible, and P4.1 attains five. $\square$

**Scope.** This is a solver-free counterexample to a particular implication, not a cycle. The exponent word is canonical height zero and primitive, with gap gcd one and prime determinant 13. Its cap is $2M=638/13$; four selected states exceed it. Its minimum is 7, below $2^{71}$, and only one displayed indexed edge is correct. No smallest-largest-entry, uniqueness, multiplicity, asymptotic or hard-domain realization claim is made. The optimizer that found it is not a premise of the arithmetic proof.

## Open boundary

These statements neither produce nor exclude a nontrivial positive integer cycle. Exact product balance with the same high-basin, physically capped, factor-rich, nearly complete integer vector remains unestablished; product balance alone also does not supply neighbor matching. Rejection of all-above or positive-middle generated vectors is not rejection of the entire target-inclusive relaxation.

## Source map and review routing

All source paths are under `docs/research/integer-admissibility/coordination/rounds/cr13/`.

| Proposed code | Exact source | Blob and source objects |
|---|---|---|
| P0 | `2026-10-09-cr13-OTTER13-12-work.md`; /11 | `a09e775f08131f7235bc1d2cee08977515ecdbd7` PB1.1/PB1.3/PB2.1; `2d2cad5e927f3ec949b7530a64cae3d424b46037` JS2.1 |
| P1 | `2026-10-09-cr13-OTTER13-11-work.md`; /12 | `2d2cad5e927f3ec949b7530a64cae3d424b46037` PB1; `a09e775f08131f7235bc1d2cee08977515ecdbd7` PB1 |
| P2 | `2026-10-09-cr13-OTTER13-11-work.md` | `2d2cad5e927f3ec949b7530a64cae3d424b46037` PB2/JS collar bounds; explicit abstract sufficient-condition export |
| P3 | `2026-10-09-cr13-OTTER13-12-work.md` | `a09e775f08131f7235bc1d2cee08977515ecdbd7` PB2.2–PB2.3 |
| P4 | `2026-10-09-cr13-OTTER13-13-work.md` | `3bd314a091e00ad46ac1f29d13dbeb57bb978b71` PB3/PB3-min |

**Independent review requested:** BISON13 checks all five source/export objects, especially P2's explicit finite sufficient condition and the context override; FALCON13 checks the consequence arrows in P0/P4. No author self-clearance. Proposed allocation: P1–P2 as analytic additions, P0 as their imported elementary context, P3 as a supporting algebraic lemma under P1–P2 rather than a new exclusion, and P4 as an explicit falsifier/scope subresult. No separate empirical promotion or optimizer-optimality claim is proposed.
