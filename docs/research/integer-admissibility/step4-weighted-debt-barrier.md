# Step 4 Weighted-Debt Barrier

Date: 2026-06-18

Purpose: state the current Lemma 5 / Step 4 proof structure cleanly after the
shifted-margin and coupled-gap reductions.  This note supersedes
`step4-shifted-margin-proof-attempt.md` as the short entry point for new
blackboard work; the older note remains the detailed derivation log.

Parent documents:

- `integer-admissibility-proof-outline.md`
- `step4-shifted-margin-proof-attempt.md`
- `step4-shifted-margin-falsification-spike.md`

## Theorem Target

For a dangerous forced zero-address suffix $s$ on the active half-open interval
$J=[B,N)$, write

```math
Y_j(X)=P_jX+H_j,\qquad z_j=\frac{H_j}{m_A},
```

where $m_A$ is the AB floor.  Let

```math
r_j=\frac{h_A(j)}{m_A},
\qquad
\ell_j(\eta)=\max\{f,\ r_j+f-\eta\}.
```

The Step 4 target is the shifted-margin lower bound

```math
\inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta,
```

with working constants

```math
f=0.15,\qquad M=0.25,\qquad \eta\approx1.
```

The conservative theorem-facing value should remain near $\eta=1.0$.  The
checked panels pass at $\eta=1.0$ and at $\eta=1.05$, but tight self-ridge
cases fail before $\eta=1.1$.

## Scalar Bad-Interval Form

Define

```math
\Theta_\eta(s)=\max_{j\in J}\frac{\ell_j(\eta)-z_j}{P_j},
\qquad
\Omega_M(s)=\max_{i\in J}\frac{M-z_i}{P_i}.
```

The bad interval is nonempty exactly when

```math
\Theta_\eta(s)\le\Omega_M(s).
```

Thus Lemma 5 is equivalent to the strict pullback separation

```math
\Theta_\eta(s)>\Omega_M(s).
```

This is the theorem-facing object.  Fixed ridge levels, support spread, and
expanded basins are useful diagnostics, but they are not the clean target.

## Endpoint Reduction

Let $i_*$ be an upper-pullback maximizer:

```math
i_*\in\arg\max_{i\in J}\frac{M-z_i}{P_i}.
```

Set

```math
X_*=\Omega_M(s)
```

and define the endpoint ceiling field

```math
C(j)=z_j+P_jX_*.
```

Then

```math
C(j)\ge M,\qquad C(i_*)=M.
```

Therefore the floor branch cannot certify the endpoint maximizer.  Lemma 5
reduces to the pure ridge-return statement

```math
\exists j\in J:\qquad r_j>\eta-f+C(j).
```

Equivalently, with

```math
A_j=1+r_j,\qquad G(j)=A_j-C(j),\qquad \Lambda=1+\eta-f,
```

the certificate is simply

```math
\exists j\in J:\qquad G(j)>\Lambda.
```

For $f=0.15,\eta=1.0$, the barrier is $\Lambda=1.85$.

The self-ridge case is

```math
G(i_*)=1+r_{i_*}-M>\Lambda,
```

or

```math
r_{i_*}>\eta+M-f.
```

Only endpoint maximizers below this self-ridge threshold need a nonlocal
argument.

## Adjusted Ridge-Envelope Form

The endpoint condition can also be stated without chronological language.  Set

```math
F(t)=\max_{j\in J}\{A_j-z_j-P_jt\}.
```

Since $C(j)=z_j+P_j\Omega_M(s)$, the endpoint certificate is exactly

```math
F(\Omega_M(s))>\Lambda.
```

Equivalently, with the upper-band pullback grid

```math
t_i=\frac{M-z_i}{P_i},
```

the continuum endpoint no-gap target is

```math
\{t_i:i\in J\}\cap\{t:F(t)\le\Lambda\}=\varnothing.
```

This may be the cleanest theorem coordinate.  The weighted-debt identity then
explains what an envelope valley would require dynamically: every
envelope-relevant AB peak must be shielded by weighted negative mismatch debt.

## Forbidden-Intersection View

The adjusted envelope form suggests a slightly cleaner organizing theorem than
any one chronological shielding story:

```text
integer-admissible suffix transducer
  intersects
endpoint low-envelope tropical bad cell
= empty.
```

More explicitly, augment a forced suffix state by quotient-orbit data, endpoint
pullback cell, AB phase cell, active envelope ridge set, and coarse weighted
debt balance.  The theorem-facing claim is then:

```text
Every accepted zero-address / low-entry suffix state avoids the low sublevel
cells of the AB adjusted ridge envelope.
```

In this view the three current mechanisms are diagnostics of the same
forbidden intersection:

- self-ridge constants rule out endpoint cells whose AB height is already high;
- nonlocal envelope no-gap rules out low cells by another active ridge;
- weighted debt explains what a bad cell would force dynamically if the first
  two checks did not immediately certify it.

This framing is useful because it does not require the final proof to privilege
one witness transition.  A finite max-plus or support-function certificate over
the augmented states may be more natural than a single closed-form mismatch
lemma.

## Coupled-Gap Recurrence

Let $a_k$ be the AB bit and $w_k$ the forced suffix bit.  The AB coordinate
$A_j$ and ceiling coordinate $C(j)$ obey the same parity affine maps but with
different bits.  Hence

```math
G(k+1)=\alpha_kG(k)+\sigma_k\left(C(k)+\frac{1}{2m_A}\right),
```

where

```math
\alpha_k=
\begin{cases}
1/2,&a_k=0,\\
3/2,&a_k=1,
\end{cases}
```

and

```math
\sigma_k
=
\mathbf 1_{\{a_k=1,w_k=0\}}
-
\mathbf 1_{\{a_k=0,w_k=1\}}.
```

Agreement steps evolve $G$ homogeneously.  AB-one/suffix-zero mismatches inject
positive gap; AB-zero/suffix-one mismatches inject negative gap.

## Exact Weighted-Debt Identity

For $p<q$, define the AB multiplier

```math
P^A_{p,q}=\prod_{k=p}^{q-1}\alpha_k.
```

Variation of constants gives the exact identity

```math
G(q)
=
P^A_{p,q}G(p)
+
\sum_{\substack{p\le k<q\\ \sigma_k=1}}
P^A_{k+1,q}\left(C(k)+\frac{1}{2m_A}\right)
-
\sum_{\substack{p\le k<q\\ \sigma_k=-1}}
P^A_{k+1,q}\left(C(k)+\frac{1}{2m_A}\right).
```

Therefore, if no certificate occurs at $q$, then the negative mismatch debt
before $q$ must satisfy

```math
\sum_{\substack{p\le k<q\\ \sigma_k=-1}}
P^A_{k+1,q}\left(C(k)+\frac{1}{2m_A}\right)
\ge
P^A_{p,q}G(p)
+
\sum_{\substack{p\le k<q\\ \sigma_k=1}}
P^A_{k+1,q}\left(C(k)+\frac{1}{2m_A}\right)
-
\Lambda.
```

This is the clean local barrier.  It replaces the weaker heuristic based on
unweighted mismatch depth.  A single early AB-zero/suffix-one mismatch can
carry large future weight, so an unweighted depth lemma is false without extra
delay or weight-control hypotheses.

## What Remains Open

The local algebra is now closed, but it does not by itself prove Lemma 5.  The
recurrence admits the following formal shielding schedule:

```text
borrow: place AB-zero/suffix-one mismatches before useful AB peaks;
shield: let the following AB multiplier suppress the coupled gap;
repay: place AB-one/suffix-zero mismatches after the peak.
```

This can preserve total mismatch balance while keeping weighted debt negative
at each useful peak.  The remaining theorem debt is therefore:

**No-indefinite-shielding lemma.**  A large dangerous forced zero-address
suffix cannot realize the weighted borrow/repay schedule needed to keep
$G(j)\le\Lambda$ for every AB ridge return.

This lemma must use at least one global input beyond the recurrence:

- prefix discrepancy relative to the AB/mechanical word;
- zero-address / parity-cylinder rigidity;
- fixed quotient-orbit constraints from $q_B=r_2(s)$;
- or a discrete-amplitude restriction if the continuum statement fails.

## Three-Part Proof Split

The current proof should be split into three explicit pieces.

**Part 1: self-ridge constants.**  If the endpoint maximizer satisfies

```math
r_{i_*}>\eta+M-f,
```

then $G(i_*)>\Lambda$ and Lemma 5 holds for this suffix.  This branch is a
constant-calibration problem for AB endpoint phases, not a weighted-debt
problem.

**Part 2: nonlocal envelope no-gap.**  If the self-ridge inequality fails,
then prove directly that the endpoint pullback cannot lie in a low adjusted
ridge-envelope valley:

```math
F(\Omega_M(s))>\Lambda.
```

This is the clean theorem coordinate for nonlocal witnesses.  It avoids
committing too early to a particular chronological explanation.

**Part 3: delayed-compensation contradiction.**  If a nonlocal envelope valley
is assumed, use the weighted-debt identity to extract a required borrow/repay
schedule.  Then show that schedule is incompatible with prefix discrepancy,
quotient/amplitude constraints, or the discrete low-prefix amplitude grid.

In short:

```text
self-ridge constants
or nonlocal envelope no-gap
or weighted-debt shielding forces a global contradiction.
```

## Current Evidence

The reproduced panels at $f=0.15,M=0.25,\eta=1.0$ show:

| row/cap | records | self/nonlocal | margin min/median/max | self margin min/median/max | nonlocal gain min/median/max | borrow depth min/median/max |
|---|---:|---:|---:|---:|---:|---:|
| `(233,147)`, `B=24` | `11` | `0/11` | `0.340/0.512/0.744` | `-1.081/-0.810/0.077` | `0.667/1.322/1.421` | `0/4/5` |
| `(233,147)`, `B=25` | `29` | `4/25` | `0.096/0.544/0.803` | `-1.081/-0.165/0.803` | `0.018/1.115/1.473` | `0/4/6` |
| `(317,200)`, `B=46` | `78` | `18/60` | `0.051/0.545/0.788` | `-1.086/-0.397/0.788` | `0.165/1.103/1.464` | `0/2/6` |

Eta-critical checks:

| row/cap | $\eta$ | bad intervals | worst margin |
|---|---:|---:|---:|
| `(233,147)`, `B=25` | `1.05` | `0` | `0.046` |
| `(233,147)`, `B=25` | `1.10` | `3` | `-0.004` |
| `(317,200)`, `B=46` | `1.05` | `0` | `0.001` |
| `(317,200)`, `B=46` | `1.08` | `4` | `-0.029` |

The self/nonlocal split at $\eta=1.05$ is more informative:

| row/cap | self/nonlocal | overall margin | self margin | nonlocal margin |
|---|---:|---:|---:|---:|
| `(233,147)`, `B=25` | `4/25` | `0.046/0.494/0.753` | `-1.131/-0.215/0.753` | `0.046/0.462/0.721` |
| `(317,200)`, `B=46` | `18/60` | `0.001/0.495/0.738` | `-1.136/-0.447/0.738` | `0.223/0.496/0.707` |

Thus the row $(317,200)$ near-failure at $\eta=1.05$ is entirely a self-ridge
constant issue; its nonlocal certificates still have substantial slack.

`tools/probe_step4_three_branch.py` reports the proof split directly.  Its
branch label `self` means "self-ridge already certifies," even when a nonlocal
witness is slightly stronger.

At $\eta=1.05$:

| row/cap | self-capable / nonlocal / fail | self margin | nonlocal margin | envelope margin | delayed-compensation read |
|---|---:|---:|---:|---:|---|
| `(233,147)`, `B=25` | `12/17/0` | `-1.131/-0.215/0.753` | `0.046/0.399/0.721` | `0.046/0.494/0.753` | nonlocal recovery-minus-next-ridge `-2/21/71`; no no-ridge cases |
| `(317,200)`, `B=46` | `30/48/0` | `-1.136/-0.447/0.738` | `-0.020/0.439/0.707` | `0.001/0.495/0.738` | nonlocal recovery-minus-next-ridge `-1/3/68`; `2` no-ridge cases |

The row $(317,200)$ records with nonlocal margin below zero are still
self-capable; the envelope margin remains positive because Part 1 certifies
them.  This confirms that the split is doing real work: the tightest constant
cases should not be forced through the nonlocal weighted-debt branch.

Phase-null checks, where the AB ridge profile is cyclically shifted against
fixed suffix quotient/multiplier data:

| row/cap | shifts | bad shifts | actual shift | shift min-gap profile |
|---|---:|---:|---:|---:|
| `(233,147)`, `B=24` | `233` | `3` | `bad=0`, gap `52699.090/88137.822/341776.602` | `-27369.870/61828.505/155768.463` |
| `(317,200)`, `B=46` | `317` | `40` | `bad=0`, gap `5047.129/207060.840/6827901.704` | `-6124.676/2843.118/6927.901` |

This says the barrier is phase-sensitive but not a knife-edge coincidence.
Some cyclic AB phases fail, so a pure ridge-density proof is too weak.  Most
cyclic AB phases pass, so the actual AB phase is not uniquely miraculous.  The
right target is a phase-compatibility theorem for forced zero-address suffixes.

## Next Blackboard Explorations

1. **Forbidden Envelope Cell Classification.**  Start from the low-envelope
   cell, not from a witness story.  For each near-tight or bad endpoint,
   record:

   ```text
   endpoint i, pullback t_i, active ridge face(s), adjacent envelope
   breakpoints, suffix phase, quotient scale, and admissible amplitude status.
   ```

   Then ask which structural constraint excludes that exact cell.  This is the
   most economical way to keep phase, debt, and discrete-amplitude arguments
   attached to one theorem object.

2. **Phase-Compatible Ridge Return.**  The phase-null data suggests a
   Christoffel/circular-balance lemma, but not a pure ridge-density lemma.  Bad
   cyclic AB shifts exist, so density alone is false; most shifts pass, so the
   actual phase is not a unique accident.  The plausible statement is:

   ```text
   forced zero-address endpoint phases cannot occupy the bad Christoffel
   conjugacy classes where all useful AB ridge returns lie under high ceiling
   excursions.
   ```

   In formulas, if no witness exists then every useful ridge phase satisfies

   ```math
   C(j)-M\ge r_j-(\eta+M-f).
   ```

   For the working constants this is roughly $C(j)-M\ge r_j-1.10$.  A
   counterexample must circularly order endpoint troughs and high AB ridge
   factors so that each such ridge is met only after enough ceiling excursion
   has accumulated.  The next falsification scalar is

   ```math
   \Delta_{\text{phase}}(e)
   =
   \min_{j:\ r_j>\eta+M-f}
   \{C(j)-M-[r_j-(\eta+M-f)]\}.
   ```

   Bad phase classes have $\Delta_{\text{phase}}\ge0$; admissible phases should
   force $\Delta_{\text{phase}}<0$.

3. **Peak-Rent Exhaustion.**  For useful AB peak intervals $q<r$, define
   $S(q)=\Lambda-G(q)$.  The recurrence gives

   ```math
   S(r)
   =
   (1-P^A_{q,r})\Lambda
   +
   P^A_{q,r}S(q)
   +
   D^-_{q,r}
   -
   D^+_{q,r}.
   ```

   If $P^A_{q,r}>1$ and no certificate occurs at $r$, then the interval must
   pay the peak rent

   ```math
   D^-_{q,r}-D^+_{q,r}
   \ge
   (P^A_{q,r}-1)\Lambda-P^A_{q,r}S(q).
   ```

   This is sharper than a raw mismatch-depth lemma.  Indefinite shielding must
   either distribute debt across many negative mismatches, suggesting a prefix
   discrepancy contradiction, or concentrate debt in stable dominant borrows,
   suggesting a phase/quotient compatibility contradiction.

4. **Weighted Debt Prefix Bound.**  Try to prove a bound on the normalized
   weighted walk

   ```math
   H(q)=G(p)+
   \sum_{k=p}^{q-1}
   \frac{\sigma_k(C(k)+1/(2m_A))}{P^A_{p,k+1}}.
   ```

   The target is not unweighted depth, but a bound on how long $H$ can remain
   below the moving barrier $\Lambda/P^A_{p,q}$ under zero-address constraints.

5. **Delayed Compensation Obstruction.**  Formalize what it means to repay
   negative debt "after the peak" and test whether quotient rigidity forces
   repayment before another useful AB peak.

6. **Endpoint Self-Ridge Constants.**  The tightest eta failures are
   self-ridge cases.  Separate the constant problem

   ```math
   r_{i_*}>\eta+M-f
   ```

   from the nonlocal weighted-debt problem.  A theorem with slightly smaller
   $\eta$ may have a cleaner self-ridge branch.

7. **Discrete-Amplitude Fallback.**  If continuum bad intervals survive under
   adversarial phase or constants, restrict $X_B-q_B$ to amplitudes generated
   by valid low-address prefixes and re-state Lemma 5 on that grid.

## Current Recommendation

The next active round should start with the self-ridge/nonlocal split and then
move to delayed compensation:

1. Prove or calibrate a conservative self-ridge constants lemma for
   $r_{i_*}>\eta+M-f$ with $\eta$ near `1.0`.
2. Treat the nonlocal branch through the adjusted ridge-envelope no-gap form
   $F(\Omega_M)>\Lambda$.
3. Use the weighted-debt identity only after an envelope valley is assumed, to
   extract the required borrow/repay schedule.
4. Try to convert that schedule into either a prefix-discrepancy excursion or
   a quotient/amplitude exclusion.  Zero-address rigidity alone is probably
   too weak, since a free balanced word can schedule weighted debt adversarially.

## Probe Development Track

The next probes should stay diagnostic, not broad.

**A. Phase bad-shift diagnostics.**  Extend the phase-null work by recording,
for each bad cyclic AB shift:

- bad shift value;
- endpoint maximizer $i_*$ and lower/upper witnesses;
- endpoint phase relative to AB active wells;
- the quotient scale $q_{i_*}/m_A$ and $q_j/m_A$;
- whether the same bad shift recurs across starts or rows.

Decision criterion:

```text
promising if bad shifts form a small phase class excluded by forced suffix
invariants; weak if actual forced suffixes can occupy the same bad-shift class.
```

**B. Delayed-compensation probe.**  For near-tight nonlocal records, measure
the gap between deepest negative borrow, first later useful AB ridge, and
recovery to zero mismatch balance.  The first implementation is
`tools/probe_step4_three_branch.py`.

Decision criterion:

```text
promising if near-tight actual records force repayment before another useful
AB ridge can be skipped; weak if borrow-before-peak and repay-after-peak can
persist without a subsequent forced violation.
```

A sharper ledger should record, for each useful ridge $q$ under the assumed
bad envelope cell:

- $G(q)-\Lambda$;
- raw self-ridge slack $A(q)-M-\Lambda$;
- ceiling excursion $C(q)-M$;
- positive and negative weighted debt $D^+_{p,q},D^-_{p,q}$;
- shield surplus

  ```math
  S_{p,q}
  =
  D^-_{p,q}-D^+_{p,q}-P^A_{p,q}G(p)+\Lambda;
  ```

- dominant negative-borrow index, borrow age, and weighted concentration
  $\max W^-_k/D^-_{p,q}$;
- mismatch balance at $q$, minimum prior balance, first later useful ridge, and
  first balance recovery.

This turns "delayed compensation" into a falsifiable statement: if all useful
ridges are shielded, the ledger should expose either a persistent quotient
orbit anomaly or a repeated forced skip of high-frequency AB ridge phases.

**C. Weighted-prefix falsification.**  Compute the normalized weighted walk

```math
H(q)=G(p)+
\sum_{k=p}^{q-1}
\frac{\sigma_k(C(k)+1/(2m_A))}{P^A_{p,k+1}}.
```

This is a falsification probe, not yet the main lemma.  If one early
high-weight negative mismatch explains shielding, the proof must use delayed
compensation or phase compatibility rather than a raw weighted-prefix lower
bound.

For near-tight records, dump the prefix-time trace of $H(q)$ together with the
moving barrier $\Lambda/P^A_{p,q}$, AB ridge height, active-ridge flag,
mismatch balance, deepest borrow, and first later useful ridge.  The useful
test is not whether $H$ is always large; it is whether shielded lows have a
uniform local obstruction when viewed at the right AB multiplier scale.

**D. Discrete-amplitude fallback.**  Only apply
`tools/probe_step4_discrete_tail_admissibility.py` to continuum-bad or
near-bad records.  The fallback becomes attractive if continuum envelope gaps
exist but the valid low-prefix amplitude grid avoids them with stable margin.

For a fixed forced suffix $s$, keep $q_B=r_2(s)$ fixed and write the entrance
amplitude as

```math
A=X_B-q_B,\qquad Y_j(A)=q_j+P_jA.
```

The exact shifted-margin bad amplitude interval is

```math
\mathcal B_\eta(s)
= [\Theta^A_\eta(s),\Omega^A_M(s)],
```

where

```math
\Theta^A_\eta(s)
=
\max_{j\in J}
\frac{\max\{fm_A,\ h_A(j)+(f-\eta)m_A\}-q_j}{P_j},
\qquad
\Omega^A_M(s)
=
\max_{i\in J}
\frac{Mm_A-q_i}{P_i}.
```

The fallback should test this exact bad interval

```math
\mathcal A_B(s)\cap\mathcal B_\eta(s)=\varnothing,
```

where $\mathcal A_B(s)$ is the accepted low-prefix amplitude set attached to
the suffix.  For a full-row closure this amplitude is

```math
A
=
\frac{\rho_B(w)}{2^n-3^u}-q_B
=
\frac{\rho_B(w)-q_B(2^n-3^u)}{2^n-3^u}.
```

This keeps the continuum and discrete claims separate.  If the continuum lemma
fails only on fake amplitudes, the discrete bad-cell avoidance lemma may still
be the right large-row theorem.

**E. Phase bad-record dump.**  Extend `tools/probe_step4_ab_phase_null.py` with
a per-bad-record CSV.  For each bad `(shift,start)` record, keep the endpoint,
lower witness, upper witness, AB phases, quotient scales $q/m_A$, suffix and
shifted-AB local words, and endpoint multipliers.  This should answer whether
bad shifts form a small Christoffel/circular-balance phase class that actual
forced suffixes cannot occupy.

## Probe Update: Envelope Cells And Peak Rent

Date: 2026-06-18

Two additional diagnostic probes now support the forbidden-cell framing.

`tools/probe_step4_bad_interval.py --dump-cells` writes active low-envelope
cell data: endpoint/lower witnesses, cell width, active face counts, ridge vs
floor lower-face type, phases, quotient scales, multipliers, and AB heights.

Near-critical runs:

```bash
uv run python tools/probe_step4_bad_interval.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv \
  --row 233,147 --cap-bits 25 --eta 1.10 \
  --dump-cells working_data/step4_envelope_cells_row233_B25_eta110.csv

uv run python tools/probe_step4_bad_interval.py \
  working_data/integer_itinerary_shadow_phase_row317_200_B46_C48_from_supply_green_seed2026061518.csv \
  --row 317,200 --cap-bits 46 --suffix-stop-deficit 48 --eta 1.08 \
  --dump-cells working_data/step4_envelope_cells_row317_B46_C48_eta108.csv
```

The continuum bad cells are highly structured:

| panel | bad records | active bad cell |
|---|---:|---|
| `(233,147)`, `B=25`, $\eta=1.10$ | `3` | starts `30130660..30130662`, lower/upper witnesses `134 -> 199`, ridge-driven lower face, margin `-0.0044667` |
| `(317,200)`, `B=46`, `C48`, $\eta=1.08$ | `4` | starts `7180567582`, `7180567591` duplicated in source, lower/upper witnesses `113 -> 264`, ridge-driven lower face, margin `-0.0289973` |

Thus the near-failures are not diffuse.  They reduce to specific ridge-driven
low-envelope cells with one active lower face and one active upper face.  This
strengthens the case for proving exclusion cell-by-cell.

`tools/probe_step4_peak_rent.py` writes a consecutive-useful-ridge ledger with
$S(q)=\Lambda-G(q)$, $P^A_{q,r}$, required rent, paid rent, dominant borrow,
borrow age, concentration $\kappa$, and mismatch recovery.

Near-critical filtered summaries:

| panel | intervals | positive-rent | shielded positive-rent | dominant $\kappa\ge0.75$ |
|---|---:|---:|---:|---:|
| `(233,147)`, `B=25`, $\eta=1.10$ | `1363` | `72` | `34` | `891` |
| `(317,200)`, `B=46`, `C48`, $\eta=1.08$ | `4914` | `279` | `179` | `3158` |

The shielded positive-rent intervals with smallest surplus are almost all
single dominant-borrow events:

```text
P_AB = 1.125, one AB-zero/suffix-one borrow, borrow age 3,
kappa = 1.0, balance remains -1, no recovery inside the interval.
```

This suggests the first blackboard target should not be a broad distributed
debt theorem.  The sharper target is a repeated one-borrow skip obstruction:
dangerous zero-address suffixes cannot keep placing isolated negative
mismatches immediately before useful AB ridge returns often enough, at the
right quotient scales and phases, to shield every bad cell.

## Spike: Lemma 5 Case Split By Endpoint Height

Date: 2026-06-18

This is not a replacement for Lemma 5.  It is a case split inside the Lemma 5
proof obligation, using the centered-stability hypothesis already supplied by
Lemma 1.  The broad shifted-margin statement may be stronger than needed for
the final contradiction, but Step 4 still needs a theorem that rules out
shifted-margin bad cells compatible with the dangerous class.

The useful dichotomy is:

```text
shifted-margin bad cell
  -> low floor or fixed-size centered AB defect.
```

This is plausible because the cycle-dangerous class from Lemma 1 is much
smaller than the broad Step 4 probe class:

```math
m(w)\ge f m_A,\qquad G_A^-(w)\le C_{\text{AB}}/n.
```

For a suffix coordinate $Y_j(X)$ and a realized word with floor $m(w)\ge f m_A$,
the centered defect satisfies, for every suffix index $j$,

```math
G_A^-(w)
\ge
\frac{h_A(j)}{m_A}
-
\frac{Y_j(X)-m(w)}{m_A}
\ge
r_j+f-\frac{Y_j(X)}{m_A}.
```

Thus the shifted margin $\mu_s(X;f)$ is itself a lower bound for $G_A^-(w)$.
The unrestricted Lemma 5 formulation tries to show $\mu_s(X;f)\ge\eta\approx1$
everywhere in $I_s(f,M)$.  In the final contradiction with Lemma 1, a fixed
positive lower bound is already enough:

```math
\mu_s(X;f)\ge c_0>0
```

inside any cell that can contain an actual cycle amplitude, because
$c_0\gg C_{\text{AB}}/n$ for large rows.

There is an immediate endpoint certificate.  Let $i_*$ be the upper-pullback
endpoint of a bad cell, so $Y_{i_*}(\Omega_M)=M m_A$.  If the actual amplitude
lies at that endpoint, or more generally if $Y_{i_*}(X)\le M m_A$, then

```math
G_A^-(w)
\ge
r_{i_*}+f-M.
```

Therefore any candidate bad cell whose upper endpoint has

```math
r_{i_*}\ge M-f+c_0
```

is incompatible with the Lemma 1 dangerous cell for all sufficiently large
rows.  With the working constants $M-f=0.10$, even very modest endpoint AB
height gives a fixed defect.

The observed stress bad cells are of exactly this type:

| panel | bad cell | upper endpoint height $r_{i_*}$ | endpoint centered lower bound $r_{i_*}+f-M$ |
|---|---|---:|---:|
| `(233,147)`, `B=25`, $\eta=1.10$ | `134 -> 199` | `1.177` | `1.077` |
| `(317,200)`, `B=46`, `C48`, $\eta=1.08$ | `113 -> 264` | `1.151` | `1.051` |

These constants are far above the AB-stability scale $C_{\text{AB}}/n$.
Consistently, the centered-defect probe gives large observed values:

| panel | bad starts | observed $nG_A^-$ |
|---|---:|---:|
| `(233,147)`, `B=25` | `30130660..30130662` | about `381` |
| `(317,200)`, `B=46`, `C48` | `7180567582`, `7180567591` | about `575` |

Centered-defect gates confirm the separation.  In the B25 panel no records
survive $nG_A^-\le300`; bad cells appear only around $nG_A^-\le400$.  In the
row-317 panel no records survive $nG_A^-\le300`; the bad cells appear only by
$nG_A^-\le600$.

### Residual Case

The case split is not free.  The endpoint argument leaves a narrow residual
case:

```math
r_{i_*}<M-f+c_0.
```

That is, any bad-cell upper endpoint compatible with Lemma 1 must lie in a very
low AB basin.  Only in this endpoint-near-well case does the endpoint
centered-defect discharge fail.  The mechanical Step 4 route is still needed
precisely for this residual case:

```text
low endpoint ridge
  -> phase / quotient / peak-rent no-gap argument.
```

This is a smaller target than proving no bad cells for all broad suffixes, but
it is still Lemma 5 work.  The next proof-facing formulation should therefore
be:

**High-Endpoint Discharge.**  Fix constants $f,M,c_0$ with $0<c_0\ll1$.  If a
forced zero-address suffix has $m(w)\ge f m_A$ and contains a shifted-margin
bad cell whose upper endpoint satisfies $r_{i_*}\ge M-f+c_0$, then every actual
amplitude in that cell has $G_A^-(w)\ge c_0$ and is incompatible with the
Lemma 1 bound $G_A^-(w)\le C_{\text{AB}}/n$ for all sufficiently large rows.

**Remaining Lemma 5 debt.**  Prove that residual endpoint-near-well cells are
empty in the dangerous class, using the existing phase/rent mechanics or a
simplification of them.

### Residual Mechanical Subproblem

After the endpoint centered-defect discharge, the mechanical Step 4 target
should be narrowed to:

```math
r_{i_*}\le R_0,
```

where $R_0=M-f+c_0$ is the largest endpoint ridge height not already excluded
by AB-centered stability.  In this endpoint-low regime the bad-cell no-gap
claim becomes:

```text
low endpoint ridge + forced zero-address suffix + upper-band endpoint
  -> adjusted ridge-envelope no-gap.
```

Empirically, this residual regime is already clean in the stress panels.  Using
`tools/probe_step4_bad_interval.py --max-endpoint-ridge`:

| panel | endpoint ridge filter | records | bad intervals | worst margin |
|---|---:|---:|---:|---:|
| `(233,147)`, `B=25`, $\eta=1.10$ | `<=0.11` | `4` | `0` | `0.240` |
| `(233,147)`, `B=25`, $\eta=1.10$ | `<=0.60` | `13` | `0` | `0.079` |
| `(233,147)`, `B=25`, $\eta=1.10$ | `<=1.00` | `16` | `0` | `0.079` |
| `(233,147)`, `B=25`, $\eta=1.10$ | `<=1.20` | `21` | `3` | `-0.004` |
| `(317,200)`, `B=46`, `C48`, $\eta=1.08$ | `<=0.11` | `12` | `0` | `0.193` |
| `(317,200)`, `B=46`, `C48`, $\eta=1.08$ | `<=0.60` | `30` | `0` | `0.193` |
| `(317,200)`, `B=46`, `C48`, $\eta=1.08$ | `<=1.00` | `46` | `0` | `0.193` |
| `(317,200)`, `B=46`, `C48`, $\eta=1.08$ | `<=1.20` | `57` | `4` | `-0.029` |

The stress bad cells enter only after the endpoint ridge threshold passes
about `1.15`.  Therefore the residual mechanical sublemma does not need to
handle the observed bad cells at all; those are high-endpoint cells discharged
by fixed centered defect.  The remaining Lemma 5 question is whether a
low-endpoint cell can ever be bad.  Current evidence says no, with substantial
margin.

This gives a cleaner two-track proof split:

1. **High endpoint:** $r_{i_*}>R_0$ gives fixed centered defect, contradicting
   Lemma 1 for large rows.
2. **Low endpoint:** prove the restricted adjusted-envelope no-gap lemma.
   This is the remaining mechanical Lemma 5 subproblem.
