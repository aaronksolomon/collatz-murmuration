# Cap-Tower First-Return Results

**Date:** 2026-08-01

**Status:** Active proved-results layer with explicit conjectural boundary

**Scope:** Coprime cap, scale, first-return, root/phase, and cap-boundary-flux
geometry; weighted noncoprime energy; exact proper-quotient atom countermodels

**Governing work ledger:** [`cap-tower-first-return-work-05.md`](../work/cap-tower-first-return-work-05.md)

**Initial proof audit:** [`cap-tower-first-return-proof-audit.md`](../archive/audits/cap-tower-first-return-proof-audit.md)

**IA-05 local theory audit:** [`ia05_local_theory_audit.md`](../../../../../../working_data/ia05_theory_push_20260727/ia05_local_theory_audit.md)

**CTF-R5 rigidity audit:** [`ctf_r5_rigidity_theory_audit_20260728.md`](../../../../../../working_data/cap_tower_first_return/ctf_r5_rigidity_theory_audit_20260728.md)

**CTF-R6 scale-mechanics audit:** [`ctf-scale-mechanics-proof-audit.md`](../archive/audits/ctf-scale-mechanics-proof-audit.md)

**CTF-R7 mechanics-extension audit:** [`ctf-mechanics-extension-proof-audit.md`](../archive/audits/ctf-mechanics-extension-proof-audit.md)

**CTF-R8 root/phase audit:** [`ctf-root-phase-transport-proof-audit.md`](../archive/audits/ctf-root-phase-transport-proof-audit.md)

**CTF-R10 return-refinement audit:** [`ctf-first-return-refinement-proof-audit.md`](../archive/audits/ctf-first-return-refinement-proof-audit.md)

**CTF-R11 rooted edit-block audit:** [`ctf-rooted-edit-block-proof-audit.md`](../archive/audits/ctf-rooted-edit-block-proof-audit.md)

**CTF-R13a--CTF-R13b legal-ideal audit:** [`ctf-legal-ideal-interfaces-proof-audit.md`](../archive/audits/ctf-legal-ideal-interfaces-proof-audit.md)

**CTF-R15 exceptional-skeleton audit:** [`ctf-exceptional-skeleton-proof-audit.md`](../archive/audits/ctf-exceptional-skeleton-proof-audit.md)

**CTF-R16--CTF-R17 theory-snapshot audit:** [`ctf-theory-snapshot-directions-proof-audit-2026-07-30.md`](../directions/ctf-theory-snapshot-directions-proof-audit-2026-07-30.md)

**CTF-R17c--CTF-R19a sparse-defect audit:** [`ctf-sparse-defect-proof-audit-2026-07-31.md`](../archive/audits/ctf-sparse-defect-proof-audit-2026-07-31.md)

This file follows
[`docs/research/results-file-standard.md`](../../../../results-file-standard.md),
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
  [`IA-R1`](../../../canonical-results-consolidation/family-drafts/ia-r1-cyclic-transfer-and-obstruction-results.md);
- legal layers, positive Green geometry, and shifted-boundary coarea from
  [`IA-R2`](../../../canonical-results-consolidation/family-drafts/ia-r2-legal-transfer-boundary-and-green-results.md);
- positive dense repayment, exact valuations, top peel, and noncoprime sheet
  energy from
  [`IA-R3`](../../../canonical-results-consolidation/family-drafts/ia-r3-integral-repayment-and-sheets-results.md);
- the conditional closest-row grammar from
  [`IA-R5`](../../../canonical-results-consolidation/family-drafts/ia-r5-low-height-span-and-localization-results.md);
- and the zero-bridge nontrivial-cycle exclusion from
  [`CRF-F7`](../../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md).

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
\operatorname{chg}_{\mathrm{cl},h}(L)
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
\sum_i\operatorname{chg}_{\mathrm{cl},i}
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

### CTF-R15. Odd-state normalization and component lowering

**Status:** Proved on the positive integral CTF-R2--CTF-R3 branch.

Define the actual odd state

```math
X_t^{\mathrm{odd}}
:=
2^{L_t-H}\eta_t.
\tag{CTF-R15.1}
```

Then every $X_t^{\mathrm{odd}}$ is a positive odd integer and

```math
\boxed{
2^{g_t+1}X_{t+1}^{\mathrm{odd}}
-3X_t^{\mathrm{odd}}
=1,}
\qquad
g_t=a_t+L_t-L_{t+1}.
\tag{CTF-R15.2}
```

At every top entrance $t_i$, the CTF-R2 entrance amplitude is
$x_i=X_{t_i}^{\mathrm{odd}}$ and

```math
\boxed{x_i\equiv3\pmod4.}
\tag{CTF-R15.3}
```

For $1\le h\le H$, let $J_h:=\{t:L_t\ge h\}$. If $E$ is any nonempty union
of cyclic components of $J_h$, put

```math
e_E:=\mathbf1_E,
\qquad
s_E:=v^{\mathrm{temp}}(L)e_E,
\qquad
L^E:=L-e_E.
\tag{CTF-R15.4}
```

Then $L^E$ is legal and remains canonically rooted. At every common
homogenizing height $H_{\mathrm{hom}}\ge H$,

```math
\boxed{
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L^E)
-
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L)
=
2^{H_{\mathrm{hom}}-H}s_E.}
\tag{CTF-R15.5}
```

Consequently,

```math
\boxed{
\operatorname{Obs}_{H_{\mathrm{hom}}}(L^E)=0
\iff
\operatorname{cl}_{\mathsf A_a^{\mathrm{br}}}(s_E)=0}
\tag{CTF-R15.6}
```

whenever $\operatorname{Obs}_{H_{\mathrm{hom}}}(L)=0$.

**Proof.** Exact repayment valuations make (CTF-R15.1) positive and odd.
Substitution of
$\eta_t=2^{H-L_t}X_t^{\mathrm{odd}}$ in the bridge equation proves
(CTF-R15.2). At a top entrance, CTF-R2 has
$L_{t_i}=H-1$, $L_{t_i+1}=H$, and $g_{t_i}=0$. Reducing
$2X_{t_i+1}^{\mathrm{odd}}-3x_i=1$ modulo four proves
(CTF-R15.3).

For the lowering, the legality inequality is unchanged away from the
boundary of $E$ and weakened at an entrance. At an exit,
$L_t\ge h>L_{t+1}$, so
$L_{t+1}-L_t\le-1\le a_t-1$, which is exactly the strengthened inequality
after lowering the source coordinate. Since $h\ge1$, no zero coordinate is
lowered. Direct subtraction of the two fixed-height sources proves
(CTF-R15.5). Passing to the bridge cokernel and using that multiplication by
a power of two is an automorphism proves (CTF-R15.6). ∎

For an inclusion-minimal zero ideal, CTF-R13b already says that every strict
legal subideal is nonzero. Thus the received lexicographic
$(H,\operatorname{Vol})$ minimality principle is not needed.

### CTF-R15a. Coarea slack and exceptional-skeleton reduction

**Status:** Proved under the CTF-R15 hypotheses.

Let

```math
c_h:=\operatorname{comp}_{\mathrm{temp}}(h),
\qquad
m_{\mathrm{top}}(L):=c_H,
\tag{CTF-R15a.1}
```

and let $\operatorname{rise}(L)$ count temporal edges on which
$L_{t+1}=L_t+1$. Define the canonical coarea slack by

```math
\operatorname{slack}_{\mathrm{co}}(L)
:=
z+1-H-m_{\mathrm{top}}(L).
\tag{CTF-R15a.2}
```

It has the exact decomposition

```math
\boxed{
\operatorname{slack}_{\mathrm{co}}(L)
=
\bigl(z-\operatorname{rise}(L)\bigr)
+
\sum_{h=1}^{H-1}(c_h-1),}
\tag{CTF-R15a.3}
```

and, on the canonical endpoint-displayed clock,

```math
\boxed{\operatorname{slack}_{\mathrm{co}}(L)\ge1.}
\tag{CTF-R15a.4}
```

A top-to-top arc is **standard** precisely when its temporal increments,
height pattern, and CTF-R3 contraction are

```math
(a_t,a_{t+1})=(1,0),
\qquad
(L_t,L_{t+1},L_{t+2})=(H-1,H,H-1),
\tag{CTF-R15a.5}
```

```math
\boxed{
(A_i,B_i,q_i^{\mathrm{FR}})
=(8,9,5),
\qquad
8x_{i+1}-9x_i=5.}
\tag{CTF-R15a.6}
```

Let $e_{\mathrm{exc}}(L)$ be the number of all other top-to-top arcs. Then

```math
\boxed{
1
\le
e_{\mathrm{exc}}(L)
\le
\operatorname{slack}_{\mathrm{co}}(L).}
\tag{CTF-R15a.7}
```

After contracting every maximal standard run, define

```math
\operatorname{rank}_{\mathrm{exc}}(L)
:=
e_{\mathrm{exc}}(L).
\tag{CTF-R15a.8}
```

Thus slack one is necessarily rank one, while the zero-slack branch is
empty.

**Proof.** Each positive rise is the unique entrance to one component of one
positive superlevel, so

```math
\operatorname{rise}(L)=\sum_{h=1}^Hc_h.
```

Substitution of $c_H=m_{\mathrm{top}}$ proves (CTF-R15a.3). The lower
mechanical word has

```math
a_{u-1}
=
z-\left\lfloor\frac{(u-1)z}{u}\right\rfloor
=1.
```

But $L_u=L_0=0\le L_{u-1}$, so this terminal one-edge is not a rise. Hence
$z-\operatorname{rise}(L)\ge1$, proving (CTF-R15a.4).

Since $z/u>\log_2 3-1>1/2$, every cyclic length-two mechanical window
contains a one. Thus the increment word has no cyclic $00$. CTF-R2 gives
peeled sources $(-1,2)$ on (CTF-R15a.5), and direct contraction gives
(CTF-R15a.6).

For $H\ge2$, let $b$ be the number of components of $J_{H-1}$ that meet the
top level. A top transition staying in one such component is standard unless
it contains an edge with $a_t=1$ on which the profile does not rise. These
unused-one witnesses are distinct because the top-to-top arcs partition the
cycle. Crossing arcs consume at most $c_{H-1}-1$ component units; when every
$J_{H-1}$ component meets the top, charge the crossing arc containing the
terminal unused one-edge to that edge and the remaining crossings to the
component units. Therefore

```math
e_{\mathrm{exc}}(L)
\le
\bigl(z-\operatorname{rise}(L)\bigr)
+
\bigl(c_{H-1}-1\bigr)
\le
\operatorname{slack}_{\mathrm{co}}(L).
```

For $H=1$, there are no between-component transitions and distinct unused
one-edges charge every exceptional arc, giving the same bound. If every arc
were standard, the CTF-R3 product identity would give

```math
\frac{2^{u+z}}{3^u}
=
\left(\frac89\right)^{m_{\mathrm{top}}}
<1,
```

contradicting $D>0$. Hence at least one arc is exceptional and
(CTF-R15a.7) follows. Standard-run contraction leaves exactly one vertex per
exceptional arc, proving (CTF-R15a.8). ∎

### CTF-R15b. Standard-run gate and full-modulus low-rank pins

**Status:** Proved under the CTF-R15a hypotheses.

Put $y_i:=x_i+5$. Across $k$ consecutive standard arcs,

```math
\boxed{
y_{\mathrm{in}}=8^ks,
\qquad
y_{\mathrm{out}}=9^ks,
\qquad
s\in4\mathbb Z_{>0}.}
\tag{CTF-R15b.1}
```

If $Y^\sharp$ is any valid common bound $x_i\le Y^\sharp$, then

```math
\boxed{
4\cdot
8^{
\left\lceil
m_{\mathrm{top}}/
\operatorname{slack}_{\mathrm{co}}(L)
\right\rceil-1
}
\le
Y^\sharp+5.}
\tag{CTF-R15b.2}
```

In rank one, put $k=m_{\mathrm{top}}-1$ and let
$(A_E,B_E,q_E^{\mathrm{FR}})$ be the exceptional arc after contraction of
the standard run. Then

```math
A_E=2^{u+z-3k},
\qquad
B_E=3^{u-2k},
\tag{CTF-R15b.3}
```

and the shifted source

```math
\widetilde q_E
:=
q_E^{\mathrm{FR}}+5(A_E-B_E)
\tag{CTF-R15b.4}
```

must satisfy the exact full-modulus pin

```math
\boxed{
\widetilde q_E
=Ds
\in4D\mathbb Z_{>0}.}
\tag{CTF-R15b.5}
```

In rank two, write the contracted shifted circuit as

```math
\widehat A_1y_2-\widehat B_1y_1=\widehat q_1,
\qquad
\widehat A_2y_1-\widehat B_2y_2=\widehat q_2,
\tag{CTF-R15b.6}
```

where

```math
\widehat A_1\widehat A_2=2^{u+z},
\qquad
\widehat B_1\widehat B_2=3^u.
```

Then

```math
\boxed{
\widehat B_2\widehat q_1
+
\widehat A_1\widehat q_2
=Dy_1
\in4D\mathbb Z_{>0},}
\tag{CTF-R15b.7}
```

```math
\boxed{
\widehat A_2\widehat q_1
+
\widehat B_1\widehat q_2
=Dy_2
\in4D\mathbb Z_{>0}.}
\tag{CTF-R15b.8}
```

**Proof.** Equation (CTF-R15a.6) becomes $8y_{i+1}=9y_i$. Iteration and
coprimality of $8^k$ and $9^k$ yield the first two formulas in
(CTF-R15b.1); both endpoint states are divisible by four by CTF-R15.3, so
$s$ is divisible by four. The standard arcs occupy at most
$e_{\mathrm{exc}}$ cyclic runs. One run therefore has length at least
$\lceil m_{\mathrm{top}}/e_{\mathrm{exc}}\rceil-1$, and
CTF-R15a.7 plus $y_{\mathrm{in}}\ge4\cdot8^k$ proves
(CTF-R15b.2).

For rank one, remove the $k$ standard factors $(8,9)$ from the full CTF-R3
products and substitute (CTF-R15b.1) in the remaining exceptional equation.
This proves (CTF-R15b.3)--(CTF-R15b.5). For rank two, eliminate $y_2$ and
$y_1$ successively from (CTF-R15b.6); the product identities turn both
determinants into $D$, giving (CTF-R15b.7)--(CTF-R15b.8). Positivity and
divisibility by four follow from $y_1,y_2\in4\mathbb Z_{>0}$. ∎

These pins use the full modulus $D$ (indeed $4D$), not a prime-local
projection.

### CTF-R15c. Exceptional-window amplitude and digit localization

**Status:** Proved under the CTF-R15 hypotheses, with the amplitude constant
repaired from the received proposal.

Let

```math
\varepsilon:=\varepsilon_{n,u},
\qquad
\vartheta:=2^{\varepsilon/u},
\qquad
G_\vartheta(d):=\sum_{j=0}^{d-1}\vartheta^j,
\qquad
C_H:=\max\{2,2^{H-1}\},
\tag{CTF-R15c.1}
```

and

```math
S_{u,m}(\vartheta)
:=
G_\vartheta(u-2m+2)
+
(m-1)G_\vartheta(2).
\tag{CTF-R15c.2}
```

Every top entrance satisfies

```math
\boxed{
x_i
<
\widehat Y_{n,u,H,m_{\mathrm{top}}}^{\mathrm{ES}}
:=
\frac{4C_H}
{3\varepsilon\log 2}
S_{u,m_{\mathrm{top}}}(\vartheta)
+
C_Hu.}
\tag{CTF-R15c.3}
```

Thus one may use

```math
Y^\sharp
:=
\min\left\{
Y_{n,u,H},
\widehat Y_{n,u,H,m_{\mathrm{top}}}^{\mathrm{ES}}
\right\}.
\tag{CTF-R15c.4}
```

For

```math
r_{\mathrm{CRT}}
:=
1+\left\lfloor\log_{36}Y^\sharp\right\rfloor,
\tag{CTF-R15c.5}
```

if $m_{\mathrm{top}}>2r_{\mathrm{CRT}}$, every proper two-sided radius
$r_{\mathrm{CRT}}$ top-arc window determines a least nonnegative CRT
representative $c_i$ modulo a modulus at least $36^{r_{\mathrm{CRT}}}$.
Every candidate must pass

```math
\boxed{
1\le c_i\le Y^\sharp,
\qquad
c_i\equiv3\pmod4.}
\tag{CTF-R15c.6}
```

Identical decorated proper windows would force the same state and hence a
periodic temporal gap word, contradicting CTF-R13b.

Finally, choose $B$ with $2^B>2Y^\sharp$. The CTF-R5 high-digit state
$\eta_{\mathrm{hi}}^{(B)}$ vanishes on every standard arc:

```math
\boxed{
\eta_{\mathrm{hi},t}^{(B)}=0
\quad\text{at every phase of every standard arc}.}
\tag{CTF-R15c.7}
```

Hence all nontrivial high-digit excursions are localized to at most
$\operatorname{slack}_{\mathrm{co}}(L)$ exceptional arcs.

**Proof.** Mechanical balance on an interval of length $d$ gives

```math
-1+\frac{d\varepsilon}{u}
<
\log_2\frac{A_I}{B_I}
<
1+\frac{d\varepsilon}{u}.
```

Expanding the contracted source and retaining only its positive terms gives

```math
\frac{q_i^{\mathrm{FR}}}{B_i}
<
\frac{2C_H}{3}G_\vartheta(\ell_i).
```

Since each top arc has length at least two, discrete convexity bounds the
sum by (CTF-R15c.2). Apply the CTF-R3 closure identity at a minimal entrance
state and $\log_2(1+t)<t/\log 2$ to obtain

```math
x_*
<
\frac{2C_H}{3\varepsilon\log 2}
S_{u,m_{\mathrm{top}}}(\vartheta).
```

Transport from $x_*$ to any other entrance has
$B_I/A_I<2$, while suffix expansion gives
$q_I/A_I<C_Hu$. This proves (CTF-R15c.3).

Every top-to-top arc has temporal length at least two. A radius-$r$ backward
block contributes a ternary modulus at least $3^{2r}$ and the forward block
a coprime dyadic modulus at least $2^{2r}$, so the combined modulus is at
least $36^r$. Equations (CTF-R15.3)--(CTF-R15c.4) prove
(CTF-R15c.5)--(CTF-R15c.6); deterministic continuation proves the repeated
window consequence.

At a top entrance, $\eta_t=2x_i<2^B$. On a standard arc its sole internal
top state is $(3x_i+1)/2<2Y^\sharp<2^B$. These are every phase of a standard
arc, proving (CTF-R15c.7). ∎

The received smaller additive term $2C_Hu/3$ was unsupported; the proved
term is $C_Hu$. No singleton-lift theorem or finite carry language follows
from CTF-R15c.

## CTF-R16. Exceptional-rank and coarea parameter forcing

**Status:** Proved on the positive integral CTF-R3 branch, using CTF-R3b,
CTF-R15a--CTF-R15b, and the imported Gouillon estimate RBN-R9.3 for the
row-uniform conclusions.

Put

```math
H:=\operatorname{ht}(L),
\qquad
m:=m_{\mathrm{top}}(L),
\qquad
\sigma:=\operatorname{slack}_{\mathrm{co}}(L),
\qquad
e:=e_{\mathrm{exc}}(L).
```

CTF-R15a gives

```math
H+m+\sigma=z+1,
\qquad
\sigma\ge1,
\qquad
1\le e\le\min\{m,\sigma\}.
\tag{CTF-R16.1}
```

Define the theorem-local amplitude denominator and run allowance

```math
c_{\mathrm{amp}}
:=
3(2^{1/u}-1)(2^{\varepsilon_{n,u}/u}-1),
\qquad
\Gamma_{\mathrm{run}}
:=
\log_2\frac7{c_{\mathrm{amp}}}.
\tag{CTF-R16.2}
```

Then

```math
\boxed{
4\cdot
8^{\lceil m/e\rceil-1}
\le
Y_{n,u,H}+5,
}
\tag{CTF-R16.3}
```

and

```math
\boxed{
3\left\lceil\frac me\right\rceil
<
H-1+\Gamma_{\mathrm{run}}.
}
\tag{CTF-R16.4}
```

Consequently,

```math
\boxed{
e
>
\frac{3m}{H-1+\Gamma_{\mathrm{run}}},
}
\tag{CTF-R16.5}
```

```math
\boxed{
\sigma
>
\frac{3(z+1-H)}
{H+2+\Gamma_{\mathrm{run}}},
}
\tag{CTF-R16.6}
```

or equivalently

```math
\boxed{
z
<
H-1
+
\frac{\sigma}{3}
\left(
H+2+\Gamma_{\mathrm{run}}
\right).
}
\tag{CTF-R16.7}
```

For the row-uniform version, define theorem-local abbreviations

```math
\mathcal G_{\mathrm{row}}(u)
:=
C_{\mathrm G}
\max\{
\log(c_{\mathrm{LF}}u)+3.1,\ 1000
\},
```

```math
\mathcal B_{\mathrm{run}}(u)
:=
2\log_2u
+
\frac{\mathcal G_{\mathrm{row}}(u)}{\log2}
+
\log_2\frac7{3\log2},
\tag{CTF-R16.8}
```

where

```math
c_{\mathrm{LF}}=1+\frac2{\log3},
\qquad
C_{\mathrm G}
=7200(3.409+1.705)\log3<40{,}452.
```

Then

```math
\Gamma_{\mathrm{run}}
<
\mathcal B_{\mathrm{run}}(u).
\tag{CTF-R16.9}
```

Writing

```math
\beta_0:=\log_2 3-1,
```

every candidate satisfies

```math
\boxed{
\beta_0u
<
H-1
+
\frac{\sigma}{3}
\left(
H+2+\mathcal B_{\mathrm{run}}(u)
\right).
}
\tag{CTF-R16.10}
```

Along every such sequence with $u\to\infty$,

```math
\boxed{
\operatorname{slack}_{\mathrm{co}}(L)
\left(
\operatorname{ht}(L)+\log u
\right)
=\Omega(u).
}
\tag{CTF-R16.11}
```

**Proof.** The $m-e$ standard arcs occupy at most $e$ cyclic runs. One
standard run therefore has length at least

```math
\left\lceil\frac{m-e}{e}\right\rceil
=
\left\lceil\frac me\right\rceil-1.
```

CTF-R15b gives $y_{\mathrm{in}}=8^ks$ with
$s\in4\mathbb Z_{>0}$ across a standard run of length $k$, while CTF-R3b
gives $x_i\le Y_{n,u,H}$. This proves (CTF-R16.3).

Because $u\ge2$ and $0<z<u$,

```math
2^{1/u}-1
\le
\sqrt2-1,
\qquad
2^{\varepsilon_{n,u}/u}-1
<
\frac13.
```

Thus

```math
c_{\mathrm{amp}}
<
\sqrt2-1
<
\frac12,
\qquad
Y_{n,u,H}>2^H\ge2.
```

Put $r=\lceil m/e\rceil$. Then

```math
2^{3r-1}
\le
Y_{n,u,H}+5
<
\frac72Y_{n,u,H}
=
\frac{7\,2^{H-2}}{c_{\mathrm{amp}}},
```

which proves (CTF-R16.4). Since $r\ge m/e$, (CTF-R16.5) follows.
Substitute $e\le\sigma$ and
$m=z+1-H-\sigma$ to obtain (CTF-R16.6)--(CTF-R16.7).

For the row-uniform conclusion, put

```math
\mathcal L
:=
n\log2-u\log3
=
\varepsilon_{n,u}\log2.
```

RBN-R9.3 gives

```math
\mathcal L
\ge
\exp\left(-\mathcal G_{\mathrm{row}}(u)\right).
```

For each of the two positive arguments, the elementary bound
$e^x-1>x$ gives

```math
c_{\mathrm{amp}}
>
\frac{3\log2}{u^2}\mathcal L,
```

so taking binary logarithms proves (CTF-R16.9). Finally,
$D>0$ gives $\beta_0u<z$. Insert (CTF-R16.9) into
(CTF-R16.7) to obtain (CTF-R16.10). Since
$\mathcal B_{\mathrm{run}}(u)=O(\log u)$ and $\sigma,H\ge1$,
(CTF-R16.11) follows. ∎

The last display is product control. It does not separately force large
coarea slack when height is unrestricted, nor does it produce a finite
decorated grammar.

### CTF-R16a. Explicit low-height/small-slack rectangles

**Status:** Proved under CTF-R16 and the imported IA-R9.0 positive-cycle
length bound.

Put

```math
u_0:=137{,}500{,}000{,}000,
\qquad
B_*:=60{,}678{,}078.
```

If positive integers $H_0,\sigma_0$ satisfy

```math
\boxed{
12(H_0-1)
+
4\sigma_0(H_0+2+B_*)
\le
7u_0,
}
\tag{CTF-R16a.1}
```

then no nontrivial positive integer cycle has a CTF profile with

```math
1\le H\le H_0,
\qquad
1\le\sigma\le\sigma_0.
\tag{CTF-R16a.2}
```

In particular, each of the following rectangles is empty:

```math
\begin{array}{c|c}
H_0&\sigma_0\\
\hline
1{,}000{,}000&3{,}900\\
1{,}000{,}000{,}000&200\\
10{,}000{,}000{,}000&20.
\end{array}
\tag{CTF-R16a.3}
```

The slack-one specialization gives the exact necessary height bound

```math
\boxed{
\operatorname{slack}_{\mathrm{co}}(L)=1
\quad\Longrightarrow\quad
\operatorname{ht}(L)
\ge
60{,}141{,}080{,}481.
}
\tag{CTF-R16a.4}
```

**Proof.** On $u\ge u_0$, every term of
$\mathcal B_{\mathrm{run}}(u)/u$ is decreasing. For the maximum term this
follows because both

```math
\frac{\log(c_{\mathrm{LF}}u)+3.1}{u}
\quad\text{and}\quad
\frac{1000}{u}
```

are decreasing there. Hence
$\mathcal B_{\mathrm{run}}(u)/u
\le\mathcal B_{\mathrm{run}}(u_0)/u_0$.

The elementary inequalities

```math
u_0<2^{38},
\qquad
c_{\mathrm{LF}}<3,
\qquad
\log(c_{\mathrm{LF}}u_0)+3.1
<
\log(3\cdot2^{38})+3.1
<
1000,
\qquad
\log2>\frac23
```

give

```math
\mathcal B_{\mathrm{run}}(u_0)
<
76
+
\frac32(40{,}452{,}000)
+
2
=
B_*.
\tag{CTF-R16a.5}
```

Also $3^{12}>2^{19}$, so

```math
\beta_0
=
\log_2 3-1
>
\frac7{12}.
\tag{CTF-R16a.6}
```

IA-R9.0 gives $u>u_0$. Under (CTF-R16a.2), the right side of
(CTF-R16.10), divided by $u$, is at most its value at
$(H_0,\sigma_0,u_0)$. Condition (CTF-R16a.1) and
(CTF-R16a.5)--(CTF-R16a.6) then contradict (CTF-R16.10).

For the first row of (CTF-R16a.3), the left side of (CTF-R16a.1) is

```math
962{,}190{,}047{,}988
<
962{,}500{,}000{,}000
=7u_0.
```

The next two left sides are respectively

```math
860{,}542{,}463{,}988,
\qquad
924{,}854{,}246{,}388,
```

so they also pass. With $\sigma_0=1$, (CTF-R16a.1) becomes

```math
16H_0+4B_*-4\le7u_0.
```

Its largest integral solution is $H_0=60{,}141{,}080{,}480$, proving
(CTF-R16a.4). ∎

### CTF-R16b. Complementary standard-run source gate

**Status:** Proved on the positive integral CTF-R3 branch.

Retain

```math
\vartheta:=2^{\varepsilon_{n,u}/u},
\qquad
G_\vartheta(d):=\sum_{j=0}^{d-1}\vartheta^j,
\qquad
C_H:=\max\{2,2^{H-1}\}.
```

For every nonempty consecutive top-entrance-aligned block $I$ of temporal
length $d_I$,

```math
\boxed{
0<
\frac{q_I}{B_I}
<
\frac{2C_H}{3}
G_\vartheta(d_I).
}
\tag{CTF-R16b.1}
```

Now let $k\ge1$ consecutive top arcs be standard. Write
$y=x+5$, and orient the nonempty complementary block $C$ from the run's
output back to its input. Then

```math
y_{\mathrm{in}}=8^ks,
\qquad
y_{\mathrm{out}}=9^ks,
\qquad
s\in4\mathbb Z_{>0},
\tag{CTF-R16b.2}
```

```math
d_C=u-2k,
\qquad
A_C=2^{n-3k},
\qquad
B_C=3^{u-2k}.
\tag{CTF-R16b.3}
```

If

```math
A_Cx_{\mathrm{in}}
-
B_Cx_{\mathrm{out}}
=q_C,
```

then its shifted source satisfies the full-modulus identity

```math
\boxed{
\widetilde q_C
:=
q_C+5(A_C-B_C)
=Ds
\in
4D\mathbb Z_{>0}.
}
\tag{CTF-R16b.4}
```

Consequently, with the canonical row expansion
$\Lambda_{n,u}=2^n/3^u=2^{\varepsilon_{n,u}}$,

```math
\boxed{
4\cdot9^k(\Lambda_{n,u}-1)
<
\frac{2C_H}{3}
G_\vartheta(u-2k)
+
5\left(
\Lambda_{n,u}\left(\frac98\right)^k-1
\right).
}
\tag{CTF-R16b.5}
```

**Proof.** Direct temporal contraction gives

```math
\frac{q_I}{B_I}
=
\sum_{j=0}^{d_I-1}
\frac{q_{t+j}^{\mathrm{peel}}}{3}
\frac{A_{[t,t+j)}}{3^j}.
```

Every positive peeled-source coordinate is at most $C_H$, and mechanical
interval balance gives

```math
\frac{A_{[t,t+j)}}{3^j}
<
2\vartheta^j.
```

The block $I$ is a composition of positive CTF-R3 first-return arcs, so
$q_I>0$. Discarding the negative peeled sources proves the strict upper
bound in (CTF-R16b.1).

Equation (CTF-R15a.6) becomes $8y_{i+1}=9y_i$ on a standard arc.
Iteration and coprimality give (CTF-R16b.2). An all-standard circuit is
impossible by CTF-R15a, so $C$ is nonempty. Removing the run's standard
products gives (CTF-R16b.3), and

```math
\begin{aligned}
\widetilde q_C
&=
A_Cy_{\mathrm{in}}
-
B_Cy_{\mathrm{out}}
\\
&=
(A_C8^k-B_C9^k)s
\\
&=
(2^n-3^u)s,
\end{aligned}
```

proving (CTF-R16b.4). Finally,

```math
\frac{D}{B_C}
=
9^k(\Lambda_{n,u}-1),
\qquad
\frac{A_C}{B_C}
=
\Lambda_{n,u}\left(\frac98\right)^k.
```

Use $s\ge4$ in (CTF-R16b.4) and the strict upper bound
(CTF-R16b.1) to obtain (CTF-R16b.5). ∎

The rank-one case recovers the audited ES-A9.8 gate. The new point is that
the complement may contain any positive number of exceptional arcs. This is
a necessary inequality, not a row-uniform exclusion by itself. The following
two consequences additionally import RBN-R9.3 and hold asymptotically along
positive integral CTF-R3 sequences with $u\to\infty$. A two-case comparison
gives

```math
k\log_2 9
\le
H+O(\log u).
\tag{CTF-R16b.6}
```

Thus, for fixed coarea slack $\sigma$ and a longest standard run,

```math
H
\ge
\frac{\log_2 9}
{\sigma+\log_2 9}
(z+1-\sigma)
-
O(\sigma\log u).
\tag{CTF-R16b.7}
```

Indeed,
$G_\vartheta(u)=(\Lambda_{n,u}-1)/(\vartheta-1)$, while RBN-R9.3 makes
both $(\vartheta-1)^{-1}$ and
$(\Lambda_{n,u}-1)^{-1}$ polynomially bounded in $u$. Dividing
(CTF-R16b.5) by $\Lambda_{n,u}-1$ gives

```math
9^k
\le
2^H u^{O(1)}
+
u^{O(1)}
\left(\frac98\right)^k.
```

If the first term supplies at least half the right side, then
$k\log_2 9\le H+O(\log u)$. If the second does, then
$8^k=u^{O(1)}$, which is stronger. Finally use
$k\ge\lceil m/\sigma\rceil-1$ and
$m=z+1-H-\sigma$ to obtain (CTF-R16b.7).

### CTF-R17. Complementary source and lift pins

**Status:** Proved under the CTF-R3 circuit hypotheses.

For a proper cyclic block $K=[b,a)$, let $J=[a,b)$ be its complement.
Write

```math
A_Jx_b-B_Jx_a=q_J,
\qquad
A_Kx_a-B_Kx_b=q_K.
\tag{CTF-R17.1}
```

Then

```math
\boxed{
Dx_a=B_Kq_J+A_Jq_K,
\qquad
Dx_b=A_Kq_J+B_Jq_K.
}
\tag{CTF-R17.2}
```

In particular,

```math
\boxed{
q_K
\equiv
-A_J^{-1}B_Kq_J
\pmod D.
}
\tag{CTF-R17.3}
```

The residue is independent of how the complementary block $J$ is split
into smaller backward and forward windows.

More locally, fix a vertex $i$ and nonempty disjoint blocks

```math
U=[i-r,i),
\qquad
V=[i,i+s),
\qquad
K=[i+s,i-r),
\qquad
r+s<m.
\tag{CTF-R17.4}
```

Put

```math
N:=B_UA_V,
```

and let $c\in\{0,\ldots,N-1\}$ be the CRT representative determined by

```math
c
\equiv
A_U^{-1}q_U
\pmod{B_U},
\qquad
c
\equiv
-B_V^{-1}q_V
\pmod{A_V}.
\tag{CTF-R17.5}
```

Define

```math
q_K^{(0)}
:=
\frac{
Dc-A_KA_Vq_U-B_KB_Uq_V
}{N}.
\tag{CTF-R17.6}
```

Then $q_K^{(0)}\in\mathbb Z$, and exact contracted boundary gluing for the
fixed block data is equivalent to

```math
\boxed{
x_i=c+Nk,
\qquad
q_K=q_K^{(0)}+Dk
}
\tag{CTF-R17.7}
```

for an integer $k\ge0$, with $k\ge1$ when $c=0$. If
$1\le x_i\le Y$ and $N>Y$, then necessarily

```math
\boxed{
1\le c\le Y,
\qquad
x_i=c,
\qquad
q_K=q_K^{(0)}.
}
\tag{CTF-R17.8}
```

**Proof.** Eliminate $x_a$ and $x_b$ successively from (CTF-R17.1) to
obtain (CTF-R17.2). Here $\gcd(D,6)=1$: the determinant $D$ is odd, and
$D\equiv2^n\pmod3$. Thus the relevant powers of two and three are
invertible modulo $D$, and reduction gives (CTF-R17.3).

For the local split, block contraction gives

```math
A_Ux_i-B_Ux_{i-r}=q_U,
```

```math
A_Vx_{i+s}-B_Vx_i=q_V,
```

```math
A_Kx_{i-r}-B_Kx_{i+s}=q_K.
```

Eliminating the two outer endpoints gives

```math
Nq_K
=
Dx_i-A_KA_Vq_U-B_KB_Uq_V.
\tag{CTF-R17.9}
```

The numerator in (CTF-R17.6) vanishes separately modulo $B_U$ and $A_V$
by (CTF-R17.5), and these moduli are coprime. Hence it is divisible by
$N$. Substituting $x_i=c+Nk$ in (CTF-R17.9) proves
(CTF-R17.7). Positivity of $x_i$ and $0\le c<N$ give the sign restriction
on $k$, while $N>Y$ proves (CTF-R17.8). ∎

The theorem pins the complementary aggregate at the boundary. It does not
by itself verify the nested coordinatewise integrality and legal adjacency
inside $U$, $V$, and $K$. Different splits of the same complement do not
create independent full-$D$ conditions.

### CTF-R17a. Shortest-arc exact global pin

**Status:** Proved for a positive integral CTF-R15/CTF-R16b first-return
circuit with $0<z<u$ that arises from a hypothetical nontrivial positive
integer cycle and has $m_{\mathrm{top}}(L)\ge3$, using the imported CC-R11
denominator bound and IA-R9.0 length bound.

Let $K$ be a shortest top arc, let $J$ be its proper complement, and write
$d_K$ for its temporal length. Then

```math
d_K\le\frac{u}{m_{\mathrm{top}}(L)},
```

```math
\boxed{
0<q_K<D,
}
\tag{CTF-R17a.1}
```

and therefore

```math
\boxed{
q_K
=
\left[
-A_J^{-1}B_Kq_J
\right]_D
\in
\{1,\ldots,D-1\}.
}
\tag{CTF-R17a.2}
```

**Proof.** Put $m=m_{\mathrm{top}}(L)$. CTF-R16b.1 and
$B_KG_\vartheta(d_K)<d_K2^{nd_K/u}$ give

```math
q_K
<
\frac{2u}{3m}\,2^{n-(u+m-n/m)}.
```

Here CTF-R15a supplies
$C_H\le2^{z-m}=2^{n-u-m}$, while
$d_K\le u/m$. Thus the displayed inequality is the sharper form of

```math
q_K
<
\frac23u\,
2^{n-(u+m-n/m)}.
\tag{CTF-R17a.3}
```

The imported CC-R11 estimate

```math
D>10^{-3}n^{-13.3}2^n
```

shows that (CTF-R17a.1) follows from

```math
2^{u+m-n/m}
>
\frac{2000}{3m}u\,n^{13.3}.
\tag{CTF-R17a.4}
```

For $m\ge3$ and $n<2u$,

```math
u+m-\frac nm
>
\frac u3+3.
```

The binary logarithm of the right side of (CTF-R17a.4) is less than

```math
23.3+14.3\log_2u.
```

The difference

```math
\frac u3+3
-
\left(
23.3+14.3\log_2u
\right)
```

is increasing for $u\ge u_0$ and is positive there, using
$u_0=137{,}500{,}000{,}000$ and $\log_2u_0<38$. IA-R9.0 gives
$u>u_0$, proving (CTF-R17a.1). Equation (CTF-R17.3) now gives
(CTF-R17a.2). ∎

This is an exact global-to-local constriction, not source avoidance. Closure
still requires a theorem showing that the complement-predicted residue
cannot belong to the legal local-source set for $K$.

### CTF-R17b. Relaxed terminal-crossing countermodel

**Status:** Proved in the declared free-concatenation CTF-R2a arc model.

Let

```math
E:=(32,27,7),
\qquad
S:=(8,9,5),
\tag{CTF-R17b.1}
```

two members of the CTF-R2a local arc inventory. On a closest coprime row
put

```math
r:=2n-3u,
\qquad
s:=5u-3n.
\tag{CTF-R17b.2}
```

For all sufficiently large such rows, $r,s>0$ and

```math
5r+3s=n,
\qquad
3r+2s=u.
\tag{CTF-R17b.3}
```

Consider the relaxed cyclic arc word

```math
S^sE^r.
```

With $y=5x-7$, the two arc maps are

```math
S:
\quad
y\longmapsto\frac98y+4,
\qquad
E:
\quad
y\longmapsto\frac{27}{32}y.
\tag{CTF-R17b.4}
```

The unique positive rational fixed state before the $S$-run is

```math
\boxed{
y_0
=
\frac{
32\cdot27^r(9^s-8^s)
}{D}.
}
\tag{CTF-R17b.5}
```

Along all sufficiently large upper continued-fraction convergents to
$\log_2 3$, this fixed state is nonintegral. Nevertheless:

1. every finite proper $E/S$ path has arbitrarily large positive integral
   realizations with every state congruent to $3\bmod4$;
2. every fixed backward-$E$/forward-$S$ proper window at the junction has
   one common integral center class, and its center is a strict minimum; and
3. whenever

   ```math
   0<\varepsilon_{n,u}<5-3\log_2 3,
   \tag{CTF-R17b.6}
   ```

   every proper forward prefix from that minimum is subcritical, while the
   full lap is supercritical.

**Proof.** Equations (CTF-R17b.3) are direct substitutions, and the affine
changes in (CTF-R17b.4) follow from
$Ax_{\mathrm{next}}-Bx=q$. Iterating first $S^s$ and then $E^r$ gives
(CTF-R17b.5).

Along these upper convergents, put

```math
\delta
:=
3\log_2 3
\left(
2\log_2 3-3
\right)
>0.
```

Direct substitution of
$s=5u-3n$ and
$n=u\log_2 3+\varepsilon_{n,u}$ gives

```math
n-s\log_2 9
=
\delta u
+
\left(
1+6\log_2 3
\right)
\varepsilon_{n,u}
>
\delta u.
```

Hence $9^s<2^{n-\delta u}$. CC-R11 gives
$D>10^{-3}n^{-13.3}2^n$, so exponential comparison yields

```math
0<9^s-8^s<D.
```

Also $\gcd(D,32\cdot27^r)=1$, so (CTF-R17b.5) is nonintegral. The cyclic arc
word is primitive because it has exactly one nonempty $S$-run and one
nonempty $E$-run.

For either arc, requiring an integral output congruent to $3\bmod4$ is the
single input congruence

```math
Bx+q
\equiv
3A
\pmod{4A}.
```

Its unique input class also satisfies $x\equiv3\pmod4$. Pulling this class
back proves the first claim. At the junction, the backward $E$ condition has
odd-power modulus and the forward $S$ condition has dyadic modulus, so CRT
gives a common arbitrarily large positive center. In the $y$ coordinate,
inverse $E$ steps multiply by $32/27$, while forward $S$ steps send
$y$ to $9y/8+4$; every other window state is therefore strictly larger.

Every prefix inside the $S$-run has multiplier below one. After the full
$S$-run and $j<r$ exceptional arcs, its log-multiplier is at most

```math
\varepsilon_{n,u}
-
\left(
5-3\log_2 3
\right)
<
0.
```

The full multiplier is $2^{\varepsilon_{n,u}}>1$, proving the third claim.
∎

This countermodel does not preserve one actual legal bridge, a globally
common integral amplitude, cap-primitivity, or full integral repayment. It
does prove that local positive-integral realizability, the five-arc
inventory, primitive arc order, and minimum/product geometry cannot by
themselves force a proper forward-supercritical window.

### CTF-R17c. Complete large-row exclusion of the relaxed clumped-tile families

**Status:** Proved in the declared free-concatenation arc model for every
eligible row below, using the imported CC-R11 denominator bound.

Put

```math
\mathsf S:=(8,9,5),
\qquad
\mathsf E_7:=(32,27,7),
\qquad
\mathsf E_{23}:=(32,27,23).
\tag{CTF-R17c.1}
```

Let $r,s\ge1$ and assume

```math
n=5r+3s,
\qquad
u=3r+2s,
\qquad
D=2^n-3^u>0,
\qquad
n\ge232.
\tag{CTF-R17c.2}
```

Equivalently,

```math
r=2n-3u,
\qquad
s=5u-3n.
\tag{CTF-R17c.3}
```

Neither relaxed cyclic word

```math
\mathsf S^s\mathsf E_7^r
\qquad\text{nor}\qquad
\mathsf S^s\mathsf E_{23}^r
```

has a positive integral fixed circuit. More exactly, their transformed fixed
states are respectively

```math
y_0
=
\frac{32\cdot27^r(9^s-8^s)}{D},
\qquad
y=5x-7,
\tag{CTF-R17c.4}
```

and

```math
y_0
=
\frac{48\cdot27^r(9^s-8^s)}{D},
\qquad
y=5x-23,
\tag{CTF-R17c.5}
```

and both are nonintegral.

**Proof.** Positive determinant and (CTF-R17c.2) give

```math
\left(\frac{32}{27}\right)^r
>
\left(\frac98\right)^s.
```

Since

```math
\left(\frac{32}{27}\right)^2
<
\left(\frac98\right)^3,
```

one must have $3r>2s$. Hence

```math
s<\frac{3n}{19}.
```

The exact inequality $9^5<2^{16}$ now gives

```math
9^s<2^{48n/95}.
\tag{CTF-R17c.6}
```

For

```math
f(n)
:=
\frac{47n}{95}-13.3\log_2n-\log_2 1000,
```

the integer certificates

```math
232^{500}<2^{3929},
\qquad
1000^{500}<2^{4983}
```

give $f(232)>28{,}647/95{,}000>0$. Also $f'(n)>0$ for
$n\ge232$, using $\log2>2/3$. CC-R11 therefore gives

```math
D
>
10^{-3}n^{-13.3}2^n
>
2^{48n/95}
>
9^s.
\tag{CTF-R17c.7}
```

Thus $0<9^s-8^s<D$. The affine maps for $\mathsf E_7$ are those in
CTF-R17b. For $\mathsf E_{23}$ they are

```math
\mathsf S:
\quad
y\longmapsto\frac98y+6,
\qquad
\mathsf E_{23}:
\quad
y\longmapsto\frac{27}{32}y.
```

Their compositions give (CTF-R17c.4)--(CTF-R17c.5). Since $D$ is coprime
to six, it is coprime to either displayed prefactor. Integrality would force
$D\mid9^s-8^s$, contradicting (CTF-R17c.7). ∎

This strengthens CTF-R17b's global nonintegrality from a sufficiently large
upper-convergent sequence to every row satisfying (CTF-R17c.2). It does not
change CTF-R17b's proper-path realizability claims or turn free
concatenation into one legal bridge. CTF-R18 below additionally shows that
the clumped order is mechanically illegal whenever $s\ge4$.

## CTF-R18. Four-standard prohibition and linear coarea wedge

**Status:** Proved for the binary lower-mechanical CTF clock with
$n=u+z$, $u\ge2$, $0<z<u$, and $D=2^n-3^u>0$; the profile consequences
add the positive integral CTF-R15a hypotheses.

Define the theorem-local mechanical density

```math
\zeta:=\frac zu.
\tag{CTF-R18.1}
```

The lower-mechanical increment word contains no factor $(10)^4$.
Consequently, no standard top-arc run contains more than three arcs. If

```math
H:=\operatorname{ht}(L),
\qquad
m:=m_{\mathrm{top}}(L),
\qquad
e:=e_{\mathrm{exc}}(L),
\qquad
\sigma:=\operatorname{slack}_{\mathrm{co}}(L),
```

then

```math
\boxed{
m\le4e\le4\sigma,}
\tag{CTF-R18.2}
```

and

```math
\boxed{
H+5\sigma\ge z+1.}
\tag{CTF-R18.3}
```

**Proof.** Positive determinant gives

```math
1+\zeta>\log_2 3.
```

Since $3^7>2^{11}$, one has $\zeta>4/7$. If $(10)^4$ occurred,
its last seven letters would be $0101010$ and would contain only three
ones. Every length-seven factor beginning at phase $t$ has one-count

```math
\left\lfloor\{t\zeta\}+7\zeta\right\rfloor\ge4,
```

a contradiction.

CTF-R15a gives $1\le e\le\sigma$. The $m-e$ standard arcs occupy at most
$e$ cyclic runs, each of length at most three. Thus $m-e\le3e$, proving
(CTF-R18.2). Finally, CTF-R15a's exact ledger
$H+m+\sigma=z+1$ gives (CTF-R18.3). ∎

In particular,

```math
\sigma
\ge
\left\lceil\frac{z+1-H}{5}\right\rceil.
\tag{CTF-R18.4}
```

This is a linear parameter wedge. It does not by itself exclude profiles
with height close to $z$.

### CTF-R18a. Coarea-localized minimum-to-maximum ascent

**Status:** Proved under the positive integral CTF-R15--CTF-R15a
hypotheses.

Choose any phase $r$ with $L_r=0$, let $t$ be the first subsequent cyclic
phase with $L_t=H$, and put

```math
I:=[r,t),
\qquad
G_I^{\mathrm{gap}}
:=
\sum_{j\in I}g_j.
\tag{CTF-R18a.1}
```

Then

```math
\boxed{
G_I^{\mathrm{gap}}\le\sigma.}
\tag{CTF-R18a.2}
```

**Proof.** Put $\Delta_j=L_{j+1}-L_j$. Since
$a_j\in\{0,1\}$ and $\Delta_j\le a_j$,

```math
g_j
=
\left(
a_j-\mathbf1_{\{\Delta_j=1\}}
\right)
+
(-\Delta_j)_+.
\tag{CTF-R18a.3}
```

The first term is the indicator of an unused mechanical one-edge, whose
full-cycle count is $z-\operatorname{rise}(L)$. On $I$, downward variation
has the level-multiplicity expansion

```math
(-\Delta_j)_+
=
\sum_{h=1}^{H-1}
\mathbf1_{\{L_{j+1}<h\le L_j\}}.
```

For each $1\le h<H$, the complementary path from the first maximum back to
the chosen minimum contains at least one of the $c_h$ downward exits from
$\{L\ge h\}$. Hence at most $c_h-1$ occur in $I$. Summing (CTF-R18a.3)
and applying CTF-R15a.3 proves

```math
G_I^{\mathrm{gap}}
\le
z-\operatorname{rise}(L)
+
\sum_{h=1}^{H-1}(c_h-1)
=\sigma.
```

∎

### CTF-R18b. Zero-gap divisibility and slack amplification

**Status:** Proved under CTF-R18a, using CTF-R3b and the theorem-local
CTF-R16 constants; (CTF-R18b.4) additionally uses imported CC-R11.

The state-dependent amplitude bound is

```math
\boxed{
X_t^{\mathrm{odd}}
\le
\frac{2^{L_t}}{c_{\mathrm{amp}}}.}
\tag{CTF-R18b.1}
```

If

```math
g_s=\cdots=g_{s+\ell-1}=0,
\qquad
h=L_s,
```

then

```math
\boxed{
\ell<h+\Gamma_{\mathrm{run}}.}
\tag{CTF-R18b.2}
```

Consequently every positive integral profile in this scope satisfies

```math
\boxed{
H
<
\left(
\Gamma_{\mathrm{run}}+\frac1\zeta
\right)
\left[
(1+\zeta)^{\sigma+1}-1
\right].}
\tag{CTF-R18b.3}
```

Using CC-R11, the run allowance has the row-uniform bound

```math
\boxed{
\Gamma_{\mathrm{run}}
<
15.3\log_2u+26.}
\tag{CTF-R18b.4}
```

**Proof.** CTF-R3b gives

```math
0<\eta_t
\le
\frac{2^H}{c_{\mathrm{amp}}}.
```

Since $X_t^{\mathrm{odd}}=2^{L_t-H}\eta_t$, this proves
(CTF-R18b.1). On a zero-gap run CTF-R15.2 becomes

```math
2(X_{j+1}^{\mathrm{odd}}+1)
=
3(X_j^{\mathrm{odd}}+1),
```

so

```math
2^\ell
\mid
X_s^{\mathrm{odd}}+1.
```

CTF-R16 proves $0<c_{\mathrm{amp}}<1/2$. Therefore

```math
2^\ell
\le
X_s^{\mathrm{odd}}+1
<
\frac{7\cdot2^h}{c_{\mathrm{amp}}}
=
2^{h+\Gamma_{\mathrm{run}}},
```

which proves (CTF-R18b.2).

Partition the CTF-R18a interval into maximal zero-gap runs separated by
positive-gap edges. If $p$ is the number of positive-gap edges, then
$p\le G_I^{\mathrm{gap}}\le\sigma$, so there are at most $\sigma+1$
zero-gap runs. If one starts at height $h$ and has length $\ell$,
lower-mechanical balance and (CTF-R18b.2) give

```math
h_{\mathrm{out}}
<
h+\zeta\ell+1
<
(1+\zeta)h
+
\zeta
\left(
\Gamma_{\mathrm{run}}+\frac1\zeta
\right).
```

A positive-gap edge cannot increase height. Iterating this affine bound
from height zero gives (CTF-R18b.3).

Finally, CC-R11 and $1-e^{-x}<x$ give

```math
\varepsilon_{n,u}\log2
>
10^{-3}n^{-13.3}.
```

Using $e^x-1>x$ in both factors defining $c_{\mathrm{amp}}$, and
$n<2u$, gives

```math
c_{\mathrm{amp}}
>
0.003(\log2)n^{-13.3}u^{-2}
>
0.003(\log2)2^{-13.3}u^{-15.3}.
```

Moreover,

```math
\frac{7\,2^{13.3}}{0.003\log2}<2^{26},
```

using $\log2>2/3$. Taking binary logarithms proves
(CTF-R18b.4). ∎

### CTF-R18c. Cycle-domain coarea-slack floor

**Status:** Proved conditional on the imported verified basin below
$2^{71}$, IA-R9.0, and CC-R11, for a positive integral CTF-R15 profile
arising from a hypothetical nontrivial positive cycle.

Every profile in this scope satisfies

```math
\boxed{
\operatorname{slack}_{\mathrm{co}}(L)\ge40.}
\tag{CTF-R18c.1}
```

Along any such hypothetical sequence with $u\to\infty$,

```math
\boxed{
\sigma
\ge
\frac{
\log_2u-\log_2\log_2u
}{
\log_2(27/17)
}
-O(1).}
\tag{CTF-R18c.2}
```

The leading coefficient is
$1/\log_2(27/17)=1.4982964498\ldots$.

**Proof.** Multiplying the actual odd-state recurrences gives

```math
\frac{2^n}{3^u}
=
\prod_{t=0}^{u-1}
\left(
1+\frac1{3X_t^{\mathrm{odd}}}
\right).
\tag{CTF-R18c.3}
```

Every state of a hypothetical nontrivial cycle lies outside the imported
verified basin. With $x=(3\cdot2^{71})^{-1}$,

```math
(1+x)^{17}<\frac{33}{32},
\qquad
33\cdot3^{17}<32\cdot2^{27}.
```

Indeed, $17x<1/33$ and
$\binom{17}{k}\le17^k$, so the binomial sum is less than
$(1-17x)^{-1}<33/32$. The second comparison is the exact integer inequality

```math
4{,}261{,}625{,}379<4{,}294{,}967{,}296.
```

Equation (CTF-R18c.3) therefore gives

```math
\frac nu<\frac{27}{17}.
\tag{CTF-R18c.4}
```

Thus $1+\zeta<27/17$, while CTF-R18 gives $\zeta>4/7$. Combining
CTF-R18.3, CTF-R18b.3, and CTF-R18b.4 yields the necessary condition

```math
z+1-5\sigma
<
\left(
15.3\log_2u+\frac{111}{4}
\right)
\left[
\left(\frac{27}{17}\right)^{\sigma+1}-1
\right].
\tag{CTF-R18c.5}
```

Assume $\sigma\le39$. The weakest contradiction occurs at $\sigma=39$.
IA-R9.0 gives $u\ge u_*:=137{,}500{,}000{,}001$, and

```math
u_*<2^{38},
\qquad
\left(\frac{27}{17}\right)^{40}<111{,}000{,}000.
```

For the second bound, the exact rational comparisons

```math
\frac{27}{17}<\frac{159}{100},
\qquad
\left(\frac{27}{17}\right)^3<\frac{401}{100},
\qquad
\left(\frac{401}{400}\right)^{13}<\frac{400}{387}
```

give

```math
\left(\frac{27}{17}\right)^{40}
<
2^{26}\frac{212}{129}
<111{,}000{,}000.
```

At $u_*$, the upper envelope in (CTF-R18c.5) is less than

```math
\left(
15.3\cdot38+\frac{111}{4}
\right)
111{,}000{,}000
=67{,}615{,}650{,}000,
```

whereas its left side is greater than

```math
\frac{4u_*}{7}+1-195
=78{,}571{,}428{,}378.
```

For $u\ge u_*$, the derivative of the upper envelope is less than $1/50$:

```math
\frac{15.3}{u\log2}
\left[
\left(\frac{27}{17}\right)^{40}-1
\right]
<
\frac{2{,}547{,}450{,}000}{137{,}500{,}000{,}001}
<\frac1{50},
```

while the lower envelope has derivative $4/7$. The contradiction persists
for every larger $u$, proving (CTF-R18c.1).

For (CTF-R18c.2), put

```math
b:=\frac{27}{17},
\qquad
K(u):=15.3\log_2u+\frac{111}{4}.
```

The same inequalities give

```math
\frac{4u}{7}+1-5\sigma<K(u)b^{\sigma+1}.
```

If $\sigma\ge u/20$, the conclusion is immediate. Otherwise the left side
is greater than $9u/28$. Since $K(u)=O(\log u)$, taking binary logarithms
proves (CTF-R18c.2). ∎

Thus the bounded-slack branch, including $\sigma=1$, is empty only in this
hypothetical-cycle domain. No such exclusion is asserted for a relaxed or
merely positive-integral profile.

## CTF-R19. Coarea-sparse descent-compressed closure

**Status:** Proved under CTF-R18--CTF-R18a on the positive integral coprime
CTF-R15 branch; the contraction algebra is the positive-$D$ specialization
of NDC-R10.

The sign-general imported interface is
[`NDC-R10`](../../../shared-research/negative-determinant-cycles/results/negative-determinant-cycles-results.md#ndc-r10-descent-compressed-exact-closure).

Define the defect rank

```math
r_{\mathrm{def}}(L)
:=
\#\{t:g_t>0\}.
\tag{CTF-R19.1}
```

Then

```math
\boxed{
r_{\mathrm{def}}(L)
<
\frac{35}{4}\sigma.}
\tag{CTF-R19.2}
```

For the CTF-R18a interval $I$, its complementary temporal interval $J$
satisfies

```math
\boxed{
|J|
<
\frac{m+\sigma-G_I^{\mathrm{gap}}}{\zeta}
<
\frac{35}{4}\sigma.}
\tag{CTF-R19.3}
```

List the positive-gap sites cyclically as $\tau_i$ and define

```math
h_i^{\mathrm{def}}
:=g_{\tau_i}\ge1,
\qquad
d_i^{\mathrm{def}}
\in\{1,\ldots,u\},
\qquad
d_i^{\mathrm{def}}
\equiv\tau_{i+1}-\tau_i\pmod u,
\qquad
\ell_i^{(0)}:=d_i^{\mathrm{def}}-1,
\tag{CTF-R19.4}
```

so $d_i^{\mathrm{def}}$ is the least-positive cyclic distance and equals
$u$ when there is only one defect root. Put, first at every temporal phase
and then at every defect root,

```math
W_t^+
:=
\frac{X_t^{\mathrm{odd}}+1}{2},
\qquad
W_i^{\mathrm{def}}
:=
W_{\tau_i}^+.
\tag{CTF-R19.5}
```

The exact contracted circuit is

```math
\boxed{
2^{h_i^{\mathrm{def}}+d_i^{\mathrm{def}}}
W_{i+1}^{\mathrm{def}}
-
3^{d_i^{\mathrm{def}}}W_i^{\mathrm{def}}
=
3^{d_i^{\mathrm{def}}-1}
\left(2^{h_i^{\mathrm{def}}}-1\right).}
\tag{CTF-R19.6}
```

Its budgets are

```math
\sum_i h_i^{\mathrm{def}}=z,
\qquad
\sum_i d_i^{\mathrm{def}}=u,
\qquad
\sum_i
\left(h_i^{\mathrm{def}}+d_i^{\mathrm{def}}\right)=n,
\tag{CTF-R19.7}
```

and its full-lap contracted source at root $i$ is

```math
q_{\mathrm{lap},i}^{\mathrm{def}}
=
DW_i^{\mathrm{def}}.
\tag{CTF-R19.8}
```

Every defect-root state is odd and obeys

```math
\boxed{
W_i^{\mathrm{def}}
\equiv
\begin{cases}
1\pmod4,
&h_i^{\mathrm{def}}=1,\\
3\pmod4,
&h_i^{\mathrm{def}}\ge2.
\end{cases}}
\tag{CTF-R19.9}
```

Hence the full-lap source lies respectively in the $D$ or $3D$ class
modulo $4D$.

Finally, the selected ascent has an exact positive $\{2,3\}$-unit token
expansion. There is a finite set $\mathcal T_I^{\mathrm{def}}$ such that

```math
\boxed{
2^{|I|+G_I^{\mathrm{gap}}}W_t^+
-
3^{|I|}W_r^+
=
\sum_{(p,q)\in\mathcal T_I^{\mathrm{def}}}
2^p3^q,
\qquad
\left|\mathcal T_I^{\mathrm{def}}\right|
=G_I^{\mathrm{gap}}
\le\sigma.}
\tag{CTF-R19.10}
```

**Proof.** On the CTF-R18a ascent,

```math
\sum_{j\in I}a_j=H+G_I^{\mathrm{gap}}.
```

Therefore the complement has

```math
a(J)
=
z-H-G_I^{\mathrm{gap}}
=
m+\sigma-1-G_I^{\mathrm{gap}}.
```

Lower-mechanical balance gives

```math
a(J)>\zeta|J|-1,
```

which proves the first inequality in (CTF-R19.3). The number of positive
gaps in $I$ is at most $G_I^{\mathrm{gap}}$, while the number in $J$ is at
most $|J|$. Since $0<\zeta<1$, CTF-R18.2 gives

```math
r_{\mathrm{def}}(L)
<
G_I^{\mathrm{gap}}
+
\frac{m+\sigma-G_I^{\mathrm{gap}}}{\zeta}
\le
\frac{m+\sigma}{\zeta}
<
\frac{35}{4}\sigma.
```

This proves (CTF-R19.2)--(CTF-R19.3).

For every temporal edge, CTF-R15.2 and (CTF-R19.5) give

```math
2^{g_t+1}W_{t+1}^+
-3W_t^+
=2^{g_t}-1.
\tag{CTF-R19.11}
```

Contract one positive-gap edge and its following zero-gap run to obtain
(CTF-R19.6). More precisely, substitute determinant sign $+1$,
$h_i=h_i^{\mathrm{def}}$, $d_i=d_i^{\mathrm{def}}$, and shifted magnitude
$2W_i^{\mathrm{def}}$ in the contracted NDC-R10 identity, then divide by
two. Summation of the gap and temporal budgets proves (CTF-R19.7), and
full-lap composition proves (CTF-R19.8).

Reduce CTF-R15.2 modulo eight at $\tau_i$. If
$h_i^{\mathrm{def}}=1$, then $X_{\tau_i}^{\mathrm{odd}}\equiv1\pmod8$;
if $h_i^{\mathrm{def}}\ge2$, then
$X_{\tau_i}^{\mathrm{odd}}\equiv5\pmod8$. This proves (CTF-R19.9).

Finally, expand every source in (CTF-R19.11) as

```math
2^{g_j}-1
=
\sum_{a=0}^{g_j-1}2^a
```

and compose over $I$. If the edges of $I$ are numbered
$j=0,\ldots,|I|-1$, a token $0\le a<g_j$ has exponent pair

```math
\left(
a+\sum_{r<j}(g_r+1),
|I|-1-j
\right).
```

The ternary exponent distinguishes source edges, and the binary exponent
distinguishes tokens from the same edge. Thus all pairs are distinct and
there are exactly $\sum_{j\in I}g_j$ unit-coefficient tokens, proving
(CTF-R19.10). ∎

The token set can be labeled by the unused-one and crossed-level terms in
CTF-R18a.3. Neither those labels nor the contracted equations prove that
arbitrary defect data reconstruct a legal bridge or a legality-preserving
cap deletion.

### CTF-R19a. One-defect cycle exclusion and exact two-defect boundary

**Status:** The one-defect exclusion is proved conditional on CC-R11 and
IA-R9.0 for a CTF-R19 circuit arising from a hypothetical nontrivial
positive cycle. The two-defect formulas are proved under CTF-R19 without a
rank-two exclusion.

No circuit in the cycle-facing scope has

```math
r_{\mathrm{def}}(L)=1.
\tag{CTF-R19a.1}
```

If $r_{\mathrm{def}}(L)=2$, then, after a cyclic choice of root,

```math
h_1^{\mathrm{def}}+h_2^{\mathrm{def}}=z,
\qquad
d_1^{\mathrm{def}}+d_2^{\mathrm{def}}=u,
\tag{CTF-R19a.2}
```

and

```math
\boxed{
DW_1^{\mathrm{def}}
=
3^{u-1}
\left(2^{h_1^{\mathrm{def}}}-1\right)
+
2^{h_1^{\mathrm{def}}+d_1^{\mathrm{def}}}
3^{d_2^{\mathrm{def}}-1}
\left(2^{h_2^{\mathrm{def}}}-1\right),}
\tag{CTF-R19a.3}
```

```math
\boxed{
DW_2^{\mathrm{def}}
=
3^{u-1}
\left(2^{h_2^{\mathrm{def}}}-1\right)
+
2^{h_2^{\mathrm{def}}+d_2^{\mathrm{def}}}
3^{d_1^{\mathrm{def}}-1}
\left(2^{h_1^{\mathrm{def}}}-1\right).}
\tag{CTF-R19a.4}
```

**Proof.** In defect rank one, CTF-R19.6 has
$h_1^{\mathrm{def}}=z$ and $d_1^{\mathrm{def}}=u$, so

```math
DW_1^{\mathrm{def}}
=
3^{u-1}(2^z-1).
\tag{CTF-R19a.5}
```

Since $\gcd(D,3)=1$, this forces $D\mid2^z-1$. CC-R11 gives

```math
\frac{D}{2^z}
>
10^{-3}n^{-13.3}2^u.
```

The right side exceeds one throughout the IA-R9.0 domain: its binary
logarithm is bounded below by

```math
u-13.3\log_2(2u)-\log_2 1000,
```

At $u_*=137{,}500{,}000{,}001$, this is greater than
$u_*-13.3\cdot39-10>0$, because $2u_*<2^{39}$ and $1000<2^{10}$.
Its derivative is positive there and thereafter.
Thus $0<2^z-1<D$, a contradiction.

For defect rank two, eliminate each root successively from the two instances
of CTF-R19.6. The identities in (CTF-R19a.2) turn the determinant into $D$
and give (CTF-R19a.3)--(CTF-R19a.4). ∎

The two-defect equations have binomial sources and the root congruences in
CTF-R19.9, but no current theorem shows that these necessary conditions are
inconsistent.

### CTF-R19b. Unbounded proper-quotient minimal atoms

**Status:** Proved for the explicit coprime positive-$D$ family below, modulo
the proper divisor $q=5$. This is a factor-local countermodel only; no
full-$D$ zero, positive integral response, or CTF-R2--CTF-R3 circuit is
claimed.

For every integer $m\ge1$, put

```math
u=20m+3,
\qquad
z=12m+2,
\qquad
n=32m+5,
\qquad
D=2^n-3^u.
\tag{CTF-R19b.1}
```

Let $a=(a_t)_{0\le t<u}$ be the lower-mechanical increment word, let

```math
\omega_t
:=
2^{\,t+\lfloor tz/u\rfloor}3^{u-1-t},
\tag{CTF-R19b.2}
```

and, for $1\le p<u$, let $L^{(p)}$ be the area-one endpoint-displayed
profile with $L_p^{(p)}=1$ and all other entries zero. Then $5$ is a proper
divisor of $D$, and the legal area-one profiles whose obstruction vanishes
modulo $5$ are exactly

```math
\boxed{
p\in
P_m
:=
\left\{
20j+4,\ 20j+7,\ 20j+10:
0\le j<m
\right\}.}
\tag{CTF-R19b.3}
```

All $3m$ profiles in (CTF-R19b.3) are inclusion-minimal in the projected
zero fiber and are projected-cap-primitive. Their positive-gap defect ranks,
equivalently their SDP-R18a semimodule generator numbers, are

```math
\boxed{
\delta\!\left(L^{(20j+4)}\right)=12m+1,
\qquad
\delta\!\left(L^{(20j+7)}\right)
=
\delta\!\left(L^{(20j+10)}\right)
=12m+2.}
\tag{CTF-R19b.4}
```

In particular, projected inclusion-minimal cap-primitive atoms have
unbounded generator rank. Every shortest defect arc in these examples has
$h_i+d_i=2$ and source
$3^{d_i-1}(2^{h_i}-1)=1<5$; projected closure pins this source to the exact
least residue predicted by its complementary arc block.

**Proof.** The identities

```math
5n-8u=1,
\qquad
5z-3u=1
```

give coprimality. Moreover

```math
\frac{2^n}{3^u}
=
\left(\frac{2^8}{3^5}\right)^{4m}
\frac{2^5}{3^3}
>1,
```

so $D>0$. Since $(n,u)\equiv(1,3)\pmod4$, one has
$2^n\equiv3^u\pmod5$. Thus $5\mid D$, and $m\ge1$ makes this divisor
proper: the displayed ratio and the factor $3^u$ both increase with $m$,
while at $m=1$ one has
$D=2^{37}-3^{23}=43{,}295{,}774{,}645>5$.

The relation $5z=3u+1$ gives, for $0\le t<u$,

```math
\left\lfloor\frac{tz}{u}\right\rfloor
=
\left\lfloor\frac{3t}{5}\right\rfloor.
```

Consequently

```math
a=(01011)^{4m}011.
\tag{CTF-R19b.5}
```

Reducing (CTF-R19b.2) modulo $5$ gives a $20$-periodic block followed by a
three-term tail:

```math
\begin{aligned}
(\omega_0,\ldots,\omega_{19})
&\equiv
(4,1,3,2,1,3,2,1,4,2,1,4,2,3,4,2,3,4,1,3),\\
(\omega_{20m},\omega_{20m+1},\omega_{20m+2})
&\equiv(4,1,3)
\pmod5.
\end{aligned}
\tag{CTF-R19b.6}
```

Indeed, four copies of the five-letter word multiply the character weight
by
$2^{4(5+3)}3^{-20}\equiv1\pmod5$. The displayed $20$-block sums to zero
and the tail sums to three, so

```math
S:=\sum_{t=0}^{u-1}\omega_t\equiv3\pmod5.
\tag{CTF-R19b.7}
```

The area-one profile is legal exactly when $a_{p-1}=1$. At any common
height $H\ge1$, its character is the unit multiple

```math
2^{H-1}(2S-\omega_p).
```

It therefore vanishes modulo $5$ exactly when $\omega_p=1$. The positions
with weight one in a $20$-block are
$p\equiv1,4,7,10,18\pmod{20}$; intersecting them with
$a_{p-1}=1$ leaves $p\equiv4,7,10\pmod{20}$. The tail contributes no
additional legal position, proving (CTF-R19b.3).

The empty ideal has nonzero character because $S\equiv3\pmod5$, and it is
the only strict subideal of an area-one profile. Each hit is therefore
inclusion-minimal. Its sole raw cap has character
$\omega_p\equiv1\pmod5$, proving projected cap-primitivity.

Finally, the gap edit is

```math
g_{p-1}=0,
\qquad
g_p=a_p+1,
\qquad
g_t=a_t\quad(t\notin\{p-1,p\}).
```

Thus the support loses the old root at $p-1$ and gains a root at $p$ only
when $a_p=0$. Equation (CTF-R19b.5) gives $a_p=1$ at
$p\equiv4\pmod{20}$ and $a_p=0$ at $p\equiv7,10\pmod{20}$, proving
(CTF-R19b.4). An untouched $11$ factor supplies a defect arc with
$h_i=d_i=1$, so the minimum of $h_i+d_i$ is two; every minimizing source is
therefore one. The projected full-lap identity gives its complementary
residue pin. $\square$

### CTF-R19c. Cap Boundary Flux And Conditional Rank-$41$ Reduction

**Status:** Boundary-flux identities and the conditional high-rank iteration
are proved for full-obstruction-zero positive integral endpoint-displayed
legal profiles on a fixed coprime row with $D>1$ and nonzero empty-ideal
class. The rank-$41$ cap-existence implication stated below remains open.
Its positive-cycle exclusion corollary additionally assumes the conditional
SDP-R8 lower bound, including that result's CC-R11 and IA-R9.0 imports.

Put

```math
A:=\mathsf A_a^{\mathrm{br}},
\qquad
\alpha_t:=2^{a_t+1},
\qquad
v:=v^{\mathrm{temp}}(L)=A\eta,
\qquad
\eta\in\mathbb Z_{>0}^u.
```

For $1\le h\le H$, define

```math
e^{(h)}:=\mathbf1_{\{L\ge h\}},
\qquad
s_h:=v\odot e^{(h)}
=\operatorname{Cap}_{H-h}(L).
\tag{CTF-R19c.1}
```

There is the exact integer boundary decomposition

```math
\boxed{
s_h
=
A\left(\eta\odot e^{(h)}\right)
+\beta_h,
\qquad
\beta_{h,t}
=
\alpha_t\eta_{t+1}
\left(e_t^{(h)}-e_{t+1}^{(h)}\right).}
\tag{CTF-R19c.2}
```

Let the cyclic components of
$J_h:=\{t:L_t\ge h\}$ be

```math
[p_j+1,q_j],
\qquad 1\le j\le c_h,
```

so $p_j$ is immediately before an entrance and $q_j$ is the corresponding
exit. With the CTF-R8 character weights $\vartheta_{a,t}$, define the
theorem-local cap potential

```math
\operatorname{Pot}^{\mathrm{cap}}_t
:=
\vartheta_{a,t}\eta_t\pmod D,
\qquad
\operatorname{Pot}^{\mathrm{cap}}_u
:=\operatorname{Pot}^{\mathrm{cap}}_0.
\tag{CTF-R19c.3}
```

Then

```math
\boxed{
\operatorname{Char}_a(s_h)
\equiv
3\sum_{j=1}^{c_h}
\left(
\operatorname{Pot}^{\mathrm{cap}}_{q_j+1}
-
\operatorname{Pot}^{\mathrm{cap}}_{p_j+1}
\right)
\pmod D.}
\tag{CTF-R19c.4}
```

The index $q_j+1$ is read cyclically. Since $3$ is a unit modulo $D$, cap
compatibility is exactly zero total endpoint flux:

```math
\boxed{
D\mid\operatorname{Char}_a(s_h)
\iff
\sum_{j=1}^{c_h}
\left(
\operatorname{Pot}^{\mathrm{cap}}_{q_j+1}
-
\operatorname{Pot}^{\mathrm{cap}}_{p_j+1}
\right)
\equiv0\pmod D.}
\tag{CTF-R19c.5}
```

The same formula, with the sum restricted to any chosen nonempty union of
components, is the exact CTF-R15 component-lowering test.

The vertical cap response also has a one-coordinate first-return normal
form. Put

```math
\rho_k
:=
\left(A^{-1}\operatorname{Cap}_k(L)\right)_0,
\qquad -1\le k\le H.
```

Positive Green geometry and the nonempty codistance layers give

```math
\boxed{
0=\rho_{-1}<\rho_0<\cdots<\rho_H=\eta_0\in\mathbb Z.}
\tag{CTF-R19c.6}
```

For every $k$,

```math
\boxed{
\rho_k\in\mathbb Z
\iff
A^{-1}\operatorname{Cap}_k(L)\in\mathbb Z^u
\iff
D\mid\operatorname{Char}_a(\operatorname{Cap}_k(L)).}
\tag{CTF-R19c.7}
```

Thus a cap-primitive full-zero tower is exactly a strictly increasing
rational response walk whose first integer return after zero is its
terminal state.

There is an exact visibility split for descent rank. Define

```math
f_1(L)
:=
\#\{t:a_t=1,\ L_{t+1}=L_t\},
\qquad
d_-(L)
:=
\#\{t:L_{t+1}<L_t\}.
```

Then

```math
\boxed{
\delta(L)=f_1(L)+d_-(L).}
\tag{CTF-R19c.8}
```

Every flat defect counted by $f_1(L)$ is invisible in every cap boundary
vector $e_t^{(h)}-e_{t+1}^{(h)}$. Hence high rank alone does not supply
many cap-flux terms. The area-one proper-quotient family in CTF-R19b is the
extreme calibration: height one and one strict drop coexist with unbounded
projected rank carried almost entirely by flat defects.

Consider the still-open implication

```math
\boxed{
D>1,
\quad
\text{full-$D$ zero positive legal }L\ne0,
\quad
\delta(L)\ge41
\Longrightarrow
\exists\,0\le k<H:
\rho_k\in\mathbb Z.}
\tag{CTF-CF41}
```

If CTF-CF41 holds, no nonzero full-$D$ zero positive legal profile with
$\delta\ge41$ exists on a branch whose empty-ideal class is nonzero. Indeed,
the compatible cap gives a strict legal full-$D$ zero child with positive
integral repayment. SDP-R18c gives

```math
\delta(L')\ge\delta(L)\ge41.
```

Reapply CTF-CF41 afresh to the child. Height falls by one at every step,
while the rank hypothesis persists, so iteration reaches the zero profile
as full-$D$ zero, contradicting the CRF-F7/CTF-R13b nonzero empty-ideal
class. The response, cap potential, components, and circuit pins are
recomputed after each deletion; no parent potential is transported
unchanged. Under the hypotheses of SDP-R8, that result supplies
$\delta\ge41$ for a hypothetical positive cycle, so the same iteration
excludes that branch.

**Proof.** At coordinate $t$,

```math
s_{h,t}
=
\left(
\alpha_t\eta_{t+1}-3\eta_t
\right)e_t^{(h)}.
```

Subtracting
$A(\eta\odot e^{(h)})_t$ gives (CTF-R19c.2). The weight identity

```math
\alpha_t\vartheta_{a,t}
=3\vartheta_{a,t+1}
```

is exact before the terminal edge and holds modulo $D$ across it. Summing
(CTF-R19c.2) over the entrance and exit boundaries of each component gives
(CTF-R19c.4). The endpoint root has $e_0^{(h)}=0$, so
$\operatorname{Char}_a(A(\eta\odot e^{(h)}))=0$ modulo $D$. This proves
(CTF-R19c.5) and its component-union specialization.

CTF-R14's positive cap responses increase strictly because every
codistance layer is nonempty and $A^{-1}$ is strictly positive, proving
(CTF-R19c.6). The character identity
$\operatorname{Char}_a(q)=D(A^{-1}q)_0$ and the cyclic cokernel criterion
give (CTF-R19c.7). Finally, binary legality partitions every positive gap
into either a flat one-edge or a strict drop, proving (CTF-R19c.8). The
conditional iteration uses CTF-R13b/CTF-R15 legal lowering, CTF-R1 positive
integral descent, CRF-F7 for the nonzero empty class, and SDP-R18c. The
cycle-exclusion corollary additionally invokes SDP-R8 with its stated
imports. $\square$

CTF-CF41 is weaker than universal CTF-C1 because it is restricted to
$\delta\ge41$, but under the hypotheses of SDP-R8 it is already sufficient
for positive-cycle exclusion. The first exact unproved arrow is now terminal
full-scale cancellation plus
$\delta\ge41$ forcing a proper-level zero endpoint flux. CTF-R2--CTF-R3 do
not presently supply that arrow.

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

CTF-R19 further reblocks every candidate into fewer than $35\sigma/4$
positive-gap defects and gives one ascent with at most $\sigma$ transported
tokens. This is a necessary one-way compression. The rank-two defect
boundary remains open, and no token subset is yet known to encode a proper
legal cap deletion.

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
| CTF-R15 | CTF-R2--CTF-R3, exact repayment valuations, and component-union lowering |
| CTF-R15a | CTF-R3 coarea accounting, the canonical terminal clock edge, and the standard-arc charge proof |
| CTF-R15b | CTF-R15--CTF-R15a, shifted standard-run contraction, and full-product elimination |
| CTF-R15c | CTF-R3b, mechanical interval balance, proper two-sided CRT, and CTF-R5 high-digit states |
| CTF-R16 | CTF-R3b, CTF-R15a--CTF-R15b, and the imported RBN-R9.3 row bound |
| CTF-R16a | CTF-R16 plus the imported IA-R9.0 positive-cycle length bound |
| CTF-R16b | CTF-R15--CTF-R15c, arbitrary-block source expansion, complementary standard-run contraction, and RBN-R9.3 for the asymptotic consequences |
| CTF-R17 | CTF-R3 block elimination and coprime two-sided CRT |
| CTF-R17a | CTF-R16b, CTF-R17, and the imported CC-R11 and IA-R9.0 bounds |
| CTF-R17b | CTF-R2a's relaxed arc inventory, exact affine composition, and CC-R11 |
| CTF-R17c | CTF-R17b's two transformed families, exact clumped-tile arithmetic, and CC-R11 |
| CTF-R18 | Lower-mechanical factor balance and CTF-R15a coarea accounting |
| CTF-R18a | CTF-R15a's exact coarea decomposition and the CTF-R15 odd-gap identity |
| CTF-R18b | CTF-R3b, CTF-R15, CTF-R16's local constants, CTF-R18a, and CC-R11 |
| CTF-R18c | CTF-R18--CTF-R18b, CC-R11, IA-R9.0, and the imported verified basin below $2^{71}$ |
| CTF-R19 | CTF-R18--CTF-R18a and the positive-$D$ specialization of NDC-R10 |
| CTF-R19a | CTF-R19, CC-R11, and IA-R9.0 for the one-defect exclusion; CTF-R19 alone for the two-defect formulas |
| CTF-R19b | CTF-R13a character weights, area-one legal ideals, CTF-R19 defect sources, and SDP-R18a generator rank |
| CTF-R19c | CTF-R1 character integrality, CTF-R8 character weights, CTF-R13b/CRF-F7 nonzero empty class, CTF-R14 positive cap responses, CTF-R15 component lowering, and SDP-R18c cap-rank monotonicity; the positive-cycle exclusion corollary additionally uses SDP-R8 with its CC-R11 and IA-R9.0 imports |

The byte-exact received sources are:

- [`snapshots/cap-tower-first-return-theory-return-2026-07-27.txt`](../snapshots/cap-tower-first-return-theory-return-2026-07-27.txt);
- [`snapshots/positive-closure-theory-return-2026-07-28.txt`](../snapshots/positive-closure-theory-return-2026-07-28.txt);
- [`snapshots/ctf-r5-rigidity-theory-return-2026-07-28.txt`](../snapshots/ctf-r5-rigidity-theory-return-2026-07-28.txt);
- [`snapshots/ctf-post-pilot-review-theory-return-2026-07-29.txt`](../snapshots/ctf-post-pilot-review-theory-return-2026-07-29.txt);
- [`snapshots/ctf-structural-phase-followup-theory-return-2026-07-29.txt`](../snapshots/ctf-structural-phase-followup-theory-return-2026-07-29.txt);
- [`snapshots/ctf-closure-theory-return-2026-07-30.txt`](../snapshots/ctf-closure-theory-return-2026-07-30.txt).
- [`snapshots/ctf-exceptional-skeleton-return-2026-07-30.txt`](../snapshots/ctf-exceptional-skeleton-return-2026-07-30.txt).
- [`snapshots/ctf-overall-assessment-theory-return-2026-07-30.txt`](../snapshots/ctf-overall-assessment-theory-return-2026-07-30.txt).
- [`snapshots/ctf-sparse-defect-theory-return-2026-07-31.txt`](../snapshots/ctf-sparse-defect-theory-return-2026-07-31.txt).
