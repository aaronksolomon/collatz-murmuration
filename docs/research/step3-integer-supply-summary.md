# Step 3 Integer-Supply Summary

Date: 2026-06-16

Status: coherent checkpoint summary of the Step 3 spike.  The full append-only
research log remains in `docs/research/step3-integer-supply-spike.md`.

Forward pointer: the theorem-facing path that emerged after this summary is
tracked in `docs/research/step3-closure-cocycle-proof-sequence.md`.  That note
is the current proof-sequence successor to the algebraic spike.

## Executive Summary

The Step 3 project began with a concrete empirical target: real integer-supplied
Collatz return windows appear to lose AB floor with row length.  If this loss
can be promoted to a theorem with strong enough constants, it would attack the
cycle half of Collatz by showing that large positive cycles cannot keep the
floor needed for a near-neutral return.

The main positive result is that the obstruction is no longer invisible.  The
data now shows organized structure in exact affine/cocycle coordinates,
Green/lower-envelope response geometry, integer-supply frontiers, and
cylinder-entry phase.  The main negative result is that the structure is not a
single easy scalar.  Hamming distance, raw AB distance, raw divisibility,
unconditioned $\rho/D$, and Green/mass cost alone are each too crude.

The current landing point is:

```text
AB-local high-floor / low-Green danger exists abundantly in symbolic word
space, even at large rows, but it lives at row-scale parity-cylinder entry.

Actual integer-supplied return windows live at low cylinder entry and very
high cylinder phase, and their accessible AB-floor frontier is much lower.
```

The next spike should therefore be an algebraic formulation attempt.  The
central object should be the low-entry near-return set:

```math
\mathcal S(n,u,B,Q)
=
\left\{
w:
\begin{array}{l}
|w|=n,\ \sum_i w_i=u,\\
x\equiv r_w \pmod {2^n},\ \log_2 x\le B,\\
|T_w(x)-x|/x\le 2^{-Q}
\end{array}
\right\},
```

where $T_w(x)=(3^u x+\rho_w)/2^n$ and $r_w$ is the parity-cylinder residue.
The theorem-facing problem is to bound

```math
\sup_{w\in\mathcal S(n,u,B,Q)} F_A(w),
```

where $F_A(w)$ is the AB-normalized floor ratio.  The Green/mass machinery is
still essential, but it should be treated as response geometry under the
low-entry integer-cylinder constraint, not as a standalone classifier.

Subsequent refinement: the algebraic spike sharpened this into a rooted
closure-cocycle program.  The current proof variable is the normalized
base-lift closure error $K_j(w)$ comparing the fixed-coordinate orbit
$X_j(w)$ with the cylinder-residue orbit $R_j(w)$.  See
`step3-closure-cocycle-proof-sequence.md` for the lemma sequence.

## Historical Arc

### 1. Original Step 3 Target

The high-level program was:

1. define the AB floor required by a positive near-return or cycle-relevant row;
2. show that real integer supply cannot keep that AB floor high at large row;
3. convert the floor ceiling into a large-cycle exclusion after finite front
   checks.

This is why the empirical supplied-floor loss mattered.  It was not just a
numerical curiosity: an exponential or sufficiently strong logarithmic ceiling
on supplied floor would make large-length positive cycles impossible under the
cycle-return constraints.

Early work also clarified what this route is not.  Broad divisibility and raw
$D\mid \rho$ style conditions appear essentially closed as a useful path:
distribution and energy checks showed no meaningful nonrandom divisibility
bias strong enough to control cycles.  The issue is not a lucky arithmetic
congruence.  It is an integer-supply geometry problem.

### 2. Word-Preserved Integer Supply

The first practical lesson was that row-level summaries were insufficient.
The reusable data surface had to preserve the actual parity word, start,
terminal value, floor, return quality, and local features for each supplied
window.  Once word-preserved forward scans were used, the problem became:

```text
given a supplied window word w, compare its AB floor and recovery geometry
against symbolic controls at the same row.
```

This produced the first frontier picture: supplied words could reach nontrivial
floor, but did not behave like AB-local symbolic high-floor controls.

![Initial supplied row-317 floor-delay frontier](../../working_data/ab_green_visuals/row_317_200_floor_delay.png)

The row-317 supplied frontier already suggested the shape that later became
central: floor, Green/mass cost, return quality, and integer scale must be
tracked together.

### 3. Hamming And Raw AB Distance Were Demoted

A direct AB-distance or Hamming framing did not survive.  When controls are too
near AB, supplied words look trivially different.  When controls are matched
by cyclic AB distance, the distance itself stops separating, and more
structured features remain.

This mattered conceptually.  The integer cone is not simply "far from AB" or
"bad."  Against cyclic-distance-matched controls, supplied words occupy a
middle sheet: not AB-local danger, but also not generic random fixed-row
behavior.

![Integer-cone classifier with cyclic matched controls](../../working_data/ab_green_visuals/integer_cone_classifier_rows233_317_cyclic_matched_seed2026061514.png)

![Integer-cone frontier, rows 233 and 317](../../working_data/ab_green_visuals/integer_cone_frontier_rows233_317_seed2026061514.png)

The conceptual revision was:

```text
AB-local cone
  -> high floor, low Green/mass loss, not integer-supplied at scale

integer-supplied cone
  -> structured low-entry supply, partially repairs floor, still loses floor

generic fixed-row cone
  -> lower floor and larger Green/mass cost
```

### 4. Exact Cocycle And Green Coordinates Became The Right Language

The exact affine recurrence gives, for a parity word $w$ with $u$ odd steps,

```math
T_w(x)=\frac{3^u x+\rho_w}{2^n}.
```

The cyclic $\rho$ profile and AB-normalized reciprocal-prefix mass can be read
as a lower-envelope/cocycle surface.  The useful observable was not one fixed
AB-active well.  It was the moving lower envelope:

```math
\Lambda_A(w)=\min_j Y_A(j)-\min_j Y_w(j).
```

This was a key correction.  Many H2 and supplied words lose floor at a moving
coordinate rather than at the original AB-active well.

![Moving lower-envelope observable](../../working_data/ab_green_visuals/row_317_200_observable_display.png)

The Green/cocycle view gave the first theorem-capable coordinate system:
defects from AB should be treated as signed sources, propagated through a
Green-like lower-envelope response.  Hamming distance and raw $\rho/D$ were
diagnostic shadows, not the metric.

### 5. H2 Revealed Structured Local Response

The H2 one-zero swap enumeration showed strong structure in the exact
lower-envelope loss.  The global-loss heatmap had cyclic banding, and the
active-well heatmap showed that the original AB well is too narrow as a
detector.

![H2 global floor-loss heatmap](../../working_data/ab_green_visuals/row_317_200_h2_floor_loss_heatmap.png)

![H2 active-well heatmap](../../working_data/ab_green_visuals/row_317_200_h2_active_loss_heatmap.png)

This was positive evidence for theorem work: local perturbations have an
organized response profile.  It was also a warning that the correct invariant
must be rooted/cyclic and lower-envelope aware.

### 6. H4 Showed Superposition Plus Locality Correction

H4 tests asked whether exact H4 loss could be predicted by summing two exact
H2 response vectors.  Naive superposition worked often enough to be meaningful
but failed in a structured way.  The misses were not random noise; they were
controlled by barrier events, moving-well geometry, and overlap of the two H2
lowering cones.

![H4 superposition display](../../working_data/ab_green_visuals/row_317_200_h4_superposition.png)

The feature scan and correction fit were important because a small
barrier/overlap model transferred across samples and sharply reduced the
finite high-error tail.

![H4 correction-fit validation](../../working_data/ab_green_visuals/row_317_200_h4_correction_fit_validation.png)

Large-row H4 checks through rows $(1024,646)$ and $(2048,1292)$ did not show
that interactions vanish.  They suggested something subtler:

```text
after row scaling, the interaction law remains structured, with a finite
barrier boundary and a lower-envelope overlap interior.
```

![H4 row-scaling correction through 2048](../../working_data/ab_green_visuals/row_scaling_h4_correction_fit_to_2048_seed2026061507.png)

This work is not the integer-supply theorem by itself.  It is the symbolic
microscope that tells us what kind of Green response algebra may be tractable.

## Integer-Supply Frontier Discoveries

### 7. Green/Mass Alone Is Helpful But Insufficient

The supplied Green-frontier scans showed real separation from symbolic
AB-local danger.  But later counterexamples made clear that a pure Green/mass
classifier is too crude.

For example, the latest row $(233,147)$ supplied phase run found a retained
top-floor window:

| row | floor | entry bits | phase bits | $Q$ | Green loss | mass delay |
|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `0.356` | `38.5` | `194.5` | `7.095` | `1.491` | `0.291` |

That is much better Green/mass behavior than a simple separation theorem would
allow.  It does not reach AB-local danger, but it proves the obstruction cannot
be "integer supply always has high Green/mass cost."  Entry/cylinder structure
must be primitive in the statement.

### 8. Entry-Conditioning Was The Key Refinement

The strongest refinement was to ask:

```text
among words with some cyclic root satisfying low entry and enough return
quality Q, what is the best AB floor each source class can show?
```

This separated the problem from the vague statement "AB does not connect to
integers."  AB-local high-floor danger does connect to a parity cylinder, but
the useful lift is at near-row scale.  Actual supplied windows are low-entry.

![Entry-conditioned frontier](../../working_data/ab_green_visuals/entry_conditioned_frontier_rows233_317_seed2026061541.png)

The earlier attrition probe made the same split visible:

![Return-window supply attrition](../../working_data/ab_green_visuals/return_window_supply_attrition_rows233_485_seed2026061537.png)

The important qualitative result:

```text
actual supplied windows:
  low entry, high return quality, moderate floor, nontrivial Green/mass cost

symbolic AB-local danger:
  high floor, low Green/mass cost, but near-row-scale entry
```

### 9. Cylinder Phase Sharpened The Picture

For a rooted word $w$, let $r_w \pmod {2^n}$ be the parity-cylinder residue and
let

```math
x^*_w=\frac{\rho_w}{2^n-3^u}
```

be the rational fixed point when $2^n>3^u$.  The cylinder-phase observable is

```math
\phi(w)=\operatorname{dist}\left(\frac{x^*_w-r_w}{2^n},\mathbb Z\right),
```

reported as `phase_bits = -log2(phi)`.  The nearest visible lift gives
`entry_bits`.

The first all-root scan showed a dramatic split:

![Cylinder phase / entry separation](../../working_data/ab_green_visuals/cylinder_phase_scan_rows233_317_seed2026061549.png)

For saved supplied words at rows $(233,147)$ and $(317,200)$:

| row | group | floor q50/q90/top | phase q50/q90/top | entry min/q10/q50/q90 |
|---|---|---:|---:|---:|
| $(233,147)$ | supplied | `0.118/0.157/0.227` | `199.9/205.2/210.4` | `22.6/27.8/33.1/39.7` |
| $(233,147)$ | AB-local | `0.424/0.813/0.997` | `8.7/11.7/22.0` | `216.2/222.8/233.0/233.0` |
| $(317,200)$ | supplied | `0.085/0.173/0.173` | `278.3/279.4/279.4` | `37.6/37.6/38.7/54.1` |
| $(317,200)$ | AB-local | `0.415/0.754/0.992` | `9.1/11.5/17.0` | `301.5/306.5/317.0/317.0` |

The larger supplied phase run made the relation clearer:

| row | matched | floor q90/q99/top | entry q50/q99 | phase q50/q99 |
|---|---:|---:|---:|---:|
| $(233,147)$ | `47862` | `0.177/0.243/0.356` | `40.8/52.5` | `192.2/205.8` |
| $(317,200)$ | `2317` | `0.133/0.178/0.197` | `40.8/52.9` | `276.2/288.1` |
| $(400,251)$ | `0` | `-` | `-` | `-` |
| $(402,253)$ | `0` | `-` | `-` | `-` |

For rows 233 and 317, the typical relation is approximately:

```math
\text{phase bits}+\text{entry bits}\approx n.
```

So phase is probably not an independent mystery.  It is a powerful detector
for the same primitive condition: the word has a low-entry cylinder lift.

### 10. High-Row Symbolic Danger Persists

The high-row symbolic phase scan tested AB, AB-local, and random fixed-row
controls through row $(2593,1636)$.  AB-local high-floor danger remains
abundant.

| row | AB-local floor q90/top | AB-local entry q50/q90 | AB-local phase q90/top |
|---|---:|---:|---:|
| $(401,253)$ | `0.788/1.000` | `400.0/400.8` | `4.3/20.9` |
| $(485,306)$ | `0.792/0.998` | `484.0/484.8` | `4.4/14.0` |
| $(970,612)$ | `0.796/0.999` | `969.0/969.9` | `4.3/15.6` |
| $(1539,971)$ | `0.799/1.000` | `1538.0/1538.9` | `4.3/15.7` |
| $(2593,1636)$ | `0.795/1.000` | `2592.0/2592.8` | `4.3/18.1` |

This matters because it says symbolic danger is not disappearing with row.
The proof cannot simply show that high-floor words are rare in word space.
They are not.  It must show that the dangerous words are not populated by
low-entry near-return integer supply.

## Current Mathematical Formulation

### Objects

Fix a row $(n,u)$ with $2^n>3^u$.  A parity word $w$ defines:

- an affine accelerated map

  ```math
  T_w(x)=\frac{3^u x+\rho_w}{2^n};
  ```

- a cycle denominator

  ```math
  D_{n,u}=2^n-3^u;
  ```

- a rational fixed point

  ```math
  x^*_w=\frac{\rho_w}{D_{n,u}};
  ```

- a parity-cylinder residue

  ```math
  x\equiv r_w \pmod {2^n};
  ```

- an AB-normalized floor ratio $F_A(w)$;
- a Green/lower-envelope response profile measuring how the AB floor is lost.

The actual integer-supply condition is not merely "there exists an integer in
the cylinder."  Every finite word has that.  The relevant condition is that the
cylinder contains a low-entry lift which is also a good near-return:

```math
x=r_w+k2^n,\quad \log_2 x\le B,\quad |T_w(x)-x|/x\le 2^{-Q}.
```

This defines the current target set $\mathcal S(n,u,B,Q)$.

### Candidate Theorem Shape

The most direct theorem-facing statement is:

```math
\sup_{w\in \mathcal S(n,u,B,Q)} F_A(w)\le \Theta(n,u,B,Q),
```

where $\Theta$ decays strongly enough in the large positive-row regime to
block cycle-relevant returns.

A Green-refined version would say:

```text
low-entry near-return supply
  -> constrained signed source in AB Green coordinates
  -> forced lower-envelope loss or delayed reciprocal-mass recovery
  -> AB floor ceiling.
```

The row-233 supplied outlier shows that the Green-refined statement cannot be
a blunt lower bound on Green/mass cost.  It must be a frontier inequality:
high floor, low entry, high $Q$, and low Green/mass cost cannot all approach
the AB-local danger surface at large row.

### Candidate Lemmas

1. **Entry-danger separation.**

   For AB-local high-floor / low-Green words, every high-$Q$ visible lift has
   entry bits $n-O(1)$ except possibly a quantitatively negligible exceptional
   set.

2. **Low-entry floor ceiling.**

   For fixed or sublinear $B$, words in $\mathcal S(n,u,B,Q)$ satisfy an AB
   floor ceiling well below the AB-local symbolic frontier.

3. **Green source cone.**

   The condition $x=r_w+k2^n$ with $\log_2 x\le B$ and high $Q$ places the
   signed AB defect source in an admissible cone $C_{\text{int}}(B,Q)$.  This
   cone has positive separation from the low-energy AB-local cone in
   lower-envelope response coordinates.

4. **Phase-entry equivalence.**

   For the relevant positive rows, high cylinder phase at a visible lift is
   equivalent, up to controlled error, to low entry:

   ```math
   \text{phase bits}+\text{entry bits}=n+O(1).
   ```

   This would let phase remain a detector while entry becomes the algebraic
   primitive.

## What Looks Promising

- The obstruction has survived multiple attempts to falsify it: AB-local
  symbolic danger remains row-scale in entry, while supplied windows remain
  low-entry and lower-floor.
- H2/H4 work suggests the Green/lower-envelope response is not arbitrary.  It
  has local generators, overlap corrections, and row-scaled structure.
- The cylinder-phase data made the integer component more algebraic: the
  primitive object is the residue/lift relation $x=r_w+k2^n$, not a vague
  "integer randomness" statement.
- The current target set $\mathcal S(n,u,B,Q)$ is theorem-shaped.  It isolates
  the conditions that actually matter for cycles.

## What Looks Hard

- Low-entry is a strong arithmetic condition on the parity-cylinder residue
  $r_w$, but it is not obviously expressible as a simple local word condition.
- Near-return quality couples $r_w$, $\rho_w$, $2^n$, and $3^u$:

  ```math
  T_w(x)-x=\frac{\rho_w-D_{n,u}x}{2^n}.
  ```

  This is exact and algebraic, but the word-level implications for AB floor are
  not yet transparent.
- Green/mass coordinates are structured but not sufficient alone.  The row-233
  outlier shows that the final theorem must be a joint frontier result, not a
  one-axis classifier.
- Large rows are sparse for real supplied scans.  Rows $(400,251)$ and
  $(402,253)$ had eligible starts but no matched high-$Q$ windows in the latest
  30M-seed scan.  This may itself be supply attrition, but it limits direct
  empirical checking.

## Decision Point

The next spike should be an algebraic formulation attempt.  More data can
continue in the background, but the research program now needs a clean formal
document that tries to prove or falsify the following chain:

```text
low-entry parity cylinder + high positive near-return
  -> constrained AB defect source
  -> lower-envelope / reciprocal-mass frontier
  -> AB floor ceiling
  -> cycle-relevant large rows impossible after finite front check.
```

The best immediate deliverable is a proof-facing algebraic note with:

1. exact definitions of $\mathcal S(n,u,B,Q)$, $F_A(w)$, $r_w$, $x^*_w$, and
   the Green/lower-envelope response;
2. a list of equivalent formulations of low-entry/high-phase;
3. candidate lemmas ranked by strength and plausibility;
4. explicit statements of what each lemma would imply for the observed floor
   loss;
5. small adversarial examples and known counterpressure, especially the
   row-233 supplied floor `0.356` record.

This is a tractable next step because it does not require claiming the theorem
is already within reach.  It converts the accumulated experimental structure
into precise algebraic targets, and it should reveal whether the proof route is
genuinely viable or still missing a core invariant.

## Key Artifacts

Main log:

- `docs/research/step3-integer-supply-spike.md`
- `docs/research/step3-algebraic-formulation-spike.md`
- `docs/research/step3-algebraic-literature-scan.md`

Core new phase tools:

- `tools/cylinder_phase_observables.py`
- `tools/probe_low_entry_language_certificate.py`
- `tools/probe_augmented_return_state.py`
- `tools/probe_cylinder_phase_scan.py`
- `tools/probe_supply_phase_distribution.py`
- `tools/probe_phase_joint_tail.py`
- `tools/render_cylinder_phase_scan.py`

Latest completed data:

- `working_data/supply_phase_distribution_rows233_317_400_402_seed2026061555_summary.csv`
- `working_data/supply_phase_distribution_rows233_317_400_402_seed2026061555.csv`
- `working_data/cylinder_phase_scan_high_rows_minroot_seed2026061551_summary.csv`
- `working_data/cylinder_phase_scan_high_rows_minroot_seed2026061551.csv`
- `working_data/low_entry_language_rows34_55_89_B16_18_summary.csv`
- `working_data/low_entry_language_rows89_145_B20_summary.csv`
- `working_data/low_entry_language_row89_56_B22_summary.csv`
- `working_data/low_entry_language_row233_147_B24_summary.csv`
- `working_data/triangular_state_growth_row89_56_B16_18_20.md`
- `working_data/triangular_state_growth_row145_91_B20.md`
- `working_data/triangular_state_growth_row89_56_B22.md`
- `working_data/triangular_state_growth_row145_91_B22.md`
- `working_data/triangular_state_growth_row233_147_B22.md`
- `working_data/triangular_state_growth_row233_147_B24.md`
- `working_data/augmented_return_state_row89_56_B16_buckets8_10_12.md`
- `working_data/augmented_return_state_row89_56_B18_bucket8.md`
- `working_data/augmented_return_state_row89_56_B20_bucket8.md`
- `working_data/augmented_return_state_row89_56_B22_bucket8.md`

Most relevant visuals:

- `working_data/ab_green_visuals/cylinder_phase_scan_rows233_317_seed2026061549.png`
- `working_data/ab_green_visuals/entry_conditioned_frontier_rows233_317_seed2026061541.png`
- `working_data/ab_green_visuals/return_window_supply_attrition_rows233_485_seed2026061537.png`
- `working_data/ab_green_visuals/row_317_200_observable_display.png`
- `working_data/ab_green_visuals/row_317_200_h2_floor_loss_heatmap.png`
- `working_data/ab_green_visuals/low_entry_language_rows34_55_89_B16_18.png`
- `working_data/ab_green_visuals/low_entry_language_rows89_145_B20.png`
- `working_data/ab_green_visuals/low_entry_language_row89_56_B22.png`
- `working_data/ab_green_visuals/low_entry_language_row233_147_B24.png`
- `working_data/ab_green_visuals/row_317_200_h4_correction_fit_validation.png`
