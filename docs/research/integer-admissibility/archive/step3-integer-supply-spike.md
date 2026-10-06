# Step 3 Integer-Supply Spike

Date: 2026-06-13

Status: active append-style research log.

Forward pointer: the proof-sequence path that emerged from this log now lives
in `step3-closure-cocycle-proof-sequence.md`.  This file remains the
append-style historical log; the closure-cocycle note is the current
theorem-facing sequence.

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
| H4 correction-fit validation | `working_data/ab_green_visuals/row_317_200_h4_correction_fit_validation.png` |
| H4 row-scaling correction sanity | `working_data/ab_green_visuals/row_scaling_h4_correction_fit_seed2026061504.png` |
| H4 row-scaling through 2048 | `working_data/ab_green_visuals/row_scaling_h4_correction_fit_to_2048_seed2026061507.png` |
| integer-cone classifier, rows 233/317 | `working_data/ab_green_visuals/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.png` |
| integer-cone frontier, rows 233/317 | `working_data/ab_green_visuals/integer_cone_frontier_rows233_317_seed2026061514.png` |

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

### 2026-06-14: H4 Barrier/Overlap Correction Fit

Added:

- `tools/probe_ab_green_h4_correction_fit.py`
- `tools/render_ab_green_h4_correction_fit.py`

The correction fit is deliberately small and non-oracle.  It excludes the
diagnostic `correction_at_predicted_well_bits` from fitted features and uses
only structural quantities available from the superposed prediction geometry:
predicted loss, H2 loss sizes, predicted floor margin, floor fragility,
lowering-overlap counts near the predicted well, H2 well separation, event
distance to the predicted well, and cross separation.

Invalid/nonpositive predicted envelopes are treated separately as barrier
failures.  The finite correction model is:

```math
\widehat I_{12}
  = \beta_0+\sum_k \beta_k z_k,
```

where $z_k$ are standardized barrier/overlap features.  The corrected
lower-envelope prediction is

```math
\widehat\Lambda_{\text{corr}}
  = \max(0,\widehat\Lambda_{\text{H2-sum}}-\widehat I_{12}).
```

Cross-seed validation:

```bash
uv run python tools/probe_ab_green_h4_superposition.py \
  --row 317,200 \
  --samples 1000 \
  --seed 2026061503 \
  --csv working_data/ab_green_h4_superposition_row317_1k_seed2026061503.csv

uv run python tools/probe_ab_green_h4_feature_scan.py \
  --row 317,200 \
  --h4-csv working_data/ab_green_h4_superposition_row317_1k_seed2026061503.csv \
  --high-error 1.0 \
  --well-radius 4 \
  --csv working_data/ab_green_h4_feature_scan_row317_1k_seed2026061503.csv

uv run python tools/probe_ab_green_h4_correction_fit.py \
  --row 317,200 \
  --feature-csv working_data/ab_green_h4_feature_scan_row317_1k_seed2026061501.csv \
  --validation-feature-csv working_data/ab_green_h4_feature_scan_row317_1k_seed2026061503.csv \
  --ridge 1.0 \
  --high-error 1.0 \
  --csv working_data/ab_green_h4_correction_fit_row317_train1501_validate1503.csv

uv run python tools/render_ab_green_h4_correction_fit.py \
  --csv working_data/ab_green_h4_correction_fit_row317_train1501_validate1503.csv \
  --output working_data/ab_green_visuals/row_317_200_h4_correction_fit_validation.png
```

Second H4 sample summary:

| metric | value |
|---|---:|
| samples | `1000` |
| invalid/nonpositive predicted envelopes | `30` |
| predicted-well match rate | `0.942` |
| finite abs error q50/q90/max | `0.207669 / 1.005538 / 7.708346` bits |

Cross-seed finite validation result:

| metric | naive H2 sum | fitted correction |
|---|---:|---:|
| q50 absolute error | `0.207669` | `0.038171` |
| q90 absolute error | `1.005538` | `0.158692` |
| max absolute error | `7.708346` | `0.637148` |
| finite high-error cases, $\ge 1$ bit | `100` | `0` |

Read:

- The barrier/overlap channel is not merely descriptive on one random split.
  Training on seed `2026061501` and validating on seed `2026061503` gives a
  large held-out improvement.
- The finite correction appears low-dimensional in these samples: predicted
  loss, floor fragility, and lowering-overlap geometry explain most of the H4
  superposition error.
- The `30` validation invalid cases remain outside the finite correction model.
  They are the current empirical version of the barrier term $B_{12}$.
- This is still an empirical fit, not theorem machinery.  The next proof-facing
  step is to derive or bound the fitted correction from the exact affine
  recurrence / Green response rather than treating the coefficients as
  parameters.

Output visual:

- `working_data/ab_green_visuals/row_317_200_h4_correction_fit_validation.png`

### 2026-06-15: Integer-Cone Viability and Row-Scaling Sanity

Question:

```text
Does the integer-cone approach look viable if the right classifiers are found?
Do low rows have more complex interactions that smooth at higher rows?
```

Current answer:

- The integer-cone approach looks viable, but only if the classifier is built
  in Green/lower-envelope coordinates.  Hamming distance, raw local mismatch,
  and raw $\rho/D$ residuals do not expose the organized structure.
- The H4 correction result is the strongest evidence so far.  A small
  barrier/overlap classifier transfers across independent H4 samples and
  removes the finite high-error tail.  This means the complexity is structured,
  not arbitrary residual noise.
- The low-row smoothing question is subtler.  A quick row-scaling check does
  not show monotone raw smoothing by row length.  Invalid/barrier rates wobble
  across rows.  What is row-stable is the feature class: nonfinite predicted
  floor margins mark barrier cases, and finite high-error cases remain
  controlled by moving-well overlap geometry.

Row-scaling sanity commands:

```bash
uv run python tools/probe_ab_green_h4_superposition.py \
  --row 65,41 --samples 500 --seed 2026061504 \
  --csv working_data/ab_green_h4_superposition_row65_500_seed2026061504.csv

uv run python tools/probe_ab_green_h4_superposition.py \
  --row 130,82 --samples 500 --seed 2026061504 \
  --csv working_data/ab_green_h4_superposition_row130_500_seed2026061504.csv

uv run python tools/probe_ab_green_h4_superposition.py \
  --row 233,147 --samples 500 --seed 2026061504 \
  --csv working_data/ab_green_h4_superposition_row233_500_seed2026061504.csv

uv run python tools/probe_ab_green_h4_superposition.py \
  --row 317,200 --samples 500 --seed 2026061504 \
  --csv working_data/ab_green_h4_superposition_row317_500_seed2026061504.csv
```

Each row was then passed through `tools/probe_ab_green_h4_feature_scan.py`
and a same-row train/test split with
`tools/probe_ab_green_h4_correction_fit.py`.

Small-sample result:

| row | invalid/sample | high-error/sample | naive test q90 | fitted test q90 | fitted max | test high errors |
|---|---:|---:|---:|---:|---:|---:|
| $(65,41)$ | `24/500` | `46/500` | `0.727916` | `0.202957` | `0.401205` | `8 -> 0` |
| $(130,82)$ | `24/500` | `52/500` | `0.977019` | `0.167460` | `0.539881` | `12 -> 0` |
| $(233,147)$ | `34/500` | `56/500` | `1.086827` | `0.136173` | `0.573808` | `17 -> 0` |
| $(317,200)$ | `17/500` | `49/500` | `0.969644` | `0.147030` | `0.712074` | `14 -> 0` |

Read:

- The finite classifier works across all four rows in this small check.  That
  supports viability of a structured cone/classifier program.
- The row trend is not simply "larger row means fewer interactions."  Larger
  row may smooth the normalized geometry, but barrier events and finite
  interactions still occur.
- The theorem-facing simplification should therefore seek row-stable scaled
  features and inequalities, not assume that all interactions vanish at large
  $n$.
- A likely asymptotic statement is:

```text
after scaling by row length, supplied/AB-local source interactions lie in a
low-complexity Green cone with a finite barrier boundary and a smooth overlap
interior.
```

Output visual:

- `working_data/ab_green_visuals/row_scaling_h4_correction_fit_seed2026061504.png`

### 2026-06-15: Large-Row H4 Correction Check

The previous row-scaling check only reached row $(317,200)$, which is small
relative to the large-row cycle regime.  The updated working hypothesis is:

```text
the correction class is row-stable, but the rates, coefficients, and residual
tail may have real row-length asymptotics.
```

In particular, the right simplification is not "interactions vanish."  The
more plausible theorem shape is:

```text
after row scaling, Green-source interactions have a stable finite-dimensional
classifier, while the corrected residual tail shrinks or remains uniformly
bounded.
```

Exact arithmetic was feasible for random H4 samples at rows $(1024,646)$ and
$(2048,1292)$.  The commands streamed progress and wrote logs:

```bash
/usr/bin/time -l uv run python tools/probe_ab_green_h4_superposition.py \
  --row 1024,646 --samples 500 --seed 2026061507 --progress-every 50 \
  --csv working_data/ab_green_h4_superposition_row1024_500_seed2026061507.csv \
  2>&1 | tee working_data/ab_green_h4_superposition_row1024_500_seed2026061507.log

/usr/bin/time -l uv run python tools/probe_ab_green_h4_feature_scan.py \
  --row 1024,646 \
  --h4-csv working_data/ab_green_h4_superposition_row1024_500_seed2026061507.csv \
  --high-error 1.0 --well-radius 4 --progress-every 50 \
  --csv working_data/ab_green_h4_feature_scan_row1024_500_seed2026061507.csv \
  2>&1 | tee working_data/ab_green_h4_feature_scan_row1024_500_seed2026061507.log

/usr/bin/time -l uv run python tools/probe_ab_green_h4_superposition.py \
  --row 2048,1292 --samples 500 --seed 2026061507 --progress-every 50 \
  --csv working_data/ab_green_h4_superposition_row2048_500_seed2026061507.csv \
  2>&1 | tee working_data/ab_green_h4_superposition_row2048_500_seed2026061507.log

/usr/bin/time -l uv run python tools/probe_ab_green_h4_feature_scan.py \
  --row 2048,1292 \
  --h4-csv working_data/ab_green_h4_superposition_row2048_500_seed2026061507.csv \
  --high-error 1.0 --well-radius 4 --progress-every 50 \
  --csv working_data/ab_green_h4_feature_scan_row2048_500_seed2026061507.csv \
  2>&1 | tee working_data/ab_green_h4_feature_scan_row2048_500_seed2026061507.log
```

Runtime / memory:

| row | superposition runtime | feature-scan runtime | max RSS |
|---|---:|---:|---:|
| $(1024,646)$ | about `43.6s` | about `71.7s` | about `460MB` |
| $(2048,1292)$ | about `185.3s` | about `333.0s` | about `1.43GB` |

Large-row status and correction summary:

| row | invalid/sample | well-miss/sample | high-error/sample | naive test q90 | fitted test q90 | fitted max | test high errors |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(65,41)$ | `24/500` | `14/500` | `46/500` | `0.727916` | `0.202957` | `0.401205` | `8 -> 0` |
| $(130,82)$ | `24/500` | `13/500` | `52/500` | `0.977019` | `0.167460` | `0.539881` | `12 -> 0` |
| $(233,147)$ | `34/500` | `15/500` | `56/500` | `1.086827` | `0.136173` | `0.573808` | `17 -> 0` |
| $(317,200)$ | `17/500` | `24/500` | `49/500` | `0.969644` | `0.147030` | `0.712074` | `14 -> 0` |
| $(1024,646)$ | `16/500` | `59/500` | `53/500` | `0.874752` | `0.083763` | `0.406220` | `9 -> 0` |
| $(2048,1292)$ | `17/500` | `85/500` | `48/500` | `0.867568` | `0.130416` | `0.295905` | `8 -> 0` |

Read:

- These are still random H4 symbolic samples, not integer-supplied samples.
  They test the Green/interference law, not the integer cone directly.
- There may be a real row-length trend after correction.  The raw high-error
  rate does not vanish, but the fitted held-out q90 is lower at $(1024,646)$
  and $(2048,1292)$ than in the small-row checks.
- Well misses increase in this sample at large row.  This may mean that the
  moving-well classifier needs its own asymptotic treatment, separate from the
  finite lower-envelope error correction.
- The best theorem-shaped hypothesis is now:

```math
S_w\in C_{\text{int}}
\quad\Longrightarrow\quad
\min_j \bigl(Y_A(j)+R_A(S_w)(j)+B_w(j)+J_w(j)\bigr)
\le 2^{-c n+O(1)}\min_j Y_A(j),
```

where $B_w$ is a row-stable barrier boundary and $J_w$ is a row-scaled
overlap correction with uniformly small residual after classification.

Output visual:

- `working_data/ab_green_visuals/row_scaling_h4_correction_fit_to_2048_seed2026061507.png`

### 2026-06-15: One-Pass Model Probe and Long-Run Queue

The two-pass `H4 superposition -> feature scan -> correction fit` workflow was
useful for discovering the classifier, but it is wasteful for long-row data.
The current hypothesis should be probed directly in one pass.

Added:

- `tools/probe_ab_green_h4_model.py`

This probe samples H4 moves and writes model-facing observables directly:

- exact lower-envelope loss;
- naive H2-sum lower-envelope loss;
- invalid/barrier status;
- exact and predicted moving wells;
- H2 well separation;
- event-to-well and cross-separation distances;
- lowering-overlap counts near the predicted well;
- floor margin and fragility;
- diagnostic correction at the predicted well;
- oracle-corrected residual for auditing the model class.

For large random rows the H2 response cache is disabled by default, because
sampled H2 moves rarely repeat and cached Fraction vectors create unnecessary
memory pressure.

Six-hour queue:

```bash
screen -dmS h4_model_large_rows_20260615 \
  /bin/zsh working_data/run_h4_model_large_rows_20260615.zsh
```

Script:

- `working_data/run_h4_model_large_rows_20260615.zsh`

Rows:

| row | samples | output CSV | log |
|---|---:|---|---|
| $(1024,646)$ | `3000` | `working_data/ab_green_h4_model_row1024_3000_seed2026061511.csv` | `working_data/ab_green_h4_model_row1024_3000_seed2026061511.log` |
| $(2048,1292)$ | `2000` | `working_data/ab_green_h4_model_row2048_2000_seed2026061511.csv` | `working_data/ab_green_h4_model_row2048_2000_seed2026061511.log` |
| $(4096,2584)$ | `1000` | `working_data/ab_green_h4_model_row4096_1000_seed2026061511.csv` | `working_data/ab_green_h4_model_row4096_1000_seed2026061511.log` |
| $(8192,5168)$ | `250` | `working_data/ab_green_h4_model_row8192_250_seed2026061511.csv` | `working_data/ab_green_h4_model_row8192_250_seed2026061511.log` |

Status check:

```bash
screen -ls
tail -f working_data/ab_green_h4_model_row1024_3000_seed2026061511.log
```

Design:

- run rows sequentially, not in parallel;
- disable H2 response caching with `--response-cache-limit 0`;
- stream progress every `25-250` samples depending on row;
- use exact arithmetic but avoid writing huge word integers;
- keep outputs in `working_data/`.

The goal of this queue is not to fit another empirical model.  It is to gather
large-row evidence for the theorem-facing hypothesis:

```text
barrier cases form a finite boundary, while finite H4 interaction errors are
controlled by row-scaled moving-well overlap coordinates whose residual tail
shrinks or stays uniformly bounded.
```

### 2026-06-15: Pivot Back to Integer-Cone Classification

Correction:

```text
The large-row H4 queue is symbolic model-law work.  It is useful background,
but it is not the integer-cone spike itself.
```

The real Step 3 issue is supplied integer words.  The symbolic H4 screen job
was left running in the background, and the active spike pivoted back to
integer-cone classification.

Added:

- `tools/probe_integer_cone_classifier.py`
- `tools/render_integer_cone_classifier.py`

The classifier probe reads word-preserved supplied CSVs, generates symbolic
controls at the same rows, and scores all words in:

- AB floor / weighted loss;
- mass-delay and cumulative-mass displacement;
- Hercher local-minimum coordinates;
- cyclic AB-necklace distance;
- exact AB/Green lower-envelope loss;
- moving-well distance and defect-shape summaries.

First easy-control run:

```bash
uv run python tools/probe_integer_cone_classifier.py \
  --supplied-csv working_data/step3_spike0_forward_row233_200k_seed2026061306.csv \
  --supplied-csv working_data/step3_spike0_recovered_row317_500k_word_seed2026061310.csv \
  --supplied-csv working_data/step3_mass_delay_frontier_row317_10m_signal_seed2026061401.csv \
  --supplied-csv working_data/step3_mass_delay_frontier_rows233_317_500k_seed2026061312.csv \
  --control-samples 1200 \
  --control-retain 120 \
  --control-depth 32 \
  --control-depth 64 \
  --top 20 \
  --seed 2026061512 \
  --csv working_data/integer_cone_classifier_rows233_317_seed2026061512.csv
```

This showed that AB distance separated almost perfectly, which is not the
desired theorem target.  The controls were too easy: supplied words are much
farther from the AB necklace than ordinary AB-local random controls.

Harder-control run:

```bash
uv run python tools/probe_integer_cone_classifier.py \
  --supplied-csv working_data/step3_spike0_forward_row233_200k_seed2026061306.csv \
  --supplied-csv working_data/step3_spike0_recovered_row317_500k_word_seed2026061310.csv \
  --supplied-csv working_data/step3_mass_delay_frontier_row317_10m_signal_seed2026061401.csv \
  --supplied-csv working_data/step3_mass_delay_frontier_rows233_317_500k_seed2026061312.csv \
  --control-samples 400 \
  --control-retain 40 \
  --control-depth 32 \
  --control-depth 64 \
  --matched-controls-per-supplied 1 \
  --cyclic-matched-controls-per-supplied 1 \
  --cyclic-match-tolerance 4 \
  --cyclic-match-attempts 2500 \
  --top 20 \
  --seed 2026061514 \
  --csv working_data/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.csv

uv run python tools/render_integer_cone_classifier.py \
  --csv working_data/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.csv \
  --output working_data/ab_green_visuals/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.png
```

Against cyclic-AB-distance-matched controls, AB distance is neutralized:

| feature | supplied direction | AUC |
|---|---|---:|
| `ab_hamming_fraction` | lower | `0.503` |
| `ab_weighted_cost` | lower | `0.519` |

The best remaining univariate signals are moderate:

| feature | supplied direction | AUC |
|---|---|---:|
| `floor_ratio` | higher | `0.647` |
| `green_floor_loss_bits` | lower | `0.647` |
| `mass_linf` | lower | `0.647` |
| `green_min_defect_log2_abs` | lower | `0.644` |
| `hercher_load` | higher | `0.630` |
| `mass_delay` | lower | `0.623` |
| `local_minima_fraction` | higher | `0.623` |
| `green_well_distance_fraction` | lower | `0.605` |

Read:

- Supplied words are not generic far-from-AB words.  At matched cyclic AB
  distance, supplied words have higher floor and lower Green/mass loss than
  random fixed-row words.
- Therefore the integer cone is not simply the "bad" cone.  It appears to be
  a structured middle sheet:

```text
AB-local high-floor cone
  -> best floor / lowest loss, but not integer-supplied at scale
integer-supplied cone
  -> far from AB necklace, but partially repairs floor/loss
generic far fixed-row cone
  -> lower floor / larger Green and mass loss
```

- The theorem target should be a frontier exclusion, not a one-scalar
  supplied-vs-random classifier:

```text
integer supply may improve over generic far words, but cannot enter the
AB-local high-floor / low-Green-loss cone.
```

Next integer-cone work:

1. build a two- or three-coordinate frontier classifier using cyclic AB
   distance, Green floor loss, and mass delay;
2. generate more word-preserved supplied records targeting high floor and low
   Green/mass loss;
3. search specifically for supplied counterexamples that enter the AB-local
   high-floor cone at matched row.

Output visual:

- `working_data/ab_green_visuals/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.png`

### 2026-06-15: Six-Dimensional Frontier Test

AB distance is not the metric.  It is only a conditioning / nuisance variable:
it prevents a false theorem of the form "far from AB implies floor loss."

H4 is also not the integer-cone driver.  It is symbolic microscope work for
understanding the Green lower-envelope interaction law.  The integer-cone
driver is:

```text
positive integer supply + endpoint near-return
  -> restricted forward-causal source cone
  -> exclusion from the AB-local high-floor / low-Green-loss frontier.
```

The current candidate dimensions to test together are:

1. AB floor ratio;
2. moving lower-envelope / Green floor loss;
3. mass displacement, especially mass delay and mass L1;
4. endpoint return quality, reported for supplied words as $Q$;
5. local-minimum / Hercher pressure;
6. moving-well geometry.

Added:

- `tools/probe_integer_cone_frontier.py`
- `tools/render_integer_cone_frontier.py`

Command:

```bash
uv run python tools/probe_integer_cone_frontier.py \
  --classifier-csv working_data/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.csv \
  --control-group ab_local_top_floor \
  --control-group cyclic_matched \
  --distance-tolerance 0.03 \
  --top 20 \
  --csv working_data/integer_cone_frontier_rows233_317_seed2026061514.csv

uv run python tools/render_integer_cone_frontier.py \
  --csv working_data/integer_cone_frontier_rows233_317_seed2026061514.csv \
  --output working_data/ab_green_visuals/integer_cone_frontier_rows233_317_seed2026061514.png
```

Frontier summary:

| control group | supplied count | dominated | joint min q50/top | joint mean q50/top | floor pct q50/top |
|---|---:|---:|---:|---:|---:|
| AB-local top-floor controls | `169` | `169` | `0.000 / 0.400` | `0.118 / 0.580` | `0.000 / 0.700` |
| cyclic-distance-matched controls | `169` | `133` | `0.333 / 0.886` | `0.537 / 0.968` | `0.552 / 1.000` |

Interpretation:

- No current supplied word enters the AB-local top-floor / low-loss frontier.
  Every supplied word is dominated by some AB-local top-floor control in floor
  and core costs.
- Against cyclic-distance-matched controls, supplied words often score very
  well jointly, and some are not dominated.  This confirms that supplied words
  are not generic far-from-AB words.
- The integer cone currently looks like a structured middle sheet: it repairs
  far-word damage, but remains excluded from the AB-local optimum frontier.
- Endpoint return is not comparable for symbolic controls, so it is used as a
  supplied-word stress coordinate.  The strongest supplied frontier candidates
  here have $Q\approx 7.1$ to $7.6$ bits.

Working theorem target:

```text
At fixed row and endpoint-return quality, positive integer supply cannot enter
the AB-local high-floor / low-Green-loss / low-mass-delay frontier.
```

Equivalently, seek a separating inequality of the form:

```math
\mathcal F_n(w)
  =
  a\,\Lambda_A(w)
  + b\,D_{\text{mass}}(w)
  + c\,W_{\text{move}}(w)
  + d\,P_{\text{Hercher}}(w)
  - e\,\log F(w)
  \ge \epsilon(n,Q,\text{scale})
```

for integer-supplied near-return words, where $\Lambda_A$ is moving
lower-envelope loss and $F(w)$ is AB floor ratio.

Next:

- generate more word-preserved supplied records aimed directly at high floor
  and low Green/mass loss;
- run the six-dimensional frontier probe on the larger supplied set;
- treat a supplied word entering the AB-local frontier as the primary
  falsifier.

Output visual:

- `working_data/ab_green_visuals/integer_cone_frontier_rows233_317_seed2026061514.png`

### 2026-06-15: Frontier-Directed Supplied Green Scanner

Added `tools/probe_supply_green_frontier.py` to search integer-supplied
near-return windows directly against the current cone hypothesis.  This is not
an AB-distance scan; AB distance is only background conditioning.  The retained
observables are:

1. AB floor ratio;
2. exact Green floor loss;
3. exact Green active-well loss and minimum defect;
4. moving-well distance;
5. mass delay, mass L1, mass Linf, and boost;
6. endpoint return quality and local-minimum / Hercher pressure inherited from
   the trace-floor candidate.

The first tiny smoke pass used the wrong scale band (`38:40`) and found no
row-length eligible excursions.  The corrected tuning pass used the same
scale band as the earlier successful row-317 supply scans:

```bash
/usr/bin/time -l uv run python tools/probe_supply_green_frontier.py \
  --row 317,200 \
  --scan 38:46:2000000 \
  --max-steps 3200 \
  --floor-bits 24 \
  --min-floor 0.16 \
  --max-green-loss 5.5 \
  --max-delay 0.42 \
  --progress-every 200000 \
  --top 20 \
  --seed 2026061517 \
  --csv working_data/supply_green_frontier_row317_2m_seed2026061517.csv
```

Result:

| row | seen | eligible | matched | frontier | top floor | top joint | max RSS |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(317,200)$ | `2000000` | `909` | `135` | `7` | `0.216272` | `0.053787` | `79331328` bytes |

Top joint supplied point:

| floor | Green loss | mass delay | well-distance fraction | joint | $Q$ | $m$ |
|---:|---:|---:|---:|---:|---:|---:|
| `0.216272` | `2.209084` | `0.368029` | `0.075710` | `0.053787` | `7.584` | `78` |

Read:

- The new scanner is working and still compact in memory.
- The best row-317 supplied point improves floor and Green/well geometry, but
  remains outside the hard low-delay target `floor >= 0.2`,
  `Green loss <= 2.5`, `mass_delay <= 0.35`.
- This is exactly the next falsification corner: high floor plus low Green
  loss is achievable in supply, but low mass delay may remain the obstruction.

Started a larger detached row-317 run:

```bash
screen -dmS supply_green_row317_30m_20260615 \
  /bin/zsh working_data/run_supply_green_frontier_row317_30m_seed2026061518.zsh
```

Job record:

| session | row | scan | progress | target | log | output |
|---|---|---:|---:|---|---|---|
| `supply_green_row317_30m_20260615` | $(317,200)$ | `30000000` | every `250000` seeds | floor `>=0.2`, Green loss `<=2.5`, delay `<=0.35` | `working_data/supply_green_frontier_row317_30m_seed2026061518.log` | `working_data/supply_green_frontier_row317_30m_seed2026061518.csv` |

Check status:

```bash
screen -ls
ps -axo pid,ppid,%cpu,%mem,rss,etime,command | rg 'supply_green|probe_supply_green_frontier'
tail -f working_data/supply_green_frontier_row317_30m_seed2026061518.log
```

First checkpoint:

| seen | eligible | matched | top floor | top joint | rate | ETA |
|---:|---:|---:|---:|---:|---:|---:|
| `250000 / 30000000` | `110` | `2` | `0.047564` | `0.007225` | `38059/s` | `13.0m` |

### 2026-06-15: Broad-to-Sharp Exploration Strategy

The exploration should stay broad in mechanisms but sharp in falsifiers.  The
working objective is not to find a simple forbidden symbolic language; it is to
find a certificate functional that all positive integer-supplied near-return
words must pay.

Plan:

1. Use falsifier-shaped data, not averages: retain records closest to the
   forbidden corner `high floor / low Green loss / low mass delay`.
2. Search sparse certificates first, especially two- and three-term functionals
   of the form `cost - floor`, where cost uses Green loss, mass delay, mass L1,
   and moving-well distance.
3. Compare supplied records against both AB-local top-floor controls and
   cyclic-distance-matched controls.  The desired signature is:
   - AB-local controls beat supplied records strongly;
   - supplied records are comparable to or better than cyclic-matched controls.
4. In parallel, derive the elementary affine endpoint-budget identity and
   express Green loss as a source-response cost.  The first theorem candidate
   is a transport-style inequality:

```math
\Lambda_G(w) + aD_{\text{mass}}(w)
  \ge \phi(F(w),Q(w))
```

5. Test row scaling early.  Row 317 remains the clean falsifier, but row 233
   and rows 400/402 should be used to see whether the frontier sharpens or
   smooths with row length.

### 2026-06-15: Row 317 30M Green Frontier Result

The detached row-317 run completed cleanly:

| row | seen | eligible | matched | frontier | top floor | top joint | max RSS | runtime |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $(317,200)$ | `30000000` | `13284` | `1728` | `21` | `0.209646` | `0.048658` | `91275264` bytes | `834.70s` |

No record hit the target corner:

```text
floor >= 0.2, Green loss <= 2.5, mass_delay <= 0.35
```

Best retained records:

| type | floor | Green loss | mass delay | well distance | joint | $Q$ | $m$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| best floor / joint | `0.209646` | `2.253973` | `0.431077` | `0.192429` | `0.048658` | `7.584` | `75` |
| best delay among retained | `0.191374` | `2.385530` | `0.360586` | `0.280757` | `0.043618` | `7.584` | `75` |

Read:

- The high-floor supplied candidate has acceptable Green loss but pays too much
  mass delay.
- The best-delay retained candidate is close to the delay threshold but falls
  below floor `0.2`.
- This reinforces the current best mechanism guess: Green loss alone is not
  the obstruction; Green plus transport/delay is.

Output:

- `working_data/supply_green_frontier_row317_30m_seed2026061518.csv`
- `working_data/supply_green_frontier_row317_30m_seed2026061518.log`

### 2026-06-15: Sparse Certificate Scan

Added:

- `tools/probe_integer_cone_certificate.py`
- `tools/render_integer_cone_certificate.py`

Command:

```bash
uv run python tools/probe_integer_cone_certificate.py \
  --supplied-csv working_data/supply_green_frontier_row317_30m_seed2026061518.csv \
  --control-csv working_data/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.csv \
  --row 317,200 \
  --min-floor 0.15 \
  --max-support 3 \
  --top 5 \
  --csv working_data/integer_cone_certificate_row317_30m_seed2026061518.csv
```

Key results:

| floor band | control group | simple certificate | gap | read |
|---|---|---|---:|---|
| `floor >= 0.15` | AB-local top-floor | `0.1 Green + delay - floor` | `0.409959` | AB-local controls strongly beat supplied records |
| `floor >= 0.15` | cyclic matched | `0.5 delay + 0.25 well - floor` | `-0.006572` | supplied is roughly tied / slightly better |
| `floor >= 0.2` | AB-local top-floor | `delay - floor` | `0.350430` | high-floor supplied records pay clear delay cost |
| `floor >= 0.2` | AB-local top-floor | `0.1 Green + delay - floor` | `0.449024` | Green plus delay strengthens separation |

Interpretation:

- The desired middle-sheet signature appears in this first scan: supplied
  records are not merely bad random words, but they remain separated from
  AB-local top-floor controls by sparse Green/delay certificates.
- The most theorem-facing observable is currently:

```math
0.1\,\Lambda_G(w) + D_{\text{mass}}(w) - F(w)
```

  as an empirical certificate, not because the constants are meaningful yet,
  but because the functional has the right support and separation behavior.
- The next probe should test this same sparse certificate without refitting on
  row 233 and rows 400/402.

Output visual:

- `working_data/ab_green_visuals/integer_cone_certificate_row317_30m_seed2026061518.png`

### 2026-06-15: First No-Refit Row-233 Transfer Check

Ran the same sparse-certificate scan on row $(233,147)$ using the already
scored classifier table:

```bash
uv run python tools/probe_integer_cone_certificate.py \
  --supplied-csv working_data/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.csv \
  --control-csv working_data/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.csv \
  --row 233,147 \
  --min-floor 0.15 \
  --max-support 3 \
  --top 4 \
  --csv working_data/integer_cone_certificate_row233_seed2026061518.csv
```

Result:

| control group | simple certificate | gap | read |
|---|---|---:|---|
| AB-local top-floor | `delay - floor` | `0.174524` | positive but weaker separation than row 317 |
| AB-local top-floor | `0.1 Green + delay - floor` | `0.225167` | Green plus delay still improves separation |
| cyclic matched | `well - floor` | `0.009300` | cyclic controls are roughly tied with supplied |
| cyclic matched | `delay + well - floor` | `0.036720` | low-row matched controls can slightly beat supplied |

Read:

- Row 233 partially transfers the row-317 certificate: AB-local controls remain
  better than supplied records under sparse Green/delay costs.
- The middle-sheet signature is less clean at row 233 because cyclic-matched
  controls are roughly tied or slightly better.  This is consistent with the
  possibility that lower rows have more complex interactions, while higher rows
  may smooth toward the integer-frontier mechanism.
- The next transfer test should use rows 400/402, preferably with fresh
  Green-frontier supplied scans rather than only the older mass-delay retained
  records.

Output:

- `working_data/integer_cone_certificate_row233_seed2026061518.csv`
- `working_data/ab_green_visuals/integer_cone_certificate_row233_seed2026061518.png`

### 2026-06-15: Higher-Row Smoothing Push

The middle sheet is the most complex observed case: integer supply is not
random noise, but it is also not captured by a simple symbolic exclusion.  A
plausible next hope is row smoothing: low rows may have residue-level
interactions and accidental local structure, while larger rows may expose a
cleaner Green/delay frontier.

Priority:

1. push rows $(400,251)$ and $(402,253)$ with the Green-frontier scanner;
2. defer row $(485,306)$ until the supply strategy changes, because the prior
   `20M` mass-delay scan found no matched windows;
3. compare the high-row retained frontiers against the row-317 sparse
   certificate without changing the functional first.

Tuning run:

```bash
/usr/bin/time -l uv run python tools/probe_supply_green_frontier.py \
  --row 400,251 \
  --row 402,253 \
  --scan 42:50:2000000 \
  --max-steps 4200 \
  --floor-bits 28 \
  --min-floor 0.1 \
  --max-green-loss 3.0 \
  --max-delay 0.36 \
  --progress-every 250000 \
  --top 20 \
  --seed 2026061519 \
  --csv working_data/supply_green_frontier_rows400_402_2m_seed2026061519.csv
```

Result:

| row | seen | eligible | matched | frontier | top floor | top joint | max RSS | runtime |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $(400,251)$ | `2000000` | `42` | `13` | `3` | `0.060399` | `0.009892` | `80920576` bytes | `104.79s` total |
| $(402,253)$ | `2000000` | `49` | `0` | `0` | `0.000000` | `0.000000` | same run | same run |

Read:

- The high-row scanner is stable in memory and runtime.
- Rows 400/402 are sparse enough that larger samples are required.
- The row-400 tuning records have high Green loss (`~4.05` at top floor), so
  the high-row question is whether larger supply can find the lower-Green
  frontier seen at row 317 or whether the middle sheet stays high-loss.

Started detached run:

```bash
screen -dmS supply_green_rows400_402_30m_20260615 \
  /bin/zsh working_data/run_supply_green_frontier_rows400_402_30m_seed2026061520.zsh
```

Job record:

| session | rows | scan | progress | target | log | output |
|---|---|---:|---:|---|---|---|
| `supply_green_rows400_402_30m_20260615` | $(400,251)$, $(402,253)$ | `30000000` each | every `500000` seeds | floor `>=0.1`, Green loss `<=3.5`, delay `<=0.36` | `working_data/supply_green_frontier_rows400_402_30m_seed2026061520.log` | `working_data/supply_green_frontier_rows400_402_30m_seed2026061520.csv` |

Check status:

```bash
screen -ls
ps -axo pid,ppid,%cpu,%mem,rss,etime,command | rg 'supply_green|probe_supply_green_frontier'
tail -f working_data/supply_green_frontier_rows400_402_30m_seed2026061520.log
```

First checkpoint:

| row | seen | eligible | matched | top floor | top joint | rate | ETA |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(400,251)$ | `500000 / 30000000` | `14` | `3` | `0.066282` | `0.011609` | `37804/s` | `13.0m` |

### 2026-06-15: High-Row Correction and Word-First Cylinder Probe

The row-400/402 run completed, but it exposed a row-selection issue for
cycle-relevant endpoint pressure:

| row | seen | eligible | matched | frontier | top floor | top joint | endpoint read |
|---|---:|---:|---:|---:|---:|---:|---|
| $(400,251)$ | `30000000` | `669` | `164` | `4` | `0.136910` | `0.029125` | poor, $Q\approx -1.813$ |
| $(402,253)$ | `30000000` | `606` | `110` | `4` | `0.155329` | `0.034032` | poor, $Q\approx -0.009$ |

These are useful generic high-row supplied-window samples, but they are not
the right high rows for near-cycle pressure.  The correct high-row endpoint
tests should use small positive

```math
\Delta(n,u)=n-u\log_2 3.
```

Good positive rows in the current range include
$(401,253)$, $(485,306)$, $(970,612)$, $(1539,971)$, and
$(2593,1636)$.  Rows such as $(1054,665)$ have the wrong sign, and rows like
$(4096,2584)$ are large but not endpoint-sharp.

Blind forward scans with endpoint filters are too sparse at these rows:

- $(400,251)$ with $Q\ge2$ over `2M` seeds found no matches;
- $(401,253)$ with $Q\ge0$ over `2M` seeds found no matches;
- simple forward/reverse beams reached partial depths but did not produce
  full high-row, endpoint-sharp words.

So the sharper adversarial route is word-first:

1. choose a dangerous symbolic word, using AB-local swaps or fixed-row random
   controls;
2. compute its exact parity-cylinder residue $r_w \pmod {2^n}$;
3. compute the rational affine fixed point
   $x_w^\ast=\rho(w)/(2^n-3^u)$;
4. choose the nearest visible integer lift $x=r_w+2^n t$;
5. score that integer placement with floor, Green loss, mass delay, well
   displacement, and endpoint quality $Q$.

Added:

- `tools/probe_word_cylinder_frontier.py`

Pilot command:

```bash
uv run python tools/probe_word_cylinder_frontier.py \
  --row 401,253 \
  --row 485,306 \
  --samples-per-depth 200 \
  --swap-depth 1 \
  --swap-depth 2 \
  --swap-depth 4 \
  --random-samples 100 \
  --floor-bits 60 \
  --radius 4 \
  --progress-every 200 \
  --top 12 \
  --seed 2026061528 \
  --csv working_data/word_cylinder_frontier_rows401_485_pilot_seed2026061528.csv
```

Pilot result:

| row | unique retained | $Q_{\min}$ | $Q_{\text{med}}$ | $Q_{\max}$ | floor range | Green range | delay range |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(401,253)$ | `23` | `8.326453` | `8.326453` | `8.326453` | `0.643..1.000` | `0.000..0.638` | `0.000..0.185` |
| $(485,306)$ | `16` | `9.933314` | `9.933314` | `9.933314` | `0.961..1.000` | `0.000..0.057` | `0.000..0.023` |

Initial visual:

- `working_data/ab_green_visuals/word_cylinder_frontier_pilot_rows401_2593.png`

Important read:

- The endpoint quality in this placement is mostly row-controlled, not
  word-controlled.  In the current positive-near-neutral cases it matches

```math
Q_{\text{row}}
  \approx -\log_2\left(\frac{2^n-3^u}{3^u}\right)
  = -\log_2(2^{\Delta(n,u)}-1).
```

- This is not a bug; it says the nearest positive integer cylinder lift is far
  above the rational fixed point in these AB-local examples.  For AB itself,
  the pilot saw:

| row | start bits | fixed-point bits | $Q_{\text{row}}$ |
|---|---:|---:|---:|
| $(401,253)$ | `399.56` | `14.67` | `8.326` |
| $(485,306)$ | `482.06` | `16.55` | `9.933` |

- Therefore the integer-frontier problem naturally splits:
  1. Green/mass/floor classify the dangerous symbolic words;
  2. exact residue/cokernel arithmetic must explain why modest row-level
     near-return does not become actual closure.

This is a better falsifier than blind seed sampling because it directly asks
whether high-floor symbolic danger can be placed in the integer cylinder near
the cycle fixed point.  Early answer: the symbolic danger survives as
Green/mass structure, but integer placement appears dominated by a row-level
endpoint ceiling unless exact divisibility occurs.

Started detached high-row trend run:

```bash
screen -dmS word_cylinder_high_rows_2026061533 \
  /bin/zsh working_data/run_word_cylinder_frontier_high_rows_seed2026061533.zsh
```

Job record:

| session | rows | generated words per row | progress | log | output |
|---|---|---:|---:|---|---|
| `word_cylinder_high_rows_2026061533` | $(401,253)$, $(485,306)$, $(970,612)$, $(1539,971)$, $(2593,1636)$ | `42001` | every `5000` words | `working_data/word_cylinder_frontier_high_rows_seed2026061533.log` | `working_data/word_cylinder_frontier_high_rows_seed2026061533.csv` |

Status command:

```bash
screen -ls
tail -f working_data/word_cylinder_frontier_high_rows_seed2026061533.log
```

First checkpoint:

| row | seen | unique | scored | frontier | top $Q$ | top floor | rate | ETA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $(401,253)$ | `5000 / 42001` | `4694` | `4693` | `4` | `8.326` | `1.000000` | `135.5/s` | `4.5m` |

### 2026-06-15: Supply-Starvation Alternative

The word-first cylinder probe sharpens a possible alternative obstruction:
integer supply may simply fail to enter the return windows where a Green/mass
floor-loss theory would become decisive.

This should be treated as a theorem-facing branch, not a confusion:

1. symbolic admissibility: a high-floor word exists in the fixed row;
2. one-sided cylinder supply: some integer $x\equiv r_w\pmod {2^n}$ realizes
   the word above a chosen floor;
3. endpoint supply: the best visible lift has high enough return quality $Q$;
4. two-sided supply: the word embeds in a longer positive excursion with
   compatible incoming and outgoing context;
5. closure supply: exact divisibility/cokernel conditions turn the rational
   fixed point into an integer cycle.

Current evidence suggests a suppressor ladder:

- layers 1--2 are generous: every parity word has a residue cylinder, and the
  word-first probe can place AB-local danger at visible scale;
- layer 3 is row-controlled in the first pilots:

```math
Q_{\text{best visible lift}}
  \approx -\log_2\left(\frac{2^n-3^u}{3^u}\right);
```

- layer 4 is still mostly unknown and may be where actual forward trajectory
  supply disappears;
- layer 5 already looks closed by prior divisibility/distribution work, unless
  a non-random special structure is found.

This gives two compatible proof routes:

- Green/mass route: prove high-floor symbolic danger pays a transport/Green
  cost before it can be supplied;
- supply-starvation route: prove actual integer trajectories never reach the
  high-floor, high-$Q$, low-cost cone where symbolic danger would matter.

Next falsifiers:

1. best-cyclic-root placement: score every cyclic root of top symbolic words,
   not only the generated root;
2. two-sided cylinder visibility: require predecessor and continuation context
   around the word-first lift;
3. attrition table: symbolic candidate count $\to$ one-sided cylinder
   placement $\to$ high-$Q$ placement $\to$ two-sided supplied placement;
4. compare these attrition rates across the positive near-neutral rows
   $(401,253)$, $(485,306)$, $(970,612)$, $(1539,971)$, and $(2593,1636)$.

### 2026-06-15: Prior Cylinder-Program Audit

A check through existing notes and `working_data/` shows that the
supply-starvation idea was already substantially probed, but under the
"integer cylinder program" language rather than the current Green/frontier
language.

Most relevant prior notes/data:

- `docs/research/integer-tree-cylinder-program.md`
- `docs/research/cylinder-program-session-summary.md`
- `data/integer_cylinder_program_summary.json`
- `working_data/two_sided_cylinder_lift_317_184_H6_30k_seed20260605.md`
- `working_data/two_sided_cylinder_lift_317_190_H6_50k_seed20260605.md`
- `working_data/cylinder_residue_supply_h6_named_1k_controls_seed20260605.md`
- `working_data/cylinder_visibility_bias_317_184_floor12_30k_sym2k_seed202606062.md`
- `working_data/cylinder_visibility_bias_317_190_floor12_50k_sym2k_seed202606063.md`
- `working_data/cylinder_integer_bias_danger_317_184_30k_seed202606062.md`
- `working_data/cylinder_integer_bias_danger_317_190_50k_seed202606063.md`
- `working_data/cylinder_scale_cap_tail_317_190_10k_controls_seed20260607.md`

What was already learned:

1. **One-sided prefix continuation failed.**  Lifted outgoing prefix cylinders
   did not produce unusually rich forward continuation when tested directly.
   A one-sided prefix is too weak.

2. **Two-sided Haar-rooted cylinders gave real lift.**  At row $(317,190)$,
   H6/H10 rooted cylinders had integer-vs-symbolic lift up to `2016.6x`; at
   row $(317,184)$, lift reached `1058.7x`.

3. **Raw algebraic residue supply did not explain the lift.**  The common-box
   residue count was mostly determined by incoming odd-bit count.  The
   matched-incoming-ones percentile was not elevated, so root-residue count
   alone was a negative control.

4. **Same-cylinder integer bias was positive.**  After conditioning on the
   same rooted cylinder, integer completions still differed from symbolic
   completions.  Example row $(317,190)$:
   `in=100000 -> out=1100101010` had integer `loss<=3` rate `0.75` versus
   symbolic `0.03325`.

5. **Entry-scale was the strongest old signal.**  In named row-317 cylinders,
   integer observed entry bits were around `38`--`88`, while symbolic rooted
   or offset-matched completions entered near `316` bits.  This is directly
   relevant to the current supply-starvation branch: actual integer windows
   are not just random symbolic cylinder completions; they occupy very special
   low-entry residues.

6. **Correction-budget tails remained below closure.**  The older scale/cap
   probes found dangerous-looking tails, but the observed $\Xi/R$ caps stayed
   far below `1` in the tested integer scans.

What was not done in the current framing:

- high-row positive-near-neutral versions of the two-sided entry-scale
  pipeline, e.g. rows $(401,253)$, $(485,306)$, $(970,612)$, $(1539,971)$;
- an attrition table combining the old rooted two-sided cylinder filters with
  the new fixed-point/cylinder return quality $Q_{\text{row}}$;
- Green/mass observables attached to the old rooted-cylinder strata;
- best-cyclic-root fixed-point placement for top symbolic words.

Updated interpretation:

```text
Prior work already supports "integer supply is structured by rooted
entry-scale cylinders."

The new question is whether that entry-scale structure is compatible with
high-floor, low-Green, high-Q positive-near-neutral rows.
```

So the next probe should not rebuild the old one-sided/two-sided machinery
from scratch.  It should reuse the existing rooted-cylinder functions and add
the missing high-row / Green / fixed-point-return columns.

### 2026-06-15: First Joint Starvation-Feature Probe

Working theorem-facing hypothesis for why AB danger is not supplied:

```text
AB danger is not primarily absent as symbolic geometry.
It is absent because low Green/mass danger lives in parity cylinders whose
Haar-root entry scale is essentially 2^n, while actual integer supply lives in
special low-entry rooted cylinders.
```

Equivalently, Green/mass classify the dangerous shape, but a separate
entry-scale/rooted-cylinder phase condition controls whether the integer tree
can actually supply that shape at reachable height.

Added:

- `tools/probe_supply_starvation_hypotheses.py`

This probe scores the same words by:

- AB floor ratio;
- Green floor loss;
- mass delay and mass L1;
- Haar-root entry bits for the full rooted word;
- rational fixed-point bits;
- nearest integer-cylinder start bits and return quality $Q$;
- rooted incoming/outgoing cylinder key.

Pilot command:

```bash
uv run python tools/probe_supply_starvation_hypotheses.py \
  --row 401,253 \
  --row 485,306 \
  --row 970,612 \
  --swap-depth 1 \
  --swap-depth 2 \
  --swap-depth 4 \
  --samples-per-depth 300 \
  --random-samples 300 \
  --visibility-floor-bits 0 \
  --fixed-floor-bits 60 \
  --progress-every 500 \
  --seed 2026061534 \
  --csv working_data/supply_starvation_hypotheses_rows401_485_970_seed2026061534.csv
```

Visual:

- `working_data/ab_green_visuals/supply_starvation_hypotheses_rows401_485_970_seed2026061534.png`

Key result for the strict danger cohort
`floor >= 0.95`, Green loss `<= 0.1`, delay `<= 0.02`:

| row | samples | danger count | entry `<=128` | danger floor q50 | danger Green q50 | danger delay q50 | danger entry bits q50 | danger fixed bits q50 | danger $Q$ q50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $(401,253)$ | `1201` | `16` | `0` | `0.987` | `0.018` | `0.003` | `400.199` | `14.650` | `8.326` |
| $(485,306)$ | `1198` | `19` | `0` | `0.978` | `0.032` | `0.007` | `484.266` | `16.520` | `9.933` |
| $(970,612)$ | `1201` | `22` | `0` | `0.979` | `0.031` | `0.003` | `968.877` | `16.525` | `8.933` |

Read:

- High-floor, low-Green, low-delay words exist abundantly in AB-local samples.
- Their rational fixed points are tiny, around `15`--`18` bits in these rows.
- Their full Haar-root parity-cylinder entry scale is essentially the full row
  length.
- No sampled word in any row had entry bits `<=128`.
- This matches the older row-317 entry-scale finding: actual integer windows
  occupy special low-entry rooted cylinders, while generic symbolic
  completions, even dangerous ones, enter near the full modulus scale.

Current best formal shape:

```math
\text{integer supplied dangerous word}
\Rightarrow
\begin{cases}
\Lambda_G(w)\ \text{small},\\
D_{\text{mass}}(w)\ \text{small},\\
E_{\text{root}}(w)\ \text{small},\\
Q_{\text{row}}\ \text{large enough}.
\end{cases}
```

The new data says the first two conditions are easy in AB-local symbolic
space, while the entry-scale condition is the hard suppressor.

### 2026-06-15: Refined Return-Window Supply Search

The old parity-cylinder / fixed-point proximity work was mostly negative as a
broad scalar filter.  That remains important: raw residual quality,
$D\mid\rho$, low defect, and unconditioned cylinder proximity have not exposed a
clean suppression theorem.  The current Green/mass work changes the search
order rather than contradicting that negative result.

The refined search should condition on the actual danger class first, then ask
whether that danger class survives the integer return-window filters.

The target counterexample is now explicit:

```text
find a word/window with all of:
  high AB floor,
  low Green floor loss,
  low mass delay,
  low Haar-root / best-root entry scale,
  high enough return-window quality Q,
  and actual two-sided integer supply or a credible same-cylinder supply path.
```

If such examples appear at scale, the supply-starvation route is false or
missing a major variable.  If they keep disappearing at the entry / return /
two-sided layers, the theorem route is:

```text
Green/mass identifies symbolic danger,
but integer return-window supply cannot populate that dangerous cohort.
```

This combines the current evidence:

- the original forward-integer scans show an empirical log AB-floor loss with
  row length;
- Green/mass variables identify the symbolic high-floor words cleanly;
- broad raw residual and divisibility filters are too noisy on unconditioned
  word space;
- old rooted-cylinder work showed actual integer supply lives in special
  low-entry classes;
- the new high-row word-first probe shows AB-local danger has entry scale near
  $2^n$, while the rational fixed point is much smaller.

The practical search ladder should be:

1. **Danger classifier.**  Generate AB-local and random fixed-row words, score
   floor, Green loss, mass delay, and weighted Haar loss.  Keep only the
   high-floor / low-Green / low-delay tail.
2. **Best-root return-window test.**  For each retained word, score all cyclic
   roots by parity-cylinder residue, rational fixed point, first visible entry,
   nearest fixed-point lift, and $Q$.  Do not rely on one arbitrary root.
3. **Entry-scale attrition.**  Count how many dangerous words have
   `entry_bits <= B` for seed-scale or verified-scale caps such as
   `64`, `96`, `128`, and row-dependent caps.
4. **Actual-supply control.**  Score saved forward integer windows with the same
   columns.  The key table is

   ```text
   all supplied
     -> high floor
     -> high floor + low Green/mass
     -> plus low entry
     -> plus high Q
   ```

5. **Two-sided rooted-cylinder overlay.**  For any surviving symbolic records,
   compare their Haar-rooted incoming/outgoing keys against actual low-entry
   integer supply strata.  A one-sided prefix is already known to be too weak.
6. **Counting / DP spike.**  If random sampling misses the low-entry tail, use
   the triangular residue-bit counter as the entry-scale engine:

   ```text
   row + entry
     -> add shallow rooted cylinder
     -> add coarse Haar-loss / Green proxy
     -> compare against exact small-row counters.
   ```

This is the first search that uses all current lessons at once.  It avoids the
old failure mode of asking whether raw proximity suppresses the whole row.  The
new question is narrower and theorem-facing:

```text
does the Green/mass danger cohort have essentially zero integer supply inside
the return window?
```

### 2026-06-15: First Return-Window Attrition Probe

Added:

- `tools/probe_return_window_supply_attrition.py`
- `tools/render_return_window_supply_attrition.py`

This is the first combined implementation of the refined search.  It compares
saved forward-supplied integer windows and generated symbolic controls on the
same columns:

- AB floor;
- Green floor loss;
- mass delay;
- Haar-root entry scale;
- best cyclic-root entry scale;
- best cyclic-root return quality;
- actual supplied start/return quality when available.

It also scores all cyclic roots, then keeps the entry/return Pareto frontier so
the attrition table uses a same-root `entry + Q` test rather than mixing the
best entry root with a different best-return root.

Pilot commands:

```bash
uv run python tools/probe_return_window_supply_attrition.py \
  --row 233,147 \
  --row 317,200 \
  --forward-csv working_data/step3_spike0_forward_row233_200k_seed2026061306.csv \
  --forward-csv working_data/step3_spike0_forward_row317_500k_seed2026061308.csv \
  --forward-csv working_data/forward_terminals_317_200_120k_seed20270603.csv \
  --samples-per-depth 40 \
  --random-samples 40 \
  --root-mode all \
  --floor-threshold 0.15 \
  --green-threshold 3.5 \
  --delay-threshold 0.5 \
  --entry-cap 64 \
  --entry-cap 96 \
  --entry-cap 128 \
  --entry-cap 224 \
  --entry-cap 256 \
  --entry-cap 320 \
  --min-return-bits 0 \
  --min-return-bits 7 \
  --record-csv working_data/return_window_attrition_rows233_317_allroots_seed2026061536.csv \
  --summary-csv working_data/return_window_attrition_rows233_317_allroots_seed2026061536_summary.csv

uv run python tools/probe_return_window_supply_attrition.py \
  --row 401,253 \
  --row 485,306 \
  --samples-per-depth 80 \
  --random-samples 80 \
  --root-mode all \
  --floor-threshold 0.95 \
  --green-threshold 0.1 \
  --delay-threshold 0.02 \
  --entry-cap 64 \
  --entry-cap 96 \
  --entry-cap 128 \
  --entry-cap 256 \
  --entry-cap 384 \
  --entry-cap 512 \
  --min-return-bits 8 \
  --record-csv working_data/return_window_attrition_rows401_485_allroots_seed2026061537.csv \
  --summary-csv working_data/return_window_attrition_rows401_485_allroots_seed2026061537_summary.csv
```

Visual:

- `working_data/ab_green_visuals/return_window_supply_attrition_rows233_485_seed2026061537.png`

Key attrition read:

| row/group | danger threshold | danger count | min danger entry bits | entry cap where danger starts passing |
|---|---:|---:|---:|---:|
| $(233,147)$ supplied | `f>=0.15`, `G<=3.5`, `delay<=0.5` | `6/37` | `27.836` | `64` |
| $(233,147)$ AB-local | same | `120/120` | `215.745` | `224` |
| $(317,200)$ supplied | same | `1/5` | `38.047` | `64` |
| $(317,200)$ AB-local | same | `119/120` | `302.783` | `320` |
| $(401,253)$ AB-local | `f>=0.95`, `G<=0.1`, `delay<=0.02` | `4/239` | `387.552` | `512` |
| $(485,306)$ AB-local | same | `2/240` | `476.834` | `512` |

Interpretation:

- Best-root scoring is essential.  It recovers the low-entry nature of actual
  supplied windows: row-233 supplied danger has entry around `28` bits and
  row-317 supplied danger around `38` bits.
- The symbolic AB and AB-local danger controls do not share that low-entry
  feature.  Even after all cyclic roots are allowed, their minimum danger-entry
  bits remain close to the row length.
- In the strict positive high rows, Green/mass danger exists but it only passes
  entry caps once the cap is essentially at row scale.  Caps `64`, `96`, `128`,
  `256`, and `384` see zero strict danger hits for rows $(401,253)$ and
  $(485,306)$.

This is exactly the refined signal we wanted to test:

```text
actual supplied windows are low-entry, but not strongly Green/mass dangerous;
symbolic Green/mass danger exists, but only at near-full-row entry scale.
```

The next falsifier should use the same combined table in two directions:

1. run larger strict high-row samples, especially $(401,253)$, $(485,306)$, and
   $(970,612)$, to see whether rare low-entry danger appears;
2. attach two-sided rooted-cylinder strata to the surviving low-entry supplied
   records and ask whether any symbolic Green/mass-danger word enters those same
   strata at seed scale.

### 2026-06-15: Low-Entry Baseline Refinement

The previous attrition table could still be read too weakly:

```text
AB / AB-local symbolic words do not connect well to integer dynamics.
```

That is true but not enough.  The observed log supplied-floor loss requires a
more specific comparison:

```text
among low-entry integer-native row words, what floor/Green/mass frontier is
available?
```

Added:

- `tools/probe_low_entry_floor_frontier.py`

This sampler chooses concrete starts in a bit interval, computes the first
length-$n$ accelerated parity word, keeps exact-row hits, and scores AB floor,
Green loss, mass delay, return quality, and local minima.  Every retained word
is low-entry by construction, so this gives a first null model for
entry-conditioned integer-native row words that is not AB-local.

Pilot commands:

```bash
uv run python tools/probe_low_entry_floor_frontier.py \
  --row 233,147 \
  --start-bits 28:48 \
  --samples 1000000 \
  --keep-top 20 \
  --progress-every 250000 \
  --seed 2026061539 \
  --csv working_data/low_entry_floor_frontier_row233_1m_seed2026061539.csv

uv run python tools/probe_low_entry_floor_frontier.py \
  --row 317,200 \
  --start-bits 36:52 \
  --samples 1000000 \
  --keep-top 20 \
  --progress-every 250000 \
  --seed 2026061540 \
  --csv working_data/low_entry_floor_frontier_row317_1m_seed2026061540.csv
```

Results:

| row | start bits | samples | exact-row hits | top floor | floor q50/q90/top | Green q50/q90/top | delay q50/q90/top |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `28:48` | `1000000` | `17` | `0.192333` | `0.112/0.165/0.192` | `3.158/3.904/4.550` | `0.435/0.469/0.474` |
| $(317,200)$ | `36:52` | `1000000` | `0` | `-` | `-` | `-` | `-` |

A smaller mixed pilot found one row-317 hit in `28:40` with floor `0.064873`,
Green `3.946`, delay `0.472`, and $Q=7.584`, but this is too sparse for
frontier inference.

First read:

- Row $(233,147)$ low-entry first-window row words have top floor in the same
  broad range as supplied windows, not in the AB-local range.  The `1M`
  low-entry top floor `0.192` is below the saved word-preserved supplied top
  `0.227` and far below AB-local danger near `1`.
- The low-entry baseline is not strongly Green/mass dangerous: delay is around
  `0.38`--`0.47`, and Green loss is around `2.4`--`4.6` on the retained top
  records.
- Row $(317,200)$ is too sparse for blind first-window low-entry sampling at
  `1M`; actual supplied scans use sliding windows inside longer trajectories,
  which is a richer supply process than first-window sampling.

This refinement supports the stronger interpretation:

```text
the issue is not merely that AB fails to connect to integers;
low-entry integer-native row supply itself appears to live on a lower-floor,
higher-delay frontier.
```

Exact low-entry counting remains the harder route.  A triangular residue counter
is feasible at small caps but grows quickly:

| row | cap bits | exact count | peak states |
|---|---:|---:|---:|
| $(233,147)$ | `16` | `0` | `19275` |
| $(233,147)$ | `20` | `0` | `246912` |
| $(233,147)$ | `24` | `62` | `3213595` |
| $(317,200)$ | `16` | `0` | `19275` |
| $(317,200)$ | `20` | `0` | `246912` |

Attempts to push row $(233,147)$ to caps `28+`, or row $(317,200)$ to caps
`24+`, exceeded a `10M` state cap around step `26`.  This confirms that the DP
route is alive but needs additional compression before it can carry Green/loss
filters at the relevant entry scales.

### 2026-06-15: Entry-Conditioned Frontier, Not Mere AB Disconnect

The current risk is to overstate the conclusion as:

```text
AB does not connect well to integer dynamics.
```

That is too weak and probably not the right theorem target.  The log floor-loss
signal says something more structured:

```text
integer-supplied return windows can reach a nontrivial AB-floor frontier, but
early-entry supply appears to cap that frontier far below the symbolic AB-local
danger surface.
```

Added:

- `tools/summarize_entry_conditioned_frontier.py`
- distribution-summary output in `tools/probe_supply_green_frontier.py`
- `tools/render_supply_green_distribution.py`

The first new summarizer reads already-scored attrition records and asks the
direct same-root question:

```text
among words with some cyclic root satisfying entry <= cap and Q >= Q_min,
what is the best floor each source class can show?
```

Command:

```bash
uv run python tools/summarize_entry_conditioned_frontier.py \
  --record-csv working_data/return_window_attrition_rows233_317_allroots_seed2026061536.csv \
  --low-entry-csv working_data/low_entry_floor_frontier_row233_1m_seed2026061539.csv \
  --entry-cap 32 \
  --entry-cap 48 \
  --entry-cap 64 \
  --entry-cap 96 \
  --entry-cap 128 \
  --entry-cap 224 \
  --entry-cap 256 \
  --entry-cap 320 \
  --min-return-bits 0 \
  --min-return-bits 7 \
  --summary-csv working_data/entry_conditioned_frontier_rows233_317_seed2026061541_summary.csv \
  --plot-output working_data/ab_green_visuals/entry_conditioned_frontier_rows233_317_seed2026061541.png
```

Visual:

- `working_data/ab_green_visuals/entry_conditioned_frontier_rows233_317_seed2026061541.png`

Key $Q \ge 7$ read:

| row | group | first useful entry cap | top floor at that cap | top-entry bits | Green at top | delay at top |
|---|---|---:|---:|---:|---:|---:|
| $(233,147)$ | supplied | `32` | `0.227` | `30.514` | `2.140` | `0.375` |
| $(233,147)$ | low-entry first window | `48` | `0.192` | `47.661` | `2.378` | `0.377` |
| $(233,147)$ | random row controls | `224` | `0.157` | `219.607` | `2.675` | `0.417` |
| $(233,147)$ | AB-local | `224` | `0.948` | `223.197` | `0.076` | `0.004` |
| $(317,200)$ | supplied | `48` | `0.173` | `38.047` | `2.528` | `0.428` |
| $(317,200)$ | random row controls | `320` | `0.141` | `310.105` | `2.822` | `0.442` |
| $(317,200)$ | AB-local | `320` | `0.994` | `310.923` | `0.008` | `0.001` |

Interpretation:

- Supplied words really do occupy early-entry return windows.
- AB-local high-floor danger appears only when the entry cap is near row scale.
- Random fixed-row controls also enter only near row scale in these samples.
- Therefore the signal is not merely "AB does not connect to integers."  The
  sharper obstruction is an early-entry frontier: when integer supply is
  available at low entry, the accessible floor is materially lower and has
  nontrivial Green/mass cost.

The second refinement is to make supplied scans record distribution summaries
over all matched sliding windows, not only retained frontier/top records.

Command:

```bash
uv run python tools/probe_supply_green_frontier.py \
  --row 233,147 \
  --row 317,200 \
  --scan 38:46:500000 \
  --max-steps 3200 \
  --floor-bits 24 \
  --min-return-bits 7 \
  --progress-every 100000 \
  --top 40 \
  --seed 2026061545 \
  --csv working_data/supply_green_distribution_rows233_317_500k_seed2026061545.csv \
  --summary-csv working_data/supply_green_distribution_rows233_317_500k_seed2026061545_summary.csv

uv run python tools/render_supply_green_distribution.py \
  --summary-csv working_data/supply_green_distribution_rows233_317_500k_seed2026061545_summary.csv \
  --output working_data/ab_green_visuals/supply_green_distribution_rows233_317_500k_seed2026061545.png
```

Visual:

- `working_data/ab_green_visuals/supply_green_distribution_rows233_317_500k_seed2026061545.png`

Distribution result:

| row | seeds | eligible | matched | floor q50/q90/q99/top | Green q50/q90/q99/top | delay q50/q90/q99/top |
|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `500000` | `4305` | `583` | `0.107/0.161/0.198/0.275` | `3.227/4.129/4.504/4.577` | `0.443/0.466/0.475/0.476` |
| $(317,200)$ | `500000` | `211` | `62` | `0.074/0.125/0.125/0.126` | `3.766/4.363/4.378/4.378` | `0.450/0.469/0.469/0.473` |

Top joint supplied points:

| row | floor | Green loss | delay | well-distance fraction | $Q$ | local minima |
|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `0.275386` | `1.860473` | `0.364891` | `0.450644` | `7.095` | `51` |
| $(317,200)$ | `0.125672` | `2.992270` | `0.426340` | `0.268139` | `7.584` | `71` |

The row-317 `500k` distribution pass is not enough by itself.  A previous
row-317 `2M` supplied Green run found floor `0.216272`, Green loss `2.209084`,
delay `0.368029`, and $Q=7.584$.  So row 317 is sparse enough that the top tail
needs larger samples before row-to-row trend claims are safe.

Follow-up row-317 tail check:

```bash
uv run python tools/probe_supply_green_frontier.py \
  --row 317,200 \
  --scan 38:46:5000000 \
  --max-steps 3200 \
  --floor-bits 24 \
  --min-return-bits 7 \
  --progress-every 500000 \
  --top 80 \
  --seed 2026061546 \
  --csv working_data/supply_green_distribution_row317_5m_seed2026061546.csv \
  --summary-csv working_data/supply_green_distribution_row317_5m_seed2026061546_summary.csv

uv run python tools/render_supply_green_distribution.py \
  --summary-csv working_data/supply_green_distribution_row317_5m_seed2026061546_summary.csv \
  --output working_data/ab_green_visuals/supply_green_distribution_row317_5m_seed2026061546.png
```

Visual:

- `working_data/ab_green_visuals/supply_green_distribution_row317_5m_seed2026061546.png`

Result:

| row | seeds | eligible | matched | floor q50/q90/q99/top | Green q50/q90/q99/top | delay q50/q90/q99/top |
|---|---:|---:|---:|---:|---:|---:|
| $(317,200)$ | `5000000` | `2255` | `357` | `0.079/0.128/0.166/0.176` | `3.669/4.577/5.080/5.125` | `0.455/0.475/0.481/0.481` |

Top joint row-317 point:

| floor | Green loss | delay | well-distance fraction | $Q$ | local minima |
|---:|---:|---:|---:|---:|---:|
| `0.176113` | `2.505426` | `0.378631` | `0.343849` | `7.584` | `72` |

This did not reproduce the earlier `2M` outlier at floor `0.216`, so the
row-317 upper tail is sparse and seed-sensitive.  Still, the `5M` run gives a
more stable distributional statement: even the q99/top supplied windows remain
far below the AB-local floor band, while their Green/mass costs stay far above
the symbolic danger band.

Current working theorem-shaped hypothesis:

```text
For cycle-relevant positive rows, a word cannot simultaneously have:
  (1) low integer entry scale,
  (2) return-window placement with Q above the cycle threshold,
  (3) near-AB floor, and
  (4) low Green/mass displacement.

The observed logarithmic supplied-floor loss is the visible frontier of this
incompatibility.
```

The near-term falsifier is now clean:

```text
find a real supplied sliding window with low entry, Q >= 7-ish, floor near the
AB-local band, and Green/mass cost near the symbolic danger band.
```

If repeated larger samples fail to find this, the proof work should move from
"AB mismatch" language to an entry-conditioned supply theorem: high-floor
Green-danger words require row-scale entry, while low-entry integer supply lives
on a lower-floor, higher-delay frontier.

### 2026-06-15: Cylinder-Phase Obstruction Probe Set

The current hard target is no longer a generic AB-distance statement.  Every
finite parity word has an integer cylinder, so the useful question is how the
word's near-fixed point sits inside that cylinder and whether a reachable
low-entry lift also has high floor, low Green/mass cost, and adequate return
quality.

For a rooted word $w$, let $r_w \pmod {2^n}$ be its parity-cylinder residue and
$x^*_w$ its rational affine fixed point.  The new phase observable is

```math
\phi(w)=\operatorname{dist}\left(\frac{x^*_w-r_w}{2^n},\mathbb Z\right).
```

The code reports `phase_bits = -log2(phi)`, `entry_bits` for the nearest
visible cylinder lift, `entry_excess_bits = entry_bits - fixed_point_bits`,
and the nearest-lift return quality $Q$.

Working theorem-shaped hypothesis:

```text
cycle-relevant positive integer supply can realize low-entry, high-phase
return windows, but those windows live on a lower-floor and higher-Green/mass
frontier.  The symbolic AB-local high-floor/low-Green danger class exists, but
its compatible cylinder lifts have row-scale entry and ordinary phase.
```

The first three probes are:

1. **Word/control cylinder-phase scan.**
   `tools/probe_cylinder_phase_scan.py` scores saved supplied words, AB,
   AB-local swaps, random fixed-row controls, and optional CSV words with the
   same floor, Green, mass-delay, phase, entry, and $Q$ columns.
2. **Real supplied phase distribution.**
   `tools/probe_supply_phase_distribution.py` scans actual integer trajectories
   for sliding windows, then records both retained frontier windows and
   all-matched phase/floor/Green/mass distribution summaries.
3. **Joint-tail count probe.**
   `tools/probe_phase_joint_tail.py` asks whether high floor / low Green /
   low delay and high-phase / low-entry occur jointly, source class by source
   class.  With current sample sizes this is mainly a falsifier/count table,
   not yet a smooth probability model.

Medium all-root word/control result:

```bash
uv run python tools/probe_cylinder_phase_scan.py \
  --row 233,147 \
  --row 317,200 \
  --forward-csv working_data/step3_spike0_forward_row233_200k_seed2026061306.csv \
  --forward-csv working_data/step3_spike0_forward_row317_500k_seed2026061308.csv \
  --forward-csv working_data/forward_terminals_317_200_120k_seed20270603.csv \
  --swap-depth 1 \
  --swap-depth 2 \
  --swap-depth 4 \
  --swap-depth 8 \
  --samples-per-depth 200 \
  --random-samples 200 \
  --root-mode all \
  --floor-bits 0 \
  --min-floor 0.2 \
  --max-green-loss 3.5 \
  --max-delay 0.45 \
  --min-phase-bits 128 \
  --max-entry-bits 64 \
  --top 40 \
  --progress-every 100 \
  --seed 2026061549 \
  --record-csv working_data/cylinder_phase_scan_rows233_317_allroots_seed2026061549.csv \
  --summary-csv working_data/cylinder_phase_scan_rows233_317_allroots_seed2026061549_summary.csv
```

| row | group | count | floor q50/q90/top | phase q50/q90/top | entry min/q10/q50/q90 | joint hits |
|---|---|---:|---:|---:|---:|---:|
| $(233,147)$ | supplied | `37` | `0.118/0.157/0.227` | `199.937/205.164/210.407` | `22.593/27.836/33.064/39.655` | `3` |
| $(233,147)$ | AB | `1` | `1.000/1.000/1.000` | `7.526/7.526/7.526` | `232.992/232.992/232.992/232.992` | `0` |
| $(233,147)$ | AB-local | `798` | `0.424/0.813/0.997` | `8.735/11.689/21.983` | `216.186/222.758/232.982/232.999` | `0` |
| $(233,147)$ | random | `200` | `0.100/0.160/0.254` | `8.670/11.695/14.792` | `218.208/222.551/226.047/232.999` | `0` |
| $(317,200)$ | supplied | `5` | `0.085/0.173/0.173` | `278.262/279.449/279.449` | `37.551/37.551/38.738/54.058` | `0` |
| $(317,200)$ | AB | `1` | `1.000/1.000/1.000` | `8.509/8.509/8.509` | `308.491/308.491/308.491/308.491` | `0` |
| $(317,200)$ | AB-local | `800` | `0.415/0.754/0.992` | `9.066/11.512/16.983` | `301.458/306.517/316.988/316.999` | `0` |
| $(317,200)$ | random | `200` | `0.077/0.129/0.217` | `9.024/12.211/17.062` | `299.938/306.617/316.987/316.999` | `0` |

Visual:

- `working_data/ab_green_visuals/cylinder_phase_scan_rows233_317_seed2026061549.png`

Read:

- Supplied windows sit in a low-entry and very-high-phase cylinder class.
- AB and AB-local high-floor words sit at near-row-scale entry and have only
  ordinary phase bits.
- Random fixed-row controls also sit near row-scale entry in this sample.
- Therefore phase alone is not the obstruction; the active target is the joint
  incompatibility between low entry, high phase/$Q$, near-AB floor, and low
  Green/mass cost.

The real-supply scanner was patched so its distribution table is over all
matched windows, not just retained tops.  A row-233 smoke pass confirmed the
new summary path:

| row | seen | eligible | matched | floor q50/q90/q99/top | phase q50/q90/q99/top | entry q50/q90/q99/top | Green q50/q90/q99/top | delay q50/q90/q99/top |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `20000` | `164` | `62` | `0.134/0.223/0.225/0.225` | `198.367/202.824/205.730/206.905` | `34.633/41.701/45.217/45.632` | `2.904/4.430/4.836/4.836` | `0.419/0.476/0.477/0.477` |

The first long supplied phase run
`supply_phase_rows233_317_400_402_2026061550` crashed at `3M` row-233 seeds
because tied heap keys attempted to compare full record objects.  The
tie-breaker is fixed in `tools/probe_supply_phase_distribution.py`, and the
replacement run below includes all-match summaries.

Active and completed long-run queue:

| session | status | command/script | log | outputs | status check |
|---|---|---|---|---|---|
| `phase_scan_rows233_317_2026061549` | complete | `screen -dmS phase_scan_rows233_317_2026061549 /bin/zsh working_data/run_phase_scan_rows233_317_allroots_seed2026061549.zsh` | `working_data/cylinder_phase_scan_rows233_317_allroots_seed2026061549.log` | `working_data/cylinder_phase_scan_rows233_317_allroots_seed2026061549.csv`, `working_data/cylinder_phase_scan_rows233_317_allroots_seed2026061549_summary.csv` | `tail -n 40 working_data/cylinder_phase_scan_rows233_317_allroots_seed2026061549.log` |
| `supply_phase_rows233_317_400_402_2026061555` | running | `screen -dmS supply_phase_rows233_317_400_402_2026061555 /bin/zsh working_data/run_supply_phase_rows233_317_400_402_seed2026061555.zsh` | `working_data/supply_phase_distribution_rows233_317_400_402_seed2026061555.log` | `working_data/supply_phase_distribution_rows233_317_400_402_seed2026061555.csv`, `working_data/supply_phase_distribution_rows233_317_400_402_seed2026061555_summary.csv` | `tail -n 40 working_data/supply_phase_distribution_rows233_317_400_402_seed2026061555.log` |
| `phase_scan_high_rows_minroot_2026061551` | running | `screen -dmS phase_scan_high_rows_minroot_2026061551 /bin/zsh working_data/run_phase_scan_high_rows_minroot_seed2026061551.zsh` | `working_data/cylinder_phase_scan_high_rows_minroot_seed2026061551.log` | `working_data/cylinder_phase_scan_high_rows_minroot_seed2026061551.csv`, `working_data/cylinder_phase_scan_high_rows_minroot_seed2026061551_summary.csv` | `tail -n 40 working_data/cylinder_phase_scan_high_rows_minroot_seed2026061551.log` |

At the first replacement supplied progress line, row $(233,147)$ had
`1,000,000` seeds seen, `20,478` eligible starts, `1,371` matched windows, and
current top floor `0.355786`.  This outlier is worth checking against the
all-match summary after row completion.
