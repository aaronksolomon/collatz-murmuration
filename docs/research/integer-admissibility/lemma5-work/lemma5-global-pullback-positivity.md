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

## Branch Theorem Checklist

The theorem-facing L5-main branch should now be checked off in this order:

- [ ] **Branch import.**  L1B places the survivor in the centered branch:
  $m(w)\ge f m_A$ and $G_A^-(w)\le C_{\mathrm{AB}}/n$.
- [ ] **Lift-zero setup.**  L2B/L3/L4 supply a rooted low-entry coordinate,
  long suffix pinning $q_B=r_2(s)$, the global shadow identity, and $E=0$ for
  an exact cycle.
- [ ] **Positivity target.**  Prove
  $\Theta_{\mathrm{all}}(f,C_{\mathrm{AB}}/n)>0$, equivalently find a
  coordinate $t$ with
  $q_t<f m_A+h_A(t)-C_{\mathrm{AB}}m_A/n$.
- [ ] **Route A: one-cone separation.**  For each legal pinned entrance cone,
  prove the transported suffix residue misses the centered active-cell
  interval by a margin larger than the $C_{\mathrm{AB}}/n$ allowance.
- [ ] **Route B: two-contact elimination.**  If a single cone can be made
  artificially feasible, force two hard-band contacts and eliminate the
  entrance variable through the pair invariant $\Xi_{i,j}$; prove the resulting
  phase/numerator condition is incompatible with the legal suffix fiber.
- [ ] **Escapes.**  Route low upper-contact suffixes to L5B and finite-front or
  short-suffix exceptions to their explicit audits, without using them as
  substitutes for the L5-main positivity theorem.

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

### Evidence Caveat: Slack Is Not Theta

The high-suffix CSV field `global_pullback_slack_over_ab_floor` is

```math
\frac{E-\Theta_{\mathrm{all}}}{m_A}.
```

For the exact lift-zero branch, $E=0$, so a negative slack is exactly the
desired condition $\Theta_{\mathrm{all}}>0$.  For the current low-entry
near-return records, however, $E$ is usually negative.  Thus negative slack in
those CSVs is evidence that the nonzero downward-return profile violates the
centered lower fence, but it is not by itself evidence that the lift-zero
threshold is positive.

A cheap postprocess of
`working_data/high_suffix_escape_low_entry_rows89_145_233_C24_low_entry_spike_20260618.csv`
separates these signs:

| filter | count | $\Theta_{\mathrm{all}}>0$ | note |
|---|---:|---:|---|
| all records | `15148` | `29` | many nonperiodic shadows have $\Theta_{\mathrm{all}}\le0$ |
| $X_{\min,J}>m_A$ | `2227` | `1` | every global witness is outside $J$ |
| $X_{\min,J}>m_A$, floor $\ge0.15$ | `1509` | `0` | best centered damage still has $nG_A^-\approx97.8$ |
| floor $\ge0.15$, $nG_A^-\le10$ | `0` | `0` | no theorem-facing centered record in the sample |

This falsifies the over-broad statement "every low-entry integer shadow has
$\Theta_{\mathrm{all}}>0$."  L5-main must use the exact lift-zero/cycle
structure plus the centered-cell import, not low entry alone.

## Blackboard Pivot: Entrance Pullback

The cleanest algebraic restatement pulls the whole L5 witness back to the
low-entry entrance.  Fix the entrance index $B$.  For each cyclic segment from
$t$ forward to $B$, write the exact affine quotient transport as

```math
q_B=P_{tB}q_t+H_{tB},
\qquad
P_{tB}>0.
```

Let

```math
L_t(f,\varepsilon)
=
f m_A+h_A(t)-\varepsilon m_A.
```

Then

```math
q_t<L_t(f,\varepsilon)
\quad\Longleftrightarrow\quad
q_B<P_{tB}L_t(f,\varepsilon)+H_{tB}.
```

Define

```math
\Lambda_{\mathrm{all},B}(f,\varepsilon)
=
\max_t
\{P_{tB}(f m_A+h_A(t)-\varepsilon m_A)+H_{tB}\}.
```

Therefore the lift-zero positivity target is equivalent to

```math
\Theta_{\mathrm{all}}(f,\varepsilon)>0
\quad\Longleftrightarrow\quad
q_B<\Lambda_{\mathrm{all},B}(f,\varepsilon).
```

This is a better proof coordinate than the raw $\Theta_{\mathrm{all}}$
maximum, because low-entry rigidity gives direct information about $q_B$.
For a long zero-address suffix $J=[B,B+L)$ with suffix word $s$,

```math
q_B\equiv r_2(s)\pmod{2^L}.
```

When $L>2B+O(1)$, the prefix-growth bound from $0<R<2^B$ gives $q_B<2^L$,
so

```math
q_B=r_2(s).
```

Equivalently, if $R^{<B}$ is the low triangular-address prefix, then

```math
3^{s_B}R^{<B}+A_B
\equiv
2^B r_2(s)
\pmod{2^{B+L}}.
```

The L5 problem can now be read as a discrete phase problem: prove that the
suffix residue selected by this congruence is below the AB entrance pullback
threshold,

```math
r_2(s)<\Lambda_{\mathrm{all},B}(f,C_{\mathrm{AB}}/n),
```

in the asymptotic centered lift-zero branch.

## Ridge-Basin Conversion

There is also a useful geometric sufficient condition.  Let

```math
q_*=\min_t q_t.
```

In the lift-zero branch $q_t=X_t$, and AB minimax gives $q_*\le U m_A$ with
working value $U=1$.  If for some coordinate $t$,

```math
h_A(t)\ge a m_A,
\qquad
q_t-q_*\le r m_A,
```

and

```math
f+a-\varepsilon>U+r,
```

then

```math
L_t(f,\varepsilon)-q_t
\ge
(f+a-\varepsilon-U-r)m_A
>0,
```

so $\Theta_{\mathrm{all}}(f,\varepsilon)>0$.  Thus L5-main is implied by a
ridge-basin intersection:

```math
\exists t:
\quad
t\in R_a(A)\cap B_r(q),
\qquad
a-r>U-f+\varepsilon.
```

With the working constants $f=0.15$ and $U=1$, this asks for
$a-r>0.85+\varepsilon$.  The high-suffix escape branch has $q_t>U m_A$ on
$J$, so this witness, if supplied by the ridge-basin route, must lie outside
the forced zero-address suffix.  That matches the current high-suffix
diagnostics.

This motivates a sufficient theorem-level sublemma:

**Forced-Phase Ridge-Basin Lemma.**  In large AB rows, under centered-cell
import, long zero-address suffix rigidity, and high-suffix escape, the exact
quotient orbit has a shallow basin point on a high AB ridge outside $J$:

```math
\exists t\notin J:
\qquad
h_A(t)\ge a m_A,
\qquad
q_t-q_*\le r m_A,
\qquad
a-r>U-f.
```

One possible proof split is:

```math
B_r(q)\cap R_a(A)=\emptyset
\quad\Longrightarrow\quad
\text{the quotient basin is AB-phase compatible},
```

but

```math
q_B=r_2(s)
\quad\Longrightarrow\quad
\text{the quotient phase is selected by the 2-adic suffix cylinder},
```

and the suffix-cylinder phase should be incompatible with the AB active-well
phase in the asymptotic centered class.

The conversion depends on the AB-minimax scale input $q_*\le U m_A$.  Existing
low-entry language records are mostly non-lift-zero downward-return records and
therefore do not directly stress that input.  A ridge-basin diagnostic on the
current low-entry CSVs computed

```math
S_{\mathrm{out}}
=
\max_{t\notin J}
\left(
\frac{h_A(t)}{m_A}
-
\frac{q_t-q_*}{m_A}
\right)
```

and compared it with the working threshold $U-f+10/n=0.85+10/n$.  The
normal-form ridge-basin shape appears frequently, but not together with the
required $q_*\le m_A$ scale:

| row | $S_{\mathrm{out}}$ min/q50/q90/top | high-$q$ suffix with $S_{\mathrm{out}}>0.85+10/n$ | records with $q_*\le m_A$ | high-$q$ suffix, $S_{\mathrm{out}}>0.85+10/n$, $q_*\le m_A$ |
|---:|---:|---:|---:|---:|
| `(89,56)` | `-44539.040/0.037/1.409/1.972` | `3022` | `20` | `0` |
| `(145,91)` | `-19552.178/-288.874/1.315/1.995` | `32` | `0` | `0` |
| `(233,147)` | `-2029.865/-34.451/1.484/1.795` | `13` | `0` | `0` |

Interpretation: the shape of the needed outside-suffix witness is visible, but
the current sampled records are mostly at the wrong absolute quotient scale.
The theorem branch is narrower and stronger: exact lift-zero plus AB minimax
would impose $q_*=m(w)\le m_A$ before the ridge-basin conversion is applied.

### Reviewer Refinement: Forbidden Entrance Cell

A fresh review/blackboard round suggests that the ridge-basin lemma is useful
but probably not primitive.  The fixed $U-f$ threshold is a sufficient
condition, not the exact L5 barrier.  The exact moving-threshold version is

```math
\Psi_{\mathrm{out}}(q_B)
:=
\max_{t\notin J}
\left(
\frac{h_A(t)}{m_A}
-
\frac{q_t-q_*}{m_A}
\right)
>
\frac{q_*}{m_A}-f+\varepsilon.
```

Replacing $q_*/m_A$ by $U$ gives the stronger uniform ridge-basin condition
$\Psi_{\mathrm{out}}>U-f+\varepsilon$.  That may be more than the proof needs.

The cleaner residual-branch object is therefore the entrance-coordinate
bad-cell exclusion.  For full L5, the primitive target remains
$q_B<\Lambda_{\mathrm{all},B}$.  The forbidden entrance cell is the high-suffix
residual branch after suffix-local witnesses have been routed to L5B.

**Forbidden Entrance Cell Lemma.**  In large AB rows, no prefix-admissible
forced suffix residue $x=r_2(s)$ satisfying

```math
3^{s_B}R^{<B}+A_B
\equiv
2^B r_2(s)
\pmod{2^{B+L}},
\qquad
0<R^{<B}<2^B,
```

can also satisfy all three bad-cell conditions

```math
\min_{j\in J} z_j(x)>U,
\qquad
z_*(x)\le U,
\qquad
\Psi_{\mathrm{out}}(x)\le z_*(x)-f+\varepsilon,
```

where

```math
z_t(x)=\frac{x-H_{tB}}{P_{tB}m_A},
\qquad
z_*(x)=\min_t z_t(x).
```

Equivalently, in the primitive entrance-pullback form, prove directly that

```math
r_2(s)<\Lambda_{\mathrm{out},B}(f,C_{\mathrm{AB}}/n),
```

where $\Lambda_{\mathrm{out},B}$ is the same entrance pullback maximum
restricted to $t\notin J$.  This avoids proving extra ridge-basin surplus and
keeps the proof in the coordinate where zero-address rigidity is exact.

The likely proof shape is mechanical/tropical:

1. pull every possible outside witness back to the entrance coordinate;
2. describe the bad set $x\ge\Lambda_{\mathrm{out},B}$ as a low-envelope cell
   of the suffix transducer;
3. prove that the exact suffix residue $r_2(s)$ selected by the 2-adic
   cylinder cannot land in that cell while the centered lower fence and
   lift-zero scale both hold.

The blackboard simplification removes $z_*$ and $\Psi_{\mathrm{out}}$
entirely.  Write

```math
a_t=\frac{h_A(t)}{m_A},
\qquad
M_t(c)=H_{tB}+P_{tB}m_Ac.
```

Then

```math
z_t(x)\le c
\quad\Longleftrightarrow\quad
x\le M_t(c).
```

The moving bad-cell condition

```math
\Psi_{\mathrm{out}}(x)\le z_*(x)-f+\varepsilon
```

is equivalent to

```math
z_t(x)\ge a_t+f-\varepsilon
\qquad(t\notin J),
```

or

```math
x\ge\Lambda_{\mathrm{out},B}(f,\varepsilon)
:=
\max_{t\notin J} M_t(a_t+f-\varepsilon).
```

The residual bad cell is therefore just the entrance interval

```math
I_{\mathrm{bad}}
=
\left(S_J(U),S_{\mathrm{out}}(U)\right]
\cap
\left[\Lambda_{\mathrm{out},B}(f,\varepsilon),\infty\right),
```

where

```math
S_J(U)=\max_{j\in J}M_j(U),
\qquad
S_{\mathrm{out}}(U)=\max_{t\notin J}M_t(U).
```

Thus the sharp discrete sublemma is:

```math
r_2(s)\notin I_{\mathrm{bad}}.
```

Equivalently, for every integer $x\in I_{\mathrm{bad}}$, the prefix lift

```math
R_x
\equiv
3^{-s_B}\left(2^B x-A_B\right)
\pmod{2^{B+L}}
```

has no representative satisfying

```math
1\le R_x<2^B.
```

This isolates the actual obstruction: the affine bad interval can exist over
the reals, so exclusion must use the discrete suffix-residue lock and the
low-prefix window.

The prefix-lift window has a single-progression normal form.  Let

```math
C_p(R)=\frac{3^{s_B}R+A_B}{2^B}.
```

Define

```math
R_p\equiv -3^{-s_B}A_B\pmod{2^B},
\qquad
0\le R_p<2^B,
```

and

```math
Q_p=C_p(R_p)\in\mathbb Z.
```

For an integer entrance candidate $x$,

```math
R_x
\equiv
R_p+2^B3^{-s_B}(x-Q_p)
\pmod{2^{B+L}}.
```

Thus

```math
\exists R_x\in[1,2^B)
\quad\Longleftrightarrow\quad
R_p\ne0
\quad\text{and}\quad
x\equiv Q_p\pmod{2^L}.
```

If

```math
\alpha=\max\{\lfloor S_J(U)\rfloor+1,
\lceil\Lambda_{\mathrm{out},B}\rceil\},
\qquad
\beta=\lfloor S_{\mathrm{out}}(U)\rfloor,
```

then the exact discrete target is

```math
[\alpha,\beta]\cap(Q_p+2^L\mathbb Z)=\emptyset.
```

This progression statement is the modular finite-window layer.  In the
theorem-facing long-suffix branch, the low-prefix lift is already a fixed
singleton: $R_p\ne0$ and $Q_p=q_B$.  When also $\beta<2^L$, progression
avoidance reduces to the active-cell exclusion

```math
Q_p\notin[\alpha,\beta].
```

Suffix pinning gives $Q_p\equiv r_2(s)\pmod{2^L}$, with exact equality when
$q_B<2^L$.  Short-suffix statements must not silently replace the progression
by the singleton; in that regime other representatives of $Q_p+2^L\mathbb Z$
can enter the interval.

## Probe Round: Phase Signals

The current phase probes support this formulation without proving it.

Running

```bash
uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_phase_row89_56_B20_C16_minarc12.csv \
  working_data/integer_itinerary_phase_row145_91_B20_C24_minarc16.csv \
  working_data/integer_itinerary_phase_row233_147_B24_C32_minarc24.csv \
  --floor-gate 0.15 \
  --green-gate 1.0 \
  --mass-delay-gate 0.27 \
  --quotient-spread-gate 5.0 \
  --parity-sigma-gate 1.2 \
  --well-distance-gate 0.1
```

found one small-row edge counterexample to several crude implications:
row `(89,56)`, cap `B=20`, start `247387`, with floor `0.505`,
Green `0.986`, well distance `0.101`, mass delay `0.261`, parity arc sigma
`0.661`, and quotient spread `4.869`.  The phase-inclusive implication

```text
low parity fluctuation -> phase/floor/Green damage
```

had no counterexamples in the combined checked data.  The row `(145,91)` and
`(233,147)` forced-integer-itinerary records were already far from the
theorem-facing centered gate.

Running

```bash
uv run python tools/analyze_shadow_phase_separation.py \
  working_data/integer_itinerary_shadow_phase_row145_91_B20_C24.csv \
  working_data/integer_itinerary_shadow_phase_row233_147_B22_C32.csv \
  working_data/integer_itinerary_shadow_phase_row233_147_B22_C32_centered.csv \
  working_data/integer_itinerary_shadow_phase_row233_147_B22_C32_witness.csv \
  --parity-sigma-gate 1.2 \
  --floor-gates 0.15 0.2 0.3 \
  --green-gates 1.0 1.5 2.5 \
  --centered-green-c-gates 1.0 4.0 10.0
```

found no low-sigma records satisfying floor $\ge0.15$ and $nG_A^-\le10$.
Broader high-floor records still had large Green damage; for example, with
floor $\ge0.15$ and Green $\le2.5$, the low-sigma records have shadow-to-AB
phase separation with median about `0.297` and top about `0.497`.

A fresh row `(233,147)` phase-lock rescan was written to
`working_data/l5_phase_lock_row233_147_B24_C32_20260618.csv`:

```bash
uv run python tools/probe_integer_itinerary_phase_lock.py \
  --row 233,147 \
  --cap-bits 24 \
  --suffix-stop-deficit 32 \
  --output working_data/l5_phase_lock_row233_147_B24_C32_20260618.csv \
  --progress-every 4194304
```

It found the same `62` forced-suffix records.  The top-floor record has floor
`0.186`, Green `2.425`, Green well distance `0.433`, nearest mechanical
Hamming distance `69`, and AB-suffix Hamming distance `96`.  Across all
records, the phase distance fraction is `0.294/0.464/0.498/0.498`
(q50/q90/q99/top), and the Green well distance is
`0.414/0.481/0.489/0.489`.  This is consistent with a wrong-phase obstruction:
the exact suffix-cylinder phase is far from the AB active-well phase.

New tool:

- `tools/probe_l5_ridge_basin.py`

This probe records $q_B$, $r_2(s)$, $\Theta_{\mathrm{all}}$, entrance-pullback
gaps, the absolute scale $q_*/m_A$, the interval endpoints
$S_J(U)$, $S_{\mathrm{out}}(U)$, $\Lambda_{\mathrm{out},B}$, exact integer
bad-interval bounds $[\alpha,\beta]$, and exact intersections with the
low-prefix progression $Q_p+2^L\mathbb Z$.  It is designed to prevent
confusing non-lift-zero near-return slack with lift-zero evidence.

Combined C24 run:

```bash
uv run python tools/probe_l5_ridge_basin.py \
  --low-entry-csv working_data/low_entry_language_row89_56_B22_records.csv \
  --low-entry-csv working_data/low_entry_language_row145_91_B20_seed2026061612_records.csv \
  --low-entry-csv working_data/low_entry_language_row233_147_B24_records.csv \
  --deficit-cap 24 \
  --floor-gate 0.15 \
  --centered-scaled-gate 10 \
  --scale-u 1 \
  --record-csv working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv
```

Summary:

| group | count | $q_*/m_A$ min/q50/q90/top | $\Theta_{\mathrm{all}}$ min/q50/q90/top | $q_B=r_2(s)$ | high suffix | scale pass | nonempty $[\alpha,\beta]$ | low-prefix hits | suffix-prefix hits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| all | `15148` | `0.3847/1638.24/10506.99/52001.18` | `-52042.84/-27531.29/-6173.70/176.61` | `15148` | `15128` | `20` | `2364` | `0` | `0` |
| high suffix | `15128` | `1.1294/1638.24/10506.99/52001.18` | `-52042.84/-27557.84/-6249.47/28.523` | `15128` | `15128` | `0` | `2364` | `0` | `0` |
| scale pass | `20` | `0.3847/0.5833/0.5833/0.5833` | `11.630/36.157/164.76/176.61` | `20` | `0` | `20` | `0` | `0` | `0` |
| pinned + high suffix + scale | `0` | - | - | - | - | - | - | - | - |

Row `(233,147)`, cap `B=24`, C32 run:

```bash
uv run python tools/probe_l5_ridge_basin.py \
  --low-entry-csv working_data/low_entry_language_row233_147_B24_records.csv \
  --deficit-cap 32 \
  --floor-gate 0.15 \
  --centered-scaled-gate 10 \
  --scale-u 1 \
  --record-csv working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv
```

All `62` records have $q_B=r_2(s)$ and high suffix, but none satisfy
$q_*\le m_A$.  Their $q_*/m_A$ profile is
`11.570/280.67/710.60/1908.79`, and
$\Theta_{\mathrm{all}}$ remains negative:
`-3420.27/-2544.92/-1204.56/-284.07`.  Six records have nonempty exact bad
integer intervals, with total width `12454379`, but none intersects the
low-prefix progression or the suffix-prefix progression.

Across both exact reruns, every nonempty bad interval has $\beta<2^L$ and
$Q_p=q_B>\beta$.  For the combined C24 records the gap $q_B-\beta$ has
min/median/max `7524/4549281/2662264423`; for row `(233,147)`, C32 it has
`10529243/650832780/2047745814`.  These records are therefore wrong-scale
high-suffix shadows, not theorem-branch counterexamples.  The theorem branch
would need the AB minimax scale to force $q_B\le S_{\mathrm{out}}(U)$ while
preserving the same prefix/suffix progression.  The next proof target is
therefore the active-cell separation

```math
Q_p\notin[\alpha,\beta],
```

or equivalently, high suffix plus global low scale forces
$q_B<\Lambda_{\mathrm{out},B}$.

The active triples also look boundary-local.  In the row `(233,147)`, C32 bad
intervals, the suffix contact $S_J(U)$ occurs at indices
`25`, `26`, `198`, `199`, or `200`, while the outside contacts
$S_{\mathrm{out}}(U)$ and $\Lambda_{\mathrm{out},B}$ occur just after the
suffix exit, for example `206`, `208`, `211`, `222`, `230` and
`205`, `213`, `216`, `224`, `232`.  In the combined C24 bad intervals, the
largest repeated triples are also suffix-boundary triples such as
`(64,65,66)`, `(23,86,88)`, `(63,65,66)`, and `(64,67,72)`.
This suggests that the next blackboard proof should start with the local
transition across the forced suffix boundary before attempting a fully global
active-cell classification.

### Active-Cell Blackboard Reduction

The bad-cell interval has an even simpler quotient-space meaning.  For the
actual integer entrance $q_B=Q_p$, the affine identities give

```math
q_B>S_J(U)
\quad\Longleftrightarrow\quad
q_j>U m_A\quad(j\in J),
```

and

```math
q_B\le S_{\mathrm{out}}(U)
\quad\Longleftrightarrow\quad
\exists o\notin J:\ q_o\le U m_A.
```

Similarly,

```math
q_B\ge\Lambda_{\mathrm{out},B}(f,\varepsilon)
\quad\Longleftrightarrow\quad
q_t\ge (f+a_t-\varepsilon)m_A
\quad(t\notin J).
```

Thus the residual active-cell obstruction is exactly:

```math
\min_{j\in J}q_j>U m_A,
\qquad
\min_{t\notin J}q_t\le U m_A,
\qquad
q_t\ge(f+a_t-\varepsilon)m_A\quad(t\notin J).
```

In words: the forced suffix is entirely high, the outside region supplies the
global low-scale point, but the outside region never falls below the AB lower
fence.  The L5 residual target can therefore be stated without interval
language:

```math
\min_{j\in J}q_j>U m_A
\quad\text{and}\quad
\min_t q_t\le U m_A
\quad\Longrightarrow\quad
\exists t\notin J:\ q_t<(f+a_t-\varepsilon)m_A.
```

The first local handle is the post-suffix crossing.  If the outside low-scale
point occurs after the suffix, let $r\ge B+L$ be the first index with
$q_r\le U m_A$.  Since $q_{r-1}>U m_A$, the crossing branch must be a zero bit:
an odd branch sends $q_{r-1}$ to $(3q_{r-1}+1)/2>U m_A$.  Hence

```math
q_r=\frac{q_{r-1}}2,
\qquad
U m_A<q_{r-1}\le 2U m_A,
\qquad
\frac U2 m_A<q_r\le U m_A.
```

If no outside lower-fence witness exists, then also

```math
q_r\ge(f+a_r-\varepsilon)m_A,
```

so the first downcrossing must land at an AB height satisfying

```math
a_r\le U-f+\varepsilon.
```

This explains why the crude ridge-basin proof stalls: the escaping low-scale
outside contact can hide in an AB trough.  The remaining active-cell proof must
use transport from that trough to a nearby outside lower-fence contact
$\ell$:

```math
q_\ell=P_{r\ell}q_r+H_{r\ell}.
```

A geometric version of the next local lemma would show that, in a centered AB
row with a long zero-address suffix, every allowed post-suffix downcrossing
either already violates the lower fence at $r$, or its forward transport
violates the lower fence at one of the nearby active
$\Lambda_{\mathrm{out},B}$ contacts.  If this route is used, the fixed centered
Green damage alternative still needs an explicit certificate; the current
cleaner target is the exact arithmetic exclusion below.

The first-downcrossing split gives a sharper interval than the global
$I_{\mathrm{bad}}$, but the theorem-facing object should be the exact integer
interval.  Order the outside set cyclically after the suffix exit,

```math
O=(B+L,\dots,n-1,0,\dots,B-1),
```

and let $O_{<r}$ be the outside indices before the candidate first
downcrossing $r$ in this order.  A residual counterexample with first
downcrossing $r$ must satisfy

```math
q_B\in[\alpha_r,\beta_r]\cap(Q_p+2^L\mathbb Z),
```

where

```math
\alpha_r
=
\max\left\{
\lfloor S_J(U)\rfloor+1,
\max_{i\in O_{<r}}\left(\lfloor M_i(U)\rfloor+1\right),
\lfloor M_r(U/2)\rfloor+1,
\left\lceil\Lambda_{\mathrm{out},B}(f,\varepsilon)\right\rceil
\right\},
\qquad
\beta_r=\lfloor M_r(U)\rfloor .
```

When $O_{<r}$ is empty, the corresponding maximum is omitted.

The strict lower terms enforce, respectively: high suffix, no earlier outside
downcrossing, and the zero-branch predecessor bound $q_r>U m_A/2$.  The
$\Lambda_{\mathrm{out},B}$ term is closed because the residual branch assumes
no outside lower-fence witness:

```math
q_t\ge(f+a_t-\varepsilon)m_A\qquad(t\notin J).
```

Thus the local arithmetic target is

```math
[\alpha_r,\beta_r]\cap(Q_p+2^L\mathbb Z)=\emptyset
```

for every trough-admissible first downcrossing $r$.  In the long-suffix branch,
where $q_B<2^L$ and $\beta_r<2^L$, this specializes to
$Q_p\notin[\alpha_r,\beta_r]$.

A complementary transport form pulls all outside lower fences to the
downcrossing coordinate:

```math
\Gamma_r
=
\max_{\ell\notin J}
\frac{L_\ell-H_{r\ell}}{P_{r\ell}m_A},
\qquad
L_\ell=(f+a_\ell-\varepsilon)m_A.
```

No outside lower-fence witness is equivalent to

```math
\frac{q_r}{m_A}\ge\Gamma_r.
```

Equivalently, $\Lambda_{\mathrm{out},B}(f,\varepsilon)=M_r(\Gamma_r)$.
Thus $\Gamma_r>U$ is not a separate mechanism; it is exactly the real-empty
case in which the lower-fence pullback lies above the upper endpoint
$M_r(U)$.  The remaining real corridors have $\Gamma_r\le U$ and must be
killed by exact prefix-suffix arithmetic, or by a separate centered/Green
certificate if such a certificate is available.

There is also an immediate contact-height split.  If $o$ is an outside
maximizer of $S_{\mathrm{out}}(U)$ and

```math
a_o+f-\varepsilon>U,
```

then

```math
M_o(a_o+f-\varepsilon)>M_o(U)=S_{\mathrm{out}}(U),
```

so $\Lambda_{\mathrm{out},B}>S_{\mathrm{out}}(U)$ and the real bad interval is
empty.  Therefore any real bad interval must have its outside low-scale contact
in an AB trough:

```math
a_o+f-\varepsilon\le U.
```

The hard residual is not a ridge-contact case; it is a trough-crossing corridor
case.

The centered hypothesis gives the same message from the other side.  In the
lift-zero branch $X=q$.  If the centered AB defect is at most $\varepsilon$,
then, writing $q_*=\min_t q_t$,

```math
q_t-q_*\ge (a_t-\varepsilon)m_A
\qquad(t=0,\dots,n-1).
```

Therefore any true quotient minimizer $t_*$ satisfies

```math
a_{t_*}\le\varepsilon.
```

So in the residual high-suffix branch, the global low-scale point is outside
$J$ and lies in an AB active well.  The proof problem is to show that a
prefix/suffix-compatible orbit cannot enter that active well from a forced high
suffix while remaining above every outside lower fence.

The active-cell analyzer
`tools/analyze_l5_active_cells.py` was added to summarize this finite geometry.
Running

```bash
uv run python tools/analyze_l5_active_cells.py \
  working_data/l5_ridge_basin_rows89_145_B20_C24_20260618.csv \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  --top 10 \
  > working_data/l5_active_cell_diagnostics_20260618.md
```

confirmed the boundary pattern: all nonempty bad intervals in these files have
$S_{\mathrm{out}}$ and $\Lambda_{\mathrm{out},B}$ on the post-suffix side, with
zero singleton $Q_p$, low-prefix, or suffix-prefix hits.  Counts:

| file | bad intervals | $Q_p$ hits | low-prefix hits | $S_{\mathrm{out}}$ height margin min/q50/top | side combos |
|---|---:|---:|---:|---:|---|
| `l5_ridge_basin_rows89_145_B20_C24_20260618.csv` | `506` | `0` | `0` | `-0.937081/-0.757787/-0.349932` | `282` right/post/post, `224` left/post/post |
| `l5_ridge_basin_rows89_145_233_C24_20260618.csv` | `2364` | `0` | `0` | `-0.937081/-0.757787/-0.349932` | `1341` right/post/post, `1023` left/post/post |
| `l5_ridge_basin_row233_147_B24_C32_20260618.csv` | `6` | `0` | `0` | `-0.859345/-0.713464/-0.514889` | `4` right/post/post, `2` left/post/post |

The boundary pattern should not be overfit.  The post-suffix contacts are often
near the suffix exit, but not always within a tiny fixed window; C32 offsets
include post distances up to `31`.  The robust statement is the corridor split
above: any real bad cell must be a trough-contact corridor, and the exact
long-suffix singleton avoids it.

Joining the six row `(233,147)`, C32 bad intervals to
`working_data/l5_phase_lock_row233_147_B24_C32_20260618.csv` shows no near-AB
phase exception: nearest Hamming distances are `71..75`, and AB Hamming
distances are `78..95`.

Short-suffix control confirms why the long-suffix hypothesis is structural, not
cosmetic.  Recomputing exact fields on
`working_data/low_entry_language_rows34_55_89_B16_18_records.csv` with deficit
cap `8` gives `4715` exact bad intervals and `203` progression hits, with
`3978` intervals satisfying $\beta\ge2^L$.  However, even there the singleton
$Q_p$ and suffix residue never hit the bad interval, and there are still zero
entrance or moving bad-cell records.  Thus the theorem-facing lemma should be
the singleton long-suffix active-cell exclusion, with the full progression
form retained only as a short-suffix/modular fallback.

The trough-corridor analyzer
`tools/analyze_l5_trough_corridor.py` evaluates the hypothetical real quotient
orbit at the bad interval endpoints and now also records the transport
threshold $\Gamma_r$ and exact endpoint interval hits.  Running

```bash
uv run python tools/analyze_l5_trough_corridor.py \
  working_data/l5_ridge_basin_rows89_145_B20_C24_20260618.csv \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  --top 10 \
  > working_data/l5_trough_corridor_diagnostics_20260618.md
```

finds a completely consistent downcrossing pattern at the upper endpoint
$\beta=\lfloor S_{\mathrm{out}}(U)\rfloor$:

| file | bad intervals | beta downcross = $S_{\mathrm{out}}$ | branch | crossing AB height min/q50/top | $\Lambda$ AB height min/q50/top | crossing lower margin min/q50/top | $\Lambda$ lower margin min/q50/top |
|---|---:|---:|---:|---:|---:|---:|---:|
| `l5_ridge_basin_rows89_145_B20_C24_20260618.csv` | `506` | `506` | all `0` | `0.015509/0.204573/0.601960` | `1.20891/1.72580/1.82862` | `0.349518/0.757563/0.937075` | `0.00333757/0.500319/0.928051` |
| `l5_ridge_basin_rows89_145_233_C24_20260618.csv` | `2364` | `2364` | all `0` | `0.015509/0.204573/0.601960` | `1.20891/1.72580/1.82862` | `0.349518/0.756146/0.937081` | `0.000400695/0.486663/0.931505` |
| `l5_ridge_basin_row233_147_B24_C32_20260618.csv` | `6` | `6` | all `0` | `0.0335732/0.179455/0.378029` | `1.61678/1.77568/1.94413` | `0.514889/0.713450/0.859345` | `0.136860/0.478461/0.797053` |

At $\beta$, the first post-suffix downcrossing is always the
$S_{\mathrm{out}}$ contact itself, and the crossing is always a zero branch.
The lower-fence margin at that crossing is positive because the contact lies in
an AB trough; the $\Lambda$ contact still has positive lower-fence margin at
$\beta$.  Thus the crux is now very narrow: exclude a zero-branch downcrossing
into an outside AB trough followed by a finite corridor to high AB-ridge
contacts that stays above all outside lower fences.

The endpoint-only diagnostic is not quite enough, because a first downcrossing
could occur at an outside index $r\ne S_{\mathrm{out}}$.  The per-$r$ analyzer
`tools/analyze_l5_first_downcrossing.py` enumerates every outside index in
cyclic order, constructs the exact integer interval $[\alpha_r,\beta_r]$, and
tests the legal low-prefix progression:

```bash
uv run python tools/analyze_l5_first_downcrossing.py \
  working_data/l5_ridge_basin_rows89_145_B20_C24_20260618.csv \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  --top 10 \
  --emit-csv working_data/l5_first_downcrossing_20260618.csv \
  > working_data/l5_first_downcrossing_diagnostics_20260618.md
```

The expanded probe confirms the local shape and removes the endpoint leakage:

| file | candidates | nonempty $[\alpha_r,\beta_r]$ | post zero | $r=S_{\mathrm{out}}$ | transport kills | contact kills | low-prefix hits | singleton kills |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `l5_ridge_basin_rows89_145_B20_C24_20260618.csv` | `22264` | `582` | `582` | `506` | `0` | `0` | `0` | `582` |
| `l5_ridge_basin_rows89_145_233_C24_20260618.csv` | `108674` | `2774` | `2774` | `2364` | `0` | `0` | `0` | `2774` |
| `l5_ridge_basin_row233_147_B24_C32_20260618.csv` | `336` | `6` | `6` | `6` | `0` | `0` | `0` | `6` |

For all nonempty first-downcrossing intervals in these files, the candidate is
post-suffix, the incoming branch is zero, $\Gamma_r<U$, and the contact-height
margin is negative.  Thus the current data does not support a pure transport
kill or a contact-height kill for the remaining real corridors.  It supports a
cleaner arithmetic target: in the long-suffix branch, every exact interval
$[\alpha_r,\beta_r]$ misses the low-prefix singleton/progression.  The C24
files also show why the per-$r$ version matters: there are additional nonempty
post-suffix trough intervals beyond the endpoint $r=S_{\mathrm{out}}$, but
they are killed by the same arithmetic exclusion.

The detailed CSV gives an even sharper observed form.  Across the `3362`
nonempty first-downcrossing intervals emitted above, every miss is one-sided:

```math
Q_p>\beta_r=\lfloor M_r(U)\rfloor.
```

The miss is not a delicate alternating-residue phenomenon in these samples; the
legal long-suffix singleton lies above the entire local downcrossing window.
This local statement is implied by the global upper-pullback exclusion

```math
Q_p>S_{\mathrm{out}}(U)
=
\max_{t\notin J}M_t(U).
```

Thus the next blackboard target can be stated without the first-downcrossing
case split:

```math
\text{long suffix pinning plus theorem hypotheses}
\quad\Longrightarrow\quad
Q_p>S_{\mathrm{out}}(U).
```

Equivalently, at the legal low-prefix entrance $q_B=Q_p$, no outside
coordinate has yet fallen to the AB minimax scale $U m_A$.  This is exactly the
opposite of the residual high-suffix/low-scale branch, so proving it closes the
active-cell obstruction.

A slightly weaker, theorem-facing dichotomy is safer to target as the primitive
lemma:

```math
\min_{j\in J}q_j>U m_A
\quad\Longrightarrow\quad
\left(
Q_p>S_{\mathrm{out}}(U)
\right)
\quad\text{or}\quad
\exists t\notin J:\ q_t<(f+a_t-\varepsilon)m_A.
```

With the AB minimax scale input $q_*\le U m_A$, the first alternative is
incompatible with the high-suffix residual branch, so the second alternative
is exactly the desired L5 witness.  The observed high-side miss is therefore a
certificate pattern for this dichotomy, not yet a proof from the current
hypotheses.

The updated first-downcrossing CSV also records normalized legal-orbit scale.
It confirms that the current nonempty fake intervals come from source rows
that do **not** satisfy the theorem scale gate: all `3362` nonempty intervals
have `scale_gate_pass = false`, with actual
$q_r(Q_p)/m_A-U$ already positive by at least `8.519`.  Therefore this dataset
is useful for identifying the arithmetic shape of the obstruction, but it does
not by itself stress the true lift-zero branch where AB minimax would force
some outside coordinate to reach $U m_A$.

The fail-fast certificate checker
`tools/check_l5_separation_certificate.py` records this parent/child reduction:

```bash
uv run python tools/check_l5_separation_certificate.py \
  working_data/l5_first_downcrossing_20260618.csv \
  working_data/l5_ridge_basin_rows89_145_B20_C24_20260618.csv \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  > working_data/l5_separation_certificate_20260618.md
```

It verifies, for the current files, the exact chain

```math
Q_p>\lfloor S_{\mathrm{out}}(U)\rfloor\ge\beta_r
```

for every emitted first-downcrossing child interval.  Summary:

| parent bad intervals | child intervals | violations | child $\beta_r=$ parent beta | child $\beta_r-$parent beta min/q50/top | actual $q_r(Q_p)/m_A-U$ min/q50/top |
|---:|---:|---:|---:|---:|---:|
| `2876` | `3362` | `0` | `2876` | `-59603/0/0` | `8.51924/2914.48/51868.5` |

This isolates the hard algebraic step: prove the parent separation
$Q_p>\lfloor S_{\mathrm{out}}(U)\rfloor$ or, more flexibly, prove the pinned
dichotomy above.

Parent separation alone should be read carefully.  Together with AB minimax it
would contradict the high-suffix residual branch by showing no outside point
ever reaches $U m_A$.  The proof-facing L5 primitive is therefore the
dichotomy, or equivalently the direct active-cell interval exclusion; parent
separation is a sufficient certificate pattern, not the only acceptable proof
mechanism.

### Blackboard: Pinned Order Lemma

The parent separation has a useful exact quotient form.  For each outside
coordinate $t\notin J$,

```math
Q_p-M_t(U)
=
P_{tB}\left(q_t(Q_p)-U m_A\right),
\qquad P_{tB}>0.
```

Therefore

```math
Q_p>S_{\mathrm{out}}(U)
\quad\Longleftrightarrow\quad
q_t(Q_p)>U m_A\qquad(t\notin J).
```

The negation of parent separation is exactly the existence of an outside
low-scale point.  Combined with the high-suffix hypothesis, this means the
global low-scale point is outside the forced zero-address suffix.  The desired
L5 witness is the stronger statement that this outside low-scale point must
fall below the centered lower fence:

```math
\exists t\notin J:\quad q_t(Q_p)<(f+a_t-\varepsilon)m_A.
```

Thus the current symbolic target is a pinned strip-avoidance theorem:

```math
\min_{j\in J}q_j(Q_p)>U m_A
\quad\Longrightarrow\quad
\left[
\forall t\notin J,\;q_t(Q_p)>U m_A
\right]
\text{ or }
\left[
\exists t\notin J,\;q_t(Q_p)<(f+a_t-\varepsilon)m_A
\right].
```

Equivalently, under long suffix pinning and centered AB phase, the legal
integer quotient graph cannot enter the outside strip

```math
f+a_t-\varepsilon
\le
\frac{q_t(Q_p)}{m_A}
\le
U
\qquad(t\notin J)
```

after clearing the suffix above $U$.  This is the remaining order/phase lemma.
The local first-downcrossing corridor is the first-entry version of this same
strip-avoidance statement: if a first outside entry into the $U$-sublevel
exists, it must enter below the lower boundary of the strip, not through an AB
trough corridor.

The parent strip probe
`tools/summarize_l5_pinned_strip.py` checks the three parent-level conditions
directly:

```bash
uv run python tools/summarize_l5_pinned_strip.py \
  working_data/l5_ridge_basin_rows89_145_B20_C24_20260618.csv \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  > working_data/l5_pinned_strip_summary_20260618.md
```

Current result:

| file | rows | high suffix | scale pass | high suffix and scale pass | pinned strip residual |
|---|---:|---:|---:|---:|---:|
| `l5_ridge_basin_rows89_145_B20_C24_20260618.csv` | `3256` | `3236` | `20` | `0` | `0` |
| `l5_ridge_basin_rows89_145_233_C24_20260618.csv` | `15148` | `15128` | `20` | `0` | `0` |
| `l5_ridge_basin_row233_147_B24_C32_20260618.csv` | `62` | `62` | `0` | `0` | `0` |

Thus the current data continues to separate the two sides of the branch:
high-suffix samples are wrong-scale, and scale-pass samples do not have high
suffix.  This supports the strip-avoidance shape but does not prove the
theorem branch.

## L5/L5B Constants And Branch Audit

The current proof split uses four kinds of constants:

| symbol | role | current working value / constraint |
|---|---|---|
| $f$ | L1 floor gate, $m(w)\ge f m_A$ | working `0.15`; final theorem needs fixed $f>0$ |
| $\varepsilon$ | centered AB defect allowance | $\varepsilon=C_{\mathrm{AB}}/n$ |
| $U$ | AB minimax upper scale, $q_*\le U m_A$ in lift-zero | working $U=1$ |
| $M$ | L5B suffix upper-contact gate | working $M=0.25$, with $0<f<M<1$ |
| $c_0$ | fixed centered-defect contradiction margin | choose $c_0>0$ and $C_{\mathrm{AB}}/n<c_0$ for large rows |

The final-scale L5B endpoint-neighbor proof requires

```math
K=M-f+c_0<\frac{1-M}{2},
```

or equivalently

```math
c_0<\frac{1+2f-3M}{2}.
```

Thus a positive $c_0$ from this local proof requires
$M<(1+2f)/3$.  With $f=0.15$ and $M=0.25$, the available local range is
$c_0<0.275$.

In the lift-zero branch $X=q$, L1 gives $q_t\ge f m_A$ for every coordinate,
and AB minimax gives $q_*=\min_t q_t\le U m_A$.  Let

```math
s_J=\min_{j\in J}\frac{q_j}{m_A}.
```

The intended branch split is:

| suffix-minimum branch | current mechanism | status |
|---|---|---|
| $s_J\le M$ | L5B upper-contact branch; L5B should give fixed $G_A^-\ge c_0$ | close as final-scale formalization if L5B hypotheses are promoted |
| $s_J>U$ | L5-main high-suffix branch; AB minimax puts the global low-scale point outside $J$, then pinned strip/order should give an outside lower-fence witness | reduced to the pinned order lemma |
| $M<s_J\le U$ | not automatically covered by either branch | open middle-band bookkeeping/proof debt |

The middle band is the important audit finding.  It is not discharged merely by
choosing the current working constants.  Possible theorem-facing repairs are:

1. **Moving-envelope rewrite.**  Replace the fixed $U$ split by the actual
   scale $c=q_*/m_A$ or entrance lower envelope $z_*(x)$.  This avoids a fixed
   uncovered interval $(M,U]$ but creates a moving forbidden-cell theorem.
2. **Extend L5B.**  Prove an upper-contact/no-shield result at larger $M$, or
   a family of upper-contact results whose union reaches $U$.  The present
   local endpoint-neighbor proof cannot do this for $M$ near $1$.
3. **Direct middle-band L5 witness.**  Show that if the suffix minimum lies in
   $(M,U]$, then either a suffix coordinate already violates the lower fence
   or the same phase/order mechanism forces an outside witness.  This is not
   yet formulated.

The singleton active-cell reductions also need explicit theorem hypotheses:

- choose a rooted low-entry/minimum coordinate and use the AB profile in the
  same cyclic phase;
- choose cap and suffix deficit so $L=N-B$ is long enough for $q_B<2^L$,
  e.g. the current sufficient condition $L>2B+O(1)$;
- require $\beta<2^L$ before replacing the progression
  $Q_p+2^L\mathbb Z$ by the singleton $Q_p$;
- keep the full progression statement for short-suffix or finite-front
  variants.

Read: L5-main and L5B are both sharply reduced, but the theorem-facing proof
still needs either a moving-envelope formulation or an explicit middle-band
discharge before the split is exhaustive.

## Moving-Envelope Recast

The audit suggests that fixed $U$ is useful diagnostically but awkward as a
proof split.  In entrance coordinates define

```math
z_t(x)=\frac{x-H_{tB}}{P_{tB}m_A},
\qquad
z_*(x)=\min_t z_t(x).
```

In the lift-zero branch with $x=q_B$, this is just
$z_t(q_B)=q_t/m_A$.  The centered AB cell can be stated without the fixed
upper scale $U$:

```math
z_*(q_B)\ge f,
\qquad
z_t(q_B)-z_*(q_B)\ge a_t-\varepsilon
\quad(t=0,\dots,n-1),
```

where $a_t=h_A(t)/m_A$.  AB minimax adds only the upper fact
$z_*(q_B)\le1$.

Thus L5-main can be recast as the following pinned centered-cell exclusion:

```math
q_B=Q_p=r_2(s)
\quad\Longrightarrow\quad
\exists t:\ z_t(Q_p)-z_*(Q_p)<a_t-\varepsilon,
```

under the long zero-address suffix and low-prefix hypotheses.  This is
equivalent to $\Theta_{\mathrm{all}}(f,\varepsilon)>0$ once
$z_*(Q_p)\ge f$, but it keeps the actual minimum scale visible and removes the
fixed middle band $(M,U]$.

For a fixed minimizer $p$, the forbidden centered cell is the tropical/affine
system

```math
z_p(x)\le z_t(x),
\qquad
z_t(x)-z_p(x)\ge a_t-\varepsilon
\quad(t=0,\dots,n-1),
```

together with $f\le z_p(x)\le1$ and the long-suffix pinning
$x\in Q_p+2^L\mathbb Z$ (or $x=Q_p$ in the singleton branch).  The new hard
statement is that no legal pinned entrance lies in any of these centered
tropical cells while also carrying the forced zero-address suffix.

This moving-envelope form is a cleaner candidate for the next proof push than
another fixed-$U$ case split.  L5B remains useful as a fixed-defect shortcut
when the suffix itself supplies a low upper-contact scale, but it should not be
the only mechanism covering the interval between $M$ and $U$.

Focused follow-up is now in `lemma5-pinned-moving-envelope-spike.md`.  The
current theorem-facing statement there is the interval-residue avoidance
problem

```math
Q(s)=r_2(s)\notin\bigcup_p I_p,
```

and the active proof engine is a low-credit contact/credit-cone mechanism plus
dyadic valuation constraints.  The raw parity common-factor route is now only
background motivation unless it can be recovered for a derived contact or
valuation itinerary.

A short finite-front pass on
`working_data/low_entry_language_rows34_55_89_B16_18_records.csv` with
deficit cap `8` found no entrance bad-cell candidates either, but it also
shows why theorem statements must keep the long-suffix pinning hypothesis
explicit: only `9281/26214` short-suffix records have $q_B=r_2(s)$.

Read: the current low-entry data splits cleanly.  Low absolute-scale records
already have positive $\Theta_{\mathrm{all}}$ but are not high-suffix escapes,
so they belong to the L5B/upper-contact side.  High-suffix records are exactly
pinned by the suffix residue but are far above the lift-zero scale.  The next
proof step should attack the pinned parent separation/dichotomy at
$S_{\mathrm{out}}(U)$, with the per-$r$ intervals retained as a local
certificate layer.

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

6. **Cyclic numerator route.**  In the lift-zero branch, write the profile as
   $q_t=X_t=\rho_t/D$.  L5 becomes a numerator-profile inequality against the
   AB numerator envelope.  This may interact more directly with AB minimax and
   suffix rigidity than the entrance interval arithmetic, and is worth a
   separate blackboard pass if the pinned-dichotomy route stalls.

7. **Automatic-vs-mechanical route.**  The literature follow-up in
   `lemma5-pinned-moving-envelope-spike.md` isolates the generic analogy: a
   dyadic-recognizable suffix language should not track a long
   mechanical/Sturmian or generalized-polynomial active-cell itinerary unless
   it degenerates.  The raw parity common-factor version appears too naive.
   Any useful rigidity import should now be sought only after reducing bad
   interval survival to a derived level-set, active-contact, or valuation
   itinerary.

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

The branch audit above makes the remaining bookkeeping explicit: the constants
$(f,M,U,c_0)$ must be chosen together with either a moving-envelope rewrite or
a direct discharge of the middle suffix-minimum band.

## Relation To Other Debts

- L1B is currently the larger import debt: it must either put actual large
  survivors into the centered branch or exclude the complement branches by
  separate arguments.
- L5-main assumes the centered branch and tries to contradict lift-zero
  exactness by proving $\Theta_{\mathrm{all}}(f,C_{\mathrm{AB}}/n)>0$.
- L5B is a fallback/exploitation branch once a suffix upper contact is
  available.  It should not be confused with L5-main positivity.

Recommended next active proof order while L1B is paused:

1. Use the entrance-pullback formulation to work directly with
   $q_B=r_2(s)$ and $\Lambda_{\mathrm{all},B}$.
2. Test the two-contact route from `lemma5-two-contact-phase-program.md`:
   hard-band contact generation followed by elimination of $r_2(s)$ through
   the pair invariant $\Xi_{i,j}$.
3. Recast the fixed-$U$ active-cell exclusion as a moving-envelope or cyclic
   numerator theorem, so the middle band is not a separate gap.
4. Track the carry-mechanical coordinate
   $K_k=3^{S_k}r_2(s)+c_k-2^kA_{b+k}$ against $\Phi_k=nS_k-uk$ as a possible
   unifying invariant for phase separation.
5. Audit the singleton cap regime $\log_2 m_A<B<n/3$ and improve the
   $q_B<2^{2B}$ growth bound if needed.
6. Keep L5B as a nearly closed subsidiary branch for fixed upper-contact
   cases.
