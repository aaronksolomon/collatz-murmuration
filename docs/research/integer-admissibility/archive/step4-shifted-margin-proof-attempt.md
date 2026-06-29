# Step 4 Shifted-Margin Proof Attempt

Date: 2026-06-17

Purpose: try to derive the shifted-margin Step 4 lemma directly from the
known algebraic reductions, and record the exact point where an additional
structural lemma is needed.

Parent documents:

- `integer-admissibility-proof-outline.md`
- `step4-shifted-margin-falsification-spike.md`
- `step3-centered-envelope-working-log.md`

## Target

For a zero-address suffix $J=[B,N)$, write

```math
Y_j(X)=P_jX+H_j,\qquad j\in J,
```

where the local index is suppressed.  Let $m_A$ be the AB floor and
$h_A(j)=X_A(j)-m_A$.

The strong Step 4 target is:

```math
\inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta,
```

where

```math
I_s(f,M)=
\left\{
X:f m_A\le\min_{j\in J}Y_j(X)\le M m_A
\right\},
```

and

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

Equivalently, since

```math
\mu_s(X;f)
=
f-\min_{j\in J}\frac{Y_j(X)-h_A(j)}{m_A},
```

the target is:

```math
\min_{j\in J}\left(Y_j(X)-h_A(j)\right)
\le
(f-\eta)m_A
\qquad
(X\in I_s(f,M)).
```

Thus the proof problem is a lower-hull comparison between the suffix affine
profile $Y_j(X)$ and the centered AB ridge profile $h_A(j)$.

### Active Suffix Index Set

Use the half-open suffix $J=[B,N)$ as the proof object.  The terminal value
at $N$ is a closure/parity endpoint, not one of the affine lower-envelope
constraints.  This removes an unnecessary endpoint case from Step 4: the
bad-interval and shifted-margin certificates are generated only by the active
coordinates $B,\ldots,N-1$.

This also matches the observed witness behavior.  After normalizing the Step 4
probes to exclude the terminal endpoint, the row $(233,147)$ B=24 shifted-margin
values are unchanged and the row $(317,200)$ B=46 bad-interval check still has
no bad intervals at $\eta=1.0$.  The active witnesses remain interior suffix
indices.  The simplification to exploit is therefore:

```text
prove interior threshold separation on J=[B,N);
handle the endpoint only through the existing closure/admissibility identities.
```

## Exact Inputs

The following are already exact and should not be treated as empirical.

1. Zero high triangular address gives an ordinary integer itinerary:

   ```math
   q_{j+1}=C_{w_j}(q_j)\qquad(j\in J).
   ```

2. For $L=|J|$ and $L>2B$ in the current crude range, the suffix fixes the
   entrance quotient:

   ```math
   q_B=r_2(s).
   ```

3. On the suffix,

   ```math
   Y_j(X_B)=q_j+P_jE_B,\qquad E_B=X_B-q_B.
   ```

4. If $m(w)\ge f m_A$, then

   ```math
   G_A^-(w)\ge\mu_s(X_B;f).
   ```

Only the lower-hull inequality remains.

## Contrapositive Setup

Assume the shifted-margin lemma fails at some $X\in I_s(f,M)$:

```math
\mu_s(X;f)<\eta.
```

Then every suffix coordinate satisfies

```math
Y_j(X)-h_A(j)>(f-\eta)m_A.
```

Equivalently,

```math
Y_j(X)>f m_A+h_A(j)-\eta m_A.
```

This is the useful form: a small shifted margin means the entire suffix affine
profile lies above the AB centered profile shifted down by $(\eta-f)m_A$.

Since $X\in I_s(f,M)$, choose a suffix minimum coordinate $k$ with

```math
Y_k(X)=\min_{j\in J}Y_j(X)\le M m_A.
```

At such a coordinate, small margin forces

```math
h_A(k)<(M-f+\eta)m_A.
```

Therefore any counterexample to the strong continuum lemma has a concrete
geometric meaning:

```text
the suffix lower hull can attain the admissible band only at AB-low
coordinates; all AB-high ridge coordinates must be lifted above the band.
```

This is the first clean reduction.  The Step 4 lemma is equivalent to ruling
out this AB-ridge-drought configuration for forced integer-itinerary suffixes.

## Insert Quotient Rigidity

Using $Y_j(X)=q_j+P_jE$ with $E=X-q_B$, the bad-margin inequalities become

```math
q_j+P_jE-h_A(j)>(f-\eta)m_A
\qquad(j\in J).
```

For any two coordinates $i,j\in J$, this gives a required lower bound on the
one-parameter lift between them:

```math
(q_j-q_i)+(P_j-P_i)E
>
h_A(j)-h_A(i)-0\cdot m_A
```

whenever $i$ is near the suffix minimum and $j$ is an AB ridge.  More
concretely, if

```math
Y_i(X)\le M m_A,\qquad h_A(j)\ge a m_A,
```

then bad margin requires

```math
Y_j(X)-Y_i(X)
>
(a+f-\eta-M)m_A.
```

At this preliminary level, a proof of Step 4 would follow from a
ridge-access lemma:

```math
\min_{\substack{i\in J\\Y_i(X)=\min_JY(X)}}
\min_{\substack{j\in J\\h_A(j)\ge a m_A}}
\frac{Y_j(X)-Y_i(X)}{m_A}
\le
a+f-\eta-M.
```

The shifted-margin formulation optimizes over $a$ automatically, so this is
not the final target.  The display is useful only as intuition: every
admissible lower-hull minimum must be blocked by some AB-threshold coordinate.
The pullback normal form below sharpens this into a one-witness entrance
separation.

## What Known AB/Green Results Supply

The AB-centered stability machinery supplies statements of the following
kind:

```math
G_A^-(w)\le C/n
\quad\Longrightarrow\quad
\text{active wells of }w\text{ remain near AB active wells}.
```

That is a consequence after centered damage is measured.  It does not by
itself prove the shifted-margin lower-hull inequality, because the latter is
trying to produce $G_A^-(w)$ in the first place.

The H2 / Green-kernel large-row results supply local AB move deficits and
ridge geometry near AB.  They show that known local departures from AB lose
floor at row scale, but they do not immediately constrain an arbitrary
zero-address suffix lower hull $q_j+P_jE$.

So the current direct derivation cannot honestly close by citing existing
AB/Green stability alone.  One additional bridge lemma is needed.

## Missing Bridge Lemma

The missing algebraic statement can now be phrased without centered defects
or continuum amplitudes:

**Pullback separation lemma.**  In the large-row regime, every forced
integer-itinerary suffix satisfying the dangerous-class regularity conditions
has

```math
\Theta_\eta(s)>\Omega_M(s).
```

Equivalently, for every possible upper-band coordinate $i\in J$, there is a
suffix witness $j\in J$ such that pulling both constraints back to the suffix
entrance gives

```math
\frac{\ell_j(\eta)-z_j}{P_j}
>
\frac{M-z_i}{P_i}.
```

The local-transition version says the same thing using only the affine map
between $i$ and $j$.  Either local offset alone pushes a previous coordinate
below the floor threshold, or a positive AB ridge threshold pushes a witness
coordinate above the local image of the upper band.

This bridge lemma is the real Step 4 content.  It is not currently proved by
the exact zero-address algebra or by the existing AB-centered stability
theorem.

## Main Analytical Target: Bad-Interval Infeasibility

The cleanest analytical form keeps the shifted margin itself as the primary
coordinate.  Failure of the shifted-margin bound at level $\eta$ means there
exists $X$ such that:

```math
Y_j(X)\ge f m_A\qquad(j\in J),
```

```math
Y_j(X)-h_A(j)>(f-\eta)m_A\qquad(j\in J),
```

and

```math
\min_{j\in J}Y_j(X)\le M m_A.
```

Define the shifted threshold

```math
L_j(\eta)
=
\max\{f m_A,\ h_A(j)+(f-\eta)m_A\}.
```

Then the bad set is

```math
\mathcal B_\eta
=
\left(\bigcap_{j\in J}\{X:Y_j(X)\ge L_j(\eta)\}\right)
\cap
\left(\bigcup_{i\in J}\{X:Y_i(X)\le M m_A\}\right).
```

Since $X$ is one-dimensional and all $P_j>0$, the first factor is a single
interval, possibly empty.  Thus the strong continuum Step 4 lemma is
equivalent to the interval infeasibility condition

```math
\forall i\in J,\qquad
\left(\bigcap_{j\in J}\{X:Y_j(X)\ge L_j(\eta)\}\right)
\cap
\{X:Y_i(X)\le M m_A\}
=\varnothing.
```

In words:

```text
If every suffix line clears its shifted AB threshold, then every suffix line
has already exited above the admissible upper band.
```

This is sharper than preselecting a ridge height and a near-minimum tolerance.

Even more concretely, the bad interval is nonempty exactly when

```math
\max_{j\in J}
\frac{L_j(\eta)-H_j}{P_j}
\le
\max_{i\in J}
\frac{M m_A-H_i}{P_i}.
```

Thus the theorem-facing inequality is the scalar separation

```math
\max_{j\in J}
\frac{L_j(\eta)-H_j}{P_j}
>
\max_{i\in J}
\frac{M m_A-H_i}{P_i}.
```

The left side is the minimum entrance coordinate that clears every shifted AB
threshold; the right side is the largest entrance coordinate for which some
suffix line still lies in the upper band.  Step 4 says these two intervals are
separated.

### Pullback Normal Form

The scalar separation has a more algebraic form that removes the continuum
amplitude entirely.

Normalize

```math
z_j=\frac{H_j}{m_A},
\qquad
r_j=\frac{h_A(j)}{m_A},
\qquad
\ell_j(\eta)=\max\{f,\ r_j+f-\eta\}.
```

Then the bad interval is nonempty exactly when

```math
\max_{j\in J}\frac{\ell_j(\eta)-z_j}{P_j}
\le
\max_{i\in J}\frac{M-z_i}{P_i}.
```

Equivalently, Step 4 is the strict pullback separation

```math
\Theta_\eta(s)>\Omega_M(s),
```

where

```math
\Theta_\eta(s)
=
\max_{j\in J}\frac{\ell_j(\eta)-z_j}{P_j},
\qquad
\Omega_M(s)
=
\max_{i\in J}\frac{M-z_i}{P_i}.
```

Both quantities are entrance-coordinate pullbacks under the same suffix
cocycle.  $\Theta_\eta$ is the latest entrance level forced by the shifted AB
thresholds; $\Omega_M$ is the latest entrance level from which some suffix
coordinate can still lie at height $M m_A$ or below.

This is currently the cleanest algebraic target:

**Pullback separation lemma.**  For every large-row dangerous zero-address
suffix,

```math
\Theta_\eta(s)-\Omega_M(s)>0
```

for fixed constants $f,M,\eta>0$.

No continuum minimization remains in this statement.  The only objects are the
suffix cocycle pullbacks of two height profiles, $M$ and $\ell(\eta)$.

### One-Witness Local Transition Certificate

The pullback form also simplifies the Farkas picture.  A single witness
coordinate is enough for each candidate upper-band coordinate.

Fix $i\in J$.  To rule out the possibility that $Y_i(X)\le M m_A$ while all
shifted thresholds hold, it is enough to find $j\in J$ such that

```math
\frac{\ell_j(\eta)-z_j}{P_j}
>
\frac{M-z_i}{P_i}.
```

This inequality can be written using only the local transition between $i$ and
$j$.

If $j\ge i$, write

```math
P_j=R_{i,j}P_i,\qquad
H_j=R_{i,j}H_i+D_{i,j}m_A.
```

Then $Y_i(X)\le M m_A$ implies

```math
Y_j(X)\le (R_{i,j}M+D_{i,j})m_A.
```

So coordinate $j$ certifies exclusion of upper-band coordinate $i$ whenever

```math
\ell_j(\eta)>R_{i,j}M+D_{i,j}.
```

If $j\le i$, write

```math
P_i=R_{j,i}P_j,\qquad
H_i=R_{j,i}H_j+D_{j,i}m_A.
```

Then $Y_i(X)\le M m_A$ implies

```math
Y_j(X)\le \frac{M-D_{j,i}}{R_{j,i}}m_A.
```

So coordinate $j$ certifies exclusion whenever

```math
\ell_j(\eta)>\frac{M-D_{j,i}}{R_{j,i}}.
```

Thus the threshold-forces-band-exit lemma can be stated without convex-hull
language:

**One-witness transition lemma.**  For every large-row dangerous zero-address
suffix and every $i\in J$, there exists $j\in J$ such that the local transition
from $i$ to $j$ sends the upper height $M m_A$ below the shifted AB threshold
$\ell_j(\eta)m_A$.

This is stronger as a formulation than the earlier bracketing statement and
probably closer to the natural algebra.  The proof has to explain why every
candidate upper-band coordinate sees, forward or backward along the same suffix
itinerary, an AB-threshold coordinate that the local cocycle cannot keep above.

### Offset And Ridge Cutoffs

The one-witness inequalities split the proof debt into two simpler mechanisms.

First, since $\ell_j(\eta)\ge f$, a backward witness $j\le i$ works without
using AB ridge geometry whenever

```math
f>\frac{M-D_{j,i}}{R_{j,i}},
```

or equivalently

```math
D_{j,i}>M-fR_{j,i}.
```

This is a pure local-offset cutoff.  If the affine offset accumulated from
$j$ to $i$ is already large enough, then an upper-band value at $i$ forces the
earlier coordinate $j$ below the floor threshold.  No centered AB information
is needed.

The remaining coordinates are those for which the relevant local offsets are
too small to force a floor violation.  For them the AB ridge part of
$\ell_j(\eta)$ must do the work.  A forward witness $j\ge i$ works if

```math
r_j+f-\eta>R_{i,j}M+D_{i,j},
```

that is,

```math
r_j>\eta-f+R_{i,j}M+D_{i,j}.
```

A backward AB-ridge witness $j\le i$ works if

```math
r_j+f-\eta>\frac{M-D_{j,i}}{R_{j,i}},
```

that is,

```math
r_j>\eta-f+\frac{M-D_{j,i}}{R_{j,i}}.
```

So the hard algebra can be stated as:

```text
Every candidate upper-band coordinate is either killed by accumulated local
offset, or is within transition range of an AB ridge whose normalized height
exceeds the local image of the upper band.
```

This is a useful sharpening of the intuition that AB ridges must enter the
lower hull.  The ridges do not need to enter a near-minimum support directly;
they only need to sit where the local transition sends the upper-band ceiling
below their shifted threshold.

A quick classification of the existing worst records supports this split.  In
the row $(233,147)$ B=24 and row $(317,200)$ B=46 bad-interval checks at
$f=0.15,M=0.25,\eta=1.0$, the active max-pullback witnesses are ridge-driven
one-witness certificates.  The worst row $(317,200)$ record, for example, has
upper-band witness $i=51$ and shifted-threshold witness $j=132$, with local
ceiling about `0.669` and shifted threshold about `1.078`.  Several row
$(233,147)$ worst records are similarly explained by either a forward
ridge witness near `197` or a backward ridge witness near `132`.

The tight row $(317,200)$ cases in the ceiling-field probe are self-witnesses
$j=i$, where the candidate upper-band coordinate itself is barely above the
shifted threshold at $\eta=1.0$ and barely below it at $\eta=1.1$.  This
suggests a further simplification: coordinates with $r_i+f-\eta>M$ are killed
immediately by the self-witness $j=i$; only the remaining AB-low coordinates
require a nontrivial transition to a ridge.

### Three-Part Route To The Certificate

The transition formulation suggests a sharper proof program.

For each candidate upper-band coordinate $i$, define the ceiling field

```math
C_i(j)
=
\begin{cases}
R_{i,j}M+D_{i,j},& j\ge i,\\
(M-D_{j,i})/R_{j,i},& j\le i.
\end{cases}
```

Equivalently, in quotient-rigidity coordinates,

```math
C_i(j)
=
\frac{q_j}{m_A}
+
\frac{P_j}{P_i}
\left(
M-\frac{q_i}{m_A}
\right).
```

This single formula is often the cleaner object: set $Y_i=M m_A$ and transport
that value to coordinate $j$ through the suffix cocycle.

The one-witness certificate is

```math
\exists j\in J:\qquad \ell_j(\eta)>C_i(j).
```

The route splits into three sublemmas, with one trivial case separated out.

**0. Self-ridge exit.**  Since $C_i(i)=M$, coordinate $i$ certifies itself
whenever

```math
r_i+f-\eta>M,
```

or equivalently

```math
r_i>\eta+M-f.
```

Only coordinates below this self-ridge threshold require a genuine transition
witness.

**1. Deterministic transition cutoff.**  For each $i$, most coordinates $j$
are easy: multiplier drift or accumulated offset makes $C_i(j)$ small enough
that either the floor threshold $f$ already wins, or only a modest AB ridge
height is needed.  The remaining difficult set is a neutral window

```math
\mathcal N_i(c)
=
\{j\in J:C_i(j)\ge f\text{ and }C_i(j)\le c\},
```

or, more flexibly, the set where $C_i(j)-f$ is positive but bounded.

This cutoff is an escape branch, not the observed main mechanism.  In the
current records the weakest certificates are floor-neutral across the active
suffix, so offset alone does not explain the margin.

**2. AB ridge coverage of neutral windows.**  Prove that every sufficiently
long neutral window contains an AB ridge whose normalized height exceeds the
local ceiling by the shifted amount:

```math
r_j>\eta-f+C_i(j).
```

This should be an AB phase / mechanical-word statement, not an integer-supply
statement.  It is the place where the regular AB ridge pattern should enter.
The same-coordinate subcase is immediate:

```math
C_i(i)=M.
```

Thus $j=i$ certifies $i$ whenever

```math
r_i>\eta+M-f.
```

So the return-time problem starts only for upper-pullback coordinates that are
AB-low relative to the threshold $\eta+M-f$.

**3. Forced-suffix compatibility.**  Prove that dangerous zero-address suffixes
cannot make all neutral windows too short or phase-shifted away from AB ridges.
Equivalently, for every $i$, either the transition cutoff already gives a
certificate, or the neutral window is large and aligned enough for the AB ridge
coverage lemma to apply.

The combined theorem target is:

**Neutral-window ridge lemma.**  For every large-row dangerous zero-address
suffix and every $i\in J$, either local transition drift/offset gives a
floor-only certificate, or there exists $j\in J$ with

```math
C_i(j)\le r_j+f-\eta.
```

This is currently the most focused hard sublemma.  It preserves the observed
ridge-driven mechanism while isolating exactly where AB phase, parity
cylinders, and cocycle rigidity must be used.

The sharper version suggested by the ceiling formula is:

**AB ridge-return ceiling lemma.**  In the large-row dangerous suffix class, if
an upper-pullback coordinate $i$ is not already above the same-coordinate ridge
threshold $r_i>\eta+M-f$, then there is a return coordinate $j\ne i$ such that

```math
r_j>\eta-f+C_i(j).
```

In words: every AB-low upper-pullback maximizer has a ridge return whose AB
height beats the ceiling induced from $Y_i=M m_A$.

For diagnostics, define the two witness margins

```math
\phi_i(j)=f-C_i(j),
```

and

```math
\psi_i(j)=r_j+f-\eta-C_i(j).
```

Here $\phi_i(j)>0$ is an offset-only floor certificate and $\psi_i(j)>0$ is
an AB-ridge certificate.  The best one-witness margin for candidate $i$ is

```math
\Gamma_i=\max_{j\in J}\max(\phi_i(j),\psi_i(j)).
```

Thus the one-witness transition lemma is equivalent to

```math
\min_{i\in J}\Gamma_i>0.
```

Equivalently, define the offset and ridge surpluses

```math
\Delta_i^{\text{off}}=f-\inf_{j\in J}C_i(j),
```

and

```math
\Delta_i^{\text{ridge}}
=
\sup_{j\in J}(r_j-C_i(j))-(\eta-f).
```

Then the certificate condition is

```math
\max\{\Delta_i^{\text{off}},\Delta_i^{\text{ridge}}\}>0.
```

This is the current blackboard normal form.  After removing self-ridge and
offset exits, the remaining theorem is simply

```math
\Delta_i^{\text{ridge}}>0.
```

This is a sharper test quantity than the scalar bad-interval gap because it
classifies which mechanism is doing the work.  The present records are
ridge-only at the weakest candidates.  The floor-neutral run spans the whole
active suffix in the current samples, while the best ridge margin is positive.
This means the current proof debt is not a mixed floor/ridge argument; it is
specifically the AB-ridge coverage of neutral transition windows.

### Ceiling-Orbit Normal Form

There is one more useful algebraic simplification.  For fixed $i$, the ceiling
field $C_i(j)$ is not an arbitrary family of windows.  It is the same suffix
affine cocycle transported from the artificial initial condition

```math
C_i(i)=M.
```

Indeed, in quotient-rigidity coordinates,

```math
C_i(j)
=
\frac{q_j}{m_A}
+
\frac{P_j}{P_i}
\left(M-\frac{q_i}{m_A}\right).
```

Thus $C_i(j)$ is what the normalized suffix coordinate at $j$ would be if the
normalized coordinate at $i$ were exactly $M$.  Forward in the suffix it obeys

```math
C_i(j+1)=
\begin{cases}
\frac12 C_i(j),& w_j=0,\\[4pt]
\frac32 C_i(j)+\frac{1}{2m_A},& w_j=1.
\end{cases}
```

The inhomogeneous term is $O(1/m_A)$, so in the large-row regime the ceiling
field is a nearly homogeneous transported height orbit.

This changes the phase-avoidance problem.  We do not need to understand
arbitrary neutral intervals; we need to understand intersections of:

1. AB ridge phases, defined by the mechanical AB profile $r_j$;
2. sublevel phases of the transported ceiling orbit $C_i(j)$.

For a ridge level $a$, define

```math
R_a=\{j\in J:r_j\ge a\},
```

and the ceiling sublevel set

```math
U_i(a)=
\{j\in J:C_i(j)\le a+f-\eta\}.
```

Then any $j\in R_a\cap U_i(a)$ is a ridge certificate:

```math
r_j+f-\eta-C_i(j)\ge0.
```

Strict inequality gives the needed margin.  Therefore the hard sublemma can be
restated as a moving-covering statement:

**Ceiling-orbit ridge intersection lemma.**  For every large-row dangerous
zero-address suffix and every AB-low upper coordinate $i$, there exists a
ridge level $a$ such that

```math
R_a\cap U_i(a)\ne\varnothing.
```

This formulation explains why the result feels structurally forced.  The AB
ridge sets are recurrent in the mechanical phase, while the transported
ceiling orbit repeatedly returns to low height under the same balanced suffix
cocycle.  A counterexample must synchronize all low ceiling returns with AB
trough phases.

The proof debt is now very precise:

```text
show that forced zero-address balanced suffixes cannot phase-lock the
low-ceiling return set U_i(a) into the AB-low complement of R_a for every
useful ridge level a.
```

This is stronger and cleaner than the earlier neutral-window language.  It
also suggests two possible proof styles:

- **covering proof:** show that $U_i(a)$ has large enough cyclic density or
  bounded gaps, while the AB-low complement of $R_a$ has gaps too small to
  contain all of it;
- **phase-lock obstruction:** show that if all low ceiling returns avoid AB
  ridges, then the suffix parity word must have a discrepancy or cocycle
  phase error incompatible with the dangerous zero-address hypotheses.

### Prefix-Multiplier Approximation

The ceiling-orbit recurrence also explains why the low-ceiling set should be
large in high rows.

Ignoring the $O(1/m_A)$ odd-step inhomogeneity, for $j=i+t$ one has

```math
C_i(i+t)\approx M P_{i,t},
\qquad
P_{i,t}=\frac{3^{S_{i,t}}}{2^t},
```

where $S_{i,t}$ is the number of odd bits in the suffix arc from $i$ to
$i+t$.  Hence

```math
C_i(i+t)\le a+f-\eta
```

is approximately

```math
\log_2 P_{i,t}
\le
\log_2\left(\frac{a+f-\eta}{M}\right).
```

For positive-denominator near-critical rows,

```math
\frac{u}{n}<\log_3 2,
```

so the average increment

```math
\frac{u}{n}\log_2 3-1
```

is negative, and near-criticality makes it small.  Thus the prefix multiplier
walk has many near-level and low-return times rather than quickly escaping.

This converts the hard sublemma into an intersection statement between two
structured phase sets:

```math
\left\{
t:\log_2 P_{i,t}
\le
\log_2\left(\frac{a+f-\eta}{M}\right)+o(1)
\right\}
```

and

```math
\{t:r_{i+t}\ge a\}.
```

The intuition "the suffix cannot hide all neutral transitions in troughs" can
therefore be made precise as:

**Prefix-return/ridge intersection lemma.**  For every large-row dangerous
zero-address suffix and every AB-low $i$, some prefix-multiplier low return
from $i$ lands on an AB ridge phase:

```math
\exists t:\quad
\log_2 P_{i,t}\le \theta_a+o(1),
\qquad
r_{i+t}\ge a,
```

where $\theta_a=\log_2((a+f-\eta)/M)$.

The likely proof input is not raw frequency alone.  It should use balanced
prefix discrepancy: avoiding AB ridge phases for all low returns would force
the suffix prefix-excess walk to keep its low excursions inside a controlled
union of AB trough arcs.  In a large mechanical row, those trough arcs have
fixed phase geometry, while the near-critical prefix walk must return on many
scales.  A successful proof should turn that into a discrepancy contradiction.

### Coupled AB-Ceiling Gap

The adaptive ridge target has an even cleaner form if the AB profile and the
transported ceiling are coupled before taking differences.  Let

```math
A_j=1+r_j=\frac{X_A(j)}{m_A},
```

and, for a fixed upper-band candidate $i$, write

```math
G_i(j)=A_j-C_i(j).
```

Then the ridge certificate

```math
r_j+f-\eta>C_i(j)
```

is exactly

```math
G_i(j)>1+\eta-f.
```

The self-ridge exit is the special case

```math
G_i(i)=A_i-M>1+\eta-f.
```

Thus the hard nonlocal statement is no longer a comparison between an AB ridge
set and an unrelated ceiling field.  It is a first-passage problem for the
coupled gap $G_i(j)$ above the fixed barrier

```math
\Lambda=1+\eta-f.
```

For the working constants $f=0.15,\eta=1.0$, this barrier is

```math
\Lambda=1.85.
```

Let $a_j$ be the AB bit and $w_j$ the forced suffix bit.  With

```math
T_0(x)=x/2,\qquad T_1(x)=3x/2+1/(2m_A),
```

the AB coordinate satisfies $A_{j+1}=T_{a_j}(A_j)$, while the ceiling satisfies
$C_i(j+1)=T_{w_j}(C_i(j))$.  Therefore the gap recurrence is exact:

```math
G_i(j+1)=
\begin{cases}
\frac12G_i(j),& a_j=w_j=0,\\[3pt]
\frac32G_i(j),& a_j=w_j=1,\\[3pt]
\frac32G_i(j)+C_i(j)+1/(2m_A),& a_j=1,\ w_j=0,\\[3pt]
\frac12G_i(j)-C_i(j)-1/(2m_A),& a_j=0,\ w_j=1.
\end{cases}
```

This separates the mechanisms:

- on AB/suffix agreement steps, the gap evolves homogeneously;
- an AB-one / suffix-zero mismatch injects a positive term of size about
  $C_i(j)$;
- an AB-zero / suffix-one mismatch injects a negative term of size about
  $C_i(j)$.

Consequently, on any agreement interval $[p,q]$,

```math
G_i(j)=P_{p,j}^{AB}G_i(p),
\qquad p\le j\le q,
```

and the ridge certificate is just

```math
P_{p,j}^{AB}G_i(p)>\Lambda.
```

This is the strongest blackboard simplification so far.  AB ridges are not an
external profile to be hit by a separate low-ceiling orbit; on agreement
intervals they are exactly the multiplier peaks that amplify the already
created AB-ceiling gap.  All nontrivial proof work is pushed to mismatch
bookkeeping:

```text
show that a dangerous forced suffix cannot arrange its negative mismatch
injections to suppress every subsequent AB multiplier peak without either
creating a floor exit or requiring incompatible prefix discrepancy.
```

This suggests a more local theorem than the previous moving-covering
statement.

**Mismatch-amplification lemma.**  Fix a large-row dangerous suffix and an
upper-band coordinate $i$ not killed by self-ridge or floor exit.  Starting
from $G_i(i)=A_i-M$, either a negative mismatch sequence drives some ceiling
coordinate below $f$, or a positive mismatch / agreement block creates a gap
$G_i(p)>0$ whose following AB multiplier peak satisfies

```math
\max_{j\in[p,q]}P_{p,j}^{AB}G_i(p)>\Lambda.
```

The lemma is plausible because AB mechanical words have bounded
agreement-block geometry and the actual forced suffix has the same row count.
Mismatches come in signed balance over full arcs: AB-one / suffix-zero events
must be compensated by AB-zero / suffix-one events.  The hard part is ordered
balance, not total balance.  A counterexample must place the negative
injections before every useful AB amplification block and postpone the positive
injections without violating the zero-address / near-critical suffix
constraints.

This also explains the current diagnostics.  The row $(233,147)$ B=24 weakest
forward witness from $i=189$ to $j=197$ has equal AB and suffix one-counts on
the arc, but two ordered mismatches.  The certificate is generated by a short
agreement/mismatch block ending at the AB multiplier peak near $j=197$.  The
row $(317,200)$ thinnest cases are even simpler: they are self-ridge exits,
where $G_i(i)$ is already just above $\Lambda$.

`tools/probe_step4_mismatch_pressure.py` reports this endpoint-maximizer
pressure directly: endpoint, best witness, gap margin, ceiling excursion,
endpoint self-margin, nonlocal gain, ordered AB/suffix mismatch counts, prefix
mismatch balance, arc multiplier, and quotient scale.  On the verified panels:

- row $(233,147)$ B=24 nonlocal endpoint witnesses have net-zero arc mismatch
  balance and equal AB/suffix one-counts, but the ordered mismatch balance dips
  negative before returning to zero; the weakest case is `i=189 -> j=197`,
  with one negative and one positive mismatch and balance range `-1/0/0`;
- row $(317,200)$ B=46 weakest records are self-ridge exits; the first nonlocal
  records again have net-zero arc mismatch balance with negative dips, for
  example `i=227 -> j=224` has balance range `-1/0/0`, and
  `i=105 -> j=94` has balance range `-2/0/0`;
- longer row $(317,200)$ nonlocal arcs show the same pattern at scale, such as
  `i=142 -> j=240` with `21` positive and `21` negative mismatches and balance
  range `-4/0/0`.

This is a strong clue for the next proof attempt.  The total mismatch pressure
on the certificate arc cancels, but the order does not: the suffix borrows
negative injections first, then AB-one/suffix-zero events and agreement-block
amplification recover enough gap to cross $\Lambda$.  A counterexample must
keep making that borrowing work at every AB multiplier peak.

The same probe separates two mechanisms:

- **Self-ridge exits.**  The endpoint coordinate itself already satisfies
  $G_i(i)>\Lambda$.  These are the tight constant cases in row $(317,200)$:
  `18/78` verified records are self-ridge exits, and the weakest margin is
  only `0.051`.
- **Nonlocal mismatch-amplification exits.**  The endpoint borrows mismatch
  pressure and later recovers at an AB multiplier peak.  In row $(317,200)$,
  `60/78` verified records are nonlocal; their margin profile is
  `0.273/0.546/0.757`, and the ordered borrow depth reaches `6`.  In
  row $(233,147)$ B=24 all verified records are nonlocal, with borrow-depth
  profile `0/4/5`.

This suggests a two-case proof:

1. prove a self-ridge threshold for endpoint maximizers whose AB height is
   already above $\Lambda+M$;
2. prove an ordered mismatch-amplification lemma for the remaining endpoint
   maximizers.

The second case is probably where the "integer trajectories cannot behave
AB-like" mechanism lives.  It is not a failure of total row balance.  It is a
failure of ordered mismatch transport to suppress all AB multiplier recoveries.

#### Intuitive Read: Why Integer-Forced Words Are Not Gently AB-Like

This is the current intuitive picture of why integer trajectories cannot stay
AB-like in the way the dangerous cycle argument would need.

At the coarse row level, a forced suffix can look AB-like: on the certificate
arcs checked so far, AB and suffix one-counts often agree exactly, and positive
and negative mismatch counts cancel.  But the coupled-gap recurrence does not
only see total count.  It sees the order in which mismatches occur.

The integer-forced suffix appears to use negative mismatch pressure first:
AB-zero / suffix-one steps lower the coupled gap and let the transported
ceiling avoid an immediate ridge certificate.  Because the row counts and
quotient orbit still have to close, that borrowed pressure must later be paid
back by AB-one / suffix-zero events and AB agreement-block amplification.  The
payback is precisely where the endpoint gap crosses the barrier.

So "far from AB" in the phase/Green diagnostics may not mean that the suffix
has wildly different total statistics.  It may mean that integer forcing has
reordered otherwise balanced mismatch mass into a borrow-then-recover pattern.
That ordered transport is enough to move active shadow phases far from AB
wells and to create fixed-size AB-envelope damage.

The proof should therefore avoid statements like "integer suffixes are not
balanced" or "integer suffixes have too few AB ridges."  The sharper statement
is:

```text
integer forcing can preserve AB-like totals only by imposing an ordered
mismatch transport pattern; that pattern cannot suppress every AB multiplier
recovery without producing a floor exit, a quotient-orbit scale conflict, or a
prefix-discrepancy conflict.
```

This is where the three pressures meet:

1. **Prefix pressure:** a long negative-first mismatch borrow creates a
   visible prefix discrepancy relative to AB/mechanical order.
2. **Zero-address pressure:** the high suffix is not free; it is an ordinary
   integer itinerary, so the same ordered borrow has to be realized by a
   valid parity cylinder.
3. **Quotient-orbit pressure:** $q_j$ is fixed by the suffix, so the ceiling
   orbit cannot be independently tuned to absorb every AB recovery.

The next proof attempt should try to formalize this ordered borrow/recovery
obstruction.

#### Ordered Mismatch Walk

For an interval $[p,q)$ define the signed mismatch increment

```math
\delta_k
=
\mathbf 1_{\{a_k=1,w_k=0\}}
-
\mathbf 1_{\{a_k=0,w_k=1\}},
```

and the ordered balance

```math
B_p(t)=\sum_{k=p}^{p+t-1}\delta_k,\qquad 0\le t\le q-p.
```

The total balance $B_p(q-p)$ is not enough.  The observed certificate arcs
often have final balance zero.  What matters is the negative prefix area

```math
\mathcal A_p(q)=\sum_{t=1}^{q-p}\max\{0,-B_p(t)\},
```

the depth

```math
D_p(q)=-\min_{0\le t\le q-p}B_p(t),
```

and the recovery time from the first deepest borrow back to zero.

The working heuristic is:

```text
large negative ordered borrow can suppress G temporarily, but zero-address and
quotient-orbit constraints force recovery; AB mechanical structure makes some
recovery occur before or inside an AB multiplier peak.
```

This suggests a sharper theorem than a density or fixed-level ridge statement.

**Ordered mismatch-amplification lemma.**  Fix a large-row dangerous suffix and
the endpoint maximizer $i_*$.  Suppose self-ridge does not already certify the
endpoint and suppose the coupled gap $G_{i_*}$ remains below
$\Lambda=1+\eta-f$ on all of $J$.  Then every AB multiplier peak following a
negative borrow must be shielded by additional negative mismatch debt before
the peak.  Iterating this shielding forces at least one of the following:

1. an unbounded negative ordered-balance depth $D_p(q)$ on a controlled AB
   block;
2. a prefix discrepancy incompatible with the row's balanced mechanical count;
3. a zero-address / quotient-orbit violation, because the required debt order
   changes $q_j$ enough to move the endpoint pullback away from $\Omega_M$.

This is still not a proof, but it is a more algebraic contradiction template.
It turns the hard Step 4 obstruction into a statement about the impossibility
of repeatedly shielding AB multiplier peaks with prior negative mismatch debt.

There are two useful proof subtargets.

**Local shielding bound.**  On any AB block $[p,q]$ with a multiplier peak
$P_{p,j}^{AB}$, if $G(p)>0$ and no certificate occurs before the peak, then
the negative mismatch balance before the peak must satisfy an explicit lower
bound of the form

```math
D_p(j)\ge \Psi(G(p),P_{p,j}^{AB},\Lambda,M)+o(1).
```

**Global debt exhaustion.**  The required shielding debts for the relevant AB
peaks cannot be nested across the active suffix without exceeding the allowed
prefix discrepancy or violating the fixed quotient orbit.

The first subtarget is local algebra using the exact recurrence for $G$.  The
second is the genuinely global integer-admissibility input.

#### Exact Weighted-Debt Identity

The local part can be made exact.  Fix the endpoint maximizer $i_*$ and write
$G(j)=G_{i_*}(j)$, $C(j)=C_{i_*}(j)$.  For an oriented interval
$[p,q]$ in the active suffix define the AB multiplier

```math
P^A_{p,q}
=
\prod_{k=p}^{q-1}
\begin{cases}
1/2,&a_k=0,\\
3/2,&a_k=1.
\end{cases}
```

Let

```math
\sigma_k
=
\mathbf 1_{\{a_k=1,w_k=0\}}
-
\mathbf 1_{\{a_k=0,w_k=1\}},
```

and let

```math
\epsilon_k=C(k)+\frac{1}{2m_A}.
```

The coupled-gap recurrence is equivalently

```math
G(q)
=
P^A_{p,q}G(p)
+
\sum_{\substack{p\le k<q\\ \sigma_k=1}}
P^A_{k+1,q}\epsilon_k
-
\sum_{\substack{p\le k<q\\ \sigma_k=-1}}
P^A_{k+1,q}\epsilon_k.
```

Thus if no Step 4 certificate occurs at $q$, i.e. $G(q)\le\Lambda$, then the
negative mismatch injections before $q$ must satisfy the exact shielding
inequality

```math
\sum_{\substack{p\le k<q\\ \sigma_k=-1}}
P^A_{k+1,q}\epsilon_k
\ge
P^A_{p,q}G(p)
+
\sum_{\substack{p\le k<q\\ \sigma_k=1}}
P^A_{k+1,q}\epsilon_k
-
\Lambda.
```

This is the cleanest current local barrier statement.  It says that every
avoided AB multiplier peak has to be paid for by prior weighted negative debt.
Total mismatch balance is irrelevant unless the order and AB weights are also
controlled.

Two immediate corollaries isolate the pressure.

**Agreement peak.**  If there are no mismatches on $[p,q]$, then

```math
G(q)=P^A_{p,q}G(p).
```

So a peak with $P^A_{p,q}G(p)>\Lambda$ certifies directly.

**Positive injection followed by a peak.**  If $k$ is an AB-one/suffix-zero
mismatch and the following AB peak multiplier is $H=P^A_{k+1,q}$, then
avoiding a certificate at $q$ requires

```math
\sum_{\substack{k<\ell<q\\ \sigma_\ell=-1}}
P^A_{\ell+1,q}\epsilon_\ell
\ge
H\epsilon_k
+
H\frac32G(k)
-
\Lambda
+
\sum_{\substack{k<\ell<q\\ \sigma_\ell=1}}
P^A_{\ell+1,q}\epsilon_\ell.
```

Since endpoint maximizers have $C(j)\ge M$ for all $j$, every positive
mismatch injects at least $M+o(1)$ before AB amplification.  Therefore a
counterexample cannot merely have matching positive and negative mismatch
counts.  It must place sufficiently large negative debt before every useful
positive injection or agreement peak, with the correct AB multiplier weights.

This identity is also a warning.  An unweighted depth statement such as
$D_p(q)\ge\Psi(\cdots)$ does not follow from the recurrence alone.  A single
AB-zero/suffix-one mismatch placed before an AB multiplier peak can have large
future weight.  Therefore the local shielding lemma must be stated in weighted
form, or it must add independent bounds converting weighted debt back to
unweighted depth and delay.

This identity appears to be the right local replacement for vague statements
about "trough frequency."  The remaining global statement should be:

```text
the weighted shielding debts required at the relevant AB peaks cannot be
simultaneously realized by a large dangerous zero-address suffix.
```

That global statement is where prefix discrepancy, zero-address rigidity, and
the fixed quotient orbit must enter.

Equivalently, the recurrence alone still admits a formal borrow/repay schedule:
place negative mismatches just before useful AB peaks, let them suppress the
coupled gap, and repay with AB-one/suffix-zero mismatches after the peak.  This
schedule preserves total mismatch balance while defeating any purely local
argument.  Lemma 5 therefore needs an external compatibility input proving that
such delayed compensation cannot persist in a forced zero-address suffix.

The updated mismatch-pressure probe records these ordered-debt quantities,
together with the endpoint self-margin and the extra nonlocal gain.  At
$f=0.15,M=0.25,\eta=1.0$:

| row/cap | records | self/nonlocal | margin min/median/max | self margin min/median/max | nonlocal gain min/median/max | borrow depth min/median/max |
|---|---:|---:|---:|---:|---:|---:|
| `(233,147)`, `B=24` | `11` | `0/11` | `0.340/0.512/0.744` | `-1.081/-0.810/0.077` | `0.667/1.322/1.421` | `0/4/5` |
| `(233,147)`, `B=25` | `29` | `4/25` | `0.096/0.544/0.803` | `-1.081/-0.165/0.803` | `0.018/1.115/1.473` | `0/4/6` |
| `(317,200)`, `B=46` | `78` | `18/60` | `0.051/0.545/0.788` | `-1.086/-0.397/0.788` | `0.165/1.103/1.464` | `0/2/6` |

This separates two regimes.  Some records are self-ridge exits, especially in
row $(317,200)$.  In the genuinely nonlocal records, the endpoint often starts
well below the barrier and the certificate is created by an additional gain of
roughly `1.1--1.4`.  That gain is too large to treat as a small perturbation of
AB; it is the combined pressure of ordered mismatch recovery and multiplier
amplification.

The row $(233,147)$ B=25 panel is now locally reproduced.  It supplies the
current tightest stress case at $\eta=1.0$: starts `30130660--30130662` have
endpoint `199`, witness `134`, margin `0.096`, self margin `0.077`, and only
`0.018` nonlocal gain.  At $\eta=1.1$ these are exactly the three bad-interval
failures.  This indicates that the limiting constant issue is a near
self-ridge equality, while the nonlocal mechanism remains governed by the same
ordered debt/recovery pattern.

The exact weighted-debt probe `tools/probe_step4_weighted_debt.py` verifies
the variation identity with zero residual on the reproduced panels.  It also
separates witness direction:

| row/cap | front/back/same | shield-surplus profile | front profile | back profile |
|---|---:|---:|---:|---:|
| `(233,147)`, `B=24` | `4/7/0` | `-0.678/0.649/1.011` | `-0.678/-0.525/-0.340` | `-0.077/0.810/1.011` |
| `(233,147)`, `B=25` | `11/14/4` | `-0.803/-0.179/1.011` | `-0.771/-0.449/-0.179` | `-0.077/0.582/1.011` |
| `(317,200)`, `B=46` | `41/19/18` | `-0.788/-0.435/1.086` | `-0.757/-0.575/-0.363` | `0.487/0.656/1.086` |

For front witnesses the chronological interval ends at the certificate, so
the shielding surplus is negative by exactly the amount by which debt fails
and the barrier is crossed.  For back witnesses the interval starts at an
earlier ridge certificate and ends at the endpoint; the positive shielding
surplus measures how much weighted negative debt suppresses the later endpoint
below the barrier.

Representative nonlocal rows:

| row/cap | endpoint -> witness | margin | self | gain | balance | area | min@/recovery@ | ones |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `(233,147)`, `B=24` | `189 -> 197` | `0.340` | `-1.081` | `1.421` | `-1/0/0` | `2` | `6/8` | `6/6` |
| `(233,147)`, `B=24` | `200 -> 132` | `0.407` | `-1.011` | `1.419` | `-4/0/0` | `130` | `25/56` | `42/42` |
| `(233,147)`, `B=25` | `199 -> 134` | `0.096` | `0.077` | `0.018` | `-5/0/0` | `154` | `36/65` | `41/41` |
| `(317,200)`, `B=46` | `227 -> 224` | `0.273` | `-1.054` | `1.327` | `-1/0/0` | `1` | `1/2` | `1/1` |
| `(317,200)`, `B=46` | `105 -> 94` | `0.296` | `-0.866` | `1.162` | `-2/0/0` | `9` | `6/10` | `6/6` |

These are not proofs, but they sharpen the falsifiable pattern.  The nonlocal
certificates are not using a net one-count imbalance; they are using ordered
debt followed by recovery under AB amplification.

### Phase-Null Probe

`tools/probe_step4_ab_phase_null.py` keeps each forced suffix's quotient and
multiplier data fixed, cyclically shifts only the AB fixed-coordinate profile,
and recomputes the scalar bad-interval gap.  This tests whether the Step 4
barrier is a generic ridge-density effect or a phase-sensitive algebraic
effect.

At $\eta=1.0$, the reproduced panels give:

| row/cap | shifts | bad shifts | actual shift | shift min-gap profile |
|---|---:|---:|---:|---:|
| `(233,147)`, `B=24` | `233` | `3` | `bad=0`, gap `52699.090/88137.822/341776.602` | `-27369.870/61828.505/155768.463` |
| `(317,200)`, `B=46` | `317` | `40` | `bad=0`, gap `5047.129/207060.840/6827901.704` | `-6124.676/2843.118/6927.901` |

This rejects two extremes.  The barrier is not a phase-free density theorem:
some cyclic AB phases fail against the same forced suffix data.  But the actual
phase is also not a unique knife-edge coincidence: most row $(233,147)$ shifts
and most row $(317,200)$ shifts still pass.  The right global lemma should
therefore be a phase-compatibility theorem for forced zero-address suffixes,
not a fixed high-ridge covering theorem.

An eta-critical check gives the current constant scale:

| row/cap | $\eta$ | bad intervals | worst margin |
|---|---:|---:|---:|
| `(233,147)`, `B=25` | `1.05` | `0` | `0.046` |
| `(233,147)`, `B=25` | `1.10` | `3` | `-0.004` |
| `(317,200)`, `B=46` | `1.05` | `0` | `0.001` |
| `(317,200)`, `B=46` | `1.08` | `4` | `-0.029` |

So the conservative theorem-facing constant should remain near $\eta=1.0$,
not $1.1$.  The stress failures are self-ridge constant failures, not a new
nonlocal debt mechanism.

### Why Raw Density Is Not Enough

A first sufficient condition would be the crude counting inequality

```math
|U_i(a)|+|R_a|>|J|.
```

Then $U_i(a)\cap R_a$ would be automatic.  This is too strong in the useful
ridge range.  On the checked panels, high ridge levels such as
$a\approx1.9$ have only a few AB ridge coordinates in the suffix, while the
matching low-ceiling set can also be a small subset.  The certificates still
exist, but not because the two sets are individually dense enough to force
intersection by cardinality.

So the intuitive "troughs are too sparse" should not be interpreted as a
plain density statement.  The needed statement is ordered:

```text
the low returns of the transported ceiling orbit occur in phases that cannot
all be placed inside the AB trough arcs.
```

Equivalently, the proof must exploit the relative phase geometry of the suffix
prefix-multiplier walk and the AB mechanical ridge profile.  This is exactly
where parity-cylinder / cocycle rigidity should enter.  A counterexample would
be a forced suffix whose prefix low-return times form a sparse set but are
nevertheless synchronized with AB trough phases at every useful ridge level.

### Barrier Form Of Phase Avoidance

The negation of the ridge certificate is also useful.  Suppose, for a fixed
upper coordinate $i$, every AB ridge candidate fails.  Then for every
$j\in R_a$,

```math
C_i(j)>r_j+f-\eta\ge a+f-\eta.
```

In the forward direction, ignoring the $O(1/m_A)$ inhomogeneous term, this
requires

```math
M P_{i,j}>a+f-\eta,
```

or

```math
\log_2 P_{i,j}
>
\theta_a,
\qquad
\theta_a=\log_2\left(\frac{a+f-\eta}{M}\right).
```

For the working constants $f=0.15,M=0.25,\eta=1.0$, a high ridge level
$a=1.9$ gives

```math
\theta_a=\log_2(4.2)\approx2.07.
```

So avoiding a high AB ridge is expensive: the suffix prefix multiplier must be
more than two bits above level at that ridge phase.  Even a modest ridge
$a=1.15$ gives $\theta_a\approx0.26$ bits, explaining why the tight
row $(317,200)$ stress failures are marginal same-coordinate cases rather than
large nonlocal failures.

Thus phase avoidance can be restated as a barrier condition:

```text
at every AB ridge return from i, the suffix prefix-multiplier walk must stay
above the ridge-dependent barrier theta_a.
```

This is the most promising contradiction shape.  In a positive-denominator
near-critical row the prefix-multiplier walk has average slope

```math
\frac{u}{n}\log_2 3-1<0,
```

so it cannot maintain a positive barrier on all ridge returns in both
directions unless the ridge returns are arranged in very special phases.  The
remaining compatibility lemma should therefore be formulated as:

**Ridge-return barrier lemma.**  For every large-row dangerous zero-address
suffix and every AB-low coordinate $i$, there exists an AB ridge return
$j\in R_a$ for some useful level $a$ such that

```math
\log_2 P_{i,j}\le\theta_a+o(1),
```

with the exact inhomogeneous ceiling correction included in the final version.

This captures the intuitive obstruction more sharply than "troughs are too
sparse."  A counterexample must keep a near-critical multiplier walk above a
positive level at all mechanically recurring AB ridge phases.  The plausible
proof inputs are:

1. AB ridge phases have bounded return gaps at each useful level $a$;
2. forced dangerous suffixes have bounded prefix discrepancy on those gaps;
3. the full suffix has negative total multiplier drift, forcing low returns;
4. low returns cannot all occur in the complementary AB trough arcs without
   violating the same discrepancy bound.

### Fixed-Level Barrier Check

`tools/probe_step4_ceiling_fields.py` supports fixed ridge-level barrier checks
via repeated `--ridge-level a` flags.  This asks the stronger question: for one
chosen level $a$, does every AB-low candidate $i$ have a witness

```math
r_j\ge a,\qquad C_i(j)\le a+f-\eta?
```

The answer is mixed, which is useful.  On the checked row $(233,147)$ B=24
panel, $a=1.5$ and $a=1.9$ certify all checked candidates, but $a=1.15$ leaves
failures.  On the row $(317,200)$ B=46 panel, no single tested level among
`1.15`, `1.5`, and `1.9` certifies all candidates: `1.5` misses only two
checked candidates, while `1.9` misses many because the very high ridge set is
too sparse or too poorly placed for some ceiling fields.

This rejects the simplest fixed-level covering theorem.  The correct target
should remain adaptive:

```math
\sup_{j\in J}(r_j-C_i(j))>\eta-f,
```

or equivalently a ridge-return barrier lemma in which the useful ridge level
is chosen together with the candidate $i$ and the transported ceiling field.
The proof should not try to choose one global ridge cutoff $a$ and cover all
candidates from that set alone.

### Endpoint-Maximizer Reduction

There is an important weakening of the one-witness target.  The stronger probe
checks every candidate $i\in J$, but the scalar bad-interval theorem only needs
coordinates that attain the upper pullback endpoint

```math
\Omega_M(s)=\max_{i\in J}\frac{M-z_i}{P_i}.
```

Let $i_*$ be such a maximizer and set

```math
X_*=\Omega_M(s).
```

Then

```math
C_{i_*}(j)
=z_j+P_jX_*.
```

Since $i_*$ maximizes the upper endpoint, for every $j\in J$,

```math
\frac{M-z_j}{P_j}\le X_*,
```

and therefore

```math
C_{i_*}(j)\ge M,
\qquad
C_{i_*}(i_*)=M.
```

So for the theorem-relevant endpoint candidates, the transported ceiling orbit
has a known global minimum $M$ at $i_*$.  Because $M>f$, the floor branch
$\phi_i(j)=f-C_i(j)$ cannot help at all for these endpoint maximizers.  Step 4
reduces to the pure ridge-excursion statement

```math
\exists j\in J:\quad
r_j-C_{i_*}(j)>\eta-f.
```

Equivalently, writing the ceiling excursion above its minimum as

```math
E_{i_*}(j)=C_{i_*}(j)-M\ge0,
```

the target becomes

```math
\exists j\in J:\quad
r_j-E_{i_*}(j)>\eta+M-f.
```

For the working constants, the right side is

```math
\eta+M-f=1.10.
```

This is much sharper than the previous all-coordinate version.  It says:

```text
the endpoint ceiling orbit has a trough at i_*; some AB ridge phase must occur
before the ceiling excursion above that trough has consumed the ridge height.
```

The phase-avoidance debt is now more concrete.  A counterexample must arrange
that every AB ridge phase occurs only where the endpoint ceiling excursion
$E_{i_*}$ is at least $r_j-(\eta+M-f)$.  Since $E_{i_*}$ has a known zero
minimum and evolves by the same near-critical suffix cocycle, this should be
easier to attack than the all-$i$ neutral-window formulation.

`tools/probe_step4_ceiling_fields.py` reports these transition diagnostics:
the weakest upper-band candidate, its best witness, the best one-witness
margin, the best floor and ridge margins, the local ceiling value, the AB
ridge height, witness distance, the floor-neutral run length, and the number
of active coordinates certified by a one-witness inequality.

Fast reads at $f=0.15,M=0.25,\eta=1.0$:

| row/cap | records | active coordinates | endpoint surplus min/median/max | all-coordinate surplus min/median/max | floor-neutral run | worst mechanism |
|---|---:|---:|---:|---:|---:|---|
| `(233,147)`, `B=24` | `11` | `1947` | `0.340/0.512/0.744` | `0.340/0.512/0.744` | `177/177/177` | all ridge |
| `(317,200)`, `B=46` | `78` | `17394` | `0.051/0.545/0.788` | `0.051/0.545/0.788` | `223/223/223` | all ridge |

In these verified panels, the proof-relevant endpoint maximizers are also the
worst all-coordinate cases.  That need not be assumed in the theorem, but it
confirms that the stronger probe is not hiding a different obstruction in the
current data.

At $\eta=1.1$, the same row $(317,200)$ panel has `4` upper-coordinate
failures and worst surplus min/median/max `-0.049/0.445/0.688`.  The failing
coordinates are the same tight self-ridge cases with $C_i(i)=M=0.25$ and
$r_i\approx1.151$, so the stress failure is a constant-threshold issue at
marginal AB ridges rather than a new nonlocal mechanism.

The thin row $(317,200)$ margin is the most useful falsification target: any
proof of the neutral-window ridge lemma should explain why a ridge excess of
this type cannot disappear asymptotically or under a worse forced suffix.

### Max-Plus Envelope View

The fixed-level checks show that a global ridge cutoff is too rigid.  The
one-witness target should be treated adaptively:

```math
\sup_{j\in J}(r_j-C_i(j))>\kappa,
\qquad
\kappa=\eta-f.
```

An equivalent dual view removes the moving-window language entirely.  Write

```math
z_j=\frac{q_j}{m_A},
\qquad
t_i=\frac{M-z_i}{P_i}.
```

Then

```math
C_i(j)=z_j+P_jt_i,
```

so the ridge certificate for coordinate $i$ is

```math
\max_{j\in J}\{r_j-z_j-P_jt_i\}>\kappa.
```

Define the upper envelope

```math
F(t)=\max_{j\in J}\{r_j-z_j-P_jt\}.
```

The adaptive one-witness lemma is therefore the discrete envelope domination

```math
F(t_i)>\kappa
\qquad(i\in J).
```

This is exactly the ridge part of the pullback separation, but it is more
geometric: the adjusted AB ridge lines must dominate the upper-band pullback
grid $t_i$.  The advantage is that it removes all window language.  A proof
could try to show that every exposed upper-band pullback $t_i$ lies under the
upper hull of adjusted ridge lines with a uniform vertical gap.

The likely simplification is to study only envelope vertices.  If $t_i$ lies
between consecutive breakpoints of $F$, the active witness $j$ is fixed and no
new argument is needed.  Thus the proof may reduce to showing that the
dangerous pullback grid cannot place one of its points in a low gap between
adjacent ridge-envelope faces.  In that form the obstruction is not "all
neutral returns avoid ridges," but:

```text
the upper-band pullback grid cannot thread the valleys of the adjusted
ridge-line envelope.
```

This looks compatible with a minimax or convex-dual proof.  It also keeps the
two-witness Farkas fallback nearby: if a one-line ridge envelope gap exists,
the next possible certificate is a bracketing pair of adjacent envelope faces.

The envelope view gives another concise theorem target:

**Adjusted ridge-envelope no-gap lemma.**  For every large-row dangerous
zero-address suffix, the pullback grid

```math
\left\{t_i=\frac{M-z_i}{P_i}:i\in J\right\}
```

does not meet the sublevel set

```math
\{t:F(t)\le\kappa\}.
```

Equivalently, every component of the low-envelope set is avoided by the
upper-band pullback grid.  This may be easier to prove than a direct
return-time statement because both sides live in the same entrance-coordinate
line.  If this no-gap lemma fails in the continuum but not on admissible
integer amplitudes, the discrete-amplitude fallback should replace it by the
same statement restricted to the admissible residue grid.

### Agnostic Reviewer Read

Three adversarial reads of the current target point to the same technical
pressure points.

**Reviewer A: continuum adversary.**  The strong statement may fail for fake
real amplitudes even if it succeeds for admissible integer amplitudes.  A bad
continuum suffix could tune $C_i(j)$ just below ridge phases and keep
$\Gamma_i\le0$ without corresponding to any valid residue class.  Necessary
hypothesis: either prove the continuum separation directly from forced suffix
structure, or explicitly state the fallback discrete-amplitude version using
$q_B=r_2(s)$ and low-address prefix constraints.  Fast diagnostic: search for
records where $\min_i\Gamma_i$ is small while the scalar bad interval is still
empty, then test nearby $\eta$ values until the continuum interval opens.

**Reviewer B: phase-avoidance adversary.**  AB ridges have bounded gaps in
the AB word, but the neutral windows are defined by the forced suffix
cocycle, not by AB phase alone.  The failure mode is systematic
phase-avoidance: every neutral window could be short or shifted into AB trough
neighborhoods.  Necessary hypothesis: a compatibility lemma tying the
zero-address parity cylinder / cocycle phase to AB mechanical phase.  Fast
diagnostic: for each weakest candidate, record the neutral-window length and
the phase distance from the best ridge witness to the nearest endpoint of the
window.

**Reviewer C: local-ceiling adversary.**  The one-witness certificate may be
too strong even when bad-interval separation is true; the true certificate
could require two bracketing witnesses.  Necessary hypothesis: either show the
temporal transition field has a one-sided ridge excess, or keep the Farkas
two-witness certificate as a fallback.  Fast diagnostic: when
$\min_i\Gamma_i$ is near zero, compute the best two-witness affine certificate
for the same candidate and compare its margin.

This review does not invalidate the route.  It clarifies that the next proof
attempt should not merely cite AB ridge density.  It must prove that forced
zero-address suffixes cannot arrange neutral transition windows to avoid
ridge phases, or else the proof should drop to the discrete-amplitude fallback.

### Farkas / Bracketing Certificate

The one-witness transition lemma is the preferred certificate form because it
uses the temporal affine cocycle.  A more generic Farkas/bracketing certificate
remains available if the proof later needs to ignore temporal order and work
only with slopes.

For a candidate upper-band coordinate $i$, it is enough to find a small witness
set $W_i\subset J$ such that the lower constraints

```math
Y_j(X)\ge L_j(\eta)\qquad(j\in W_i)
```

force

```math
Y_i(X)>M m_A.
```

In one dimension, a two-witness certificate is the natural target.  Write

```math
Y_j(X)=a_jX+b_j.
```

If $a_i$ lies between $a_{j_-}$ and $a_{j_+}$, choose
$0\le\lambda\le1$ with

```math
a_i=\lambda a_{j_-}+(1-\lambda)a_{j_+}.
```

Then the two lower constraints imply

```math
Y_i(X)
\ge
\lambda L_{j_-}(\eta)+(1-\lambda)L_{j_+}(\eta)
-\lambda b_{j_-}-(1-\lambda)b_{j_+}+b_i.
```

Therefore a certificate for coordinate $i$ is

```math
\lambda L_{j_-}(\eta)+(1-\lambda)L_{j_+}(\eta)
>
M m_A
\lambda b_{j_-}+(1-\lambda)b_{j_+}-b_i.
```

This is the affine-dual version of "bracketing ridges enter the lower hull,"
but it avoids fixing a ridge threshold $a$ or tolerance $\tau$.

The generic analytical target would be:

**Threshold-forces-band-exit lemma.**  In the large-row dangerous suffix class,
every coordinate $i\in J$ admits a bounded-size bracketing certificate, ideally
with two witnesses, proving that the shifted-threshold constraints force
$Y_i(X)>M m_A$.

If this holds, then $\mathcal B_\eta=\varnothing$ and Lemma 5 follows.

The pullback normal form shows that this can usually be sharpened: the desired
bounded-size certificate should be one temporal witness, not a two-slope
bracket, unless the local-transition inequality fails and the proof must fall
back to slope convexity.

## Diagnostic Sufficient Route: Support-Spread

Support spread remains a useful sufficient mechanism and diagnostic, but it is
not the primary theorem coordinate because it loses the automatic optimization
already present in $\mu_s$.

For $\tau\ge0$, define the near-minimum support

```math
S_\tau(E)
=
\left\{
j\in J:
Y_j(E)\le\min_{i\in J}Y_i(E)+\tau m_A
\right\}.
```

For a ridge threshold $a>0$, define the AB ridge set

```math
R_a
=
\{j\in J:h_A(j)\ge a m_A\}.
```

A sufficient analytical lemma is:

**Support-spread lemma.**  In the large-row dangerous suffix class, there are
fixed constants $a,\tau>0$ such that for every admissible $E=X-q_B$ with
$X\in I_s(f,M)$,

```math
S_\tau(E)\cap R_a\ne\varnothing,
```

and

```math
f+a-M-\tau\ge\eta.
```

Indeed, if $j\in S_\tau(E)\cap R_a$, then

```math
Y_j(X)\le \min_iY_i(X)+\tau m_A\le(M+\tau)m_A,
```

so

```math
\mu_s(X;f)
\ge
f+\frac{h_A(j)}{m_A}-\frac{Y_j(X)}{m_A}
\ge
f+a-M-\tau
\ge\eta.
```

This recovers the shifted-margin lemma.  The full shifted margin is stronger
because it optimizes over all effective values of $a$ and $\tau$.  Therefore
fixed-threshold support spread should be used to understand witnesses and
possible certificates, not as a replacement for the bad-interval formulation.

### Equivalent Bad Configuration

The support-spread lemma fails exactly when some admissible $E$ has

```math
S_\tau(E)\subseteq T_a,
\qquad
T_a=\{j\in J:h_A(j)<a m_A\}.
```

So the structural question becomes:

```text
Can the forced integer-itinerary lower hull stay trapped inside the AB-low
trough set T_a throughout the admissible band?
```

This is sharper than the general shifted-margin statement.  It separates the
two ingredients that look analytically accessible:

1. **AB ridge geometry:** the AB-low set $T_a$ is a controlled union of trough
   neighborhoods, while $R_a$ has bounded gaps at the large-row scale.
2. **Lower-hull support spread:** for forced balanced suffixes, the
   near-minimum support $S_\tau(E)$ cannot remain inside those trough
   neighborhoods for every admissible $E$.

### Line-Family Form

For each possible low support index $i\in T_a$, the bad event that $i$ is a
suffix minimum and every ridge is above the $\tau$ window is the interval
condition

```math
Y_i(E)\le Y_k(E)\qquad(k\in J),
```

and

```math
Y_j(E)>Y_i(E)+\tau m_A\qquad(j\in R_a).
```

Using $Y_j(E)=q_j+P_jE$, this becomes a finite system of linear inequalities
in $E$:

```math
(q_i-q_k)+(P_i-P_k)E\le0,
```

and

```math
(q_j-q_i)+(P_j-P_i)E>\tau m_A.
```

Thus the bad set is a union of explicit intervals:

```math
\mathcal B_{a,\tau}
=
\bigcup_{i\in T_a}
\left\{
E:
i\in\operatorname*{argmin}_{k\in J}Y_k(E),
\quad
Y_j(E)>Y_i(E)+\tau m_A\ (j\in R_a)
\right\}.
```

The analytical support-spread target is:

```math
(I_s(f,M)-q_B)\cap\mathcal B_{a,\tau}=\varnothing
```

for the large-row dangerous suffix class.

This interval formulation is useful because it suggests a proof by bracketing:
show that every AB-low candidate minimizer $i$ has ridge coordinates on one or
both sides whose slopes $P_j$ and intercepts $q_j$ force a crossing inside the
admissible band.

### Hard Sublemma

The core hard sublemma is therefore:

**Lower-hull support-spread sublemma.**  For a forced, large-row,
low-discrepancy integer-itinerary suffix, every AB-low lower-hull minimizer
$i\in T_a$ is bracketed by AB-ridge coordinates $j_-,j_+\in R_a$ such that
the inequalities

```math
Y_{j_\pm}(E)>Y_i(E)+\tau m_A
```

cannot both hold for any $E$ whose suffix minimum lies in
$[f m_A,M m_A]$.

Equivalently, at least one bracketing ridge enters the near-minimum support:

```math
\min(Y_{j_-}(E),Y_{j_+}(E))
\le
Y_i(E)+\tau m_A.
```

This is the first serious analytical target.  It would turn the gut-level AB
patterning intuition into a line-family proof.

## Plausible Routes To The Bridge

### Route 1: Lower-Hull / AB Ridge Interleaving

Show that the breakpoints and minimizers of the line family

```math
q_j+P_jE
```

must interleave with a fixed positive-density set of high AB ridge coordinates.
This would prove the strong continuum lemma.

Needed input: a large-row structural relation between the suffix multiplier
prefixes $P_j$, quotient orbit $q_j$, and AB mechanical ridge phases.

### Route 2: Discrete Amplitude

If Route 1 is false for continuum $E$, use quotient rigidity and low-address
prefix constraints:

```math
q_B=r_2(s),\qquad E=X_B-q_B\in\mathcal A_B(s).
```

Then prove that bad lower-hull intervals contain no admissible $E$ values.

Needed input: a prefix-amplitude exclusion lemma, likely in terms of the
closure coordinate $E_B/D$ or finite low-address congruence classes.

### Route 3: Suffix-Band Split

If the strong band $I_s(f,M)$ is too wide, split by the actual suffix minimum:

```math
\min_JY(X)\le M_0m_A
```

versus

```math
M_0m_A<\min_JY(X)\le M_1m_A.
```

The upper tail case must then be handled by an outside-suffix active-well or
closure-amplitude argument.

Needed input: proof that the upper tail regime cannot also satisfy
AB-centered stability.

## Current Conclusion

The exact reductions do not yet contain the missing proof.  They reduce Step 4
to a precise one-dimensional bad-interval infeasibility problem.

The next useful proof work is therefore not another broad data scan.  It is to
attack the threshold-forces-band-exit lemma directly:

```text
If all shifted AB threshold constraints hold, can any suffix coordinate still
lie in the admissible upper band?
```

The analytical form is:

```math
\mathcal B_\eta=\varnothing.
```

Here $\mathcal B_\eta$ is the interval set where every line clears its shifted
AB threshold but at least one line still lies below $M m_A$.  A proof should
try to give each possible upper-band coordinate a Farkas/bracketing certificate
from a small set of shifted-threshold constraints.

If such bad intervals survive in the continuum but contain no admissible
low-address amplitudes, the proof must use the discrete-amplitude version.  If
bad intervals contain actual dangerous amplitudes, the strong shifted-margin
route fails and the proof must use a band split or scale transfer.

## Reviewer Panel Read

Three independent reviewers converged on the same adjustment:

- keep $\mu_s(X;f)$, or equivalently the bad-interval set
  $\mathcal B_\eta$, as the theorem-facing object;
- treat fixed-threshold support spread as a diagnostic certificate, not the
  main lemma;
- look for one-dimensional bracketing/Farkas certificates tying shifted AB
  thresholds to every possible upper-band coordinate;
- do not expect AB/Green stability alone to prove Step 4, because that
  stability is downstream of the centered damage being produced.

A quick support-spread check on the locally reproduced row $(233,147)$ B=24
records also points the same way.  Fixed thresholds such as $a=1.9$ and
$\tau=0.5$ are brittle diagnostics, while the optimized shifted margin remains
positive on the verified panel.  This supports using support spread only as a
witness diagnostic and using the shifted-margin bad-interval formulation for
proof.

## Fast Bad-Interval Check

`tools/probe_step4_bad_interval.py` implements the scalar bad-interval test on
the active half-open suffix $J=[B,N)$.  It is linear in suffix length per record
for fixed $\eta$, avoiding the quadratic all-crossings minimization in
`tools/probe_step4_shifted_margin.py`.

On the locally reproduced row $(233,147)$ records with $f=0.15,M=0.25$:

| row/cap | $\eta$ | records | bad intervals | read |
|---|---:|---:|---:|---|
| `(233,147)`, `B=24` | `1.0` | `11` | `0` | matches shifted-margin min $>1$ |

On converted row $(317,200)$ high-row supplied-frontier records with
`B=46,C=48`, the same check gives:

| row/cap | $\eta$ | records | bad intervals | read |
|---|---:|---:|---:|---|
| `(317,200)`, `B=46` | `1.0` | `78` | `0` | high-row sanity check passes |
| `(317,200)`, `B=46` | `1.1` | `78` | `4` | current margin scale is near `1` |

This is not a proof, but it confirms that the bad-interval inequality captures
the same obstruction as the older shifted-margin minimization and is much
better suited for algebraic certificate searches.
