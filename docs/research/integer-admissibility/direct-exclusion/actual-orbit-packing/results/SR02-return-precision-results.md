# Native return precision: time, depth and periodic fragments

Date: 2026-11-12. **Document status: adopted after independent destination review.**
This file follows the [results standard](../../../../results-file-standard.md).
Canonical identifiers: **SRRP-R1–R9**. [ONYX2/06](../../../coordination/rounds/sr02/2026-11-12-sr02-ONYX2-06-rev.md)
independently accepts all nine statements and the absolute logarithmic
specialization. The [adoption record](../../../coordination/rounds/sr02/2026-11-12-sr02-CPR1-08-int.md)
pins the reviewed version and the three reviewer-supplied wording clarifications.

This extracts the reviewed general precision strand of SR02. It does not import
a convergence basin, a nontrivial-cycle period floor, or a bound on future peaks.
The separate [explicit families](SR02-return-family-results.md) identify cases
where a finite observation really does determine the all-time closest return.
No new fixed-row exclusion or evaluated asymptotic onset is asserted.

## Common Result Context

All paths are actual positive integer paths of the shortcut map

```math
T(v)=\begin{cases}v/2&v\equiv0\pmod2,\\(3v+1)/2&v\equiv1\pmod2.\end{cases}
\qquad x_0=x>2,\quad x_j=T^j(x),\quad y=x_n,\quad n\ge1.
\tag{SRRP.C1}
```

The chronological parity word has length $n$ and $u$ odd sources among
$x_0,\ldots,x_{n-1}$. Put $\lambda_3=\log_2 3$ and define

```math
E_n(x)=|x_n-x|,\quad h(x)=\log_2x,\quad
\operatorname{Prec}(x;E)=\log_2(x/E),\quad
\operatorname{Qual}(x;E)=\frac{\log_2(x/E)}{\log_2x}\quad(E>0).
\tag{SRRP.C2}
```

Both precision functions are $+\infty$ at $E=0$: exact returns are retained,
not removed before proving bounds. Source notation $P,Q$ corresponds to
$\operatorname{Prec},\operatorname{Qual}$; these numerical operators avoid
the canonical polynomial symbol $Q$. A selected endpoint may have negative
quality. For a nonempty set $I\subseteq\mathbb Z_{\ge1}$ put

```math
E_I(x)=\min_{j\in I}E_j(x),\quad
E_L(x)=E_{\{1,\ldots,L\}}(x),\quad E_*(x)=E_{\mathbb Z_{\ge1}}(x).
\tag{SRRP.C3}
```

These minima exist and are attained by well-ordering of nonnegative integers,
without assuming convergence. If $1\in I$, then $E_I(x)<x$, so nonzero
restricted closest quality is positive. In the extended-real convention,

```math
n\in I\quad\Longrightarrow\quad
E_*\le E_I\le E_n,\qquad
\operatorname{Qual}(x;E_*)\ge\operatorname{Qual}(x;E_I)
\ge\operatorname{Qual}(x;E_n).
\tag{SRRP.C4}
```

In particular a restricted lower error bound is not an all-time lower bound.
For integer nonzero error, quality is at most $1$; a unit miss has quality $1$,
and exact closure has infinite quality. All logarithms written $\ln$ are natural.

## Imported logarithmic separation

**Status: Imported proved.** Qiang Wu and Lihong Wang, “On the irrationality
measure of log 3,” *Journal of Number Theory* **142** (2014), 264–273,
[Theorem 1](https://doi.org/10.1016/j.jnt.2014.03.007), gives an eventual absolute
lower bound for the form $p+q_1\ln2+q_2\ln3$ in the coefficient height
$\max(|q_1|,|q_2|)$. Set $p=0,q_1=n,q_2=-u$. For each $\sigma>0$, with
$\nu=4.1163051+\sigma$, there exists $c_{\mathrm W}\in(0,1]$ such that

```math
|n\ln2-u\ln3|\ge c_{\mathrm W}(n+1)^{-\nu}
\quad(n\ge1,\ 0\le u\le n).
\tag{SRRP.LG}
```

The theorem gives $n^{-\nu}$ for sufficiently large $n$. Every remaining form
is nonzero by unique factorization; a minimum over finitely many smaller pairs
gives the stated global positive constant. Neither this constant nor the onset
is numerically evaluated here. The absolute-value specialization is essential;
the positive-strip application in [IATI-R3](../../../results/IA-temporal-information-results.md#iati-r3--eventual-wuwang-row-bound-and-scoped-entropy-exclusion)
alone is not a license to discard negative detuning. Bibliographic verification
is recorded in [AOP-S7](../references/sources.md#aop-s7--absolute-logarithmic-separation).

## SRRP-R1 — One-path correction and harmonic-height alternative

**Status: Proved.** **Bound Result.** For $u>0$, define

```math
\mathcal L=n\ln2-u\ln3,\quad
\mathcal C=\sum_{\substack{0\le j<n\\x_j\text{ odd}}}
\ln\left(1+\frac1{3x_j}\right),\quad
\mathcal H=\frac{u}{\sum_{j<n,\ x_j\text{ odd}}1/x_j}.
\tag{SRRP-R1.1}
```

Then, writing $r=E_n/x$, one has

```math
\mathcal L=\mathcal C-\ln(y/x),\qquad
0<\mathcal C<\frac{u}{3\mathcal H},\qquad
r\le\tfrac12\ \Longrightarrow\
|\mathcal L|<\frac{u}{3\mathcal H}+2r.
\tag{SRRP-R1.2}
```

For any $0<d\le1$ with $|\mathcal L|\ge d$,

```math
r<d/4\quad\Longrightarrow\quad
\mathcal L>0,\qquad
\min_{j<n,\ x_j\text{ odd}}x_j\le\mathcal H
<\frac{2u}{3d}\le\frac{2n}{3d}.
\tag{SRRP-R1.3}
```

**Proof.** Multiply the exact native step ratios to obtain the identity.
Use $\ln(1+t)<t$ and $|\ln(y/x)|\le r/(1-r)\le2r$.
If $\mathcal L<0$, then $y/x=\exp(|\mathcal L|+\mathcal C)$ gives
$r>d$, contradicting $r<d/4$. The last inequality then follows from
$d< u/(3\mathcal H)+d/2$. If $u=0$, $y=2^{-n}x$ and $r\ge1/2$,
so this precise-return branch cannot occur. The harmonic mean bounds an
actually visited odd source, not a separately selected eligible integer. $\square$

**Scope.** This is the existing cycle/path product resource, shared by AGATE
CNR1, JASPER P1–P3 and TOPAZ Entry 1; it is not an independent additional budget.

## SRRP-R2 — Universal short-horizon precision

**Status: Proved using SRRP.LG.** **Bound Result.** Let
$\eta=(\lambda_3-1)/\lambda_3$ and $M=\min_{0\le j\le n}x_j$. Then

```math
M+1\ge2^{-\eta n}(x+1)^\eta(y+1)^{1/\lambda_3}.
\tag{SRRP-R2.1}
```

For every fixed $0<b<1/\eta=\ln3/\ln(3/2)$, put
$L(x)=\lfloor b\log_2x\rfloor$. Uniformly over all actual words in this
horizon, for sufficiently large $x$,

```math
E_{L(x)}(x)\ge\frac{x}{4L(x)^\nu}>0,\qquad
0<\operatorname{Qual}(x;E_{L(x)})
\le\frac{\nu\log_2L(x)+2}{\log_2x}\longrightarrow0.
\tag{SRRP-R2.2}
```

**Proof.** At each intermediate $j$, the branch inequalities give
$x_j+1\ge2^{-j}(x+1)$ and
$x_j+1\ge(2/3)^{n-j}(y+1)$. Their weighted geometric mean with weights
$\eta,1/\lambda_3$ cancels $j$ and proves (R2.1).
If $E_n<x/2$ and $n\le L$, it implies
$M\ge x^{1-\eta b}/4$ eventually, uniformly in $n$.
The correction in R1 is at most $n/(3M)$. The imported theorem gives
$|\mathcal L|\ge L^{-\nu}$ for all sufficiently large $n\le L$;
the finitely many smaller count pairs also exceed $L^{-\nu}$ eventually.
Hence uniformly $n/(3M)\le L^{-\nu}/2$ for large $x$.
R1 yields $E_n/x\ge L^{-\nu}/4$. The branch $E_n\ge x/2$ is immediate.
Taking the minimum and using time one proves the quality statement. $\square$

**Scope.** No parity grammar, first-descent assumption or prescribed row is
used. The sufficient coefficient $\ln3/\ln(3/2)$ is not asserted sharp.
This gives no bound on a later all-time minimizer outside the horizon.

**Corollary.** If $x_i\to\infty$ and an actual endpoint at $n_i$ has
$E_{n_i}(x_i)\le x_i^{1-\varepsilon}$ for fixed $\varepsilon>0$, then

```math
\liminf_i\frac{n_i}{\log_2x_i}\ge\frac{\ln3}{\ln(3/2)},
\qquad 0<x_i<2^{n_i}\quad\text{eventually}.
\tag{SRRP-R2.3}
```

For any fixed smaller coefficient, R2.2 excludes an infinite subsequence
within its horizon, proving the first claim. Choosing one such coefficient
greater than $1$ proves the second. Consequently such starts are already the
least positive representatives of their length-$n_i$ native parity cylinders
(whose modulus is $2^{n_i}$). This is a necessary scale relation, not a sampling
distribution or a claim that typical least representatives have high quality.
This extraction corollary is included in ONYX2/06's independent acceptance.

## SRRP-R3 — First-descent precision and compulsory attaining time

**Status: Proved using SRRP.LG.** **Bound Result.** Define
$\tau(x)=\min\{j\ge1:x_j<x\}$, or $+\infty$ if absent. Let
$E_{\mathrm{FD},L}=E_{\{1,\ldots,\min(L,\tau(x))\}}$.
For any integer $L\ge1$,

```math
\frac{L}{3x}\le\frac{c_{\mathrm W}}{2(L+1)^\nu}
\quad\Longrightarrow\quad
E_{\mathrm{FD},L}\ge\frac{c_{\mathrm W}x}{4(L+1)^\nu}>0.
\tag{SRRP-R3.1}
```

In particular, if $L=x^{o(1)}$, its restricted closest quality tends to zero.
For fixed $\varepsilon>0$, every family with $x\to\infty$,
$n\le\tau(x)$ and $E_n\le x^{1-\varepsilon}$ satisfies eventually

```math
n+1\ge\min\left\{
(c_{\mathrm W}/4)^{1/\nu}x^{\varepsilon/\nu},\
(3c_{\mathrm W}/2)^{1/(\nu+1)}x^{1/(\nu+1)}\right\}.
\tag{SRRP-R3.2}
```

For exact return with all proper states at least $x$,

```math
n(n+1)^\nu\ge3c_{\mathrm W}x,\qquad
n\ge(3c_{\mathrm W}/2^\nu)^{1/(\nu+1)}x^{1/(\nu+1)}.
\tag{SRRP-R3.3}
```

**Proof.** For $n\le\tau(x)$, every source $x_j$ with $0\le j<n$ is at
least $x$; the endpoint $x_n$ may be below $x$ when $n=\tau(x)$.
Thus $\mathcal C\le n/(3x)$. For $E_n<x/2$, R1 and LG give
$c_{\mathrm W}(n+1)^{-\nu}\le2E_n/x+n/(3x)$.
The hypothesis in (R3.1) controls the second term uniformly for $n\le L$;
far endpoints already satisfy the claimed bound. For (R3.2), at least one
of $2x^{-\varepsilon}$ and $n/(3x)$ is half of the left side or larger.
For exact return the first term vanishes; use $n+1\le2n$. $\square$

**Scope.** These bounds do not prove first descent occurs or control paths
after it. The precision exponent is fixed and positive, not allowed to shrink
with the start. The exact-cycle specialization is inherited product/log-form
reasoning, not a new cycle-length record.

## SRRP-R4 — Subpolynomial-time precise returns force actual recovery

**Status: Proved using SRRP.LG.** **Bound Result.** Suppose

```math
x_i\to\infty,\quad n_i=x_i^{o(1)},\quad
y_i=T^{n_i}(x_i),\quad |y_i-x_i|\le x_i^{1-\varepsilon},
\quad\varepsilon>0\text{ fixed}.
\tag{SRRP-R4.1}
```

There is an actually visited odd source $m_i=T^{j_i}(x_i)$, $j_i<n_i$,
such that eventually

```math
m_i<\frac{2n_i(n_i+1)^\nu}{3c_{\mathrm W}}=x_i^{o(1)},
\qquad
\forall A>0:\quad\frac{y_i}{m_i^A}\longrightarrow\infty.
\tag{SRRP-R4.2}
```

**Proof.** Set $d_i=c_{\mathrm W}(n_i+1)^{-\nu}=x_i^{-o(1)}$.
Then $E_{n_i}/x_i\le x_i^{-\varepsilon}<d_i/4$ eventually. Apply R1.3.
Since $y_i\ge x_i/2$ eventually, for fixed $A$,
$\ln(y_i/m_i^A)\ge\ln x_i-\ln2-A\ln m_i\to\infty$. $\square$

**Scope.** Exact return is included. The low state and its remaining tail to
$y_i$, which realizes this net recovery, belong to the same orbit. This does
not forbid the recovery or assume a
uniform polynomial future-peak bound. Longer attaining times remain outside
this conclusion. It strengthens AGATE CNR6's licensed time range, not the
underlying correction resource.

## Fixed dictionaries and native fragments

Fix a finite nonempty dictionary $\mathscr P$ of nonempty binary periods,
independently of $x,n$ and the tested word. A fragment is a nonempty finite
substring of an infinite repetition of a period, with arbitrary phase and
length. Let $q_{\mathscr P}(w)$ be the minimum number of such fragments
concatenating to $w$, or $+\infty$ if unrepresentable. If both bits occur in
the dictionary, every word is representable. No parsing is presumed unique.

For every rotation $p$ of each dictionary period define

```math
F_p(v)=\frac{3^{u_p}v+\rho_p}{2^{\ell_p}},\quad
D_p=2^{\ell_p}-3^{u_p}\ne0,\quad
\alpha_p=3^{u_p}/2^{\ell_p},\quad
g_p=u_p\lambda_3/\ell_p-1,\quad g=\max_p g_p.
\tag{SRRP.D1}
```

Here $\rho_p$ is the nonnegative integer affine numerator obtained by composing
the branch maps. With subsidiary empty maxima omitted, set

```math
A_0=\max_p\{1,|D_p|,\rho_p\},\quad
B_0=\max\bigl(\{2\}\cup\{\rho_p/D_p:\alpha_p<1\}\bigr),
\quad C_0=\log_2 A_0+\ell_{\max}-1,
\tag{SRRP.D2}
```

```math
K_0=\max\bigl(\{1\}\cup\{\rho_p/(3^{u_p}-2^{\ell_p}):\alpha_p>1\}\bigr),
\quad H(v)=\log_2(v+K_0),\quad\beta=\lambda_3-1,
\tag{SRRP.D3}
```

```math
J_p=\begin{cases}1&\alpha_p>1,\\
1+A_0(\rho_p/D_p+K_0)&\alpha_p<1,
\end{cases}
\qquad C_1=\max_p\{\log_2J_p+(\ell_p-1)(\beta-g_p)\}.
\tag{SRRP.D4}
```

All constants are finite and depend only on the fixed dictionary. No period
has zero drift, so either $g>0$ or every period contracts and $g<0$.

## SRRP-R5 — Native fragment gate and signed height transport

**Status: Proved.** **Bound Result.** On a native path with
$x>2B_0$ and $E_n<x/2$, every dictionary fragment of length $\ell$,
entrance $v$ and exit $v'$ satisfies

```math
\ell\le H(v)+C_0,\qquad H(v')-H(v)\le g\ell+C_1.
\tag{SRRP-R5.1}
```

**Proof.** Write $\ell=r\ell_p+s$, $0\le s<\ell_p$, after rotating the
period to the actual entrance phase. Native complete repetitions imply

```math
2^{r\ell_p}(D_pF_p^r(v)-\rho_p)=3^{ru_p}(D_pv-\rho_p),
\qquad2^{r\ell_p}\mid D_pv-\rho_p.
\tag{SRRP-R5.2}
```

If the dividend vanishes and $r\ge1$, determinism traps the future in this
actual period. All its phases are positive fixed points of dictionary
rotations and at most $B_0$, contradicting $y>x/2>B_0$. Possible nontrivial
period cycles are therefore accounted for, not assumed absent. Otherwise
$2^{r\ell_p}\le A_0(v+1)\le A_0(v+K_0)$, proving the length gate and
$\alpha_p^r(v+K_0)\ge1/A_0$. When $r=0$ these estimates follow directly.

For an expanding period the shift gives
$F_p^r(v)+K_0\le\alpha_p^r(v+K_0)$. For a contracting period, with
$\xi_p=\rho_p/D_p$,

```math
F_p^r(v)+K_0
=\alpha_p^r(v+K_0)+(1-\alpha_p^r)(\xi_p+K_0)
\le J_p\alpha_p^r(v+K_0).
\tag{SRRP-R5.3}
```

This also holds below $\xi_p$. Each remaining step increases $H$ by at most
$\beta$, since $K_0\ge1$. Thus
$H(v')-H(v)\le g_p\ell+\log_2J_p+s(\beta-g_p)\le g\ell+C_1$.
Fragments with no complete period are included. $\square$

**Scope.** The guards concern the original path's endpoints. They do not
require each fragment entrance or the path minimum to exceed $2B_0$.
The bounds also apply to the tail cut at the actual minimum, since its final
endpoint is still $y>B_0$. They are false as unrestricted duration claims
for far endpoints lingering in a small periodic orbit.

## SRRP-R6 — Expanding dictionaries: count, depth and precision

**Status: Proved; precision conclusions use SRRP.LG.** **Bound Result.**
Suppose $g>0$, set $R=1+g$, $V=C_0+C_1/g$, and
$c_{\mathscr P}=2^{-(V+1)}/(1+K_0)$.
If $q_{\mathscr P}(w)\le q$, $x>2B_0$ and $E_n<x/2$, then

```math
n\le\frac{R^q-1}{R-1}(H(x)+V),\qquad
M\ge c_{\mathscr P}x^{R^{-q}}.
\tag{SRRP-R6.1}
```

For each fixed $q$, there is $c>0$ such that all endpoints in the class,
including the far-error branch, eventually satisfy

```math
E_n(x)\ge c\frac{x}{(\ln x)^\nu}>0.
\tag{SRRP-R6.2}
```

More generally, for fixed $0<\delta<1$,

```math
q\le(1-\delta)\log_R\ln x
\quad\Longrightarrow\quad
E_n(x)\ge c_\delta\frac{x}{(\ln x)^{(2-\delta)\nu}}>0
\quad\text{eventually}.
\tag{SRRP-R6.3}
```

Consequently any family with $x\to\infty$ and
$E_n\le x^{1-\varepsilon}$ for fixed $\varepsilon>0$, including exact
returns, must satisfy

```math
\liminf\frac{q_{\mathscr P}(w)}{\log_R\ln x}\ge1.
\tag{SRRP-R6.4}
```

**Proof.** R5 gives $H(v')+V\le R(H(v)+V)$. Sum the fragment length gates
along the resulting geometric envelope. Cutting at an actual minimum keeps
at most $q$ fragments: discard a prefix and truncate its last fragment.
Since $H(y)>H(x)-1$ and $M+K_0\le(1+K_0)M$, the same envelope on that
tail proves (R6.1). With fixed $q$, $n=O(\ln x)$ and $M$ is bounded below
by a fixed positive power of $x$. Therefore $n/(3M)$ is eventually at most
half of $c_{\mathrm W}(n+1)^{-\nu}$, and R1 gives (R6.2).
For the growing regime, $R^q\le(\ln x)^{1-\delta}$ yields
$n=O((\ln x)^{2-\delta})$ and
$M\ge c_{\mathscr P}\exp((\ln x)^\delta)$; the same comparison proves
(R6.3). Far endpoints have $E_n\ge x/2$. If (R6.4) failed, a subsequence
would contradict (R6.3) for a fixed $\delta>0$. $\square$

**Scope.** The restricted time set is the full set of positive times whose
native prefixes satisfy the specified fixed-dictionary fragment cap. When
nonempty it is prefix closed and contains time one; its restricted closest
quality tends to zero in these regimes. This lower sign is not asserted for
an arbitrarily selected subset of those times. For arbitrary
selected endpoints only an upper quality bound is asserted. The dictionary
$\{1110,10\}$ has $R=3\lambda_3/4$; these unevaluated asymptotic bounds
do not replace the explicit fixed-row [SRPF](SR02-periodic-repair-results.md) bounds.

## SRRP-R7 — Contracting dictionaries: linear time and elementary separation

**Status: Proved; only the stated small-linear regime uses SRRP.LG.**
**Bound Result.** Suppose $g=-\chi<0$. For a word with at most $q$ fragments,
$x>2B_0$ and $E_n<x/2$,

```math
n<\frac{C_1q+1}{\chi},\qquad
M\ge\frac{x}{2(1+K_0)2^{C_1q}}.
\tag{SRRP-R7.1}
```

Put $L_q=\max(1,\lceil(C_1q+1)/\chi\rceil)$. For the complete selected
endpoint class, with no near-error assumption,

```math
x>\max(2B_0,2\cdot3^{L_q})
\quad\Longrightarrow\quad E_n(x)\ge2^{-(L_q+1)}x>0.
\tag{SRRP-R7.2}
```

Thus fixed $q$ has restricted closest quality $O(1/\ln x)$, and
$q=o(\ln x)$ has restricted closest quality tending to zero, without LG.
With LG, for each fixed $0<a<1/C_1$, the larger regime
$q\le a\log_2x$ has $E_n\ge c_a x/(\ln x)^\nu$ eventually.
In particular fixed-positive-quality families require
$q_{\mathscr P}(w)=\Omega(\ln x)$.

**Proof.** Sum R5 along the path and use $H(y)-H(x)>-1$ to obtain the time
bound. On the minimum-to-end tail discard the nonpositive drift to get the
height bound. Here $C_1>0$, since all contracting periods have $J_p>1$.
For any word of length $n\le L_q$, the numerator satisfies $0\le\rho_w<3^n$:
the recurrence for an appended bit $b$ is $\rho_{wb}=3^b\rho_w+b2^n$,
maximized at all ones, where $\rho=3^n-2^n$. Also $3^u-2^n$ is a nonzero
integer. Hence

```math
E_n=\frac{|(3^u-2^n)x+\rho_w|}{2^n}
\ge\frac{x-\rho_w}{2^n}\ge2^{-(L_q+1)}x.
\tag{SRRP-R7.3}
```

R7.1 supplies the bounded length for near endpoints; far endpoints satisfy
R7.2 directly. If $q=o(\ln x)$, its threshold holds eventually and
$\operatorname{Qual}(x;E_n)\le(L_q+1)/\log_2x=o(1)$.
For $q\le a\log_2x$, R7.1 gives $n=O(\ln x)$ and
$M\ge[2(1+K_0)]^{-1}x^{1-aC_1}$. Apply R1 and LG as in R6.
These bounds exclude $q=o(\ln x)$ along every fixed-positive-quality
subsequence, proving the necessary order claim. $\square$

**Scope.** These are dictionary-dependent symbolic constants and onsets.
No optimality of fragment thresholds or near-return rates is asserted.

## SRRP-R8 — First-descent fragment cost and failure of globalization

**Status: Proved using R3 and the elementary fragment bounds.**
**Bound Result.** Fix $\varepsilon>0$ and
$a_\varepsilon=\min(\varepsilon/\nu,1/(\nu+1))$. On a family
$x\to\infty$, $n\le\tau(x)$, $E_n\le x^{1-\varepsilon}$,

```math
\begin{cases}
q_{\mathscr P}(w)\ge a_\varepsilon\log_Rx-O(\log\log x),&g>0,\\
q_{\mathscr P}(w)\ge c x^{a_\varepsilon},&g<0.
\end{cases}
\tag{SRRP-R8.1}
```

For exact return rooted at a minimum, replace $a_\varepsilon$ by
$1/(\nu+1)$. Unrepresentable words have infinite count.

**Proof.** R3 gives $n\ge c'x^{a_\varepsilon}$ eventually. Compare this
with R6.1 or R7.1; the constant term in $n+1$ is harmless. Exact return uses
R3.3 instead. $\square$

**Discussion.** Choosing the entire tested word as a new period does not
globalize these statements. If $F_w(v)=\alpha v+b$, $b\ge0$, $0<\alpha<1$,
and $d=F_w(x)-x$, its fixed root is

```math
\xi=x+\frac{d}{1-\alpha},\qquad
|d|<(1-\alpha)x/2\ \Longrightarrow\ B_0\ge\xi>x/2.
\tag{SRRP-R8.2}
```

The necessary guard $x>2B_0$ then fails, including every exact return.
For $\alpha>1$ there is no negative affine cancellation, and making a changing
word a period makes $C_0\ge n-1$ vary with it. A fixed bit-complete dictionary
does cover all words, but only guarantees $q\le n$, not the small counts
required above. These are exact limits of this transfer, not an impossibility
theorem for stronger methods.

## SRRP-R9 — Unlimited complete contracting blocks have a linear gap

**Status: Proved.** **Bound Result.** Fix a finite nonempty dictionary
$\mathscr D$ of nonempty binary words with complete-word maps
$F_W(v)=a_Wv+b_W$, $0<a_W<1$, $b_W\ge0$.
Allow every nonempty word $W_1\cdots W_mV$, where $m\ge0$ is unrestricted,
$W_i\in\mathscr D$, and $V$ is a proper prefix of a dictionary word,
possibly empty. There are explicit dictionary-dependent constants
$\gamma_{\mathscr D}>0$ and $x_{\mathscr D}$ such that every native endpoint
in this language satisfies

```math
x\ge x_{\mathscr D}\quad\Longrightarrow\quad
|y-x|\ge\gamma_{\mathscr D}x>0.
\tag{SRRP-R9.1}
```

**Proof.** Set $c=\max_W a_W<1$ and
$R_0=\max_W b_W/(1-a_W)$. After $m$ complete blocks the slope is
$C\le c^m$ and translation at most $(1-C)R_0$; induction proves the
translation assertion. Write each proper prefix map as
$F_V(v)=\alpha_Vv+\beta_V$, including the empty prefix $(1,0)$, and put
$A_1=\max_V\alpha_V$, $B_1=\max_V(\alpha_VR_0+\beta_V)$. Then

```math
y\le A_1c^m x+B_1.
\tag{SRRP-R9.2}
```

Choose an integer $m_0\ge2$ with $A_1c^{m_0}\le1/2$.
For $m\ge m_0$ and $x\ge4B_1$, $y\le3x/4$.
For $m<m_0$, the set of nonempty total words is finite and nonempty:
it includes one complete dictionary word. Each has slope
$3^u/2^n\ne1$. Let $d_0>0$ be the minimum of its absolute slope gaps.
All its translations are at most $B_1$, so
$|y-x|\ge d_0x-B_1\ge d_0x/2$ for $x\ge2B_1/d_0$. Thus take

```math
\gamma_{\mathscr D}=\min(1/4,d_0/2),\qquad
x_{\mathscr D}=\max(3,4B_1,2B_1/d_0).
\tag{SRRP-R9.3}
```

Every prefix of an admitted word has the same form, so this also controls
its whole finite-path minimum. $\square$

**Scope.** No logarithmic-form theorem is used. The affine proof also works
for positive real entrances following the prescribed branch maps; this is a
grammar limit, not an extra integer-specific loss. An all-time conclusion
requires that the entire actual future admit this parsing. The number of
complete blocks is unrestricted, but the dictionary is fixed and every complete
block contracts. Arbitrary phased fragments have a different domain: the
period $10$ supplies both one-bit fragments, hence unlimited fragments cover
every binary word, including the vanishing-relative-gap family in
[SRRF-R2](SR02-return-family-results.md#srrf-r2--changing-word-all-time-relative-closeness).
The constant-gap conclusion therefore cannot transfer to that class.

## Consequences and open boundary

The universal horizon, the first-descent horizon and the dictionary classes
are different observation domains. Their lower error bounds cannot be added
as independent losses. R4 identifies a necessary connected recovery in the
subpolynomial-time branch; it supplies no upper bound on such recovery.
No theorem here establishes $\operatorname{Qual}(x;E_*)\to0$ for all starts,
excludes every integer cycle, or specializes an unevaluated onset to the
moderate SR row $(10456,6597)$. A family attaining
$E_n\le x^{1-\varepsilon}$ already implies the same upper error bound for
$E_*$; knowing the whole future is necessary only to identify its exact minimum.

## Source map

- R1–R4: [TOPAZ2/03 Entries 1, 4, 6 and 9](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-work.md),
  [AGATE2/04 CNR1–3](../../../coordination/rounds/sr02/2026-11-01-sr02-AGATE2-04-work.md),
  [JASPER2/06 P1–P5](../../../coordination/rounds/sr02/2026-11-01-sr02-JASPER2-06-work.md).
  The harmonic refinement is retained; duplicate horizon derivations are
  consolidated. JASPER's separately unreviewed P6/S/L claims are not imported.
- R5–R8: [TOPAZ fixed-dictionary proof](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-files/finite-dictionary-precision-draft.md)
  and [signed-drift successor](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-files/dictionary-drift-proof.md).
  The dictionary-specific drift refines the generic base $\lambda_3$.
- R9: [QUARTZ2/03 Entry 6](../../../coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-03-work.md#entry-6--arbitrarily-many-complete-contracting-blocks-still-have-a-linear-gap),
  [corrected proof](../../../coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-03-files/contracting-block-source.md)
  and [independent review](../../../coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-03-files/contracting-block-review.md).
  The correction $m_0\ge2$ is retained so the early-word minimum is defined.
- Source acceptances: [dictionary](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-files/finite-dictionary-precision-review.md),
  [short horizon](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-files/short-horizon-review-theory.md),
  [first descent](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-files/first-descent-review.md),
  [signed drift](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-files/dictionary-drift-review-certificate.md),
  [globalization and late recovery](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-files/final-scope-review.md).
  These receipts cover their pinned sources. ONYX2/06 separately reviews the
  assembled destination; the adoption record maps that review to this file.
