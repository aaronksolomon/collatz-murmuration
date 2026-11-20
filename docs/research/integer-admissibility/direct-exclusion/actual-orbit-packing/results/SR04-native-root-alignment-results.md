# SR04 native root alignment

2026-11-20. Adopted canonical results; independent assembly review recorded
in the [integration receipt](../../../coordination/rounds/sr04/2026-11-20-sr04-CPR1-08-int.md).
This file follows the [results standard](../../../../results-file-standard.md).
Source selection: AGATE4/03; structural core: QUARTZ4; correction: AGATE4/JASPER4;
phase laws: TOPAZ4; native attainment evidence: ONYX4.

## Common Result Context

Let $T(v)=v/2$ for even integers and $(3v+1)/2$ for odd integers.
Unless explicitly generalized, $x_j=T^j(x)$, $x>2$, all $x_0,\ldots,x_{485}>2$,
and the actual chronological word $W$ has exactly 306 odd sources. Set

```math
n=485,\quad u=306,\quad y=x_n,\quad
\theta=3^u/2^n,\quad D=2^n-3^u>0,\quad g=1-\theta,
\quad E=x-y\ne0.
\tag{SRRA-C1}
```

For a prescribed binary word $V$ of length $r$ and weight $s$, with odd
positions $p_0<\cdots<p_{s-1}$, its affine map and numerator are

```math
T_V(t)=\frac{3^st+\rho(V)}{2^r},\qquad
\rho(V)=\sum_{i=0}^{s-1}3^{s-1-i}2^{p_i}.
\quad
\xi=\frac{\rho(W)}D,\qquad
\delta=\left|1-\frac\xi x\right|=\frac{|E|}{gx}.
\tag{SRRA-C2}
```

A prescribed map need not be the actual parity itinerary of its argument.
The rational periodic profile is $\xi_j=T_{W[0:j]}(\xi)$.
Write $a_j$ for the number of odd sources before $j$ and
$T_{W[0:j]}(t)=A_jt+b_j$, where $A_j=3^{a_j}/2^j$ and $b_j\ge0$.
Both endpoint directions, even entrances and earlier descent are allowed;
there is no quality threshold or entrance cap in the common population.

Exact closure is excluded by inherited [SRSM-R6](SR01-small-row-results.md#srsm-r6),
not by a near-return premise. The analytic results below explicitly assume
$E\ne0$; R8 uses SRSM-R6 also at its returned window.
[SRSM-R1/R2](SR01-small-row-results.md#srsm-r1) supply canonical word caps and
suffix completion intervals. On this row put

```math
p=84,\ q=53,\quad qn-pu=1,\quad
p/q<\log_2 3<n/u,\quad c=3^q/2^p>1+g,
\quad c_t=\lfloor nt/u\rfloor,
\tag{SRRA-C3}
```
```math
L_*=(3^u-2^u)/D>977,\qquad
C_{\rm mech}=\sum_{t=0}^{u-1}3^{u-1-t}2^{c_t},\qquad
U_*=C_{\rm mech}/D<72059.
\tag{SRRA-C4}
```

The minimum of every rational periodic profile lies in $[L_*,U_*]$:
apply the odd-position bounds $t\le p_t\le c_t$ to its canonical word.
All displayed fixed integer comparisons are checked in the integration receipt.

## Imported finite premises

R4 and R6 are **proved conditional** on the following inherited verified
recovery statements, which are not new analytic theorems of this file.
For every odd integer $3\le v<M_A=191069$, its trajectory first reaches two
by 240 steps and never exceeds $F_A=8601188876$ beforehand. For
$3\le v<M_B=2256663$, the corresponding bounds are 348 steps and
$F_B=78457189112$. Time is measured from that same source, including the
complete future to two. These are not interchangeable extrema of different
hypothetical paths.

**Compute Support.** The exact finite domains, independent verification and
portable evidence are in the [recovery receipt](../../../../../../data/sr-recovery-envelope/verification.json)
and [evidence handoff](../../../coordination/rounds/sr04/2026-11-18-sr04-CPR1-02-int.md).
They are reused, not re-enumerated by this integration. The saved 485/306
cycle-certificate consumer in R4 additionally imports
[SRSM-R6 and its finite carrier](SR01-small-row-results.md#srsm-r6).

<a id="srra-r1"></a>
## SRRA-R1 — All-source order and the physical canonical cut

**Status:** Proved.

If $y/x\le c$, define $s_j=uj-na_j$ for $0\le j<n$. Then

```math
s_i<s_j\iff x_i>x_j\iff\xi_i>\xi_j,\qquad
k=\mathop{\rm argmax}_{0\le j<n}s_j
 =\mathop{\rm argmin}_{0\le j<n}x_j
 =\mathop{\rm argmin}_{0\le j<n}\xi_j.
\tag{SRRA-R1.1}
```

All source ranks are strict. The condition $\delta\le1$ suffices, since
$y/x\le1+g<c$. For $k>0$, $y>cx_k$, so $x_k$ is also the minimum of all
486 states. For $k=0$ and $y<x$, the endpoint is the overall minimum.

**Proof.** For a nonempty proper segment from $i$ to $j$, let $r=j-i$,
$s=a_j-a_i$ and $d=qr-ps$. Put $\eta=q\log_2 3-p$; then
$0<\eta<1/u$. If $d<0$, its logarithmic multiplier
$(s\eta-d)/q\ge1/q>\eta$, so its multiplier exceeds $c$.
If $d=0$, coprimality implies $(r,s)=t(p,q)$ for an integer $t\ge1$,
so the multiplier is $c^t\ge c$. In either case the affine offset is
positive and $x_j>cx_i$.
If $d\ge1$, the complementary prescribed cyclic segment has determinant
$1-d\le0$ and multiplier at least $c$, with positive offset. Its image
of $x_j$ equals $T_{W[0:i]}(y)$, which is at most
$\max(1,y/x)x_i\le cx_i$. Hence $x_j<x_i$.
Now $q(s_j-s_i)=ud-s$: it is negative for $d\le0$ and positive for
$d\ge1$ (the only apparent endpoint equality would require a full-length
segment). This gives the order. Apply the same proof at closing ratio one
to the rational profile. Distinctness also follows from $\gcd(n,u)=1$.
At a nonzero canonical cut the proper segment to the endpoint has expanding
canonical coefficient at least $c$, proving the endpoint statement.
No complementary prescribed segment has been assumed native. ∎

<a id="srra-r2"></a>
## SRRA-R2 — Same-prefix root transport and exact native seam

**Status:** Proved. Assume the order hypothesis of R1. At its cut write
$W=UV$, $m=x_k$, $\mu=\xi_k$, $a=a_k$, $\ell=n-k$, $R=u-a$,
$A=3^a/2^k$ and $b=b_k$. Then

```math
m=Ax+b,\quad\mu=A\xi+b,\quad0\le b<\mu,\quad
\delta=\frac{|m-\mu|}{m-b},\quad
Dm-\rho(VU)=2^\ell3^aE.
\tag{SRRA-R2.1}
```

The actual continuation from $m$ follows the prescribed rotated word $VU$
for exactly $h$ steps, capped at its length:

```math
h=\min\{n,\ell+v_2(|E|)\},\qquad
VU\text{ is fully native from }m\iff2^k\mid E.
\tag{SRRA-R2.2}
```

**Bound Result.** For $0<\delta\le\varepsilon<1$,

```math
m\le b+\frac{U_*-b}{1-\varepsilon}\le\frac{U_*}{1-\varepsilon},
\qquad
2^h\le2^\ell|E|
\le\frac{g\varepsilon(U_*-b)}{\theta(1-\varepsilon)}3^R
\le\frac{\varepsilon C_{\rm mech}}{(1-\varepsilon)3^u}3^R.
\tag{SRRA-R2.3}
```

**Proof.** Apply the same affine prefix to $x$ and $\xi$, and use
$x-\xi=E/g$ and $D\mu=\rho(VU)$. The inequality
$m-\mu\le\varepsilon(m-b)$ gives the first bound even when $m<\mu$.
The observed suffix $V$ is native. The two integers $x,y$ have identical
parities for precisely $v_2(|E|)$ iterations: a common branch multiplies
the difference by $1/2$ or $3/2$, reducing its valuation by one.
This proves the exact seam. Finally $2^{v_2(|E|)}\le|E|=g\delta x$,
$Ax=m-b\le(U_*-b)/(1-\varepsilon)$ and $2^\ell/A=3^R/\theta$ give
the remaining bounds. ∎

**Discussion.** Real root proximity and available rotated history use the
same miss $E$. They are not independent penalties, and a formal rotation
cannot be used past $h$.

<a id="srra-r3"></a>
## SRRA-R3 — Transfer of a paid canonical-prefix rejection

**Status:** Proved. Use R2. At a native rotated boundary $j\le h$ with
$s$ odd sources, state $z=T_{(VU)[0:j]}(m)$, and feasible canonical prefix,
define

```math
L_j=3^{u-s}-2^{u-s},\quad
U_j=\sum_{t=s}^{u-1}3^{u-1-t}2^{c_t-j},\qquad
Q_j(t)=2^{n-j}t-3^{u-s}T_{(VU)[0:j]}(t).
\tag{SRRA-R3.1}
```

**Bound Result.** If $d_j=\operatorname{dist}(Q_j(m),[L_j,U_j])>0$, then

```math
\delta\ge\frac{2^j d_j}{D(m-b)}\ge\frac{2^j d_j}{Dm}.
\tag{SRRA-R3.2}
```

Here canonical feasibility means the observed odd positions obey $p_t\le c_t$,
$0\le u-s\le n-j$, and, if $u-s>0$, $j\le c_s$ (with $c_u=n$
when $u-s=0$). Empty sums are zero. These are exactly the SRSM-R2 gates.

A lower-interval rejection is impossible for a descending path; an
upper-interval rejection is impossible for an ascending path. A geometric
or count failure of the canonical-completion conditions excludes either
endpoint direction at that paid prefix.

**Proof.** SRSM-R2 supplies $Q_j(\mu)\in[L_j,U_j]$ and
$Q_j(m)-Q_j(\mu)=D(m-\mu)/2^j$. The slope is positive; the interval
distance bounds $|m-\mu|$ from below and its side fixes the sign.
Use R2.1 to obtain the claimed gap. Canonical-completion infeasibility
contradicts the rational canonical word itself when that prefix is shared. ∎

**Discussion.** A saved rejection at $j_m$ applies only when its integer
carrier conditions hold and $j_m\le h$. A correctly directed interval
failure supplies a bound, not total exclusion or attainment of that bound.

<a id="srra-r4"></a>
## SRRA-R4 — Quarter-alignment carrier from a completed low future

**Status:** Proved conditional on the imported finite recovery premises.

**Bound Result.** If $0<\delta\le1/4$, the same cut of R2 satisfies

```math
266\le k\le477,\quad8\le\ell\le219,\quad a\ge160,\quad R\le146,
\tag{SRRA-R4.1}
```
```math
\frac45\,977<m<96079,\quad m\equiv7,11\pmod{12},\quad
M_B\le x<F_A/\theta<2^{34},\quad y\le F_A.
\tag{SRRA-R4.2}
```

**Proof.** First every eligible path has first odd source at least $M_B$.
If that source $v<M_B$ occurred at time $i$, survival forces $i\ge138$,
whereas $y\le F_B$ and $y>\theta x$ force $x<F_B/\theta<2^{37}$.
Its preceding all-even prefix gives $x=2^iv\ge3\cdot2^{138}$,
a contradiction. Thus $x\ge M_B$.
By R2, $\mu\le(1+\delta)m$ and $m\le U_* /(1-\delta)$, so
$m>(4/5)977>3^6$ and $m<96079<M_A$. Its canonical initial bit is odd.
The complete actual future from $m$ reaches two at $t\le240$; let $v$
be its odd count. Then $3^v m<2^{t+1}\le2^{241}<3^{153}$ implies
$v\le146$. The observed suffix survives and is part of this same future,
so $R\le146$ and $a\ge160$. In particular $k>0$ and $3\nmid m$.
Also $y\le F_A$ and $x<F_A/\theta$.
For the future from $y$ to two, let $d=t-\ell$ and let $w$ be its odd count.
Then $2^{d+1}=3^wy+\rho_{\rm after}\ge y>\theta x\ge\theta M_B>2^{21}$.
Hence $d\ge21$ and $\ell\le219$. Conversely
$y\le(3/2)^\ell(m+1)-1$ would give $y<1650000$ if $\ell\le7$,
contradicting $y>\theta M_B>2250000$. Thus $\ell\ge8$.
The canonical word begins $11$, now both observed, so $m\equiv3\pmod4$.
Together with $3\nmid m$ this proves the residues. ∎

**Compute Support.** In addition to the imported recovery premises, the
[locked-row receipt](../../../../../../data/sr-locked-rows/verification.json)
covers every integer $3\le m\le99476$, $m\equiv7,11\pmod{12}$;
its saved first rejection has $j_m\le129$. R4 pays this entire carrier.
R3 still requires $j_m\le h$; $h\ge129$ is sufficient, not necessary.
The [saved-data verification](../../../coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/analysis/verification.json)
checks the scoped transfer analysis. No optimum or complete quarter-alignment
exclusion follows: both $j_m>h$ and correctly directed covered rows remain.

<a id="srra-r5"></a>
## SRRA-R5 — Disjoint forced-pair correction bound

**Status:** Proved. This result applies to any actual positive integer prefix
of length $j$ with $p$ odd sources, each at least a real $M>0$.

**Bound Result.** Put $r=\max(0,p-\lceil j/2\rceil)$,
$A_M=1+1/(3M)$ and $P_M=1+5/(9M)$. Its exact correction product obeys

```math
C_{\rm pre}=\prod_{\text{odd sources }v}\left(1+\frac1{3v}\right)
\le A_M^{p-2r}P_M^r,\qquad
\frac{P_M}{A_M^2}=1-\frac{M+1}{(3M+1)^2}<1.
\tag{SRRA-R5}
```

**Proof.** Partition positions into adjacent boxes and a possible final
singleton. At most $\lceil j/2\rceil$ odd sources can occur without a
second odd in a box, so at least $r$ disjoint boxes have pattern $11$.
For such a box beginning at $v$, its two actual factors multiply to
$(1+1/(3v))(1+2/[3(3v+1)])=1+5/(9v)\le P_M$.
Assign exactly $r$ pairs and bound the remaining $p-2r$ factors singly.
The displayed ratio is direct algebra. ∎

**Discussion.** This refines the one-path correction product of
[SR03-REC1](SR03-native-recovery-results.md#sr03-rec1); it supplies no second
independent correction resource.

<a id="srra-r6"></a>
## SRRA-R6 — A specified peak tail limits every native attachment

**Status:** Proved conditional on the imported finite recovery premises.
The prescribed tail is the actual $80$-step, $60$-odd trajectory from
$m_*=2237467$ to $F_B$. Consider a common-context path whose final 80 steps
are exactly that tail, so its prefix has length 405 and weight 246.
Put $A_A=1+1/(3M_A)$, $A_B=1+1/(3M_B)$,
$H_B=(1+5/(9M_B))/A_B^2$, and

```math
C_{\rm tail}=\frac{2^{80}F_B}{3^{60}m_*},\quad
\kappa_{\rm pair}=\frac\theta g
 (C_{\rm tail}A_B^{87}A_A^{159}H_B^{43}-1),\quad
\kappa_{87}=\frac\theta g(C_{\rm tail}A_B^{87}A_A^{159}-1)<\frac13.
\tag{SRRA-R6.1}
```

**Bound Result.** Every such native attachment satisfies

```math
\delta\ge1-\kappa_{\rm pair}>1-\kappa_{87}>2/3.
\tag{SRRA-R6.2}
```

**Proof.** Any odd source below $M_B$ has a completed future with odd count
$v$ satisfying $3^{v+1}\le3^v m<2^{349}<3^{221}$, hence $v\le219$.
Thus every eligible path's first 87 odd sources are at least $M_B$.
For the selected endpoint $F_B>F_A$, every preceding odd source is at least
$M_A$, since an earlier smaller source would have future maximum at most $F_A$.
The prefix therefore has 87 factors with floor $M_B$ and 159 with floor $M_A$.
Its length and weight force $246-\lceil405/2\rceil=43$ disjoint $11$ boxes.
For two $M_B$ factors their paired bound is $A_B^2H_B$. For two $M_A$
factors the ratio $H_A=1-(M_A+1)/(3M_A+1)^2$ is less than $H_B$.
For the possible pair crossing the 87th odd source, its first source is
at least $M_B$, so its product is at most $A_B^2H_B\le A_BA_AH_B$.
Consequently $C_U\le A_B^{87}A_A^{159}H_B^{43}$, without double counting.
The exact identity $\xi/x=\theta(C_UC_{\rm tail}-1)/g$ yields
$0<\xi/x\le\kappa_{\rm pair}<\kappa_{87}<1/3$, proving R6.2. ∎

**Compute Support.** The fixed native tail and strict rational comparison
$\kappa_{87}<1/3$ have the
[independent fixed receipt](../../../coordination/rounds/sr04/2026-11-19-sr04-JASPER4-02-files/independent-fixed-summary.json)
and the integration replay. The conditional recovery premises retain their
finite domains. This does not establish an incoming prefix, cover every route
to $F_B$, or turn the discarded inverse-beam branches into an exclusion.

<a id="srra-r7"></a>
## SRRA-R7 — Reciprocal alignment budget on a native phase plateau

**Status:** Proved. Extend the actual orbit beyond $n$, and write
$|E|=2^Le$ with $e\ge1$ odd. For its sliding windows let $\delta_j$ use
the actual window root at $x_j$.

**Bound Result.** For $0\le j\le L$, the window still has weight $u$.
Its shared prefix $U_j$ at $x$ and $y$ has weight $r_j$ and numerator
$\rho_j$. Then

```math
\frac1{\delta_j}-\frac1{\delta_0}
=\frac{g\rho_j}{3^{r_j}|E|},\qquad
r_j>0\Longrightarrow
0<\frac1{\delta_j}-\frac1{\delta_0}
\le\frac ge2^{j-L}(2^{-r_j}-3^{-r_j})\le\frac{g}{6e}.
\tag{SRRA-R7}
```

The gain is zero if $r_j=0$.

**Proof.** The parities at the two endpoints agree exactly through $L$
steps; window weight changes by incoming minus outgoing parity.
For $j\le L$, the difference has magnitude $3^{r_j}|E|/2^j$, while
$x_j=(3^{r_j}x+\rho_j)/2^j$, proving the identity.
Odd positions in a length-$j$, weight-$r$ word obey $p_i\le j-r+i$,
so $\rho_j\le2^{j-r}(3^r-2^r)$. Finally
$2^{-r}-3^{-r}\le1/6$ for integer $r\ge1$ and $j\le L$.
All these fixed-count windows remain eligible: their sources cannot be 1 or 2,
and their endpoints exceed $\theta$ times their sources; invariance of
$\{1,2\}$ then precludes an intermediate basin entry. ∎

**Discussion.** This is one contiguous fixed-count plateau. Its bound cannot
be summed across intervening count-changing windows without a further argument.

<a id="srra-r8"></a>
## SRRA-R8 — Native unit-depth excursions fix the direction of alignment

**Status:** Proved conditional on inherited SRSM-R6 for the favorable-return
nonclosure step. The adverse branch does not require that exclusion.
Start with a descending eligible window $X>Y=T^n(X)$, $E=X-Y>0$.
Let $X_t=T^t(X)$, $Y_t=T^t(Y)$, and $u_t$ its sliding-window odd count.
A unit-depth return of length $k=r+2$ means $u_0=u_k=u$ and every
interior count is either always $u-1$, or always $u+1$.
The paired prefixes are respectively $1U0,0U1$ or $0U1,1U0$.
For the common middle word $U$, let $r=|U|$, $v=|U|_1$,
$R_U=\rho(U)$, and

```math
N=3^{v+1},\quad H=2^{r+2},\quad
\eta=3^v+2R_U,\quad\zeta=6R_U+2^{r+1},\quad d=\zeta-\eta.
\tag{SRRA-R8.1}
```

Then both returned windows are descending, and

```math
\begin{array}{c|ccc|c}
\text{interior count}&X_k&Y_k&E_k&\delta_k/\delta_0\\
u-1&(NX+\eta)/H&(NY+\zeta)/H&(NE-d)/H&
(1-d/(NE))/(1+\eta/(NX))<1\\
u+1&(NX+\zeta)/H&(NY+\eta)/H&(NE+d)/H&
(1+d/(NE))/(1+\zeta/(NX))>1
\end{array}
\tag{SRRA-R8.2}
```

**Proof.** The native mismatch orientations follow from
$u_{t+1}-u_t=\mathbf1_{Y_t\text{ odd}}-\mathbf1_{X_t\text{ odd}}$.
The two affine numerators give R8.2. Also
$R_U\ge3^v-2^v$ and $r\ge v$ imply
$\zeta-2\eta=2(R_U+2^r-3^v)\ge0$, so $d\ge\eta>0$.
It remains to prove positivity of $NE-d$ for the favorable case.

If $r=0$, native prefixes $10,01$ force $E\equiv3\pmod4$ and
$E_k=(3E-1)/4>0$. If $r\ge1$, after departure put
$A_0=(3X+1)/2$, $B_0=Y/2$ and $Z_i=(3B_i-A_i)/2$ along the common
middle. Its initial value $Z_0=-(3E+1)/4$ is a negative integer.
Each common branch sends $Z_i$ by that same affine branch. The next pair
still has equal parity until the final middle step, so integrality forces
these first $r-1$ branches to be actual parity branches of the negative
integer $Z_i$. At the last step the pair has opposite parity; $Z_r$ is a
negative nonintegral half-integer, hence $Z_r\le-1/2$. The actual exit
orientation gives $E_k=-Z_r-1/2\ge0$. Equality would be a positive native
485/306 closure, excluded by SRSM-R6. Thus $E_k>0$ and the favorable
ratio is strictly below one. This auxiliary negative path is not part of
the positive population and assumes no negative-orbit convergence theorem.

For the adverse case $NE+d>0$ directly. Its ratio exceeds one precisely
when $Y/X>\eta/\zeta$, true since $\eta/\zeta\le1/2<\theta<Y/X$.
For completeness, when $r\ge1$ the same native argument applied to
$A_0=X/2$, $B_0=(3Y+1)/2$, $Z_i=(3A_i-B_i)/2$ starts at the positive
integer $(3E-1)/4$ and forces $r-1$ actual auxiliary branches and one
opposite-parity final branch. The returned count-$u$ windows are eligible
by the same fixed-count survival argument as R7. ∎

**Compute Support.** Only the favorable equality case imports
[SRSM-R6](SR01-small-row-results.md#srsm-r6). No finite sample proves this
quantified law. Interior count-307 windows are ascending ($3\theta>1$);
the descending assertion concerns the returned window. No deeper excursion,
freely chosen auxiliary word, actual favorable exit, or repeatable gain is
supplied merely by the formulas.

## Native illustration and open boundary

ONYX's actual $(x,y)=(11750041759,11738036600)$ has 485 steps, 306 odd
sources, minimum 445753855 at step 439, first descent at 121, and
$\delta\approx0.999995306894771$. Its alignment bonus is only
$6.770735528\cdot10^{-6}$ bits. It establishes small-source occupancy below
$B=78533882356$, not strong alignment. Its trajectory also supplies
$(15666722345,15650715466)\to(11750041759,11738036600)$ under a two-step
305 excursion, and
$(24757289630,24731994809)\to(18567967223,18548996107)$ under a two-step
307 excursion. These are exact native examples of R8, not optimality claims.
[Saved paths](../../../coordination/rounds/sr04/2026-11-19-sr04-ONYX4-02-files/delay-witnesses.json)
and the integration replay preserve their evidence.

Neither this file nor the illustrated gains establish strong-alignment
attainment, its global optimum, or a distribution law. The certificate leaves
both insufficient native history and correctly directed covered-row attainment
open. The selected-tail result does not supply its incoming prefix. Unit-depth
gains do not establish accumulation across deeper or repeated excursions.

## Source and review map

The [lead selection and full disposition map](../../../coordination/rounds/sr04/2026-11-20-sr04-AGATE4-03-prop.md#5-single-disposition-map--all-five-wave-2-returns)
preserve absorbed, source-only and pruned work. R1–R4 derive from QUARTZ4/02;
R5 from AGATE4/02; R6 combines JASPER4/02 with ONYX's first-87 consequence
and R5; R7–R8 derive from TOPAZ4/02. ONYX owns the native examples.
[QUARTZ's phase cross-review](../../../coordination/rounds/sr04/2026-11-20-sr04-QUARTZ4-04-rev.md)
accepts the selected phase scope. Exact source pins, independent assembly
review, fixed verification and adoption are recorded in the integration receipt.
