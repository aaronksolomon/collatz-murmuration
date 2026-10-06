# Step 3 Centered-Envelope Working Log

Date opened: 2026-06-17

Status: append-style working log for the centered-envelope phase of the Step 3
integer-itinerary / AB-mismatch bridge.  This began as the scale-transfer log,
but the active route has sharpened to direct centered AB-envelope damage via a
word-near-trough / high-AB-ridge witness.  Scale transfer remains only a
fallback localization mechanism.

Earlier log:

- `step3-closure-cocycle-probe-log.md`

The theorem-facing companion is:

- `step3-integer-itinerary-ab-mismatch-spike.md`

## Scope

This log tracks proof attempts, focused probes, failed formulations, and
sequential findings around the current spike:

```text
forced low-discrepancy dangerous cell
  -> expanded shadow-basin near-trough
  -> high AB ridge / low word-height witness
  -> centered AB-envelope damage.
```

The local variables are the Step 3 suffix coordinates, not generic H2
coordinates.  On $J=[B,B+L)$:

```math
X_{B+t}=P_tX_B+H_t,
\qquad
P_t=\frac{3^{S_t}}{2^t}.
```

The deterministic localization criterion is:

```math
\varepsilon_H=
\frac{R_H+\operatorname{edge}_n}{X_B},
\qquad
R_H=\max_t H_t-\min_t H_t.
```

Active wells lie in the $\varepsilon_H$-thickening of the shadow-minimum basin.
The active proof burden is now weaker than full localization: show that a
fixed-width expanded shadow basin intersects a high AB ridge while $R_H/m_A$
is small enough to keep the word height low.

## Relation To AB $C/n$ Work

The existing AB minimax / Green notes already contain the important row-scale
lesson: AB envelope gaps away from active wells are naturally order $1/n$.
For this Step 3 bridge, we should reuse only the coordinate-level content:

```math
G_A^-(w)<\Gamma_A(\delta)/m_A\asymp C_\delta/n
\quad\Longrightarrow\quad
d(W(w),W_A)<\delta.
```

The proof should avoid importing the full H2 generic shell complexity.  H2 is
useful as an audit model for Green kernels and slack debit, but the active
Step 3 coordinates are:

- fixed profile $X_j(w)$;
- minimum $m(w)$;
- active wells $W(w)$;
- centered negative AB envelope defect $G_A^-(w)$;
- suffix shadow variables $P_t,H_t,X_B,R_H$;
- expanded shadow basins $\mathcal B_\lambda$.

## Current Lemma Chain

**Lemma A: exact affine suffix identity.**

```math
X_{B+t}=P_tX_B+H_t.
```

Here $H_0=0$ and

```math
H_{t+1}=
\begin{cases}
H_t/2,& b_t=0,\\
(3H_t+1)/2,& b_t=1.
\end{cases}
```

**Lemma B: offset-range bound.**

If suffix discrepancy is bounded by $D_L$, then

```math
R_H\le \frac{L}{3}2^{|\beta|L+2(\log_2 3)D_L}.
```

For a $\sigma\sqrt L$ strip,

```math
R_H/X_B
\le
\frac{L}{3X_B}2^{|\beta|L+2(\log_2 3)\sigma\sqrt L}.
```

**Lemma C: centered-envelope damage.**

Primary target:

```math
\ell_j=0\ (B\le j<n-C)
\quad\Longrightarrow\quad
G_A^-(w)\gg 1/n.
```

This is open and is the main work item.

**Lemma D: expanded shadow-basin witness.**

For fixed $\lambda$, prove that the dangerous forced suffix has some
$j\in\mathcal B_\lambda$ with $h_A(j)\ge a_0m_A$, while
$(\lambda+1)R_H/m_A<a_0-c/n$.

**Lemma E: shadow/AB phase separation.**

In the forced low-discrepancy dangerous cell,

```math
d(S_J(w),W_A)\ge\eta
```

for a fixed $\eta>0$ after the finite front.  Probe evidence currently supports
$\eta$ around `0.15--0.18`, with stronger separation under tighter Green gates.

**Lemma F: centered AB stability.**

Use the AB $C/n$ gap:

```math
G_A^-(w)<C_\delta/n
\quad\Longrightarrow\quad
d(W(w),W_A)<\delta.
```

## 2026-06-17: Reset Read

The subagent proof-bound check confirmed the corrected shape:

```text
low discrepancy bounds R_H;
low entry bounds q_B;
neither one alone makes R_H/X_B small.
```

Therefore the missing proof is not another symbolic identity.  It is a
scale-transfer theorem from the dangerous profile constraints to a lower bound
on $X_B$ at the suffix entrance.

The best next probes should compute theorem-facing coordinates directly:

- $X_B$;
- $R_H$;
- $\operatorname{edge}_n$ or an explicit proxy for outside-suffix active
  comparisons;
- $G_A^-(w)$, not only scalar `green_floor_loss_bits`;
- distance from the $\varepsilon_H$ shadow basin to $W_A$.

The best next algebra attempt should express high $F_A(w)$ and small
$G_A^-(w)$ as a centered lower-envelope inequality that can be evaluated at
the suffix entrance $B$.

## Immediate Work Queue

1. Add a centered $G_A^-(w)$ diagnostic to the shadow-phase probe.
2. Add $X_B$, $R_H/X_B$, and basin-to-AB summaries under gates
   $G_A^-(w)\le c/n$.
3. Try to prove a lower bound of the form

   ```math
   X_B\ge m(w)+\operatorname{AB\ envelope\ slack\ at\ }B
   ```

   and compare it to the offset-range bound.
4. Keep the old scalar Green gate only as a finite-row empirical filter until
   it is replaced by centered $G_A^-$.

## 2026-06-17: Centered Defect Probe

`tools/probe_integer_itinerary_shadow_phase.py` now writes theorem-facing
centered-envelope and shadow-basin fields:

- `x_b_log2`;
- `centered_green_defect`, the exact $G_A^-(w)$;
- `centered_green_scaled_n`, equal to $nG_A^-(w)$;
- the existing `offset_spread_over_x_log2`, equal to $\log_2(R_H/X_B)$.

The analyzer `tools/analyze_shadow_phase_separation.py` now supports
`--centered-green-c-gates`, which tests the theorem-facing gate
$G_A^-(w)\le c/n$ directly.

### Row $(233,147)$, Cap $B=22$

Command:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 \
  --cap-bits 22 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --parity-sigma-gate 1.2 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B22_C32_centered.csv
```

Result:

| group | count | log2 $X_B$ q50/q90/top | $nG_A^-$ q50/q90/top | shadow-to-AB q50/q90/top | log2 $R_H/X_B$ q50/q90/top |
|---|---:|---:|---:|---:|---:|
| all | `4` | `19.868/21.159/21.159` | `426.018/451.074/451.074` | `0.285/0.485/0.485` | `-9.215/-3.679/-3.679` |
| low sigma | `1` | `13.601/13.601/13.601` | `394.847/394.847/394.847` | `0.485/0.485/0.485` | `-3.679/-3.679/-3.679` |

The AB centered gap at this row is small:

| delta | $\Gamma_A(\delta)/m_A$ | $n\Gamma_A(\delta)/m_A$ |
|---:|---:|---:|
| `0.10` | `0.0047314` | `1.10242` |
| `0.15` | `0.0047314` | `1.10242` |
| `0.20` | `0.0047314` | `1.10242` |

Thus none of the $B=22$ low-entry records are remotely inside the centered
$C/n$ AB-stability cell.

### Row $(233,147)$, Cap $B=24$

Command:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 \
  --cap-bits 24 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --parity-sigma-gate 1.2 \
  --progress-every 4000000 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_centered.csv
```

Result:

| group | count | log2 $X_B$ q50/q90/top | $nG_A^-$ q50/q90/top | shadow-to-AB q50/q90/top | basin-to-AB q50/q90/top | log2 $R_H/X_B$ q50/q90/top |
|---|---:|---:|---:|---:|---:|---:|
| all | `62` | `15.541/18.332/21.094` | `409.728/439.188/458.607` | `0.444/0.489/0.494` | `0.202/0.446/0.476` | `-4.942/1.907/8.390` |
| low sigma | `27` | `16.223/17.715/19.668` | `381.101/425.378/439.188` | `0.459/0.489/0.494` | `0.193/0.451/0.476` | `-7.080/-3.417/1.970` |
| low sigma + floor $\ge0.15$ | `11` | `16.223/17.715/17.736` | `398.600/422.844/435.536` | `0.472/0.489/0.489` | `0.185/0.202/0.202` | `-7.579/-7.080/-7.051` |
| low sigma + floor $\ge0.15$, scalar Green $\le2.5$ | `3` | `16.736/17.736/17.736` | `407.787/435.536/435.536` | `0.485/0.489/0.489` | `0.197/0.202/0.202` | `-8.080/-7.080/-7.080` |

Centered-gate analyzer:

```bash
uv run python tools/analyze_shadow_phase_separation.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_centered.csv \
  --parity-sigma-gate 1.2 \
  --floor-gates 0.13 0.15 0.17 0.18 \
  --green-gates 2.0 2.3 2.5 3.0 \
  --centered-green-c-gates 1 2 4 100 400 450 \
  --min-shadow-separation 0.15 \
  --max-active-shadow 0.25
```

Read:

```text
All theorem-facing gates nG_A^- <= 1, 2, 4, and 100 are empty.
The first nonempty centered gates occur only around nG_A^- <= 400.
```

This is stronger than the earlier scalar-Green story.  Scalar
`green_floor_loss_bits` around `2.5` can still coexist with very large centered
negative AB envelope defect.  For active-well stability, the centered defect is
the right coordinate, and the tested low-entry records are already far outside
the AB-stability cell.

### Updated Read

The Step 3.2 proof may not need to prove scale transfer inside a populated
$G_A^-=O(1/n)$ dangerous cell, because the centered cell appears empty in the
forced low-entry language at the first clean row.  There are now two possible
routes:

1. **Stronger direct route.**  Prove that long forced integer itineraries force
   $G_A^-(w)\gg 1/n$ directly.  Then centered AB stability excludes the
   dangerous cell without needing detailed shadow-basin localization.
2. **Fallback localization route.**  If future caps produce records with
   small $G_A^-$, then use scale transfer:

   ```math
   X_B\gg R_H+\operatorname{edge}_n
   ```

   to localize active wells near the shadow basin, and combine with shadow/AB
   separation.

The next probe should therefore track both:

- minimum $nG_A^-$ over cap sweeps and higher rows;
- among any records with unusually small $nG_A^-$, whether
  $\log_2(R_H/X_B)$ is automatically negative enough for localization.

### Cap $B=25$ Confirmation

Command:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 \
  --cap-bits 25 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --parity-sigma-gate 1.2 \
  --progress-every 8000000 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_centered.csv
```

Analyzer:

```bash
uv run python tools/analyze_shadow_phase_separation.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_centered.csv \
  --parity-sigma-gate 1.2 \
  --floor-gates 0.13 0.15 0.17 0.19 \
  --green-gates 2.0 2.3 2.4 2.5 \
  --centered-green-c-gates 1 2 4 100 350 400 450 \
  --min-shadow-separation 0.15 \
  --max-active-shadow 0.25
```

Result:

| group | count | $nG_A^-$ min/q50/q90/top | shadow-to-AB min/q50/q90/top | log2 $R_H/X_B$ min/q50/q90/top | floor min/q50/q90/top |
|---|---:|---:|---:|---:|---:|
| all | `189` | `295.986/405.571/443.350/459.388` | `0.009/0.399/0.489/0.494` | `-14.560/-3.431/1.938/12.425` | `0.047/0.094/0.174/0.191` |
| low sigma | `92` | `295.986/398.673/438.288/456.215` | `0.009/0.376/0.481/0.494` | `-14.560/-5.858/-0.107/2.139` | `0.047/0.127/0.176/0.191` |
| low sigma + floor $\ge0.15$ | `29` | `363.026/398.502/438.229/443.350` | `0.185/0.464/0.489/0.494` | `-9.080/-8.058/-6.786/-4.322` | `0.151/0.174/0.177/0.191` |
| low sigma + floor $\ge0.19$ | `1` | `391.800/391.800/391.800/391.800` | `0.185/0.185/0.185/0.185` | `-6.572/-6.572/-6.572/-6.572` | `0.191/0.191/0.191/0.191` |

The theorem-facing centered gates are again empty:

```text
low sigma + floor >= 0.13 + nG_A^- <= 1, 2, 4, 100: no records.
low sigma + floor >= 0.15 + nG_A^- <= 1, 2, 4, 100: no records.
```

The first nonempty centered gates occur only around $nG_A^-\le350$ or
$nG_A^-\le400$, far above the AB stability scale
$n\Gamma_A(\delta)/m_A\approx1.102$.

### Direct Centered-Envelope Lemma Candidate

The evidence suggests making direct centered-envelope damage the primary
target:

```math
\ell_j=0\ (B\le j<n-C)
\quad\Longrightarrow\quad
G_A^-(w)\ge C_0
```

or, in the weaker form enough for AB stability,

```math
\ell_j=0\ (B\le j<n-C)
\quad\Longrightarrow\quad
nG_A^-(w)\to\infty
```

inside the row family after the finite front.  This would bypass the need to
first prove scale transfer for a populated $G_A^-=O(1/n)$ dangerous cell.

A useful deterministic sufficient condition is:

```math
\exists j,\qquad
d(j,W_A)\ge\eta n,\qquad
X_j(w)-m(w)\le \varepsilon\,m_A.
```

Then

```math
G_A^-(w)
\ge
\Gamma_A(\eta)/m_A-\varepsilon.
```

If $\varepsilon=o(1/n)$ or even $\varepsilon<c_\eta/n$, centered AB stability
is contradicted.  The scale-transfer localization route proves this condition
by showing actual active wells follow shadow minima.  The direct route can be
weaker: it only needs a near-minimum of the centered word profile in the
wrong phase, not a full active-well localization theorem.

Working proof route:

```text
forced itinerary + low discrepancy
  -> shadow trough or near-trough lies away from AB
  -> word profile has a near-minimum at that wrong phase
  -> centered G_A^- exceeds the AB gap.
```

The large observed values of $nG_A^-$ suggest the true bound may be much
stronger than $C/n$; the first theorem should aim only for a fixed multiple of
$1/n$.

### Algebraic Formulation: Witness Near-Trough In Wrong Phase

The centered defect has an exact witness form.  Let

```math
m(w)=\min_j X_j(w),
\qquad
m_A=\min_j X_j(A),
\qquad
h_w(j)=X_j(w)-m(w),
\qquad
h_A(j)=X_j(A)-m_A.
```

Then

```math
G_A^-(w)=
\frac1{m_A}\max_j\left(h_A(j)-h_w(j)\right)_+.
```

For a distance gate $\eta$, define the AB gap

```math
\Gamma_A(\eta)=
\min_{d(j,W_A)\ge\eta n}h_A(j).
```

The direct sufficient condition is:

```math
\exists j,\qquad
d(j,W_A)\ge\eta n,\qquad
h_w(j)\le\varepsilon m_A
\quad\Longrightarrow\quad
G_A^-(w)\ge\Gamma_A(\eta)/m_A-\varepsilon.
```

Thus direct centered damage reduces to finding a word-near-trough in the wrong
AB phase.  The proposed forced-itinerary lemma is:

```text
forced low-entry integer itinerary + low discrepancy
  -> there exists j near the shadow trough,
     far from AB wells,
     with h_w(j) small compared with m_A.
```

This is weaker than full active-well localization.  It does not require
$j\in W(w)$; it only needs $h_w(j)$ below the AB gap scale.  Since
$\Gamma_A(\eta)/m_A\asymp C_\eta/n$, a target of
$h_w(j)/m_A\le C_\eta/(2n)$ would already contradict centered AB stability.

The witness probe now records:

- `centered_green_witness_to_ab_distance`;
- `centered_green_witness_to_shadow_distance`;
- `centered_green_witness_to_basin_distance`;
- `centered_green_witness_ab_height`;
- `centered_green_witness_word_height`.

The algebraic probe question is:

```text
Is the G_A^- witness consistently close to the shadow trough/basin and far
from AB wells, with small word-centered height?
```

If yes, the direct proof can target shadow near-trough existence rather than
full active-well localization.

### Witness Probe: Row $(233,147)$, Cap $B=22$

Command:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 \
  --cap-bits 22 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --parity-sigma-gate 1.2 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B22_C32_witness.csv
```

Result:

| group | count | witness-to-AB q50/q90/top | witness-to-shadow q50/q90/top | witness word-height/m_A q50/q90/top | $nG_A^-$ q50/q90/top |
|---|---:|---:|---:|---:|---:|
| all | `4` | `0.279/0.408/0.408` | `0.006/0.107/0.107` | `0.086/0.215/0.215` | `426.018/451.074/451.074` |
| low sigma | `1` | `0.408/0.408/0.408` | `0.107/0.107/0.107` | `0.101/0.101/0.101` | `394.847/394.847/394.847` |

Read:

```text
The centered-defect witness is far from AB wells and close to the shadow
phase.  Its word-centered height is small on the m_A scale, while the AB
height at that phase is large.  This is exactly the near-trough-in-wrong-phase
mechanism.
```

### Witness Probe: Row $(233,147)$, Cap $B=24$

Command:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 \
  --cap-bits 24 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --parity-sigma-gate 1.2 \
  --progress-every 4000000 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_witness.csv
```

Analyzer:

```bash
uv run python tools/analyze_shadow_phase_separation.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_witness.csv \
  --parity-sigma-gate 1.2 \
  --floor-gates 0.13 0.15 0.17 \
  --green-gates 2.5 3.0 \
  --centered-green-c-gates 1 2 4 400 450 \
  --min-shadow-separation 0.15 \
  --max-active-shadow 0.25
```

Result:

| group | count | witness-to-AB min/q50/q90/top | witness-to-shadow min/q50/q90/top | witness AB-height/m_A min/q50/q90/top | witness word-height/m_A min/q50/q90/top | $nG_A^-$ min/q50/q90/top |
|---|---:|---:|---:|---:|---:|---:|
| all | `62` | `0.082/0.401/0.476/0.489` | `0.000/0.105/0.283/0.378` | `1.580/1.903/1.986/1.986` | `0.000/0.101/0.295/0.525` | `295.986/409.728/439.188/458.607` |
| low sigma | `27` | `0.082/0.408/0.476/0.476` | `0.000/0.142/0.292/0.378` | `1.580/1.903/1.930/1.986` | `0.000/0.180/0.324/0.525` | `295.986/381.101/425.378/439.188` |
| low sigma + floor $\ge0.15$ | `11` | `0.197/0.197/0.476/0.476` | `0.004/0.270/0.292/0.292` | `1.903/1.930/1.930/1.930` | `0.061/0.220/0.299/0.323` | `368.187/398.600/422.844/435.536` |
| low sigma + floor $\ge0.15$, scalar Green $\le2.5$ | `3` | `0.197/0.197/0.197/0.197` | `0.283/0.288/0.292/0.292` | `1.930/1.930/1.930/1.930` | `0.061/0.180/0.299/0.299` | `380.086/407.787/435.536/435.536` |

Refined read:

```text
The direct centered-envelope damage is not merely the order-1/n AB gap away
from wells.  The G_A^- witness usually lands on a high AB ridge:
h_A(j)/m_A is about 1.9 in the high-floor low-sigma gates, while h_w(j)/m_A is
about 0.22--0.32.  This gives fixed-size centered damage.
```

The sharper sufficient condition is therefore:

```math
\exists j,\qquad
h_A(j)\ge a_0m_A,\qquad
h_w(j)\le a_1m_A,\qquad
a_0-a_1\gg 1/n
\quad\Longrightarrow\quad
G_A^-(w)\gg 1/n.
```

The forced-itinerary proof should try to show that the low-discrepancy shadow
places a word near-trough on one of these high AB-ridge phases.  This is
stronger and more realistic than using only
$d(j,W_A)\ge\eta n$, whose AB gap lower bound is only order $1/n$.

## Step 4: Expanded Shadow-Basin Near-Trough

The first word-near-trough refinement is that the centered witness is tied more
cleanly to the shadow basin than to the exact shadow minimum.  For the suffix
identity

```math
X_{B+t}=P_tX_B+H_t,
```

write

```math
R_H=\max_tH_t-\min_tH_t,\qquad
P_{\min}=\min_tP_t.
```

For $\lambda\ge0$, define the expanded shadow basin

```math
\mathcal B_\lambda
=\left\{B+t:P_t\le P_{\min}+\lambda R_H/X_B\right\}.
```

If an active well lies in $\mathcal B_1$ and $j\in\mathcal B_\lambda$, then

```math
h_w(j)\le(\lambda+1)R_H.
```

Thus the Step 4 bridge can be stated as three simpler claims:

1. dangerous forced records place an active well in $\mathcal B_1$;
2. $\mathcal B_\lambda$ contains a high AB-ridge coordinate for fixed
   $\lambda$;
3. $R_H/m_A$ is bounded small enough that
   $(\lambda+1)R_H/m_A<a_0-c/n$.

Together these give a direct centered witness:

```math
h_A(j)\ge a_0m_A,\qquad
h_w(j)\le(\lambda+1)R_H,
```

and hence

```math
G_A^-(w)\ge a_0-(\lambda+1)R_H/m_A.
```

This avoids needing the centered witness to coincide with the exact shadow
minimum.  It only needs a fixed-width expanded basin to pass through an AB
ridge.

### Expanded-Basin Probe: Row $(233,147)$, Cap $B=24$

The shadow-phase probe now records:

- `offset_spread_over_ab_floor_log2`, equal to $\log_2(R_H/m_A)$;
- `centered_green_witness_shadow_basin_lambda`, the least $\lambda$ placing
  the centered witness in $\mathcal B_\lambda$.

Command:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 \
  --cap-bits 24 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --parity-sigma-gate 1.2 \
  --progress-every 4000000 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_expanded_basin.csv
```

Analyzer:

```bash
uv run python tools/analyze_shadow_phase_separation.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_expanded_basin.csv \
  --parity-sigma-gate 1.2 \
  --floor-gates 0.13 0.15 0.17 \
  --green-gates 2.5 3.0 \
  --centered-green-c-gates 1 2 4 400 450 \
  --min-shadow-separation 0.15 \
  --max-active-shadow 0.25
```

Key dangerous-cell rows:

| group | count | basin-to-AB min/q50/top | $\log_2(R_H/m_A)$ min/q50/top | witness $\lambda$ min/q50/top | witness AB-height/m_A min/q50/top | witness word-height/m_A min/q50/top |
|---|---:|---:|---:|---:|---:|---:|
| low sigma + floor $\ge0.15$ | `11` | `0.155/0.185/0.202` | `-3.603/-3.595/-3.591` | `0.740/2.652/3.894` | `1.903/1.930/1.930` | `0.061/0.220/0.323` |
| low sigma + floor $\ge0.15$, Green $\le2.5$ | `3` | `0.193/0.197/0.202` | `-3.591/-3.591/-3.591` | `0.740/2.171/3.602` | `1.930/1.930/1.930` | `0.061/0.180/0.299` |

The dangerous cell also has `active->basin = 0` throughout.  The observed
constant-width statement is therefore:

```text
low sigma + high floor
  -> active well in B_1
  -> centered witness in B_4
  -> B_4 is separated from AB wells and crosses a high AB ridge.
```

Numerically, in the sharper Green $\le2.5$ cell,
$R_H/m_A\approx2^{-3.591}\approx0.083$, so the crude algebraic bound with
$\lambda=4$ gives $h_w(j)/m_A\le5R_H/m_A\approx0.416$.  The observed witness
height is at most `0.299`, and $h_A(j)/m_A=1.930$, giving fixed-size centered
damage.  This is much stronger than the $C/n$ AB-stability threshold.

Current Step 4 target:

```math
\text{forced suffix + low discrepancy + high floor}
\quad\Longrightarrow\quad
\mathcal B_4\cap\{j:h_A(j)\ge a_0m_A\}\ne\varnothing
```

with $a_0$ bounded away from zero in the row-asymptotic regime, plus the
small-scale estimate $R_H/m_A\le r_0$ with $5r_0<a_0$.  The hard part is now
purely phase-geometric: prove that the forced itinerary shadow basin crosses
a high AB ridge while staying separated from AB wells.

### Formulation Attempt: Step 4 Relation

Fix a row sequence with $u/n\to\alpha$, a cap $B=o(n)$ or fixed $B$, and a
suffix $J=[B,n-C)$.  For a forced integer-itinerary word, set

```math
X_{B+t}=P_tX_B+H_t,\qquad
R_H=\max_{0\le t<|J|}H_t-\min_{0\le t<|J|}H_t.
```

Let

```math
\mathcal B_\lambda(J)=
\left\{B+t\in J:P_t\le P_{\min}+\lambda R_H/X_B\right\}.
```

The desired Step 4 relation is:

```math
\ell_j=0\ (B\le j<n-C),\quad
\operatorname{disc}_J(w)\le\sigma\sqrt{|J|},\quad
F_A(w)\ge f
\quad\Longrightarrow\quad
\exists j\in\mathcal B_{\lambda_0}(J): h_A(j)\ge a_0m_A,
```

with constants $\lambda_0,a_0>0$ depending only on the row density and gates,
not on $n$.

The algebraic closing condition is separate:

```math
R_H/m_A\le r_0,\qquad
(\lambda_0+1)r_0<a_0-c/n.
```

If both hold, then any active well $i\in\mathcal B_1(J)$ gives

```math
h_w(j)
=X_j(w)-m(w)
\le X_j(w)-X_i(w)
\le(\lambda_0+1)R_H,
```

and therefore

```math
G_A^-(w)
\ge \frac{h_A(j)-h_w(j)}{m_A}
\ge a_0-(\lambda_0+1)R_H/m_A
>c/n.
```

So the proof can be divided into four bounded statements:

1. **Basin contact:** the dangerous forced suffix has an active well in
   $\mathcal B_1(J)$.
2. **Expanded-basin ridge:** $\mathcal B_{\lambda_0}(J)$ intersects a high
   AB ridge, $h_A\ge a_0m_A$.
3. **Offset scale:** $R_H/m_A\le r_0$ under the same gates.
4. **AB stability:** $G_A^-(w)>c/n$ contradicts the AB-like centered stability
   cell required by a surviving cycle candidate.

The current data suggests the numerical template

```math
\lambda_0=4,\qquad
a_0\approx1.9,\qquad
r_0\approx2^{-3.6}.
```

These constants are intentionally loose.  The proof should first aim for any
fixed $\lambda_0,a_0,r_0$ with $(\lambda_0+1)r_0<a_0$, then improve the
constants only if a finite-front verification needs margin.

### Main-Line Refinement: Suffix-Local Minimum First

The Step 4 proof should now use $\Delta_J$, not active-well localization, as
the main line.  The needed statement splits naturally into:

**Step 4a: suffix contact or near-contact.**

```math
\ell_j=0\ (B\le j<n-C),\quad
\operatorname{disc}_J(w)\le\sigma\sqrt{|J|},\quad
F_A(w)\ge f
\quad\Longrightarrow\quad
\Delta_J/m_A\le d_0.
```

In the current dangerous data, $d_0=0$: the global word minimum occurs inside
the suffix.  The theorem should first try for exact suffix contact after a
finite front; a small $d_0$ version is the fallback.

**Step 4b: expanded-basin ridge hit.**

```math
\ell_j=0\ (B\le j<n-C),\quad
\operatorname{disc}_J(w)\le\sigma\sqrt{|J|},\quad
F_A(w)\ge f
\quad\Longrightarrow\quad
\exists j\in\mathcal B_{\lambda_0}(J):h_A(j)\ge a_0m_A.
```

**Step 4c: offset scale.**

```math
R_H/m_A\le r_0.
```

These close Step 4 provided

```math
d_0+(\lambda_0+1)r_0<a_0-C_{\text{AB}}/n.
```

This is preferable to the earlier active-basin statement because it cleanly
handles records whose global minimum lies just outside $J$.  It also makes the
roles of the three remaining proof obligations independent:

```text
suffix contact controls the baseline height;
ridge hit supplies the high AB coordinate;
offset scale transfers the basin hit into low word height.
```

### Distributed Review: Refined Step 4 Coordinates

Four independent review passes converged on two improvements.

First, the clean theorem target should be stated as low-word / high-AB set
intersection, with expanded basins as one proof mechanism:

```math
L_\epsilon(w)=\{j:h_w(j)\le\epsilon m_A\},\qquad
R_a(A)=\{j:h_A(j)\ge a m_A\}.
```

The desired conclusion is

```math
L_\epsilon(w)\cap R_a(A)\ne\varnothing,
```

with $a-\epsilon>C_{\text{AB}}/n$.

Second, the algebraic closure should not require an active well in
$\mathcal B_1$.  Define the suffix-local minimum height

```math
\Delta_J=\min_{B\le k<n-C}h_w(k).
```

If $j\in\mathcal B_\lambda(J)$ and $h_A(j)\ge a_0m_A$, then

```math
h_w(j)\le \Delta_J+(\lambda+1)R_H.
```

Therefore

```math
G_A^-(w)
\ge a_0-\Delta_J/m_A-(\lambda+1)R_H/m_A.
```

The earlier active-well-in-basin condition is the special case
$\Delta_J=0$.  This is the better formal Step 4 closing statement:

```math
\exists j\in\mathcal B_{\lambda_0}(J):h_A(j)\ge a_0m_A,
\qquad
\Delta_J/m_A+(\lambda_0+1)R_H/m_A<a_0-C_{\text{AB}}/n.
```

The reviews also suggested keeping the exact lower-envelope identity in view:

```math
X_{B+t}=q_{B+t}+P_t(X_B-q_B).
```

For fixed suffix data, this is a one-parameter lower-envelope problem

```math
Y_t(A)=q_{B+t}+AP_t,\qquad A=X_B-q_B.
```

The intrinsic near-trough formulation is:

```math
M_\tau(A)=\{B+t:Y_t(A)\le \min_sY_s(A)+\tau m_A\},
```

and the target becomes

```math
M_\tau(A)\cap R_a(A)\ne\varnothing.
```

This may be the cleaner proof route.  The expanded-basin statement is then a
coarse certificate for a lower-envelope ridge hit.

The lower-hull review sharpened this further.  For a fixed suffix, each
coordinate is a line in the amplitude $A=X_B-q_B$:

```math
Y_t(A)=q_{B+t}+AP_t.
```

For a high AB ridge level $a$, define the exact ridge excess

```math
\tau_R(A)
=\min_{j:h_A(j)\ge a m_A}
\frac{Y_j(A)-\min_tY_t(A)}{m_A}.
```

The intrinsic Step 4 target is:

```math
\tau_R(A)+\Delta_J/m_A<a-C_{\text{AB}}/n.
```

The expanded-basin route proves this with the coarse bound

```math
\tau_R(A)\le(\lambda_0+1)R_H/m_A.
```

but the lower-hull route can certify $\tau_R(A)$ exactly.  For each ridge
coordinate $j$, the near-minimum condition

```math
Y_j(A)\le Y_i(A)+\tau m_A\qquad(i\in J)
```

is a collection of linear inequalities in $A$.  Hence the admissible set

```math
C_j(\tau)=
\{A:Y_j(A)\le Y_i(A)+\tau m_A\text{ for all }i\in J\}
```

is an interval, possibly empty.  A lower-hull certificate for Step 4 is an
interval cover

```math
I_{\text{adm}}
\subseteq
\bigcup_{j:h_A(j)\ge a m_A}C_j(\tau),
```

where $I_{\text{adm}}$ is the amplitude interval forced by the low-entry /
high-floor gates.  The main missing object for this route is therefore a
theorem-level description of $I_{\text{adm}}$.  If that can be bounded
cleanly, Step 4 becomes a one-dimensional lower-envelope certificate.

### Ridge-Intersection Probe: Row $(233,147)$, Cap $B=24$

The probe now records:

- `suffix_min_word_height`, equal to $\Delta_J/m_A$;
- `active_well_in_suffix`;
- `ridge_lambda_ge_1_9`, the least expanded-basin $\lambda$ needed to hit a
  suffix coordinate with $h_A(j)\ge1.9m_A$;
- `ridge_word_height_ge_1_9`, the minimum word height at such a ridge hit.

Command:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 \
  --cap-bits 24 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --parity-sigma-gate 1.2 \
  --progress-every 4000000 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_step4_delta_ridge.csv
```

Analyzer:

```bash
uv run python tools/analyze_shadow_phase_separation.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_step4_delta_ridge.csv \
  --parity-sigma-gate 1.2 \
  --floor-gates 0.13 0.15 0.17 \
  --green-gates 2.5 3.0 \
  --centered-green-c-gates 1 2 4 400 450 \
  --min-shadow-separation 0.15 \
  --max-active-shadow 0.25
```

Key rows:

| group | count | $\Delta_J/m_A$ min/q50/top | ridge $\lambda$ for $h_A\ge1.9m_A$ min/q50/top | ridge word-height/m_A min/q50/top | active well in suffix |
|---|---:|---:|---:|---:|---:|
| all | `62` | `0.000/0.000/1.226` | `0.000/0.892/15.691` | `0.000/0.324/16.559` | `37` |
| low sigma | `27` | `0.000/0.000/0.333` | `0.000/2.122/11.144` | `0.059/0.295/1.787` | `21` |
| low sigma + floor $\ge0.15$ | `11` | `0.000/0.000/0.000` | `0.707/2.598/3.894` | `0.059/0.216/0.323` | `11` |
| low sigma + floor $\ge0.15$, Green $\le2.5$ | `3` | `0.000/0.000/0.000` | `0.707/2.122/3.537` | `0.059/0.177/0.295` | `3` |

Read:

```text
The broad low-sigma class is mixed, so low discrepancy alone is not the
right theorem hypothesis.  In the dangerous high-floor cell, however,
Delta_J=0, the active well lies in the suffix, and a high AB ridge is hit by
B_4 with low word height.  This supports the refined Step 4 statement and
shows exactly where the proof needs the high-floor / forced-language gates.
```

Numerically, in the high-floor Green $\le2.5$ cell,

```math
\lambda_0\le4,\qquad
\Delta_J=0,\qquad
R_H/m_A\approx2^{-3.591},\qquad
h_w(j)/m_A\le0.295,\qquad
h_A(j)/m_A\ge1.9.
```

So the direct observed margin is about

```math
1.9-0.295\approx1.6,
```

far above the AB stability threshold $C_{\text{AB}}/n\approx1/233$.

### Cap $B=25$: Lower-Hull Excess Beats Fixed Basin Width

Rerunning the same row at cap $B=25$ with the final Step 4 diagnostics gives
a more informative picture.  The coarse expanded-basin constant is not stable
as a small number across all high-floor gates: some records need ridge
$\lambda$ larger than `4`.  However, the exact lower-hull ridge excess

```math
\tau_R(A)=
\min_{j:h_A(j)\ge1.9m_A}
\frac{X_j(w)-\min_{k\in J}X_k(w)}{m_A}
```

remains small in the dangerous cells.

Command:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 \
  --cap-bits 25 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --parity-sigma-gate 1.2 \
  --progress-every 8000000 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv
```

Analyzer:

```bash
uv run python tools/analyze_shadow_phase_separation.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --parity-sigma-gate 1.2 \
  --floor-gates 0.13 0.15 0.17 0.19 \
  --green-gates 2.4 2.5 3.0 \
  --centered-green-c-gates 1 2 4 400 450 \
  --min-shadow-separation 0.15 \
  --max-active-shadow 0.30
```

Key rows:

| group | count | $\Delta_J/m_A$ min/q50/top | ridge $\lambda$ min/q50/top | $\tau_R$ min/q50/top | active well in suffix |
|---|---:|---:|---:|---:|---:|
| low sigma | `92` | `0.000/0.000/1.536` | `0.000/1.909/384.368` | `0.000/0.482/7.851` | `61` |
| low sigma + floor $\ge0.15$ | `29` | `0.000/0.000/0.093` | `0.000/3.235/18.200` | `0.000/0.290/1.503` | `22` |
| low sigma + floor $\ge0.15$, Green $\le2.5$ | `5` | `0.000/0.000/0.059` | `0.707/3.537/9.197` | `0.059/0.295/1.263` | `4` |
| low sigma + floor $\ge0.19$ | `1` | `0.000/0.000/0.000` | `5.234/5.234/5.234` | `1.263/1.263/1.263` | `1` |

Read:

```text
The fixed B_4 ridge-hit statement is too coarse as a universal cap-level
target.  At B=25, the top-floor record needs ridge lambda about 5.2 for
h_A>=1.9m_A, but the actual lower-hull excess is only 1.263.  Since
1.9 - 1.263 is still fixed-size, the centered-envelope contradiction remains
strong.  The exact lower-hull tau_R is therefore the better Step 4 engine.
```

Updated call:

```text
main theorem statement: Delta_J + tau_R < a - C_AB/n;
proof engine: lower hull / amplitude interval certificates;
expanded basins: useful coarse diagnostic, not the final object to prove.
```

The hard problem is now sharper: obtain theorem-level control of $\tau_R(A)$
for admissible amplitudes $A=X_B-q_B$, rather than prove a small universal
expanded-basin width.

### Lower-Hull Certificate Tool

`tools/certify_step4_lower_hull.py` now reconstructs selected starts and
computes the exact lower-hull ridge certificates.  For a chosen tolerance
$\tau$, each high-AB ridge coordinate has an interval

```math
C_j(\tau)=
\{A:Y_j(A)\le Y_i(A)+\tau m_A\text{ for all }i\in J\}.
```

The tool reports whether the actual amplitude $A=X_B-q_B$ lies in that
interval.

Example commands:

```bash
uv run python tools/certify_step4_lower_hull.py \
  --row 233,147 \
  --cap-bits 25 \
  --starts 27988635 14934241 \
  --suffix-stop-deficit 32 \
  --ridge-height 1.9 \
  --interval-tau 1.3 \
  --top-k 8

uv run python tools/certify_step4_lower_hull.py \
  --row 233,147 \
  --cap-bits 24 \
  --starts 14934241 \
  --suffix-stop-deficit 32 \
  --ridge-height 1.9 \
  --interval-tau 0.5 \
  --top-k 5
```

Selected certificates:

| row/cap/start | $\Delta_J/m_A$ | best ridge index | $h_A/m_A$ | $\tau_R$ | interval contains $A$ |
|---|---:|---:|---:|---:|---:|
| `(233,147)`, `B=25`, `27988635` | `0.000` | `48` | `1.916` | `1.263` | `1` at $\tau=1.3$ |
| `(233,147)`, `B=25`, `14934241` | `0.085` | `151` | `1.972` | `0.480` | `1` at $\tau=1.3$ |
| `(233,147)`, `B=24`, `14934241` | `0.085` | `151` | `1.972` | `0.480` | `1` at $\tau=0.5$ |

This confirms the interval-cover picture on concrete records: once $\tau$ is
set above the measured $\tau_R$, the actual admissible amplitude lies inside
the corresponding ridge interval.  The next lower-hull task is to move from
selected-start certificates to a gate-level interval cover for all admissible
amplitudes in a dangerous cell.

### Admissible Amplitude Interval `I_adm`

The floor-only amplitude condition is too weak:

```math
I_{\text{floor}}(f)
=\left\{A:\min_{t\in J}Y_t(A)\ge f m_A\right\}.
```

It is often unbounded and includes amplitudes for which the suffix lower hull
is no longer near the active word trough.  The cleaner Step 4 object is the
finite suffix-minimum band

```math
I_{\text{adm}}(f,M)
=\left\{A:f m_A\le \min_{t\in J}Y_t(A)\le M m_A\right\}.
```

For a high AB ridge set

```math
R(a_0)=\{j\in J:h_A(j)\ge a_0m_A\},
```

the candidate certificate statement is

```math
I_{\text{adm}}(f,M)\subset
\bigcup_{j\in R(a_0)}
\left\{A:Y_j(A)\le \min_{t\in J}Y_t(A)+\tau m_A\right\}.
```

This gives the Step 4 defect

```math
G_A^-(w)\ge a_0-\tau-(M-f),
```

using only that the global floor is at least $f m_A$ and the suffix minimum is
at most $M m_A$.  In the sharper actual-start form, $M-f$ is replaced by the
measured suffix displacement $\Delta_J/m_A$.

`tools/certify_step4_lower_hull.py` now reports whether the union of all
high-ridge intervals covers `I_band`, not just whether the sampled amplitude
lies in one interval.

Probe summary for row `(233,147)`, suffix `[B,n-32)`, $a_0=1.9$, and
$I_{\text{adm}}(0.15,0.20)$:

| cap | gated records | gate | max cover $\tau$ | margin $1.9-\tau-0.05$ |
|---:|---:|---|---:|---:|
| `B=24` | `11` | low sigma, floor $\ge0.15$ | `1.00` | `0.85` |
| `B=25` | `5` | low sigma, floor $\ge0.15$, Green $\le2.5$ | `1.35` | `0.50` |
| `B=25` | `29` | low sigma, floor $\ge0.15$ | `1.75` | `0.10` |

The B=25 worst case without a Green gate is start `18098815`.  At
$\tau=1.75$, one ridge interval covers the full
$I_{\text{adm}}(0.15,0.20)$ band, with best actual $\tau_R=1.503$ at ridge
index `197`.  The full gate therefore remains barely positive at this row,
while the Green-restricted dangerous subset has a much larger margin.

Immediate interpretation:

```text
I_adm(f,M) is the right Step 4 interval object.
The width M-f must stay small; widening M quickly consumes the margin.
The next proof target is a theorem-level reason that dangerous suffixes land
in a narrow band, or a parallel lemma that the wider-band tail is excluded by
Green/phase pressure.
```

### Dangerous Suffix Tail Split

Reviewer consensus: the remaining gap is not arithmetic inside the
lower-hull certificate.  It is the theorem-level description of which
amplitudes are actually admissible.  The continuum interval
$I_{\text{adm}}(f,M)$ may be an over-relaxation unless it is supplemented by
front, closure, or discrete low-address constraints.

Direct probe on row `(233,147)`, cap `B=25`, low sigma and floor $\ge0.15$:

```text
actual suffix minimum = floor + Delta_J/m_A.
```

| actual suffix-min gate | count | active well in suffix | Green range | max actual $\tau_R$ | max ridge word height |
|---:|---:|---:|---:|---:|---:|
| $>0.20$ | `6` | `0` | `2.499..2.732` | `0.708` | `0.766` |
| $>0.24$ | `1` | `0` | `2.732` | `0.228` | `0.321` |
| $>0.25$ | `0` | `0` | `-` | `-` | `-` |

At cap `B=24`, the same gate has no actual suffix tail above `0.20`; all
high-floor records have suffix contact, $\Delta_J=0$.

For the six actual B=25 tail records, the interval certificate is easier than
the narrow-band worst case:

| band | records | max cover $\tau$ | margin $1.9-\tau-(M-0.15)$ |
|---|---:|---:|---:|
| $I_{\text{adm}}(0.20,0.25)$ on actual-tail suffixes | `6` | `1.10` | `0.70` |
| $I_{\text{adm}}(0.15,0.25)$ on actual-tail suffixes | `6` | `1.10` | `0.70` |

This suggests a two-case Step 4 proof:

```text
Case 1: suffix-contact / narrow suffix band.
  Use I_adm(0.15,0.20).  Current B=25 full-gate worst tau is 1.75,
  leaving a small but positive margin 0.10.

Case 2: suffix tail, min_J X > 0.20 m_A.
  Then the active word well is outside J in all current data.
  On the actual tail suffixes, high AB ridges are closer to the suffix lower
  hull, with cover tau <= 1.10 and large margin.
```

The broad statement "cover $I_{\text{adm}}(0.20,0.25)$ for every suffix" is
too strong: it includes hypothetical amplitudes for suffixes whose actual
amplitude lies in the narrow band.  Those hypothetical amplitudes are likely
excluded by the front closure / low-address discreteness, not by the suffix
lower hull alone.  Therefore the next theorem statement should not treat $A$
as a fully free real parameter; it should either:

1. add a closure-coordinate admissibility condition on
   $A=X_B-q_B=E_B/D$;
2. restrict the tail lemma to suffixes whose actual/global minimum lies
   outside $J$;
3. or replace continuum interval cover by a discrete low-address amplitude
   certificate.

A quotient-only simplification was tested and looks negative.  Define

```math
\tau_q=
\min_{j:h_A(j)\ge1.9m_A}
\frac{q_j-\min_t q_t}{m_A}.
```

On the same B=25 floor-gated records, $\tau_q$ is usually enormous
(median about `468`, maximum about `32906`).  Even in the actual suffix tail,
$\tau_q$ ranges from about `189` to `1216`.  Thus the quotient orbit alone
does not supply the low-word/high-AB witness; the cancellation between
$q_t$ and $A P_t$ is essential.

Working tail mechanism:

```text
If the suffix minimum is above the narrow band, then the true active well has
escaped the suffix.  That escape is not a failure mode: in current data it
forces the affine cancellation q_t + A P_t to place a high AB ridge close to
the suffix lower hull.  The proof should split this as an outside-suffix
active-well/closure-amplitude regime rather than widen the narrow interval
for every suffix.
```

### Hypothetical Tail Exclusion: Discrete Amplitudes

The continuum lower-hull relaxation is now the likely source of the
hypothetical tail problem.  For a fixed suffix, $I_{\text{adm}}$ treats
$A=X_B-q_B$ as a real parameter.  Actual low-entry candidates only realize a
finite set of prefix-produced amplitudes, and full closure fixes one
amplitude for each full word.

New probe:

```bash
uv run python tools/probe_step4_discrete_tail_admissibility.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --row 233,147 \
  --cap-bits 25 \
  --suffix-stop-deficit 32 \
  --arc-sigma-gate 1.2 \
  --floor-gate 0.15 \
  --actual-suffix-upper 0.20 \
  --tail-lower 0.20 \
  --tail-upper 0.25
```

The probe groups all observed low-entry records by their forced suffix word.
For each narrow actual record, it asks whether any observed amplitude with the
same suffix lands in the continuous tail interval
$I_{\text{adm}}(0.20,0.25)$.

Results:

| cap | CSV records | suffix groups | narrow checked | same-suffix tail occupants | distance to tail, $A/m_A$ min/median/max |
|---:|---:|---:|---:|---:|---:|
| `B=25` | `189` | `138` | `23` | `0` | `0.433/2.939/5.270` |
| `B=24` | `62` | `51` | `11` | `0` | `1.469/2.342/6.531` |

For the hardest narrow-band examples, the continuous tail interval is real
but empty of same-suffix observed low-entry amplitudes:

| start | actual suffix min | same-suffix observed amplitudes in tail |
|---:|---:|---:|
| `18098815` | `0.174` | `0` |
| `27988635` | `0.191` | `0` |
| `32175670` | `0.174` | `0` |
| `32175671` | `0.173` | `0` |

This suggests the correct replacement for broad continuum tail coverage:

```math
I_{\text{disc}}(s)
=\{A:X_B-q_B\text{ is produced by a low-address prefix attached to suffix }s\}.
```

Then Step 4 should certify

```math
I_{\text{disc}}(s)\cap I_{\text{adm}}(0.20,0.25)=\varnothing
```

for suffixes whose actual amplitudes are in the narrow band, while using the
easier tail lower-hull certificate for suffixes whose actual discrete
amplitude really lies above `0.20`.

The closure-coordinate version is likely the theorem-facing form.  Since

```math
A=X_B-q_B=E_B/D,
```

the fake continuum tail should be excluded by rooted closure-error or
low-address congruence constraints, rather than by suffix lower-hull geometry
alone.

Current best proof split:

1. **Narrow actual amplitude:** certify the actual/discrete amplitude set in
   $I_{\text{adm}}(0.15,0.20)$ and prove the continuous tail is empty for the
   same suffix under low-entry closure constraints.
2. **Actual suffix tail:** active well is outside $J$; use the easier
   tail-specific lower-hull certificate, currently $\tau\le1.10$ on B=25
   tail records.
3. **Fake tail amplitudes:** exclude by a discrete low-address or
   closure-error lemma, not by widening the real interval cover for all
   suffixes.

### Formal Lemma Attempt: Discrete Fake-Tail Exclusion

Fix a row $(n,u)$, cap $B$, suffix stop $N=n-C$, and a forced suffix word
$s=w_B\cdots w_{N-1}$.  Let

```math
\mathcal A_B(s)=
\{A=X_B(w)-q_B(r,w):0<r<2^B,\ w_B\cdots w_{N-1}=s,\ |w|_1=u\}.
```

This is the discrete set of amplitudes produced by valid low-address prefixes
attached to the suffix $s$.  It is the proof-facing replacement for treating
$A$ as a free real parameter.

For a suffix affine family

```math
Y_t(A)=q_{B+t}+A P_t,
```

define the band

```math
I_s(f,M)=
\left\{A:f m_A\le\min_{0\le t<N-B}Y_t(A)\le M m_A\right\}.
```

The fake-tail exclusion target is:

```math
\mathcal A_B(s)\cap I_s(0.20,0.25)=\varnothing
```

whenever the actual dangerous amplitude for the same suffix lies in the narrow
band $I_s(0.15,0.20)$.  More generally, the desired theorem form is:

```math
\mathcal A_B(s)\cap I_s(f_{\text{tail}},M_{\text{tail}})=\varnothing
```

unless the actual full word is in the outside-suffix active-well regime, where
the tail lower-hull certificate is easier.

This is stronger and cleaner than a broad continuum claim:

```math
I_s(0.20,0.25)\subset\bigcup_j C_j(\tau).
```

The continuum claim is false as a useful target for some suffixes because it
asks the lower-hull geometry to certify amplitudes that no low-address prefix
appears to realize.

Closure-coordinate version.  Since

```math
A=X_B-q_B=\frac{E_B}{D},\qquad
K_B=-\frac{2E_B}{2^{2n}},
```

the same lemma can be stated as a rooted closure-error admissibility
condition: the image of $I_s(0.20,0.25)$ in $K_B$ contains no $K_B$ values
arising from low-address roots attached to $s$.  Current data does not show a
simple scalar $c_B=-\log_2|K_B|$ threshold separating fake tails; the
separation is in the discrete allowed set itself.

Updated probe:

```bash
uv run python tools/probe_step4_discrete_tail_admissibility.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --row 233,147 \
  --cap-bits 25 \
  --suffix-stop-deficit 32 \
  --arc-sigma-gate 1.2 \
  --floor-gate 0.15 \
  --actual-suffix-upper 0.20 \
  --tail-lower 0.20 \
  --tail-upper 0.25
```

Results:

| cap | narrow checked | same-suffix tail occupants | tail width $/m_A$ min/median/max | same-suffix group size min/median/max |
|---:|---:|---:|---:|---:|
| `B=25` | `23` | `0` | `3.187/6.373/10.209` | `1/2/2` |
| `B=24` | `11` | `0` | `3.187/4.537/12.747` | `1/2/2` |

Distance from actual amplitude to the fake-tail interval:

| cap | distance $/m_A$ min/median/max |
|---:|---:|
| `B=25` | `0.433/2.939/5.270` |
| `B=24` | `1.469/2.342/6.531` |

Closure precision profiles:

| cap | actual $c_B$ min/median/max | tail endpoint $c_B$ min/median/max |
|---:|---:|---:|
| `B=25` | `207.498/211.733/212.733` | `207.498/211.733/212.733` |
| `B=24` | `210.733/212.223/212.733` | `210.733/212.223/212.733` |

Read:

```text
The fake-tail exclusion is not currently a one-dimensional closure-precision
threshold.  It is a discrete same-suffix admissibility statement: the observed
low-address amplitude set attached to each narrow dangerous suffix is tiny and
does not enter the continuum tail interval at all.
```

Proof work suggested by this formulation:

1. Promote $\mathcal A_B(s)$ to a triangular-address / prefix transducer
   object, not an observed CSV set.
2. Prove that for forced low-discrepancy suffixes in the dangerous gate,
   $\mathcal A_B(s)$ has at most a small bounded number of elements in the
   relevant closure window.
3. Prove these elements lie on the narrow side of the first fake-tail crossing,
   or else they enter the actual-tail regime where the lower-hull certificate
   has large margin.

### Cleaner Coordinate: `X_B`, Not Free `A`

For a fixed suffix word $s=w_B\cdots w_{N-1}$, the ordinary integer itinerary
from $q_B$ has the affine form

```math
q_{B+t}=P_tq_B+H_t.
```

Therefore the lower-hull family previously written as

```math
Y_t(A)=q_{B+t}+AP_t
```

is more intrinsically

```math
Y_t(X_B)=P_tX_B+H_t,
\qquad X_B=q_B+A.
```

So the suffix lower hull is a one-parameter problem in the entrance coordinate
$X_B$, not in a free amplitude $A$.  The discrete admissibility problem is:

```math
\mathcal X_B(s)=
\{X_B(w):0<r<2^B,\ w_B\cdots w_{N-1}=s,\ |w|_1=u\}.
```

The fake-tail exclusion can be stated without the shifted amplitude:

```math
\mathcal X_B(s)\cap
\left\{X:f m_A\le\min_t(P_tX+H_t)\le M m_A\right\}
=\varnothing
```

for the tail band $(f,M)=(0.20,0.25)$ when the actual dangerous point attached
to $s$ lies in the narrow band $(0.15,0.20)$.

This is equivalent to the amplitude statement for a fixed observed $q_B$, but
it is conceptually cleaner because:

- the lower-hull geometry depends only on the suffix data $(P_t,H_t)$ and
  $X_B$;
- the triangular congruence selects the allowed entrance pairs
  $(q_B,X_B)$;
- fake tails are precisely lower-hull $X_B$ intervals with no allowed
  low-address entrance coordinate.

The updated discrete-tail probe now checks both coordinates.  For row
`(233,147)`:

| cap | narrow checked | tail occupants in $A$ | tail occupants in $X_B$ | $X_B$ below/inside/above tail |
|---:|---:|---:|---:|---:|
| `B=25` | `23` | `0` | `0` | `23/0/0` |
| `B=24` | `11` | `0` | `0` | `11/0/0` |

This supports the proof target:

```text
Do not prove broad real-interval tail coverage.
Prove that the triangular low-address entrance set X_B(s) avoids fake-tail
lower-hull intervals.
```

The observed exclusion has an order form: all narrow actual entrance
coordinates lie below the first fake-tail interval.  Thus the most concrete
lemma to try next is:

```math
X_B(w)<\inf I_s(f_{\text{tail}},M_{\text{tail}})
```

for every low-address completion whose actual suffix minimum is in the narrow
band.  If this fails, the completion has crossed into the actual-tail regime,
where the lower-hull certificate has larger margin.

The lower tail endpoint is explicit.  For suffix data $(P_t,H_t)$,

```math
\min_t(P_tX+H_t)\ge f_{\text{tail}}m_A
```

is equivalent to

```math
X\ge
X_{\text{tail}}^-(s;f_{\text{tail}})
:=
\max_t\frac{f_{\text{tail}}m_A-H_t}{P_t}.
```

Thus the order lemma is the concrete inequality

```math
X_B(w)<X_{\text{tail}}^-(s;0.20)
```

for narrow-band completions.  The current normalized margins

```math
\frac{X_{\text{tail}}^-(s;0.20)-X_B(w)}{m_A}
```

are:

| cap | min/median/max |
|---:|---:|
| `B=25` | `0.433/2.939/5.270` |
| `B=24` | `1.469/2.342/6.531` |

This is now a clean finite-completion inequality rather than a lower-hull
coverage question.  The first-principles route is:

1. suffix itinerary fixes $q_B=r_2(s)$;
2. finite complement choices determine $X_B$;
3. narrow-band completions satisfy $X_B<X_{\text{tail}}^-(s;0.20)$;
4. completions with $X_B\ge X_{\text{tail}}^-(s;0.20)$ are actual-tail cases
   and use the easier tail certificate.

### Order Lemma Collapse

The previous order target is not an independent proof obligation.  Since every
suffix multiplier $P_t$ is positive,

```math
\min_t(P_tX+H_t)<f_{\text{tail}}m_A
```

is equivalent to

```math
\exists t:\ P_tX+H_t<f_{\text{tail}}m_A,
```

which is equivalent to

```math
X<
\max_t\frac{f_{\text{tail}}m_A-H_t}{P_t}
=X_{\text{tail}}^-(s;f_{\text{tail}}).
```

Thus

```math
X_B(w)<X_{\text{tail}}^-(s;0.20)
```

is exactly the statement that the actual suffix minimum is below `0.20 m_A`.
It is not a new exclusion lemma.  The fake-tail issue was caused by trying to
cover a broad continuum interval for every suffix.  Once the proof splits by
the actual suffix minimum, there are only two cases:

```text
Narrow case: min_J X < 0.20 m_A.
  Use the narrow interval certificate I_s(0.15,0.20).

Tail case: min_J X >= 0.20 m_A.
  This is an actual-tail case, not a fake tail.  Use the tail-specific
  lower-hull certificate, which currently has better margin on the observed
  tail records.
```

So the remaining Step 4 requirement is not to exclude hypothetical tails.
It is to prove a **piecewise lower-hull certificate**:

```math
X\in I_s(0.15,0.20)
\quad\Longrightarrow\quad
\tau_R(X)\le\tau_{\text{narrow}},
```

and

```math
X\in I_s(0.20,0.25)
\quad\Longrightarrow\quad
\tau_R(X)\le\tau_{\text{tail}},
```

but only for suffixes actually arising in the corresponding case, or for a
theorem-level suffix class narrow enough to make these interval certificates
true.  This reframes the proof debt as a piecewise certificate problem rather
than an exclusion problem.

### Piecewise Split Calibration

Testing the piecewise certificate directly on row `(233,147)`, cap `B=25`,
low sigma and floor $\ge0.15`, shows that the split value should be calibrated,
not fixed a priori at `0.20`.

For a split $s_*$, records with actual suffix minimum below $s_*m_A$ use
$I_s(0.15,s_*)$, and records above use $I_s(s_*,0.25)`.  The certified margin
is

```math
1.9-\tau-(M-f).
```

Sweep:

| split $s_*$ | worst margin | worst records |
|---:|---:|---|
| `0.18` | `0.18` | `27988635` in tail band, then `18098815` in narrow band |
| `0.19` | `0.19` | `27988635` in tail band, `18098815` in narrow band |
| `0.20` | `0.10` | `18098815` in narrow band |
| `0.21` | `-0.01` | `18098815` in narrow band |
| `0.22` | `-0.07` | `18098815` in narrow band |

Read:

```text
The correct split is near 0.19 for the current row/cap.  Raising the split
widens the hard narrow band and quickly loses margin.  Lowering it moves the
top-floor record 27988635 into the tail band, where it is still certifiable.
```

Current calibrated target:

```math
I_{\text{narrow}}=I_s(0.15,0.19),
\qquad
I_{\text{tail}}=I_s(0.19,0.25).
```

With this split, the two tight witnesses are:

| start | actual suffix min | band | cover $\tau$ | margin |
|---:|---:|---|---:|---:|
| `27988635` | `0.191` | tail `0.19..0.25` | `1.65` | `0.19` |
| `18098815` | `0.174` | narrow `0.15..0.19` | `1.65` | `0.21` |

This is a better theorem target than the earlier `0.20` split: it preserves a
fixed positive margin in both cases on the current row while keeping the proof
statement simple.

### Cleaner Route: Shifted AB-Ridge Margin

A later review suggested replacing the calibrated split and the separate
choices of ridge height $a$ and tolerance $\tau$ with one intrinsic margin.
For suffix data

```math
Y_t(X)=P_tX+H_t,
```

define

```math
\mu_s(X;f)
=
f+
\max_{j\in J}
\left(
\frac{h_A(j)}{m_A}
-
\frac{Y_j(X)}{m_A}
\right).
```

If the global floor satisfies $m(w)\ge f m_A$, then

```math
\frac{h_w(j)}{m_A}
=\frac{Y_j(X)-m(w)}{m_A}
\le
\frac{Y_j(X)}{m_A}-f,
```

so

```math
G_A^-(w)
\ge
\mu_s(X_B;f).
```

This absorbs the older sufficient condition

```math
\Delta_J/m_A+\tau_R<a-C_{\text{AB}}/n
```

without choosing $a$, $\tau$, or a split $s_*$.  The active witness is simply
the shifted lower-hull vertex of

```math
\frac{Y_j(X)}{m_A}-\frac{h_A(j)}{m_A}.
```

New probe:

```bash
uv run python tools/probe_step4_shifted_margin.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --row 233,147 \
  --cap-bits 25 \
  --suffix-stop-deficit 32 \
  --floor-gate 0.15 \
  --band-upper 0.25
```

The probe computes both the actual margin $\mu_s(X_B;0.15)$ and the minimum
of $\mu_s(X;0.15)$ over the full band $I_s(0.15,0.25)$.

Results:

| cap | actual $\mu$ min/median/max | full-band min $\mu$ min/median/max |
|---:|---:|---:|
| `B=25` | `1.128/1.681/1.879` | `1.011/1.544/1.803` |
| `B=24` | `1.556/1.688/1.842` | `1.340/1.512/1.744` |

Worst B=25 full-band rows:

| start | suffix min | actual $\mu$ | full-band min $\mu$ | witness |
|---:|---:|---:|---:|---:|
| `30130660` | `0.236` | `1.128` | `1.011` | `134` |
| `30130661` | `0.234` | `1.135` | `1.011` | `134` |
| `30130662` | `0.232` | `1.142` | `1.011` | `134` |
| `27988635` | `0.191` | `1.311` | `1.179` | `45` |

Read:

```text
The shifted-margin formulation removes the apparent need for the calibrated
0.19 split on current data.  Over the whole I_s(0.15,0.25) band, the direct
centered AB defect lower bound remains >1.0, far above C_AB/n.
```

Therefore the cleaner Step 4 theorem target is:

```math
X_B\in I_s(0.15,0.25)
\quad\Longrightarrow\quad
\mu_s(X_B;0.15)>C_{\text{AB}}/n.
```

The previous two-band split remains useful as a diagnostic for the older
$a-\tau-(M-f)$ proof path, but it is likely not the final proof object.

Stress checks:

| gate/band | records | full-band min $\mu$ min/median/max | worst start |
|---|---:|---:|---:|
| `B=25`, $f=0.15$, $M=0.30$ | `29` | `0.944/1.450/1.753` | `30130660` |
| `B=25`, $f=0.15$, $M=0.35$ | `29` | `0.876/1.357/1.703` | `30130660` |
| `B=25`, $f=0.15$, $M=0.40$ | `29` | `0.809/1.272/1.653` | `30130660` |
| `B=25`, $f=0.15$, $M=0.50$ | `29` | `0.617/1.076/1.553` | `27988635` |
| `B=25`, $f=0.13$, $M=0.25$ | `35` | `0.928/1.492/1.783` | `12214319` |
| `B=24`, $f=0.13$, $M=0.25$ | `13` | `0.928/1.492/1.724` | `12214319` |

The margin survives much wider bands than the calibrated split route did.
This points to a final Step 4 proof organized around a convex shifted-hull
lower bound.

Proof skeleton:

1. For each forced suffix $s$, define shifted lines

   ```math
   L_j(X;f)
   =
   f+\frac{h_A(j)}{m_A}-\frac{P_jX+H_j}{m_A}.
   ```

2. Define the convex margin envelope

   ```math
   \mu_s(X;f)=\max_{j\in J}L_j(X;f).
   ```

3. If $m(w)\ge f m_A$, then

   ```math
   G_A^-(w)
   \ge
   \mu_s(X_B;f).
   ```

4. Therefore Step 4 reduces to proving a suffix-class lower bound

   ```math
   \inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta
   ```

   for some fixed $\eta>0$ on the dangerous forced-suffix class.

5. Since $\mu_s$ is the maximum of affine functions, the infimum over a finite
   interval occurs at an endpoint or a crossing of two shifted lines.  This is
   exactly what `tools/probe_step4_shifted_margin.py` certifies.

This is substantially cleaner than the older ridge/tau formulation:

```text
old: choose a ridge height a, cover bands by C_j(tau), optimize split width;
new: prove one shifted convex-envelope lower bound mu_s >= eta.
```

### Current Step 4 Formulation

The proof-facing statement should now be organized as follows.

**Data.**  Fix a row $(n,u)$, a cap $B$, and a suffix
$J=[B,N)$ with $N=n-C$.  On a zero-address suffix, write

```math
X_{B+t}=Y_t(X_B)=P_tX_B+H_t,
\qquad 0\le t<N-B.
```

Let $m_A$ be the AB floor and $h_A(j)=X_A(j)-m_A$.

**Admissible band.**  For floor gate $f$ and suffix upper gate $M$, define

```math
I_s(f,M)
=
\left\{
X:f m_A\le\min_{j\in J}Y_j(X)\le M m_A
\right\}.
```

**Shifted margin.**  Define

```math
\mu_s(X;f)
=
\max_{j\in J}
\left[
f+\frac{h_A(j)}{m_A}
-
\frac{Y_j(X)}{m_A}
\right].
```

Equivalently, $\mu_s(X;f)$ is the negative lower hull of the shifted lines

```math
\frac{Y_j(X)}{m_A}-\frac{h_A(j)}{m_A}-f.
```

**Step 4 shifted-hull lemma.**  There are fixed constants $f,M,\eta>0$ such
that every dangerous forced suffix satisfies

```math
\inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta.
```

The current row evidence supports, conservatively,

```math
f=0.15,\qquad M=0.25,\qquad \eta\approx1.
```

and remains positive even for wider or lower-floor stress bands.

**Closure to AB defect.**  If a cycle-surviving word has global floor
$m(w)\ge f m_A$ and entrance coordinate $X_B\in I_s(f,M)$, then for any
$j\in J$,

```math
\frac{h_w(j)}{m_A}
=
\frac{Y_j(X_B)-m(w)}{m_A}
\le
\frac{Y_j(X_B)}{m_A}-f.
```

Taking the best shifted witness gives

```math
G_A^-(w)\ge\mu_s(X_B;f)\ge\eta.
```

For large rows, $\eta\gg C_{\text{AB}}/n$, contradicting the AB-centered
stability required by the surviving cycle candidate.

**Why this is cleaner.**  The previous quantities

```math
a-\tau_R-(M-f)
```

are a sufficient lower bound extracted by first choosing a ridge threshold
$a$.  The shifted margin optimizes over all suffix coordinates at once, so
ridge height and word height trade off automatically.  This is why it removes
the calibrated split.

Witness structure is also stable.  On B=25 with $f=0.15,M=0.25$, the interval
minimizers are mostly certified by the same few suffix coordinates:

```text
197:8, 132:7, 134:3, 194:2, 151:2, 178:2
```

For the wide stress band $M=0.50$, the same witness count profile appears.
This suggests the shifted margin is not a fragile numerical artifact; it is
coming from a small set of AB ridge / shifted-hull coordinates.

### Reduction: The Suffix Fixes `q_B`

The discrete entrance set is smaller than it first appears.  Let
$s=w_B\cdots w_{N-1}$ have length $L=N-B$.  The exact itinerary condition on
the zero-address suffix is

```math
q_B\equiv r_2(s)\pmod{2^L},
```

where $r_2(s)$ is the ordinary parity-cylinder residue of the finite suffix
word.  If the low-entry prefix gives $0<q_B<2^L$, then this congruence fixes
$q_B$ exactly:

```math
q_B=r_2(s).
```

A crude sufficient condition is $L>2B$.  Indeed, for $0<r<2^B$, each
accelerated step sends $x$ to at most $2x$ for $x\ge1$, so after $B$ steps

```math
q_B<2^{2B}.
```

Thus $L>2B$ implies $q_B<2^L$.  In the current probes:

| cap | suffix length $L$ | max observed $q_B$ bits | same-suffix groups with multiple $q_B$ |
|---:|---:|---:|---:|
| `B=25` | `176` | `35` | `0` |
| `B=24` | `177` | `31` | `0` |

So for Step 4 asymptotics with fixed or slowly growing $B,C$ and
$L=n-C-B$, the suffix itinerary should be treated as fixing the integer
entrance quotient $q_B$.  The remaining freedom in $\mathcal X_B(s)$ comes
only from completing the finite complement of the suffix:

```text
prefix [0,B) plus back tail [N,n).
```

For fixed $B,C$, this is a bounded finite completion problem, not a continuum
amplitude problem.  The proof target sharpens to:

```math
\{X_B(w):w\text{ is a valid low-entry completion of }s\}
\cap
\left\{X:f_{\text{tail}}m_A\le\min_t(P_tX+H_t)\le M_{\text{tail}}m_A\right\}
=\varnothing,
```

unless that completion is in the actual-tail regime, where the lower-hull
certificate already has large margin.

This is the current cleanest bridge from data to mathematics:

```text
suffix congruence fixes q_B;
finite complement choices produce a tiny discrete set of X_B values;
the fake lower-hull tail interval contains none of those values.
```
