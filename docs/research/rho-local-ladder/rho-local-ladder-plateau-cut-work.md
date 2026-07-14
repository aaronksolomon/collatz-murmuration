# Rho Local Ladder Plateau-Cut Work

This is the active ledger for the plateau-realizable rooted cut program.  It
starts from the coordinate bridge work and keeps the next phase focused on the
single current object:

```math
\text{plateau-realizable rooted cut system}.
```

The older bridge ledger remains historical context:
`docs/research/rho-local-ladder/rho-local-ladder-coordinate-bridge-work.md`.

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

## Entry 8: No-Full-Positive-Orbit Reformulation

The centered-interval reduction and residue probe isolate the remaining
terminal-full all-active debt as a structural coverage statement:

```math
\{\Delta_a=0\}\bmod m=\mathbb Z/m\mathbb Z,
\qquad
m=\gcd(u,\tau).
```

The next algebraic route is to analyze the zero-return set directly from the
terminal-full identity

```math
g_i-g_{i+\tau}=2c_{i-q}.
```

Since

```math
\Delta_a=P_q(a)-P_r(a),
```

one expects, after translating $q=0$ and checking the endpoint convention,

```math
\Delta_{a+1}-\Delta_a
=
g_a-g_{a+\tau}
=
2c_a.
```

With the file convention $C_t=\mathbf 1_{\Delta_t>0}$ and
$c_t=C_{t+1}-C_t$, this would identify the terminal-full all-active profile
with a binary corridor profile, equivalently $\Delta_a=2C_a$ up to the fixed
index normalization.  This identity should be verified before being used as a
lemma, because the conclusion is index-sensitive.

In this language, residue coverage is equivalent to an orbitwise statement.
For each residue class $s\in\mathbb Z/m\mathbb Z$, define the $\tau$-orbit
column

```math
\Gamma_s=\{s+k\tau:0\le k<u/m\}.
```

Then the target becomes:

```math
\Gamma_s\cap\{a:\Delta_a=0\}\ne\varnothing
\qquad
\text{for every }s.
```

Equivalently, the obstruction is a full positive $\tau$-orbit:

```math
\exists s\quad
\Gamma_s\subseteq\{a:\Delta_a>0\}.
```

New theorem-facing target:

**No Full Positive $\tau$-Orbit Lemma.** In a plateau-optimized
terminal-full all-active pair, no $\tau$-orbit of phase indices is contained
entirely in the positive corridor.

There are two plausible routes:

1. Use plateau optimization directly to show that a full positive
   $\tau$-orbit gives an improving zero-return shift.
2. Use the equality matrix contrapositive: a missing residue lowers the matrix
   rank, creates a nonconstant equality-preserving kernel direction in
   $\mathbf 1^\perp$, and should yield a legal $K$-perturbation contradicting
   plateau extremality or normalized uniqueness.

The next useful algebraic object is the explicit kernel vector for the equality
matrix when one residue class is missing.  Since the rows are centered prefix
vectors $v_s$, that kernel should be a simple step-function vector.

## Entry 9: Explicit Missing-Residue Kernel Direction

Let

```math
v_s
=
\mathbf 1_{\{0,\ldots,s-1\}}
-
\frac{s}{m}\mathbf 1,
\qquad
1\le s<m,
```

be the centered interval row associated with zero-return residue
$s\bmod m$.  If a nonzero residue $t$ is absent from the zero-return set,
define

```math
H^{(t)}=e_{t-1}-e_t.
```

Then

```math
\sum_j H^{(t)}_j=0
```

and

```math
v_s\cdot H^{(t)}
=
\sum_{j=0}^{s-1}H^{(t)}_j
=
\mathbf 1_{\{s=t\}}.
```

Hence $H^{(t)}$ is orthogonal to every represented return-equality row.  If
$R\subseteq\{1,\ldots,m-1\}$ is the set of missing nonzero residues, then

```math
\ker M
=
\operatorname{span}
\left(
\{\mathbf 1\}
\cup
\{e_{t-1}-e_t:t\in R\}
\right),
```

and therefore

```math
\operatorname{rank}M=m-1-|R|.
```

For the induced perturbation

```math
K\longmapsto K+\varepsilon H^{(t)},
```

the total gap sum is unchanged, so $z$ and $\theta$ are fixed.  Moreover,

```math
\delta g_i=H^{(t)}_{i\bmod m},
```

and, after translating $q=0$,

```math
\delta S_a
=
\varepsilon\sum_{i=0}^{a-1}H^{(t)}_{i\bmod m}
=
\varepsilon\mathbf 1_{\{a\equiv t\pmod m\}}.
```

Thus the missing-residue kernel direction moves exactly the centered-walk
phases in residue class $t$, leaving every other residue class unchanged.
Since $a$ and $a+\tau$ lie in the same residue class modulo $m$,

```math
\delta\Delta_a
=
\delta S_a-\delta S_{a+\tau}
=0.
```

Therefore this perturbation preserves the complete audited
$\Delta$-profile, not merely the return equalities.  In particular it
preserves $C$, $E$, $c$, $e$, terminal-full all-active geometry, $z$,
$\theta$, and $G(\theta)$.

Define the residue-column slacks

```math
L_t
=
\min_{a\equiv t\pmod m}(S_a-S_q),
\qquad
U_t
=
\min_{a\equiv t\pmod m}(S_r-S_a).
```

Then $K+\varepsilon H^{(t)}$ preserves the plateau barriers exactly for

```math
-L_t\le\varepsilon\le U_t.
```

Together with nonnegativity, the legal parameter interval is

```math
\max\{-K_{t-1},-L_t\}
\le
\varepsilon
\le
\min\{K_t,U_t\}.
```

Consequently, a missing zero-return residue gives a sharply localized
geometry-preserving deformation whenever this interval has nonzero width.
This does not by itself contradict plateau optimization: plateau optimization
selects $q,r$ for a fixed word, and the deformation changes the word while
preserving the audited geometry.  The remaining bridge is to identify an
additional extremal, canonical, primitive, or arithmetic condition that rules
out such a deformation, or to prove residue coverage directly by a corridor
argument.

## Entry 10: Orbitwise Defect Conservation and Residue Coverage

The missing rigidity is orbitwise conservation of the total $\Delta$-defect.
Translate indices so that $q=0$, write $r=\tau$, and define the plateau height

```math
H=S_r-S_q=S_\tau-S_0.
```

For

```math
P_x(a)=S_{x+a}-S_x,
\qquad
\Delta_a=P_q(a)-P_r(a),
```

the orientation gives

```math
\Delta_a
=
(S_a-S_0)-(S_{a+\tau}-S_\tau)
=
H+S_a-S_{a+\tau}.
```

Let

```math
m=\gcd(u,\tau),
\qquad
N=\frac{u}{m},
```

and let

```math
\Gamma_s=\{s+k\tau:0\le k<N\}
```

be a $\tau$-orbit.  Summing cyclically,

```math
\sum_{a\in\Gamma_s}\Delta_a
=
\sum_{k=0}^{N-1}
\left(
H+S_{s+k\tau}-S_{s+(k+1)\tau}
\right)
=
NH.
```

Thus every $\tau$-orbit has the same total defect.

In a terminal-full all-active case,

```math
\Delta_a\in\{0,2\}.
```

If

```math
p_s=\#\{a\in\Gamma_s:\Delta_a=2\},
```

then

```math
2p_s=NH,
\qquad
p_s=\frac{NH}{2},
```

so the number of positive phases is independent of $s$.  Therefore every
$\tau$-orbit contains the same number

```math
N-\frac{NH}{2}
```

of zero returns.  Since $\Delta_0=0$, the orbit $\Gamma_0$ is not fully
positive.  Hence $NH/2<N$, and the same holds for every orbit.  Consequently,

```math
\Gamma_s\cap\{a:\Delta_a=0\}\ne\varnothing
\qquad
\text{for every }s.
```

Equivalently,

```math
\{\Delta_a=0\}\bmod m=\mathbb Z/m\mathbb Z.
```

This proves the terminal-full residue-coverage lemma, conditional only on the
terminal-full binary defect condition $\Delta_a\in\{0,2\}$ and the orientation
$P_x(a)=S_{x+a}-S_x$ used above.  Combined with the centered interval matrix
reduction, it gives $\operatorname{rank}M=m-1$ and normalized uniqueness of the
orbit-constant vector $K$ up to common translation.

The proof does not require the experimentally observed strengthening $H=1$.
If $H=1$, then

```math
p_s=\frac N2,
```

so every $\tau$-orbit contains exactly $N/2$ positive phases and $N/2$ zero
returns.  This explains the observed secondary facts that $N$ is even and, in
the large $(u,z)=(96,192)$ sample case with $m=48$, $N=2$, each orbit column
has exactly one zero phase and one positive phase.

The optional next strengthening is to prove $H=1$ algebraically.  Since

```math
H
=
S_r-S_q
=
\sum_{i=q}^{r-1}g_i-\frac{\tau z}{u},
```

one plausible route is to show $H\in\mathbb Z$ in the terminal-full family; the
orbit argument already gives $0<H<2$, which would force $H=1$.

Verification probe added:

```text
tools/probe_orbit_defect_conservation.py
```

Detached run scripts:

```text
working_data/run_orbit_defect_conservation_exhaustive18.zsh
working_data/run_orbit_defect_conservation_sample10000.zsh
working_data/run_orbit_defect_conservation_sample10000_hfields.zsh
```

Detached launch commands:

```text
screen -dmS orbit_defect_exhaustive18 /bin/zsh working_data/run_orbit_defect_conservation_exhaustive18.zsh
screen -dmS orbit_defect_sample10000 /bin/zsh working_data/run_orbit_defect_conservation_sample10000.zsh
```

Exhaustive `--max-uz 18` outputs:

```text
working_data/orbit_defect_conservation_exhaustive18_20260710.csv
working_data/orbit_defect_conservation_exhaustive18_20260710.md
working_data/orbit_defect_conservation_exhaustive18_20260710.stdout.log
working_data/orbit_defect_conservation_exhaustive18_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 629
terminal-full all-active cases: 7
orbit rows: 20
failures: 0
H values: ['1']
all H == 1: True
all N even: True
```

An updated exhaustive arithmetic-field rerun also recorded:

```text
working_data/orbit_defect_conservation_exhaustive18_hfields_20260710.csv
working_data/orbit_defect_conservation_exhaustive18_hfields_20260710.md
```

with:

```text
H denominators: [1]
all tau*z/u integer: True
```

The matching updated sample rerun recorded:

```text
working_data/orbit_defect_conservation_sample10000_hfields_20260710.csv
working_data/orbit_defect_conservation_sample10000_hfields_20260710.md
working_data/orbit_defect_conservation_sample10000_hfields_20260710.stdout.log
working_data/orbit_defect_conservation_sample10000_hfields_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 4888
terminal-full all-active cases: 5
orbit rows: 69
failures: 0
H values: ['1']
H denominators: [1]
all H == 1: True
all tau*z/u integer: True
all N even: True
```

## Entry 11: Arithmetic Source of the $H=1$ Strengthening

Entry 10 closes residue coverage without proving $H=1$.  A follow-up analysis
shows that plateau geometry alone gives only

```math
1\le H<2.
```

Indeed, on the distinguished $\tau$-orbit

```math
y_k=S_{q+k\tau}-S_q,
\qquad
0\le k<N,
```

with $y_0=0$, $y_1=H$, and $0\le y_k\le H$, the terminal-full condition gives
increments

```math
y_{k+1}-y_k
\in
\{H,\ H-2\}.
```

Since $y_1=H$ is on the upper plateau, the next step cannot be $+H$, so
$y_2=2H-2\ge0$ and $H\ge1$.  Together with the mixed-orbit bound this gives
$1\le H<2$, but does not force $H=1$.

The arithmetic reduction is sharper.  Write

```math
\tau=md,
\qquad
u=mN,
\qquad
\gcd(d,N)=1.
```

Then

```math
H
=
\sum_{i=q}^{r-1}g_i-\frac{\tau z}{u}
=
A-\frac{dz}{N},
\qquad
A\in\mathbb Z.
```

Thus

```math
H\in\mathbb Z
\Longleftrightarrow
N\mid z.
```

Since Entry 10 gives $1\le H<2$, the divisibility statement $N\mid z$ would
force $H=1$ and therefore the half-zero / half-positive orbit balance

```math
\#\{a\in\Gamma_s:\Delta_a=0\}
=
\#\{a\in\Gamma_s:\Delta_a=2\}
=
\frac N2.
```

The updated modular probe records $z\bmod N$, each orbit's $g$-sum modulo
$N$, and weighted $c$-sums.  Runs:

```text
working_data/orbit_defect_conservation_exhaustive18_modc_20260710.csv
working_data/orbit_defect_conservation_exhaustive18_modc_20260710.md
working_data/run_orbit_defect_conservation_sample10000_modc.zsh
working_data/orbit_defect_conservation_sample10000_modc_20260710.csv
working_data/orbit_defect_conservation_sample10000_modc_20260710.md
working_data/orbit_defect_conservation_sample10000_modc_20260710.stdout.log
working_data/orbit_defect_conservation_sample10000_modc_20260710.stderr.log
```

Both panels found:

```text
z mod N values: [0]
all orbit g-sums 0 mod N: True
orbit g-sum mod N values: [0]
```

This suggests the divisibility is orbit-local:

```math
\sum_{k=0}^{N-1}g_{s+k\tau}\equiv0\pmod N
\qquad
\text{for every }\tau\text{-orbit }\Gamma_s.
```

That orbit-local divisibility is now the clean target for proving $H=1$.  The
weighted $c$-sum obstruction is still recorded, but in the observed panels it
does not need a cross-column cancellation argument: the stronger orbit-local
$g$-sum divisibility already implies $N\mid z$.

## Entry 12: Antipodal Reflection Probe

A stronger possible explanation for orbit-local divisibility is half-orbit
reflection symmetry.  When $N$ is even, test whether each $\tau$-orbit
satisfies:

```math
C_{a+(N/2)\tau}=1-C_a,
\qquad
c_{a+(N/2)\tau}=-c_a,
```

and

```math
g_a+g_{a+(N/2)\tau}=2\mu_s
```

with $\mu_s$ independent of the position $a$ in the orbit.  If this holds,
then each orbit has integral mean gap and hence

```math
\sum_{a\in\Gamma_s}g_a\equiv0\pmod N.
```

The probe `tools/probe_orbit_defect_conservation.py` now records:

```text
half_shift_C_pattern
C_half_complement
c_half_antisymmetric
g_antipodal_pair_sums
g_pair_sum_constant
orbit_mean
orbit_mean_integral
```

Runs:

```text
working_data/orbit_defect_conservation_exhaustive18_antipodal_20260710.csv
working_data/orbit_defect_conservation_exhaustive18_antipodal_20260710.md
working_data/run_orbit_defect_conservation_sample10000_antipodal.zsh
working_data/orbit_defect_conservation_sample10000_antipodal_20260710.csv
working_data/orbit_defect_conservation_sample10000_antipodal_20260710.md
working_data/orbit_defect_conservation_sample10000_antipodal_20260710.stdout.log
working_data/orbit_defect_conservation_sample10000_antipodal_20260710.stderr.log
```

Both panels found:

```text
all applicable C half-complement: True
all applicable c half-antisymmetric: True
all applicable g pair sums constant: True
all orbit means integral: True
```

Important caveat: every terminal-full all-active case observed in these panels
has $N=2$.  Thus the antipodal tests are consistent with the reflection law,
but they are not yet a nontrivial test of pair-sum constancy for $N>2$: each
orbit has only one antipodal pair.  Current status:

```text
orbit-local divisibility: strongly supported
antipodal reflection for N>2: plausible, not yet stress-tested
```

The next useful search is to find or rule out terminal-full all-active cases
with $N>2$.  If none exist, then $N=2$ may itself be the sharper structural
lemma behind the observed $H=1$ and half-half balance.

## Entry 13: Tau-Half Endpoint Separation Probe

The antipodal laws in Entry 12 may be consequences of the stronger structural
claim

```math
N=\frac{u}{\gcd(u,\tau)}=2,
\qquad
\tau=\frac u2.
```

For $N=2$, each $\tau$-orbit is the two-point set

```math
\Gamma_s=\{s,s+\tau\},
\qquad
2\tau\equiv0\pmod u.
```

Orbitwise defect conservation gives

```math
\Delta_s+\Delta_{s+\tau}=2H.
```

In terminal-full all-active geometry, $\Delta\in\{0,2\}$.  Since residue
coverage rules out $(2,2)$ and the mixed condition rules out $(0,0)$, every
orbit has $\{\Delta_s,\Delta_{s+\tau}\}=\{0,2\}$, hence $H=1$ and

```math
\Delta_{s+\tau}=2-\Delta_s,
\qquad
C_{s+\tau}=1-C_s.
```

The terminal-full word equation then gives the observed forcing
antisymmetry:

```math
g_i-g_{i+\tau}=2c_{i-q},
\qquad
g_{i+\tau}-g_i=2c_{i+\tau-q},
```

so

```math
c_{i+\tau-q}=-c_{i-q}.
```

Thus the cleaner theorem target is:

```math
\text{terminal-full all-active}
\Longrightarrow
\tau=\frac u2.
```

The probe now records `N_is_two` and `tau_is_u_half`.  A broad `max-u 500`
sample was started under

```text
screen -dmS orbit_defect_tauhalf_sample50000 /bin/zsh working_data/run_orbit_defect_conservation_sample50000_tauhalf.zsh
```

but was stopped early because terminal-full cases were too sparse in that
range.  The run did verify the heartbeat behavior of the probe after the
streaming fix, but produced no terminal-full hits before stopping.

The denser follow-up panel:

```text
screen -dmS orbit_defect_tauhalf_sample20000 /bin/zsh working_data/run_orbit_defect_conservation_sample20000_tauhalf.zsh
```

with outputs

```text
working_data/orbit_defect_conservation_sample20000_tauhalf_20260710.csv
working_data/orbit_defect_conservation_sample20000_tauhalf_20260710.md
working_data/orbit_defect_conservation_sample20000_tauhalf_20260710.stdout.log
working_data/orbit_defect_conservation_sample20000_tauhalf_20260710.stderr.log
```

found:

```text
accepted mixed records scanned: 9554
terminal-full all-active cases: 9
orbit rows: 77
failures: 0
all N == 2: True
all tau == u/2: True
```

The panel includes a larger terminal-full case

```text
(u,z)=(92,92), tau=46, m=46, N=2.
```

Current status:

```text
terminal-full all-active => tau = u/2
```

is now the cleanest next lemma.  If proved, it subsumes the observed
$H=1$, half-zero / half-positive balance, antipodal $C$ complement,
$c$-antisymmetry, and orbit-local gap divisibility in the terminal-full branch.

## Entry 14: Abstract Long-Orbit Obstruction Probe

A theory-agent update proposed the following split for hypothetical
$N>2$ terminal-full configurations.  On the distinguished $\tau$-orbit, the
walk

```math
y_k=S_{q+k\tau}-S_q
```

has increments

```math
y_{k+1}-y_k\in\{H,\ H-2\}.
```

If there is no intermediate endpoint contact, the only possible long-orbit
normal form has

```math
H=2-\frac2N,
```

and hence each $\tau$-orbit has exactly one zero return and $N-1$ positive
phases.  The remaining contradiction should then be that such a one-zero
transversal cannot survive primitive plateau re-audit.

To test where the obstruction first appears, added:

```text
tools/probe_terminal_full_long_orbit_abstract.py
```

The probe enumerates abstract $N>2$ binary profiles with one zero per
$\tau$-orbit, forms $C=\mathbf 1_{\Delta>0}$ and $c=C_{i+1}-C_i$, solves

```math
g_i-g_{i+\tau}=2c_i
```

orbitwise when possible, chooses the minimal nonnegative orbit-normalized
$g$, and then re-audits the resulting necklace using the usual
plateau-optimized pipeline.

Smoke run:

```text
uv run python tools/probe_terminal_full_long_orbit_abstract.py \
  --max-u 10 \
  --output-csv working_data/terminal_full_long_orbit_abstract_smoke_20260710.csv \
  --output-md working_data/terminal_full_long_orbit_abstract_smoke_20260710.md \
  --progress-interval 20
```

Result:

```text
abstract profiles scanned: 74
survivors as audited terminal-full: 0
failure histogram:
  nonpositive_multiplier: 24
  imprimitive: 6
  audit_rejected: 44
```

Detached panel:

```text
screen -dmS terminal_full_long_orbit_u18 /bin/zsh working_data/run_terminal_full_long_orbit_abstract_u18.zsh
```

Outputs:

```text
working_data/terminal_full_long_orbit_abstract_u18_20260710.csv
working_data/terminal_full_long_orbit_abstract_u18_20260710.md
working_data/terminal_full_long_orbit_abstract_u18_20260710.stdout.log
working_data/terminal_full_long_orbit_abstract_u18_20260710.stderr.log
```

Result:

```text
abstract profiles scanned: 1318
survivors as audited terminal-full: 0
failure histogram:
  nonpositive_multiplier: 482
  imprimitive: 50
  audit_rejected: 772
  not_terminal_full_after_audit: 14
```

The 14 nearest misses all have $N=3$ before re-audit.  They pass enough
abstract structure to build a nonnegative primitive candidate, but the
plateau-optimized audit changes the effective extremal geometry and they are
not terminal-full all-active.  This suggests the long-orbit obstruction is not
raw integrality of the cohomology equation; it is the incompatibility between
the one-zero-per-orbit transversal and plateau-optimized terminal-full
geometry.

## Entry 15: Adjacent-Ladder Complement Test

A follow-up algebraic observation sharpens Entry 14.  For a terminal-full
pair with $r=q+\tau$, height $H$, and hypothetical $N>2$, define the adjacent
reversed pair

```math
q'=q+2\tau,
\qquad
r'=q+\tau.
```

Then

```math
S_{r'}-S_{q'}=2-H
```

and the defect profile satisfies the exact complement identity

```math
\Delta^{(q',r')}_a
=
2-\Delta^{(q,r)}_{a+\tau}.
```

Thus the adjacent pair has the same terminal-full binary defect type
algebraically, with zeros and positive defects exchanged.  For $N>2$,
$1<H<2$, so the adjacent height $2-H$ is positive and strictly smaller than
$H$.  If this adjacent pair were also a legal lower/upper plateau pair, it
would contradict any optimization that excludes a shorter positive
terminal-full rung.

The abstract long-orbit probe now records:

```text
original_H
adjacent_q
adjacent_r
adjacent_H
adjacent_H_matches_2_minus_H
adjacent_complement_identity
adjacent_terminal_binary
adjacent_q_is_global_min
adjacent_r_is_global_max
adjacent_height_positive
```

Detached run:

```text
screen -dmS terminal_full_adjacent_u18 /bin/zsh working_data/run_terminal_full_long_orbit_abstract_adjacent_u18.zsh
```

Outputs:

```text
working_data/terminal_full_long_orbit_abstract_adjacent_u18_20260710.csv
working_data/terminal_full_long_orbit_abstract_adjacent_u18_20260710.md
working_data/terminal_full_long_orbit_abstract_adjacent_u18_20260710.stdout.log
working_data/terminal_full_long_orbit_abstract_adjacent_u18_20260710.stderr.log
```

Result over the same $u\le18$ abstract long-orbit panel:

```text
abstract profiles scanned: 1318
survivors as audited terminal-full: 0
adjacent complement identity failures: 0
adjacent terminal-binary rows: 1318
adjacent globally legal lower/upper rows: 0
```

More specifically:

```text
adjacent_q_is_global_min: False on all 1318 rows
adjacent_r_is_global_max: True on 452 rows, False on 866 rows
adjacent_height_positive: True on all 1318 rows
```

The 14 nearest $N=3$ misses have $H=4/3$ and adjacent height $2/3$ with the
complement identity intact, but $q+2\tau$ is not a global lower plateau
contact.  This makes the current obstruction very precise:

```text
long-orbit adjacent complement exists algebraically,
but its lower endpoint is not plateau-legal.
```

The next proof target should therefore be formulated as:

```math
N>2
\Longrightarrow
q+2\tau\text{ is an interior level, not a lower plateau contact,}
```

and then show this interior ladder is incompatible with the original pair
being plateau-optimized terminal-full all-active.

## Entry 16: Near-Miss Re-Audit Endpoint Migration

The follow-up request was to audit the 14 $N=3$ nearest misses from Entry 15:
where does plateau optimization move the endpoints once the adjacent rung
$q+2\tau$ is only an interior level?

The abstract long-orbit probe now records:

```text
global_min_locations
global_max_locations
audit_q
audit_r
audit_q_original
audit_r_original
audit_H
audit_delta_profile
audit_q_on_original_tau_ladder
audit_r_on_original_tau_ladder
adjacent_q_distance_to_nearest_min
```

After correcting for canonical rotation, the detached adjacent panel gives for
the 14 nearest misses:

```text
audit_tau: {6: 9, 9: 5}
audit_N: {5: 10, 2: 4}
audit_H: {2: 14}
audit_q_on_original_tau_ladder: {False: 11, True: 3}
audit_r_on_original_tau_ladder: {False: 11, True: 3}
```

The adjacent-rung facts remain unchanged over all 1318 abstract rows:

```text
adjacent_complement_identity failures: 0
adjacent_terminal_binary rows: 1318
adjacent globally legal lower/upper rows: 0
adjacent_q_is_global_min: False on all 1318 rows
```

Interpretation: the algebraic shorter rung exists and has terminal-binary
defects, but plateau re-audit does not promote that interior rung to the
optimized pair.  In the nearest misses, optimization jumps to a different
global lower/upper pair of height $2$, and usually leaves the original
$\tau$-ladder entirely.  This supports the refined obstruction:

```text
N>2 creates a proper interior terminal-full subrung,
but global plateau optimization migrates to a different endpoint system.
```

Correction to the interpretation: an optimized global corridor can contain
proper interior subrungs, so the mere fact that $q+2\tau$ is interior is not a
contradiction.  The stronger signal is that, in the nearest misses, the
proposed height-$H$ corridor is not the true global plateau corridor at all.
The right obstruction is global overshoot/interlacing of orbit ladders, not the
existence of an interior complementary rung by itself.

## Entry 17: Long-Orbit Overshoot and Zero-Transversal Audit

For hypothetical $N>2$, the local orbit algebra gives

```math
H=2-\frac2N,
\qquad
h=2-H=\frac2N,
```

and each $\tau$-orbit is an $N$-level ladder with one upward jump.  If every
orbit has exactly one zero return, define the zero-transversal phase

```math
\zeta_s\in\mathbb Z/N\mathbb Z
```

by

```math
\Delta_{s+\zeta_s\tau}=0.
```

The corrected proof target is a synchronization dichotomy:

```text
constant zero-transversal phase => periodic / imprimitive structure
nonconstant zero-transversal phase => global overshoot beyond the proposed corridor
```

The abstract long-orbit probe now records, relative to the proposed corridor
$[S_q,S_r]$:

```text
elementary_h
global_min_relative
global_max_relative
global_range
lower_overshoot
upper_overshoot
total_overshoot
expected_overshoot_h
range_equals_two
total_overshoot_equals_h
first_below_phase
first_above_phase
first_below_residue
first_below_tau_coord
first_above_residue
first_above_tau_coord
zeta_by_residue
zeta_change_count
zeta_is_constant
```

Detached run:

```text
screen -dmS terminal_full_overshoot_u18 /bin/zsh working_data/run_terminal_full_long_orbit_abstract_overshoot_u18.zsh
```

Outputs:

```text
working_data/terminal_full_long_orbit_abstract_overshoot_u18_20260710.csv
working_data/terminal_full_long_orbit_abstract_overshoot_u18_20260710.md
working_data/terminal_full_long_orbit_abstract_overshoot_u18_20260710.stdout.log
working_data/terminal_full_long_orbit_abstract_overshoot_u18_20260710.stderr.log
```

For the 14 $N=3$ nearest misses:

```text
original_H: {4/3: 14}
elementary_h: {2/3: 14}
global_range: {2: 14}
total_overshoot: {2/3: 14}
range_equals_two: {True: 14}
total_overshoot_equals_h: {True: 14}
zeta_is_constant: {False: 14}
```

The extra rung appears on either side of the proposed corridor:

```text
lower_overshoot: {2/3: 7, 0: 7}
upper_overshoot: {0: 7, 2/3: 7}
```

Interpretation: the $N=3$ one-zero-per-orbit constructions do not fail because
the interior complementary rung is illegal as a local algebraic object.  They
fail because the full interlacing of $\tau$-orbit ladders has range $2$, while
the proposed terminal-full corridor has height $4/3$.  The nonconstant
zero-transversal phase $\zeta_s$ appears to force exactly one elementary-rung
overshoot.

The sharpened target is therefore:

```math
N>2
\Longrightarrow
\left[
\zeta\text{ constant and the configuration is imprimitive}
\right]
\quad\text{or}\quad
\left[
\operatorname{range}(S)\ge2>H
\right].
```

This would prove that no primitive plateau-optimized terminal-full all-active
pair can have $N>2$, hence would force $\tau=u/2$ in the terminal-full branch.

## Entry 18: Neighboring-Zeta Mismatch Four-Phase Audit

A follow-up theory note suggested that, when neighboring zero-transversal
phases differ, the four phases around the two upward jumps might directly
realize the full global separation $2$.  The abstract probe now records:

```text
first_zeta_mismatch_residue
first_zeta_mismatch_next_residue
first_zeta_mismatch_delta
mismatch_phases
mismatch_levels
mismatch_pair_differences
mismatch_max_abs_difference
mismatch_realizes_range_two
mismatch_realizing_pairs
```

Detached run:

```text
screen -dmS terminal_full_mismatch_u18 /bin/zsh working_data/run_terminal_full_long_orbit_abstract_mismatch_u18.zsh
```

Outputs:

```text
working_data/terminal_full_long_orbit_abstract_mismatch_u18_20260710.csv
working_data/terminal_full_long_orbit_abstract_mismatch_u18_20260710.md
working_data/terminal_full_long_orbit_abstract_mismatch_u18_20260710.stdout.log
working_data/terminal_full_long_orbit_abstract_mismatch_u18_20260710.stderr.log
```

For the 14 $N=3$ nearest misses:

```text
mismatch_realizes_range_two: {False: 14}
mismatch_max_abs_difference: {4/3: 14}
first_zeta_mismatch_delta: {1: 8, 2: 6}
```

Representative four-phase level patterns:

```text
[0, 4/3, 4/3, 2/3]
[0, 4/3, 2/3, 0]
[-2/3, 2/3, 2/3, 0]
[-2/3, 2/3, 0, -2/3]
```

Conclusion: the global overshoot/transversal picture from Entry 17 remains
supported, but the hoped-for one-step shortcut is false.  A single neighboring
zeta mismatch exposes a local spread of $H=4/3$, not the full range $2$.
The full overshoot is therefore a more global interlacing effect across the
zero-transversal pattern, not just the four phases surrounding the first
neighboring mismatch.

## Entry 19: Lifted Transversal Walk Target

The failure of the four-phase shortcut suggests that the overshoot is a
global circulation effect of the zero-transversal phase, not a local
two-column event.

For the one-zero-per-$\tau$-orbit normal form, define

```math
\zeta_s\in\mathbb Z/N\mathbb Z,
\qquad
\Delta_{s+\zeta_s\tau}=0.
```

Choose lifted representatives and define a cyclic increment sequence

```math
d_s=\widetilde\zeta_{s+1}-\widetilde\zeta_s,
```

with increments selected consistently modulo $N$.  Then form the cumulative
lifted walk

```math
D_s=\sum_{j<s}d_j.
```

The proposed mechanism is:

```text
zeta constant -> periodic/imprimitive
zeta nonconstant -> lifted transversal excursion -> global overshoot
```

The hoped-for relation is a formula or inequality of the form

```math
\operatorname{range}(S)
\ge
H+h\bigl(\max_s D_s-\min_s D_s\bigr),
\qquad
h=\frac2N,
```

or a clipped/modular variant.  In the $N=3$ nearest misses, the observed
signature should be

```math
\operatorname{range}(D)=1,
\qquad
\operatorname{range}(S)=H+h=2.
```

Next probe target: record `zeta_by_residue`, lifted increments `d_s`,
cumulative lift `D_s`, `range(D)`, global min/max phases, overshoot side, and
whether `range(S)=H+h*range(D)` or another simple affine relation holds.

Sample `--samples 10000 --seed 2026071011` outputs:

```text
working_data/orbit_defect_conservation_sample10000_20260710.csv
working_data/orbit_defect_conservation_sample10000_20260710.md
working_data/orbit_defect_conservation_sample10000_20260710.stdout.log
working_data/orbit_defect_conservation_sample10000_20260710.stderr.log
```

Summary:

```text
accepted mixed records scanned: 4888
terminal-full all-active cases: 5
orbit rows: 69
failures: 0
H values: ['1']
all H == 1: True
all N even: True
```

The sample includes the large case $(u,z)=(96,192)$ with $m=48$, $N=2$, and
zero failures across all 48 orbit columns.

## Entry 20: Lifted Transversal Probe

The lifted-transversal probe was added to the abstract long-orbit tool.  For
each one-zero-per-$\tau$-orbit profile it records `zeta_by_residue`, balanced
lift increments, cumulative lift values, the lifted range, and the comparison
between the actual global range and the proposed formula

```math
\operatorname{range}(S)=H+h\,\operatorname{range}(D).
```

Detached run:

```text
screen -dmS terminal_full_lift_u18 /bin/zsh working_data/run_terminal_full_long_orbit_abstract_lift_u18.zsh
```

Outputs:

```text
working_data/terminal_full_long_orbit_abstract_lift_u18_20260710.csv
working_data/terminal_full_long_orbit_abstract_lift_u18_20260710.md
working_data/terminal_full_long_orbit_abstract_lift_u18_20260710.stdout.log
working_data/terminal_full_long_orbit_abstract_lift_u18_20260710.stderr.log
```

For the 14 $N=3$ nearest misses:

```text
H: {4/3: 14}
h: {2/3: 14}
range(S): {2: 14}
range(D): {1: 9, 2: 5}
range(S) == H + h*range(D): {true: 9, false: 5}
(range(S)-H)/h: {1: 14}
lower overshoot: {2/3: 7, 0: 7}
upper overshoot: {0: 7, 2/3: 7}
```

Conclusion: the naive lifted-range formula is not invariant under the current
balanced lift convention.  It overcounts five of the nearest misses.  The
stable signal is instead that every nonconstant zero-transversal near miss
creates exactly one elementary extra rung:

```math
\frac{\operatorname{range}(S)-H}{h}=1.
```

Thus the live target should be stated as a clipped or first-excursion
principle:

```text
zeta constant -> periodic/imprimitive
zeta nonconstant -> at least one elementary global overshoot
```

rather than as the literal formula
$\operatorname{range}(S)=H+h\,\operatorname{range}(D)$.

## Entry 21: Phase-Change Baseline Displacement Target

Entry 20 shows that the cumulative lifted walk $D_s$ is not canonical enough:
under the balanced lift convention, essentially similar modular transversal
patterns can have $\operatorname{range}(D)=1$ or $2$.  The invariant signal is
weaker and more intrinsic:

```math
\operatorname{range}(S)\ge H+h,
\qquad
h=\frac2N.
```

In the long-orbit normal form,

```math
H=2-\frac2N,
```

so this becomes

```math
\operatorname{range}(S)\ge2.
```

For the observed $N=3$ nearest misses, equality holds exactly.

The revised dichotomy is:

```text
zeta constant -> periodic/imprimitive
zeta nonconstant -> at least one elementary global overshoot
```

Thus the magnitude and sign pattern of lifted increments may be irrelevant.
Only the modular transition set

```math
J=\{s:\zeta_{s+1}\ne\zeta_s\}
```

may matter.  The target lemma should be stated as:

**Phase-Change Overshoot Lemma.** Suppose $N>2$ and every $\tau$-orbit has
exactly one zero return.  If $\zeta_{s+1}\ne\zeta_s$ for some residue $s$,
then

```math
\operatorname{range}(S)\ge H+h=2.
```

Entry 18 did not see the full height $2$ from a single neighboring mismatch
because it checked only the four phases directly around the two upward jumps.
Those phases remain inside one height-$H$ local ladder.  The extra elementary
rung appears after integrating the mismatch through the ordinary step
recurrence

```math
S_{a+1}-S_a=g_a-\frac zu.
```

The more canonical object is the column baseline.  For each residue column,
write

```math
S_{s+k\tau}=B_s+hL(k-\zeta_s),
```

where $B_s$ is the column floor and $L$ is the common local ladder profile.
For neighboring columns,

```math
B_{s+1}-B_s
=
g_{s+k\tau}-\frac zu
-
h\left(L(k-\zeta_{s+1})-L(k-\zeta_s)\right).
```

The left side is independent of $k$.  Therefore a phase change in $\zeta$
must be compensated by the integrality of $g$ and the fixed row mean $z/u$.
This suggests a baseline quantization lemma:

1. If $\zeta_{s+1}=\zeta_s$, then $B_{s+1}-B_s$ lies in one fixed congruence
   class.
2. If $\zeta_{s+1}\ne\zeta_s$, then the baseline changes by at least one
   elementary unit $h$.
3. Cyclic closure forces some two columns to differ in baseline by at least
   $h$.

Since each column already spans height $H$, this would imply

```math
\operatorname{range}(S)=H+\operatorname{range}(B)\ge H+h=2.
```

The constant-$\zeta$ branch should be handled separately.  If
$\zeta_s=\zeta$ for all $s$, then $\Delta$, $C$, and $c$ have period $m$.
Combining the word equation

```math
g_i-g_{i+\tau}=2c_{i-q}
```

with the earlier normalized $K$-uniqueness / return-equality matrix work may
force the orbit constants to be periodic as well, making $g$ imprimitive.

Next probe target: replace lifted-range diagnostics with canonical baseline
diagnostics.  For each column record:

```text
B_s = min_k S_{s+k tau}
B_{s+1} - B_s
(B_{s+1} - B_s) / h
zeta_s
zeta_{s+1}
zeta changes?
range(B)
range(B) / h
global range - H
```

The hoped-for invariant is:

```math
\zeta\text{ nonconstant}
\Longrightarrow
\operatorname{range}(B)\ge h.
```

This is the canonical version of the one-rung overshoot seen in Entry 20.

## Entry 22: Baseline Quantization Probe

A follow-up theory note suggested that the next exact local law should be a
neighboring-column baseline quantization.  In the one-zero-per-orbit model,
write

```math
S_{s+k\tau}=B_s+hL(k-\zeta_s),
\qquad
h=\frac2N,
```

with $B_s=\min_k S_{s+k\tau}$.  Then

```math
g_{s+k\tau}-\frac zu
=
B_{s+1}-B_s
+
h\left(L(k-\zeta_{s+1})-L(k-\zeta_s)\right).
```

The expected arithmetic bridge was a scaled congruence of the form

```math
b_{s+1}-b_s
\equiv
2(\zeta_{s+1}-\zeta_s)-z
\pmod N,
\qquad
b_s=NB_s.
```

The abstract long-orbit tool now records the canonical baseline diagnostics:

```text
column_baselines
column_baseline_range
column_baseline_range_over_h
column_baseline_deltas
column_baseline_deltas_over_h
column_baseline_delta_plus_z_over_u
column_baseline_delta_plus_z_over_u_over_h
column_zeta_deltas_mod_N
scaled_baselines
scaled_baseline_deltas
scaled_baseline_congruence_residuals
scaled_baseline_congruence_holds
column_transition_records
global_range_minus_H
global_range_minus_H_over_h
```

Detached run:

```text
screen -dmS terminal_full_baseline_u18 /bin/zsh working_data/run_terminal_full_long_orbit_abstract_baseline_u18.zsh
```

Outputs:

```text
working_data/terminal_full_long_orbit_abstract_baseline_u18_20260710.csv
working_data/terminal_full_long_orbit_abstract_baseline_u18_20260710.md
working_data/terminal_full_long_orbit_abstract_baseline_u18_20260710.stdout.log
working_data/terminal_full_long_orbit_abstract_baseline_u18_20260710.stderr.log
```

For the 14 $N=3$ nearest misses:

```text
H: {4/3: 14}
h: {2/3: 14}
range(B)/h: {1: 14}
(range(S)-H)/h: {1: 14}
range(B) == range(S)-H: {true: 14}
scaled congruence as drafted: {false: 14}
```

Across all 1318 solvable abstract rows in the panel:

```text
range(B) == range(S)-H: true
(B_{s+1}-B_s+z/u)/h is an integer for every neighboring column transition
scaled congruence as drafted: false
```

Thus the canonical baseline decomposition is confirmed:

```math
\operatorname{range}(S)=H+\operatorname{range}(B)
```

in this model panel.  For the 14 nearest misses, the extra global rung is
exactly baseline range:

```math
\operatorname{range}(B)=h,
\qquad
\operatorname{range}(S)=H+h=2.
```

The initial congruence
$b_{s+1}-b_s\equiv2(\zeta_{s+1}-\zeta_s)-z\pmod N$ is not correct as written.
The stable local arithmetic signal is instead the integrality condition

```math
\frac{B_{s+1}-B_s+z/u}{h}\in\mathbb Z.
```

This should replace the guessed congruence as the next algebraic target.  The
remaining proof task is to derive this integrality from the unit-step
recurrence and then identify which integer values are compatible with
constant versus nonconstant $\zeta$.

## Entry 23: Canonical Integer Baseline Walk

Entry 22 found that the stable object is not the guessed scaled congruence but
the integer transition sequence

```math
n_s
:=
\frac{B_{s+1}-B_s+z/u}{h},
\qquad
h=\frac2N.
```

The baseline recurrence becomes

```math
B_{s+1}-B_s
=
h\left(n_s-\frac{z}{2m}\right),
```

because

```math
\frac{z/u}{h}
=
\frac{z/(mN)}{2/N}
=
\frac{z}{2m}.
```

Cyclic summation gives

```math
0
=
\sum_s(B_{s+1}-B_s)
=
h\left(\sum_s n_s-\frac z2\right),
```

so

```math
\sum_{s=0}^{m-1}n_s=\frac z2.
```

Thus the canonical baseline walk is the centered partial-sum walk

```math
\frac{B_s-B_0}{h}
=
\sum_{j<s}
\left(n_j-\frac{z}{2m}\right).
```

The abstract long-orbit probe now records:

```text
baseline_n_sequence
baseline_n_sum
baseline_n_sum_expected
baseline_n_sum_matches
baseline_n_mean
z_over_2m
z_divisible_by_2m
baseline_centered_steps
baseline_centered_partial_sums
baseline_n_constant
column_baseline_constant
zeta_nonconstant_and_n_constant
zeta_nonconstant_and_B_constant
```

Detached run:

```text
screen -dmS terminal_full_nseq_u18 /bin/zsh working_data/run_terminal_full_long_orbit_abstract_nseq_u18.zsh
```

Outputs:

```text
working_data/terminal_full_long_orbit_abstract_nseq_u18_20260710.csv
working_data/terminal_full_long_orbit_abstract_nseq_u18_20260710.md
working_data/terminal_full_long_orbit_abstract_nseq_u18_20260710.stdout.log
working_data/terminal_full_long_orbit_abstract_nseq_u18_20260710.stderr.log
```

For the 14 $N=3$ nearest misses:

```text
z/(2m): {1: 14}
z divisible by 2m: {true: 14}
sum(n_s)=z/2: {true: 14}
zeta constant: {false: 14}
n constant: {false: 14}
B constant: {false: 14}
zeta nonconstant and n constant: {false: 14}
zeta nonconstant and B constant: {false: 14}
range(B)/h: {1: 14}
(range(S)-H)/h: {1: 14}
```

Across all 1318 solvable abstract rows:

```text
sum(n_s)=z/2: {true: 1318}
z divisible by 2m: {false: 1035, true: 283}
```

The cross-table for
`(zeta constant, n constant, B constant)` is:

```text
(false, false, false): 1154
(true,  true,  true):    92
(true,  false, false):   44
(false, true,  true):    28
```

The 28 rows with nonconstant $\zeta$ but constant $n_s$ and constant $B_s$ are
all classified as imprimitive.  This supports the rigidity form:

```math
B\text{ constant}
\Longrightarrow
\zeta\text{ constant or }g\text{ imprimitive}.
```

For the primitive nearest-miss channel, the data supports the stronger chain:

```math
\zeta\text{ nonconstant}
\Longrightarrow
n_s\text{ nonconstant}
\Longrightarrow
B_s\text{ nonconstant}
\Longrightarrow
\operatorname{range}(B)\ge h.
```

When additionally $z/(2m)\in\mathbb Z$, the centered steps
$n_s-z/(2m)$ are integers, so any nonconstant baseline has
$\operatorname{range}(B)\ge h$ immediately.  This gives the clean current
target:

```text
primitive + nonconstant zeta -> nonconstant canonical integer baseline walk
```

with the constant-baseline exceptions reduced to imprimitive rows in the
abstract panel.

## Entry 24: Primitive-Root Descent Reframe

The current proof target should treat imprimitive words by descent to their
primitive root, not as configurations that must be repaired inside the current
row.

For a cyclic gap word $g$ at row $(u,z)$, define

```math
\operatorname{rep}(g)
=
\max\{k\ge1:g=v^k\text{ for some cyclic word }v\}.
```

If $k=\operatorname{rep}(g)>1$, then $g$ is imprimitive and its primitive root
$v$ has row data

```math
u(v)=\frac uk,
\qquad
z(v)=\frac zk.
```

Thus an imprimitive realization at $(u,z)$ is inherited from the lower
primitive-root row $(u/k,z/k)$.  The theorem-facing row class is therefore

```math
\mathcal W^{\mathrm{prim}}_{u,z}
=
\left\{
g:
|g|=u,\
\sum_i g_i=z,\
g\text{ primitive, mixed, and nonbalanced}
\right\}.
```

Imprimitive realizations are discharged by primitive-root descent.

The full local-ladder target remains:

```math
g\in\mathcal W^{\mathrm{prim}}_{u,z},
\qquad
(q,r)\text{ plateau-optimized},
\qquad
g\in\mathcal K_{\mathrm{plateau}}
\Longrightarrow
G_g(\theta_g)>0.
```

For the terminal-full all-active branch, the immediate structural target is:

```math
g\in\mathcal W^{\mathrm{prim}}_{u,z},
\quad
(q,r)\text{ terminal-full all-active}
\Longrightarrow
\tau=r-q=\frac u2.
```

Once this is proved, the observed terminal-full structure follows:

```math
N=\frac{u}{\gcd(u,\tau)}=2,
\qquad
H=S_r-S_q=1,
```

and

```math
\Delta_{a+\tau}=2-\Delta_a,
\qquad
C_{a+\tau}=1-C_a,
\qquad
c_{a+\tau}=-c_a.
```

The return-equality consequences are already closed:

```text
orbitwise defect conservation -> zero-return residue coverage
zero-return residue coverage -> rank M = m-1
rank M = m-1 -> K fixed up to common translation
```

Assume for contradiction that

```math
N=\frac{u}{m}>2,
\qquad
m=\gcd(u,\tau).
```

The long-orbit normal form gives

```math
H=2-\frac2N,
\qquad
h=\frac2N,
```

and each $\tau$-orbit is an $N$-level ladder with exactly one zero return.
For each residue column $s\bmod m$,

```math
S_{s+k\tau}
=
B_s+hL(k-\zeta_s),
```

where $B_s$ is the canonical floor, $\zeta_s$ is the unique zero-return phase,
and $L$ is the common sawtooth ladder profile.  The abstract panel supports
the exact decomposition

```math
\operatorname{range}(S)
=
H+\operatorname{range}(B).
```

Entry 23 gives the canonical baseline transitions

```math
n_s
=
\frac{B_{s+1}-B_s+z/u}{h}
\in\mathbb Z,
```

with

```math
B_{s+1}-B_s
=
h\left(n_s-\frac{z}{2m}\right),
\qquad
\sum_s n_s=\frac z2.
```

This is the current algebraic coordinate system for the global interlacing.

The desired $N>2$ contradiction now has two branches:

1. **Nonconstant baseline.**  If $B_s$ is nonconstant and the relevant
   baseline-step integrality gives $\operatorname{range}(B)\ge h$, then

   ```math
   \operatorname{range}(S)\ge H+h=2>H.
   ```

   Hence $q,r$ cannot be the global plateau endpoints.

2. **Constant baseline.**  If $B_s$ is constant, the only remaining variation
   is the phase pattern $\zeta_s$.  The abstract panel found that
   nonconstant $\zeta$ with constant $B$ occurs only in imprimitive rows; if
   $\zeta$ is constant, then $\Delta$, $C$, and $c$ already have a proper
   repeated structure.  The expected theorem-facing conclusion is:

   ```math
   B\text{ constant}
   \Longrightarrow
   g\text{ imprimitive}.
   ```

The terminal-full $N>2$ exclusion is now:

**Long-Orbit Primitive Dichotomy.**  Suppose a terminal-full all-active
realization has $N>2$.  Then either

```math
\operatorname{range}(B)\ge h,
```

so $\operatorname{range}(S)\ge2>H$, or $B$ is constant and $g$ is imprimitive.
For a primitive plateau-optimized word, both alternatives are impossible.
Therefore

```math
N=2,
\qquad
\tau=\frac u2,
\qquad
H=1.
```

The principal remaining lemma is:

```math
B\text{ constant in the long-orbit normal form}
\Longrightarrow
g\text{ imprimitive}.
```

A secondary arithmetic debt remains in the overshoot branch: isolate the
weakest primitive / plateau hypotheses under which

```math
B\text{ nonconstant}
\Longrightarrow
\operatorname{range}(B)\ge h.
```

The primitive-root formulation makes imprimitive configurations a completed
descent branch, leaving the live proof debt as:

```math
N>2
\Longrightarrow
\text{global overshoot or imprimitive descent}.
```

## Entry 25: Constant-Baseline Phase Probe

The next proposed attack on the constant-baseline branch was:

```math
B_s\equiv B
\Longrightarrow
g\text{ is imprimitive}.
```

With constant baseline,

```math
S_{s+k\tau}=B+hL(k-\zeta_s),
\qquad
h=\frac2N,
```

so

```math
g_{s+k\tau}-\frac zu
=
h\left(
L(k-\zeta_{s+1})-L(k-\zeta_s)
\right).
```

Writing

```math
d_s=\zeta_{s+1}-\zeta_s\pmod N,
```

the first guessed proof mechanism was that gap integrality would force

```math
2d_s\equiv\frac zm\pmod N
```

for every $s$.  For odd $N$, this would force all $d_s$ equal; for even $N$,
it would reduce $d_s$ to two half-turn classes.  A second hoped-for mechanism
was a direct affine phase symmetry

```math
\zeta_{s+a}=\zeta_s+b
\qquad
\text{for all }s,
```

which would induce an ordinary cyclic period of $g$.

The abstract long-orbit probe now records:

```text
phase_deltas_mod_N
two_phase_deltas_mod_N
z_over_m
z_divisible_by_m
constant_B_phase_congruence_holds
phase_delta_distinct_values
phase_delta_constant
phase_delta_values_differ_by_N_over_2
affine_phase_symmetry_exists
affine_phase_symmetry_a
affine_phase_symmetry_b
affine_phase_symmetry_period
primitive_root_length
```

Detached run:

```text
screen -dmS terminal_full_constB_u18 /bin/zsh working_data/run_terminal_full_long_orbit_abstract_constB_u18.zsh
```

Outputs:

```text
working_data/terminal_full_long_orbit_abstract_constB_u18_20260710.csv
working_data/terminal_full_long_orbit_abstract_constB_u18_20260710.md
working_data/terminal_full_long_orbit_abstract_constB_u18_20260710.stdout.log
working_data/terminal_full_long_orbit_abstract_constB_u18_20260710.stderr.log
```

For the 1318 solvable abstract rows:

```text
constant B rows: 120
constant B with nonconstant zeta: 28
constant B with nonconstant zeta and primitive candidate: 0
```

For all 120 constant-baseline rows:

```text
z divisible by m: {true: 120}
phase_delta_constant: {true: 92, false: 28}
candidate_primitive: {true: 92, false: 28}
failure_stage: {audit_rejected: 65, imprimitive: 28, nonpositive_multiplier: 27}
```

For the 28 rows with constant $B$ and nonconstant $\zeta$:

```text
failure_stage: {imprimitive: 28}
candidate_primitive: {false: 28}
```

Thus the desired branch behavior remains intact in the abstract panel:

```math
B\text{ constant and }\zeta\text{ nonconstant}
\Longrightarrow
g\text{ imprimitive}.
```

However, the proposed proof mechanism is false as written.  The direct
congruence failed on every constant-baseline row:

```text
constant_B_phase_congruence_holds: {false: 120}
```

and the tested affine symmetry of the recorded $\zeta$ sequence also failed:

```text
affine_phase_symmetry_exists: {false: 120}
```

Conclusion: constant baseline is still the correct imprimitive branch, but
the periodicity is not captured by the raw affine symmetry
$\zeta_{s+a}=\zeta_s+b$ or by the guessed congruence
$2d_s\equiv z/m\pmod N$ under the current indexing convention.  The next
constant-baseline proof should work directly with the induced gap word or with
the primitive-root period, rather than with raw $\zeta$ affine symmetry.

## Entry 26: Constant-Baseline Period Backsolve

The next probe backsolved the actual primitive period of the 28
constant-baseline / nonconstant-$\zeta$ rows from Entry 25 and compared it
with the induced column data.

Added:

```text
tools/probe_terminal_full_constB_period_backsolve.py
```

The probe reads the constant-baseline abstract panel and emits one row for each
constant-$B$, nonconstant-$\zeta$ case.  It records:

```text
u, m, N, tau, z
g
least ordinary period p
repetition index u/p
zeta_s
d_s = zeta_{s+1}-zeta_s mod N
column words G_s=(g_{s+k tau})_k
pair word (zeta_s,zeta_{s+1})
repeated-column periods
uniform shift-equivalent column periods
primitive-period coordinates
carry-corrected primitive-period column check
```

Detached run:

```text
screen -dmS terminal_full_constB_period_u18 /bin/zsh working_data/run_terminal_full_constB_period_backsolve_u18.zsh
```

Outputs:

```text
working_data/terminal_full_constB_period_backsolve_u18_20260710.csv
working_data/terminal_full_constB_period_backsolve_u18_20260710.md
working_data/terminal_full_constB_period_backsolve_u18_20260710.stdout.log
working_data/terminal_full_constB_period_backsolve_u18_20260710.stderr.log
```

Results over the 28 rows:

```text
failure_stage: {imprimitive: 28}
least_period: {3: 6, 5: 8, 4: 2, 7: 6, 9: 6}
repetition_index: {2: 18, 3: 6, 4: 2, 5: 2}
repeated_column_period_exists: {false: 28}
uniform shift_equiv_exists: {false: 28}
pair_word_period_exists: {false: 28}
primitive_period_column_check without carry: {false: 28}
primitive_period_skew_column_check with carry: {true: 28}
```

This identifies the actual periodicity mechanism.  It is not a repeated
column sequence, not a uniform product-coordinate shift

```text
(s,k) -> (s+a,k+b),
```

and not a proper period of the pair word
$(\zeta_s,\zeta_{s+1})$.  It is the ordinary primitive-root period expressed
in orbit coordinates, where the residue wrap creates a carry in the
$k$-coordinate.

Let $p$ be the least ordinary period of $g$.  Write

```math
a\equiv p\pmod m,
\qquad
p=a+mq,
\qquad
d=\frac{\tau}{m},
\qquad
u=mN.
```

Since $\gcd(d,N)=1$, adding $p$ to the ordinary index maps orbit coordinates
by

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

The probe verifies this skew/carry symmetry for all 28 constant-baseline
nonconstant-$\zeta$ rows.

Conclusion: the constant-baseline imprimitive branch should be proved by
showing that the induced gap-column array has a nontrivial skew/carry
translation symmetry corresponding to an ordinary period.  A direct affine
symmetry of raw $\zeta$ is too rigid; the correct object is the gap-column
array together with the carry created by ordinary cyclic translation across
residue columns.

## Entry 27: Carry-Corrected Phase Identity

Entry 26 identified the ordinary-period action in orbit coordinates.  The
follow-up probe tested the phase-level residual for that same backsolved
period.

For the least ordinary period $p$, write

```math
p=a+mq,
\qquad
0\le a<m,
\qquad
\tau=md,
\qquad
\gcd(d,N)=1.
```

Adding $p$ acts by

```math
(s,k)
\longmapsto
\left(
s+a\bmod m,\,
k+b_s\bmod N
\right),
```

with carry-dependent shift

```math
b_s
=
\left(q+\left\lfloor\frac{s+a}{m}\right\rfloor\right)d^{-1}
\pmod N.
```

The tested residual was

```math
\beta_s
=
\zeta_{s+a}-\zeta_s-b_s
\pmod N.
```

Detached run:

```text
screen -dmS terminal_full_constB_beta_u18 /bin/zsh working_data/run_terminal_full_constB_period_backsolve_beta_u18.zsh
```

Outputs:

```text
working_data/terminal_full_constB_period_backsolve_beta_u18_20260710.csv
working_data/terminal_full_constB_period_backsolve_beta_u18_20260710.md
working_data/terminal_full_constB_period_backsolve_beta_u18_20260710.stdout.log
working_data/terminal_full_constB_period_backsolve_beta_u18_20260710.stderr.log
```

Across all 28 constant-$B$, nonconstant-$\zeta$ rows:

```text
primitive_period_skew_column_check: {true: 28}
beta_s constant: {true: 28}
beta value: {0: 28}
```

Thus the actual primitive-root period satisfies the exact phase identity

```math
\zeta_{s+a}
\equiv
\zeta_s+b_s
\pmod N
```

for every residue column $s$.  This is the corrected affine-$\zeta$ mechanism:
the phase shift is not constant, but is exactly the carry-dependent shift
created by ordinary cyclic translation.

Consequently, preservation of the gap columns follows directly from the
constant-baseline formula

```math
g_{s,k}
=
\frac zu
+
h\left(
L(k-\zeta_{s+1})-L(k-\zeta_s)
\right),
```

because the ordinary period transports both $\zeta_s$ and $\zeta_{s+1}$ by the
same carry-corrected coordinate rule.

Remaining proof debt: derive the existence of a nonzero $p<u$ and the identity

```math
\zeta_{s+a}\equiv\zeta_s+b_s\pmod N
```

from constant baseline alone, rather than starting from the known primitive
period.  The data now shows the exact identity that the constant-baseline
proof should target.
