# Actual-Orbit Packing Results

Date: 2026-08-14

Status: active theorem-facing layer for post-Packet-12 actual-orbit structure

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Provenance is in the [work ledger](../work/actual-orbit-packing-work.md),
claim verification is in the
[initial proof audit](../archive/audits/actual-orbit-packing-proof-audit-2026-08-11.md),
[`corrected-follow-up audit`](../archive/audits/actual-orbit-packing-corrected-followup-proof-audit-2026-08-11.md),
and [`D1--D2 synthesis audit`](../archive/audits/actual-orbit-packing-d1-d2-synthesis-proof-audit-2026-08-12.md).
The Direction-02 adversarial return and full-data reconciliation are audited
in [`AOP-D02-return-audit.md`](../archive/audits/AOP-D02-return-audit.md). The subsequent
claim boundaries are in
[`AOP-D03-return-audit.md`](../archive/audits/AOP-D03-return-audit.md) and
[`AOP-D04-return-audit.md`](../archive/audits/AOP-D04-return-audit.md). The later exact
root-window proof is checked in
[`AOP-D04-root-audit.md`](../archive/audits/AOP-D04-root-audit.md), and the subsequent
fail-first return in
[`AOP-D04-fail-audit.md`](../archive/audits/AOP-D04-fail-audit.md).
The terminal optimizer-bootstrap and cylinder-pressure claims are checked in
[`AOP-D04-viability-audit.md`](../archive/audits/AOP-D04-viability-audit.md).
External imports are registered in [`sources.md`](../references/sources.md).

## Common Result Context

Let $T_0(x)=x/2$ and $T_1(x)=(3x+1)/2$. Let a nontrivial positive integer
cycle be displayed at its least period, with total period $n$, $u$ odd
states, $z=n-u$, and

```math
D:=2^n-3^u>0,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\Lambda_{n,u}:=2^{\varepsilon_{n,u}}=\frac{2^n}{3^u},
\qquad
\lambda_3:=\log_2 3.
```

Let $x_{\min}>1$ be its least state and let $\mathcal O$ be its set of odd
states. Least period makes all cycle states distinct. The least state is odd:
an even least state would map to the smaller state $x_{\min}/2$.

Write $\mathbf g=(g_t)_{t\in\mathbb Z/u\mathbb Z}$ for the temporal zero-gap
word and

```math
r_{\mathrm{def}}
:=#\{t:g_t>0\}.
```

When a legal bridge $L$ represents the cycle, this is the canonical
$r_{\mathrm{def}}(L)$.

## Imported Foundations

1. Hercher's Theorem 23 in `AOP-S1` proves that a nontrivial positive
   $m$-cycle has $m\ge92$, where $m$ is the number of local minima.
2. Bařina's verified basin `AOP-S2`, used only in `AOP-R4`, gives
   $x_{\min}\ge2^{71}$ for a hypothetical nontrivial positive cycle.
3. The coprime ground-rung conclusion imported only in `AOP-R4.3` is

   ```math
   \Lambda_{n,u}>\frac{1915}{48}.
   ```

   This is [`SDP-R18l.4`](../../../descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md)
   in the signed-descent-polygon results.
4. The repository-verified specialization of Laurent's Corollary 2 gives,
   for $0<\mathcal L_{n,u}:=n\log2-u\log3$ and $n<2u$,

   ```math
   \log\mathcal L_{n,u}
   \ge
   -25.2\log3
   \left[
   \max\left\{
   \log\left(\left(1+\frac2{\log3}\right)u\right)+0.38,
   10
   \right\}
   \right]^2.
   ```

   The source and parameter specialization are verified in
   [`manuscript/low-rank-extensions/source-verification.md`](../../../archive/manuscripts/manuscript/low-rank-extensions/source-verification.md).

## AOP-R1. Positive-Gap Rank Equals Local-Minimum Count

**Status: Proved; the numerical floor is imported proved from Hercher's
Theorem 23.**

Let $m$ be the number of local minima in the displayed cycle. Then

```math
\boxed{r_{\mathrm{def}}=m.}
\tag{AOP-R1.1}
```

Consequently,

```math
\boxed{r_{\mathrm{def}}\ge92.}
\tag{AOP-R1.2}
```

**Proof.** A positive gap $g_t>0$ occurs after the final odd state of one
increasing odd run. The following even descent ends at the next odd state,
which is a local minimum. Conversely, every local minimum is preceded by a
nonempty even descent and therefore by exactly one positive gap. This proves
AOP-R1.1. Hercher's Theorem 23 excludes $m\le91$, proving AOP-R1.2.
$\square$

**Discussion.** No coprimality hypothesis is used. The journal's June 14,
2026 corrigendum repairs an inequality in the proof of Hercher's Theorem 21;
the corrected article still supports the imported Theorem 23 conclusion.

## AOP-R2. Odd-State Product And Integer-Spacing Bound

**Status: Proved for every cycle in the common result context.**

The exact cycle product is

```math
\boxed{
\Lambda_{n,u}
=
\prod_{x\in\mathcal O}
\left(1+\frac1{3x}\right).}
\tag{AOP-R2.1}
```

If the odd states are ordered increasingly as
$x_{(0)}<\cdots<x_{(u-1)}$, then

```math
x_{(q)}\ge x_{\min}+2q
\qquad(0\le q<u),
\tag{AOP-R2.2}
```

and hence

```math
\Lambda_{n,u}
\le
\prod_{q=0}^{u-1}
\left(1+\frac1{3(x_{\min}+2q)}\right)
=
\frac{
\Gamma(x_{\min}/2)\,
\Gamma(u+x_{\min}/2+1/6)
}{
\Gamma(x_{\min}/2+1/6)\,
\Gamma(u+x_{\min}/2)
}.
\tag{AOP-R2.3}
```

**Bound Result.** In closed form,

```math
\boxed{
\Lambda_{n,u}^{6}
<
\frac{x_{\min}+2u-1}{x_{\min}-1}
=1+\frac{2u}{x_{\min}-1},}
\tag{AOP-R2.4}
```

equivalently,

```math
\boxed{
u>
\frac{x_{\min}-1}{2}
\left(2^{6\varepsilon_{n,u}}-1\right).}
\tag{AOP-R2.5}
```

**Proof.** Multiplication of $T_{w_j}(x_j)/x_j$ around the cycle proves
AOP-R2.1. Distinct odd integers give AOP-R2.2, and direct product evaluation
gives AOP-R2.3. Since $\log(1+y)<y$,

```math
\log\Lambda_{n,u}
<\frac13\sum_{q=0}^{u-1}\frac1{x_{\min}+2q}.
```

The function $f(t)=(x_{\min}+2t)^{-1}$ is convex. Jensen's inequality on
each interval $[q-1/2,q+1/2]$ gives

```math
\sum_{q=0}^{u-1}\frac1{x_{\min}+2q}
\le
\int_{-1/2}^{u-1/2}\frac{dt}{x_{\min}+2t}
=\frac12\log\frac{x_{\min}+2u-1}{x_{\min}-1}.
```

Exponentiation proves AOP-R2.4; rearrangement proves AOP-R2.5. $\square$

## AOP-R3. Local-Minimum Excursion Product

**Status: Proved for every cycle in the common result context.**

Let $x_1^{\mathrm{loc}},\ldots,x_{r_{\mathrm{def}}}^{\mathrm{loc}}$ be the
local minima in cyclic order, and let $K_i^{\mathrm{odd}}\ge1$ be the number
of consecutive odd shortcut steps starting at $x_i^{\mathrm{loc}}$. Then

```math
\boxed{
\Lambda_{n,u}
=
\prod_{i=1}^{r_{\mathrm{def}}}
\left(
1+
\frac{1-(2/3)^{K_i^{\mathrm{odd}}}}
{x_i^{\mathrm{loc}}}
\right).}
\tag{AOP-R3.1}
```

**Bound Result.** Consequently,

```math
\boxed{
\Lambda_{n,u}^{2}
<
\frac{x_{\min}+2r_{\mathrm{def}}-1}{x_{\min}-1}
=1+\frac{2r_{\mathrm{def}}}{x_{\min}-1},}
\tag{AOP-R3.2}
```

and

```math
\boxed{
r_{\mathrm{def}}
>
\frac{x_{\min}-1}{2}
\left(2^{2\varepsilon_{n,u}}-1\right).}
\tag{AOP-R3.3}
```

**Proof.** For an odd run starting at $x$,

```math
T_1^q(x)+1=\left(\frac32\right)^q(x+1).
```

Thus its contribution to AOP-R2.1 is

```math
\prod_{q=0}^{K-1}
\left(1+\frac1{3T_1^q(x)}\right)
=\left(\frac23\right)^K\frac{T_1^K(x)}x
=1+\frac{1-(2/3)^K}{x}.
```

Multiplication proves AOP-R3.1. The local minima are distinct odd integers,
and $0<1-(2/3)^K<1$. The proof of AOP-R2.4 with coefficient $1$ in place of
$1/3$ proves AOP-R3.2; rearrangement proves AOP-R3.3. $\square$

## AOP-R4. Verified-Basin Row Slabs And Ground-Rung Bounds

**Status: Proved conditional on the imported verified basin below $2^{71}$;
the ground-rung clause additionally imports the displayed coprime ground-rung
expansion bound.**

Since $x_{\min}$ is odd and $x_{\min}\ge2^{71}$,
$x_{\min}-1\ge2^{71}$. Therefore

```math
\boxed{
u>2^{70}\left(2^{6\varepsilon_{n,u}}-1\right),
\qquad
r_{\mathrm{def}}>2^{70}\left(2^{2\varepsilon_{n,u}}-1\right).}
\tag{AOP-R4.1}
```

**Bound Result.** In particular,

```math
\boxed{
u\le63\cdot2^{70}
=74{,}377{,}272{,}105{,}196{,}912{,}115{,}712
\Longrightarrow
0<\varepsilon_{n,u}<1
\Longrightarrow
n=\lceil u\lambda_3\rceil.}
\tag{AOP-R4.2}
```

If $\varepsilon_{n,u}\ge1$, then also
$r_{\mathrm{def}}>3\cdot2^{70}$.

**Bound Result.** On the hypothetical coprime ground-rung branch,

```math
\boxed{
r_{\mathrm{def}}
>
2^{70}\left[
\left(\frac{1915}{48}\right)^2-1
\right]
>
1.877940548\times10^{24},}
\tag{AOP-R4.3}
```

```math
\boxed{
u
>
2^{70}\left[
\left(\frac{1915}{48}\right)^6-1
\right]
>
4.760635622\times10^{30},}
\tag{AOP-R4.4}
```

and

```math
\boxed{n>7.545428940\times10^{30}.}
\tag{AOP-R4.5}
```

**Proof.** Substitute $x_{\min}-1\ge2^{71}$ into AOP-R2.5 and AOP-R3.3.
If $\varepsilon_{n,u}\ge1$, AOP-R4.1 gives
$u>63\cdot2^{70}$ and $r_{\mathrm{def}}>3\cdot2^{70}$, proving AOP-R4.2.
On the ground rung, substitute
$2^{\varepsilon_{n,u}}=\Lambda_{n,u}>1915/48$ into AOP-R4.1. Finally
$n=u\lambda_3+\varepsilon_{n,u}>u\lambda_3$ gives AOP-R4.5. $\square$

**Discussion.** These are lower bounds, not exclusions of the displayed
rows or the ground-rung branch.

## AOP-R5. Exact Two-Adic--Archimedean Packing Envelope

**Status: Proved for every cycle in the common result context.**

For $k\ge1$, define the run-tail/valuation count and its first admissible
integer by

```math
b_k^{\mathrm{tail}}
:=#\{x\in\mathcal O:v_2(x+1)=k\},
\qquad
A_k^{\mathrm{val}}(x_{\min})
:=\min\{a\ge x_{\min}:v_2(a+1)=k\}.
\tag{AOP-R5.1}
```

Then

```math
\boxed{
b_1^{\mathrm{tail}}=r_{\mathrm{def}},
\qquad
b_1^{\mathrm{tail}}\ge b_2^{\mathrm{tail}}\ge\cdots,
\qquad
\sum_{k\ge1}b_k^{\mathrm{tail}}=u.}
\tag{AOP-R5.2}
```

Every state counted by $b_k^{\mathrm{tail}}$ satisfies

```math
x\equiv2^k-1\pmod{2^{k+1}}.
\tag{AOP-R5.3}
```

**Bound Result.** The exact valuation-class spacing gives

```math
\boxed{
2^{\varepsilon_{n,u}}
\le
\prod_{k\ge1}
\prod_{q=0}^{b_k^{\mathrm{tail}}-1}
\left(
1+
\frac1{
3\left(A_k^{\mathrm{val}}(x_{\min})+2^{k+1}q\right)
}
\right).}
\tag{AOP-R5.4}
```

**Proof.** Along an odd run of length $K$, the successive odd states have
valuations $K,K-1,\ldots,1$ of $x+1$. Thus
$b_k^{\mathrm{tail}}$ counts runs of length at least $k$, proving AOP-R5.2.
Exact valuation $k$ is equivalent to AOP-R5.3. The distinct states in that
class occupy an arithmetic progression of spacing $2^{k+1}$. Group AOP-R2.1
by valuation class and minimize each class term subject to that spacing to
obtain AOP-R5.4. $\square$

**Discussion.** `AOP-R15` solves the logarithmic run-tail envelope derived
from `AOP-R9.1`. It does not optimize the distinct exact product in
AOP-R5.4 or prove a cycle-free row region.

## AOP-R6. Actual-Orbit Excursion Rows

**Status: Proved for every cycle in the common result context.**

Let consecutive local minima be $x_i^{\mathrm{loc}}$ and
$x_{i+1}^{\mathrm{loc}}$. Suppose the excursion has
$K_i^{\mathrm{odd}}\ge1$ odd steps followed by
$K_i^{\mathrm{even}}\ge1$ even steps. Put

```math
n_i^{\mathrm{exc}}
:=K_i^{\mathrm{odd}}+K_i^{\mathrm{even}},
\qquad
\varepsilon_i^{\mathrm{exc}}
:=n_i^{\mathrm{exc}}-K_i^{\mathrm{odd}}\lambda_3.
```

Then

```math
\boxed{
2^{n_i^{\mathrm{exc}}}x_{i+1}^{\mathrm{loc}}
=
3^{K_i^{\mathrm{odd}}}x_i^{\mathrm{loc}}
+3^{K_i^{\mathrm{odd}}}-2^{K_i^{\mathrm{odd}}}.}
\tag{AOP-R6.1}
```

Equivalently,

```math
\boxed{
2^{\varepsilon_i^{\mathrm{exc}}}
=
\frac{
x_i^{\mathrm{loc}}+1-(2/3)^{K_i^{\mathrm{odd}}}
}{x_{i+1}^{\mathrm{loc}}}.}
\tag{AOP-R6.2}
```

Since consecutive local minima are distinct odd integers,

```math
\boxed{
x_{i+1}^{\mathrm{loc}}<x_i^{\mathrm{loc}}
\iff
\varepsilon_i^{\mathrm{exc}}>0
\iff
2^{n_i^{\mathrm{exc}}}>3^{K_i^{\mathrm{odd}}},}
\tag{AOP-R6.3}
```

```math
\boxed{
x_{i+1}^{\mathrm{loc}}>x_i^{\mathrm{loc}}
\iff
\varepsilon_i^{\mathrm{exc}}<0
\iff
2^{n_i^{\mathrm{exc}}}<3^{K_i^{\mathrm{odd}}}.}
\tag{AOP-R6.4}
```

**Proof.** Iterate $T_1$ for $K_i^{\mathrm{odd}}$ steps and divide by
$2^{K_i^{\mathrm{even}}}$ to obtain AOP-R6.1--AOP-R6.2. The numerator in
AOP-R6.2 lies strictly between $x_i^{\mathrm{loc}}$ and
$x_i^{\mathrm{loc}}+1$, while distinct odd local minima differ by at least
two. This proves AOP-R6.3--AOP-R6.4. $\square$

**Discussion.** No proper-subcycle or cancellation-rigidity conclusion is
proved.

## AOP-R7. Whole-Language Affine Trace Identity

**Status: Proved for every positive row $D>0$.**

Let $\operatorname{Perm}(T_0),\operatorname{Perm}(T_1)$ be the permutation
matrices on $\mathbb Z/D\mathbb Z$ induced by the two branch maps. For the
theorem-local marking indeterminate $\zeta$, put

```math
\mathsf M(\zeta)
:=\operatorname{Perm}(T_0)+\zeta\operatorname{Perm}(T_1).
```

Then

```math
\boxed{
[\zeta^u]\operatorname{Tr}\mathsf M(\zeta)^n
=
D\cdot
\#\left\{
w\in\{0,1\}^n:
|w|_1=u,
\ D\mid\rho(w)
\right\}.}
\tag{AOP-R7.1}
```

If $\gcd(n,u)=1$, every weight-$u$ word is primitive and therefore

```math
\boxed{
\frac1{nD}[\zeta^u]\operatorname{Tr}\mathsf M(\zeta)^n
=
\#\left\{
\text{weight-$u$ closure necklaces}
\right\}.}
\tag{AOP-R7.2}
```

**Proof.** Expanding $\mathsf M(\zeta)^n$ enumerates all length-$n$ affine words, with
$\zeta$ recording their one-count. For weight $u$, the linear coefficient modulo
$D$ is $3^u2^{-n}=1$, so the word acts as a translation. Its permutation
trace is $D$ exactly when the translation is zero, equivalently
$D\mid\rho(w)$, and is zero otherwise. This proves AOP-R7.1. If a weight-$u$
word has a proper period, its repetition number divides both $n$ and $u$;
coprimality excludes this. Every necklace then has $n$ rotations, proving
AOP-R7.2. $\square$

**Discussion.** AOP-R7 is an exact representation of the existing closure
fiber. It does not by itself provide a new sign, valuation, or nonattainment
theorem.

## AOP-R8. Three-Free Odd-State Packing And Even-Run Parity

**Status: Proved for every cycle in the common result context.**

No cycle state is divisible by $3$. Consequently every odd state lies in one
of the two classes $1,5\pmod 6$. If
$x_{(0)}=x_{\min}<\cdots<x_{(u-1)}$ are the odd states in increasing order,
then

```math
x_{(q)}\ge x_{\min}+3q-1
\qquad(0\le q<u).
\tag{AOP-R8.1}
```

**Bound Result.** Combining this support restriction with `AOP-R2.1` gives

```math
\boxed{
2^{9\varepsilon_{n,u}}
<1+\frac{3u}{x_{\min}-5/2},}
\tag{AOP-R8.2}
```

and therefore

```math
\boxed{
u>
\frac{x_{\min}-5/2}{3}
\left(2^{9\varepsilon_{n,u}}-1\right).}
\tag{AOP-R8.3}
```

For the local-minimum excursions of `AOP-R6`, define the theorem-local
even-run parity count

```math
a_{\text{even-odd}}
:=#\{i:K_i^{\mathrm{even}}\equiv1\pmod2\}.
\tag{AOP-R8.4}
```

Then the exact residue counts among odd cycle states are

```math
\boxed{
#\{x\in\mathcal O:x\equiv1\pmod3\}
=a_{\text{even-odd}},
\qquad
#\{x\in\mathcal O:x\equiv2\pmod3\}
=u-a_{\text{even-odd}}.}
\tag{AOP-R8.5}
```

**Bound Result.** Packing these two classes separately at spacing six gives

```math
\boxed{
2^{18\varepsilon_{n,u}}
<
\left(1+\frac{6a_{\text{even-odd}}}{x_{\min}-3}\right)
\left(1+\frac{6(u-a_{\text{even-odd}})}{x_{\min}-3}\right).}
\tag{AOP-R8.6}
```

Equivalently,

```math
\boxed{
\left(
\frac{6(a_{\text{even-odd}}-u/2)}{x_{\min}-3}
\right)^2
<
\left(1+\frac{3u}{x_{\min}-3}\right)^2
-2^{18\varepsilon_{n,u}}.}
\tag{AOP-R8.7}
```

**Proof.** If a cycle state $y$ were divisible by $3$, it could have no odd
predecessor because $(3x+1)/2\not\equiv0\pmod3$. Its predecessor would have
to be $2y$; iteration backwards would put the infinitely many distinct states
$2^qy$ in the finite cycle. This proves the three-free assertion. The
positive integers coprime to six have alternating gaps two and four, which
proves AOP-R8.1. Applying the centered-interval argument of `AOP-R2` to
$t\mapsto(x_{\min}-1+3t)^{-1}$ proves AOP-R8.2--AOP-R8.3.

The final odd shortcut output before an even run is $2\pmod3$. Hence the next
local minimum $m'$ satisfies
$2^{K_i^{\mathrm{even}}}m'\equiv2\pmod3$: it is $1\pmod3$ exactly when the
even-run length is odd. Every non-minimum odd state is an odd-shortcut output
and is $2\pmod3$, proving AOP-R8.5. Applying the same centered-interval bound
separately to the two spacing-six classes proves AOP-R8.6. Expanding its
right-hand side around $u/2$ proves AOP-R8.7. $\square$

**Discussion.** The parity count is an actual-excursion statistic. No claim
is made that it extends to a transfer-compatible homomorphism or factors
through the cyclic cokernel.

## AOP-R9. Run-Tail Profile And Universal Rank Bound

**Status: Proved for every cycle in the common result context.**

Retain the run-tail profile $(b_k^{\mathrm{tail}})_{k\ge1}$ from `AOP-R5` and
put $E:=\log\Lambda_{n,u}=\varepsilon_{n,u}\log2$. Then

```math
\boxed{
E
<\frac2{x_{\min}}
+\sum_{k\ge1}\frac1{3^{k+1}}
\log\left(
1+\frac{3\cdot2^{k-1}b_k^{\mathrm{tail}}}{x_{\min}}
\right).}
\tag{AOP-R9.1}
```

**Bound Result.** Since $b_k^{\mathrm{tail}}\le r_{\mathrm{def}}$,

```math
\boxed{
\varepsilon_{n,u}\log2
<\frac2{x_{\min}}
+\frac16\log\left(1+\frac{6r_{\mathrm{def}}}{x_{\min}}\right),}
\tag{AOP-R9.2}
```

equivalently,

```math
\boxed{
2^{6\varepsilon_{n,u}}
<e^{12/x_{\min}}
\left(1+\frac{6r_{\mathrm{def}}}{x_{\min}}\right),}
\tag{AOP-R9.3}
```

and

```math
\boxed{
r_{\mathrm{def}}
>
\frac{x_{\min}}6
\left(e^{-12/x_{\min}}2^{6\varepsilon_{n,u}}-1\right).}
\tag{AOP-R9.4}
```

**Proof.** For an odd run of length $K$,

```math
1-\left(\frac23\right)^K
=\frac13\sum_{k=1}^K\left(\frac23\right)^{k-1}.
```

Insert this identity into `AOP-R3.1` and use
$\log(1+y)<y$. For fixed $k$, the local minima of runs of length at least
$k$ satisfy $m\equiv-1\pmod{2^k}$ and $3\nmid m$. They occupy two residue
classes modulo $3\cdot2^k$. Splitting between those classes, applying the
centered harmonic bound in each, and maximizing by concavity over the split
gives

```math
\sum_{i:K_i^{\mathrm{odd}}\ge k}\frac1{x_i^{\mathrm{loc}}}
<\frac2{x_{\min}}
+\frac{2}{3\cdot2^k}
\log\left(
1+\frac{3\cdot2^{k-1}b_k^{\mathrm{tail}}}{x_{\min}}
\right).
```

The geometric coefficients sum the first terms to $2/x_{\min}$ and give
AOP-R9.1. For AOP-R9.2, use
$b_k^{\mathrm{tail}}\le r_{\mathrm{def}}$ and Jensen with normalized weights
$2/3^k$; their weighted mean of $2^{k-1}$ is $2$. Exponentiation and
rearrangement prove AOP-R9.3--AOP-R9.4. $\square$

**Discussion.** AOP-R9.1 is a necessary profile test. Its exact profile
optimization is proved in `AOP-R15`; whether the optimized envelope excludes
all relevant rows is separate.

## AOP-R10. Strengthened Verified-Basin Bounds

**Status: Proved conditional on the imports stated for `AOP-R4`.**

**Bound Result.** Under $x_{\min}\ge2^{71}$, `AOP-R8.3` gives

```math
\boxed{
u>
\frac{2^{71}-5/2}{3}
\left(2^{9\varepsilon_{n,u}}-1\right).}
\tag{AOP-R10.1}
```

On the hypothetical coprime ground-rung branch
$\Lambda_{n,u}>1915/48$, this implies

```math
\boxed{
u>
\frac{2^{71}-5/2}{3}
\left[\left(\frac{1915}{48}\right)^9-1\right]
>2.015377036247\times10^{35},}
\tag{AOP-R10.2}
```

```math
\boxed{
r_{\mathrm{def}}
>
\frac{2^{71}}6
\left[
e^{-12/2^{71}}
\left(\frac{1915}{48}\right)^6-1
\right]
>1.586878540675\times10^{30},}
\tag{AOP-R10.3}
```

and

```math
\boxed{n>3.194297027267\times10^{35}.}
\tag{AOP-R10.4}
```

If $\varepsilon_{n,u}\ge1$, then

```math
\boxed{
u>
\frac{2^{71}-5/2}{3}(2^9-1)
>4.021882121243\times10^{23},}
\tag{AOP-R10.5}
```

and

```math
\boxed{
r_{\mathrm{def}}
>
\frac{2^{71}}6
\left(e^{-12/2^{71}}2^6-1\right)
>2.479242403506\times10^{22}.}
\tag{AOP-R10.6}
```

Consequently,

```math
\boxed{
u\le4.0218\times10^{23}
\Longrightarrow
0<\varepsilon_{n,u}<1
\Longrightarrow
n=\lceil u\lambda_3\rceil.}
\tag{AOP-R10.7}
```

**Proof.** AOP-R10.1--AOP-R10.2 and AOP-R10.5 follow from `AOP-R8.3`.
AOP-R10.3 and AOP-R10.6 follow from `AOP-R9.4`; the right-hand side there is
increasing in $x_{\min}$ for the displayed values of
$2^{6\varepsilon_{n,u}}$. Multiplication of the $u$ bound by $\lambda_3$
gives AOP-R10.4. All displayed decimals are strict lower truncations of the
preceding exact expressions. AOP-R10.7 follows because
$n-u\lambda_3=\varepsilon_{n,u}>0$. $\square$

**Discussion.** These bounds supersede `AOP-R4.2`--`AOP-R4.5` numerically;
they remain lower bounds rather than cycle exclusions.

**Compute Support.** The exact expressions and downward decimal truncations
were independently evaluated at 100-digit precision by
[`tools/verify_aop_followup.py`](../../../../../../tools/verify_aop_followup.py).
The factual return is
[`2026-08-11-aop-followup-verification-return.md`](../prompts/2026-08-11-aop-followup-verification-return.md).

## AOP-R11. Nested Actual First-Hit Row Ladder

**Status: Proved for every cycle in the common result context; its $h=0$
case refines the already-proved least-state cut `COI-R5`.**

Root the cycle at $x_0=x_{\min}$. Let $u_j$ be the number of odd steps in
the first $j$ physical steps, and put

```math
\varepsilon_{j,u_j}:=j-u_j\lambda_3,
\qquad
\Pi_j^{\mathrm{odd}}
:=\prod_{\substack{0\le q<j\\x_q\text{ odd}}}
\left(1+\frac1{3x_q}\right).
\tag{AOP-R11.1}
```

Then every prefix satisfies

```math
\boxed{
\frac{x_j}{x_{\min}}=2^{-\varepsilon_{j,u_j}}\Pi_j^{\mathrm{odd}},
\qquad
2^{\varepsilon_{j,u_j}}=\frac{x_{\min}}{x_j}\Pi_j^{\mathrm{odd}},}
\tag{AOP-R11.2}
```

and every proper prefix satisfies

```math
\boxed{\varepsilon_{j,u_j}<\varepsilon_{n,u}.}
\tag{AOP-R11.3}
```

For every integer level $h$ with $0\le h<\varepsilon_{n,u}$, define

```math
\tau_h:=\min\{1\le j\le n:\varepsilon_{j,u_j}>h\},
\qquad
u_h^{\mathrm{FH}}:=u_{\tau_h}.
\tag{AOP-R11.4}
```

The crossing step is even and

```math
\boxed{
h<\varepsilon_{\tau_h,u_h^{\mathrm{FH}}}<h+1,
\qquad
\tau_h=\lceil u_h^{\mathrm{FH}}\lambda_3\rceil+h.}
\tag{AOP-R11.5}
```

If $h<\varepsilon_{n,u}-1$, then $\tau_h<n$.

**Bound Result.** For every integer $h\ge1$ with
$h<\varepsilon_{n,u}$,

```math
\boxed{
u_h^{\mathrm{FH}}
>
\frac{x_{\min}-5/2}{3}(2^{9h}-1).}
\tag{AOP-R11.6}
```

At $h=0$, writing $K:=u_0^{\mathrm{FH}}$,

```math
\boxed{
0<\lceil K\lambda_3\rceil-K\lambda_3
<\frac1{9\log2}
\log\left(1+\frac{3K}{x_{\min}-5/2}\right).}
\tag{AOP-R11.7}
```

**Proof.** Multiplication of the step ratios proves AOP-R11.2. Since
$x_j\ge x_{\min}$, it also gives
$2^{\varepsilon_{j,u_j}}\le\Pi_j^{\mathrm{odd}}$. Applying the same identity
to the complementary segment gives
$2^{\varepsilon_{n,u}-\varepsilon_{j,u_j}}=(x_j/x_{\min})\Pi_j^{\mathrm{comp}}>1$ for every
proper prefix, proving AOP-R11.3. The full-period discrepancy is
$\varepsilon_{n,u}$, so $\tau_h$ exists. An odd step decreases
$\varepsilon_{j,u_j}$, hence
the crossing step is even. Irrationality of $\lambda_3$ gives the strict
unit interval and AOP-R11.5. The last cycle step is even and
$\varepsilon_{n-1,u}=\varepsilon_{n,u}-1$, proving the properness clause.

The $u_h^{\mathrm{FH}}$ odd prefix states are distinct, three-free, and at
least $x_{\min}$. Applying the proof of `AOP-R8.2` to
$\Pi_{\tau_h}^{\mathrm{odd}}$ and using
$2^h<2^{\varepsilon_{\tau_h,u_h^{\mathrm{FH}}}}\le\Pi_{\tau_h}^{\mathrm{odd}}$
proves AOP-R11.6. The same calculation with $h=0$ and
$\varepsilon_{\tau_0,K}=\lceil K\lambda_3\rceil-K\lambda_3$ proves
AOP-R11.7. $\square$

**Discussion.** This is a hereditary actual-segment statement, not a theorem
that a high row contains a smaller cycle.

## AOP-R12. Closest-Row First-Hit Lift

**Status: Proved for the $j=0$ first-hit prefix of every cycle in the common
result context.**

Put

```math
N:=\tau_0=\lceil K\lambda_3\rceil,
\qquad
D_K:=2^N-3^K>0,
\qquad
x_N=x_{\min}+e_{\mathrm{FH}}.
\tag{AOP-R12.1}
```

**Bound Result.** If $N<n$, then $e_{\mathrm{FH}}>0$ and

```math
\boxed{
0<e_{\mathrm{FH}}
<x_{\min}
\left[
\left(1+\frac{3K}{x_{\min}-5/2}\right)^{1/9}-1
\right]
<\frac{x_{\min}}{3(x_{\min}-5/2)}K.}
\tag{AOP-R12.2}
```

For the prefix word $w$, with affine numerator $\rho(w)$,

```math
\boxed{
\rho(w)-2^Ne_{\mathrm{FH}}=D_Kx_{\min},}
\tag{AOP-R12.3}
```

and therefore

```math
\boxed{
3^{-K}\rho(w)\equiv e_{\mathrm{FH}}\pmod{D_K}.}
\tag{AOP-R12.4}
```

The prefix also obeys the exact first-hit condition

```math
\boxed{
\varepsilon_{j,u_j}<0\quad(0<j<N),
\qquad
0<\varepsilon_{N,K}<1.}
\tag{AOP-R12.5}
```

Exactly one of the following holds:

1. $N=n$, $e_{\mathrm{FH}}=0$, and the complete cycle is a closest-row
   first-return word;
2. $N<n$, AOP-R12.2--AOP-R12.5 hold, and the suffix is a positive return
   continuation from $x_{\min}+e_{\mathrm{FH}}$ to $x_{\min}$.

Every cycle with $\varepsilon_{n,u}>1$ lies in the second branch.

**Proof.** The proper first-hit endpoint is strictly above the least state.
By AOP-R11.2,
$x_N/x_{\min}=2^{-\varepsilon_{N,K}}\Pi_N^{\mathrm{odd}}
<\Pi_N^{\mathrm{odd}}$. Applying `AOP-R8.2` to the prefix gives the
first inequality in AOP-R12.2; concavity of $(1+y)^{1/9}$ gives the second.
The affine endpoint equation

```math
2^N(x_{\min}+e_{\mathrm{FH}})=3^Kx_{\min}+\rho(w)
```

proves AOP-R12.3, and reduction modulo $D_K$ proves AOP-R12.4. The first-hit
definition and irrationality give AOP-R12.5. The dichotomy is `COI-R5` with
the strengthened displacement bound. If $\varepsilon_{n,u}>1$, then
$\varepsilon_{n-1,u}=\varepsilon_{n,u}-1>0$, so the first hit is proper.
$\square$

**Discussion.** AOP-R12.4 asserts an integer lift congruent to the endpoint
class. It does not prove $e_{\mathrm{FH}}<D_K$, so
$e_{\mathrm{FH}}$ is not claimed to be the least positive residue
representative. Excluding the lifted first-hit/completion pair remains open.

## AOP-R13. Exact Actual-Orbit Two--Three-Adic Cylinders

**Status: Proved for every cycle in the common result context.**

For a local minimum $x_i^{\mathrm{loc}}$, put

```math
x_i^{\mathrm{loc}}+1
=2^{K_i^{\mathrm{odd}}}q_i,
\qquad q_i\text{ odd}.
\tag{AOP-R13.1}
```

The $j$th odd state in its odd run, $0\le j<K_i^{\mathrm{odd}}$, satisfies

```math
x_{i,j}+1
=3^j2^{K_i^{\mathrm{odd}}-j}q_i.
\tag{AOP-R13.2}
```

Writing $\ell:=K_i^{\mathrm{odd}}-j$, this gives the exact cylinder

```math
\boxed{
x_{i,j}\equiv2^\ell-1\pmod{2^{\ell+1}},
\qquad
x_{i,j}\equiv-1\pmod{3^j},}
\tag{AOP-R13.3}
```

which is one residue class modulo

```math
\boxed{M_{j,\ell}^{\mathrm{tri}}:=2^{\ell+1}3^j.}
\tag{AOP-R13.4}
```

**Bound Result.** Let
$m_k^{\mathrm{run}}:=#\{i:K_i^{\mathrm{odd}}=k\}$ and let
$A_{j,\ell}^{\mathrm{tri}}(x_{\min})$ be the least integer at least $x_{\min}$
in the cylinder AOP-R13.3. Then

```math
\boxed{
2^{\varepsilon_{n,u}}
\le
\prod_{k\ge1}\prod_{j=0}^{k-1}
\prod_{m=0}^{m_k^{\mathrm{run}}-1}
\left(
1+\frac1{
3\left(A_{j,k-j}^{\mathrm{tri}}(x_{\min})
+mM_{j,k-j}^{\mathrm{tri}}\right)}
\right).}
\tag{AOP-R13.5}
```

Consecutive excursions also give

```math
2^{K_i^{\mathrm{even}}}x_{i+1}^{\mathrm{loc}}+1
=3^{K_i^{\mathrm{odd}}}q_i.
\tag{AOP-R13.6}
```

Hence every local minimum satisfies the adjacent-excursion cylinder

```math
\boxed{
x_i^{\mathrm{loc}}
\equiv-2^{-K_{i-1}^{\mathrm{even}}}
\pmod{3^{K_{i-1}^{\mathrm{odd}}}},}
\tag{AOP-R13.7}
```

```math
\boxed{
x_i^{\mathrm{loc}}
\equiv
2^{K_i^{\mathrm{odd}}}3^{-K_i^{\mathrm{odd}}}
\left(1+2^{K_i^{\mathrm{even}}}\right)-1
\pmod{2^{K_i^{\mathrm{odd}}+K_i^{\mathrm{even}}+1}}.}
\tag{AOP-R13.8}
```

By the Chinese remainder theorem, AOP-R13.7--AOP-R13.8 specify one residue
class modulo

```math
\boxed{
M_i^{\mathrm{adj}}
:=2^{K_i^{\mathrm{odd}}+K_i^{\mathrm{even}}+1}
3^{K_{i-1}^{\mathrm{odd}}}.}
\tag{AOP-R13.9}
```

**Proof.** Iterating $T_1$ proves AOP-R13.2, and exact two-adic valuation plus
the displayed factor $3^j$ proves AOP-R13.3--AOP-R13.4. For every fixed
$(k,j)$, the assigned cycle states are distinct members of one arithmetic
progression; minimizing them independently within that progression and using
`AOP-R2.1` proves AOP-R13.5.

Equation AOP-R13.6 is the exact excursion equation in shifted form. Applied
to the incoming excursion it gives AOP-R13.7. Since
$x_{i+1}^{\mathrm{loc}}$ is odd, reduction of AOP-R13.6 modulo
$2^{K_i^{\mathrm{even}}+1}$, followed by
$x_i^{\mathrm{loc}}+1=2^{K_i^{\mathrm{odd}}}q_i$, gives AOP-R13.8. The two
moduli are coprime, proving AOP-R13.9. $\square$

**Compute Support.** The identities AOP-R13.2--AOP-R13.3 and
AOP-R13.6--AOP-R13.8 were checked exactly for every odd
$3\le m<10{,}000$ with $3\nmid m$ by
[`tools/verify_aop_followup.py`](../../../../../../tools/verify_aop_followup.py):
$3{,}332$ cases, no failures. This finite regression check does not replace
the displayed derivation or extrapolate to cycle existence.

## AOP-R14. Deterministic Cylinder-Capacity Exclusion

**Status: Proved as a necessary criterion for every fixed cyclic excursion
skeleton in the common result context.**

Fix the cyclic skeleton

```math
\mathcal S:=
\left((K_i^{\mathrm{odd}},K_i^{\mathrm{even}})
\right)_{i\bmod r_{\mathrm{def}}}.
```

Define the adjacent-type label

```math
\operatorname{atype}_i:=\left(
K_{i-1}^{\mathrm{odd}},K_{i-1}^{\mathrm{even}},
K_i^{\mathrm{odd}},K_i^{\mathrm{even}}
\right),
```

and, for each distinct label $\alpha$ among the $\operatorname{atype}_i$,
let $\nu_\alpha$ be its multiplicity and
$R_\alpha+M_\alpha\mathbb Z$ its adjacent cylinder from
`AOP-R13.7`--`AOP-R13.9`. Let $B_\alpha$ be the least member of that cylinder at
least $x_{\min}$. For $x_{\mathrm{cap}}>x_{\min}$ define

```math
\operatorname{cap}_\alpha(x_{\min},x_{\mathrm{cap}})
:=
\begin{cases}
0,&B_\alpha>x_{\mathrm{cap}},\\
1+\left\lfloor\dfrac{x_{\mathrm{cap}}-B_\alpha}{M_\alpha}\right\rfloor,
&B_\alpha\le x_{\mathrm{cap}},
\end{cases}
```

```math
C_{\mathcal S}(x_{\mathrm{cap}})
:=\sum_\alpha\min\{\nu_\alpha,
\operatorname{cap}_\alpha(x_{\min},x_{\mathrm{cap}})\}.
\tag{AOP-R14.1}
```

**Bound Result.** For every $x_{\mathrm{cap}}>x_{\min}$ satisfying
$\varepsilon_{n,u}\log2>r_{\mathrm{def}}/x_{\mathrm{cap}}$, the skeleton must satisfy

```math
\boxed{
C_{\mathcal S}(x_{\mathrm{cap}})
>
\frac{
\varepsilon_{n,u}\log2-r_{\mathrm{def}}/x_{\mathrm{cap}}
}{
x_{\min}^{-1}-x_{\mathrm{cap}}^{-1}
}.}
\tag{AOP-R14.2}
```

Thus a single $x_{\mathrm{cap}}$ violating AOP-R14.2 excludes the entire skeleton.

For the analogous count $N_{\mathcal S}(x_{\mathrm{cap}})$ of odd states not exceeding
$x_{\mathrm{cap}}$, the triangular cylinders of `AOP-R13.3` give an explicit capacity upper
bound, while necessarily

```math
\boxed{
N_{\mathcal S}(x_{\mathrm{cap}})
>
\frac{
3\varepsilon_{n,u}\log2-u/x_{\mathrm{cap}}
}{
x_{\min}^{-1}-x_{\mathrm{cap}}^{-1}
}}
\tag{AOP-R14.3}
```

whenever its numerator is positive.

**Proof.** The adjacent cylinders imply that at most
$C_{\mathcal S}(x_{\mathrm{cap}})$ local minima can lie at or below
$x_{\mathrm{cap}}$. If their actual number is $m_{\mathrm{cap}}$, then
`AOP-R3.1` and
$0<1-(2/3)^K<1$ give

```math
\varepsilon_{n,u}\log2
<\sum_i\frac1{x_i^{\mathrm{loc}}}
\le\frac {m_{\mathrm{cap}}}{x_{\min}}
+\frac{r_{\mathrm{def}}-m_{\mathrm{cap}}}{x_{\mathrm{cap}}}.
```

Rearrangement gives the strict lower bound in AOP-R14.2, while
$m_{\mathrm{cap}}\le C_{\mathcal S}(x_{\mathrm{cap}})$. The proof of
AOP-R14.3 is identical using
`AOP-R2.1` and
$\log(1+1/(3x))<1/(3x)$. $\square$

**Discussion.** The criterion is deterministic and assumes neither
equidistribution nor independence. No uniform capacity deficit over all
skeletons is proved.

## AOP-R15. Exact Run-Tail Order-Ideal Optimization

**Status: Proved; the fixed-rank clauses are purely combinatorial, and the
cycle envelope clauses apply under the hypotheses stated below.**

Let $x>0$, $u\ge r_{\mathrm{def}}\ge1$, and let
$B=(b_k^{\mathrm{tail}})_{k\ge1}$ satisfy

```math
b_1^{\mathrm{tail}}=r_{\mathrm{def}},
\qquad
b_1^{\mathrm{tail}}\ge b_2^{\mathrm{tail}}\ge\cdots\ge0,
\qquad
\sum_{k\ge1}b_k^{\mathrm{tail}}=u.
\tag{AOP-R15.1}
```

Put $s_{\mathrm{tail}}:=u-r_{\mathrm{def}}$ and

```math
\Phi_x(B)
:=
\sum_{k\ge1}\frac1{3^{k+1}}
\log\left(1+\frac{3\cdot2^{k-1}b_k^{\mathrm{tail}}}{x}\right),
\tag{AOP-R15.2}
```

```math
\omega_{k,m}(x)
:=
\frac1{3^{k+1}}
\log\left(
\frac{x+3\cdot2^{k-1}m}
{x+3\cdot2^{k-1}(m-1)}
\right).
\tag{AOP-R15.3}
```

Then

```math
\boxed{
\Phi_x(B)
=
\sum_{k\ge1}\sum_{m=1}^{b_k^{\mathrm{tail}}}\omega_{k,m}(x),
\qquad
\omega_{k,m+1}(x)<\omega_{k,m}(x),
\qquad
\omega_{k+1,m}(x)<\omega_{k,m}(x).}
\tag{AOP-R15.4}
```

The cells $I_B:=\{(k,m):1\le m\le b_k^{\mathrm{tail}}\}$ form a Ferrers ideal. For fixed
$(x,r_{\mathrm{def}},u)$, the maximizers of $\Phi_x$ are exactly the
size-$s_{\mathrm{tail}}$ tail ideals
selected at a common weight threshold among
$\{\omega_{k,m}(x):k\ge2,1\le m\le r_{\mathrm{def}}\}$, with arbitrary ideal-compatible
selection among boundary ties:

```math
\boxed{
B\in\operatorname*{argmax}\Phi_x
\iff
I_B\setminus(\{1\}\times\{1,\ldots,r_{\mathrm{def}}\})
\text{ contains every weight above a threshold and no weight below it}.}
\tag{AOP-R15.5}
```

Every local maximum under a legal one-box exchange is global:

```math
\boxed{
B\text{ exchange-local maximal}
\Longrightarrow
B\in\operatorname*{argmax}\Phi_x.}
\tag{AOP-R15.6}
```

For a threshold $\tau>0$, the number of selected cells at depth $k\ge2$ is

```math
\boxed{
b_k^{\mathrm{tail}}(\tau)
=
\min\left\{
r_{\mathrm{def}},
\left\lfloor
1+
\frac1{e^{3^{k+1}\tau}-1}
-\frac{x}{3\cdot2^{k-1}}
\right\rfloor_+
\right\},}
\tag{AOP-R15.7}
```

up to an ideal-compatible choice among cells with weight exactly $\tau$ so
that $\sum_{k\ge2}b_k^{\mathrm{tail}}=s_{\mathrm{tail}}$.

Assume $0<s_{\mathrm{tail}}\le r_{\mathrm{def}}$ and put
$B^{\mathrm{FL}}=(r_{\mathrm{def}},s_{\mathrm{tail}},0,\ldots)$. Then

```math
\boxed{
B^{\mathrm{FL}}\text{ is the unique maximizer}
\iff
\omega_{2,s_{\mathrm{tail}}}(x)>\omega_{3,1}(x)}
\tag{AOP-R15.8}
```

```math
\boxed{
\iff
\left(\frac{x+6s_{\mathrm{tail}}}{x+6(s_{\mathrm{tail}}-1)}\right)^3
>1+\frac{12}{x}.}
\tag{AOP-R15.9}
```

**Bound Result.** In particular,

```math
\boxed{x\ge12s_{\mathrm{tail}}\Longrightarrow
B^{\mathrm{FL}}\text{ is the unique maximizer}.}
\tag{AOP-R15.10}
```

**Bound Result.** Now let $B$ range over all run-tail profiles of an ordered
excursion skeleton with $\sum_k b_k^{\mathrm{tail}}=u$. Since each odd run is followed by a nonempty
even run,

```math
b_1^{\mathrm{tail}}\le\min\{u,z\}.
```

If $D>0$ and $x\ge6u$, put $b_1^\star:=\min\{u,z\}$. Then

```math
\boxed{
B^\star=(b_1^\star,u-b_1^\star,0,\ldots)
\text{ is the unique global maximizer}.}
\tag{AOP-R15.11}
```

The zero second entry is omitted. In particular, if $z<u$, then
$B^\star=(z,u-z)$ and every cycle in the common context with
$x_{\min}\ge6u$ satisfies

```math
\boxed{
\varepsilon_{n,u}\log2
<
\frac2{x_{\min}}
+\frac19\log\left(1+\frac{3z}{x_{\min}}\right)
+\frac1{27}\log\left(1+\frac{6(u-z)}{x_{\min}}\right).}
\tag{AOP-R15.12}
```

If $z\ge u$, the last logarithm is absent and $z$ is replaced by $u$ in
the first logarithm.

**Proof.** Telescoping proves AOP-R15.4's first identity. Strict decrease in
$m$ follows from concavity. Put
$y=x/(3\cdot2^{k-1})+m-1$. Then

```math
3^{k+2}\omega_{k+1,m}
=\log\left(1+\frac2{y+m-1}\right)
\le\log(1+2/y)
<3\log(1+1/y)
=3^{k+2}\omega_{k,m},
```

proving the second monotonicity. Threshold cells form a Ferrers ideal. If an
ideal differs from a maximizing threshold ideal, a minimal missing threshold
cell is addable and a maximal surplus cell is removable; their exchange
weakly increases the weight, strictly off a boundary tie. This proves
AOP-R15.5--AOP-R15.6. Solving
$\omega_{k,m}(x)\ge\tau$ for $m$ gives AOP-R15.7.

For $B^{\mathrm{FL}}$, the least selected tail weight is
$\omega_{2,s_{\mathrm{tail}}}$ and the largest potentially competing deeper weight is
$\omega_{3,1}$, proving AOP-R15.8--AOP-R15.9. The inequalities
$\log(1+t)>t/(1+t)$ and $\log(1+t)<t$ prove AOP-R15.10.

Finally, $D>0$ implies $z>(\lambda_3-1)u>u/2$. Under $x\ge6u$, the boundary
comparisons
$\omega_{1,b_1^\star}>\omega_{2,1}$ and, when $z<u$,
$\omega_{2,u-z}>\omega_{3,1}$ are strict. Indeed,
$3\log(1+3/(x+3(b_1^\star-1)))>9/(x+3b_1^\star)\ge6/x>
\log(1+6/x)$, while $x\ge6u>12(u-z)$ when $z<u$, so AOP-R15.10 gives the
second comparison. Monotonicity then puts every cell of $B^\star$ above every
feasible unselected cell. Substitution into
`AOP-R9.1` proves AOP-R15.12. $\square$

**Discussion.** Under the verified-basin import, AOP-R15.11 applies whenever
$u\le2^{71}/6$. It solves the D1 envelope optimization but does not itself
exclude the first surviving registered row or improve the global period
floor.

## AOP-R16. Counterfactual Adjacent-Cylinder Matching Gate

**Status: Proved as a necessary condition for every positive integral
completion of a fixed ordered excursion skeleton.**

**Bound Result.**

Fix

```math
\mathcal S
=
((K_i^{\mathrm{odd}},K_i^{\mathrm{even}}))_{i\bmod r_{\mathrm{def}}}
```

and let $R_i^{\mathrm{adj}}+M_i^{\mathrm{adj}}\mathbb Z$ be its adjacent
cylinder from `AOP-R13.7`--`AOP-R13.9`. Put
$c_i:=1-(2/3)^{K_i^{\mathrm{odd}}}$. For $x_\star>0$, define

```math
\operatorname{MatchCap}_{x_\star}(\mathcal S)
:=
\max
\left\{
\sum_{i=0}^{r_{\mathrm{def}}-1}
\log\left(1+\frac{c_i}{y_i}\right):
\begin{array}{l}
y_i\ge x_\star,\\
y_i\equiv R_i^{\mathrm{adj}}\pmod{M_i^{\mathrm{adj}}},\\
y_i\ne y_j\quad(i\ne j)
\end{array}
\right\}.
\tag{AOP-R16.1}
```

The maximum is finite and may be computed using only the first
$r_{\mathrm{def}}$ members at least $x_\star$ of each progression.

Every positive integral completion with minimum at least $x_\star$ satisfies

```math
\boxed{
\log\Lambda_{n,u}
\le
\operatorname{MatchCap}_{x_\star}(\mathcal S).}
\tag{AOP-R16.2}
```

Consequently,

```math
\boxed{
\operatorname{MatchCap}_{x_\star}(\mathcal S)
<\log\Lambda_{n,u}
\Longrightarrow
\mathcal S\text{ has no positive integral completion with minimum }
\ge x_\star.}
\tag{AOP-R16.3}
```

**Proof.** The cylinder congruences are necessary for every completed local
minimum, and least period makes those minima distinct. `AOP-R3.1` identifies
the objective at the actual minima with $\log\Lambda_{n,u}$, proving
AOP-R16.2. Any feasible assignment using the $(r_{\mathrm{def}}+1)$st or
later member of one progression can be improved: at least one of that
progression's first $r_{\mathrm{def}}$ members is unused by the other
$r_{\mathrm{def}}-1$ assigned states, and replacing the chosen value by this
unused smaller member strictly increases its term. Iteration restricts the
optimization to a finite nonempty set, so the maximum exists and the stated
finite restriction is exact. AOP-R16.3 follows.
$\square$

**Discussion.** This matching gate is counterfactual: it tests necessary
integer occupancies without first observing $D\mid\rho$. It strengthens the
aggregate capacity test `AOP-R14`; it does not assert that a feasible matching
obeys the excursion recurrence or closes.

## AOP-R17. Proper First-Hit Local-Minimum CRT Gate

**Status: Proved for the proper first-hit branch of `AOP-R12`, under the
displayed endpoint-local-minimum threshold.**

Let $N,K,D_K,w,e_{\mathrm{FH}}$ be as in `AOP-R12`, and define

```math
e_{\max}(K,x_{\min})
:=
x_{\min}
\left[
\left(1+\frac{3K}{x_{\min}-5/2}\right)^{1/9}-1
\right].
\tag{AOP-R17.1}
```

**Bound Result.** If

```math
\boxed{
K<\frac{511}{3}\left(x_{\min}-\frac52\right),}
\tag{AOP-R17.2}
```

then the endpoint $x_N=x_{\min}+e_{\mathrm{FH}}$ is a local minimum and
$e_{\mathrm{FH}}\in2\mathbb Z_{>0}$.

Index the cyclic local minima so that $x_0^{\mathrm{loc}}=x_{\min}$ and
$x_{i_{\mathrm{FH}}}^{\mathrm{loc}}=x_N$. Let
$R_i^{\mathrm{adj}}+M_i^{\mathrm{adj}}\mathbb Z$ be their cylinders and put

```math
g_{0,i_{\mathrm{FH}}}^{\mathrm{adj}}
:=
\gcd(M_0^{\mathrm{adj}},M_{i_{\mathrm{FH}}}^{\mathrm{adj}}).
\tag{AOP-R17.3}
```

Then

```math
\boxed{
e_{\mathrm{FH}}
\equiv3^{-K}\rho(w)\pmod{D_K},
\qquad
e_{\mathrm{FH}}
\equiv R_{i_{\mathrm{FH}}}^{\mathrm{adj}}-R_0^{\mathrm{adj}}
\pmod{g_{0,i_{\mathrm{FH}}}^{\mathrm{adj}}}.}
\tag{AOP-R17.4}
```

Moreover,

```math
\boxed{\gcd(D_K,g_{0,i_{\mathrm{FH}}}^{\mathrm{adj}})=1.}
\tag{AOP-R17.5}
```

Let $\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,i_{\mathrm{FH}})$ be the least positive
integer in the unique combined class modulo
$D_Kg_{0,i_{\mathrm{FH}}}^{\mathrm{adj}}$. Every positive completion on this branch obeys

```math
\boxed{
\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,i_{\mathrm{FH}})
\le e_{\mathrm{FH}}
<e_{\max}(K,x_{\min}).}
\tag{AOP-R17.6}
```

Hence

```math
\boxed{
\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,i_{\mathrm{FH}})
\ge e_{\max}(K,x_{\min})
\Longrightarrow
\text{no positive cycle completion on the declared proper first-hit branch}.}
\tag{AOP-R17.7}
```

**Proof.** AOP-R17.2 and `AOP-R12.2` give $0<e_{\mathrm{FH}}<x_{\min}$,
so $x_N<2x_{\min}$. The crossing step is even. If $x_N$ were even, its next
state would be $x_N/2<x_{\min}$; hence $x_N$ is odd and is a local minimum.
Both endpoints are odd, proving evenness of the displacement.

The first congruence in AOP-R17.4 is `AOP-R12.4`. Subtracting the two endpoint
cylinder congruences gives the second. The modulus
$g_{0,i_{\mathrm{FH}}}^{\mathrm{adj}}$
is $2$--$3$-smooth, whereas $D_K=2^N-3^K$ is coprime to $6$, proving
AOP-R17.5. CRT and `AOP-R12.2` prove AOP-R17.6--AOP-R17.7. $\square$

**Discussion.** The gate does not apply to the closest-row full-period branch
$N=n$, $e_{\mathrm{FH}}=0$. It also requires the declared first-hit path and
eventual completion; a small combined residue alone is not sufficient.

## AOP-R18. Homogeneous Excursion-Block Compression

**Status: Proved for every consecutive local-minimum excursion chain in the
common result context.**

Put $y_i:=x_i^{\mathrm{loc}}-1$. For an excursion of type $(k,\ell)$ define
the theorem-local forcing

```math
\operatorname{Force}(k,\ell)
:=
2\cdot3^k-2^k(1+2^\ell).
\tag{AOP-R18.1}
```

Then

```math
\boxed{
2^{k+\ell}y_{i+1}
=3^ky_i+\operatorname{Force}(k,\ell).}
\tag{AOP-R18.2}
```

The forcing vanishes exactly for the homogeneous excursion:

```math
\boxed{
\operatorname{Force}(k,\ell)=0
\iff(k,\ell)=(1,1).}
\tag{AOP-R18.3}
```

A block of $h\ge1$ consecutive $(1,1)$ excursions satisfies

```math
\boxed{
y_{i+h}=\left(\frac34\right)^hy_i,}
\tag{AOP-R18.4}
```

and therefore

```math
\boxed{
x_i^{\mathrm{loc}}\equiv1\pmod{4^h},
\qquad
x_{i+h}^{\mathrm{loc}}\equiv1\pmod{3^h}.}
\tag{AOP-R18.5}
```

**Bound Result.**

If $p_{\ne(1,1)}$ is the number of nonhomogeneous excursions, then

```math
\boxed{
p_{\ne(1,1)}
\le
(u-r_{\mathrm{def}})+(z-r_{\mathrm{def}}).}
\tag{AOP-R18.6}
```

**Proof.** Substitute $x_i^{\mathrm{loc}}=y_i+1$ into `AOP-R13.6` and use
$x_i^{\mathrm{loc}}+1=2^kq_i$ to obtain AOP-R18.2. If the forcing vanishes,
$3^k=2^{k-1}(1+2^\ell)$; parity gives $k=1$, then $\ell=1$. The converse is
direct. Iteration gives AOP-R18.4; coprimality of $3^h$ and $4^h$ gives
AOP-R18.5. Every nonhomogeneous excursion contributes at least one to
$\sum_i[(K_i^{\mathrm{odd}}-1)+(K_i^{\mathrm{even}}-1)]$, whose value is
$u+z-2r_{\mathrm{def}}$, proving AOP-R18.6. $\square$

**Discussion.** These blocks provide exact actual-state cylinders and may be
used to compress `AOP-R16`. They are not identified with the Knight plateau
decomposition.

## AOP-R19. Fixed-Linear-Scale Independent-Cylinder Barrier

**Status: Proved for the declared independent-progression relaxation at each
fixed linear threshold; not a statement about an unknown actual cycle
minimum.**

**Bound Result.** Put $\beta_3:=\lambda_3-1$ and fix $c\ge6$. Let
$(n_\nu,u_\nu)$ be positive rows such that

```math
\varepsilon_\nu:=n_\nu-u_\nu\lambda_3\downarrow0,
\qquad
z_\nu:=n_\nu-u_\nu,
\qquad
u_\nu\to\infty.
\tag{AOP-R19.1}
```

For all sufficiently large $\nu$, put

```math
a_\nu:=2z_\nu-u_\nu,
\qquad
b_\nu:=u_\nu-z_\nu,
\tag{AOP-R19.2}
```

and form any primitive cyclic skeleton from $a_\nu$ excursions of type
$\mathsf A=(1,1)$ and $b_\nu$ excursions of type $\mathsf B=(2,1)$, the
`AB-R4` alphabet. Then

```math
a_\nu+2b_\nu=u_\nu,
\qquad
a_\nu+b_\nu=z_\nu,
\qquad
B=(z_\nu,u_\nu-z_\nu),
\tag{AOP-R19.3}
```

so this is the `AOP-R15.11` profile. Every adjacent-cylinder modulus is at
most $144$. At the independent matching threshold $x_\star=cu_\nu$, there is
an injective cylinder assignment with product $G_\nu$ satisfying

```math
\boxed{
\log G_\nu
\ge
z_\nu\log\left(
1+\frac1{3(cu_\nu+144z_\nu+144)}
\right),}
\tag{AOP-R19.4}
```

and hence

```math
\boxed{
\liminf_{\nu\to\infty}\log G_\nu
\ge
\frac{\beta_3}{3(c+144\beta_3)}>0.}
\tag{AOP-R19.5}
```

Since $\log\Lambda_{n_\nu,u_\nu}=\varepsilon_\nu\log2\to0$,

```math
\boxed{G_\nu\ge\Lambda_{n_\nu,u_\nu}}
\tag{AOP-R19.6}
```

for every sufficiently large $\nu$.

More generally, suppose a radius-$R$ refinement still assigns states
independently to progressions of modulus at most $M_R$. A necessary condition
for that relaxation not to possess the same explicit survivor on row $\nu$ is

```math
\boxed{
M_R
\ge
\frac{1}{3(z_\nu+1)}
\left(
\frac{z_\nu}{\varepsilon_\nu\log2}-3cu_\nu-1
\right).}
\tag{AOP-R19.7}
```

Consequently, if $M_R\le C^R$ for fixed $C>1$, then along these rows

```math
\boxed{R=\Omega\left(\log\frac1{\varepsilon_\nu}\right).}
\tag{AOP-R19.8}
```

Along upper convergents, $\varepsilon_\nu=O(1/u_\nu)$, so

```math
\boxed{R=\Omega(\log u_\nu).}
\tag{AOP-R19.9}
```

**Proof.** The multiplicities in AOP-R19.2 are eventually positive because
$z_\nu/u_\nu\to\beta_3\in(1/2,1)$. Their sums give AOP-R19.3. The adjacent
modulus is $2^{k_i+\ell_i+1}3^{k_{i-1}}\le2^4 3^2=144$. Each state has
$z_\nu$ registered candidates. When the states are assigned successively, at
most $z_\nu-1$ candidates of the current state have already been used, so an
injective greedy assignment exists and each assigned integer is at most
$cu_\nu+144z_\nu+144$. Since
$1-(2/3)^{k_i}\ge1/3$, AOP-R19.4 follows. Taking limits proves AOP-R19.5,
and comparison with the vanishing demand proves AOP-R19.6.

For modulus bound $M_R$, the same construction and
$\log(1+t)\ge t/(1+t)$ give

```math
\log G_{\nu,R}
\ge
\frac{z_\nu}{3(cu_\nu+M_R(z_\nu+1))+1}.
```

Requiring this certified lower bound not to exceed
$\varepsilon_\nu\log2$ yields AOP-R19.7. Since $z_\nu/u_\nu\to\beta_3>0$,
AOP-R19.8 follows from $M_R\le C^R$; the convergent estimate gives
AOP-R19.9. $\square$

**Discussion.** This theorem falsifies fixed-radius independent matching as a
uniform separator at a fixed linear lower threshold such as the computed
$x_\star=6u$. It does not prove survival when `AOP-R16` is evaluated at a
hypothetical cycle's unknown actual $x_{\min}$, which may be much larger.
The $\mathsf A/\mathsf B$ reduction itself is imported from the prior AB
minimax stack; the independent-cylinder lower bound is the new conclusion.

## AOP-R20. Exact Recurrence Product Telescoping

**Status: Proved for every contiguous excursion segment.**

For an excursion of type $(k_i,\ell_i)$ put

```math
n_i^{\mathrm{exc}}:=k_i+\ell_i,
\qquad
\varepsilon_i^{\mathrm{exc}}:=n_i^{\mathrm{exc}}-k_i\lambda_3,
\qquad
c_i:=1-\left(\frac23\right)^{k_i}.
```

The consecutive local minima obey

```math
\boxed{
x_{i+1}^{\mathrm{loc}}
=2^{-\varepsilon_i^{\mathrm{exc}}}\left(x_i^{\mathrm{loc}}+c_i\right),
\qquad
1+\frac{c_i}{x_i^{\mathrm{loc}}}
=2^{\varepsilon_i^{\mathrm{exc}}}\frac{x_{i+1}^{\mathrm{loc}}}{x_i^{\mathrm{loc}}}.}
\tag{AOP-R20.1}
```

For every contiguous segment $[a,b)$,

```math
\boxed{
\prod_{i=a}^{b-1}
\left(1+\frac{c_i}{x_i^{\mathrm{loc}}}\right)
=2^{\sum_{i=a}^{b-1}\varepsilon_i^{\mathrm{exc}}}
\frac{x_b^{\mathrm{loc}}}{x_a^{\mathrm{loc}}}.}
\tag{AOP-R20.2}
```

For a full ordered skeleton with
$\sum_i\varepsilon_i^{\mathrm{exc}}=\varepsilon_{n,u}$,

```math
\boxed{
\prod_i\left(1+\frac{c_i}{x_i^{\mathrm{loc}}}\right)
=\Lambda_{n,u}\frac{x_{r_{\mathrm{def}}}^{\mathrm{loc}}}
{x_0^{\mathrm{loc}}},
\qquad
\prod_i\left(1+\frac{c_i}{x_i^{\mathrm{loc}}}\right)=\Lambda_{n,u}
\iff
x_{r_{\mathrm{def}}}^{\mathrm{loc}}=x_0^{\mathrm{loc}}.}
\tag{AOP-R20.3}
```

**Proof.** The exact excursion recurrence `AOP-R13.6`, divided by
$2^{n_i^{\mathrm{exc}}}$ and rewritten with
$2^{-\varepsilon_i^{\mathrm{exc}}}=3^{k_i}/2^{n_i^{\mathrm{exc}}}$, gives the first
identity in AOP-R20.1. Division by $x_i^{\mathrm{loc}}$ gives the second.
Multiplication telescopes the state ratios, proving AOP-R20.2. The full
segment has exponent $n-u\lambda_3=\varepsilon_{n,u}$, proving AOP-R20.3.
$\square$

## AOP-R21. Mechanical First-Hit Numerator And Tiny-Lift Bound

**Status: Proved for the coefficient-first-hit prefix; the completion and
lift conclusions additionally assume the common cycle context and a proper
first hit.**

For a prefix of $\ell$ shortcut steps let $K(\ell)$ be its odd-step count and
put $\varepsilon_{\ell,K(\ell)}:=\ell-\lambda_3K(\ell)$. Let $N$ be the
first index with $\varepsilon_{N,K(N)}>0$, and set

```math
K:=K(N),
\qquad
\varepsilon_{N,K}:=N-K\lambda_3\in(0,1),
\qquad
N=\lceil K\lambda_3\rceil.
\tag{AOP-R21.1}
```

If $0=j_0<j_1<\cdots<j_{K-1}<N$ are the physical positions of the temporal
odd steps and $\rho(w)$ is the affine numerator, then

```math
j_t\le\lfloor t\lambda_3\rfloor,
\qquad
\rho(w)=\sum_{t=0}^{K-1}3^{K-1-t}2^{j_t}.
\tag{AOP-R21.2}
```

Define the mechanical envelope

```math
\mathcal M_K
:=\frac13\sum_{t=0}^{K-1}2^{-\{t\lambda_3\}}.
\tag{AOP-R21.3}
```

Then

```math
\boxed{
\frac{\rho(w)}{3^K}\le\mathcal M_K,}
\tag{AOP-R21.4}
```

with equality exactly when
$j_t=\lfloor t\lambda_3\rfloor$ for every $t$. If the prefix begins at a
positive state $x$ and ends at $x+e$, then

```math
\boxed{
(2^{\varepsilon_{N,K}}-1)x+2^{\varepsilon_{N,K}}e
\le\mathcal M_K.}
\tag{AOP-R21.5}
```

**Bound Result.** The five-phase bound and equidistribution asymptotic are

```math
\boxed{
\mathcal M_K
\le\frac{319K+344}{1215},
\qquad
\mathcal M_K=\frac{K}{6\log2}+o(K).}
\tag{AOP-R21.6}
```

Put

```math
d_t:=\lfloor t\lambda_3\rfloor-j_t,
\qquad
q_t:=\frac{1}{3}2^{-\{t\lambda_3\}}.
```

The exact defect and stability bounds are

```math
\boxed{
\mathcal M_K-\frac{\rho(w)}{3^K}
=\sum_{t=0}^{K-1}q_t(1-2^{-d_t}),
\qquad
\#\{t:d_t>0\}
<12\left(\mathcal M_K-\frac{\rho(w)}{3^K}\right).}
\tag{AOP-R21.7}
```

In particular,

```math
\boxed{
\mathcal M_K-(2^{\varepsilon_{N,K}}-1)x-2^{\varepsilon_{N,K}}e<\frac1{12}
\Longrightarrow
d_t=0\quad(0\le t<K).}
\tag{AOP-R21.8}
```

Now assume $x=x_{\min}$, write $e=e_{\mathrm{FH}}$, take $N<n$, and assume
the prefix is completed by the remaining cycle segment. Then

```math
\boxed{
0<\varepsilon_{N,K}<\varepsilon_{n,u},
\qquad
0<e_{\mathrm{FH}}
\le\mathcal B_{K;n,u}
:=\mathcal M_K
\frac{2^{\varepsilon_{n,u}-\varepsilon_{N,K}}-1}
{2^{\varepsilon_{n,u}}-1}.}
\tag{AOP-R21.9}
```

If $K<u$, so the complementary segment contains an odd step, the final
inequality in AOP-R21.9 is strict.

Put $D_K:=2^N-3^K$ and let $\operatorname{Lift}_K(w)$ be the least positive
integer congruent to $3^{-K}\rho(w)$ modulo $D_K$. Every proper completed
first hit satisfies

```math
\boxed{
\operatorname{Lift}_K(w)\le e_{\mathrm{FH}}\le\mathcal B_{K;n,u},
\qquad
K<u\Longrightarrow e_{\mathrm{FH}}<\mathcal B_{K;n,u}.}
\tag{AOP-R21.10}
```

When the endpoint is a local minimum under `AOP-R17.2`, the combined
endpoint-cylinder lift also satisfies

```math
\boxed{
\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,i_{\mathrm{FH}})
\le e_{\mathrm{FH}}\le\mathcal B_{K;n,u},
\qquad
K<u\Longrightarrow e_{\mathrm{FH}}<\mathcal B_{K;n,u}.}
\tag{AOP-R21.11}
```

**Proof.** Before temporal odd step $t$, first-hit minimality gives
$j_t-t\lambda_3\le0$, proving AOP-R21.2. Divide the numerator formula by
$3^K$ and maximize each $j_t$ to obtain AOP-R21.4 and its equality case. The
affine endpoint equation gives AOP-R21.5.

Write $\beta_3=\lambda_3-1$. On each interval between the five rotation
breakpoints, $\sum_{t=0}^4 2^{-\{x+t\beta_3\}}$ decreases. Its maximum is
$319/81$. If $K=5m+k_0$, $0\le k_0<5$, this gives
$\mathcal M_K\le319m/243+k_0/3\le(319K+344)/1215$. Equidistribution of
$\{t\lambda_3\}$ and
$\int_0^1 2^{-x}\,dx=1/(2\log2)$ give the asymptotic.

Substitution of $j_t=\lfloor t\lambda_3\rfloor-d_t$ proves the defect
identity. Since $q_t>1/6$, every $d_t>0$ contributes more than $1/12$,
proving AOP-R21.7--AOP-R21.8.

The complementary segment has separation
$\varepsilon_{n,u}-\varepsilon_{N,K}$. Its nonnegative affine remainder gives
$x_{\min}\ge2^{-(\varepsilon_{n,u}-\varepsilon_{N,K})}(x_{\min}+e_{\mathrm{FH}})$, hence
$0<\varepsilon_{N,K}<\varepsilon_{n,u}$ and
$e_{\mathrm{FH}}\le x_{\min}(2^{\varepsilon_{n,u}-\varepsilon_{N,K}}-1)$. If $K<u$, the suffix
contains an odd step and its affine remainder is positive, so the last
inequality is strict. Intersecting this increasing
bound with AOP-R21.5's decreasing bound at
$x=\mathcal M_K/(2^{\varepsilon_{n,u}}-1)$ proves AOP-R21.9.

Finally, the endpoint equation gives
$e_{\mathrm{FH}}\equiv3^{-K}\rho(w)\pmod{D_K}$. Thus the least positive prefix lift is
at most $e_{\mathrm{FH}}$. Under `AOP-R17.2`, the actual displacement also occupies
the combined endpoint-cylinder class, proving AOP-R21.10--AOP-R21.11.
$\square$

## AOP-R22. Closest-Row Record First-Return Reduction

**Status: Proved for closest positive rows in the common cycle context.**

Define the theorem-local closest-row error

```math
\eta_+(q):=\lceil q\lambda_3\rceil-q\lambda_3.
\tag{AOP-R22.1}
```

If $n=\lceil u\lambda_3\rceil$ and

```math
\boxed{
\eta_+(u)<\eta_+(q)
\quad(1\le q<u),}
\tag{AOP-R22.2}
```

then the first positive coefficient crossing occurs only at the full period:

```math
\boxed{
t-\lambda_3K(t)\le0\quad(0<t<n),
\qquad
n-u\lambda_3>0.}
\tag{AOP-R22.3}
```

For an arbitrary positive row, if $\varepsilon_{n,u}\ge1$, then the first
positive coefficient crossing is proper.

**Proof.** A proper first hit with odd count $K<u$ has
$\varepsilon_{N,K}=\eta_+(K)$ by AOP-R21.1, while AOP-R21.9 requires
$0<\eta_+(K)<\eta_+(u)$, contradicting AOP-R22.2. For the last claim, a
single final shortcut step increases $t-\lambda_3K(t)$ by at most $1$.
Because $\lambda_3$ is irrational, $\varepsilon_{n,u}\ne1$; a full-period
first crossing therefore cannot end at $\varepsilon_{n,u}\ge1$. $\square$

## AOP-R23. Two-Block Optimizer-Language Exclusion

**Status: Proved exactly for the two-block $\mathsf A/\mathsf B$ family;
eventual exclusion imports the verified Laurent bound.**

The alphabet and forced counts agree with `AB-R4`; `AB-R8` separately proves
that the upper-mechanical arrangement maximizes the rational cycle floor.
The present result concerns integer divisibility of a concentrated two-block
ordering, not that minimax theorem.

Let

```math
\mathsf A(x):=\frac{3x+1}{4},
\qquad
\mathsf B(x):=\frac{9x+5}{8},
```

and let $a,b\ge1$, $u=a+2b$, $n=2a+3b$, and
$D=2^n-3^u>0$. The cyclic two-block word $\mathsf B^b\mathsf A^a$ has the
unique rational fixed point

```math
\boxed{
x=
\frac{
2^{2a+3b}-6\cdot3^a8^b+5\cdot3^{a+2b}}
{D}.}
\tag{AOP-R23.1}
```

Integer closure requires

```math
\boxed{D\mid9^b-8^b.}
\tag{AOP-R23.2}
```

Consequently,

```math
\boxed{
D>9^b-8^b
\Longrightarrow
\mathsf B^b\mathsf A^a
\text{ is not integer-admissible},}
\tag{AOP-R23.3}
```

equivalently, it is sufficient that

```math
\boxed{
2^{\varepsilon_{n,u}}-1
>3^{-a}\left(1-\left(\frac89\right)^b\right).}
\tag{AOP-R23.4}
```

**Bound Result.** On the closest positive rows
$n=\lceil u\lambda_3\rceil$, with
$a=2(n-u)-u$ and $b=u-(n-u)$, every sufficiently large two-block word is
excluded by AOP-R23.3.

**Proof.** Iteration gives

```math
\mathsf A^a(x)-1=\left(\frac34\right)^a(x-1),
\qquad
\mathsf B^b(x)+5=\left(\frac98\right)^b(x+5).
```

Solving the two-block fixed-point equation gives AOP-R23.1. Its numerator
modulo $D$ is $6\cdot3^a(9^b-8^b)$. Since $\gcd(D,6\cdot3^a)=1$, integer
closure implies AOP-R23.2, and AOP-R23.3 follows. Dividing by
$3^u=3^{a+2b}$ proves AOP-R23.4.

On closest rows,
$a=(2\lambda_3-3)u+O(1)$ with $2\lambda_3-3>0$. The right side of
AOP-R23.4 is at most $3^{-a}=\exp[-\Theta(u)]$. The imported Laurent bound
gives
$\mathcal L_{n,u}:=\varepsilon_{n,u}\log2
\ge\exp[-O((\log u)^2)]$, and
$2^{\varepsilon_{n,u}}-1=e^{\mathcal L_{n,u}}-1>\mathcal L_{n,u}$.
The subexponential lower bound eventually exceeds the exponential upper
bound, proving the final claim. $\square$

## AOP-R24. Optimizer-Language Projective And Swap Laws

**Status: Proved for the $\mathsf A/\mathsf B$ maps on positive actual
states.**

For $x>1$, define

```math
\phi(x):=\log\frac{x-1}{x+5}.
```

Then

```math
\boxed{
\phi(\mathsf A x)-\phi(x)
=-\log\left(1+\frac2{x+5}\right),
\qquad
\phi(\mathsf B x)-\phi(x)
=\log\left(1+\frac2{3(x-1)}\right).}
\tag{AOP-R24.1}
```

Around every cyclic actual $\mathsf A/\mathsf B$ orbit $(m_i)$,

```math
\boxed{
\sum_{i:\,\mathsf B}
\log\left(1+\frac2{3(m_i-1)}\right)
=
\sum_{i:\,\mathsf A}
\log\left(1+\frac2{m_i+5}\right).}
\tag{AOP-R24.2}
```

The adjacent-swap identity is

```math
\boxed{
(\mathsf B\circ\mathsf A)(x)
-(\mathsf A\circ\mathsf B)(x)=\frac3{16}.}
\tag{AOP-R24.3}
```

**Proof.** Direct substitution gives AOP-R24.1. Summation around a cyclic
orbit telescopes the left side $\sum_i[\phi(m_{i+1})-\phi(m_i)]$ to zero,
proving AOP-R24.2. Expanding the two affine compositions gives AOP-R24.3.
$\square$

## AOP-R25. Optimizer Excursion Classification And Transition Compression

**Status: Proved for the `AOP-R15.11` optimizer profile with $0<z<u$;
the transition-matrix clause applies to every all-unit-even-run skeleton.**

Put

```math
a:=2z-u,
\qquad
b:=u-z,
\qquad
\mathsf A:=(1,1),
\qquad
\mathsf B:=(2,1).
\tag{AOP-R25.1}
```

Every excursion skeleton with run-tail profile
$B^\star=(z,u-z,0,\ldots)$ consists of exactly $a$ copies of $\mathsf A$
and $b$ copies of $\mathsf B$. Conversely, every cyclic ordering of these
excursions has profile $B^\star$.

**Bound Result.** If $\gcd(a,b)=1$, every such binary cyclic word is
primitive and the number of optimizer necklaces is

```math
\boxed{
\#\mathcal N_{a,b}^{\mathrm{prim}}
=\frac1z\binom za.}
\tag{AOP-R25.2}
```

In particular,

```math
\boxed{
(u,z)=(17,10):\ \#\mathcal N_{3,7}^{\mathrm{prim}}=12,
\qquad
(u,z)=(29,17):\ \#\mathcal N_{5,12}^{\mathrm{prim}}=364.}
\tag{AOP-R25.3}
```

Writing $\operatorname{etype}_i\in\{\mathsf A,\mathsf B\}$ for the $i$th
excursion type, the four adjacent cylinders and local product weights are

```math
\boxed{
\begin{array}{c|c|c}
(\operatorname{etype}_{i-1},\operatorname{etype}_i)&x_i^{\mathrm{loc}}\pmod{M_i^{\mathrm{adj}}}&c_i\\ \hline
(\mathsf A,\mathsf A)&1\pmod{24}&1/3\\
(\mathsf A,\mathsf B)&43\pmod{48}&5/9\\
(\mathsf B,\mathsf A)&49\pmod{72}&1/3\\
(\mathsf B,\mathsf B)&139\pmod{144}&5/9
\end{array}}
\tag{AOP-R25.4}
```

Define its transition-block count by
$\tau_{\mathrm{tr}}:=N_{\mathsf{AB}}=N_{\mathsf{BA}}$. Then

```math
\boxed{
N_{\mathsf{AA}}=a-\tau_{\mathrm{tr}},
\qquad
N_{\mathsf{AB}}=\tau_{\mathrm{tr}},
\qquad
N_{\mathsf{BA}}=\tau_{\mathrm{tr}},
\qquad
N_{\mathsf{BB}}=b-\tau_{\mathrm{tr}}.}
\tag{AOP-R25.5}
```

Consequently, for every threshold $x_\star>0$,

```math
\boxed{
\operatorname{MatchCap}_{x_\star}(\mathcal S)
=\mathfrak H_{a,b,\tau_{\mathrm{tr}}}(x_\star),}
\tag{AOP-R25.6}
```

where the right side depends only on
$(a,b,\tau_{\mathrm{tr}},x_\star)$, not on the detailed
cyclic ordering. Thus the two exact optimizer classes in AOP-R25.3 have at
most $3$ and $5$ distinct adjacent-cylinder matching values, respectively.

More generally, suppose every even-run length is one and put

```math
N_{k\ell}:=\#\{i:K_{i-1}^{\mathrm{odd}}=k,
K_i^{\mathrm{odd}}=\ell\},
\qquad
m_\ell^{\mathrm{run}}:=\#\{i:K_i^{\mathrm{odd}}=\ell\}.
```

Then

```math
\boxed{
\sum_kN_{k\ell}=m_\ell^{\mathrm{run}},
\qquad
\sum_\ell N_{k\ell}=m_k^{\mathrm{run}},}
\tag{AOP-R25.7}
```

and a transition $(k,\ell)$ has weight
$c_\ell=1-(2/3)^\ell$ and the single adjacent cylinder

```math
\boxed{
\begin{aligned}
x_i^{\mathrm{loc}}&\equiv-2^{-1}\pmod{3^k},\\
x_i^{\mathrm{loc}}&\equiv
2^\ell3^{-\ell}(1+2)-1\pmod{2^{\ell+2}},\\
M_{k\ell}^{\mathrm{adj}}&=2^{\ell+2}3^k.
\end{aligned}}
\tag{AOP-R25.8}
```

Hence the `AOP-R16` matching functional depends only on the directed
transition-count matrix $(N_{k\ell})$, not on the full cyclic word.

**Proof.** For $B^\star$, the odd-run multiplicities are
$m_1^{\mathrm{run}}=z-(u-z)=a$, $m_2^{\mathrm{run}}=u-z=b$, and
$m_k^{\mathrm{run}}=0$ for $k\ge3$. There are $z$
odd runs and $z$ even steps, so every nonempty even run has length one.
This proves the alphabet classification and its converse. If
$\gcd(a,b)=1$, no binary word with content $(a,b)$ is a proper power; every
rotation orbit therefore has size $z$, proving AOP-R25.2--AOP-R25.3.

Substitution of $(k,\ell)\in\{1,2\}^2$ into
`AOP-R13.7`--`AOP-R13.9` gives AOP-R25.4. In a cyclic binary word, every
$\mathsf A$-block contributes one $\mathsf{AB}$ transition and every
$\mathsf B$-block contributes one $\mathsf{BA}$ transition. Subtracting
these transitions from the total symbol counts proves AOP-R25.5. The
weighted matching instance is determined by the multiset of cylinder and
weight pairs, proving AOP-R25.6.

For general unit even runs, counting incoming and outgoing transitions gives
AOP-R25.7. Substitution of
$K_{i-1}^{\mathrm{odd}}=k$, $K_i^{\mathrm{odd}}=\ell$, and both adjacent even
lengths equal to one in `AOP-R13.7`--`AOP-R13.9` proves AOP-R25.8. The
multiset of weighted candidate progressions is therefore determined by
$(N_{k\ell})$, which proves the final claim. $\square$

## AOP-R26. Scale-Aware Bounded-Cylinder Matching Loss

**Status: Proved for the independent-progression relaxation defining
`AOP-R16`.**

Let a skeleton have $r_{\mathrm{def}}\ge1$ local minima. For
$1\le i\le r_{\mathrm{def}}$, let
the $i$th state occupy one arithmetic progression of modulus
$M_i\le M$, put $0<c_i<1$, and fix $x_\star>0$.

**Bound Result.** There is an injective assignment
$(y_i)_{i=1}^{r_{\mathrm{def}}}$ using only the first $r_{\mathrm{def}}$
candidates at least $x_\star$ in each progression,
with

```math
x_\star\le y_i<x_\star+Mr_{\mathrm{def}},
\tag{AOP-R26.1}
```

such that

```math
\boxed{
\operatorname{MatchCap}_{x_\star}(\mathcal S)
\ge
\sum_{i=1}^{r_{\mathrm{def}}}
\log\left(1+\frac{c_i}{x_\star}\right)
-\frac{Mr_{\mathrm{def}}^2}{x_\star^2}.}
\tag{AOP-R26.2}
```

Consequently,

```math
\boxed{
\sum_{i=1}^{r_{\mathrm{def}}}
\log\left(1+\frac{c_i}{x_\star}\right)
-\log\Lambda_{n,u}
>\frac{Mr_{\mathrm{def}}^2}{x_\star^2}
\Longrightarrow
\operatorname{MatchCap}_{x_\star}(\mathcal S)>\log\Lambda_{n,u}.}
\tag{AOP-R26.3}
```

Thus `AOP-R16` cannot exclude that skeleton at $x_\star$ whenever AOP-R26.3
holds. Under the declared critical scaling

```math
r_{\mathrm{def}}=\Theta(u),
\qquad
x_\star=\Theta\left(\frac{u}{\varepsilon_{n,u}}\right),
\tag{AOP-R26.4}
```

the matching-loss term in AOP-R26.2 is

```math
\boxed{
\frac{Mr_{\mathrm{def}}^2}{x_\star^2}=O(M\varepsilon_{n,u}^2),}
\tag{AOP-R26.5}
```

whereas $\log\Lambda_{n,u}=\varepsilon_{n,u}\log2$. Fixed bounded moduli
therefore perturb this independent relaxation only at second order under
AOP-R26.4.

**Proof.** Assign states greedily. At the $i$th assignment fewer than
$r_{\mathrm{def}}$ integers are occupied, while the current progression supplies
$r_{\mathrm{def}}$ candidates, so an unused candidate exists. The
$r_{\mathrm{def}}$th candidate is below
$x_\star+M_ir_{\mathrm{def}}\le x_\star+Mr_{\mathrm{def}}$, proving AOP-R26.1.

For

```math
f_i(x):=\log\left(1+\frac{c_i}{x}\right)
```

and $x\ge x_\star$,

```math
|f_i'(x)|=\frac{c_i}{x(x+c_i)}\le\frac1{x_\star^2}.
```

The mean-value theorem and AOP-R26.1 give
$f_i(y_i)\ge f_i(x_\star)-Mr_{\mathrm{def}}/x_\star^2$. Summation proves AOP-R26.2;
AOP-R26.3 follows by comparison with the row demand. Substitution of
AOP-R26.4 proves AOP-R26.5. $\square$

**Discussion.** This refines the scope of `AOP-R19`. It does not assert
survival at an unspecified actual $x_{\min}$, and it does not include
relational constraints or recurrence coupling absent from `AOP-R16`.

## AOP-R27. Terminal-Even First-Hit Classification

**Status: Proved for the proper coefficient-first-hit branch in the common
cycle context.**

Let a proper coefficient first hit begin at $x_{\min}$, end at
$x_{\min}+e_{\mathrm{FH}}$, and have odd-step count $K$ and length
$N=\lceil K\lambda_3\rceil<n$ as in `AOP-R21`.

If $K=u$, put

```math
\ell_{\mathrm{even}}:=n-\lceil u\lambda_3\rceil\ge1.
\tag{AOP-R27.1}
```

Then the complementary return consists of exactly $\ell_{\mathrm{even}}$
even steps, and

```math
\boxed{
x_{\min}+e_{\mathrm{FH}}=2^{\ell_{\mathrm{even}}}x_{\min},
\qquad
e_{\mathrm{FH}}=(2^{\ell_{\mathrm{even}}}-1)x_{\min}.}
\tag{AOP-R27.2}
```

If the row is closest positive,
$n=\lceil u\lambda_3\rceil$, then every proper first hit has $K<u$.
Consequently its `AOP-R21.10`--`AOP-R21.11` upper bound is strict:

```math
\boxed{
n=\lceil u\lambda_3\rceil,
\quad N<n
\Longrightarrow
K<u,
\quad
e_{\mathrm{FH}}<\mathcal B_{K;n,u}.}
\tag{AOP-R27.3}
```

**Proof.** If $K=u$, all odd steps occur before the first-hit endpoint.
The remaining $n-N=\ell_{\mathrm{even}}$ steps are therefore even. Their composition sends
$x_{\min}+e_{\mathrm{FH}}$ to $x_{\min}$, so
$(x_{\min}+e_{\mathrm{FH}})/2^{\ell_{\mathrm{even}}}=x_{\min}$, proving AOP-R27.2. On a closest
row, $K=u$ would give $N=\lceil u\lambda_3\rceil=n$, contradicting
properness. Thus $K<u$, and the strict clause of `AOP-R21.10`--`AOP-R21.11`
proves AOP-R27.3. $\square$

## AOP-R28. Exact First-Hit Solution Lattice And Budget

**Status: Proved for every coefficient-first-hit word; the budget clauses
with $x_{\min}$ use the proper completed branch of the common cycle context.**

Let $w$ have $K$ odd steps and coefficient-first-hit length
$N=\lceil K\lambda_3\rceil$. Put

```math
D_K:=2^N-3^K,
\qquad
\Delta_K^{\mathrm{mech}}(w)
:=\mathcal M_K-\frac{\rho(w)}{3^K},
```

and retain the least positive lift $\operatorname{Lift}_K(w)\in
\{1,\ldots,D_K\}$ from `AOP-R21`. Define

```math
x_{\max}^{\mathrm{FH}}(w)
:=
\frac{
\rho(w)-2^N\operatorname{Lift}_K(w)
}{D_K}\in\mathbb Z.
\tag{AOP-R28.1}
```

Every positive-integer solution of $T_w(x)=x+e$ is uniquely

```math
\boxed{
e_q=\operatorname{Lift}_K(w)+qD_K,
\qquad
x_q=x_{\max}^{\mathrm{FH}}(w)-q2^N,}
\tag{AOP-R28.2}
```

where

```math
\boxed{
0\le q\le
\left\lfloor
\frac{x_{\max}^{\mathrm{FH}}(w)-1}{2^N}
\right\rfloor.}
\tag{AOP-R28.3}
```

In particular,

```math
\boxed{
x_{\max}^{\mathrm{FH}}(w)\le0
\Longrightarrow
\nexists x,e\in\mathbb Z_{>0}:T_w(x)=x+e.}
\tag{AOP-R28.4}
```

If the word is the proper first hit of a completed cycle, its parameter also
obeys

```math
\boxed{
q\le
\left\lfloor
\frac{\mathcal B_{K;n,u}-\operatorname{Lift}_K(w)}{D_K}
\right\rfloor.}
\tag{AOP-R28.5}
```

The endpoint equation is equivalently the exact budget

```math
\boxed{
\Delta_K^{\mathrm{mech}}(w)
+(2^{\varepsilon_{N,K}}-1)x
+2^{\varepsilon_{N,K}}e
=\mathcal M_K.}
\tag{AOP-R28.6}
```

**Bound Result.** If $x\ge X>0$, then

```math
\boxed{
\Delta_K^{\mathrm{mech}}(w)
+(2^{\varepsilon_{N,K}}-1)X
+2^{\varepsilon_{N,K}}\operatorname{Lift}_K(w)
\le\mathcal M_K,}
\tag{AOP-R28.7}
```

and the delay support from `AOP-R21.7` satisfies

```math
\boxed{
\#\{t:d_t>0\}
<12\left[
\mathcal M_K
-(2^{\varepsilon_{N,K}}-1)X
-2^{\varepsilon_{N,K}}\operatorname{Lift}_K(w)
\right].}
\tag{AOP-R28.8}
```

**Proof.** The affine endpoint equation is
$\rho(w)=D_Kx+2^Ne$. Reduction modulo $D_K$ and
$2^N\equiv3^K\pmod{D_K}$ give
$e\equiv\operatorname{Lift}_K(w)\pmod{D_K}$. Substitution of $e=e_q$ gives
$x=x_q$ and proves AOP-R28.1--AOP-R28.4. The completion bound
`AOP-R21.10` gives AOP-R28.5. Divide the endpoint equation by $3^K$, use
$2^N/3^K=2^{\varepsilon_{N,K}}$, and subtract from $\mathcal M_K$ to obtain
AOP-R28.6. Finally use $x\ge X$, $e\ge\operatorname{Lift}_K(w)$, and
`AOP-R21.7` to prove AOP-R28.7--AOP-R28.8. $\square$

**Discussion.** AOP-R28.8 bounds delay support, not delay magnitudes. It
therefore does not make a fixed bounded-delay shell exhaustive without an
additional magnitude bound.

## AOP-R29. Verified-Basin Proper-First-Hit Denominator Floor

**Status: Proved conditional on the imported verified basin
$x_{\min}\ge2^{71}$. The displayed numerical comparisons are certified by
directed MPFR intervals.**

**Bound Result.** Every proper coefficient first hit in the common cycle
context satisfies

```math
\boxed{
0<\frac NK-\lambda_3
<
\frac{319}{1215\log2}\frac1{2^{71}+1}
<1.604202733164594\times10^{-22}.}
\tag{AOP-R29.1}
```

Consequently,

```math
\boxed{K\ge72{,}057{,}431{,}991.}
\tag{AOP-R29.2}
```

**Proof.** In AOP-R28.6 take $x=x_{\min}\ge2^{71}$,
$e=e_{\mathrm{FH}}\ge1$, and
$\Delta_K^{\mathrm{mech}}(w)\ge0$. Then

```math
(2^{\varepsilon_{N,K}}-1)(2^{71}+1)+1
\le\mathcal M_K.
```

Use `AOP-R21.6`, $\log(1+y)<y$, and
$\varepsilon_{N,K}=K(N/K-\lambda_3)$ to obtain AOP-R29.1.

The adjacent convergents

```math
\frac{103{,}768{,}467{,}013}{65{,}470{,}613{,}321}
<\lambda_3<
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670}
```

have determinant one. Directed intervals certify

```math
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670}-\lambda_3
>2.2172437758088024\times10^{-21}
```

and, for their mediant,

```math
0<
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991}-\lambda_3
<1.1033606933208350\times10^{-22}.
```

Any rational strictly between Farey neighbors has denominator at least the
sum of their denominators. Since $N/K$ is an upper rational satisfying
AOP-R29.1, its denominator is at least
$65{,}470{,}613{,}321+6{,}586{,}818{,}670$, proving AOP-R29.2. $\square$

**Compute Support.** The outward-rounded comparisons and exact determinant
are reproduced by `tools/verify_aop_dir04.py` and
`tests/test_verify_aop_dir04.py`.

## AOP-R30. Exact Optimizer Quota Matching

**Status: Proved for the `AOP-R25` optimizer profile.**

Retain $a=2z-u$, $b=u-z$, and
$\tau_{\mathrm{tr}}=N_{\mathsf{AB}}=N_{\mathsf{BA}}$. The four optimizer
cylinders split into the disjoint broad progressions

```math
\mathcal P_{\mathsf A}:=1+24\mathbb Z,
\qquad
\mathcal P_{\mathsf B}:=43+48\mathbb Z,
\tag{AOP-R30.1}
```

with narrow subprogressions

```math
49+72\mathbb Z\subset\mathcal P_{\mathsf A},
\qquad
139+144\mathbb Z\subset\mathcal P_{\mathsf B}.
\tag{AOP-R30.2}
```

For every $x_\star>0$, the optimizer matching problem is exactly the pair of
independent quotas

```math
\boxed{
\begin{aligned}
&\text{choose }a\text{ distinct points of }\mathcal P_{\mathsf A}
\text{ at least }x_\star,
\text{ including at least }\tau_{\mathrm{tr}}
\text{ narrow points};\\
&\text{choose }b\text{ distinct points of }\mathcal P_{\mathsf B}
\text{ at least }x_\star,
\text{ including at least }b-\tau_{\mathrm{tr}}
\text{ narrow points}.
\end{aligned}}
\tag{AOP-R30.3}
```

Every selected $\mathcal P_{\mathsf A}$ point has weight $1/3$ and every
selected $\mathcal P_{\mathsf B}$ point has weight $5/9$. Each quota optimum
is obtained by taking the required number of first broad points at least
$x_\star$ and, if its narrow quota fails, successively inserting the least
missing narrow point and deleting the largest selected broad-only point.

**Proof.** `AOP-R25.4`--`AOP-R25.5` give the progressions, weights, and
multiplicities. The containments follow by direct reduction modulo $24$ and
$48$, while the broad progressions are disjoint modulo $24$. Hence the two
weight classes do not compete for integers. Within either class the objective
strictly decreases with the selected integer, so the stated exchange is
optimal and terminates exactly when the quota holds. $\square$

## AOP-R31. Optimizer Block Recurrence And Transition Floor

**Status: Proved for positive integral cyclic $\mathsf A/\mathsf B$
optimizer words with $0<z<u$; eventual exclusion imports the verified
two-logarithm bound.**

Write a cyclic optimizer word with $\tau:=\tau_{\mathrm{tr}}\ge1$ as

```math
\mathsf B^{b_0}\mathsf A^{a_0}\cdots
\mathsf B^{b_{\tau-1}}\mathsf A^{a_{\tau-1}},
\qquad
\sum_i a_i=a,
\qquad
\sum_i b_i=b,
```

and let $x_i^{\mathrm{blk}}$ be the state at the beginning of its $i$th
$\mathsf B$-block, rooted so that $x_0^{\mathrm{blk}}=x_{\min}$. Put

```math
\alpha_{\mathrm{blk}}:=\log_8 9>1,
\qquad
S_\tau^{\mathrm{blk}}
:=\sum_{i=0}^{\tau-1}\alpha_{\mathrm{blk}}^i
=\frac{\alpha_{\mathrm{blk}}^\tau-1}{\alpha_{\mathrm{blk}}-1}.
\tag{AOP-R31.1}
```

Whole-block integrality and recurrence imply

```math
\boxed{
a\le S_\tau^{\mathrm{blk}}\log_3(x_{\min}+5),
\qquad
b\le S_\tau^{\mathrm{blk}}\log_8(x_{\min}+5),}
\tag{AOP-R31.2}
```

and therefore

```math
\boxed{
x_{\min}+5
\ge
\max\left\{
3^{a/S_\tau^{\mathrm{blk}}},
8^{b/S_\tau^{\mathrm{blk}}}
\right\}.}
\tag{AOP-R31.3}
```

The exact excursion product also gives

```math
\boxed{
x_{\min}
\le U_{n,u}^{\mathrm{prod}}
:=\frac{z+2u}{9\varepsilon_{n,u}\log2}.}
\tag{AOP-R31.4}
```

Hence

```math
\boxed{
S_\tau^{\mathrm{blk}}
\ge
\frac{\max\{a\log3,b\log8\}}
{\log(U_{n,u}^{\mathrm{prod}}+5)},}
\tag{AOP-R31.5}
```

and

```math
\boxed{
\tau\ge
\left\lceil
\frac{
\log\left(
1+(\alpha_{\mathrm{blk}}-1)
\dfrac{\max\{a\log3,b\log8\}}
{\log(U_{n,u}^{\mathrm{prod}}+5)}
\right)
}{\log\alpha_{\mathrm{blk}}}
\right\rceil.}
\tag{AOP-R31.6}
```

**Bound Result.** For every fixed $\tau$, all sufficiently large positive
integral cyclic optimizer words with $\tau$ transition blocks are excluded.
Uniformly over surviving words,

```math
\boxed{
\tau
\ge
\frac{
\log u-2\log\log u-O(1)
}{\log(\log_8 9)}
=\Omega(\log u).}
\tag{AOP-R31.7}
```

**Proof.** The block laws in `AOP-R23` give

```math
8^{b_i}\mid x_i^{\mathrm{blk}}+5,
\qquad
3^{a_i}\mid x_{i+1}^{\mathrm{blk}}-1.
```

Thus $b_i\le\log_8(x_i^{\mathrm{blk}}+5)$. The intervening
$\mathsf A$-block contracts positive states, so

```math
x_{i+1}^{\mathrm{blk}}+5
\le
(x_i^{\mathrm{blk}}+5)^{\alpha_{\mathrm{blk}}}.
```

Iteration from the least block state and cyclic reindexing of the
$\mathsf A$ endpoints yield AOP-R31.2; exponentiation gives AOP-R31.3.
From the exact optimizer excursion product,

```math
\varepsilon_{n,u}\log2
\le
\frac{a/3+5b/9}{x_{\min}}
=\frac{z+2u}{9x_{\min}},
```

which proves AOP-R31.4. Combining the two bounds and inverting the geometric
sum proves AOP-R31.5--AOP-R31.6.

Since $a+b=z>(\lambda_3-1)u$,
$\max\{a\log3,b\log8\}\gg u$. The imported Laurent bound gives
$\varepsilon_{n,u}\log2\ge\exp[-O((\log u)^2)]$ for $n<2u$, so
$\log(U_{n,u}^{\mathrm{prod}}+5)=O((\log u)^2)$. AOP-R31.5 and
$S_\tau^{\mathrm{blk}}\asymp\alpha_{\mathrm{blk}}^\tau$ prove
AOP-R31.7 and the fixed-$\tau$ exclusion. $\square$

## AOP-R32. Critical Optimizer Matching And First-Return Scale

**Status: Proved for the independent matching relaxation on closest positive
optimizer rows; the first-return comparison additionally assumes a full
coefficient first return.**

Let closest positive rows satisfy $u\to\infty$,
$\varepsilon_{n,u}\to0$, and let

```math
x_\star=\vartheta\frac{u}{\varepsilon_{n,u}},
\qquad \vartheta>0.
\tag{AOP-R32.1}
```

Uniformly over all optimizer transition counts,

```math
\boxed{
\frac{\operatorname{MatchCap}_{x_\star}(\mathcal S)}
{\varepsilon_{n,u}}
=
\frac{2+z/u}{9\vartheta}
+O(\varepsilon_{n,u}).}
\tag{AOP-R32.2}
```

Put

```math
\vartheta_{\mathrm{pair}}
:=\frac{\lambda_3+1}{9\log2}
=0.4143680645193717\ldots.
\tag{AOP-R32.3}
```

Then, for all sufficiently large rows,

```math
\boxed{
\begin{aligned}
\vartheta<\vartheta_{\mathrm{pair}}
&\Longrightarrow
\operatorname{MatchCap}_{x_\star}(\mathcal S)
>\log\Lambda_{n,u};\\
\vartheta>\vartheta_{\mathrm{pair}}
&\Longrightarrow
\operatorname{MatchCap}_{x_\star}(\mathcal S)
<\log\Lambda_{n,u}.
\end{aligned}}
\tag{AOP-R32.4}
```

Thus the independent pair-cylinder gate survives below the threshold and
excludes above it; equality is unresolved at this order.

For a full coefficient first return, $N=n$, $K=u$, and $e=0$, so AOP-R28.6
becomes

```math
\Delta_u^{\mathrm{mech}}(w)
+(2^{\varepsilon_{n,u}}-1)x_{\min}
=\mathcal M_u.
\tag{AOP-R32.5}
```

**Bound Result.** Along closest positive full-first-return rows with
$\varepsilon_{n,u}\to0$,

```math
\boxed{
\limsup
\frac{\varepsilon_{n,u}x_{\min}}u
\le
\vartheta_{\mathrm{ret}}
:=\frac1{6(\log2)^2}
=0.3468948301676013\ldots
<\vartheta_{\mathrm{pair}}.}
\tag{AOP-R32.6}
```

**Proof.** The collision-free optimizer envelope is

```math
a\log\left(1+\frac1{3x_\star}\right)
+b\log\left(1+\frac5{9x_\star}\right)
=\frac{z+2u}{9x_\star}+O\left(\frac{u}{x_\star^2}\right).
```

It is an upper bound for matching. `AOP-R26.2`, with $M\le144$, is a lower
bound differing by $O(\varepsilon_{n,u}^2)$. Divide by
$\varepsilon_{n,u}$, use $z/u\to\lambda_3-1$, and compare with
$\log\Lambda_{n,u}=\varepsilon_{n,u}\log2$ to prove
AOP-R32.2--AOP-R32.4.

For a full first return, nonnegativity of
$\Delta_u^{\mathrm{mech}}(w)$ in AOP-R32.5 gives
$x_{\min}\le\mathcal M_u/(2^{\varepsilon_{n,u}}-1)$. Now use
`AOP-R21.6`, $\mathcal M_u/u\to1/(6\log2)$, and
$(2^\varepsilon-1)/\varepsilon\to\log2$ to prove AOP-R32.6. $\square$

**Discussion.** AOP-R32 concerns the independent optimizer matching
relaxation. It does not exclude a full first return or control nearby
nonoptimizer profiles.

## AOP-R33. Maximal-Run-Face Optimizer Restoration

**Status: Proved on the maximal-run face
$b_1^{\mathrm{tail}}=z$ with $b=u-z\ge2$; no claim is made for
$b_1^{\mathrm{tail}}<z$.**

For $X>0$ and $k\ge1$, put

```math
f_X(k)
:=\log\left(1+\frac{1-(2/3)^k}{X}\right).
\tag{AOP-R33.1}
```

On $b_1^{\mathrm{tail}}=z$, a profile is a partition
$K_1+\cdots+K_z=u$ with $K_i\ge1$. Its collision-free raw envelope is

```math
E_X(K_1,\ldots,K_z):=\sum_{i=1}^z f_X(K_i).
\tag{AOP-R33.2}
```

The unique maximizing partition has $a=2z-u$ parts equal to $1$ and
$b=u-z$ parts equal to $2$, equivalently
$B^\star=(z,u-z,0,\ldots)$. Define

```math
\delta_X
:=2f_X(2)-f_X(1)-f_X(3)
=\log
\frac{(X+5/9)^2}{(X+1/3)(X+19/27)}.
\tag{AOP-R33.3}
```

**Bound Result.** The exact raw-envelope runner-up gap on this face is

```math
\boxed{
E_X(B^\star)
-\max_{\substack{B\ne B^\star\\b_1^{\mathrm{tail}}=z}}E_X(B)
=\delta_X>0.}
\tag{AOP-R33.4}
```

Consequently, for every declared matching threshold $x_\star>0$,

```math
\boxed{
\delta_{x_\star}>\frac{144z^2}{x_\star^2}
\Longrightarrow
\min_{\mathcal S:\,B(\mathcal S)=B^\star}
\operatorname{MatchCap}_{x_\star}(\mathcal S)
>
\max_{\substack{\mathcal S:\,B(\mathcal S)\ne B^\star\\
b_1^{\mathrm{tail}}(\mathcal S)=z}}
\operatorname{MatchCap}_{x_\star}(\mathcal S).}
\tag{AOP-R33.5}
```

Thus independent matching cannot move the maximizing profile outside
$B^\star$ within the maximal-run face under the displayed condition.

**Proof.** Put
$y_k:=1+[1-(2/3)^k]/X$. Direct expansion gives

```math
y_k^2-y_{k-1}y_{k+1}
=\left(1+\frac1X\right)\frac1X
\left(\frac23\right)^{k-1}
\left(1-\frac23\right)^2
>0.
```

Hence $f_X(k)=\log y_k$ is strictly discretely concave. Balancing two
partition parts that differ by at least two strictly increases AOP-R33.2, so
the unique maximum has parts differing by at most one and is $B^\star$.

Every nonbalanced partition is obtained from the balanced partition by a
sequence of reverse balancing moves. Because $b\ge2$, the first such move is
necessarily $(2,2)\mapsto(1,3)$ and loses exactly $\delta_X$; every further
reverse move has strictly positive loss. This proves AOP-R33.4, with equality
for the one-move runner-up.

Every optimizer skeleton has $z$ states and adjacent moduli at most $144$.
`AOP-R26.2` therefore gives matching value at least
$E_{x_\star}(B^\star)-144z^2/x_\star^2$. Every nonoptimizer matching value is
at most its collision-free envelope, which by AOP-R33.4 is at most
$E_{x_\star}(B^\star)-\delta_{x_\star}$. The strict displayed hypothesis
proves AOP-R33.5. $\square$

**Discussion.** This result uses only the maximal-run face. The separate
cross-face comparison in `AOP-R34` supplies the global extension.

## AOP-R34. Global Raw-Profile Runner-Up And Optimizer Restoration

**Status: Proved over all admissible run-tail profiles in the common result
context with $0<z<u$ and $b=u-z\ge2$.**

Put

```math
a:=2z-u\ge1,
\qquad
b:=u-z\ge2.
\tag{AOP-R34.1}
```

Let $B$ range over all run-tail profiles with

```math
\sum_{k\ge1}b_k^{\mathrm{tail}}=u,
\qquad
1\le r:=b_1^{\mathrm{tail}}\le z.
\tag{AOP-R34.2}
```

Equivalently, at fixed $r$, write the $r$ positive odd-run lengths as
$K_1+\cdots+K_r=u$ and extend `AOP-R33.2` by

```math
E_X(B):=\sum_{i=1}^r f_X(K_i),
\qquad X>0.
\tag{AOP-R34.3}
```

Define the one-rank merge gap

```math
\gamma_X
:=2f_X(1)-f_X(2)
=\log\frac{(X+1/3)^2}{X(X+5/9)}.
\tag{AOP-R34.4}
```

**Bound Result.** The exact best cross-face gap is

```math
\boxed{
E_X(B^\star)
-\max_{B:\,b_1^{\mathrm{tail}}<z}E_X(B)
=
\begin{cases}
\gamma_X, & a\ge2,\\
\delta_X+\gamma_X, & a=1,
\end{cases}}
\tag{AOP-R34.5}
```

and, uniformly for every $X>0$,

```math
\boxed{\gamma_X>\frac32\delta_X>\delta_X>0.}
\tag{AOP-R34.6}
```

Consequently, the exact raw-envelope runner-up gap over the full admissible
profile domain is still

```math
\boxed{
E_X(B^\star)
-\max_{\substack{B\ne B^\star\\b_1^{\mathrm{tail}}\le z}}E_X(B)
=\delta_X.}
\tag{AOP-R34.7}
```

The unique runner-up profile lies on $b_1^{\mathrm{tail}}=z$ and is obtained
from $B^\star$ by $(2,2)\mapsto(1,3)$.

**Bound Result.** For every declared matching threshold $x_\star>0$,

```math
\boxed{
\delta_{x_\star}>\frac{144z^2}{x_\star^2}
\Longrightarrow
\min_{\mathcal S:\,B(\mathcal S)=B^\star}
\operatorname{MatchCap}_{x_\star}(\mathcal S)
>
\max_{\mathcal S:\,B(\mathcal S)\ne B^\star}
\operatorname{MatchCap}_{x_\star}(\mathcal S).}
\tag{AOP-R34.8}
```

Thus the `AOP-R33` optimizer-restoration criterion holds globally over all
admissible run-tail profiles under the displayed hypotheses.

**Proof.** `AOP-R33` proves that $f_X$ is strictly discretely concave. It is
also strictly increasing. If

```math
d_k:=f_X(k)-f_X(k-1),
\qquad f_X(0):=0,
```

then $d_1>d_2>\cdots>0$. Splitting any partition part $k\ge2$ into
$1+(k-1)$ changes its envelope by

```math
f_X(1)+f_X(k-1)-f_X(k)=d_1-d_k>0.
\tag{AOP-R34.9}
```

Hence the optimal fixed-rank envelope is strictly increasing with the rank.
Strict discrete concavity also makes its fixed-rank maximizer the unique
balanced partition. Therefore the largest envelope with
$b_1^{\mathrm{tail}}<z$ occurs at rank $z-1$.

If $a\ge2$, the balanced rank-$(z-1)$ partition has $a-2$ parts equal to
$1$ and $b+1$ parts equal to $2$. Relative to $B^\star$, it applies
$(1,1)\mapsto2$ and loses exactly $\gamma_X$. If $a=1$, the balanced
rank-$(z-1)$ partition has $z-2$ parts equal to $2$ and one part equal to
$3$. Its gap is

```math
f_X(1)+f_X(2)-f_X(3)=\delta_X+\gamma_X.
\tag{AOP-R34.10}
```

This proves AOP-R34.5.

For the gap comparison, put $t:=1/(27X)>0$. Then

```math
f_X(1)=\log(1+9t),
\quad
f_X(2)=\log(1+15t),
\quad
f_X(3)=\log(1+19t).
```

The continuous extension of

```math
H(t):=2\gamma_X-3\delta_X
=7\log(1+9t)-8\log(1+15t)+3\log(1+19t)
```

satisfies $H(0)=0$, while

```math
H'(t)
=\frac{150t+5130t^2}
{(1+9t)(1+15t)(1+19t)}
>0.
\tag{AOP-R34.11}
```

Thus $2\gamma_X>3\delta_X$. Positivity of $\delta_X$ is `AOP-R33.4`,
proving AOP-R34.6. The same-face runner-up is therefore strictly closer than
every cross-face profile, which proves AOP-R34.7.

Finally, every optimizer skeleton has $z$ states and adjacent moduli at most
$144$, so `AOP-R26.2` gives matching value at least
$E_{x_\star}(B^\star)-144z^2/x_\star^2$. Every nonoptimizer matching value
is at most its collision-free envelope, which by AOP-R34.7 is at most
$E_{x_\star}(B^\star)-\delta_{x_\star}$. The strict hypothesis in
AOP-R34.8 completes the proof. $\square$

**Compute Support.** The finite Gate-B panel in
[`prompts/AOP-D04-cascade-return.md`](../prompts/AOP-D04-cascade-return.md)
motivated the $z-1$ reduction. The symbolic polynomial identities and exact
small boundary cases are reproduced by `tools/verify_aop_dir04.py` and
`tests/test_verify_aop_dir04.py`; the proof itself is analytic and does not
depend on the finite panel.

## AOP-R35. Exact Optimizer Windows And Full-Return Root Incompatibility

**Status: Proved for every optimizer $\mathsf A/\mathsf B$ word. The root
incompatibility additionally assumes a full coefficient first return and the
common nontrivial-cycle context; it is not a uniform exclusion of that
language.**

For $k\in\{1,2\}$ put

```math
F_k(x):=\frac{3^kx+3^k-2^k}{2^{k+1}},
\qquad
\mathsf A=F_1,
\qquad
\mathsf B=F_2.
\tag{AOP-R35.1}
```

Let $w=(k_0,\ldots,k_{R-1})\in\{1,2\}^R$. Define pairs
$(q_j,m_j)$ backwards by

```math
(q_R,m_R):=(1,2),
```

```math
\boxed{
\begin{aligned}
m_j&:=2^{k_j+1}m_{j+1},\\
q_j&\equiv
3^{-k_j}
\left(2^{k_j+1}q_{j+1}-3^{k_j}+2^{k_j}\right)
\pmod{m_j},
\qquad 0\le q_j<m_j.
\end{aligned}}
\tag{AOP-R35.2}
```

Then $x$ realizes exactly the declared $R$ excursions and ends at an odd
local-minimum state if and only if

```math
\boxed{x\equiv q_0\pmod{m_0},
\qquad
m_0=2^{1+\sum_{j=0}^{R-1}(k_j+1)}.}
\tag{AOP-R35.3}
```

If the preceding odd-run length is $h\in\{1,2\}$, impose also

```math
x\equiv-2^{-1}\pmod{3^h}.
```

CRT gives a unique exact window cylinder

```math
\boxed{
x\equiv r_{h,w}\pmod{M_{h,w}},
\qquad
M_{h,w}
=3^h2^{1+\sum_{j=0}^{R-1}(k_j+1)}
\le18\cdot8^R.}
\tag{AOP-R35.4}
```

For example,

```math
\boxed{
r_{1,(2,1)}=43\pmod{192},
\qquad
r_{1,(2,2)}=379\pmod{384}.}
\tag{AOP-R35.5}
```

If $N_{h,k_0,\ldots,k_{R-1}}$ denotes the cyclic count of each
$(R+1)$-gram, then the multiset of exact radius-$R$ cylinders and weights
$c(k_0)=1-(2/3)^{k_0}$ is determined by these counts. Thus independent
radius-$R$ matching factors through the finite de Bruijn flow

```math
\boxed{\left(N_{h,k_0,\ldots,k_{R-1}}\right)_{h,k_j\in\{1,2\}}.}
\tag{AOP-R35.6}
```

Now condition on a full coefficient first return with optimizer content

```math
a:=2z-u,
\qquad
b:=u-z,
\qquad
a+b=z.
```

For a prefix $w=(k_0,\ldots,k_{R-1})$, put

```math
K_j(w):=\sum_{i=0}^{j-1}k_i,
\qquad
L_j(w):=\sum_{i=0}^{j-1}(k_i+1).
\tag{AOP-R35.7}
```

Every proper root prefix belongs to the relaxed language

```math
\boxed{
\begin{aligned}
\mathcal P_R(a,b):=\{w\in\{1,2\}^R:\;&k_0=2,\\
\#\{i:k_i=1\}\le a,\\
\#\{i:k_i=2\}\le b,\\
&2^{L_j(w)}<3^{K_j(w)}\quad(1\le j\le R)\}.
\end{aligned}}
\tag{AOP-R35.8}
```

The excursion preceding $x_{\min}$ is forced to be $\mathsf A$. Hence every
such root obeys

```math
\boxed{x_{\min}\equiv43\pmod{48}.}
\tag{AOP-R35.9}
```

Define the full-return upper bound

```math
U_{n,u}^{\mathrm{ret}}
:=\frac{319u+344}{1215(2^{\varepsilon_{n,u}}-1)}.
\tag{AOP-R35.10}
```

**Bound Result.** For every $1\le R<z$,

```math
\boxed{
\left(
\forall w\in\mathcal P_R(a,b),\quad
\left(r_{1,w}+M_{1,w}\mathbb Z\right)
\cap[2^{71},U_{n,u}^{\mathrm{ret}}]=\varnothing
\right)
\Longrightarrow
\text{no optimizer full coefficient first return on }(n,u).}
\tag{AOP-R35.11}
```

This implication uses only a proper root window of $R$ excursions and is not
equivalent to the full closure identity `AOP-R20`.

**Bound Result.** On the closest positive rows of `AOP-R32`, fix
$0<\vartheta<\vartheta_{\mathrm{pair}}$ and
$x_\star=\vartheta u/\varepsilon_{n,u}$. If an independent exact-window
matching gate can exclude the optimizer branch at that scale for every
sufficiently large row, its radii satisfy

```math
\boxed{
R\ge
\log_8\frac1{\varepsilon_{n,u}}-O_{\vartheta}(1).
}
\tag{AOP-R35.12}
```

Along upper convergents this gives

```math
\boxed{R\ge\frac13\log_2u-O_{\vartheta}(1)=\Omega(\log u).}
\tag{AOP-R35.13}
```

The fixed-linear-threshold version is independently `AOP-R19.7`--`AOP-R19.9`.
Every actual optimizer survivor also has the transition floor
$\tau_{\mathrm{tr}}=\Omega(\log u)$ from `AOP-R31.7`. The verified Laurent
bound gives

```math
\log\frac1{\varepsilon_{n,u}}=O((\log u)^2)=o(z),
\tag{AOP-R35.14}
```

so the exact root criterion can be applied on the required growing scale
while remaining strictly shorter than the full recurrence.

**Proof.** If the downstream local minimum occupies $q_{j+1}\pmod{m_{j+1}}$,
then $F_{k_j}(x)\equiv q_{j+1}\pmod{m_{j+1}}$ is equivalent to AOP-R35.2.
Backward induction proves AOP-R35.3. The incoming odd run gives
$2x+1\equiv0\pmod{3^h}$; coprimality supplies AOP-R35.4, and substitution
gives AOP-R35.5. The cylinder and its local weight depend only on the
declared $(R+1)$-gram, proving AOP-R35.6.

At a full coefficient first return, every proper physical prefix has
nonpositive coefficient discrepancy. At excursion boundaries this is
$L_j-K_j\lambda_3<0$, equivalently the strict integer comparison in
AOP-R35.8. An initial $\mathsf A$ would instead give
$2-\lambda_3>0$, so $k_0=2$. If the excursion before $x_{\min}$ were
$\mathsf B$, then
$x_{\min}=\mathsf B(y)>y\ge x_{\min}$, impossible. It is therefore
$\mathsf A$, and the incoming-$\mathsf A$/current-$\mathsf B$ CRT class is
$43\pmod{48}$.

Equation `AOP-R32.5`, nonnegativity of the mechanical defect, and
`AOP-R21.6` give $x_{\min}\le U_{n,u}^{\mathrm{ret}}$; AOP-S2 gives the lower
endpoint. Every full-return root prefix therefore occupies one of the exact
progressions tested in AOP-R35.11, proving the incompatibility.

For the scale statement, AOP-R32 gives a positive first-order surplus over
the demand when $\vartheta<\vartheta_{\mathrm{pair}}$. By `AOP-R26.5` and
AOP-R35.4, replacing pair cylinders by independent radius-$R$ cylinders
costs at most $O(8^R\varepsilon_{n,u}^2)$. If
$8^R\varepsilon_{n,u}=o(1)$, this is $o(\varepsilon_{n,u})$ and the positive
first-order surplus survives. Avoiding that certified survivor requires
$8^R\gg1/\varepsilon_{n,u}$, which proves AOP-R35.12. The convergent estimate,
`AOP-R31.7`, and the Laurent bound prove AOP-R35.13--AOP-R35.14. $\square$

**Compute Support.** Exact breadth enumeration of AOP-R35.11 excludes the
first six tested positive record rows at or beyond the verified-basin
frontier, at radii $34,36,38,38,38,38$. The exact domains, counters, and
non-extrapolation boundary are in
[`prompts/AOP-D04-root-window-return.md`](../prompts/AOP-D04-root-window-return.md)
and `working_data/actual-orbit-packing/d04-root-window-summary.md`. The proof
does not depend on these finite exclusions.

**Discussion.** AOP-R35 supplies the growing, ordered, sub-recurrence
incompatibility sought in `AOP-04/D4`. It does not prove that the interval
test is empty on every later record row, nor does a surviving prefix certify
an orbit or recurrence closure.

## AOP-R36. Optimizer-Restoration Bootstrap And Critical-Window Barrier

**Status: Proved for the independent matching relaxation. The row condition
assumes that `AOP-R34.8` is applied at the integral actual minimum of a full
coefficient first return.**

For $X>0$, the global runner-up gap of `AOP-R34` satisfies

```math
\boxed{
0<\delta_X
<\frac{2}{27X}+\frac{2}{27X^2}
=\frac{2(X+1)}{27X^2}.}
\tag{AOP-R36.1}
```

**Bound Result.** The restoration hypothesis
$\delta_X>144z^2/X^2$ therefore requires

```math
\boxed{X+1>1944z^2,}
\tag{AOP-R36.2}
```

and requires $X\ge1944z^2$ when $X$ is integral. If $X=x_{\min}$ on a full
coefficient first return, `AOP-R35.10` gives the necessary row condition

```math
\boxed{
2^{\varepsilon_{n,u}}-1
<\frac{319u+344}{1215(1944z^2-1)}.}
\tag{AOP-R36.3}
```

Along closest rows, where $z/u=\beta_3+o(1)$ and
$\beta_3:=\lambda_3-1$,

```math
\boxed{
u\varepsilon_{n,u}
<\frac{319}
{1215\cdot1944\,\beta_3^2\log2}+o(1)
=0.0005694251315726\ldots+o(1).}
\tag{AOP-R36.4}
```

Now put

```math
A:=\frac{\lambda_3+1}{9},
\qquad
X=\theta\frac{u}{\varepsilon_{n,u}},
\qquad
M\varepsilon_{n,u}\longrightarrow\mu.
```

For optimizer skeletons whose independent cylinders have modulus at most
$M$, `AOP-R26` gives

```math
\boxed{
\frac{\operatorname{MatchCap}_X(\mathcal S)}
{\varepsilon_{n,u}}
\ge
\frac A\theta-\frac{\mu\beta_3^2}{\theta^2}+o(1).}
\tag{AOP-R36.5}
```

**Bound Result.** This lower bound certifies first-order survival for some
$\theta>0$ exactly when

```math
\boxed{
\mu<\mu_{\mathrm{crit}}
:=\frac{(\lambda_3+1)^2}
{324\,\beta_3^2\log2}
=0.08695247949914\ldots.}
\tag{AOP-R36.6}
```

For such $\mu$, its certified interval is

```math
\theta_-(\mu)<\theta<\theta_+(\mu),
\qquad
\theta_\pm(\mu)
:=\frac{A\pm\sqrt{A^2-4\mu\beta_3^2\log2}}{2\log2}.
\tag{AOP-R36.7}
```

For the $h=1$ full-return windows, $M\le6\cdot8^R$. Thus a uniform use of
AOP-R36.5 at $8^R\sim\kappa/\varepsilon_{n,u}$ remains first-order useful
under the sufficient restriction

```math
\boxed{
\kappa<\frac{\mu_{\mathrm{crit}}}{6}
=0.01449207991652\ldots.}
\tag{AOP-R36.8}
```

At $R=\lceil\log_8(1/\varepsilon_{n,u})\rceil$, the uniform modulus bound
instead has $6\le M\varepsilon_{n,u}<48$, so `AOP-R26.2` no longer supplies
a positive first-order survival certificate.

**Bound Result.** More generally, if
$M\varepsilon_{n,u}\to\mu>0$ under the same critical scaling, then

```math
\boxed{
\frac{\delta_X}{Mz^2/X^2}
\sim\frac{2\theta}{27\mu\beta_3^2u}
\longrightarrow0.}
\tag{AOP-R36.9}
```

Hence the raw-gap versus absolute matching-loss condition
$\delta_X>Mz^2/X^2$ is eventually impossible at a genuinely growing
$M\asymp1/\varepsilon_{n,u}$ window.

**Proof.** Put $t=1/(27X)$. Then

```math
\exp(\delta_X)
=\frac{(1+15t)^2}{(1+9t)(1+19t)}
=1+\frac{2t+54t^2}{(1+9t)(1+19t)}.
```

The inequalities $\log(1+s)<s$ and the denominator bound prove AOP-R36.1.
Comparison with `AOP-R34.8` proves AOP-R36.2. Combining its strict real
form $X>1944z^2-1$ with `AOP-R35.10` proves AOP-R36.3; using
$2^\varepsilon-1>\varepsilon\log2$ and $z/u\to\beta_3$ proves AOP-R36.4.

The optimizer envelope is
$A\varepsilon_{n,u}/\theta+o(\varepsilon_{n,u})$; substitution in
`AOP-R26.2` proves AOP-R36.5. Comparison with
$\log\Lambda_{n,u}=\varepsilon_{n,u}\log2$ gives a quadratic in $\theta$.
Its positive discriminant is precisely AOP-R36.6, and its roots are
AOP-R36.7. The full-return modulus bound proves AOP-R36.8 and the stated
integer-radius loss of resolution. Finally,
$\delta_X\sim2/(27X)$ and the displayed critical scaling prove
AOP-R36.9. $\square$

**Discussion.** Maximization of the independent matching relaxation does not
condition the actual orbit profile. Under the restoration hypothesis, an
actual skeleton $\mathcal S$ and a maximizing optimizer skeleton
$\mathcal S^\star$ give only

```math
\log\Lambda_{n,u}
\le\operatorname{MatchCap}_X(\mathcal S)
\le\operatorname{MatchCap}_X(\mathcal S^\star).
```

The last term is a counterfactual feasible matching, not an actual
$B^\star$ root or recurrence. Therefore exclusion of the profile-specific
`AOP-R35` branch cannot by itself exclude a suboptimal-profile actual orbit.

## AOP-R37. Balanced Ballot-Prefix Persistence

**Status: Proved for the relaxed full-return prefix language of `AOP-R35`,
subject to the displayed optimizer-content quotas. It is a deterministic
cylinder survivor, not a completed orbit.**

In the coordinate $y=x+5$, the optimizer maps are

```math
\mathsf A_y(y)=\frac34y+\frac32,
\qquad
\mathsf B_y(y)=\frac98y.
\tag{AOP-R37.1}
```

Put

```math
\rho:=\frac{\log(4/3)}{\log(3/2)}
=0.709511291351454\ldots,
\qquad
q_j:=\lceil\rho j\rceil.
\tag{AOP-R37.2}
```

Let $w_R^{\mathrm{bal}}$ be the binary word whose first $j$ symbols contain
exactly $q_j$ copies of $\mathsf B$. It starts with $\mathsf B$, satisfies
the strict coefficient-ballot inequalities of `AOP-R35.8`, and every prefix
has homogeneous multiplier

```math
c_j=\left(\frac34\right)^j\left(\frac32\right)^{q_j}\ge1.
\tag{AOP-R37.3}
```

Consequently every iterated local minimum satisfies $y_j\ge y_0$, so the
prefix also respects root minimality. With predecessor $\mathsf A$, its
exact root-cylinder modulus is

```math
\boxed{
M_R^{\mathrm{bal}}
=6\cdot4^R2^{\lceil\rho R\rceil}.}
\tag{AOP-R37.4}
```

Define the integral return-interval size

```math
N_I:=\left\lfloor U_{n,u}^{\mathrm{ret}}\right\rfloor-2^{71}+1.
\tag{AOP-R37.5}
```

**Bound Result.** If

```math
\boxed{
N_I\ge M_R^{\mathrm{bal}},
\qquad
\lceil\rho R\rceil\le b,
\qquad
R-\lceil\rho R\rceil+1\le a,}
\tag{AOP-R37.6}
```

then the balanced root-valid cylinder intersects
$[2^{71},U_{n,u}^{\mathrm{ret}}]$. Therefore the all-miss antecedent in
`AOP-R35.11` fails at radius $R$.

Put $B_0:=4\cdot2^\rho=6.541000348743378\ldots$. Since

```math
6B_0^R\le M_R^{\mathrm{bal}}<12B_0^R,
\tag{AOP-R37.7}
```

**Bound Result.** every all-miss theorem on a family where the quotas in
AOP-R37.6 hold requires

```math
\boxed{
R\ge
\frac{\log(U_{n,u}^{\mathrm{ret}}-2^{71})}{\log B_0}-O(1).}
\tag{AOP-R37.8}
```

When $U_{n,u}^{\mathrm{ret}}\asymp u/\varepsilon_{n,u}$, this is

```math
\boxed{R=\Omega\!\left(\log\frac{u}{\varepsilon_{n,u}}\right).}
\tag{AOP-R37.9}
```

At $R=\log_8(1/\varepsilon_{n,u})+O(1)$,

```math
M_R^{\mathrm{bal}}
=O(\varepsilon_{n,u}^{-\alpha}),
\qquad
\alpha:=\frac{\log B_0}{\log8}
=0.903170430450485\ldots,
\tag{AOP-R37.10}
```

so $U_{n,u}^{\mathrm{ret}}/M_R^{\mathrm{bal}}\to\infty$ on every such
broad family. In particular that radius scale cannot make the optimizer
full-return interval test empty.

**Proof.** The choice of $\rho$ makes
$\log(3/4)+\rho\log(3/2)=0$. Since $\rho$ is irrational,
$q_j>\rho j$, proving both the strict coefficient ballot and AOP-R37.3.
The additive term in AOP-R37.1 is nonnegative, proving root minimality.
Substitution in `AOP-R35.4` proves AOP-R37.4. Every residue class modulo $M$
meets every interval containing at least $M$ consecutive integers, which
proves AOP-R37.6. Equations AOP-R37.7--AOP-R37.10 follow by taking logarithms;
the content quotas are automatic on the stated logarithmic scales because
$a,b=\Theta(u)$ and the Laurent import gives
$\log(1/\varepsilon_{n,u})=O((\log u)^2)$. $\square$

**Compute Support.** On the six rows of the exact root-window panel, the
first radii beyond this deterministic persistence bound are
$25,27,28,29,29,29$, while the ballot-pruned exclusions occur at
$34,36,38,38,38,38$. The exact convention audit is in
[`prompts/AOP-D04-fail-audit-return.md`](../prompts/AOP-D04-fail-audit-return.md).

## AOP-R38. Deep-Tail Mass And Mechanical-Defect Coupling

**Status: Proved for every admissible run-tail profile; the orbit-level
statements additionally assume a full coefficient first return.**

Set $f_X(0):=0$ and

```math
g_j:=f_X(j)-f_X(j-1),
\qquad
S(B):=\sum_{j\ge3}B_j.
\tag{AOP-R38.1}
```

Then $g_1>g_2>\cdots>0$ and
$E_X(B)=\sum_{j\ge1}B_jg_j$.

**Bound Result.** Every admissible profile satisfies

```math
\boxed{
E_X(B^\star)-E_X(B)\ge S(B)\delta_X.}
\tag{AOP-R38.2}
```

For every $0\le S\le\lfloor b/2\rfloor$, equality is attained by

```math
\boxed{B^{(S)}=(z,b-S,S,0,\ldots),}
\tag{AOP-R38.3}
```

whose exact run multiplicities are

```math
m_1=a+S,
\qquad
m_2=b-2S,
\qquad
m_3=S.
\tag{AOP-R38.4}
```

Thus, for an actual cycle with $x_{\min}\ge X$,

```math
\boxed{
S(B)\le
\frac{E_X(B^\star)-\log\Lambda_{n,u}}{\delta_X}.}
\tag{AOP-R38.5}
```

On a full coefficient first return, write the actual odd positions as
$i_j=m_j-d_j$, where $m_j=\lfloor(j-1)\lambda_3\rfloor$. Then

```math
\boxed{
S(B)\le\#\{j:d_j>0\}
<12\Delta_u^{\mathrm{mech}}(w).}
\tag{AOP-R38.6}
```

Combining this with `AOP-R32.5` gives the strict return-scale bound

```math
\boxed{
x_{\min}<
\frac{\mathcal M_u-S(B)/12}
{2^{\varepsilon_{n,u}}-1}.}
\tag{AOP-R38.7}
```

**Proof.** Since $\sum_jB_j=u=z+b$,

```math
(z-B_1)+(b-B_2)=S(B).
```

Writing $A_1:=z-B_1\ge0$ and using $g_j\le g_3$ for $j\ge3$ gives

```math
E_X(B^\star)-E_X(B)
\ge A_1(g_1-g_2)+S(B)(g_2-g_3)
\ge S(B)\delta_X.
```

The tail profile AOP-R38.3 is admissible exactly in the displayed band and
gives equality. The actual product bound then proves AOP-R38.5.

The mechanical zero-gap word has no adjacent zeros because
$2\lambda_3>3$. Every adjacent actual zero-gap pair therefore forces
$d_{j+2}>0$. Deep-tail mass counts these pairs, and the map $j\mapsto j+2$
is injective, proving the first inequality in AOP-R38.6. The second is
`AOP-R21.7`. Substitution in `AOP-R32.5` proves AOP-R38.7. $\square$

**Compute Support.** Exact enumeration verifies AOP-R38.2 and its corrected
equality band on all $18$ profiles at $(u,z,X)=(8,5,174)$ and all $49$
profiles at $(11,7,174)$; see
[`prompts/AOP-D04-fail-audit-return.md`](../prompts/AOP-D04-fail-audit-return.md).

## AOP-R39. Relative Matching Stability On Sharp Depth Faces

**Status: Proved for the independent adjacent-cylinder relaxation on the
exact profiles $B^{(S)}$ of `AOP-R38`, with
$1\le S\le\lfloor b/2\rfloor$. No actual root or recurrence is
transported.**

Define

```math
\operatorname{MatchCap}^{\max}_X(B)
:=\max_{\mathcal S:\,B(\mathcal S)=B}
\operatorname{MatchCap}_X(\mathcal S).
\tag{AOP-R39.1}
```

**Bound Result.** For every cyclic skeleton $\mathcal S$ with
$B(\mathcal S)=B^{(S)}$, there is an optimizer skeleton $\mathcal S^\star$
such that

```math
\boxed{
\operatorname{MatchCap}_X(\mathcal S^\star)
-\operatorname{MatchCap}_X(\mathcal S)
\ge
S\left(\delta_X-\frac{320z}{X^2}\right).}
\tag{AOP-R39.2}
```

Consequently,

```math
\boxed{
\operatorname{MatchCap}^{\max}_X(B^\star)
-\operatorname{MatchCap}^{\max}_X(B^{(S)})
\ge
S\left(\delta_X-\frac{320z}{X^2}\right).}
\tag{AOP-R39.3}
```

In particular,

```math
\boxed{
\delta_X>\frac{320z}{X^2}
\Longrightarrow
\operatorname{MatchCap}^{\max}_X(B^\star)
>\operatorname{MatchCap}^{\max}_X(B^{(S)}).}
\tag{AOP-R39.4}
```

As $X\to\infty$, this condition has the sufficient asymptotic form

```math
\boxed{X>(4320+o(1))z.}
\tag{AOP-R39.5}
```

**Proof.** Pair each of the $S$ length-three runs of $\mathcal S$ with a
selected length-one run and relabel both as length two. This produces an
optimizer skeleton and changes at most $4S$ incoming or outgoing adjacent
cylinder items. Retain an optimal assignment for every unchanged item.
Each replacement item has modulus at most $144$ and weight at most $5/9$;
greedy insertion assigns it an unused integer below $X+144z$. Since

```math
\log\left(1+\frac cX\right)
-\log\left(1+\frac c{X+H}\right)
\le\frac{cH}{X^2},
```

the transported assignment loses at most
$4S(5/9)(144z)/X^2=320Sz/X^2$ relative to the raw envelope change
$S\delta_X$. This proves AOP-R39.2. Maximizing first over the depth-$S$
skeletons proves AOP-R39.3--AOP-R39.4. Finally
$\delta_X\sim2/(27X)$ proves AOP-R39.5. $\square$

**Discussion.** This cancels common packing loss and removes the quadratic
$z^2$ scale on the sharp adversarial faces. It still does not turn an actual
$B^{(S)}$ orbit into an actual $B^\star$ orbit.

## AOP-R40. Proper-First-Hit Delay-Magnitude Cone

**Status: Proved for every coefficient-first-hit word in the `AOP-R21` and
`AOP-R28` context.**

Let $d_j$ be its nonnegative delay sequence and put
$D_{\max}:=\max_jd_j$. The strict temporal order gives

```math
d_{j+1}\le d_j+1.
\tag{AOP-R40.1}
```

**Bound Result.** Its exact mechanical defect satisfies

```math
\boxed{
\Delta_K^{\mathrm{mech}}(w)
>\frac{D_{\max}-1+2^{-D_{\max}}}{6},
\qquad
D_{\max}<6\Delta_K^{\mathrm{mech}}(w)+1.}
\tag{AOP-R40.2}
```

On a proper first-hit solution, `AOP-R28.6` therefore gives

```math
\boxed{
D_{\max}<
6\left[
\mathcal M_K
-(2^{\varepsilon_{N,K}}-1)x_{\min}
-2^{\varepsilon_{N,K}}\operatorname{Lift}_K(w)
\right]+1.}
\tag{AOP-R40.3}
```

**Proof.** Starting from $d_0=0$, AOP-R40.1 forces a path reaching
$D_{\max}$ to contain delays at least $1,2,\ldots,D_{\max}$. In the exact
defect formula `AOP-R21.7`, every corresponding coefficient satisfies
$q_j>1/6$. Hence

```math
\Delta_K^{\mathrm{mech}}(w)
>\frac16\sum_{r=1}^{D_{\max}}(1-2^{-r})
=\frac{D_{\max}-1+2^{-D_{\max}}}{6},
```

which proves AOP-R40.2. The exact first-hit budget proves AOP-R40.3.
$\square$

**Compute Support.** At the first denominator allowed by `AOP-R29`, the
directed rational budget still permits approximately
$5.906\times10^9$ defect units and hence delays of order
$3.544\times10^{10}$. This finite magnitude check is reproduced in
`tools/verify_aop_d04_fail_return.py`; it is supporting evidence only.

## AOP-R41. One-Even Ballot Cylinders And Pressure

**Status: Proved for coefficient-ballot prefixes on the maximal-run one-even
face $b_1^{\mathrm{tail}}=z$; no pointwise interval-survivor conclusion is
claimed.**

For $k\ge1$, one odd run of length $k$ followed by one even step induces the
local-minimum map

```math
\boxed{
F_k(x)
=\frac{3^k(x+1)-2^k}{2^{k+1}}
=\frac{3^k}{2^{k+1}}x
+\frac{3^k-2^k}{2^{k+1}},}
\tag{AOP-R41.1}
```

whose affine term is positive. For a prefix
$\mathbf k=(k_1,\ldots,k_R)\in\mathbb N^R$ with predecessor odd-run length
$h\ge1$, put

```math
e(k):=k+1-k\lambda_3=1-\beta_3k,
\qquad
s_j:=\sum_{i=1}^j e(k_i),
\qquad
\beta_3:=\lambda_3-1.
\tag{AOP-R41.2}
```

The exact root cylinder has modulus

```math
\boxed{
M_{h,\mathbf k}
=3^h2^{1+\sum_{i=1}^R(k_i+1)}.}
\tag{AOP-R41.3}
```

The coefficient-ballot condition and root order satisfy

```math
\boxed{
\left(\forall j\le R,\ s_j<0\right)
\Longrightarrow
\left(\forall j\le R,\ x_j>x_0\right).}
\tag{AOP-R41.4}
```

Thus coefficient ballot already implies the exact excursion-boundary
root-minimum condition on this face.

Let

```math
\mathcal C_R
:=\left\{\mathbf k\in\mathbb N^R:
s_j<0\text{ for }1\le j\le R\right\},
\qquad
Z_R(h):=\sum_{\mathbf k\in\mathcal C_R}M_{h,\mathbf k}^{-1}.
\tag{AOP-R41.5}
```

If $K_i$ are independent with $\Pr(K_i=k)=2^{-k}$ and

```math
p_R:=\Pr\left(
\sum_{i=1}^j(1-\beta_3K_i)<0
\text{ for }1\le j\le R\right),
```

then

```math
\boxed{Z_R(h)=\frac{p_R}{3^h2^{R+1}}.}
\tag{AOP-R41.6}
```

**Bound Result.** The limits $p_R\downarrow p_\infty$ and

```math
\boxed{
p_\infty\ge\frac{11}{216},
\qquad
\frac{11}{216\cdot3^h2^{R+1}}
\le Z_R(h)\le\frac1{3^h2^{R+1}}}
\tag{AOP-R41.7}
```

hold. Consequently,

```math
\boxed{\lim_{R\to\infty}Z_R(h)^{1/R}=\frac12.}
\tag{AOP-R41.8}
```

**Proof.** Formula AOP-R41.1 follows by iterating the odd map $k$ times and
then dividing once. The parity prefix fixes
$1+\sum_i(k_i+1)$ binary bits, while the predecessor fixes an independent
$3^h$ class, proving AOP-R41.3 by CRT. Through the first $j$ excursions the
homogeneous multiplier is $2^{-s_j}>1$. Every affine contribution in
AOP-R41.1 is positive, proving AOP-R41.4.

Substituting AOP-R41.3 into AOP-R41.5 gives AOP-R41.6. The increment has
negative mean

```math
\mathbb E(1-\beta_3K)=1-2\beta_3=3-2\lambda_3<0,
```

so strict negative survival has positive limiting probability. Quantitatively,
$2^{\sum_{i=1}^j(1-\beta_3K_i)}$ is a martingale because

```math
\mathbb E\left[2^{1-\beta_3K}\right]
=2\sum_{k\ge1}3^{-k}=1.
```

Conditioning on $K_1=3$ gives initial debt $1-3\beta_3<0$; the probability
of ever reaching nonnegative debt is at most
$2^{1-3\beta_3}=16/27$. Hence
$p_\infty\ge2^{-3}(1-16/27)=11/216$, proving AOP-R41.7 and
AOP-R41.8. $\square$

**Discussion.** The cylinders for distinct length-$R$ excursion words are
disjoint, but their total natural density does not control their residue
phases in a particular Archimedean interval.

## AOP-R42. Ballot-Prefix Completion And Defect-Efficient Rejoining

**Status: Proved for strict upper-record rows on the maximal-run one-even
face; this is a coefficient-language completion, not an orbit-recurrence
certificate.**

Put

```math
a:=2z-u,
\qquad
b:=u-z,
```

and let a ballot prefix in `AOP-R41` contain $R$ excursions and
$K:=\sum_{i=1}^Rk_i$ odd steps. Define

```math
q_2:=b+R-K,
\qquad
q_1:=a+K-2R.
\tag{AOP-R42.1}
```

Then

```math
\boxed{
q_1,q_2\ge0
\Longrightarrow
(k_1,\ldots,k_R,\underbrace{2,\ldots,2}_{q_2},
\underbrace{1,\ldots,1}_{q_1})
\text{ is a full coefficient-first-return word on }(n,u).}
\tag{AOP-R42.2}
```

In particular, if $R=o(u)$ and $K=O(R)$ while $a,b=\Theta(u)$, the content
conditions in AOP-R42.2 hold for all sufficiently large rows.

For defect-efficient completion define the mechanical backlog

```math
D:=\lfloor\beta_3K\rfloor-R\ge0.
\tag{AOP-R42.3}
```

If $K+3D<u$, append length-one excursions until $D=0$, then follow the
row's upper-mechanical word to its terminal coefficient crossing.

**Bound Result.** This produces a full coefficient-first-return completion
with

```math
\boxed{
\Delta_u^{\mathrm{mech}}
\le\frac K3+D
\le\left(\frac13+\beta_3\right)K.}
\tag{AOP-R42.4}
```

At $R=O(\log(u/\varepsilon_{n,u}))$ and $K=O(R)$, the corresponding return
ceiling satisfies

```math
\boxed{
\frac{U_{n,u}^{\mathrm{ret}}-U_{n,u,\Delta}^{\mathrm{ret}}}
{U_{n,u}^{\mathrm{ret}}}
=O\!\left(\frac Ru\right)=o(1).}
\tag{AOP-R42.5}
```

**Proof.** The appended counts obey
$R+q_1+q_2=z$ and $K+q_1+2q_2=u$. Length-two excursions decrease the
coefficient debt. Length-one excursions increase it by
$2-\lambda_3$, and the penultimate total is
$\varepsilon_{n,u}-(2-\lambda_3)<0$ on a strict upper-record row. Hence no
proper prefix crosses zero, proving AOP-R42.2.

Ballot at the prefix endpoint gives $R<\beta_3K$, hence AOP-R42.3. Under one
appended length-one excursion,

```math
D\longmapsto
D+\lfloor\beta_3(K+1)\rfloor-\lfloor\beta_3K\rfloor-1.
```

Because $1/2<\beta_3<2/3$, the mechanical increment word has no three
consecutive ones; $D$ therefore falls at least once every three appended
excursions and reaches zero within $3D$ steps. Each odd step contributes less
than $1/3$ to the exact defect in `AOP-R21.7`. The original prefix contributes
less than $K/3$, the catch-up contributes at most $D$, and the mechanically
aligned tail contributes zero. This proves AOP-R42.4. Since
$\mathcal M_u=\Theta(u)$ and the ceiling numerator loses only $O(R)$,
AOP-R42.5 follows. $\square$

## AOP-R43. Linear-Depth Dominance And The Length-Four Transition

**Status: Proved for the natural cylinder measure of `AOP-R41`; the result
does not assert a pointwise survivor in a prescribed return interval.**

For $\mathbf k\in\mathcal C_R$, define its prefix deep-tail mass

```math
S_R(\mathbf k):=\sum_{i=1}^R(k_i-2)_+.
\tag{AOP-R43.1}
```

For every $\eta>0$,

```math
\boxed{
\frac{
\displaystyle\sum_{\substack{\mathbf k\in\mathcal C_R\\
|S_R/R-1/2|<\eta}}M_{h,\mathbf k}^{-1}}
{Z_R(h)}
\longrightarrow1.}
\tag{AOP-R43.2}
```

Thus pressure-dominant ballot prefixes have $S_R\sim R/2$.

For the optimizer alphabet $k\in\{1,2\}$, put

```math
\rho:=\frac{2-\lambda_3}{\lambda_3-1},
\qquad
q_\star:=\frac{\exp(H(\rho))}{4\,2^\rho}
=0.279290888954511\ldots,
\tag{AOP-R43.3}
```

where $H(t):=-t\log t-(1-t)\log(1-t)$.

**Bound Result.** For every sequence $\eta_R\downarrow0$, if

```math
Z_R^{\mathrm{sh}}(h;\eta_R)
:=\sum_{\substack{\mathbf k\in\mathcal C_R\\S_R\le\eta_RR}}
M_{h,\mathbf k}^{-1},
```

then

```math
\boxed{
\limsup_{R\to\infty}
\left(Z_R^{\mathrm{sh}}(h;\eta_R)\right)^{1/R}
\le q_\star,
\qquad
\limsup_{R\to\infty}
\left(\frac{Z_R^{\mathrm{sh}}(h;\eta_R)}{Z_R(h)}\right)^{1/R}
\le2q_\star<1.}
\tag{AOP-R43.4}
```

Hence every fixed- or sublinear-depth hierarchy is exponentially negligible
inside the maximal-run one-even ballot language.

For $m\ge1$, let $Z_R^{(\le m)}(h)$ restrict `AOP-R41.5` to
$1\le k_i\le m$. The normalized length-four weights are

```math
\Pr_4(K=1,2,3,4)=\frac1{15}(8,4,2,1),
\qquad
\mathbb E_4K=\frac{26}{15}>\frac1{\beta_3},
\tag{AOP-R43.5}
```

whereas

```math
\mathbb E_3K=\frac{11}{7}<\frac1{\beta_3}.
\tag{AOP-R43.6}
```

**Bound Result.** Therefore $m=4$ is the smallest bounded alphabet with
negative coefficient-debt drift, and

```math
\boxed{
Z_R^{(\le4)}(h)
=\Theta_h\!\left(\left(\frac{15}{32}\right)^R\right).}
\tag{AOP-R43.7}
```

Its mean deep-tail mass is $4R/15$ before ballot conditioning.

**Proof.** Under the probability law in AOP-R41.6,
$\mathbb E[(K-2)_+]=1/2$. The strong law makes the unconditioned deviation
probability in AOP-R43.2 tend to zero, while AOP-R41.7 bounds the ballot-event
probability below by $11/216$; conditioning proves AOP-R43.2.

For shallow words, let $q$ count symbols at least two. Their cylinder weight
apart from the fixed $3^{-h}/2$ factor is
$4^{-R}2^{-q-S_R}$. Final ballot requires
$q+S_R>\rho R$. When $S_R=o(R)$, the choices of deep positions and their
excess composition contribute only $\exp(o(R))$, so the entropy maximum at
$q/R=\rho$ gives AOP-R43.3--AOP-R43.4.

For $k\le4$, the per-symbol cylinder weights sum to $15/32$ and normalize to
AOP-R43.5. The resulting debt walk has negative drift, hence a positive
strict-survival limit. For $k\le3$, the largest available normalized mean is
$11/7<1/\beta_3$, so $m=4$ is minimal. Multiplying the positive survival
limit by $(15/32)^R$ proves AOP-R43.7. $\square$

**Discussion.** The optimizer and $S_R=o(R)$ searches can still prove exact
finite subclass exclusions. Without a separate theorem forcing actual cycle
prefixes into those subclasses, they cannot represent the pressure-dominant
maximal-run language.

## AOP-R44. Common-State Slot Costs And Successor Compatibility

**Status: Proved.** The finite selection identities below also apply to
static candidate sets, without assuming they are cycles. Their application
to a hypothetical cycle retains the least-period hypothesis and one common
strict bound $0<x_t<B$. No uniform availability of a useful ceiling or
strict improvement over all prior constraints is asserted.

Fix $1\le k<u$. An exact incoming length-$k$ gap word fixes its endpoint
residue modulo $3^k$ by
[CBR-R20.5](../../central-bridge/results/CBR-zero-results.md#cbr-r20--bounded-genealogy-and-root-feedback-bands).
Merge equal residues into a set $\mathcal R$; let $n_r$ be their actual
occurrence counts, so $\sum_r n_r=u$. All notation in this result is local.
For each $r\in\mathcal R$, let $c_r$ be the least positive odd representative
of $r$ modulo $3^k$, and define

```math
\begin{aligned}
X_r(B)&=\{c_r+2\cdot3^kq:0\le q<C_r(B),\ q\in\mathbb Z\},\\
C_r(B)&=\max\!\left\{0,
 \left\lceil\frac{B-c_r}{2\cdot3^k}\right\rceil\right\},\\
g(x)&=v_2(3x+1)-1,\qquad
f(x)=\frac{3x+1}{2^{g(x)+1}},\\
\phi(x)&=\log\!\left(1+\frac1{3x}\right),\qquad d(x)=f(x)-x.
\end{aligned}
\tag{AOP-R44.1}
```

The classes $X_r(B)$ are disjoint. Actual states give one selection
$S\subseteq\bigsqcup_rX_r(B)$ with $|S\cap X_r(B)|=n_r$; least period
is what permits selection without replacement. The outgoing gap is the
forced value $g(x)$, not an independently assignable label.

### Exact outgoing-gap factor multiplicity and quota cost

**Bound Result.** For $h\ge0$, let $c_{r,h}$ be the least positive representative of the
unique CRT class
$x\equiv r\pmod{3^k}$,
$3x+1\equiv2^{h+1}\pmod{2^{h+2}}$. Then

```math
\begin{aligned}
C_{r,h}(B)
&:=\#\{x\in X_r(B):g(x)=h\}\\
&=\max\!\left\{0,
 \left\lceil\frac{B-c_{r,h}}{2^{h+2}3^k}\right\rceil\right\},\\
\mu_k(\alpha,h)&\le C_{r(\alpha),h}(B)
 \le\left\lceil\frac{B}{2^{h+2}3^k}\right\rceil .
\end{aligned}
\tag{AOP-R44.2}
```

Here $\mu_k(\alpha,h)$ counts occurrences of one exact incoming word
$\alpha$ with outgoing gap $h$. The merged-class capacity additionally
limits their total over all $\alpha$ with the same $r(\alpha)$.
The ceiling counts are exact for the strict interval $(0,B)$, including
nonintegral $B$. For the same factor $(\alpha,h)$, ordinary length-$(k+1)$
ternary packing also applies at the successor phase. Thus

```math
\mu_k(\alpha,h)\le
\min\left\{
\left\lceil\frac{B}{2\cdot3^{k+1}}\right\rceil,
\left\lceil\frac{B}{2^{h+2}3^k}\right\rceil
\right\}.
\tag{AOP-R44.2a}
```

For $h\ge1$, the second modulus is larger. In the parameter strip
$6\cdot3^k<B\le2^{h+2}3^k$ it forces multiplicity at most one while
the ordinary ceiling permits at least two. This is a comparison of the
stated bounds, not a carrier surviving every other prior.

If $n_r\le C_r(B)$, list the slot costs increasingly as
$g_{r,(1)}\le\cdots\le g_{r,(C_r)}$. Every actual selection satisfies

```math
\begin{aligned}
n_r&\le C_r(B)\quad(r\in\mathcal R),\\
z&\ge\sum_r\sum_{i=1}^{n_r}g_{r,(i)},\\
\sum_{i=1}^{n_r}g_{r,(i)}
&=\max_{\lambda\in\mathbb R}
\left[n_r\lambda-
 \sum_{x\in X_r(B)}(\lambda-g(x))_+\right].
\end{aligned}
\tag{AOP-R44.3}
```

**Proof.** The exact valuation $g(x)=h$ is precisely the displayed binary
congruence; CRT combines it with the incoming ternary class. Counting its
positive representatives below $B$ proves (AOP-R44.2). Each class must
supply $n_r$ distinct states, whose least possible total cost is the sum of
its $n_r$ cheapest labels. For every $\lambda$ the bracket in
(AOP-R44.3) is a lower bound for that sum; a threshold between the last
selected and first unselected costs attains equality, with the endpoint
choices when $n_r=0$ or $n_r=C_r(B)$.

Dropping individual quotas gives the pooled minimum of the $u$ cheapest
labels. Conversely, exact same-class/exact-gap multiplicities
$0\le m_{r,h}\le C_{r,h}(B)$, $\sum_hm_{r,h}=n_r$, already imply the quota
minimum. Thus the cost test is a projection of those exact multiplicities,
not an additional independent arithmetic resource. $\square$

### Product, first moment and closure

For any selected $S$ of size $u$ with $\sum_{x\in S}g(x)=z$, the forced
successor formula gives

```math
\prod_{x\in S}\left(1+\frac1{3x}\right)
=\Lambda_{n,u}\frac{\prod_{x\in S}f(x)}{\prod_{x\in S}x},
\qquad
\sum_{x\in S}\phi(x)=\log\Lambda_{n,u}
\iff
\prod_{x\in S}f(x)=\prod_{x\in S}x.
\tag{AOP-R44.4}
```

Consequently AOP-R2.1 and the successor-product equation are the same
condition on this selection. An actual closed odd orbit also satisfies

```math
f(S)=S\ \text{as multisets}
\quad\Longrightarrow\quad
\sum_{x\in S}d(x)=0,\qquad
\sum_{x\in S}(g(x),\phi(x),d(x))
=(z,\log\Lambda_{n,u},0).
\tag{AOP-R44.5}
```

For clarity define $\mathsf J_2$ as one selection satisfying the class
quotas, total gap and exact product equations; $\mathsf J_3$ adds the
first-moment equation. Let $\mathsf M$ additionally require successor
multiset closure, and let $\mathsf P$ impose only separately projected
class/gap/product feasibility. Then

```math
\text{actual primitive orbit}
\Longrightarrow\mathsf M
\Longrightarrow\mathsf J_3
\Longrightarrow\mathsf J_2
\Longrightarrow\mathsf P.
\tag{AOP-R44.6}
```

**Proof.** Multiplying
$(1+1/(3x))=2^{g(x)+1}f(x)/(3x)$ gives (AOP-R44.4).
On an actual cycle, $f$ permutes its odd states, proving (AOP-R44.5)
and the implications. For a quota-compatible selection of total gap $z$,
equality of the characteristic polynomials of $S$ and $f(S)$ is equivalent
to $\mathsf M$; equality of the constant
coefficients is the product equation, and equality of the coefficients
of degree $u-1$ is the first-moment equation. Even $\mathsf M$ can
decompose into several cycles and need not realize the prescribed
primitive phase order. $\square$

### One common selection in the support certificate

**Bound Result.** For real $a,b,c$, let $M_r(a,b,c)$ be the sum of the $n_r$ smallest
values of $a g(x)+b\phi(x)+c d(x)$ on $X_r(B)$, or $+\infty$ if
$n_r>C_r(B)$. Every $\mathsf J_3$ selection, hence every represented
actual cycle, satisfies

```math
a z+b\log\Lambda_{n,u}
\ge\sum_{r\in\mathcal R}M_r(a,b,c)
\qquad\text{for all }(a,b,c)\in\mathbb R^3.
\tag{AOP-R44.7}
```

**Proof.** Price the single selected set in (AOP-R44.5); each class sum
is at least its $n_r$-smallest-value minimum. Negative prices also give
the upper support inequalities. The slice $c=0$ is the joint
gap/product certificate; $b=c=0$, $a=1$ is (AOP-R44.3).
These are necessary convex-support inequalities, not a sufficient test
for exact finite selection or successor closure. $\square$

**Scope and prior relationship.** A separating price excludes the
supplied carrier and quotas only. Applicable AOP-R13/R14/R16 cylinder
restrictions and same-parent CBR state ceilings remain required; they
are not replaced by the larger progression carrier. First-moment
compatibility is automatic after exact closed recurrence, as in
AOP-R20. No strict separation from the full prior-constrained feasible
set, redundancy under those full priors, or whole-row exclusion is
proved here. Product, gap and first moment constrain the same selected
states and are not independent costs to be added.

**Provenance and reused review.** PUMA7 P5 with IBEX7 I8 supplies
(AOP-R44.2)'s incoming/outgoing CRT specialization. PUMA8/02 D5
and LOP8/24 A4 supply the finite slot and quota formulation, reviewed in
[A33/A35](../../../coordination/rounds/cr08/2026-09-29-cr08-LOP8-07-files/reviews.md).
ORCA8/03 O5–O7 and
[PUMA8/04 P4-R1–P4-R7](../../../coordination/rounds/cr08/2026-09-30-cr08-PUMA8-04-work.md)
supply the same-selection product, moment, hierarchy and support
certificate with the stated strongest-prior restrictions. The relaxed
separating example remains supporting coordination material.

## AOP-R45. Same-Root Mandatory Packets And Product Cost

**Status: Proved.** This is a necessary-condition interface for finite
static assignments; the common context's cycle hypothesis is not assumed.
Its application to a cycle requires an inclusion of
the cycle's distinct odd states in the stated assignment model.

Fix integers $0<u<n$, $\Lambda=2^n/3^u>1$, and one marked positive odd
root value $r$. Every represented completion has $u$ distinct positive odd
states, includes $r$ once, and uses the forced labels $g,f,\phi$ of
AOP-R44.1 with $\sum_t g(x_t)=n-u$. An exact-product completion additionally
satisfies $\prod_t f(x_t)=\prod_t x_t$, equivalently
$\sum_t\phi(x_t)=\log\Lambda$ by AOP-R44.4. All inventories and other
root-dependent restrictions below are evaluated at this same $r$.

Let $T_i$ be disjoint classes of nonroot phases. For each $i$, suppose
every represented completion has a height statistic $L_t$ satisfying

```math
h_{i,1}<\cdots<h_{i,m_i},\qquad
\#\{t\in T_i:L_t\le h_{i,j}\}\ge\ell_{i,j},
\qquad
0=\ell_{i,0}\le\ell_{i,1}\le\cdots\le\ell_{i,m_i},
\tag{AOP-R45.1}
```

where the $\ell_{i,j}$ are integers. Let $Y_{i,j}(r)$ be finite sets of
positive odd physical states such that every phase counted at threshold
$h_{i,j}$ has its state in $Y_{i,j}(r)$. Remove $r$ from every $Y_{i,j}(r)$.
The sets may overlap; a physical state can be assigned only once.
Put $d_{i,j}=\ell_{i,j}-\ell_{i,j-1}$ and
$p=\sum_{i,j}d_{i,j}\le u-1$.

**Bound Result.** Every completion contains a disjoint mandatory packet
with $d_{i,j}$ phase copies eligible for $Y_{i,j}(r)$. Consequently

```math
\sum_{(i,j)\in J}d_{i,j}
\le\left|\bigcup_{(i,j)\in J}Y_{i,j}(r)\right|
\qquad\text{for every set of packet labels }J.
\tag{AOP-R45.2}
```

Let $F_r$ be the minimum of $\sum_{a=1}^{p}\phi(x_a)$ over injective
assignments of these packet copies to their eligible sets, or $+\infty$
when no assignment exists. Write $E=\log\Lambda$. Every represented
exact-product completion satisfies

```math
E\ge\phi(r)+F_r,\qquad
p<u-1\ \Longrightarrow\ E>\phi(r)+F_r.
\tag{AOP-R45.3}
```

Thus failed Hall inequalities or $\phi(r)+F_r>E$ reject the fiber;
$\phi(r)+F_r\ge E$ suffices when $p<u-1$. When $p=u-1$, equality
does not by itself reject. If additionally $B_{i,j}>0$ and every
$x\in Y_{i,j}(r)$ satisfies a licensed strict ceiling $x<B_{i,j}$, then

```math
F_r\ge\sum_{i,j}d_{i,j}\phi(B_{i,j}),
\qquad\text{strictly if }p>0\text{ and }F_r<+\infty.
\tag{AOP-R45.4}
```

**Proof.** Within each type, choose $\ell_{i,1}$ phases below the first
threshold. At threshold $j$, at least
$\ell_{i,j}-\ell_{i,j-1}$ additional phases remain available. Different
types are disjoint, so this constructs the packet. Distinct physical
states give (AOP-R45.2); conversely these are Hall's inequalities for
copies with identical neighborhoods within each packet label. The
completion's packet assignment costs at least $F_r$. Its full exact
product gives $\sum_t\phi(x_t)=E$ by AOP-R44.4. The marked root and
every omitted phase contribute strictly positive costs, proving
(AOP-R45.3). Finally $\phi$ is strictly decreasing on $(0,\infty)$,
which proves (AOP-R45.4). $\square$

**Scope.** The ceiling $B_{i,j}=2^{h_{i,j}+1}\Lambda r$ is available when
the same-root CBR-Z.7 hypotheses have been supplied; it is not assumed for
an arbitrary static assignment. Exact type labels sharing a physical
progression do not create separate inventories. Root fibers cannot be
pooled: exclusion over a range of roots requires exclusion in every
allowed fiber. The packet cost is a lower bound on the same product
resource, not a second cost to add to AOP-R44. Nonrejection by this test proves
neither exact-product attainment nor recurrence or closure.

**Provenance and reused review.** CIR9A/04 S2R2-C19--C22, reviewed by
[TAU9A/04](../../../coordination/rounds/cr09/2026-09-30-cr09-TAU9A-04-work.md#root-fiber-peer-disposition),
supplies root conditioning and shared inventory. CIR9A/06 S2R4-C1--C3,
reviewed by
[RUNE9/05](../../../coordination/rounds/cr09/2026-10-01-cr09-RUNE9-05-work.md#cir9a06-disposition),
supplies the mandatory-packet formulation. The strictness condition in
(AOP-R45.3) makes the complete-packet equality case explicit.

## AOP-R46. Product Absorption And Successor Histogram Closure

**Status: Proved.** These are consequences of exact product equality on
one finite static assignment, not independent arithmetic resources or
existence statements for that assignment. The common context's cycle
hypothesis is not assumed.

Fix $1\le k<u$ and $m=2\cdot3^k$. Let $x_t$ be positive odd states with
forced successors $y_t=f(x_t)$ as in AOP-R44.1, indexed by a cyclic factor
system. Assume
its incoming representatives $c_t\in\{1,3,\ldots,m-1\}$ are units
modulo $m$, and retain the exact source and shifted-successor residues:

```math
x_t=c_t+m q_t,\qquad
y_t=c_{t+1}+m q'_t,\qquad c_u=c_0,\qquad
q_t,q'_t\in\mathbb Z.
\tag{AOP-R46.1}
```

Exact CBR-R20.5 factor incidence provides this hypothesis in the
AOP-R44 carrier; it does not require $y_t=x_{t+1}$. Put
$Q=\sum_t(q'_t-q_t)$ and $\Delta=\sum_t(y_t-x_t)$. Then

```math
\Delta=mQ.
\tag{AOP-R46.2}
```

Suppose additionally $\prod_t y_t=\prod_t x_t$. Define
$d_*=\gcd(m,\{c_t-c_s:0\le s,t<u\})$, with $d_*=m$ if all
representatives coincide. Then

```math
\sum_t q'_t c_{t+1}^{-1}
\equiv\sum_t q_t c_t^{-1}\pmod m,\qquad
Q\equiv0\pmod{d_*}.
\tag{AOP-R46.3}
```

**Bound Result.** If $0<x_t<B$ for every $t$ and $B>1$, then

```math
|\Delta|<uB,\qquad
uB\le m d_*\ \Longrightarrow\ \Delta=0.
\tag{AOP-R46.4}
```

Thus in this sufficient range the successor first moment is already
implied by the exact product and factor incidence.

**Proof.** Summing (AOP-R46.1) cancels the cyclic representatives and
proves (AOP-R46.2). Expanding both products modulo $m^2$ gives the common
unit factor $\prod_t c_t$ multiplied by
$1+m\sum_t q_t c_t^{-1}$ for the sources and
$1+m\sum_t q'_t c_{t+1}^{-1}$ for the successors.
Cancellation and division by $m$ prove the first congruence
in (AOP-R46.3). All representatives, hence their inverses, agree modulo
$d_*$; canceling that unit gives the second. For $g(x)=0$,
$f(x)-x=(x+1)/2<B$ because $x\ge1$; for $g(x)\ge1$,
$0\le x-f(x)<x<B$. Hence $|\Delta|<uB$. Since $\Delta$ is a multiple
of $md_*$, the displayed threshold forces zero. $\square$

The following closure criterion needs no factor data. For two equal-size
multisets $S,Y$ of positive integers with equal products, define

```math
H(T)=\#\{x\in S:x\le T\}
-\#\{y\in Y:y\le T\},\qquad T\in\mathbb Z,
\tag{AOP-R46.5}
```

counting multiplicities. Then

```math
\bigl[H(T)\ge0\ \forall T\bigr]
\ \text{or}\ \bigl[H(T)\le0\ \forall T\bigr]
\quad\Longrightarrow\quad S=Y\text{ as multisets}.
\tag{AOP-R46.6}
```

**Proof.** Sort both multisets increasingly. One-sided cumulative
dominance orders every pair of corresponding entries in the same
direction. Positivity and equality of products force equality at every
entry. $\square$

**Scope.** Taking $Y=f(S)$, every nonclosed exact-product selection must
have both signs of $H$. Neither product equality alone nor zero first
moment supplies the one-sided dominance hypothesis. Even multiset
closure need not give the prescribed primitive phase order, as in
AOP-R44.6. No static full-prior survivor or strict separation between
$\mathsf J_2$ and $\mathsf J_3$ is asserted.

**Provenance and reused review.** RUNE9/01 S1-C1 and CIR9A/02 S2-C4/C7
supply (AOP-R46.2)--(AOP-R46.4); their independent dispositions are in
[TAU9A/03](../../../coordination/rounds/cr09/2026-09-30-cr09-TAU9A-03-work.md#peer-review-dispositions-at-first-material-boundary).
TAU9A/03 B2-C9R/C10R supplies the histogram criterion, independently
accepted by RUNE9 and CIR9A as recorded in the same contribution's
[final dispositions](../../../coordination/rounds/cr09/2026-09-30-cr09-TAU9A-03-work.md#final-peer-dispositions-before-return).

## Open Boundary

No result here proves that the optimized run-tail envelope excludes every
relevant row, that counterfactual matching fails at the unknown actual cycle
minimum, that the proper first-hit lift is always too large, that the
terminal-even equality branch is impossible, that the
closest-row first-return branch is impossible, that the logarithmic
optimizer transition floor or root-window incompatibility can be strengthened
to a row-uniform closure contradiction, that the maximal-run ballot-cylinder
union has a polynomial-times-pressure maximum-gap bound in its actual residue
phases,
that signed excursion
rows force a proper cycle-like subchain, that the trace has a vanishing target
coefficient, or that no nontrivial positive cycle exists.

The same-root packet and quotient criteria do not establish full-prior
$\mathsf J_2$ nonvacuity or uniform exclusion. The reviewed P4 finite-ancestry
Hall/product nonfiring boundary is retained as a scoped method control in
the [CR09 integration receipt](../../../coordination/rounds/cr09/2026-10-01-cr09-LOP8-17-int.md),
not as an exact-J2 survivor or a closure theorem.

## Source Map

| Result | Principal dependencies |
|---|---|
| `AOP-R1` | temporal gap definition; AOP-S1, Definition 5 and Theorem 23 |
| `AOP-R2` | exact cycle product; distinct odd-state packing |
| `AOP-R3` | `AOP-R2`; exact odd-run iteration |
| `AOP-R4` | `AOP-R2`--`AOP-R3`; AOP-S2; `SDP-R18l.4` |
| `AOP-R5` | `AOP-R2.1`; exact $2$-adic classes |
| `AOP-R6` | exact excursion composition |
| `AOP-R7` | affine word composition modulo $D$; permutation trace |
| `AOP-R8` | `AOP-R2.1`; exact mod-$3$ predecessor and excursion residues |
| `AOP-R9` | `AOP-R3.1`; `AOP-R5.2`; two residue classes modulo $3\cdot2^k$ |
| `AOP-R10` | `AOP-R8`--`AOP-R9`; AOP-S2; `SDP-R18l.4` |
| `AOP-R11` | actual-prefix product; `AOP-R8.2`; `COI-R5` at $h=0$ |
| `AOP-R12` | `AOP-R11`; affine prefix equation; `COI-R5` dichotomy |
| `AOP-R13` | exact odd-run and adjacent-excursion iteration; CRT |
| `AOP-R14` | `AOP-R2.1`; `AOP-R3.1`; `AOP-R13` cylinder capacities |
| `AOP-R15` | `AOP-R9.1`; Ferrers ideals; strict marginal-weight order |
| `AOP-R16` | `AOP-R3.1`; `AOP-R13.7`--`AOP-R13.9`; finite matching |
| `AOP-R17` | `AOP-R12`; `AOP-R13.9`; CRT; least-state order |
| `AOP-R18` | `AOP-R13.6`; exact excursion iteration and divisibility |
| `AOP-R19` | `AOP-R13.7`--`AOP-R13.9`; `AOP-R15.11`; `AB-R4`; independent finite matching |
| `AOP-R20` | `AOP-R13.6`; exact excursion recurrence |
| `AOP-R21` | `AOP-R12`; first-hit order; affine prefix and complementary return |
| `AOP-R22` | `AOP-R21`; closest positive rows |
| `AOP-R23` | `AB-R4`; exact $\mathsf A/\mathsf B$ iteration; AOP-S6 |
| `AOP-R24` | `AB-R4`; exact $\mathsf A/\mathsf B$ affine maps; cyclic telescoping |
| `AOP-R25` | `AOP-R13`; `AOP-R15.11`; `AOP-R16`; cyclic binary content and transition counts |
| `AOP-R26` | `AOP-R16`; greedy distinct assignment; mean-value bound |
| `AOP-R27` | `AOP-R21`; coefficient-first-hit order; exact all-even complementary return |
| `AOP-R28` | `AOP-R21`; affine endpoint equation; exact delay defect |
| `AOP-R29` | `AOP-R21`; `AOP-R28`; AOP-S2; Farey-neighbor denominator bound |
| `AOP-R30` | `AOP-R25`; nested optimizer cylinders; monotone quota exchange |
| `AOP-R31` | `AOP-R23`; `AOP-R25`; exact block recurrence; AOP-S6 |
| `AOP-R32` | `AOP-R21`; `AOP-R26`; `AOP-R28`; closest-row asymptotics |
| `AOP-R33` | `AOP-R26`; strict discrete concavity; partition balancing |
| `AOP-R34` | `AOP-R33`; rank-splitting monotonicity; exact cross-face gap comparison; `AOP-R26` |
| `AOP-R35` | `AOP-R19`; `AOP-R21`; `AOP-R25`--`AOP-R26`; `AOP-R31`--`AOP-R32`; exact optimizer-window CRT |
| `AOP-R36` | `AOP-R26`; `AOP-R32`; `AOP-R34`--`AOP-R35`; exact runner-up-gap estimate |
| `AOP-R37` | `AOP-R35`; coefficient-ballot order; exact affine root cylinders; interval residue persistence |
| `AOP-R38` | `AOP-R21`; `AOP-R32`--`AOP-R34`; tail-profile marginals; mechanical zero-gap separation |
| `AOP-R39` | `AOP-R16`; `AOP-R26`; `AOP-R38`; relative assignment transport |
| `AOP-R40` | `AOP-R21`; `AOP-R28`; temporal delay order; exact mechanical defect |
| `AOP-R41` | `AOP-R35`; one-even excursion iteration; coefficient ballot; CRT; exponential martingale |
| `AOP-R42` | `AOP-R21`; `AOP-R41`; row-content completion; mechanical backlog alignment |
| `AOP-R43` | `AOP-R41`; geometric cylinder measure; strong law; entropy and drift bounds |
| `AOP-R44` | `CBR-R20.5`, `AOP-R2.1`; exact outgoing valuation and strict-interval CRT counts; PUMA7 P5/IBEX7 I8, PUMA8 D5, LOP8 A4/A33/A35, ORCA8 O5–O7 and PUMA8/04 same-selection review |
| `AOP-R45` | `AOP-R44.4`; Hall's theorem, positive packet cost; CIR9A/04 C19--C22 and CIR9A/06 C1--C3 with TAU9A/04 and RUNE9/05 reviews; `CBR-Z.7` only when its ceiling is imported |
| `AOP-R46` | `CBR-R20.5`, `AOP-R44.4`; cyclic residue cancellation and product expansion; RUNE9/01 C1, CIR9A/02 C4/C7, TAU9A/03 C9R/C10R with recorded independent reviews |
