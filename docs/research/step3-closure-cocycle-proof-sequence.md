# Step 3 Closure-Cocycle Proof Sequence

Date: 2026-06-16

Status: forward proof-sequence document for the closure-cocycle formulation.
This is not an append-only experiment log.  It is the current theorem-facing
program extracted from the Step 3 integer-supply spike.

## Larger Objective

The larger Step 3 objective is a cycle-bound route.  In a near-neutral
cycle-relevant row, a positive integer return must keep enough AB-normalized
lower-envelope floor to pass the known cycle bottlenecks.  The empirical
integer-supply signal says that real supplied near-return windows appear to
lose that floor with row length.

The desired theorem is therefore an integer-contact floor ceiling:

```text
under the actual integer / low-entry / near-return constraints,
high AB floor falls away with row length.
```

If this ceiling is exponential, or simply strong enough to sit below the
cycle-required floor after the finite verified front, then large positive
cycles are excluded.  This document isolates one possible mechanism for that
ceiling: low-entry near-return requires exponentially small base-lift closure
error, while AB-like high-floor structure should prevent such alignment.

This is not yet a Collatz proof document.  It is the proof-sequence document
for the closure-error lemma path that could supply the Step 3 floor ceiling.

## Context Links

Primary source trail:

- `step3-integer-supply-spike.md`: append-style research log for the integer
  contact spike.
- `step3-closure-cocycle-probe-log.md`: append-style empirical log for
  closure-cocycle probe results, hypothesis testing, and sequential findings.
- `step3-integer-itinerary-ab-mismatch-spike.md`: active proof spike for the
  hard bridge between long integer-itinerary suffixes and AB-like
  lower-envelope damage.
- `step3-centered-envelope-working-log.md`: fresh append-style log for the
  current centered-envelope phase: direct $G_A^-(w)\gg1/n$ damage,
  high-AB-ridge / low-word-height witnesses, and the expanded shadow-basin
  Step 4 relation.  Scale transfer is retained there only as a fallback
  localization mechanism.
- `step3-integer-supply-summary.md`: coherent historical summary of the Step 3
  spike through the integer-supply / Green / phase frontier.
- `step3-algebraic-formulation-spike.md`: derivation log for the algebraic
  formulation, including the first closure-cocycle identities.
- `ab-green-floor-loss-program.md`: broader review-facing program note for AB
  Green floor loss and the cycle-bound motivation.
- `supplied-floor-bound-scenarios.md`: best-case cycle-bound implications of
  supplied AB-floor ceilings.
- `step3-algebraic-literature-scan.md`: broad non-Collatz literature context
  around symbolic dynamics, cocycles, and Diophantine approximation.

The new proof sequence begins where the algebraic formulation spike lands:

```text
real layer:      fixed-coordinate orbit X_j(w);
integer layer:   cylinder-residue orbit R_j(w);
obstruction:     AB-like lower-envelope structure should prevent
                 exponentially accurate low-entry base-residue alignment.
```

## Headline Conditional Result

The result we are trying to prove has the following conditional form.

Let $\operatorname{Floor}_{\text{AB}}(w)$ denote the row-normalized
lower-envelope floor of $w$.  Let $\mathcal L_*(n,u,B,Q)$ be the rooted
low-entry near-return language defined below.

Assume:

1. **Closure identities.**  Lemmas 1-8 below hold, so low-entry near-return is
   exactly an upper bound on the normalized base-lift closure error $K_j$.
2. **Base-lift closure barrier.**  For an AB-like high-floor class
   $\mathcal D_A(\epsilon,\eta)$,

   ```math
   (w,j)\in\mathcal D_A(\epsilon,\eta),\quad 0<R_j<2^B
   \quad\Longrightarrow\quad
   |K_j|\ge 2^{-\Gamma(n,\epsilon,\eta,B)}.
   ```

3. **Class coverage or dichotomy.**  Any cycle-dangerous high-floor word is
   either in $\mathcal D_A(\epsilon,\eta)$ or already satisfies

   ```math
   \operatorname{Floor}_{\text{AB}}(w)\le \Theta(n,u,B,Q).
   ```

4. **Cycle bridge.**  Every large positive cycle supplies a rooted window to
   which the low-entry theorem applies, or the large-lift complement is bounded
   separately.

Then if

```math
\Gamma(n,\epsilon,\eta,B)<n-B-1+Q,
```

the AB-like class is excluded from $\mathcal L_*(n,u,B,Q)$, so

```math
\sup_{(w,j)\in\mathcal L_*(n,u,B,Q)}
\operatorname{Floor}_{\text{AB}}(w)
\le
\Theta(n,u,B,Q).
```

If $\Theta$ decays exponentially in $n$, or crosses below the cycle-required
floor threshold with adequate margin, then the large-cycle regime is eliminated
after the finite front check.

The falsification gates below are designed to pressure assumptions 2 and 3
before we invest in polished theorem writing.

## Simplified Target Geometry

The first local-response probes suggest a simpler theorem shape than the
original single $K_j$ barrier.

Define the root-entry and closure-precision coordinates:

```math
e_j=\log_2 R_j,\qquad
c_j=-\log_2|K_j|.
```

The exact return identity gives

```math
Q_j(R_j)
=
c_j+\log_2\min(R_j,T_j(R_j))-(n-1).
```

Therefore a rooted word can lie in $\mathcal L_*(n,u,B,Q)$ only if:

```math
e_j<B
```

and, since $\min(R_j,T_j(R_j))\le R_j<2^B$,

```math
c_j>n-1-B+Q.
```

So the low-entry near-return target is an upper-left region in the
$(e_j,c_j)$ plane:

```text
small residue entry, very high K precision.
```

This splits the proof into two simpler barriers:

1. **Entry barrier.**  AB-like high-floor words have no roots with
   $R_j<2^B$.
2. **Closure barrier.**  If an AB-like word does have a root with $R_j<2^B$,
   then its $K$ precision is still too low:

   ```math
   c_j\le n-1-B+Q.
   ```

The first Gate 1 data falls entirely under the entry barrier: for row
$(89,56)$ at $B=22$, AB and all H2 moves have zero roots below the cap.  Thus
the immediate target should be the entry barrier for bounded AB perturbations,
with the $K_j$ closure barrier reserved for the first class where low-entry
roots actually appear.

## Problem Being Isolated

For a fixed positive-denominator row $(n,u)$, write

```math
M=2^n,\qquad D=2^n-3^u,\qquad H=2^{n-1}.
```

A rooted parity word $(w,j)$ has two cyclic orbits:

1. a real fixed-coordinate orbit

   ```math
   X_j(w)=\frac{\rho_j(w)}{D};
   ```

2. a least nonnegative parity-cylinder residue orbit

   ```math
   R_j(w)\in\{0,\ldots,M-1\}.
   ```

The low-entry near-return condition is a statement about the base residue:

```text
R_j is small, and T_j(R_j) is very close to R_j.
```

The observed supplied-floor loss says that when this condition is imposed, the
AB-normalized lower-envelope floor drops far below the symbolic AB-local
frontier.

The new path tries to prove this through a closure cocycle measuring how the
real fixed-coordinate orbit fails to align with the integer cylinder section.

## Main Objects

For a bit $b\in\{0,1\}$ define

```math
C_b(t)=\frac{(1+2b)t+b}{2},
\qquad
a_b=\frac{1+2b}{2}.
```

The fixed-coordinate orbit satisfies

```math
X_{j+1}=C_{w_j}(X_j).
```

The residue orbit satisfies the same branch recurrence only modulo $H$:

```math
R_{j+1}\equiv C_{w_j}(R_j)\pmod H.
```

Define the carry/source term $\kappa_j$ by

```math
R_{j+1}=C_{w_j}(R_j)+\kappa_jH.
```

Then the normalized closure gap

```math
g_j=\frac{R_j-X_j}{H}
```

satisfies the exact linear cocycle

```math
g_{j+1}=a_{w_j}g_j+\kappa_j.
```

The proof-facing variable is the normalized closure error

```math
K_j=
\left(1-\frac{3^u}{M}\right)g_j.
```

This removes the large resolvent factor and is exactly tied to the base-lift
return error.  If

```math
E_j=\rho_j-DR_j,
```

then

```math
K_j=-\frac{E_j}{MH}=-\frac{2E_j}{M^2},
```

and

```math
T_j(R_j)-R_j=-HK_j.
```

So $K_j$ is the correct theorem variable.  Phase is only a projection:

```math
\phi_j
=
\operatorname{dist}\left(\frac{g_j}{2},\mathbb Z\right).
```

Phase detects closeness to some cylinder lift.  The low-entry theorem needs
the stronger base-lift statement that $K_j$ is small.

## Rooted Low-Entry Near-Return Language

The theorem target should be rooted:

```math
\mathcal L_*(n,u,B,Q)
=
\left\{
(w,j):
\begin{array}{l}
|w|=n,\ \sum_iw_i=u,\\
0<R_j<2^B,\\
Q_j(R_j)\ge Q
\end{array}
\right\}.
```

Here

```math
Q_j(R_j)
=
\log_2
\frac{\min(R_j,T_j(R_j))}{|T_j(R_j)-R_j|}.
```

The exact low-entry inequality is:

```math
Q_j(R_j)\ge Q
\quad\Longleftrightarrow\quad
|K_j|
\le
\frac{2^{-Q}}{H}\min(R_j,T_j(R_j)).
```

If $0<R_j<2^B$, then

```math
|K_j|<2^{B-n+1-Q}.
```

Thus low-entry near-return is an exponentially small base-lift closure-error
condition when $B$ is substantially below $n$.

## Foundational Lemmas: Formal Core

This section records the elementary part that should now be treated as stable
scaffolding.  Later probe work should pressure the entry-barrier and coverage
claims, not these identities.

### Lemma A: Low-Entry Base Slice

Let $w^{(j)}$ be the cyclic word rooted at $j$, with parity-cylinder residue
$R_j$ modulo $M=2^n$.  If a positive integer $x$ realizes the rooted word and
$0<x<2^B$ with $B<n$, then

```math
x=R_j.
```

Proof sketch.  All positive integers realizing the rooted word lie in the
single residue class

```math
x\equiv R_j \pmod M.
```

Since $0\le R_j<M$ and $0<x<M$, the only representative in that interval is
$R_j$.  Thus low-entry supply with $B<n$ removes the lift parameter
$x=R_j+kM$.

Consequence:

```math
0<x<2^B,\quad B<n
\quad\Longrightarrow\quad
0<R_j<2^B.
```

The current theorem path is therefore a base-residue theorem.  It does not yet
cover large lifts $R_j+kM$.

### Lemma B: Base-Lift Endpoint And $K_j$

Let

```math
X_j=\frac{\rho_j}{D},\qquad
E_j=\rho_j-DR_j,\qquad
H=2^{n-1}.
```

For the rooted affine return based at $R_j$,

```math
T_j(R_j)-R_j=\frac{E_j}{M}.
```

The normalized closure error

```math
K_j=-\frac{E_j}{MH}=-\frac{2E_j}{M^2}
```

satisfies the exact endpoint identity

```math
T_j(R_j)-R_j=-HK_j.
```

Proof sketch.  The rooted return has the form

```math
T_j(x)=\frac{3^u x+\rho_j}{M}.
```

Using $D=M-3^u$,

```math
T_j(R_j)-R_j
=\frac{3^uR_j+\rho_j-MR_j}{M}
=\frac{\rho_j-DR_j}{M}
=\frac{E_j}{M}
=-HK_j.
```

### Lemma C: Low-Entry Precision Inequality

For

```math
Q_j(R_j)=
\log_2\frac{\min(R_j,T_j(R_j))}{|T_j(R_j)-R_j|},
```

the near-return condition $Q_j(R_j)\ge Q$ is equivalent to

```math
|K_j|
\le
\frac{2^{-Q}}{H}\min(R_j,T_j(R_j)).
```

If additionally $0<R_j<2^B$, then

```math
|K_j|<2^{B-n+1-Q}.
```

Equivalently, with

```math
e_j=\log_2 R_j,\qquad c_j=-\log_2|K_j|,
```

any rooted low-entry near-return must lie in the upper-left target region

```math
e_j<B,\qquad c_j>n-1-B+Q.
```

This is the main algebraic simplification for the next probes.  Gate 1 should
try to falsify the entry half $e_j<B$ inside AB-like high-floor classes before
spending effort on $K_j$ cancellation.

## Proof Sequence

### Lemma 1: Low-Entry Base Slice

If $B<n$, $0<x<2^B$, and $x$ realizes the rooted word $w^{(j)}$, then

```math
x=R_j.
```

This is the entry point for exact low-entry supply.  It is elementary but also
marks a limitation: it does not yet cover large lifts $R_j+kM$.

### Lemma 2: Fixed-Coordinate Recurrence

Prove:

```math
X_{j+1}=C_{w_j}(X_j).
```

Equivalent numerator form:

```math
\rho_{j+1}
=
\frac{(1+2w_j)\rho_j+w_jD}{2}.
```

### Lemma 3: Residue Recurrence Modulo $H$

Prove:

```math
R_{j+1}\equiv C_{w_j}(R_j)\pmod H.
```

This is where the cylinder section loses one bit and creates the carry source.

### Lemma 4: Carry Source And Range

Prove that

```math
R_{j+1}=C_{w_j}(R_j)+\kappa_jH,
```

with

```math
\kappa_j\in\{0,1\}\quad\text{if }w_j=0,
```

and

```math
\kappa_j\in\{-2,-1,0,1\}\quad\text{if }w_j=1.
```

Then characterize which $\kappa$ sequences are admissible.  The alphabet is
small, but not arbitrary.

### Lemma 5: Closure-Gap Cocycle

Prove:

```math
g_{j+1}=a_{w_j}g_j+\kappa_j.
```

and the cyclic solution:

```math
g_j
=
\frac{1}{1-3^u/M}
\sum_{t=0}^{n-1}
\kappa_{j+t}
\prod_{m=t+1}^{n-1}a_{w_{j+m}},
```

with cyclic indices.

This reduces alignment to a weighted finite-source sum.

### Lemma 6: Normalized Closure Error

Prove:

```math
K_j=-\frac{E_j}{MH}=-\frac{2E_j}{M^2},
\qquad
T_j(R_j)-R_j=-HK_j.
```

This is the central bridge from word algebra to endpoint return.

### Lemma 7: Low-Entry Near-Return Bound

Prove:

```math
Q_j(R_j)\ge Q
\quad\Longleftrightarrow\quad
|K_j|
\le
\frac{2^{-Q}}{H}\min(R_j,T_j(R_j)).
```

and therefore, under $0<R_j<2^B$:

```math
|K_j|<2^{B-n+1-Q}.
```

### Lemma 8: Phase Projection

Prove:

```math
\phi_j=
\operatorname{dist}\left(\frac{g_j}{2},\mathbb Z\right).
```

This demotes phase to a diagnostic projection.  It is still useful in plots,
but the proof variable is $K_j$.

## First Barrier Target

Define an AB-like high-floor class $\mathcal D_A(\epsilon,\eta)$ in rooted or
cyclic fixed-coordinate terms.  Initially this may use:

- high relative lower-envelope floor;
- bounded Green/lower-envelope defect;
- bounded local perturbation depth from AB, for the first restricted theorem.

The first nontrivial target should be an entry barrier.  In restricted form:

```text
AB plus bounded perturbations have no positive roots below the low-entry cap.
```

In inequality form, prove or falsify:

```math
(w,j)\in\mathcal D_A(\epsilon,\eta,d),\quad R_j>0
\quad\Longrightarrow\quad
\log_2 R_j\ge n-C(\epsilon,\eta,d).
```

If $B<n-C(\epsilon,\eta,d)$, then the class is excluded from
$\mathcal L_*(n,u,B,Q)$ before the closure-precision condition is considered.

The empirical Gate 1 target is therefore:

```math
E_{\min}(w)=\min_{j:R_j>0}\log_2 R_j,
\qquad
\delta_{\text{entry}}(w)=n-E_{\min}(w).
```

Bound $\delta_{\text{entry}}$ over AB-local high-floor / low-Green cohorts.
The current probes suggest $\delta_{\text{entry}}$ is small relative to $n$
for AB and bounded AB perturbations, while exact low-entry supply has
$E_{\min}(w)\le B$ only after substantial floor and Green degradation.

Important coordinate convention: H2/H4/swap-depth labels are not theorem
coordinates.  They are only finite source families used to stress the claim.
The cleaner algebraic coordinate is the triangular parity-cylinder address of
the rooted word.

For a rooted word, write

```math
R=\sum_{t=0}^{n-1}\ell_t2^t,\qquad \ell_t\in\{0,1\},
```

where the bits $\ell_t$ are generated by the triangular parity constraints.
Low entry $R<2^B$ is equivalent to

```math
\ell_t=0\quad\text{for all }t\ge B.
```

Thus a certificate for failure of low entry is any set bit $\ell_h=1$ with
$h\ge B$.  A row-scale entry certificate with constant $C$ is the stronger
statement that some set bit satisfies

```math
h\ge n-C.
```

The next proof target should be stated in these address-bit terms:

```text
AB-like lower-envelope structure forces a high triangular address bit.
```

This avoids treating Hamming distance as structural.  H2 remains useful only
because it is a small enumerable source family where address-bit certificates
can be audited exactly.

## Triangular Address Recurrence And Itinerary Lemma

This is the cleaner algebraic object behind the entry barrier.

For a rooted word $w=(w_0,\ldots,w_{n-1})$, let

```math
s_j=\sum_{i<j}w_i,
```

and write the length-$j$ accelerated prefix as

```math
x_j=\frac{3^{s_j}x+A_j}{2^j}.
```

The offset $A_j$ is determined by

```math
A_0=0,
```

and

```math
A_{j+1}=
\begin{cases}
A_j,& w_j=0,\\
3A_j+2^j,& w_j=1.
\end{cases}
```

Let the parity-cylinder residue be built bit by bit:

```math
R^{<j}=\sum_{i<j}\ell_i2^i.
```

Define the triangular quotient

```math
q_j=\frac{3^{s_j}R^{<j}+A_j}{2^j}.
```

The construction guarantees $q_j\in\mathbb Z$.  The next residue bit is exactly

```math
\ell_j\equiv w_j-q_j\pmod 2,
\qquad
\ell_j\in\{0,1\}.
```

After choosing $\ell_j$, the quotient updates by

```math
q_{j+1}
=
\frac{(1+2w_j)q_j+(1+2w_j)3^{s_j}\ell_j+w_j}{2}.
```

This is the triangular transducer:

```text
(w_j, q_j, s_j) -> ell_j -> q_{j+1}.
```

### Lemma D: Exact High-Suffix Itinerary Equivalence

For $B<n$, the following are equivalent for the rooted parity-cylinder
residue $R$:

```math
R<2^B;
```

```math
\ell_j=0\qquad (B\le j<n);
```

and

```math
q_{j+1}=C_{w_j}(q_j)\qquad (B\le j<n).
```

Equivalently, the high suffix $w_B,\ldots,w_{n-1}$ is the ordinary
accelerated parity itinerary of the integer $q_B$.

Proof.  Since

```math
R=\sum_{t=0}^{n-1}\ell_t2^t,\qquad \ell_t\in\{0,1\},
```

the inequality $R<2^B$ is equivalent to $\ell_t=0$ for every $t\ge B$.
Substituting $\ell_j=0$ into the triangular quotient update gives

```math
q_{j+1}
=
\frac{(1+2w_j)q_j+w_j}{2}
=C_{w_j}(q_j).
```

Conversely, if $q_{j+1}=C_{w_j}(q_j)$ in the triangular update, then

```math
(1+2w_j)3^{s_j}\ell_j=0.
```

Since $(1+2w_j)3^{s_j}>0$ and $\ell_j\in\{0,1\}$, this forces
$\ell_j=0$.  Thus the recurrence equality on the high suffix is equivalent to
vanishing high address bits, hence to $R<2^B$.

The parity interpretation follows because the address-bit rule is

```math
\ell_j\equiv w_j-q_j\pmod 2.
```

Therefore $\ell_j=0$ exactly says

```math
q_j\equiv w_j\pmod 2
\qquad (B\le j<n),
```

so $C_{w_j}(q_j)$ is an integer at every high-suffix step and the suffix word
is an actual integer itinerary of $q_B$.  A high address bit $\ell_h=1$ is
exactly a suffix parity mismatch:

```math
q_h\not\equiv w_h\pmod 2.
```

Thus the entry-barrier proof can be rephrased without Hamming coordinates:

```text
AB-like lower-envelope structure prevents the high suffix from being an
integer parity itinerary for the triangular quotient q_B.
```

Or, in certificate form:

```math
F_A(w)\ge f,\quad G_A^-(w)\le c/n
\quad\Longrightarrow\quad
\exists h\ge n-C\ \text{such that}\ q_h\not\equiv w_h\pmod 2.
```

This is the first algebraic relation that looks strong enough to support a
proof attempt.  It converts the low-entry condition from a numerical residue
bound into a suffix-itinerary rigidity condition.

### Candidate Certificate Lemma

Fix $f,g,C$ and a row family $(n,u)$ near the cycle-relevant slope.  Let
$\mathcal D_A(f,g)$ be a theorem-capable AB-like class defined by lower
envelope floor and Green displacement.  A restricted certificate lemma would
be:

```math
w\in\mathcal D_A(f,g)
\quad\Longrightarrow\quad
\max\{j:\ell_j(w)=1\}\ge n-C.
```

The equivalent quotient form is:

```math
w\in\mathcal D_A(f,g)
\quad\Longrightarrow\quad
\exists j\ge n-C:\ q_j(w)\not\equiv w_j\pmod 2.
```

This is still not the full cycle theorem.  It is a base-residue entry
certificate.  But it has the right shape: the proof would only need to show
that AB-like prefix-mass geometry cannot maintain a long high suffix that is
also an integer itinerary of its triangular quotient.

### Contrapositive Bridge Lemma

The more promising proof direction may be the contrapositive.  If the high
address tail vanishes over a long interval,

```math
\ell_j=0\qquad (B\le j<n-C),
```

then the suffix $w_B,\ldots,w_{n-C-1}$ is an ordinary integer itinerary of
$q_B$.  The target is to prove that this itinerary constraint forces
lower-envelope damage:

```math
\ell_j=0\ (B\le j<n-C)
\quad\Longrightarrow\quad
F_A(w)<f\quad\text{or}\quad G_A^-(w)>c/n.
```

This is attractive because it does not require classifying all AB-like
perturbations.  It only needs to show that a long integer-itinerary suffix
cannot preserve the reciprocal-prefix mass placement that supports the AB
lower envelope.

In words:

```text
integer-itinerary suffix
  -> constrained parity fluctuations and prefix-mass displacement
  -> lower-envelope / Green damage.
```

The current certificate probes support a stronger empirical form: high-floor /
low-Green words do not merely have one high mismatch bit; they have a thick
high address tail.  A future proof may therefore bound high-tail zero density
rather than only proving existence of one mismatch.

The older single-$K_j$ target should be treated as the second barrier:

```text
For AB plus bounded H2/H4 perturbations, prove that any root with
0<R_j<2^B has |K_j| bounded below by more than the low-entry near-return
threshold.
```

In inequality form, prove a bound of the shape

```math
(w,j)\in\mathcal D_A(\epsilon,\eta),\quad 0<R_j<2^B
\quad\Longrightarrow\quad
|K_j|\ge 2^{-\Gamma(n,\epsilon,\eta,B)}
```

with

```math
\Gamma(n,\epsilon,\eta,B)<n-B-1+Q.
```

That would exclude the AB-like danger class from $\mathcal L_*(n,u,B,Q)$ only
in classes where low-entry contact actually occurs.  For the current data, the
entry barrier is the active theorem candidate and the $K_j$ barrier is held in
reserve.

## Major Risks

The risks are not equal.  The cycle-connection issue is serious, but likely
manageable because it is a scope/extension problem: either prove a low-base-root
lemma, extend the $K_j$ analysis to large lifts, or explicitly separate this
from any Collatz-level consequence.  The other two risks are structural and
should be treated as the next active unknowns.

### Cycle Connection

The current low-entry theorem targets the base residue $R_j$.  A cycle could
in principle use a large lift:

```math
x=R_j+kM.
```

The proof sequence will not become a Collatz cycle proof unless one of these
is added:

1. a lemma forcing a cycle-relevant root into low base entry;
2. an extension of the closure-error analysis to large lifts;
3. a separate argument showing large lifts already violate the AB floor or
   cycle-return budget.

Working read: manageable but must stay explicit.  Do not claim cycle exclusion
from a base-residue theorem until this bridge is supplied.

Near-term rule: keep this bridge parked while proving or falsifying the
base-residue entry barrier.  The next theorem target is only:

```text
AB-like high-floor structure is incompatible with low base-residue entry.
```

It should not be advertised as a cycle exclusion until either a low-base-root
lemma or a large-lift analogue is added.

### Carry Cancellation

The finite alphabet for $\kappa_j$ is not enough by itself.  Weighted finite
source sums can have exponentially close cancellations.  If deterministic
barriers fail, the path may require entropy, counting, or transversality
arguments over the AB-like class.

Working read: highest unknown.  This is where the proof path may become a
counting theorem or fail as a deterministic barrier.

### AB-Like Class Coverage

A theorem over an AB-local or low-Green class helps only if every
cycle-dangerous high-floor word is covered by that class, or if a separate
theorem bounds the complement.  Nonlocal high-floor / high-Green escape
families must be explicitly considered.

Working read: plausible, and prior AB/Green/H2 work may carry over, but the
class must be made theorem-capable and broad enough before it can support a
final cycle argument.

### Root Quantifiers

Future statements must say whether the root is:

- the low-entry root;
- the lower-envelope active root;
- the best phase root;
- the best return root;
- or all roots.

The new default should be rooted pairs $(w,j)$.

## Falsification Gates

Before investing in a long proof attempt or polished theorem writing, run only
small targeted probes.  Rank by likelihood of pressuring the theorem first,
then by simplicity.

0. **Exact cocycle sanity audit.**  This is a prerequisite rather than a
   pressure probe.  Verify $K_j$, $\kappa_j$, phase, and return identities
   across AB, AB-local, random, and exact low-entry words.
1. **Local H2/H4 entry and $K_j$ response.**  This is the first pressure probe
   because it attacks the highest unknown in the simplest class: do bounded AB
   perturbations ever enter $R_j<2^B$, and if they do, can they tune $K_j$
   small without paying floor/Green loss?
2. **Adversarial AB-like search.**  Optimize for high floor, low Green defect,
   and tiny base-lift $K_j$.  This is the strongest direct attempt to falsify
   the deterministic closure-error barrier, though less simple than Gate 1.
3. **Matched $\kappa$ null model.**  Shuffle or match carry-source statistics
   to see whether observed cancellation is structured or generic.  This
   decides whether the path is likely deterministic or counting/entropy-based.
4. **Root-selection artifact check.**  Compare the low-entry root, active floor
   root, best phase root, and best return root.  This is simpler, but it
   mostly guards quantifier alignment rather than attacking the main
   cancellation risk.
5. **Exact frontier stability checks.**  Reuse existing exact low-entry caps
   only after the local and adversarial probes clarify what frontier should be
   measured.  The point is to test the reshaped theorem target, not to resume
   broad scanning.

These probes should falsify specific lemma claims, not broaden the observable
search.  Their purpose is to reshape the theorem structure early: if carry
cancellation is generic, pivot toward counting/entropy; if root selection is
fragile, rewrite the target as a rooted statement; if AB-like coverage fails,
split the dangerous class before attempting a unified theorem.

## Probe Log

### Gate 0/1 Start: Exact Identities And H2 Local Response

Tool:

- `tools/probe_closure_cocycle_local_response.py`

Purpose:

```text
verify the exact K_j / kappa_j identities while testing whether local AB
perturbations can reach low-entry roots or tune base-lift closure error cheaply.
```

Initial smoke:

- row $(34,21)$;
- cap $B=16$;
- exact AB plus all `273` H2 moves plus `10` random fixed-row controls.

Outputs:

- `working_data/closure_cocycle_local_row34_21_B16_smoke_records.csv`
- `working_data/closure_cocycle_local_row34_21_B16_smoke_summary.csv`
- `working_data/ab_green_visuals/closure_cocycle_local_row34_21_B16_smoke.png`

Result:

```text
all exact closure identities passed;
no AB/H2/random control had any root with 0<R_j<2^16.
```

First pressure run:

- row $(89,56)$;
- cap $B=22$;
- exact AB plus all `1848` H2 moves plus `50` random fixed-row controls.

Outputs:

- `working_data/closure_cocycle_local_row89_56_B22_h2full_records.csv`
- `working_data/closure_cocycle_local_row89_56_B22_h2full_summary.csv`
- `working_data/ab_green_visuals/closure_cocycle_local_row89_56_B22_h2full.png`

![Closure-cocycle local response, row 89](../../working_data/ab_green_visuals/closure_cocycle_local_row89_56_B22_h2full.png)

Summary:

| group | count | floor q50/q90/top | Green q50/q90/top | all-root $K$ bits q50/q90/top | low-entry records |
|---|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `6.522/6.522/6.522` | `0` |
| H2 | `1848` | `0.676/0.933/1.000` | `0.564/1.138/1.466` | `7.918/10.595/17.589` | `0` |
| random | `50` | `0.199/0.315/0.455` | `2.331/2.840/3.375` | `7.870/10.845/22.767` | `0` |

Interpretation:

```text
For row (89,56), bounded H2 AB-neighborhood danger does not merely fail to
tune low-entry K_j small; it has no low-entry roots at B=22.
```

This supports the entry side of the closure-cocycle barrier for H2.  It does
not yet address higher Hamming depth, nonlocal high-floor words, or whether
the AB-like class covers all cycle-dangerous words.

Depth-2/depth-4 sampled extension:

- row $(89,56)$;
- cap $B=22$;
- exact AB plus all `1848` H2 moves;
- `1000` random depth-2 AB-local samples;
- `1000` random depth-4 AB-local samples;
- `50` random fixed-row controls.

Outputs:

- `working_data/closure_cocycle_local_row89_56_B22_swaps2_4_records.csv`
- `working_data/closure_cocycle_local_row89_56_B22_swaps2_4_summary.csv`
- `working_data/ab_green_visuals/closure_cocycle_local_row89_56_B22_swaps2_4.png`

Summary, refreshed with minimum entry bits:

| group | count | floor q50/q90/top | Green q50/q90/top | all-root $K$ bits q50/q90/top | min entry bits min/q10/q50 | low-entry records |
|---|---:|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `6.522/6.522/6.522` | `84.173/84.173/84.173` | `0` |
| H2 | `1848` | `0.676/0.933/1.000` | `0.564/1.138/1.466` | `7.918/10.595/17.589` | `73.105/80.100/82.776` | `0` |
| swap-2 | `1000` | `0.533/0.800/0.981` | `0.907/1.445/2.299` | `7.920/10.623/17.484` | `73.210/80.071/82.775` | `0` |
| swap-4 | `1000` | `0.412/0.636/0.949` | `1.280/1.905/2.657` | `7.881/10.478/16.443` | `74.252/80.216/82.814` | `0` |
| random | `50` | `0.229/0.367/0.475` | `2.125/2.717/3.354` | `8.061/10.422/16.884` | `73.810/80.272/82.634` | `0` |

Interpretation: the entry barrier survives this first bounded-depth
extension with a large margin: the closest sampled AB-local roots are around
$2^{73}$, while the cap is $2^{22}$.  Higher $K$ precision appears in the
all-root projection, but those roots remain around row-scale residue bits, not
in the low-entry section.

Next-row sampled extension:

- row $(145,91)$;
- cap $B=22$;
- `2000` sampled H2 moves;
- `500` random depth-2 AB-local samples;
- `500` random depth-4 AB-local samples;
- `50` random fixed-row controls.

Outputs:

- `working_data/closure_cocycle_local_row145_91_B22_swaps2_4_sample_records.csv`
- `working_data/closure_cocycle_local_row145_91_B22_swaps2_4_sample_summary.csv`
- `working_data/ab_green_visuals/closure_cocycle_local_row145_91_B22_swaps2_4_sample.png`

![Closure-cocycle local response, row 145](../../working_data/ab_green_visuals/closure_cocycle_local_row145_91_B22_swaps2_4_sample.png)

Summary:

| group | count | floor q50/q90/top | Green q50/q90/top | all-root $K$ bits q50/q90/top | low-entry records |
|---|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `9.150/9.150/9.150` | `0` |
| H2 | `2000` | `0.658/0.930/1.000` | `0.603/1.204/1.476` | `7.277/10.010/17.790` | `0` |
| swap-2 | `500` | `0.508/0.801/0.971` | `0.976/1.596/2.278` | `7.178/9.781/19.014` | `0` |
| swap-4 | `500` | `0.379/0.601/0.851` | `1.400/2.080/3.036` | `7.280/9.797/17.473` | `0` |
| random | `50` | `0.128/0.260/0.352` | `2.968/3.557/4.225` | `7.298/9.573/13.137` | `0` |

Interpretation: the entry barrier persists at the next exact-supply row.  The
best all-root closure candidates remain near residue bits `126--131`, still
far from $B=22$.

Deeper bounded-depth pressure:

- row $(89,56)$, cap $B=22$;
- exact AB plus all `1848` H2 moves;
- `3000` random depth-8 AB-local samples;
- `3000` random depth-16 AB-local samples;
- `100` random fixed-row controls.

Outputs:

- `working_data/closure_cocycle_local_row89_56_B22_swaps8_16_records.csv`
- `working_data/closure_cocycle_local_row89_56_B22_swaps8_16_summary.csv`
- `working_data/ab_green_visuals/closure_cocycle_local_row89_56_B22_swaps8_16.png`

Summary:

| group | count | floor q50/q90/top | Green q50/q90/top | all-root $K$ bits q50/q90/top | low-entry records |
|---|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `6.522/6.522/6.522` | `0` |
| H2 | `1848` | `0.676/0.933/1.000` | `0.564/1.138/1.466` | `7.918/10.595/17.589` | `0` |
| swap-8 | `3000` | `0.318/0.492/0.817` | `1.653/2.370/3.405` | `7.921/10.774/16.214` | `0` |
| swap-16 | `3000` | `0.251/0.396/0.704` | `1.993/2.704/3.743` | `7.982/10.621/17.920` | `0` |
| random | `100` | `0.245/0.357/0.459` | `2.028/2.660/3.606` | `8.048/10.639/15.187` | `0` |

At row $(145,91)$ with the same cap, the corresponding depth-8/depth-16
sample also produced zero low-entry records:

- `working_data/closure_cocycle_local_row145_91_B22_swaps8_16_records.csv`
- `working_data/closure_cocycle_local_row145_91_B22_swaps8_16_summary.csv`
- `working_data/ab_green_visuals/closure_cocycle_local_row145_91_B22_swaps8_16.png`

| group | count | floor q50/q90/top | Green q50/q90/top | all-root $K$ bits q50/q90/top | low-entry records |
|---|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `9.150/9.150/9.150` | `0` |
| H2 | `3000` | `0.660/0.929/1.000` | `0.600/1.208/1.530` | `7.277/9.972/17.790` | `0` |
| swap-8 | `2000` | `0.266/0.441/0.763` | `1.911/2.660/3.708` | `7.208/9.982/18.331` | `0` |
| swap-16 | `2000` | `0.193/0.321/0.599` | `2.370/3.145/4.140` | `7.276/10.058/18.002` | `0` |
| random | `100` | `0.142/0.249/0.315` | `2.815/3.610/4.393` | `7.138/9.118/12.766` | `0` |

Row $(233,147)$ at cap $B=24$ was then used as a larger exact-supply row:

- `4000` sampled H2 moves;
- `1500` random depth-4 AB-local samples;
- `1500` random depth-8 AB-local samples;
- `100` random fixed-row controls.

Outputs:

- `working_data/closure_cocycle_local_row233_147_B24_swaps4_8_sample_records.csv`
- `working_data/closure_cocycle_local_row233_147_B24_swaps4_8_sample_summary.csv`
- `working_data/ab_green_visuals/closure_cocycle_local_row233_147_B24_swaps4_8_sample.png`

![Closure-cocycle local response, row 233](../../working_data/ab_green_visuals/closure_cocycle_local_row233_147_B24_swaps4_8_sample.png)

| group | count | floor q50/q90/top | Green q50/q90/top | all-root $K$ bits q50/q90/top | min entry bits min/q10/q50 | low-entry records |
|---|---:|---:|---:|---:|---:|---:|
| AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `12.033/12.033/12.033` | `227.072/227.072/227.072` | `0` |
| H2 | `4000` | `0.673/0.929/1.000` | `0.571/1.243/1.520` | `13.754/16.394/24.924` | `214.181/222.712/225.351` | `0` |
| swap-4 | `1500` | `0.372/0.599/0.878` | `1.425/2.121/3.399` | `13.719/16.560/24.980` | `214.126/222.546/225.387` | `0` |
| swap-8 | `1500` | `0.260/0.434/0.763` | `1.941/2.725/4.229` | `13.664/16.387/23.994` | `215.112/222.719/225.441` | `0` |
| random | `100` | `0.101/0.178/0.292` | `3.301/4.098/4.828` | `13.857/16.362/19.951` | `219.154/222.744/225.249` | `0` |

Interpretation: the AB-local danger cloud still does not reach the low-entry
cap.  The all-root $K$ projection improves at larger row, but the best roots
are still near $2^{214}$ or larger, far above the $2^{24}$ cap.  This
reinforces the split target: prove an entry barrier first, then reserve the
$K$ closure barrier for classes that actually enter the low section.

### Gate 1 Contrast: Exact Low-Entry Supply Overlay

The decisive comparison is against the exact low-entry records already found
by the low-entry language probe.  These are not AB-local samples; they are real
base-residue contacts inside the cap.  Running the same closure-cocycle scorer
on those words gives:

- `working_data/closure_cocycle_exact_low_entry_row89_56_B22_records.csv`
- `working_data/closure_cocycle_exact_low_entry_row89_56_B22_summary.csv`
- `working_data/ab_green_visuals/closure_cocycle_exact_low_entry_row89_56_B22.png`
- `working_data/closure_cocycle_exact_low_entry_row233_147_B24_records.csv`
- `working_data/closure_cocycle_exact_low_entry_row233_147_B24_summary.csv`
- `working_data/ab_green_visuals/closure_cocycle_exact_low_entry_row233_147_B24.png`

![Exact low-entry overlay, row 89](../../working_data/ab_green_visuals/closure_cocycle_exact_low_entry_row89_56_B22.png)

![Exact low-entry overlay, row 233](../../working_data/ab_green_visuals/closure_cocycle_exact_low_entry_row233_147_B24.png)

| row | cap | group | count | floor q50/q90/top | Green q50/q90/top | all-root $K$ bits q50/q90/top | min entry bits min/q10/q50 | low-entry records |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | `22` | AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `6.522/6.522/6.522` | `84.173/84.173/84.173` | `0` |
| $(89,56)$ | `22` | low-entry | `14895` | `0.219/0.354/0.563` | `2.194/2.835/3.701` | `70.014/72.260/81.232` | `10.303/18.435/20.681` | `14895` |
| $(233,147)$ | `24` | AB | `1` | `1.000/1.000/1.000` | `0.000/0.000/0.000` | `12.033/12.033/12.033` | `227.072/227.072/227.072` | `0` |
| $(233,147)$ | `24` | low-entry | `62` | `0.088/0.175/0.186` | `3.505/3.924/3.987` | `216.031/216.667/218.696` | `20.411/22.442/23.077` | `62` |

This is the cleanest current signal.  Exact low-entry supply has the expected
huge base-lift closure precision, but it sits at low AB floor and high Green
loss.  AB and bounded AB-local samples retain high floor but do not enter the
low-entry section.  Thus the theorem-facing statement should not be a generic
"AB cannot make $K_j$ small" claim.  It should be:

```text
AB-like high-floor structure and low-entry base contact are incompatible,
except after enough structural damage to the Green/floor profile.
```

The simplified target plane is therefore a separation theorem in
$(e_j,c_j,\operatorname{Floor}_{\text{AB}},G)$:

```text
low e_j and high c_j exist, but only after floor loss and Green displacement.
```

## Working Document Split

Use this document for theorem-facing statements: definitions, lemma sequence,
conditional proof targets, and current proof risks.  Use
`step3-closure-cocycle-probe-log.md` for append-style probe results and
hypothesis tests.  Periodically promote stable empirical conclusions back here
only after the falsification gate they address is clear.

## Deferred Writing Plan

Do this only after the falsification gates have been run and interpreted:

1. Promote surviving Lemmas 1-8 to a concise standalone theorem note.
2. Add exact proof sketches with project indexing conventions.
3. Define $\operatorname{Floor}_{\text{AB}}(w)$ and any surviving
   $\mathcal D_A(\epsilon,\eta)$ class in theorem-capable terms.
4. State the restricted bounded-perturbation theorem target, or replace it
   with the counting/entropy target if carry cancellation demands it.
5. Record the cycle-connection gap explicitly before claiming any Collatz-level
   consequence.

## Current Read

The closure-cocycle path is the clearest proof sequence found so far.  Its
strength is that the central objects are exact:

```text
fixed-coordinate recurrence,
residue recurrence modulo one lost bit,
finite carry source,
linear closure-gap cocycle,
normalized base-lift return error.
```

Its weakness is equally clear: the hard theorem is now a cancellation theorem
for $\kappa$ under AB-like lower-envelope constraints.  That may be tractable
by rigidity of AB-near words, or it may require a counting theorem.

## 2026-06-17 Update: Centered-Envelope Layer

The integer-itinerary bridge has now been sharpened beyond the generic
closure-cocycle cancellation framing.  Low entry gives a long suffix that is
an ordinary integer itinerary.  On that suffix the fixed-coordinate profile has
the exact affine form

```math
X_{B+t}=P_tX_B+H_t.
```

The deterministic localization criterion is:

```math
\varepsilon_H=
\frac{R_H+\operatorname{edge}_n}{X_B},
\qquad
R_H=\max_t H_t-\min_t H_t.
```

If $\varepsilon_H$ is small, active wells lie near the shadow-minimum basin of
$P_t$.  The scale-transfer lemma remains a fallback localization mechanism:

```math
F_A(w)\ge f,\qquad G_A^-(w)\le c/n
\quad\Longrightarrow\quad
X_B\gg R_H+\operatorname{edge}_n.
```

However, the current primary route is now more direct.  The centered probes
show forced low-entry records lying far outside the AB-stability cell
$G_A^-=O(1/n)$.  The theorem-facing target is:

```math
\ell_j=0\ (B\le j<n-C)
\quad\Longrightarrow\quad
G_A^-(w)\gg 1/n.
```

A clean sufficient condition is a single centered witness:

```math
h_A(j)\ge a_0m_A,\qquad
h_w(j)\le a_1m_A,\qquad
a_0>a_1.
```

Then $G_A^-(w)\ge a_0-a_1$, which is much stronger than the $C/n$ AB-stability
threshold.  The next proof challenge is therefore the word-near-trough step:
show that the forced integer-itinerary suffix places some low word coordinate
near a high AB ridge phase.  If that direct witness route fails, return to the
scale-transfer lemma to obtain the same low word-coordinate witness through
shadow-basin localization.

The AB minimax / Green work supplies the correct $C/n$ scale for active-well
stability, but the Step 3 proof should stay in the coordinates
$X_j(w),m(w),W(w),G_A^-(w),P_t,H_t,X_B$, and centered height profiles
$h_w,h_A$.  H2/H4 remain audit families, not theorem coordinates.
