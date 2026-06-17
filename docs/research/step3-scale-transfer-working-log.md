# Step 3 Scale-Transfer Working Log

Date opened: 2026-06-17

Status: append-style working log for the scale-transfer phase of the Step 3
integer-itinerary / AB-mismatch bridge.  This is the fresh slate after the
closure-cocycle and shadow-phase probe log reached the affine suffix
decomposition.

Earlier log:

- `step3-closure-cocycle-probe-log.md`

The theorem-facing companion is:

- `step3-integer-itinerary-ab-mismatch-spike.md`

## Scope

This log tracks proof attempts, focused probes, failed formulations, and
sequential findings around the current spike:

```text
forced low-discrepancy dangerous cell
  -> scale transfer
  -> active wells localize near shadow minima
  -> shadow phase contradicts centered AB stability.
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
Thus the current proof burden is to make $\varepsilon_H$ small in the actual
dangerous cell.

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
- suffix shadow variables $P_t,H_t,X_B,R_H$.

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

**Lemma C: scale transfer.**

Target statement:

```math
F_A(w)\ge f,\qquad G_A^-(w)\le c/n
\quad\Longrightarrow\quad
X_B \gg R_H+\operatorname{edge}_n.
```

This is open.  It is the next main work item.

**Lemma D: shadow basin localization.**

If Lemma C makes $\varepsilon_H$ small, then active wells localize near the
shadow-minimum basin.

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
scale-transfer fields:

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
