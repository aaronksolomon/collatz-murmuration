# Rho Local Ladder Terminal-Full Work

This is the focused continuation ledger for the terminal-full all-active branch
of the $\rho$ local ladder proof.  It starts from the already-full
`rho-local-ladder-plateau-cut-work.md` ledger and should be used for new work
on the long-orbit / baseline / skew-period debt.

## Ledger Rules

- Append new entries sequentially after this seed section.
- Keep raw probe output in `working_data/`; link CSV, MD, stdout, stderr, and
  run-script paths here.
- Mark statements as proved, conditional, data-supported, falsified, or open.
- Do not re-litigate earlier failed routes except when they explain the current
  branch.
- Probes must stream progress, write durable rows from the start, and run
  detached under `screen`, following `AGENTS.md`.

## Problem Context

The $\rho$ local ladder studies fixed-row cyclic binary words through their
rooted numerator values.  In gap coordinates a row element is

```math
g=(g_0,\ldots,g_{u-1}),
\qquad
g_i\ge0,
\qquad
\sum_i g_i=z,
```

where $u$ is the number of one-bits and $z=n-u$ is the number of zero-bits in
the row.  For a root $i$,

```math
F_i(g)
=
\sum_{t=0}^{u-1}
2^{t+P_i(t)}3^{u-1-t},
\qquad
P_i(t)=\sum_{h=0}^{t-1}g_{i+h}.
```

The fixed-row objective is

```math
R(g)=\min_i F_i(g).
```

The local ladder theorem seeks a fixed-row unit transfer that strictly
increases $R(g)$ unless $g$ is already balanced.  The current hard case is the
primitive, nonbalanced, mixed zero-return case for a plateau-optimized extremal
pair $(q,r)$.

Primitive means not an exact cyclic repetition of a shorter gap word.  If

```math
\operatorname{rep}(g)
=
\max\{k\ge1:g=v^k\}
```

has value $k>1$, then $g$ descends to the primitive-root row

```math
\left(\frac uk,\frac zk\right).
```

Thus imprimitive cases are discharged by primitive-root descent.

## Current Branch

The terminal-full all-active subfamily is a model branch of the binary-$E$
case.  It is not the whole proof, but it has become the cleanest local-to-global
rigidity test.

Translate so $q=0$ and write

```math
\tau=r-q,
\qquad
H=S_r-S_q.
```

The terminal-full all-active condition has

```math
\Delta_a\in\{0,2\}.
```

Let

```math
m=\gcd(u,\tau),
\qquad
N=\frac{u}{m}.
```

The desired structural conclusion for primitive words is

```math
\tau=\frac u2,
\qquad
N=2,
\qquad
H=1.
```

Equivalently, the live branch is to rule out $N>2$.

## Established Inputs

### Orbitwise Defect Conservation

With $P_x(a)=S_{x+a}-S_x$,

```math
\Delta_a
=
(S_a-S_0)-(S_{a+\tau}-S_\tau)
=
H+S_a-S_{a+\tau}.
```

For each $\tau$-orbit

```math
\Gamma_s=\{s+k\tau:0\le k<N\},
```

cyclic summation gives

```math
\sum_{a\in\Gamma_s}\Delta_a=NH.
```

When $\Delta_a\in\{0,2\}$, each orbit has the same number of positive phases
and zero-return phases.  Since $\Delta_0=0$, every residue class modulo
$m=\gcd(u,\tau)$ contains a zero return.

### Return-Equality Rank

Zero-return residue coverage implies the return-equality matrix has rank
$m-1$.  The normalized orbit-constant vector $K$ is fixed up to common
translation.

### Primitive-Root Descent

Imprimitive terminal-full realizations are not current-row counterexamples.
They descend to their primitive quotient row.

## Hypothetical Long-Orbit Normal Form

Assume for contradiction that

```math
N>2.
```

The long-orbit algebra gives

```math
H=2-\frac2N,
\qquad
h=\frac2N,
```

and every $\tau$-orbit is an $N$-level ladder with exactly one zero return.
For each residue column $s\bmod m$, define the zero-transversal phase

```math
\zeta_s\in\mathbb Z/N\mathbb Z,
\qquad
\Delta_{s+\zeta_s\tau}=0.
```

The centered-walk levels have the column form

```math
S_{s+k\tau}
=
B_s+hL(k-\zeta_s),
```

where $B_s$ is the canonical column floor and $L$ is the common sawtooth ladder
profile.

The canonical integer baseline sequence is

```math
n_s
:=
\frac{B_{s+1}-B_s+z/u}{h}.
```

It satisfies

```math
B_{s+1}-B_s
=
h\left(n_s-\frac{z}{2m}\right),
\qquad
\sum_s n_s=\frac z2.
```

Thus

```math
\frac{B_s-B_0}{h}
=
\sum_{j<s}
\left(n_j-\frac{z}{2m}\right).
```

This baseline walk is the current preferred coordinate system for the
long-orbit obstruction.

## Long-Orbit Dichotomy

The current terminal-full $N>2$ exclusion target is:

```math
N>2
\Longrightarrow
\text{global overshoot or imprimitive descent}.
```

More explicitly:

1. **Nonconstant baseline.**  If $B_s$ is nonconstant and the primitive /
   plateau hypotheses force $\operatorname{range}(B)\ge h$, then

   ```math
   \operatorname{range}(S)
   =
   H+\operatorname{range}(B)
   \ge
   H+h
   =
   2
   >
   H.
   ```

   Hence $(q,r)$ cannot be the global plateau endpoints.

2. **Constant baseline.**  If $B_s$ is constant, the expected conclusion is

   ```math
   g\text{ is imprimitive}.
   ```

   Primitive-root descent then removes the branch.

## Current Debt

The active debt is the constant-baseline branch.

### Correct Period Object

The raw affine condition

```math
\zeta_{s+a}=\zeta_s+b
```

is too rigid and has failed.  Ordinary translations are skew in orbit
coordinates because crossing residue-column boundaries creates a carry.  The
simpler theorem object is the ordinary zero-return transversal

```math
Z
:=
\{s+\zeta_s\tau\bmod u:s\in\mathbb Z/m\mathbb Z\}
\subseteq
\mathbb Z/u\mathbb Z.
```

It contains exactly one point from each coset of $\langle\tau\rangle$.  The
carry-corrected phase identity is exactly the ordinary stabilizer statement

```math
Z+p=Z,
\qquad
0<p<u.
```

The carry coordinates should be kept as verification machinery, not as the
primary theorem language.  If the stabilizer holds, then

```math
\Delta_{a+p}=\Delta_a
```

because

```math
\Delta_a=2(1-\mathbf 1_Z(a)).
```

The proof can then use

```math
\Delta_{a+1}-\Delta_a
=
g_a-g_{a+\tau}
```

plus return-equality rank $m-1$ to show that $g(\cdot+p)$ and $g$ differ only
by a common additive constant; total gap mass forces that constant to be zero.

For coordinate checks, write

```math
u=mN,
\qquad
\tau=md,
\qquad
\gcd(d,N)=1.
```

For an ordinary translation period $p$, write

```math
p=a+mq,
\qquad
0\le a<m.
```

Then adding $p$ sends

```math
(s,k)
\longmapsto
\left(
s+a\bmod m,\,
k+b_s\bmod N
\right),
```

where

```math
b_s
=
\left(q+\left\lfloor\frac{s+a}{m}\right\rfloor\right)d^{-1}
\pmod N.
```

For the 28 abstract constant-$B$, nonconstant-$\zeta$ imprimitive rows, the
least ordinary primitive period satisfies the carry-corrected identity

```math
\zeta_{s+a}
\equiv
\zeta_s+b_s
\pmod N
```

for every $s$.

### Next Lemma Target

**Realizable Constant-Baseline Stabilizer Lemma.**  In a realizable
terminal-full all-active long-orbit configuration satisfying the exact defect
equation, integer gap reconstruction, zero-return equalities, global plateau
barriers, and constant canonical baseline, the zero-return transversal $Z$ has
a nontrivial translation stabilizer:

```math
\operatorname{Stab}(Z)\ne\{0\}.
```

Then $g$ is imprimitive by the rank / mass argument above.

Important scope: constant $B$ for an arbitrary transversal
$\zeta:\mathbb Z/m\mathbb Z\to\mathbb Z/N\mathbb Z$ is not expected to force
periodicity.  The lemma must use full realizability: terminal-full,
all-active, one zero return per $\tau$-orbit, integer nonnegative gap
reconstruction, return equalities, and global plateau barriers.

The stabilizer descent is now partially closed.  If $Z+p=Z$, then

```math
g_{a+p}-g_a
```

is constant on each $\tau$-orbit.  Entry 3 closes the remaining cross-orbit
step, provided $Z$ is understood as the genuine simultaneous zero-return set:

```math
Z=\{a:S_a=S_0,\ S_{a+\tau}=S_\tau\}.
```

### Secondary Debt

For the nonconstant-baseline branch, isolate the weakest primitive / plateau
hypotheses implying

```math
B\text{ nonconstant}
\Longrightarrow
\operatorname{range}(B)\ge h.
```

The exact arithmetic split is now:

```math
v=\frac z2,
\qquad
m'=\frac{m}{\gcd(m,v)}.
```

The normalized baseline values lie in $(1/m')\mathbb Z$, so an unconditional
nonconstant-baseline bound gives only

```math
\operatorname{range}(B)\ge\frac{h}{m'}.
```

The desired bound $\operatorname{range}(B)\ge h$ is proved when

```math
m\mid\frac z2.
```

The remaining fractional-center debt is to prove that a realizable primitive
plateau baseline walk cannot remain in normalized width $<1$.

### Immediate Proof Tasks

Closed:

```math
B_s\equiv B
\Longrightarrow
z=2mt,
\qquad
n_s=t.
```

Closed:

```math
g_a-g_{a+\tau}
=
2\left(\mathbf 1_Z(a)-\mathbf 1_Z(a+1)\right).
```

Closed:

```math
Z+p=Z
\Longrightarrow
g_{a+p}=g_a.
```

Open:

1. Identify the realizability constraint that forces
   $\operatorname{Stab}(Z)\ne\{0\}$ in the constant-baseline branch.

2. Classify the fractional-center narrow-strip cases:

   ```math
   m\nmid z/2,
   \qquad
   \operatorname{range}(B)<h.
   ```

## Prior Probe Pointers

Use these as raw data sources if needed:

```text
working_data/terminal_full_long_orbit_abstract_constB_u18_20260710.csv
working_data/terminal_full_long_orbit_abstract_nseq_u18_20260710.csv
working_data/terminal_full_constB_period_backsolve_beta_u18_20260710.csv
```

Relevant tools:

```text
tools/probe_terminal_full_long_orbit_abstract.py
tools/probe_terminal_full_constB_period_backsolve.py
```

The old broad ledger is:

```text
docs/research/rho-local-ladder/rho-local-ladder-plateau-cut-work.md
```

The theorem-facing result index is:

```text
docs/research/rho-local-ladder/rho-local-ladder-results.md
```

---------LEDGER ENTRIES BELOW HERE------------

## Entry 1: Zero-Transversal Stabilizer Reframe

The strong reframe is to remove carry coordinates from the theorem target.
Define the ordinary zero-return transversal

```math
Z
=
\{s+\zeta_s\tau\bmod u:s\in\mathbb Z/m\mathbb Z\}.
```

Then the carry-corrected identity from the earlier backsolve probe is exactly

```math
Z+p=Z.
```

The floor carry is only a coordinate artifact from writing ordinary translation
in $(s,k)$ coordinates.  RLL-24 should remain as coordinate verification, but
the proof target should be:

```math
B\text{ constant and realizable}
\Longrightarrow
\operatorname{Stab}(Z)\ne\{0\}.
```

Once $Z+p=Z$, the terminal-full identity

```math
\Delta_a=2(1-\mathbf 1_Z(a))
```

gives $\Delta_{a+p}=\Delta_a$.  Since

```math
\Delta_{a+1}-\Delta_a
=
g_a-g_{a+\tau},
```

the translated gap word and original gap word solve the same defect /
return-equality system.  The rank-$m-1$ return-equality result should then
force equality up to common translation, and total gap mass forces equality.

The same update sharpens the nonconstant-baseline debt.  From

```math
B_{s+1}-B_s
=
h\left(n_s-\frac{z}{2m}\right),
\qquad
n_s\in\mathbb Z,
```

constant baseline immediately gives

```math
n_s=\frac{z}{2m},
\qquad
2m\mid z.
```

Set $z=2mt$.  Then the constant-baseline row parameters reduce to

```math
u=mN,
\qquad
z=2mt,
\qquad
n=m(N+2t),
```

and positive denominator becomes

```math
2^{N+2t}>3^N.
```

For the nonconstant branch, with $v=z/2$,

```math
\frac{B_s-B_0}{h}
=
N_s-\frac{sv}{m},
\qquad
N_s\in\mathbb Z.
```

Thus normalized baseline values lie in $(1/m')\mathbb Z$ with

```math
m'=\frac{m}{\gcd(m,v)}.
```

Therefore the direct arithmetic gives only

```math
\operatorname{range}(B)\ge\frac h{m'}.
```

The target $\operatorname{range}(B)\ge h$ is immediate in the integral-center
case $m\mid z/2$.  The remaining fractional-center debt is a narrow-strip
rigidity problem: rule out realizable primitive plateau baseline walks of
normalized width $<1$.

Recommended next proof sequence:

1. Prove constant-baseline divisibility $B\equiv\text{const}\Rightarrow z=2mt$.
2. Derive the zero-transversal reconstruction
   $g_a-g_{a+\tau}=2(\mathbf 1_Z(a)-\mathbf 1_Z(a+1))$.
3. Prove $Z+p=Z\Rightarrow g(\cdot+p)=g$ using return-rank uniqueness.
4. Prove realizable constant baseline forces $\operatorname{Stab}(Z)\ne\{0\}$.
5. Separately close integral-center overshoot and classify fractional
   narrow-strip baseline walks.

Entry 2 closes items 1, 2, and the integral-center part of item 5, and
reduces item 3 to cross-orbit equality for the orbit constants.  Entry 3
closes that cross-orbit equality step using the full simultaneous-return
definition of $Z$.

## Entry 2: Immediate Closures and Reduced Debt

Several debts from Entry 1 close directly.

First, constant-baseline divisibility is proved.  From

```math
B_{s+1}-B_s
=
h\left(n_s-\frac{z}{2m}\right),
\qquad
n_s\in\mathbb Z,
```

constant $B$ gives $n_s=z/(2m)$ for every $s$.  Hence

```math
z=2mt,
\qquad
n_s=t,
\qquad
2m\mid z.
```

With $u=mN$, this gives

```math
n=u+z=m(N+2t),
```

and the positive-denominator condition reduces to

```math
2^{N+2t}>3^N.
```

Second, the zero-transversal reconstruction is proved.  In the stabilizer
descent proof, $Z$ must mean the simultaneous zero-return set

```math
Z=\{a:S_a=S_0,\ S_{a+\tau}=S_\tau\}.
```

In terminal-full all-active form, this set is identified with the zero-defect
set:

```math
\Delta_a=2(1-\mathbf 1_Z(a)).
```

Using

```math
\Delta_{a+1}-\Delta_a=g_a-g_{a+\tau},
```

we get

```math
g_a-g_{a+\tau}
=
2\left(\mathbf 1_Z(a)-\mathbf 1_Z(a+1)\right).
```

Third, stabilizer descent is reduced to a precise cross-orbit step.  If
$Z+p=Z$ and $h_a=g_{a+p}-g_a$, then applying the reconstruction equation at
$a+p$ gives

```math
h_{a+\tau}=h_a.
```

Thus $g_{a+p}-g_a$ is constant on each $\tau$-orbit.  The remaining descent
debt is to prove that the orbit constants

```math
c_s:=g_{s+p}-g_s
```

are all equal.  The expected mechanism is that $c$ lies in the
return-equality matrix kernel; rank $m-1$ would then force
$c\in\operatorname{span}\{(1,\ldots,1)\}$, and total gap mass would force the
common constant to be zero.

Fourth, integral-center overshoot is proved.  If

```math
m\mid \frac z2,
```

then $t=z/(2m)$ is integral and

```math
\frac{B_{s+1}-B_s}{h}=n_s-t\in\mathbb Z.
```

Therefore every normalized baseline displacement $(B_s-B_0)/h$ is integral.
If $B$ is nonconstant, then

```math
\operatorname{range}(B)\ge h.
```

Since each column has ladder range $H$ and $H+h=2$, this gives

```math
\operatorname{range}(S)\ge2,
```

contradicting a plateau of height $H<2$.

Entry 3 closes item 1 below.  The active debt is now:

1. prove realizable constant baseline forces $\operatorname{Stab}(Z)\ne\{0\}$;
2. exclude or classify fractional-center narrow-strip baselines
   $m\nmid z/2$ with $\operatorname{range}(B)<h$.

## Entry 3: Stabilizer Descent Closure

The cross-orbit equality debt closes by using the full zero-return meaning of
$Z$, not merely the condition $\Delta_a=0$.

Define

```math
Z
=
\{a\in\mathbb Z/u\mathbb Z:S_a=S_0,\ S_{a+\tau}=S_\tau\}.
```

Assume $Z+p=Z$ for some $0<p<u$.  Let

```math
g'_a=g_{a+p},
\qquad
S'_a=S_{a+p}-S_p.
```

The already-proved orbitwise descent gives constants $c_s$ with

```math
g'_a-g_a=c_{\rho(a)},
```

where $\rho(a)$ is the $\tau$-orbit residue class.

Because $0\in Z$ and $Z+p=Z$, we have $p\in Z$, hence

```math
S_p=S_0,
\qquad
S_{p+\tau}=S_\tau.
```

For any $a\in Z$, also $a+p\in Z$, so

```math
S'_a-S'_0=S_{a+p}-S_p=0,
\qquad
S'_{a+\tau}-S'_\tau=S_{a+p+\tau}-S_{p+\tau}=0.
```

Thus the translated word $g'$ satisfies the same zero-return equalities as
$g$, at the same zero-return phases.  Subtracting the return equalities for
$g'$ and $g$ puts the orbit-constant vector $c=(c_0,\ldots,c_{m-1})$ in the
return-equality matrix kernel.

By residue coverage and the established rank result, the return-equality
matrix has rank $m-1$, and its kernel is the all-ones line.  Therefore

```math
c_0=\cdots=c_{m-1}=\lambda.
```

Summing over all phases gives

```math
0=\sum_a(g_{a+p}-g_a)=u\lambda,
```

so $\lambda=0$.  Hence

```math
g_{a+p}=g_a
```

for every $a$.  Since $0<p<u$, this is a nontrivial ordinary period, so $g$ is
imprimitive.

Scope caution: $\Delta_a=0$ alone only states

```math
S_a-S_0=S_{a+\tau}-S_\tau.
```

The descent proof needs the stronger simultaneous return equalities

```math
S_a=S_0,
\qquad
S_{a+\tau}=S_\tau.
```

Thus the theorem-facing definition of $Z$ should retain the genuine
return-equality interpretation; the terminal-full identification with
$\{a:\Delta_a=0\}$ is a subsequent branch-specific fact.

The active branch is now:

```math
B\text{ constant and fully realizable}
\Longrightarrow
\operatorname{Stab}(Z)\ne\{0\}.
```

Once a nonzero stabilizer is obtained, stabilizer descent gives imprimitive
descent.

## Entry 4: Constraint-Ladder Census For Constant-Baseline Rigidity

The next natural target is not a broad search over gap words.  It is an
ablation study over zero-return transversals $Z$ to identify the first
constraint layer under which aperiodic transversals disappear.

Fix small parameters

```math
u=mN,
\qquad
\tau=md,
\qquad
\gcd(d,N)=1.
```

Normalize one zero phase, e.g. $\zeta_0=0$, and enumerate

```math
\zeta\in(\mathbb Z/N\mathbb Z)^m.
```

The associated ordinary zero transversal is

```math
Z=\{s+\zeta_s\tau\bmod u:s\in\mathbb Z/m\mathbb Z\}.
```

The probe should classify each transversal by the first constraint it fails.

Stage 1: pure transversal structure.

Record $\operatorname{Stab}(Z)$, the least nonzero stabilizer if present, and
whether $Z$ is aperiodic after canonicalizing ordinary cyclic translations.

Stage 2: defect reconstruction compatibility.

Impose

```math
g_a-g_{a+\tau}
=
2\bigl(\mathbf 1_Z(a)-\mathbf 1_Z(a+1)\bigr).
```

Orbitwise compatibility requires

```math
\sum_{a\in\Gamma_s}
\left(\mathbf 1_Z(a)-\mathbf 1_Z(a+1)\right)
=0
```

for every $\tau$-orbit $\Gamma_s$.  Equivalently, $Z-1$ must also meet each
$\tau$-orbit exactly once.  This may be the first hidden rigidity condition.

Stage 3: simultaneous return equalities.

Parameterize defect solutions as

```math
g_{s+k\tau}=K_s+\phi_{s,k}(Z),
```

then impose for every $a\in Z$

```math
S_a-S_0=0,
\qquad
S_{a+\tau}-S_\tau=0.
```

Record inconsistency, solution dimension, rank $m-1$, and uniqueness modulo a
common shift.  The key question is whether any aperiodic $Z$ survives this
return system.

Stage 4: integrality.

For a rational affine solution

```math
K=K^{(0)}+\lambda\mathbf 1,
```

test whether some $\lambda$ gives $g\in\mathbb Z^u$.  This should be treated
as a congruence problem rather than a search over $\lambda$.

Stage 5: nonnegativity and mass.

Impose

```math
g_a\ge0,
\qquad
\sum_a g_a=z.
```

Since adding $\lambda\mathbf1$ changes total mass by $u\lambda$, the mass
condition fixes $\lambda$.  Each surviving $Z$ should therefore produce either
no integer mass-compatible solution, a negative candidate, or a valid
nonnegative gap word.

Stage 6: constant baseline and plateau barriers.

For any remaining valid $g$, compute the canonical baselines $B_s$ and the
transition counts $n_s$.  Classify whether $B$ is constant.  Add global
plateau barriers only after the earlier algebraic filters have been audited.

The target outcomes are:

1. No aperiodic $Z$ survives nonnegative integer reconstruction and return
   equalities.  Then terminal-full realizability alone forces
   $\operatorname{Stab}(Z)\ne\{0\}$.
2. Aperiodic realizations survive, but none have constant $B$.  Then constant
   baseline is exactly the final forcing condition.
3. Aperiodic constant-$B$ realizations survive before global plateau testing.
   Then plateau barriers are essential in the stabilizer lemma.
4. Aperiodic constant-$B$ full plateau realizations survive.  Then the current
   stabilizer-existence target is false.

Suggested initial exhaustive range:

```math
3\le N\le9,
\qquad
1\le m\le8,
\qquad
\gcd(d,N)=1.
```

Start with $d=1$ and a small number of nontrivial units for composite $N$.
If the equations are equivariant under $k\mapsto dk$, $d$ may be removable
from the census.

The current candidate minimal forcing set is:

```math
\begin{gathered}
Z\text{ has one point per }\tau\text{-orbit},\\
g_a-g_{a+\tau}
=
2\bigl(\mathbf 1_Z(a)-\mathbf 1_Z(a+1)\bigr),\\
S_a=S_0,\quad S_{a+\tau}=S_\tau
\quad(a\in Z),\\
g\in\mathbb Z_{\ge0}^u
\end{gathered}
\Longrightarrow
\operatorname{Stab}(Z)\ne\{0\}.
```

The probe should determine whether constant baseline and global plateau
barriers are genuinely needed beyond this candidate set.

## Entry 5: Transversal Census Probe Run

Implemented the constraint-ladder census tool:

```text
tools/probe_terminal_full_transversal_census.py
```

The tool enumerates normalized zero transversals $Z$, streams progress, writes
one CSV row per transversal immediately, and classifies the first failed layer:
defect compatibility, return consistency, integrality, nonnegativity,
positive multiplier, plateau audit, constant baseline, and full-plateau
survival.

Smoke run:

```text
uv run python tools/probe_terminal_full_transversal_census.py \
  --max-m 3 \
  --max-N 5 \
  --d-mode one \
  --max-transversals 120 \
  --progress-interval 25 \
  --heartbeat-seconds 1 \
  --output-csv working_data/terminal_full_transversal_census_smoke_20260710.csv \
  --output-md working_data/terminal_full_transversal_census_smoke_20260710.md
```

Smoke result: pre-plateau aperiodic constant-$B$ survivors appear, but none
survive the existing optimized-pair / terminal-full plateau audit in the small
panel.

Detached first panel:

```text
screen -dmS rll_transversal_census_20260710 /bin/zsh -c \
  './working_data/run_terminal_full_transversal_census_20260710.zsh > working_data/terminal_full_transversal_census_m6_N8_d1_20260710.log 2>&1'
```

Run script:

```text
working_data/run_terminal_full_transversal_census_20260710.zsh
```

Outputs:

```text
working_data/terminal_full_transversal_census_m6_N8_d1_20260710.csv
working_data/terminal_full_transversal_census_m6_N8_d1_20260710.md
working_data/terminal_full_transversal_census_m6_N8_d1_20260710.log
```

Status check:

```text
screen -ls | rg rll_transversal_census_20260710
tail -f working_data/terminal_full_transversal_census_m6_N8_d1_20260710.log
```

Completed panel result:

```text
transversals scanned: 72023
no_integer_shift: 71939
aperiodic_constant_B_pre_plateau_survivor: 62
valid_imprimitive: 17
valid_nonpositive_multiplier: 5
aperiodic full-plateau survivors: 0
```

Interpretation: the minimal algebraic reconstruction layers are not enough,
because aperiodic constant-$B$ survivors exist before the plateau audit.
However, every such survivor in this panel is rejected by the existing
optimized-pair / terminal-full plateau audit.  This supports Outcome 3 from
Entry 4: global plateau barriers appear essential for the
stabilizer-existence lemma.

## Entry 6: Failure-Mode Analysis Of Pre-Plateau Survivors

The next audit decomposed the 62 aperiodic constant-$B$ pre-plateau survivors
and the 17 valid imprimitive controls.

Tool:

```text
tools/analyze_terminal_full_transversal_failures.py
```

Command:

```text
uv run python tools/analyze_terminal_full_transversal_failures.py \
  --input-csv working_data/terminal_full_transversal_census_m6_N8_d1_20260710.csv \
  --output-csv working_data/terminal_full_transversal_plateau_failures_m6_N8_d1_20260710.csv \
  --output-md working_data/terminal_full_transversal_plateau_failures_m6_N8_d1_20260710.md \
  --progress-interval 20
```

Outputs:

```text
working_data/terminal_full_transversal_plateau_failures_m6_N8_d1_20260710.csv
working_data/terminal_full_transversal_plateau_failures_m6_N8_d1_20260710.md
```

The result corrects the initial interpretation.  The 62 aperiodic
constant-$B$ pre-plateau survivors do **not** fail the simple constructed
endpoint plateau barriers.  For all 79 analyzed rows,

```text
plateau fail type: none
total overshoot: 0
global range minus H: 0
```

The optimized audit rejection reasons are instead:

```text
not_aperiodic: 17
zero_returns_le_2: 28
optimized_not_terminal_full_all_active+optimized_tau_changed+optimized_N_changed: 34
```

Thus the 62 split as:

1. 28 aperiodic constant-$B$ algebraic survivors are not in the hard mixed
   zero-return case after optimized audit.
2. 34 aperiodic constant-$B$ algebraic survivors pass the broad mixed
   prefilters, but the optimized pair changes $\tau$, changes $N$, and is no
   longer terminal-full all-active.

Conclusion: the missing forcing condition is not a simple one-sided plateau
barrier at the constructed endpoints $q=0,r=\tau$.  The live condition is
stability of the optimized simultaneous-return / terminal-full geometry.  The
constant-baseline stabilizer target should therefore be phrased with explicit
optimized-pair preservation:

```math
B\text{ constant}
+\text{ algebraic reconstruction}
+\text{ optimized terminal-full geometry preserved}
\Longrightarrow
\operatorname{Stab}(Z)\ne\{0\}.
```

The next useful probe is to compare the constructed pair $(0,\tau)$ with the
re-audited optimized pair for the 34 geometry-changing survivors:

```math
(q_{\mathrm{opt}},r_{\mathrm{opt}}),
\qquad
\tau_{\mathrm{opt}},
\qquad
N_{\mathrm{opt}},
\qquad
Z_{\mathrm{constructed}},
\qquad
Z_{\mathrm{opt}}.
```

The goal is to identify the exact geometric instability: whether optimization
chooses a different rung inside the same scaffold, collapses to a quotient-like
shape, or destroys terminal-full occupancy.

## Entry 7: Larger Sample And Stabilizer-Forcing Falsification

GPT suggested testing whether the 34 geometry-changing cases indicate an
order-reduction mechanism:

```math
N_{\mathrm{opt}}<N
\quad\text{or}\quad
N_{\mathrm{opt}}\mid N.
```

The existing 34 cases do **not** support that.  In the first panel:

```text
geometry-changing cases: 34
N_opt < N: 0
N_opt divides N: 0
```

The observed transitions were:

```text
(N,N_opt)=(4,20): 10
(N,N_opt)=(6,15): 10
(N,N_opt)=(8,40): 10
(N,N_opt)=(6,24): 4
```

Thus the optimized pair is not detecting a smaller orbit order in these
examples; it usually moves to a finer / coprime-like separation.

A larger sampled panel was then run:

```text
uv run python tools/probe_terminal_full_transversal_census.py \
  --max-m 8 \
  --max-N 12 \
  --d-mode sample \
  --sample-per-param 200 \
  --progress-interval 500 \
  --heartbeat-seconds 3 \
  --seed 20260710 \
  --output-csv working_data/terminal_full_transversal_census_sample_m8_N12_dsample_20260710.csv \
  --output-md working_data/terminal_full_transversal_census_sample_m8_N12_dsample_20260710.md
```

Result:

```text
transversals scanned: 32000
no_integer_shift: 27189
aperiodic_constant_B_pre_plateau_survivor: 2543
valid_imprimitive: 426
valid_nonpositive_multiplier: 1800
aperiodic_constant_B_full_plateau_survivor: 42
```

The apparent full survivors are all samples from the same exact parameter
family:

```text
m=3, N=4, d=3, u=12, tau=9, z=18.
```

An exact micro-census over this parameter gives:

```text
d=1: no_integer_shift=12, pre_plateau=3, valid_imprimitive=1
d=3: no_integer_shift=12, full_plateau=3, valid_imprimitive=1
```

The three full survivors are rotations/canonical variants of the primitive
word

```text
g=(0,2,1,2,2,1,2,2,1,2,0,3),
```

with optimized data

```text
tau=9,
N=4,
terminal_full_all_active=True,
zero returns = {0,2,4} after rooting at q,
Stab(Z) = {0}.
```

They have large positive geometric and exact margins:

```text
G(theta) ~= 2230.661969922031
A_q-2A_r ~= 2782.5256538355147
```

Conclusion: the proposed stabilizer-forcing lemma is false even with
optimized terminal-full geometry preserved:

```math
B\text{ constant}
+\text{ algebraic reconstruction}
+\text{ optimized terminal-full geometry}
\nRightarrow
\operatorname{Stab}(Z)\ne\{0\}.
```

This does not threaten local-ladder positivity; these cases are strongly
repaid by geometric dominance.  It does mean the terminal-full branch should
stop trying to force a nontrivial stabilizer.  The better split is likely:

```math
B\text{ constant}
\Longrightarrow
\left[
\operatorname{Stab}(Z)\ne\{0\}
\right]
\quad\text{or}\quad
\left[
G(\theta)>0\text{ by direct geometric dominance}
\right].
```

The $u=12,z=18$ family is now the model example for the second branch:
aperiodic, constant-baseline, optimized terminal-full, no stabilizer, but
large positive repayment.

## Entry 8: Phase-Slip / Seam Reframe

The stabilizer counterexample changes the geometric interpretation.  Aperiodic
ladder geometry is not automatically dangerous.  In the model survivor

```text
g=(0,2,1,2,2,1,2,2,1,2,0,3),
u=12,
z=18,
z/u=3/2,
```

the centered increments are

```math
\left(
-\frac32,\frac12,-\frac12,\frac12,\frac12,-\frac12,
\frac12,\frac12,-\frac12,\frac12,-\frac32,\frac32
\right).
```

Most of the word is close to the balanced motif $(2,2,1)$, while the seam is
carried by the compensating defect pair $0,\ldots,0,3$.  The terminal-full
ladder controls the order $a\mapsto a+\tau$, but repayment is weighted in
ordinary cyclic order $a\mapsto a+1$.  Aperiodicity can therefore appear as a
mismatch between these two geometries.

The revised dichotomy is:

```math
\text{no seam}
\Longrightarrow
\text{periodic closure / descent},
\qquad
\text{seam}
\Longrightarrow
\text{direct repayment}.
```

Equivalently, constant baseline should no longer be expected to force
stabilizer rigidity.  It should force either stabilizer descent or a directed
phase slip whose ordinary-order mass transport pays the debt:

```math
B\text{ constant}
\Longrightarrow
\left[
\operatorname{Stab}(Z)\ne\{0\}
\right]
\quad\text{or}\quad
\left[
\text{directed phase slip gives }G(\theta)>0
\right].
```

The next diagnostic should avoid another broad census and instead analyze the
exact survivors and controls.  For each relevant word, extract:

1. the shortest periodic background and Hamming distance from it;
2. a signed defect vector $e=g-g_{\mathrm{per}}$ with $\sum_i e_i=0$;
3. source/sink positions of the defect transport;
4. centered partial-sum extrema and plateau contacts;
5. ladder-column phase diagram in $(s,k)$ coordinates;
6. phase-increment discrepancy word and cyclic partial sums;
7. contribution of each defect unit to $G(\theta)$ or $A_q-2A_r$.

The proof-facing target becomes a seam theorem:

```math
\text{primitive constant-baseline terminal-full}
\Longrightarrow
\text{periodic closure or directed seam repayment}.
```

The $u=12,z=18$ survivor family is the first model case for directed seam
repayment.

## Entry 9: Phase-Slip Diagnostic On The Model Survivor

Implemented the focused seam analyzer:

```text
tools/analyze_terminal_full_phase_slips.py
```

Command:

```text
uv run python tools/analyze_terminal_full_phase_slips.py \
  --input-csv working_data/terminal_full_transversal_census_sample_m8_N12_dsample_20260710.csv \
  --output-csv working_data/terminal_full_phase_slips_sample_m8_N12_20260711.csv \
  --output-md working_data/terminal_full_phase_slips_sample_m8_N12_20260711.md \
  --progress-interval 5
```

The sampled panel has one unique canonical full survivor.  Its extracted
signature is:

```text
canonical_g = [0, 2, 1, 2, 2, 1, 2, 2, 1, 2, 0, 3]
zero_returns = [0, 2, 4, 12]
zeta = [0, 3, 0]
eta_word = [3, 1, 0]
eta_balanced = [-1, 1, 0]
eta_lift_partial_sums = [0, -1, 0]
eta_lift_range = 1
nearest_period = 6
nearest_period_distance = 3
periodic_background = [0, 2, 1, 2, 2, 1, 0, 2, 1, 2, 2, 1]
defect_vector = [0, 0, 0, 0, 0, 0, 2, 0, 0, 0, -2, 2]
positive_defect_positions = [6, 11]
negative_defect_positions = [10]
defect_l1 = 6
```

This supports the seam picture at the diagnostic level: the phase-increment
word has one lifted excursion, and the gap word differs from its nearest
period-6 background in a localized defect cluster near the seam.  The crude
periodic background is not mass-neutral, so a refined signed transport
decomposition is still needed before this can become a proof lemma.

## Entry 10: Transverse Cut-Flux Reframe

Cut-based reasoning may be the better proof language for the seam branch.
The raw one-dimensional cumulative defect is too degenerate:

```math
g_a-g_{a+\tau}
=
2(\mathbf 1_Z(a)-\mathbf 1_Z(a+1))
```

so ordinary cumulative sums collapse to

```math
\sum_{a<j}(g_a-g_{a+\tau})
=
2(\mathbf 1_Z(0)-\mathbf 1_Z(j)).
```

The useful cut is therefore transverse to the ladder relation.  Arrange phases
on the $m\times N$ cylinder

```math
a=s+k\tau.
```

Using the zero-return phase $\zeta_s$, form phase-aligned columns

```math
\widetilde G_{s,k}
=
g_{s+(k+\zeta_s)\tau}.
```

Then compare adjacent columns by the ordinary-order carry.  A provisional
intercolumn mismatch is

```math
D_{s,k}
=
\widetilde G_{s+1,k+c_s}
-
\widetilde G_{s,k},
```

where $c_s$ is the carry/phase shift needed to compare matching ladder levels.
For a column cut after $r$, define the cut-flux profile

```math
\Phi_r(k)
=
\sum_{s<r}D_{s,k}.
```

The expected dichotomy is:

```math
\text{all transverse cut fluxes close periodically}
\Longrightarrow
\text{imprimitive descent},
```

while

```math
\exists r:\Phi_r\not\equiv0
\Longrightarrow
\text{direct weighted repayment}.
```

The next diagnostic should compute, for the model survivor and imprimitive
controls:

1. phase-aligned $m\times N$ gap arrays;
2. carry-corrected intercolumn differences $D_{s,k}$;
3. all cut-flux profiles $\Phi_r$;
4. max/min flux, total variation, support size, and periodicity;
5. eventual pairing with the exact repayment kernel for $A_q-2A_r$.

The proof target becomes a cut certificate:

```math
\operatorname{rep}(g)=1
\Longrightarrow
\exists r:\Phi_r\not\equiv0
\quad\text{with favorable weighted response}.
```

This is closer to earlier cut/credit arguments in the broader Collatz work:
local mismatch is treated as transported credit crossing a cut, and the global
objective is recovered by summing the response to that transported credit.

## Entry 11: First Transverse Cut-Flux Diagnostic

Implemented:

```text
tools/analyze_terminal_full_cut_flux.py
```

Command:

```text
uv run python tools/analyze_terminal_full_cut_flux.py \
  --input-csv working_data/terminal_full_phase_slips_sample_m8_N12_20260711.csv \
  --output-csv working_data/terminal_full_cut_flux_sample_m8_N12_20260711.csv \
  --output-md working_data/terminal_full_cut_flux_sample_m8_N12_20260711.md
```

For the model survivor, the phase-aligned columns are:

```text
[[0, 2, 2, 2], [2, 2, 0, 2], [1, 3, 1, 1]]
```

The no-carry intercolumn difference and cut flux are:

```text
D = [[2, 0, -2, 0], [-1, 1, 1, -1], [-1, -1, 1, 1]]
Phi = [[2, 0, -2, 0], [1, 1, -1, -1], [0, 0, 0, 0]]
flux_range = 4
best_cut_profile = [2, 0, -2, 0]
```

The phase-delta variants expose larger signed excursions:

```text
phase_delta best_cut_profile = [3, -1, 1, -3]
negative_phase_delta best_cut_profile = [1, -3, 3, -1]
```

This confirms that the model survivor has nonzero transverse cut flux.  The
no-carry comparison gives a clean closed profile, while carry variants expose
stronger signed seam excursions.  The next algebraic task is to identify the
repayment response kernel $K_r$ so that the exact slack can be written or
bounded as

```math
\langle K_r,\Phi_r\rangle.
```

The cut route is now:

```math
\text{nonperiodic transverse flux}
\Longrightarrow
\text{positive response against repayment kernel}.
```

## Entry 12: Flux Cone / Kernel-Pairing Scale Target

The mechanism has narrowed, but the combinatorics may grow at larger $m,N$.
The right scalable formulation should not classify seams individually.  It
should treat transverse mismatch as an additive flow:

```math
\text{word}
\longrightarrow
\text{constant-baseline ladder cylinder}
\longrightarrow
D
\longrightarrow
\Phi.
```

At scale, $\Phi$ may have many oscillations, several seam components, nested
circulations, and cancellation.  The stable proof object is therefore likely a
cone or semigroup of admissible transverse fluxes:

```math
\mathcal C_{m,N}
=
\{\Phi:\Phi\text{ is allowed by terminal-full, return, integrality, and
optimization constraints}\}.
```

Periodic / imprimitive configurations should form a null or quotient subspace
$\mathcal P_{m,N}$, and the theorem-facing question is:

```math
\langle K,\Phi\rangle>0
\qquad
\text{for every nonzero primitive }
\Phi\in\mathcal C_{m,N}/\mathcal P_{m,N},
```

where $K$ is the repayment response kernel.

This reframes the large-order risk.  Higher complexity is harmless if every
elementary admissible cut atom has nonnegative response and at least one has
positive response.  If some atoms have negative response, the next-best target
is a packet/pairing lemma showing that optimization forces unfavorable atoms
to be paired with larger favorable atoms.

The next probe should therefore measure flux-response geometry, not just count
survivors.  For larger sampled rows, record:

1. sign changes in each $\Phi_r$;
2. support size and total variation;
3. max/min flux excursion;
4. positive and negative kernel contributions separately once $K$ is known;
5. cancellation ratio

   ```math
   \frac{\sum_{r,k}|K_{r,k}\Phi_r(k)|}
        {|\langle K,\Phi\rangle|};
   ```

6. margin per unit flux

   ```math
   \frac{\langle K,\Phi\rangle}{\|\Phi\|_1}.
   ```

Before the exact kernel is derived, the cut-flux analyzer should at least
collect scale diagnostics for $\Phi$: support, total variation, sign changes,
and excursion size.  If these stay simple in realized survivors, a local atom
proof may work.  If they grow, the proof should move toward cone separation or
Green-kernel extremality.

## Entry 13: Cut-Flux Complexity Metrics On The Sampled Survivors

Extended `tools/analyze_terminal_full_cut_flux.py` to record:

```text
flux_l1
flux_sign_changes_total
max_profile_sign_changes
flux_l1_per_support
```

Then reran the phase-slip and cut-flux diagnostics without canonical
deduplication on the sampled full survivors:

```text
working_data/terminal_full_phase_slips_sample_m8_N12_all_20260711.csv
working_data/terminal_full_cut_flux_sample_m8_N12_all_20260711.csv
working_data/terminal_full_cut_flux_sample_m8_N12_all_20260711.md
```

All 42 sampled full-survivor rows are repetitions of the same canonical
family, so the cut-complexity metrics are uniform:

```text
mode=none:
  flux_l1=8
  flux_support_size=6
  flux_sign_changes_total=4
  max_profile_sign_changes=2
  nonzero_cut_count=2
  best_cut_l1=4

mode=phase_delta:
  flux_l1=20
  flux_support_size=10
  flux_sign_changes_total=10
  max_profile_sign_changes=4
  nonzero_cut_count=3
  best_cut_l1=8

mode=negative_phase_delta:
  flux_l1=20
  flux_support_size=8
  flux_sign_changes_total=8
  max_profile_sign_changes=4
  nonzero_cut_count=3
  best_cut_l1=8
```

Interpretation: the current sampled survivor set does not yet test the
large-order complexity concern; it only repeats the same first-order atom
family.  The next scale probe should search specifically for distinct
canonical full survivors with larger $m,N$, rather than measuring duplicates
of the $u=12,z=18$ family.

## Entry 14: High-Order Targeted Sample

To avoid rediscovering the $N=4$ model family, `tools/probe_terminal_full_transversal_census.py`
now supports range filters:

```text
--min-m
--min-N
```

Detached high-order sample:

```text
screen -dmS rll_transversal_high_20260711 /bin/zsh -c \
  './working_data/run_terminal_full_transversal_census_high_order_20260711.zsh > working_data/terminal_full_transversal_census_high_order_m14_N24_sample_20260711.log 2>&1'
```

Run script:

```text
working_data/run_terminal_full_transversal_census_high_order_20260711.zsh
```

Parameters:

```text
2 <= m <= 14
9 <= N <= 24
d_mode = sample
sample_per_param = 300
seed = 20260711
```

Outputs:

```text
working_data/terminal_full_transversal_census_high_order_m14_N24_sample_20260711.csv
working_data/terminal_full_transversal_census_high_order_m14_N24_sample_20260711.md
working_data/terminal_full_transversal_census_high_order_m14_N24_sample_20260711.log
```

Status check:

```text
screen -ls | rg rll_transversal_high_20260711
tail -f working_data/terminal_full_transversal_census_high_order_m14_N24_sample_20260711.log
```

Completed high-order snapshot:

```text
transversals scanned: 124800
stage_counts:
  no_integer_shift: 124070
  valid_imprimitive: 334
  aperiodic_constant_B_pre_plateau_survivor: 396
  aperiodic_constant_B_full_plateau_survivor: 0
```

The completed summary was written at:

```text
working_data/terminal_full_transversal_census_high_order_m14_N24_sample_20260711.md
```

Interpretation: the larger-order sample did not produce any full
plateau-realizable aperiodic constant-baseline survivor.  It did produce new
pre-plateau aperiodic candidates, but these are not audited terminal-full
counter-survivors.  The current evidence still supports treating the known
$u=12,z=18,N=4$ family as the only fully realized model seen so far.

## Entry 15: $N=4$ Two-Level Orbit Target

The high-order panel suggests that the next useful move is not broader
sampling, but isolation of the exceptional $N=4$ geometry.

In the constant-baseline terminal-full branch one expects

```math
z=2mt,\qquad \frac zu=\frac{2t}{N},\qquad H=2-\frac2N.
```

Each $\tau$-orbit has exactly one zero return and $N-1$ positive defects.
Using

```math
g_a-g_{a+\tau}=\Delta_{a+1}-\Delta_a,
```

the variation of $g$ along a $\tau$-orbit is sparse: zero except where
ordinary translation crosses into or out of the zero-return transversal $Z$.
Thus each orbit column should have the exact two-level form

```math
g_{s+k\tau}=K_s+2\mathbf 1_{I_s}(k),
```

for a cyclic interval $I_s\subseteq\mathbb Z/N\mathbb Z$, up to the harmless
choice of high/low convention.

For the known model,

```math
N=4,\qquad t=3,\qquad \frac zu=\frac32=H.
```

Equivalently, the model lies on the arithmetic locus

```math
t=N-1.
```

The new diagnostic `tools/analyze_terminal_full_two_level.py` audits this
structure on existing census outputs:

```text
uv run python tools/analyze_terminal_full_two_level.py \
  --input-csv \
    working_data/terminal_full_transversal_census_m6_N8_d1_20260710.csv \
    working_data/terminal_full_transversal_census_sample_m8_N12_dsample_20260710.csv \
    working_data/terminal_full_transversal_census_high_order_m14_N24_sample_20260711.csv \
  --output-csv working_data/terminal_full_two_level_audit_existing_20260711.csv \
  --output-md working_data/terminal_full_two_level_audit_existing_20260711.md \
  --progress-interval 25
```

Existing-data result:

```text
rows analyzed: 5625
full survivors: 42
full with z divisible by 2m: 42
full with t=N-1: 42
full with two-level columns: 42
full with two-level diff 2: 42
full with cyclic interval highs: 42
imprimitive controls: 777
imprimitive with t=N-1: 111
pre-plateau survivors: 3001
pre-plateau with t=N-1: 2206
```

The first full-survivor row has

```text
m=3, N=4, d=3, u=12, tau=9, z=18, t=3=N-1
column low levels: [0, 1, 0]
column high levels: [2, 3, 2]
column high lengths: [3, 1, 3]
```

This confirms the two-level interval picture for every currently observed
full survivor, but it also shows that $t=N-1$ is not by itself a decisive
plateau-realizability condition: many imprimitive controls and pre-plateau
candidates also lie on that locus.

To reduce sample bias in the exceptional branch, an exact $N=4$ census was
launched:

```text
screen -dmS rll_N4_exact_m10_20260711 /bin/zsh -c \
  './working_data/run_terminal_full_transversal_census_N4_exact_m10_20260711.zsh > working_data/terminal_full_transversal_census_N4_exact_m10_20260711.log 2>&1'
```

Parameters:

```text
2 <= m <= 10
N = 4
d_mode = all
```

Outputs:

```text
working_data/terminal_full_transversal_census_N4_exact_m10_20260711.csv
working_data/terminal_full_transversal_census_N4_exact_m10_20260711.md
working_data/terminal_full_transversal_census_N4_exact_m10_20260711.log
```

Status check:

```text
screen -ls | rg rll_N4_exact_m10_20260711
tail -f working_data/terminal_full_transversal_census_N4_exact_m10_20260711.log
```

Current theorem-facing reduction: prove the two-level column lemma from the
sparse orbit difference equation, then determine which two-level interval
systems can survive the full optimized terminal-full audit.  The model family
suggests that the exceptional survivor class is governed by $N=4$ plus
$t=N-1$, not by an arbitrary constant-baseline flux cone.

## Entry 16: Column-Mass Narrowing of the $N=4$ Exception

The two-level audit supports a stronger reduction, but also clarifies the
caveat.  The scalar condition

```math
t=N-1
```

is not a classification: it appears in many imprimitive controls and
pre-plateau candidates.  The live object is instead

```math
\text{two-level interval system}
+\text{ optimized terminal-full ownership}.
```

The two-level interval form should be promoted from a diagnostic expectation
to a lemma.  In the terminal-full constant-baseline branch,

```math
g_a-g_{a+\tau}=\Delta_{a+1}-\Delta_a,
```

and each $\tau$-orbit contains one zero return and $N-1$ positive defects.
Thus the right-hand side has one $+2$ event and one $-2$ event on each orbit,
with zero forcing elsewhere.  Integrating around the orbit gives

```math
g_{s+k\tau}=K_s+2\mathbf 1_{I_s}(k),
```

where $I_s\subseteq\mathbb Z/N\mathbb Z$ is a cyclic interval.  Let

```math
\ell_s:=|I_s|.
```

Global mass gives

```math
z=N\sum_{s=0}^{m-1}K_s+2\sum_{s=0}^{m-1}\ell_s.
```

Since $z=2mt$, this is

```math
N\sum_sK_s+2\sum_s\ell_s=2mt.
```

The model suggests a sharper columnwise identity:

```math
NK_s+2\ell_s=2t
\qquad\text{for every }s.
```

For the known survivor

```math
N=4,\qquad m=3,\qquad t=3,
```

the columns have

```math
(K_s)=(0,1,0),
\qquad
(\ell_s)=(3,1,3),
```

and each column has mass

```math
4K_s+2\ell_s=6=2t.
```

If the columnwise identity is proved, then

```math
K_s=\frac{2(t-\ell_s)}{N},
```

so integrality gives the divisibility condition

```math
N\mid 2(t-\ell_s).
```

On the experimentally relevant locus $t=N-1$, this becomes

```math
2\ell_s\equiv -2 \pmod N.
```

For odd $N$, $2$ is invertible modulo $N$, so

```math
\ell_s=N-1,\qquad K_s=0
```

for every proper nonempty interval.  Thus odd $N$ collapses to uniform
column floors and uniform interval lengths; only interval phases remain.

For even $N=2M$, the natural proper possibilities are

```math
(\ell_s,K_s)=(N-1,0)
```

and

```math
(\ell_s,K_s)=\left(\frac N2-1,1\right).
```

At $N=4$ these are exactly

```math
(3,0)
\qquad\text{and}\qquad
(1,1),
```

matching the model pattern

```math
(3,0),(1,1),(3,0).
```

This isolates why $N=4$ may be exceptional.  For $N=4$, the secondary column
type has a singleton high interval.  For $N\ge6$, the secondary type has

```math
\ell_s=\frac N2-1\ge2,
```

so the seam is no longer point-local.  The expected next obstruction is that
such a longer block must either create a competing simultaneous extremal
pair, move the optimized pair, destroy terminal-full occupancy, or force
periodicity.

Current algebraic tasks:

1. Prove the exact two-level column lemma.
2. Prove the columnwise mass identity $NK_s+2\ell_s=2t$.
3. Deduce $N\mid2(t-\ell_s)$.
4. On $t=N-1$, classify the allowed column types as above.
5. Show that an optimized primitive mixture of the even-order column types
   can occur only at $N=4$.

This is the strongest narrowing so far: $t=N-1$ is not itself the
exceptional mechanism, but $t=N-1$ plus columnwise mass reduces every column
to one of at most two exact types.

## Entry 17: Closed Column Reduction and Remaining Extended-Interval Debt

The first four algebraic tasks from Entry 16 now close cleanly.  There is also
a useful strengthening: the mass of column $s$ is exactly $2n_s$ even before
assuming constant baseline.

### Lemma 1: Exact Two-Level Orbit Form

Assume terminal-full long-orbit form with

```math
\Delta_a\in\{0,2\},
```

one zero return in each $\tau$-orbit, and

```math
g_a-g_{a+\tau}
=
2\left(\mathbf 1_Z(a)-\mathbf 1_Z(a+1)\right).
```

Assume the orbitwise defect compatibility needed for gap reconstruction, so
both $Z$ and $Z-1$ meet every $\tau$-orbit exactly once.  Fix

```math
\Gamma_s=\{s+k\tau:0\le k<N\}.
```

Then there are $K_s\in\mathbb Z_{\ge0}$ and a cyclic interval
$I_s\subseteq\mathbb Z/N\mathbb Z$ such that

```math
g_{s+k\tau}=K_s+2\mathbf 1_{I_s}(k).
```

Proof sketch: set

```math
x_k=\mathbf 1_Z(s+k\tau),
\qquad
y_k=\mathbf 1_Z(s+k\tau+1).
```

Each sequence has exactly one $1$.  The reconstruction equation gives

```math
g_{s+k\tau}-g_{s+(k+1)\tau}=2(x_k-y_k).
```

Thus the column difference is zero except at one $+2$ event and one $-2$
event.  Integrating around the cyclic orbit gives one high interval and one
low level.  If the two events coincide, the interval is empty.  With

```math
\ell_s:=|I_s|,
```

we have

```math
0\le \ell_s\le N-1.
```

Status: proved.

### Lemma 2: Exact Column-Mass Identity

For every residue column,

```math
\sum_{k=0}^{N-1}g_{s+k\tau}=2n_s.
```

In particular, if the baseline is constant, so that $n_s=t$, then

```math
\sum_{k=0}^{N-1}g_{s+k\tau}=2t.
```

Proof sketch: sum

```math
S_{a+1}-S_a=g_a-\frac zu
```

over $a=s+k\tau$.  The shifted points $s+k\tau+1$ permute the neighboring
orbit $\Gamma_{s+1}$, so the left side is

```math
N(B_{s+1}-B_s).
```

Since

```math
z=2mt,\qquad u=mN,\qquad h=\frac2N,
```

and

```math
B_{s+1}-B_s=h(n_s-t),
```

we get

```math
\sum_{k=0}^{N-1}g_{s+k\tau}
=N(B_{s+1}-B_s)+N\frac zu
=2(n_s-t)+2t
=2n_s.
```

Thus the canonical integer baseline coordinate has the concrete meaning

```math
n_s=\frac12\sum_{a\in\Gamma_s}g_a.
```

Status: proved.

### Corollary 3: Columnwise Floor-Length Equation

Under constant baseline,

```math
NK_s+2\ell_s=2t
\qquad\text{for every }s.
```

Equivalently,

```math
K_s=\frac{2(t-\ell_s)}{N},
\qquad
N\mid2(t-\ell_s).
```

Status: proved.

### Corollary 4: Classification on $t=N-1$

Assume $t=N-1$.

If $N$ is odd, then every column is forced to be

```math
(K_s,\ell_s)=(0,N-1).
```

Indeed, $N\mid2(N-1-\ell_s)$ and $2$ is invertible modulo odd $N$, so
$\ell_s=N-1$ and hence $K_s=0$.

If $N=2M$ is even, every column is one of exactly two types:

```math
A_N:\quad (K_s,\ell_s)=(0,N-1),
```

or

```math
B_N:\quad (K_s,\ell_s)=\left(1,\frac N2-1\right).
```

For $N=4$ these are

```math
A_4=(0,3),
\qquad
B_4=(1,1).
```

The observed primitive survivor has type word

```math
A_4B_4A_4,
```

with

```math
(K_s)=(0,1,0),
\qquad
(\ell_s)=(3,1,3).
```

This is now an exact algebraic explanation of the observed column data.

Status: proved.

### Remaining Debt

On the locus $t=N-1$, all gap-column complexity has collapsed to:

1. the column type word;
2. the cyclic position of the interval $I_s$ inside each column.

For odd $N$, there is only the $A_N$ type.  The target is to prove that
varying only the position of the unique low cell either forces a translation
stabilizer or changes the optimized pair.

For even $N$, there are only $A_N$ and $B_N$.  The distinctive $N=4$ feature is
that $B_4$ has a singleton high interval.  For every even $N\ge6$,

```math
|I_s|=\frac N2-1\ge2
```

in every $B_N$ column.  The remaining theorem-facing obstruction is:

```math
\begin{aligned}
&N>4,\quad t=N-1,\\
&\text{primitive constant-baseline optimized terminal-full}
\end{aligned}
\Longrightarrow
\text{impossible or imprimitive}.
```

Equivalently, the next proof should derive the optimized-pair consequences of
an extended $B_N$ interval.  The likely witness is an interior adjacent pair
of high cells, which exists exactly when $N\ge6$ and may create a competing
simultaneous-return separation, destroy terminal-full all-active occupancy,
or force periodic closure.

## Entry 18: Replace the Adjacent-High Shortcut by Zero-Spacing Arithmetic

The proposed shortcut

```math
|I_s|\ge2
\Longrightarrow
\text{competing optimized pair}
```

does not follow directly.  The adjacent high cells in an extended $B_N$
column are adjacent in $\tau$-orbit order:

```math
a,\quad a+\tau,
```

not in ordinary cyclic order.  Since centered-walk increments are governed by

```math
S_{x+1}-S_x=g_x-\frac zu,
```

the orbit-order pattern

```math
g_a=g_{a+\tau}=3
```

does not by itself imply an ordinary overshoot, a competing extremal pair, or
optimizer displacement.  This route is rejected unless supplemented by a
bridge from orbit-order blocks to ordinary interval sums.

### Exact Orbit-Displacement Formula

The correct exact statement is the quantized $\tau$-direction displacement.
Let

```math
z_a:=\mathbf 1_Z(a).
```

In terminal-full form,

```math
S_{a+\tau}-S_a=-h+2z_a.
```

Therefore for $1\le r<N$,

```math
S_{a+r\tau}-S_a
=\sum_{j=0}^{r-1}(-h+2z_{a+j\tau})
=2Z_a(r)-rh,
```

where

```math
Z_a(r):=\#\{0\le j<r:a+j\tau\in Z\}.
```

Since each $\tau$-orbit contains one zero return, $Z_a(r)\in\{0,1\}$ for
$1\le r<N$.  Hence every shorter orbit displacement has one of two exact
values:

```math
-rh
\qquad\text{or}\qquad
2-rh.
```

With $h=2/N$, these are

```math
-\frac{2r}{N}
\qquad\text{or}\qquad
2-\frac{2r}{N}.
```

The original pair corresponds to $r=1$ and height $H=2-2/N$.  For $r>1$ the
positive orbit-direction height is smaller than $H$.  Thus an extended
$B_N$ interval cannot beat the original pair merely by producing a longer
$\tau$-orbit displacement.  Any forced competitor must be transverse to the
current $\tau$-orbit geometry.

Status: proved.

### What $B_N$ Actually Encodes

The interval $I_s$ is the carry-corrected displacement between the unique
zero return in $\Gamma_s$ and the unique point of $Z-1$ in the same orbit.
Writing

```math
z_s=s+\zeta_s\tau
```

for the zero return in column $s$, let $\lambda_s$ be defined by

```math
z_{s+1}-1=s+\lambda_s\tau.
```

Then the two forcing events in column $s$ occur at

```math
k=\zeta_s,
\qquad
k=\lambda_s,
```

and $\ell_s$ is their cyclic distance, up to the high/low convention.  In a
$B_N$ column,

```math
\ell_s=\frac N2-1.
```

For $N=4$ this distance is $1$; for $N\ge6$ it is a genuinely long,
almost-antipodal phase displacement.

The refined target is therefore:

```math
\text{almost-antipodal phase displacement}
\Longrightarrow
\text{optimizer instability or periodic closure unless }N=4.
```

### Zero-Return Spacing Divisibility

Let

```math
p_s:=z_{s+1}-z_s\pmod u
```

be the positive ordinary spacing between consecutive zero returns in the
chosen cyclic orientation.  Since both endpoints are simultaneous zero
returns,

```math
S_{z_{s+1}}-S_{z_s}=0.
```

Therefore

```math
\sum_{a=z_s}^{z_{s+1}-1}
\left(g_a-\frac zu\right)=0,
```

or equivalently

```math
\sum_{a=z_s}^{z_{s+1}-1}g_a
=
\frac zu\,p_s.
```

The left side is integral, so

```math
u\mid zp_s.
```

On the constant-baseline locus

```math
u=mN,
\qquad
z=2m(N-1),
```

this reduces to

```math
N\mid2p_s.
```

Thus:

```math
N\text{ odd}\quad\Longrightarrow\quad N\mid p_s,
```

and for $N=2M$,

```math
M\mid p_s.
```

For even $N=2M$, write

```math
p_s=Mq_s.
```

Since the positive spacings around the cycle sum to $u=mN=2mM$,

```math
\sum_{s=0}^{m-1}q_s=2m.
```

So the zero-return transversal is encoded by a positive cyclic composition of
mean $2$.

Status: proved, with the orientation convention that $p_s$ is the positive
ordinary spacing from $z_s$ to $z_{s+1}$.

### New Remaining Debt

The next task is not to construct a competing pair immediately.  It is to
derive the exact relation between the spacing variables $q_s$ and the
two-level column data

```math
(K_s,\ell_s)\in\{A_N,B_N\}.
```

The hoped-for path is:

```math
B_N\text{ column}
\Longrightarrow
\text{restriction on }q_s;
```

for $N\ge6$, these restrictions may force

```math
q_s=2\quad\text{for all }s,
```

which gives

```math
p_s=N,
\qquad
Z+N=Z,
```

and then stabilizer descent implies $g$ is imprimitive.  This replaces the
unsupported adjacent-high argument with a finite integer-composition problem.

## Entry 19: Signed Event Displacements and Odd-Order Closure

Entry 18 still loses essential information by using only the unsigned spacing
or interval length.  The missing datum is the orientation of the two forcing
events in each $\tau$-orbit column.

Write

```math
u=mN,\qquad \tau=md,\qquad \gcd(d,N)=1,
```

and let

```math
z_s=s+\zeta_s\tau
```

be the unique zero return in residue column $s$.  Define the ordinary column
carry

```math
c_s=
\begin{cases}
0,&0\le s<m-1,\\
1,&s=m-1.
\end{cases}
```

The unique point of $Z-1$ in $\Gamma_s$ has orbit coordinate

```math
\lambda_s\equiv \zeta_{s+1}-c_sd^{-1}\pmod N.
```

Define the signed forcing-event displacement

```math
r_s:=\lambda_s-\zeta_s\pmod N.
```

Thus

```math
r_s\equiv \zeta_{s+1}-\zeta_s-c_sd^{-1}\pmod N.
```

Summing around the residue-column cycle gives the holonomy relation

```math
\sum_{s=0}^{m-1}r_s\equiv -d^{-1}\pmod N.
```

The unsigned interval length determines only

```math
r_s\equiv \pm\ell_s\pmod N,
```

with the sign depending on the fixed high-interval convention.  This
orientation bit is essential.

### Column-Successor Displacement

Let

```math
\delta_s:=z_{s+1}-z_s\pmod u,
```

where $s+1$ is interpreted cyclically as a residue-column label.  The carry
cancels uniformly, giving

```math
\delta_s\equiv 1+mdr_s\pmod u.
```

Therefore the ordinary displacement between consecutive residue-column zero
returns is controlled exactly by $r_s$.

This also corrects the positive-spacing composition in Entry 18.  If $p_s$ is
the positive representative of $\delta_s$, then it is not generally true that

```math
\sum_s p_s=u.
```

The residue-column traversal may wind around the ordinary cycle more than
once:

```math
\sum_s p_s=Wu
```

for a positive winding number $W$.  Hence after writing $p_s=(N/2)q_s$ in the
even case, the correct general relation is

```math
\sum_s q_s=2mW.
```

The mean-$2$ composition argument is valid only after a separate proof that
$W=1$.

### Local Zero-Return Congruence

Because $z_s$ and $z_{s+1}$ are simultaneous zero returns,

```math
u\mid zp_s.
```

On the constant-baseline locus $t=N-1$,

```math
u=mN,\qquad z=2m(N-1),
```

so

```math
N\mid2p_s.
```

Using

```math
p_s\equiv1+mdr_s\pmod N,
```

this gives the local signed-displacement constraint

```math
N\mid2(1+mdr_s)
```

for every column $s$.

### Odd $N$: Closed

For odd $N>2$ on $t=N-1$, every column has type

```math
A_N=(0,N-1).
```

Thus

```math
r_s\equiv 1\quad\text{or}\quad r_s\equiv -1\pmod N.
```

Since $2$ is invertible modulo $N$, the local congruence becomes

```math
1+mdr_s\equiv0\pmod N.
```

If both signs occurred, then simultaneously

```math
md\equiv -1\pmod N
\qquad\text{and}\qquad
md\equiv 1\pmod N,
```

forcing $2\equiv0\pmod N$, impossible for odd $N>2$.  Hence all columns have
one global orientation:

```math
r_s\equiv r\in\{1,-1\}\pmod N.
```

Then every column-successor displacement is the same:

```math
\delta_s\equiv1+mdr\pmod u.
```

Translation by this nonzero displacement maps $z_s$ to $z_{s+1}$ for every
$s$, so $Z+p=Z$.  Stabilizer descent gives

```math
g(\cdot+p)=g.
```

Thus the odd-order part of the $t=N-1$ constant-baseline branch is closed:

```math
\text{odd }N>2,\quad t=N-1,\quad B\text{ constant}
\Longrightarrow
g\text{ imprimitive}.
```

Status: proved, up to the harmless global convention identifying which sign
is called positive.

### Even $N\ge6$: Binary Antipodal-Step Reduction

Let $N=2M$.  The local congruence reduces to

```math
M\mid1+mdr_s.
```

On $t=N-1$, the two column types have signed displacements

```math
A_N:\quad r_s\equiv\pm1\pmod{2M},
```

and

```math
B_N:\quad r_s\equiv\pm(M-1)\pmod{2M}.
```

Modulo $M$, every possibility is either $1$ or $-1$.  If both sign classes
occurred, the congruence would force

```math
md\equiv-1\pmod M
\qquad\text{and}\qquad
md\equiv1\pmod M,
```

so $M\mid2$.  For $N\ge6$, $M\ge3$, impossible.  Therefore all columns have a
single orientation class modulo $M$:

```math
r_s\equiv\varepsilon\pmod M,
\qquad
\varepsilon\in\{1,-1\}.
```

After reversing orientation if needed, assume $r_s\equiv1\pmod M$.  Then the
exact values are

```math
A_N:\quad r_s=1,
\qquad
B_N:\quad r_s=M+1
```

modulo $2M$.  Hence

```math
r_s\in\{1,M+1\}.
```

The corresponding ordinary zero-return displacements differ by

```math
mdM=d\frac u2\equiv\frac u2\pmod u,
```

since $d$ is a unit modulo $2M$ and therefore odd.  Thus every $A_N$ column
advances the zero transversal by one fixed displacement $p$, and every $B_N$
column advances it by the antipodal displacement

```math
p+\frac u2.
```

So for even $N\ge6$, the remaining structure is a binary step word

```math
\delta_s\in\left\{p,\ p+\frac u2\right\}.
```

This is the new remaining theorem target:

```math
\text{binary antipodal-step word}
\Longrightarrow
\text{periodicity or optimized terminal-full failure}.
```

This is a meaningful sharpening: $N=4$ is now isolated algebraically as the
only even order where opposite orientation classes can coexist modulo $N/2$.

### Completed Exact $N=4$ Census

The exact detached $N=4$ census completed:

```text
transversals scanned: 699048
no_integer_shift: 698368
aperiodic_constant_B_pre_plateau_survivor: 663
valid_imprimitive: 14
aperiodic_constant_B_full_plateau_survivor: 3
```

Summary files:

```text
working_data/terminal_full_transversal_census_N4_exact_m10_20260711.md
working_data/terminal_full_two_level_audit_N4_exact_m10_20260711.md
```

The two-level audit of the exact panel found:

```text
full survivors: 3
full with z divisible by 2m: 3
full with t=N-1: 3
full with two-level columns: 3
full with two-level diff 2: 3
full with cyclic interval highs: 3
```

All three full survivors are presentations of the same exceptional family:

```math
m=3,\quad N=4,\quad d=3,\quad u=12,\quad \tau=9,\quad z=18,\quad t=3.
```

Their column high-length multisets are $\{1,3\}$, i.e. the exact
$A_4/B_4$ mixture predicted by the reduction.
