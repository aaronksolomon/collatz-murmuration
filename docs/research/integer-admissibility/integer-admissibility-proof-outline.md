# Integer Admissibility Proof Outline

Date: 2026-06-18

Purpose: theorem-facing outline for the integer cycle admissibility bound
program.  This is not a completed proof.  It records the current best proof
path, the status of each required lemma, and the remaining proof debts.

**Working note.**  As of 2026-06-18 this file is also serving as a proof
exploration ledger.  It contains some development artifacts around Lemma 5 /
Step 4, especially the Lemma 5B upper-contact residual.  Treat it as the
current map of the proof state, not as final theorem prose.

This is the current entry point for the proof push.  It is intended to be
readable without the append logs, but it still treats several statements as
open theorem debts.

Related source notes:

- `integer-admissibility-exact-lemmas.md` collects the stable exact algebra
  as E1-E7: triangular address, zero-tail itinerary, suffix residue, affine
  suffix, global shadow with the integer-cycle lift corollary, pullback fence,
  and witness-damage lemmas.
- `step4-lemma5b-endpoint-separation-spike.md` is the active Lemma 5B
  workspace after the endpoint-only collapse: high-endpoint discharge,
  low-endpoint residual shielding, and the next exact bad-cell admissibility
  join.
- `step3-closure-cocycle-proof-sequence.md` gives the parent Step 3
  low-entry / triangular-address lemma sequence.
- `step3-low-entry-barrier-hypothesis.md` isolates the current Lemma 2B spike:
  low entry is not automatic for generic AB-like words, but actual cycle
  supply now appears to run through AB minimax upper scale, cap scale, and the
  residue-lift identity.
- `step3-integer-itinerary-ab-mismatch-spike.md` isolates the hard bridge:
  why a long integer-itinerary suffix damages AB-like lower-envelope geometry.
- `step3-centered-envelope-working-log.md` is the append-style record of the
  centered-envelope and Step 4 probe work.  It contains the detailed command
  trail behind the shifted-margin formulation.
- `archive/integer-admissibility-program-status-2026-06-17.md` is a dated
  status snapshot from just before the final shifted-margin simplification.
  Use it as historical orientation only.

Main supporting tools and data:

- `tools/probe_integer_itinerary_shadow_phase.py`: generates the forced-suffix
  / centered-envelope CSV records.
- `tools/analyze_shadow_phase_separation.py`: summarizes shadow/AB phase,
  floor, and centered-defect gates.
- `tools/certify_integer_itinerary_shadow_identity.py`: symbolic certificate
  for the zero-address quotient reduction and the shared affine suffix
  identity.
- `tools/certify_step4_lower_hull.py`: reconstructs selected starts and
  certifies lower-hull ridge intervals.
- `tools/probe_step4_shifted_margin.py`: computes the current Step 4 object
  $\mu_s(X;f)$ over actual starts and admissible suffix bands.
- `tools/probe_step4_bad_interval.py`: computes the scalar
  $\Theta_\eta-\Omega_M$ bad-interval barrier.
- `tools/probe_step4_ceiling_fields.py`: classifies one-witness ceiling
  certificates and fixed ridge-level failures.
- `tools/probe_step4_mismatch_pressure.py`: reports endpoint coupled-gap
  witnesses and ordered mismatch borrow/recovery diagnostics.
- `tools/probe_step4_weighted_debt.py`: verifies the exact weighted
  variation-of-constants debt identity for the coupled gap.
- `tools/probe_high_suffix_escape.py`: scores exact low-entry records in the
  global integer-shadow / pullback-threshold coordinates.
- `tools/probe_step4_ab_phase_null.py`: cyclically shifts the AB ridge profile
  against fixed suffix data to test phase sensitivity of the barrier.
- `tools/probe_step4_discrete_tail_admissibility.py`: checks whether fake
  continuum tail amplitudes are realized by same-suffix low-address prefixes.
- Key row data currently lives in `working_data/`, especially
  `integer_itinerary_shadow_phase_row233_147_B24_C32_step4_delta_ridge.csv`,
  `integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv`,
  and the related centered/shadow-phase CSVs.

Earlier detailed logs:

- `archive/integer-admissibility-program-status-2026-06-17.md`
- `step3-closure-cocycle-proof-sequence.md`
- `step3-closure-cocycle-probe-log.md`
- `step3-integer-itinerary-ab-mismatch-spike.md`
- `step3-centered-envelope-working-log.md`

## Executive Shape

The current proof route should now be read as a coupled dynamical spine, not a
set of independent local lemmas:

```text
integer cycle candidate
  -> AB-centered stability and high-floor dangerous cell
  -> global AB lower fence for every coordinate
  -> AB-minimax low-entry / integer-contact shadow for fixed linear caps
  -> exact shadow identity X_{j+t}=q_t+A_t E
  -> global pullback threshold Theta_all
  -> either the available correction E is too small and centered damage occurs,
     or an upper-contact / high-suffix branch must be dispatched
  -> Step 4 shifted-margin exploitation when a suffix upper gate appears
  -> fixed-size centered AB defect
  -> contradiction to AB-centered stability.
```

The Step 4 relation has sharpened substantially.  The current target is not a
split by suffix-minimum phase and not a preselected high-ridge/tau certificate.
It is a single convex shifted-hull lower bound inside the upper-contact branch.
The larger Step 3 target is the global pullback obstruction: a low-entry
integer shadow should require more homogeneous correction than an exact or
near-cycle can supply.

## What Is Already Exact

Several pieces that can look like open gaps in a high-level outline are no
longer empirical guesses.  They should be treated as exact algebra once their
notation is polished.  Formal statements and proofs are now collected in
`integer-admissibility-exact-lemmas.md` as E1-E7.

1. **E1/E2.**  Low triangular address on a suffix is exactly the same as an ordinary
   accelerated integer itinerary for the triangular quotient on that suffix.
   If

   ```math
   R=\sum_{t=0}^{n-1}\ell_t2^t
   ```

   and $R<2^B$, then $\ell_t=0$ for all $t\ge B$.  On every such index the
   triangular quotient update has no high-address correction term, so it is
   just the parity branch

   ```math
   q_{t+1}=C_{w_t}(q_t).
   ```

2. **E3.**  A fixed length-$L$ suffix $s=w_B\cdots w_{N-1}$ fixes one residue class for
   the entrance quotient:

   ```math
   q_B\equiv r_2(s)\pmod{2^L}.
   ```

   Therefore, once an independent growth bound gives $0<q_B<2^L$, the entrance
   quotient is not a free parameter:

   ```math
   q_B=r_2(s).
   ```

   This is the algebraic reason the fake continuum degrees of freedom seen in
   some interval probes should be treated cautiously.

3. **E4.**  On the same zero-address suffix, both the coordinate profile and the
   integer quotient profile have the same affine recurrence:

   ```math
   X_{B+t}=P_tX_B+H_t,\qquad q_{B+t}=P_tq_B+H_t.
   ```

   Hence the entrance error propagates by the homogeneous factor:

   ```math
   X_{B+t}-q_{B+t}=P_t(X_B-q_B).
   ```

4. **E7.**  The shifted-margin implication is already closed.  If $m(w)\ge f m_A$, then
   every suffix coordinate satisfies

   ```math
   \frac{h_w(j)}{m_A}
   \le
   \frac{Y_j(X_B)}{m_A}-f,
   ```

   so the shifted-hull lower bound immediately gives centered damage.

5. **E5.**  The full rooted least-residue shadow has an exact one-parameter
   form.  For a rooted contact $R_j$, put

   ```math
   \lambda=\frac{3^u}{2^n},
   \qquad
   \delta=1-\lambda,
   \qquad
   \Delta_j=T_j(R_j)-R_j,
   \qquad
   E=\frac{\Delta_j}{\delta}.
   ```

   If $q_t$ is the ordinary integer shadow started from $R_j$ and
   $A_t=\prod_{m<t}a_{w_{j+m}}$, then for every coordinate

   ```math
   X_{j+t}=q_t+A_tE.
   ```

   Thus the suffix affine identity is one window of a global shadow identity.
   For an actual integer cycle value in this parity cylinder,

   ```math
   X_j=R_j+2^n k_j,\qquad E=2^n k_j.
   ```

   Hence $E=0$ is a lift-zero conclusion, not automatic from exactness.  If
   an upper-scale theorem gives $0<X_j<2^B\le2^n$ at some root, then
   $k_j=0$ and $R_j=X_j<2^B$, so low entry is supplied.

6. **E6.**  Lemma 1 turns into a global pullback lower fence.  If
   $m(w)\ge f m_A$ and $G_A^-(w)\le\varepsilon$, then every coordinate must
   satisfy

   ```math
   q_t+A_tE
   \ge
   f m_A+h_A(j+t)-\varepsilon m_A.
   ```

   Equivalently, the homogeneous correction must obey

   ```math
   E\ge
   \Theta_{\text{all}}(f,\varepsilon)
   :=
   \max_{0\le t<n}
   \frac{
     (f+h_A(j+t)/m_A-\varepsilon)m_A-q_t
   }{A_t}.
   ```

   The lift-zero exact-cycle target is therefore
   $\Theta_{\text{all}}(f,C/n)>0$ in the low-entry branch.  A general exact
   cycle first needs the upper-scale / lift-zero import.

The remaining debts are therefore not these identities.  The real issues are
uniformity, theorem-facing hypotheses, and the bridge from a surviving cycle
candidate into the low-entry / pullback class.

## Evidence Anchors

The active evidence is concentrated in the final two proof-push commits:

- `ca7d6c7` added the Step 4 expanded-basin diagnostics.  This showed that
  forced low-entry records in row $(233,147)$ are far outside the centered
  AB-stability cell and that the high-floor dangerous records place a
  word-near-trough near high AB ridges.
- `b800774` replaced the coarse expanded-basin route by the shifted-margin
  lower-hull formulation, added `tools/probe_step4_shifted_margin.py`, and
  made this proof outline the theorem-facing ledger.

The current numerical anchors are:

| Evidence | Current Read | Source |
|---|---|---|
| Centered defect scale | At row $(233,147)$, forced low-entry records at caps `B=22,24,25` have $nG_A^-\approx300\text{--}460$, while the AB active-well stability scale is $nG_A^-\approx1$. | `step3-centered-envelope-working-log.md`, centered defect probe sections |
| Triangular suffix identity | Low entry $R<2^B$ is equivalent to zero high triangular address bits, hence to an ordinary integer itinerary for $q_B$ on the high suffix. | `step3-closure-cocycle-proof-sequence.md`, `step3-integer-itinerary-ab-mismatch-spike.md` |
| Affine suffix identity | On the zero-address suffix, $X_{B+t}=P_tX_B+H_t$ exactly. | `tools/probe_integer_itinerary_shadow_phase.py`, `tools/certify_step4_lower_hull.py` |
| B=24 ridge witness | In row $(233,147)$, cap `B=24`, low-sigma and floor $\ge0.15$ records have $\Delta_J=0$, ridge word height below about `0.323m_A`, and high AB witness height at least about `1.9m_A`. | `working_data/integer_itinerary_shadow_phase_row233_147_B24_C32_step4_delta_ridge.csv` |
| B=25 lower-hull correction | The fixed `B_4` expanded-basin target is too coarse, but exact lower-hull excess remains small in the dangerous class; the shifted-margin interval lower bound is positive. | `working_data/integer_itinerary_shadow_phase_row233_147_B25_C32_step4_delta_ridge.csv`, `tools/probe_step4_shifted_margin.py` |
| Shifted-margin robustness | For row $(233,147)$, cap `B=25`, $f=0.15,M=0.25$, interval $\mu_s$ has min/median/max about `1.011/1.544/1.803`; stress bands through `M=0.50` and `f=0.13` remain positive in the checked data. | `step3-centered-envelope-working-log.md`, current Step 4 formulation |
| High-suffix pullback | In exact low-entry records, high suffix does not remove damage.  Row `(89,56)` can pass the suffix pullback threshold but still fails the global pullback threshold; row `(233,147)` is already harsher and fails the suffix threshold at $U=1$. | `tools/probe_high_suffix_escape.py`, `working_data/high_suffix_escape_low_entry_rows89_233_C24_20260618.csv` |

These are evidence anchors, not theorem statements.  The proof still needs a
proof of the global pullback separation in the now-supplied low-entry class
and a uniform shifted-margin lower bound in the upper-contact branch.

## Real Proof Debts

The current missing pieces are concentrated in four places.

1. **Global pullback separation.**  In the exact-cycle branch, Lemma 2B gives
   a lift-zero low-entry root, hence $E=0$.  The proof therefore needs the
   lower bound

   ```math
   \Theta_{\text{all}}(f,C/n)>0.
   ```

   Near-cycle or generalized admissibility variants may later restore a
   nonzero $\Phi$, but that is no longer the exact-cycle target.
2. **Suffix band membership as a branch.**  The older upper gate $M$ is still
   useful, but it is now an exploitation branch: if the shadow supplies a
   suffix upper contact, Step 4 should discharge it.  If not, the proof must
   use the global pullback threshold to force off-suffix damage.
3. **Uniform shifted-margin lower bound.**  The positive lower bound for
   $\inf_{X\in I_s(f,M)}\mu_s(X;f)$ is currently a row/cap-supported
   phenomenon.  It must survive rows, caps, suffix lengths, and the final
   dangerous-suffix definition.
4. **Cycle-to-centered-cell import.**  Lemma 2 now supplies the low-entry /
   zero-address suffix asymptotically for fixed linear caps.  Lemma 1 remains
   the global import debt: a surviving integer cycle candidate must be
   connected to the AB-centered stability cell
   $m(w)\ge f m_A$, $G_A^-(w)\le C_{\text{AB}}/n$.

These are the debts to highlight for new agents.  Lemmas 3, 4, and 6 are
cleanup/formalization work, not discovery-level obstructions.

## Coordinates

For a parity word $w$ in row $(n,u)$:

- $X_j(w)$: cyclic fixed coordinate profile;
- $m(w)=\min_jX_j(w)$;
- $h_w(j)=X_j(w)-m(w)$;
- $m_A$: AB floor in the same row;
- $h_A(j)=X_A(j)-m_A$;
- centered negative AB-envelope defect

  ```math
  G_A^-(w)
  =
  \frac{1}{m_A}\max_j\left(h_A(j)-h_w(j)\right)_+.
  ```

On a zero-address suffix $J=[B,N)$, $N=n-C$, write

```math
X_{B+t}=Y_t(X_B)=P_tX_B+H_t,\qquad 0\le t<N-B.
```

For floor gate $f$ and suffix upper gate $M$, define the admissible suffix
band

```math
I_s(f,M)
=
\left\{
X:f m_A\le\min_{j\in J}Y_j(X)\le M m_A
\right\}.
```

Define the shifted AB-ridge margin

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

If $m(w)\ge f m_A$, then

```math
G_A^-(w)\ge\mu_s(X_B;f).
```

This is now the central Step 4 object.

For the global shadow branch, define

```math
E=\frac{T_j(R_j)-R_j}{1-3^u/2^n},
\qquad
X_{j+t}=q_t+A_tE.
```

The global pullback threshold is

```math
\Theta_{\text{all}}(f,\varepsilon)
=
\max_{0\le t<n}
\frac{
  (f+h_A(j+t)/m_A-\varepsilon)m_A-q_t
}{A_t}.
```

Small centered damage requires $E\ge\Theta_{\text{all}}(f,\varepsilon)$.
Hence any independent upper bound $E\le\Phi$ closes the branch if
$\Theta_{\text{all}}(f,\varepsilon)>\Phi$.

## Lemma Ledger

### Lemma 1: Cycle-To-Centered-Cell Reduction

**Statement.**  Any surviving large integer cycle candidate may be placed in
an AB-centered dangerous cell with:

```math
m(w)\ge f m_A,
\qquad
G_A^-(w)\le C_{\text{AB}}/n,
```

for fixed $f>0$ and row-scale constant $C_{\text{AB}}$.

**Role.**  Supplies the global lower fence.  In Step 4 this lower fence turns
shifted witnesses into centered damage.  In the global shadow coordinates it
turns every coordinate into a pullback lower bound on the homogeneous
correction $E$.

**Status.**  Partly available from AB minimax / Green / centered stability
work, but it should be split into two claims before it is treated as a clean
theorem.

**Lemma 1A: Centered AB stability cell.**  Define the theorem-facing surviving
cell directly in the coordinates

```math
\mathcal D_{\text{AB}}(f,C_{\text{AB}})
=
\left\{
w:
m(w)\ge f m_A,\quad G_A^-(w)\le C_{\text{AB}}/n
\right\}.
```

The later proof only uses membership in this cell.  Active-well localization
is a useful interpretation, not the theorem primitive.  In rows where the AB
profile has many active wells, a fixed fraction-of-$n$ distance from the AB
well set may be empty; any well-localization corollary must specify the
protected distance scale or the AB well spacing.  The robust object is the
numeric centered-defect gate $G_A^-(w)\le C_{\text{AB}}/n$.

**Lemma 1B: Cycle survivor import.**  Show that every large cycle survivor not
already excluded by the AB/Green floor-loss machinery belongs to
$\mathcal D_{\text{AB}}(f,C_{\text{AB}})$.  This is the global theorem debt.

**Proof Route.**  Reuse AB-centered stability and floor-loss machinery only in
the coordinates $m(w)/m_A$ and $G_A^-(w)$.  Fixed scalar Green gates remain
probe filters; the theorem-facing gate is the centered negative AB-envelope
defect at row scale.

The important reformulation is:

```math
m(w)\ge f m_A,\quad G_A^-(w)\le\varepsilon
\quad\Longrightarrow\quad
X_j(w)\ge f m_A+h_A(j)-\varepsilon m_A
\quad\text{for all }j.
```

This is the global AB lower fence used by the pullback threshold.  Active
wells and suffix ridges are only places where the fence is easiest to see.

**Current Probe Check.**  The existing row $(233,147)$ centered outputs at
caps `B=22,24,25` support the scale separation.  Under low-sigma and floor
gates $f\ge0.13,0.15,0.17$, no records survive
$nG_A^-\le300$; the first populated centered gates appear around
$nG_A^-\le400$.  This is evidence for direct centered damage, not a substitute
for the cycle-survivor import.

**Debt.**

- State exact hypotheses under which a cycle survivor must satisfy
  $G_A^-(w)\le C_{\text{AB}}/n$.
- Fix the admissible floor gate $f$ and whether $f=0.15$ is theorem-facing or
  merely calibrated.
- Import or prove the floor side $m(w)\ge f m_A$ in the same theorem, rather
  than assuming it as a Step 4 condition.
- Separate asymptotic row argument from finite-front exceptions.
- Keep any active-well localization statements downstream of the centered
  gate, with an explicit distance scale.

### Lemma 2: Low-Entry / Integer-Contact Suffix

**Statement.**  For every fixed linear cap in the large-row regime, a surviving
integer cycle candidate has a low-entry root and hence a long zero-address
suffix.  The suffix condition is:

```math
\ell_j=0\qquad(B\le j<N=n-C).
```

Equivalently, the high suffix is an ordinary accelerated integer itinerary of
the triangular quotient $q_B$.

More explicitly, on $B\le j<N$,

```math
q_{j+1}=C_{w_j}(q_j),
```

with no additional triangular-address correction term.

**Role.**  Converts the full cycle problem into an exact integer shadow.  The
zero-address suffix remains important, but the current obstruction is global:
the fixed profile is the affine lift of the rooted shadow around the entire
cycle.

**Status.**  The equivalence between zero high triangular address and integer
itinerary is exact; see E1 and E2 in
`integer-admissibility-exact-lemmas.md`.  The reduction from a cycle candidate
to this suffix hypothesis remains a proof debt and should be stated
separately.

`tools/certify_integer_itinerary_shadow_identity.py` verifies the symbolic
one-step reduction

```text
ell_j = 0  ->  q_{j+1} = C_{w_j}(q_j)
```

and the shared one-step branch difference

```text
C_b(X) - C_b(q) = ((1 + 2b) / 2) (X - q).
```

`tools/probe_closure_entry_certificate.py` gives the complementary warning:
generic AB-like high-floor words do not automatically have low entry.  For
example, the row $(233,147)$ AB certificate at cap `B=24` has highest
triangular address bit `227`, i.e. an entry deficit of only `6`, so the cap is
obstructed near the far end of the row.

Actual integer cycles have an extra lift coordinate.  If a cycle coordinate is
an integer fixed point in the rooted parity cylinder, then

```math
X_j=R_j+2^n k_j,\qquad k_j\in\mathbb Z_{\ge0}.
```

The AB minimax theorem already supplies the natural upper scale on rows in its
strip:

```math
m(w)\le m_A.
```

Consequently, if the cap is chosen so that

```math
m_A<2^B\le2^n,
```

then low entry is supplied at a minimum root: $R_j=X_j=m(w)<2^B$.  Conversely,
if no root has $R_j<2^B$, then every cycle coordinate is at least $2^B$,
contradicting $m(w)\le m_A<2^B$.  Thus Lemma 2 has two separate parts:

- **Lemma 2A: zero-tail equivalence.**  $R<2^B$ is exactly the statement
  $\ell_t=0$ for all $t\ge B$, and on that tail the quotient follows the
  ordinary parity itinerary.
- **Lemma 2B: asymptotic low-entry supply.**  For every fixed linear cap
  $B(n)\ge\alpha n$, AB minimax, Lemma M, and the Baker denominator-gap bound
  give $m(w)<2^{B(n)}$ for all sufficiently large candidate lengths.  The
  residue-lift identity then forces a lift-zero minimum root and hence low
  entry.

**Proof Route.**

Use triangular address bits:

```math
R=\sum_{t=0}^{n-1}\ell_t2^t.
```

Low entry $R<2^B$ is equivalent to $\ell_t=0$ for all $t\ge B$.  On those
indices, the triangular quotient update reduces to the ordinary accelerated
map:

```math
q_{j+1}=C_{w_j}(q_j).
```

**Status.**  Lemma 2A is exact; Lemma 2B is asymptotically closed for fixed
linear caps.  See `step3-low-entry-barrier-hypothesis.md`, "Formalization:
Asymptotic Low-Entry Supply."

**Debt.**

- Choose and state the theorem-facing cap regime $B(n)$ and suffix deficit
  $C(n)$.
- If explicit finite thresholds are needed, compute $n_0(\alpha)$ from the
  imported Baker constant or pair the large-row theorem with existing finite
  cycle-length bounds.
- Keep the older entry-barrier probes as diagnostics for generic AB-like words,
  not as the main cycle-facing low-entry supply proof.

### Lemma 3: Suffix Congruence Fixes `q_B`

**Statement.**  Let $s=w_B\cdots w_{N-1}$ have length $L=N-B$.  The integer
itinerary condition gives

```math
q_B\equiv r_2(s)\pmod{2^L}.
```

If $q_B<2^L$, then

```math
q_B=r_2(s).
```

A sufficient condition is $L>2B$, since $0<r<2^B$ implies $q_B<2^{2B}$ after
$B$ accelerated steps.

**Role.**  Removes a major fake-continuum degree of freedom: for a long suffix,
the suffix fixes the integer quotient entrance exactly.

**Status.**  Exact; see E3 in `integer-admissibility-exact-lemmas.md`.  The
finite residue is the ordinary parity cylinder residue, implemented as
`parity_cylinder_residue` in
`tools/profile_parity_cylinders.py`.  The B=24/B=25 probes are confirmation of
the exact conclusion in the tested regime: same-suffix groups have no multiple
$q_B$ values.

**Definition / Proof Route.**  Define $r_2(s)$ as the unique residue modulo
$2^L$ whose accelerated iterates realize the parity word $s$.  It is obtained
by a one-bit lifting recursion: after the first $t$ binary digits have been
chosen, exactly one choice of the $2^t$ digit makes the $t$-th iterate have
parity $s_t$.  Therefore the length-$L$ itinerary of $s$ is possible exactly
when

```math
q_B\equiv r_2(s)\pmod{2^L}.
```

If the prefix growth estimate gives $0<q_B<2^L$, the residue class has only
one representative in the possible range.  The currently sufficient crude
estimate is

```math
q_B<2^{2B},
```

so $L>2B$ closes uniqueness.

**Debt.**

- Move the one-bit lifting definition into final proof prose with consistent
  indexing.
- Tighten or replace the crude $2^{2B}$ growth bound if needed.
- State growth condition $n-C-B>2B$ or its optimized version.

### Lemma 4: Affine Suffix Identity

**Statement.**  On a zero-address integer-itinerary suffix,

```math
X_{B+t}=P_tX_B+H_t,
\qquad
P_t=\frac{3^{S_t}}{2^t}.
```

The integer quotient orbit satisfies

```math
q_{B+t}=P_tq_B+H_t,
```

and therefore the older amplitude form is

```math
X_{B+t}=q_{B+t}+P_t(X_B-q_B).
```

Equivalently, if $E_B=X_B-q_B$, then

```math
X_{B+t}-q_{B+t}=P_tE_B.
```

**Role.**  Supplies the one-dimensional suffix lower-hull problem in entrance
coordinate $X_B$ and, in rooted form, the global shadow identity
$X_{j+t}=q_t+A_tE$.

**Status.**  Exact; see E4 and E5 in
`integer-admissibility-exact-lemmas.md`.  This is no longer a probe
hypothesis.  The symbolic certificate reports zero residuals for:

```text
X_{B+t} - q_{B+t} = (3^{S_t} / 2^t) (X_B - q_B)
X_{B+t} = (3^{S_t} / 2^t) X_B + H_t
q_{B+t} = (3^{S_t} / 2^t) q_B + H_t
```

**Proof Route.**  Induct over the accelerated branches on the suffix.  If
$w_{B+t}=0$, both profiles update by division by $2$; if $w_{B+t}=1$, both
profiles update by $(3x+1)/2$ with the same inhomogeneous contribution.
Collecting the homogeneous factors gives $P_t=3^{S_t}/2^t$ and the accumulated
inhomogeneous term $H_t$.

**Debt.**

- Promote from working log/tool identity to a formal lemma with consistent
  indexing.
- State the rooted whole-cycle version alongside the suffix version:

  ```math
  E=\frac{T_j(R_j)-R_j}{1-3^u/2^n},
  \qquad
  X_{j+t}=q_t+A_tE.
  ```

### Lemma 5: Global Pullback / Upper-Contact Split

**Statement.**  In the low-entry branch, let

```math
E=\frac{T_j(R_j)-R_j}{1-3^u/2^n}.
```

There is an available upper bound $E\le\Phi$ from the cycle or near-cycle
condition.  A surviving AB-centered candidate must also satisfy

```math
E\ge\Theta_{\text{all}}(f,C_{\text{AB}}/n).
```

Thus the global branch is closed whenever

```math
\Theta_{\text{all}}(f,C_{\text{AB}}/n)>\Phi.
```

In the supplied exact-cycle branch, Lemma 2B gives a lift-zero low-entry root,
so $\Phi=0$.  The sharp asymptotic target is therefore
$\Theta_{\text{all}}(f,C_{\text{AB}}/n)>0$.

**Role.**  This is the current main bridge between integer contact and
centered AB damage.  It explains why a suffix-only formulation was too narrow:
high suffix can move the damage witness elsewhere.

**Status.**  New sharp theorem target.  Exact low-entry probes support the
mechanism: lower-row high-suffix records can pass the suffix threshold but
still fail the global threshold, and row $(233,147)$ low-entry records fail
even the suffix threshold at $U=1$.

**Proof Route.**  Use Lemma 1 as a global lower fence and Lemma 4 as the
integer-shadow representation.  E6 gives the exact pullback threshold.  The
proof debt is to show this maximum exceeds the correction allowed by the cycle
branch.

**Debt.**

- Prove the asymptotic inequality
  $\Theta_{\text{all}}(f,C_{\text{AB}}/n)>0$ for the supplied low-entry
  exact-cycle branch.
- If later extending to near-cycles or generalized admissibility, identify the
  corresponding nonzero $\Phi$ separately.
- Separate finite-front behavior from the large-row theorem.
- Determine whether the proof of $\Theta_{\text{all}}>0$ is best done through
  AB ridge geometry, integer-shadow excursion bounds, or discrete suffix
  congruence.

### Lemma 5B: Shifted-Hull Step 4 Lemma

Current focused workspace:
`step4-lemma5b-endpoint-separation-spike.md`.

**Statement.**  There exist fixed constants $f,M,c_0>0$ and an endpoint ridge
threshold

```math
R_0=M-f+c_0
```

such that every dangerous forced suffix $s$ has no shifted-margin bad cell
compatible with Lemma 1.  A hypothetical bad cell splits into two cases:

```math
\text{high endpoint: } r_{i_*}>R_0,
\qquad
\text{low endpoint: } r_{i_*}\le R_0.
```

The high-endpoint case gives fixed centered damage immediately:

```math
G_A^-(w)\ge r_{i_*}+f-M>c_0,
```

contradicting Lemma 1 for sufficiently large rows.  The remaining mechanical
Step 4 sublemma is the low-endpoint no-gap statement:

```text
low endpoint ridge + forced zero-address suffix + upper-band endpoint
  -> adjusted ridge-envelope no-gap.
```

Current evidence also supports the stronger broad template

```math
\inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta
```

with conservative constants near

```math
f=0.15,\qquad M=0.25,\qquad \eta\approx1.
```

but this broad continuum statement is stronger than what the contradiction
strictly needs after the endpoint-height split.

**Role.**  This is the Step 4 upper-contact exploitation lemma.  It gives
fixed-size centered AB-envelope damage once the global shadow branch supplies
or assumes an upper gate.

**Status.**  Strong empirical and structural evidence.  Not proved
asymptotically.

**Proof Route.**

For each suffix, $\mu_s(X;f)$ is a maximum of affine functions.  Its bad cells
are controlled by the upper-pullback endpoint $i_*$.  If $i_*$ lies at
positive AB ridge height, the centered-defect lower bound above closes the
case.  Only endpoint-near-well bad cells remain for the phase/rent mechanics.

The stress bad cells found so far are not residual mechanical cases.  They
appear only at high endpoint ridge:

```text
B25 eta=1.10: endpoint ridge about 1.177;
row317 B46 C48 eta=1.08: endpoint ridge about 1.151.
```

Using `tools/probe_step4_bad_interval.py --max-endpoint-ridge`, both panels
have no bad cells through endpoint ridge `<=1.0`.  Dominant witnesses still
concentrate at a small set of AB ridge / shifted-hull coordinates, e.g. B=25
witness counts:

```text
197:8, 132:7, 134:3, 194:2, 151:2, 178:2
```

The focused 5B endpoint-separation note now isolates a smaller final-scale
residual target.  For $\delta=c_0$, set $K=\delta+M-f$.  A local
endpoint-neighbor proof candidate rules out fully shielded low endpoints
whenever the suffix has at least two coordinates and

```math
K<\frac{1-M}{2}.
```

With $f=0.15$ and $M=0.25$, this covers every $\delta<0.275$, hence any small
fixed $c_0$ needed for the large-row contradiction.  The stronger
$\eta\approx1$ no-gap statement remains useful as stress evidence, but it is
not the current final-scale proof debt.

**Debt.**

- Identify the theorem-level dangerous upper-contact suffix class.  Lemma 1
  now appears central: the correct filters are $m(w)\ge f m_A$ and
  $G_A^-(w)\le C_{\text{AB}}/n$, not scalar Green or broad low-sigma gates.
- Treat suffix band membership as an input supplied by Lemma 5 / global
  pullback splitting.  The lower gate comes from $m(w)\ge f m_A$; the upper
  gate $M$ is an upper-contact branch, not an independent theorem source.
- Prove the residual low-endpoint no-gap lemma.  This is the narrowed
  mechanical Step 4 debt; at final scale it now looks like formalizing the
  local endpoint-neighbor lemma and choosing constants satisfying
  $M-f+c_0<(1-M)/2$, rather than proving the broad weighted-debt stress
  theorem.
- Decide whether the stronger continuum bound
  $\inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta$ is worth keeping as a theorem target
  or whether the proof should state the endpoint-height split directly.
- Decide whether the theorem should bound the full continuum band $I_s(f,M)$
  or only the discrete admissible entrance amplitudes generated by
  $q_B=r_2(s)$ and the prefix denominator.
- Explain structurally why the witness set is forced to include high AB-ridge
  shifted-hull coordinates.
- Use the exact weighted-debt identity to replace unweighted mismatch-depth
  heuristics.  The local algebra is now clean; the missing global input is a
  phase-compatibility / no-indefinite-shielding lemma showing that a forced
  zero-address suffix cannot keep repaying negative weighted debt after every
  useful AB multiplier peak.
- Stress-test row/cap/suffix-length stability.  Current constants are
  calibrated on row $(233,147)$ and should not yet be treated as universal.
- Handle finite-row/front exceptions.

### Lemma 6: Shifted Witness Implies Centered Damage

**Statement.**  If $m(w)\ge f m_A$ and some suffix coordinate satisfies

```math
f+\frac{h_A(j)}{m_A}-\frac{Y_j(X_B)}{m_A}\ge\delta_*,
```

then

```math
G_A^-(w)\ge\delta_*.
```

In particular, $\mu_s(X_B;f)\ge\eta$ gives $G_A^-(w)\ge\eta$, and the
high-endpoint condition $Y_{i_*}(X_B)\le M m_A$ gives

```math
G_A^-(w)\ge r_{i_*}+f-M.
```

**Role.**  Closes Step 4 once Lemma 5B supplies either a shifted-margin lower
bound or an endpoint-height certificate.  It is also the local form of the
global pullback lower fence from Lemma 1.

**Status.**  Exact; see E7 in `integer-admissibility-exact-lemmas.md`.

**Proof.**  For every $j\in J$,

```math
\frac{h_w(j)}{m_A}
=
\frac{Y_j(X_B)-m(w)}{m_A}
\le
\frac{Y_j(X_B)}{m_A}-f.
```

Thus

```math
\frac{h_A(j)-h_w(j)}{m_A}
\ge
f+\frac{h_A(j)}{m_A}-\frac{Y_j(X_B)}{m_A}.
```

Maximizing over $j\in J$ gives $G_A^-(w)\ge\mu_s(X_B;f)$.  Evaluating the
same inequality at a single endpoint witness gives the high-endpoint
discharge.

**Debt.**  None beyond aligning notation in the final proof.

### Lemma 7: Contradiction To AB Stability

**Statement.**  For large enough rows,

```math
\delta_*>C_{\text{AB}}/n.
```

Therefore Lemmas 1 and 6 are incompatible for a surviving cycle candidate
whenever Lemma 5 supplies a fixed positive defect $\delta_*$.

**Role.**  Produces the cycle admissibility contradiction.

**Status.**  Formal once constants and finite-front threshold are fixed.

**Debt.**

- Determine explicit threshold $n_0$ from the final defect constant
  $\delta_*$ and $C_{\text{AB}}$.
- Pair with finite verification or existing finite cycle-length bounds.

## Current Best Proof Chain

Assume a large surviving integer cycle candidate.

1. Lemma 1 puts it in the AB-centered stability cell with
   $m(w)\ge f m_A$ and $G_A^-(w)\le C_{\text{AB}}/n$.
2. Lemma 2 supplies a low-entry rooted integer shadow asymptotically: AB
   minimax and Lemma M put a cycle minimum below the linear cap, and the
   residue-lift identity turns that minimum into $R_j<2^B$.
3. Lemma 3 fixes the suffix quotient when the zero-address suffix is long,
   removing fake continuum quotient freedom.
4. Lemma 4 gives the global shadow identity
   $X_{j+t}=q_t+A_tE$ and its suffix form $X_{B+t}=P_tX_B+H_t$.
5. Lemma 5 applies the Lemma 1 lower fence to the whole shadow, producing the
   pullback threshold $\Theta_{\text{all}}(f,C_{\text{AB}}/n)$.  If
   $\Theta_{\text{all}}>\Phi$, the available cycle correction is too small and
   centered damage follows.
6. If the branch instead supplies a suffix upper contact, Lemma 5B handles the
   Step 4 shifted-margin / endpoint-height obstruction.  High endpoint gives
   fixed centered defect immediately; low endpoint is the residual mechanical
   no-gap case.
7. Lemma 6 converts the resulting global or suffix witness into centered
   damage.
8. Lemma 7 contradicts $G_A^-(w)\le C_{\text{AB}}/n$.

## Status Summary

| Lemma | Status | Main Debt |
|---|---|---|
| 1A. Centered AB cell | sharp coordinate | define constants and avoid fixed-distance well assumptions |
| 1B. Cycle-to-cell import | partial | prove large cycle survivors enter $m(w)\ge f m_A$, $G_A^-\le C_{\text{AB}}/n$ |
| 2A. Zero-tail equivalence | done | notation/indexing cleanup |
| 2B. Low-entry supply | asymptotically closed | choose cap regime and finite-front handling |
| 3. Suffix fixes $q_B$ | strong | formalize residue and growth condition |
| 4. Affine shadow/suffix identity | essentially done | promote global and suffix versions to proof text |
| 5. Global pullback split | sharp new target | prove $\Theta_{\text{all}}(f,C/n)>0$ in the supplied low-entry branch |
| 5B. Shifted-hull Step 4 | narrowed strong candidate | prove residual low-endpoint no-gap once upper contact is supplied |
| 6. Witness implies damage | done | notation cleanup |
| 7. AB contradiction | straightforward | constants and finite-front threshold |

## Recommended Next Work

Current lemma-order pass:

1. Write Lemma 1A/1B as the first theorem-facing dependency.  Lemma 1A is the
   centered-cell coordinate statement; Lemma 1B is the hard global import from
   cycle survival / AB Green floor-loss into that cell.
2. Promote Lemma 2 into final proof prose: Lemma 2A is the exact zero-address
   equivalence; Lemma 2B is the AB-minimax / Lemma-M / Baker-gap
   asymptotic supply of a lift-zero low-entry root for fixed linear caps.
3. Formalize Lemmas 3, 4, and 6 after Lemmas 1 and 2 are stated cleanly.  They
   are exact algebra and should remain stable proof text once the hypotheses
   feeding them are fixed.

Main proof tasks:

4. Work on Lemma 1B and the dangerous-cell import.  The recent Step 4 split
   makes this more important, not less: high-endpoint bad cells are discharged
   only through the Lemma 1 bound $G_A^-(w)\le C_{\text{AB}}/n$.  State the
   AB-centered stability theorem in exact $m(w)/m_A$ and $G_A^-$ coordinates.
5. Convert the new Lemma 5 pullback target into a theorem program.  The next
   mathematical object is:

   ```math
   \Theta_{\text{all}}(f,C/n)>0.
   ```

   For exact cycles, Lemma 2B supplies the lift-zero low-entry root, so start
   with $\Phi=0$ and prove $\Theta_{\text{all}}(f,C/n)>0$ in that branch.
6. Convert the residual Lemma 5B from probes to a theorem program.  The
   shifted-margin object is no longer the full broad suffix class; it is the
   low-endpoint residual after upper contact is supplied:

   ```text
   r_{i_*}\le R_0
   and
   X_B\in I_s(f,M)
   and
   zero-address forced suffix
   -> adjusted-envelope no-gap.
   ```

   This is where the phase/rent mechanics belong.

Probe and stress-test tasks:

7. Run cross-row pullback probes using `tools/probe_high_suffix_escape.py`,
   starting with exact low-entry rows and then any generated near-cycle
   candidates.  Track suffix slack and global slack separately; a suffix-safe
   record with negative global slack is expected and should be interpreted as
   off-suffix damage.
8. Run a cross-row shifted-margin stress test using
   `tools/probe_step4_shifted_margin.py`.  Sweep rows, caps, floor gates such
   as $f=0.13,0.15,0.17$, and upper gates such as
   $M=0.20,0.25,0.30,0.50$.
9. For every low or negative shifted-margin record, classify the failure first
   by endpoint ridge height and centered-defect gate:

   ```text
   high endpoint -> discharged by Lemma 1;
   low endpoint -> residual mechanical case;
   continuum-only -> discrete amplitude fallback;
   small row/front -> finite exception.
   ```

10. Use `tools/probe_step4_discrete_tail_admissibility.py` only to test whether
   continuum fake-tail intervals are actually realized by low-address prefix
   amplitudes.  Do not make fake-tail exclusion part of the main theorem unless
   the shifted-margin lower bound needs it.
11. Keep the older expanded-basin, $\tau_R$, and two-band split tools as
   diagnostics.  They explain why the shifted margin is plausible, but the
   shifted margin is the current proof-facing object inside the upper-contact
   branch.

Decision points:

12. If the global pullback inequality survives cross-row stress, focus on an
    analytic proof from the whole rooted shadow against the AB ridge profile.
13. If the residual low-endpoint no-gap survives cross-row stress, focus on an
    analytic proof from suffix word structure and AB phase/ridge geometry.
14. If the bound fails only on amplitudes not produced by low-address prefixes,
   add a discrete admissible-amplitude lemma for $X_B-q_B=E_B/D$.
15. If the residual bound fails on actual dangerous records, fall back to the
    older two-case lower-hull / scale-transfer route and update this outline
    before doing more broad scans.
