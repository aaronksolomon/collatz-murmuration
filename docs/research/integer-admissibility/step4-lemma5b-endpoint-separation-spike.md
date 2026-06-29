# Step 4 Lemma 5B Endpoint-Separation Spike

Date: 2026-06-18

Purpose: current focused workspace for the Lemma 5B upper-contact residual.
This note starts from the endpoint-only reformulation reached after the
weighted-debt and shifted-margin work.  It is not a replacement for the proof
outline; it is the active blackboard/probe note for closing or falsifying the
low-endpoint Step 4 sublemma.

Parent notes:

- `integer-admissibility-proof-outline.md` is the current proof-state map.
- `step4-weighted-debt-barrier.md` records the longer development trail:
  weighted-debt identities, high-endpoint discharge, and residual filters.
- `step4-shifted-margin-falsification-spike.md` records earlier broad
  shifted-margin formulations and fake-amplitude concerns.

## Current Target

Fix a forced zero-address suffix $s$ in the upper-contact branch.  Work in
units of the AB floor $m_A$.  For suffix coordinates write

```math
y_j(x)=\frac{Y_j(X)}{m_A}=z_j+P_jx,\qquad
r_j=\frac{h_A(j)}{m_A},
```

where $P_j>0$.  Let $0<f<M$ be the lower and upper band constants.  Let
$\delta>0$ be the margin target:

- $\delta=\eta\approx1$ is the strong shifted-margin stress target used in
  probes.
- $\delta=c_0$ is enough for the final contradiction against
  $G_A^-(w)\le C_{\text{AB}}/n$ for large rows.

The shifted margin is

```math
\mu_s(x;f)=\max_j\{f+r_j-y_j(x)\}.
```

The theorem-facing Step 4 target is to show that a dangerous upper-contact
suffix cannot contain an actual admissible amplitude with

```math
\mu_s(x;f)\le\delta.
```

After the high-endpoint centered-defect discharge, the residual low-endpoint
form is:

```text
forced zero-address suffix
  + upper-contact endpoint
  + endpoint ridge below the centered-defect threshold
  -> adjusted-envelope no-gap.
```

## Endpoint-Only Collapse

Define the lower-band and upper-contact pullbacks

```math
L_f=\max_j\frac{f-z_j}{P_j},
\qquad
t_i=\frac{M-z_i}{P_i},
\qquad
\Omega_M=\max_i t_i.
```

Then, if the band is nonempty,

```math
I_s(f,M)
=\{x:f\le\min_j y_j(x)\le M\}
=[L_f,\Omega_M].
```

Since $\mu_s(x;f)$ is a maximum of decreasing affine functions in $x$, the
minimum over the band occurs at the right endpoint:

```math
\inf_{x\in I_s(f,M)}\mu_s(x;f)=\mu_s(\Omega_M;f).
```

Equivalently, define

```math
S_\delta=\max_j\frac{f+r_j-\delta-z_j}{P_j}.
```

The continuum bad interval is exactly

```math
[\max\{L_f,S_\delta\},\Omega_M],
```

with endpoint conventions depending on strictness.  Thus the no-bad-cell
criterion for a nonempty band is simply

```math
S_\delta>\Omega_M.
```

This reduces Lemma 5B from an interval problem to endpoint separation.

## High Endpoint And Residual Split

Let $i_*\in\arg\max_i t_i$, so $\Omega_M=t_{i_*}$ and
$y_{i_*}(\Omega_M)=M$.  Define the endpoint ceiling field

```math
C(j)=y_j(\Omega_M)=z_j+P_j\Omega_M
=M+P_j(\Omega_M-t_j).
```

A witness $j$ gives shifted margin larger than $\delta$ at the endpoint iff

```math
f+r_j-C(j)>\delta,
```

or equivalently

```math
r_j>\delta+M-f+P_j(\Omega_M-t_j).
```

The self-witness $j=i_*$ gives the high-endpoint shifted-margin threshold

```math
r_{i_*}>\delta+M-f.
```

For the final contradiction, however, a smaller fixed centered defect is
already enough.  If an actual amplitude in the cell has
$y_{i_*}(x)\le M$, then

```math
G_A^-(w)\ge r_{i_*}+f-M.
```

Therefore any endpoint with

```math
r_{i_*}\ge R_0,
\qquad
R_0=M-f+c_0,
```

is discharged by Lemma 1 for all sufficiently large rows.  The true residual
case is not every failure of the strong $\eta$ self-threshold; it is only the
endpoint-near-well regime

```math
r_{i_*}<R_0.
```

In that residual regime, one must prove a nonlocal endpoint witness:

```math
\exists j:\quad
r_j-(\delta+M-f)>P_j(\Omega_M-t_j).
```

Failure has the clean simultaneous-shielding form

```math
\forall j:\quad
r_j-(\delta+M-f)\le P_j(\Omega_M-t_j).
```

This is the sharpest current Lemma 5B blackboard target.

## Excursion Coordinate

Set

```math
e_j=C(j)-M=P_j(\Omega_M-t_j)\ge0.
```

Then the residual target becomes

```math
\max_j(r_j-e_j)>\delta+M-f.
```

This coordinate removes most of the lower/upper interval language.  A bad
residual endpoint would mean:

```text
the upper-contact endpoint sits at an AB trough, and every useful AB ridge
has enough endpoint excursion e_j to hide its ridge height r_j.
```

The missing theorem is therefore a no-indefinite-shielding statement for
forced zero-address suffixes.  Pure convexity or pure AB ridge density is not
enough; the quotient phase, suffix word order, and zero-address rigidity must
do real work.

## Lifted Pullback Form

Set

```math
K=\delta+M-f.
```

The endpoint witness condition can be written without the excursion language
as

```math
t_j+\frac{r_j-K}{P_j}>\Omega_M.
```

Indeed,

```math
t_j+\frac{r_j-K}{P_j}
=
\frac{M-z_j+r_j-\delta-M+f}{P_j}
=
\frac{f+r_j-\delta-z_j}{P_j}
=S_\delta(j).
```

Thus residual shielding is equivalent to the ordinary upper-pullback envelope
staying above every ridge-lifted pullback:

```math
\forall j:\qquad
t_j+\frac{r_j-K}{P_j}\le\Omega_M.
```

This is the clean tropical form of the no-shield problem.  It says the top
layer of $\Omega_M=\max_i t_i$ must avoid all lifted AB-ridge faces.  The
final-scale local argument below shows that this avoidance is impossible when
$K$ is small enough.

## Blackboard Round: Local Final-Scale Closure

For the final contradiction, take $\delta=c_0$, so

```math
K=c_0+M-f.
```

The high-endpoint branch discharges any upper-contact maximizer with
$r_i\ge K$.  Thus a residual bad cell must have an upper-contact endpoint $i$
with

```math
r_i<K,
\qquad
e_i=0.
```

Let

```math
\nu=\frac{1}{2m_A},\qquad g_j=r_j-e_j.
```

Since $\Omega_M=\max_j t_j$, every endpoint excursion satisfies $e_j\ge0$.
The endpoint excursion evolves by the suffix bit $w_j$:

```math
e_{j+1}=
\begin{cases}
(e_j-M)/2, & w_j=0,\\
(3e_j+M+1/m_A)/2, & w_j=1.
\end{cases}
```

The AB ridge height evolves by the AB bit $a_j$:

```math
r_{j+1}=
\begin{cases}
(r_j-1)/2, & a_j=0,\\
(3r_j+1)/2+\nu, & a_j=1.
\end{cases}
```

Therefore the shielded field $g_j=r_j-e_j$ obeys:

```math
(a,w)=(0,0):\quad g_{j+1}=(g_j-(1-M))/2,
```

```math
(a,w)=(1,1):\quad g_{j+1}=3g_j/2+(1-M)/2,
```

```math
(a,w)=(1,0):\quad g_{j+1}=3g_j/2+e_j+(1+M)/2+\nu,
```

```math
(a,w)=(0,1):\quad g_{j+1}=g_j/2-e_j-(1+M)/2-\nu.
```

### Proposition: Local Low-Endpoint No-Shield

Assume:

- $0<M<1$;
- the forced suffix has at least two coordinates;
- $K=\delta+M-f<(1-M)/2$;
- every AB height satisfies $r_j\ge0$.

Then no residual upper-contact endpoint can be fully shielded:

```math
\forall j:\quad g_j\le K.
```

**Proof candidate.**  Pick an upper-contact endpoint $i$ in the residual
class, so $e_i=0$ and $r_i<K$.

If $i+1$ is still in the suffix, then $w_i\ne0$, because $w_i=0$ would give
$e_{i+1}=-M/2<0$, contradicting $e_{i+1}\ge0$.  Hence $w_i=1$.

Also $a_i\ne0$: if $a_i=0$, then
$r_{i+1}=(r_i-1)/2$, and $r_{i+1}\ge0$ forces $r_i\ge1$, contradicting
$r_i<K<(1-M)/2<1$.  Therefore $a_i=w_i=1$.  Using $e_i=0$,

```math
g_{i+1}=\frac32 r_i+\frac{1-M}{2}
\ge
\frac{1-M}{2}.
```

Since $K<(1-M)/2$, this gives $g_{i+1}>K$, contradicting full shielding.

It remains only to handle the case where $i$ is the final suffix coordinate.
Because the suffix has at least two coordinates, $i-1$ is in the suffix.  Since
$e_i=0$ and all endpoint excursions are nonnegative, the previous suffix bit
must be $w_{i-1}=0$; if $w_{i-1}=1$, then

```math
e_i=\frac{3e_{i-1}+M+1/m_A}{2}>0.
```

Thus $w_{i-1}=0$, and the recurrence gives $e_{i-1}=M$.

If $a_{i-1}=1$, then

```math
r_i\ge\frac12+\nu,
```

contradicting $r_i<K<(1-M)/2<1/2$.  If $a_{i-1}=0$, then
$r_{i-1}=2r_i+1\ge1$, so using $e_{i-1}=M$,

```math
g_{i-1}=r_{i-1}-M\ge1-M>K
```

because $K<(1-M)/2<1-M$.  This again contradicts full shielding.

Therefore every residual upper-contact endpoint has a local witness
$g_j>K$, either at its successor or at its predecessor.

This is the final-scale residual closure, modulo promotion of the hypotheses
into formal theorem notation.

For the working constants $f=0.15$ and $M=0.25$,

```math
K=\delta+0.10,
\qquad
\frac{1-M}{2}=0.375.
```

So the local argument covers every

```math
\delta<0.275.
```

This includes the final small fixed $c_0$ needed for the asymptotic theorem,
but it does not cover the strong stress target $\eta\approx1$.  That separation
is useful: the final proof can use the local residual lemma, while the
weighted-debt / phase mechanics remain diagnostics for the stronger empirical
statement.

Remaining formal checks:

- State the suffix index set explicitly, e.g. $J=[B,N)$, and require
  $|J|\ge2$.  This is automatic in the large-row linear-cap regime; length-one
  suffixes are finite/front cases.
- Make the high/residual split strict: high endpoint $r_i\ge K$ is discharged
  by fixed centered defect; residual endpoints have $r_i<K$.
- Record the elementary AB-height fact $r_j\ge0$ and the consequence that an
  AB-zero step forces $r_j\ge1$.
- Decide final constants with $0<M<1$ and $M-f+c_0<(1-M)/2$.

## Probe Evidence

The stress bad cells found before this note are high-endpoint cells, not
residual low-endpoint cells:

| panel | strong target | bad cell | endpoint ridge $r_{i_*}$ | endpoint centered lower bound $r_{i_*}+f-M$ |
|---|---:|---|---:|---:|
| `(233,147)`, `B=25` | $\eta=1.10$ | `134 -> 199` | about `1.177` | about `1.077` |
| `(317,200)`, `B=46`, `C48` | $\eta=1.08$ | `113 -> 264` | about `1.151` | about `1.051` |

These are far above the final fixed-defect scale.  They should be viewed as
successful high-endpoint discharges, not as failures of the residual lemma.

Fresh endpoint-separation probes at $\eta=1.0$ are clean:

| panel | endpoint filter | records | bad intervals | worst one-witness margin |
|---|---:|---:|---:|---:|
| `(233,147)`, `B=25` | none | `29` | `0` | `0.096` |
| `(233,147)`, `B=25` | $r_{i_*}\le1.0$ | `16` | `0` | `0.179` |
| `(317,200)`, `B=46`, `C48` | none | `78` | `0` | `0.051` |
| `(317,200)`, `B=46`, `C48` | $r_{i_*}\le1.0$ | `46` | `0` | `0.273` |

The weakest row-317 $\eta=1.0$ cases are self-endpoint certificates at
endpoint `264` with $r_{i_*}\approx1.151$.  They are again high-endpoint for
the final centered-defect split.

Diagnostic ceiling-field probes also show that fixed ridge-level coverage is
too weak by itself.  A proof that only says "AB ridges are frequent" is not
sharp enough.  The useful mechanism must explain why forced endpoint
excursions cannot shield the right ridges in the actual quotient/phase order.

### Probe Round: Exact Bad-Interval Admissibility Join

Date: 2026-06-18

The exact join probe is now implemented as
`tools/probe_step4_bad_interval_admissibility.py`.  It computes the same
shifted-margin bad interval as `tools/probe_step4_bad_interval.py`, then joins
each bad interval to observed same-suffix amplitudes from the low-prefix CSV.

The main high-eta stress runs were:

```bash
uv run python tools/probe_step4_bad_interval_admissibility.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --row 233,147 --cap-bits 25 --suffix-stop-deficit 32 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 \
  --eta 1.10 --c0 0.01 \
  --dump-csv working_data/step4_5b_bad_admissibility_row233_B25_eta110_20260618.csv

uv run python tools/probe_step4_bad_interval_admissibility.py \
  working_data/integer_itinerary_shadow_phase_row317_200_B46_C48_from_supply_green_seed2026061518.csv \
  --row 317,200 --cap-bits 46 --suffix-stop-deficit 48 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 \
  --eta 1.08 --c0 0.01 \
  --dump-csv working_data/step4_5b_bad_admissibility_row317_B46_C48_eta108_20260618.csv
```

Results:

| panel | $\eta$ | joined bad intervals | high-final | low-residual | actual amplitudes inside | observed same-suffix hits | endpoint centered lower bound |
|---|---:|---:|---:|---:|---:|---:|---:|
| `(233,147)`, `B=25` | `1.10` | `3` | `3` | `0` | `0` | `0` | `1.077` |
| `(317,200)`, `B=46`, `C48` | `1.08` | `4` | `4` | `0` | `0` | `0` | `1.051` |

The bad intervals are therefore not residual 5B failures in either sense:

- endpoint ridge is high enough to give fixed centered damage with
  $c_0=0.01$;
- the actual amplitudes in the CSV do not lie in the continuum bad intervals;
- no observed same-suffix low-prefix amplitude lies in those bad intervals.

The exact bad intervals are separated from the actual amplitudes by visible
normalized gaps:

| panel | bad interval width / $m_A$ | actual distance to interval / $m_A$ |
|---|---:|---:|
| `(233,147)`, `B=25`, $\eta=1.10$ | `0.844` | `1.859/2.186/2.513` |
| `(317,200)`, `B=46`, `C48`, $\eta=1.08$ | `0.202` | `0.853/0.883/0.914` |

The theorem-facing and residual-filter checks are clean:

| panel | target | endpoint filter | bad intervals |
|---|---:|---:|---:|
| `(233,147)`, `B=25` | $\eta=1.00$ | none | `0` |
| `(317,200)`, `B=46`, `C48` | $\eta=1.00$ | none | `0` |
| `(233,147)`, `B=25` | $\eta=1.05$ | none | `0` |
| `(317,200)`, `B=46`, `C48` | $\eta=1.05$ | none | `0` |
| `(233,147)`, `B=25` | $\eta=1.10$ | $r_{i_*}\le1.0$ | `0` |
| `(317,200)`, `B=46`, `C48` | $\eta=1.08$ | $r_{i_*}\le1.0$ | `0` |
| `(233,147)`, `B=25` | $\eta=1.10$ | $r_{i_*}\le0.11$ | `0` |
| `(317,200)`, `B=46`, `C48` | $\eta=1.08$ | $r_{i_*}\le0.11$ | `0` |

Asymptotic interpretation: the intended theorem is for very large rows, for
example $n>2^{70}$.  These finite probes are not the theorem.  Their role is
to identify the right fixed constants and failure modes.  Once a fixed
$c_0>0$ is available, the high-endpoint discharge beats any row-scale
$C_{\text{AB}}/n$ term overwhelmingly in the large-row regime.  The remaining
large-row proof debt is therefore still exactly the low-residual
no-simultaneous-shielding lemma, not the high-eta continuum artifacts above.

### Probe Round: Low-Residual Shield Profile

Date: 2026-06-18

The endpoint-excursion diagnostic is implemented as
`tools/probe_step4_low_residual_shield.py`.  It reports

```math
\max_j(r_j-e_j)-(\delta+M-f)
```

and the active witness geometry after optional endpoint-ridge filtering.

Strict low-residual filter with $R_0=0.11$:

```bash
uv run python tools/probe_step4_low_residual_shield.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --row 233,147 --cap-bits 25 --suffix-stop-deficit 32 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 \
  --delta 0.01 --delta 1.0 --max-endpoint-ridge 0.11

uv run python tools/probe_step4_low_residual_shield.py \
  working_data/integer_itinerary_shadow_phase_row317_200_B46_C48_from_supply_green_seed2026061518.csv \
  --row 317,200 --cap-bits 46 --suffix-stop-deficit 48 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 \
  --delta 0.01 --delta 1.0 --max-endpoint-ridge 0.11
```

Results:

| panel | endpoint filter | $\delta$ | records | margin min/median/max |
|---|---:|---:|---:|---:|
| `(233,147)`, `B=25` | $r_i\le0.11$ | `0.01` | `4` | `1.330/1.392/1.397` |
| `(233,147)`, `B=25` | $r_i\le0.11$ | `1.00` | `4` | `0.340/0.402/0.407` |
| `(317,200)`, `B=46`, `C48` | $r_i\le0.11$ | `0.01` | `12` | `1.263/1.397/1.399` |
| `(317,200)`, `B=46`, `C48` | $r_i\le0.11$ | `1.00` | `12` | `0.273/0.407/0.409` |

The local proof boundary is much lower than what the data can tolerate.  At
$\delta=0.27$ and $\delta=0.28$ with the same endpoint filter, the observed
margins remain near `1.0` or larger on both panels.  That is only diagnostic;
the proof-facing point is that $\delta=c_0$ lies safely in the algebraic local
range $\delta<0.275$.

## What Convexity Does Not Prove

Endpoint-only collapse is a simplification, not a proof.  The affine system is
under-hypothesized unless the forced zero-address structure is used.

A fake two-coordinate example can have positive $P_j$, a nonempty band, low
endpoint, and a nonempty bad interval.  Therefore the remaining proof cannot
be a general tropical-envelope theorem.  It must use at least one of:

- the exact zero-address suffix residue $q_B=r_2(s)$;
- quotient-orbit compatibility across the suffix;
- AB phase/order constraints;
- the coupled-gap weighted-debt identity;
- discrete admissible-amplitude exclusion if continuum fake amplitudes survive.

## Active Proof Debt

1. **State the dangerous suffix class.**  The residual lemma should assume the
   theorem-facing filters, not broad probe filters:

   ```math
   m(w)\ge f m_A,\qquad
   G_A^-(w)\le C_{\text{AB}}/n,
   ```

   together with the zero-address suffix and an upper-contact branch.

2. **Prove no simultaneous shielding.**  Starting from

   ```math
   \forall j:\quad r_j-e_j\le\delta+M-f,
   ```

   the final-scale version now appears to have a local endpoint-neighbor
   contradiction when $\delta+M-f<(1-M)/2$.  The remaining work is to polish
   the indexing, strictness, suffix-length hypothesis, and constants.

3. **Keep $\eta$ and $c_0$ separate.**  The strong $\eta$ target is useful for
   stress tests and may still be true in the dangerous class.  The final proof
   only needs a fixed $c_0$ target after the high-endpoint split.

4. **Handle fake continuum cells only if needed.**  If a low-endpoint
   continuum bad interval appears, the next question is whether it contains an
   actual admissible entrance amplitude from the low-address prefix.

## Probe Tool

`tools/probe_step4_bad_interval_admissibility.py` joins exact bad-cell data to
admissible tail amplitudes.  For each bad interval produced by the same scalar
criterion as `tools/probe_step4_bad_interval.py`, it emits:

- `start`;
- suffix identity or hash;
- endpoint ridge $r_{i_*}$;
- lower and upper witnesses;
- exact bad amplitude interval $[\Theta_\delta,\Omega_M]$;
- actual amplitude position;
- nearest same-suffix observed or generated admissible amplitude;
- centered-defect gate value;
- phase/rent summary for the active endpoint and witness.

This decides whether any future low-endpoint bad cell is:

```text
real dangerous residual,
fake continuum amplitude only,
already high-endpoint/centered-defect excluded,
or small-row/front matter.
```

The next useful extension is generated same-suffix admissible amplitudes rather
than only amplitudes already observed in a CSV.  That should be added only if
a low-endpoint continuum bad interval appears.

`tools/probe_step4_low_residual_shield.py` reports the endpoint-excursion
shield profile directly.  It is the fastest current diagnostic for the local
residual lemma and for separating final-scale $c_0$ behavior from strong
$\eta\approx1$ stress behavior.
