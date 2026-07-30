# Cap-Tower First-Return Results

**Date:** 2026-07-29

**Status:** Active proved-results layer with explicit conjectural boundary

**Scope:** Coprime cap, scale, first-return, and root/phase geometry; weighted noncoprime energy

**Governing work ledger:** [`cap-tower-first-return-work-04.md`](cap-tower-first-return-work-04.md)

**Initial proof audit:** [`cap-tower-first-return-proof-audit.md`](cap-tower-first-return-proof-audit.md)

**IA-05 local theory audit:** [`ia05_local_theory_audit.md`](../../../../working_data/ia05_theory_push_20260727/ia05_local_theory_audit.md)

**CTF-R5 rigidity audit:** [`ctf_r5_rigidity_theory_audit_20260728.md`](../../../../working_data/cap_tower_first_return/ctf_r5_rigidity_theory_audit_20260728.md)

**CTF-R6 scale-mechanics audit:** [`ctf-scale-mechanics-proof-audit.md`](ctf-scale-mechanics-proof-audit.md)

**CTF-R7 mechanics-extension audit:** [`ctf-mechanics-extension-proof-audit.md`](ctf-mechanics-extension-proof-audit.md)

**CTF-R8 root/phase audit:** [`ctf-root-phase-transport-proof-audit.md`](ctf-root-phase-transport-proof-audit.md)

**CTF-R10 return-refinement audit:** [`ctf-first-return-refinement-proof-audit.md`](ctf-first-return-refinement-proof-audit.md)

**CTF-R11 rooted edit-block audit:** [`ctf-rooted-edit-block-proof-audit.md`](ctf-rooted-edit-block-proof-audit.md)

**CTF-R13a--CTF-R13b legal-ideal audit:** [`ctf-legal-ideal-interfaces-proof-audit.md`](ctf-legal-ideal-interfaces-proof-audit.md)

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
Since
$|\det(\mathsf A_a^{\mathrm{br}})|=D$ is odd, the bridge is invertible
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

The positive eigenfunctional bounds the full repayment coordinatewise:

```math
0<\eta_t\le2Y_{n,u,H}
\qquad(t\in\mathbb Z/u\mathbb Z).
```

Every first-return entrance amplitude therefore satisfies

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

The selected-depth alternative is sharpened by CTF-R5a below: CTF-R3b
already places every repayment coordinate below $2^{B_{\mathrm{dig}}}$.
Thus the excursion branch at this particular depth is empty. The formal
excursion mechanism becomes nonvacuous only after the adaptive rescaling in
CTF-R5b.

### CTF-R5a. Canonical digit-wall exactness and code rigidity

**Status:** Proved in the coprime positive-determinant binary strip with
$u\ge2$ and $0<z<u$.

For a canonically rooted legal profile $L$, let

```math
y(L)
:=
(\mathsf A_a^{\mathrm{br}})^{-1}v^{\mathrm{temp}}(L)
\in\mathbb Q_{>0}^u
```

be its unique global rational repayment, and define

```math
\operatorname{Code}_B(L)
:=
\left[
(\mathsf A_a^{\mathrm{br}})^{-1}
v^{\mathrm{temp}}(L)
\right]_{2^B}
\in\{0,\ldots,2^B-1\}^u
```

where the bracket denotes the unique coordinate representative of the
modular solution
$\mathsf A_a^{\mathrm{br}}\operatorname{Code}_B(L)
\equiv v^{\mathrm{temp}}(L)\pmod{2^B}$,
and its signed digit debt

```math
\operatorname{Debt}_B(L)
:=
\frac{
v^{\mathrm{temp}}(L)
-\mathsf A_a^{\mathrm{br}}\operatorname{Code}_B(L)
}{2^B}
\in\mathbb Z^u.
```

At the CTF-R5 depth $B=B_{\mathrm{dig}}$,

```math
\boxed{
D\mid\operatorname{Char}_a(v^{\mathrm{temp}}(L))
\iff
\operatorname{Debt}_{B_{\mathrm{dig}}}(L)=0.}
```

On the integral branch,

```math
\operatorname{Code}_{B_{\mathrm{dig}}}(L)=\eta,
\qquad
\eta_{\mathrm{hi}}^{(B_{\mathrm{dig}})}=0,
\qquad
q_{\mathrm{dig}}^{(B_{\mathrm{dig}})}=0.
```

More generally, let $L,\widetilde L$ be profiles on the same indexed row,
with a common phase alignment, and let

```math
B>\max\{\operatorname{ht}(L),\operatorname{ht}(\widetilde L)\}.
```

Then

```math
\operatorname{Code}_B(L)=\operatorname{Code}_B(\widetilde L)
\quad\Longrightarrow\quad
L=\widetilde L.
```

If both profiles support integral repayment, their repayment vectors and
all digit carries are also equal. Thus every nonidentity same-row move must
change the low-digit code.

**Proof.** The positive eigenfunctional calculation in the CTF-R3b proof
does not use integrality and gives

```math
0<y_t(L)\le2Y_{n,u,H}<2^{B_{\mathrm{dig}}}
```

at every coordinate. If the full obstruction vanishes, the unique rational
repayment is integral and lies in the fundamental digit box, so it equals
$\operatorname{Code}_{B_{\mathrm{dig}}}(L)$ and has zero debt. Conversely,
zero debt gives an integral solution of the bridge equation; the positive
Green kernel makes it positive.

For injectivity, equality of the two codes gives

```math
v^{\mathrm{temp}}(L)
\equiv
v^{\mathrm{temp}}(\widetilde L)
\pmod{2^B}.
```

Every source coordinate lies in $\{1,\ldots,2^B-1\}$, so the source vectors
are equal. Canonical normalization gives

```math
2^{\operatorname{ht}(L)}
=
\max_t v_t^{\mathrm{temp}}(L)
=
\max_t v_t^{\mathrm{temp}}(\widetilde L)
=
2^{\operatorname{ht}(\widetilde L)}.
```

The heights agree, and
$L_t=H-\nu_2(v_t^{\mathrm{temp}}(L))$ gives profile equality.
Nonsingularity of $\mathsf A_a^{\mathrm{br}}$ gives the remaining claims.
∎

### CTF-R5b. Top-adaptive ordered excursions

**Status:** Proved under the CTF-R3 hypotheses.

Let

```math
M_{\mathrm{top}}
:=
\max_i\eta_{t_i^{\mathrm{top}}},
\qquad
B_{\mathrm{top}}
:=
1+\left\lfloor
\log_2\max\{2^H,M_{\mathrm{top}}\}
\right\rfloor.
```

Then

```math
H<B_{\mathrm{top}}\le B_{\mathrm{dig}},
```

every top entrance has zero high digit at depth $B_{\mathrm{top}}$, and

```math
-3
\le
q_{\mathrm{dig},t}^{(B_{\mathrm{top}})}
\le
3.
```

When $a_t=0$, the lower bound improves to $-1$. Every top-to-top interval
therefore has zero high-digit boundary and decomposes uniquely into ordered
primitive nonnegative excursions. Departures and returns obey the same
forced carry laws as (CTF-R5.10)--(CTF-R5.11), with
$B_{\mathrm{dig}}$ replaced by $B_{\mathrm{top}}$.

The coordinate is nontrivial exactly when

```math
\max_t\eta_t\ge2^{B_{\mathrm{top}}},
```

which forces the entrance-to-interior dyadic separation

```math
\max_t\eta_t
\ge2^{B_{\mathrm{top}}}
>
\max\{2^H,M_{\mathrm{top}}\}.
```

**Proof.** The definition gives
$2^{B_{\mathrm{top}}}>\max\{2^H,M_{\mathrm{top}}\}$, so the top high digits
vanish. Substitution in (CTF-R5.2) gives the same seven-symbol carry bound;
the $a_t=0$ lower estimate is unchanged. RT-R1 interval composition and the
departure/return argument from CTF-R5 give the ordered decomposition.
CTF-R3b gives $M_{\mathrm{top}}\le2Y_{n,u,H}$ and CTF-R5.4 gives
$2^H<2Y_{n,u,H}$, proving
$B_{\mathrm{top}}\le B_{\mathrm{dig}}$. The last equivalence is the
definition of the coordinatewise high digit. ∎

This adaptive coordinate repairs the scale without supplying a descent.
CTF-R5a still forbids a nonidentity move that preserves its complete
low-digit code.

## CTF-R6. Debt renormalization, class rotation, and the positive terminating basin

**Status:** Proved. The recurrence and reconstruction statements hold for
every integral matrix $A$ of odd determinant with $A\equiv I\pmod2$. The
alphabet, cap, causal, and positive-basin statements use the displayed CTF
binary-strip and positive-response hypotheses.

For the canonical bridge operator
$A:=\mathsf A_a^{\mathrm{br}}$, put

```math
v:=v^{\mathrm{temp}}(L),
\qquad
y:=A^{-1}v,
```

and write

```math
\operatorname{cl}_A(q):=q+A\mathbb Z^u.
```

For $B\ge1$, let $P_B\in\{0,\ldots,2^B-1\}^u$ be the unique solution of

```math
AP_B\equiv v\pmod{2^B},
```

and put

```math
Q_B^{\mathrm{mod}}
:=
\frac{v-AP_B}{2^B}.
```

Initialize $P_0=0$ and $Q_0^{\mathrm{mod}}=v$. Then the
unique scale bit

```math
b_B:=[Q_B^{\mathrm{mod}}]_2\in\{0,1\}^u
```

gives the exact deterministic update

```math
\boxed{
P_{B+1}=P_B+2^Bb_B,
\qquad
Q_{B+1}^{\mathrm{mod}}
=
\frac{Q_B^{\mathrm{mod}}-Ab_B}{2}.}
\tag{CTF-R6.1}
```

At every depth,

```math
\boxed{
v
=
A\sum_{j=0}^{B-1}2^jb_j
+2^BQ_B^{\mathrm{mod}}.}
\tag{CTF-R6.2}
```

Thus the emitted bits and current debt state reconstruct the source exactly.
For a legal dyadic profile,

```math
b_0=e^{\mathrm{top}},
\qquad
Q_1^{\mathrm{mod}}=q^{\mathrm{peel}}.
\tag{CTF-R6.3}
```

The top $B$ codistance layers determine $P_B$ through

```math
P_B
\equiv
A^{-1}\operatorname{Cap}_{B-1}(L)
\pmod{2^B},
\tag{CTF-R6.4}
```

using the convention that $\operatorname{Cap}_{B-1}(L)$ is the full source
when $B-1\ge H$. They need not determine the full debt state, whose lower
source layers remain present.

If $a_t\in\{0,1\}$ and $B>H$, then

```math
-3\le Q_{B,t}^{\mathrm{mod}}\le3,
\qquad
Q_{B,t}^{\mathrm{mod}}\ge-1
\quad\text{when }a_t=0.
\tag{CTF-R6.5}
```

For two debt states on the same indexed row, an initial difference supported
on $S$ has its one-step difference supported on

```math
S\cup(S-1).
\tag{CTF-R6.6}
```

Hence dependence expands by at most one cyclic phase per scale step until
its causal cone wraps. This statement does not localize an edit that changes
the indexed row or globally renormalizes the profile height.

In the odd-order cokernel,

```math
\boxed{
\operatorname{cl}_A(Q_B^{\mathrm{mod}})
=
2^{-B}\operatorname{cl}_A(v).}
\tag{CTF-R6.7}
```

If the source class has additive order $o>1$, its class shadow has exact
period $\operatorname{ord}_o(2)$. Every eventual vector-cycle period is a
multiple of that class-shadow period; the converse is not asserted.

On the positive rational-response locus,

```math
\boxed{
\operatorname{cl}_A(v)=0
\iff
Q_B^{\mathrm{mod}}=0
\text{ for some }B.}
\tag{CTF-R6.8}
```

More generally, for every $z\in\mathbb Z^u$,

```math
\operatorname{Step}_a^{\mathrm{debt}}(Az)
=
A\left\lfloor\frac z2\right\rfloor,
\qquad
\operatorname{Step}_a^{\mathrm{debt}}(q)
:=
\frac{q-A[q]_2}{2}.
\tag{CTF-R6.9}
```

Therefore the complete terminating basin inside $A\mathbb Z^u$ is exactly

```math
A\mathbb Z_{\ge0}^u.
\tag{CTF-R6.10}
```

**Proof.** Odd determinant makes $A$ invertible modulo every $2^B$.
Compatibility of the unique modular solutions defines $b_B$; subtraction of
the depth-$B$ and depth-$(B+1)$ source decompositions gives
(CTF-R6.1), and $A\equiv I\pmod2$ identifies $b_B$ with the coordinatewise
parity of the current debt. Iteration gives (CTF-R6.2). The source parity of
a legal dyadic profile is its top indicator, proving (CTF-R6.3), while
source congruence modulo $2^B$ proves (CTF-R6.4).

For $B>H$, substitute
$1\le v_t<2^B$ and $0\le P_{B,t}<2^B$ into the coordinate bridge equation;
its strict bounds give (CTF-R6.5). The update at phase $t$ uses only the
current phases $t$ and $t+1$, which proves (CTF-R6.6). Passing
(CTF-R6.2) to the cokernel and inverting multiplication by $2^B$ proves
(CTF-R6.7) and the period divisibility.

If $v=Ay$ with $y\in\mathbb Z_{>0}^u$, then $P_B=y$ and
$Q_B^{\mathrm{mod}}=0$ once $2^B>\max_ty_t$. Conversely, zero debt gives
$v=AP_B$; positive Green geometry makes the response strictly positive.
Finally, direct substitution gives (CTF-R6.9), whose iterates reach zero
exactly when $z$ is coordinatewise nonnegative. ∎

### CTF-R6a. Dual-orbit synchronization

**Status:** Proved on the positive rational-response locus of a fixed indexed
row.

Let $y=A^{-1}v\in\mathbb Q_{>0}^u$ and define

```math
Z_B^{\mathrm{ar}}
:=
\left\lfloor\frac y{2^B}\right\rfloor,
\qquad
\operatorname{Carry}_B^{\mathrm{ar}}
:=
AZ_B^{\mathrm{ar}}.
```

With

```math
\beta_B
:=
Z_B^{\mathrm{ar}}-2Z_{B+1}^{\mathrm{ar}}
\in\{0,1\}^u,
```

the Archimedean carry follows the same scale map:

```math
\boxed{
\operatorname{Carry}_{B+1}^{\mathrm{ar}}
=
\operatorname{Step}_a^{\mathrm{debt}}
\left(\operatorname{Carry}_B^{\mathrm{ar}}\right).}
\tag{CTF-R6a.1}
```

It always terminates. The positive supports
$\{t:Z_{B,t}^{\mathrm{ar}}>0\}$ are nested decreasing, so their
forward-scale components may shrink, split, and die but cannot be born or
merge. No corresponding monotonicity is asserted for the signed support of
$\operatorname{Carry}_B^{\mathrm{ar}}$.

The modular and Archimedean orbits synchronize exactly on the integral
response sheet:

```math
\boxed{
Q_B^{\mathrm{mod}}
=
\operatorname{Carry}_B^{\mathrm{ar}}
\text{ for one }B
\iff
y\in\mathbb Z_{>0}^u
\iff
\text{equality holds for every }B.}
\tag{CTF-R6a.2}
```

For the synchronization defect

```math
\operatorname{Sync}_B
:=
Q_B^{\mathrm{mod}}
-\operatorname{Carry}_B^{\mathrm{ar}},
```

one has

```math
\boxed{
\operatorname{Sync}_{B+1}
=
\frac{
\operatorname{Sync}_B-A(b_B-\beta_B)
}{2}.}
\tag{CTF-R6a.3}
```

**Proof.** Coordinatewise binary division gives
$Z_{B+1}^{\mathrm{ar}}=\lfloor Z_B^{\mathrm{ar}}/2\rfloor$; applying
(CTF-R6.9) proves (CTF-R6a.1) and finite termination. If the two scale states
agree at depth $B$, then

```math
y=P_B+2^B\left\lfloor y/2^B\right\rfloor
```

is integral. Conversely, for integral $y$, the modular solution $P_B$ is its
coordinatewise residue modulo $2^B$, so the displayed decomposition holds
at every depth. Subtracting the modular and Archimedean recurrences proves
(CTF-R6a.3). ∎

This theorem identifies the exact synchronization wall but does not explain
why the canonically normalized legal dyadic family avoids it.

## CTF-R7. Same-class scale coalescence

**Status:** Proved for two positive rational responses on one fixed indexed
odd-determinant row.

Let $v,\widetilde v\in\mathbb Z^u$ have responses
$y=A^{-1}v$ and $\widetilde y=A^{-1}\widetilde v$, and use
tilde-minus-untilded differences. At every scale,

```math
\boxed{
\Delta Q_{B+1}^{\mathrm{mod}}
=
\frac{
\Delta Q_B^{\mathrm{mod}}-A\Delta b_B
}{2}.}
\tag{CTF-R7.1}
```

If the pair is class-neutral, equivalently

```math
\Delta y:=\widetilde y-y\in\mathbb Z^u,
```

then

```math
\Delta y_B^{\mathrm{mod}}
:=
A^{-1}\Delta Q_B^{\mathrm{mod}}
\in\mathbb Z^u
```

and

```math
\boxed{
\Delta y_{B+1}^{\mathrm{mod}}
=
\frac{
\Delta y_B^{\mathrm{mod}}-\Delta b_B
}{2},
\qquad
\Delta y_0^{\mathrm{mod}}=\Delta y.}
\tag{CTF-R7.2}
```

Moreover, every such positive class-neutral pair has a finite common modular
tail:

```math
\boxed{
\exists B_0\ \forall B\ge B_0:
\quad
\Delta P_B=\Delta y,\qquad
\Delta Q_B^{\mathrm{mod}}=0,\qquad
\Delta b_B=0.}
\tag{CTF-R7.3}
```

**Proof.** Subtracting the two CTF-R6 recurrences proves (CTF-R7.1).
Class neutrality makes $A^{-1}\Delta Q_B^{\mathrm{mod}}$ integral because
$A\Delta P_B\equiv A\Delta y\pmod{2^B}$ and $A$ is invertible modulo
$2^B$; applying $A^{-1}$ gives (CTF-R7.2).

For one coordinate, write the positive rational response as $p/d$ in lowest
terms with odd $d$. When $d>1$, its least residue $r_B$ modulo $2^B$
satisfies

```math
dr_B=p+k_B2^B,
\qquad
1\le k_B\le d-1
```

for all sufficiently large $B$. Hence both $r_B$ and $2^B-r_B$ tend to
infinity. Adding the fixed integer response difference eventually causes no
wrap, so the two modular representatives differ by that integer. The
integral case is immediate after both positive coordinates lie below
$2^B$. Apply this argument coordinatewise to obtain (CTF-R7.3). ∎

Finite coalescence is an arithmetic tail statement. It neither identifies
the legal profiles nor constructs a path between them in a legal-edit graph.

### CTF-R7a. Interval boundary contraction of the scale fields

**Status:** Proved for every nonempty fixed interval on one indexed row.

For a cyclic interval $I=[s,t)$ of length $\ell$, define

```math
A_I
:=
\prod_{r=0}^{\ell-1}2^{a_{s+r}+1},
\qquad
B_I:=3^\ell,
```

and

```math
\Theta_I(w)
:=
\sum_{r=0}^{\ell-1}
3^{\ell-1-r}
\left(
\prod_{j=0}^{r-1}2^{a_{s+j}+1}
\right)
w_{s+r}.
```

For every $z$ and $w=Az$,

```math
\boxed{
A_Iz_t-B_Iz_s=\Theta_I(w).}
\tag{CTF-R7a.1}
```

Consequently the three scale fields contract to boundary-bit recurrences:

```math
\boxed{
\Theta_I(Q_{B+1}^{\mathrm{mod}})
=
\frac{
\Theta_I(Q_B^{\mathrm{mod}})
-A_Ib_{B,t}
+B_Ib_{B,s}
}{2},}
\tag{CTF-R7a.2}
```

```math
\boxed{
\Theta_I(\operatorname{Carry}_{B+1}^{\mathrm{ar}})
=
\frac{
\Theta_I(\operatorname{Carry}_B^{\mathrm{ar}})
-A_I\beta_{B,t}
+B_I\beta_{B,s}
}{2},}
\tag{CTF-R7a.3}
```

and

```math
\boxed{
\Theta_I(\operatorname{Sync}_{B+1})
=
\frac{
\Theta_I(\operatorname{Sync}_B)
-A_I(b_B-\beta_B)_t
+B_I(b_B-\beta_B)_s
}{2}.}
\tag{CTF-R7a.4}
```

**Proof.** Successive substitution in $Az=w$ proves
(CTF-R7a.1). In particular,
$\Theta_I(Ac)=A_Ic_t-B_Ic_s$. Apply this identity to the three
CTF-R6--R6a scale recurrences; every interior bit term cancels. ∎

When two profiles have different return partitions, these identities apply
only after passing to their common refinement.

### CTF-R7b. Rational cap-deletion contraction

**Status:** Proved for every positive-height legal profile on a fixed
positive-$D$ indexed row in the binary increment strip; no
integral-repayment hypothesis is required.

Put

```math
v:=v^{\mathrm{temp}}(L),
\qquad
y:=A^{-1}v\in\mathbb Q_{>0}^u.
```

For $1\le h\le H$, put

```math
e^{(h)}:=\mathbf1_{\{L\ge h\}},
\qquad
s^{(h)}:=ve^{(h)},
\qquad
\widetilde L:=L-e^{(h)}.
```

Then $\widetilde L$ is legal, has height $H-1$, and

```math
\boxed{
v^{\mathrm{temp}}(\widetilde L)
=
\frac{v+s^{(h)}}2,
\qquad
y(\widetilde L)
=
\frac{
y+A^{-1}s^{(h)}
}{2}.}
\tag{CTF-R7b.1}
```

Positive Green geometry gives the strict coordinatewise contraction

```math
\boxed{
0<y(\widetilde L)<y.}
\tag{CTF-R7b.2}
```

The target obstruction class is

```math
\operatorname{cl}_A(v^{\mathrm{temp}}(\widetilde L))
=
\frac12
\left(
\operatorname{cl}_A(v)
+\operatorname{cl}_A(s^{(h)})
\right).
\tag{CTF-R7b.3}
```

Consequently the oriented edge charge is

```math
\boxed{
\kappa_h(L)
:=
\operatorname{cl}_A
\left(
v^{\mathrm{temp}}(\widetilde L)-v
\right)
=
\frac12
\left(
\operatorname{cl}_A(s^{(h)})
-
\operatorname{cl}_A(v)
\right).}
\tag{CTF-R7b.4}
```

**Proof.** The legal step inequalities survive superlevel deletion, and a
coordinate check proves the source identity. Applying $A^{-1}$ proves the
response identity. Both $s^{(h)}$ and $v-s^{(h)}$ are nonzero and
nonnegative; strict positive Green response therefore places
$A^{-1}s^{(h)}$ strictly between zero and $y$. The cokernel identity follows
from the source identity because multiplication by two is invertible in the
odd-order cokernel. Subtracting $\operatorname{cl}_A(v)$ gives the edge charge.
∎

CTF-R1's obstruction criterion remains the exact additional condition for
an already integral input response to descend to another positive integral
response.

### CTF-R7c. Rational first-return contraction and divided closure

**Status:** Proved for every positive-height legal profile on a fixed
positive-$D$ indexed row in the binary increment strip. Full peeled-state
nonnegativity, pin congruences, and CRT windows retain their integral-sheet
hypotheses.

Put

```math
v:=v^{\mathrm{temp}}(L),
\qquad
y:=A^{-1}v\in\mathbb Q_{>0}^u.
```

Put

```math
e:=e^{\mathrm{top}},
\qquad
q^{\mathrm{peel}}
:=
\frac{v-Ae}{2},
\qquad
x:=A^{-1}q^{\mathrm{peel}}
=
\frac{y-e}{2}.
```

The source $q^{\mathrm{peel}}$ has value $-1$ exactly at top entrances and
is nonnegative elsewhere. At every top entrance $t_i$, one has

```math
x_i:=x_{t_i}=\frac{y_{t_i}}2>0.
```

Let $I_i=[t_i,t_{i+1})$ be the cyclic top-to-top intervals and put

```math
q_i^{\mathrm{FR}}
:=
\Theta_{I_i}(q^{\mathrm{peel}}).
```

Then

```math
\boxed{
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0,
\qquad
\frac{q_i^{\mathrm{FR}}}{B_i}\ge\frac19.}
\tag{CTF-R7c.1}
```

The positive rational entrance states obey the exact divided closure

```math
\boxed{
\prod_i
\left(
1+\frac{q_i^{\mathrm{FR}}}{B_ix_i}
\right)
=
\frac{2^n}{3^u}.}
\tag{CTF-R7c.2}
```

**Proof.** The CTF-R2 top-peel sign and first-repayment calculation is
source-only: the proper prefix residuals are negative powers of three, while
the first repayment residual is
$\sigma4^\ell-3^\ell>0$ for $\sigma\in\{1,2\}$. At an entrance,
$e_{t_i}=0$, so $x_i=y_{t_i}/2>0$. Contracting through the first repayment
and then through the remaining nonnegative sources gives
(CTF-R7c.1). The CTF-R3 normalized minimum is the internal
$\ell=1$ repayment $(4-3)/3^2=1/9$; appending nonnegative sources cannot
lower it. Divide each affine arc equation by $B_ix_i$ and multiply
around the lap; the endpoint ratios telescope to prove
(CTF-R7c.2). ∎

Over the rational branch, the affine equations and positive real
inequalities survive. The complete vector
$x\in\mathbb Z_{\ge0}^u$, its valuations, the integer pin classes, adjacent
congruences, and proper block CRT windows are asserted only on the
synchronized integral branch.

## CTF-R8. Indexed phase conjugacy and unit character transport

**Status:** Proved on a fixed positive-$D$ binary indexed row. The scale-field
statements use the corresponding CTF-R6--CTF-R6a domains; cap and return
annotations retain the typed legal-profile scopes stated below.

Let $a\in\{0,1\}^u$ have weight $z$, put $n=u+z$, and assume

```math
D:=2^n-3^u>1.
```

For a cyclic vector $x$ define the left phase shift

```math
(\mathcal R_sx)_t:=x_{t+s},
```

with indices in $\mathbb Z/u\mathbb Z$. Write

```math
(A_ax)_t:=2^{a_t+1}x_{t+1}-3x_t.
```

Then every shift $s$ gives the exact indexed conjugacy

```math
\boxed{
A_{\mathcal R_sa}\mathcal R_s
=
\mathcal R_sA_a,
\qquad
A_{\mathcal R_sa}
=
\mathcal R_sA_a\mathcal R_{-s}.}
\tag{CTF-R8.1}
```

Consequently, source and response transport together:

```math
\boxed{
A_{\mathcal R_sa}^{-1}(\mathcal R_sq)
=
\mathcal R_s(A_a^{-1}q).}
\tag{CTF-R8.2}
```

Within the CTF-R6--CTF-R6a scopes, the modular solution, digit debt,
Archimedean quotient and carry, and synchronization defect all rotate
coordinatewise:

```math
\begin{aligned}
\widetilde P_B&=\mathcal R_sP_B,
&
\widetilde Q_B^{\mathrm{mod}}&=\mathcal R_sQ_B^{\mathrm{mod}},
&
\widetilde b_B&=\mathcal R_sb_B,\\
\widetilde Z_B^{\mathrm{ar}}&=\mathcal R_sZ_B^{\mathrm{ar}},
&
\widetilde{\operatorname{Carry}}_B^{\mathrm{ar}}
&=\mathcal R_s\operatorname{Carry}_B^{\mathrm{ar}},
&
\widetilde{\operatorname{Sync}}_B&=\mathcal R_s\operatorname{Sync}_B.
\end{aligned}
\tag{CTF-R8.3}
```

Thus transient length, vector period, class-shadow period, Archimedean
extinction depth, synchronization, support cardinality, and cyclic
support-component count are indexed-phase invariants.

The scalar character label does not remain literally fixed. Define

```math
\vartheta_{a,t}
:=
2^{\,t+\sum_{j=0}^{t-1}a_j}3^{u-1-t},
\qquad
\operatorname{Char}_a(q)
:=
\sum_{t=0}^{u-1}\vartheta_{a,t}q_t,
```

and, for $0\le s\le u$,

```math
E_s(a):=\sum_{j=0}^{s-1}(a_j+1),
\qquad
\mu_s(a):=3^s2^{-E_s(a)}\pmod D.
```

Then $\mu_s(a)$ is a unit modulo $D$, and

```math
\boxed{
\operatorname{Char}_{\mathcal R_sa}(\mathcal R_sq)
\equiv
\mu_s(a)\operatorname{Char}_a(q)
\pmod D.}
\tag{CTF-R8.4}
```

For $r,s\ge0$ with $r+s\le u$, the units satisfy the cocycle and full-lap
identities

```math
\boxed{
\mu_{r+s}(a)
\equiv
\mu_r(\mathcal R_sa)\mu_s(a)
\pmod D,
\qquad
\mu_u(a)\equiv1\pmod D.}
\tag{CTF-R8.5}
```

Hence indexed phase transport preserves zero-class status, equality of
simultaneously transported classes, $\gcd(\operatorname{Char}_a(q),D)$, and
additive class order, while usually changing the chosen integer residue
label.

For a normalized legal profile, serialize each cyclic cap component by
$(h,p,\ell)$: height, cyclic start, and cyclic length. Under
$\mathcal R_s$, this token becomes

```math
(h,p-s,\ell).
\tag{CTF-R8.6}
```

For a positive-height legal profile, top entrances and return arcs transport
by the same cyclic rule. A height-zero profile has no top-entrance return
partition, and a source-only object has neither cap nor return data.

**Proof.** At phase $t$,

```math
(A_{\mathcal R_sa}\mathcal R_sx)_t
=
2^{a_{t+s}+1}x_{t+s+1}-3x_{t+s}
=
(\mathcal R_sA_ax)_t,
```

which proves (CTF-R8.1)--(CTF-R8.2). Rotation preserves the unique modular
box representative and commutes with coordinatewise parity, floor, and the
debt step; this proves (CTF-R8.3).

Direct coefficient cancellation gives

```math
\operatorname{Char}_a(A_ax)=Dx_0.
```

If $y=A_a^{-1}q$, the bridge recurrence gives

```math
Dy_{t+1}
\equiv
3\,2^{-(a_t+1)}Dy_t
\pmod D.
```

Here $Dy_t\in\mathbb Z$ because IA-R1.0 gives
$DA_a^{-1}\in M_u(\mathbb Z)$.
Iterating through $s$ phases proves (CTF-R8.4). Since
$E_u(a)=n$ and $2^n\equiv3^u\pmod D$, the full-lap relation follows; splitting
the phase path proves the cocycle on the displayed domain. The full-lap
identity closes its cyclic extension. Multiplication by a unit preserves the
listed class invariants. Level sets, top sets, and their cyclic component
lengths rotate coordinatewise, proving (CTF-R8.6) and the typed return
statement. ∎

### CTF-R8a. Fixed-clock canonical rerooting and physical class unit

**Status:** Proved for normalized legal profiles on a fixed coprime
lower-mechanical clock.

Assume additionally $\gcd(u,z)=1$ and freeze

```math
a_t^{\mathrm{ref}}
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

Let $L\in\mathbb Z_{\ge0}^u$ satisfy

```math
\min_tL_t=0,
\qquad
L_{t+1}\le L_t+a_t^{\mathrm{ref}},
```

and define the physical gap word

```math
\gamma_t
:=
a_t^{\mathrm{ref}}+L_t-L_{t+1}.
\tag{CTF-R8a.1}
```

Put

```math
C_k
:=
u\sum_{t=0}^{k-1}\gamma_t-kz,
\qquad
0\le k<u.
```

Extend this centered walk periodically by $C_{k+u}:=C_k$. The $C_k$ on one
period are pairwise distinct. Let $s_*$ be their unique maximizer and set

```math
\gamma_t^{\mathrm{root}}
:=
\gamma_{t+s_*}.
```

The canonical fixed-clock rooted profile is

```math
\boxed{
L_t^{\mathrm{root}}
:=
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}\gamma_{r+s_*},
\qquad
0\le t\le u.}
\tag{CTF-R8a.2}
```

It is nonnegative, has
$L_0^{\mathrm{root}}=L_u^{\mathrm{root}}=0$, and reconstructs
$\gamma^{\mathrm{root}}$. In terms of the input profile,

```math
\boxed{
L_t^{\mathrm{root}}
=
L_{s_*+t}-L_{s_*}
+
\left(
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}a_{r+s_*}^{\mathrm{ref}}
\right).}
\tag{CTF-R8a.3}
```

The parenthesized mechanical-clock coboundary is generally nonconstant.
Fixed-clock rerooting is therefore not plain coordinate rotation and can
change height, normalized source, cap tree, top-return partition, and all
derived scale seeds.

The quotient is exactly reconstructive. Given
$\gamma^{\mathrm{root}}$ and a phase $p$, put

```math
\gamma_t^{(p)}
:=
(\mathcal R_p\gamma^{\mathrm{root}})_t,
\qquad
d_0:=0,
\qquad
d_{t+1}:=d_t+a_t^{\mathrm{ref}}-\gamma_t^{(p)},
```

and normalize

```math
\boxed{
L_t^{(p)}
:=
d_t-\min_{0\le j<u}d_j.}
\tag{CTF-R8a.4}
```

This is the unique normalized fixed-clock presentation with gap word
$\gamma^{(p)}$. The input profile is recovered at

```math
\boxed{
p\equiv-s_*\pmod u.}
\tag{CTF-R8a.5}
```

The fixed clock and every nonnegative length-$u$ gap word of weight $z$ have
trivial cyclic stabilizer.

Finally, put $H:=\max_tL_t$, $H':=\max_tL_t^{\mathrm{root}}$, and

```math
\chi^{\mathrm{src}}(L)
:=
\operatorname{Char}_{a^{\mathrm{ref}}}(v^{\mathrm{temp}}(L)).
```

Physical rerooting has its own exact character unit:

```math
\boxed{
\chi^{\mathrm{src}}(L^{\mathrm{root}})
\equiv
\nu_{\mathrm{root}}(L)\,
\chi^{\mathrm{src}}(L)
\pmod D,
\qquad
\nu_{\mathrm{root}}(L)
:=
2^{H'-H+L_{s_*}}\mu_{s_*}(a^{\mathrm{ref}}).}
\tag{CTF-R8a.6}
```

Negative exponents are interpreted in the unit group modulo the odd integer
$D$. Hence physical rerooting preserves zero-class status, residue gcd with
$D$, and additive obstruction-class order, though the literal residue
usually changes.

**Proof.** Legality makes $\gamma_t\ge0$, and telescoping gives
$\sum_t\gamma_t=z$. If $C_i=C_j$ for $0\le i<j<u$, then

```math
u\sum_{t=i}^{j-1}\gamma_t=(j-i)z.
```

Coprimality forces $u\mid j-i$, a contradiction. At the unique maximizer,
every proper rooted prefix satisfies

```math
\sum_{r=0}^{t-1}\gamma_{r+s_*}
\le
\left\lfloor\frac{tz}{u}\right\rfloor,
```

which proves nonnegativity in (CTF-R8a.2). Substitution of
(CTF-R8a.1) gives the coboundary formula (CTF-R8a.3).

The recurrence in (CTF-R8a.4) closes because the clock and gap word both
have weight $z$. It reconstructs the requested gaps, and any two solutions
of the first-difference equation differ by a constant, so minimum-zero
normalization is unique. Since
$\gamma^{\mathrm{root}}=\mathcal R_{s_*}\gamma$, the inverse phase is
$-s_*$. A proper period repeated $k>1$ times would make $k$ divide both $u$
and the total weight $z$, proving the stabilizer claim.

For the character law, the IA-R2.1 bridge gauge gives the physical response
coordinate

```math
x_t=2^{L_t-H}y_t.
```

Rerooting sends $x_0^{\mathrm{root}}$ to $x_{s_*}$. Since
$L_0^{\mathrm{root}}=0$,

```math
y_0^{\mathrm{root}}
=
2^{H'-H+L_{s_*}}y_{s_*}.
```

Apply
$\operatorname{Char}_{a^{\mathrm{ref}}}(q)\equiv Dy_0\pmod D$ and the
phase recurrence from CTF-R8.4 to obtain (CTF-R8a.6). Its multiplier is a
unit, proving the class invariants. ∎

CTF-R8 and CTF-R8a provide two different durable maps. Indexed phase
conjugacy transports stored fields by coordinate rotation. Fixed-clock
physical rerooting transports the gap necklace, resets the mechanical clock,
and then requires recomputation of derived source, cap, return, and scale
fields. The physical unit (CTF-R8a.6) checks the recomputed obstruction
class but does not turn the whole reroot map into coordinate transport.

## CTF-R9. Fixed-index cap-layer face algebra and Boolean deletion closure

**Status:** Proved for every normalized legal profile on a fixed
binary-increment indexed row. The source, response, and class statements use
the corresponding fixed odd-determinant bridge operator.

Let $K\in\mathbb Z_{\ge0}^u$ be normalized and legal, and for
$1\le h\le\operatorname{ht}(K)$ define

```math
\mathcal D_hK
:=
K-\mathbf1_{\{K\ge h\}}.
\tag{CTF-R9.1}
```

Every $\mathcal D_hK$ is normalized and legal and has height one less. If

```math
\mathcal S_r(K):=\{t:K_t\ge r\},
```

then

```math
\boxed{
\mathcal S_r(\mathcal D_hK)
=
\mathcal S_{\iota_h(r)}(K),
\qquad
\iota_h(r)
:=
\begin{cases}
r,&r<h,\\
r+1,&r\ge h.
\end{cases}}
\tag{CTF-R9.2}
```

Thus the cap tree of $\mathcal D_hK$ is obtained by deleting original rank
$h$ and contracting parent chains across that rank. A height-one input maps
to the empty height-zero cap tree.

With standard right-to-left operator composition, for
$1\le j<k\le\operatorname{ht}(K)$,

```math
\boxed{
\mathcal D_{k-1}\circ\mathcal D_j
=
\mathcal D_j\circ\mathcal D_k.}
\tag{CTF-R9.3}
```

More generally, fix a normalized legal profile $L$ of height $H$ and a
subset $S\subseteq\{1,\ldots,H\}$. Put

```math
c_S(x)
:=
\left|S\cap\{1,\ldots,x\}\right|,
\qquad
L_t^S
:=
L_t-c_S(L_t).
\tag{CTF-R9.4}
```

For any ordering $(h_1,\ldots,h_m)$ of $S$, define the dynamic threshold

```math
\widehat h_i
:=
h_i-
\left|
\{q<i:h_q<h_i\}
\right|.
\tag{CTF-R9.5}
```

Every $\widehat h_i$ is a valid current layer, and

```math
\boxed{
\mathcal D_{\widehat h_m}\circ\cdots\circ
\mathcal D_{\widehat h_1}(L)
=
L^S.}
\tag{CTF-R9.6}
```

The endpoint is therefore independent of deletion order. If
$\iota_S(r)$ is the $r$-th undeleted original rank, then

```math
\boxed{
\mathcal S_r(L^S)
=
\mathcal S_{\iota_S(r)}(L).}
\tag{CTF-R9.7}
```

The binary step inequality forces $L$ to attain every height
$0,1,\ldots,H$. Hence $S\mapsto L^S$ is injective, and the deletion closure
of one fixed profile is an oriented Boolean lattice.

Writing $v(L)_t:=2^{H-L_t}$, the normalized endpoint source is

```math
\boxed{
v(L^S)_t
=
2^{c_S(L_t)-|S|}v(L)_t.}
\tag{CTF-R9.8}
```

For any adjusted deletion path from $L$ to $L^S$, its normalized source
differences, exact response-numerator differences
$\Delta N_i:=D A^{-1}\Delta v_i$, and actual oriented edge charges telescope:

```math
\boxed{
\sum_i\Delta v_i
=
v(L^S)-v(L),}
\tag{CTF-R9.9}
```

```math
\boxed{
\sum_i\Delta N_i
=
N(L^S)-N(L),}
\tag{CTF-R9.10}
```

and

```math
\boxed{
\sum_i\kappa_i
=
\operatorname{cl}_A
\left(
v(L^S)-v(L)
\right).}
\tag{CTF-R9.11}
```

**Proof.** CTF-R7b proves that every one-step deletion is normalized and
legal and lowers the height by one. Coordinatewise,

```math
\mathcal D_hK_t
=
\begin{cases}
K_t,&K_t<h,\\
K_t-1,&K_t\ge h,
\end{cases}
```

which proves (CTF-R9.2), including its cap-tree interpretation. Applying
this formula twice gives (CTF-R9.3).

For the general subset, suppose $T$ is the set of original layers already
deleted and $h\notin T$. Then

```math
\mathbf1_{\{
L_t-c_T(L_t)\ge h-c_T(h-1)
\}}
=
\mathbf1_{\{L_t\ge h\}}.
\tag{CTF-R9.12}
```

Thus deleting original layer $h$ at its adjusted current threshold subtracts
exactly its original superlevel indicator. Induction proves
(CTF-R9.5)--(CTF-R9.7).

Along a cyclic path from a minimum site to a maximum site, binary legality
allows upward increments of at most one, so every intermediate height is
attained. The sequence $c_S(0),\ldots,c_S(H)$ therefore reconstructs $S$,
proving injectivity and the Boolean-lattice statement. The endpoint height
is $H-|S|$, so direct substitution into the dyadic source definition gives
(CTF-R9.8). Equations (CTF-R9.9)--(CTF-R9.11) are the ordinary telescoping
identities along a path with the already proved common endpoint. ∎

The Boolean normal form is fixed-profile and height-dependent. Individual
edge charges and intermediate states can depend on the deletion order; only
the endpoint and total charge are fixed. Total zero charge does not make
intermediate responses integral. Without the binary-increment hypothesis,
the profile may skip heights and the Boolean injectivity conclusion can
fail. CTF-R9 does not establish a height-uniform finite motif grammar for
scale or first-return histories.

## CTF-R10. Weighted common-refinement return calculus and exchange holonomy

**Status:** Proved on one fixed positive-$D$ binary indexed row. Return and
closure statements require positive-height legal profiles. The dense
calculus is rational; adjacent congruences require a separate integral
response hypothesis.

Fix $a\in\{0,1\}^u$ of weight $z$, put $n=u+z$, and assume

```math
D=2^n-3^u>0
```

and the corresponding indexed bridge operator
$\mathsf A_a^{\mathrm{br}}$. For a legal profile $L$, put

```math
v:=v^{\mathrm{temp}}(L),
\qquad
y:=(\mathsf A_a^{\mathrm{br}})^{-1}v,
\qquad
M:=Dy.
```

For a nonempty cyclic interval $I=[s,t)$ of length $\ell$, define

```math
A_I
:=
\prod_{r=0}^{\ell-1}2^{a_{s+r}+1},
\qquad
B_I:=3^\ell,
```

and

```math
\Theta_I(w)
:=
\sum_{r=0}^{\ell-1}
3^{\ell-1-r}
\left(
\prod_{j=0}^{r-1}2^{a_{s+j}+1}
\right)
w_{s+r}.
```

Then

```math
\boxed{
A_IM_t-B_IM_s
=D\Theta_I(v).}
\tag{CTF-R10.1}
```

For a second profile on the same indexed row, with target-minus-source
difference $\Delta$, subtraction gives

```math
\boxed{
A_I\Delta M_t-B_I\Delta M_s
=D\Delta\Theta_I(v).}
\tag{CTF-R10.2}
```

If $I$ is subdivided in cyclic order as
$I=J_1\cdots J_r$, put

```math
W_k
:=
\left(\prod_{j<k}A_{J_j}\right)
\left(\prod_{j>k}B_{J_j}\right).
```

The native interval data are reconstructed exactly by

```math
\boxed{
A_I=\prod_kA_{J_k},
\qquad
B_I=\prod_kB_{J_k},
\qquad
\Theta_I(w)=\sum_kW_k\Theta_{J_k}(w).}
\tag{CTF-R10.3}
```

Consequently, the sorted union of two positive-height legal profiles'
top-entrance boundaries gives a common-refinement table from which both
native return systems are recovered. An unweighted sum is not valid.

Let $I_0,\ldots,I_{m-1}$ be the common-refinement intervals in cyclic order,
starting at $t_0$, and put

```math
W_i
:=
\left(\prod_{j<i}A_{I_j}\right)
\left(\prod_{j>i}B_{I_j}\right).
```

Full-lap composition of (CTF-R10.2), followed by cancellation of
$D=2^n-3^u$, gives the dense exchange holonomy

```math
\boxed{
\Delta M_{t_0}
=
\sum_iW_i\Delta\Theta_{I_i}(v).}
\tag{CTF-R10.4}
```

Let $e$ be the top-level indicator and define the peeled source and response
numerator by

```math
p:=\frac{v-\mathsf A_a^{\mathrm{br}}e}{2},
\qquad
M^{\mathrm p}:=\frac{M-De}{2}.
```

For

```math
T_I(\Delta e)
:=
A_I\Delta e_t-B_I\Delta e_s,
```

one has

```math
\boxed{
2\Delta\Theta_I(p)
=
\Delta\Theta_I(v)-T_I(\Delta e)}
\tag{CTF-R10.5}
```

and hence

```math
\boxed{
A_I\Delta M_t^{\mathrm p}
-
B_I\Delta M_s^{\mathrm p}
=
D\Delta\Theta_I(p).}
\tag{CTF-R10.6}
```

The full-lap peeled holonomy is

```math
\boxed{
\Delta M_{t_0}^{\mathrm p}
=
\sum_iW_i\Delta\Theta_{I_i}(p).}
\tag{CTF-R10.7}
```

The correction in (CTF-R10.5) is essential when the two top sets differ.

For either positive-height profile separately, let its native top-to-top
arcs have contraction factors $A_i,B_i$, positive peeled entrance
numerators $M_i^{\mathrm p}$, and positive first-return contractions
$q_i^{\mathrm{FR}}\in\mathbb Z_{>0}$. Then

```math
A_iM_{i+1}^{\mathrm p}
-
B_iM_i^{\mathrm p}
=
Dq_i^{\mathrm{FR}},
```

and the rational divided closure is

```math
\boxed{
\prod_i
\frac{
B_iM_i^{\mathrm p}+Dq_i^{\mathrm{FR}}
}{
B_iM_i^{\mathrm p}
}
=
\frac{2^n}{3^u}.}
\tag{CTF-R10.8}
```

Only when $M\in D\mathbb Z^u$ may one set
$x_i=M_i^{\mathrm p}/D\in\mathbb Z_{\ge0}$ and infer

```math
\boxed{
B_ix_i\equiv-q_i^{\mathrm{FR}}\pmod{A_i},
\qquad
A_ix_{i+1}\equiv q_i^{\mathrm{FR}}\pmod{B_i}.}
\tag{CTF-R10.9}
```

These are adjacent congruences, not the stronger CTF-R2 pin classes, and
they do not by themselves certify a proper block CRT window.

**Proof.** CTF-R7a applied to
$\mathsf A_a^{\mathrm{br}}M=Dv$ gives (CTF-R10.1), and subtraction gives
(CTF-R10.2). The two-segment identity

```math
\Theta_{J_1J_2}(w)
=
B_{J_2}\Theta_{J_1}(w)
+
A_{J_1}\Theta_{J_2}(w)
```

proves (CTF-R10.3) by induction. Composing the interval equations around
the indexed cycle proves (CTF-R10.4). The identities

```math
2\Delta M^{\mathrm p}=\Delta M-D\Delta e,
\qquad
\Theta_I(\mathsf A_a^{\mathrm{br}}\Delta e)=T_I(\Delta e)
```

give (CTF-R10.5)--(CTF-R10.7). CTF-R7c supplies positive rational
first-return contraction and multiplication around the lap, proving
(CTF-R10.8). Under the additional integral-response hypothesis, reduction
of the arc equation modulo $A_i$ and $B_i$ proves (CTF-R10.9). ∎

A height-zero profile has no top entrance or native return partition, so
all return, refinement, peel, closure, and congruence fields are
inapplicable. A rooted edge occurrence enters this calculus only after its
indexed presentation has been reconstructed exactly. CTF-R10 neither
constructs a legal edit nor identifies a finite motif grammar.

## CTF-R11. Exact rooted unit-cell prefix-extrema decoder

**Status:** Proved for accepted normalized unit edits on a fixed coprime
lower-mechanical clock in the binary strip. The result is a row-global
hierarchical decoder, not a flat motif or finite grammar.

Fix

```math
u\ge2,
\qquad
0<z<u,
\qquad
\gcd(u,z)=1,
```

and the fixed lower-mechanical clock

```math
a_t^{\mathrm{ref}}
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

Let $L$ and

```math
L'=L+\sigma\mathbf1_{\{j\}},
\qquad
\sigma\in\{-1,+1\},
```

both be normalized legal fixed-clock profiles. Suppose the source is stored
as its CTF-R8a canonical rooted gap word
$\bar{\boldsymbol\gamma}$ together with its inverse phase $p_0$. Then the
row context, $\bar{\boldsymbol\gamma}$, $p_0$, and $(j,\sigma)$ reconstruct
exactly:

1. the normalized target gap word and normalized target levels;
2. the target centered-walk root shift;
3. the target canonical rooted gap word and inverse phase;
4. the target rooted levels and height; and
5. the complete rooted top indicator.

No target endpoint field is an input to this construction.

By CTF-R8a, the source normalized gap is

```math
\boldsymbol\gamma
=
\mathcal R_{p_0}\bar{\boldsymbol\gamma}.
```

The accepted cell edit gives the exact two-point update

```math
\boxed{
\gamma'_t
=
\gamma_t
+
\sigma
\left(
\mathbf1_{\{t=j\}}
-
\mathbf1_{\{t=j-1\}}
\right).}
\tag{CTF-R11.1}
```

In source-root storage coordinates, the changed leaves are
$j+p_0$ and $j-1+p_0$ modulo $u$, with changes $+\sigma$ and $-\sigma$.
Putting

```math
d_t^{\mathrm{norm}}
:=
a_t^{\mathrm{ref}}-\gamma'_t,
\qquad
P_k^{\mathrm{norm}}
:=
\sum_{t=0}^{k-1}d_t^{\mathrm{norm}},
```

recovers the normalized target as

```math
\boxed{
L'_k
=
P_k^{\mathrm{norm}}
-
\min_{0\le r<u}P_r^{\mathrm{norm}}.}
\tag{CTF-R11.2}
```

Define the target centered prefixes

```math
C'_k
:=
u\sum_{t=0}^{k-1}\gamma'_t-kz,
\qquad
0\le k<u.
```

They are pairwise distinct, and hence

```math
\boxed{
s'
:=
\operatorname*{arg\,max}_{0\le k<u}C'_k}
\tag{CTF-R11.3}
```

is unique. The target rooted gap and inverse phase are

```math
\boxed{
\bar{\boldsymbol\gamma}'
=
\mathcal R_{s'}\boldsymbol\gamma',
\qquad
p'=-s'\pmod u.}
\tag{CTF-R11.4}
```

Writing $\beta_t:=\bar\gamma'_t$, the rooted levels, height, and full top
mask are

```math
\boxed{
L_t^{\prime,\mathrm{root}}
=
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}\beta_r,}
\tag{CTF-R11.5}
```

```math
H^{\prime,\mathrm{root}}
:=
\max_tL_t^{\prime,\mathrm{root}},
\qquad
\boxed{
e_t^{\prime,\mathrm{root}}
=
\mathbf1_{\{
L_t^{\prime,\mathrm{root}}
=H^{\prime,\mathrm{root}}
\}}.}
\tag{CTF-R11.6}
```

The top may occur at several phases; the unique-root tie rule in
(CTF-R11.3) must not be applied to (CTF-R11.6).

For a finite integer word $w$, define the constant-dimensional
prefix-extrema summary

```math
\mathcal E(w)
:=
\left(
\ell,\
\operatorname{Tot},\
\operatorname{Lo},\
\operatorname{Hi},\
\operatorname{ArgHi}
\right),
\tag{CTF-R11.7}
```

where $\operatorname{ArgHi}$ is the earliest maximizing prefix. If

```math
E_i=(\ell_i,T_i,m_i,M_i,r_i),
```

then concatenation is represented exactly by

```math
\boxed{
E_1\otimes E_2
=
\left(
\ell_1+\ell_2,\
T_1+T_2,\
\min\{m_1,T_1+m_2\},\
\max\{M_1,T_1+M_2\},\
r
\right),}
\tag{CTF-R11.8}
```

with

```math
r
=
\begin{cases}
r_1,&M_1\ge T_1+M_2,\\
\ell_1+r_2,&M_1<T_1+M_2.
\end{cases}
```

This law is associative with identity $(0,0,0,0,0)$. It is sufficient for
the centered-root and level-extrema queries above. No absolute minimality
among all possible interfaces is claimed.

**Proof.** Substitution of the unit edit into the gap definition proves
(CTF-R11.1); the two changes cancel, preserving total gap weight $z$.
The gap recurrence and minimum-zero normalization prove (CTF-R11.2). For
$0\le i<k<u$, equality $C'_i=C'_k$ would give

```math
u\sum_{t=i}^{k-1}\gamma'_t=(k-i)z,
```

so coprimality would force $u\mid k-i$, a contradiction. This proves
(CTF-R11.3). CTF-R8a then proves (CTF-R11.4)--(CTF-R11.6), including
nonnegativity and exact inverse phase. Prefixes of a concatenation are
either left-block prefixes or the left total plus right-block prefixes,
which proves (CTF-R11.8), its tie convention, and associativity. ∎

A direct construction takes $O(u)$ time and $O(1)$ auxiliary arithmetic
memory apart from the required outputs. A balanced tree of
$\mathcal E$ summaries takes $O(u)$ build time and storage; the two leaf
updates, persistent ancestor recomposition, and target-root query take
$O(\log u)$ time and $O(\log u)$ new nodes. Explicit rooted levels and a
complete $u$-bit top mask still require $O(u)$ time, with an
$\Omega(u)$ output-time lower bound for that mask. Each summary integer
uses $O(\log(uz+1))$ bits.

The displayed decoder depends on the whole source row: its declared cyclic
input-window width is $u$. The logarithmic dynamic root query is a
data-structure bound, not local causality, and no universal lower bound
against a different decoder is claimed.

The structural output must be frozen before target source parity, response,
top, return, or identifier fields are read. After that barrier, a separately
formed target source/response core may enter CTF-R10. Positive-height and
integral return annotations retain CTF-R10's hypotheses. CTF-R11 itself
requires neither $D>0$ nor response integrality, and it neither proves edit
acceptance nor supplies a flat motif, compression theorem, finite phase
transducer, row-substitution law, or stable cross-row grammar.

## CTF-R12. Canonical debt representatives and exact cycle classification

**Status:** Proved. The representative and step-conjugacy statements hold
for every invertible integral $A$ with odd determinant and
$A\equiv I\pmod2$. Eventual identification and the displayed alphabet use
the positive rational-response locus of the canonical binary bridge
operator. The cycle count uses the canonical cyclic cokernel of order $D$.

For an integral matrix $A$ of odd determinant, put

```math
\operatorname{FD}_A^-
:=
\left\{
q\in\mathbb Z^u:
A^{-1}q\in(-1,0]^u
\right\}.
\tag{CTF-R12.1}
```

Every class in $\operatorname{coker}A$ has a unique representative in this
half-open fundamental domain. Write it as

```math
\operatorname{rep}_A^-:
\operatorname{coker}A
\longrightarrow
\operatorname{FD}_A^-.
\tag{CTF-R12.2}
```

For the CTF-R6 debt step

```math
\operatorname{Step}_A^{\mathrm{debt}}(q)
:=
\frac{q-A[q]_2}{2},
```

one has the exact conjugacy

```math
\boxed{
\operatorname{Step}_A^{\mathrm{debt}}
\left(
\operatorname{rep}_A^-(c)
\right)
=
\operatorname{rep}_A^-\left(2^{-1}c\right).}
\tag{CTF-R12.3}
```

Now specialize to
$A=\mathsf A_a^{\mathrm{br}}$ on a positive-$D$ binary row and let
$y=A^{-1}v\in\mathbb Q_{>0}^u$. With the modular debts of CTF-R6,

```math
\boxed{
Q_B^{\mathrm{mod}}
=
\operatorname{rep}_A^-
\left(
2^{-B}\operatorname{cl}_A(v)
\right)}
\tag{CTF-R12.4}
```

for all sufficiently large $B$. On this eventual canonical domain, the
coordinate alphabet sharpens to

```math
\boxed{
a_t=0
\Longrightarrow
Q_{B,t}^{\mathrm{mod}}\in\{-1,0,1,2\},}
\tag{CTF-R12.5}
```

```math
\boxed{
a_t=1
\Longrightarrow
Q_{B,t}^{\mathrm{mod}}\in\{-3,-2,-1,0,1,2\}.}
\tag{CTF-R12.6}
```

In particular, the value $+3$ allowed by CTF-R6's general post-height
estimate is transient.

For the canonical bridge,

```math
\operatorname{coker}A
\cong
\mathbb Z/D\mathbb Z.
```

If a class $c$ has additive order $m\mid D$, the vector orbit of
$\operatorname{rep}_A^-(c)$ has exact period

```math
\boxed{
\operatorname{per}(c)=\operatorname{ord}_m(2).}
\tag{CTF-R12.7}
```

With the convention $\operatorname{ord}_1(2)=1$, the whole canonical domain
decomposes into

```math
\boxed{
\operatorname{FD}_A^-
=
\bigsqcup_{m\mid D}
\frac{\varphi(m)}{\operatorname{ord}_m(2)}
\text{ cycles of length }
\operatorname{ord}_m(2).}
\tag{CTF-R12.8}
```

Hence the vector period equals the class-shadow period on the eventual
canonical orbit. The debt step restricted to $\operatorname{FD}_A^-$ is a
permutation, so no rank can strictly decrease at every nonzero step of that
restricted dynamics.

**Proof.** For $q\in\mathbb Z^u$, let $x=A^{-1}q$. There is a unique
$z\in\mathbb Z^u$ with $x-z\in(-1,0]^u$, so $q-Az$ is the unique
representative of $\operatorname{cl}_A(q)$ in $\operatorname{FD}_A^-$.

Take $q=\operatorname{rep}_A^-(c)$, put $x=A^{-1}q$, and let
$b=[q]_2\in\{0,1\}^u$. Since $A\equiv I\pmod2$,
$q-Ab\in2\mathbb Z^u$, and

```math
A^{-1}
\operatorname{Step}_A^{\mathrm{debt}}(q)
=
\frac{x-b}{2}.
```

When $b_t=0$, the last coordinate lies in $(-1/2,0]$; when $b_t=1$, it lies
in $(-1,-1/2]$. Thus the step remains in
$\operatorname{FD}_A^-$ and represents $2^{-1}c$, proving
(CTF-R12.3).

For (CTF-R12.4), write each positive response coordinate in lowest terms as
$y_t=N_t/d_t$ with $d_t$ odd. Since $A$ is invertible over
$\mathbb Z/2^B\mathbb Z$, the source congruence implies
$P_B\equiv y\pmod{2^B}$ in the $2$-local coordinates. Thus
$d_tP_{B,t}\equiv N_t\pmod{2^B}$ and
$0\le P_{B,t}<2^B$. Once $2^B>N_t$, either $y_t$ is an integer and
$P_{B,t}=y_t$, or $d_tP_{B,t}>N_t$. In both cases

```math
\frac{y_t-P_{B,t}}{2^B}\in(-1,0].
```

Since
$A^{-1}Q_B^{\mathrm{mod}}=(y-P_B)/2^B$ and CTF-R6 gives its class,
uniqueness of the representative proves (CTF-R12.4). If
$x=A^{-1}Q_B^{\mathrm{mod}}\in(-1,0]^u$, then

```math
Q_{B,t}^{\mathrm{mod}}
=
2^{a_t+1}x_{t+1}-3x_t.
```

The strict interval bounds are $-2<Q_{B,t}^{\mathrm{mod}}<3$ for $a_t=0$
and $-4<Q_{B,t}^{\mathrm{mod}}<3$ for $a_t=1$, which give
(CTF-R12.5)--(CTF-R12.6) by integrality.

Finally, (CTF-R12.3) identifies the restricted debt step with multiplication
by $2^{-1}$ on the cyclic cokernel. A class of additive order $m$ therefore
has exact period $\operatorname{ord}_m(2)$. There are $\varphi(m)$ classes
of order $m$, proving (CTF-R12.7)--(CTF-R12.8) and the permutation
conclusion. ∎

For the three CTF-E8 pilot rows, (CTF-R12.8) gives the exact vector-cycle
counts

```math
(5,3):\ 1+\frac4{4}=2,
\qquad
(7,4):\ 1+\frac{46}{23}=3,
\qquad
(8,5):\ 1+\frac{12}{12}=2.
```

Thus the observed total of seven cycles and the equality of vector and
class-shadow periods on those rows are consequences of the theorem, not
additional empirical regularities.

This result classifies the eventual debt arithmetic. It does not classify
which canonical states are reached by legal profiles, bound the finite
transient uniformly across rows, or prove cap descent.

### CTF-R12a. Finite space--scale code for same-class exchanges

**Status:** Proved for the CTF-R7 positive class-neutral pairs on one fixed
indexed bridge row.

Let

```math
z:=\widetilde y-y\in\mathbb Z^u.
```

Choose any $B_0$ for which CTF-R7's coalescence conclusion holds. Then

```math
\boxed{
z
=
\sum_{B=0}^{B_0-1}
2^B
\left(
\widetilde b_B-b_B
\right),
\qquad
\widetilde b_B-b_B\in\{-1,0,1\}^u.}
\tag{CTF-R12a.1}
```

If
$S=\operatorname{supp}(\Delta Q_0^{\mathrm{mod}})$, then

```math
\boxed{
\operatorname{supp}(\Delta Q_B^{\mathrm{mod}})
\subseteq
\bigcup_{j=0}^B(S-j),
\qquad
\operatorname{supp}(\Delta b_B)
\subseteq
\operatorname{supp}(\Delta Q_B^{\mathrm{mod}}).}
\tag{CTF-R12a.2}
```

Thus every same-class exchange has a finite signed-digit code and a finite
backward causal cone before coalescence.

**Proof.** CTF-R6 reconstructs
$P_B=\sum_{j=0}^{B-1}2^jb_j$, while CTF-R7 gives
$\Delta P_{B_0}=z$; subtraction proves (CTF-R12a.1). Iterating CTF-R6's
one-step causal-support inclusion proves the first part of
(CTF-R12a.2). A differing parity bit at a coordinate requires a nonzero debt
difference there, proving the second. ∎

The finite cone is an exact arithmetic object. CTF-R12a does not prove that
it splits into smaller legal exchanges or define a well-founded legal
exchange rank.

## CTF-R13. Legal-profile lattice and cokernel valuation

**Status:** Proved for endpoint-displayed normalized legal profiles on one
fixed binary bridge clock. The cokernel statements additionally use the
fixed positive-$D$ bridge operator.

Display the root twice and define

```math
\operatorname{Legal}(a)
:=
\left\{
L:
L_0=L_u=0,\quad
L_t\in\mathbb Z_{\ge0},\quad
L_{t+1}\le L_t+a_t
\quad(0\le t<u)
\right\}.
\tag{CTF-R13.1}
```

Pointwise minimum and maximum make this a finite distributive lattice:

```math
\boxed{
(L\wedge M)_t=\min\{L_t,M_t\},
\qquad
(L\vee M)_t=\max\{L_t,M_t\}.}
\tag{CTF-R13.2}
```

It is also an order-ideal lattice. Put
$U_t=\sum_{r=0}^{t-1}a_r$ and let
$\operatorname{Poset}(a)$ have cells

```math
(t,h),
\qquad
1\le t<u,
\qquad
1\le h\le U_t,
```

with vertical predecessor relations
$(t,h-1)\prec(t,h)$ for $h>1$ and slanted predecessor relations

```math
(t,h-a_t)\prec(t+1,h)
\qquad
\left(
1\le t<u-1,\ h>a_t
\right).
\tag{CTF-R13.3}
```

Then

```math
\boxed{
L
\longmapsto
\operatorname{Ideal}(L)
:=
\{(t,h):1\le h\le L_t\}
}
\tag{CTF-R13.4}
```

is a lattice isomorphism from
$\operatorname{Legal}(a)$ to the order ideals of
$\operatorname{Poset}(a)$.

Fix $H\ge z$ and homogenize the source by

```math
v_t^{\mathrm{temp},[H]}(L):=2^{H-L_t}.
\tag{CTF-R13.5}
```

Since every $L\in\operatorname{Legal}(a)$ has
$\operatorname{ht}(L)\le z$ and $D$ is odd,

```math
\operatorname{cl}_A\left(v^{\mathrm{temp},[H]}(L)\right)=0
\iff
\operatorname{cl}_A\left(v^{\mathrm{temp}}(L)\right)=0.
\tag{CTF-R13.6}
```

Define the family-local obstruction valuation

```math
\operatorname{Obs}_H(L)
:=
\operatorname{cl}_A\left(v^{\mathrm{temp},[H]}(L)\right).
\tag{CTF-R13.7}
```

It obeys

```math
\boxed{
\operatorname{Obs}_H(L\wedge M)
+
\operatorname{Obs}_H(L\vee M)
=
\operatorname{Obs}_H(L)
+
\operatorname{Obs}_H(M).}
\tag{CTF-R13.8}
```

The exact cell expansion is

```math
\boxed{
v^{\mathrm{temp},[H]}(L)
=
2^H\mathbf1
-
\sum_{(t,h)\in\operatorname{Ideal}(L)}
2^{H-h}e_t.}
\tag{CTF-R13.9}
```

Consequently obstruction zero is equivalent to the weighted ideal equation

```math
\boxed{
\sum_{(t,h)\in\operatorname{Ideal}(L)}
2^{-h}\operatorname{cl}_A(e_t)
=
\operatorname{cl}_A(\mathbf1)
\quad\text{in }\operatorname{coker}A.}
\tag{CTF-R13.10}
```

**Proof.** If $L,M$ satisfy the legal step inequality, then

```math
\max\{L_{t+1},M_{t+1}\}
\le
\max\{L_t,M_t\}+a_t,
```

and the same calculation with minimum proves closure under meet and join.
The bound $L_t\le U_t\le z$ gives finiteness, and coordinatewise
min/max is distributive.

Vertical ideal closure is equivalent to each column having the form
$\{1,\ldots,L_t\}$. Slanted ideal closure is equivalent to
$L_{t+1}\le L_t+a_t$. This proves (CTF-R13.4), including preservation of
meet and join.

If $h=\operatorname{ht}(L)$, then
$v^{\mathrm{temp},[H]}(L)=2^{H-h}v^{\mathrm{temp}}(L)$. Multiplication by
$2$ is a
cokernel automorphism, proving (CTF-R13.6). At each coordinate, the pair
$L_t\wedge M_t,L_t\vee M_t$ is a reordering of $L_t,M_t$, so the two
corresponding powers of two have the same sum. Passing that coordinatewise
identity to the cokernel proves (CTF-R13.8).

Finally,

```math
2^{H-L_t}
=
2^H-\sum_{h=1}^{L_t}2^{H-h},
```

which proves (CTF-R13.9). Set its cokernel class to zero and multiply by the
unit $2^{-H}$ to obtain (CTF-R13.10). ∎

CTF-R13 makes legality intrinsic to the finite domain, but it does not prove
that an obstruction fiber is connected, convex, or generated by a finite
family of legal exchanges.

### CTF-R13a. Legal covers, join-irreducibles, and full-order charges

**Status:** Proved for the CTF-R13 endpoint-displayed lattice on one fixed
positive-$D$ binary indexed clock. The nonneutrality conclusion assumes
$D>1$.

Write

```math
A:=\mathsf A_a^{\mathrm{br}},
\qquad
I(L):=\operatorname{Ideal}(L),
\qquad
U_t:=\sum_{\ell=0}^{t-1}a_\ell.
```

An upward lattice cover adds a unique cell $c=(t,h)$, and the following
conditions are equivalent:

```math
\begin{aligned}
I(L^+)&=I(L)\cup\{(t,h)\},
\\
h&=L_t+1,
\qquad
h\le L_{t-1}+a_{t-1},
\\
L^+_t&=L_t+1,
\qquad
L^+_{t'}=L_{t'}\quad(t'\ne t).
\end{aligned}
\tag{CTF-R13a.1}
```

Here $L_0=0$, and the displayed inequalities include the requirement that
$L^+\in\operatorname{Legal}(a)$. Dually, the top cell $(t,L_t)$ is
removable by one downward cover exactly when

```math
L_t\ge1,
\qquad
L_{t+1}\le L_t-1+a_t.
\tag{CTF-R13a.2}
```

For every cell $c=(t,h)\in\operatorname{Poset}(a)$, define the
theorem-local profile

```math
L^{\downarrow c}_{t'}
:=
\begin{cases}
\max\{0,h-U_t+U_{t'}\},&1\le t'\le t,\\
0,&t'=0\ \text{or}\ t<t'\le u.
\end{cases}
\tag{CTF-R13a.3}
```

Then

```math
\operatorname{Ideal}\left(L^{\downarrow c}\right)
=
\mathord\downarrow c.
\tag{CTF-R13a.4}
```

The nonzero join-irreducibles of $\operatorname{Legal}(a)$ are exactly
these principal-ideal profiles, and every $L$ has the canonical
irredundant decomposition

```math
\boxed{
L
=
\bigvee_{c\in\operatorname{Max}I(L)}
L^{\downarrow c}.}
\tag{CTF-R13a.5}
```

Fix a common $H_{\text{hom}}\ge z$. If the cover in (CTF-R13a.1) adds
$c=(t,h)$, then its exact fixed-height source and obstruction charges are

```math
\boxed{
\begin{aligned}
v^{\mathrm{temp},[H_{\text{hom}}]}(L^+)
-
v^{\mathrm{temp},[H_{\text{hom}}]}(L)
&=
-2^{H_{\text{hom}}-h}e_t,
\\
\operatorname{Obs}_{H_{\text{hom}}}(L^+)
-
\operatorname{Obs}_{H_{\text{hom}}}(L)
&=
-2^{H_{\text{hom}}-h}
\operatorname{cl}_A(e_t).
\end{aligned}}
\tag{CTF-R13a.6}
```

Moreover,

```math
\boxed{
\operatorname{ord}
\left(
-2^{H_{\text{hom}}-h}
\operatorname{cl}_A(e_t)
\right)
=D.}
\tag{CTF-R13a.7}
```

Consequently, when $D>1$, no legal cover is class-neutral and the
vertex-induced Hasse graph on every fixed-$H_{\text{hom}}$ obstruction
fiber is edgeless. The same cover remains nonneutral after projection to
every nontrivial divisor quotient of $D$.

Under CTF-R8 indexed phase transport,

```math
\mathsf A^{(k)}
:=
\mathsf A_{\mathcal R_ka}^{\mathrm{br}},
\qquad
\Phi_k:
\operatorname{coker}A
\longrightarrow
\operatorname{coker}\mathsf A^{(k)},
\qquad
\Phi_k(\operatorname{cl}_A(q))
=
\operatorname{cl}_{\mathsf A^{(k)}}(\mathcal R_kq),
```

the charge transports by

```math
\boxed{
\Phi_k
\left(
-2^{H_{\text{hom}}-h}
\operatorname{cl}_A(e_t)
\right)
=
-2^{H_{\text{hom}}-h}
\operatorname{cl}_{\mathsf A^{(k)}}(e_{t-k}).}
\tag{CTF-R13a.8}
```

Its scalar character label is multiplied by the unit $\mu_k(a)$ from
CTF-R8.4. This is indexed source-and-charge transport; it is not a generic
isomorphism of endpoint-displayed legality posets.

**Proof.** A cover of a finite order ideal adds exactly one minimal cell of
its complement. Vertical predecessor closure forces $h=L_t+1$. Its
possible incoming slanted predecessor lies in column $t-1$, and requiring
that predecessor to be present is exactly
$h\le L_{t-1}+a_{t-1}$. This proves (CTF-R13a.1); the maximal-cell dual
gives (CTF-R13a.2).

Moving backward from $(t,h)$ through the slanted relations subtracts
$U_t-U_{t'}$, while vertical closure fills every lower cell. This gives
(CTF-R13a.3)--(CTF-R13a.4). A nonempty ideal in a finite poset is
join-irreducible exactly when it has one maximal cell, and every ideal is
the join of the principal ideals of its maximal cells. This proves
(CTF-R13a.5).

For a cover, only coordinate $t$ changes, so direct subtraction gives

```math
2^{H_{\text{hom}}-h}
-
2^{H_{\text{hom}}-(h-1)}
=
-2^{H_{\text{hom}}-h}.
```

This proves (CTF-R13a.6). The character representative of its class is

```math
-2^{H_{\text{hom}}-h}\vartheta_{a,t},
\qquad
\vartheta_{a,t}
=
2^{\,t+\sum_{\ell<t}a_\ell}3^{u-1-t}.
```

Both $2$ and $3$ are units modulo $D=2^n-3^u$, so this representative is
coprime to $D$. The character identifies the cokernel with
$\mathbb Z/D\mathbb Z$, proving the exact order in (CTF-R13a.7). Finally,
$\mathcal R_ke_t=e_{t-k}$ and CTF-R8 conjugacy give
(CTF-R13a.8). ∎

Join-irreducibles are lattice generators, not automatically exchange atoms.
Full-order single-cell charges do not exclude class-neutral multi-cell
composites.

### CTF-R13b. Cap-deletion ribbons and minimal-zero ideals

**Status:** Proved for the CTF-R13 fixed-clock lattice. The minimal-zero
conclusion is conditional on a nonempty obstruction-zero fiber and a
nonzero empty-ideal class.

Put $A:=\mathsf A_a^{\mathrm{br}}$. Let
$G=\operatorname{ht}(L)>0$, choose $1\le h_0\le G$, put
$k=G-h_0$, and define the proper cap deletion

```math
\mathcal D_{h_0}L
:=
L-\mathbf1_{\{L\ge h_0\}}.
\tag{CTF-R13b.1}
```

Define the theorem-local upper boundary ribbon

```math
\operatorname{Ribbon}_{h_0}(L)
:=
\left\{
(t,L_t):
1\le t<u,\ L_t\ge h_0
\right\}.
\tag{CTF-R13b.2}
```

Then

```math
\boxed{
I(\mathcal D_{h_0}L)
=
I(L)\setminus\operatorname{Ribbon}_{h_0}(L).}
\tag{CTF-R13b.3}
```

The ribbon is an upper order filter in $I(L)$, though it need not be an
antichain. Every reverse linear extension of it realizes the cap deletion
as a chain of legal downward covers.

At one common $H_{\text{hom}}\ge z$,

```math
\boxed{
\begin{aligned}
v^{\mathrm{temp},[H_{\text{hom}}]}(\mathcal D_{h_0}L)
-
v^{\mathrm{temp},[H_{\text{hom}}]}(L)
&=
2^{H_{\text{hom}}-G}\operatorname{Cap}_k(L),
\\
\operatorname{Obs}_{H_{\text{hom}}}(\mathcal D_{h_0}L)
-
\operatorname{Obs}_{H_{\text{hom}}}(L)
&=
2^{H_{\text{hom}}-G}
\operatorname{cl}_A\left(\operatorname{Cap}_k(L)\right).
\end{aligned}}
\tag{CTF-R13b.4}
```

Therefore

```math
\boxed{
\operatorname{Obs}_{H_{\text{hom}}}(\mathcal D_{h_0}L)
=
\operatorname{Obs}_{H_{\text{hom}}}(L)
\iff
\operatorname{cl}_A\left(\operatorname{Cap}_k(L)\right)=0.}
\tag{CTF-R13b.5}
```

This uses the raw cap class. Under each profile's native height, the same
operation is CTF-R9's identity

```math
v^{\mathrm{temp}}(\mathcal D_{h_0}L)
=
\frac{
v^{\mathrm{temp}}(L)+\operatorname{Cap}_k(L)
}{2}.
\tag{CTF-R13b.6}
```

Now define

```math
\mathcal Z_{H_{\text{hom}}}
:=
\left\{
L\in\operatorname{Legal}(a):
\operatorname{Obs}_{H_{\text{hom}}}(L)=0
\right\}.
\tag{CTF-R13b.7}
```

If

```math
\mathcal Z_{H_{\text{hom}}}\ne\varnothing,
\qquad
\operatorname{Obs}_{H_{\text{hom}}}(0)\ne0,
\tag{CTF-R13b.8}
```

then $\mathcal Z_{H_{\text{hom}}}$ has an inclusion-minimal nonzero member
$L_*$. Every proper legal subideal is nonzero:

```math
\boxed{
M<L_*
\quad\Longrightarrow\quad
\operatorname{Obs}_{H_{\text{hom}}}(M)\ne0.}
\tag{CTF-R13b.9}
```

In particular, $L_*$ is cap-primitive:

```math
\boxed{
\operatorname{cl}_A
\left(\operatorname{Cap}_k(L_*)\right)
\ne0
\qquad
\left(
0\le k<\operatorname{ht}(L_*)
\right).}
\tag{CTF-R13b.10}
```

On a coprime row, the temporal gap word
$\mathbf g=(g_t)_t$,

```math
g_t=a_t+L_t-L_{t+1},
```

is primitive automatically. It has length $u$ and weight $z$; an
$m$-fold repetition would force $m\mid u$ and $m\mid z$, contrary to
$\gcd(u,z)=\gcd(u,n)=1$.

**Proof.** Equation (CTF-R13b.3) is coordinatewise: deletion removes the
top cell of precisely each column meeting the superlevel. If such a top
cell has a successor inside $I(L)$, legality forces the successor to be
the top cell of its column, proving the upper-filter assertion.

At an active coordinate, the fixed-height source changes from
$2^{H_{\text{hom}}-L_t}$ to twice that value. Summing those changes and
using

```math
\operatorname{Cap}_k(L)_t
=
2^{G-L_t}\mathbf1_{\{L_t\ge h_0\}}
```

proves (CTF-R13b.4). Its dyadic prefactor is a unit modulo odd $D$, giving
(CTF-R13b.5). Native-height renormalization gives (CTF-R13b.6).

The lattice is finite, so (CTF-R13b.8) has an inclusion-minimal member.
The empty ideal is excluded by the second condition, and minimality gives
(CTF-R13b.9). Every proper cap deletion is a strict proper subideal.
Combining (CTF-R13b.4) with the parent obstruction zero proves
(CTF-R13b.10). The final divisibility argument proves gap-word
primitivity. ∎

On the canonical lower-mechanical nontrivial positive-cycle branch, the
height-zero exclusion CRF-F7, the cokernel criterion, and positive Green
geometry supply
$\operatorname{Obs}_{H_{\text{hom}}}(0)\ne0$. Outside that branch,
condition (CTF-R13b.8) must remain explicit. Ideal minimality does not imply
height minimality, uniqueness, exchange indecomposability, or a
root-independent order across arbitrary phase presentations.

### CTF-R13c. Rational-Catalan cardinality and legal-language entropy

**Status:** Proved from CRF-R6--CRF-R6a and Stirling's formula. The
positive-denominator comparison additionally imports the explicit
two-logarithm bound CC-R11.

Let $u,z\ge1$ with $z\le u$, put $n=u+z$, assume $\gcd(u,z)=1$, and define
the mechanical increment word

```math
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

The legal-profile lattice from CTF-R13 has exact cardinality

```math
\boxed{
\#\operatorname{Legal}(a)
=
\frac1u\binom{n-1}{u-1}
=
\frac1n\binom nu.}
\tag{CTF-R13c.1}
```

This count includes the zero profile. Hence, with
$\operatorname{Legal}_{>0}(a):=\operatorname{Legal}(a)\setminus\{0\}$,

```math
\#\operatorname{Legal}_{>0}(a)
=
\frac1n\binom nu-1.
\tag{CTF-R13c.2}
```

For the asymptotic statement, consider any sequence of such coprime rows
with $n\to\infty$, put $\theta_n:=u/n$, and assume
$\epsilon_{\mathrm{dens}}\le\theta_n\le1-\epsilon_{\mathrm{dens}}$ for
some fixed $\epsilon_{\mathrm{dens}}>0$. Define the theorem-local
binary-entropy function

```math
\operatorname{Ent}_2(\theta)
:=
-\theta\log_2\theta
-(1-\theta)\log_2(1-\theta).
```

Uniform Stirling asymptotics give

```math
\boxed{
\log_2\#\operatorname{Legal}(a)
=
n\operatorname{Ent}_2(\theta_n)
-\frac32\log_2n
-\frac12\log_2\!\bigl(2\pi\theta_n(1-\theta_n)\bigr)
+O_{\epsilon_{\mathrm{dens}}}(n^{-1}).}
\tag{CTF-R13c.3}
```

If additionally $D=2^n-3^u>0$, then CC-R11 gives

```math
10^{-3}n^{-13.3}2^n<D<2^n,
```

and therefore

```math
\boxed{
\log_2
\frac{\#\operatorname{Legal}(a)}D
=
n\bigl(\operatorname{Ent}_2(\theta_n)-1\bigr)
+O_{\epsilon_{\mathrm{dens}}}(\log n).}
\tag{CTF-R13c.4}
```

More generally, for each fixed positive integer $m$,

```math
\boxed{
\log_2
\frac{\#\operatorname{Legal}(a)^m}{D}
=
n\bigl(m\operatorname{Ent}_2(\theta_n)-1\bigr)
+O_{\epsilon_{\mathrm{dens}},m}(\log n).}
\tag{CTF-R13c.5}
```

The same exponential statements hold with
$\operatorname{Legal}_{>0}(a)$ in place of $\operatorname{Legal}(a)$.

At the critical density

```math
\theta_*
:=
\frac1{\lambda_3}
=
\frac1{\log_2 3},
```

one has

```math
\operatorname{Ent}_2(\theta_*)
=
0.9499555271883304\ldots.
```

Thus, if merely $\theta_n\to\theta_*$,

```math
\log_2
\frac{\#\operatorname{Legal}(a)}D
=
-0.0500444728116696\ldots\,n+o(n).
\tag{CTF-R13c.6}
```

If the stronger approximation $|u-\theta_*n|=O(1)$ holds, then

```math
\log_2\#\operatorname{Legal}(a)
=
\operatorname{Ent}_2(\theta_*)n
-\frac32\log_2n
+O(1),
```

and

```math
\log_2
\frac{\#\operatorname{Legal}(a)}D
=
-0.0500444728116696\ldots\,n
+O(\log n).
\tag{CTF-R13c.7}
```

For $m=2$, the corresponding exponent is

```math
2\operatorname{Ent}_2(\theta_*)-1
=
0.8999110543766609\ldots.
```

**Proof.** Let

```math
\operatorname{Comp}_{u,z}
:=
\left\{
\mathbf g=(g_0,\ldots,g_{u-1})\in\mathbb Z_{\ge0}^u:
\sum_tg_t=z
\right\}.
```

Stars and bars gives
$\#\operatorname{Comp}_{u,z}=\binom{n-1}{u-1}$. The cyclic rotation action
on $\operatorname{Comp}_{u,z}$ is free: if a word had a proper repetition number
$d>1$, then $d$ would divide both its length $u$ and its total weight $z$,
contrary to $\gcd(u,z)=1$. Hence there are
$\binom{n-1}{u-1}/u$ cyclic orbits. CRF-R6--CRF-R6a identify these orbits
bijectively with the uniquely maximum-rooted legal profiles, proving
(CTF-R13c.1); the binomial identity and removal of the zero profile give
(CTF-R13c.2).

Uniform Stirling expansion gives

```math
\binom nu
=
\frac{
2^{n\operatorname{Ent}_2(\theta_n)}
}{
\sqrt{2\pi n\theta_n(1-\theta_n)}
}
\left(1+O_{\epsilon_{\mathrm{dens}}}(n^{-1})\right).
```

Division by $n$ and logarithms prove (CTF-R13c.3). The CC-R11 bounds imply
$\log_2D=n+O(\log n)$, proving (CTF-R13c.4); raising the legal count to a
fixed power proves (CTF-R13c.5). Continuity of
$\operatorname{Ent}_2$ proves (CTF-R13c.6). Under
$|u-\theta_*n|=O(1)$, Taylor expansion gives
$n(\operatorname{Ent}_2(\theta_n)-\operatorname{Ent}_2(\theta_*))=O(1)$,
which proves (CTF-R13c.7). ∎

The quotients in (CTF-R13c.4)--(CTF-R13c.5) are exact cardinality budgets.
Interpreting them as expected modular incidences requires a separately
declared uniform-residue model. This result proves no equidistribution,
independence, collision, or obstruction-zero existence statement. The
coprimality hypothesis is essential to the displayed orbit count.

## CTF-R14. Scale-free vertical cap calculus and positive transfer lift

**Status:** Proved for normalized legal profiles on a fixed positive-$D$
binary indexed row. First-return endpoint statements require full
obstruction zero and cap-primitivity; the terminal transfer sum requires
positive integral dense repayment.

Let $L$ have height $H$, put
$A=\mathsf A_a^{\mathrm{br}}$, and for $0\le k\le H$ define the codistance
layer

```math
e^{[k]}:=\mathbf1_{\{H-L=k\}}.
\tag{CTF-R14.1}
```

With $\operatorname{Cap}_{-1}(L):=0$, the cap filtration is

```math
\operatorname{Cap}_k(L)
=
\operatorname{Cap}_{k-1}(L)
+
2^ke^{[k]}.
\tag{CTF-R14.2}
```

Normalize its cokernel class by

```math
\operatorname{NCap}_k(L)
:=
2^{-k}
\operatorname{cl}_A
\left(
\operatorname{Cap}_k(L)
\right),
\qquad
\operatorname{NCap}_{-1}(L):=0.
\tag{CTF-R14.3}
```

Then the powers of two disappear:

```math
\boxed{
\operatorname{NCap}_k(L)
=
2^{-1}\operatorname{NCap}_{k-1}(L)
+
\operatorname{cl}_A(e^{[k]}).}
\tag{CTF-R14.4}
```

Use CTF-R12's representative and put

```math
\operatorname{RepCap}_k(L)
:=
\operatorname{rep}_A^-
\left(
\operatorname{NCap}_k(L)
\right),
```

```math
\operatorname{LayerRep}_k(L)
:=
\operatorname{rep}_A^-
\left(
\operatorname{cl}_A(e^{[k]})
\right).
```

There is a unique
$\operatorname{WallCarry}_k(L)\in\{0,1\}^u$ such that

```math
\boxed{
\operatorname{RepCap}_k(L)
=
\operatorname{Step}_A^{\mathrm{debt}}
\left(
\operatorname{RepCap}_{k-1}(L)
\right)
+
\operatorname{LayerRep}_k(L)
+
A\operatorname{WallCarry}_k(L).}
\tag{CTF-R14.5}
```

If $\operatorname{cl}_A(v^{\mathrm{temp}}(L))=0$ and the tower is
cap-primitive,
then

```math
\operatorname{RepCap}_{-1}(L)
=
\operatorname{RepCap}_H(L)
=0,
\qquad
\operatorname{RepCap}_k(L)\ne0
\quad(0\le k<H).
\tag{CTF-R14.6}
```

The level coloring $k_t:=H-L_t$ reconstructs $L$ and translates legality
exactly to

```math
\boxed{
k_{t+1}\ge k_t-a_t.}
\tag{CTF-R14.7}
```

There is also a positivity-preserving lift. Define

```math
\operatorname{RespCap}_k(L)
:=
A^{-1}\operatorname{Cap}_k(L),
\qquad
\operatorname{CeilCap}_k(L)
:=
\left\lceil
\operatorname{RespCap}_k(L)
\right\rceil,
```

```math
\operatorname{Flow}_k(L)
:=
\operatorname{CeilCap}_k(L)
-
\operatorname{CeilCap}_{k-1}(L),
```

and

```math
\operatorname{Debt}_k^+(L)
:=
A\operatorname{CeilCap}_k(L)
-
\operatorname{Cap}_k(L),
```

with every $k=-1$ object set to zero. Positive Green geometry and monotonicity
of the cap filtration give

```math
\boxed{
\operatorname{Flow}_k(L)\in\mathbb Z_{\ge0}^u.}
\tag{CTF-R14.8}
```

Moreover,

```math
A^{-1}\operatorname{Debt}_k^+(L)
\in[0,1)^u,
```

so

```math
\operatorname{Debt}_k^+(L)
\in
\operatorname{FD}_A^+
:=
\left\{
q\in\mathbb Z^u:
A^{-1}q\in[0,1)^u
\right\}.
\tag{CTF-R14.9}
```

The exact positive transfer identity is

```math
\boxed{
2^ke^{[k]}
=
A\operatorname{Flow}_k(L)
+
\operatorname{Debt}_{k-1}^+(L)
-
\operatorname{Debt}_k^+(L).}
\tag{CTF-R14.10}
```

If $A^{-1}v^{\mathrm{temp}}(L)=\eta\in\mathbb Z_{>0}^u$, then

```math
\boxed{
\sum_{k=0}^H
\operatorname{Flow}_k(L)
=
\eta.}
\tag{CTF-R14.11}
```

For every $k$,

```math
\boxed{
\operatorname{Debt}_k^+(L)=0
\iff
A^{-1}\operatorname{Cap}_k(L)\in\mathbb Z^u
\iff
\operatorname{cl}_A(\operatorname{Cap}_k(L))=0.}
\tag{CTF-R14.12}
```

The bounded ceiling-debt alphabet is

```math
\boxed{
a_t=0
\Longrightarrow
\operatorname{Debt}_{k,t}^+(L)\in\{-2,-1,0,1\},}
\tag{CTF-R14.13}
```

```math
\boxed{
a_t=1
\Longrightarrow
\operatorname{Debt}_{k,t}^+(L)
\in\{-2,-1,0,1,2,3\}.}
\tag{CTF-R14.14}
```

For a nonempty cyclic temporal interval $I=[s,t)$, define the family-local
contracted ceiling debt

```math
\operatorname{GapDebt}_{k,I}(L)
:=
\Theta_I\left(\operatorname{Debt}_k^+(L)\right).
\tag{CTF-R14.15}
```

It satisfies

```math
\boxed{
-B_I
<
\operatorname{GapDebt}_{k,I}(L)
<
A_I.}
\tag{CTF-R14.16}
```

If $e^{[k]}$ vanishes on $I$, contraction of (CTF-R14.10) gives the
source-free gap equation

```math
\boxed{
A_I\operatorname{Flow}_{k,t}(L)
-
B_I\operatorname{Flow}_{k,s}(L)
=
\operatorname{GapDebt}_{k,I}(L)
-
\operatorname{GapDebt}_{k-1,I}(L).}
\tag{CTF-R14.17}
```

Hence

```math
\boxed{
B_I\operatorname{Flow}_{k,s}(L)
\equiv
-
\left(
\operatorname{GapDebt}_{k,I}(L)
-
\operatorname{GapDebt}_{k-1,I}(L)
\right)
\pmod{A_I},}
\tag{CTF-R14.18}
```

```math
\boxed{
A_I\operatorname{Flow}_{k,t}(L)
\equiv
\operatorname{GapDebt}_{k,I}(L)
-
\operatorname{GapDebt}_{k-1,I}(L)
\pmod{B_I}.}
\tag{CTF-R14.19}
```

**Proof.** Equations (CTF-R14.2)--(CTF-R14.4) are direct from the disjoint
codistance-layer decomposition. By CTF-R12, the first two terms on the
right of (CTF-R14.5) represent the class in (CTF-R14.4). Their
$A^{-1}$-coordinates lie in $(-2,0]^u$, so adding one $A$-column exactly in
coordinates at or below the excluded wall $-1$ produces the unique
representative in $(-1,0]^u$. This proves (CTF-R14.5).
Full obstruction zero gives the endpoint in (CTF-R14.6), while
cap-primitivity gives its nonzero proper states. Substitution of
$L_t=H-k_t$ proves (CTF-R14.7).

The cap responses increase coordinatewise because the caps do and $A^{-1}$
has strictly positive entries. Their coordinatewise ceilings therefore
increase, proving (CTF-R14.8). The definition of the ceiling debt gives
(CTF-R14.9); subtracting two consecutive identities
$A\operatorname{CeilCap}_k=\operatorname{Cap}_k+\operatorname{Debt}_k^+$
proves (CTF-R14.10). On the positive integral sheet,
$\operatorname{CeilCap}_H=A^{-1}v^{\mathrm{temp}}(L)=\eta$, so telescoping
proves
(CTF-R14.11). The three conditions in (CTF-R14.12) are equivalent by the
definition of the ceiling and invertibility of $A$ over $\mathbb Q$.

Write $x=A^{-1}\operatorname{Debt}_k^+(L)\in[0,1)^u$. Then

```math
\operatorname{Debt}_{k,t}^+(L)
=
2^{a_t+1}x_{t+1}-3x_t.
```

The strict ranges are $-3<\operatorname{Debt}_{k,t}^+<2$ for $a_t=0$
and $-3<\operatorname{Debt}_{k,t}^+<4$ for $a_t=1$, proving
(CTF-R14.13)--(CTF-R14.14).

Finally, CTF-R7a gives

```math
\Theta_I(Ac)=A_Ic_t-B_Ic_s.
```

Applied to
$\operatorname{Debt}_k^+=Ax$ with $x\in[0,1)^u$, this proves
(CTF-R14.16). Apply the same contraction to (CTF-R14.10), use the
source-free hypothesis, and reduce the resulting equality modulo $A_I$ and
$B_I$ to obtain (CTF-R14.17)--(CTF-R14.19). ∎

CTF-R14 is a bounded, scale-free reformulation with nonnegative transfer.
It is not a finite-state theorem uniform in the row because
$\lvert\operatorname{FD}_A^\pm\rvert=D$, and it does not prove that the
source-free congruences are incompatible with a cap-primitive full-zero
tower.

### CTF-R14a. Raw cap-class collision gives a strict sibling exchange

**Status:** Proved for proper cap deletions of a positive-height normalized
legal profile on a fixed positive-$D$ binary indexed row.

Suppose

```math
0\le i<j<H,
\qquad
\operatorname{cl}_A(\operatorname{Cap}_i(L))
=
\operatorname{cl}_A(\operatorname{Cap}_j(L)).
\tag{CTF-R14a.1}
```

Delete the two corresponding superlevels:

```math
L^{\langle k\rangle}
:=
L-\mathbf1_{\{L\ge H-k\}},
\qquad
k\in\{i,j\}.
\tag{CTF-R14a.2}
```

The children are legal, have height $H-1$, and belong to the same
obstruction class. With

```math
Z
:=
A^{-1}
\left(
\operatorname{Cap}_j(L)
-
\operatorname{Cap}_i(L)
\right),
```

one has

```math
\boxed{
Z\in2\mathbb Z_{>0}^u,}
\tag{CTF-R14a.3}
```

and their responses satisfy the strict coordinatewise order

```math
\boxed{
A^{-1}v^{\mathrm{temp}}\left(L^{\langle j\rangle}\right)
-
A^{-1}v^{\mathrm{temp}}\left(L^{\langle i\rangle}\right)
=
\frac Z2
\in\mathbb Z_{>0}^u.}
\tag{CTF-R14a.4}
```

**Proof.** CTF-R7b gives

```math
v^{\mathrm{temp}}\left(L^{\langle k\rangle}\right)
=
\frac{
v^{\mathrm{temp}}(L)+\operatorname{Cap}_k(L)
}{2}.
```

The raw cap-class equality and invertibility of multiplication by two in the
odd cokernel show that the children have the same class. The cap difference
is nonzero and coordinatewise nonnegative; strict positive Green geometry
therefore gives $Z\in\mathbb Z_{>0}^u$. Every layer in the difference has
weight $2^r$ with $r\ge i+1\ge1$, so the cap difference is even. Since
$A\equiv I\pmod2$, $AZ$ even implies $Z$ even. Applying $A^{-1}$ to the two
child sources proves (CTF-R14a.4). ∎

This collision is between the raw cap classes in (CTF-R14a.1), not merely
between two normalized classes in (CTF-R14.3). The strict sibling exchange
does not by itself admit a legality-preserving decomposition or prove
descent.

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
CTF-R5a shows that the original uniform digit depth has zero carry before
any operator acts. CTF-R5b gives a nonvacuous ordered coordinate only on an
entrance-to-interior overshoot branch, but does not exclude that branch or
legally remove its excursions.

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
| CTF-R5a | CTF-R3b's coordinatewise amplitude bound, odd-determinant modular inversion, and canonical source normalization |
| CTF-R5b | CTF-R5 digit decomposition at the top-adaptive depth and RT-R1 interval composition |
| CTF-R6 | Odd-determinant modular inversion and the audited scale-mechanics derivation |
| CTF-R6a | CTF-R6 plus coordinatewise Archimedean binary division |
| CTF-R7 | CTF-R6 and the audited same-class scale-difference derivation |
| CTF-R7a | Universal interval contraction applied to CTF-R6--CTF-R6a |
| CTF-R7b | CRF-R6 legal deletion, positive Green geometry, and source linearity |
| CTF-R7c | CTF-R2--CTF-R3 source-side repayment plus rational interval contraction |
| CTF-R8 | Indexed bridge conjugacy, IA-R1.0 character isomorphism, and CTF-R6--CTF-R7 typed state fields |
| CTF-R8a | CRF-R6--CRF-R6a maximum rooting, IA-R2.1 bridge gauge, and CTF-R8 character transport |
| CTF-R9 | CTF-R7b plus exact superlevel reindexing and adjusted layer-subset induction |
| CTF-R10 | CTF-R7a--CTF-R7c plus weighted common-refinement composition and top-indicator transport |
| CTF-R11 | CTF-R8a plus the audited two-point gap update and associative prefix-extrema block decoder |
| CTF-R12 | CTF-R6 plus the canonical half-open fundamental-domain section and cyclic-cokernel arithmetic |
| CTF-R12a | CTF-R6--CTF-R7 causal support, reconstruction, and same-class coalescence |
| CTF-R13 | Fixed-root bridge legality, coordinatewise lattice operations, and the canonical cokernel source class |
| CTF-R13a | CTF-R8 indexed phase transport, CTF-R13 order-ideal realization, and the cyclic character weights |
| CTF-R13b | CTF-R1 raw cap obstruction, CTF-R9 legal deletion, and CTF-R13 fixed-height valuation |
| CTF-R13c | CRF-R6--CRF-R6a legal-language bijection, stars and bars, Stirling asymptotics, and the imported CC-R11 denominator bound |
| CTF-R14 | CTF-R7a, CTF-R12, the exact cap filtration, and positive Green geometry |
| CTF-R14a | CTF-R7b, raw cap-class equality, and positive Green geometry |

The byte-exact received sources are:

- [`snapshots/cap-tower-first-return-theory-return-2026-07-27.txt`](snapshots/cap-tower-first-return-theory-return-2026-07-27.txt);
- [`snapshots/positive-closure-theory-return-2026-07-28.txt`](snapshots/positive-closure-theory-return-2026-07-28.txt);
- [`snapshots/ctf-r5-rigidity-theory-return-2026-07-28.txt`](snapshots/ctf-r5-rigidity-theory-return-2026-07-28.txt);
- [`snapshots/ctf-post-pilot-review-theory-return-2026-07-29.txt`](snapshots/ctf-post-pilot-review-theory-return-2026-07-29.txt);
- [`snapshots/ctf-structural-phase-followup-theory-return-2026-07-29.txt`](snapshots/ctf-structural-phase-followup-theory-return-2026-07-29.txt);
- [`snapshots/ctf-closure-theory-return-2026-07-30.txt`](snapshots/ctf-closure-theory-return-2026-07-30.txt).
