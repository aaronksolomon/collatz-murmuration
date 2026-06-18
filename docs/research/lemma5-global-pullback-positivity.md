# Lemma 5 Global Pullback Positivity

Date: 2026-06-18

Purpose: focused recovery note for the L5-main proof debt in
`integer-admissibility-proof-outline-v2.md`.  This file records the current
state of the global pullback problem after the low-entry and Step 4/L5B work,
so the L5 thread can be resumed quickly after other lemma passes.

This is not the L5B upper-contact endpoint split.  L5B is now tracked in
`step4-lemma5b-endpoint-separation-spike.md`.

## Target

Work in a positive-denominator row $(n,u)$ with

```math
D=2^n-3^u>0,\qquad
\delta=\frac{D}{2^n}.
```

Let $w$ be a putative large integer cycle candidate lying in the centered AB
cell

```math
m(w)\ge f m_A,\qquad
G_A^-(w)\le \varepsilon,
```

where theorem-facing $\varepsilon=C_{\mathrm{AB}}/n$ and $f>0$ is fixed.

The L4 global shadow identity gives

```math
X_t=q_t+A_tE,
```

where $q_t$ is the least-residue integer shadow, $A_t>0$ is the homogeneous
branch product, and

```math
E=\frac{\Delta}{\delta}.
```

In the lift-zero exact-cycle branch supplied by L2B, the cycle-lift corollary
gives $E=0$.  The L1 centered lower fence gives, for every $t$,

```math
q_t+A_tE
\ge
f m_A+h_A(t)-\varepsilon m_A.
```

Thus

```math
E\ge
\Theta_{\mathrm{all}}(f,\varepsilon)
:=
\max_{0\le t<n}
\frac{
  (f+h_A(t)/m_A-\varepsilon)m_A-q_t
}{A_t}.
```

The exact-cycle contradiction is therefore:

```math
E=0
\quad\text{and}\quad
\Theta_{\mathrm{all}}(f,C_{\mathrm{AB}}/n)>0.
```

L5-main is the asymptotic proof of this positivity for the low-entry,
lift-zero branch.

## Exact Inputs Already Available

- **L1A lower fence.**  Membership in the centered cell gives
  $X_t\ge f m_A+h_A(t)-\varepsilon m_A$ for every coordinate.
- **L2B low-entry supply.**  AB minimax plus the cap inequality
  $m_A<2^B$ supplies a lift-zero minimum root for sufficiently large rows and
  fixed linear caps.
- **L3 suffix rigidity.**  A long zero-address suffix fixes the entrance
  quotient by $q_B=r_2(s)$, removing fake continuum freedom on the suffix.
- **L4 global shadow.**  The whole profile is $X_t=q_t+A_tE$, and exact
  lift-zero cycles have $E=0$.
- **L6 witness-damage.**  Any coordinate violating the AB lower fence by a
  fixed amount gives fixed centered damage.

These inputs reduce L5 to a pure global comparison between the exact integer
shadow $q_t$ and the AB lower fence.

## Current Evidence

The useful probe is `tools/probe_high_suffix_escape.py`.  It computes suffix
and whole-cycle pullback thresholds and checks the exact shadow identity.

First high-suffix pass:

```bash
uv run python tools/probe_high_suffix_escape.py \
  --low-entry-csv working_data/low_entry_language_row89_56_B22_records.csv \
  --low-entry-csv working_data/low_entry_language_row233_147_B24_records.csv \
  --deficit-cap 24 \
  --analysis-upper-gate 1 \
  --floor-gate 0.15 \
  --centered-scaled-gate 10 \
  --record-csv working_data/high_suffix_escape_low_entry_rows89_233_C24_20260618.csv
```

With $U=1$, $f=0.15$, and $\varepsilon=10/n$:

| filter | count | suffix slack q50/top | global slack q50/top | global slack max |
|---|---:|---:|---:|---:|
| all exact low-entry records | `14957` | `-6.261/8.530` | `-14.473/-0.278` | `-0.278` |
| suffix min $X>m_A$ | `2208` | `0.252/8.530` | `-6.607/-0.553` | `-0.553` |
| suffix min $X>m_A$, suffix slack $\ge0$ | `1774` | `0.363/8.530` | `-6.734/-0.553` | `-0.553` |
| suffix min $X>m_A$, floor $\ge0.15$, suffix slack $\ge0$ | `1169` | `0.297/6.210` | `-6.136/-0.553` | `-0.553` |

Interpretation: lower-row high-suffix candidates can pass a suffix-only
threshold, but they still fail the global pullback threshold by a fixed
margin.  The damage witness moves outside the zero-address suffix.

Rescored low-entry records:

```bash
uv run python tools/probe_high_suffix_escape.py \
  --low-entry-csv working_data/low_entry_language_row89_56_B22_records.csv \
  --low-entry-csv working_data/low_entry_language_row145_91_B20_seed2026061612_records.csv \
  --low-entry-csv working_data/low_entry_language_row233_147_B24_records.csv \
  --deficit-cap 24 \
  --analysis-upper-gate 1 \
  --floor-gate 0.15 \
  --centered-scaled-gate 10 \
  --record-csv working_data/high_suffix_escape_low_entry_rows89_145_233_C24_low_entry_spike_20260618.csv
```

For all three rows, no high-suffix record survives
$\operatorname{floor}\ge0.15$ and $nG_A^-\le10$.  Even the best high-suffix
records have large centered damage:

| row | best $nG_A^-$ among $X_{\min,J}>m_A$ | global slack max |
|---:|---:|---:|
| `(89,56)` | `97.816` | `-0.2783` |
| `(145,91)` | `206.455` | `-0.9285` |
| `(233,147)` | no $X_{\min,J}>m_A$ records | `-2.3590` |

This supports the L5 shape: suffix-local safety is not enough; the whole
rooted shadow appears to be globally pulled below the AB lower fence.

## Proof Routes To Revisit

1. **AB ridge witness route.**  Prove that some coordinate satisfies

   ```math
   q_t < f m_A+h_A(t)-\varepsilon m_A.
   ```

   This directly gives $\Theta_{\mathrm{all}}(f,\varepsilon)>0$ in the
   lift-zero branch.

2. **Shadow-vs-AB phase route.**  Use the exact low-entry shadow and AB phase
   order to show $q_t$ cannot globally track the AB lower fence.  The data
   suggests the obstruction is whole-cycle and often outside the forced suffix.

3. **Suffix escape route.**  If a suffix upper gate is satisfied, L5B/Step 4
   can produce fixed centered damage.  If the suffix stays too high, show the
   global witness must move outside the suffix.

4. **Discrete-amplitude route.**  Use $q_B=r_2(s)$ and low-address prefix
   constraints to rule out fake continuum behavior if the global proof creates
   a narrow exceptional family.

5. **Asymptotic strengthening.**  The final theorem only needs very large rows,
   for example $n>2^{70}$.  Fixed positive margins overwhelm
   $C_{\mathrm{AB}}/n$, so the proof should prioritize fixed-margin
   mechanisms over sharp small-row constants.

## Current Unknown

The core unknown is not the pullback inequality itself; that is exact.  The
unknown is the structural reason that a lift-zero low-entry integer shadow must
make the maximum

```math
\max_t
\frac{
  (f+h_A(t)/m_A-\varepsilon)m_A-q_t
}{A_t}
```

positive in the asymptotic centered-cell regime.

The likely driver is the combined pressure of:

- AB minimax and AB ridge geometry;
- exact integer shadow recurrence;
- long zero-address suffix rigidity;
- global phase/order incompatibility between the integer quotient orbit and
  the AB lower fence.

## Relation To Other Debts

- L1B is currently the larger import debt: it must put actual large survivors
  into the centered cell.
- L5-main assumes that centered-cell import and tries to contradict lift-zero
  exactness.
- L5B is a fallback/exploitation branch once a suffix upper contact is
  available.  It should not be confused with L5-main positivity.

Recommended next active proof order:

1. Formalize or sharpen L1B enough to know exactly what L5 may assume.
2. Return here and prove $\Theta_{\mathrm{all}}(f,C_{\mathrm{AB}}/n)>0$ under
   those assumptions.
3. Keep L5B as a nearly closed subsidiary branch for upper-contact cases.
