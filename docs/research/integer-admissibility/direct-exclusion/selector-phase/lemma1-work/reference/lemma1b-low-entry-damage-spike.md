# Lemma 1B Low-Entry Damage Spike

Date: 2026-06-18

Purpose: focused spike for the L1B complement branch

```text
long zero-address suffix / forced low-entry integer itinerary
  -> low floor or large centered AB defect.
```

This is the current best route for replacing the monolithic L1B import by a
branch theorem.  Parent note: `lemma1b-cycle-to-centered-cell-spike.md`.

## Target Statement

Fix a positive-denominator AB-strip row $(n,u)$ and a cap $B$ with suffix
stop $N=n-C$.  Let

```math
J=[B,N).
```

Let $w$ be a rooted word whose triangular address bits vanish on the suffix:

```math
\ell_t=0\qquad(B\le t<N).
```

Equivalently, the derived quotient follows the ordinary integer itinerary on
$J$:

```math
q_{t+1}=C_{w_t}(q_t)\qquad(t\in J).
```

The target theorem is:

```math
\ell_t=0\ (B\le t<N)
\Longrightarrow
m(w)<f m_A\quad\text{or}\quad G_A^-(w)>\frac{C}{n},
```

for fixed $f>0$ and $C>0$, after the finite front.

Contrapositive form:

```math
m(w)\ge f m_A,\qquad G_A^-(w)\le C/n
\Longrightarrow
\exists h\in[B,N):\ell_h=1.
```

This is an AB-like entry barrier in the true low-entry coordinate.

Review consensus: prove this first with a strict fixed centered gate, e.g.
$C=10$, and only later optimize constants.  Current finite data has small-row
near-misses if one allows $C$ near `100`, but no counterexamples at $C=10$.

## Exact Inputs

### Zero-Address Equivalence

The triangular recurrence gives

```math
R<2^B
\Longleftrightarrow
\ell_t=0\ \text{for all }t\ge B.
```

On the zero-address suffix, the quotient follows the same branch maps as the
real fixed-coordinate profile:

```math
q_{t+1}=C_{w_t}(q_t).
```

### Suffix Shadow Identity

For $t\in J$, write

```math
X_{B+t}=q_{B+t}+P_tA,
\qquad
A=X_B-q_B,
```

where

```math
P_t=\frac{3^{S_t}}{2^t}>0.
```

Thus a forced low-entry suffix is a one-parameter lower-hull problem in the
amplitude $A$.

### Centered Lower Fence

If the word is in the putative stable branch,

```math
m(w)\ge f m_A,\qquad G_A^-(w)\le\varepsilon,
```

then for every coordinate

```math
X_t(w)\ge f m_A+h_A(t)-\varepsilon m_A.
```

Low-entry damage is therefore proved by contradiction: assume this lower fence
and derive an impossible shadow/lower-hull condition, or produce a coordinate
where the fence fails.

## Blackboard Split

Assume for contradiction that the zero-address suffix holds and the word is in
the high-floor centered-small branch:

```math
m(w)\ge f m_A,\qquad G_A^-(w)\le C/n.
```

There are two natural cases.

### Case A: Suffix Contact Or Upper Gate

If the suffix supplies an upper band

```math
f m_A\le\min_{t\in J}X_t(w)\le M m_A,
```

then the Step 4 shifted-margin machinery applies.  Define

```math
\mu_s(A;f)
=
\max_{t\in J}\left(f+\frac{h_A(t)}{m_A}-\frac{q_t+P_tA}{m_A}\right).
```

If

```math
\mu_s(A;f)\ge\eta,
```

then the exact witness-damage lemma gives

```math
G_A^-(w)\ge\eta.
```

For any fixed $\eta>C/n$, this contradicts the centered-small branch at large
rows.

The current Step 4/L5B work has sharpened this case:

- high upper endpoint gives fixed centered defect immediately;
- low endpoint has a final-scale local no-shield proof candidate;
- exact lower-hull / shifted-margin probes show large fixed margins on the
  checked dangerous suffixes.

Concrete shifted-margin stress checks:

```bash
uv run python tools/probe_step4_shifted_margin.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --row 233,147 --cap-bits 25 --suffix-stop-deficit 32 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 --top-k 8

uv run python tools/probe_step4_shifted_margin.py \
  working_data/integer_itinerary_shadow_phase_row317_200_B46_C48_from_supply_green_seed2026061518.csv \
  --row 317,200 --cap-bits 46 --suffix-stop-deficit 48 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 --top-k 8
```

Results:

| panel | records | actual $\mu$ min/median/max | interval $\mu$ min/median/max |
|---|---:|---:|---:|
| `(233,147)`, `B=25` | `29` | `1.128/1.681/1.879` | `1.096/1.544/1.803` |
| `(317,200)`, `B=46` | `78` | `1.291/1.660/1.861` | `1.051/1.545/1.788` |

These margins are fixed-size, far above a $C/n$ threshold.  They support the
suffix upper-gate branch strongly.

### Blackboard Result: Local Shifted-Margin Lemma

The suffix upper-gate branch appears to close at the final fixed-defect scale
by a local endpoint argument.

Work in units of $m_A$.  For a suffix amplitude $x$, write

```math
y_j(x)=\frac{Y_j(x)}{m_A}=z_j+P_jx,
\qquad
r_j=\frac{h_A(j)}{m_A}.
```

Let

```math
\mu_s(x;f)=\max_{j\in J}\{f+r_j-y_j(x)\},
```

and let

```math
I_s(f,M)=\{x:f\le\min_{j\in J}y_j(x)\le M\}.
```

Assume:

- $I_s(f,M)$ is nonempty;
- $|J|\ge2$;
- $0<f<M<1$;
- $\delta>0$ and

  ```math
  K=\delta+M-f<\frac{1-M}{2}.
  ```

Then

```math
\inf_{x\in I_s(f,M)}\mu_s(x;f)\ge\delta.
```

Proof sketch.  Define the upper-contact pullbacks

```math
t_i=\frac{M-z_i}{P_i},
\qquad
\Omega_M=\max_i t_i.
```

Since $\mu_s$ is decreasing in $x$, its infimum over the band occurs at
$x=\Omega_M$.  Put

```math
e_j=y_j(\Omega_M)-M\ge0,
\qquad
g_j=r_j-e_j.
```

Choose an upper-contact endpoint $i$ with $e_i=0$.  If $r_i\ge K$, then
$g_i\ge K$, so

```math
\mu_s(\Omega_M;f)
=
f-M+\max_jg_j
\ge
f-M+K
=\delta.
```

It remains to rule out residual shielding when $r_i<K$.  If $i+1\in J$, then
$w_i=1$, because $w_i=0$ would give

```math
e_{i+1}=\frac{e_i-M}{2}<0.
```

Also the AB bit at $i$ must be `1`: if it were `0`, then

```math
r_{i+1}=\frac{r_i-1}{2}\ge0
```

would force $r_i\ge1$, contradicting $K<(1-M)/2<1$.  Hence both the word and
AB bits are `1`, and

```math
g_{i+1}
=
\frac32r_i+\frac{1-M}{2}
\ge
\frac{1-M}{2}
>
K.
```

If $i$ is the final suffix coordinate, use the predecessor.  Since $e_i=0$ and
all $e_j\ge0$, the previous word bit must be `0`, so $e_{i-1}=M$.  If the
previous AB bit is `1`, then $r_i\ge1/2+1/(2m_A)>K$, contradiction.  If the
previous AB bit is `0`, then $r_{i-1}=2r_i+1\ge1$, hence

```math
g_{i-1}=r_{i-1}-M\ge1-M>K.
```

Thus every residual endpoint has a neighboring witness with $g_j>K$, and the
shifted margin is at least $\delta$.

For the working constants $f=0.15$ and $M=0.25$, the condition is

```math
\delta<0.275.
```

So any small fixed $c_0<0.275$ is available for the large-row contradiction.
This does not prove the strong empirical $\eta\approx1$ statement; it proves
the final theorem-scale shifted-margin bound.

### Case B: High-Suffix Escape

If the suffix stays above the upper band, the damage witness may move outside
$J$.  In global shadow coordinates

```math
X_t=q_t+A_tE,
```

the centered lower fence forces

```math
E\ge
\Theta_{\mathrm{all}}(f,\varepsilon)
:=
\max_t
\frac{(f+h_A(t)/m_A-\varepsilon)m_A-q_t}{A_t}.
```

For an exact lift-zero cycle branch, $E=0$.  Thus the high-suffix escape is
excluded if

```math
\Theta_{\mathrm{all}}(f,C/n)>0.
```

This is the L5-main global pullback positivity debt.  The low-entry damage
spike therefore connects directly to L5: suffix-local safety is insufficient;
the whole rooted shadow must be compared against the whole AB lower fence.

## What The Data Says

### Forced Shadow-Phase Rescore

Existing forced low-entry shadow CSVs were rescored directly in L1B terms.

| panel | records | floor q50/top | $nG_A^-$ min/q50/top | records with floor $\ge0.15$ and $nG_A^-\le10$ |
|---|---:|---:|---:|---:|
| `(233,147)`, `B=24`, `C32` | `62` | `0.088/0.186` | `295.986/409.728/458.607` | `0` |
| `(233,147)`, `B=25`, `C32` | `189` | `0.094/0.191` | `295.986/405.571/459.388` | `0` |
| `(317,200)`, `B=46`, `C48` | `173` | `0.158/0.210` | `431.177/553.567/617.694` | `0` |

Among records with floor at least `0.15`, the smallest centered defect was:

| panel | count | min $nG_A^-$ |
|---|---:|---:|
| `(233,147)`, `B=24` | `14` | `368.187` |
| `(233,147)`, `B=25` | `36` | `363.026` |
| `(317,200)`, `B=46` | `103` | `431.177` |

Read: current forced low-entry records are not merely outside the theorem-scale
centered cell.  They are far outside it.

### Larger Exact Low-Entry Rescore

The high-suffix escape CSV
`working_data/high_suffix_escape_low_entry_rows89_145_233_C24_low_entry_spike_20260618.csv`
contains `15148` exact low-entry records across rows `(89,56)`, `(145,91)`,
and `(233,147)`.

| row | records | floor top | min $nG_A^-$ among floor $\ge0.15$ | floor $\ge0.15$ and $nG_A^-\le10$ |
|---:|---:|---:|---:|---:|
| `(89,56)` | `14895` | `0.563` | `86.183` | `0` |
| `(145,91)` | `191` | `0.312` | `193.012` | `0` |
| `(233,147)` | `62` | `0.186` | `368.187` | `0` |

High-suffix candidates also fail globally.  For records with
suffix minimum above $m_A$:

| row | count | best $nG_A^-$ | global pullback slack max |
|---:|---:|---:|---:|
| `(89,56)` | `2208` | `97.816` | `-0.553` |
| `(145,91)` | `19` | `206.455` | `-1.235` |
| `(233,147)` | `0` | `-` | `-` |

Read: suffix-local escape does not create a centered-cell survivor in the
checked data.  The damage witness moves outside the suffix, and the global
pullback slack stays negative by fixed margins.

### Standard Analyzer Cap Sweep

The standard shadow analyzer was also run on row `(233,147)` caps `B=24,25`:

```bash
uv run python tools/analyze_shadow_phase_separation.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_step4_delta_ridge.csv \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --parity-sigma-gate 1.2 \
  --floor-gates 0.15 0.17 0.19 \
  --centered-green-c-gates 4 10 100 350 400 \
  --min-shadow-separation 0.15 \
  --max-active-shadow 0.30
```

Key read:

- low sigma + floor $\ge0.15$ has `40` records, with
  $nG_A^-$ min/q50/top `363.026/398.551/443.350`;
- low sigma + floor $\ge0.15$ and $nG_A^-\le4,10,100,350$ has `0` records;
- first intersection appears only around $nG_A^-\le400`.

This is the strongest current falsification screen for the theorem-scale
centered gate.

## Current Proof Shape

The theorem should be proved as a contradiction from the stable branch:

```text
zero-address suffix
  + m(w)>=f m_A
  + G_A^-(w)<=C/n
  -> impossible.
```

The clean proof split is:

1. **Suffix upper-gate case.**  Use shifted-margin / endpoint split to produce
   fixed centered damage.  The local endpoint lemma above appears to close
   this at final fixed-defect scale.
2. **High-suffix escape case.**  Use global pullback positivity
   $\Theta_{\mathrm{all}}(f,C/n)>0$ to contradict lift-zero exactness.
3. **Fake continuum amplitudes.**  If a continuum suffix band contains fake
   safe amplitudes, use discrete low-address amplitude constraints
   $q_B=r_2(s)$ and closure coordinates to exclude them.

## Open Debts

1. **State the exact suffix class.**  The theorem must specify the cap regime,
   suffix stop $N=n-C$, row density strip, and allowed finite-front exceptions.
   If the proof uses the exact suffix quotient $q_B=r_2(s)$, include
   $|J|>2B$ or an equivalent range hypothesis.
2. **Finish L5-main or isolate it as the high-suffix case.**  The
   low-entry damage theorem depends on whole-profile pullback positivity when
   suffix damage escapes $J$.
3. **Promote the local endpoint lemma to final proof prose.**  The blackboard
   argument discharges the suffix upper-gate residual at final fixed-defect
   scale; remaining work is indexing, endpoint conventions, and constants.
4. **Discrete amplitude exclusion.**  Continuum suffix intervals may be too
   broad.  The theorem-facing object is the actual low-address amplitude set,
   not an arbitrary real interval.
5. **Separate scalar proxies from theorem coordinates.**  Scalar Green, H2
   labels, Hamming distance, and active-well distance are diagnostics unless
   independently converted to centered $G_A^-$.
6. **Choose constants.**  Current working values are $f=0.15$ and theorem-scale
   centered gates like $C=10$, but the proof should aim for any fixed constants
   that survive the asymptotic argument.

## Next Probe

The next useful probe is not another broad low-entry search.  It is a
gate-level summary over existing and newly generated forced suffix records:

```text
for each row/cap:
  max floor under nG_A^- <= C,
  min nG_A^- under floor >= f,
  suffix upper-gate branch versus high-suffix branch,
  global pullback slack in the high-suffix branch.
```

If a record ever appears with floor $\ge f$ and $nG_A^-\le C$, it becomes the
primary falsifier for the low-entry damage theorem and should be inspected by
the lower-hull and global-pullback tools.
