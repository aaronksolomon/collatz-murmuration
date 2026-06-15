# Step 3 Integer-Supply Spike

Date: 2026-06-13

Status: active append-style research log.

## Current Checkpoint Read

The integer-supply floor-loss problem has real Green-based structure, but the
structure is not yet simple enough to call a theory.  The current evidence is
best summarized as:

- exact affine/cocycle coordinates recover the cyclic $\rho/D_{n,u}$ profile,
  so the Green/cocycle surface is anchored to the classical cycle numerator;
- fixed AB-active-well loss is too narrow, because many H2 and supplied words
  lose floor at a moving lower-envelope coordinate instead;
- the moving lower-envelope observable is falsifiable and informative:

```math
\Lambda_A(w)=\min_j Y_A(j)-\min_j Y_w(j);
```

- H2 loss has strong cyclic band structure in the global-loss heatmap;
- H4 exact-vs-superposed probes show that response superposition is close
  enough to be meaningful but missing a locality correction;
- that correction appears to require local AB context, moving-well geometry,
  and H2 lowering-cone overlap near the moving minimum;
- raw $\rho/D$ residual and divisibility-style views look comparatively noisy:
  they do not expose the same organized moving-well / response-overlap signal.

Working interpretation:

```text
integer supply has a real Green/cocycle structure
  -> AB floor loss is controlled by lower-envelope response geometry
  -> naive Hamming or raw rho/D residuals are insufficient
  -> theorem work should target moving-well Green energy plus locality/barrier
     corrections.
```

This is still far from a theoretical understanding.  The current value is that
the obstruction is no longer invisible: there is structured signal to formalize
and falsify.

Current visual artifacts:

| visual | path |
|---|---|
| supplied floor-delay scatter | `working_data/ab_green_visuals/row_317_200_floor_delay.png` |
| supplied profile overlay | `working_data/ab_green_visuals/row_317_200_profiles.png` |
| supplied defect overlay | `working_data/ab_green_visuals/row_317_200_defects.png` |
| H2 global-loss heatmap | `working_data/ab_green_visuals/row_317_200_h2_floor_loss_heatmap.png` |
| H2 AB-active-loss heatmap | `working_data/ab_green_visuals/row_317_200_h2_active_loss_heatmap.png` |
| moving lower-envelope display | `working_data/ab_green_visuals/row_317_200_observable_display.png` |
| H4 superposition display | `working_data/ab_green_visuals/row_317_200_h4_superposition.png` |
| H4 error-template display | `working_data/ab_green_visuals/row_317_200_h4_error_templates.png` |
| H4 feature-scan display | `working_data/ab_green_visuals/row_317_200_h4_feature_scan.png` |

## Proposal

The high-focus target is an integer-supplied AB-floor theorem.  In plain
terms, the desired theorem says that large positive cycle-relevant integer
windows cannot keep the AB floor high.  A theorem of the form

```math
F_{\text{sup}}(n)\le C e^{-cn}
```

with constants close to the observed row trends would plausibly eliminate the
large-cycle regime after a finite front check.  This would attack the cycle
half of Collatz, not divergent orbits.

The working method is falsifiable-hypothesis iteration.  Each spike should
state a concrete theorem-shaped obstruction, build probes that try hard to
falsify it, record what survives, and then revise the theorem shape.

## Initial Program

1. **Make the theorem target explicit.**  Prove, disprove, or sharpen:
   every large positive near-return / cycle-relevant integer-supplied word has
   AB-floor ratio at most $C e^{-cn}$, or at least below the required
   continued-fraction bottleneck threshold for its row.
2. **Define supply in theorem-capable coordinates.**  Record each supplied
   window by row $(n,u)$, local-minimum count $m$, endpoint return error,
   scale/cap data, AB Green distance, profile slack, and modular/color
   controls.
3. **Find the separating invariant.**  Compare supplied high-floor words
   against AB, AB-local symbolic high-floor neighbors, random fixed-row words,
   and reverse-supplied words.
4. **Use adversarial probes.**  Optimize for counterexamples: high AB-floor
   ratio plus positive near-return plus supply constraints.  The purpose is to
   discover which constraint blocks high floor.
5. **Promote the winning obstruction to a lemma.**  The likely final statement
   is not a broad $D\mid\rho$ residue-bias theorem.  It should be an inequality
   in integer-supply coordinates: endpoint correction, scale/cap slack,
   local-minimum pressure, and/or AB Green defect force floor loss.

## Spike 0: Word-Preserving Data Surface

The long `run_adversarial_trace_grid.py` scans give row trends but write only
summary CSVs.  Step 3 needs word-level records.  The existing
`tailored_trace_reverse_probe.py` forward CSV format preserves:

- row;
- start and terminal values;
- AB-floor ratio;
- return bits;
- height bits;
- local-minimum count;
- full parity word.

This can feed `supply_cross_domain_survey.py`, which already scores supplied
words against:

- AB floor and weighted recovery profile;
- AB deficit area and early reciprocal-prefix mass;
- $\rho_{\min}$ bits and $\rho$ spread;
- Hercher local-minimum count and effective ratio;
- modular/color shares;
- dyadic address offset and prefix excess.

So the first spike should use word-preserving forward CSVs, not only row-level
trend summaries.

## Falsifiable Hypotheses

### Theorem-Facing Working Hypothesis

Integer supply cannot realize the AB-like mass-recovery geometry needed for
high floor.  Positive near-return integer windows are forced onto a delayed
reciprocal-mass frontier: they may occasionally improve floor, or occasionally
reduce mass delay, but they cannot do both at the AB/random fixed-row rate.

The structural mechanism guess is:

```text
forward integer causality + endpoint near-return
  -> constrained phase placement of odd steps
  -> delayed reciprocal-mass recovery / Green-positive defect
  -> AB floor loss.
```

In Green-kernel language, the integer-supplied defect from AB is not arbitrary.
It should contain a forced sign/phase component that the AB Green kernel turns
into active-well loss.  Hamming distance, raw local-minimum count, and broad
$D\mid\rho$ divisibility are not expected to be the cause.  They are diagnostic
shadows of the supply constraint.

The immediate falsifier is:

```text
find a supplied positive near-return word with both
  high AB-floor ratio, and
  low delayed-mass / low Green-positive defect,
comparable to random fixed-row high-floor controls.
```

If such words exist at scale, the mechanism is wrong or incomplete.  If
targeted searches keep failing, the proof route is to formalize forward
integer causality as a mass-displacement or Green-energy inequality.

Operationally, the current row-317 random-control target region is:

```text
floor >= 0.2 and mass delay <= 0.35.
```

This is deliberately weaker than the best random frontier point seen so far
(`floor 0.425`, delay `0.294`).  A supplied hit in this weaker region would be
a serious counterexample to the current frontier-gap picture.

### Preliminary Algebraic Mechanism

The mass-delay data suggest that the right object is not distance from AB as a
word, but a signed cumulative-mass defect at the active floor root.

For a rooted word $w$, let

```math
\mu_w(t)=\frac{1}{M_{\text{AB}}}\sum_{i\le t} c_i(w)
```

be the AB-normalized cumulative reciprocal-prefix mass at the word's active
minimum root, where $c_i(w)$ is the reciprocal-prefix contribution of step
$i$.  Let $\mu_A(t)$ be the corresponding AB profile.  Define the signed mass
defect

```math
\Delta_w(t)=\mu_w(t)-\mu_A(t).
```

The current mass-delay statistic is approximately

```math
\mathcal D_-(w)=\frac1n\sum_t \max(0,-\Delta_w(t)).
```

The structural hypothesis is that integer supply imposes a one-sided
constraint on $\Delta_w$:

```text
supplied near-return word
  -> nontrivial negative phase of Delta_w near the active AB well
  -> Green-positive response at the candidate minimum
  -> floor loss.
```

In theorem form, one possible first lemma is:

```math
\mathcal D_-(w)\ge \Phi_n(F(w),Q(w),m(w),\text{scale/cap}),
```

where $F(w)$ is AB-floor ratio and $Q(w)$ is endpoint return quality.  The
observed frontier gap would correspond to $\Phi_n$ increasing when $F(w)$ is
kept high under integer supply.

The Green-kernel version should replace $\mathcal D_-$ by an active-well
energy.  If $G_A$ is the AB Green operator and $S(w)$ is the signed defect
source from AB to $w$, define a response

```math
R_w=G_A S(w).
```

Then the expected theorem shape is:

```math
\max_{s\in W_A}[-R_w(s)]_+
  \ge \Psi_n(F(w),Q(w),m(w),\text{scale/cap}),
```

where $W_A$ is the set of active AB wells.  The mass-delay statistic is a
computable shadow of this Green response: delayed cumulative mass should force
negative response at one or more active wells.

The hard algebraic bridge is to express integer supply as an admissible cone
of signed sources:

```text
integer near-return constraints
  -> source S(w) lies in a forward-causal cone C_int
  -> C_int has positive separation from the low-energy AB-local cone
  -> supplied frontier gap.
```

This gives a concrete proof search:

1. identify empirical generators of the integer cone $C_{\text{int}}$;
2. compare them with Green/template generators of the AB-local cone;
3. prove a cone-separation inequality in mass-delay or Green energy;
4. convert the separation inequality into the exponential supplied-floor
   ceiling.

### Layer 2 Spike: Integer-Supply Cone

The likely failure point is Layer 2: formalizing integer supply.  The data may
show a frontier gap without there being a clean algebraic object behind it.
So the next proof-facing spike should try to define, falsify, and refine the
integer-supply cone itself.

Working definition:

```text
C_int(row, scale, return)
  = signed AB-defect sources S(w) produced by positive integer windows
    with fixed row, bounded scale/cap, and endpoint near-return quality.
```

The desired statement is not that supplied words are far from AB in Hamming
distance.  It is that their defect sources have a constrained phase/sign
structure after rooting at the active floor well:

```text
S(w) in C_int
  -> cumulative mass defect has a persistent negative phase
  -> Green response has active-well loss
```

Possible algebraic models:

1. **Forward affine cone.**  Each parity prefix gives an affine map
   $x_t=(3^{u_t}x_0+a_t)/2^t$.  Positivity, bounded scale, and near-return
   impose inequalities on the prefix sequence $(u_t,a_t)$.  These inequalities
   may define a forward-causal cone in prefix-defect coordinates.
2. **Endpoint correction budget.**  Near-return requires the accumulated
   affine error to cancel by time $n$.  High AB floor requires early mass
   recovery.  The conjectured obstruction is that the same correction budget
   cannot pay for both.
3. **Local-minimum supply cone.**  Integer windows enter and leave local
   minima through block transitions.  The Hercher-style block system may give
   generators for supplied defects, with nonnegative coefficients counting
   admissible block events.
4. **Green-source cone.**  Push every supplied word to a source vector
   $S(w)$ and ask whether the empirical sources lie in a low-dimensional cone
   generated by recurring signed templates.  This avoids guessing the right
   block variables too early.

Failure modes to actively test:

- supplied high-floor / low-delay counterexamples exist but are rare;
- the cone depends strongly on scale or endpoint quality and is not row-stable;
- mass delay is only a proxy and disappears once the real Green energy is
  measured;
- random fixed-row controls are the wrong comparator because they violate a
  hidden positivity condition unrelated to integer supply;
- the observed frontier gap is sampling bias from the seed/height distribution.

Layer 2 probe plan:

1. For every retained supplied frontier word, store rooted prefix-defect
   vectors, cumulative mass-defect vectors, local-minimum block signatures,
   and endpoint affine-error profiles.
2. Cluster these vectors and extract recurring signed generators.
3. Compare supplied generators against AB-local high-floor random controls.
4. Run adversarial searches constrained to imitate the supplied generator cone
   and see whether they reproduce the supplied frontier gap.
5. If a stable cone appears, try to prove a finite-generator or separating
   functional lemma:

```math
\ell(S)\ge \epsilon(F,Q,\text{scale})
```

where $\ell$ is a Green/mass-delay functional that vanishes or stays small on
the AB-local high-floor cone.

Rough exploration order:

1. **Endpoint return budget first.**  Earlier work suggests return quality and
   closure correction budget already carry useful signal.  Test whether
   high-floor / low-delay supplied candidates require spending too much
   endpoint correction budget.
2. **Hercher local-minimum machinery second.**  Reuse existing local-minimum,
   block-load, effective-ratio, and affine-pressure tools to ask whether the
   integer cone is generated by local-minimum transition constraints.
3. **Green cone vectors in parallel / next.**  Compute source and response
   vectors for supplied frontier words and AB-local controls.  This is the
   novel detector: if the mass-delay signal is real, it should appear as a
   stable active-well Green response or low-dimensional source cone.
4. **Cone comparison after instrumentation.**  Once return-budget, Hercher,
   and Green-source coordinates are attached to the same retained frontier
   words, compare supplied frontiers against AB-local/random controls and
   search for separating functionals.

### H0: Word-Preserved Top Floors Are Enough

The highest-floor supplied windows retained by `tailored_trace_reverse_probe.py`
show the same floor-loss trend as the row summary scans.

Falsifier: word-preserving top records are consistently much higher than the
summary-grid top floors on the same rows.

### H1: Supplied High-Floor Words Have a Distinct Profile Defect

Among words with comparable AB floor, supplied words have worse weighted
recovery profile, larger AB deficit area, or poorer early reciprocal-prefix
mass than symbolic AB-local competitors.

Falsifier: supplied high-floor words look indistinguishable from AB-local
symbolic high-floor words in profile coordinates.

### H2: Endpoint Return Budget Predicts Floor Loss

For supplied words, high endpoint return quality and high AB-floor ratio are
jointly expensive.  Conditioning on larger return bits should lower the
available top floor or force larger profile/Green defect.

Falsifier: high-return supplied windows maintain the same top AB-floor ratio
as unfiltered supplied windows at large rows.

### H3: Local-Minimum Pressure Is the Integer Contact

The integer trajectory constraints enter primarily through local-minimum count
$m$, local-minimum load, forcing effective ratio $E/m$, or top-share pressure.

Falsifier: after conditioning on row and floor, these Hercher-style quantities
do not separate supplied words from symbolic high-floor baselines.

### H4: AB Green / Weighted Mass Displacement Is the Natural Metric

The relevant supplied-floor obstruction is best expressed as distance from the
AB Green template algebra and weighted reciprocal-mass displacement, not
Hamming distance or plain mismatch count.

Falsifier: Green-energy / weighted-mass-displacement scores add no predictive
power after return, local-minimum, and ordinary profile variables are known.

## Append Log

### 2026-06-13: Spike Start

Created this log.  Initial tactical choice: use the existing word-preserving
forward-candidate path as the Step 3 data surface, then add only the missing
AB Green/template columns once the first baseline survey is reproduced.

### 2026-06-13: Spike 0 Smoke Run

Command:

```bash
uv run python tools/tailored_trace_reverse_probe.py \
  --row 233,147 \
  --scan 36:38:20000 \
  --forward-max-steps 1800 \
  --floor-bits 20 \
  --forward-top 20 \
  --min-return-bits 0 \
  --reverse-beam-size 16 \
  --reverse-floor-bits 16 \
  --seed 2026061304 \
  --forward-csv working_data/step3_spike0_forward_row233_seed2026061304.csv
```

Result:

| row | forward candidates | unique terminals | recovered hits | top floor | top $Q$ bits | top $m$ |
|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `2` | `2` | `2` | `0.109` | `7.095` | `56` |

Then:

```bash
uv run python tools/supply_cross_domain_survey.py \
  --forward-csv working_data/step3_spike0_forward_row233_seed2026061304.csv \
  --random-samples 200 \
  --random-swap-depth 32 \
  --top 12 \
  --seed 2026061305
```

Cross-domain cohort result:

| source | count | floor q50/q90/top | loss q50/q90/top | deficit q50/q90/top | share32 q50/q90/top | $\rho_{\min}$ bits q50/top | $m$ q50/top |
|---|---:|---:|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `0.000/0.000/0.000` | `0.145/0.145/0.145` | `238.1/238.1` | `86/86` |
| random | `200` | `0.131/0.228/0.365` | `2.950/3.715/4.544` | `0.429/0.461/0.476` | `0.430/0.635/0.814` | `235.2/236.7` | `64/71` |
| supplied | `2` | `0.072/0.109/0.109` | `3.199/3.795/3.795` | `0.432/0.466/0.466` | `0.520/0.531/0.531` | `234.3/234.9` | `56/56` |

First read:

- This is only a smoke test; the supplied cohort is too small for inference.
- The word-preserving path works and immediately exposes a useful comparison:
  supplied candidates have much lower $m$ than AB and the sampled random
  high-floor records in this row.
- The supplied floor is also below the random fixed-row top floor here.  This
  supports H1/H3 as live hypotheses, but the small sample cannot distinguish
  profile defect from local-minimum pressure yet.

Next probes:

1. rerun row $(233,147)$ with a larger word-preserving forward sample and
   enough retained candidates to compare upper tails;
2. add row $(317,200)$ to test whether the low-$m$ / low-floor pattern
   strengthens with row length;
3. extend the word-level survey with AB Green/template-distance columns so H4
   becomes directly falsifiable.

### 2026-06-13: Row 233 Upper-Tail Baseline

Command:

```bash
uv run python tools/tailored_trace_reverse_probe.py \
  --row 233,147 \
  --scan 36:40:200000 \
  --forward-max-steps 2200 \
  --floor-bits 20 \
  --forward-top 60 \
  --min-return-bits 0 \
  --reverse-beam-size 64 \
  --reverse-floor-bits 18 \
  --seed 2026061306 \
  --forward-csv working_data/step3_spike0_forward_row233_200k_seed2026061306.csv \
  --csv working_data/step3_spike0_recovered_row233_200k_seed2026061306.csv
```

Result:

| row | forward candidates | unique terminals | recovered hits | top floor | top $Q$ bits | top $m$ |
|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `37` | `37` | `37` | `0.227` | `7.095` | `54` |

Cross-domain survey:

```bash
uv run python tools/supply_cross_domain_survey.py \
  --forward-csv working_data/step3_spike0_forward_row233_200k_seed2026061306.csv \
  --random-samples 500 \
  --random-swap-depth 32 \
  --top 15 \
  --seed 2026061307
```

| source | count | floor q50/q90/top | loss q50/q90/top | deficit q50/q90/top | share32 q50/q90/top | $\rho_{\min}$ bits q50/top | $m$ q50/top |
|---|---:|---:|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `0.000/0.000/0.000` | `0.145/0.145/0.145` | `238.1/238.1` | `86/86` |
| random | `500` | `0.130/0.220/0.411` | `2.947/3.764/4.426` | `0.431/0.461/0.477` | `0.422/0.663/0.909` | `235.2/236.9` | `64/74` |
| supplied | `37` | `0.118/0.157/0.227` | `3.078/3.560/4.051` | `0.434/0.463/0.470` | `0.395/0.544/0.842` | `235.1/236.0` | `54/62` |

Read:

- H0 is partly supported: the word-preserving top floor `0.227` is below the
  larger 12M row-summary top `0.338`, so no hidden word-preserved tail has
  appeared yet.  Larger retained forward scans remain needed.
- H1 remains plausible but not isolated: supplied weighted loss and deficit
  area sit in the random fixed-row bulk, while the top supplied floor is far
  below the random top.
- H3 strengthens as a live hypothesis: the supplied cohort has noticeably
  smaller local-minimum count than both AB and the sampled random high-floor
  upper tail.
- H4 is still untested because the survey does not yet include AB
  Green/template distance.

Next immediate edit target: extend `supply_cross_domain_survey.py` with the
AB Green/template-distance columns needed to test whether local-minimum
pressure is merely a proxy for Green/template distance.

### 2026-06-13: First AB-Mismatch Negative Control

Edited `tools/supply_cross_domain_survey.py` to add:

- best cyclic AB Hamming distance;
- AB-weighted mismatch cost;
- Hamming distance at the weighted-best AB rotation.

These are not the intended final metric.  They are a negative-control
coordinate: if even this crude coordinate separates supplied words from
AB-local controls, then it is worth installing the real Green/mass
displacement score next.  The proof-facing metric should be Green-kernel
energy and weighted reciprocal-mass displacement.

Verification:

```bash
uv run ruff check tools/supply_cross_domain_survey.py
uv run python tools/supply_cross_domain_survey.py \
  --forward-csv working_data/step3_spike0_forward_row233_200k_seed2026061306.csv \
  --random-samples 500 \
  --random-swap-depth 32 \
  --top 15 \
  --seed 2026061307
```

Updated cohort result:

| source | count | floor q50/q90/top | $m$ q50/top | AB h q50/min | AB weighted-cost q50/min |
|---|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `86/86` | `0/0` | `0.000/0.000` |
| random | `500` | `0.130/0.220/0.411` | `64/74` | `48/38` | `0.257/0.193` |
| supplied | `37` | `0.118/0.157/0.227` | `54/62` | `96/86` | `0.508/0.460` |

Read:

- The negative control separates: in this row-233 sample, supplied candidates
  are much farther from AB than the random upper-tail fixed-row controls under
  both ordinary cyclic Hamming and AB-weighted mismatch.
- This also clarifies H3.  The low supplied $m$ may not be the primitive
  obstruction; it may be a visible consequence of being far from the AB
  necklace/template region.
- The current AB-weighted mismatch is still too crude.  It should be replaced
  by Green-kernel energy and weighted mass displacement before drawing theorem
  conclusions.

Next falsifier:

```text
Can we find supplied words with high AB floor and low Green/mass-displacement
score?
```

If yes, Green/mass displacement alone is not the Step 3 obstruction.  If no
across rows and larger searches, the Step 3 theorem may begin as:

```text
positive integer supply at row n forces Green-weighted displacement from the
AB necklace to exceed a row-scale threshold, and that threshold implies the
observed floor ceiling.
```

### 2026-06-13: First Mass-Displacement Columns

Corrected the metric direction: AB Hamming / mismatch is only a negative
control.  Edited `tools/supply_cross_domain_survey.py` to add explicit
AB-normalized cumulative reciprocal-mass displacement:

- mass L1 area;
- mass Linf;
- delay area, where the word trails AB cumulative mass;
- boost area, where the word exceeds AB cumulative mass;
- signed area.

Verification:

```bash
uv run ruff check tools/supply_cross_domain_survey.py
uv run python tools/supply_cross_domain_survey.py \
  --forward-csv working_data/step3_spike0_forward_row233_200k_seed2026061306.csv \
  --random-samples 500 \
  --random-swap-depth 32 \
  --top 45 \
  --seed 2026061307
```

Updated row-233 cohort result:

| source | count | floor q50/q90/top | $m$ q50/top | mass L1 q50/min | mass delay q50/min | AB h q50/min | AB weighted-cost q50/min |
|---|---:|---:|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `86/86` | `0.000/0.000` | `0.000/0.000` | `0/0` | `0.000/0.000` |
| random | `500` | `0.130/0.220/0.411` | `64/74` | `0.431/0.273` | `0.431/0.273` | `48/38` | `0.257/0.193` |
| supplied | `37` | `0.118/0.157/0.227` | `54/62` | `0.434/0.375` | `0.434/0.375` | `96/86` | `0.508/0.460` |

Read:

- The mass-displacement signal is subtler than the crude AB-mismatch negative
  control.  The supplied and random median mass delay are close in this row.
- The upper-tail difference is still suggestive: random controls reach floor
  `0.411` with delay `0.295` and have minimum delay `0.273`, while the
  supplied cohort tops out at floor `0.227` and minimum delay `0.375`.
- The top supplied record has floor `0.227`, $Q$ bits `7.095`, $m=54$, mass
  delay `0.375`, Hamming `96`, and weighted mismatch `0.508`.
- Current falsifier should be sharpened to: find a supplied word with high
  floor and low mass delay / low Green energy.  Plain low Hamming is not the
  theorem target.

### 2026-06-13: Row 317 Forward-Preserved Smoke Test

Command:

```bash
uv run python tools/tailored_trace_reverse_probe.py \
  --row 317,200 \
  --scan 38:42:500000 \
  --forward-max-steps 2800 \
  --floor-bits 24 \
  --forward-top 80 \
  --min-return-bits 0 \
  --reverse-beam-size 64 \
  --reverse-floor-bits 20 \
  --seed 2026061308 \
  --forward-csv working_data/step3_spike0_forward_row317_500k_seed2026061308.csv \
  --csv working_data/step3_spike0_recovered_row317_500k_seed2026061308.csv
```

Result:

| row | forward candidates | unique terminals | recovered hits | top floor | top $Q$ bits | top $m$ |
|---|---:|---:|---:|---:|---:|---:|
| $(317,200)$ | `2` | `2` | `59` | `0.140` | `7.584` | `69` |

The forward CSV contains full words for only two records.  The recovered CSV
currently omits words, so the cross-domain survey can only use the two
forward-preserved candidates.

Survey:

```bash
uv run python tools/supply_cross_domain_survey.py \
  --forward-csv working_data/step3_spike0_forward_row317_500k_seed2026061308.csv \
  --random-samples 500 \
  --random-swap-depth 32 \
  --top 20 \
  --seed 2026061309
```

| source | count | floor q50/q90/top | $m$ q50/top | mass L1 q50/min | mass delay q50/min | AB h q50/min | AB weighted-cost q50/min |
|---|---:|---:|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `117/117` | `0.000/0.000` | `0.000/0.000` | `0/0` | `0.000/0.000` |
| random | `500` | `0.115/0.191/0.424` | `92/101` | `0.440/0.266` | `0.440/0.266` | `52/38` | `0.203/0.145` |
| supplied | `2` | `0.085/0.140/0.140` | `68/69` | `0.438/0.438` | `0.438/0.438` | `126/126` | `0.482/0.482` |

Read:

- The row-317 sample is too small, but it matches the row-233 direction:
  supplied words are not finding the low-mass-delay high-floor upper tail that
  random fixed-row controls find.
- The random control reaches floor `0.424` with mass delay `0.296`; supplied
  reaches only floor `0.140` with mass delay `0.438`.
- The immediate tooling gap is now clear: `tailored_trace_reverse_probe.py`
  should preserve words in the recovered-hit CSV, or the survey should accept
  replayed recovered candidates directly.  Otherwise Step 3 loses many useful
  reverse-supplied words.

### 2026-06-13: Recovered Hits Made Word-Preserving

Edited `tools/tailored_trace_reverse_probe.py` so recovered-hit CSVs preserve:

- word length;
- word integer;
- full parity word.

Verification:

```bash
uv run ruff check tools/tailored_trace_reverse_probe.py tools/supply_cross_domain_survey.py
uv run python tools/tailored_trace_reverse_probe.py \
  --row 317,200 \
  --replay-forward-csv working_data/step3_spike0_forward_row317_500k_seed2026061308.csv \
  --forward-max-steps 2800 \
  --floor-bits 24 \
  --forward-top 80 \
  --min-return-bits 0 \
  --reverse-beam-size 64 \
  --reverse-floor-bits 20 \
  --seed 2026061310 \
  --forward-csv working_data/step3_spike0_forward_row317_replay_seed2026061310.csv \
  --csv working_data/step3_spike0_recovered_row317_500k_word_seed2026061310.csv
```

This regenerated `59` recovered row-317 candidates with full words.

Survey of recovered candidates:

```bash
uv run python tools/supply_cross_domain_survey.py \
  --forward-csv working_data/step3_spike0_recovered_row317_500k_word_seed2026061310.csv \
  --random-samples 500 \
  --random-swap-depth 32 \
  --top 25 \
  --seed 2026061311
```

| source | count | floor q50/q90/top | $m$ q50/top | mass L1 q50/min | mass delay q50/min | AB h q50/min | AB weighted-cost q50/min |
|---|---:|---:|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `117/117` | `0.000/0.000` | `0.000/0.000` | `0/0` | `0.000/0.000` |
| random | `500` | `0.119/0.211/0.425` | `92/102` | `0.436/0.294` | `0.436/0.294` | `52/42` | `0.203/0.161` |
| supplied | `59` | `0.070/0.070/0.140` | `77/80` | `0.463/0.438` | `0.463/0.438` | `132/126` | `0.512/0.482` |

Read:

- The recovered row-317 sample strengthens the current falsifier target:
  random fixed-row controls find much higher floor with much lower mass delay,
  while recovered supplied words cluster at lower floor and higher delay.
- The random top record has floor `0.425` and mass delay `0.294`.
- The supplied recovered cohort tops at floor `0.140`, with minimum mass delay
  `0.438`.
- This is still not the final Green metric, but it is now theorem-facing
  enough to guide the next spike: search directly for supplied high-floor,
  low-mass-delay records.

Next implementation target:

```text
add a survey/search mode that ranks supplied candidates by
  high floor,
  low mass delay,
  low Green/template energy once available,
so each row can report the best attempted counterexample to the Step 3
integer-contact theorem.
```

### 2026-06-13: Floor / Mass-Delay Frontier Output

Edited `tools/supply_cross_domain_survey.py` to print a Pareto frontier in
high-floor / low-mass-delay coordinates for each source.  This turns each
survey into a direct counterexample search report.

Verification:

```bash
uv run ruff check tools/supply_cross_domain_survey.py tools/tailored_trace_reverse_probe.py
uv run python tools/supply_cross_domain_survey.py \
  --forward-csv working_data/step3_spike0_recovered_row317_500k_word_seed2026061310.csv \
  --random-samples 500 \
  --random-swap-depth 32 \
  --top 8 \
  --seed 2026061311
```

Row-317 frontier:

| source | floor | mass delay | mass L1 | $Q$ | $m$ | loss | deficit area | AB h | AB weighted-cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AB | `1.000` | `0.000` | `0.000` | `-` | `117` | `0.000` | `0.000` | `0` | `0.000` |
| random | `0.425` | `0.294` | `0.294` | `-` | `93` | `1.233` | `0.294` | `46` | `0.183` |
| supplied | `0.140` | `0.438` | `0.438` | `7.584` | `69` | `2.839` | `0.438` | `126` | `0.482` |

Read:

- This is the cleanest Step 3 counterexample-facing output so far.
- In this row-317 recovered sample, the best random high-floor / low-delay
  frontier point is much closer to AB mass recovery than the best supplied
  frontier point.
- The next falsification loop should search for supplied frontier points that
  move toward the random line: high floor and mass delay below about `0.35` in
  this row.

### 2026-06-13: Direct Supplied Frontier Probe

Added `tools/probe_supply_mass_delay_frontier.py`.  Unlike the ordinary
top-floor scans, this probe retains supplied candidates on the high-floor /
low-mass-delay Pareto frontier and also reports best `floor / delay` records.

Verification:

```bash
uv run ruff check tools/probe_supply_mass_delay_frontier.py
uv run python tools/probe_supply_mass_delay_frontier.py \
  --row 233,147 \
  --row 317,200 \
  --scan 36:42:500000 \
  --max-steps 2800 \
  --floor-bits 20 \
  --top 10 \
  --seed 2026061312 \
  --csv working_data/step3_mass_delay_frontier_rows233_317_500k_seed2026061312.csv
```

Summary:

| row | seen | eligible | matched | frontier | top floor | min delay |
|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `500000` | `4134` | `673` | `4` | `0.249` | `0.343` |
| $(317,200)$ | `500000` | `238` | `21` | `1` | `0.081` | `0.441` |

Row-233 frontier:

| rank | floor | delay | mass L1 | mass Linf | $Q$ | $m$ |
|---:|---:|---:|---:|---:|---:|---:|
| `1` | `0.249` | `0.392` | `0.392` | `0.751` | `7.095` | `57` |
| `2` | `0.242` | `0.392` | `0.392` | `0.758` | `7.095` | `60` |
| `3` | `0.241` | `0.365` | `0.365` | `0.759` | `7.095` | `55` |
| `4` | `0.223` | `0.343` | `0.343` | `0.777` | `7.095` | `59` |

Row-317 frontier:

| rank | floor | delay | mass L1 | mass Linf | $Q$ | $m$ |
|---:|---:|---:|---:|---:|---:|---:|
| `1` | `0.081` | `0.441` | `0.441` | `0.919` | `7.584` | `75` |

Read:

- This partially falsifies the naive row-233 threshold idea.  Supplied row-233
  can reach mass delay `0.343`, below the provisional `0.35` line, while
  keeping floor `0.223`.
- The better hypothesis is not a hard delay floor.  It is a frontier
  separation: supplied points may move toward lower delay only by giving up
  substantial floor compared with the random fixed-row frontier.
- Row 317 remains much cleaner in this sample: no supplied point approaches
  the random frontier; best supplied is floor `0.081`, delay `0.441`.
- The next falsifier should push row 317 harder and track the best
  floor-delay frontier point, not just top floor.

### 2026-06-13: Row 317 2M Frontier Falsification Attempt

Command:

```bash
uv run python tools/probe_supply_mass_delay_frontier.py \
  --row 317,200 \
  --scan 38:44:2000000 \
  --max-steps 3200 \
  --floor-bits 24 \
  --top 12 \
  --seed 2026061313 \
  --csv working_data/step3_mass_delay_frontier_row317_2m_seed2026061313.csv
```

Result:

| row | seen | eligible | matched | frontier | top floor | min delay |
|---|---:|---:|---:|---:|---:|---:|
| $(317,200)$ | `2000000` | `474` | `92` | `1` | `0.137` | `0.403` |

Frontier:

| rank | floor | delay | mass L1 | mass Linf | $Q$ | $m$ |
|---:|---:|---:|---:|---:|---:|---:|
| `1` | `0.137` | `0.403` | `0.403` | `0.863` | `7.584` | `81` |

Read:

- This is a useful failed falsification.  The supplied frontier improved from
  floor `0.081`, delay `0.441` to floor `0.137`, delay `0.403`, but still
  does not approach the random fixed-row frontier from the same survey scale
  (`0.425`, delay `0.294`).
- The row-317 hypothesis should now be phrased as a frontier gap, not a raw
  delay threshold:

```text
for supplied row-317-scale windows, improving floor appears to require
remaining on a high-delay mass-displacement frontier; random fixed-row words
can occupy a much better high-floor / low-delay region that integer supply is
not reaching.
```

- The next serious falsifier is either a larger row-317 frontier scan or a
  targeted search that explicitly optimizes floor/delay rather than relying on
  random supplied seed windows.

### 2026-06-13: Row 317 3M Targeted Counterexample Search

Added explicit counterexample filters to `tools/probe_supply_mass_delay_frontier.py`:

- `--min-floor`;
- `--max-delay`.

Command:

```bash
uv run python tools/probe_supply_mass_delay_frontier.py \
  --row 317,200 \
  --scan 38:44:3000000 \
  --max-steps 3400 \
  --floor-bits 24 \
  --min-floor 0.2 \
  --max-delay 0.35 \
  --top 12 \
  --seed 2026061314 \
  --csv working_data/step3_mass_delay_frontier_row317_3m_counter_seed2026061314.csv
```

Result:

| row | seen | eligible | matched | frontier | counterexample hits | top floor | min delay |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(317,200)$ | `3000000` | `761` | `147` | `1` | `0` | `0.236` | `0.368` |

Frontier:

| rank | floor | delay | mass L1 | mass Linf | $Q$ | $m$ |
|---:|---:|---:|---:|---:|---:|---:|
| `1` | `0.236` | `0.368` | `0.368` | `0.764` | `7.584` | `73` |

Read:

- This is the strongest supplied row-317 frontier point so far, improving from
  `0.137/0.403` to `0.236/0.368`.
- It still fails the deliberately weaker random-control target region
  `floor >= 0.2`, delay `<= 0.35`; there were `0` hits.
- The frontier-gap hypothesis survives, but the boundary moved closer.  The
  next falsifier should either push the same targeted region harder or lower
  the delay threshold gradually to map the supplied attainable frontier.

### 2026-06-13: Rows 400/402 Larger-Row Frontier Scan

Command:

```bash
uv run python tools/probe_supply_mass_delay_frontier.py \
  --row 400,251 \
  --row 402,253 \
  --scan 42:48:5000000 \
  --max-steps 3800 \
  --floor-bits 28 \
  --min-floor 0.1 \
  --max-delay 0.4 \
  --top 12 \
  --seed 2026061315 \
  --csv working_data/step3_mass_delay_frontier_rows400_402_5m_counter_seed2026061315.csv
```

Result:

| row | seen | eligible | matched | frontier | target hits | top floor | min delay |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(400,251)$ | `5000000` | `54` | `3` | `1` | `0` | `0.074752` | `0.338326` |
| $(402,253)$ | `5000000` | `55` | `25` | `1` | `0` | `0.059679` | `0.402789` |

Frontier records:

| row | floor | delay | mass L1 | mass Linf | boost | $Q$ | $m$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(400,251)$ | `0.074752` | `0.338326` | `0.338360` | `0.925248` | `0.000034` | `-1.813` | `94` |
| $(402,253)$ | `0.059679` | `0.402789` | `0.402792` | `0.940321` | `0.000004` | `-0.009` | `92` |

Read:

- No supplied point hit the deliberately weak larger-row target
  `floor >= 0.1`, delay `<= 0.4`.
- Row $(400,251)$ shows an important tradeoff: delay can drop to `0.338326`,
  but only with floor `0.074752`, below the target floor.  This supports the
  frontier-gap, not a pure delay-threshold hypothesis.
- Row $(402,253)$ stays both low-floor and high-delay.
- Tiny boost area appears (`3.4e-5` and `4e-6`), so these supplied frontier
  points are almost entirely delayed-mass profiles rather than mixed
  boost/delay profiles.  That is consistent with the one-sided cone picture.

### 2026-06-13: Detached Longer Runs

Started longer frontier probes in detached `screen` sessions:

```bash
screen -dmS step3_row317_30m \
  /bin/zsh USER_HOME/Desktop/Projects/collatz/working_data/run_step3_row317_30m.sh

screen -dmS step3_rows400_402_20m \
  /bin/zsh USER_HOME/Desktop/Projects/collatz/working_data/run_step3_rows400_402_20m.sh

screen -dmS step3_row485_20m \
  /bin/zsh USER_HOME/Desktop/Projects/collatz/working_data/run_step3_row485_20m.sh
```

Jobs:

| session | rows | scan | target | output |
|---|---|---|---|---|
| `step3_row317_30m` | $(317,200)$ | `38:46:30000000` | floor `>=0.2`, delay `<=0.35` | `working_data/step3_mass_delay_frontier_row317_30m_counter_seed2026061316.csv` |
| `step3_rows400_402_20m` | $(400,251)$, $(402,253)$ | `42:50:20000000` | floor `>=0.1`, delay `<=0.4` | `working_data/step3_mass_delay_frontier_rows400_402_20m_counter_seed2026061317.csv` |
| `step3_row485_20m` | $(485,306)$ | `44:52:20000000` | floor `>=0.05`, delay `<=0.4` | `working_data/step3_mass_delay_frontier_row485_20m_counter_seed2026061318.csv` |

Check status:

```bash
screen -ls
ps -axo pid,ppid,etime,command | rg 'step3_|probe_supply_mass_delay_frontier'
```

Check completed output:

```bash
cat working_data/step3_mass_delay_frontier_row317_30m_counter_seed2026061316.log
cat working_data/step3_mass_delay_frontier_rows400_402_20m_counter_seed2026061317.log
cat working_data/step3_mass_delay_frontier_row485_20m_counter_seed2026061318.log
```

Completed result:

| row | scan | matched | hits | top floor | min delay |
|---|---:|---:|---:|---:|---:|
| $(317,200)$ | `30000000` | `2006` | `0` | `0.230107` | `0.378415` |
| $(400,251)$ | `20000000` | `74` | `2` | `0.104442` | `0.312100` |
| $(402,253)$ | `20000000` | `109` | `15` | `0.137473` | `0.385535` |
| $(485,306)$ | `20000000` | `0` | `0` | `0.000000` | `0.000000` |

Read:

- Row $(317,200)$ still has no hits in the row-317 target region
  `floor >= 0.2`, delay `<= 0.35`; best frontier remains outside at
  floor `0.230107`, delay `0.378415`.
- Rows $(400,251)$ and $(402,253)$ do hit the deliberately weaker high-row
  target `floor >= 0.1`, delay `<= 0.4`.  This weak high-row target is too
  loose to be a structural separator.
- Row $(485,306)$ produced no matched windows in this scan; future row-485
  probes need a different supply strategy or much larger search.

### 2026-06-13: Affine Return-Budget Probe

Added `tools/probe_affine_return_budget.py` to score retained frontier CSVs by
exact affine return-budget diagnostics.

For a word $w$, the full-window affine map gives a fixed point $x_w^\*$.
The raw residual $x_0-x_w^\*$ is not by itself useful: in these near-return
rows it is essentially start-scale, so relative residual bits collapse to
zero.  The useful endpoint-budget observable is instead prefix amplification
relative to the final endpoint error.

Command:

```bash
uv run python tools/probe_affine_return_budget.py \
  --csv working_data/step3_mass_delay_frontier_row317_30m_counter_seed2026061316.csv \
  --csv working_data/step3_mass_delay_frontier_rows400_402_20m_counter_seed2026061317.csv \
  --top 12
```

Summary:

| set | count | floor max | delay min | terminal amp q50/max | amp range q50/max | signs |
|---|---:|---:|---:|---:|---:|---|
| frontier | `3` | `0.230107` | `0.312100` | `2.165/5.330` | `15.236/21.141` | `-:0 0:0 +:3` |
| top_floor | `60` | `0.230107` | `0.312100` | `1.874/11.555` | `13.705/22.618` | `-:0 0:0 +:60` |
| top_score | `60` | `0.230107` | `0.312100` | `1.832/11.555` | `13.762/21.141` | `-:0 0:0 +:60` |

Read:

- All retained supplied frontier/top records have the same residual sign:
  the supplied start is above the rational fixed point.
- Endpoint terminal error is small by construction, but prefix correction
  amplification can be large: top row-317 records show median/max terminal
  amplification around `5.330/10.127` bits, with range `8.872` bits.
- This suggests the return-budget layer may be better expressed as allowable
  amplification profile, not raw return bits or raw fixed-point residual.

### 2026-06-13: Progress-Streaming Longer Runs

After adding `--progress-every` to `tools/probe_supply_mass_delay_frontier.py`,
started larger detached `screen` jobs with streaming progress logs:

| session | rows | scan | progress | target | output |
|---|---|---:|---:|---|---|
| `step3_row317_100m` | $(317,200)$ | `100000000` | every `2000000` seeds | floor `>=0.2`, delay `<=0.35` | `working_data/step3_mass_delay_frontier_row317_100m_counter_seed2026061319.csv` |
| `step3_rows400_402_50m` | $(400,251)$, $(402,253)$ | `50000000` | every `2000000` seeds | floor `>=0.12`, delay `<=0.36` | `working_data/step3_mass_delay_frontier_rows400_402_50m_counter_seed2026061320.csv` |
| `step3_row485_100m` | $(485,306)$ | `100000000` | every `2000000` seeds | floor `>=0.05`, delay `<=0.4` | `working_data/step3_mass_delay_frontier_row485_100m_counter_seed2026061321.csv` |

Check sessions:

```bash
screen -ls
ps -axo pid,ppid,etime,command | rg 'step3_|probe_supply_mass_delay_frontier'
```

Check progress:

```bash
tail -f working_data/step3_mass_delay_frontier_row317_100m_counter_seed2026061319.log
tail -f working_data/step3_mass_delay_frontier_rows400_402_50m_counter_seed2026061320.log
tail -f working_data/step3_mass_delay_frontier_row485_100m_counter_seed2026061321.log
```

### 2026-06-14: Crash Recovery and Safer Probe Plan

The machine rebooted before the `100M`/`50M` progress jobs produced any output:

- `screen -ls` showed no active sessions after reboot.
- The three new long-run logs were still `0B`, so they likely died before the
  first `--progress-every 2000000` checkpoint.
- Completed earlier outputs are small summary files, not full trace dumps:
  `working_data/` is about `237M`, the completed Step 3 CSV/log files are
  kilobytes to tens of kilobytes, and the filesystem had about `231GiB` free.
- macOS diagnostics showed a reset report at `2026-06-14 08:55` with
  `btn_rst,finger_reset force_off`.  That points to a forced/manual power reset
  path rather than a Python disk-fill failure.
- A Chrome disk-write diagnostic appeared shortly after reboot; no Python/probe
  diagnostic report was found.

Restart policy:

1. Prefer one detached probe at a time, or at most two, until the machine is
   clearly stable under this workload.
2. Use smaller progress intervals (`--progress-every 100000`) so liveness is
   visible within minutes.
3. Wrap jobs with `/usr/bin/time -l` so logs include max resident set size and
   other resource statistics.
4. Keep the probes summary-only: retained frontier/top-score/top-floor records,
   not all sampled windows.

Implementation correction:

- The first restarted `10M` attempt revealed that
  `tools/probe_supply_mass_delay_frontier.py` was materializing sampled seeds
  before entering the scan loop.  A `10M` run reached roughly `1.2GB` RSS before
  the first progress line.
- Patched the frontier probe to stream sampled seeds.  The restarted process
  used roughly `75MB` RSS during active scanning.

Immediate signal target:

- Row $(317,200)$ remains the cleanest falsification target because the
  completed `30M` run found no record satisfying `floor >= 0.2` and
  `mass_delay <= 0.35`, while the best frontier reached floor `0.230107` only
  at delay `0.378415`.
- The next targeted run should map the boundary near that corner, not broaden
  indiscriminately.  A useful falsifier is still:

```text
floor >= 0.2 and mass_delay <= 0.35
```

- If this keeps failing, the stronger next observable is an endpoint-budget /
  Green-response hybrid rather than raw floor-delay alone: top retained words
  should be rescored by terminal-error amplification and Green-positive defect.

Started the first safer targeted restart:

| session | row | scan | progress | target | output |
|---|---|---:|---:|---|---|
| `step3_row317_10m_signal` | $(317,200)$ | `10000000` | every `100000` seeds | floor `>=0.2`, delay `<=0.35` | `working_data/step3_mass_delay_frontier_row317_10m_signal_seed2026061401.csv` |

Check progress:

```bash
screen -ls
ps -axo pid,ppid,%cpu,%mem,rss,etime,command | rg 'step3_|probe_supply_mass_delay_frontier'
tail -f working_data/step3_mass_delay_frontier_row317_10m_signal_seed2026061401.log
```

Completed result:

| row | scan | eligible | matched | frontier | hits | top floor | min delay | max RSS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $(317,200)$ | `10000000` | `4347` | `688` | `3` | `0` | `0.198117` | `0.389029` | `83312640` bytes |

Read:

- The safer streaming run completed in about `276s` and wrote a `50K` CSV.
- No record hit the target region `floor >= 0.2`, `mass_delay <= 0.35`.
- The frontier remained outside the target:
  - floor `0.198117`, delay `0.399904`;
  - floor `0.164952`, delay `0.391036`;
  - floor `0.164614`, delay `0.389029`.
- This is consistent with the row-317 `30M` run: supplied words can approach
  high floor, but remain delayed relative to the desired low-delay corner.

Next exploration step:

Move from floor/delay observation to exact AB-centered machinery on row
$(317,200)$:

1. verify the cyclic affine cocycle exactly matches $\rho/D_{n,u}$;
2. enumerate H2 defects around AB and compute exact active-well response;
3. test whether H2 responses admit a canonical Green kernel or only a bounded
   residual;
4. rescore the retained supplied frontier words in this exact cocycle/Green
   coordinate system.

### 2026-06-14: Exact Cocycle, Supplied Features, and H2 Heatmaps

Added exact AB/Green helpers in `collatz.ab_green`:

- exact normalized affine map $y \mapsto ay+c$;
- linear-time exact cyclic $\rho/D_{n,u}$ profile via the one-step recurrence;
- exact cocycle defect $\Delta_A(w)$;
- AB-active-well loss;
- H2 one-zero swap enumeration.

Verification:

```bash
uv run pytest tests/test_ab_green.py
uv run ruff check collatz/ab_green.py tests/test_ab_green.py \
  tools/probe_ab_green_cocycle.py tools/probe_ab_green_h2.py \
  tools/probe_ab_green_supplied_features.py tools/render_ab_green_visuals.py \
  tools/render_ab_green_h2_heatmap.py
```

Outputs:

| output | path |
|---|---|
| exact cocycle table | `working_data/ab_green_cocycle_row317_exact.csv` |
| supplied feature table | `working_data/ab_green_supplied_features_row317.csv` |
| H2 move table | `working_data/ab_green_h2_moves_row317.csv` |
| supplied floor-delay scatter | `working_data/ab_green_visuals/row_317_200_floor_delay.png` |
| supplied profile overlay | `working_data/ab_green_visuals/row_317_200_profiles.png` |
| supplied defect overlay | `working_data/ab_green_visuals/row_317_200_defects.png` |
| H2 global-loss heatmap | `working_data/ab_green_visuals/row_317_200_h2_floor_loss_heatmap.png` |
| H2 AB-active-loss heatmap | `working_data/ab_green_visuals/row_317_200_h2_active_loss_heatmap.png` |
| moving lower-envelope display | `working_data/ab_green_visuals/row_317_200_observable_display.png` |

H2 summary for row $(317,200)$:

| quantity | value |
|---|---:|
| H2 moves | `23400` |
| nonzero global floor loss | `23398` |
| nonzero AB-active-well loss | `11542` |
| max H2 floor-loss bits | `1.546520` |
| min positive H2 floor-loss bits | `0.003347` |
| fast-pass runtime | about `81s` |
| max RSS | about `120MB` |

Read:

- Exact cyclic cocycle coordinates match the existing $\rho/D_{n,u}$ indexing.
- AB-active-well loss is not the whole story: many H2 and supplied words have
  real global floor loss while the original AB active well is not the losing
  coordinate.
- The theorem-facing Green observable should therefore include a moving-well or
  lower-envelope term, not only response at the fixed AB active well.
- The H2 global-loss heatmap shows a strong cyclic band structure.  Local
  one-step swaps are the smallest H2 losses, while forward moves by a few
  positions along certain AB phases produce the largest H2 losses.
- The supplied high-floor words have global loss around `12.8` in additive
  coordinate log scale, much larger than their floor-loss bits, so comparing
  supplied words to H2 controls should use both multiplicative floor loss and
  exact additive lower-envelope defect.

Observable search update:

- The fixed AB-active-well scalar is too small a target.  The first diagnostic
  display shows many H2 moves with `active_loss_log2 = 0` but positive global
  lower-envelope loss.
- The moving lower-envelope observable is the right next scalar:

```math
\Lambda_A(w)=\min_j Y_A(j)-\min_j Y_w(j).
```

- For a Green approximation $R_G(\eta)$, the theorem-facing prediction should
  be the tropical/lower-envelope functional

```math
\Lambda_{A,G}(\eta)
  = \min_j Y_A(j)-\min_j\left(Y_A(j)+R_G(\eta)_j\right),
```

  not just $-R_G(\eta)$ at the original AB active coordinate.
- The next probe should fit or derive the Green response on a sampled/template
  H2 set and compare $\Lambda_{A,G}$ to exact $\Lambda_A$.

### 2026-06-14: H4 Superposition Falsification

Added `tools/probe_ab_green_h4_superposition.py` and
`tools/render_ab_green_h4_superposition.py` to test whether exact H4
lower-envelope loss is predicted by summing two exact H2 response vectors and
then applying the moving lower-envelope functional.

Command:

```bash
uv run python tools/probe_ab_green_h4_superposition.py \
  --row 317,200 \
  --samples 1000 \
  --seed 2026061501 \
  --csv working_data/ab_green_h4_superposition_row317_1k_seed2026061501.csv

uv run python tools/render_ab_green_h4_superposition.py \
  --csv working_data/ab_green_h4_superposition_row317_1k_seed2026061501.csv \
  --output working_data/ab_green_visuals/row_317_200_h4_superposition.png
```

Result:

| metric | value |
|---|---:|
| samples | `1000` |
| invalid/nonpositive predicted envelopes | `42` |
| predicted-well match rate | `0.926` |
| finite abs error q50/q90/max | `0.190936 / 1.148220 / 11.300525` bits |

Read:

- The moving lower-envelope observable is workable because it gives a direct
  falsification target for Green-style superposition.
- Naive exact-H2 superposition is not sufficient as a theorem statement:
  about `4.2%` of sampled H4 cases drove the predicted envelope nonpositive.
- Among finite predictions, the active well is usually predicted correctly, but
  lower-envelope loss is biased high with a long positive-error tail.
- The next refinement is an interaction/positivity correction:

```math
R_{12}\approx R_1+R_2+I_{12},
```

where $I_{12}$ should be template/locality controlled and should prevent
unphysical lower-envelope collapse.

### 2026-06-14: H4 Locality-Correction Feature Scan

Added two follow-up probes to test what information naive H2 superposition is
missing:

- `tools/probe_ab_green_h4_feature_scan.py`
- `tools/probe_ab_green_h4_context_windows.py`

Commands:

```bash
uv run python tools/probe_ab_green_h4_feature_scan.py \
  --row 317,200 \
  --h4-csv working_data/ab_green_h4_superposition_row317_1k_seed2026061501.csv \
  --high-error 1.0 \
  --well-radius 4 \
  --csv working_data/ab_green_h4_feature_scan_row317_1k_seed2026061501.csv

uv run python tools/probe_ab_green_h4_context_windows.py \
  --row 317,200 \
  --h4-csv working_data/ab_green_h4_superposition_row317_1k_seed2026061501.csv \
  --max-radius 8 \
  --min-count 8 \
  --high-error 1.0 \
  --csv working_data/ab_green_h4_context_windows_row317_1k_seed2026061501.csv

uv run python tools/render_ab_green_h4_feature_scan.py \
  --csv working_data/ab_green_h4_feature_scan_row317_1k_seed2026061501.csv \
  --output working_data/ab_green_visuals/row_317_200_h4_feature_scan.png
```

Feature-scan summary:

| status | count | mean abs error | mean correction at predicted well |
|---|---:|---:|---:|
| ordinary | `813` | `0.216642` | `0.143285` |
| high_error | `114` | `2.193391` | `2.197500` |
| invalid | `42` | nonfinite | nonfinite |
| well_miss | `31` | `0.324396` | `-0.433128` |

Top enriched feature buckets:

| feature | bucket | count | bad rate | mean abs error |
|---|---|---:|---:|---:|
| predicted floor margin | nonfinite | `42` | `1.000` | nonfinite |
| lowering overlap near predicted well | `5` | `13` | `0.846` | `0.764280` |
| lowering overlap near predicted well | `4` | `14` | `0.643` | `1.492239` |
| H2 well separation | `16-24` | `33` | `0.545` | `1.227190` |
| predicted floor margin | `0.5-0.75` | `19` | `0.474` | `1.704378` |

Context-window comb:

- Invalid predictions are strongly enriched by predicted-well context.  For
  example, radius-2 predicted-well context `11010` had `40` samples, `38`
  invalid predictions, and no finite high-error cases.
- Finite high-error cases appear in event-multiset and exact/predicted-well
  buckets rather than only in raw removed/inserted local templates.

Read:

- Local AB word context alone is not enough.  The missing state appears to be
  local context plus moving-well geometry plus overlap of the two H2 lowering
  cones.
- A theorem-facing correction should likely split into two parts:

```math
I_{12}=B_{12}+J_{12},
```

where $B_{12}$ is a positivity/barrier term preventing nonphysical lower-floor
collapse and $J_{12}$ is a finite overlap interaction controlled by the two H2
response shapes near the moving minimum.

- The next falsification target is to fit a simple barrier/overlap correction
  on H4 samples and check whether it reduces the high-error tail without
  destroying the ordinary cases.

Output visual:

- `working_data/ab_green_visuals/row_317_200_h4_feature_scan.png`
