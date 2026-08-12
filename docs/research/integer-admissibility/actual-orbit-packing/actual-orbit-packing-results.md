# Actual-Orbit Packing Results

Date: 2026-08-12

Status: active theorem-facing layer for post-Packet-12 actual-orbit structure

This file follows the
[`Research Results File Standard`](../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Provenance is in the [work ledger](./actual-orbit-packing-work.md),
claim verification is in the
[initial proof audit](./actual-orbit-packing-proof-audit-2026-08-11.md),
[`corrected-follow-up audit`](./actual-orbit-packing-corrected-followup-proof-audit-2026-08-11.md),
and [`D1--D2 synthesis audit`](./actual-orbit-packing-d1-d2-synthesis-proof-audit-2026-08-12.md).
External imports are registered in [`sources.md`](./sources.md).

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

   This is [`SDP-R18l.4`](../signed-descent-polygon/signed-descent-polygon-results.md)
   in the signed-descent-polygon results.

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

For $j\ge1$, define the valuation count and its first admissible integer by

```math
B_j^{\mathrm{val}}
:=#\{x\in\mathcal O:v_2(x+1)=j\},
\qquad
A_j^{\mathrm{val}}(x_{\min})
:=\min\{a\ge x_{\min}:v_2(a+1)=j\}.
\tag{AOP-R5.1}
```

Then

```math
\boxed{
B_1^{\mathrm{val}}=r_{\mathrm{def}},
\qquad
B_1^{\mathrm{val}}\ge B_2^{\mathrm{val}}\ge\cdots,
\qquad
\sum_{j\ge1}B_j^{\mathrm{val}}=u.}
\tag{AOP-R5.2}
```

Every state counted by $B_j^{\mathrm{val}}$ satisfies

```math
x\equiv2^j-1\pmod{2^{j+1}}.
\tag{AOP-R5.3}
```

**Bound Result.** The exact valuation-class spacing gives

```math
\boxed{
2^{\varepsilon_{n,u}}
\le
\prod_{j\ge1}
\prod_{q=0}^{B_j^{\mathrm{val}}-1}
\left(
1+
\frac1{
3\left(A_j^{\mathrm{val}}(x_{\min})+2^{j+1}q\right)
}
\right).}
\tag{AOP-R5.4}
```

**Proof.** Along an odd run of length $K$, the successive odd states have
valuations $K,K-1,\ldots,1$ of $x+1$. Thus
$B_j^{\mathrm{val}}$ counts runs of length at least $j$, proving AOP-R5.2.
Exact valuation $j$ is equivalent to AOP-R5.3. The distinct states in that
class occupy an arithmetic progression of spacing $2^{j+1}$. Group AOP-R2.1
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

Let $P_0,P_1$ be the permutation matrices on
$\mathbb Z/D\mathbb Z$ induced by $T_0,T_1$, and put

```math
M(t):=P_0+tP_1.
```

Then

```math
\boxed{
[t^u]\operatorname{Tr}M(t)^n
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
\frac1{nD}[t^u]\operatorname{Tr}M(t)^n
=
\#\left\{
\text{weight-$u$ closure necklaces}
\right\}.}
\tag{AOP-R7.2}
```

**Proof.** Expanding $M(t)^n$ enumerates all length-$n$ affine words, with
$t$ recording their one-count. For weight $u$, the linear coefficient modulo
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

Retain the valuation/run-tail profile $B_j^{\mathrm{val}}$ from `AOP-R5` and
put $E:=\log\Lambda_{n,u}=\varepsilon_{n,u}\log2$. Then

```math
\boxed{
E
<\frac2{x_{\min}}
+\sum_{j\ge1}\frac1{3^{j+1}}
\log\left(
1+\frac{3\cdot2^{j-1}B_j^{\mathrm{val}}}{x_{\min}}
\right).}
\tag{AOP-R9.1}
```

**Bound Result.** Since $B_j^{\mathrm{val}}\le r_{\mathrm{def}}$,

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
=\frac13\sum_{j=1}^K\left(\frac23\right)^{j-1}.
```

Insert this identity into `AOP-R3.1` and use
$\log(1+y)<y$. For fixed $j$, the local minima of runs of length at least
$j$ satisfy $m\equiv-1\pmod{2^j}$ and $3\nmid m$. They occupy two residue
classes modulo $3\cdot2^j$. Splitting between those classes, applying the
centered harmonic bound in each, and maximizing by concavity over the split
gives

```math
\sum_{i:K_i^{\mathrm{odd}}\ge j}\frac1{x_i^{\mathrm{loc}}}
<\frac2{x_{\min}}
+\frac{2}{3\cdot2^j}
\log\left(
1+\frac{3\cdot2^{j-1}B_j^{\mathrm{val}}}{x_{\min}}
\right).
```

The geometric coefficients sum the first terms to $2/x_{\min}$ and give
AOP-R9.1. For AOP-R9.2, use
$B_j^{\mathrm{val}}\le r_{\mathrm{def}}$ and Jensen with normalized weights
$2/3^j$; their weighted mean of $2^{j-1}$ is $2$. Exponentiation and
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
[`tools/verify_aop_followup.py`](../../../../tools/verify_aop_followup.py).
The factual return is
[`2026-08-11-aop-followup-verification-return.md`](./prompts/2026-08-11-aop-followup-verification-return.md).

## AOP-R11. Nested Actual First-Hit Row Ladder

**Status: Proved for every cycle in the common result context; its $j=0$
case refines the already-proved least-state cut `COI-R5`.**

Root the cycle at $x_0=x_{\min}$. Let $u_t$ be the number of odd steps in
the first $t$ steps, and put

```math
s_t:=t-u_t\lambda_3,
\qquad
P_t:=\prod_{\substack{0\le q<t\\x_q\text{ odd}}}
\left(1+\frac1{3x_q}\right).
\tag{AOP-R11.1}
```

Then every prefix satisfies

```math
\boxed{
\frac{x_t}{x_{\min}}=2^{-s_t}P_t,
\qquad
2^{s_t}=\frac{x_{\min}}{x_t}P_t,}
\tag{AOP-R11.2}
```

and every proper prefix satisfies

```math
\boxed{s_t<\varepsilon_{n,u}.}
\tag{AOP-R11.3}
```

For every integer $j$ with $0\le j<\varepsilon_{n,u}$, define

```math
\tau_j:=\min\{1\le t\le n:s_t>j\},
\qquad
u_j^{\mathrm{FH}}:=u_{\tau_j}.
\tag{AOP-R11.4}
```

The crossing step is even and

```math
\boxed{
j<s_{\tau_j}<j+1,
\qquad
\tau_j=\lceil u_j^{\mathrm{FH}}\lambda_3\rceil+j.}
\tag{AOP-R11.5}
```

If $j<\varepsilon_{n,u}-1$, then $\tau_j<n$.

**Bound Result.** For every integer $j\ge1$ with
$j<\varepsilon_{n,u}$,

```math
\boxed{
u_j^{\mathrm{FH}}
>
\frac{x_{\min}-5/2}{3}(2^{9j}-1).}
\tag{AOP-R11.6}
```

At $j=0$, writing $K:=u_0^{\mathrm{FH}}$,

```math
\boxed{
0<\lceil K\lambda_3\rceil-K\lambda_3
<\frac1{9\log2}
\log\left(1+\frac{3K}{x_{\min}-5/2}\right).}
\tag{AOP-R11.7}
```

**Proof.** Multiplication of the step ratios proves AOP-R11.2. Since
$x_t\ge x_{\min}$, it also gives $2^{s_t}\le P_t$. Applying the same identity
to the complementary segment gives
$2^{\varepsilon_{n,u}-s_t}=(x_t/x_{\min})P_t^{\mathrm{comp}}>1$ for every
proper prefix, proving AOP-R11.3. The full-period discrepancy is
$\varepsilon_{n,u}$, so $\tau_j$ exists. An odd step decreases $s_t$, hence
the crossing step is even. Irrationality of $\lambda_3$ gives the strict
unit interval and AOP-R11.5. The last cycle step is even and
$s_{n-1}=\varepsilon_{n,u}-1$, proving the properness clause.

The $u_j^{\mathrm{FH}}$ odd prefix states are distinct, three-free, and at
least $x_{\min}$. Applying the proof of `AOP-R8.2` to $P_{\tau_j}$ and using
$2^j<2^{s_{\tau_j}}\le P_{\tau_j}$ proves AOP-R11.6. The same calculation
with $j=0$ and $s_{\tau_0}=\lceil K\lambda_3\rceil-K\lambda_3$ proves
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
s_t<0\quad(0<t<N),
\qquad
0<s_N<1.}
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
$x_N/x_{\min}=2^{-s_N}P_N<P_N$. Applying `AOP-R8.2` to the prefix gives the
first inequality in AOP-R12.2; concavity of $(1+y)^{1/9}$ gives the second.
The affine endpoint equation

```math
2^N(x_{\min}+e_{\mathrm{FH}})=3^Kx_{\min}+\rho(w)
```

proves AOP-R12.3, and reduction modulo $D_K$ proves AOP-R12.4. The first-hit
definition and irrationality give AOP-R12.5. The dichotomy is `COI-R5` with
the strengthened displacement bound. If $\varepsilon_{n,u}>1$, then
$s_{n-1}=\varepsilon_{n,u}-1>0$, so the first hit is proper. $\square$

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

Writing $r:=K_i^{\mathrm{odd}}-j$, this gives the exact cylinder

```math
\boxed{
x_{i,j}\equiv2^r-1\pmod{2^{r+1}},
\qquad
x_{i,j}\equiv-1\pmod{3^j},}
\tag{AOP-R13.3}
```

which is one residue class modulo

```math
\boxed{M_{j,r}^{\mathrm{tri}}:=2^{r+1}3^j.}
\tag{AOP-R13.4}
```

**Bound Result.** Let
$m_k^{\mathrm{run}}:=#\{i:K_i^{\mathrm{odd}}=k\}$ and let
$A_{j,r}^{\mathrm{tri}}(x_{\min})$ be the least integer at least $x_{\min}$
in the cylinder AOP-R13.3. Then

```math
\boxed{
2^{\varepsilon_{n,u}}
\le
\prod_{k\ge1}\prod_{j=0}^{k-1}
\prod_{q=0}^{m_k^{\mathrm{run}}-1}
\left(
1+\frac1{
3\left(A_{j,k-j}^{\mathrm{tri}}(x_{\min})
+qM_{j,k-j}^{\mathrm{tri}}\right)}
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
[`tools/verify_aop_followup.py`](../../../../tools/verify_aop_followup.py):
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

Define the adjacent type

```math
t_i:=\left(
K_{i-1}^{\mathrm{odd}},K_{i-1}^{\mathrm{even}},
K_i^{\mathrm{odd}},K_i^{\mathrm{even}}
\right),
```

and, for each distinct value $t$ of $t_i$, let $\nu_t$ be its multiplicity
and $R_t+M_t\mathbb Z$ its adjacent cylinder from
`AOP-R13.7`--`AOP-R13.9`. Let $B_t$ be the least member of that cylinder at
least $x_{\min}$. For $Y>x_{\min}$ define

```math
\operatorname{cap}_t(x_{\min},Y)
:=
\begin{cases}
0,&B_t>Y,\\
1+\left\lfloor\dfrac{Y-B_t}{M_t}\right\rfloor,&B_t\le Y,
\end{cases}
```

```math
C_{\mathcal S}(Y)
:=\sum_t\min\{\nu_t,\operatorname{cap}_t(x_{\min},Y)\}.
\tag{AOP-R14.1}
```

**Bound Result.** For every $Y>x_{\min}$ satisfying
$\varepsilon_{n,u}\log2>r_{\mathrm{def}}/Y$, the skeleton must satisfy

```math
\boxed{
C_{\mathcal S}(Y)
>
\frac{
\varepsilon_{n,u}\log2-r_{\mathrm{def}}/Y
}{
x_{\min}^{-1}-Y^{-1}
}.}
\tag{AOP-R14.2}
```

Thus a single $Y$ violating AOP-R14.2 excludes the entire skeleton.

For the analogous count $N_{\mathcal S}(Y)$ of odd states not exceeding
$Y$, the triangular cylinders of `AOP-R13.3` give an explicit capacity upper
bound, while necessarily

```math
\boxed{
N_{\mathcal S}(Y)
>
\frac{
3\varepsilon_{n,u}\log2-u/Y
}{
x_{\min}^{-1}-Y^{-1}
}}
\tag{AOP-R14.3}
```

whenever its numerator is positive.

**Proof.** The adjacent cylinders imply that at most
$C_{\mathcal S}(Y)$ local minima can lie at or below $Y$. If their actual
number is $r$, then `AOP-R3.1` and
$0<1-(2/3)^K<1$ give

```math
\varepsilon_{n,u}\log2
<\sum_i\frac1{x_i^{\mathrm{loc}}}
\le\frac r{x_{\min}}+\frac{r_{\mathrm{def}}-r}{Y}.
```

Rearrangement gives the strict lower bound in AOP-R14.2, while
$r\le C_{\mathcal S}(Y)$. The proof of AOP-R14.3 is identical using
`AOP-R2.1` and
$\log(1+1/(3x))<1/(3x)$. $\square$

**Discussion.** The criterion is deterministic and assumes neither
equidistribution nor independence. No uniform capacity deficit over all
skeletons is proved.

## AOP-R15. Exact Run-Tail Order-Ideal Optimization

**Status: Proved; the fixed-rank clauses are purely combinatorial, and the
cycle envelope clauses apply under the hypotheses stated below.**

Let $x>0$, $u\ge r_{\mathrm{def}}\ge1$, and let
$B=(b_j)_{j\ge1}$ satisfy

```math
b_1=r_{\mathrm{def}},
\qquad
b_1\ge b_2\ge\cdots\ge0,
\qquad
\sum_{j\ge1}b_j=u.
\tag{AOP-R15.1}
```

Put $s:=u-r_{\mathrm{def}}$ and

```math
\Phi_x(B)
:=
\sum_{j\ge1}\frac1{3^{j+1}}
\log\left(1+\frac{3\cdot2^{j-1}b_j}{x}\right),
\tag{AOP-R15.2}
```

```math
\omega_{j,m}(x)
:=
\frac1{3^{j+1}}
\log\left(
\frac{x+3\cdot2^{j-1}m}
{x+3\cdot2^{j-1}(m-1)}
\right).
\tag{AOP-R15.3}
```

Then

```math
\boxed{
\Phi_x(B)
=
\sum_{j\ge1}\sum_{m=1}^{b_j}\omega_{j,m}(x),
\qquad
\omega_{j,m+1}(x)<\omega_{j,m}(x),
\qquad
\omega_{j+1,m}(x)<\omega_{j,m}(x).}
\tag{AOP-R15.4}
```

The cells $I_B:=\{(j,m):1\le m\le b_j\}$ form a Ferrers ideal. For fixed
$(x,r_{\mathrm{def}},u)$, the maximizers of $\Phi_x$ are exactly the size-$s$ tail ideals
selected at a common weight threshold among
$\{\omega_{j,m}(x):j\ge2,1\le m\le r_{\mathrm{def}}\}$, with arbitrary ideal-compatible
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

For a threshold $\tau>0$, the number of selected cells at depth $j\ge2$ is

```math
\boxed{
b_j(\tau)
=
\min\left\{
r_{\mathrm{def}},
\left\lfloor
1+
\frac1{e^{3^{j+1}\tau}-1}
-\frac{x}{3\cdot2^{j-1}}
\right\rfloor_+
\right\},}
\tag{AOP-R15.7}
```

up to an ideal-compatible choice among cells with weight exactly $\tau$ so
that $\sum_{j\ge2}b_j=s$.

Assume $0<s\le r_{\mathrm{def}}$ and put
$B^{\mathrm{FL}}=(r_{\mathrm{def}},s,0,\ldots)$. Then

```math
\boxed{
B^{\mathrm{FL}}\text{ is the unique maximizer}
\iff
\omega_{2,s}(x)>\omega_{3,1}(x)}
\tag{AOP-R15.8}
```

```math
\boxed{
\iff
\left(\frac{x+6s}{x+6(s-1)}\right)^3
>1+\frac{12}{x}.}
\tag{AOP-R15.9}
```

**Bound Result.** In particular,

```math
\boxed{x\ge12s\Longrightarrow
B^{\mathrm{FL}}\text{ is the unique maximizer}.}
\tag{AOP-R15.10}
```

**Bound Result.** Now let $B$ range over all run-tail profiles of an ordered
excursion skeleton with $\sum_j b_j=u$. Since each odd run is followed by a nonempty
even run,

```math
b_1\le\min\{u,z\}.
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
$y=x/(3\cdot2^{j-1})+m-1$. Then

```math
3^{j+2}\omega_{j+1,m}
=\log\left(1+\frac2{y+m-1}\right)
\le\log(1+2/y)
<3\log(1+1/y)
=3^{j+2}\omega_{j,m},
```

proving the second monotonicity. Threshold cells form a Ferrers ideal. If an
ideal differs from a maximizing threshold ideal, a minimal missing threshold
cell is addable and a maximal surplus cell is removable; their exchange
weakly increases the weight, strictly off a boundary tie. This proves
AOP-R15.5--AOP-R15.6. Solving
$\omega_{j,m}(x)\ge\tau$ for $m$ gives AOP-R15.7.

For $B^{\mathrm{FL}}$, the least selected tail weight is
$\omega_{2,s}$ and the largest potentially competing deeper weight is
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
$x_j^{\mathrm{loc}}=x_N$. Let
$R_i^{\mathrm{adj}}+M_i^{\mathrm{adj}}\mathbb Z$ be their cylinders and put

```math
g_{0j}^{\mathrm{adj}}
:=
\gcd(M_0^{\mathrm{adj}},M_j^{\mathrm{adj}}).
\tag{AOP-R17.3}
```

Then

```math
\boxed{
e_{\mathrm{FH}}
\equiv3^{-K}\rho(w)\pmod{D_K},
\qquad
e_{\mathrm{FH}}
\equiv R_j^{\mathrm{adj}}-R_0^{\mathrm{adj}}
\pmod{g_{0j}^{\mathrm{adj}}}.}
\tag{AOP-R17.4}
```

Moreover,

```math
\boxed{\gcd(D_K,g_{0j}^{\mathrm{adj}})=1.}
\tag{AOP-R17.5}
```

Let $\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,j)$ be the least positive
integer in the unique combined class modulo
$D_Kg_{0j}^{\mathrm{adj}}$. Every positive completion on this branch obeys

```math
\boxed{
\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,j)
\le e_{\mathrm{FH}}
<e_{\max}(K,x_{\min}).}
\tag{AOP-R17.6}
```

Hence

```math
\boxed{
\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,j)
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
cylinder congruences gives the second. The modulus $g_{0j}^{\mathrm{adj}}$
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

## Open Boundary

No result here proves that the optimized run-tail envelope excludes every
relevant row, that counterfactual matching fails for every surviving
skeleton, that the proper first-hit lift is always too large, that the
closest-row first-return branch is impossible, that signed excursion rows
force a proper cycle-like subchain, that the trace has a vanishing target
coefficient, or that no nontrivial positive cycle exists.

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
| `AOP-R9` | `AOP-R3.1`; `AOP-R5.2`; two residue classes modulo $3\cdot2^j$ |
| `AOP-R10` | `AOP-R8`--`AOP-R9`; AOP-S2; `SDP-R18l.4` |
| `AOP-R11` | actual-prefix product; `AOP-R8.2`; `COI-R5` at $j=0$ |
| `AOP-R12` | `AOP-R11`; affine prefix equation; `COI-R5` dichotomy |
| `AOP-R13` | exact odd-run and adjacent-excursion iteration; CRT |
| `AOP-R14` | `AOP-R2.1`; `AOP-R3.1`; `AOP-R13` cylinder capacities |
| `AOP-R15` | `AOP-R9.1`; Ferrers ideals; strict marginal-weight order |
| `AOP-R16` | `AOP-R3.1`; `AOP-R13.7`--`AOP-R13.9`; finite matching |
| `AOP-R17` | `AOP-R12`; `AOP-R13.9`; CRT; least-state order |
| `AOP-R18` | `AOP-R13.6`; exact excursion iteration and divisibility |
