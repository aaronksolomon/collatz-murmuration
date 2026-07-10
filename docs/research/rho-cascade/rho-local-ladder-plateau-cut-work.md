# Rho Local Ladder Plateau-Cut Work

This is the active ledger for the plateau-realizable rooted cut program.  It
starts from the coordinate bridge work and keeps the next phase focused on the
single current object:

```math
\text{plateau-realizable rooted cut system}.
```

The older bridge ledger remains historical context:
`docs/research/rho-cascade/rho-local-ladder-coordinate-bridge-work.md`.

## Ledger Rules

- Append new entries sequentially at the end of this file.
- Keep this file theorem-facing and compact; put long raw probe reports in
  `working_data/` and link them here.
- Separate each update into closed facts, rejected routes, live targets, and
  probe results when applicable.
- Do not delete failed proof routes; record them under rejected routes with the
  exact reason they failed.
- Mark conjectural statements explicitly.  Do not promote probe-supported
  claims to closed facts without an algebraic proof or exact verification.
- For every new probe, record the command, session/log/output paths, and a
  concise interpretation.  Probe code must stream progress and durable rows to
  disk from the start.

## Seed State

The proof route has been compressed from several exploratory branches into the
corridor/defect coordinates and the plateau-realizable $K$-polytope.

### Closed Facts

Coordinate bridge:

```math
F_i(g)=\rho_i(b(g)),
\qquad
2^{g_i+1}X_{i+1}=3X_i+1.
```

The oriented-transfer and shifted-$A$ reductions are treated as established
scaffolding from the bridge ledger, modulo the already verified index checks.

Barycentric transport:

```math
\sigma_a
=
\frac{\lambda^{a/u}-1}{\lambda-1}
\sum_{t=1}^{u-1}Z_t
-
\sum_{t<a}Z_t
\ge0
```

for every nontrivial zero return $a$ of a plateau-optimized extremal pair.

Corridor/defect identity:

```math
C_t=\mathbf 1_{\Delta_t>0},
\qquad
E_t=\Delta_t-C_t.
```

Then $E_t\ge0$ and

```math
\Delta_t\ge2
\Longleftrightarrow
E_t\ge1.
```

Word-geometry equation.  With

```math
d_t=\Delta_{t+1}-\Delta_t,
\qquad
c_t=C_{t+1}-C_t,
\qquad
e_t=E_{t+1}-E_t,
```

and $\tau=r-q\pmod u$,

```math
g_i-g_{i+\tau}=c_{i-q}+e_{i-q}.
```

### Rejected Routes

Pointwise local block positivity is false, including after primitive /
aperiodic filtering.  The repayment mechanism is global.

Blanket rooted suffix positivity is false.  The Layer 2 cut-point method
transfers only after restricting to structurally legal tight cuts.

Primitive $K$-lift alone is too weak.  Smaller primitive positive-multiplier
$K$ choices can fail $G(\theta)>0$ when they do not preserve the audited
plateau geometry.

Equal orbit constants are false.  Unequal $K_\rho$ occur in observed
terminal-full all-active cases and are real degrees of freedom.

Terminal-full all-active is a useful model subfamily, not representative of
all binary-$E$ cases.

### Live Open Target

The theorem-facing target should include all geometry filters:

```math
K\in\mathcal K_{\mathrm{plateau}},
\quad
g(K)\text{ primitive nonbalanced mixed},
\quad
(q,r)\text{ plateau-optimized}
\Longrightarrow
G_K(\theta_K)>0.
```

Equivalently, the contrapositive target is:

```math
G_K(\theta_K)\le0
\Longrightarrow
\mathcal K_{\mathrm{plateau}}
\text{ contains only imprimitive or nonlegal realizations}.
```

Here

```math
G(x)=
\sum_{\Delta_t\ge2}x^t
-
2\sum_{\Delta_t=0,\ 0<t<u}x^t,
\qquad
\theta=\lambda^{1/u}.
```

The actual row value $\theta$ is essential; $G(1)$ and $G'(1)$ can both be
negative in primitive cases while $G(\theta)>0$.

## Current Formal Object

For fixed $c,e,\tau$, solve the word-geometry equation as

```math
g_i=g_i^{(0)}+K_{\rho(i)}.
```

The plateau-realizable $K$-polytope is obtained by imposing the legal
zero-return equalities and plateau barrier inequalities:

```math
S_{q+a_j}=S_q,
\qquad
S_{r+a_j}=S_r,
\qquad
S_i\ge S_q,
\qquad
S_i\le S_r.
```

Since

```math
S_b-S_a
=
\sum_{i=a}^{b-1}g_i-\frac{b-a}{u}z,
```

these are linear constraints in the orbit constants $K$.

The admissible cut set should consist of zero-return / tight cuts compatible
with these plateau constraints.  Arbitrary rooted suffix cuts are diagnostics,
not legal proof cuts.

## Binary-$E$ Theorem Target

For binary $E$, write the active intervals as $[b_\alpha,c_\alpha)$.  The
endpoint form is:

```math
E(\theta)
=
\frac{1}{\theta-1}
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha}).
```

The corresponding dominance target is

```math
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha})
>
2(\theta-1)\sum_{j=1}^{\ell-1}\theta^{a_j}.
```

This is the first serious family for the plateau-cut program.

## Terminal-Full All-Active Probe Target

Terminal-full all-active is the first implementation target for the
plateau-realizable $K$-polytope.

In this subfamily,

```math
g-T_\tau g=2c.
```

The next diagnostic should, for each terminal-full all-active case:

1. Enumerate $K$ satisfying the plateau equalities and barrier inequalities.
2. Classify each $K$ as primitive, imprimitive, nonmixed, or changed-geometry.
3. Compute $\theta(K)$ and $G_K(\theta(K))$.
4. Report any plateau-realizable primitive mixed $K$ with
   $G_K(\theta(K))\le0$.

The useful pass condition is not broad primitive success.  It is absence of
counterexamples after preserving the same audited plateau geometry.

## Entry 1: Terminal-Full Plateau-$K$ Diagnostic

Implemented `tools/probe_plateau_realizable_k_polytope.py`.

Scope: for each audited terminal-full all-active case, enumerate the finite
$K$-simplex from the orbit-minimal profile through the observed $K$-sum.  Each
candidate is checked against the original zero-return equalities and plateau
barriers, then re-audited and classified as:

```text
nonlegal
imprimitive
nonmixed
changed_geometry
plateau_realizable_primitive_mixed
```

A counterexample is a `plateau_realizable_primitive_mixed` candidate with
$G_K(\theta_K)\le0$.

Run scripts:

```text
working_data/run_plateau_k_polytope_exhaustive18.zsh
working_data/run_plateau_k_polytope_sample10000.zsh
```

Detached launches:

```text
screen -dmS plateau_k_exhaustive18 /bin/zsh working_data/run_plateau_k_polytope_exhaustive18.zsh
screen -dmS plateau_k_sample10000 /bin/zsh working_data/run_plateau_k_polytope_sample10000.zsh
```

Status check:

```text
screen -ls | rg 'plateau_k|No Sockets' || true
```

Exhaustive `--max-uz 18` outputs:

```text
working_data/plateau_realizable_k_polytope_exhaustive18_20260710.csv
working_data/plateau_realizable_k_polytope_exhaustive18_20260710.md
working_data/plateau_realizable_k_polytope_exhaustive18_20260710.stdout.log
working_data/plateau_realizable_k_polytope_exhaustive18_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 629
terminal-full all-active cases: 7
large-simplex skips: 0
K candidates enumerated: 140
classification counts:
  nonlegal: 129
  plateau_realizable_primitive_mixed: 11
counterexamples: 0
```

Smallest preserved-geometry legal margin:

```text
case: 6
row: (8,8)
K: [0,1,0,0]
g: [0,1,2,0,2,1,0,2]
theta: 1.3333333333333333
G(theta): 0.87974394147233426
```

Sample `--samples 10000 --seed 2026071011` outputs:

```text
working_data/plateau_realizable_k_polytope_sample10000_20260710.csv
working_data/plateau_realizable_k_polytope_sample10000_20260710.md
working_data/plateau_realizable_k_polytope_sample10000_20260710.stdout.log
working_data/plateau_realizable_k_polytope_sample10000_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 4888
terminal-full all-active cases: 5
large-simplex skips: 2
K candidates enumerated: 139
classification counts:
  nonlegal: 135
  plateau_realizable_primitive_mixed: 4
counterexamples: 0
```

Smallest preserved-geometry legal margin:

```text
case: 2
row: (4,4)
K: [0,1]
g: [0,1,2,1]
theta: 1.3333333333333333
G(theta): 1.4814814814814805
```

Interpretation: the diagnostic confirms the intended filter on the exhaustive
panel.  In particular, the smaller primitive positive-multiplier lift of the
$(8,8)$ model is classified as `nonlegal`; it does not preserve the plateau
equalities/barriers.  Among enumerated terminal-full all-active candidates,
all preserved-geometry primitive mixed cases have $G(\theta)>0$.

Caveat: the sample run skipped two terminal cases with very large $K$-simplices
under the current `--max-simplex-size 200000` cap.  This is an implementation
bound, not a mathematical conclusion for those skipped cases.

## Entry 2: Plateau-$K$ First-Failure Split

The plateau-$K$ diagnostic was refined to split `nonlegal` candidates by the
first failed condition:

```text
negative
fails_zero_return_equalities
fails_lower_barrier
fails_upper_barrier
imprimitive
nonmixed
changed_geometry
plateau_realizable_primitive_mixed
```

Additional CSV fields now record:

```text
nonnegative
plateau_equalities_ok
plateau_lower_barrier_ok
plateau_upper_barrier_ok
plateau_barriers_ok
same_audited_geometry
classification
G_theta
```

Run scripts:

```text
working_data/run_plateau_k_polytope_split_exhaustive18.zsh
working_data/run_plateau_k_polytope_split_sample10000.zsh
```

Detached launches:

```text
screen -dmS plateau_k_split_exhaustive18 /bin/zsh working_data/run_plateau_k_polytope_split_exhaustive18.zsh
screen -dmS plateau_k_split_sample10000 /bin/zsh working_data/run_plateau_k_polytope_split_sample10000.zsh
```

Exhaustive `--max-uz 18` outputs:

```text
working_data/plateau_realizable_k_polytope_split_exhaustive18_20260710.csv
working_data/plateau_realizable_k_polytope_split_exhaustive18_20260710.md
working_data/plateau_realizable_k_polytope_split_exhaustive18_20260710.stdout.log
working_data/plateau_realizable_k_polytope_split_exhaustive18_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 629
terminal-full all-active cases: 7
large-simplex skips: 0
K candidates enumerated: 140
classification counts:
  fails_zero_return_equalities: 129
  plateau_realizable_primitive_mixed: 11
counterexamples: 0
```

Sample `--samples 10000 --seed 2026071011` outputs:

```text
working_data/plateau_realizable_k_polytope_split_sample10000_20260710.csv
working_data/plateau_realizable_k_polytope_split_sample10000_20260710.md
working_data/plateau_realizable_k_polytope_split_sample10000_20260710.stdout.log
working_data/plateau_realizable_k_polytope_split_sample10000_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 4888
terminal-full all-active cases: 5
large-simplex skips: 2
K candidates enumerated: 139
classification counts:
  fails_zero_return_equalities: 135
  plateau_realizable_primitive_mixed: 4
counterexamples: 0
```

Model check: for the $(8,8)$ witness, the false smaller primitive
positive-multiplier lift $K=[0,0,0,0]$ fails the zero-return equalities before
any re-audit geometry question.  The observed legal point
$K=[0,1,0,0]$ passes zero-return equalities, both barriers, and unchanged
geometry, with $G(\theta)=0.87974394147233426$.

Interpretation: in the finite enumerated terminal-full all-active data, the
plateau filter is not mainly a barrier or re-audit filter.  It is already
enforced by the zero-return equalities.  This points to a cleaner
linear-algebra route: analyze the equality subsystem of
$\mathcal K_{\mathrm{plateau}}$ before adding barrier inequalities.

Caveat: as in Entry 1, the sample leaves two large $K$-simplices unenumerated
under the current cap.

## Entry 3: Return-Equality Subsystem Target

The first-failure split suggests a stronger simplification for terminal-full
all-active cases:

```math
\text{false }K\text{-lifts are killed by zero-return equalities alone}.
```

In the finite enumerated data from Entry 2, every rejected candidate failed
`fails_zero_return_equalities`; no enumerated candidate was first rejected by
lower barriers, upper barriers, or changed re-audit geometry.

Thus the active object should be refined from the full plateau polytope to the
return-equality subsystem first:

```math
\mathcal K_{\mathrm{return}}
=
\{K:S_{q+a_j}=S_q,\ S_{r+a_j}=S_r
\text{ for all zero returns }a_j\}.
```

The terminal-full theorem target becomes:

```math
K\in\mathcal K_{\mathrm{return}},
\quad
g(K)\text{ primitive mixed}
\Longrightarrow
G_K(\theta_K)>0,
```

with barrier inequalities kept as a later safety filter.

For fixed cohomology skeleton and orbit decomposition, write

```math
g_i=g_i^{(0)}+K_{\rho(i)},
\qquad
z=z_0+N\sum_\rho K_\rho,
\qquad
N=u/m.
```

For each zero return $a$, the equality $S_{q+a}=S_q$ gives

```math
\sum_\rho
\left(
N_\rho(q,q+a)-\frac{a}{m}
\right)K_\rho
=
-
\left(S^{(0)}_{q+a}-S^{(0)}_q\right).
```

Similarly, $S_{r+a}=S_r$ gives

```math
\sum_\rho
\left(
N_\rho(r,r+a)-\frac{a}{m}
\right)K_\rho
=
-
\left(S^{(0)}_{r+a}-S^{(0)}_r\right).
```

Here $N_\rho(x,x+a)$ counts how many indices in the cyclic interval
$[x,x+a)$ lie in the $\tau$-orbit $\rho$.  The coefficients measure orbit
over-sampling or under-sampling relative to uniform orbit density.

Next probe target: dump the equality matrices for terminal-full all-active
cases, including rank, observed $K$, normalized integer equality solutions,
and whether the normalized equality solution is singleton.

## Entry 4: Return-Equality Matrix Probe

Implemented `tools/probe_return_equality_matrix.py`.

For each terminal-full all-active case, the probe builds the rational linear
system for

```math
S_{q+a_j}=S_q,
\qquad
S_{r+a_j}=S_r
```

in the orbit constants $K_\rho$.  Rows have coefficients

```math
N_\rho(x,x+a)-\frac{a}{m},
```

with right-hand side

```math
-
\left(S^{(0)}_{x+a}-S^{(0)}_x\right).
```

The probe records the matrix, right-hand side, rank, augmented rank, observed
$K$, and normalized integer solutions up to the observed $K$-sum when the
finite simplex is below the enumeration cap.

Run scripts:

```text
working_data/run_return_equality_matrix_exhaustive18.zsh
working_data/run_return_equality_matrix_sample10000.zsh
```

Detached launches:

```text
screen -dmS return_eq_exhaustive18 /bin/zsh working_data/run_return_equality_matrix_exhaustive18.zsh
screen -dmS return_eq_sample10000 /bin/zsh working_data/run_return_equality_matrix_sample10000.zsh
```

Exhaustive `--max-uz 18` outputs:

```text
working_data/return_equality_matrix_exhaustive18_20260710.csv
working_data/return_equality_matrix_exhaustive18_20260710.md
working_data/return_equality_matrix_exhaustive18_20260710.stdout.log
working_data/return_equality_matrix_exhaustive18_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 629
terminal-full all-active matrices: 7
observed K equality failures: 0
enumeration skips: 0
rank histogram: {1: 3, 2: 2, 3: 2}
augmented rank histogram: {1: 3, 2: 2, 3: 2}
normalized singleton solution sets up to observed sum: 7
observed K is minimum-sum solution: 4
```

Each exhaustive matrix has rank $m-1$:

```text
(4,4):   m=2, rank=1
(4,8):   m=2, rank=1
(6,6):   m=3, rank=2
(4,12):  m=2, rank=1
(8,8):   m=4, rank=3
(8,8):   m=4, rank=3
(6,12):  m=3, rank=2
```

Sample `--samples 10000 --seed 2026071011` outputs:

```text
working_data/return_equality_matrix_sample10000_20260710.csv
working_data/return_equality_matrix_sample10000_20260710.md
working_data/return_equality_matrix_sample10000_20260710.stdout.log
working_data/return_equality_matrix_sample10000_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 4888
terminal-full all-active matrices: 5
observed K equality failures: 0
enumeration skips: 2
rank histogram: {1: 2, 4: 1, 11: 1, 47: 1}
augmented rank histogram: {1: 2, 4: 1, 11: 1, 47: 1}
normalized singleton solution sets up to observed sum: 3
observed K is minimum-sum solution: 2
```

The sample matrices also have rank $m-1$:

```text
(24,24):   m=12, rank=11
(4,4):     m=2,  rank=1
(96,192):  m=48, rank=47
(4,8):     m=2,  rank=1
(10,10):   m=5,  rank=4
```

Interpretation: the return-equality subsystem is stronger than expected.  In
all terminal-full all-active matrices tested, the observed $K$ satisfies the
system and the rational rank is $m-1$.  Since the all-ones vector is always in
the kernel, rank $m-1$ means the equality solution space is exactly one affine
line modulo common translation.  Equivalently, the normalized $K$ pattern is
uniquely determined by zero-return equalities alone.

For the enumerated finite cases, this uniqueness is witnessed directly by a
single normalized integer solution.  The two skipped sample cases were skipped
only for finite simplex enumeration size; their ranks still show the same
normalized uniqueness over the rationals.

Current theorem-facing simplification:

```math
\text{terminal-full all-active}
\quad\Longrightarrow\quad
\mathcal K_{\mathrm{return}}
\text{ fixes }K\text{ up to }(1,\ldots,1).
```

The remaining branch should exploit this equality-rank structure before using
barrier inequalities.

## Entry 5: Centered Interval Matrix Reduction

A theory-agent review sharpened Entry 4: the return-equality matrix should be
reducible by elementary cyclic interval counting.

Let

```math
m=\gcd(u,\tau),
\qquad
N=\frac{u}{m}.
```

After translating indices so $q=0$, the $\tau$-orbits are the residue classes
modulo $m$:

```math
O_j=\{i\in\mathbb Z/u\mathbb Z:i\equiv j\pmod m\},
\qquad
0\le j<m.
```

For an interval $[x,x+a)$, write

```math
a=hm+s,
\qquad
0\le s<m.
```

Then orbit counts are explicit:

```math
N_j(x,x+a)
=
h+\mathbf 1_{\{j\in I_m(x,s)\}},
```

where

```math
I_m(x,s)=\{x,x+1,\ldots,x+s-1\}\pmod m.
```

Thus the return-equality coefficient is

```math
N_j(x,x+a)-\frac{a}{m}
=
\mathbf 1_{\{j\in I_m(x,s)\}}-\frac{s}{m}.
```

So every matrix row is a centered cyclic interval indicator depending only on
$x\bmod m$ and $a\bmod m$.

Because $r=q+\tau$ and $\tau\equiv0\pmod m$, the $q$- and $r$-return equations
for the same zero return have the same coefficient row.  They are compatible
because

```math
\Delta_a
=
P_q(a)-P_r(a)
=
\bigl(S_{q+a}-S_q\bigr)
-
\bigl(S_{r+a}-S_r\bigr),
```

so $\Delta_a=0$ makes the two centered return increments equal.

With $q=0$, define

```math
v_s
=
\mathbf 1_{\{0,\ldots,s-1\}}
-
\frac{s}{m}\mathbf 1,
\qquad
0\le s<m.
```

The rows are the $v_{a\bmod m}$.  Since

```math
v_s-v_{s-1}
=
e_{s-1}-\frac1m\mathbf 1,
```

the nonzero vectors $v_1,\ldots,v_{m-1}$ form a basis of
$\mathbf 1^\perp$.  Therefore the observed rank-$m-1$ phenomenon should be
equivalent to zero-return residue coverage:

```math
\{a\bmod m:\Delta_a=0\}
=
\mathbb Z/m\mathbb Z.
```

New theorem-facing target:

```math
\textbf{Terminal-Full Residue-Coverage Lemma.}
```

In a plateau-optimized terminal-full all-active case, with
$\tau=r-q$ and $m=\gcd(u,\tau)$, the zero-return set meets every residue class
modulo $m$.

This would imply the return-equality rank theorem and explain why normalized
$K$ is fixed up to common translation.  It also gives an explicit normalized
reconstruction route: after choosing one zero return with each residue
$s\bmod m$ and imposing $\sum_jK_j=0$, the equations become prefix sums

```math
K_0+\cdots+K_{s-1}=b_s
```

after translating $q$ to $0$, so consecutive differences recover the
coordinates of $K$.

Next probe: for terminal-full all-active cases, dump

```text
m
zero returns
zero-return residues modulo m
residue coverage?
rank predicted from distinct nonzero residues
observed rank
duplicate-residue RHS consistency
```

## Entry 6: Residue-Coverage Probe

Implemented `tools/probe_return_residue_coverage.py`.

The probe checks the prediction from Entry 5:

```math
\operatorname{rank}M
=
\#\{a\bmod m:\Delta_a=0,\ a\not\equiv0\pmod m\},
```

and that terminal-full all-active cases have full zero-return residue coverage
modulo $m$.

Run scripts:

```text
working_data/run_return_residue_coverage_exhaustive18.zsh
working_data/run_return_residue_coverage_sample10000.zsh
```

Detached launches:

```text
screen -dmS return_residue_exhaustive18 /bin/zsh working_data/run_return_residue_coverage_exhaustive18.zsh
screen -dmS return_residue_sample10000 /bin/zsh working_data/run_return_residue_coverage_sample10000.zsh
```

Exhaustive `--max-uz 18` outputs:

```text
working_data/return_residue_coverage_exhaustive18_20260710.csv
working_data/return_residue_coverage_exhaustive18_20260710.md
working_data/return_residue_coverage_exhaustive18_20260710.stdout.log
working_data/return_residue_coverage_exhaustive18_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 629
terminal-full all-active cases: 7
residue coverage failures: 0
rank prediction mismatches: 0
RHS consistency failures: 0
```

The exhaustive cases have residue sets:

```text
m=2: [0,1]
m=3: [0,1,2]
m=4: [0,1,2,3]
```

as appropriate for each case, including both $(8,8)$ witnesses.

Sample `--samples 10000 --seed 2026071011` outputs:

```text
working_data/return_residue_coverage_sample10000_20260710.csv
working_data/return_residue_coverage_sample10000_20260710.md
working_data/return_residue_coverage_sample10000_20260710.stdout.log
working_data/return_residue_coverage_sample10000_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 4888
terminal-full all-active cases: 5
residue coverage failures: 0
rank prediction mismatches: 0
RHS consistency failures: 0
```

The sample includes large cases with

```text
(u,z)=(24,24),  m=12, residues [0,...,11]
(u,z)=(96,192), m=48, residues [0,...,47]
```

and smaller cases with $m=2$ and $m=5$, all with full coverage.

Interpretation: the rank-$m-1$ matrix result is now explained by residue
coverage plus the centered interval row reduction.  The remaining
terminal-full all-active theorem target is therefore no longer a general
linear-rank statement.  It is the structural residue-coverage lemma:

```math
\{\Delta_a=0\}\bmod m=\mathbb Z/m\mathbb Z.
```

Once residue coverage is proved, rank $m-1$ and normalized $K$ uniqueness
follow formally.

## Entry 7: Layer-2 Cut-Compression Analogy

The residue-coverage target above appears to be the rho-local analogue of the
Layer-2 endpoint-root / reflected-cut mechanism, but it should not yet be
identified as the same theorem.

Layer 2 uses a centered walk to locate endpoint-root phases, compresses the
global fence check to those critical phases, and then closes by a reflected
cut / phase-separation argument.  The current rho branch has the same shape:
zero-return phases are the critical cuts, the centered interval matrix
compresses the $K$-freedom, and full residue coverage modulo $m=\gcd(u,\tau)$
forces the equality rank $m-1$.

Useful analogy:

```text
Layer 2 endpoint-root coverage / reflected cuts
    ~ rho zero-return residue coverage modulo m.
```

Important caveat: no existing Layer-2 note has been found that states the exact
rho conclusion $\operatorname{rank}M=m-1$ or its equivalent full residue
coverage condition.  Treat this as a proof-strategy bridge and vocabulary cue,
not as a proved import from Layer 2.
