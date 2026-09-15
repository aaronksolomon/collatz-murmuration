# Relative-Response Results

Date: 2026-09-06

Status: proved response identities, conditional pair classifications,
dyadic information bounds, and finite response-box criteria; no universal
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

## Open Boundary

The displayed intersection characterizes a proposed proper zero descendant;
it does not force one. No exposure-to-intersection implication, response-atom
classification, or second-zero-to-comparable-pair theorem is established.
The response-box criteria supply finite interval decisions only when their
stated tests fire; no uniform precision or nonreconstruction guarantee follows.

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
