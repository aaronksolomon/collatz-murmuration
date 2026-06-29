# AB Green Floor-Loss Program

Date: 2026-06-13

Status: standalone review-facing program note.  This document states the
problem space, the observed AB floor-loss phenomenon, the current foundational
results, and the main open challenge: connecting the symbolic AB/Green
machinery to actual large-row integer supply.

Update: the current theorem-facing successor for the integer-contact step is
`step3-closure-cocycle-proof-sequence.md`.  It refines the integer-contact
challenge into a rooted comparison between the fixed-coordinate orbit
$X_j(w)$, the cylinder-residue orbit $R_j(w)$, and the normalized base-lift
closure error $K_j(w)$.

## Executive Summary

The Collatz cycle problem can be separated into three layers:

```text
parity word
  -> rational cyclic coordinate
  -> integer admissibility and positive orbit realization.
```

For a fixed cyclic parity word $w$ of length $n$ with $u$ odd steps, the
rational cyclic coordinate is controlled by a numerator vector $\rho_j(w)$ and
a row denominator

```math
D(n,u)=2^n-3^u.
```

The word closes as an integer cycle only if the cyclic quotient obstruction

```math
D(n,u)\mid \rho_j(w)
```

holds, together with parity correctness, positivity, and primitivity
conditions.  The repository's sparse matrix / Smith normal form work shows that
this is the complete integer-lattice obstruction for a fixed word.

The current program studies a different but adjacent phenomenon: among fixed
row symbolic words, the balanced mechanical AB word is the extremal word for
the candidate minimum

```math
M(w)=\min_j \log_2\frac{\rho_j(w)}{D(n,u)}.
```

There are two floor-loss signals in the repository:

1. **Integer-supply floor loss.**  In sampled and gridded large-row integer
   trajectory windows, the best observed AB-floor ratios fall with row length.
   This is the broad phenomenon motivating the program.
2. **Symbolic local floor loss.**  Near AB in fixed-row symbolic space, the
   best H2 competitors lose candidate-minimum scale by order $1/n$.  This is
   the first proof-facing local mechanism.

The first signal is broader and closer to positive integer dynamics.  The
second signal is cleaner and currently more theorem-ready.  The central
question is whether the clean AB/Green mechanism explains or can be made to
bound the broad integer-supply floor loss.

The current cycle-bound scenario calculation is recorded in
`supplied-floor-bound-scenarios.md`.  Its main conclusion is strong: an
integer-supplied AB-floor ceiling of the form $F_{\text{sup}}(n)\le C e^{-cn}$
with constants anywhere near the observed row trends would plausibly close the
large-row cycle regime after a finite front check.  Constant ceilings can push
the verified length bound only row-by-row; an exponential ceiling is the
qualitatively decisive target.

The intended proof machinery is no longer Hamming distance.  Hamming distance
is a debugging shell label.  The natural theorem coordinate is a geometry of
degree-zero signed defects of the AB word, measured through the cyclic Green
kernel of the AB affine recurrence.

The main unknown is the final contact step:

```text
symbolic AB/Green floor loss
  -> localization of dangerous high-floor words
  -> large-row integer-supplied near-returns cannot evade the loss.
```

This is the largest and least understood part of the program.

## Collatz Context

Use the accelerated parity formulation.  A cyclic parity word

```math
w=(w_0,\ldots,w_{n-1}),\qquad w_i\in\{0,1\},
```

records whether each accelerated step is odd.  Let

```math
u=\sum_i w_i.
```

For each fixed row $(n,u)$ and each cyclic word $w$, there is a rational cycle
coordinate.  In the repository's notation, the cyclic numerator vector
$\rho_j(w)$ satisfies the recurrence

```math
\rho_{j+1}(w)
=
\frac{(1+2w_j)\rho_j(w)+w_jD}{2},
\qquad
D=2^n-3^u.
```

The rational point exists for every word.  The integer problem is the much
stronger demand that this rational point land in the integer lattice and
represent a positive primitive cycle.

The sparse cyclic matrix formulation makes this precise.  For a fixed word,
the integer linear system has cokernel

```math
\mathbb Z^n/A_w\mathbb Z^n
\cong
\mathbb Z/|2^n-3^u|\mathbb Z.
```

Thus the fixed-word integer obstruction is one cyclic quotient condition:

```math
D\mid \rho_j(w).
```

This is important because it separates two questions:

1. What is the rational symbolic geometry of $\rho_j(w)$ over fixed-row words?
2. Which parts of that geometry are actually reached by integer-supplied
   positive trajectory windows or integer cycle candidates?

Recent residue-distribution work narrows the second question.  Although
$D\mid\rho$ is still the exact fixed-word lattice condition, it is no longer a
promising broad proof pathway by itself.  Exact modular DP, characteristic-
function probes, and calibrated residue-spectrum checks show that
$\rho(w)\bmod D$ behaves, across fixed-row word spaces, essentially like random
residue supply.  Divisibility is therefore best treated as the final arithmetic
filter, not as the mechanism selecting cycle-reachable words.

The AB Green floor-loss program is primarily about the first question, with the
third proof step trying to make contact with the second through integer-supply
dynamics rather than through broad $D\mid\rho$ residue hunting.

## The AB Word And The Floor

Near the Collatz-critical density, the row has many odd steps.  In the active
AB rows, the upper mechanical word is written using two blocks:

```text
A = 10,
B = 110.
```

If the block counts are $(a,b)$, then

```math
n=2a+3b,
\qquad
u=a+2b.
```

This AB word is a finite balanced / mechanical object.  It should be viewed as
a cyclic balanced word or necklace, not merely as a bit string.

The quantity of interest is

```math
M(w)=\min_j\log_2\frac{\rho_j(w)}{D}.
```

High $M(w)$ means the rational cyclic coordinates stay high relative to the
row denominator.  This is a symbolic proxy for a dangerous high-floor candidate
when trying to rule out large positive cycles.

Existing AB minimax work proves that the AB necklace is the fixed-row maximizer
of $M(w)$.  The current program asks for quantitative stability:

```text
How fast does M(w) drop when w leaves AB in the directions relevant to
high-floor symbolic or integer-supplied candidates?
```

The observed answer near AB is a row-scaled loss:

```math
M(A)-M(w)\asymp \frac{1}{n}.
```

## Key Experimental Result: Integer-Supply AB-Floor Loss

The broad sampled result is an observed decline in the best AB-floor ratio
among actual supplied integer trajectory windows as row length grows.

The current aggregated trend report `working_data/supply_floor_trend_current.md`
records:

| row | source | matched | top AB floor | q90 AB floor | Q bits | $m$ |
|---|---|---:|---:|---:|---:|---:|
| $(65,41)$ | grid | `1081` | `0.591` | `0.441` | `6.439` | `16` |
| $(149,94)$ | grid | `6011` | `0.400` | `0.239` | `6.730` | `33` |
| $(233,147)$ | grid | `213` | `0.188` | `0.174` | `7.095` | `53` |
| $(317,200)$ | tailored | `12` | `0.176` | `-` | `7.584` | `70` |
| $(400,251)$ | grid | `18` | `0.078` | `0.076` | `-1.813` | `98` |
| $(402,253)$ | grid | `1` | `0.053` | `0.053` | `-0.009` | `88` |

The same report gives a crude all-best-row fit:

```text
log(top) = -0.028 - 0.00725 n,
half-life about 95.6 rows.
```

Restricting to rows with positive or unknown return quality gives the less
steep provisional fit:

```text
log(top) = -0.214 - 0.00522 n,
half-life about 132.7 rows.
```

This is not proof-grade: the rows come from heterogeneous searches, some longer
rows are supply-limited, and return quality varies.  But it is a real
large-row empirical signal: supplied integer windows are not approaching the
symbolic AB floor as rows grow.

The cross-domain survey at row $(317,200)$ gives the strongest diagnostic
snapshot.  It compares AB, a random fixed-row sample, and actual supplied
terminals:

| source | count | floor q50/q90/top | weighted loss q50/q90/top | deficit area q50/q90/top | $\rho_{\min}$ bits q50/top | $m$ q50/top |
|---|---:|---|---|---|---|---|
| AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `0.000/0.000/0.000` | `322.6/322.6` | `117/117` |
| random | `1000` | `0.114/0.194/0.345` | `3.134/3.950/4.980` | `0.440/0.467/0.481` | `319.5/321.1` | `92/101` |
| supplied | `3` | `0.065/0.173/0.173` | `3.934/4.706/4.706` | `0.465/0.482/0.482` | `318.7/320.1` | `69/78` |

The interpretation recorded in `integer-supply-cross-domain-program.md` is:

```text
integer supply as outer filter
  -> near-critical row supply is sparse;
  -> supplied words have poor reciprocal-prefix mass placement;
  -> AB floor remains far below the symbolic frontier;
  -> reverse feasibility exists from good terminals;
  -> broader reverse beams do not raise the ceiling.
```

This broad integer result is the reason Step 3 matters.  A proof of Collatz
cycle exclusion cannot stop at symbolic fixed-row floor loss.  It must explain
why integer-supplied near-return windows either inherit enough AB/Green floor
loss, or fail to reach the symbolic high-floor frontier in the first place.

## Local Symbolic Result: H2 AB Floor Loss

The focused H2 scaling probe exhausts unique AB-local words obtained by one
balanced swap:

```math
w=A+e_q-e_p,
\qquad A_p=1,\quad A_q=0.
```

In the high-floor cohort `floor >= 0.9`, the best non-AB competitor has the
same move signature in the checked rows:

```text
H=2, dm=-1, d1=+1, d0=+1.
```

A small current calibration run gives:

| row $(n,u)$ | AB candidate | best H2 candidate | loss | loss $\times n$ |
|---|---:|---:|---:|---:|
| $(27,17)$ | `6.75505` | `6.71473` | `0.040323` | `1.08872` |
| $(32,20)$ | `4.61697` | `4.57738` | `0.0395944` | `1.26702` |
| $(80,50)$ | `4.61697` | `4.59876` | `0.0182083` | `1.45666` |

These are not the broad integer-supply result above.  They are the clean local
symbolic signal: the best high-floor H2 competitor loses at
approximately $1/n$ scale, with a consistent local move signature.

The accompanying template-cover audit for row $(32,20)$ classified `1344`
active H2 certificates, found `0` near-edge uncovered cases, and found the
first non-edge template at margin/edge `4/3` via the `1100` primitive
competitor.  The `100` edge template is the calibrated worst case.

## Recurrence And Green Kernel

The H2 result is not just numerical.  It has a clean recurrence mechanism.

For AB comparisons use the shifted coordinate

```math
P_j=\rho_j(A)+\frac D2.
```

Then along AB the recurrence has common forcing:

```math
P_{j+1}
=
\frac{1+2A_j}{2}P_j+\frac D4.
```

An H2 move removes one AB `1` at $p$ and inserts one `1` at $q$.  The response
of the numerator vector can be factored as a two-impulse response through a
cyclic Green kernel.  At an active comparison coordinate $s$, the useful form
is:

```math
\mathcal M(p,q,s)
=
K_{\text{tail}}2^n g_{p,q}
-
\left(\rho_s(A)-\rho_{\min}(A)\right).
```

Here:

- $g_{p,q}$ is the bridge coefficient produced by the two impulses;
- $K_{\text{tail}}$ is the transfer product from the bridge to the active
  minimum;
- $\rho_s(A)-\rho_{\min}(A)$ is AB-well slack that the perturbation is allowed
  to spend.

The proof-facing interpretation is:

```text
H2 floor loss = Green energy of a signed defect - AB-well slack.
```

The edge template is the zero-slack `100` certificate:

```math
E=K_{\text{edge}}2^n\frac9{16}.
```

The edge gives $1/n$-scale loss because $K_{\text{edge}}$ has a bounded
positive lower bound in a bounded-$\Lambda$ strip, while
$\rho_{\min}(A)=O(n2^n)$.

## H2 Foundational Result

The current concise H2 proof note establishes a large-row template envelope for
the exact Hamming-`2` residual shell.

The theorem shape is:

```math
M(A)-M(B)\ge\frac{c}{n}
```

for every exact H2 residual word $B$ covered by the template-cover normal form,
in a fixed positive-denominator density strip with

```math
\Lambda=n-u\log_2 3\le\Lambda_0.
```

The proof decomposes into four ingredients.

### 1. Active-Order Exclusion

If the active minimizer lies on the open bridge from insertion to removal, the
shifted recurrence forces

```math
\rho_s(B)>\rho_s(A)\ge\rho_{\min}(A).
```

Therefore a below-AB active minimizer cannot sit on that open bridge.  It must
lie on the factorized tail side.

### 2. Zero-Slack Product Ordering

For zero slack, the comparison depends only on

```math
K_{\text{tail}}g_{p,q}.
```

Moving one bit from the front of the tail into the bridge transforms

```math
g'=kg+\frac14,
\qquad
K'_{\text{tail}}=\frac{K_{\text{tail}}}{k},
\qquad
k\in\left\{\frac12,\frac32\right\},
```

and gives

```math
K'_{\text{tail}}g'-K_{\text{tail}}g
=
\frac{K_{\text{tail}}}{4k}
>0.
```

Thus longer zero-slack extensions are larger than their primitive corridor.
The primitive edge is `100`; the first primitive competitor `1100` is already
separated from the edge.

### 3. Positive-Slack Debit Templates

When $\rho_s(A)>\rho_{\min}(A)$, the perturbation can spend AB-well slack.  The
proof note handles the current stable positive-slack templates:

```text
1, 101, 1011, 101100.
```

The `1011` branch requires an explicit large-row condition

```math
R_0(5b+39)>75,
\qquad
R_0=2^{-\Lambda_0}.
```

Rows below that threshold are finite small-block audit cases unless replaced by
separate small-block lemmas.

### 4. Template Cover

The remaining theorem-hygiene item is a normal-form statement: every near-edge
exact H2 active certificate must fall into the listed templates or into the
finite small-block audit.  The current `template_cover_audit` supports this in
checked rows, but the proof should eventually replace row-specific string
classification by a finite template monoid.

## Better Coordinates Than Hamming

Hamming distance is not the right proof coordinate.  It sees the number of bit
flips, but not their transfer geometry or their interaction with AB minima.

The proof should be phrased in terms of signed defects

```math
\eta=w-A\in\mathbb Z[C_n]^0,
```

where $\mathbb Z[C_n]^0$ is the augmentation-zero module over the cyclic group
of positions.

The useful replacement coordinates are:

1. **Green energy.**  Apply the AB Green operator to the defect source and
   measure active negative response after slack debit.
2. **Weighted transport.**  Match removed AB ones to inserted ones and price
   each move by its best Green certificate, rather than counting moves.
3. **Mechanical discrepancy.**  Measure cyclic prefix discrepancy of
   $\eta$ against the balanced mechanical AB word.
4. **Template-filtration rank.**  Classify $\eta$ by the finite local template
   monoid needed to factor it.

The most immediate theorem-capable metric is weighted transport through the AB
Green kernel.  H2 is the one-move base case.  H4 becomes a test of whether
two-move defects decompose into H2-certified templates or whether new primitive
cancellation families appear.

## Program Architecture

The proposed proof program has three layers.

### Step 1: Local Algebra

Classify finite signed defects of the AB mechanical necklace by Green-energy
templates.

Current status: active.  H2 is the first base case.  The recurrence
factorization, active-order exclusion, zero-slack product ordering, and
positive-slack templates are already developed.

Main next work:

- construct an explicit reusable AB Green operator;
- replace ad hoc template strings by a normal-form parser;
- express edge, zero-extension, and positive-slack certificates as invariant
  template data.

### Step 2: Localization

Prove that high-floor / low-loss symbolic words lie close to AB in the
system-appropriate metric: low weighted transport, low mechanical discrepancy,
or low template-filtration rank.

Current status: plausible but incomplete.  Existing exact and AB-local probes
show that the high-floor candidate-minimum edge stays very close to AB, while
larger profile-slack witnesses usually occur at lower floor.  This supports a
localization theorem, but the right metric still needs to be formalized.

Main next work:

- test H4 and higher defects under the Green-energy metric;
- identify whether high-floor symbolic competitors factor into finite template
  products;
- prove a finite-shell or weighted-transport deficit envelope.

### Step 3: Integer Contact

Show that large-row integer-supplied near-returns entering the dangerous
frontier are forced into the localized AB/Green algebra, or else prove that
integer supply undersupplies that frontier strongly enough.

Current status: this is the largest unknown.

The existing integer-supply evidence says:

- exact row supply looks first-order Bernoulli large-deviation-like;
- conditional local-minimum count $m$ is mostly random-fixed-row typical;
- AB/high-floor structure is an additional placement tail, not explained by
  $m$ alone;
- named cylinder classes are useful supply strata, but not a standalone
  symbolic-tail mechanism;
- integer-supplied words observed so far often sit below the symbolic AB
  high-floor frontier and show high weighted loss / AB-prefix deficit;
- direct residue/divisibility statistics are random-looking and should be
  treated as a closed generic pathway, not as the live source of the floor-loss
  mechanism.

The hard theorem is to turn this into a rigorous bridge:

```text
integer supplied + near cycle relevant
  -> localized high-floor symbolic class
  -> Green floor loss exceeds available closure/correction budget.
```

This is where the main risk lies.  Step 1 can be a rational fixed-row theorem.
Step 2 can be a symbolic extremal theorem.  Step 3 is where the proof must
touch actual positive integer dynamics.

## Closed Pathway: Broad Divisibility Hunting

The exact cycle condition still includes

```math
D(n,u)\mid\rho_j(w).
```

But the repository now has enough distributional evidence to treat broad
divisibility hunting as a closed route to the AB floor-loss mechanism.

The relevant recent work is:

- `rho-modular-cycle-obstruction.md`, introduced with commit `8ad297f`, which
  adds exact modular DP counts for $D\mid\rho$ and exact row certificates;
- `rho-cf-spectrum-probe-survey.md`, introduced with commit `9342358`, which
  studies the characteristic function
  $\hat\mu(k/D)=\mathbb E[e^{2\pi i k\rho/D}]$ and quantitative
  equidistribution of $\rho\bmod D$;
- `analytic-residue-bridge.md` and `tools/probe_residue_spectrum.py`,
  extended in commit `40966bf`, which test calibrated residue spectra on
  structured high-floor families and prime factors of $D$.

The strongest conclusion is in `rho-cf-spectrum-probe-survey.md`.  Across
exact rows and sampled larger rows, the residue distribution of $\rho(w)\bmod D$
matches the null model of independent uniform draws from
$\mathbb Z/D\mathbb Z$:

- exact full-DP rows up to $D=3.6$ million have CF RMS at the random-phase
  noise floor;
- sampled rows up to $n=35$ and $D\approx3\times10^9$ match Poisson occupancy
  within `0.25` percentage points;
- large-sample collision rates match the predicted `1/C + 1/D` scale;
- Gaussian moments, Edgeworth corrections, subgroup cosets,
  cascade-generator orbits, and peak CF phases do not separate zero rows from
  open rows.

The survey's structural interpretation is:

```text
the cascade recurrence conditions which sums are evaluated,
but it does not bias their residues modulo D.
```

Equivalently, the recursion is an efficient construction of the closed-form
weighted sum

```math
\rho(b)=\sum_{k=0}^{u-1}3^{u-1-k}2^{p_k},
```

and the only arithmetic issue is whether that sum is congruent to zero modulo

```math
D=2^n-3^u.
```

The recurrence and its energy/moment structure do not create a detectable
modular fingerprint.

The residue-spectrum bridge reaches the same practical conclusion for
structured high-floor families.  Full-row small-factor statistics are close to
random cyclic-group behavior, and the few local anomalies occur in tiny
families without stable persistence across neighboring rows or calibrated
same-size baselines.

Thus Step 3 should not be phrased as "use $D\mid\rho$ to find the mechanism."
It should be:

Thus the proof-facing replacement is:

- integer dynamics determines which parity words are supplied;
- supplied words have observed AB floor loss;
- $D\mid\rho$ is the final exact arithmetic filter, but its broad distribution
  looks random and does not explain reachability.

This is important for proof strategy.  The live theorem target is not a
residue-bias theorem.  It is an integer-supply theorem: characterize the parity
words reachable by positive near-return dynamics well enough to show they
cannot stay near the AB/Green high-floor frontier.

## Why Step 3 Is The Hardest Part

The symbolic AB theorem controls words after fixing a row and comparing
rational cycle coordinates.  Integer trajectories are not sampled uniformly
from the fixed-row word space.  They are produced by forward dynamics,
positivity, scale, endpoint return, local-minimum structure, and congruence
constraints.

A purely symbolic theorem can say:

```math
M(w)\le M(A)-c/n
```

outside a localized AB/Green class.

But a cycle exclusion needs something like:

```text
any large positive integer cycle candidate must either
  (a) enter that symbolic class, where Green floor loss blocks closure, or
  (b) stay outside it, where the floor is already too low.
```

This requires a bridge between:

- fixed-row rational numerator geometry;
- positive-integer trajectory windows;
- endpoint return / closure correction budget;
- row-scale and local-minimum constraints;
- the final exact arithmetic filter $D\mid\rho$, treated as random-looking
  residue supply rather than a structural selector.

That bridge is not yet known.  It is the central open problem of the program.

## Immediate Research Agenda

1. **Green operator extraction.**  Build a reusable object for the AB cyclic
   Green kernel and verify current H2 diagnostics as projections of it.
2. **Template normal form.**  Convert `100`, `1100`, `101`, `1011`, `101100`,
   and zero extensions into a finite template monoid.
3. **H4 stress test.**  Determine whether two signed moves decompose into H2
   edge/template products or create new primitive low-energy cancellations.
4. **Localization metric.**  Compare weighted transport, mechanical
   discrepancy, and template-filtration rank on exact small rows and AB-local
   sampled larger rows.
5. **Integer-contact probes.**  For integer-supplied windows, score distance to
   the AB/Green template algebra and compare against floor, profile slack,
   endpoint return, $\Xi/R$, local-minimum count, and denominator absorption.

## Files And Reproducibility

Core current notes:

- `ab-h2-large-row-deficit-proof.md`: concise H2 proof-facing envelope.
- `supplied-floor-bound-scenarios.md`: best-case cycle-bound implications of
  an integer-supplied AB-floor ceiling, including constant-ceiling sensitivity
  and the exponential-ceiling target.
- `step3-integer-supply-spike.md`: active append-style log for the
  integer-contact spike and falsifiable supplied-floor hypotheses.
- `h2-algebraic-formalization-program.md`: algebraic language and
  non-Collatz structural literature map.
- `rho-cf-spectrum-probe-survey.md`: characteristic-function and
  equidistribution evidence closing broad $D\mid\rho$ divisibility hunting as
  a generic route.
- `rho-modular-cycle-obstruction.md`: exact modular DP and row-certificate
  infrastructure for the fixed-word lattice condition.
- `analytic-residue-bridge.md`: calibrated prime-factor residue checks on
  structured word families.
- `unified-ladder-slack-characterization.md`: finite-shell and slack-envelope
  framing.
- `integer-tree-cylinder-program.md`: integer-supply / scale-cap bridge
  evidence and open integer-contact questions.
- `trajectory-structure-supply.md`: broad integer row / $m$ / floor / endpoint
  factorization.
- `cyclic-matrix-lattice-program.md`: cyclic matrix and Smith normal form
  infrastructure.

Core current probes:

- `tools/probe_scale_cap_ab_h2_deficit_scaling.py`
- `tools/probe_scale_cap_ab_h2_green.py`
- `tools/probe_scale_cap_ab_h2_template_cover_audit.py`
- `tools/probe_scale_cap_ab_h2_active_envelope_audit.py`
- `tools/probe_scale_cap_ab_local_optimizer.py`
- `tools/probe_rho_modular_dp.py`
- `tools/probe_rho_equidistribution.py`
- `tools/probe_residue_spectrum.py`
- `tools/supply_cross_domain_survey.py`

Example focused commands:

```bash
uv run python tools/probe_scale_cap_ab_h2_deficit_scaling.py \
  --rows 27,17 32,20 80,50 \
  --threshold 0.90 \
  --gap-bit 4 \
  --max-weighted-cost 12

uv run python tools/probe_scale_cap_ab_h2_green.py \
  --rows 32,20 \
  --threshold 0.90 \
  --gap-bit 4 \
  --max-weighted-cost 10

uv run python tools/probe_scale_cap_ab_h2_template_cover_audit.py \
  --row 32,20
```

## Review Questions

The most useful external review would focus on these questions:

1. Is the signed-defect / Green-kernel formulation the right abstraction for
   the H2 proof, or is there a cleaner operator-theoretic or combinatorics-on-
   words formalism?
2. Is weighted transport through the AB Green kernel the right replacement for
   Hamming distance?
3. Can the template-cover normal form be stated as a finite theorem over
   mechanical-word defects?
4. What is the right localization theorem for high-floor symbolic words?
5. How can Step 3 be made theorem-capable: what integer-dynamics invariant
   forces actual large-row cycle candidates into, or away from, the localized
   AB/Green frontier?
