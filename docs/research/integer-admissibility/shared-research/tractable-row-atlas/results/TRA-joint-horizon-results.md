# Joint-horizon depth, canonical-root headroom and cofactor scope

Date: 2026-10-02. Status: proved finite bounds and conditional asymptotic consequences.
This file follows the [results standard](../../../../results-file-standard.md).
Source JB1–JB6 were independently accepted in RAVN10/06 M10; this selected
assembly was independently reviewed by the Codex integrator.

## Common Result Context

Work with positive coprime rows and legal canonical profiles:

```math
\begin{gathered}
n=u+z,\quad 0<z<u,\quad \gcd(u,z)=1,\quad D=2^n-3^u>1,\\
r=n/u,\quad \lambda=\log_2 3,\quad
U_t=\lfloor tz/u\rfloor,\quad m_t=\lfloor rt\rfloor,\quad
a_t=U_{t+1}-U_t,\\
L_0=L_u=0,\quad L_t\in\mathbb Z_{\ge0},\quad
L_{t+1}\le L_t+a_t,\quad g_t=a_t+L_t-L_{t+1},\\
\rho(L)=\sum_{t=0}^{u-1}2^{m_t-L_t}3^{u-1-t},\quad
M=\rho(0)/D,\quad x=\rho(L)/D,\quad
q=D/\gcd(D,\rho(L)).
\tag{TRA-JH.C1}
\end{gathered}
```

Here $r$ is the local row-ratio abbreviation used in the source, not Knight
rank. Extend $L,a,g$ cyclically and $U_{t+u}=U_t+z$. A zero means $q=1$;
its canonical root $x$ is not assumed to be its orbit minimum. Put
$S_h=\{t\bmod u:L_t\le h\}$ and $T_{h+1}=(\mathbb Z/u\mathbb Z)\setminus S_h$.

**Imported proved.** TRA-S105 gives distinct positive integer scaled odd
states $Y_t=qX_t^{\mathrm{odd}}(L)$ with
$Y_t<q2^{L_t+1}M$. Equal $k$-gap words of physical length $d$ imply
$2^d\mid Y_t-Y_s$. For zeros, OAC-R8 gives the sharper ceiling
$X_t^{\mathrm{odd}}(L)\le C2^{L_t}$, $C=2/(2^r-3)$.
The cell at $(t,\ell)$, when $1\le\ell\le L_t$, has reverse-product
coordinates $(U_t-\ell+1,u-t)$ and weight

```math
w_t=2^{m_t-\ell-2}3^{u-1-t},\qquad
\frac{3^u}{24\,2^\ell}<w_t\le
\frac{\Lambda3^u}{12\,2^\ell},\qquad
\Lambda=2^n/3^u,\quad\delta=\Lambda-1.
\tag{TRA-JH.C2}
```

These are the existing TRA/OAC and EP imports, not independent resources.

## TRA-S130. Cyclic forbidden-band packing

**Status: Proved.**

**Bound Result.** Let $S\subseteq\mathbb Z/u\mathbb Z$ and
$1\le A\le B$, $A+B\le u$. Set
$E=\sum_{k=A}^B|S\cap(S-k)|$. Then there is $E_0\subseteq S$ with

```math
|E_0|\le E,\qquad
|(S\setminus E_0)\cap W|\le A
\quad\text{for every cyclic window }W\text{ of }A+B\text{ sites},
\qquad |S|\le\frac{Au}{A+B}+E.
\tag{TRA-S130.1}
```

**Proof.** Mark the first endpoint of every pair $(t,t+k)$ in $S$ with
$A\le k\le B$ and delete the marked set. The remainder has no such pair.
Unwrap any length-$A+B$ window and translate its least selected site to
zero. Every other selected coordinate belongs to $[1,A-1]$ or
$[B+1,A+B-1]$. Translating the latter group by $-B$ puts it in
$[1,A-1]$, disjoint from the first group: coincidence would give an
original difference $B$. Thus the window contains at most $A$ points.
Summing over the $u$ windows proves the bound. $\square$

## TRA-S131. Same-parent endpoint bands with full-cofactor dependence

**Status: Proved.**

**Bound Result.** Define

```math
R_q=\lceil\log_2(2qM)\rceil,\qquad
k_{h,q}=\left\lceil\frac{R_q+h}{r}\right\rceil,
\qquad P_h(k)=\binom{\lceil rk\rceil+h}{k}.
\tag{TRA-S131.1}
```

For every integer $h\ge0$ and $k\ge k_{h,q}$,

```math
|S_h\cap(S_h-k)|\le P_h(k).
\tag{TRA-S131.2}
```

For zeros one may replace $R_q$ by $R=\lceil\log_2 C\rceil$ and the
threshold by $k_h=\lceil(R+h)/r\rceil$. Let $K$ denote the chosen valid
threshold, either $k_{h,q}$ or the zero-specific $k_h$. Then
$K\le A\le B$, $A+B\le u$ imply

```math
|T_{h+1}|\ge\frac{Bu}{A+B}-\sum_{k=A}^BP_h(k).
\tag{TRA-S131.3}
```

**Proof.** A start with both endpoint heights at most $h$ has gap sum
$U_{t+k}-U_t+L_t-L_{t+k}\le\lceil k(r-1)\rceil+h$.
There are $P_h(k)$ nonnegative $k$-vectors with that sum bound. If two
distinct starts share one vector, put $b=\max(L_t,L_s)$. Using the start
of height $b$, their common physical length satisfies
$d\ge\lfloor kr\rfloor+b-h\ge R_q+b$. Both scaled starting states
are positive and below $q2^{b+1}M\le2^{R_q+b}\le2^d$. Their distinct
integer difference cannot be divisible by $2^d$, a contradiction. For
zeros use the sharper bound $C2^b\le2^{R+b}$; positivity still makes
the difference strictly smaller than the modulus. Apply TRA-S130 to obtain
the band inequality. The argument counts original starts once even when
$k\ge u$; such horizons need not give a useful bound. $\square$

**Scope.** Every horizon constrains the same $L$ and the same $S_h$.
The rational extension uses the full-profile cofactor $q$, not a finite
prefix denominator. No costs are added across horizons.

## TRA-S132. Strict logarithmic-depth majority and local placement

**Status: Proved conditional on the specified asymptotic class.**

**Bound Result.**
Fix $a>0$, $\gamma>0$, $\theta\ge0$ and a sequence satisfying

```math
u\to\infty,\quad \varepsilon=n-\lambda u\to0^+,\quad
\varepsilon\ge u^{-a},\quad q\le u^\theta,\quad
h=\lfloor\gamma\log_2u\rfloor,\quad \ell=h+1.
\tag{TRA-S132.1}
```

Define

```math
\begin{gathered}
c_\theta=\frac{1+a+\theta+\gamma}{\lambda},\qquad
F_\gamma(c)=(\lambda c+\gamma)
H_2\left(\frac{c}{\lambda c+\gamma}\right),\\
H_2(p)=-p\log_2p-(1-p)\log_2(1-p).
\end{gathered}
\tag{TRA-S132.2}
```

For any fixed $c>c_\theta$ with $F_\gamma(c)<1$,

```math
\begin{gathered}
\liminf\frac{|T_\ell|}{u}\ge\frac{c}{c+c_\theta}>\frac12,\qquad
\liminf\frac{\sum_tL_t}{u\log_2u}\ge
\gamma\frac{c}{c+c_\theta},\\
\liminf\frac{|\mathcal A|}{u}\ge\frac{c}{2(c+c_\theta)},\qquad
\liminf\frac{|T_\ell\cap(T_\ell-1)|}{u}
\ge\frac{c-c_\theta}{c+c_\theta},
\end{gathered}
\tag{TRA-S132.3}
```

where $\mathcal A$ is a same-layer antichain in the actual $I(L)$.
Take $A=k_{h,q}$, $B=\lfloor c\log_2u\rfloor$; for zeros one may use
the sharper $A=k_h$. All but $o(u)$ cyclic windows of $A+B$ sites contain
at least $B$ members of $T_\ell$.

**Proof.** Since $\delta=2^\varepsilon-1\ge(\log2)u^{-a}$ and
$M\le\Lambda u/(3\delta)$, the threshold is at most
$c_\theta\log_2u+O(1)$. For fixed $r,h$, $P_h(k)$ is nondecreasing:
increasing $k$ raises its upper binomial index by at least one. Hence

```math
\sum_{k=A}^BP_h(k)\le O(\log u)P_h(B)
\le u^{F_\gamma(c)+o(1)}
=o\bigl(u/(\log u)^2\bigr).
\tag{TRA-S132.4}
```

The entropy estimate follows because the two binomial indices divided by
$\log_2u$ tend to $\lambda c+\gamma$ and $c$. Apply TRA-S131 with
$A/B\le c_\theta/c+o(1)$. The area bound follows from
$\sum L_t\ge\ell|T_\ell|$. At height $\ell$, distinct $U_t$ give
incomparable cells; each $U_t$ occurs at most twice because $z/u>1/2$.
Choose one per distinct $U_t$ for the antichain bound. The marked set in
TRA-S130 has size at most the sum in TRA-S132.4, so it contaminates at most
$(A+B)|E_0|=o(u)$ windows. Finally
$|T_\ell\cap(T_\ell-1)|\ge2|T_\ell|-u$. $\square$

**Discussion.** Adjacent deep columns have exact same-layer weight ratio
$2^{1+a_t}/3\in\{2/3,4/3\}$. Their linear edge supply has a linear
vertex-disjoint subfamily, but does not force either pair to act as a
single filter package. For zeros set $\theta=0$. For rational families,
if $\limsup|T_\ell|/u\le1/2$, then for every fixed $\theta$ meeting
the displayed entropy condition, $q>u^\theta$ eventually: otherwise the
bounded-cofactor subsequence contradicts TRA-S132.3. There is no conclusion
for a parameter class where the entropy condition fails, and no effective
finite cutoff is asserted. The local-placement and area corollaries for
bounded cofactors follow from the same finite lemma; source JB6 displays
the density corollary explicitly.

## TRA-S133. Actual canonical-root headroom and the selected-width boundary

**Status: Proved conditional.**

**Bound Result.** Restrict TRA-S132 to zeros,
write $c_0=(1+a+\gamma)/\lambda$ and
$\eta=(c-c_0)/(c+c_0)>0$. Then

```math
\frac{x}{M}\le1-\eta+o(1),\qquad
\frac{M-x}{M}\ge\eta-o(1),\qquad
J:=\left\lceil\frac{M-x}{4}\right\rceil-1
\ge\left(\frac\eta4-o(1)\right)M\to\infty.
\tag{TRA-S133.1}
```

**Proof.** The exact numerator gives the existing WFE canonical-coordinate
identity

```math
\frac{x}{M}=\sum_{t=0}^{u-1}\pi_0(t)2^{-L_t},\qquad
\pi_0(t)=\frac{2^{m_t}3^{u-1-t}}{\rho(0)}.
\tag{TRA-S133.2}
```

The numerator weights lie above $3^{u-1}/2$ and at most
$\Lambda3^{u-1}$; therefore $\max_t\pi_0(t)\le2\Lambda/u=(2+o(1))/u$.
This weaker elementary bound suffices and does not replace WFE-W8's sharper
estimate. With $\alpha=c_0/(c+c_0)$, TRA-S132 gives
$|S_h|/u\le\alpha+o(1)$. Thus
$x/M\le\sum_{S_h}\pi_0(t)+2^{-\ell}\le2\alpha+o(1)=1-\eta+o(1)$.
Since $M>u/(6\delta)\to\infty$, rounding the headroom costs only $O(1)$.
$\square$

Now additionally let $a<\gamma<1$. Let $\mathcal A_f$ be any selected
subset of the actual depth-$\ell$ cells, $W_f=\sum_{v\in\mathcal A_f}s_+(v)$.
Then

```math
\frac{W_f}{D}\le\frac{\Lambda u}{12\,2^\ell\delta},\qquad
\frac{W_f/D}{J}\le
\left(\frac{2\Lambda}{\eta}+o(1)\right)2^{-\ell}
=O(u^{-\gamma})\to0.
\tag{TRA-S133.3}
```

**Proof.** There are at most $u$ selected cells; use TRA-JH.C2 and
$J\ge(\eta/24-o(1))u/\delta$. If a selected anchored family additionally
has nonnegative coarse increments $p_*,q_*$ with
$(p_*+q_*)/W_f\to0$, as in the reviewed AC family, then also

```math
\frac{(W_f+p_*+q_*)/D}{J}\longrightarrow0.
\tag{TRA-S133.4}
```

Its enclosing mass interval contains at most
$(W_f+p_*+q_*)/D+1=o(J)$ integer multiples of $D$. This is a bound on
one selected family's width, not all legal filters. $\square$

**Scope.** $J$ counts arithmetically possible positive increments $4d$
strictly below the mechanical root. It supplies no attained child, no
contained chain and no literal orbit incidence. Even a selected width
$W_f/D\to\infty$ can occupy a vanishing fraction of that headroom.

## Source map and open boundary

- [KITE10/11](../../../coordination/rounds/cr10/2026-10-02-cr10-KITE10-11-work.md): JB1/JB6 -> L1/R1;
  JB2/JB3 -> R2; JB4/JB5 -> R3.
- [RAVN10/06 M10](../../../coordination/rounds/cr10/2026-10-02-cr10-RAVN10-06-work.md#m10): exact
  independent source review.
- [TRA-S105, S108/S109](tra-phase-rejection-results.md):
  cofactor separation, established support/flat-run priors.
- [OAC-R8](../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md):
  positive-zero state envelope and weighted cells.
- [WFE-W8/W9](../../../direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md):
  weighted-root identity and localization; reused as existing infrastructure.

No zero existence, generic exclusion, neutral attainment, prescribed packet
incidence or effective numerical cutoff is supplied. The strict density and
headroom conclusions apply only where the declared entropy condition fires.
