# Relative-Response Results

Date: 2026-10-01

Status: proved response identities, conditional pair classifications,
dyadic information bounds, finite response-box criteria, erosion checksums,
conditional finite-response closing, legal completion intervals, exact dyadic
survivor spectra, logarithmic terminal-agreement closing, descendant-prefix
occupancy and observation costs, conditional joint-cylinder inventory and
multiplied-row cycles, typed terminal mismatch, opposite-sign filters,
polynomial exposure, ordered vacancies, survivor edge signatures,
neutral-deletion algebra, nested binary-seam population bounds, and a signed calibration; no universal
zero-existence, zero-exclusion, or descent-completion theorem.

This file follows the [Research Results File Standard](../../../../results-file-standard.md),
including its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Provenance and proposed research are in the [work ledger](../work/relative-response-work.md);
the [audit](../archive/audits/RR-return-audit.md) records notation and scope repairs.

## Common Result Context

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad D=2^n-3^u>1,
\qquad U_t=\lfloor tz/u\rfloor,\qquad a_t=U_{t+1}-U_t.
\tag{RR-C.1}
```

Temporal coordinates are cyclic modulo $u$, with displayed terminal values
$L_u=L_0$ and $j_u=n$. Define

```math
\begin{aligned}
\mathcal L_{u,z}&=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,
\ L_{t+1}\le L_t+a_t\},\\
g_t(L)&=a_t+L_t-L_{t+1},\qquad
j_t(L)=t+U_t-L_t,\\
w(L)&=\prod_{t=0}^{u-1}(1\,0^{g_t(L)}),\qquad
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t},\\
\mathcal Z_{u,z}&=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}.
\end{aligned}
\tag{RR-C.2}
```

$I(L)$ is the legal Frobenius gap ideal. Its explicit column coordinates are

```math
I(L)=\left\{uz-(U_t-h+1)u-(u-t)z:
1\le t<u,\ 1\le h\le L_t\right\}.
\tag{RR-C.3}
```

The ideal order is the semigroup predecessor order on gaps of
$\langle u,z\rangle$. In particular $I(K)\subseteq I(L)\iff K\le L$.
All rooting here is the unique coprime **maximum-walk** rooting. Minimum
orbit state is not part of the common hypotheses.

Use the canonical operator, and a locally defined integer functional:

```math
\begin{aligned}
(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf f)_t
&=2^{g_t(L)+1}f_{t+1}-3f_t,\\
\operatorname{Lin}_L(\mathbf f)
&=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t}f_t,\\
X_t^{\mathrm{odd}}(L)&:=X_{j_t(L)}(w(L)),\qquad
\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}X^{\mathrm{odd}}(L)=\mathbf1.
\end{aligned}
\tag{RR-C.4}
```

$X^{\mathrm{odd}}(L)$ is a positive rational fixed profile for every legal
$L$; it is a positive odd integer cycle when $L\in\mathcal Z_{u,z}$.
The symbol $\mathbf f$ denotes only a local input vector.

## Imported Foundations

- **Imported proved:** `CRF-R6`–`CRF-R6a` give exactly (RR-C.2)'s legal
  language and unique coprime maximum root. `SDP-R18e`–`SDP-R18g` give
  (RR-C.3), ideal containment, and
  $\rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L))$.
- **Imported proved:** `IA-R1.1`–`IA-R1.3` and `IA-R2.0` give cyclic
  transfer/elimination and integer admissibility. `RR-R1` records the
  explicit odd-phase functional specialization, with a direct proof.
- **Imported proved:** `OAC-R2` and `OAC-R18` give the decoded rung and
  comparable-pair mass laws. Write the rung as the canonical
  $\operatorname{lev}_{4D}(L)$, so the root difference of a contained zero
  pair is four times its rung drop.
- **Imported proved:** `SDP-R18j`'s zero-bridge character calculation gives
  $\gcd(D,\rho(w(0)))=1$. Since $D>1$, every $L\in\mathcal Z_{u,z}$
  is nonzero; the decoded-rung imports therefore apply.
- **Imported proved:** `GES-R2.5`–`GES-R2.6` already give the common-clock
  stochastic recurrence and its multiplier on integral pairs. `RR-R5`
  supplies explicit full-support weights and the real-source extension.

For explicit rung use, $\rho_{\mathrm{mech}}=\rho(w(0))$ and

```math
X_\star(n,u)=\max\{x\in\mathbb Z_{>0}:x\equiv3\pmod4,
\ Dx<\rho_{\mathrm{mech}}\},\qquad
\operatorname{lev}_{4D}(L)=\frac{X_\star(n,u)-X_0^{\mathrm{odd}}(L)}4
\quad(L\in\mathcal Z_{u,z}).
\tag{RR-C.5}
```

The imported decoded-rung law supplies existence of this arithmetic maximum
and a nonnegative integer level on this zero domain. The normalized ideal
mass in the import is $S_+(I(L))=(\rho_{\mathrm{mech}}-\rho(w(L)))/4$.

For the mass and support conclusions below, use the imported positive-cell
normalization and the following family-local quantities:

```math
\begin{gathered}
\omega_t=2^{t+U_t}3^{u-1-t},\qquad
\Lambda_{n,u}=2^n/3^u,\qquad m_{\mathrm{mech}}=\rho(w(0))/D,\\
s_+([zt]_u+(h-1)u)=\omega_t2^{-h}/4
\quad(1\le t<u,\ 1\le h\le L_t),\qquad S_+(F)=\sum_{g\in F}s_+(g),\\
E(\varnothing)=0,\qquad E(I)=S_+(I)-\min_{g\in\operatorname{Min}_\Gamma I}s_+(g)
\quad(I\ne\varnothing),\qquad
\sigma(L)=\#\{t:L_t>0\}.
\tag{RR-C.6}
\end{gathered}
```

Here $\operatorname{Min}_\Gamma I$ denotes the minimal elements in the
semigroup predecessor order. The exposure threshold is $E(I)\ge D$.
The mass dictionary gives
$\rho(w(K))-\rho(w(L))=4S_+(I(L)\setminus I(K))$ whenever $K\le L$.
The [DC work ledger](../../work/DC-work-01.md) records the coordinated
2026-09-18 theory push underlying `RR-R17`–`RR-R22` and the
2026-09-19 coordinated returns underlying `RR-R23`–`RR-R27`, followed by the independently audited landing
refinement `RR-R28`.

## RR-R1. Odd-Transfer Functional And Cyclic Obstruction

**Status: Proved; explicit specialization of the canonical cyclic transfer.**

```math
\begin{gathered}
\det\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}=(-1)^{u-1}D,
\qquad
\operatorname{SNF}(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})
=\operatorname{diag}(1,\ldots,1,D),\\
\operatorname{Lin}_L(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf f)=Df_0,\\
0\longrightarrow\mathbb Z^u
\xrightarrow{\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}}\mathbb Z^u
\xrightarrow{[\operatorname{Lin}_L]_D}\mathbb Z/D\mathbb Z
\longrightarrow0.
\end{gathered}
\tag{RR-R1.1}
```

For $0\le\ell<u$, set
$\operatorname{ArcLen}_{t,\ell}(L)=\sum_{i=0}^{\ell-1}(g_{t+i}(L)+1)$,
with empty sum zero. For every $\mathbf f\in\mathbb R^u$,

```math
\left((\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})^{-1}\mathbf f\right)_t
=\frac1D\sum_{\ell=0}^{u-1}
2^{\operatorname{ArcLen}_{t,\ell}(L)}3^{u-1-\ell}f_{t+\ell}.
\tag{RR-R1.2}
```

**Proof.** The diagonal and cyclic permutations in the determinant contribute
$(-3)^u$ and $(-1)^{u-1}2^n$. Multiplying the transfer equation by
$2^{j_t}3^{u-1-t}$ and summing telescopes to
$2^nf_u-3^uf_0=Df_0$. Thus its integer image lies in the displayed kernel.
The coefficient $3^{u-1}$ is a unit modulo $D$, so the functional is
surjective. Both image and kernel have index $D$; they coincide. The
cokernel is cyclic, giving the Smith form. Iterating the inhomogeneous
recurrence through one circuit starting at $t$ gives (RR-R1.2).

## RR-R2. Legal Dyadic Sources And Exact Denominator

**Status: Proved.**

Define a finite set of integer difference profiles (not a scaling cone):

```math
\begin{aligned}
\operatorname{Desc}(L)&:=\{\mathbf k\in\mathbb Z^{u+1}:k_0=k_u=0,
\ 0\le k_t\le L_t,\ k_{t+1}-k_t\ge-g_t(L)\},\\
\operatorname{DySrc}(\mathbf k)&:=(2^{k_t}-1)_t,\\
\operatorname{Resp}_L(\mathbf k)&:=
(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})^{-1}\operatorname{DySrc}(\mathbf k).
\end{aligned}
\tag{RR-R2.1}
```

For $K=L-\mathbf k$,

```math
\begin{gathered}
\mathbf k\in\operatorname{Desc}(L)
\iff K\in\mathcal L_{u,z},\quad K\le L,\\
j_t(K)=j_t(L)+k_t,\qquad
g_t(K)=g_t(L)+k_{t+1}-k_t,\\
\rho(w(K))-\rho(w(L))=\operatorname{Lin}_L(\operatorname{DySrc}(\mathbf k)),\\
\operatorname{EndRes}_D(K)=\operatorname{EndRes}_D(L)
\iff\operatorname{DySrc}(\mathbf k)\in\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbb Z^u
\iff\operatorname{Resp}_L(\mathbf k)\in\mathbb Z^u.
\end{gathered}
\tag{RR-R2.2}
```

Here $\operatorname{EndRes}_D(L)=[\rho(w(L))]_D$. With vector denominator
defined as the least positive integer clearing every coordinate,

```math
\begin{gathered}
\mathbf k\ne0\Longrightarrow\operatorname{Resp}_L(\mathbf k)\in\mathbb Q_{>0}^u,\\
\operatorname{den}(\operatorname{Resp}_L(\mathbf k))
=\frac D{\gcd(D,\rho(w(K))-\rho(w(L)))},\\
L\in\mathcal Z_{u,z}\Longrightarrow
\operatorname{den}(\operatorname{Resp}_L(\mathbf k))
=\operatorname{Cof}_D(w(K))=\frac D{\gcd(D,\rho(w(K)))}.
\end{gathered}
\tag{RR-R2.3}
```

For prime $D$ the denominator is $1$ or $D$; this says nothing about
nonlinear or legality-sensitive decision complexity.

**Proof.** Substitute $K=L-\mathbf k$ into the legal inequalities and one
positions. Subtraction of the numerator sums gives (RR-R2.2); `RR-R1`
gives the equivalences. Every coefficient in (RR-R1.2) is positive and
$\operatorname{DySrc}(\mathbf k)$ is nonnegative and nonzero when
$\mathbf k\ne0$. Finally, the denominator is the additive order of the
source class in the cyclic cokernel, which under (RR-R1.1) is the order of
the numerator difference modulo $D$. The zero profile has response zero
and denominator one.

## RR-R3. Zero Genealogy And Response Parametrization

**Status: Proved for a supplied zero parent.**

Let $L\in\mathcal Z_{u,z}$ and $\mathbf k\in\operatorname{Desc}(L)$.
Then, with $K=L-\mathbf k$,

```math
\begin{gathered}
K\in\mathcal Z_{u,z}\iff\operatorname{Resp}_L(\mathbf k)\in\mathbb Z^u,\\
\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\operatorname{diag}(2^{\mathbf k})
=\operatorname{diag}(2^{\mathbf k})\mathsf A_{\mathbf g(K)}^{\mathrm{odd}},\\
\operatorname{Resp}_{L,t}(\mathbf k)
=2^{k_t}X_t^{\mathrm{odd}}(K)-X_t^{\mathrm{odd}}(L).
\end{gathered}
\tag{RR-R3.1}
```

On the integral branch,

```math
\begin{gathered}
k_t=\nu_2\bigl(X_t^{\mathrm{odd}}(L)+\operatorname{Resp}_{L,t}(\mathbf k)\bigr),
\qquad
\operatorname{Resp}_{L,t}(\mathbf k)\equiv\mathbf1_{\{k_t>0\}}\pmod2,\\
\operatorname{Resp}_{L,0}(\mathbf k)
=X_0^{\mathrm{odd}}(K)-X_0^{\mathrm{odd}}(L)
=4\bigl(\operatorname{lev}_{4D}(L)-\operatorname{lev}_{4D}(K)\bigr).
\end{gathered}
\tag{RR-R3.2}
```

For a cyclic positive integer vector $\mathbf f$, define $k_t$ by
$2^{k_t}=1+(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf f)_t$
only when the right side is a nonnegative integer power of two. Then

```math
\{K\in\mathcal Z_{u,z}:K<L\}
\longleftrightarrow
\{\mathbf f\in\mathbb Z_{>0}^u:
1+\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf f=2^{\mathbf k},
\ \mathbf k\in\operatorname{Desc}(L)\setminus\{0\}\}.
\tag{RR-R3.3}
```

Here $K<L$ means $K\le L$ and $K\ne L$.

**Proof.** `RR-R2` gives the zero equivalence. To check the integer-cycle
import directly, all rotated fixed coordinates have denominators dividing
the odd integer $D$. Starting with $\rho(w(K))/D\in\mathbb Z$, forward
odd recurrence makes the next coordinate dyadic rational as well, hence
integer. Induction and reduction of the cyclic recurrence modulo two make
every odd-phase coordinate odd; positivity follows from (RR-R1.2).
The gauge identity follows
coordinatewise from $g_t(K)=g_t(L)+k_{t+1}-k_t$. Apply it to the two
rational fixed profiles; uniqueness of the response gives (RR-R3.1).
On the zero branch both profiles are odd integral, so the valuation and
parity formulas follow. The root formula follows by dividing the numerator
difference by $D$ and importing the OAC mass/rung law. The source equation
uniquely determines $\mathbf k$, and invertibility uniquely determines
$\mathbf f$, proving the bijection. Strict positivity requires $K<L$;
for $K=L$ the response is zero.

**Discussion.** The diagonal gauge is a rational conjugacy; it is generally
not unimodular over $\mathbb Z$. Integrality is certified by `RR-R2`, not
by treating the gauge as an integer lattice isomorphism.

## RR-R4. Composition And Removal Of Constant Gauge

**Status: Proved.**

For $J\le K\le L$ in $\mathcal Z_{u,z}$ put
$\mathbf k=L-K$ and $\boldsymbol\ell=K-J$. Then

```math
\begin{aligned}
\operatorname{DySrc}(\mathbf k+\boldsymbol\ell)
&=\operatorname{DySrc}(\mathbf k)
+\operatorname{diag}(2^{\mathbf k})\operatorname{DySrc}(\boldsymbol\ell),\\
\operatorname{Resp}_L(\mathbf k+\boldsymbol\ell)
&=\operatorname{Resp}_L(\mathbf k)
+\operatorname{diag}(2^{\mathbf k})\operatorname{Resp}_K(\boldsymbol\ell),\\
\operatorname{Resp}_{L,0}(L-J)
&=\operatorname{Resp}_{L,0}(L-K)+\operatorname{Resp}_{K,0}(K-J).
\end{aligned}
\tag{RR-R4.1}
```

Temporarily remove canonical normalization and allow a nonnegative integer
profile $\mathbf k$ defining the gap transformation in (RR-R2.2). Then

```math
\begin{gathered}
k_t\equiv c\Longrightarrow
\operatorname{Resp}_L(\mathbf k)=(2^c-1)X^{\mathrm{odd}}(L),\\
2^{-\mathbf k}\bigl(X^{\mathrm{odd}}(L)+\operatorname{Resp}_L(\mathbf k)\bigr)
=X^{\mathrm{odd}}(L)
\iff\mathbf k\text{ is constant}.
\end{gathered}
\tag{RR-R4.2}
```

**Proof.** Expand $2^{k_t+\ell_t}-1$. For the response identity insert and
subtract $\operatorname{diag}(2^{\mathbf k})X^{\mathrm{odd}}(K)$ in
(RR-R3.1). Since $k_0=0$, root responses add. Constant $\mathbf k$ gives
the stated response by applying the transfer to $X^{\mathrm{odd}}(L)$.
Conversely, equality of the raw profiles in their two recurrences and
positivity of the next state force equality of the gap exponents, hence
$k_{t+1}=k_t$. Canonical $k_0=0$ then forces $\mathbf k=0$.

**Discussion.** An atomic response means a cover in the **zero subposet**:
there is no $J$ with $K<J<L$ and $J\in\mathcal Z_{u,z}$. Decomposition
must use legal integral intermediate responses as in (RR-R4.1), not an
arbitrary additive splitting of an integer source. This is a poset category
with the displayed composition; it asserts no Hall-category equivalence.

## RR-R5. Full-Support Stochastic Kernel

**Status: Proved; extends the integral-pair recurrence of `GES-R2`.**

For any legal $L$ and any real cyclic vector $\mathbf k$, extend
$\operatorname{Resp}_L(\mathbf k)$ by the same real inverse formula. Put

```math
\operatorname{Avg}_{L,t}(\mathbf k)
:=1+\frac{\operatorname{Resp}_{L,t}(\mathbf k)}{X_t^{\mathrm{odd}}(L)},
\qquad
\operatorname{Mix}_t(L):=\frac{3X_t^{\mathrm{odd}}(L)}{3X_t^{\mathrm{odd}}(L)+1}.
\tag{RR-R5.1}
```

Then

```math
\begin{gathered}
\operatorname{Avg}_{L,t+1}
=\operatorname{Mix}_t(L)\operatorname{Avg}_{L,t}
+(1-\operatorname{Mix}_t(L))2^{k_t},
\qquad \prod_t\operatorname{Mix}_t(L)=3^u/2^n<1,\\
\operatorname{Avg}_{L,t}(\mathbf k)
=\sum_{\ell=0}^{u-1}\operatorname{Prob}_{t,\ell}(L)2^{k_{t+\ell}},\\
\operatorname{Prob}_{t,\ell}(L)
:=\frac{2^{\operatorname{ArcLen}_{t,\ell}(L)}3^{u-1-\ell}}
{DX_t^{\mathrm{odd}}(L)}>0,
\qquad\sum_{\ell=0}^{u-1}\operatorname{Prob}_{t,\ell}(L)=1.
\end{gathered}
\tag{RR-R5.2}
```

**Proof.** The transfer of
$X^{\mathrm{odd}}(L)+\operatorname{Resp}_L(\mathbf k)$ is $2^{\mathbf k}$.
Divide its recurrence by
$2^{g_t(L)+1}X_{t+1}^{\mathrm{odd}}(L)=3X_t^{\mathrm{odd}}(L)+1$.
Multiplication around the cycle proves the multiplier identity. Apply
(RR-R1.2) to $2^{\mathbf k}$ and to $\mathbf1$ to obtain the probability
formula and normalization. The multiplier below one also proves uniqueness
of the cyclic stochastic solution. Real $\mathbf k$ need not encode a word;
only the real response is asserted in that extension.

## RR-R6. Strict State Reversal And Monotone-Arc Hysteresis

**Bound Result.** **Status: Proved.**

Let $\mathbf k\in\operatorname{Desc}(L)\setminus\{0\}$,
$K=L-\mathbf k$, and $H=\max_t k_t$. Then

```math
\begin{gathered}
1<\operatorname{Avg}_{L,t}(\mathbf k)<2^H\quad(\forall t),\\
2^{k_t}X_t^{\mathrm{odd}}(K)>X_t^{\mathrm{odd}}(L)\quad(\forall t),\\
k_t=0\Longrightarrow X_t^{\mathrm{odd}}(K)>X_t^{\mathrm{odd}}(L),\qquad
k_t=H\Longrightarrow X_t^{\mathrm{odd}}(K)<X_t^{\mathrm{odd}}(L).
\end{gathered}
\tag{RR-R6.1}
```

Define $\operatorname{Lag}_{L,t}=\operatorname{Avg}_{L,t}-2^{k_t}$. Then

```math
\begin{gathered}
\operatorname{sgn}\operatorname{Lag}_{L,t}
=\operatorname{sgn}\bigl(X_t^{\mathrm{odd}}(K)-X_t^{\mathrm{odd}}(L)\bigr),\\
\operatorname{Lag}_{L,t+1}
=\operatorname{Mix}_t(L)\operatorname{Lag}_{L,t}
+2^{k_t}-2^{k_{t+1}}.
\end{gathered}
\tag{RR-R6.2}
```

On a weakly increasing arc of $\mathbf k$ there is at most one sign
transition, oriented $+\to-$; on a weakly decreasing arc there is at most
one, oriented $-\to+$. Sign transitions are counted after deleting zero
entries on the arc. A direct $+\to-$ edge requires $k_{t+1}>k_t$;
a direct $-\to+$ edge requires $k_{t+1}<k_t$. Constant edges preserve
sign, including zero. The cyclic sign sequence has both orientations.

**Proof.** Canonical normalization makes $\min k_t=0<H$. Every probability
in `RR-R5` is positive, so its average lies strictly between the extreme
source values. Use (RR-R3.1), valid also for rational fixed profiles, to
obtain (RR-R6.1). Subtract $2^{k_{t+1}}$ from the stochastic recurrence.
On an increasing arc, a nonpositive lag cannot become positive; a strictly
negative lag remains negative. The decreasing case is the reverse.
The strict signs at global extrema imply both cyclic transition orientations.

**Discussion.** These statements hold for every legal descendant, whether
or not the response is integral. They alone do not test zero membership.
They do not prove a general impossibility theorem for all arguments using
real inequalities together with additional arithmetic information.

## RR-R7. Laminar Proper-Block Factorization

**Status: Proved.**

Let $\mathbf k\in\operatorname{Desc}(L)$, $K=L-\mathbf k$ and
$H=\max k_t$. Let $\operatorname{Comp}_h(\mathbf k)$ be the ordinary
interval components of $\{t\in\{1,\ldots,u-1\}:k_t\ge h\}$.
For $1\le t_-\le t_+<u$, let $B_{L;t_-,t_+}$ be the physical block
from one $t_-$ through the zero gap following one $t_+$. Thus its length
is $j_{t_++1}(L)-j_{t_-}(L)$ and it has $t_+-t_-+1$ ones. Define

```math
\operatorname{Num}_{B_{L;t_-,t_+}}(X)
=\sum_{t=t_-}^{t_+}X^{j_t(L)-j_{t_-}(L)}(X+1)^{t_+-t}.
\tag{RR-R7.1}
```

$X$ is the polynomial indeterminate of the canonical numerator lift
$\operatorname{Num}_{w}(X)=\sum_tX^{j_t}(X+1)^{u-1-t}$.
Then

```math
\begin{aligned}
\operatorname{Num}_{w(K)}(X)-\operatorname{Num}_{w(L)}(X)
={}&(X-1)\sum_{h=1}^H X^{h-1}
\sum_{[t_-,t_+]\in\operatorname{Comp}_h(\mathbf k)}
X^{j_{t_-}(L)}(X+1)^{u-1-t_+}
\operatorname{Num}_{B_{L;t_-,t_+}}(X),\\
\frac{\operatorname{Num}_{w(K)}(X)-\operatorname{Num}_{w(L)}(X)}{X-1}
&\in\mathbb Z_{\ge0}[X].
\end{aligned}
\tag{RR-R7.2}
```

The components across levels are laminar: any two are disjoint or nested.
At $X=2$, write
$\operatorname{Chord}_t(L)=2^{j_t(L)}3^{u-t}X_t^{\mathrm{odd}}(L)$
for $0\le t\le u$, with $X_u^{\mathrm{odd}}=X_0^{\mathrm{odd}}$. Then

```math
\begin{gathered}
\operatorname{Chord}_{t+1}(L)-\operatorname{Chord}_t(L)
=2^{j_t(L)}3^{u-1-t},\\
2^{j_{t_-}(L)}3^{u-1-t_+}\rho(B_{L;t_-,t_+})
=\operatorname{Chord}_{t_++1}(L)-\operatorname{Chord}_{t_-}(L),\\
\rho(w(K))-\rho(w(L))
=\sum_{h=1}^H2^{h-1}
\sum_{[t_-,t_+]\in\operatorname{Comp}_h(\mathbf k)}
\bigl(\operatorname{Chord}_{t_++1}(L)-\operatorname{Chord}_{t_-}(L)\bigr).
\end{gathered}
\tag{RR-R7.3}
```

For a zero pair the left side of the final identity is
$4D(\operatorname{lev}_{4D}(L)-\operatorname{lev}_{4D}(K))$.

**Proof.** Subtract the numerator polynomials, use
$X^{k_t}-1=(X-1)\sum_{h=1}^{k_t}X^{h-1}$, and group consecutive
temporal indices at each level. Nested superlevel sets imply laminarity.
Every block omits the one-bit with temporal index zero, so is proper even
when $t_+=u-1$.
The odd recurrence proves the first chord identity; summing it over a block
gives the second, and evaluating (RR-R7.2) gives the third. `RR-R3` supplies
the rung specialization.

**Discussion.** Global divisibility by $D$ does not imply divisibility of
individual block terms. This factorization adds no localization theorem.

## RR-R8. Canonical Synchronization And Reversed Descendant Order

**Status: Proved.**

For any $L,K\in\mathcal L_{u,z}$ define

```math
\operatorname{ValWalk}_{K\mid L}(t)
:=\sum_{i=0}^{t-1}(g_i(K)-g_i(L))
=j_t(K)-j_t(L)=L_t-K_t.
\tag{RR-R8.1}
```

For a zero pair its summands equal
$\nu_2(3X_i^{\mathrm{odd}}(K)+1)-\nu_2(3X_i^{\mathrm{odd}}(L)+1)$.
For distinct legal bridges,

```math
I(K)\subsetneq I(L)
\iff\operatorname{ValWalk}_{K\mid L}(t)\ge0\ (\forall t)
\iff0\in\operatorname*{arg\,min}_{0\le t\le u}
\operatorname{ValWalk}_{K\mid L}(t).
\tag{RR-R8.2}
```

Fix $L\in\mathcal Z_{u,z}$. Then

```math
\begin{gathered}
\operatorname{IntDesc}(L):=\{\mathbf k\in\operatorname{Desc}(L):
\operatorname{DySrc}(\mathbf k)\in\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbb Z^u\},\\
\operatorname{IntDesc}(L)\longleftrightarrow
\{K\in\mathcal Z_{u,z}:K\le L\},\qquad \mathbf k\longmapsto L-\mathbf k,\\
\mathbf k\le\boldsymbol\ell\iff I(L-\boldsymbol\ell)\subseteq I(L-\mathbf k),\\
\exists K\in\mathcal Z_{u,z},\ K<L
\iff
\operatorname{DySrc}(\operatorname{Desc}(L)\setminus\{0\})
\cap\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbb Z^u\ne\varnothing.
\end{gathered}
\tag{RR-R8.3}
```

**Proof.** Telescope the gap differences and use the one-position formula.
Both endpoint walk values are zero, so nonnegativity is equivalent to zero
being a global minimum. Ideal containment is coordinatewise bridge order.
`RR-R2`–`RR-R3` prove the bijection and intersection criterion; subtraction
from a fixed $L$ reverses order.

For two arbitrary aligned cyclic gap sequences with the same total $z$,
a common rotation at a minimum of their cumulative difference makes that
difference nonnegative. The rotated difference is the old periodic walk
minus its value at the new root. This observation imposes no maximum-walk
legality on either rotated sequence. It therefore does not yield a
comparable canonical pair from two arbitrary zero necklaces.

**Discussion.** Minimum-state synchronization can replace maximum-walk
synchronization only when minimum-root locking is supplied. A sufficient
condition for each positive integer cycle, from `IA-R2.22`, is

```math
x_{\min}>\frac1{3(2^{\mu_{n,u}}-1)},\qquad
\mu_{n,u}=\min_{1\le t<u}
\frac{\lfloor tn/u\rfloor+1-t\log_2 3}{t}.
\tag{RR-R8.4}
```

This conditional import does not assert that every zero in the common
domain meets the threshold.

## RR-R9. Modular Solvability And Exact Dyadic Information

**Bound Result.** **Status: Proved for every fixed legal parent $L$.**

Let $\mathbf k,\mathbf k'\in\operatorname{Desc}(L)$, $K=L-\mathbf k$,
$m\ge1$, and $b\ge0$ be integers. For
$\mathbb Z_{(2)}:=\{v/w:v,w\in\mathbb Z,\ w\text{ odd}\}$, extend
$[v/w]_{2^b}:=[vw^{-1}]_{2^b}$ coordinatewise; reduction modulo $1$
is zero. Then

```math
\begin{aligned}
&\exists\mathbf y\in\mathbb Z^u:\quad
\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf y
\equiv\operatorname{DySrc}(\mathbf k)\pmod m\\
&\hspace{12mm}\iff
\gcd(D,m)\mid\operatorname{Lin}_L(\operatorname{DySrc}(\mathbf k))
\iff\gcd(D,m)\mid\rho(w(K))-\rho(w(L)).
\end{aligned}
\tag{RR-R9.1}
```

In particular, coprime moduli impose no solvability condition. For prime
$D$, (RR-R9.1) is automatic when $D\nmid m$ and is exactly relative
neutrality when $D\mid m$. Independently of response integrality,

```math
\begin{gathered}
\operatorname{Resp}_L(\mathbf k)\in\mathbb Z_{(2)}^u,\qquad
\nu_2\!\left(X_t^{\mathrm{odd}}(L)
+\operatorname{Resp}_{L,t}(\mathbf k)\right)=k_t,\\
\operatorname{Resp}_{L,t}(\mathbf k)
\equiv\mathbf1_{\{k_t>0\}}\pmod2,\\
\left[\operatorname{Resp}_L(\mathbf k)\right]_{2^b}
=\left[\operatorname{Resp}_L(\mathbf k')\right]_{2^b}
\iff
\min(k_t,b)=\min(k_t',b)\quad(\forall t).
\end{gathered}
\tag{RR-R9.2}
```

Thus the exact full-domain reconstruction threshold is

```math
\begin{gathered}
\mathbf k\longmapsto[\operatorname{Resp}_L(\mathbf k)]_{2^b}
\text{ is injective on }\operatorname{Desc}(L)
\iff b\ge\operatorname{ht}(L),\\
b<\operatorname{ht}(L)\Longrightarrow
L,\ \min(L,b)\in\operatorname{Desc}(L),\quad
L\ne\min(L,b),\quad
[\operatorname{Resp}_L(L)]_{2^b}
=[\operatorname{Resp}_L(\min(L,b))]_{2^b}.
\end{gathered}
\tag{RR-R9.3}
```

For any attained truncated profile $\mathbf h=(\min(k_t,b))_t$, define
its child class by

```math
\begin{aligned}
\operatorname{Child}_{L,b}(\mathbf h)
&:=\{K\in\mathcal L_{u,z}:K\le L,\
\min(L_t-K_t,b)=h_t\ (\forall t)\}\\
&=\{K\in\mathcal L_{u,z}:K\le L,\
K_t=L_t-h_t\ (h_t<b),\
K_t\le L_t-b\ (h_t=b)\}\\
&=[K^-,K^+]_{\mathcal L_{u,z}},\qquad
K^-:=\min\operatorname{Child}_{L,b}(\mathbf h),\quad
K^+:=\max\operatorname{Child}_{L,b}(\mathbf h).
\end{aligned}
\tag{RR-R9.4}
```

The extrema and interval order are coordinatewise. Hence every response
precision transcript is a legal ideal interval specified by cell-membership
constraints. At $b=0$ it is $[0,L]$; if $L=0$, that singleton is already
reconstructed at $b=0$.

**Proof.** The Smith form in `RR-R1` gives index $\gcd(D,m)$ for the
image of $\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}$ on
$(\mathbb Z/m\mathbb Z)^u$. The functional
$[\operatorname{Lin}_L]_{\gcd(D,m)}$ is onto because its coefficient
$3^{u-1}$ is a unit. Its kernel contains the image by (RR-R1.1) and
has the same index, proving (RR-R9.1).

All response denominators divide odd $D$. Every odd-phase rational fixed
state has an odd numerator over $D$: the first one contributes $3^{u-1}$
and all later one positions contribute even terms. The gauge
calculation of `RR-R3`, which does not require integer fixed states, gives
$X_t^{\mathrm{odd}}(L)+\operatorname{Resp}_{L,t}(\mathbf k)
=2^{k_t}X_t^{\mathrm{odd}}(K)$. This proves the valuation identity.
Reduction of the response equation modulo two gives the parity formula,
since the transfer reduces to the identity. Its determinant is a unit
modulo $2^b$, so two response residues agree exactly when their dyadic
sources do. For nonnegative integers $k<k'$, the difference
$2^{k'}-2^k$ has valuation $k$; this proves the last equivalence in
(RR-R9.2), including $b=0$.

If $b\ge\operatorname{ht}(L)$, truncation retains every permitted height.
If $b<\operatorname{ht}(L)$, the children $0$ and $(L-b)_+$ are distinct
and legal: because $a_t\ge0$,
$(L_{t+1}-b)_+\le(L_t-b)_++a_t$. They give the two displayed
indistinguishable sources. Finally, the constraints in (RR-R9.4) follow
coordinatewise from truncation. Legal bridges are closed under both
coordinatewise minimum and maximum. The nonempty finite constrained set
therefore attains simultaneous minimum and maximum bridges; every legal
bridge between them satisfies the same coordinate constraints. The ideal
formula (RR-C.3) turns these into required and forbidden cells.

**Discussion.** Response congruence solvability and the displayed parity
identities do not test integrality when the modulus is coprime to $D$.
The precision threshold concerns reconstruction of the whole descendant
domain for a fixed known parent, not the complexity of deciding neutrality.
Arithmetic inequalities on a response class can still reject it, as below.

## RR-R10. Exact Response Boxes And Unique-Candidate Test

**Bound Result.** **Status: Proved for every fixed legal parent $L$.**

For legal $K^-\le K^+\le L$, use the local vectors

```math
\begin{gathered}
\mathbf f^-:=\operatorname{Resp}_L(L-K^+),\qquad
\mathbf f^+:=\operatorname{Resp}_L(L-K^-),\\
f_t^-\le\operatorname{Resp}_{L,t}(L-K)\le f_t^+
\quad(K\in[K^-,K^+]_{\mathcal L_{u,z}},\ 0\le t<u).
\end{gathered}
\tag{RR-R10.1}
```

Both coordinatewise extrema are attained. Suppose this nonempty interval
has common response residue $\mathbf f^{[b]}\in\{0,\ldots,2^b-1\}^u$
at some integer precision $b\ge0$. Such intervals include every class
in (RR-R9.4); at $b=0$ every legal interval qualifies. Define locally

```math
\begin{gathered}
\operatorname{BoxInt}_t
:=[f_t^-,f_t^+]\cap(f_t^{[b]}+2^b\mathbb Z),\\
|\operatorname{BoxInt}_t|
=\max\!\left\{0,
\left\lfloor\frac{f_t^+-f_t^{[b]}}{2^b}\right\rfloor
-\left\lceil\frac{f_t^--f_t^{[b]}}{2^b}\right\rceil+1\right\},\\
f_t^+-f_t^-<2^b\Longrightarrow |\operatorname{BoxInt}_t|\le1,\\
\exists t:\operatorname{BoxInt}_t=\varnothing
\Longrightarrow
\nexists K\in[K^-,K^+]_{\mathcal L_{u,z}}:
\operatorname{EndRes}_D(K)=\operatorname{EndRes}_D(L).
\end{gathered}
\tag{RR-R10.2}
```

If every $\operatorname{BoxInt}_t=\{f_t^*\}$, there is at most one
relative-neutral child in the interval. Its exact existence criterion is

```math
\begin{aligned}
&\exists K\in[K^-,K^+]_{\mathcal L_{u,z}}:
\operatorname{EndRes}_D(K)=\operatorname{EndRes}_D(L)\\
&\iff\exists\mathbf k^*\in\operatorname{Desc}(L):
\quad\mathbf1+\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf f^*
=2^{\mathbf k^*},\qquad
K^-\le L-\mathbf k^*\le K^+.
\end{aligned}
\tag{RR-R10.3}
```

The componentwise powers are $2^{k_t^*}$ with integer exponents
$k_t^*\ge0$; the terminal exponent repeats $k_0^*=0$. For a proper child
$K<L$, add $\mathbf k^*\ne0$ to (RR-R10.3).

**Proof.** Subtract the child inequalities from $L$ and apply the increasing
map $\mathbf k\mapsto2^{\mathbf k}-\mathbf1$, followed by the strictly
positive Green inverse (RR-R1.2). This proves (RR-R10.1), with equality
at the two supplied endpoints. An integral response in the interval must
lie in every displayed coordinate progression, proving the count,
width bound and empty-coordinate implication. If all coordinate sets are
singletons, any integral response must be $\mathbf f^*$. Its transfer
equation uniquely determines the dyadic source and its nonnegative integer
exponents whenever they exist. Conversely, a legal exponent profile passing
the displayed interval test gives
$\operatorname{Resp}_L(\mathbf k^*)=\mathbf f^*$ by invertibility,
and hence relative neutrality by `RR-R2`. The response-source map is
injective, giving uniqueness of that child. Excluding the zero source
removes precisely the parent $K=L$.

**Discussion.** A unique possible integral response need not reconstruct
the hidden legal child: the same transcript can contain several children
with nonintegral responses. Failure of its unique-candidate test rejects
that entire interval. Nonempty coordinate sets of larger size alone do not
settle the correlated lattice/source intersection. These are relative-fiber
criteria; they become absolute-zero descendant criteria only when the
parent is supplied in $\mathcal Z_{u,z}$.

## RR-R11. Positive Cell Masses For Every Response Coordinate

**Status: Proved for every fixed legal parent $L$.**

For $1\le\ell<u$ and $1\le h\le L_\ell$, denote the cell in
(RR-C.3) by $g(\ell,h)$. Define the local positive integer weights and
their additive masses by

```math
\begin{gathered}
\operatorname{Wt}_{L,t}^{\mathrm{resp}}(g(\ell,h))
:=\left(D(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})^{-1}\right)_{t,\ell}
2^{L_\ell-h}\in\mathbb Z_{>0},\qquad 0\le t<u,\\
\operatorname{Mass}_{L,t}^{\mathrm{resp}}(F)
:=\sum_{g\in F}\operatorname{Wt}_{L,t}^{\mathrm{resp}}(g),
\qquad F\subseteq I(L).
\end{gathered}
\tag{RR-R11.1}
```

For every legal $K\le L$, let $\mathbf k=L-K$ and
$F=I(L)\setminus I(K)$. Then

```math
\begin{gathered}
2^{k_\ell}-1=\sum_{h=K_\ell+1}^{L_\ell}2^{L_\ell-h},\qquad
D\operatorname{Resp}_{L,t}(\mathbf k)
=\operatorname{Mass}_{L,t}^{\mathrm{resp}}(F),\\
\operatorname{Wt}_{L,0}^{\mathrm{resp}}(g(\ell,h))
=2^{\ell+U_\ell-h}3^{u-1-\ell}
=4s_+(g(\ell,h)),\qquad
\operatorname{Mass}_{L,0}^{\mathrm{resp}}(F)=4S_+(F).
\end{gathered}
\tag{RR-R11.2}
```

The coordinate presentations satisfy the exact prefix transport

```math
\begin{gathered}
2^{j_t(L)}\operatorname{Mass}_{L,t}^{\mathrm{resp}}(F)
=3^t\operatorname{Mass}_{L,0}^{\mathrm{resp}}(F)
+D\sum_{\ell=0}^{t-1}
2^{j_\ell(L)}3^{t-1-\ell}(2^{k_\ell}-1),\\
\operatorname{Resp}_L(\mathbf k)\in\mathbb Z^u
\iff D\mid\operatorname{Mass}_{L,t}^{\mathrm{resp}}(F)
\iff D\mid S_+(F)
\iff\operatorname{EndRes}_D(K)=\operatorname{EndRes}_D(L)
\quad(0\le t<u).
\end{gathered}
\tag{RR-R11.3}
```

On any child interval with common precision-$b$ response residue
$\mathbf f^{[b]}$ as in `RR-R10`, put
$F^-:=I(L)\setminus I(K^+)$ and
$F^+:=I(L)\setminus I(K^-)$. Its coordinate rejection is exactly

```math
\operatorname{BoxInt}_t=\varnothing
\iff
\bigl[\operatorname{Mass}_{L,t}^{\mathrm{resp}}(F^-),
\operatorname{Mass}_{L,t}^{\mathrm{resp}}(F^+)\bigr]
\cap\bigl(Df_t^{[b]}+D2^b\mathbb Z\bigr)=\varnothing.
\tag{RR-R11.4}
```

**Proof.** The Green formula (RR-R1.2) gives strictly positive integer
entries after multiplication by $D$. Sum the geometric series over the
removed cells of each column, then apply the inverse linearly; this proves
the response mass identity. At response coordinate zero the Green
coefficient is $2^{j_\ell(L)}3^{u-1-\ell}$, and
$j_\ell(L)+L_\ell=\ell+U_\ell$ gives the displayed cell weight.
It equals four times the standard normalized cell mass, equivalently the
cell increment in $\rho_{\mathrm{mech}}-\rho=4S_+$.

Iterating the response transfer from temporal zero to $t$ gives the first
line of (RR-R11.3), including its empty sum at $t=0$. Reduction modulo
$D$ multiplies the root mass by the unit $3^t2^{-j_t(L)}$, so every
coordinate carries the same divisibility condition. Combine the root
identity with `RR-R2` and oddness of $D$ to obtain the equivalences.
Finally multiply the coordinate interval and progression in (RR-R10.2)
by positive $D$ and use (RR-R11.2), proving (RR-R11.4).

**Discussion.** The response boxes are positive weighted interval-mass
tests on legal filters in the fixed parent's ideal, with $u$ coordinate
presentations. Their different real bounds can yield different certificates;
their exact pointwise modulo-$D$ obstruction is the same. No independence
of those obstruction classes or general computational lower bound follows.

## RR-R12. Counterexample To Coarse Root-Box Dominance

**Status: Proved counterexample; the implication from a nonempty root box
to nonempty boxes at all coordinates is false.**

Use the exact legal parent, precision, and full transcript class

```math
\begin{gathered}
(n,u,z,D)=(13,8,5,1631),\qquad b=1,\\
L=(0,0,0,0,0,1,1,2,0),\qquad
\mathbf h=(0,0,0,0,0,1,1,1,0),\\
\operatorname{Child}_{L,1}(\mathbf h)=\{K^-,K^+\},\qquad
K^-=(0,0,0,0,0,0,0,0,0),\qquad
K^+=(0,0,0,0,0,0,0,1,0).
\end{gathered}
\tag{RR-R12.1}
```

The four cells of $I(L)$ and their temporal-zero response weights are

```math
\begin{array}{c|rrrr}
(\ell,h)&(5,1)&(6,1)&(7,1)&(7,2)\\
g(\ell,h)&1&6&3&11\\
\operatorname{Wt}_{L,0}^{\mathrm{resp}}&1152&768&1024&512
\end{array}
\qquad I(K^-)=\varnothing,\quad I(K^+)=\{3\}.
\tag{RR-R12.2}
```

Writing locally $N_t(K):=D\operatorname{Resp}_{L,t}(L-K)$ gives

```math
\begin{gathered}
N_0(K^-)=3456,\qquad N_0(K^+)=2432,\qquad
N_1(K)=\tfrac32N_0(K),\\
f_0^{[1]}=f_1^{[1]}=0,\qquad
\operatorname{BoxInt}_0
=\left[\frac{2432}{1631},\frac{3456}{1631}\right]\cap2\mathbb Z
=\{2\},\\
\operatorname{BoxInt}_1
=\left[\frac{3648}{1631},\frac{5184}{1631}\right]\cap2\mathbb Z
=\varnothing.
\end{gathered}
\tag{RR-R12.3}
```

Thus coordinate one rejects a two-child transcript while the declared
coarse root-coordinate box does not. A stronger scalar mass-lattice test
already rejects the same class:

```math
\begin{gathered}
\{N_0(K):K\in\operatorname{Child}_{L,1}(\mathbf h)\}
=[2432,3456]\cap(2432+1024\mathbb Z),\\
[2432,3456]\cap(2432+1024\mathbb Z)\cap1631\mathbb Z
=\varnothing.
\end{gathered}
\tag{RR-R12.4}
```

**Proof.** Substitution into the legal inequalities verifies all three
bridges. In the transcript, coordinates with $h_t=0$ fix $K_t=L_t=0$.
At $t=5,6$, saturation and $L_t=1$ force $K_t=0$; at $t=7$ they
permit exactly $K_7=0,1$. Both choices are legal, proving (RR-R12.1).
Apply (RR-C.3) and the root-weight formula (RR-R11.2) to obtain the four
displayed cells and weights. Their sum is $3456$; omitting the weight
$1024$ of the sole cell in $K^+$ gives $2432$.

Here $g_0(L)=0$ and $k_0=0$, so the response equation at temporal zero
is $2N_1=3N_0$. Both root numerators and both resulting coordinate-one
numerators are even, and $D$ is odd, so their residues modulo two vanish.
The displayed intervals contain respectively the even integer $2$ and no
even integer: $2432<2D<3456<4D$, whereas
$2D<3648<5184<4D$. `RR-R10` now gives the rejection. Finally the only
varying cell has root weight $1024$, proving the exact two-point scalar
lattice. Its two values are not divisible by $1631$, proving (RR-R12.4).

**Discussion.** This is extra power over the specified coarse root-box
predicate, not over all scalar congruence or mass-lattice tests. The latter
already retains the decisive cell increment in this example. The
counterexample concerns relative neutrality for a known legal parent and
does not single out the absolute zero fiber.

## RR-R13. Clipped-Height Erosion And Shallow Checksum

**Status: Proved.** All operators in this section are family-local. For
$L\in\mathcal L_{u,z}$ and $h\in\mathbb Z_{\ge0}$ define

```math
\begin{aligned}
\operatorname{Erode}_h(L)_t&:=(L_t-h)_+,\\
\omega_t&:=2^{t+U_t}3^{u-1-t},\\
\operatorname{Chk}^{\mathrm{er}}_h(L)
&:=\sum_{t:L_t<h}\omega_t2^{-L_t}(2^h-2^{L_t}).
\end{aligned}
\tag{RR-R13.1}
```

All sums have $0\le t<u$, not an additional terminal copy of $t=0$.
Then

```math
\begin{gathered}
\operatorname{Erode}_h(L)\in\mathcal L_{u,z},\qquad
0\le\operatorname{Erode}_h(L)\le L,\\
\rho(\operatorname{Erode}_h(L))
=2^h\rho(L)-\operatorname{Chk}^{\mathrm{er}}_h(L),\\
\operatorname{Chk}^{\mathrm{er}}_0(L)=0,\qquad
\operatorname{Chk}^{\mathrm{er}}_{h+1}(L)
=2\operatorname{Chk}^{\mathrm{er}}_h(L)
+\sum_{t:L_t\le h}\omega_t.
\end{gathered}
\tag{RR-R13.2}
```

The checksum depends only on the indices and values of heights below $h$.
Its relative-neutrality and zero-parent specializations are

```math
\begin{gathered}
\operatorname{EndRes}_D(\operatorname{Erode}_h(L))
=\operatorname{EndRes}_D(L)
\iff
\operatorname{Chk}^{\mathrm{er}}_h(L)
\equiv(2^h-1)\rho(L)\pmod D,\\
L\in\mathcal Z_{u,z}\Longrightarrow
\left(\operatorname{Erode}_h(L)\in\mathcal Z_{u,z}
\iff D\mid\operatorname{Chk}^{\mathrm{er}}_h(L)\right).
\end{gathered}
\tag{RR-R13.3}
```

For $h=1$,

```math
\begin{gathered}
\operatorname{Chk}^{\mathrm{er}}_1(L)
=\sum_{t:L_t=0}\omega_t,\\
L\in\mathcal Z_{u,z},\quad \{t:L_t=0\}=\{0,1\},\quad D>5
\Longrightarrow
\operatorname{EndRes}_D(\operatorname{Erode}_1(L))\ne0.
\end{gathered}
\tag{RR-R13.4}
```

**Proof.**

1. For $a_t\in\{0,1\}$, the monotone map $s\mapsto(s-h)_+$ satisfies
   $(L_{t+1}-h)_+\le(L_t-h)_++a_t$. Endpoints stay zero.
2. A column with $L_t\ge h$ contributes $2^h\omega_t2^{-L_t}$ to the
   child numerator. A column with $L_t<h$ contributes $\omega_t$;
   its difference from that scaled contribution is the summand in
   (RR-R13.1). This proves the numerator identity. For $L_t<h$,
   subtracting twice its level-$h$ checksum from its level-$(h+1)$
   checksum leaves $\omega_t$. The newly entering columns $L_t=h$
   also contribute $\omega_t$, proving the recurrence.
3. Reduce the numerator identity modulo $D$. If the contacts are exactly
   $0,1$, then $\operatorname{Chk}^{\mathrm{er}}_1=3^{u-1}+2\cdot3^{u-2}
   =5\cdot3^{u-2}$. Since $\gcd(D,3)=1$, its divisibility by $D$ is
   equivalent to $D\mid5$.

**Discussion.** A nonempty proper erosion requires
$1\le h<\operatorname{ht}(L)$. For $h\ge\operatorname{ht}(L)$ the
child is mechanical, whose numerator is a unit modulo $D$ by the imported
`SDP-R18j`. A zero parent therefore cannot make that checksum vanish.
Neither the recurrence nor positivity forces a vanishing checksum.
The contact-only zero checksum test does not apply to nonzero parent phases.

## RR-R14. Temporal Edge Divisors And Support–Depth Bounds

**Bound Result.** **Status: Proved; the edge-divisor clauses re-express
`OAC-R3` and `RWZ-R6` in the relative-height coordinates of `RR-R2`.**

Let $0<K<L$ be legal, $\mathbf k=L-K$, $F=I(L)\setminus I(K)$,
$H=\max_t k_t\ge1$, and let $t_{\mathrm{first}}(F)$ and
$t_{\mathrm{last}}(F)$ be the first and last indices where $k_t>0$.
Then

```math
\begin{gathered}
4S_+(F)=\sum_{t:k_t>0}2^{j_t(L)}3^{u-1-t}(2^{k_t}-1),\\
\nu_2(S_+(F))=j_{t_{\mathrm{first}}(F)}(L)-2,\qquad
3^{u-1-t_{\mathrm{last}}(F)}\mid S_+(F),\\
k_{t_{\mathrm{last}}(F)}\text{ odd}
\Longrightarrow
\nu_3(S_+(F))=u-1-t_{\mathrm{last}}(F).
\end{gathered}
\tag{RR-R14.1}
```

If $S_+(F)=mD$, $m\in\mathbb Z_{>0}$, then

```math
\begin{gathered}
\nu_2(m)=j_{t_{\mathrm{first}}(F)}(L)-2,\qquad
2^{j_{t_{\mathrm{first}}(F)}(L)-2}
3^{u-1-t_{\mathrm{last}}(F)}\mid m,\\
1\le m\le\left\lfloor\frac{E(I(L))}{D}\right\rfloor,
\qquad
4m<(2^H-1)X_0^{\mathrm{odd}}(L),\\
2^{j_{t_{\mathrm{first}}(F)}(L)}3^{u-1-t_{\mathrm{last}}(F)}
<(2^H-1)X_0^{\mathrm{odd}}(L).
\end{gathered}
\tag{RR-R14.2}
```

These statements do not require the parent phase to be zero. In particular,
for nonempty $L$, put $j_*:=\min\{j_t(L):L_t>0\}$. Then

```math
\left\lfloor\frac{E(I(L))}{D}\right\rfloor<2^{j_*-2}
\Longrightarrow
\nexists\,K:\ 0<K<L,\quad
\operatorname{EndRes}_D(K)=\operatorname{EndRes}_D(L).
\tag{RR-R14.3}
```

**Proof.** The first equation is `RR-R2.2` and the mass identity.
The strictly increasing $j_t(L)$ give a unique smallest binary valuation
at the first changed column; its factor $2^{k_t}-1$ is odd. Every term
contains the last-column power of three. If that last $k_t$ is odd, its
remaining factor is nonzero modulo three and all earlier terms vanish
modulo three. This proves (RR-R14.1), equivalently the imported edge laws.
Legality gives $L_1=0$ and $j_t(L)\ge t$, so the binary exponent is
nonnegative. Coprimality of $D$ with six transfers the divisors to $m$.
The proper-removal definition of $E$ gives its upper bound.
Since $k_0=0<H$ and every numerator coefficient is positive,

```math
4mD< (2^H-1)\sum_t2^{j_t(L)}3^{u-1-t}
=(2^H-1)D X_0^{\mathrm{odd}}(L).
```

Divide by $D>0$ and combine with the divisor lower bound. For (RR-R14.3),
every first changed column has $j_t\ge j_*$, contradicting the upper
bound on $m$.

**Discussion.** For a supplied exposed full-zero parent, (RR-R14.3) would
exclude all proper zero descendants. Proving that no such parent exists
would then be required to establish MCC; the certificate itself is not
that exclusion. The first/last valuation data are not independent new
full-$D$ congruences.

## RR-R15. Forced Integer Response And Quantized Closing

**Bound Result.** **Status: Proved conditional on a full-zero parent and
survival of the explicitly stated finite recurrence.**

Let $L\in\mathcal Z_{u,z}$ and write $x_t=X_t^{\mathrm{odd}}(L)$,
$x_u=x_0$. Choose
$1\le m\le\lfloor E(I(L))/D\rfloor$. The finite response variables
$f_0,\ldots,f_u$ below are not initially assumed cyclic. Set

```math
\begin{gathered}
f_0=4m,\qquad
k_t=\nu_2(x_t+f_t),\qquad
f_{t+1}=\frac{3f_t+2^{k_t}-1}{2^{g_t(L)+1}}\quad(0\le t<u).
\end{gathered}
\tag{RR-R15.1}
```

Reject when $k_t>L_t$ or $f_{t+1}\notin\mathbb Z$; after the last
step put $k_u=\nu_2(x_0+f_u)$ and require $k_u=0$.
For a surviving trajectory,

```math
\begin{gathered}
f_t\in\mathbb Z_{>0},\qquad
k_0=k_u=0,\qquad 0\le k_t\le L_t,\\
g_t(L)-k_t+k_{t+1}\ge0,\qquad K:=L-\mathbf k\in\mathcal L_{u,z},\\
M:=S_+(I(L)\setminus I(K)),\qquad
M-mD=2^{n-2}(f_u-f_0).
\end{gathered}
\tag{RR-R15.2}
```

Here $M$ is a local mass scalar, not the neutral multiplier. If real
numbers $a\le b$ satisfy

```math
M,mD\in[a,b],\qquad b-a<2^{n-2},
```

then

```math
f_u=f_0,\qquad M=mD>0,\qquad
0<K<L,\qquad K\in\mathcal Z_{u,z}.
\tag{RR-R15.3}
```

In particular $S_+(I(L))<2^{n-2}$ is a sufficient corridor bound.
If the surviving child is independently known nonempty, the sharper bound
$E(I(L))<2^{n-2}$ suffices. Every proper neutral child is recovered by
(RR-R15.1) at its multiplier $m$; a surviving closing candidate therefore
has no independent branching choice of $\mathbf k$.

**Proof.**

1. Positive odd $x_t$ and positive integer $f_t$ make $k_t$ defined and
   nonnegative. The recurrence keeps $f_{t+1}>0$ when integral, and
   $x_0+4m$ is odd, hence $k_0=0$. Put $y_t=(x_t+f_t)/2^{k_t}$,
   including $t=u$; every $y_t$ is positive odd integral. Adding the
   parent and response recurrences gives
   $2^{g_t(L)+1+k_{t+1}}y_{t+1}=2^{k_t}(3y_t+1)$.
   Taking binary valuations yields
   $g_t(L)+1-k_t+k_{t+1}=\nu_2(3y_t+1)\ge1$.
   Thus the terminal anchor completes the legal bridge.
2. Multiply each response equation by $2^{j_t(L)}3^{u-1-t}$ and sum.
   Internal terms telescope without a cyclicity assumption:
   $2^n f_u-3^u f_0=4M$. Subtract $Df_0=4mD$ to obtain
   (RR-R15.2). This is an identity for any finite response sequence with
   the stated source; integrality is what quantizes its right side.
3. The corridor gives $|M-mD|<2^{n-2}$, forcing $f_u=f_0$ and
   $M=mD$. Hence $K\ne L$ and $\rho(K)=\rho(L)+4mD$ is divisible
   by $D$. The mechanical child is nonzero in phase by `SDP-R18j`, so
   $K\ne0$. For the first sufficient bound both masses lie in
   $[0,S_+(I(L))]$. For the second they lie in $[0,E(I(L))]$.
   Finally `RR-R3.2` supplies the forced valuations of any actual neutral
   child and its root response $4m$, proving recovery by the recurrence.

**Discussion.** Neither existence of a surviving multiplier nor the
terminal-anchor condition follows from exposure or a first crossing.
The interval hypothesis must be established independently of the desired
endpoint equality. Integral pair responses at nonzero parent phases do not
supply the positive integer states assumed in (RR-R15.1).

## RR-R16. Signed Exposed Zero Without A Neutral Descendant

**Status: Proved by an explicit algebraic counterexample. This section
alone overrides the common sign assumption with $D=-139$.**

Keep the same semigroup, legal-profile and positive cell-mass formulas at

```math
\begin{gathered}
(n,u,z)=(11,7,4),\quad D=-139,\quad
L=(0,0,1,1,1,1,2,0),\\
w(L)=11110111000,\quad
\rho(L)=2363=D(-17),\quad \rho(w(0))=3767,\\
I(L)=\{1,2,3,5,6,10\},\qquad
\bigl(s_+(g)\bigr)_{g\text{ in increasing order}}
=(81,72,64,54,48,32),\\
S_+(I(L))=351,\qquad E(I(L))=351-64=287>|D|,\\
\nexists\,K:\ 0<K<L,\quad
S_+(I(L)\setminus I(K))\equiv0\pmod{|D|}.
\end{gathered}
\tag{RR-R16.1}
```

Thus the implication “exposed full zero has a proper neutral child” is
false if its positive sign hypothesis is replaced by $D\ne0$ and exposure
is defined using $|D|$.

**Proof.** The displayed profile gives odd positions
$(0,1,2,3,5,6,7)$ and numerator
$729+486+324+216+288+192+128=2363$; also $3767-4\cdot351=2363$.
The ideal has two independent components: $1\prec5$, and
$2\prec6\prec10$ with $3\prec10$. Their complete upper-filter mass
sets are respectively

```math
\{0,54,135\},\qquad \{0,32,80,96,144,152,216\}.
\tag{RR-R16.2}
```

All filter masses are sums of one entry from each set. The only possible
positive multiples of $139$ below $351$ are $139,278$, and neither sum
occurs. Retaining only $\{3\}$ is legal and removes mass $287$, proving
exposure. This is a finite symbolic component factorization, not an
inference from a sampled search.

**Discussion.** The semigroup gap poset is independent of $\operatorname{sgn}D$.
The signed cyclic inverse instead has sign $1/D$; a nonzero nonnegative
source produces a negative response here. This example does not contradict
positive MCC or exclude all possible sign-sensitive completion arguments.

## RR-R17. Support And Exposure Obstruct Global Mass Corridors

**Bound Result.** **Status: Proved.** Let $L\in\mathcal L_{u,z}$,
$I=I(L)$, and $E(I)\ge D$. For every real $c>0$,

```math
E(I)>c3^u
\Longrightarrow
\frac{E(I)}{2^{n-2}}>\frac{4c}{1+c}.
\tag{RR-R17.1}
```

In particular,

```math
\begin{gathered}
\sigma(L)\ge2\Longrightarrow
\frac{E(I)}{2^{n-2}}>
\frac{4(\sigma(L)-1)}{\sigma(L)+47},\\
\sigma(L)\ge17\Longrightarrow S_+(I)>E(I)>2^{n-2},\\
\sigma(L)\ge49\Longrightarrow S_+(I)>E(I)>2^{n-1},\\
\sigma(L)\ge1867\Longrightarrow
\frac{E(I)}{2^{n-2}}>\frac{1244}{319}.
\tag{RR-R17.2}
\end{gathered}
```

The last hypothesis is supplied by `SDP-R18l.2` for a hypothetical
nontrivial positive cycle in the stated coprime domain. Exposure remains
an explicit hypothesis.

**Bound Result.** The exact origin-interval isolation test also fails at
the following support thresholds. For every integer
$1\le m\le\lfloor E(I)/D\rfloor$,

```math
\begin{aligned}
\sigma(L)\ge33&\Longrightarrow
\#\bigl([0,E(I)]\cap(mD+2^{n-2}\mathbb Z)\bigr)\ge2,\\
\sigma(L)\ge97&\Longrightarrow
\#\bigl([0,E(I)]\cap(mD+2^{n-1}\mathbb Z)\bigr)\ge2.
\end{aligned}
\tag{RR-R17.3}
```

Both conclusions hold with $E(I)$ replaced by $S_+(I)$ as the interval
endpoint. They assert multiplicity of lattice points, not attained legal
filter masses.

**Proof.**

1. Write $\Lambda=\Lambda_{n,u}>1$. Then
   $D=(\Lambda-1)3^u$ and $2^{n-2}=\Lambda3^u/4$. If
   $\Lambda\le1+c$, the strict mass bound gives
   $E(I)/2^{n-2}>4c/\Lambda\ge4c/(1+c)$. If
   $\Lambda>1+c$, exposure gives
   $E(I)/2^{n-2}\ge4(\Lambda-1)/\Lambda>4c/(1+c)$.
2. `TRA-S125.1`, on every legal profile with $\sigma\ge2$, states
   $E(I)/D>(\sigma-1)/(48(\Lambda-1))$. Equivalently,
   $E(I)>(\sigma-1)3^u/48$. Apply (RR-R17.1) with
   $c=(\sigma-1)/48$. Substitution of $17$, $49$, and $1867$
   gives the stated constants. Exposure makes $I$ nonempty, so its
   positive least minimal-cell mass gives $S_+(I)>E(I)$.
3. An interval $[0,E(I)]$ containing $mD$ isolates it at spacing $q>0$
   only if $mD<q$ and $E(I)<mD+q<2q$; otherwise a neighboring
   lattice point is also in the interval. For $q=2^{n-2}$, the first
   inequality and $m\ge1$ give $D<2^{n-2}$, hence $\Lambda<4/3$.
   Isolation would then give $E(I)<2q<(2/3)3^u$, contrary to
   $E(I)>(\sigma-1)3^u/48$ when $\sigma\ge33$.
   For $q=2^{n-1}$ the same argument gives $\Lambda<2$ and
   $E(I)<2q<2\cdot3^u$, contrary to $\sigma\ge97$.
   The larger interval $[0,S_+(I)]$ retains both lattice points.

**Discussion.** These bounds exclude the sufficient global conditions
$S_+(I)<2^{n-2}$ and $E(I)<2^{n-2}$ on the first support range, and
their $2^{n-1}$ analogues on the second. They do not exclude a translated
narrow interval or a zero parent. The exact nonisolation conclusion
(RR-R17.3) is stronger than failure of a sufficient width bound; no such
nonisolation claim is made at spacing $2^n$.

## RR-R18. Unanchored Forced Response And Parity-Refined Closing

**Bound Result.** **Status: Proved conditional on the stated finite
survival and, where used, additional parity agreement.**

Let $L\in\mathcal Z_{u,z}$, $x_t=X_t^{\mathrm{odd}}(L)$, and
$m\in\mathbb Z_{>0}$. Attempt the finite recurrence

```math
f_0=4m,\qquad
k_t=\nu_2(x_t+f_t),\qquad
f_{t+1}=\frac{3f_t+2^{k_t}-1}{2^{g_t(L)+1}}
\quad(0\le t<u).
\tag{RR-R18.1}
```

Local survival means $k_t\le L_t$ and $f_{t+1}\in\mathbb Z$ at
every indicated step. No terminal-valuation requirement is included.
For a locally surviving trajectory, define

```math
\begin{gathered}
K_t=L_t-k_t\ (0\le t<u),\qquad K_u=0,\qquad
F=I(L)\setminus I(K),\qquad M=S_+(F).\\
f_t\in\mathbb Z_{>0}\ (0\le t\le u),\qquad
K\in\mathcal L_{u,z},\qquad 0\le K\le L,\\
M-mD=2^{n-2}(f_u-f_0)\in2^{n-2}\mathbb Z,\\
\nu_2(x_0+f_u)=0
\iff f_u\in2\mathbb Z
\Longrightarrow M-mD\in2^{n-1}\mathbb Z.
\tag{RR-R18.2}
\end{gathered}
```

The imposed geometric endpoint $K_u=0$ is distinct from the computed
valuation $\nu_2(x_0+f_u)$ until they are proved compatible.

For an ordinary accelerated odd trajectory, define the local operator

```math
y_0=x_0+4m,\qquad v_t=\nu_2(3y_t+1),\qquad
y_{t+1}=\frac{3y_t+1}{2^{v_t}},\qquad
\operatorname{AccLen}_t(y_0)=\sum_{i<t}v_i.
\tag{RR-R18.3}
```

Then local survival is equivalent to

```math
\begin{gathered}
j_t(L)\le\operatorname{AccLen}_t(y_0)\le t+U_t
\quad(0\le t<u),\qquad \operatorname{AccLen}_u(y_0)\ge n.\\
\text{On survival:}\qquad
k_t=\operatorname{AccLen}_t(y_0)-j_t(L)\quad(0\le t<u),\\
f_t=2^{\operatorname{AccLen}_t(y_0)-j_t(L)}y_t-x_t
\quad(0\le t\le u),\\
\nu_2(x_0+f_u)=\operatorname{AccLen}_u(y_0)-n.
\tag{RR-R18.4}
\end{gathered}
```

Let $T(q)=q/2$ for even integers and $T(q)=(3q+1)/2$ for odd
integers. The first $n$ physical parity bits of $y_0$ are $w(K)$,
and $T^n(y_0)=x_0+f_u$. For $b\in\mathbb Z_{\ge0}$,

```math
\begin{gathered}
\text{$T^n(y_0)$ and $y_0$ have the same first $b$ parity bits}
\\
\iff T^n(y_0)\equiv y_0\pmod{2^b}
\Longrightarrow M-mD\in2^{n-2+b}\mathbb Z.
\tag{RR-R18.5}
\end{gathered}
```

The $b=0$ premise is empty; $b=1$ is exactly the terminal anchor.
If this premise holds and independent real bounds satisfy

```math
M\in[c_-,c_+],\qquad
[c_-,c_+]\cap\bigl(mD+2^{n-2+b}\mathbb Z\bigr)=\{mD\},
```

then

```math
f_u=f_0,\qquad M=mD>0,\qquad
0<K<L,\qquad K\in\mathcal Z_{u,z}.
\tag{RR-R18.6}
```

In particular $M,mD\in[c_-,c_+]$ and
$c_+-c_-<2^{n-2+b}$ suffice.

For an explicit additional-continuation condition, extend the parent
periodically. If $\nu_2(x_0+f_u)=0$, the next response is integral,
and

```math
\begin{gathered}
f_{u+1}=3f_u/2,\qquad
k_{u+1}:=\nu_2(x_1+f_{u+1}),\\
k_{u+1}\le L_1=0
\iff4\mid f_u
\Longrightarrow M-mD\in2^n\mathbb Z.
\tag{RR-R18.7}
\end{gathered}
```

More generally, suppose an integral continuation through $u+s$,
$0\le s\le u$, obeys the actual valuation identities and
$k_{u+t}=\nu_2(x_t+f_{u+t})=k_t$ for $0\le t\le s$,
where the first period uses the actual terminal value $k_u=0$.
Then

```math
T^n(y_0)\equiv y_0\pmod{2^{j_s(K)+1}},\qquad
M-mD\in2^{n-1+j_s(K)}\mathbb Z.
\tag{RR-R18.8}
```

**Proof.**

1. The parent states are positive odd integers. A positive integral $f_t$
   gives a positive response numerator; hence integrality preserves
   positivity. Also $k_0=0$. Put
   $y_t=(x_t+f_t)/2^{k_t}$ for $t<u$. At every interior edge,
   addition of parent and response equations gives
   $2^{g_t(L)+1+k_{t+1}}y_{t+1}=2^{k_t}(3y_t+1)$.
   Valuations yield $g_t(L)-k_t+k_{t+1}\ge0$. Thus the interior
   inequalities for $K$ hold. The last inequality is automatic:
   $a_{u-1}+K_{u-1}-K_u=a_{u-1}+K_{u-1}\ge0$.
2. Multiply the response equations by
   $2^{j_t(L)}3^{u-1-t}$ and sum. The exact finite telescope gives
   $2^n f_u-3^u f_0=\sum_t2^{j_t(L)}3^{u-1-t}(2^{k_t}-1)=4M$,
   by $j_t(K)=j_t(L)+k_t$ and the mass dictionary. Subtracting
   $Df_0=4mD$ proves the defect identity. The terminal valuation is
   zero exactly when $f_u$ is even, proving the doubled lattice.
3. At a stage already integral, the accelerated next odd state in
   (RR-R18.3) satisfies the rational identity
   $x_{t+1}+f_{t+1}=2^{k_t+v_t-(g_t(L)+1)}y_{t+1}$.
   Since $x_{t+1},y_{t+1}$ are integers and $y_{t+1}$ is odd,
   the next response is integral exactly when this exponent is
   nonnegative; its valuation is then that exponent. Summation gives
   (RR-R18.4), and proves both directions of the survival equivalence.
   The first $u$ odd positions are $j_t(K)$ for $t<u$; the next
   odd position is at least $n$. Hence the first $n$ parity bits are
   precisely $w(K)$, and $T^n(y_0)=x_0+f_u$.
4. Two integers congruent modulo $2^b$ have the same first $b$ parity
   bits: at a common branch the difference is divided by two and
   multiplied by an odd integer. Conversely, a shared length-$b$
   parity word with $r$ odd bits gives
   $T^b(q)-T^b(q')=3^r(q-q')/2^b\in\mathbb Z$, so
   $2^b\mid q-q'$. Apply this to $q=T^n(y_0)$ and $q'=y_0$,
   whose difference is $f_u-f_0$. This proves (RR-R18.5).
5. The singleton intersection forces $M=mD$, and the telescope forces
   $f_u=f_0$. Then $\rho(w(K))=\rho(w(L))+4mD$ is divisible
   by $D$. Positive removed mass excludes $K=L$; mechanical nonzero
   phase excludes $K=0$. The stated width bound implies the singleton
   intersection whenever it contains $mD$.
6. Legality gives $L_1=0$ and $g_0(L)=0$. Under the anchor, $f_u$ is
   even, so the extra response is $3f_u/2\in\mathbb Z$. Its next
   cap holds exactly when $x_1+3f_u/2$ is odd, equivalently
   $4\mid f_u$. Since $4\mid f_0$, this proves (RR-R18.7).
   For a matched continuation, the first $s$ accelerated exponents of
   the trajectories from $y_0$ and $T^n(y_0)$ coincide. Their
   shared parity prefix extends through the next odd bit at position
   $j_s(K)$, yielding (RR-R18.8) by (RR-R18.5).

**Discussion.** No multiplier surviving these tests is asserted to exist.
The higher parity agreements and continuation caps are extra hypotheses;
arbitrary further legal survival does not imply a matched continuation.
The multiplier restriction $1\le m\le\lfloor E(I(L))/D\rfloor$
may be imposed for proper neutral descent but is not needed for the
conditional identities.

## RR-R19. Terminal Completion Intervals And Conditional Descent

**Bound Result.** **Status: Proved; the descent conclusion is conditional on
the specified forced-response tests.**

Let $L\in\mathcal L_{u,z}$ and $1\le\ell<u$. Fix prefix heights
$\widehat K_t$ for $0\le t<\ell$ satisfying
$\widehat K_0=0$, $0\le\widehat K_t\le L_t$, and
$\widehat K_{t+1}\le\widehat K_t+a_t$ whenever $t+1<\ell$.
Define

```math
K_t^-=\begin{cases}
\widehat K_t,&t<\ell,\\
0,&\ell\le t\le u,
\end{cases}
\qquad
K_t^+=\begin{cases}
\widehat K_t,&t<\ell,\\
\min\{L_t,\widehat K_{\ell-1}+U_t-U_{\ell-1}\},&\ell\le t<u,\\
0,&t=u.
\end{cases}
\tag{RR-R19.1}
```

The full legal completion set is exactly the lattice interval

```math
\{K\in\mathcal L_{u,z}:K\le L,\ K_t=\widehat K_t\ (t<\ell)\}
=[K^-,K^+]_{\mathcal L}.
\tag{RR-R19.2}
```

Put

```math
\begin{gathered}
c_-=S_+(I(L)\setminus I(K^+)),\qquad
c_+=S_+(I(L)\setminus I(K^-)),\\
K\in[K^-,K^+]_{\mathcal L}
\Longrightarrow c_-\le S_+(I(L)\setminus I(K))\le c_+,\\
c_+-c_-=\frac14\sum_{t=\ell}^{u-1}\omega_t(1-2^{-K_t^+})
<\frac14\sum_{t=\ell}^{u-1}\omega_t.
\tag{RR-R19.3}
\end{gathered}
```

In particular,

```math
\begin{aligned}
u-\ell=4&\Longrightarrow c_+-c_-<\frac{119}{128}\,2^{n-2}<2^{n-2},\\
u-\ell=8&\Longrightarrow c_+-c_-<\frac{15797}{8192}\,2^{n-2}<2^{n-1}.
\end{aligned}
\tag{RR-R19.4}
```

For the descent application, let $L\in\mathcal Z_{u,z}$,
$E(I(L))\ge D$, and
$1\le m\le\lfloor E(I(L))/D\rfloor$. Use the recurrence
(RR-R18.1). Choose either of the following two sets of hypotheses:

```math
\begin{array}{ll}
u\ge5,\ \ell=u-4:&
\text{local survival at all $u$ steps},\quad c_-\le mD\le c_+;\\[1mm]
u\ge9,\ \ell=u-8:&
\text{local survival at all $u$ steps},\quad c_-\le mD\le c_+,\quad f_u\in2\mathbb Z.
\end{array}
\tag{RR-R19.5}
```

Here the interval uses only the prefix
$\widehat K_t=L_t-k_t$ for $t<\ell$, which is available after the
first $\ell$ steps survive. Either line implies

```math
f_u=f_0,\qquad
0<K<L,\qquad K\in\mathcal Z_{u,z},\qquad
S_+(I(L)\setminus I(K))=mD.
\tag{RR-R19.6}
```

No terminal anchor is required in the four-column case. In that case it
follows from the conclusion.

**Proof.**

1. The minimum completion is legal because a drop to zero never violates
   the one-sided increment inequality. On the tail, the ceiling
   $\widehat K_{\ell-1}+U_t-U_{\ell-1}$ increments by $a_t$.
   Its coordinatewise minimum with $L$ also obeys the legal increment
   inequality, including the transition from the prefix; the final drop
   to zero is legal. Any completion lies above $K^-$ and, by repeated
   use of its increment inequalities, below $K^+$. Conversely every
   legal profile between these endpoints has the fixed prefix and lies
   below $L$. This proves (RR-R19.2).
2. Mass is increasing under ideal containment. The two endpoint profiles
   agree before $\ell$; summing their differing column masses gives
   $\sum_{h=1}^{K_t^+}\omega_t2^{-h}/4
   =\omega_t(1-2^{-K_t^+})/4$, proving (RR-R19.3).
3. For $1\le s<u$,
   $U_{u-s}=z-\lceil sz/u\rceil$, so
   $\omega_{u-s}/2^{n-2}=2^{2-s-\lceil sz/u\rceil}3^{s-1}$.
   Since $D>0$, $z/u>\log_2(3/2)>4/7$; the last strict
   comparison follows from $3^7>2^{11}$. For $s=1,\ldots,8$,
   valid upper bounds for these weight ratios are respectively
   $1,3/4,9/8,27/32,81/64,243/256,729/1024,2187/2048$.
   One quarter of the sum of the first four is $119/128$; one quarter
   of the sum of all eight is $15797/8192$. Apply (RR-R19.3).
4. Local survival gives a legal child by `RR-R18`; its mass lies in the
   prefix interval. In the four-column case its mass also belongs to
   $mD+2^{n-2}\mathbb Z$; in the anchored eight-column case it belongs
   to $mD+2^{n-1}\mathbb Z$. The corresponding strict width bounds,
   together with target admission, isolate $mD$. Apply (RR-R18.6).

**Discussion.** Every actual proper neutral child is recovered at its
multiplier by `RR-R3` and `RR-R15`, and therefore passes the applicable
completion test. The theorem supplies no existence of a passing
multiplier. Continuous interval admission alone does not settle a local
suffix source constraint: the isolated terminal transfer

```math
\begin{gathered}
x_{\mathrm{out}}=11+12h,\quad x_{\mathrm{in}}=117+128h,
\quad h\in\mathbb Z_{\ge0},\quad 32x_{\mathrm{out}}-3x_{\mathrm{in}}=1,\\
L_{\mathrm{in}}=3,\quad f_{\mathrm{in}}=84,\quad
f_{\mathrm{out}}^{\mathrm{target}}=8,\qquad
32\cdot8-3\cdot84=4\in[0,7]\setminus\{0,1,3,7\},\\
\nu_2(x_{\mathrm{in}}+84)=0,\qquad
f_{\mathrm{out}}^{\mathrm{forced}}=63/8\notin\mathbb Z
\tag{RR-R19.7}
\end{gathered}
```

has positive odd parent states, but the allowed sources
$\{2^k-1:0\le k\le3\}$ omit its closing target. These are direct
identities for a local system; global full-zero-parent realization and
forced-prefix reachability are not asserted. The example therefore does
not establish independence of tail survival from the complete global
hypotheses of (RR-R19.5).

## RR-R20. Exact Dyadic Survivor Spectrum

**Status: Proved, conditional on a supplied full-zero parent.** Let
$L\in\mathcal Z_{u,z}$, $x_0=X_0^{\mathrm{odd}}(L)$, and define

```math
\begin{gathered}
m_{\max}(L):=\left\lfloor\frac{E(I(L))}{D}\right\rfloor,\qquad
\operatorname{RemMass}_L(K):=S_+(I(L)\setminus I(K))\quad(K\le L),\\
\operatorname{LiftRes}_{L,b}(K)
:=\left[D^{-1}\operatorname{RemMass}_L(K)\right]_{2^{n-2+b}}
\quad(b\in\mathbb Z_{\ge1},\ K\in\mathcal L_{u,z},\ K\le L).
\end{gathered}
\tag{RR-R20.1}
```

The inverse exists because $D$ is odd. Let $T$ be the ordinary Collatz
branch map $T(q)=q/2$ for even positive integers and $T(q)=(3q+1)/2$
for odd positive integers. Define $\operatorname{Surv}_b(L)$ as the set
of integers $1\le m\le m_{\max}(L)$ such that the recurrence
`RR-R18.1` locally survives all $u$ steps and
$T^n(x_0+4m)\equiv x_0+4m\pmod{2^b}$. Since $b\ge1$, this includes
the terminal anchor. The set is empty when $m_{\max}(L)=0$.

Then

```math
\boxed{
\operatorname{Surv}_b(L)
=\coprod_{\substack{K\in\mathcal L_{u,z}\\K\le L}}
\left([1,m_{\max}(L)]_{\mathbb Z}
\cap\bigl(\operatorname{LiftRes}_{L,b}(K)+2^{n-2+b}\mathbb Z\bigr)\right).}
\tag{RR-R20.2}
```

The union is disjoint, with the stronger injectivity statement

```math
\operatorname{LiftRes}_{L,b}(K)
\equiv\operatorname{LiftRes}_{L,b}(K')\pmod{2^{n-2}}
\iff K=K'.
\tag{RR-R20.3}
```

The lift and bounded-range consequences are

```math
\begin{gathered}
\operatorname{LiftRes}_{L,b+1}(K)
\in\left\{\operatorname{LiftRes}_{L,b}(K),
\operatorname{LiftRes}_{L,b}(K)+2^{n-2+b}\right\},\\
m_{\max}(L)<2^{n-1}\Longrightarrow
\operatorname{Surv}_b(L)
=\left\{\operatorname{LiftRes}_{L,b}(K):K\le L\text{ legal},\
1\le\operatorname{LiftRes}_{L,b}(K)\le m_{\max}(L)\right\}.
\end{gathered}
\tag{RR-R20.4}
```

In that bounded range each child has at most one anchored multiplier. If
this multiplier fails the next terminal parity condition, no change of
multiplier retaining that child can repair the failure within the range.
Under the same range bound, no bounded anchored survivor has child $K=L$.

**Proof.**

1. For a surviving multiplier with child $K$, `RR-R18.2` and `.5` give

   ```math
   \operatorname{RemMass}_L(K)-mD
   =2^{n-2}\bigl(T^n(x_0+4m)-(x_0+4m)\bigr)
   \in2^{n-2+b}\mathbb Z.
   ```

   This proves inclusion in the displayed residue union.

2. Conversely let $K\le L$ be legal and $m$ lie in its indicated
   residue class. The rational periodic root of $K$ obeys

   ```math
   X_0^{\mathrm{odd}}(K)-(x_0+4m)
   =\frac{4(\operatorname{RemMass}_L(K)-mD)}D
   \equiv0\pmod{2^{n+b}}.
   ```

   Congruences here are in the localization of the integers at odd
   denominators. The parity-prefix lemma applies to this rational root:
   a shared branch divides its difference from the integer orbit by two
   and multiplies it by an odd integer. Consequently the integer orbit
   from $x_0+4m$ follows $w(K)$ for its first $n$ bits and is odd at
   physical time $n$. Its cumulative accelerated lengths are $j_t(K)$
   through $t=u$, with $j_u(K)=n$. Since
   $j_t(L)\le j_t(K)\le t+U_t$, `RR-R18.4` gives local survival
   and the terminal anchor. The affine identity then gives

   ```math
   T^n(x_0+4m)-(x_0+4m)
   =\frac{4(\operatorname{RemMass}_L(K)-mD)}{2^n}
   \in2^b\mathbb Z.
   ```

   Thus this multiplier belongs to $\operatorname{Surv}_b(L)$ and has
   child $K$.

3. If the residues of two children coincide modulo $2^{n-2}$, their
   removed masses coincide modulo $2^{n-2}$. Their rational periodic
   roots therefore coincide modulo $2^n$. The parity-prefix lemma makes
   their complete length-$n$ rooted words equal, hence their legal
   profiles equal. This proves (RR-R20.3) and disjointness.

4. Reduction between consecutive power-of-two moduli gives the two
   possible lifts. If $m_{\max}(L)<2^{n-1}$, each progression has
   at most one representative in the bounded range, necessarily its
   displayed least residue. Every positive anchored multiplier for
   $K=L$ is a multiple of $2^{n-1}$ because its removed mass is zero.
   These observations prove (RR-R20.4) and the stated same-child limit.

**Discussion.** This is an exact presentation of legal attainment, not a
residue-occupancy or equidistribution theorem. It uses the same finite
response and parity coding as `RR-R18`; it introduces no independent
full-$D$ congruence. Failure of a lift for one child does not exclude a
different child or the parent.

## RR-R21. Logarithmic Matched Continuation Forces Closing

**Bound Result.** **Status: Proved conditional closing; the large-row
multiplier bound additionally imports `CC-R11`.**

For every legal profile in the common context,

```math
\omega_t<\frac{2^n}{3},\qquad
\rho(w(0))<\frac{u2^n}{3},\qquad
S_+(I(L))<\frac u3\,2^{n-2}.
\tag{RR-R21.1}
```

For $L\in\mathcal Z_{u,z}$ retain the notation of `RR-R20` and define

```math
\begin{gathered}
\operatorname{CloseBits}(u)
:=\max\left\{1,\left\lceil\log_2(u/3)\right\rceil\right\},\\
\operatorname{NeuMult}(L)
:=\left\{\frac{\operatorname{RemMass}_L(K)}D:
0<K<L,\ K\in\mathcal Z_{u,z}\right\}.
\end{gathered}
\tag{RR-R21.2}
```

For every integer $b\ge\operatorname{CloseBits}(u)$,

```math
\boxed{\operatorname{Surv}_b(L)=\operatorname{NeuMult}(L).}
\tag{RR-R21.3}
```

In particular, for a bounded anchored survivor with child $K$, an integral
continuation of `RR-R18.1` satisfying the actual valuation identities and
$k_{u+t}=k_t$ for $0\le t\le s$ closes whenever

```math
j_s(K)+1\ge\operatorname{CloseBits}(u).
\tag{RR-R21.4}
```

The uniform choice $s=\operatorname{CloseBits}(u)-1<u$ suffices. No
separate mass-bracket hypothesis is required at this agreement length.
For any bounded anchored survivor, before assuming closing, put
$y_0=x_0+4m$ and $y_u=T^n(y_0)$. Then

```math
x_0<y_0<m_{\mathrm{mech}},\qquad
x_0<y_u<m_{\mathrm{mech}}.
\tag{RR-R21.5}
```

**Bound Result.** **Large-row range.** On the common positive row domain,
using `CC-R11`,

```math
u\ge1024\Longrightarrow
D>u,\qquad
m_{\max}(L)<\frac{2^{n-2}}3<2^{n-1}
\quad(L\in\mathcal L_{u,z}).
\tag{RR-R21.6}
```

Here the same formula defines $m_{\max}$ for every legal profile, with
$E(\varnothing)=0$.
No cycle-scale basin/support theorem is required for (RR-R21.6); such an
import may separately license its explicit lower bound on $u$ for cycles.

**Proof.**

1. Since $2^{n/u}/3>1$ and $t<u$,

   ```math
   \omega_t=3^{u-1}(2^{n/u}/3)^t2^{-\{tz/u\}}
   <3^{u-1}(2^{n/u}/3)^u=2^n/3.
   ```

   Summation and
   $4S_+(I(L))=\rho(w(0))-\rho(w(L))<\rho(w(0))$
   prove (RR-R21.1).

2. If $m\in\operatorname{Surv}_b(L)$, write
   $M=\operatorname{RemMass}_L(K)$. Both $M$ and $mD$ lie in
   $[0,S_+(I(L))]$: the former by containment and the latter because
   $mD\le E(I(L))<S_+(I(L))$. For
   $b\ge\operatorname{CloseBits}(u)$, (RR-R21.1) gives

   ```math
   S_+(I(L))<\frac u3\,2^{n-2}\le2^{n-2+b}.
   ```

   Their difference belongs to $2^{n-2+b}\mathbb Z$ by `RR-R18.5`,
   and hence is zero. Positive removed mass makes $K<L$; the full-zero
   parent and mass identity make $K$ full zero; mechanical nonzero phase
   excludes $K=0$. Conversely every proper nonempty neutral child is
   recovered by `RR-R3`/`RR-R15` at its multiplier, which lies in
   $[1,m_{\max}(L)]$. Its endpoint equals its starting state, so that
   multiplier belongs to every $\operatorname{Surv}_b(L)$. This proves
   (RR-R21.3).

3. The matched continuation in `RR-R18.8` gives $j_s(K)+1$ common
   physical parity bits. Apply (RR-R21.3). Since $j_s(K)\ge s$, the
   uniform value of $s$ suffices. For (RR-R21.5), $m>0$ and
   $mD\le E<S$ give
   $x_0<y_0<x_0+4S/D=m_{\mathrm{mech}}$.
   The child affine identity gives

   ```math
   y_u=\frac{3^u}{2^n}y_0+
   \frac D{2^n}X_0^{\mathrm{odd}}(K).
   ```

   These are positive weights summing to one. Since
   $X_0^{\mathrm{odd}}(K)\le m_{\mathrm{mech}}$ and
   $y_0<m_{\mathrm{mech}}$, the upper bound is strict. The finite
   response has $y_u=x_0+f_u$ and $f_u>0$, giving the lower bound.

4. `CC-R11` assumes positive integers $n,u$ with
   $n\log2-u\log3>0$ and supplies
   $D>2^n/(1000n^{13.3})$. In the common strip $u<n<2u$, for
   $u\ge1024$,

   ```math
   1000n^{13.3}u<1000n^{14.3}
   <2^{25}u^{15}<2^u<2^n.
   ```

   The penultimate power bound follows from
   $25+15\log_2u<u$: it holds at $1024$ and its right-minus-left
   derivative is positive thereafter. Thus $D>u$.
   For nonempty $I(L)$, (RR-R21.1) gives
   $m_{\max}(L)\le E/D<S_+(I(L))/D<2^{n-2}/3$;
   for the empty ideal the conclusion is immediate.

**Discussion.** The survivor sets are nested. Writing
$b_*:=\operatorname{CloseBits}(u)$ only here, (RR-R21.3) gives the exact
logical equivalence

```math
\begin{aligned}
&\operatorname{Surv}_1(L)\ne\varnothing\quad\land\quad
\bigwedge_{1\le b<b_*}
\left(\operatorname{Surv}_b(L)\ne\varnothing
\Longrightarrow\operatorname{Surv}_{b+1}(L)\ne\varnothing\right)\\
&\qquad\iff\operatorname{Surv}_{b_*}(L)\ne\varnothing
\iff\operatorname{NeuMult}(L)\ne\varnothing.
\end{aligned}
\tag{RR-R21.7}
```

Thus bounded initial occupancy plus lower-lift persistence is equivalent
to neutral-child existence, not a weaker theorem debt. Applied to every
exposed full-zero parent, it is MCC. The result supplies neither initial
occupancy nor persistence. Matching continuation is an additional premise;
unrestricted continuation alone does not supply it. Canonical rooting is
not assumed to minimize the orbit state.

## RR-R22. Exact Four-Column Completion From A Reachable Prefix

**Status: Proved, conditional on the stated full-zero parent and
surviving prefix.** Let $u\ge5$, $L\in\mathcal Z_{u,z}$,
$x_t=X_t^{\mathrm{odd}}(L)$, and
$1\le m\le m_{\max}(L)=\lfloor E(I(L))/D\rfloor$. Put

```math
\ell=u-4,\qquad j_*=j_\ell(L),\qquad
\operatorname{TailLen}_L=n-j_*,\qquad y_0=x_0+4m.
\tag{RR-R22.1}
```

Suppose the first $\ell$ steps of `RR-R18.1` survive: their actual
valuations satisfy $0\le k_t=\nu_2(x_t+f_t)\le L_t$ for $t<\ell$,
and their responses $f_1,\ldots,f_\ell$ are integral, starting at
$f_0=4m$. No tail survival or terminal anchor is assumed.

### Exact Global Prefix Constraints

For $0\le t\le\ell$ define

```math
\begin{aligned}
\operatorname{PrefNum}_L(t)
&:=\sum_{i<t}2^{j_i(L)}3^{t-1-i},\\
\operatorname{PrefNum}_{L,\mathbf k}(t)
&:=\sum_{i<t}2^{j_i(L)+k_i}3^{t-1-i},\\
\operatorname{PrefDiff}_{L,\mathbf k}(t)
&:=\operatorname{PrefNum}_{L,\mathbf k}(t)
  -\operatorname{PrefNum}_L(t).
\end{aligned}
\tag{RR-R22.2}
```

The exact reachability identities, including the bounded quotient, are

```math
\begin{gathered}
2^{j_t(L)}x_t=3^t x_0+\operatorname{PrefNum}_L(t),\\
2^{j_t(L)}f_t=4m\,3^t+\operatorname{PrefDiff}_{L,\mathbf k}(t),\\
2^{j_t(L)}(x_t+f_t)=3^t y_0+
  \operatorname{PrefNum}_{L,\mathbf k}(t),\\
m=\frac{2^{j_*}f_\ell-
  \operatorname{PrefDiff}_{L,\mathbf k}(\ell)}{4\,3^\ell}
\in[1,m_{\max}(L)]_{\mathbb Z}.
\end{gathered}
\tag{RR-R22.3}
```

In particular the first three identities give their corresponding
congruences modulo $3^t$. For prescribed integers
$0\le k_t\le L_t$ ($t<\ell$), exact forced-prefix reachability is
equivalently the following dyadic conditions:

```math
\begin{gathered}
3^t y_0+\operatorname{PrefNum}_{L,\mathbf k}(t)
\equiv 2^{j_t(L)+k_t}\pmod{2^{j_t(L)+k_t+1}}
\quad(0\le t<\ell),\\
3^\ell y_0+\operatorname{PrefNum}_{L,\mathbf k}(\ell)
\equiv0\pmod{2^{j_*}}.
\end{gathered}
\tag{RR-R22.4}
```

Here responses in the converse are reconstructed by (RR-R22.3).

### Exact Tail Spectrum And Target

Define

```math
\begin{gathered}
e_i=j_{\ell+i}(L)-j_*\quad(0\le i\le3),\\
\operatorname{TargetNum}_{L,m}
:=2^{\operatorname{TailLen}_L}y_0-3^4(x_\ell+f_\ell),\\
2^{j_*}\operatorname{TargetNum}_{L,m}
=Dy_0-3^4\operatorname{PrefNum}_{L,\mathbf k}(\ell).
\end{gathered}
\tag{RR-R22.5}
```

The target depends on the uniquely forced prefix for $L,m$. Let
$K^-,K^+$ and $c_-,c_+$ be the `RR-R19` completion extrema and
removal-mass endpoints for the fixed prefix
$\widehat K_t=L_t-k_t$ ($t<\ell$). Legal completions
$K\in[K^-,K^+]_{\mathcal L}$ are in bijection with integer tuples
$(b_0,b_1,b_2,b_3)$ satisfying

```math
\begin{gathered}
e_i\le b_i\le e_i+L_{\ell+i}\quad(0\le i\le3),\qquad
b_0<b_1<b_2<b_3,\\
b_0\ge\max\{0,k_{\ell-1}-g_{\ell-1}(L)\},\qquad
k_{\ell+i}=b_i-e_i,\quad K_{\ell+i}=L_{\ell+i}-k_{\ell+i}.
\end{gathered}
\tag{RR-R22.6}
```

In particular $e_0=0$ and $b_3\le\operatorname{TailLen}_L-2$.
Define the exact finite spectrum by

```math
\begin{gathered}
\operatorname{TailNum}_L(K)
:=\sum_{i=0}^3 3^{3-i}2^{j_{\ell+i}(K)-j_*},\\
\operatorname{TailSpec}_{L,\mathbf k}
:=\left\{\sum_{i=0}^3 3^{3-i}2^{b_i}:
(b_0,b_1,b_2,b_3)\text{ satisfies (RR-R22.6)}\right\}.
\end{gathered}
\tag{RR-R22.7}
```

Then

```math
\begin{gathered}
\operatorname{RemMass}_L(K)=mD
\iff \operatorname{TailNum}_L(K)=\operatorname{TargetNum}_{L,m},\\
mD\in[c_-,c_+]
\iff
\operatorname{TargetNum}_{L,m}\in
[\operatorname{TailNum}_L(K^+),\operatorname{TailNum}_L(K^-)].
\end{gathered}
\tag{RR-R22.8}
```

The second equivalence does not replace the finite spectrum by its
interval hull.

### Target Range And First-Cap Obstruction

**Bound Result.** The four-column ceiling gives

```math
0<\operatorname{TailNum}_L(K^+)
\le\operatorname{TailNum}_L(K^-)
=2^{-j_*}\sum_{t=\ell}^{u-1}\omega_t
\le\frac{119}{128}\,2^{\operatorname{TailLen}_L}
<2^{\operatorname{TailLen}_L}.
\tag{RR-R22.9}
```

If $mD\in[c_-,c_+]$, then

```math
\begin{gathered}
0<\operatorname{TargetNum}_{L,m}<2^{\operatorname{TailLen}_L},\\
\nu_2(\operatorname{TargetNum}_{L,m})
=\nu_2(x_\ell+f_\ell)<\operatorname{TailLen}_L,\\
\nu_2(\operatorname{TargetNum}_{L,m})
\ge\max\{0,k_{\ell-1}-g_{\ell-1}(L)\},\\
2^{L_\ell+1}\mid\operatorname{TargetNum}_{L,m}
\Longrightarrow
\operatorname{TargetNum}_{L,m}\notin
\operatorname{TailSpec}_{L,\mathbf k}.
\end{gathered}
\tag{RR-R22.10}
```

The last implication is conditional: it supplies no full-zero parent,
globally reachable prefix, or admitted multiplier realizing this hole.

### Four-Residual Completion Certificate

Start $\operatorname{TailRes}_0=\operatorname{TargetNum}_{L,m}$.
For $i=0,1,2,3$, require $\operatorname{TailRes}_i>0$, set
$b_i=\nu_2(\operatorname{TailRes}_i)$, check the corresponding bounds,
prefix constraint and strict ordering in (RR-R22.6), and set

```math
\operatorname{TailRes}_{i+1}
=\operatorname{TailRes}_i-3^{3-i}2^{b_i}.
\tag{RR-R22.11}
```

Then, under interval admission,

```math
\begin{gathered}
\operatorname{TargetNum}_{L,m}\in\operatorname{TailSpec}_{L,\mathbf k}
\iff \text{all four extractions pass and }\operatorname{TailRes}_4=0,\\
\text{success}\Longrightarrow
\exists!K\in[K^-,K^+]_{\mathcal L}:\quad
\operatorname{RemMass}_L(K)=mD,\quad
0<K<L,\quad K\in\mathcal Z_{u,z}.
\end{gathered}
\tag{RR-R22.12}
```

The decoder equivalence itself holds for any target integer and the same
legal spectrum; interval admission supplies the additional range and
incoming-valuation conclusions (RR-R22.10).

**Proof.**

1. Multiply the parent and response recurrences by $2^{j_t(L)}$ and
   iterate, using $j_{t+1}(L)-j_t(L)=g_t(L)+1$. This proves
   (RR-R22.3). Necessity of (RR-R22.4) is the exact valuation identity
   and final integrality. Conversely those dyadic conditions reconstruct
   integral $x_t+f_t$ throughout the prefix, with exactly the prescribed
   valuations. The parent states are integral, hence so are all $f_t$;
   moreover $4m\,3^t+\operatorname{PrefDiff}_{L,\mathbf k}(t)>0$.
   Subtraction of successive prefix identities gives `RR-R18.1`.

2. For any completion, $j_{\ell+i}(K)-j_*=e_i+k_{\ell+i}$.
   Containment gives the individual bounds in (RR-R22.6); interior
   legal gaps give strict increase. The edge from the prefix gives
   $k_\ell\ge k_{\ell-1}-g_{\ell-1}(L)$. These implications reverse,
   and the final drop to $K_u=0$ is automatically legal. Since
   $U_{u-1}=z-1$, the last upper bound is
   $b_3\le u-1+U_{u-1}-j_*=n-2-j_*$.

3. Every such completion has

   ```math
   \rho(w(K))=3^4\operatorname{PrefNum}_{L,\mathbf k}(\ell)
       +2^{j_*}\operatorname{TailNum}_L(K).
   ```

   The incoming prefix identity gives the last line of (RR-R22.5).
   Since $\rho(w(L))=Dx_0$ and
   $\rho(w(K))=Dx_0+4\operatorname{RemMass}_L(K)$, subtraction yields

   ```math
   2^{j_*}\bigl(\operatorname{TailNum}_L(K)
          -\operatorname{TargetNum}_{L,m}\bigr)
   =4\bigl(\operatorname{RemMass}_L(K)-mD\bigr).
   ```

   This proves both equivalences in (RR-R22.8).

4. The four terminal weight estimates in the proof of `RR-R19.4` give
   $\sum_{t=\ell}^{u-1}\omega_t\le(119/128)2^n$.
   The zero tail of $K^-$ maximizes the tail numerator, proving
   (RR-R22.9). Under interval admission the target therefore lies
   strictly between $0$ and $2^{\operatorname{TailLen}_L}$.
   Equation (RR-R22.5) gives
   $\operatorname{TargetNum}_{L,m}\equiv-3^4(x_\ell+f_\ell)
   \pmod{2^{\operatorname{TailLen}_L}}$, proving equality of their
   valuations. At the last prefix step, with
   $y_{\ell-1}=(x_{\ell-1}+f_{\ell-1})/2^{k_{\ell-1}}$ odd,

   ```math
   2^{g_{\ell-1}(L)+1}(x_\ell+f_\ell)
   =2^{k_{\ell-1}}(3y_{\ell-1}+1).
   ```

   Thus the incoming valuation is at least
   $k_{\ell-1}-g_{\ell-1}(L)$, and is nonnegative by integrality.
   Every legal spectrum representation has first exponent equal to
   the target's valuation and at most $L_\ell$, proving the
   first-cap obstruction.

5. In every legal spectrum representation, the smallest exponent is
   unique and its coefficient is odd. It therefore equals the valuation
   of the sum. Removing this term leaves the same assertion for the
   remaining terms. Induction proves necessity of the four residual
   tests and uniqueness. Conversely, successful tests and zero final
   residual give exactly the legal representation (RR-R22.7).
   Equation (RR-R22.8) then gives mass $mD$, so the full-zero parent
   gives $D\mid\rho(w(K))$. Positive mass excludes $K=L$;
   $\gcd(D,\rho(w(0)))=1$ and $D>1$ exclude $K=0$.

**Discussion.** The conclusion is an exact source reconstruction and
completion test. It proves neither that every interval-admitted globally
reachable target passes the decoder nor that some bounded multiplier
reaches and passes it. A hole for one multiplier would not refute MCC;
MCC requires existence of a neutral child. The full-zero and actual-prefix
hypotheses cannot be replaced by arbitrary local incoming states.

## RR-R23. Descendant-Prefix Corridor And Bounded Trial Occupancy

**Status: Proved.** The following operators are local to `RR-R23`–`RR-R25`.
For $L\in\mathcal L_{u,z}$ and $0\le b\le n$, put

```math
\begin{gathered}
x_L=X_0^{\mathrm{odd}}(L)=\rho(w(L))/D,\qquad
m_{\max}(L)=\left\lfloor E(I(L))/D\right\rfloor,\\
\operatorname{DescPref}_L(b)
:=\{w(K)[0:b]:K\in\mathcal L_{u,z},\ 0\le K\le L\},\qquad
\operatorname{PrefCnt}_L(b):=|\operatorname{DescPref}_L(b)|,\\
\operatorname{EarlyBot}_L(b)
:=\#\{t:1\le t<u,\ a_{t-1}=1,\ L_t>0,\ t+U_t\le b\}.
\end{gathered}
\tag{RR-R23.1}
```

For $y\in\mathbb Z_{(2),>0}$, where
$\mathbb Z_{(2)}=\{a/d:a,d\in\mathbb Z,\ d\text{ odd}\}$,
let $\operatorname{Par}_b(y)$ be its first $b$ bits under the parity-selected
maps $T_0(y)=y/2$, $T_1(y)=(3y+1)/2$. Reduction modulo a power of two
inverts the odd denominator. For a finite binary word $P$, let
$\operatorname{ent}(P)\in[0,2^{|P|})_{\mathbb Z}$ be its unique entrance
residue; equivalently,
$\operatorname{ent}(P)=[-3^{-|P|_1}\rho(P)]_{2^{|P|}}$, using the finite-word
numerator $\rho(P)=\sum_{i:P_i=1}2^i3^{\sum_{j>i}P_j}$.

The exact descendant-prefix language is

```math
\operatorname{DescPref}_L(b)
=\left\{P\in\{0,1\}^b:
\left\lceil\frac{Nu}{n}\right\rceil
\le |P[0:N]|_1\le |w(L)[0:N]|_1\quad(0\le N\le b)\right\}.
\tag{RR-R23.2}
```

Its counts obey the local recurrence, with all out-of-range states zero,

```math
\begin{gathered}
c_{0,0}=1,\qquad c_{0,q}=0\ (q\ne0),\\
c_{h,q}=\mathbf1_{\{\lceil hu/n\rceil\le q\le|w(L)[0:h]|_1\}}
             (c_{h-1,q}+c_{h-1,q-1})\quad(1\le h\le n),\\
\operatorname{PrefCnt}_L(b)=\sum_qc_{b,q}.
\end{gathered}
\tag{RR-R23.3}
```

**Bound Result.** For $2\le b\le n$ and
$P\in\operatorname{DescPref}_L(b)$, define

```math
\operatorname{MultRes}_{L,b}(P)
:=\left[(\operatorname{ent}(P)-x_L)/4\right]_{2^{b-2}}.
\tag{RR-R23.4}
```

The quotient belongs to $\mathbb Z_{(2)}$; it is an ordinary integer when
$L\in\mathcal Z_{u,z}$. Distinct prefixes have distinct displayed residues,
and

```math
\begin{gathered}
\{m\in[1,m_{\max}(L)]_{\mathbb Z}:
\operatorname{Par}_b(x_L+4m)=P\}\\
=[1,m_{\max}(L)]_{\mathbb Z}\cap
\bigl(\operatorname{MultRes}_{L,b}(P)+2^{b-2}\mathbb Z\bigr),\\
\operatorname{PrefCnt}_L(b)
\left\lfloor\frac{m_{\max}(L)}{2^{b-2}}\right\rfloor
\le
\#\{m\in[1,m_{\max}(L)]_{\mathbb Z}:
\operatorname{Par}_b(x_L+4m)\in\operatorname{DescPref}_L(b)\}\\
\le\operatorname{PrefCnt}_L(b)
\left\lceil\frac{m_{\max}(L)}{2^{b-2}}\right\rceil,\\
2^{b-2}\le m_{\max}(L)
\Longrightarrow
\forall P\in\operatorname{DescPref}_L(b)\ \exists m\in[1,m_{\max}(L)]_{\mathbb Z}:
\operatorname{Par}_b(x_L+4m)=P.
\end{gathered}
\tag{RR-R23.5}
```

**Bound Result.** **Early-bottom population.**

```math
\operatorname{PrefCnt}_L(b)\ge2^{\operatorname{EarlyBot}_L(b)}
\qquad(2\le b\le n).
\tag{RR-R23.6}
```

**Proof.**

1. Containment gives
   $j_t(L)\le j_t(K)\le t+U_t=\lfloor tn/u\rfloor$, which gives
   both barriers in (RR-R23.2). Conversely, list the one-positions of a
   corridor prefix as $p_0<\cdots<p_{q-1}$. The barriers imply
   $j_t(L)\le p_t\le t+U_t$. If $q<u$, append $p_t=t+U_t$ for
   $q\le t<u$. Since $q\ge\lceil bu/n\rceil$, the next appended
   position is at least $b$. Set $p_u=n$ and
   $K_t=t+U_t-p_t$. The increasing positions give
   $a_t+K_t-K_{t+1}=p_{t+1}-p_t-1\ge0$, with
   $K_0=K_u=0$ and $0\le K\le L$. At $b=0$ use the mechanical word;
   at $b=n$ the barriers force $q=u$ and the same endpoint argument
   applies. This proves the corridor and its one-step counting recurrence.
2. Every legal word starts $11$, since $L_1=a_0=0$; reduction of the
   rational orbit identity modulo two shows that its rational root follows
   that word. Thus $x_L\equiv3\pmod4$, and every legal prefix of length
   at least two has entrance residue $3\pmod4$. Parity-prefix bijectivity
   in $\mathbb Z_{(2)}$ gives
   $\operatorname{Par}_b(x_L+4m)=P$ exactly when
   $x_L+4m\equiv\operatorname{ent}(P)\pmod{2^b}$. Dividing by four
   proves the progression and injectivity. Each residue class modulo
   $2^{b-2}$ occurs in an interval of $m_{\max}(L)$ consecutive integers
   either its floor or ceiling average number of times. Summing proves
   (RR-R23.5).
3. For any subset of the phases counted by $\operatorname{EarlyBot}_L(b)$,
   take the profile of height one exactly at that subset. It is legal and
   contained in $L$. Selecting $t$ swaps the mechanical bits at
   $(t+U_t-1,t+U_t)$ from $01$ to $10$. Distinct such pairs are disjoint:
   for selected $t<s$, $(s+U_s)-(t+U_t)\ge2$, because $a_{s-1}=1$.
   The change at $t+U_t-1<b$ is visible even when $t+U_t=b$.
   All subsets therefore give different length-$b$ prefixes.

**Discussion.** The parity-cylinder floor/ceiling law is the interval
arithmetic of `DX-R5`; `DX-R6` already counts the global canonical-prefix
language. Here the upper barrier retains the specified parent. The
population includes the empty child and unchanged parent; it asserts no
terminal survival or neutral child. A global bottom-support floor does
not locate bottom cells in this canonical head.

## RR-R24. Sharp Cost Of Next-Bit Rejection And The Remaining Root Fiber

**Bound Result.** **Status: Proved in the following observation model.** Assume

```math
\begin{gathered}
L\in\mathcal L_{u,z},\qquad1\le m_{\max}(L)<2^{n-2},\\
\operatorname{QueryFloor}(L):=1+\lfloor\log_2m_{\max}(L)\rfloor,\qquad
\operatorname{HeadDepth}(L):=\operatorname{QueryFloor}(L)+1,\\
\operatorname{FirstShift}(L):=\min\{j_t(L):L_t>0\}.
\end{gathered}
\tag{RR-R24.1}
```

The first-shift minimum exists because $m_{\max}(L)\ge1$.
The candidates are the specified positive rational starts
$x_L+4m$, $1\le m\le m_{\max}(L)$. A finite rooted binary tree reveals only their next
physical parity bit, with the mandatory prefix $11$ known initially.
A node is identified by its entire observed prefix. Nodes with one occupied
branch are counted, paths are not contracted, and nodes are not merged
into a directed acyclic graph. Rejection is permitted only as follows:

- **Prefix model:** reject a prefix of length $b\le n$ outside
  $\operatorname{DescPref}_L(b)$.
- **Zero model:** additionally require $L\in\mathcal Z_{u,z}$ and allow
  rejection when a first-period descendant word has an observed bit at
  position $n+i$ different from its bit at $i$, for
  $0\le i<\operatorname{CloseBits}(u)$.

A complete tree rejects every candidate by those tests. Let
$\mathfrak T_{\mathrm{pref}}(L)$ and $\mathfrak T_{\mathrm{zero}}(L)$
be the respective sets of complete trees. Let $\operatorname{QueryCost}$,
$\operatorname{LeafCost}$ and $\operatorname{DepthCost}$ count occupied
internal query nodes, nonempty rejecting leaves, and maximum physical
prefix length observed, respectively. For either available model
$\eta\in\{\mathrm{pref},\mathrm{zero}\}$, define

```math
\operatorname{MinQuery}_{\eta}(L)
:=\min_{\mathscr T\in\mathfrak T_{\eta}(L)}
\operatorname{QueryCost}(\mathscr T),\qquad\min\varnothing:=+\infty.
\tag{RR-R24.2}
```

**Imported closing equivalence (`RR-R18`, `RR-R21`).**

```math
L\in\mathcal Z_{u,z}\Longrightarrow
\left(\mathfrak T_{\mathrm{zero}}(L)\ne\varnothing
\iff\operatorname{NeuMult}(L)=\varnothing
\iff\nexists K\in\mathcal Z_{u,z}:0<K<L\right).
\tag{RR-R24.3}
```

For either available model, every complete tree
$\mathscr T\in\mathfrak T_{\eta}(L)$ satisfies the first two lines below;
the model minimum satisfies the last line, including when no complete
tree exists:

```math
\begin{gathered}
\operatorname{QueryCost}(\mathscr T)
\ge\sum_{b=2}^{\operatorname{HeadDepth}(L)}\operatorname{PrefCnt}_L(b)
\ge\sum_{b=2}^{\operatorname{HeadDepth}(L)}2^{\operatorname{EarlyBot}_L(b)}
\ge\operatorname{QueryFloor}(L),\\
\operatorname{LeafCost}(\mathscr T)\ge\operatorname{QueryFloor}(L),\qquad
\operatorname{DepthCost}(\mathscr T)\ge\operatorname{QueryFloor}(L)+2,\\
\operatorname{MinQuery}_{\eta}(L)=\operatorname{QueryFloor}(L)
\iff\operatorname{FirstShift}(L)>\operatorname{HeadDepth}(L).
\end{gathered}
\tag{RR-R24.4}
```

When the last condition holds, a complete prefix tree rejects at first
disagreement with $w(L)$. Its nonempty leaves and costs are

```math
\begin{gathered}
\{m\in[1,m_{\max}(L)]_{\mathbb Z}:\nu_2(m)=a\},
\qquad0\le a<\operatorname{QueryFloor}(L),\\
\operatorname{QueryCost}(\mathscr T)
=\operatorname{LeafCost}(\mathscr T)=\operatorname{QueryFloor}(L),\qquad
\operatorname{DepthCost}(\mathscr T)=\operatorname{QueryFloor}(L)+2.
\end{gathered}
\tag{RR-R24.5}
```

**Bound Result.** **Root-fiber corollary.** Define the local quantities

```math
\begin{gathered}
h_L:=\operatorname{HeadDepth}(L)+1,\qquad
e_L:=\operatorname{ent}(w(0)[0:h_L]),\\
\operatorname{RootFib}(L):=
\{e_L+k2^{h_L}:k\in\mathbb Z_{\ge0},\
e_L+k2^{h_L}+4m_{\max}(L)<m_{\mathrm{mech}}\}.
\end{gathered}
\tag{RR-R24.6}
```

Then

```math
\begin{gathered}
\operatorname{FirstShift}(L)>\operatorname{HeadDepth}(L),\quad
L\in\mathcal Z_{u,z}
\Longrightarrow
x_L\equiv e_L\pmod{2^{h_L}},\quad
x_L+4m_{\max}(L)<m_{\mathrm{mech}},\quad
x_L\in\operatorname{RootFib}(L),\\
\operatorname{RootFib}(L)=\varnothing
\iff e_L+4m_{\max}(L)\ge m_{\mathrm{mech}},\\
\operatorname{FirstShift}(L)>\operatorname{HeadDepth}(L),\quad
e_L+4m_{\max}(L)\ge m_{\mathrm{mech}}
\Longrightarrow L\notin\mathcal Z_{u,z}.
\end{gathered}
\tag{RR-R24.7}
```

**Proof.**

1. A trial passing through a first-period descendant word and the next
   $\operatorname{CloseBits}(u)$ matching bits is precisely a bounded
   anchored survivor of `RR-R18` and `RR-R20`. `RR-R21.3` identifies these
   with $\operatorname{NeuMult}(L)$. All other candidates have a permitted
   failure by that finite horizon, proving (RR-R24.3).
2. For $2\le b\le\operatorname{HeadDepth}(L)$,
   $2^{b-2}\le m_{\max}(L)$ and $b<n$. By (RR-R23.5), each legal
   descendant prefix at that depth contains an admitted candidate. It has
   no earlier prefix failure, and no return observation has occurred.
   It must therefore be an occupied query node in a complete tree.
   Summing and applying (RR-R23.6) gives the query bound.
3. The candidates $m=2^a$,
   $0\le a<\operatorname{QueryFloor}(L)$, share exactly their first
   $a+2$ parity bits with the parent. Their first disagreement is at
   position $a+2$. A prefix of the parent itinerary is never rejecting.
   These candidates require distinct rejecting leaves, because their common
   prefixes are parent prefixes; the largest displayed power requires
   observation to depth $\operatorname{QueryFloor}(L)+2$. Their occupied
   parent-spine nodes already give $\operatorname{QueryFloor}(L)$ queries.
4. For any admitted $m$, its first disagreement is at
   $s=2+\nu_2(m)\le\operatorname{HeadDepth}(L)$. Flipping a parent zero
   to one violates the parent upper barrier. If
   $\operatorname{FirstShift}(L)>\operatorname{HeadDepth}(L)$, a parent
   one at $s=j_t(L)$ has $L_t=0$; it is at its mechanical deadline
   $s=t+U_t$, and flipping it violates the lower barrier. Thus first
   disagreement rejects. After the last spine query the continuing class
   would require $2^{\operatorname{QueryFloor}(L)}\mid m$, impossible
   in the bounded interval. This proves (RR-R24.5).
5. Conversely, let $t$ be the first supported temporal phase and suppose
   $\operatorname{FirstShift}(L)\le\operatorname{HeadDepth}(L)$.
   Legality gives $L_t=1$, $a_{t-1}=1$, and
   $\operatorname{FirstShift}(L)=t+U_t-1\ge2$. This is the first
   parent/mechanical disagreement. The admitted candidate
   $m=2^{\operatorname{FirstShift}(L)-2}$ follows the parent to that
   position, then agrees with the mechanical prefix through it.
   That prefix is legal and has length at most $n$, before any return
   observation. It requires another occupied query node off the mandatory
   parent spine. Every complete tree thus costs strictly more than
   $\operatorname{QueryFloor}(L)$. The convention in (RR-R24.2) covers
   cases with no complete tree.
6. Under the first-shift condition, every descendant shares the mechanical
   prefix of length $h_L$. On the zero branch, parity coding gives the
   stated root congruence. The positive-cell mass identity gives
   $4m_{\max}(L)\le4E(I(L))/D<4S_+(I(L))/D
   =m_{\mathrm{mech}}-x_L$.
   The entrance $e_L$ is positive because its prefix starts $11$.
   Thus every positive integer root in that congruence class is
   $e_L+k2^{h_L}$ with $k\ge0$. The least representative belongs to
   the fiber exactly when $e_L+4m_{\max}(L)<m_{\mathrm{mech}}$.

**Discussion.** These are next-bit observation costs, not arithmetic
running time or unrestricted proof complexity. In particular, occupied
unary nodes prevent use of the full-binary-tree identity
$\operatorname{LeafCost}=\operatorname{QueryCost}+1$.
The equivalent scalar condition
$m_{\max}(L)<2^{\operatorname{FirstShift}(L)-2}$ as a phase-independent
no-neutral-child certificate is already `RR-R14.3`.
`DX-R5` already supplies root-cylinder interval arithmetic; the corollary
selects its cylinder from the sharp-cost condition and retains the strict
$4m_{\max}(L)$ root margin. A nonempty $\operatorname{RootFib}(L)$
does not realize a legal profile or a full zero. Simultaneous failure alone
does not imply minimum cost or the first-shift condition.
`RR-R21.6` supplies the upper multiplier range when $u\ge1024$;
$m_{\max}(L)\ge1$ remains an explicit hypothesis.

## RR-R25. Large Rational Parents With Optimal Logarithmic Prefix Covers

**Bound Result.** **Status: Proved using `TRA-S98`, `TRA-S100`, `TRA-S101`
and `TRA-S107`; the polynomial bound uses `TRA-S100`'s imported
logarithmic-form theorem.** Along sufficiently large upper continued-
fraction convergents $n/u$ of $\log_2 3$, choose $c$ as in `TRA-S100`:

```math
\begin{gathered}
0\le c\le z-2,\qquad
\tau_c:=\left\lceil\frac{(c+1)u}{z}\right\rceil,\qquad b_c:=\tau_c+c,\\
\max(c,\tau_c,b_c)=O(\log u),\qquad
m_{\mathrm{mech}}\le(2u)^{C_1},\qquad
2^{b_c}>m_{\mathrm{mech}},\\
L_t=L_t^{\mathrm{cap},c}:=(U_t-c)_+\quad(0\le t<u),\qquad L_u=0.
\end{gathered}
\tag{RR-R25.1}
```

Here $C_1$ is the absolute effective exponent supplied by `TRA-S100`.
Define
$\operatorname{ht}(L)=\max_tL_t$,
$\operatorname{rise}(L)=\sum_t(L_{t+1}-L_t)_+$ and
$b_{\min}(I)=|I\cap\{1,\ldots,z-1\}|$ as in the cap imports.
Then these legal parents satisfy

```math
\begin{gathered}
\left\lfloor\frac{u(u-\tau_c-4)}{48}\right\rfloor
\le m_{\max}(L)<\frac{m_{\mathrm{mech}}}{4}
\le\frac{(2u)^{C_1}}4,\qquad m_{\max}(L)=\Omega(u^2),\\
\operatorname{FirstShift}(L)=b_c>\operatorname{HeadDepth}(L),\qquad
L\notin\mathcal Z_{u,z},\qquad x_L\in\mathbb Z_{(2),>0}\setminus\mathbb Z,\\
\sigma(L)=u-\tau_c=u-O(\log u),\\
\operatorname{ht}(L)=\operatorname{rise}(L)=b_{\min}(I(L))
=z-c-1=z-O(\log u),\\
|I(L)|=\frac{(u-1)(z-1)}2-O(u\log u).
\end{gathered}
\tag{RR-R25.2}
```

Every bounded rational trial is rejected at its first parent disagreement.
The valuation-class prefix tree $\mathscr T_{\mathrm{val}}$ attains

```math
\begin{gathered}
\operatorname{MinQuery}_{\mathrm{pref}}(L)
=\operatorname{QueryCost}(\mathscr T_{\mathrm{val}})
=\operatorname{LeafCost}(\mathscr T_{\mathrm{val}})
=1+\lfloor\log_2m_{\max}(L)\rfloor=\Theta(\log u),\\
\operatorname{DepthCost}(\mathscr T_{\mathrm{val}})
=3+\lfloor\log_2m_{\max}(L)\rfloor.
\end{gathered}
\tag{RR-R25.3}
```

**Proof.** `TRA-S98` gives legality, the common descendant prefix of
length $b_c$, and the stated exact cap geometry. Its first positive phase
is $\tau_c$, with $L_{\tau_c}=1$, so
$\operatorname{FirstShift}(L)=\tau_c+U_{\tau_c}-1=b_c$.
The mass identity gives
$4m_{\max}(L)<m_{\mathrm{mech}}-x_L<m_{\mathrm{mech}}<2^{b_c}$.
Therefore $\operatorname{HeadDepth}(L)<b_c$. Also $b_c\le n-3$;
thus the upper range required by `RR-R24` holds whenever $m_{\max}(L)\ge1$.
Every first disagreement is before the shared length-$b_c$ prefix ends,
and (RR-R24.5) supplies the optimal prefix tree.

`TRA-S101.1` supplies the exposure lower bound, hence the floor bound
and $m_{\max}(L)=\Omega(u^2)$. `TRA-S100.1` gives
$m_{\mathrm{mech}}\le(2u)^{C_1}$ and $\tau_c,c=O(\log u)$.
The multiplier is thus eventually positive and at most polynomial in $u$,
which proves the logarithmic costs. The support, height, rise, bottom count
and area statements are the geometry of `TRA-S98.4` with this logarithmic
choice of $c$.

Finally, `TRA-S107.2` gives
$\operatorname{Cof}_D(w(L))>2^{u-\tau_c}/(4m_{\mathrm{mech}}+1)>1$
eventually. Thus the cap has nonzero phase and a nonintegral, positive
odd-denominator root. All trials in (RR-R25.3) are actual parity trajectories
of those specified rational starts.

**Discussion.** The cap geometry, exposure growth and eventual nonzero
phase are imported facts; the added conclusion is their simultaneous
realization with optimal common-parent prefix covers. Over positive rational
parents, such covers do not force sublinear support, height, rise or bottom
count. These caps are independently excluded from the zero fiber; they do
not refute MCC or limit arguments using full-zero integrality.

## RR-R26. Disjoint Trial Inventory And Conditional Cylinder Escape

**Bound Result.** **Status: Proved conditional on the supplied survivor
population and the stated incidence and source-span hypotheses.**

Let $L\in\mathcal Z_{u,z}$, $E(I(L))\ge D$, and retain
$\operatorname{Surv}_b(L)$ and $m_{\max}(L)$ from RR-R20.
For $2\le b<n$ and $P\in\{0,1\}^b$, define

```math
\begin{gathered}
x_0:=X_0^{\mathrm{odd}}(L),\qquad
\operatorname{ent}(P):=[-3^{-|P|_1}\rho(P)]_{2^b},\\
\mathscr C_P:=\{x\in\mathbb Z:x_0<x<m_{\mathrm{mech}},
\ x\equiv\operatorname{ent}(P)\pmod{2^b}\},\\
\mathscr O_P:=\mathscr C_P\cap
\{X_j^{\mathrm{ph}}(w(L)):0\le j<n\},\qquad
C_P:=|\mathscr C_P|,\quad N_P:=|\mathscr O_P|,\\
\varnothing\ne\mathscr M\subseteq
\{m\in\operatorname{Surv}_b(L):
x_0+4m\equiv\operatorname{ent}(P)\pmod{2^b}\}.
\end{gathered}
\tag{RR-R26.1}
```

Here $\rho(P)=\sum_{j:P_j=1}2^j3^{\sum_{k>j}P_k}$, with indices
restricted to $0,\ldots,b-1$. For the unique trial child $K_m$ supplied
by RR-R18, put

```math
\begin{gathered}
y_m:=x_0+4m,\qquad y_m^+:=T^n(y_m),\qquad
M_m:=\operatorname{RemMass}_L(K_m),\\
\operatorname{Starts}(\mathscr M):=\{y_m:m\in\mathscr M\},\qquad
\operatorname{MassSpan}_L(\mathscr M)
:=\max_{m\in\mathscr M}M_m-\min_{m\in\mathscr M}M_m.
\end{gathered}
\tag{RR-R26.2}
```

Then

```math
\begin{gathered}
y_m,y_m^+\in\mathscr C_P,\qquad
y_m^+=\Lambda_{n,u}^{-1}y_m+
(1-\Lambda_{n,u}^{-1})x_0+2^{2-n}M_m,\\
\operatorname{Starts}(\mathscr M)\cap
\{X_j^{\mathrm{ph}}(w(L)):0\le j<n\}=\varnothing,\qquad
N_P+|\mathscr M|\le C_P.
\end{gathered}
\tag{RR-R26.3}
```

**Bound Result.** **Order-reversal threshold.** For $m,m'\in\mathscr M$,

```math
y_m<y_{m'},\quad y_m^+>y_{m'}^+
\Longrightarrow
M_m-M_{m'}\ge2^{n-2+b}(1+\Lambda_{n,u}^{-1}).
\tag{RR-R26.4}
```

Consequently,

```math
\begin{gathered}
\operatorname{MassSpan}_L(\mathscr M)
<2^{n-2+b}(1+\Lambda_{n,u}^{-1})\\
\Longrightarrow
\exists m\in\mathscr M:\quad
\left[
\begin{array}{l}
y_m^+\in\mathscr O_P,\quad\text{or}\\
y_m^+\in\mathscr C_P\setminus
(\mathscr O_P\cup\operatorname{Starts}(\mathscr M)),\quad\text{or}\\
y_m^+=y_m,\quad M_m=mD,\quad
0<K_m<L,\quad K_m\in\mathcal Z_{u,z}.
\end{array}
\right]
\end{gathered}
\tag{RR-R26.5}
```

The first two alternatives are respectively a parent landing and an
endpoint occupying a slot outside both recorded populations.

**Bound Result.** **Minimal-parent inventory.** Under the same strict
source-span bound,

```math
\begin{gathered}
\operatorname{MassSpan}_L(\mathscr M)
<2^{n-2+b}(1+\Lambda_{n,u}^{-1}),\\
\{J\in\mathcal Z_{u,z}:J\le L\}=\{L\},\qquad
\{y_m^+:m\in\mathscr M\}\cap\mathscr O_P=\varnothing\\
\Longrightarrow N_P+|\mathscr M|\le C_P-1.
\end{gathered}
\tag{RR-R26.6}
```

Without the minimality premise, the saturated version is

```math
\begin{gathered}
N_P+|\mathscr M|=C_P,\qquad
\{y_m^+:m\in\mathscr M\}\cap\mathscr O_P=\varnothing,\qquad
\operatorname{MassSpan}_L(\mathscr M)
<2^{n-2+b}(1+\Lambda_{n,u}^{-1})\\
\Longrightarrow
\exists m\in\mathscr M:\quad
y_m^+=y_m,\quad M_m=mD,\quad
0<K_m<L,\quad K_m\in\mathcal Z_{u,z}.
\end{gathered}
\tag{RR-R26.7}
```

**Bound Result.** **Row-only sufficient threshold.**

```math
\begin{gathered}
\operatorname{MassSpan}_L(\mathscr M)
\le S_+(I(L))<\frac u3\,2^{n-2},\\
2^b(1+\Lambda_{n,u}^{-1})\ge u/3
\Longrightarrow
\operatorname{MassSpan}_L(\mathscr M)
<2^{n-2+b}(1+\Lambda_{n,u}^{-1}).
\end{gathered}
\tag{RR-R26.8}
```

**Proof.**

1. The bounded anchored-survivor bounds RR-R21.5 give
   $x_0<y_m,y_m^+<m_{\mathrm{mech}}$. RR-R20's terminal agreement
   gives $y_m^+\equiv y_m\pmod{2^b}$, proving cylinder membership.
   The first $n$ parity bits of $y_m$ are $w(K_m)$ by RR-R18.
   Substitute $\rho(w(K_m))=Dx_0+4M_m$ into
   $2^ny_m^+=3^uy_m+\rho(w(K_m))$ to obtain the affine identity.

2. If $y_m$ were a parent state, its first $n$ parity bits would be a
   rotation of $w(L)$ and simultaneously the canonical word $w(K_m)$.
   Unique coprime maximum-walk rooting makes $w(K_m)=w(L)$.
   Also $T^n(y_m)=y_m$, so its affine fixed-point identity gives
   $y_m=x_0$, contrary to $m>0$. Parent physical states are distinct:
   a shorter state period would repeat their parity word, contrary to
   coprimality of $n,u$. The starts are distinct because $m\mapsto x_0+4m$
   is injective. Their disjoint cylinder inventories prove (RR-R26.3).

3. In a strict reversal both gaps are positive multiples of $2^b$.
   Subtraction of the affine identities gives
   $M_m-M_{m'}=
   2^{n-2}(y_m^+-y_{m'}^+
   +\Lambda_{n,u}^{-1}(y_{m'}-y_m))$.
   Both gaps are at least $2^b$, proving (RR-R26.4).

4. If neither a landing nor an outside slot occurs, all endpoints lie in
   $\operatorname{Starts}(\mathscr M)$, giving its actual finite
   self-map $F(y_m)=T^n(y_m)$. The strict source-span bound excludes
   reversals, so $F$ is nondecreasing. Iteration from its least element
   is nondecreasing and eventually constant; hence $F$ has a fixed point.
   RR-R18 then gives $M_m=mD$ and the proper nonempty full-zero child.
   This proves (RR-R26.5). Under minimality that alternative is excluded;
   if landings are excluded as well, an endpoint outside both populations
   supplies one extra cylinder element, proving (RR-R26.6).
   Under saturation there is no outside slot; the same argument proves
   (RR-R26.7) without minimality.

5. Each $M_m$ lies in $[0,S_+(I(L))]$. Apply RR-R21.1 and the stated
   dyadic inequality to obtain (RR-R26.8).

**Discussion.** No supplied import guarantees $\mathscr M\ne\varnothing$,
saturation, or absence of parent landings. Start disjointness does not
exclude endpoints from the parent orbit. Relative to RR-R21's individual
closing threshold, the row-only condition can gain at most one bit, since
$1<1+\Lambda_{n,u}^{-1}<2$; it retains its additional incidence premises.

For a possible landing state
$X_j^{\mathrm{ph}}(w(L))=x_0+4r$ in the root interval,
$r\in\mathbb Z_{>0}$, the exact mass and matching conditions are
$M_m=2^nr-3^um$ and $r\equiv m\pmod{2^{b-2}}$.
Conversely, a legal $K\le L$ attaining this mass gives
$3^u(x_0+4m)+\rho(w(K))=2^nX_j^{\mathrm{ph}}(w(L))$;
reducing this identity modulo $2^n$ gives the complete-word entrance
congruence for $w(K)$. Together with legal containment and the odd endpoint,
this gives the corresponding anchored trial by RR-R18. Its prescribed
$b$-matching is exactly the displayed congruence. For the chosen cylinder,
retain the parent's length-$b$ factor $P$ at $j$.
This is a conditional landing interface, not an exclusion of its legal
mass target.

## RR-R27. Saturated Nonlanding Failure Forces A Multiplied-Row Cycle

**Bound Result.** **Status: Proved conditional on the supplied survivor
population, minimality, saturation, and absence of parent landings.**

Retain the setting and definitions of RR-R26, without its source-span
bound. Assume

```math
\{J\in\mathcal Z_{u,z}:J\le L\}=\{L\},\qquad
N_P+|\mathscr M|=C_P,\qquad
\{y_m^+:m\in\mathscr M\}\cap\mathscr O_P=\varnothing.
\tag{RR-R27.1}
```

There exist an integer $d$ and distinct multipliers
$m_0,\ldots,m_{d-1}\in\mathscr M$ such that

```math
2\le d\le|\mathscr M|,\qquad
T^n(y_{m_s})=y_{m_{s+1}}
\quad(s\bmod d).
\tag{RR-R27.2}
```

For the concatenated word and its row,

```math
\begin{gathered}
W:=w(K_{m_0})\cdots w(K_{m_{d-1}}),\qquad
(n',u',z')=(dn,du,dz),\\
\gcd(n',u')=d>1,\qquad
D':=2^{dn}-3^{du}>1,\qquad
D'\mid\rho(W),\\
W\text{ and its positive integer orbit have least physical period }dn.
\end{gathered}
\tag{RR-R27.3}
```

The noncoprime row in (RR-R27.3) is an explicit exception to the
coprime common context; the original parent row remains unchanged.
Define its concatenated heights and reduced minimum sheet by

```math
\begin{gathered}
\widehat L_{su+t}:=K_{m_s,t}
\quad(0\le s<d,\ 0\le t<u),\qquad \widehat L_{du}:=0,\\
J_t:=\min_{0\le s<d}K_{m_s,t}\quad(0\le t\le u).
\end{gathered}
\tag{RR-R27.4}
```

Then $\widehat L$ is legal on $(du,dz)$, $w(\widehat L)=W$, and

```math
J\in\mathcal L_{u,z},\qquad J<L,\qquad
D\nmid\rho(w(J)).
\tag{RR-R27.5}
```

**Bound Result.** The necessary source-span inequalities are

```math
\operatorname{MassSpan}_L(\mathscr M)
\ge2^{n-2+b}(1+\Lambda_{n,u}^{-1}),\qquad
2^b(1+\Lambda_{n,u}^{-1})<u/3.
\tag{RR-R27.6}
```

**Proof.**

1. By RR-R26.3 the parent states and starts form disjoint subsets of
   $\mathscr C_P$. Saturation and no landing therefore put every endpoint
   in the start set. This defines its finite self-map $F=T^n$.
   A fixed point would give a proper zero child by RR-R18, contrary to
   minimality. A finite self-map has a directed cycle; its exact length
   $d$ is therefore at least two, proving (RR-R27.2).

2. Concatenate the corresponding actual $n$-step trajectories. They form
   a positive integer cycle with word $W$, length $dn$, and $du$ odd
   departures. The full affine fixed-point identity gives
   $\rho(W)=D'y_{m_0}$, proving full-$D'$ integrality.

   If the least state period were smaller by a repetition factor $q$,
   then $q\mid dn$ and $q\mid du$, hence $q\mid d$. The shorter period
   would be $(d/q)n$, contradicting exact period $d$ under $T^n$.
   Thus the least state period is $dn$. If the word itself were a proper
   power $V^q$, the same divisibility gives $q\mid d$ and
   $|V|=(d/q)n$. The affine slope of $T_V$ is
   $\Lambda_{n,u}^{-d/q}\ne1$. A fixed point of $(T_V)^q$ must equal
   the unique fixed point of $T_V$, since
   $(T_V)^q(x)-x=(a^q-1)(x-x_*)$ for slope $a$ and fixed point $x_*$.
   That would give a shorter state period, a contradiction.
   This proves the word-period assertion too.

3. On the multiplied row,
   $\lfloor(su+t)dz/(du)\rfloor=sz+U_t$; its mechanical increments
   repeat the original sequence every $u$ steps. Each constituent
   $K_{m_s}$ starts and ends at zero and obeys the legal inequalities.
   This proves legality and the word identity for $\widehat L$.
   Coordinatewise minimum preserves those same inequalities, so
   $J\in\mathcal L_{u,z}$ and $J\le L$.

   At least one constituent is proper: otherwise every $M_{m_s}=0$ and
   RR-R26.3 gives
   $y_{m_{s+1}}-x_0=\Lambda_{n,u}^{-1}(y_{m_s}-x_0)$,
   which cannot cycle with all differences positive. Thus $J<L$.
   If $J\ne0$, minimality excludes its full-zero phase; if $J=0$,
   the imported mechanical numerator is a unit modulo $D$.
   This proves (RR-R27.5).

4. A finite self-map without a fixed point cannot be nondecreasing, by
   the iteration argument in RR-R26. Hence some ordered pair reverses.
   Apply (RR-R26.4) to get the first inequality of (RR-R27.6).
   Combining it with
   $\operatorname{MassSpan}_L(\mathscr M)<(u/3)2^{n-2}$
   gives the strict second inequality.

**Discussion.** The conclusion is a conditional integer cycle on a
different, noncoprime row. Its reduced minimum sheet has nonzero phase
on the original row; it is not a proper neutral child of the parent.
The result neither contradicts the imported foundations nor supplies
the assumed saturated nonlanding population.

## RR-R28. Parent Landing Gives A Bounded First-Period Failure

**Bound Result.** **Status: Proved conditional on the supplied matched
survivor with nonempty child and parent-orbit landing.**

Retain the setting of RR-R26. Fix $m\in\mathscr M$ and assume

```math
K_m\ne0,\qquad
y_m^+=X_j^{\mathrm{ph}}(w(L))
\quad\text{for some }0\le j<n.
\tag{RR-R28.1}
```

Define the landing multiplier and the first rejected prefix by

```math
\begin{gathered}
\widehat m:=\frac{y_m^+-x_0}{4},\\
\operatorname{FirstBad}_L(a):=
\min\{N\in\{0,\ldots,n\}:
\operatorname{Par}_N(x_0+4a)\notin\operatorname{DescPref}_L(N)\}
\quad(a\in\mathbb Z_{>0}),\\
\min\varnothing:=+\infty.
\end{gathered}
\tag{RR-R28.2}
```

Then

```math
\begin{gathered}
\widehat m
=\Lambda_{n,u}^{-1}m+
(1-\Lambda_{n,u}^{-1})\frac{M_m}{D}
=\frac{3^um+M_m}{2^n},\\
1\le\widehat m\le m_{\max}(L),\qquad
\widehat m\equiv m\pmod{2^{b-2}},\\
b<\operatorname{FirstBad}_L(\widehat m)
\le n-j<n,\qquad 1\le j<n-b,\\
\widehat m\notin\operatorname{Surv}_1(L),\qquad
\widehat m\ne m.
\end{gathered}
\tag{RR-R28.3}
```

In particular the rejected candidate has the same first $b$ parity bits
as the original survivor and fails before the end of its first period.

**Proof.**

1. By RR-R26.3, $y_m^+>x_0$ and
   $y_m^+\equiv y_m=x_0+4m\pmod{2^b}$. Since $b\ge2$ and both
   states are integers, $\widehat m$ is a positive integer and has the
   stated congruence. Dividing RR-R26.3's affine identity by four after
   subtracting $x_0$ gives the two exact formulas in (RR-R28.3).

2. Since $0<K_m\le L$, its removed mass satisfies
   $0\le M_m\le E(I(L))$: the unchanged child has mass zero, and
   every proper nonempty child is covered by the exposure maximum.
   Both $m$ and $M_m/D$ are at most $E(I(L))/D$.
   The displayed convex combination therefore gives
   $\widehat m\le E(I(L))/D$, and its integrality yields
   $\widehat m\le\lfloor E(I(L))/D\rfloor=m_{\max}(L)$.

3. The strict inequality $y_m^+>x_0$ excludes the root phase $j=0$.
   The canonical lower ballot barrier and coprimality give
   $n|w(L)[0:j]|_1-uj>0$ for $0<j<n$.
   Starting at the landing state, the next $n-j$ bits are the parent
   suffix $w(L)[j:n]$, whose one-count obeys

   ```math
   n|w(L)[j:n]|_1-u(n-j)
   =-\bigl(n|w(L)[0:j]|_1-uj\bigr)<0.
   \tag{RR-R28.4}
   ```

   Thus that prefix violates the lower barrier in RR-R23.2, so
   $\operatorname{FirstBad}_L(\widehat m)\le n-j<n$.

   On the other hand, $b$-matching gives
   $\operatorname{Par}_b(x_0+4\widehat m)
   =\operatorname{Par}_b(y_m)=w(K_m)[0:b]$.
   This is a legal descendant prefix, as are all its shorter prefixes.
   Hence $\operatorname{FirstBad}_L(\widehat m)>b$, also proving
   $j<n-b$.

4. Any multiplier in $\operatorname{Surv}_1(L)$ has a complete legal
   first-period descendant word by RR-R18. Its prefixes cannot fail
   the corridor. Therefore $\widehat m\notin\operatorname{Surv}_1(L)$.
   Since $m\in\operatorname{Surv}_b(L)\subseteq\operatorname{Surv}_1(L)$,
   the two multipliers differ.

**Bound Result.** **Rational-domain extension.** Explicitly replace the
full-zero survivor hypotheses by

```math
\begin{gathered}
L\in\mathcal L_{u,z},\quad 1\le m\le m_{\max}(L),\quad
2\le b<n,\quad 0<K\le L,\\
x_L=\rho(w(L))/D,\quad y=x_L+4m,\quad y^+=T^n(y),\\
\operatorname{Par}_n(y)=w(K),\quad
\operatorname{Par}_b(y^+)=\operatorname{Par}_b(y),\quad
 y^+=X_j^{\mathrm{ph}}(w(L))\quad(0\le j<n).
\end{gathered}
\tag{RR-R28.5}
```

Define $\operatorname{FirstBad}_L$ by (RR-R28.2) with $x_L$ in place
of $x_0$, and let $M_K=\operatorname{RemMass}_L(K)$. Then

```math
\begin{gathered}
\widehat m:=\frac{y^+-x_L}{4}
=\frac{3^um+M_K}{2^n}\in[1,m_{\max}(L)]_{\mathbb Z},\\
\widehat m\equiv m\pmod{2^{b-2}},\quad \widehat m\ne m,\quad
b<\operatorname{FirstBad}_L(\widehat m)\le n-j<n,\quad
1\le j<n-b.
\end{gathered}
\tag{RR-R28.6}
```

**Proof of the extension.** The affine formula makes $\widehat m$
dyadic. Matching gives
$\widehat m-m\in2^{b-2}\mathbb Z_{(2)}$, so
$\widehat m\in\mathbb Z[1/2]\cap\mathbb Z_{(2)}=\mathbb Z$
and gives the stated congruence. Its convex expression from (RR-R28.3)
is positive and at most $E(I(L))/D$. The parent-suffix ballot argument
and the admitted first $b$ bits give the same rejection bounds.
The original candidate has the complete legal word $w(K)$, so it differs
from the rejected candidate.

**Discussion.** The nonempty-child hypothesis is used for the bounded
range, not for integrality or the rotated-prefix rejection.
If $K_m=0$, then $M_m=S_+(I(L))$ rather than a mass bounded by $E(I(L))$.
The same formulas give a positive integer $\widehat m<S_+(I(L))/D$
and the same strict first-period rejection, but the proof above does not
put it in $[1,m_{\max}(L)]$. No realized empty-child landing outside that
range is asserted. The parity calculation for terminal oddness alone
($b=1$) yields only $(y_m^+-x_0)/4\in\tfrac12\mathbb Z$; the integer
landing multiplier above uses $b\ge2$. Distinct landing trials are not
asserted to have distinct endpoints or distinct failed multipliers.

The rational extension does not put the entire parent orbit into a single
translated integer lattice. The landing-to-failure implication is therefore
not an obstruction unique to the full-zero branch.

## RR-R29. Exposure And Root-Loss Constraints From Edit Packing

**Bound Result.** **Status: Proved.** Retain (RR-C.1)–(RR-C.6). For
$0\ne L\in\mathcal L_{u,z}$ define the following quantities locally:

```math
\begin{gathered}
x_L=\rho(w(L))/D,\qquad
\operatorname{RootLoss}(L)
:=m_{\mathrm{mech}}-x_L
=\frac{4S_+(I(L))}{D}
=\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)}D,\\
r:=\min\{t:L_t>0\},\qquad
s:=\operatorname{FirstShift}(L),\qquad
\sigma:=\sigma(L),\\
\ell_0:=\min\{\ell\in\mathbb Z_{\ge1}:2^\ell\ge2m_{\mathrm{mech}}\}.
\tag{RR-R29.1}
\end{gathered}
```

Import $\operatorname{EditEnt}$ and zero-height packing from
[DX-R18.1, .3–.4](../../../direct-exclusion/preimage-cover/results/DX-factor-results.md#dx-r18--mechanical-edit-incidence-packing); its polynomial calibration `DX-R18.7` is used
only for (RR-R29.9). All cap operators below are local to this result.

For every such nonzero legal profile,

```math
\begin{gathered}
L_r=1,\quad a_{r-1}=1,\quad s=r+U_r-1,\quad
\sigma\le u-r,\quad
\operatorname{rise}(L)\le\min\{\sigma,z-U_r\},\\
\operatorname{RootLoss}(L)>
\max\left\{
\frac{\sigma}{12(\Lambda_{n,u}-1)},
\frac{\operatorname{rise}(L)}{9(\Lambda_{n,u}-1)}
\right\}.
\tag{RR-R29.2}
\end{gathered}
```

On the exposed domain,

```math
\begin{gathered}
E(I(L))\ge D\Longrightarrow\sigma\ge2,\\
\frac{E(I(L))}{D}>
\max\left\{
\frac{\sigma-1}{48(\Lambda_{n,u}-1)},
\frac{\operatorname{rise}(L)-1}{36(\Lambda_{n,u}-1)}
\right\}.
\tag{RR-R29.3}
\end{gathered}
```

**Bound Result. Finite exposure and root-loss test.** For $E(I(L))\ge D$
retain $m_{\max}(L)=\lfloor E(I(L))/D\rfloor$ and put

```math
\begin{aligned}
\operatorname{SuppCap}(L)
&:=\min\left\{
u-r,\,
\left\lceil48(\Lambda_{n,u}-1)(m_{\max}(L)+1)\right\rceil,\,
\left\lceil12(\Lambda_{n,u}-1)\operatorname{RootLoss}(L)\right\rceil-1
\right\},\\
\operatorname{RiseCap}(L)
&:=\min\left\{
\operatorname{SuppCap}(L),\ z-U_r,\,
\left\lceil36(\Lambda_{n,u}-1)(m_{\max}(L)+1)\right\rceil,\,
\left\lceil9(\Lambda_{n,u}-1)\operatorname{RootLoss}(L)\right\rceil-1
\right\}.
\tag{RR-R29.4}
\end{aligned}
```

Then

```math
\begin{gathered}
2\le\sigma\le\operatorname{SuppCap}(L)\le u-r,\qquad
1\le\operatorname{rise}(L)\le\operatorname{RiseCap}(L),\\
L\in\mathcal Z_{u,z},\quad 2\ell_0<n\Longrightarrow\\
u-\operatorname{SuppCap}(L)
\le(2\ell_0+1)\,
2^{\ell_0\operatorname{EditEnt}\left(
\operatorname{RiseCap}(L)/(u-\operatorname{SuppCap}(L))\right)}.
\tag{RR-R29.5}
\end{gathered}
```

A strict reverse packing inequality excludes that legal parent from
$\mathcal Z_{u,z}$.

**Bound Result. Cheap-prefix first-shift test.** Assume

```math
1\le m_{\max}(L)<2^{n-2},\qquad
m_{\max}(L)<2^{s-2},
```

and define

```math
\begin{aligned}
\operatorname{SuppCap}_{\mathrm{head}}(L)
&:=\min\{u-r,\ \lceil12(\Lambda_{n,u}-1)2^s\rceil\},\\
\operatorname{RiseCap}_{\mathrm{head}}(L)
&:=\min\{\operatorname{SuppCap}_{\mathrm{head}}(L),\ z-U_r,
\ \lceil9(\Lambda_{n,u}-1)2^s\rceil\}.
\tag{RR-R29.6}
\end{aligned}
```

Then

```math
\begin{gathered}
\sigma\le\operatorname{SuppCap}_{\mathrm{head}}(L),\qquad
\operatorname{rise}(L)\le\operatorname{RiseCap}_{\mathrm{head}}(L),\\
L\in\mathcal Z_{u,z},\quad 2\ell_0<n\Longrightarrow\\
u-\operatorname{SuppCap}_{\mathrm{head}}(L)
\le(2\ell_0+1)\,
2^{\ell_0\operatorname{EditEnt}\left(
\operatorname{RiseCap}_{\mathrm{head}}(L)/
(u-\operatorname{SuppCap}_{\mathrm{head}}(L))\right)}.
\tag{RR-R29.7}
\end{gathered}
```

**Bound Result. Uniform asymptotic exclusions.** Define

```math
\operatorname{EditEnt}(p_\circ)=\frac{10}{143},\qquad
0<p_\circ<\frac13,\qquad
\eta_\circ:=\frac{p_\circ}{9+12p_\circ}\in(0,1/39).
\tag{RR-R29.8}
```

The entropy equation has a unique solution. Import the CC-R11 estimate,
under $n\log2-u\log3>0$,
$D>2^n/(1000n^{13.3})$, as quoted in `RR-R21` and used in `DX-R18.7`.
For every fixed $0<\eta<\eta_\circ$, there exists
$\operatorname{RowCutoff}(\eta)$ such that every common row with
$u\ge\operatorname{RowCutoff}(\eta)$ satisfies

```math
\begin{gathered}
L\in\mathcal Z_{u,z}
\Longrightarrow
(\Lambda_{n,u}-1)\operatorname{RootLoss}(L)>\eta u,\\
L\in\mathcal Z_{u,z},\quad E(I(L))\ge D,\quad
m_{\max}(L)<2^{\operatorname{FirstShift}(L)-2}
\Longrightarrow
(\Lambda_{n,u}-1)2^{\operatorname{FirstShift}(L)}>\eta u.
\tag{RR-R29.9}
\end{gathered}
```

No exposure or ER hypothesis is required for the first implication.

**Bound Result. Nonempty arithmetic root fiber.** On every common row,
without a lower bound on $u$,

```math
\begin{gathered}
L\in\mathcal L_{u,z},\quad
1\le m_{\max}(L)<2^{n-2},\quad
m_{\max}(L)<2^{s-2},\quad s=\operatorname{FirstShift}(L),\\
0<\eta<\eta_\circ,\qquad
(\Lambda_{n,u}-1)2^s\le\eta u\\
\Longrightarrow\operatorname{RootFib}(L)\ne\varnothing.
\tag{RR-R29.10}
\end{gathered}
```

Here $\operatorname{RootFib}$ is exactly the progression in `RR-R24.6`.
On the sufficiently large rows of (RR-R29.9), the same hypotheses imply
$L\notin\mathcal Z_{u,z}$ despite this nonempty arithmetic progression.

**Proof.**

1. Before first support the profile is zero. Legality forces
   $L_r=1$ and $a_{r-1}=1$; strictly increasing odd positions give
   $s=r+U_r-1$. A positive height increase is one and ends at a supported
   phase. Its possible endpoints are $r,\ldots,u-1$, with
   $a_{t-1}=1$, numbering
   $U_{u-1}-U_{r-1}=(z-1)-(U_r-1)=z-U_r$.
   This proves the geometric bounds in (RR-R29.2).

2. Each such increase supplies a distinct first-level ambient minimal
   cell: its gap lies in $\{1,\ldots,z-1\}$. By `OAC-R19.9` its mass
   is strictly greater than $3^u/36$. Hence
   $S_+(I(L))>\operatorname{rise}(L)3^u/36$.
   Subtracting the lightest minimal cell leaves at least
   $\operatorname{rise}(L)-1$ such contributions. If there is only one
   rise, the required exposed inequality is $E>0$. Together with
   `TRA-S125.1`–`.2` and
   $\operatorname{RootLoss}(L)=4S_+(I(L))/D$, these prove
   (RR-R29.2)–(RR-R29.3). A profile supported at a single phase has
   height one and a singleton ideal, so exposure implies $\sigma\ge2$.

3. The floor identity gives
   $E(I(L))<(m_{\max}(L)+1)D$. Combining it with (RR-R29.3) and using
   integer rounding gives the two exposure terms in (RR-R29.4): for
   example, $\sigma-1<48(\Lambda_{n,u}-1)(m_{\max}(L)+1)$ implies
   $\sigma\le\lceil48(\Lambda_{n,u}-1)(m_{\max}(L)+1)\rceil$.
   The strict root-loss bounds round to the displayed
   ceiling-minus-one terms. Thus the first line of (RR-R29.5) holds.
   In particular $u-\operatorname{SuppCap}(L)\ge r>0$.
   On a zero, `DX-R18.4` gives

   ```math
   u-\sigma\le(2\ell_0+1)
   2^{\ell_0\operatorname{EditEnt}(\operatorname{rise}(L)/(u-\sigma))}.
   ```

   Substitute $u-\sigma\ge u-\operatorname{SuppCap}(L)$ and
   $\operatorname{rise}(L)\le\operatorname{RiseCap}(L)$, using
   monotonicity of $\operatorname{EditEnt}$, to prove (RR-R29.5).
   Cheapness gives the integer inequality
   $m_{\max}(L)+1\le2^{s-2}$. Dropping the root-loss terms proves
   (RR-R29.6)–(RR-R29.7) in the same way.

4. `DX-R18.7` supplies
   $\ell_0\le(143/10)\log_2n+O(1)$ uniformly, so $2\ell_0<n$
   eventually. Suppose along unbounded common rows a cheap zero obeyed
   $(\Lambda_{n,u}-1)2^s\le\eta u$. Since $s<n$, its cheapness also
   implies $m_{\max}(L)<2^{n-2}$. The head caps give
   $\sigma\le12\eta u+1$ and
   $\operatorname{rise}(L)\le9\eta u+1$. Therefore

   ```math
   u-\sigma\ge(1-12\eta)u-1,\qquad
   \limsup\frac{\operatorname{rise}(L)}{u-\sigma}
   \le\frac{9\eta}{1-12\eta}<p_\circ.
   ```

   Since $u<n<2u$, the logarithm of the packing bound has left side
   $\log_2n+O(1)$ and right side at most
   $[(143/10)\operatorname{EditEnt}(9\eta/(1-12\eta))+o(1)]\log_2n$.
   The coefficient is strictly below one, a contradiction. This proves
   the second implication of (RR-R29.9). If instead
   $(\Lambda_{n,u}-1)\operatorname{RootLoss}(L)\le\eta u$,
   (RR-R29.2) gives the sharper strict bounds
   $\sigma<12\eta u$ and $\operatorname{rise}(L)<9\eta u$; the same
   contradiction proves the first implication. Continuity and strict
   monotonicity of $\operatorname{EditEnt}$ on $(0,1/3)$ give the unique
   threshold, and $p_\circ<1/3$ gives $\eta_\circ<1/39$.

5. The mechanical weights obey $\omega_t>3^u/6$ by the calculation
   in `TRA-S125`, so $m_{\mathrm{mech}}>u/[6(\Lambda_{n,u}-1)]$.
   Set $h=3+\lfloor\log_2m_{\max}(L)\rfloor$ and
   $e=\operatorname{ent}(w(0)[0:h])$. Cheapness gives $h\le s$ and

   ```math
   e+4m_{\max}(L)<2^h+2^s\le2^{s+1}
   \le\frac{2\eta u}{\Lambda_{n,u}-1}
   <\frac{u}{6(\Lambda_{n,u}-1)}<m_{\mathrm{mech}}.
   ```

   The strict comparison uses $\eta<\eta_\circ<1/12$.
   `RR-R24.7` proves (RR-R29.10).

**Discussion.** These are necessary zero-parent restrictions and exclusions
when their strict reverse inequalities hold. The nonempty progression in
(RR-R29.10) supplies no legal realization or integer orbit. Passing the
packing tests does not assert occupancy of the surviving class, a neutral
child, or MCC; the full cheap-prefix class is not excluded. No finite
numerical cutoff is asserted for (RR-R29.9).

## Local Context For RR-R30–RR-R32

Retain the canonical RR common context and the operators of RR-R20, RR-R23, RR-R24, RR-R26 and RR-R28. For these three results only, write

```math
\begin{gathered}
L\in\mathcal Z_{u,z},\qquad E(I(L))\ge D,\qquad
x_0=X_0^{\mathrm{odd}}(L),\qquad
S_L=S_+(I(L)),\quad E_L=E(I(L)),\\
2\le b<n,\quad P\in\operatorname{DescPref}_L(b),\qquad
\operatorname{Gap}_b=2^{b-2},\quad
\operatorname{MassStep}_b=2^{n-2+b}=2^n\operatorname{Gap}_b.
\end{gathered}
\tag{RR-LC.1}
```

The new operators are local cylinder spacing and mass-defect spacing; neither is a cofactor. Retain $\mathscr C_P,\mathscr O_P,C_P,N_P$ from RR-R26 and set

```math
\begin{aligned}
\mathscr A_P&=\{m\in[1,m_{\max}(L)]_{\mathbb Z}:
  \operatorname{Par}_b(x_0+4m)=P\},& A_P&=|\mathscr A_P|,\\
\mathscr A_{P,d}&=\{m\in\mathscr A_P:
  \operatorname{Par}_d(x_0+4m)\in\operatorname{DescPref}_L(d)\},&
  A_{P,d}&=|\mathscr A_{P,d}|\quad(b\le d\le n-1),\\
\mathscr F_P&=\{m\in\mathscr A_P:b<\operatorname{FirstBad}_L(m)<n\},&F_P&=|\mathscr F_P|,\\
\mathscr H_P&=\{m\in\mathscr A_P:x_0+4m\in\mathscr O_P\},&H_P&=|\mathscr H_P|.
\end{aligned}
\tag{RR-LC.2}
```

For a supplied population

```math
\mathscr M\subseteq\mathscr A_P\cap\operatorname{Surv}_b(L),\qquad
M_m=\operatorname{RemMass}_L(K_m),\qquad
\operatorname{NextMult}_L(m)=\frac{T^n(x_0+4m)-x_0}{4},
\tag{RR-LC.3}
```

the population may be empty in RR-R30. RR-R31 and RR-R32 require it nonempty. Minimality and the nonempty-child condition are imposed only where stated. In this local context, RR-R23 gives that $\mathscr A_P$ is an interval of consecutive points in one residue class modulo $\operatorname{Gap}_b$.

## RR-R30. Parent Overlap, Late-Prefix Capacity And Exact Vacancy

**Bound Result. Status: Proved.** For $b\le d\le n-1$,

```math
\begin{gathered}
A_{P,d}=\sum_{\substack{V\in\operatorname{DescPref}_L(d)\\V[0:b]=P}}
\#\bigl([1,m_{\max}(L)]_{\mathbb Z}\cap
(\operatorname{MultRes}_{L,d}(V)+2^{d-2}\mathbb Z)\bigr),\\
\mathscr F_P=\mathscr A_P\setminus\mathscr A_{P,n-1},\qquad
F_P=A_P-A_{P,n-1},\qquad
\mathscr H_P\subseteq\mathscr F_P,\\
A_P+N_P-H_P\le C_P,\qquad
\boxed{N_P+A_{P,n-1}\le C_P.}
\end{gathered}
\tag{RR-R30.1}
```

Define

```math
\operatorname{OuterVac}_P=
\#\bigl(\mathscr C_P\setminus
(\mathscr O_P\cup\{x_0+4m:m\in\mathscr A_P\})\bigr).
```

Then every supplied population in (RR-LC.3) obeys

```math
\begin{gathered}
\boxed{C_P-N_P-|\mathscr M|
=A_P-|\mathscr M|-H_P+\operatorname{OuterVac}_P,}\\
A_P-|\mathscr M|-H_P\ge0,\qquad\operatorname{OuterVac}_P\ge0,\\
N_P+|\mathscr M|=C_P\Longrightarrow
\left\{\begin{aligned}
\mathscr A_P\setminus\mathscr M&=\mathscr H_P=\mathscr F_P,\\
\mathscr A_{P,n-1}&=\mathscr M,\qquad\operatorname{OuterVac}_P=0.
\end{aligned}\right.
\end{gathered}
\tag{RR-R30.2}
```

**Bound Result. Depth-sensitive capacity.** Put
```math
N^{\mathrm{bad}}_{P,d}
=\#\{X\in\mathscr O_P:\operatorname{Par}_d(X)\notin\operatorname{DescPref}_L(d)\}.
```
Then
```math
\begin{gathered}
N^{\mathrm{bad}}_{P,d}+A_{P,d}\le C_P,\\
N^{\mathrm{bad}}_{P,d}\ge
\#\{j:n-d\le j<n,\ X_j^{\mathrm{ph}}(w(L))\in\mathscr O_P\}.
\end{gathered}
\tag{RR-R30.3}
```

**Derivation.**

1. RR-R23's disjoint prefix progressions give the population formula. A legal prefix extends only through legal earlier prefixes; thus failure before depth $n$ is equivalent to failure by depth $n-1$.
2. If $x_0+4m=X_j^{\mathrm{ph}}$ with $m\in\mathscr H_P$, then $j\ne0$. Canonical legality and coprimality give
   ```math
   n|w(L)[0:j]|_1-uj>0,
   \quad n|w(L)[j:n]|_1-u(n-j)<0.
   ```
   The parent suffix therefore violates the lower barrier by depth $n-j<n$. Its first $b$ bits are legal, so its first failure is after $b$. This proves $\mathscr H_P\subseteq\mathscr F_P$, by the same ballot argument used in RR-R28.
3. Every bounded start is in $\mathscr C_P$: $x_0<x_0+4m\le x_0+4m_{\max}<x_0+4S_L/D=m_{\mathrm{mech}}$. Their overlap with the parent inventory has exactly $H_P$ elements. Inclusion–exclusion and $H_P\le A_P-A_{P,n-1}$ prove (RR-R30.1).
4. RR-R26 makes survivor starts disjoint from all parent states; the empty population is trivial. Partition the cylinder into parent states, other bounded starts, and outer vacancies to obtain (RR-R30.2). Under saturation both nonnegative terms vanish, and
   $\mathscr H_P\subseteq\mathscr F_P\subseteq\mathscr A_P\setminus\mathscr M$ yields the exact identities.
5. Parent states failing by depth $d$ cannot equal bounded starts passing that depth, proving the first line of (RR-R30.3). A parent phase $j\ge n-d$ fails by $n-j\le d$, proving the second.

**Discussion.** No survivor occupancy, saturation, or capacity violation is asserted. The exact joint counting is a corollary of RR-R23/R26 and RR-R28's ballot argument; it is not a new parity-coding principle.

## RR-R31. Adjacent Successors And The Unique External Double Fiber

**Bound Result. Status: Proved conditional on the stated population and mass regime.** Add

```math
\{J\in\mathcal Z_{u,z}:J\le L\}=\{L\},\quad
\varnothing\ne\mathscr M\subseteq\mathscr A_P\cap\operatorname{Surv}_b(L),\quad
K_m\ne0\ (m\in\mathscr M),\quad
E_L<2\operatorname{MassStep}_b.
\tag{RR-R31.1}
```

Then

```math
\begin{gathered}
\operatorname{NextMult}_L(m)=\frac{3^um+M_m}{2^n}\in\mathscr A_P,\\
\operatorname{NextMult}_L(m)\in\{m-\operatorname{Gap}_b,m+\operatorname{Gap}_b\},\\
\operatorname{NextMult}_L(m)=m+\operatorname{Gap}_b
\Longrightarrow M_m=Dm+\operatorname{MassStep}_b,\quad Dm\le E_L-\operatorname{MassStep}_b,\\
\operatorname{NextMult}_L(m)=m-\operatorname{Gap}_b
\Longrightarrow M_m=Dm-\operatorname{MassStep}_b,\quad Dm\ge\operatorname{MassStep}_b.
\end{gathered}
\tag{RR-R31.2}
```

Every upward source is strictly less than every downward source. Every endpoint fiber has at most two elements. A double fiber at $\widehat m$ has precisely

```math
\begin{gathered}
\widehat m-\operatorname{Gap}_b,\ \widehat m+\operatorname{Gap}_b\in\mathscr M,\\
M_{\widehat m-\operatorname{Gap}_b}=D\widehat m+3^u\operatorname{Gap}_b,\qquad
M_{\widehat m+\operatorname{Gap}_b}=D\widehat m-3^u\operatorname{Gap}_b,\\
\operatorname{MassSpan}_L(\mathscr M)\ge2\cdot3^u\operatorname{Gap}_b.
\end{gathered}
\tag{RR-R31.3}
```

Among endpoints in $\mathscr A_P\setminus\mathscr M$, at most one fiber is double. In particular,

```math
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\operatorname{Gap}_b
\Longrightarrow\operatorname{NextMult}_L|_{\mathscr M}\text{ is injective}.
\tag{RR-R31.4}
```

**Bound Result. Landing capacity.** Put

```math
\mathscr M_{\mathrm{hit}}=\{m\in\mathscr M:T^n(x_0+4m)\in\mathscr O_P\},\qquad
\mathscr T_{\mathrm{hit}}=\{\operatorname{NextMult}_L(m):m\in\mathscr M_{\mathrm{hit}}\}.
```

There is $\epsilon_{\mathrm{hit}}\in\{0,1\}$ such that

```math
\begin{gathered}
\mathscr T_{\mathrm{hit}}\subseteq\mathscr H_P\subseteq\mathscr F_P,\qquad
|\mathscr T_{\mathrm{hit}}|=|\mathscr M_{\mathrm{hit}}|-\epsilon_{\mathrm{hit}}\le H_P\le F_P,\\
A_{P,n-1}+|\mathscr M_{\mathrm{hit}}|-\epsilon_{\mathrm{hit}}\le A_P,\\
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\operatorname{Gap}_b
\Longrightarrow\epsilon_{\mathrm{hit}}=0.
\end{gathered}
\tag{RR-R31.5}
```

**Bound Result. Row-only collision exclusion.** Under the same population hypotheses,

```math
u\Lambda_{n,u}\le3\cdot2^{b+1}
\Longrightarrow
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\operatorname{Gap}_b
<(2^n+3^u)\operatorname{Gap}_b.
\tag{RR-R31.6}
```

The displayed row condition also implies $E_L<2\operatorname{MassStep}_b$, so it can replace that condition in (RR-R31.1). For the local choice $B=\operatorname{CloseBits}(u)\ge3$, $b=B-1$,

```math
\begin{gathered}
S_L<2\operatorname{MassStep}_b,\\
\Lambda_{n,u}-1\le1/u,\quad u<3\cdot2^B
\Longrightarrow\text{the conclusion of (RR-R31.6).}
\end{gathered}
\tag{RR-R31.7}
```

The sufficient implication in the second line does not cover $u=3\cdot2^B$.

**Bound Result. Separate empty-child exception.** For any bounded $m\in\mathscr A_P\cap\operatorname{Surv}_b(L)$ with $K_m=0$, assume $S_L<2\operatorname{MassStep}_b$, and put $\delta_L=S_L-E_L>0$. Then

```math
\begin{gathered}
S_L=Dm+\operatorname{MassStep}_b,\quad
\operatorname{NextMult}_L(m)=m+\operatorname{Gap}_b,\\
\text{at most one such empty-child source exists},\\
\operatorname{NextMult}_L(m)\le m_{\max}(L)
\iff\delta_L\le3^u\operatorname{Gap}_b.
\end{gathered}
\tag{RR-R31.8}
```

If the endpoint is outside the bounded range, it is the immediately following cylinder point. This statement does not require minimality. It does not license dropping the empty-child source while retaining saturation.

**Bound Result. Observation costs.** Retain (RR-R31.1), additionally $m_{\max}(L)<2^{n-2}$, and use exactly RR-R24's zero observation model. Define

```math
\operatorname{HitLeaf}_L(\mathscr M)
=\#\{\operatorname{Par}_{\operatorname{FirstBad}_L(\widehat m)}(x_0+4\widehat m):
\widehat m\in\mathscr T_{\mathrm{hit}}\}.
```

Every complete zero-model tree $\mathscr T$ satisfies

```math
\begin{gathered}
\operatorname{QueryCost}(\mathscr T)
\ge\sum_{d=2}^{\operatorname{HeadDepth}(L)}\operatorname{PrefCnt}_L(d)
+(b+1)|\mathscr M|,\\
\operatorname{LeafCost}(\mathscr T)\ge|\mathscr M|+\operatorname{HitLeaf}_L(\mathscr M).
\end{gathered}
\tag{RR-R31.9}
```

**Derivation.**

1. Terminal matching gives $\operatorname{NextMult}_L(m)\in\mathbb Z$ and its congruence to $m$ modulo $\operatorname{Gap}_b$. The affine formula in (RR-R31.2) is RR-R26. For nonempty children, $0\le M_m\le E_L$; its convex form with coefficients $3^u/2^n$ and $D/2^n$ gives a positive value at most $E_L/D$, hence an integer in $[1,m_{\max}(L)]$. This is RR-R28's boundedness argument without the unused landing assumption.
2. The defect $M_m-Dm=2^n(\operatorname{NextMult}_L(m)-m)$ is a multiple of $\operatorname{MassStep}_b$, of magnitude strictly below twice that spacing. A zero defect gives a proper nonempty full-zero child, contradicting minimality. The two remaining cases give (RR-R31.2). The upward-source bound is strictly below the downward-source bound because $E_L<2\operatorname{MassStep}_b$.
3. A common endpoint can only have sources one step to either side; substitution gives (RR-R31.3). If two distinct external endpoints were both double, order their values $\widehat m<\widehat m'$. The upward source $\widehat m'-\operatorname{Gap}_b$ precedes the downward source $\widehat m+\operatorname{Gap}_b$, so their endpoint difference is a positive multiple of $\operatorname{Gap}_b$ less than twice that spacing. It is exactly one spacing, making both endpoints source indices, a contradiction. A span below the exact double-fiber span excludes all collisions, proving (RR-R31.4).
4. RR-R26 makes parent landings external; RR-R28 and RR-R30 put their targets in $\mathscr H_P\subseteq\mathscr F_P$. The unique possible double fiber gives (RR-R31.5).
5. RR-R21.1 gives
   ```math
   \operatorname{MassSpan}_L(\mathscr M)\le E_L<S_L<\frac u3\,2^{n-2}.
   ```
   The row condition in (RR-R31.6) is exactly $(u/3)2^{n-2}\le2\cdot3^u\operatorname{Gap}_b$. The latter is strictly less than both $(2^n+3^u)\operatorname{Gap}_b$ and $2\operatorname{MassStep}_b$. For $b=B-1$, $2^B\ge u/3$ yields the first line of (RR-R31.7). Under its second-line hypotheses, $u\Lambda\le u+1\le3\cdot2^B$, proving the claim.
6. For an empty child, $M_m=S_L>E_L\ge Dm$. Its positive defect is a multiple of $\operatorname{MassStep}_b$ strictly below twice that value, so it equals one spacing. This uniquely determines $m$. Also
   $D\operatorname{NextMult}_L(m)=S_L-3^u\operatorname{Gap}_b$; comparison with $E_L$ proves (RR-R31.8).
7. Equal masses for distinct sources in (RR-R31.2) would imply $D\mid2\operatorname{MassStep}_b$, impossible for odd $D>1$. Thus their children, and first full words, are distinct. Their returns differ from their starts by exactly $\pm2^b$, so they match for exactly $b$ bits and first disagree at return bit $b$. In RR-R24's model each requires distinct occupied query nodes at depths $n,\ldots,n+b$. The imported head nodes have depth less than $n$ under the stated multiplier bound. Their rejecting leaves are distinct and lie beyond the first word; the distinct first-failure prefixes of landed targets lie before depth $n$ and cannot be prefixes of any legal source word. This proves (RR-R31.9).

**Discussion.** The generic collision estimate $1+\lfloor\operatorname{MassSpan}/(3^u\operatorname{Gap}_b)\rfloor$ is the interval-width principle of DX-R9. The extra conclusion here uses adjacent displacement and the direction ordering. All equations concern actual endpoints; DX-R8's free-quotient condition is not silently assumed. Observation costs retain RR-R24's uncontracted next-bit trees and do not bound unrestricted proof complexity. No nonempty population is supplied by these statements.

## RR-R32. Run Incidence, Forced Double Landing And A Scoped Counting Limit

**Bound Result. Status: Proved conditional on the stated population and span.** Retain (RR-R31.1). Let $\operatorname{RunCnt}_b(\mathscr M)$ count its maximal $\operatorname{Gap}_b$-consecutive runs. If

```math
\operatorname{MassSpan}_L(\mathscr M)<(2^n+3^u)\operatorname{Gap}_b,
\tag{RR-R32.1}
```

each run has one direction and exactly one endpoint outside $\mathscr M$. For some $\epsilon_{\mathrm{out}}\in\{0,1\}$,

```math
\operatorname{RunCnt}_b(\mathscr M)-\epsilon_{\mathrm{out}}
\le A_P-|\mathscr M|.
\tag{RR-R32.2}
```

If $\operatorname{RunCnt}_b(\mathscr M)=A_P-|\mathscr M|+1$, then every missing candidate is an exit target, precisely one exit target is double, and

```math
2\cdot3^u\operatorname{Gap}_b
\le\operatorname{MassSpan}_L(\mathscr M)
<(2^n+3^u)\operatorname{Gap}_b.
\tag{RR-R32.3}
```

**Bound Result. Saturated incidence and its exclusion.** If additionally $N_P+|\mathscr M|=C_P$, the missing candidates are exactly $\mathscr H_P=\mathscr F_P$. Hence

```math
\operatorname{RunCnt}_b(\mathscr M)=H_P+1
\Longrightarrow
\begin{cases}
\text{every failed candidate is a parent landing target},\\
\text{exactly one has two incoming landing sources},\\
\text{every other failed candidate has one incoming landing source}.
\end{cases}
\tag{RR-R32.4}
```

The equality premise is equivalent to all missing candidates being isolated and both ends of $\mathscr A_P$ belonging to $\mathscr M$. For the unique double target $\widehat m$, (RR-R31.3) holds, and its parent phase obeys

```math
b<\operatorname{FirstBad}_L(\widehat m)\le n-j<n,\qquad1\le j<n-b.
\tag{RR-R32.5}
```

If instead the collision-exclusion condition (RR-R31.4) holds, then

```math
\begin{gathered}
\operatorname{RunCnt}_b(\mathscr M)\le A_P-|\mathscr M|,\\
N_P+|\mathscr M|=C_P
\Longrightarrow\operatorname{RunCnt}_b(\mathscr M)\le H_P.
\end{gathered}
\tag{RR-R32.6}
```

In particular, RR-R31.6 or RR-R31.7's sufficient near-critical condition excludes the saturated pattern in (RR-R32.4), conditional on the supplied nonempty, nonempty-child population.

**Derivation.**

1. All upward sources precede all downward sources by RR-R31. A mixed-direction consecutive run would contain adjacent sources moving toward one another. Their masses differ by
   ```math
   2\operatorname{MassStep}_b-D\operatorname{Gap}_b
   =(2^n+3^u)\operatorname{Gap}_b,
   ```
   contradicting (RR-R32.1). Each uniform run has one exit; all other edges stay within that run. Bounded successor membership puts every exit at a missing candidate.
2. RR-R31 permits at most one double external endpoint. Thus the number of distinct exits is $\operatorname{RunCnt}_b-\epsilon_{\mathrm{out}}$. Every subset of a finite arithmetic progression satisfies $\operatorname{RunCnt}_b\le A_P-|\mathscr M|+1$. At equality, (RR-R32.2) forces one double exit and use of every missing candidate; RR-R31.3 gives its mass span. Equality in the elementary run bound has exactly the stated isolated-interior-gap form.
3. RR-R30 identifies all missing candidates with failed parent states under saturation. Their exit multiplicities therefore become landing multiplicities, and RR-R28 gives (RR-R32.5). When collisions are excluded, the exits are distinct, proving (RR-R32.6). The smaller span also implies (RR-R32.1).

### Scoped affine counting family

**Bound Result. Status: Proved in the following relaxation, not as an orbit realization.** Retain a positive coprime row with $3^u>D$, and choose $3\le b<n$. The relaxation retains one candidate cylinder, source/parent/failure labels, nonnegative integral mass labels, their exposure bounds, the affine endpoint equation, matching congruence, one-step direction rules, and the displayed cylinder inventory/span inequalities. It does not require actual legal children, the full descendant-prefix language, actual parity trajectories, a realized rejection tree, or the actual mechanical root ceiling.

Define only within this construction

```math
\begin{gathered}
h_*=\left\lfloor\frac{3^u}{D}\right\rfloor+1,\quad
t_*=Dh_*-3^u,\qquad1\le t_*\le D-1,\\
E^*=\operatorname{Gap}_b(Dh_*+3^u),\quad
S^*=E^*+1,\quad m_{\max}^*=\lfloor E^*/D\rfloor,\\
\mathscr A_P^*=\{i\operatorname{Gap}_b:1\le i\le2h_*-1\},\qquad
\mathscr H_P^*=\mathscr F_P^*=\{h_*\operatorname{Gap}_b\},\qquad
\mathscr M^*=\mathscr A_P^*\setminus\mathscr H_P^*,\\
\operatorname{NextMult}^*(i\operatorname{Gap}_b)=
\begin{cases}(i+1)\operatorname{Gap}_b,&i<h_*,\\
(i-1)\operatorname{Gap}_b,&i>h_*,\end{cases}\\
M^*_{i\operatorname{Gap}_b}=
\begin{cases}\operatorname{Gap}_b(Di+2^n),&i<h_*,\\
\operatorname{Gap}_b(Di-2^n),&i>h_*.
\end{cases}
\end{gathered}
\tag{RR-R32.7}
```

Then

```math
\begin{gathered}
2^n\operatorname{NextMult}^*(m)=3^um+M_m^*,\qquad
0<\min M_m^*=\operatorname{Gap}_b t_*,\quad\max M_m^*=E^*,\\
\max M_m^*-\min M_m^*=2\cdot3^u\operatorname{Gap}_b,\qquad
S^*<(2^n+3^u)\operatorname{Gap}_b<2\operatorname{MassStep}_b,\\
C_P^*=2h_*-1,\quad N_P^*=1,\quad |\mathscr M^*|=2h_*-2,\quad
\operatorname{RunCnt}_b(\mathscr M^*)=2.
\end{gathered}
\tag{RR-R32.8}
```

The inventory is saturated, its two source runs exit at the single failed parent slot, and every other endpoint is a source start. Along upper-convergent rows with $3^u/D\to\infty$, fixed admissible $b$ gives

```math
|\mathscr M^*|\longrightarrow\infty,\qquad F_P^*=1.
\tag{RR-R32.9}
```

Thus these retained observations alone do not bound the total source population by any row-independent function of the failed-slot count. They do not contradict the landing-source bound (RR-R31.5): only two sources in this family land on the parent slot.

**Derivation and scope.** Coprimality gives $D\nmid3^u$, proving the bounds on $t_*$. Substitution gives the affine identity and the two extreme masses. Since $\operatorname{Gap}_b\ge2$,
```math
\operatorname{Gap}_b(D-t_*)>1,
\quad
(2h_*-1)\operatorname{Gap}_b<E^*/D<S^*/D<2h_*\operatorname{Gap}_b.
```
For any positive integral formal root $x_*\equiv3\pmod4$, the interval $(x_*,x_*+4S^*/D)$ in the cylinder $x_*+4\operatorname{Gap}_b\mathbb Z$ therefore has exactly the displayed slots. This formal upper boundary is not asserted to equal the row's actual $m_{\mathrm{mech}}$.

The model does not automatically retain RR-R21's row-only mass ceiling. More precisely,

```math
\begin{gathered}
u\Lambda_{n,u}\le3\cdot2^{b+1}
\Longrightarrow S^*>2\cdot3^u\operatorname{Gap}_b
\ge\frac u3\,2^{n-2},\\
u\ge24\operatorname{Gap}_b
\Longrightarrow S^*<2\operatorname{MassStep}_b
\le\frac u3\,2^{n-2}.
\end{gathered}
\tag{RR-R32.10}
```

It is therefore excluded by that ceiling in RR-R31.6's parameter regime, while a fixed-depth family on sufficiently large rows can satisfy the ceiling. The family does not establish sharpness uniformly at $b=\operatorname{CloseBits}(u)-1$, and supplies neither a rational trajectory realization nor a full zero.

**Discussion.** Without collision exclusion, (RR-R32.2) reduces to the elementary run bound. Saturation changes the interpretation of its exceptional target to a parent landing; it does not remove the exception. The incidence conclusions leave survivor occupancy, saturation, the empty-child case, and transition-compatible realization as separate hypotheses or obligations. No universal descent implication is obtained.

## RR-R33. Finite Support-To-Mass Gate And Cheap-Head Exclusion

**Bound Result.** **Status: Proved under the displayed row gate.** Retain
(RR-C.1)–(RR-C.6) and assume

```math
u\ge2^{37},\qquad
0<\Lambda_{n,u}-1\le2^{-40},\qquad
m_{\mathrm{mech}}<2^{75},\qquad 152<n.
\tag{RR-R33.1}
```

Use $\operatorname{RootLoss}(L)=m_{\mathrm{mech}}-x_L$ from (RR-R29.1)
and $m_{\max}(L)=\lfloor E(I(L))/D\rfloor$. Every full zero satisfies

```math
L\in\mathcal Z_{u,z}
\Longrightarrow
\sigma(L)\ge\left\lceil\frac u{49}\right\rceil-1
>12\,2^{27}.
\tag{RR-R33.2}
```

Consequently,

```math
L\in\mathcal Z_{u,z}
\Longrightarrow
\begin{cases}
\operatorname{RootLoss}(L)>2^{67},\\
E(I(L))/D>2^{65},\\
E(I(L))\ge D,\quad m_{\max}(L)\ge2^{65}.
\end{cases}
\tag{RR-R33.3}
```

In particular,

```math
L\in\mathcal Z_{u,z},\quad
m_{\max}(L)<2^{\operatorname{FirstShift}(L)-2}
\Longrightarrow\operatorname{FirstShift}(L)\ge68.
\tag{RR-R33.4}
```

**Bound Result.** **Status: Computer-assisted proved under (RR-R33.1).**
The row gate implies the complete TRA-HC domain. Import the exact head certificate
[TRA-S127.6](../../../shared-research/tractable-row-atlas/results/tra-head-closure-results.md#tra-s127--exclusion-of-the-adjacent-mechanical-head-downset).
Then

```math
\begin{gathered}
L\in\mathcal Z_{u,z}
\Longrightarrow
\operatorname{FirstShift}(L)\le67,\qquad
m_{\max}(L)\ge2^{\operatorname{FirstShift}(L)-2},\\
\mathcal Z_{u,z}\cap
\{L:m_{\max}(L)<2^{\operatorname{FirstShift}(L)-2}\}
=\varnothing.
\tag{RR-R33.5}
\end{gathered}
```

**Proof.**

1. The imported mechanical coprimality gives
   $\gcd(D,\rho(w(0)))=1$. Since $D>1$, every full zero is nonzero.
   Also $3^{12}>2^{19}$ and $D>0$ imply $n/u>19/12$. Thus $k=48<u$
   satisfies
   $\lfloor48n/u\rfloor\ge76$ and
   $2^{\lfloor48n/u\rfloor}\ge2^{76}>2m_{\mathrm{mech}}$.
   For the other slope endpoint, the exact integer inequality
   $(2^{65}-3^{41})2^{40}>3^{41}$ gives
   $2^{65}/3^{41}>1+2^{-40}$. If $n/u\ge65/41$, then $u\ge41$ gives
   $\Lambda_{n,u}\ge(2^{65}/3^{41})^{u/41}\ge2^{65}/3^{41}$,
   contradicting (RR-R33.1). Hence the row gate implies the strict TRA-HC
   strip; all its other hypotheses are already present.
2. Apply the existing clean-window bound
   [TRA-S124.1](../../../shared-research/tractable-row-atlas/results/tra-mcc-results.md#tra-s124--global-clean-window-packing):
   $\sigma(L)\ge\lceil u/49\rceil-1$.
   Since $u\ge1024\,2^{27}$ and $436\,2^{27}>49$,
   $u/49-1>12\,2^{27}$. This proves (RR-R33.2); integrality gives
   $\sigma(L)-1\ge12\,2^{27}$.
3. The support-to-mass bounds
   [TRA-S125.1–.2](../../../shared-research/tractable-row-atlas/results/tra-mcc-results.md#tra-s125--support-forced-exposure-no-wrap-rejection-and-rung)
   therefore yield

   ```math
   \begin{aligned}
   \operatorname{RootLoss}(L)
   &>\frac{\sigma(L)}{12(\Lambda_{n,u}-1)}
   >\frac{2^{27}}{\Lambda_{n,u}-1}\ge2^{67},\\
   \frac{E(I(L))}{D}
   &>\frac{\sigma(L)-1}{48(\Lambda_{n,u}-1)}
   \ge\frac{2^{27}}{4(\Lambda_{n,u}-1)}\ge2^{65}.
   \end{aligned}
   ```

   Taking the floor proves (RR-R33.3). Strict cheapness then forces
   $2^{\operatorname{FirstShift}(L)-2}>2^{65}$; the shift is integral,
   proving (RR-R33.4).
4. On TRA-HC, S127.6 gives the contrary upper bound
   $\operatorname{FirstShift}(L)\le67$. This proves (RR-R33.5).

**Bound Result.** **Frontier application — Status: Computer-assisted proved.**
On the displayed row,

```math
\begin{gathered}
(n,u,z)=(217976794617,137528045312,80448749305),\\
0<\Lambda_{n,u}-1<\frac{1036079}{2^{60}}<2^{-40}.
\tag{RR-R33.6}
\end{gathered}
```

The imported mechanical ceiling is $m_{\mathrm{mech}}<2^{75}$, and this
row satisfies the complete TRA-HC context. Thus (RR-R33.2)–(RR-R33.5)
hold on this row.

**Proof.** The finite rational logarithmic certificate proves (RR-R33.6).
The second strict comparison is the integer inequality $1036079<2^{20}$.
The displayed $u$ is at least $2^{37}$ and $n>152$; the remaining row
hypotheses and mechanical ceiling are the imported TRA-HC frontier
specialization. Apply the preceding implications.

**Compute Support.** On the row in (RR-R33.6), the
[fixed-row gate certificate](../../proofs/DC-entropy-gate.md) proves the
displayed logarithmic bound. The TRA-HC head restriction used in
(RR-R33.5) is certified by
[TRA-S127](../../../shared-research/tractable-row-atlas/proofs/TRA-pinned-head-certificate.md).

**Discussion.** This is a finite calibration of existing TRA-S124–S125,
combined with the new S127 head restriction. It introduces no new packing
mechanism. Exposure is proved throughout (RR-R33.1)'s gated population,
not outside it. Neither the remaining non-cheap zeros nor MCC are settled;
no minimum-state rooting or general convergence premise is used.

## RR-R34. Exact First-Edit Response Gate

**Bound Result.** **Status: Proved under the RR-R33 gate.** Let
$L\in\mathcal Z_{u,z}$ satisfy (RR-R33.1), and set

```math
r=\min\operatorname{supp}(L),\qquad
s=j_r(L),\qquad m_0=2^{s-2},\qquad m=m_0q,
\tag{RR-R34.1}
```

where $q>0$ is odd. Then $r\ge2$, $L_r=1$, $s\ge2$, and the RR-R18 response
with $f_0=4m$ survives phases $0,\ldots,r$ exactly when

```math
k_r=\nu_2(x_r+3^rq)=1,\qquad
2^{g_r(L)+1}\mid 3^{r+1}q+1.
\tag{RR-R34.2}
```

Here $g_r(L)\in\{0,1,2\}$, and the admissible odd residue classes are

| $r$ parity | $g_r=0$ | $g_r=1$ | $g_r=2$ |
|---|---|---|---|
| even | $q\equiv3\pmod4$ | $q\equiv1\pmod4$ | $q\equiv5\pmod8$ |
| odd | $q\equiv1\pmod4$ | $q\equiv3\pmod4$ | $q\equiv7\pmod8$ |

```math
q=1\text{ survives through }r
\iff
(r\text{ odd},g_r=0)\ \text{or}\ (r\text{ even},g_r=1).
\tag{RR-R34.3}
```

Moreover,

```math
r\text{ even},\quad a_r=0,\quad q=1
\Longrightarrow
\text{the response fails by phase }r+1.
\tag{RR-R34.4}
```

**Proof.** First support gives $a_{r-1}=L_r=1$. Since $a_0=0$, $r\ge2$;
the TRA-S113 floor identity then gives $s\ge j_2=2$. For $t<r$, iteration
of RR-R18.1 with $k_t=0$ gives

```math
f_t=2^{s-j_t(L)}3^tq.
\tag{RR-R34.5}
```

Strict increase of $j_t$ makes $f_t$ even, while $x_t$ is odd, so $k_t=0$
and every earlier phase survives. At $r$, $f_r=3^rq$ is odd and $L_r=1$;
survival therefore requires $k_r=1$. The next response is integral exactly
when the divisibility condition in (R34.2) holds.

The parent equation gives $\nu_2(3x_r+1)=g_r+1$, and
$g_r=a_r+L_r-L_{r+1}\in\{0,1,2\}$. Reducing this relation and (R34.2)
modulo four, or modulo eight when $g_r=2$, gives the displayed table and
(R34.3).

For (R34.4), $g_r=1-L_{r+1}\in\{0,1\}$. If $g_r=0$, (R34.3) rejects
$q=1$ at $r$. If $g_r=1$, then $L_{r+1}=0$ and

```math
f_{r+1}=\frac{3^{r+1}+1}{4}
```

is odd because $r+1$ is odd. Hence
$k_{r+1}=\nu_2(x_{r+1}+f_{r+1})\ge1>L_{r+1}$.

**Discussion.** This is an exact local response gate. It supplies no later
survival, periodic closing, neutral child, MCC, or zero-specific contradiction.

## RR-R35. First-Edit Mass Hull And Uniform Early Admission

**Bound Result.** **Status: Proved under the RR-R33 gate.** Let
$L\in\mathcal Z_{u,z}$ satisfy (RR-R33.1), retain $r,s,m_0$ from
(RR-R34.1), and let $h\ge1$ be determined by

```math
g_r=\cdots=g_{r+h-2}=0,\qquad g_{r+h-1}\ge1.
\tag{RR-R35.1}
```

Put

```math
\begin{gathered}
R=[r,r+h-1],\qquad K^*=L-\mathbf1_R,\qquad
S_L=S_+(I(L)),\\
\mu_*=\min_{a\in\operatorname{Min}_\Gamma I(K^*)}s_+(a),\\
C=m_0\,3^{u-r-h}(3^h-2^h),\qquad B=S_L-\mu_*.
\end{gathered}
\tag{RR-R35.2}
```

Then $K^*$ is the greatest legal descendant with $K_r=0$, and $K^*\ne0$.
For

```math
\mathcal F_r(L)=\{K\in\mathcal L_{u,z}:0<K<L,\ K_r=0\},\qquad
M_L(K)=S_+(I(L)\setminus I(K)),
```

the exact interval hull is

```math
\min_{K\in\mathcal F_r(L)}M_L(K)=C,\qquad
\max_{K\in\mathcal F_r(L)}M_L(K)=B,
\tag{RR-R35.3}
```

and both extrema are attained. Interior mass occupancy is not asserted.

The gate also gives

```math
\frac{3^u}{6}<\omega_t<\frac{\Lambda_{n,u}3^u}{3},\qquad
\delta:=\Lambda_{n,u}-1>
\frac{u}{6\,2^{75}}\ge\frac1{6\,2^{38}},
\tag{RR-R35.4}
```

and

```math
0<\frac CD<\frac{\Lambda_{n,u}}{8\delta}<2^{38},\qquad
\frac BD>\frac{\sigma(L)-2\Lambda_{n,u}}{48\delta}>5\,2^{63}.
\tag{RR-R35.5}
```

For the fixed trial $m=m_0$,

```math
\begin{aligned}
r\le24&\Longrightarrow C>m_0D,\\
r=25&\Longrightarrow\text{no legal first support},\\
r\ge26&\Longrightarrow C<m_0D<B.
\end{aligned}
\tag{RR-R35.6}
```

Finally define

```math
\mathcal Q(L)=\{q\in\mathbb Z_{>0}:q\text{ odd},\ q\text{ satisfies
RR-R34.2},\ m_0qD\in[C,B],\ m_0q\le m_{\max}(L)\}.
\tag{RR-R35.7}
```

Then

```math
\mathcal Q(L)\ne\varnothing.
\tag{RR-R35.8}
```

Thus every gated full zero has a bounded first-edit trial that survives the
RR-R18 response through phase $r$ and is admitted by the exact first-edit mass
hull.

**Proof.** Since $g_t=0$ along the internal part of $R$ and $L_r=1$,
$L_t=1+U_t-U_r$ on $R$. If $K_r=0$, legality inductively forces
$K_t\le L_t-1$ there, so $K\le K^*$. Subtracting one on $R$ is legal,
including at the exit by (RR-R35.1), which proves maximality. Since
$z/u>7/12$, one has $a_t+a_{t+1}\ge1$; subtraction can destroy at most two
support positions. RR-R33.2 therefore gives $K^*\ne0$.

The RR-R14 mass identity and $j_{r+i}=s+i$ on the zero-gap run give

```math
M_L(K^*)=\frac14\sum_{i=0}^{h-1}
2^{s+i}3^{u-1-r-i}=C.
\tag{RR-R35.9}
```

Every member of $\mathcal F_r(L)$ lies below $K^*$, so positivity makes this
the attained minimum. Every nonempty subideal of $I(K^*)$ contains one of
its poset minima, and each such minimum gives a singleton ideal. Hence
$\mu_*$ is the attained least retained mass and $B$ is the attained maximum
removal mass, proving (RR-R35.3). Since $I(K^*)\subseteq I(L)$ is an order
ideal, its minima are also minima of $I(L)$; RR-C.6 therefore gives
$B\le E(I(L))$.

The weight bounds follow from
$\omega_t=2^{\lfloor tn/u\rfloor}3^{u-1-t}$, $D=\delta3^u$, and
$1<\Lambda_{n,u}<4/3$. Summing the lower bound and using
$m_{\mathrm{mech}}<2^{75}$ proves the bound on $\delta$. Also
$C<m_0 3^{u-r}<2^n/8$. Every ideal minimum has column height one, so
$\mu_*<\Lambda_{n,u}3^u/24$, while every supported column contributes
more than $3^u/48$ to $S_L$. RR-R33.2 and $u\ge2^{37}$ give
$\sigma(L)-2\Lambda_{n,u}>15\,2^{27}$, proving (RR-R35.5).

For $r\le24$, $3^h-2^h\ge3^{h-1}$ and
$\delta3^{r+1}<1$, so $C\ge m_0 3^{u-r-1}>m_0D$. The TRA-S113 floors
give $a_{24}=0$, excluding $r=25$. For $r\ge26$, they give $s\ge40$;
TRA-S127 gives $s\le67$. Combining these with (RR-R35.5) proves
(RR-R35.6).

For (RR-R35.8), choose the least member $m=m_0q$ of the RR-R34 residue class
with $m\ge C/D$. Its spacing is at most $8m_0$. If $s\le62$, then

```math
m<C/D+8m_0<2^{38}+2^{63}<B/D.
```

The only larger shifts allowed by the TRA-S113 floors and first support are
$(s,r)=(65,42)$ and $(67,43)$. At $(65,42)$ an allowed odd representative
has $q\le5$, hence $m\le5\,2^{63}<B/D$. At $(67,43)$, one has $a_r=0$:
$g_r=0$ admits $q=1$, while $g_r=1$ is exactly the exceptional class
excluded by TRA-S128. Thus in every case $mD\in[C,B]$. Since $B\le E(I(L))$,
$m\le m_{\max}(L)$.

**Discussion.** Hull admission and survival through the first edited phase do
not establish an attained descendant mass, later persistence, periodic closing,
a neutral child, MCC, or full-row exclusion.

## RR-R55. Typed Terminal-Mismatch Capacity And Prefix Failure

**Bound Result. Status: Proved conditional on the stated parent and range.**
Retain RR-R26's exposed parent and cylinder notation, with $L$ containment
minimal among zeros, $2\le b<n$, and $P\in\operatorname{DescPref}_L(b)$.
Put $E_L=E(I(L))$, $S_L=S_+(I(L))$, $\Delta=2^{b-2}$,
$W=m_{\mathrm{mech}}-x_0$, and require
```math
E_L<2\operatorname{MassStep}_b,\qquad m_{\max}(L)<2^{n-2}.
\tag{RR-R55.1}
```
Use RR-R30's first-period failure set $\mathscr F_P$ and define
```math
\mathscr G_P=\mathscr A_{P,n-1},\quad
\mathscr S_P=\mathscr A_P\cap\operatorname{Surv}_b(L),\quad
\mathscr Q_P=\mathscr G_P\setminus\mathscr S_P,\qquad
\mathscr A_P=\mathscr F_P\sqcup\mathscr Q_P\sqcup\mathscr S_P.
\tag{RR-R55.2}
```
For $1\le k<u$, define the local suffix bound
```math
A_k=\sum_{i=u-k}^{u-1}a_i,\qquad
T_k=\sum_{h=0}^{L_{u-k}}\binom{k+A_k+h-1}{k-1},\qquad
\mu_b=1+\left\lfloor\frac{E_L}{3^u\Delta}\right\rfloor.
\tag{RR-R55.3}
```
For $m\in\mathscr Q_P$, let $K_m$ be its complete legal child,
$M_m=\operatorname{RemMass}_L(K_m)$, and
```math
r(m)=v_2(M_m-mD)-(n-2)\in\{0,\ldots,b-1\},\quad
\mathscr Q_{P,r}=\{m\in\mathscr Q_P:r(m)=r\}.
\tag{RR-R55.4}
```
There are $\epsilon_r\in\{0,1\}$ with $\sum_r\epsilon_r\le1$ such that
```math
|\mathscr Q_{P,r}|\le
\mu_b T_k\left\lceil\frac{W}{2^{r+1}3^k}\right\rceil+\epsilon_r.
\tag{RR-R55.5}
```
If also $W<2^b3^k$, then
```math
|\mathscr Q_P|<\mu_b T_k(2^b+b)+1,\qquad
|\mathscr S_P|\le2T_k+1,
\tag{RR-R55.6}
```
```math
F_P\ge\left\lfloor\frac{m_{\max}(L)}\Delta\right\rfloor
-T_k\bigl[2+\mu_b(2^b+b)\bigr]-2.
\tag{RR-R55.7}
```
At $b=\operatorname{CloseBits}(u)-1\ge2$, RR-R31.7 supplies the mass
condition. The multiplier-range and suffix-width conditions remain explicit.

**Proof.** RR-R18/R30 identify complete legal children and give
```math
y_m^+:=T^n(x_0+4m)
=x_0+\frac{4(3^um+M_m)}{2^n},\qquad
M_m-mD=2^{n-2}(y_m^+-(x_0+4m)).
\tag{RR-R55.8}
```
Since $mD\le E_L<S_L$, $0\le M_m\le S_L$, and
$m_{\mathrm{mech}}=x_0+4S_L/D$, one has $x_0<y_m^+<m_{\mathrm{mech}}$.
The range hypothesis makes each complete length-$n$ parity word occur for
at most one bounded multiplier: its multiplier class has spacing $2^{n-2}$.
Thus at most one candidate has $K_m=0$, while none has $K_m=L$ (whose
class is zero and has no positive representative in the range).
For other candidates $0<K_m<L$ and $M_m\le E_L$.
Minimality excludes $M_m=mD$; for the empty child it is excluded by
$M_m=S_L>E_L$. Terminal mismatch therefore gives exactly (RR-R55.4).

All starts in $\mathscr A_P$ agree modulo $2^b$. Exact displacement
valuation $r<b$ places their endpoints in the one sibling residue class
modulo $2^{r+1}$. A complete child has final $k$ exponents of total
$k+A_k+(K_m)_{u-k}$, with $0\le(K_m)_{u-k}\le L_{u-k}$.
Positive-composition counting gives at most $T_k$ suffix words.
For each such word the iterated odd-step identity fixes the final endpoint
modulo $3^k$. This identity is valid even when the final endpoint is even;
no odd-endpoint spacing is assumed for the shell $r=0$.
CRT and the open interval of width $W$ bound the number of distinct endpoints
by $T_k\lceil W/(2^{r+1}3^k)\rceil$.

Equal endpoints of two sources imply
$M_m-M_{m'}=-3^u(m-m')$ by (RR-R55.8).
Sources in this cylinder differ by multiples of $\Delta$.
The nonempty-child masses lie in $[0,E_L]$, so each endpoint has at most
$\mu_b$ such sources. Adding the sole possible empty-child candidate
proves (RR-R55.5). Summing the ceiling bounds uses
```math
\sum_{r=0}^{b-1}\left\lceil\frac W{2^{r+1}3^k}\right\rceil
<2^b+b\quad\text{when }W<2^b3^k.
\tag{RR-R55.9}
```
For nonempty survivors, RR-R31 bounds endpoint fibers by two.
They return to the source cylinder, so their distinct endpoints number at
most $T_k\lceil W/(2^b3^k)\rceil=T_k$. The possible empty child adds
at most one. This proves (RR-R55.6). Finally RR-R23.5 gives
$|\mathscr A_P|\ge\lfloor m_{\max}(L)/\Delta\rfloor$; subtract the
two typed populations in (RR-R55.2) to obtain (RR-R55.7).

**Scope.** The right side can be nonpositive. No useful prefix-failure
population is asserted unless it is positive, and no exposed-parent or
suffix-width premise is supplied by minimality. The range bound protects
the empty-child count for all complete candidates, not merely survivors.

**Provenance.** RAVN5 J12's suffix inventory and KITE5 C5/C6, accepted with
explicit cylinder restriction and multiplier range in
[CINT7/03](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-03-int.md).

## RR-R56. Opposite-Sign Filters And A Typed Transition Alternative

**Status: Proved conditional on the stated minimal parent and mass regime.**
Let $L$ be a containment-minimal zero, $2\le b<n$,
$Q=\operatorname{MassStep}_b$, and $G=\operatorname{Gap}_b=2^{b-2}$.
Suppose $E_L<2Q$. For every nonempty-child survivor $m$, RR-R31 gives
```math
\operatorname{NextMult}_L(m)=m+\epsilon_mG,\qquad
M_m=Dm+\epsilon_mQ,\qquad \epsilon_m\in\{-1,+1\}.
\tag{RR-R56.1}
```
Its removed upper filter is $F_m=I(L)\setminus I(K_m)$. Then
```math
\epsilon_{m_+}=1,\quad\epsilon_{m_-}=-1
\Longrightarrow F_{m_+}\cap F_{m_-}\ne\varnothing.
\tag{RR-R56.2}
```

**Bound Result.** If additionally $Q\le E_L$, put
```math
m_*=\lfloor E_L/D\rfloor,\quad q_* =\lfloor Q/D\rfloor,\quad
R=m_*-q_*,\quad h_* =\lceil q_*/2\rceil.
\tag{RR-R56.3}
```
Let $U,V$ count all bounded nonempty-child survivors of the two signs,
$M=U+V$, and $F=m_*-M$ count their complement among all bounded
multipliers. Then
```math
U\le R,\quad V\le R,\qquad
M\le R\Longrightarrow F\ge q_*,\qquad
M>R\Longrightarrow U,V\ge M-R,
\tag{RR-R56.4}
```
```math
F\ge h_*\quad\text{or}\quad U,V\ge h_*,\qquad
h_*\ge\left\lfloor\frac{m_*}{4}\right\rfloor.
\tag{RR-R56.5}
```

**Proof.** Apply RR-R31 to each singleton source in its own prefix cylinder
to obtain (RR-R56.1). If two opposite-sign filters were disjoint, their
union would be an upper filter of mass $D(m_++m_-)>0$. It cannot be all
of $I(L)$: that would imply $D\mid S_L$ and then
$D\mid\rho(w(0))=\rho(w(L))+4S_L$, contrary to the imported mechanical
coprimality. A nonempty proper upper filter of mass divisible by $D$
leaves a proper nonempty legal zero child by RR-R2/R3. This contradicts
minimality and proves (RR-R56.2).

The RR-R31 source ranges give upward sources at most
$\lfloor(E_L-Q)/D\rfloor\le R$ and downward sources between
$\lceil Q/D\rceil$ and $m_*$. Since odd $D>1$ cannot divide the
power of two $Q$, the latter interval has exactly $R$ integer points.
This proves the first two sign caps and (RR-R56.4).
If $M>R$, the identity $F+(M-R)=q_*$ proves (RR-R56.5)'s alternative;
if $M\le R$, use $F\ge q_*$. Finally $E_L<2Q$ gives
$q_*\ge\lfloor m_*/2\rfloor$, hence the quarter-inventory bound.

**Scope.** $F$ is a non-survivor complement, not RR-R30's prefix-failure
count. It includes terminal mismatch and possible empty-child survivors,
as well as failures of initial or later prefix legality. RR-R55 provides
a separately conditioned way to bound first-period failure in one cylinder.
No exposure, survivor existence, hot-phase capacity contradiction or neutral
child existence follows from this alternative alone.

**Provenance.** RAVN5 J20/J23 and WOLF6 P7a's elementary population balance;
independent review and typing correction in
[CINT7/03](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-03-int.md).

## RR-R57. Polynomial Exposure And Logarithmic Terminal Width

**Status: Proved.** **Bound Result.** For a common zero $L$, use
$x_0=X_0^{\mathrm{odd}}(L)$, $\Lambda=2^n/3^u$, $S_L=S_+(I(L))$,
$E_L=E(I(L))$, $m_*=\lfloor E_L/D\rfloor$, and
$\mathcal C=4S_L/3^u=(\Lambda-1)(m_{\mathrm{mech}}-x_0)$.
Let $\eta_\circ$ be RR-R29.8's positive entropy threshold. Then
```math
E_L>3^u\left(\frac{\mathcal C}{4}-\frac{\Lambda}{24}\right),
\qquad m_*<\frac{250}{3}u n^{13.3}=O(u^{14.3}).
\tag{RR-R57.1}
```
For every fixed $0<\eta<\eta_\circ$, all sufficiently large common zero
rows obey, with $A_u=(1+6u/5)^{1/9}$,
```math
m_*\ge\left\lfloor\frac{\eta u}{4A_u}-\frac1{24}\right\rfloor,
\qquad m_*=\Omega_\eta(u^{8/9}),\qquad E_L\ge D.
\tag{RR-R57.2}
```
Along any unbounded family of such zeros,
```math
\liminf\frac{m_*}{u^{8/9}}
\ge\frac{\eta_\circ}{4(6/5)^{1/9}}.
\tag{RR-R57.3}
```
For the finite terminal-width interface, put $B=\operatorname{CloseBits}(u)$,
$b=B-1$ and $k_{\mathrm{slot}}=\lceil\log_3(2000n^{13.3})\rceil$. Then
```math
B\ge3,\quad k_{\mathrm{slot}}<u
\Longrightarrow
1\le k_{\mathrm{slot}}=O(\log u),\qquad
m_{\mathrm{mech}}-x_0<2^b3^{k_{\mathrm{slot}}}.
\tag{RR-R57.4}
```
Thus this supplies RR-R55's suffix-width condition. For $u\ge1024$,
RR-R21.6 also supplies its multiplier-range condition; minimality and all
other population hypotheses remain required. RR-R31.7 supplies its mass
condition at this $b$.

**Proof.** Every minimal ideal cell has height one and weight $\omega_t/8$.
By RR-R21.1 it is less than $2^n/24$. Subtract the lightest such cell from
$S_L=3^u\mathcal C/4$ to obtain the exposure bound. The imported CC-R11
bound $D>2^n/(1000n^{13.3})$ and RR-R21.1 give
$E_L/D<S_L/D<(250/3)un^{13.3}$.

Every odd state of a nontrivial positive cycle is prime to three, and its
minimum is at least five. The proved
[AOP-R8.2](../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md#aop-r8-three-free-odd-state-packing-and-even-run-parity)
gives $\Lambda^9<1+6u/5$, hence $\Lambda<A_u$.
RR-R29.9 gives $\mathcal C>\eta u$ eventually. Once
$\eta u/4-A_u/24>0$, division of the exposure bound by
$D=(\Lambda-1)3^u$ and $\Lambda-1<A_u$ gives
$E_L/D>\eta u/(4A_u)-1/24$. Take floors to prove (RR-R57.2).
Apply this for each fixed $\eta<\eta_\circ$, then take the supremum over
$\eta$ to prove (RR-R57.3); no moving-$\eta$ cutoff is used.

Finally $m_{\mathrm{mech}}-x_0=4S_L/D<(1000/3)un^{13.3}$.
At the stated depth $2^b\ge u/6$, so the width divided by $2^b$ is
strictly below $2000n^{13.3}\le3^{k_{\mathrm{slot}}}$. This proves
(RR-R57.4); $u<n<2u$ gives the logarithmic order and eventual $k<u$.

**Scope.** This removes no-exposure as an unbounded-family alternative,
without a numerical finite-row cutoff. A large bounded trial inventory is
not a large survivor population, and logarithmic suffix depth does not make
RR-R55's failure bound positive.

**Provenance.** WOLF6 P5/P6c, superseding WOLF5 P27's weaker exponent;
KITE5's continuation J1 (the section titled “universal logarithmic terminal
depth,” not the earlier payer-shell J1). Independently reviewed in
[CINT7/04](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-04-int.md).

## RR-R58. Ordered Vacancies And Internal-Marker Landing Capacity

**Status: Proved conditional on the specified populations.**
Use the local context (RR-LC.1)–(RR-LC.3), and impose RR-R31.1 on a
nonempty supplied population $\mathscr M$. Put $A=A_P$, $J=A-|\mathscr M|$.

**Bound Result.**
```math
J\ge J_{\mathrm{ord}}(A):=\max\left\{0,\left\lfloor\frac{A-2}{3}\right\rfloor\right\}.
\tag{RR-R58.1}
```
Under the additional span hypothesis,
```math
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\operatorname{Gap}_b
\Longrightarrow J\ge\left\lceil\frac A3\right\rceil.
\tag{RR-R58.2}
```
For the parent-overlap inventory $\mathscr H_P$ of RR-LC.2, let
$H=|\mathscr H_P|$, choose $0\le d<b$ with $P_d=1$, and put
$r_d=|P[0:d]|_1$, $Q_{P,d}=3^{r_d}2^{b-d}$.
Write $Y=\min\{m_{\mathrm{mech}},\Lambda x_0\}$ and
$\phi_h=1-2^{-(h+1)}$ for an integer $h\ge0$. Then
```math
H< C_{P,d,h}+\frac{6\mathcal C}{\phi_h},\qquad
C_{P,d,h}:=\left\lceil\frac{2^{h+1}Y}{Q_{P,d}}\right\rceil.
\tag{RR-R58.3}
```
Every legal prefix starts $11$, so $d=1$, $r_d=1$ is always available.
For $J_0=J_{\mathrm{ord}}(A)$, or $J_0=\lceil A/3\rceil$ under (RR-R58.2),
```math
V:=A-|\mathscr M|-H\ge0,\qquad
V>J_0-C_{P,d,h}-\frac{6\mathcal C}{\phi_h}.
\tag{RR-R58.4}
```
Here $V$ counts omitted candidate slots outside the parent-overlap set.
It is not generally a first-period-failure count.

**Proof.** Enumerate the candidate progression by $m_i=m_0+i\operatorname{Gap}_b$,
$0\le i<A$. Its states are $y_i=x_0+4m_i=y_0+i2^b$.
Every survivor return is an accelerated odd successor and is prime to three.
Let $c\pmod3$ be the slot class with $3\mid y_i$.
A source in slot $c+1$ must return upward; one in slot $c-1$ must return
downward. RR-R31 puts every upward source before every downward source.
In each ordered pair of slots of types $(c-1,c+1)$, at least one is missing.
Such pairs can be chosen disjointly at positions $(2+3j,4+3j)$ when the
first slot has type $c$; the other two starting types give pairs
$(1+3j,3+3j)$ or $(3j,2+3j)$. In every case at least
$\max\{0,\lfloor(A-2)/3\rfloor\}$ pairs fit. This proves (RR-R58.1).

For (RR-R58.2), the span bound implies RR-R32.1's strict reversal bound,
so every consecutive source run has one return direction. Three consecutive
sources would give three consecutive endpoints, one divisible by three;
thus every run has length at most two. RR-R32.6 bounds the number of runs
by $J$, giving $|\mathscr M|\le2J$ and $A\le3J$.
This uses the mass-span ordering argument, not injectivity alone.

For (RR-R58.3), use actual parent starts $y_m=x_0+4m$ for
$m\in\mathscr H_P$, not the multipliers themselves. Their shared prefix
implies
$T^d(y_m)-T^d(y_{m'})=3^{r_d}(y_m-y_{m'})/2^d$.
These images are distinct actual odd parent states in one progression of
spacing $Q_{P,d}$. If the image height is at most $h$,
[CBR-R28](../../../direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r28--source-shift-mismatch-and-actual-root-connector)'s
same-source envelope puts it in $(0,2^{h+1}Y)$; at most $C_{P,d,h}$ such
images fit. Every remaining image is a distinct phase of height at least
$h+1$. The weight floor $\omega_t>3^{u-1}/2$ in CBR-Z.7 gives
$\mathcal C>\phi_h H_{>h}/6$ (also true when $H_{>h}=0$ since
$L\ne0$). This proves (RR-R58.3).
RR-R30.2 gives nonnegativity of $V$; subtraction proves (RR-R58.4).

**Scope and consolidation.** The older four-source-run consequence
$J\ge\max\{0,\lceil(A-4)/5\rceil\}$ is always no stronger than
(RR-R58.1). For $A=3q+r\ge3$, $r\in\{0,1,2\}$, direct substitution
gives $A-4\le5J_{\mathrm{ord}}(A)$; $A=0,1,2$ is immediate.
The run structure remains useful, but needs no separate numerical export.
For the full nonempty-child population, the complement still includes
terminal mismatches and the possible empty child. RR-R55, not an
unqualified “early-failure” reading of (RR-R58.4), supplies the typed split.
No saturation, positive firing bound or parent landing is asserted.

**Provenance.** ELK6/02 C1; RAVN5 J15; corrected IBEX5 N8/N9.
The transport-damaged ELK formula is independently reconstructed from the
slot-pair proof; source bytes are unchanged. Review:
[CINT7/04](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-04-int.md).

## RR-R59. Survivor Edge Signatures And Heavy Opposite-Sign Families

**Status: Proved conditional on the stated minimal parent and mass regime.**
Let $L$ be a containment-minimal common zero, $u\ge1024$, $2\le b<n$,
$G=2^{b-2}$, $Q=2^nG$, and $E_L<2Q$. Put $m_*=\lfloor E_L/D\rfloor$.
For a bounded nonempty-child survivor $m$, let $K_m$ be its child,
$r_m$ and $\ell_m$ its first and last edited temporal columns,
$M_m=\operatorname{RemMass}_L(K_m)$, and $m'=\operatorname{NextMult}_L(m)$.
Then
```math
\begin{gathered}
1\le m,m'\le m_*,\qquad m'=m+\epsilon_mG,\quad\epsilon_m\in\{-1,1\},\\
M_m=2^nm'-3^um,\qquad
\nu_2(m)=j_{r_m}(L)-2,\qquad 3^{u-1-\ell_m}\mid m',\\
L_{\ell_m}-K_{m,\ell_m}\text{ odd}
\Longrightarrow \nu_3(m')=u-1-\ell_m.
\end{gathered}
\tag{RR-R59.1}
```
**Bound Result.** Every such source has
```math
j_{r_m}(L)\le2+\lfloor\log_2m_*\rfloor,\qquad
u-1-\ell_m\le\lfloor\log_3m_*\rfloor.
\tag{RR-R59.2}
```
For fixed sign $\epsilon$ and edge pair $(r,\ell)$, its sources lie in
one CRT class and have cardinality $N_{\epsilon;r,\ell}$ bounded by
```math
\begin{gathered}
m\equiv2^{j_r(L)-2}\pmod{2^{j_r(L)-1}},\qquad
m\equiv-\epsilon G\pmod{3^{u-1-\ell}},\\
\mathfrak G_{r,\ell}=2^{j_r(L)-1}3^{u-1-\ell},\qquad
N_{\epsilon;r,\ell}\le1+\left\lfloor\frac{m_*-1}{\mathfrak G_{r,\ell}}\right\rfloor.
\end{gathered}
\tag{RR-R59.3}
```
Along unbounded common zero families, RR-R57 gives
$m_*=O(u^{14.3})$, so every survivor has
$r_m=O(\log u)$ and $u-1-\ell_m=O(\log u)$.
These bounds concern extremal edited columns, not connected edit support.

For the stronger population consequence assume additionally $Q\le E_L$,
and use $h_*=\lceil\lfloor Q/D\rfloor/2\rceil$ and the complement count
$F$ of RR-R56. Define
```math
K_*=(1+\lfloor\log_2m_*\rfloor)(1+\lfloor\log_3m_*\rfloor).
\tag{RR-R59.4}
```
If $F<h_*$, each sign has a fixed edge pair $(r_\epsilon,\ell_\epsilon)$
with at least $h_*/K_*$ distinct sources. If also $h_*>K_*$, then
```math
N_{\epsilon;r_\epsilon,\ell_\epsilon}\ge\frac{h_*}{K_*},\qquad
\mathfrak G_{r_\epsilon,\ell_\epsilon}
\le\frac{K_*(m_*-1)}{h_*-K_*}\quad(\epsilon=\pm1).
\tag{RR-R59.5}
```
Along every unbounded family in this mass window, eventually either
$F\ge h_*=\Omega(u^{8/9})$, or both signs have such families with
```math
N_{\epsilon;r_\epsilon,\ell_\epsilon}
=\Omega\left(\frac{u^{8/9}}{(\log u)^2}\right),\qquad
\mathfrak G_{r_\epsilon,\ell_\epsilon}=O((\log u)^2),\qquad
j_{r_\epsilon}(L),\ u-1-\ell_\epsilon=O(\log\log u).
\tag{RR-R59.6}
```
Every filter in the plus family intersects every filter in the minus family.
More generally, for any two opposite-sign subfamilies of cardinalities $U,V$,
let $A_t,B_t$ count their respective filters editing column $t$. Then
```math
UV\le\sum_{t=0}^{u-1}A_tB_t,\qquad
\max_t A_tB_t\ge UV/u.
\tag{RR-R59.7}
```

**Proof.** RR-R31 bounds the return in $[1,m_*]$ and gives its sign;
RR-R26 gives the mass identity. RR-R14.1 gives
$\nu_2(M_m)=j_{r_m}(L)-2$ and $3^{u-1-\ell_m}\mid M_m$, with exact
ternary valuation when the terminal decrement is odd. RR-R21.6 gives
$m\le m_*<2^{n-2}/3$, so $\nu_2(m)<n$. Reduction of the mass identity
therefore preserves this binary valuation. Since $u-1-\ell_m<u$ and
$2^n$ is a ternary unit, reduction at the last-edit ternary power gives
all remaining assertions of (RR-R59.1). Boundedness gives (RR-R59.2),
and CRT gives (RR-R59.3). The strictly increasing $j_r(L)$ identifies
at most $1+\lfloor\log_2m_*\rfloor$ first columns; the tail bound gives
at most $1+\lfloor\log_3m_*\rfloor$ last columns.

RR-R56 supplies at least $h_*$ survivors of each sign when $F<h_*$.
Partition each sign by at most $K_*$ signatures and apply the pigeonhole
principle. Combining its largest part with (RR-R59.3) gives
$h_*/K_*\le1+(m_*-1)/\mathfrak G$, which rearranges to (RR-R59.5).
RR-R56 gives $h_*\ge\lfloor m_*/4\rfloor$; RR-R57 gives both polynomial
bounds on $m_*$. Consequently $h_*>K_*$ eventually,
$K_*=O((\log u)^2)$, and (RR-R59.5) implies (RR-R59.6).
The two factors of $\mathfrak G$ separately give the double-logarithmic
edge bounds. Distinct sources have distinct children by RR-R20.3 and
RR-R21.6, so the counted sources also give distinct filters.

Cross-intersection is RR-R56.2. In each column a removed filter consists
of the upper cells $K_{m,t}<h\le L_t$. Thus filter intersection is equivalent
to editing at least one common column. Every cross-sign pair is counted
at least once in $\sum_t A_tB_t$, proving (RR-R59.7).

**Scope.** $F$ remains the nonempty-survivor complement, not a first-period
failure count. The two heavy signatures need not coincide. A single reused
cell can witness many cross intersections; neither (RR-R59.7) nor the edge
capacity supplies an independent deficit charge or a contradiction.
The CR08 [ternary pruning](../../../coordination/rounds/cr08/2026-09-29-cr08-ARV8-02-rev.md),
independently reviewed in INR8/01, makes the trigger $F<h_*$ unavailable
for $m_*\ge16$ in the stated transition mass window. This does not
identify the complement with prefix failures or forbid heavy families
under other premises. The [CR08 disposition](../../../coordination/rounds/cr08/2026-09-30-cr08-LOP8-31-int.md#pruning-disposition)
preserves the separate transfer and nonfiring method boundaries.

**Provenance.** WOLF6 P6/P7b–e and RAVN5 J21, composed with canonical
RR-R56 and the reviewed exposure estimate. The source's strict
$m<m_{\max}$ is corrected to $m\le m_{\max}$, and its “first-transition
failures” headline is not adopted. Independent review:
[CINT7/04](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-04-int.md).

## RR-R60. Neutral-Deletion Algebra For Survivor Families

**Status: Proved conditional on the supplied survivors or endpoint cycle.**
Retain a common zero parent $L$, its bounded multiplier interval, and the
survivor/return definitions of RR-R20/R26.

### Endpoint-cycle overlap obstruction

Suppose a finite directed cycle of positive bounded survivor sources satisfies
$\operatorname{NextMult}_L(m_s)=m_{s+1}$, with indices modulo $d$.
Let $K_s$ be the attained children, $F_s=I(L)\setminus I(K_s)$,
$\mathcal U=\bigcup_sF_s$, and define the overlap mass
```math
\Omega=\sum_sS_+(F_s)-S_+(\mathcal U)
=\sum_{c\in\mathcal U}(\operatorname{mult}(c)-1)\operatorname{wt}(c)\ge0.
\tag{RR-R60.1}
```
Then
```math
S_+(\mathcal U)=D\sum_sm_s-\Omega,\qquad
D\mid\Omega\Longrightarrow
J:=\min_sK_s\in\mathcal Z_{u,z},\quad0<J<L.
\tag{RR-R60.2}
```
Hence a containment-minimal zero permits no such cycle with
$D\mid\Omega$. In particular its cycle filters cannot be pairwise disjoint.
For $d=2$, their intersection is nonempty and its mass is not divisible by
$D$. If every cell of $\mathcal U$ occurs in exactly $q$ filters and
$\gcd(q,D)=1$, the cycle likewise forces a proper neutral child.

**Proof.** Sum $S_+(F_s)=2^nm_{s+1}-3^um_s$ around the cycle to get
$\sum_sS_+(F_s)=D\sum_sm_s>0$. The union is an upper filter, so its
complement is the legal ideal of $J=\min_sK_s$. If $D\mid\Omega$, its
positive mass is divisible by $D$. The union cannot equal $I(L)$, since
$D\mid S_+(I(L))$ would contradict
$\gcd(D,\rho(w(0)))=1$ and $\rho(w(0))=\rho(w(L))+4S_+(I(L))$.
Thus $0<J<L$, and RR-R2/R3 gives its zero property. For two filters the
overlap mass is their intersection mass. A regular $q$-fold cover gives
$qS_+(\mathcal U)=D\sum_sm_s$; invert $q$ modulo $D$ and use the same
proper-child argument. No small-exposure hypothesis was used.

### Affordable phase-neutral translations

Let $b\ge2$, $m\in\operatorname{Surv}_b(L)$ have attained child $K$,
and let $J<K$ be legal with
$S_+(I(K)\setminus I(J))=qD$ for an integer $q>0$.
If $m+q\le m_{\max}(L)$, then
```math
m+q\in\operatorname{Surv}_b(L),\qquad K_{m+q}=J,\qquad
\operatorname{NextMult}_L(m+q)=\operatorname{NextMult}_L(m)+q.
\tag{RR-R60.3}
```
If $t$ is the first column changed between $K$ and $J$, put $s=j_t(K)$.
Then
```math
\nu_2(q)=s-2,\qquad
m+q\equiv m\pmod{2^{b-2}}\iff s\ge b.
\tag{RR-R60.4}
```
For a strict same-phase chain $K_0>K_1>\cdots>K_r$, let its successive
removed masses be $q_iD>0$, $Q_j=\sum_{i=1}^jq_i$, $Q_0=0$.
If $m+Q_r\le m_{\max}(L)$ and $K_0=K_m$, then, with
$r_0=\operatorname{NextMult}_L(m)$,
```math
Q_j\not\equiv-x_0-r_0\pmod3\quad(0\le j\le r),\qquad
3\nmid q_i\ (1\le i\le r)
\Longrightarrow q_{i+1}\equiv-q_i\pmod3\quad(1\le i<r).
\tag{RR-R60.5}
```

**Proof.** Removed mass from the original parent increases by $qD$,
so $\operatorname{RemMass}_L(J)-(m+q)D=
\operatorname{RemMass}_L(K)-mD$. The exact RR-R20 lift congruence is
unchanged; its disjoint spectrum supplies the attained child. In the
RR-R26 return formula the numerator increases by
$3^uq+qD=2^nq$, proving (RR-R60.3). For (RR-R60.4), the mass identity is
$4qD=\sum_{t:K_t>J_t}2^{j_t(K)}3^{u-1-t}(2^{K_t-J_t}-1)$.
This identity remains valid for $J=0$, unlike RR-R14's stated nonempty-child
scope. The strictly increasing $j_t(K)$ give a unique term of smallest
binary valuation $s$; its remaining factor is odd. Since $D$ is odd,
$\nu_2(q)=s-2$, proving (RR-R60.4).
Iterate (RR-R60.3) along the chain. Every resulting actual return is an
accelerated odd successor and so is prime to three. Its value is
$x_0+4(r_0+Q_j)$, proving the omitted residue in (RR-R60.5).
If every step is a ternary unit, the partial sums alternate between the
other two residues, hence consecutive step residues are opposite.

**Scope.** These are exact same-parent implications. They neither supply
an endpoint cycle nor guarantee an affordable neutral deletion of an attained
child. A minimal zero forces a nonzero overlap residue when a cycle exists;
it does not forbid all overlapping cycles. Translations retain the
original parent and rooting. They do not recanonicalize children.

**Provenance.** CORB5 C15 and TIGR6 C7/C8, independently checked against
RR-R2/R3/R14/R20/R26. Transport-damaged TIGR notation is reconstructed
from these identities without changing the source. Review:
[CINT7/04](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-04-int.md).

## RR-R61. Nested Binary-Seam Admission And Transition Saturation

**Status: Proved conditional on the stated zero parent and, for the
transition conclusions, the RR-R56 mass regime.**

Let $L\in\mathcal Z_{u,z}$ be a cycle-facing nontrivial positive parent.
Import the strip $1/2<z/u<2/3$ and the three ordered binary-seam cells
$c_0\prec c_1\prec c_2$ from
[OAC-R13/R14](../../order-apery-carry/results/order-apery-carry-results.md#oac-r14-four-state-seam-and-binary-descent-compression).
Put $h=h_2(I(L))$, $m_*=\lfloor E(I(L))/D\rfloor$, and let
$\operatorname{FirstBad}_L(m)$ be RR-R28.2's first descendant-prefix
rejection depth for the trial $X_0^{\mathrm{odd}}(L)+4m$.
Define the allowed source residue sets

```math
\mathcal A_0=\{0\},\quad
\mathcal A_1=\{0,5\},\quad
\mathcal A_2=\{0,3,6\},\quad
\mathcal A_3=\{0,2,4,7\}\quad\pmod8.
\tag{RR-R61.1}
```

**Bound Result.** For every positive integer $m$,

```math
m\bmod8\notin\mathcal A_h
\Longrightarrow\operatorname{FirstBad}_L(m)<n,
\qquad
\#\{1\le m\le m_*:\operatorname{FirstBad}_L(m)<n\}
\ge\lceil m_*/2\rceil.
\tag{RR-R61.2}
```

Now assume $L$ is containment-minimal and $2\le b<n$, with
$G=2^{b-2}$, $Q=2^nG$ and $E_L<2Q$. Let $U,V$ count its bounded
nonempty-child survivors of the two RR-R31 signs, $M=U+V$,
$F=m_*-M$, and let $C_{\pm}(b)$ count depth-$b$ cylinders containing
both signs. Then

```math
M\le\lfloor m_*/2\rfloor,\qquad
F\ge\lceil m_*/2\rceil,\qquad
C_{\pm}(b)\le\min(U,V)\le\lfloor m_*/4\rfloor\le F.
\tag{RR-R61.3}
```

If additionally $Q\le E_L$, put
$q=\lfloor Q/D\rfloor$, $R=m_*-q$, and
$A=\lfloor(E_L-Q)/D\rfloor$. The survivor-rich branch has the necessary
classification

```math
\begin{aligned}
M>R\ \Longrightarrow\quad &
h=3,\quad R\equiv2\ \text{or}\ 4\pmod8,\quad q\equiv6\pmod8,
\quad A=R,\quad q\ge R+2,\\
&U=R/2,\quad V=R/2+1,\quad M=R+1,\quad F=q-1.
\end{aligned}
\tag{RR-R61.4}
```

On this branch every source in
$[1,R]\cap\mathcal A_3$ is a plus survivor and every source in
$[q+1,q+R]\cap\mathcal A_3$ is a minus survivor; intersections here
mean membership by residue modulo $8$. No such branch is asserted to exist.

**Proof.** The strip implies $u\ge5$ and $n\ge8$. An admitted prefix
of length $n-1$ extends, by the RR-R23 descendant-prefix definition, to
a legal $K\le L$. Write $x_0=X_0^{\mathrm{odd}}(L)$ and
$W=S_+(I(L)\setminus I(K))$. Parity coding, the parent fixed-point
identity and the mass dictionary give

```math
\begin{gathered}
3^u(x_0+4m)+\rho(w(K))\equiv0\pmod{2^{n-1}},\\
3^u x_0+\rho(w(L))=2^n x_0,\qquad
\rho(w(K))-\rho(w(L))=4W,\\
W-Dm\equiv0\pmod{2^{n-3}},\qquad W\equiv Dm\pmod8.
\tag{RR-R61.5}
\end{gathered}
```

For even $u$, the OAC-R14 seam residues for states $0,1,2,3$ are
$(0,3,5,1)$ and $D\equiv7\pmod8$; for odd $u$ they are $(0,1,7,3)$
and $D\equiv5\pmod8$. Containment gives $h_2(I(K))\le h$.
Subtracting only these contained seam residues in
$S_+(I(K))\equiv S_+(I(L))-Dm\pmod8$ gives (RR-R61.1) in either
parity. Therefore a forbidden source cannot have an admitted $(n-1)$-prefix,
proving the strict-depth part of (RR-R61.2).

For a prefix $[1,8a+r]$, $0\le r<8$, the allowed counts are
$a\#\mathcal A_h+p_h(r)$, where the four prefix rows are

| $h\backslash r$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 2 | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 2 |
| 3 | 0 | 0 | 1 | 1 | 2 | 2 | 2 | 3 |

Each set has at most four residues and $p_h(r)\le\lfloor r/2\rfloor$.
Thus at most $\lfloor m_*/2\rfloor$ bounded sources can pass the first
period. This proves the count in (RR-R61.2), the bound on $M$, and the
bound on $F$. Distinct mixed cylinders contain distinct sources of each
sign, so $C_{\pm}(b)\le\min(U,V)\le\lfloor M/2\rfloor$. This
proves (RR-R61.3), including $m_*=0,1$.

For (RR-R61.4), RR-R31 places plus sources in $[1,A]$ and minus sources
in $[q+1,q+R]$. Odd $D>1$ does not divide the power of two $Q$.
Writing $E_L/D=m_*+\eta$ and $Q/D=q+\phi$, with
$0\le\eta<1$ and $0<\phi<1$, gives $A\in\{R-1,R\}$.
For $R=0$ no survivor exists. For $R=8t+r\ge1$, let $w_h(r)$ be
the maximum allowed count in a cyclic interval of $r$ residues. Its rows are

| $h\backslash r$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 | 2 | 2 | 2 | 2 |
| 2 | 0 | 1 | 1 | 2 | 2 | 2 | 3 | 3 |
| 3 | 0 | 1 | 2 | 2 | 3 | 3 | 4 | 4 |

The total source capacity is at most
$2t\#\mathcal A_h+p_h(r)+w_h(r)$. For $h\le2$ this is at most $R$.
For $h=3$ it exceeds $R$ only at $r=2,4$, and then by exactly one.
In either case the maximizing minus window uniquely starts at residue $7$,
so $q\equiv6\pmod8$. The endpoint $R$ is allowed; $A=R-1$ would
remove the sole surplus. At $A=R$ the respective capacities are $R/2$
and $R/2+1$. Hence $M>R$ saturates both inventories and gives all the
equalities in (RR-R61.4). Finally
$R+1=M\le\lfloor(q+R)/2\rfloor$ implies $q\ge R+2$. $\square$

**Scope.** The first-period bound does not require minimality, terminal
matching or the transition mass window. It counts genuine descendant-prefix
failures, but supplies no nonreusable original-orbit cost. The transition
bound rules out the population premise $C_{\pm}(b)>F$; it does not rule
out adjacent return cycles themselves. The survivor-rich classification is
necessary, not sufficient. The same nested residues constrain mass-compatible
proper filters on a fixed parent in the row strip, without proving response
attainment or integer closure.

**Provenance.** TIGR7/02 C15–C17 seam transport and first-period typing;
LOP8/23 C3/C5 nested-source refinement and exact saturation; independent
review and direct prefix-proof clarification in
[LOP8/23](../../../coordination/rounds/cr08/2026-09-30-cr08-LOP8-23-work.md).

## RR-R62. Modulus-32 Bound On The Survivor-Rich Inventory

**Status: Proved conditional on the survivor-rich branch of RR-R61.**
Retain all hypotheses and notation of (RR-R61.4), including $M>R$.

**Bound Result.**

```math
R\in\{2,4\},\qquad
(U,V,M)\in\{(1,2,3),(2,3,5)\},\qquad F=q-1.
\tag{RR-R62.1}
```

For $u\ge7$, put
$\mathcal B_5=\{x\in\mathcal T_{u,z}^{\mathrm{cl}}:A_2(x)<5\}$.
With $c_i=(1,u-2-i)$ for $i=0,1,2$, define

```math
\begin{gathered}
d=(1,u-5),\quad e=(2,u-4),\quad
f=(1,u-6),\quad g=(2,u-5),\\
P_0=\{c_0,c_1,c_2,e\},\quad
P_1=P_0\cup\{g\},\quad
P_2=P_1\cup\{d\},\quad P_3=P_2\cup\{f\}.
\tag{RR-R62.2}
\end{gathered}
```

The parent projection $P=I(L)\cap\mathcal B_5$ satisfies

```math
(P=P_1\ \text{and}\ q\equiv14\pmod{16})
\quad\text{or}\quad
(P=P_2\ \text{and}\ q\equiv6\pmod{16}).
\tag{RR-R62.3}
```

**Proof.** On the strip $1/3<z/n<2/5$, solving $A_2=u+a-b-3$
gives $an\le(A_2+3)z$. For binary layers $0,1,2,3,4$ there are
respectively $1,1,1,2,2$ cells, precisely the seven in (RR-R62.2).
Their reverse-product order is generated by
$c_0\prec c_1\prec c_2\prec d\prec f$,
$e\prec c_2$, and $e\prec g\prec d$.
Since RR-R61 forces $h=3$, the parent projection is one of $P_0,P_1,P_2,P_3$.

For $A=A_2(a,b)$, $D\equiv-3^u\pmod{32}$ gives

```math
D^{-1}s_+(a,b)\equiv-2^A3^{a-A-4}\pmod{32}.
\tag{RR-R62.4}
```

Negative powers mean inverses of the odd unit $3$. In the order
$(c_0,c_1,c_2,d,e,f,g)$ the normalized weights are
$(13,30,20,24,8,16,16)$ modulo $32$. For each parent $P$ let
$\mathcal R(P)=\{D^{-1}(S_+(P)-S_+(J))\bmod32:J\subseteq P
\text{ is an induced order ideal}\}$. The normalized prefix sums of the
five-cell chain and the two-cell chain $(e,g)$ are respectively
$(0,13,11,31,23,7)$ and $(0,8,24)$. A child uses prefix lengths
$(i,j)$ with $i\ge3\Rightarrow j\ge1$ and $i\ge4\Rightarrow j=2$.
The four parent masses are $7,23,15,31$ modulo $32$. Subtracting all
contained child prefix sums gives

| $P$ | $\mathcal R(P)$ |
|---|---|
| $P_0$ | $\{0,7,18,20,26,28,31\}$ |
| $P_1$ | $\{0,2,4,10,12,15,16,18,20,23,31\}$ |
| $P_2$ | $\{0,2,4,7,8,10,12,15,23,24,26,28\}$ |
| $P_3$ | $\{0,7,8,10,12,16,18,20,23,24,26,28,31\}$ |

This is an outward residue test for proper nonempty children. More precisely,
every induced $J\subseteq P$ extends by downward closure to an ideal
inside $I(L)$ with the same low-cell projection. All omitted weights are
divisible by $32$. Empty and unchanged children are included in the table;
retaining them can only enlarge the residue image. RR-R31's removed mass
$Dm\pm Q$, with $32\mid Q$, requires every actual survivor source
to lie in $\mathcal R(P)$.

RR-R61 forces source $2$ in the plus inventory, eliminating $P_0,P_3$.
For $P_1$, missing source $7$ eliminates every $R\ge10$.
For $P_2$, missing source $16$ eliminates every $R\ge18$.
The only additional sizes allowed by $R\equiv2,4\pmod8$ are $10,12$.
At either size, their minus interval contains forbidden residue $16$ if
$q\equiv6,14\pmod{32}$ and forbidden residue $31$ if
$q\equiv22,30\pmod{32}$. Thus only $R=2,4$ remain. Checking their
two- or four-slot minus windows gives (RR-R62.3), and RR-R61 supplies
the exact populations in (RR-R62.1).

For the omitted small rows, the only positive coprime strip row with $u<7$
is $(u,z)=(5,3)$. Its full cell triangle is $P_0$, whose image omits
source $2$, so it has no survivor-rich branch. There is no strip row at
$u=6$; the sole strip row at $u=7$ has $D<0$. Thus no eligible row is
lost to the seven-cell argument. $\square$

**Scope.** These are necessary restrictions on a conditional population,
not a zero-exclusion theorem. The surviving projections do not establish
the exact filter masses, response attainment or root closure. The size bound
uses five binary layers; it does not follow from the surplus $M-R=1$ alone.

**Provenance.** LOP8/23 low-binary signature investigation, with independent
analytic derivation and review by separate helpers. The bounded four-row
probe is supporting calibration only; the proof above is uniform and does
not use numerical extrapolation. Source and review receipts:
[LOP8/23](../../../coordination/rounds/cr08/2026-09-30-cr08-LOP8-23-work.md).

## RR-R63. Common-Parent Survivor Filters And Minus-Lattice Obstruction

**Status: Proved conditional on the actual survivor-rich branch of
RR-R61/R62.** Retain its containment-minimal positive zero parent, row strip,
$2\le b<n$, $Q=2^{n-2+b}$, $G=2^{b-2}$, $q=\lfloor Q/D\rfloor$,
and write $s=Q-qD\in(0,D)$. The source populations are the actual saturated
survivors, not merely filters with formally compatible masses. Put
$x_0=X_0^{\mathrm{odd}}(L)$.

Their common root and actual returns require precisely the following
necessary residue cases:
```math
\begin{array}{c|c|c|c}
R&b\text{ parity}&q\bmod24&-x_0\bmod3\\ \hline
2&\text{even}&6&2\\
2&\text{even}&14&1\\
2&\text{odd}&22&2\\
4&\text{even}&14&1\\
4&\text{odd}&22&2
\end{array}
\tag{RR-R63.1}
```

**Proof.** RR-R31 gives return multipliers $m+G$ for plus sources and
$m-G$ for minus sources. The canonical root and attained odd return are
ternary units (RR-R58/R60). Thus all return multipliers omit the same
nonzero residue $c=-x_0\bmod3$. RR-R62 leaves $R=2,4$; their plus sets
are respectively $\{2\}$ and $\{2,4\}$ and their minus sets
$\{q+1,q+2\}$ and $\{q+1,q+2,q+4\}$. RR-R61 gives
$q\bmod24\in\{6,14,22\}$, and $G\bmod3$ is $1$ for even $b$ and $2$
for odd $b$. Substituting these values and requiring their union to omit
$c\in\{1,2\}$ gives the five displayed cases. $\square$

For $R=4$, denote the plus filters by $F_2^+,F_4^+$ and the minus filters by
$N_1,N_2,N_4$. Their exact common-parent masses are
```math
\begin{aligned}
S_+(F_2^+)&=(q+2)D+s,& S_+(F_4^+)&=(q+4)D+s,\\
S_+(N_1)&=D-s,&S_+(N_2)&=2D-s,&S_+(N_4)&=4D-s.
\end{aligned}
\tag{RR-R63.2}
```
Each exact target has at most one legal filter on a fixed full parent,
by OAC-R19's numerator/filter injectivity.

Use the low cells and parent projections $P_1,P_2$ of RR-R62. In column
order $(F_2^+,F_4^+,N_1,N_2,N_4)$, the unique intersections with $\mathcal B_5$ are
```math
\begin{array}{c|c|c|c|c|c}
\text{parent};q\bmod32&F_2^+&F_4^+&N_1&N_2&N_4\\ \hline
P_1;14&
\{c_1,c_2,g\}&\{c_2,g\}&\{c_0,c_1,c_2,g\}&\{g\}&\{c_1,c_2\}\\
P_1;30&
\{c_1,c_2,g\}&\{c_2,g\}&\{c_0,c_1,c_2\}&\varnothing&\{c_1,c_2,g\}\\
P_2;6&
\{c_1,c_2,d,e,g\}&\{c_2,d,e,g\}&\{c_0,c_1,c_2,d,g\}&\{d,g\}&\{c_1,c_2,d\}\\
P_2;22&
\{c_1,c_2,d,e,g\}&\{c_2,d,e,g\}&\{c_0,c_1,c_2,d\}&\{d\}&\{c_1,c_2,d,g\}
\end{array}
\tag{RR-R63.3}
```

**Proof.** RR-R62 gives normalized weights
$(13,30,20,24,8,16)$ modulo $32$ on $(c_0,c_1,c_2,d,e,g)$.
Its induced order is generated by
$c_0\prec c_1\prec c_2$, $e\prec c_2$, $e\prec g$, and $c_2,g\prec d$
when $d$ is present. The 11 or 12 induced child ideals in the two parent
projections have distinct complementary mass residues, listed in RR-R62.
Since $32\mid Q$, a source $m$ requires complementary residue $m\bmod32$.
Subtracting the contained child ideals and selecting those five residues
gives exactly the table. This is low-cell decoding, not full-filter existence.
$\square$

**Bound Result.** In both $R=2$ and $R=4$ branches,
```math
D-s\ge19\cdot3^{u-5},\qquad \frac D{3^u}>\frac{19}{243}.
\tag{RR-R63.4}
```
For $R=4$, the four table rows sharpen the last lower bound respectively to
```math
\frac D{3^u}>
\frac{73}{729},\quad \frac{19}{243},\quad
\frac19,\quad \frac{65}{729}.
\tag{RR-R63.5}
```

**Proof.** The source $q+1$ removes the three seam cells
$c_0,c_1,c_2$ of masses $3^{u-3},2\cdot3^{u-4},4\cdot3^{u-5}$.
Their sum is $19\cdot3^{u-5}$ and its full mass is $D-s<D$.
The source residue is $7\bmod8$ also for $R=2$, so the same three cells
are removed there by OAC-R14. For $R=4$, add the extra cells specified in
the $N_1$ column: $s_+(d)=8\cdot3^{u-6}$ and
$s_+(g)=16\cdot3^{u-6}$. This gives the four bounds. $\square$

For $R=4$, the legal lattice generated by the three minus filters satisfies
```math
\mathscr L_-:=\langle N_1,N_2,N_4\rangle_{\cup,\cap},
\qquad
H\in\mathscr L_-,\ H\ne\varnothing
\Longrightarrow D\nmid S_+(H).
\tag{RR-R63.6}
```
In fact, the supplied plus filters forbid every legal filter of mass $2D$
or $4D$ on that same parent.

**Proof.** Any nonempty generated filter has mass at most
$7D-3s<7D$. A neutral one would have mass $kD$, $1\le k\le6$.
At parent seam $3$, OAC-R14 permits only $k=2,4$ in that range,
with child seam $1,2$ respectively. On the ordered minus generators the
membership vectors of $c_0,c_1,c_2$ are
$(1,0,0),(1,0,1),(1,0,1)$.
Any monotone union/intersection expression therefore removes none of the
three, exactly $c_1,c_2$, or all three. It cannot remove only $c_2$,
so $k=4$ is impossible and only mass $2D$ remains.

If a legal filter $H$ had mass $2D$, its mass would differ from
$S_+(F_2^+)=2D+Q$ by the lift modulus $Q$. Their child lift residues would
coincide modulo $2^{n-2}$, so RR-R20.3 would force equal children and
equal removed masses, a contradiction. The same argument with $F_4^+$
forbids mass $4D$. Thus the remaining $2D$ possibility is absent.
$\square$

**Scope.** The residue cases require actual returns with one common root;
literal mass realizations alone do not supply them. The minus-lattice
conclusion is a conditional method limit, not exclusion of the survivor-rich
branch. It does not settle mixed plus/minus generated expressions, the $R=2$
realization problem, the other RR-R56 arm, or whole-row exclusion.

**Provenance.** TIGR7/02 C24–C25 reviewed in LOP8/A34; TIGR7/03 C1/C2/C4
reviewed in KITE7/07 D8-B/D. This result consolidates their accepted
common-root cases, low-cell decoder, mass bounds and minus-only obstruction.
Reviews and retained auxiliary claims:
[CR08 closeout](../../../coordination/rounds/cr08/2026-09-30-cr08-LOP8-31-int.md).


## RR-R64. Shared Residual Targets And A Forced-Mass Exclusion

**Status: Proved conditional.** The first identity applies to any supplied
legal common parent and contained upper core. The later exclusion assumes
the explicit d4 geometry and pins below; it does not assert these for every
RR-R63 parent or promote the entire finite projection atlas to a theorem.

Use a row in the common domain. Write the return depth as $\beta\ge2$,
$Q=2^{n+\beta-2}=qD+s$, $0<s<D$. Suppose upper filters $F,C$ on one legal
parent $I$ contain the same upper filter $H$, with

```math
S_+(F)=2D+Q,\qquad S_+(C)=2D-s,\qquad
S_+(H)=D+e,\quad0<e<D.
\tag{RR-R64.1}
```

For $M=I\setminus H$, OAC-R24 gives the exact simultaneous realization
condition, with all supplied membership pins retained:

```math
\begin{aligned}
A_F,A_C&\in\mathcal U(M),\\
S_+(A_F)&=2D+Q-S_+(H),\\
S_+(A_C)&=2D-S_+(H)-s<S_+(H),\\
F&=H\cup A_F,\qquad C=H\cup A_C.
\end{aligned}
\tag{RR-R64.2}
```

The two targets refer to the same $M$. Full parent-zero and actual-return
conditions are additional requirements, unused in the obstruction below.

### Specified d4 carrier

Assume $u\ge14$, $n>17$, $z/n<3/8$. For a Frobenius cell $(a,b)$ use
$(a,A)$ coordinates with $A=u+a-b-3$. Then

```math
s_+(a,A)=2^A3^{u+a-A-4},\qquad
(a,A)\preceq(a',A')\iff a\ge a'\ \text{and}\ a-A\ge a'-A',
\qquad an\le(A+3)z.
\tag{RR-R64.3}
```

Let $H=U_I(c_H)$ for $c_H=(4,8)$ in these coordinates, with
$S_+(H)=704\,3^{u-8}$. Put $\mathcal B_{11}=\{x:A(x)<11\}$.
Assume the exact residual low component and plus pin are

```math
\begin{gathered}
M\cap\mathcal B_{11}=M_{\rm lo}
=\{c_0,c_1,c_2,e_0,g_0,i_0,j_0\},\\
(c_0,c_1,c_2,e_0,g_0,i_0,j_0)
=((1,0),(1,1),(1,2),(2,3),(2,4),(2,5),(3,6)),\\
A_F\cap\mathcal B_{11}=\{c_1,c_2,g_0,i_0\},\qquad
S_+(A_F\cap\mathcal B_{11})=510\,3^{u-8}.
\end{gathered}
\tag{RR-R64.4}
```

For $r=q\bmod2048$, assume one of the three low minus pins:

```math
\begin{array}{c|c|c}
r&A_C\cap\mathcal B_{11}&\ell_r\text{ where its mass is }\ell_r3^{u-8}\\ \hline
30&\{i_0,j_0\}&288\\
222&\{i_0\}&96\\
1342&\varnothing&0.
\end{array}
\tag{RR-R64.5}
```

These are the explicitly retained hypotheses from the reviewed d4 carrier;
the theorem is usable directly for any legal completion with these data.

**Bound Result.** Every such simultaneous realization satisfies

```math
x_{11}=(5,11)\in A_F\subseteq M,\quad x_{12}=(5,12)\notin M,
\qquad
M=M_{\rm lo}\sqcup\{x_{11}\}\sqcup M_{\ge14},
\tag{RR-R64.6}
```

where every cell in $M_{\ge14}$ has $a\ge6$, $A\ge14$ and the three
displayed components are pairwise incomparable. Define the integer

```math
b_{\rm tail}=\frac{6561(q+2)+704+\ell_r}{2048}.
\qquad b_{\rm tail}\equiv0\text{ or }7\pmod8.
\tag{RR-R64.7}
```

The final congruence is necessary. More sharply,

```math
q\equiv16414\pmod{32768}
\quad\Longrightarrow\quad
\text{no simultaneous realization satisfying (RR-R64.1)--(RR-R64.5)}.
\tag{RR-R64.8}
```

**Proof of the component restriction.** If a residual cell with $a\le4$
has $A-a\ge4$, it lies above $c_H$ and therefore in $H$, a contradiction.
If $A-a<4$, it is already in $\mathcal B_{11}$. Thus every residual cell
outside $M_{\rm lo}$ has $a\ge5$. The triangle inequality and $z/n<3/8$
give $8a<3(A+3)$. The first possible cells at layers 11 and 12 are uniquely
$x_{11}$ and $x_{12}$; every cell with $a\ge6$ has $A\ge14$.

After removing the plus low pin, its tail target obeys

```math
T_F\equiv-14336\,3^{u-8}\pmod{2^n},\qquad \nu_2(T_F)=11,
\qquad
T_F-s_+(x_{11})\equiv-2^{17}3^{u-10}\pmod{2^n}.
\tag{RR-R64.9}
```

Here $Q\equiv0\pmod{2^n}$, $D\equiv-3^u\pmod{2^n}$, and
$s_+(x_{11})=2^{11}3^{u-10}$. The unique layer-11 cell is forced.
If $x_{12}\in M$, upper closure forces it into $A_F$; all other remaining
weights are divisible by $2^{13}$, so the remaining mass would have
valuation 12, contradicting (RR-R64.9). Since $M$ is an ideal, its $a=5$
column stops at $x_{11}$. In coordinates $(a,A-a)$, low cells have
$a\le3,A-a\le3$, $x_{11}$ has $(5,6)$, and high cells have
$a\ge6,A-a\ge8$. The order in (RR-R64.3) proves incomparability.

**Proof of the quotient restrictions.** Subtract the minus low pin. Its
remaining target is

```math
T_C\equiv-[6561(q+2)+704+\ell_r]3^{u-8}
=-2^{11}b_{\rm tail}3^{u-8}\pmod{2^n}.
\tag{RR-R64.10}
```

The three specified classes make $b_{\rm tail}$ integral. Put
$\varepsilon=\mathbf1_{\{x_{11}\in A_C\}}$. The high-component mass is
divisible by $2^{14}$, so $9b_{\rm tail}+\varepsilon\equiv0\pmod8$.
This gives (RR-R64.7), with $\varepsilon=0$ in class 0 and 1 in class 7.
If actual RR-R63 return labels are also imposed, each binary class must
be combined with its compatible depth/root case; a binary residue alone
does not choose a modulo-96 label.

For (RR-R64.8), write $q=30+2048k$. Then $\ell_r=288$ and
$b_{\rm tail}=103+6561k\equiv15\pmod{16}$ precisely when
$k\equiv8\pmod{16}$. Thus the successive tail valuations, before and
after subtracting $x_{11}$, are 11 and 14. At layer 14 the triangle bound
gives $a<51/8$; outside the stopped $a=5$ column the unique possible cell
is $y_{14}=(6,14)$, which is forced. The four distinct compulsory cells give

```math
\begin{aligned}
S_+(A_C)&\ge S_+(\{i_0,j_0,x_{11},y_{14}\})\\
&=(288\cdot81+2048\cdot9+16384)3^{u-12}\\
&=58144\,3^{u-12}>57024\,3^{u-12}=S_+(H).
\end{aligned}
\tag{RR-R64.11}
```

This contradicts (RR-R64.2). If a proposed completion lacks either forced
cell, its valuation condition already fails. No deeper reconstruction or
parent-zero equation is used. $\square$

**Scope and provenance.** VLT9A C16/C29 and LOP8/16 G2, with independent
NOVA/IBEX/OTTR reviews recorded in the
[CR09 integration receipt](../../../coordination/rounds/cr09/2026-10-01-cr09-LOP8-17-int.md).
The low pins are supplied hypotheses here. The reviewed finite K11 atlas,
d5/d6 frontiers, complete C36 CRT bookkeeping and individual packet controls
remain supporting records there. Neither scalar compatibility nor nonrejection
by these necessary tests establishes a legal full residual witness, parent-zero,
an actual return, or whole-row exclusion.

## RR-R65. Dyadic Landing Transport And Two Saturation Interfaces

**Status: Proved conditional on the stated supplied population; saturation
and child-minimality are imposed only where displayed.** Reuse the cylinder,
bounded-source and parent-incidence definitions (RR-LC.1)–(RR-LC.3). In
particular, $L\in\mathcal Z_{u,z}$ is canonically maximum-rooted,
$E_L\ge D$, $2\le b<n$ and $P\in\operatorname{DescPref}_L(b)$. Assume

```math
\begin{gathered}
\varnothing\ne\mathscr M\subseteq\mathscr A_P\cap\operatorname{Surv}_b(L),
\qquad K_m\ne0\quad(m\in\mathscr M),\\
g:=b-2,\qquad \gamma:=\operatorname{Gap}_b=2^g,\qquad
v:=\nu_2(S_L),\qquad E_L<2\operatorname{MassStep}_b=2^{n+1}\gamma,\\
M_m:=\operatorname{RemMass}_L(K_m),\qquad
\mu(m):=\operatorname{NextMult}_L(m),\qquad
\operatorname{MassSpan}_L(\mathscr M):=
\max_{m\in\mathscr M}M_m-\min_{m\in\mathscr M}M_m.
\end{gathered}
\tag{RR-R65.1}
```

Here $g,\gamma,v,\mu$ are local abbreviations. The maximum-root convention
does not assert that $x_0$ is the least orbit state.

**Source floor, three-step law and neutral anti-transfer.** Without
child-minimality,

```math
\begin{gathered}
\operatorname{FirstShift}(L)=v+2,\qquad
\nu_2(m)\ge v,\quad M_m>0\quad(m\in\mathscr M),\\
\mu(m)=\frac{3^um+M_m}{2^n}\in\mathscr A_P,\qquad
\mu(m)\in\{m-\gamma,m,m+\gamma\},\\
\mu(m)=m
\iff M_m=Dm
\iff K_m\in\mathcal Z_{u,z},\ K_m<L.
\end{gathered}
\tag{RR-R65.2}
```

Write $\mathcal O_{\mathrm{odd}}(J)$ for the set of odd states of a
full-zero profile $J$ on the common row. Then

```math
J,K\in\mathcal Z_{u,z},\quad J\ne K
\Longrightarrow
\mathcal O_{\mathrm{odd}}(J)\cap\mathcal O_{\mathrm{odd}}(K)=\varnothing.
\tag{RR-R65.3}
```

In particular, a neutral source in (RR-R65.2) is the root of a proper
full-zero child and is not an original-parent phase.

**Exact transport and canonical landing quotas.** For a nonneutral source,
write $\mu(m)=m+\sigma_m\gamma$, $\sigma_m\in\{-1,1\}$, and
$a=\nu_2(m)$. Then

```math
\nu_2(\mu(m))=
\begin{cases}
a,&a<g,\\
g,&a>g,\\
g+\nu_2(m/2^g+\sigma_m)>g,&a=g.
\end{cases}
\tag{RR-R65.4}
```

Use the actual landing source and target sets

```math
\begin{gathered}
\mathscr M_{\mathrm{hit}}
:=\{m\in\mathscr M:T^n(x_0+4m)\in\mathscr O_P\},\qquad
\mathscr T_{\mathrm{hit}}:=\mu(\mathscr M_{\mathrm{hit}})
\subseteq\mathscr H_P,\\
q_c:=\#\{r\in\mathscr H_P:\nu_2(r)=c\}\quad(c\ge0),\qquad
Q_{>v}:=\sum_{c>v}q_c.
\end{gathered}
\tag{RR-R65.5}
```

The $q_c$ count distinct bounded parent-phase multipliers in this same
cylinder. They may be replaced in upper bounds below by independently
licensed upper capacities; no phase-capacity theorem is assumed here.

On the **child-minimal** branch

```math
\{J\in\mathcal Z_{u,z}:J\le L\}=\{L\},
\tag{RR-R65.6}
```

RR-R31 gives one global alias allowance:

```math
\begin{gathered}
|\mathscr T_{\mathrm{hit}}|
=|\mathscr M_{\mathrm{hit}}|-\epsilon_{\mathrm{hit}},\qquad
\epsilon_{\mathrm{hit}}\in\{0,1\},\\
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\gamma
\Longrightarrow\epsilon_{\mathrm{hit}}=0,\\
g<v\Longrightarrow
\left\{\begin{aligned}
\nu_2(\mu(m))&=g&& (m\in\mathscr M),\\
|\mathscr M_{\mathrm{hit}}|&\le q_g+\epsilon_{\mathrm{hit}}.
\end{aligned}\right.
\end{gathered}
\tag{RR-R65.7}
```

At the first-shift boundary $g=v$, define the landed-source mass buckets

```math
\ell_=:=\#\{m\in\mathscr M_{\mathrm{hit}}:\nu_2(M_m)=v\},\qquad
\ell_>:=\#\{m\in\mathscr M_{\mathrm{hit}}:\nu_2(M_m)>v\}.
\tag{RR-R65.8}
```

For every nonneutral source at $g=v$, its mass and source parity agree,
and its endpoint lies in the opposite bucket:

```math
\begin{gathered}
M_m/2^v=D(m/2^v)+\sigma_m2^n
\equiv m/2^v\pmod2,\\
\nu_2(M_m)=v\iff\nu_2(m)=v\iff\nu_2(\mu(m))>v,\\
\nu_2(M_m)>v\iff\nu_2(m)>v\iff\nu_2(\mu(m))=v,\\
\boxed{(\ell_>-q_v)_++(\ell_=-Q_{>v})_+
\le\epsilon_{\mathrm{hit}}.}
\end{gathered}
\tag{RR-R65.9}
```

Here $(x)_+=\max\{x,0\}$; the last line assumes (RR-R65.6). The allowance
is shared across both target buckets, not supplied separately to each.
The mass parity and source parity are the same datum.

**Bound Result. Child-minimal pre-first-shift saturation.** Add (RR-R65.6),
$g<v$ and the saturation hypothesis

```math
N_P+|\mathscr M|=C_P.
\tag{RR-R65.10}
```

Then

```math
\begin{gathered}
\mathscr A_P\setminus\mathscr M=\mathscr H_P=\mathscr F_P,
\qquad \mathscr M_{\mathrm{hit}}=\mathscr M,\\
\boxed{|\mathscr M|\le q_g+\epsilon_{\mathrm{hit}},\qquad
H_P\ge A_P-q_g-\epsilon_{\mathrm{hit}}.}
\end{gathered}
\tag{RR-R65.11}
```

No source-span or maximal-run hypothesis is needed for the all-landing
conclusion. A strict collision-exclusion span only improves its alias
allowance to zero.

**Bound Result. Nonminimal saturation with neutral source sinks.** Drop
(RR-R65.6), retain (RR-R65.1) and saturation (RR-R65.10), and assume the
strict strong span

```math
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\gamma.
\tag{RR-R65.12}
```

Define

```math
\begin{gathered}
\mathscr N:=\{m\in\mathscr M:K_m\in\mathcal Z_{u,z}\},\qquad
\mathscr U:=\mathscr M\setminus\mathscr N,\qquad
N_{\mathrm{src}}:=|\mathscr N|,\\
R_{\mathscr U}:=\operatorname{RunCnt}_{\gamma}(\mathscr U),
\end{gathered}
\tag{RR-R65.13}
```

where $\operatorname{RunCnt}_{\gamma}$ counts maximal runs of consecutive
points with spacing $\gamma$, and is zero on the empty set. Then

```math
\begin{gathered}
\boxed{|\mathscr T_{\mathrm{hit}}|
=|\mathscr M_{\mathrm{hit}}|
\ge(R_{\mathscr U}-N_{\mathrm{src}})_+,}\\
g<v\Longrightarrow(R_{\mathscr U}-N_{\mathrm{src}})_+\le q_g,\\
g=v\Longrightarrow(R_{\mathscr U}-N_{\mathrm{src}})_+
\le q_v+Q_{>v}.
\end{gathered}
\tag{RR-R65.14}
```

At $g=v$ the two-bucket inequality (RR-R65.9) also holds with right-hand
side zero for this nonminimal branch. $N_{\mathrm{src}}$ counts neutral
source multipliers in the supplied population, not all proper full-zero
children of $L$.

**Proof.**

1. The column mass identity from (RR-C.6) gives
   ```math
   S_L=\sum_{t:L_t>0}
   2^{j_t(L)-2}(2^{L_t}-1)3^{u-1-t}.
   ```
   Since $j_t(L)$ is strictly increasing and the other factors in each
   summand are odd, the first supported column is the unique term of least
   dyadic valuation. Thus $\nu_2(S_L)=\operatorname{FirstShift}(L)-2$.
   Every child $K\le L$ agrees with the parent's parity word before this
   first shift. RR-R20 gives such a complete legal first word for each
   supplied survivor. Parity coding puts the first disagreement between
   $x_0$ and $x_0+4m$ at physical position $2+\nu_2(m)$; this cannot
   precede the first shift. This proves the source floor.

2. Terminal matching and RR-R26 give
   $\mu(m)=(3^um+M_m)/2^n$ and $\mu(m)\equiv m\pmod\gamma$.
   Nonempty children give $0\le M_m\le E_L$, while $Dm\le E_L$.
   Consequently $0<\mu(m)\le E_L/D$, so the integer endpoint is bounded
   and in the same cylinder $\mathscr A_P$. The defect
   $M_m-Dm=2^n(\mu(m)-m)$ is a multiple of $2^n\gamma$ with absolute
   value below $2^{n+1}\gamma$, proving the three-step law. A zero defect
   gives $\rho(w(K_m))=D(x_0+4m)$, hence a proper full-zero child.
   Conversely, a full-zero child has $D\mid M_m$; either nonzero defect
   would imply $D\mid2^n\gamma$, impossible for odd $D>1$. This proves
   the equivalence in (RR-R65.2). If $M_m=0$, positivity of $m$ forces
   the defect to be $-2^n\gamma$, again implying $D\mid2^n\gamma$.
   Thus all displayed mass valuations are of positive integers.

3. If two full-zero profiles share an odd state, deterministic odd-state
   dynamics give the same cyclic orbit and parity word. Coprimality of
   $u$ and $n$ makes that word primitive, and the unique coprime
   maximum-walk rooting makes its legal profile unique. This proves
   (RR-R65.3). RR-R26 also makes every survivor start disjoint from the
   parent orbit. Thus actual landing targets are external to $\mathscr M$,
   and neutral fixed-point sources do not land on the parent.

4. Factoring the smaller power of two in $m+\sigma_m2^g$ proves
   (RR-R65.4). On the child-minimal branch RR-R31 excludes zero steps and
   gives the unique external double fiber and its exact span
   $2\cdot3^u\gamma$. This proves the first two lines of (RR-R65.7).
   The source floor yields its last line. At $g=v$, division of
   $M_m=Dm+\sigma_m2^n\gamma$ by $2^v$ gives (RR-R65.9)'s parity
   equivalences. The two target buckets are disjoint. Each bucket's
   positive overflow above its actual parent count is at most its alias
   count, and the two alias counts sum to $\epsilon_{\mathrm{hit}}$.
   This proves the quota without double-counting the allowance.

5. Under (RR-R65.10), RR-R30.2 identifies
   $\mathscr A_P\setminus\mathscr M=\mathscr H_P=\mathscr F_P$.
   In the child-minimal pre-first-shift case every source has valuation
   at least $v$, whereas every endpoint has valuation $g<v$. Thus every
   endpoint lies outside $\mathscr M$ and hence in $\mathscr H_P$.
   All sources land; (RR-R65.7) and
   $H_P=A_P-|\mathscr M|$ prove (RR-R65.11).

6. On the nonminimal branch only sources in $\mathscr U$ move. The
   nonzero-step mass inequalities are
   ```math
   \mu(m)=m+\gamma\Longrightarrow Dm\le E_L-2^n\gamma,
   \qquad
   \mu(m)=m-\gamma\Longrightarrow Dm\ge2^n\gamma.
   ```
   Since $E_L<2^{n+1}\gamma$, every upward source precedes every downward
   source. A mixed adjacent up/down pair has removed-mass difference
   $(2^n+3^u)\gamma>2\cdot3^u\gamma$, contrary to (RR-R65.12).
   Each maximal run of $\mathscr U$ is therefore one-directional and has
   exactly one exit outside $\mathscr U$. Its target is either a neutral
   source in $\mathscr N$, or a candidate outside $\mathscr M$, which
   saturation identifies as a parent phase.

7. Two nonneutral sources reaching the same multiplier $r$ must be
   $r-\gamma$ and $r+\gamma$. Their removed masses are respectively
   $Dr+3^u\gamma$ and $Dr-3^u\gamma$, with difference
   $2\cdot3^u\gamma$. The strict span excludes this pair. Thus each
   neutral source absorbs at most one run exit, and the remaining exits
   reach distinct parent phases. It also excludes all double landing
   fibers, proving the first line of (RR-R65.14). Transport (RR-R65.4)
   gives its shell bounds and the zero-alias first-shift quota.

**Scope.** These statements supply neither a nonempty survivor population
nor saturation, a strong span, or a landing-parity balance. Without
saturation, outer vacancies can receive exits. Neutral source sinks can
make the nonminimal lower bound zero. The span in (RR-R65.12) is strict:
equality permits both a double parent target and two exits into one neutral
sink. Empty-child sources are excluded and remain subject to RR-R31.8;
they cannot be removed while silently retaining saturation. The two
saturation interfaces do not exclude the whole RR-R56 complementary
branch. Source/filter masses alone do not create original-parent incidence.

**Provenance.** MESA9/06 H1-K1/K2/K6/K8, independently accepted in
[RHO9A/06](../../../coordination/rounds/cr09/2026-10-01-cr09-RHO9A-06-work.md#mesa-k1-disposition)
and its
[final dispositions](../../../coordination/rounds/cr09/2026-10-01-cr09-RHO9A-06-work.md#mesa-final-dispositions);
RHO9A/06 H2-T1, accepted in
[MESA9/06](../../../coordination/rounds/cr09/2026-10-01-cr09-MESA9-06-work.md#peer-rho-disposition);
RHO9A/06 H2-T9/T12/T13, independently accepted in
[MESA9/07](../../../coordination/rounds/cr09/2026-10-01-cr09-MESA9-07-rev.md).
The source-floor proof includes the first-support mass decoder used by
H1-K1. No unreviewed H1-J capacity statement is imported.

## Open Boundary

The displayed intersection characterizes a proposed proper zero descendant;
it does not force one. No exposure-to-intersection implication, response-atom
classification, or second-zero-to-comparable-pair theorem is established.
The response-box criteria supply finite interval decisions only when their
stated tests fire. Logarithmic terminal parity agreement forces a bounded
survivor to close, but no initial survivor occupancy or unrestricted
lift-persistence theorem is established. RR-R57 forces exposure only
asymptotically; it supplies no numerical cutoff or survivor existence.
The joint inventory requires a supplied survivor population;
saturation and absence of parent landings remain additional hypotheses.
The sharp observation costs apply only to the stated next-bit models.
No unrestricted reconstruction or nonreconstruction guarantee follows.

## Source Map

| Results | Foundations and distinction |
|---|---|
| `RR-R1` | [Canonical transfer](../../../results/ia-canonical-results.md), `IA-R1.1`–`IA-R1.3`, `IA-R2.0`; explicit scalar quotient presentation |
| `RR-R2`–`RR-R3` | [CRF](../../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md), `CRF-R6`–`CRF-R6a`; [SDP](../../signed-descent-polygon/results/signed-descent-polygon-results.md), `SDP-R18e`–`SDP-R18g`, `SDP-R18j`; [OAC](../../order-apery-carry/results/order-apery-carry-results.md), `OAC-R2`, `OAC-R18`; legal dyadic source and response denominator |
| `RR-R4` | Gauge specialization of `RR-R3`; constrained intermediate-zero composition |
| `RR-R5`–`RR-R6` | [GES](../../green-envelope-shadowing/results/green-envelope-shadowing-results.md), `GES-R2.5`–`GES-R2.6`; explicit weights, real extension, and relative-height hysteresis |
| `RR-R7` | [EIS](../../../certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md), `EIS-R17` numerator lift; relative-height rather than absolute-height coarea |
| `RR-R8` | `OAC-R18.2`, `CRF-R6a`; [canonical minimum-root locking](../../../results/ia-canonical-results.md), `IA-R2.22`, conditional only |
| `RR-R9` | `RR-R1`–`RR-R3`; sharp modular-solvability condition, rational dyadic identities, exact truncated-height information and reconstruction threshold |
| `RR-R10` | `RR-R1`–`RR-R2`, `RR-R9`; attained response boxes and an exact unique-integral-candidate test on legal child intervals |
| `RR-R11` | `RR-R1`–`RR-R2`, `RR-R10`, (RR-C.3); positive removed-cell response weights, exact progression-miss interpretation, and common full-$D$ obstruction |
| `RR-R12` | `RR-R9`–`RR-R11`; exact two-child counterexample to coarse root-box dominance, also rejected by a finer scalar mass-lattice test |
| `RR-R13` | Direct clipped-height numerator calculation; `RR-R2`, imported `SDP-R18j`; zero-parent checksum versus general same-phase test |
| `RR-R14` | `OAC-R3`, `RWZ-R6`, `RR-R2`, `RR-R6`; temporal edge translation and anchored strict depth bound |
| `RR-R15` | `RR-R3` valuation/recovery and noncyclic weighted telescoping; endpoint integrality plus an independent narrow corridor |
| `RR-R16` | Direct signed profile and two-component filter factorization; explicit local override of $D>1$ |
| `RR-R17` | [TRA](../../../shared-research/tractable-row-atlas/results/tra-mcc-results.md), `TRA-S125.1`; [SDP](../../signed-descent-polygon/results/signed-descent-polygon-results.md), `SDP-R18l.2`; support and exposure obstruct global mass corridors |
| `RR-R18` | `RR-R3`, `RR-R15`, positive integer parent and parity coding; unanchored legality, ordinary-prefix equivalence and parity-refined defect lattices |
| `RR-R19` | Legal bridge inequalities and `RR-R18`; prefix completion extrema, four/eight-column widths and conditional closing |
| `RR-R20` | `RR-R18`, rational parity coding; exact disjoint bounded survivor spectrum and same-child lift limitation |
| `RR-R21` | `RR-R18`, `RR-R20`, mechanical weight ceiling; logarithmic closing and exact neutral-multiplier stabilization; only the large-row multiplier bound invokes [CC-R11](../../../../cycle-bounds/cycle-bounds-results.md) |
| `RR-R22` | `RR-R18`–`RR-R20`, exact prefix telescoping and binary valuation; globally constrained four-column target, unique tail decoder, and conditional first-cap obstruction without an occupancy assertion |
| `RR-R23` | (RR-C.2), legal one-position dictionary and rational parity coding; `DX-R5` interval occupancy and `DX-R6` global prefix counting are overlap; exact descendant corridor, bounded trial occupancy and early-bottom population retain the specified parent |
| `RR-R24` | `RR-R23`, `RR-R18`, `RR-R21`; sharp next-bit observation costs and minimum-cost root fiber; the scalar no-neutral-child threshold is already `RR-R14.3`, and cylinder arithmetic is already `DX-R5` |
| `RR-R25` | `RR-R24`; `TRA-S98.1`–`.4`, `TRA-S100.1`, `TRA-S101.1`, `TRA-S107.2`; imported cap geometry, logarithmic-form-dependent polynomial root bound, exposure growth and nonzero phase yield actual rational families with optimal logarithmic prefix covers |
| `RR-R26` | RR-R18–RR-R21; coprime canonical-root uniqueness; disjoint parent/trial-start inventory and conditional source-span cylinder escape or neutral descent |
| `RR-R27` | RR-R26, full-word affine fixed-point identity, and coordinatewise minimum legality; saturated nonlanding failure forces a least-period noncoprime integer cycle with nonzero reduced minimum core |
| `RR-R28` | `RR-R18`, `RR-R21`, `RR-R23`, `RR-R26`; nonempty-child landings give bounded multipliers with matching heads but strict first-period rejection; the rational extension has explicit trajectory hypotheses |
| `RR-R29` | `DX-R18` selected-factor edit packing and zero-height separation; `TRA-S125.1`–`.2`, `OAC-R19.9` and first-support geometry give finite support/rise caps; explicit CC-R11 calibration gives the asymptotic root-loss/cheap-head exclusions; `RR-R24.6`–`.7` locates the latter inside a nonempty arithmetic root fiber |
| `RR-R30` | `RR-R23` exact prefix progressions, `RR-R26` disjoint survivor starts, and the coprime ballot argument of `RR-R28`; exact overlap/vacancy identities and late-prefix capacity apply before anchored occupancy is supplied |
| `RR-R31` | `RR-R18`, `RR-R20`, `RR-R21`, `RR-R26`, `RR-R28`, and `RR-R30`; one-step mass quantization and direction ordering give at most one external double fiber, with explicit empty-child scope; row-only collision exclusion is a direct `RR-R21.1` corollary; the cost bound uses exactly `RR-R24`'s observation model; generic endpoint-width overlap is `DX-R8/R9` |
| `RR-R32` | `RR-R30`–`RR-R31`, the `RR-R26` reversal threshold, and finite arithmetic-progression run counting; saturated isolated failures force the symmetric double landing unless the collision bound excludes them; the unbounded two-chain family is only the explicitly defined affine/capacity relaxation and does not realize a legal parent or orbit |
| `RR-R33` | `TRA-S124.1` with $k=48$ and `TRA-S125.1`–`.2` give the finite support, root-loss and exposure gate; the gate itself implies TRA-HC, so `TRA-S127.6` excludes the complete cheap-prefix class throughout the gated population; a finite rational logarithmic certificate verifies the displayed frontier row. This is an explicit finite corollary of existing packing and mass bounds, not a new packing theorem |
| `RR-R34` | `RR-R18.1`, the parent odd-state equation, first-support geometry and the TRA-S113 head floors give the exact odd-multiplier residue gate and the stated fixed-$q$ early failure; no later persistence or neutral child is inferred |
| `RR-R35` | `RR-C.6`, `RR-R14`, `RR-R33`–`RR-R34`, `TRA-S113`, `TRA-S127` and `TRA-S128` give the exact first-edit hull, its calibrated endpoints, the fixed-trial split and nonempty bounded early-admission family; no hull occupancy or later response persistence is inferred |
| `RR-R55` | RAVN5 J12; KITE5 C5/C6; RR-R18/R23/R30/R31; CINT7/03 cylinder and multiplier-range corrections |
| `RR-R56` | RAVN5 J20/J23; WOLF6 P7a; RR-R2/R3/R31; CINT7/03 typed complement review |
| `RR-R57` | WOLF6 P5/P6c; KITE5 continuation J1; RR-R21/R29 and AOP-R8; CINT7/04 independent review |
| `RR-R58` | ELK6/02 C1; RAVN5 J15; corrected IBEX5 N8/N9; CINT7/04 ordered-pair and population-typing review |
| `RR-R59` | WOLF6 P6/P7b–e; RAVN5 J21; RR-R56/R57; CINT7/04 edge-divisor and CRT review |
| `RR-R60` | CORB5 C15; TIGR6 C7/C8; RR-R2/R3/R14/R20/R26; CINT7/04 exact filter-algebra review |
| `RR-R61` | OAC-R13/R14 nested seam residues, RR-R23 prefix extension and RR-R31/R56 sign envelopes; TIGR7 C15–C17 and LOP8/23 source-prefix and exact saturation refinement |
| `RR-R62` | RR-R61 saturated source inventory, OAC low-cell order and exact modulus-32 residue table; LOP8/23 independently reviewed analytic seven-cell classification |
| `RR-R63` | RR-R20/R31/R58/R60–R62, OAC-R14/R19; TIGR C24 and D8 C1/C2/C4, accepted in LOP8/A34 and KITE7/07; common-root return and exact shared-filter restrictions |
| `RR-R64` | OAC-R24/R26, exact low pins and positive weights; VLT C16/C29, corrected tail congruence and LOP8/16 G2; reviewed conditional d4 obstruction |
| `RR-R65` | RR-R20/R26/R30–R31, first-support mass identity; MESA K1/K2/K6/K8 and RHO T1/T9/T12/T13, reviewed in RHO/06 and MESA/06–07; separate child-minimal and nonminimal saturation interfaces |
