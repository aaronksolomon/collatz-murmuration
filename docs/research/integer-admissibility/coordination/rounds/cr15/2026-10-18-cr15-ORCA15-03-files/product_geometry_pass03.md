# ORCA15 support — balanced product geometry on the binary native lattice

Author: internal support `product_geometry` to the continuing ORCA15 lineage.
Date: 2026-10-18 (America/Los_Angeles).
Status: analytic candidate with complete proof below; **independent semantic review required**. No reserved identity is claimed, and this file is not independently published.
Remit: attempt exact ordinary product on the same physically admitted native/PIN/moment assignment, retaining a serious alternative after a failed route.
Source baseline: ORCA15/02 at commit `d67f0899999048e320691319b033a497433fac49`, work blob `851bcb2023128eed9896c7ede5bde81fd57f2e26`, especially UF2 §5 and PD1 §6; adopted AOP-R53/R55/R56/R60/R61 at results blob `7726e50008a7e30f054a41757f4dc0953fee2a10`; IAHS-R6 at results blob `d145e31d753c730af493dec72ab7d0a69198e6a2`. Current contract and CPR1/08 were read from `cr15_pass03`.
Resource record: source inspection, analytic derivation and document operations only. No numerical run, search panel, Lean/Lake, installation or external job was used.

## 1. Orientation and strongest outcome

The main new candidate is **BFS1**, a binary-word strengthening of UF2. On every qualifying original binary word, it constructs two ordinary integer assignments that jointly retain native valuations, depth-$K$ incoming PINs, exact moment, all stated source/terminal/past physical bounds and basin, the frozen assigned root, and **AOP-R53 displacement compensation**. Both assignments also satisfy an independently selectable extra product precision, and their exact ordinary products lie on opposite sides of one.

Thus R53 and extra product digits can be paid on the **same** two integer assignments as the product straddle. This is not an exact-product construction: both displayed products are explicitly unequal to one. No integer intermediate-value assertion is made. The theorem is uniform over its declared binary word sector, without a height ceiling, gcd or determinant-primality assumption. Higher exponent alphabets remain outside BFS1, though the first-digit transversality lemma below applies more broadly.

The proof first balances two exponent-group sums and one linearized product functional by finite-dimensional rounding. It then pays product digits on a transverse two-coordinate line. A second two-coordinate move changes the real product sign while preserving those digits. Every correction preserves both group sums, so the compensation bound survives. The quantitative constants are deliberately conservative; no optimization is claimed.

An earlier serious route, reduced outside numerator/denominator height, gives a valid cap-dependent arithmetic repair bound but becomes automatic for already attached complementary true intervals. Its exact failure and remaining scope are recorded in §8.

## 2. BFS1 — statement, inherited interfaces and scope

Use the source-local CR14/ORCA15 notation: the original canonically rooted cyclic exponent word is $e=(e_j)_{j<u}$; $n=\sum_j e_j$; $D=2^n-3^u$; $q$ is its positive rational periodic profile; $L_j$ are its original heights; $M$ is its mechanical root; and $U_j=2^{L_j+1}M$ are its original physical caps. These are the same word and phase labels throughout.

Fix integers $K\ge1$ and $m\ge0$, a real basin threshold $T\ge1$, and assume

```math
e_j\in\{1,2\},\qquad u\ge\max\{12,K+1\},\qquad
0<\eta:=n-u\log_2 3\le1.
```

The abbreviations in this note are local:

```math
\kappa:=\frac1{3(2^\eta-1)},\qquad
\zeta:=3^K,\qquad h:=3^m,\qquad N_*:=\zeta h,
\qquad B_*:=2^{16}N_*.
```

Assume the sufficient physical threshold

```math
\boxed{\kappa>T+2^{36}4^K N_*.} \tag{BFS1.1}
```

Then there are two vectors $x^-$ and $x^+$ of ordinary integers on this original indexed word with all of the following properties on each vector:

1. Every source and its actual outgoing terminal is positive, odd and prime to three. Its outgoing valuation is the original $e_j$.
2. The source at phase $j$ is in the original native/PIN class
   $x_j\equiv q_j\pmod{d_j}$, where $d_j=\zeta2^{e_j+1}$.
3. The exact first moment is zero: $\mathcal M(x)=\sum_j((3x_j+1)/2^{e_j}-x_j)=0$.
4. Every source, outgoing terminal, and reconstructed original depth-$K$ past state is above $T$ and below its own original physical phase cap.
5. The assigned root is the same fixed integer $a_0<q_0\le M$ in both vectors, where $a_0$ is the greatest integer in the phase-zero class strictly below $q_0$.
6. The total reference displacement satisfies $|\sum_j(x_j-q_j)|\le6\zeta$, and

```math
\frac{\min(P_+,P_-)}{\max(P_+,P_-)}\ge\frac{39}{41},
\qquad
P_\pm=\sum_j\bigl(\pm(x_j-q_j)\bigr)_+.
\tag{BFS1.2}
```

   In particular, the AOP-R53 compensation inequalities hold for every common positive box enclosing the vector and $q$.
7. The same rational product $\Pi(x)=2^{-n}\prod_j(3+1/x_j)$ obeys

```math
\Pi(x^-)\equiv\Pi(x^+)\equiv1\pmod{3^{K+m}},
\qquad \Pi(x^-)>1>\Pi(x^+).
\tag{BFS1.3}
```

   Congruences of these rational numbers are in $\mathbb Z_3$; their denominators are three-units.
8. Every source satisfies $|x_j-q_j|\le B_*$. Each displayed assignment has at least two false indexed joins.

**Retained qualifications.** The oldest depth-$K$ past state need not be a three-unit. Applying the construction with $K+1$, its threshold, and $u\ge K+2$ pays the extra digit for every state of the demanded depth-$K$ history. The stronger cap $M$ is asserted only for the assigned phase-zero source. Other reconstructed occurrences with phase label zero retain the physical cap $U_0=2M$. Distinctness, overlap agreement between reconstructed histories, many true joins, the full determinant endpoint, and least period are not supplied. Both displayed products are nonunit, and there is no exact-product ordinary integer claim.

**Inherited interfaces actually used.** ORCA UF2 V4 gives

```math
q_j>\kappa,\qquad U_j-q_j\ge\kappa,\qquad q_0\le M.
\tag{BFS1.4}
```

Its V10 gives the original backward propagation formula, with error amplification at depth at most $K$ bounded by $4^K$ in this binary sector. The native/PIN CRT class and its ordinary reconstruction proof are also imported. The old UF2 positive parameter direction is not a premise of the new construction.

## 3. Two analytic estimates for the same product potential

Write $q_{\min}=\min_jq_j$. The source reference identity gives

```math
\sum_j\log\left(1+\frac1{3q_j}\right)
=\eta\log2=\log\left(1+\frac1{3\kappa}\right).
```

Since $\log(1+s)\ge s/(1+s)$ for $s\ge0$,

```math
\sum_j\frac1{q_j}
\le\left(3+\frac1{q_{\min}}\right)
\log\left(1+\frac1{3\kappa}\right)
\le\frac2\kappa.
\tag{BFS1.5}
```

The last loose bound uses $q_{\min}\ge1$ and $\log(1+s)\le s$. Consequently
$\sum_jq_j^{-3}\le2/(\kappa q_{\min}^2)$.

Let

```math
f(v)=\log(3+1/v),\qquad
\omega(v)=\frac1{v(3v+1)},\qquad
H(x)=\sum_j\omega(q_j)(x_j-q_j).
```

The function notation $\omega(v)$ here denotes only the explicit derivative weight; it is not a new conserved resource or an IA mechanical-loss weight. AOP-R55's exact Taylor identity gives

```math
\log\Pi(x)=-H(x)+\mathcal C(x),\qquad \mathcal C(x)\ge0.
```

If $|x_j-q_j|\le B\le q_{\min}/2$ and $q_{\min}\ge2$, then all points in the integral remainder are at least $q_j/2\ge1$. For $v\ge1$,

```math
f''(v)=\frac{6v+1}{v^2(3v+1)^2}
\le\frac7{9v^3}.
```

Integrating the factor $1-s$ and using BFS1.5 gives the convenient uniform bound

```math
0\le\mathcal C(x)\le\frac{8B^2}{\kappa q_{\min}^2}.
\tag{BFS1.6}
```

This is the same product curvature as AOP-R55. The reciprocal-sum normalization avoids importing a height ceiling or a global ratio bound among the reference states.

## 4. Integer rounding with balanced masses and a small first variation

Let $G_1=\{j:e_j=1\}$ and $G_2=\{j:e_j=2\}$, with sizes $p$ and $r$. Then $p+r=u$, $n=p+2r$, and

```math
p\ge4,\qquad r-p\ge3. \tag{BFS1.7}
```

Indeed $\log_2 3<5/3$ and $\eta\le1$ give $p>u/3-1\ge3$. Also $\log_2 3>19/12$, verified by $3^{12}=531441>524288=2^{19}$, gives $r-p>(u/6)\ge2$. Both counts are integers. In particular, each exponent group has a nonroot coordinate available.

Choose $a_j$ as the greatest integer in the original native/PIN class strictly below $q_j$. Put

```math
d_j=\begin{cases}4\zeta,&j\in G_1,\\8\zeta,&j\in G_2,\end{cases}
\qquad \theta_j=\frac{q_j-a_j}{d_j}\in(0,1].
```

All coordinates will have the form $x_j=a_j+d_jk_j$, with $k_0=0$ fixed. The root is thereby frozen at $a_0<q_0$.

### 4.1 Compatible group totals

For any binary vector let $S_i(x)=\sum_{j\in G_i}x_j$. The moment equation is exactly

```math
\mathcal M(x)=0
\iff 2S_1(x)-S_2(x)+2p+r=0. \tag{BFS1.8}
```

Choose $S_1^*$ in the progression $S_1(a)+4\zeta\mathbb Z$ nearest to $S_1(q)$, so
$|S_1^*-S_1(q)|\le2\zeta$. Define $S_2^*=2S_1^*+2p+r$.

This second total belongs to $S_2(a)+8\zeta\mathbb Z$. To see compatibility, every seam of $a$ is an even multiple of $\zeta$, hence $\mathcal M(a)\in2\zeta\mathbb Z$ as in UF2. Thus
$2S_1(a)-S_2(a)+2p+r=4\mathcal M(a)\in8\zeta\mathbb Z$.

Set

```math
R_1=\frac{S_1^*-S_1(a)}{4\zeta},\qquad
R_2=\frac{S_2^*-S_2(a)}{8\zeta}.
```

These are integers. Since $q$ satisfies BFS1.8, both differences
$R_i-\sum_{j\in G_i}\theta_j$ equal the same number $\rho_*\in[-1/2,1/2]$.
Every vector attaining these two totals has zero moment and

```math
\left|\sum_j(x_j-q_j)\right|
=3|S_1^*-S_1(q)|\le6\zeta. \tag{BFS1.9}
```

### 4.2 A feasible real point with only three small displacements

Start with $k_j=\theta_j$ for $j\ne0$, and fix $k_0=0$. In each group choose one nonroot coordinate and add
$\rho_*+\theta_0$ if the root belongs to that group, or $\rho_*$ otherwise. This produces a real point $k^*$ meeting both integer group totals. Each nonroot parameter is in $[-1/2,5/2]$.

The corresponding state displacement is zero except possibly at the root and the two chosen coordinates. Its total absolute displacement is at most $32\zeta$: the root contributes at most $8\zeta$, and each chosen coordinate at most $12\zeta$. Hence its first variation $H_*$ satisfies

```math
|H_*|\le\frac{32\zeta}{3q_{\min}^2}. \tag{BFS1.10}
```

### 4.3 Extreme-point rounding

Intersect the box $[-16,16]^{u-1}$ of nonroot parameters with the two group-total equations and the equation $H=H_*$. The point just constructed proves this bounded polytope nonempty. Choose an extreme point. At most three coordinates can be strictly inside the box, because a nonzero perturbation in more than three such coordinates could satisfy all three homogeneous linear equations and contradict extremality.

All other parameters equal the integers $-16$ or $16$. The nonintegral parameters number at most three. In each group, their fractional parts sum to an integer because the group total is an integer. A group with any nonintegral parameter must therefore have at least two. Consequently all nonintegral parameters lie in one group, and there are either two or three. Round them to adjacent integers while preserving their sum; this changes each by less than one and keeps every parameter in the box. Both group totals stay exact.

Call the resulting ordinary integer vector $b$. At most three coordinates changed during rounding, each by less than $8\zeta$. Since $\omega(q_j)\le1/(3q_{\min}^2)$, BFS1.10 yields

```math
|H(b)|\le\frac{20\zeta}{q_{\min}^2},\qquad
|b_j-q_j|\le136\zeta. \tag{BFS1.11}
```

At least $u-4$ nonroot coordinates still have parameter $-16$ or $16$. At each of them

```math
|b_j-q_j|\ge60\zeta. \tag{BFS1.12}
```

These unchanged endpoints will ensure compensation even after four coordinates are allowed to move. This argument is an existence proof for a finite rational polytope and elementary rounding; no numerical optimization run was used.

## 5. The complete first-digit tangent criterion and a binary transverse pair

This section first records a more general dependent consequence of PD1. Let a fixed set $I$ of free phases vary in the native/PIN lattice, with all remaining phases held fixed. Write $a_j^{\mathrm{mom}}=3-2^{e_j}$ and $d_j=\zeta2^{e_j+1}$. A lattice difference $d_jk_j$ preserves moment exactly if

```math
\sum_{j\in I}a_j^{\mathrm{mom}}k_j=0. \tag{BFS1.13}
```

Put $\epsilon_j=(-1)^{e_{j-1}}$. PD1, or direct first-order expansion of the same rational product, gives

```math
\frac{\Pi(x+d k)-\Pi(x)}{\zeta}
\equiv-\sum_{j\in I}\epsilon_j2^{e_j+1}k_j\pmod3.
\tag{BFS1.14}
```

All vectors in question have $\Pi\equiv1\pmod\zeta$ because they agree with $q$ modulo $\zeta$.

If the predecessor parity is constant on $I$, BFS1.14 is zero on the entire exact-moment lattice: modulo three, $2^{e_j+1}\equiv a_j^{\mathrm{mom}}$. If phases $j,k\in I$ have opposite predecessor parity, the exact moment-null difference with parameter coefficients

```math
k_j=a_k^{\mathrm{mom}},\qquad k_k=-a_j^{\mathrm{mom}}
```

has first-digit slope

```math
2^{e_j+e_k+1}(\epsilon_j-\epsilon_k)\not\equiv0\pmod3.
\tag{BFS1.15}
```

Thus predecessor parity precisely classifies first-digit transversality on the full unbounded moment lattice with a fixed free set. Physical intervals can still remove the required residue class. This is not an independent product resource, and a constant first digit need not equal zero.

For BFS1, a **same-current-exponent** transverse pair exists away from the root. Let $t$ be the number of cyclic transitions $12$, equal to the number of transitions $21$. Current-exponent-two phases have predecessor-one and predecessor-two classes of sizes $t$ and $r-t$, with $r-t\ge r-p\ge3$. These give a nonroot pair unless $t=1$ and the root is the sole $12$ phase. In that exception, current-exponent-one phases have predecessor classes of sizes $1$ and $p-1\ge3$, and all are nonroot. A pair can then be taken there.

Choose such a pair $j,k$, with common current exponent $e_*$ and opposite predecessor parity. Let $d_* = \zeta2^{e_*+1}$. The family

```math
b(s)=b+d_*s(\mathbf e_j-\mathbf e_k)
```

preserves each group total, the root, and all native/PIN classes. The rational function
$F(s)=(\Pi(b(s))-1)/\zeta$ is defined throughout $\mathbb Z_3$, because every varying source stays a three-unit there. Its reduction modulo three is affine with unit slope by BFS1.14.

For every $m\ge0$ there is exactly one class $s_m\pmod{3^m}$ satisfying $F(s_m)\equiv0\pmod{3^m}$. This follows by the elementary induction
$F(s+3^v c)\equiv F(s)+3^v c F'(s)\pmod{3^{v+1}}$, since $F'(s)$ is a unit modulo three throughout this class. For $m=0$ take $s_0=0$. Choose the centered ordinary representative, with $|s_m|\le(h-1)/2$.

Set $\widehat b=b(s_m)$. It still satisfies the two exact group totals, and

```math
\Pi(\widehat b)\equiv1\pmod{\zeta h},\qquad
|\widehat b_j-q_j|\le140N_*,\qquad
|H(\widehat b)|\le\frac{24N_*}{q_{\min}^2}.
\tag{BFS1.16}
```

Indeed $d_*\le8\zeta$ and $|s_m|\le(h-1)/2$. The contribution to $|H|$ is at most $8\zeta h/(3q_{\min}^2)$ in addition to BFS1.11. The threshold BFS1.1 pays ordinary positivity and every physical gate for the centered representative; no positivity claim is inferred from its three-adic existence alone.

## 6. A nonroot smoothing pair near the actual reference minimum

There exist two nonroot phases with the same current exponent, reference values $q_{\mathrm{lo}}<q_{\mathrm{hi}}$, and

```math
q_{\min}\le q_{\mathrm{lo}}<q_{\mathrm{hi}}<2q_{\min},
\qquad q_{\mathrm{hi}}-q_{\mathrm{lo}}\ge q_{\min}/8.
\tag{BFS1.17}
```

To prove this, let $a$ be any phase attaining $q_{\min}$. BFS1.1 implies $q_{\min}>16$. The outgoing exponent at $a$ is one, since exponent two would lower this value. The two preceding exponents are both two: a preceding one would contradict minimality immediately, and a preceding pattern $12$ would give
$q_a=(9q_{a-2}+5)/8>q_{a-2}$.

The two preceding sources therefore are

```math
q_{a-1}=\frac{4q_{\min}-1}{3},\qquad
q_{a-2}=\frac{16q_{\min}-7}{9}.
```

If neither is the assigned root, they are a suitable exponent-two pair; their separation is $4(q_{\min}-1)/9\ge q_{\min}/3$.

If the root is one of those two phases, use an exponent-one pair beginning at $a$. If $e_{a+1}=1$, use $a,a+1$. Otherwise $e_{a+1}=2$ and
$q_{a+2}=(9q_{\min}+5)/8$. Its exponent must be one, since another two would give $q_{a+3}=(27q_{\min}+23)/32<q_{\min}$. Use $a,a+2$. These phases are disjoint from the two preceding positions because $u\ge12$. Both choices satisfy BFS1.17.

For $v\ge1$,

```math
-\omega'(v)=f''(v)\ge\frac3{8v^3}.
```

Integrating across BFS1.17 gives

```math
\omega(q_{\mathrm{lo}})-\omega(q_{\mathrm{hi}})
\ge\frac{3}{512q_{\min}^2}
>\frac1{256q_{\min}^2}. \tag{BFS1.18}
```

The choice uses an actual reference minimum only to locate two perturbation coordinates. It does not reroot the original word or replace its assigned root gate by a minimum-root convention.

## 7. Finish BFS1: signs, compensation, caps and growing precision

Let the pair in §6 have current exponent $e_{\mathrm{s}}$ and native/PIN step $d_{\mathrm{s}}=\zeta2^{e_{\mathrm{s}}+1}$. Set

```math
A_*:=4096\,d_{\mathrm{s}}h,
\qquad v:=A_*(\mathbf e_{\mathrm{lo}}-\mathbf e_{\mathrm{hi}}),
\qquad x^+=\widehat b+v,\quad x^-=\widehat b-v.
```

The notation $x^+$ here means the vector with product below one, matching BFS1.3; it does not mean every reference displacement is positive. Both moves preserve the two group sums, the root, native/PIN classes, and product modulo $\zeta h$, since their coordinate changes are multiples of $\zeta h$. The bounds are

```math
|x_j^\pm-q_j|\le140N_*+32768N_*
<2^{16}N_*=B_*.
```

By BFS1.18, $A_*\ge16384N_*$ and

```math
H(x^+)\ge\frac{40N_*}{q_{\min}^2},\qquad
H(x^-)\le-\frac{40N_*}{q_{\min}^2}.
\tag{BFS1.19}
```

BFS1.1 implies $B_*<q_{\min}/2$, and BFS1.6 gives

```math
\mathcal C(x^\pm)
\le\frac{8B_*^2}{\kappa q_{\min}^2}
<\frac{N_*}{8q_{\min}^2}.
```

Indeed the coefficient ratio is less than
$2^{35}/(2^{36}4^K)\le1/8$. Hence
$\log\Pi(x^-) >0$ and $\log\Pi(x^+)<0$ by BFS1.19. This proves the exact product signs without an integer intermediate-value inference.

Only the Hensel pair and the smoothing pair can alter the endpoint coordinates counted in BFS1.12. At least $u-8\ge4$ remain unchanged, so

```math
P_++P_-\ge60\zeta(u-8)\ge240\zeta,
\qquad |P_+-P_-|\le6\zeta.
```

This proves BFS1.2. To verify the AOP-R53 box condition, any common positive box $[m_*,M_*]$ enclosing $x^\pm$ and $q$ contains $q_{\min}$ and its exponent-one successor $(3q_{\min}+1)/2>3q_{\min}/2$. Thus $m_*/M_*<2/3$, and

```math
\frac{m_*(3m_*+1)}{M_*(3M_*+1)}<\frac23<\frac{39}{41}.
```

Both required compensation inequalities follow. No separate scalar conservation is being claimed for the imposed near-zero total displacement: it is a construction device, while the two exact group totals jointly imply the one original moment.

Finally, BFS1.1 is stronger than $\kappa>T+3\,4^K B_*$. The source and outgoing error bounds, and the backward error bound $4^K B_*$, therefore fall strictly inside BFS1.4's basin and cap margins exactly as in UF2 V9–V10. The central classes give ordinary native histories. The root remains $a_0<q_0$, so all joins cannot close. A single false join is impossible because the sum of the seams is the zero first moment. This proves the false-join claim and completes BFS1.

### 7.1 A growing-depth and growing-product-precision corollary

On the upper-convergent sector $0<\eta<1/u$, the source lower bound is $\kappa>u/3$. Thus it is sufficient that

```math
u>6T,\qquad
12^K3^m\le\frac{u}{3\cdot2^{38}},\qquad
u\ge\max\{12,K+1\}.
\tag{BFS1.20}
```

The right side in BFS1.1 is then below $u/6+u/12=u/4<\kappa$. In particular one may take $K=m=\lfloor\log_{36}(u/(3\cdot2^{38}))\rfloor$ once that integer is at least one and the proper-depth condition holds. Both depths tend to infinity along the inherited infinite upper-convergent word supply. Product precision is $K+m$, and native incoming precision is $K$. Applying the extra oldest-state digit changes the paid $K$ and its factor $12^K$; it is not free.

The nonempty supply is inherited from UF2's upper-convergent binary mechanical/grouped words. These supplied words are not asserted to survive every adopted word-level exclusion. BFS1 is pointwise over every canonical binary word satisfying its displayed conditions, including any otherwise surviving word in that conditional sector. No prime determinant or primitive-word supply is invented.

### 7.2 Exact remaining arithmetic boundary

The two exhibited products are unequal to one. Finite congruences, even with both depths growing along changing words, do not identify an ordinary product-one point at a fixed word. The threshold deteriorates as $m$ grows at fixed $u$; an infinite local limit cannot be taken while silently retaining its finite physical interval. The construction supplies neither one actual deterministic cyclic continuation nor agreement among separately reconstructed pasts.

The genuinely strengthened conjunction relative to UF2 is R53 compensation plus extra product congruences together with both integer product signs. AOP-R60's necessary extrema remain valid and cannot reject the entire displayed native/moment/physical carrier merely by claiming all its products lie strictly on one side of one. A further predicate may delete these witnesses; its target inclusion and same-assignment attainment must be proved separately. This does not make the exact product fiber nonempty.

## 8. Serious alternative: reduced outside product height and its exact failure

Freeze the same ordinary native outside blocks, and reduce their terminal/start product ratio to $A/B$ with positive coprime integers $A,B$. Let the free blocks have positive integer starts $r_i$ and terminals $z_i$. Exact product requires

```math
A\prod_i z_i=B\prod_i r_i.
```

Therefore $A\mid\prod_i r_i$ and $B\mid\prod_i z_i$. If their original strict physical bounds are $r_i<U_i^{\mathrm{in}}$ and $z_i<U_i^{\mathrm{out}}$, necessarily

```math
A<\prod_iU_i^{\mathrm{in}},\qquad
B<\prod_iU_i^{\mathrm{out}}. \tag{BFS1.21}
```

For a common cap $U>1$ and $s$ free blocks this gives
$s>\log(\max(A,B))/\log U$. The bound can reject an integer repair even when a real log-product correction is small. It is a dependent divisibility consequence of the same product equation, absorbed by a full exact completion classification such as AOP-R56 on its two-free-block domain. No independent prime budget is claimed.

**Why this does not reject an attached target outside.** If the unchanged outside consists of the actual complementary true intervals between the free original blocks, each interval's product ratio telescopes to its terminal/start ratio. Its terminal carries the same original phase and cap as a next free entrance; its start carries the phase and cap of a preceding free terminal. Cancelling common factors can only decrease the reduced numerator and denominator. Thus BFS1.21 is already automatic from those true outside intervals and their physical caps.

For an extensively broken assignment such as a generic UF2 carrier, the unchanged outside need not telescope into these complementary true intervals. Then large reduced height can obstruct a particular low-arity repair. To turn that observation into a uniform repair obstruction, one must prove a reduced-height lower bound on the same admitted outside family. No such lower bound has been established here, and close-row prime connectedness PB1 does not supply it. A true cycle has precisely the internal telescoping that defeats the coarse bound.

This exports the smallest failed implication: “large ordinary values force enough uncancelled outside numerator/denominator mass to violate the free caps.” Actual true joins can cancel that mass. The remaining refinement would have to localize required divisors into the actual native intervals or constrain cross-block prime cancellation in a target-required way; simply measuring reduced height cannot do so.

## 9. Comparison, review targets and exact handoff

| Baseline | Relationship to this candidate | What is still unpaid |
|---|---|---|
| ORCA UF2 | BFS1 specializes to binary words but adds R53 and arbitrary afforded extra product precision on the same two product-straddling integer vectors; the all-bounded-alphabet result remains broader in alphabet | Exact product, actual overlap, distinctness, stronger occurrence-root caps |
| ORCA PD1 | §5 classifies first-digit variation over the entire exact-moment tangent lattice for a fixed free set; same-current binary pairs preserve the additional construction totals | Higher singular branches and ordinary equality |
| AOP-R53/R55 | Compensation and the one convex product potential are used once; BFS1.5 normalizes its curvature without a height bound | A new exact product point or a target-required rejection |
| AOP-R56/R60 | Their fixed-outside completion and native selector theorems remain exact; neither is superseded by a congruence/sign construction | A uniform union-of-fibers obstruction |
| AOP-R61 | The false-join statement uses only root mismatch and moment; no unconditional three-break floor is asserted | Its own stronger two-break hypotheses remain separate |
| IAHS-R6 M10/M11 | Adopted selected binary families already pay moment, balanced displacement, distinctness and long true blocks with growing congruences; BFS1 adds arbitrary qualifying binary-word scope and the displayed joint extra-product-digit straddle | No transfer of their distinctness or long joins into BFS1 |
| BISON PINDIG1 and other CR15 selected families | Finite product lifting is not first discovered here; §5 gives a word-uniform binary transverse pair and BFS1 adds compensated real straddling within the same physical assignment | No transfer of selected nonbinary families, prime labels or true-block densities |

Required noncoauthor review should concentrate on: the three-constraint rounding and conservation of integer group totals; the same-current transverse pair after freezing the root; the nonroot pair near $q_{\min}$; the simultaneous treatment of product digits and real signs; the cap/oldest-state/occurrence-root qualifications; and comparison to the adopted selected-family conjunctions. Author rereading and constant algebra are not independent acceptance.

The exact constructive successor is an ordinary product-one point in the compensated physical native/PIN carrier, or a new obstruction that controls its union while the original word and actual outside vary. BFS1 makes the previously unpaid R53 conjunction available uniformly in the binary sector. It does not make the last equality automatic.
