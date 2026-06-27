# Lemma 5B Final-Scale Proof Candidate

Date: 2026-06-20

Purpose: promote the Step 4/L5B upper-contact endpoint argument from the
blackboard spike into theorem-facing proof form.  The source ledger remains
`step4-lemma5b-endpoint-separation-spike.md`; this note is the compact
candidate statement, proof, and remaining bookkeeping list.

## Statement

Fix constants

```math
0<f<M<1,
\qquad
c_0>0,
\qquad
K=M-f+c_0<\frac{1-M}{2}.
```

Define the uniform no-shield slack

```math
\gamma_0=\frac{1-M}{2}-K>0.
```

One explicit admissible choice is

```math
f=\frac{3}{20},
\qquad
M=\frac14,
\qquad
c_0=\frac1{100},
\qquad
K=\frac{11}{100}<\frac38.
```

For these values, $\gamma_0=53/200$.

Let $J=[B,N)$ be a forced zero-address suffix with coordinates
$B,B+1,\ldots,N-1$ and with at least two suffix coordinates:

```math
N-B\ge2.
```

Assume $m_A>0$.

Internal suffix transitions are indexed by $j\to j+1$ for
$B\le j<N-1$.  In units of the AB floor $m_A$, write

```math
y_j(x)=\frac{Y_j(X)}{m_A}=z_j+P_jx,
\qquad
P_j>0,
\qquad
r_j=\frac{h_A(j)}{m_A}\ge0.
```

Assume the actual suffix amplitude lies in the upper-contact band

```math
f\le \min_{j\in J}y_j(x)\le M.
```

Define

```math
L_f=\max_j\frac{f-z_j}{P_j},
\qquad
t_j=\frac{M-z_j}{P_j},
\qquad
\Omega_M=\max_j t_j.
```

Let $i$ be an upper-contact endpoint, so

```math
t_i=\Omega_M,
\qquad
y_i(\Omega_M)=M.
```

Set

```math
e_j=y_j(\Omega_M)-M=P_j(\Omega_M-t_j)\ge0,
\qquad
g_j=r_j-e_j.
```

Assume the local low-endpoint no-shield lemma

```math
r_i<K
\quad\Longrightarrow\quad
S_M:=\max_{j\in J}(r_j-e_j)\ge K+\gamma_0>K.
```

A stronger endpoint budget would also imply this branch:

```math
r_i+S_M\ge 1-M.
```

However this budget is not the theorem dependency.  The exact endpoint target
is $S_M>K$.  The budget is useful as a probe diagnostic and as an optional
strengthened route, but it can fail in first-suffix-coordinate shapes without
an extra positioning hypothesis.

Then every dangerous upper-contact suffix is discharged by fixed centered
damage:

```math
G_A^-(w)\ge c_0.
```

Equivalently, under the large-row danger hypothesis
$G_A^-(w)\le C_{\mathrm{AB}}/n<c_0$, no such suffix can occur.

The theorem-scope D3 lift is now a finite audit of the hypotheses needed to
apply this statement:

```text
N-B >= 2
exact internal transition indexing on the chosen adjacent step
consistent endpoint tie policy
no singleton or front leakage
```

Once these hypotheses are verified for the theorem-scope suffix class, the
local lemma closes the branch directly. No additional algebra is expected.

## Proof Candidate

The suffix band is the interval

```math
I_s(f,M)=[L_f,\Omega_M],
```

because every $y_j$ has positive slope.  The shifted margin

```math
\mu_s(x;f)=\max_{j\in J}\{f+r_j-y_j(x)\}
```

is a maximum of decreasing affine functions, so it is minimized at
$\Omega_M$.  It is therefore enough to prove

```math
\mu_s(\Omega_M;f)>c_0.
```

There are two endpoint cases.  The split is strict and exhaustive: high
endpoint means $r_i\ge K$, and low endpoint means $r_i<K$.

### High Endpoint

If

```math
r_i\ge K,
```

then for every actual amplitude $x\le\Omega_M$ in the band,
$y_i(x)\le M$.  By the witness-damage lemma,

```math
G_A^-(w)\ge r_i+f-M\ge K+f-M=c_0.
```

This discharges the high-endpoint branch.  If strict damage is required, the
boundary case $r_i=K$ should be assigned to the high branch using the
non-strict $G_A^-(w)\ge c_0$ conclusion, or handled explicitly in the finite
front.

### Low Endpoint

Assume

```math
r_i<K.
```

Since $e_i=0$, the endpoint should not be indefinitely shielded.  The local
recurrence gives the no-shield invariant once the final proof states the exact
coordinate and transition indexing hypotheses.

For an internal transition $j\to j+1$ with $B\le j<N-1$, write the suffix bit
as $w_j$ and the AB bit as $a_j$.  Set

```math
\lambda=\frac{1}{m_A},
\qquad
\nu=\frac{1}{2m_A}>0.
```

The normalized excursion and AB height recurrences are

```math
e_{j+1}=
\begin{cases}
(e_j-M)/2, & w_j=0,\\
(3e_j+M+\lambda)/2, & w_j=1,
\end{cases}
```

and

```math
r_{j+1}=
\begin{cases}
(r_j-1)/2, & a_j=0,\\
(3r_j+1)/2+\nu, & a_j=1,
\end{cases}
```

If $i<N-1$, the successor transition stays inside $J$.  The suffix bit at $i$
cannot be zero: otherwise the recurrence gives $e_{i+1}=-M/2<0$, contradicting
$e_{i+1}\ge0$.  Hence the suffix bit is one.  The corresponding AB bit cannot
be zero, because the AB recurrence would give

```math
r_{i+1}=\frac{r_i-1}{2}\ge0,
```

forcing $r_i\ge1$, contradicting $K<(1-M)/2<1$.  Thus both bits are one, and
the recurrence yields

```math
g_{i+1}=\frac32 r_i+\frac{1-M}{2}\ge\frac{1-M}{2}>K.
```

Equivalently, $g_{i+1}\ge K+\gamma_0$.

If $i=N-1$ is the final suffix coordinate, use the predecessor
$(N-2)\to(N-1)$, which exists because $N-B\ge2$.  Since $e_i=0$, the previous
suffix bit cannot be one; otherwise

```math
e_i=\frac{3e_{i-1}+M+\lambda}{2}>0.
```

Thus the previous suffix bit is zero and $e_{i-1}=M$.  If the previous AB bit
is one, then

```math
r_i\ge \frac12+\nu>K,
```

again contradicting the low-endpoint hypothesis.  Therefore the previous AB
bit is zero, so

```math
r_{i-1}=2r_i+1\ge1,
```

and

```math
g_{i-1}=r_{i-1}-M\ge1-M>K.
```

This is stronger than the uniform slack requirement
$g_{i-1}\ge K+\gamma_0$.

Thus every theorem-scope low endpoint has an adjacent suffix coordinate $j$
with $g_j>K$, provided the forced zero-address suffix class supplies the
transition table on the internal step used above.  Therefore

```math
\mu_s(\Omega_M;f)
=\max_j(f+r_j-y_j(\Omega_M))
=f-M+\max_j(r_j-e_j)
>f-M+K=c_0.
```

Since $\mu_s$ is decreasing in $x$ and actual amplitudes satisfy
$x\le\Omega_M$, the same lower bound holds at the actual amplitude.  The
witness-damage lemma gives $G_A^-(w)\ge c_0$.

### Local No-Shield Lemma Shape

The low-endpoint proof can be isolated as a local adjacency lemma.

Let $0<M<1$, $K<(1-M)/2$, and $J=[B,N)$ with $N-B\ge2$.  Let
$e_j,r_j\ge0$ on $J$, set $g_j=r_j-e_j$, and set
$S_M=\max_{j\in J}g_j$.  Assume the transition tables above hold on every
internal step $j\to j+1$, $B\le j<N-1$, with the suffix and AB bits attached
to that same step.  Put $\gamma_0=(1-M)/2-K>0$.  If $i\in J$ has $e_i=0$,
then there is an adjacent witness

```math
h(i)=
\begin{cases}
i+1, & i<N-1,\\
i-1, & i=N-1,
\end{cases}
```

such that

```math
r_i<K\Longrightarrow S_M\ge g_{h(i)}\ge K+\gamma_0>K.
```

More explicitly, if $i<N-1$, the successor step forces $w_i=a_i=1$, hence
$S_M\ge g_{i+1}=\frac32r_i+\frac{1-M}{2}\ge K+\gamma_0$.  If $i=N-1$, the
predecessor step forces $w_{i-1}=a_{i-1}=0$, hence
$S_M\ge g_{i-1}=2r_i+1-M\ge1-M>K+\gamma_0$.

Thus no local counterexample remains once the transition conventions and
$N-B\ge2$ suffix hypothesis are established.  The singleton case $N-B=1$
is outside this lemma and must be excluded by the theorem-scope suffix
definition or handled in the finite/front bucket.

## Remaining Bookkeeping Gaps

1. Define the theorem-level dangerous upper-contact suffix class precisely:
   forced zero-address suffix, $m(w)\ge f m_A$,
   $G_A^-(w)\le C_{\mathrm{AB}}/n$, nonempty suffix band, upper gate
   $\min_j y_j(x)\le M$, and $N-B\ge2$.
2. Promote the low-endpoint recurrence argument into the main proof as a
   named local no-shield adjacency lemma:
   $r_i<K\Rightarrow S_M\ge K+\gamma_0$.  The local proof is explicit
   above, but the theorem still has to verify that every D3 suffix entering
   L5B satisfies the transition-table hypotheses.  The scalar assumptions
   $N-B\ge2$, $r_j\ge0$, $0<M<1$, and $K<(1-M)/2$ are not enough by
   themselves; the forced zero-address transition table and endpoint indexing
   are the essential hypotheses.
3. Fix theorem-level indexing conventions for coordinates and transitions
   inside $J=[B,N)$, especially the final-coordinate predecessor case.
4. Reserve $c_0$ for the L5B fixed margin; avoid using $\delta$ here because
   it conflicts with global notation.
5. State the elementary AB-height facts once: $r_j\ge0$, and an AB-zero
   transition satisfying $r_{j+1}=(r_j-1)/2$ forces $r_j\ge1$.
6. Keep strictness explicit: high endpoint uses $r_i\ge K$ and low endpoint
   uses $r_i<K$; large rows require $C_{\mathrm{AB}}/n<c_0$.
7. Handle finite/front cases separately: length-one suffixes and rows with
   $C_{\mathrm{AB}}/n\ge c_0$ are not closed by this local argument.
8. Keep the stronger endpoint budget
   $r_i+S_M\ge1-M$ as a diagnostic or optional strengthened branch.  It is
   not a universal local consequence unless the endpoint is positioned away
   from the first suffix coordinate, or an equivalent lower bound such as
   $r_i\ge(1-M)/5$ is supplied.

## Cap-3 Bridge

The Cap-3 harmful-middle obstruction can be written as a contact-residue
interval hit:

```math
(R_p+d_p\mathbb Z)\cap[C_p,F_p]\ne\emptyset.
```

Equivalently, with

```math
\eta_p=[R_p-C_p]_{d_p},
\qquad
w_p=F_p-C_p,
```

one has

```math
H_p\ne\emptyset
\quad\Longleftrightarrow\quad
w_p\ge0\ \text{and}\ \eta_p\le w_p.
```

The intended bridge is:

```text
Q_b in H_p
  -> contact-residue interval hit
  -> L5B upper-contact gate, centered damage, or finite listed exception.
```

This note supplies the theorem candidate for the L5B upper-contact discharge
once that gate is identified.  The remaining Cap-3 bridge work is to prove
that a theorem-scope harmful-middle hit really supplies the upper-contact
suffix class above, or else falls into the centered-damage or finite-exception
branches.

For each Cap-3 hit, the probe-facing L5B slack targets should be

```math
\gamma_p=r_{i_*}-K_p,
\qquad
\sigma_p=S_p-K_p,
\qquad
b_p=r_{i_*}+S_p-(1-M_p).
```

The critical falsifier is a non-finite family with
`CAP3-HIT + gamma_p < 0 + sigma_p <= 0` and no finite-front label.

## External Bridge Review

A focused `gpt-5.5` bridge review was launched through `tnh-gen` and returned
usable output.

- screen session: `l5b_cap3_bridge_gpt55_20260620`
- script: `working_data/run_tnh_gen_l5b_cap3_bridge_20260620.zsh`
- input packet: `working_data/tnh_gen_l5b_cap3_bridge_input_20260620.md`
- output: `working_data/tnh_gen_l5b_cap3_bridge_gpt55_20260620.md`
- stdout: `working_data/tnh_gen_l5b_cap3_bridge_gpt55_20260620.stdout.log`
- stderr: `working_data/tnh_gen_l5b_cap3_bridge_gpt55_20260620.stderr.log`
- trace: `a1da9e8376bd41769fff3e3aefa93641`

Status check:

```bash
screen -ls | rg l5b_cap3_bridge_gpt55_20260620
ls -lh working_data/tnh_gen_l5b_cap3_bridge_gpt55_20260620.*
tail -n 80 working_data/tnh_gen_l5b_cap3_bridge_gpt55_20260620.stderr.log
```

Main correction from the review: the endpoint identity

```math
\mu_s(\Omega_M;f)=c_0+S_M-K
```

is exact, so low-endpoint L5B is precisely the no-shield claim
$r_i<K\Rightarrow S_M>K$.  The review cautions that this does not follow from
the visible scalar assumptions alone; the suffix recurrence and endpoint
indexing must be made explicit.  A stronger budget such as
$r_i+S_M\ge1-M$ is sufficient and empirically strong, but not locally
necessary in all endpoint positions.

## No-Shield Algebra Review

A second focused `gpt-5.5` review checked the local recurrence proof directly.

- screen session: `l5b_no_shield_gpt55_20260620`
- script: `working_data/run_tnh_gen_l5b_no_shield_20260620.zsh`
- input packet: `working_data/tnh_gen_l5b_no_shield_input_20260620.md`
- output: `working_data/tnh_gen_l5b_no_shield_gpt55_20260620.md`
- stdout: `working_data/tnh_gen_l5b_no_shield_gpt55_20260620.stdout.log`
- stderr: `working_data/tnh_gen_l5b_no_shield_gpt55_20260620.stderr.log`
- trace: `b6f7c66935014580a44fd6ad43c903ce`

The review independently confirmed the recurrence algebra and identified the
same theorem-ready core: with $N-B\ge2$, exact internal transitions, and
$K<(1-M)/2$, every low upper-contact endpoint has an adjacent witness with
$g_j>K$.  It also sharpened the caution around the stronger budget:
$r_i+S_M\ge1-M$ holds in the final-coordinate predecessor branch, but in the
nonfinal successor branch it requires an extra condition such as
$r_i\ge(1-M)/5$ or another shield coordinate.  The budget should therefore
remain a stress field, not the formal L5B dependency.

Immediate computational checks from this review:

1. Enumerate theorem-scope forced zero-address suffixes and record the
   adjacent witness certificate for every low endpoint: successor
   $w_i=a_i=1$ or predecessor $w_{i-1}=a_{i-1}=0$.
2. Search explicitly for singleton suffixes $N-B=1$ with $e_i=0$ and
   $r_i<K$.
3. Track nonfinal low contacts with $r_i<(1-M)/5$ as budget stress cases; such
   records would only challenge the optional budget route, not no-shield.

## Budget Probe 2026-06-20

`tools/probe_step4_low_residual_shield.py` now reports the theorem variables
directly:

- $S_M=\max_j(r_j-e_j)$ as `shielded_max`;
- no-shield margin $S_M-K$ as `margin`;
- endpoint budget margin $r_i+S_M-(1-M)$ as `budget`;
- low-endpoint, no-shield-pass, and budget-pass flags.
- adjacent-witness certificate fields:
  `successor_one_one`, `predecessor_zero_zero`, `singleton_suffix`, or
  `not_low_endpoint`;
- adjacent witness index, adjacent margin, and the suffix/AB transition bits
  used by the local proof.

Two existing low-residual panels were rerun with the strict endpoint filter
$r_i\le0.11$:

```bash
uv run python tools/probe_step4_low_residual_shield.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --row 233,147 --cap-bits 25 --suffix-stop-deficit 32 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 \
  --delta 0.01 --delta 1.0 --max-endpoint-ridge 0.11 \
  > working_data/l5b_no_shield_budget_row233_B25_20260620.md

uv run python tools/probe_step4_low_residual_shield.py \
  working_data/integer_itinerary_shadow_phase_row317_200_B46_C48_from_supply_green_seed2026061518.csv \
  --row 317,200 --cap-bits 46 --suffix-stop-deficit 48 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 \
  --delta 0.01 --delta 1.0 --max-endpoint-ridge 0.11 \
  > working_data/l5b_no_shield_budget_row317_B46_20260620.md
```

Summary:

| panel | records | no-shield failures | budget failures | margin min/median/max | budget min/median/max |
|---|---:|---:|---:|---:|---:|
| `(233,147)`, `B=25` | `8` | `0` | `0` | `0.340132 / 0.868699 / 1.39727` | `0.709186 / 0.8085 / 0.845864` |
| `(317,200)`, `B=46` | `24` | `0` | `0` | `0.272879 / 0.836114 / 1.39935` | `0.659945 / 0.799299 / 0.853645` |

Read: the stronger budget $r_i+S_M\ge1-M$ is positive with a large margin in
these records, so it remains a useful stress diagnostic.  The theorem target
is still the exact no-shield statement $S_M>K$; the budget should only be used
as a strengthened route when its extra endpoint-position hypotheses are
available.

## D3 Adjacent-Certificate Probe Update

The low-endpoint local theorem now has an executable audit surface in
`tools/probe_step4_low_residual_shield.py`.  For each upper-contact endpoint
it records:

- `successor_one_one` when $i<N-1$ and the internal transition certifies
  $w_i=a_i=1$;
- `predecessor_zero_zero` when $i=N-1$ and the predecessor transition
  certifies $w_{i-1}=a_{i-1}=0$;
- `singleton_suffix` when $N-B=1$, which is outside the local theorem and must
  be finite/front or separately routed;
- `not_low_endpoint` for high endpoints already discharged by
  $r_i\ge K$.

Focused tests for the certificate classifier live in
`tests/test_probe_step4_low_residual_shield.py`.

The two existing low-endpoint panels were rerun at the final-scale target
$c_0=0.01$, so $K=M-f+c_0=0.11$ for the working constants
$f=0.15$, $M=0.25$:

```bash
uv run python tools/probe_step4_low_residual_shield.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --row 233,147 --cap-bits 25 --suffix-stop-deficit 32 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 \
  --delta 0.01 --max-endpoint-ridge 0.11

uv run python tools/probe_step4_low_residual_shield.py \
  working_data/integer_itinerary_shadow_phase_row317_200_B46_C48_from_supply_green_seed2026061518.csv \
  --row 317,200 --cap-bits 46 --suffix-stop-deficit 48 \
  --arc-sigma-gate 1.2 --floor-gate 0.15 --band-upper 0.25 \
  --delta 0.01 --max-endpoint-ridge 0.11
```

Summary:

| panel | records | low endpoints | adjacent failures | singletons | budget stress | adjacent margin min shown |
|---|---:|---:|---:|---:|---:|---:|
| `(233,147)`, `B=25` | `4` | `4` | `0` | `0` | `2` | `0.293582` |
| `(317,200)`, `B=46` | `12` | `12` | `0` | `0` | `12` | `0.285949` |

The budget-stress counts flag nonfinal low contacts with
$r_i<(1-M)/5$; these only challenge the optional stronger budget route.  They
do not challenge the local no-shield theorem, because each has the required
`successor_one_one` adjacent certificate and positive final-scale adjacent
margin.

Current D3 read: the local no-shield algebra is theorem-ready as a named
lemma.  The remaining D3 proof debt is only the theorem-scope hypothesis
audit: $N-B\ge2$, exact internal indexing on the chosen adjacent step,
consistent tie policy, and no singleton/front leakage.
