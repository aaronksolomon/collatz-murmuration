# Cap-Tower First-Return Results

**Date:** 2026-07-27  
**Status:** Active proved-results layer with explicit conjectural boundary  
**Scope:** Coprime cap descent and first-return geometry; weighted noncoprime energy  
**Governing work ledger:** [`cap-tower-first-return-work.md`](cap-tower-first-return-work.md)  
**Initial proof audit:** [`cap-tower-first-return-proof-audit.md`](cap-tower-first-return-proof-audit.md)

**IA-05 local theory audit:** [`ia05_local_theory_audit.md`](../../../../working_data/ia05_theory_push_20260727/ia05_local_theory_audit.md)

This file follows
[`docs/research/results-file-standard.md`](../../results-file-standard.md),
including its stable-label, status, scope, derivation, and reusable
named-subresult rules.

## 1. Setting and imports

For CTF-R1 through CTF-R3, fix a coprime positive-determinant row

```math
D=2^n-3^u>0,\qquad \gcd(n,u)=1,
```

with canonical bridge operator

```math
(\mathsf A_a^{\mathrm{br}}x)_t
=2^{a_t+1}x_{t+1}-3x_t.
```

Let $L$ be a canonically rooted legal temporal height profile with
$\min_tL_t=0$,
$H=\operatorname{ht}(L)$, and

```math
v_t^{\mathrm{temp}}(L)=2^{H-L_t}.
```

Import the canonical dense repayment:

```math
\mathsf A_a^{\mathrm{br}}\eta=v^{\mathrm{temp}}(L),
\qquad
\eta_t>0,
\qquad
\nu_2(\eta_t)=H-L_t.
```

Also import the cyclic-cokernel character
$\operatorname{Char}_a$:

```math
\operatorname{Char}_a(\mathsf A_a^{\mathrm{br}}x)=Dx_0,
\qquad
q\in\mathsf A_a^{\mathrm{br}}\mathbb Z^u
\iff
D\mid\operatorname{Char}_a(q).
```

For $0\le k\le H$, define the family-local cap source

```math
\operatorname{Cap}_k(L)
=
\sum_{r=0}^k
2^r\mathbf 1_{\{H-L=r\}}
=
v^{\mathrm{temp}}(L)\mathbf 1_{\{H-L\le k\}}.
```

For $1\le h\le H$, let

```math
\operatorname{comp}_{\mathrm{temp}}(h)
=
\#\{\text{cyclic temporal components of }\{t:L_t\ge h\}\}.
```

These two symbols are local to the CTF family.

The exact canonical imports are:

- the cyclic character and cokernel criterion from
  [`IA-R1`](../canonical-results-consolidation/family-drafts/ia-r1-cyclic-transfer-and-obstruction-results.md);
- legal layers, positive Green geometry, and shifted-boundary coarea from
  [`IA-R2`](../canonical-results-consolidation/family-drafts/ia-r2-legal-transfer-boundary-and-green-results.md);
- positive dense repayment, exact valuations, top peel, and noncoprime sheet
  energy from
  [`IA-R3`](../canonical-results-consolidation/family-drafts/ia-r3-integral-repayment-and-sheets-results.md);
- the conditional closest-row grammar from
  [`IA-R5`](../canonical-results-consolidation/family-drafts/ia-r5-low-height-span-and-localization-results.md);
- and the zero-bridge nontrivial-cycle exclusion from
  [`CRF-F7`](../constrained-rho-families/constrained-rho-families-results.md).

All imports have **Imported proved** status on the exact branches cited
below; no conjectural canonical claim is used in a CTF proof.

## CTF-R1. Exact cap descent and modular cap determination

**Status:** Proved.

For $1\le h\le H$, put

```math
e^{(h)}=\mathbf 1_{\{L\ge h\}},
\qquad
s^{(h)}=v^{\mathrm{temp}}(L)e^{(h)},
\qquad
\widetilde L=L-e^{(h)}.
```

Then $\widetilde L$ is legal, has height $H-1$, and has dense source

```math
v^{\mathrm{temp}}(\widetilde L)
=\frac{v^{\mathrm{temp}}(L)+s^{(h)}}2.
```

The following conditions are equivalent:

```math
\begin{aligned}
&D\mid\operatorname{Char}_a(s^{(h)}),\\
&\xi^{(h)}
:=(\mathsf A_a^{\mathrm{br}})^{-1}s^{(h)}
\in\mathbb Z^u,\\
&\widetilde\eta
:=\frac{\eta+\xi^{(h)}}2
\in\mathbb Z_{>0}^u
\quad\text{and}\quad
\mathsf A_a^{\mathrm{br}}\widetilde\eta
=v^{\mathrm{temp}}(\widetilde L).
\end{aligned}
```

Whenever they hold,

```math
0<\xi^{(h)}<\eta,
\qquad
0<\widetilde\eta<\eta,
\qquad
\nu_2(\widetilde\eta_t)=H-1-\widetilde L_t.
```

Consequently, for $0\le k<H$, deletion of the superlevel
$\{L\ge H-k\}$ is possible exactly when

```math
D\mid
\operatorname{Char}_a(\operatorname{Cap}_k(L)).
```

The endpoint $\operatorname{Cap}_H(L)=v^{\mathrm{temp}}(L)$ has zero
obstruction but corresponds to the full source, not to a legal positive
superlevel deletion.

**Proof.** If $g_t$ is the legal gap, deletion changes it to
$g_t-e_t^{(h)}+e_{t+1}^{(h)}$. An exit from the superlevel already has
$g_t\ge1$, so legality is preserved. The source identity follows directly
from the two possible values of $e_t^{(h)}$.

The character criterion gives the equivalence of divisibility and integral
$\xi^{(h)}$. Modulo $2$,
$\mathsf A_a^{\mathrm{br}}\equiv I$, while both $\eta$ and $\xi^{(h)}$ have
parity $e^{(H)}$; hence their sum is even. The positive Green kernel and the
source inequalities $0\le s^{(h)}\le v^{\mathrm{temp}}(L)$ give
$0<\xi^{(h)}<\eta$: the superlevel is nonempty, while its complement is
nonempty because $\min_tL_t=0<h$. Thus $\widetilde\eta$ is positive and
smaller than $\eta$.

For valuation rigidity, let $K$ be legal of height $G$ and suppose
$\mathsf A_a^{\mathrm{br}}X=2^{G-K}$ with $X$ integral. If
$m=\min_t(\nu_2(X_t)-(G-K_t))<0$, legality makes the shifted term at an
index attaining $m$ divisible by one more power of $2$ than $3X_t$, contrary
to the right-hand valuation. Hence every excess is nonnegative, after which
each bridge equation forces equality. Apply this to
$(K,G,X)=(\widetilde L,H-1,\widetilde\eta)$. The cap formulation is
$s^{(H-k)}=\operatorname{Cap}_k(L)$. ∎

### CTF-R1a. Minimal-height proper-cap nonvanishing

**Status:** Proved.

On a fixed coprime row $(n,u)\ne(2,1)$, choose a primitive nontrivial
admissible object of minimal bridge height, with the established height-zero
branch excluded. If its height is $H>0$, then

```math
D\nmid
\operatorname{Char}_a(\operatorname{Cap}_k(L))
\qquad(0\le k<H).
```

**Proof.** A vanishing proper cap class would give CTF-R1 descent on the same
row. If the descended object repeated a smaller temporal block $k>1$ times,
then $k$ would divide both its temporal length $u$ and its total physical
length $n$, contradicting $\gcd(n,u)=1$. It therefore remains primitive and
nontrivial; the established height-zero exclusion and minimality of $H$ give
the contradiction. ∎

### CTF-R1b. Modular cap window

**Status:** Proved.

For every $B\ge1$,

```math
\eta
\equiv
(\mathsf A_a^{\mathrm{br}})^{-1}
\operatorname{Cap}_{B-1}(L)
\pmod{2^B},
```

where $\operatorname{Cap}_{B-1}$ is interpreted as the full source if
$B-1\ge H$. More explicitly,

```math
\eta_t\equiv
-
\sum_{j=0}^{B-1}
3^{-(j+1)}
\left(\prod_{\ell=0}^{j-1}2^{a_{t+\ell}+1}\right)
\operatorname{Cap}_{B-1}(L)_{t+j}
\pmod{2^B}.
```

**Proof.** The source outside the top $B$ levels is divisible by $2^B$.
Since $\det(\mathsf A_a^{\mathrm{br}})=D$ is odd, the bridge is invertible
modulo $2^B$. Iterating the bridge recurrence gives the displayed finite
window; its tail contains at least $B$ powers of $2$. ∎

### CTF-R1c. Exact top absorption

**Status:** Proved.

Write

```math
e^{\mathrm{top}}=\mathbf 1_{\{L=H\}},
\qquad
\xi^{\mathrm{top}}
=
(\mathsf A_a^{\mathrm{br}})^{-1}e^{\mathrm{top}},
```

and split the canonical top peel as

```math
v^-=\frac{v^{\mathrm{temp}}(L)+e^{\mathrm{top}}}{2},
\qquad
b^{\mathrm{top}}
=-\frac{\mathsf A_a^{\mathrm{br}}e^{\mathrm{top}}
       +e^{\mathrm{top}}}{2}.
```

Because $D$ is odd, multiplication by $2$ is invertible in the cyclic
cokernel; write $[\,\cdot\,]$ for its classes. The two peel terms have the
exact obstruction classes

```math
[v^-]=\frac12[e^{\mathrm{top}}],
\qquad
[b^{\mathrm{top}}]=-\frac12[e^{\mathrm{top}}],
\qquad
[v^-]+[b^{\mathrm{top}}]=0.
```

Their rational Green responses are

```math
(\mathsf A_a^{\mathrm{br}})^{-1}v^-
=\frac{\eta+\xi^{\mathrm{top}}}{2},
\qquad
(\mathsf A_a^{\mathrm{br}})^{-1}b^{\mathrm{top}}
=-\frac{e^{\mathrm{top}}+\xi^{\mathrm{top}}}{2}<0
```

coordinatewise. In particular, deletion of the top layer is possible exactly
when

```math
D\mid\operatorname{Char}_a(e^{\mathrm{top}}).
```

If this divisibility fails, both $[v^-]$ and $[b^{\mathrm{top}}]$ are nonzero
and cancel exactly. Thus pure top absorption is completely characterized by
one top-layer obstruction class. The descent criterion itself is CTF-R1 with
$k=0$.

### CTF-R1d. Minimal-height coupled top-debt normal form

**Status:** Proved.

Under the CTF-R1a minimal-height hypotheses with $H>0$, the top indicator
$e^{\mathrm{top}}=\operatorname{Cap}_0(L)$ satisfies

```math
D\nmid\operatorname{Char}_a(e^{\mathrm{top}}).
```

Consequently,

```math
[v^-]\ne0,
\qquad
[b^{\mathrm{top}}]\ne0,
\qquad
[v^-]+[b^{\mathrm{top}}]=0.
```

Neither of the separate systems

```math
\mathsf A_a^{\mathrm{br}}X=v^-,
\qquad
\mathsf A_a^{\mathrm{br}}Y=b^{\mathrm{top}}
```

has an integral solution, while their coupled sum has the explicit
nonnegative integral solution

```math
\mathsf A_a^{\mathrm{br}}\eta'
=v^-+b^{\mathrm{top}}.
```

Thus pure top absorption is unavailable on the minimal-height branch. Any
top-peel closure there must control the coupled signed debt rather than
replace it by a separate integral repayment.

**Proof.** CTF-R1a with $k=0$ gives the displayed nondivisibility. CTF-R1c
then gives the two nonzero opposite half-indicator classes. The cokernel
criterion excludes the two separate integral systems, while CTF-R2 supplies
the coupled solution $\eta'$. ∎

## CTF-R2. Top-peel sign localization and canonical cap pins

**Status:** Proved conditional — in the binary increment strip
$a_t\in\{0,1\}$.

Let $e=e^{\mathrm{top}}$ and perform the canonical top peel

```math
\eta'=\frac{\eta-e}{2}\in\mathbb Z_{\ge0}^u,
\qquad
\mathsf A_a^{\mathrm{br}}\eta'
=v^-+b^{\mathrm{top}},
```

where

```math
v^-=\frac{v^{\mathrm{temp}}(L)+e}{2},
\qquad
b^{\mathrm{top}}
=e-2^a e_{\mathrm{next}}
=-\frac{\mathsf A_a^{\mathrm{br}}e+e}{2}.
```

Put $q^{\mathrm{peel}}=v^-+b^{\mathrm{top}}$. Then

```math
q_t^{\mathrm{peel}}=-1
\iff
e_t=0,\ e_{t+1}=1.
```

At every such top entrance, legality forces

```math
a_t=1,\qquad L_t=H-1,\qquad g_t=0.
```

All other entries of $q^{\mathrm{peel}}$ are nonnegative. Starting at a top
entrance, let $\ell\ge1$ be the distance to the first positive source inside
the entered top component. The proper prefix residuals are

```math
-3^j<0\qquad(1\le j\le\ell),
```

and the first repayment residual is

```math
\Theta=\sigma4^\ell-3^\ell>0,
```

with $\sigma=1$ for an internal repayment and $\sigma=2$ at an exit.

If $x=\eta'_t$ at the entrance and $y=\eta'_{t+\ell+1}$ at the repayment,
exactly one of the following pin factorizations holds:

```math
\begin{array}{c|c|c}
\text{type}&\text{factorization}&\text{pin class}\\
\hline
\text{internal}
&3x-1=4^\ell k,\quad 2y-1=3^\ell k
&k\equiv5\pmod6\\
\text{exit, final }a=0
&3x-1=2\cdot4^\ell k,\quad y-1=3^\ell k
&k\equiv1\pmod3\\
\text{exit, final }a=1
&3x-1=2\cdot4^\ell k,\quad 2y-1=3^\ell k
&k\equiv1\pmod6.
\end{array}
```

**Proof.** Direct substitution in
$q_t^{\mathrm{peel}}=v_t^-+e_t-2^{a_t}e_{t+1}$ gives the sign table.
At an entrance the value is $-1$; along the top component the preceding
increments are $a=1$, so the unresolved residuals are $-3^j$. The first
positive source is $1$ internally or $2$ at exit, giving $\Theta$. Expanding
the bridge recurrence across the interval and separating the factors
$4^\ell$ and $3^\ell$ gives the three displayed factorizations; reduction
modulo $2$ and $3$ gives the pin classes. ∎

**Immediate corollary — no neutral top-debt span.** Every proper prefix from a
top entrance to the first repayment has negative residual, and the
first-repayment residual is strictly positive. Extending farther toward the
next top entrance adds only nonnegative sources, so the normalized residual
remains strictly positive. Hence the high-height top peel creates no neutral
entrance span; any exclusion must make the locally valid positive repayments
globally incompatible rather than show that a top debt lacks local repayment.

### CTF-R2a. Conditional closest-row pin inventory

**Status:** Proved conditional — under the additional closest-row hypothesis
and $u\ge67$.

If the row is independently known to be closest, so its binary increment word
has neither $00$ nor $111$, the possible
$(A,B,q^{\mathrm{FR}})$ local cap types are exactly

```math
(8,9,1),\quad
(32,27,7),\quad
(8,9,5),\quad
(16,9,5),\quad
(32,27,23).
```

The first two are internal and the last three are exits.

**Proof.** An entrance has $a_t=1$. If the first positive internal site is
one phase later, its final increment is $0$, giving $(8,9,1)$. If it is two
phases later, the increments are $110$, giving $(32,27,7)$; the absence of
$111$ prevents a longer initial zero-source run. At a one-phase exit, the
final increment may be $0$ or $1$, giving $(8,9,5)$ or $(16,9,5)$. At a
two-phase exit, absence of $111$ forces the final increment to be $0$, giving
$(32,27,23)$. Absence of $00$ and $111$ leaves no further case. ∎

## CTF-R3. Positive first-return circuit and height–rank duality

**Status:** Proved conditional — in the binary increment strip
$a_t\in\{0,1\}$.

Let $t_1^{\mathrm{top}},\dots,t_m^{\mathrm{top}}$ be the cyclic top
entrances and let $I_i$ run from $t_i^{\mathrm{top}}$ to the next entrance.
Put $x_i=\eta'_{t_i^{\mathrm{top}}}>0$. Contracting each interval gives

```math
A_i x_{i+1}-B_i x_i=q_i^{\mathrm{FR}}>0,
```

where $A_i$ is the product of the dyadic bridge multipliers on $I_i$ and
$B_i=3^{|I_i|}$. These satisfy

```math
\prod_{i=1}^m A_i=2^n,
\qquad
\prod_{i=1}^m B_i=3^u,
\qquad
\frac{q_i^{\mathrm{FR}}}{B_i}\ge\frac19.
```

Hence the exact multiplicative closure identity is

```math
\prod_{i=1}^m
\left(1+\frac{q_i^{\mathrm{FR}}}{B_i x_i}\right)
=
\frac{2^n}{3^u},
```

or equivalently

```math
(n-u\log_2 3)
=
\sum_{i=1}^m
\log_2\left(
1+\frac{q_i^{\mathrm{FR}}}{B_i x_i}
\right).
```

Each contracted edge also has the immediate adjacent pin pair

```math
B_i x_i\equiv -q_i^{\mathrm{FR}}\pmod{A_i},
\qquad
A_i x_{i+1}\equiv q_i^{\mathrm{FR}}\pmod{B_i}.
```

Thus the all-height first-return circuit retains the exact adjacent
binary--ternary congruence interface of the low-height span circuit.

Moreover,

```math
\sum_{h=1}^H
\operatorname{comp}_{\mathrm{temp}}(h)
\le z,
```

where $z$ is the canonical boundary budget. Therefore

```math
m+H\le z+1,
\qquad
\min_{1\le h\le H}
\operatorname{comp}_{\mathrm{temp}}(h)
\le\frac zH.
```

**Proof.** CTF-R2 gives a unique first positive repayment after each
entrance; all later source entries before the next entrance are nonnegative,
so contraction yields $q_i^{\mathrm{FR}}>0$. The products of interval
multipliers telescope around the row. Dividing the interval equation by
$B_i x_i$ and multiplying gives the closure identity. The minimal normalized
first repayment is the internal $\ell=1$ case
$(4-3)/3^2=1/9$; appending nonnegative sources cannot lower it.

For the rank bound, the canonical shifted boundary ledger gives
$\sum_h|\partial_zJ_h|=2\,\operatorname{rise}(L)\le2z$.
Temporal superlevel components correspond to half of these boundaries, so
their sum is at most $z$. Each nonempty superlevel has at least one component,
while the top level has exactly $m$ components; the two consequences follow.
∎

### CTF-R3a. Extremal block and CRT hierarchy

**Status:** Proved under the CTF-R3 hypotheses.

Write the CTF-R3 circuit as

```math
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0,
\qquad
A_i=2^{p_i},
\qquad
B_i=3^{d_i}.
```

For a consecutive block $I=[p,q)$, put

```math
A_I=\prod_{j=p}^{q-1}A_j,
\qquad
B_I=\prod_{j=p}^{q-1}B_j,
```

```math
q_I
=
\sum_{j=p}^{q-1}
\left(\prod_{\ell=p}^{j-1}A_\ell\right)
q_j^{\mathrm{FR}}
\left(\prod_{\ell=j+1}^{q-1}B_\ell\right).
```

Then

```math
A_Ix_q-B_Ix_p=q_I>0.
```

Choose $i_\star$ with $x_{i_\star}=\min_i x_i$. For every backward radius
$1\le r\le m$, let
$I_r^-=[i_\star-r,i_\star)$. Then

```math
A_{I_r^-}>B_{I_r^-},
```

```math
x_{i_\star}
\ge
\left\lceil
\frac{q_{I_r^-}}{A_{I_r^-}-B_{I_r^-}}
\right\rceil,
\qquad
x_{i_\star}
\equiv
A_{I_r^-}^{-1}q_{I_r^-}
\pmod{B_{I_r^-}}.
```

For every forward block
$I_s^+=[i_\star,i_\star+s)$ satisfying
$A_{I_s^+}>B_{I_s^+}$,

```math
x_{i_\star}
\le
\left\lfloor
\frac{q_{I_s^+}}{A_{I_s^+}-B_{I_s^+}}
\right\rfloor,
\qquad
x_{i_\star}
\equiv
-B_{I_s^+}^{-1}q_{I_s^+}
\pmod{A_{I_s^+}}.
```

Such a forward block always exists: at $s=m$ its determinant is
$2^n-3^u=D>0$. The backward and forward congruences determine one CRT class
modulo

```math
B_{I_r^-}A_{I_s^+}.
```

Moreover,

```math
x_{i_\star}\in2\mathbb Z+1.
```

On the hypothetical positive-cycle branch with $n\ge505$, IA-R2.43 also
gives $1\le x_{i_\star}<2^n$.

**Proof.** Successive substitution gives the block identity, and every term
in $q_I$ is positive. Since
$x_{i_\star-r}\ge x_{i_\star}$,

```math
0<q_{I_r^-}
\le
(A_{I_r^-}-B_{I_r^-})x_{i_\star},
```

which proves backward supercriticality and the lower bound. Similarly,
$x_{i_\star+s}\ge x_{i_\star}$ gives

```math
q_{I_s^+}
\ge
(A_{I_s^+}-B_{I_s^+})x_{i_\star},
```

and hence the upper bound on every supercritical forward block. Reduction of
the two block equations modulo their ternary and dyadic endpoint products
gives the congruences and CRT class.

At a top entrance, $e_t^{\mathrm{top}}=0$ and
$\nu_2(\eta_t)=1$, so
$x_i=\eta'_t=\eta_t/2$ is odd. The final bound is the phasewise lift-zero
conclusion of IA-R2.43. ∎

The full-lap choices $r=m$ or $s=m$ recover
$Dx_{i_\star}=q_{[i_\star,i_\star+m)}$ and are therefore tautological. The
useful open consequence is a proper, controlled-radius nonintersection of
the extremal interval and CRT class using same-bridge block sources.

### CTF-R3b. Amplitude cap and proper-window dichotomy

**Status:** Proved under the CTF-R3 hypotheses.

Put

```math
\varepsilon_{n,u}=n-u\log_2 3,
\qquad
\alpha=2^{1/u},
\qquad
\vartheta=2^{\varepsilon_{n,u}/u}
=\frac{2^{n/u}}3,
```

and define

```math
Y_{n,u,H}
:=
\frac{2^{H-1}}
{3(\alpha-1)(\vartheta-1)}.
```

Every first-return entrance amplitude satisfies

```math
1\le x_i\le Y_{n,u,H}.
```

Consequently, for

```math
r_\star
:=
\max\left\{
1,\
1+\left\lfloor\log_6Y_{n,u,H}\right\rfloor
\right\},
```

exactly one of the following structural alternatives holds:

```math
m\le2r_\star,
```

or every $x_i$ is uniquely determined by its proper same-bridge
radius-$r_\star$ two-sided CRT window.

If $\ell_i\ge1$ is the distance from entrance $i$ to its first positive
repayment, then

```math
\ell_i
\le
\left\lfloor
\log_4\left(\frac{3Y_{n,u,H}-1}{2}\right)
\right\rfloor.
```

For an internal repayment, the denominator $2$ in this bound may be replaced
by $5$.

**Proof.** Let $r_t=tz\bmod u$ and
$\lambda_t=\alpha^{-r_t}$. Since
$r_{t+1}=r_t+z-ua_t$,

```math
\lambda_t2^{a_t+1}
=2\alpha^z\lambda_{t+1}.
```

Thus every real vector $y$ satisfies the positive eigenfunctional identity

```math
\sum_t\lambda_t
(\mathsf A_a^{\mathrm{br}}y)_t
=
3(\vartheta-1)
\sum_t\lambda_ty_t.
```

Coprimality makes $(r_t)_t$ a permutation of
$\{0,\ldots,u-1\}$, so

```math
\sum_t\lambda_t=\frac{\alpha}{2(\alpha-1)},
\qquad
\min_t\lambda_t=\frac\alpha2.
```

Apply the identity to
$\mathsf A_a^{\mathrm{br}}\eta=v^{\mathrm{temp}}(L)$ and use
$v_t^{\mathrm{temp}}(L)\le2^H$. It gives

```math
\eta_t
\le
\frac{2^H}
{3(\alpha-1)(\vartheta-1)}.
```

Because $\eta'=(\eta-e^{\mathrm{top}})/2\le\eta/2$, the displayed bound for
$x_i=\eta'_{t_i^{\mathrm{top}}}$ follows.

The choice of $r_\star$ gives $6^{r_\star}>Y_{n,u,H}$. RT-R7.9 therefore
pins each $x_i$ uniquely from its radius-$r_\star$ two-sided window. If
$m>2r_\star$, that window is proper; otherwise the first alternative holds.

Finally, the CTF-R2 pin factorizations give
$3x_i-1\ge2\cdot4^{\ell_i}$ in every case and
$3x_i-1\ge5\cdot4^{\ell_i}$ for an internal repayment. Substitute
$x_i\le Y_{n,u,H}$ and take logarithms. ∎

### CTF-R3c. Exact five-arc minimum gate

**Status:** Proved under the CTF-R2a closest-row hypotheses, including
$u\ge67$.

Every positive integral circuit in the five-arc language of CTF-R2a
satisfies

```math
\boxed{x_{\min}\ge155.}
```

Consequently,

```math
Y_{n,u,H}<155
\Longrightarrow
\text{no positive integral five-arc CTF circuit}.
```

**Proof.** Let $x=x_{\min}$ and consider the incoming and outgoing arcs at
that vertex. CTF-R3a makes the incoming arc supercritical, so it is one of

```math
(32,27,7),
\qquad
(16,9,5),
\qquad
(32,27,23).
```

The outgoing arc cannot be supercritical. Indeed, minimum monotonicity would
give

```math
x\le\frac q{A-B},
```

whose thresholds for these three arcs are respectively $7/5$, $5/7$, and
$23/5$, below their positive odd endpoint domains. Thus the outgoing arc is
$(8,9,1)$ or $(8,9,5)$.

Requiring both neighboring amplitudes to be odd gives the exact classes

| Incoming arc | Outgoing arc | Class of $x$ |
|---|---|---:|
| $(32,27,7)$ | $(8,9,1)$ | $x\equiv239\pmod{432}$ |
| $(32,27,7)$ | $(8,9,5)$ | $x\equiv347\pmod{432}$ |
| $(16,9,5)$ | $(8,9,1)$ | $x\equiv47\pmod{144}$ |
| $(16,9,5)$ | $(8,9,5)$ | $x\equiv11\pmod{144}$ |
| $(32,27,23)$ | $(8,9,1)$ | $x\equiv415\pmod{432}$ |
| $(32,27,23)$ | $(8,9,5)$ | $x\equiv91\pmod{432}$ |

The only candidates below $155$ are $11$, $47$, and $91$. Their corresponding
outgoing successors are

```math
11\longmapsto13,
\qquad
47\longmapsto53,
\qquad
91\longmapsto103.
```

Direct substitution in the five arc equations shows that none of
$13,53,103$ has an odd integral successor in the language. Hence no circuit
has $x_{\min}<155$. CTF-R3b gives the displayed consequence. ∎

## CTF-R4. Prefix-weighted noncoprime sheet energy

**Status:** Proved.

In the noncoprime cofactor-closed setting, let $c^{\mathrm{sh}}$ be a
nonconstant integral sheet carry and let $\delta$ be its forcing profile.
Suppose integers $b_s\ge0$ satisfy

```math
2^{b_s}\mid c_s^{\mathrm{sh}}
```

at every sheet index. Then

```math
\operatorname{osc}(\delta)
\ge
(\mathsf U+\mathsf V)
\frac{
\sum_s2^{b_s}|c_s^{\mathrm{sh}}|
}{
\sum_s|c_s^{\mathrm{sh}}|
}.
```

In particular, if one integer $q\ge1$ divides every nonzero
$c_s^{\mathrm{sh}}$, then

```math
\operatorname{osc}(\delta)\ge q(\mathsf U+\mathsf V).
```

**Proof.** The canonical sheet-energy identity and the oscillation bound give

```math
\frac{\mathsf U+\mathsf V}{2}
\sum_s(c_s^{\mathrm{sh}})^2
=
\langle\delta,c^{\mathrm{sh}}\rangle
\le
\frac{\operatorname{osc}(\delta)}2
\sum_s|c_s^{\mathrm{sh}}|.
```

Divisibility gives
$(c_s^{\mathrm{sh}})^2\ge2^{b_s}|c_s^{\mathrm{sh}}|$.
Substitution and division by the nonzero $\ell^1$ mass prove the result.
The uniform-divisor consequence is identical with
$2^{b_s}$ replaced by $q$. ∎

## CTF-R5. Multidigit coupled peel and ordered excursions

**Status:** Proved under the CTF-R3 hypotheses.

For any integer $B\ge1$, define the coordinatewise low- and high-digit
vectors

```math
\eta_{\mathrm{lo},t}^{(B)}
:=
[\eta_t]_{2^B},
\qquad
\eta_{\mathrm{hi},t}^{(B)}
:=
\frac{\eta_t-\eta_{\mathrm{lo},t}^{(B)}}{2^B}.
```

Thus

```math
\eta
=
\eta_{\mathrm{lo}}^{(B)}
+2^B\eta_{\mathrm{hi}}^{(B)},
\qquad
0\le\eta_{\mathrm{lo},t}^{(B)}<2^B,
\qquad
\eta_{\mathrm{hi},t}^{(B)}\ge0.
```

Put

```math
q_{\mathrm{dig}}^{(B)}
:=
\mathsf A_a^{\mathrm{br}}\eta_{\mathrm{hi}}^{(B)}.
```

Then the exact digit decomposition is

```math
\boxed{
v^{\mathrm{temp}}(L)
=
\mathsf A_a^{\mathrm{br}}\eta_{\mathrm{lo}}^{(B)}
+2^Bq_{\mathrm{dig}}^{(B)}.}
\tag{CTF-R5.1}
```

Coordinatewise,

```math
q_{\mathrm{dig},t}^{(B)}
=
\frac{
v_t^{\mathrm{temp}}(L)
-2^{a_t+1}\eta_{\mathrm{lo},t+1}^{(B)}
+3\eta_{\mathrm{lo},t}^{(B)}
}{2^B}.
\tag{CTF-R5.2}
```

For $B=1$, valuation rigidity gives

```math
\eta_{\mathrm{lo}}^{(1)}=e^{\mathrm{top}},
\qquad
\eta_{\mathrm{hi}}^{(1)}=\eta',
\qquad
q_{\mathrm{dig}}^{(1)}=q^{\mathrm{peel}}.
```

Thus (CTF-R5.1) is a genuine multidigit extension of the coupled top peel,
not a separation of the two nonintegral CTF-R1d debt classes.

Choose the digit depth

```math
B_{\mathrm{dig}}
:=
1+\left\lfloor\log_2(2Y_{n,u,H})\right\rfloor.
\tag{CTF-R5.3}
```

Since $u\ge2$, $0<z<u$, and

```math
2^{1/u}-1\le\sqrt2-1,
\qquad
2^{\varepsilon_{n,u}/u}-1<\frac13,
```

the CTF-R3b denominator is less than $1/2$. Hence

```math
Y_{n,u,H}>2^H,
\qquad
B_{\mathrm{dig}}\ge H+2.
\tag{CTF-R5.4}
```

Using $v_t^{\mathrm{temp}}(L)\le2^H$ in (CTF-R5.2) gives the uniform digit
carry bound

```math
\boxed{
-3\le q_{\mathrm{dig},t}^{(B_{\mathrm{dig}})}\le3.}
\tag{CTF-R5.5}
```

When $a_t=0$, the lower bound improves to $-1$.

At every top entrance $t_i^{\mathrm{top}}$,

```math
\eta_{t_i^{\mathrm{top}}}
=2x_i
\le2Y_{n,u,H}
<2^{B_{\mathrm{dig}}},
```

so

```math
\eta_{\mathrm{hi},t_i^{\mathrm{top}}}^{(B_{\mathrm{dig}})}=0.
\tag{CTF-R5.6}
```

Every top-to-top interval $I_i$ is therefore a zero-boundary segment:

```math
\boxed{
\Theta_{I_i}
\left(q_{\mathrm{dig}}^{(B_{\mathrm{dig}})}\right)
=0.}
\tag{CTF-R5.7}
```

For every prefix $[t_i,s)\subseteq I_i$ and complementary suffix,

```math
\Theta_{[t_i,s)}
\left(q_{\mathrm{dig}}^{(B_{\mathrm{dig}})}\right)
=
A_{[t_i,s)}
\eta_{\mathrm{hi},s}^{(B_{\mathrm{dig}})}
\ge0,
\tag{CTF-R5.8}
```

```math
\Theta_{[s,t_{i+1})}
\left(q_{\mathrm{dig}}^{(B_{\mathrm{dig}})}\right)
=
-B_{[s,t_{i+1})}
\eta_{\mathrm{hi},s}^{(B_{\mathrm{dig}})}
\le0.
\tag{CTF-R5.9}
```

Splitting whenever $\eta_{\mathrm{hi}}^{(B_{\mathrm{dig}})}$ returns to zero
gives a unique ordered decomposition into primitive nonnegative excursions.
The carry bound forces every departure from zero to have

```math
a_t=0,
\qquad
q_{\mathrm{dig},t}^{(B_{\mathrm{dig}})}=2,
\qquad
\eta_{\mathrm{hi},t}^{(B_{\mathrm{dig}})}=0,
\qquad
\eta_{\mathrm{hi},t+1}^{(B_{\mathrm{dig}})}=1,
\tag{CTF-R5.10}
```

and every return to zero to have

```math
q_{\mathrm{dig},t}^{(B_{\mathrm{dig}})}=-3,
\qquad
\eta_{\mathrm{hi},t}^{(B_{\mathrm{dig}})}=1,
\qquad
\eta_{\mathrm{hi},t+1}^{(B_{\mathrm{dig}})}=0.
\tag{CTF-R5.11}
```

Finally, either
$\eta_{\mathrm{hi}}^{(B_{\mathrm{dig}})}\equiv0$, in which case

```math
\max_t\eta_t
<2^{B_{\mathrm{dig}}}
\le4Y_{n,u,H},
\tag{CTF-R5.12}
```

or at least one primitive bounded-carry excursion occurs.

**Proof.** Euclidean division of $\eta$ by $2^B$ and linearity of
$\mathsf A_a^{\mathrm{br}}$ give (CTF-R5.1)--(CTF-R5.2). The estimates above
give the selected depth and carry alphabet. CTF-R3b bounds the top-entrance
values, proving (CTF-R5.6). RT-R1 interval composition with zero high-digit
endpoints proves (CTF-R5.7)--(CTF-R5.9).

At a departure, the recurrence is

```math
2^{a_t+1}\eta_{\mathrm{hi},t+1}^{(B_{\mathrm{dig}})}
=q_{\mathrm{dig},t}^{(B_{\mathrm{dig}})};
```

the carry alphabet leaves only (CTF-R5.10). At a return it is

```math
q_{\mathrm{dig},t}^{(B_{\mathrm{dig}})}
=-3\eta_{\mathrm{hi},t}^{(B_{\mathrm{dig}})},
```

which leaves only (CTF-R5.11). The final dichotomy follows because the
top-to-top intervals cover the temporal cycle. ∎

The excursion decomposition preserves temporal order, endpoint matching,
nonnegative high-digit state, and the original legal word. It does **not**
prove that deleting an excursion preserves the low-digit cap equation,
canonical normalization, cap primitivity, or bridge admissibility. No
legality-preserving descent or CTF-C2 exclusion is claimed.

## 2. Open boundary

### CTF-C1. Universal proper-cap descent

**Status:** Conjectural.

Every nonzero canonically rooted legal coprime bridge with positive integral
dense repayment has a proper compatible cap deletion:

```math
\exists\,k\in\{0,\ldots,H-1\}
\quad
D\mid
\operatorname{Char}_a(\operatorname{Cap}_k(L)).
```

Equivalently, a full obstruction-zero cap tower first returns to zero before
its full depth. This is deliberately opposite to CTF-R1a: a minimal-height
counterexample would have no proper cap zero, so CTF-C1 would exclude its
existence.

### CTF-C2. Primitive first-return exclusion

**Status:** Conjectural.

Call a cap tower **cap-primitive** when none of its proper cap classes
vanishes. No cap-primitive legal tower supports a positive
entrance-to-entrance circuit satisfying simultaneously the CTF-R2 pin
constraints, the CTF-R3 closure identity, and the canonical boundary budget.

The proved results reduce high-height exclusion to this coupled finite-rank
geometric-arithmetic problem, but do not yet rule out its circuits.
CTF-R5 reorganizes the same circuit into ordered bounded-carry excursions,
but does not yet classify or legally remove those excursions.

### Conditional noncoprime interface

CTF-R4 becomes an exclusion theorem only after a separate argument forces
large prefix-dependent divisibility weights $b_s$ (or a large common divisor)
on enough carry mass. No such general depth-to-divisibility theorem is claimed
here.

## 3. Source map

| Result | Main source or dependency |
|---|---|
| CTF-R1 | 2026-07-27 theory return, audited against canonical dense-repayment and cyclic-cokernel results |
| CTF-R1a | CTF-R1, fixed-row coprimality, and CRF-F7 |
| CTF-R1b | CTF-R1 source filtration plus odd determinant |
| CTF-R1c | CTF-R1 top-cap criterion and the canonical top peel |
| CTF-R1d | CTF-R1a and CTF-R1c |
| CTF-R2 | Canonical top peel plus audited local recurrence |
| CTF-R2a | CTF-R2 plus the independently proved closest-row word restrictions |
| CTF-R3 | CTF-R2 plus the canonical shifted boundary ledger |
| CTF-R3a | CTF-R3 block composition, extremality, and endpoint CRT |
| CTF-R3b | CTF-R3, the positive mechanical eigenfunctional, and RT-R7.9 |
| CTF-R3c | CTF-R2a, CTF-R3a, and exact odd endpoint CRT |
| CTF-R4 | Canonical noncoprime sheet-energy identity plus pointwise divisibility |
| CTF-R5 | CTF-R1b, CTF-R3b, binary digit decomposition, and RT-R1 interval composition |

The byte-exact received sources are:

- [`snapshots/cap-tower-first-return-theory-return-2026-07-27.txt`](snapshots/cap-tower-first-return-theory-return-2026-07-27.txt);
- [`snapshots/positive-closure-theory-return-2026-07-28.txt`](snapshots/positive-closure-theory-return-2026-07-28.txt).
