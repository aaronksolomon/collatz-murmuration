# Lemma 5 Pinned Moving-Envelope Spike

Date: 2026-06-18

Status: focused working note for the current L5-main proof debt.  The broader
L5 recovery log remains `lemma5-global-pullback-positivity.md`; this note
isolates the pinned moving-envelope obstruction and the non-Collatz literature
route around automatic/Sturmian/generalized-polynomial incompatibility.

## Purpose

L5-main has been reduced to a specific asymptotic obstruction:

```text
a dyadic low-entry / long-suffix pin
  should not be able to track
a centered AB mechanical active-cell itinerary.
```

The goal of this note is to keep that subproblem clean:

1. state the exact pinned moving-envelope target;
2. separate direct facts from proof templates;
3. record which external results might be adapted;
4. identify the next blackboard/probe tasks.

## Current L5 Theorem Target

Work in a large positive-denominator row $(n,u)$:

```math
D=2^n-3^u>0.
```

In the lift-zero branch supplied by the integer-admissibility chain, the global
shadow identity gives

```math
X_t=q_t,
```

and centered AB-cell import gives the lower fence

```math
q_t\ge f m_A+h_A(t)-\varepsilon m_A
\qquad(0\le t<n),
```

with fixed $f>0$ and theorem-facing $\varepsilon=C_{\mathrm{AB}}/n$.

Let $B$ be the low-entry root and transport every coordinate back to the
entrance:

```math
q_B=P_{tB}q_t+H_{tB},
\qquad
P_{tB}>0.
```

Define the normalized moving envelope

```math
z_t(x)=\frac{x-H_{tB}}{P_{tB}m_A},
\qquad
z_*(x)=\min_t z_t(x),
\qquad
a_t=\frac{h_A(t)}{m_A}.
```

For the actual lift-zero branch, $x=q_B$ and $z_t(q_B)=q_t/m_A$.  The centered
cell can therefore be written as

```math
z_*(q_B)\ge f,
\qquad
z_t(q_B)-z_*(q_B)\ge a_t-\varepsilon
\quad(0\le t<n).
```

AB minimax supplies the upper scale

```math
z_*(q_B)\le1.
```

The centered-cell exclusion target is conditional on the active scale:

```math
q_b\equiv r_2(s)\pmod {2^L},
\qquad
f\le z_*(q_b)\le1
\quad\Longrightarrow\quad
\exists t:\ z_t(q_b)-z_*(q_b)<a_t-\varepsilon,
```

under the full legal low-prefix / long zero-address suffix hypotheses attached
to the same branch.  In the singleton regime this becomes the corollary with
$q_b=Q(s)=r_2(s)$.  In words: no legal dyadic suffix-pinned entrance at the
right scale can lie in a centered active cell.

This is a centered-cell contradiction, not literally the same statement as
the pullback-positivity inequality $\Theta_{\mathrm{all}}>0$.  Pullback
positivity would instead prove

```math
\exists t:\ z_t(q_b)<f+a_t-\varepsilon.
```

Both statements contradict the proof chain once centered-cell import is in
force, but they should remain distinct theorem targets.

## Equivalent Active-Cell Exclusion

For every index $p=0,\dots,n-1$, define a forbidden centered cell by the
affine/tropical system

```math
z_p(x)\le z_t(x),
\qquad
z_t(x)-z_p(x)\ge a_t-\varepsilon
\quad(0\le t<n),
```

together with

```math
f\le z_p(x)\le1.
```

The long-suffix pinning adds the progression condition

```math
x\in Q(s)+2^L\mathbb Z,
```

with the legal low-prefix representative/window constraints.  In the
singleton branch, after the usual size bound,

```math
x=Q(s)=r_2(s).
```

Thus the proof-facing theorem is the interval-residue avoidance statement

```math
\left\{
x\in\mathbb Z:
x\equiv r_2(s)\pmod {2^L},
x\ \text{satisfies the legal low-prefix window}
\right\}
\cap
\bigcup_{p=0}^{n-1}I_p
=\emptyset.
```

The singleton corollary is $Q(s)=r_2(s)\notin\bigcup_p I_p$.  Equivalently,
no legal pinned entrance lies in any centered active cell.  This avoids the
earlier fixed-$U$ middle-band bookkeeping.  L5B remains useful for
upper-contact shortcuts, but this moving-envelope interval theorem is the
clean primitive L5-main target.

The credit-schedule and phase-order arguments below should therefore be read
as candidate proof engines for interval-residue avoidance, not as replacement
theorems.  If they close, they must end by proving that the singleton residue
$Q(s)$ avoids every interval $I_p$ under the low-entry and long-suffix
hypotheses.

Three bookkeeping points should stay explicit in every formal statement:

- the singleton conclusion $x=Q(s)=r_2(s)$ depends on the long-suffix size
  hypotheses; without them the residue condition is a progression, not one
  entrance value;
- the legal low-prefix / suffix-language constraints are part of the theorem,
  not optional data filters;
- minimizer ties are handled by defining $I_p$ for every index
  $p=0,\dots,n-1$ and using closed cells.  Boundary cases should either be
  included in that closed-cell formulation or separated by an explicit
  tropical/Farkas certificate.

## Known Inputs

The current chain supplies the following ingredients before this spike starts:

- **L1 lower fence:** centered AB-cell membership gives the coordinate lower
  bound $q_t\ge f m_A+h_A(t)-\varepsilon m_A$.
- **AB minimax:** the lift-zero minimum scale satisfies $z_*(q_B)\le1$.
- **L2B low-entry supply:** actual large survivors enter the low-entry branch.
- **L3 suffix rigidity:** a long zero-address suffix forces the entrance
  quotient:

  ```math
  q_B=r_2(s)
  ```

  in the singleton regime.
- **L4 global shadow:** the profile is affine in the lift error, and exact
  lift-zero cycles have $E=0$.

The remaining work is not to rediscover the pullback identity.  It is to prove
that the exact dyadic suffix residue cannot be globally centered against the
AB lower envelope.

## Literature Route

The closest generic analogy is:

```text
dyadic / automatic rigidity
  versus
mechanical / Sturmian / generalized-polynomial phase order.
```

### Automatic / Sturmian Common-Factor Rigidity

- Narad Rampersad and Jeffrey Shallit, "Common factors in automatic and
  Sturmian sequences", arXiv:1802.00325,
  <https://arxiv.org/abs/1802.00325>
- Lucas Mol, Narad Rampersad, Jeffrey Shallit, and Manon Stipulanti,
  "Cobham's Theorem and Automaticity", arXiv:1809.00679,
  <https://arxiv.org/abs/1809.00679>

These results show that automatic and Sturmian sequences cannot share
arbitrarily long nontrivial factors in the relevant aperiodic setting.

### Generalized-Polynomial Extension

- Jakub Byszewski and Jakub Konieczny, "Factors of generalised polynomials and
  automatic sequences", arXiv:1802.02533,
  <https://arxiv.org/abs/1802.02533>
- Jakub Byszewski and Jakub Konieczny, "Automatic sequences and generalised
  polynomials", arXiv:1705.08979,
  <https://arxiv.org/abs/1705.08979>

This matters because active-cell predicates are closer to floor/affine
generalized-polynomial data than to a plain binary Sturmian word.

### Ostrowski And Christoffel Coordinates

- Philipp Hieronymi, Dun Ma, Reed Oei, Luke Schaeffer, Christian Schulz, and
  Jeffrey Shallit, "Decidability for Sturmian words", arXiv:2102.08207,
  <https://arxiv.org/abs/2102.08207>
- Yann Bugeaud and Christophe Reutenauer, "On the conjugates of Christoffel
  words", arXiv:2202.05486,
  <https://arxiv.org/abs/2202.05486>

These are relevant to the finite AB/Christoffel side.  They may help express
AB cyclic phase order in Ostrowski coordinates before comparing it to the
dyadic suffix coordinate.

### Max-Plus / Tropical Envelope Language

- Oliver Jenkinson, "Ergodic optimization in dynamical systems",
  arXiv:1712.02307,
  <https://arxiv.org/abs/1712.02307>
- Thierry Bousch and Jean Mairesse, "Asymptotic height optimization for
  topical IFS, Tetris heaps, and the finiteness conjecture",
  <https://www.imo.universite-paris-saclay.fr/~thierry.bousch/preprints/artetris.pdf>
- Oliver Jenkinson and Mark Pollicott, "Joint spectral radius, Sturmian
  measures, and the finiteness conjecture", arXiv:1501.03419,
  <https://arxiv.org/abs/1501.03419>
- Mike Develin and Bernd Sturmfels, "Tropical Convexity",
  <https://www.emis.de/ft/9516>
- Mehryar Mohri, "Semiring frameworks and algorithms for shortest-distance
  problems",
  <https://cs.nyu.edu/~mohri/pub/jalc.pdf>

These references supply language for envelopes, active sets, calibrated
subactions, and tropical separation.  They do not supply the dyadic integer
obstruction.

## Direct Use Or Adaptation?

No found theorem applies directly to L5 as stated.

The main obstructions to direct use are:

1. **Finite-row AB is rational/mechanical.**  Classical Sturmian common-factor
   theorems are usually stated for infinite aperiodic Sturmian words.  A fixed
   finite AB row is a Christoffel/mechanical object; extended periodically, it
   is not an irrational Sturmian word.
2. **The dyadic side is row-dependent.**  Low-entry plus suffix pinning may be
   finite-state at fixed cap, but the relevant state complexity and suffix
   length have to be controlled uniformly as rows grow.
3. **The active-cell predicate is affine and weighted.**  It is not just a
   binary sequence.  One must first encode centered-cell survival as a
   mechanical or generalized-polynomial predicate with controlled complexity.
4. **The needed conclusion is deterministic.**  Scarcity or entropy loss is
   not enough unless it becomes a hard exclusion for the exact pinned entrance.

Therefore the right status is:

```text
external results are proof templates,
not black-box lemmas.
```

They become usable only after an internal reduction proves that a pinned
centered-cell survivor would force long local agreement or a long common
factor between a dyadic-recognizable predicate and an AB
mechanical/generalized-polynomial predicate.

## Tractability Intuition

This route looks plausible but not quick.  If it closes L5, it will likely do
so through several custom finite-row/asymptotic lemmas rather than by applying
one external theorem directly.

The tractability split is:

| layer | expected difficulty | reason |
|---|---|---|
| exact dyadic suffix/low-prefix predicate | low to moderate | the congruence and prefix window are explicit finite arithmetic |
| AB active-cell predicate | moderate | the AB side has Christoffel/mechanical structure, but the predicate is weighted and affine |
| bad cell $\Rightarrow$ long agreement/common factor | hard | this is the first genuinely new bridge from integer pinning to mechanical phase |
| imported rigidity | conditional | useful only after the previous bridge has uniform complexity in large rows |

The main risk is state complexity.  If the dyadic predicate needed to describe
the suffix pin grows too fast with $n$, existing automatic-vs-Sturmian
common-factor bounds may become too weak to force a contradiction.  In that
case the literature route still gives useful language, but the proof would
probably have to revert to direct moving-envelope/tropical separation with
the exact quotient-amplitude constraints.

The main reason to pursue the route anyway is structural fit: integer
admissibility creates a dyadic object, while the AB extremal envelope creates a
mechanical object.  The observed wrong-phase behavior is exactly the kind of
phenomenon that automatic/mechanical incompatibility is designed to express.

Testing is real here only in a limited sense.  It can falsify proposed bridge
lemmas by showing that near-bad cells do not generate long agreement, or that
the relevant predicate complexity scales badly.  It cannot prove the theorem
by sampling.  The useful probe target is therefore not "find more evidence for
L5"; it is:

```text
is there a concrete, measurable long-agreement object attached to bad
pinned-cell survival?
```

If yes, the route remains promising.  If no, the automatic/Sturmian analogy
should be treated as explanatory rather than proof-closing.

## Candidate Adapted Lemma: Common-Factor Version

**Pinned Automatic-Mechanical Barrier.**  Fix theorem constants $f>0$ and
$C_{\mathrm{AB}}$.  For sufficiently large admissible rows, no lift-zero
low-entry branch with a long zero-address suffix can satisfy all centered-cell
inequalities

```math
z_t(Q(s))-z_*(Q(s))\ge a_t-C_{\mathrm{AB}}/n
\qquad(0\le t<n)
```

and the singleton suffix pin

```math
Q(s)=r_2(s).
```

Possible proof strategy:

1. encode the suffix pin and low-prefix lift window as a dyadic predicate with
   controlled finite complexity;
2. encode the centered active-cell itinerary as a mechanical or
   generalized-polynomial predicate;
3. show that a bad pinned cell forces a long local agreement/common factor
   between these two predicates;
4. apply an adapted automatic-vs-Sturmian/generalized-polynomial rigidity
   argument;
5. translate the contradiction back into

   ```math
   \exists t:\ z_t(Q(s))-z_*(Q(s))<a_t-C_{\mathrm{AB}}/n.
   ```

This is deliberately a target lemma, not an established result.

Spike Round 1 demotes this version: bad pinned-cell survival does not directly
force a raw common factor or literal word agreement.  Any usable
automatic/Sturmian argument must pass through a derived active-cell or
weighted-corridor itinerary.

## Replacement Lemma: Pinned Weighted Downcrossing

The sharper target is a weighted corridor obstruction.

Let $Q=r_2(s)$ be the pinned suffix entrance.  The pullback coefficients above
were defined by

```math
q_B=P_{tB}q_t+H_{tB}.
```

Thus the corresponding quotient profile is

```math
Y_t(Q)=\frac{Q-H_{tB}}{P_{tB}}.
```

Equivalently, $Y_B(Q)=Q$ and $Y_t$ is transported forward around the word by
the usual Collatz branch recurrence.  The weighted recurrence below uses this
forward profile, not the pullback affine form.

Let

```math
M=\min_t Y_t,
\qquad
A_t=m_A+h_A(t).
```

Bad centered survival is exactly the corridor condition

```math
f m_A\le M\le m_A,
\qquad
Y_t-M\ge h_A(t)-\varepsilon m_A
\quad(0\le t<n).
```

Equivalently,

```math
Y_t-A_t\ge M-m_A-\varepsilon m_A
\quad(0\le t<n).
```

Thus define the coupled gap

```math
G_t=Y_t-A_t.
```

If $w_t$ is the pinned suffix/parity bit and $\alpha_t$ is the AB bit, then
the exact gap recurrence is

```math
G_{t+1}=
\begin{cases}
G_t/2, & (w_t,\alpha_t)=(0,0),\\
3G_t/2, & (w_t,\alpha_t)=(1,1),\\
3G_t/2+A_t+1/2, & (w_t,\alpha_t)=(1,0),\\
G_t/2-A_t-1/2, & (w_t,\alpha_t)=(0,1).
\end{cases}
```

The two mismatch types inject signed, height-weighted debt:

- $(w_t,\alpha_t)=(1,0)$ injects positive debt of size about $A_t$;
- $(w_t,\alpha_t)=(0,1)$ injects negative debt of size about $A_t$.

The corridor lower wall is

```math
G_t\ge M-m_A-\varepsilon m_A.
```

The replacement proof target is:

**Pinned Weighted Downcrossing Lemma.**  Fix $f>0$ and $C_{\mathrm{AB}}$.
For all sufficiently large admissible rows, no legal zero-address low-entry
suffix $s$ with $Q=r_2(s)$ can produce the forward quotient profile
$Y_t=Y_t(Q)$ such that

```math
f m_A\le M\le m_A,
\qquad
Y_t-M\ge h_A(t)-\frac{C_{\mathrm{AB}}}{n}m_A
\quad(0\le t<n).
```

Equivalently, the pinned path must downcross the centered AB corridor:

```math
\exists t:\quad
Y_t-M<h_A(t)-\frac{C_{\mathrm{AB}}}{n}m_A.
```

This is closer to the actual mechanics than common-factor language.  The AB
pattern matters through the placement and size of the signed mismatch
injections, and the dyadic pin matters through the exact legal value of $Q$.

### Immediate Consequences

If $p$ is any global minimizer of $Y$, not merely a suffix minimizer, and bad
centered survival holds, then

```math
0=Y_p-M\ge h_A(p)-\varepsilon m_A,
```

so

```math
h_A(p)\le\varepsilon m_A.
```

Thus every pinned global trough must occur at an AB near-well.  More generally,
for every $\delta\ge0$,

```math
Y_t-M\le\delta m_A
\quad\Longrightarrow\quad
h_A(t)\le(\delta+\varepsilon)m_A.
```

So the whole pinned near-trough set must lie inside the AB near-well set.  This
is a concrete phase-alignment fact.  It is weaker than bit agreement but much
sharper than an unconstrained interval hit.

For every level $\lambda$,

```math
\{t:h_A(t)\ge \lambda m_A\}
\subseteq
\{t:Y_t-M\ge(\lambda-\varepsilon)m_A\}.
```

Bad survival therefore forces nested weighted level-set containment: every AB
ridge level must be shadowed by enough quotient height above the pinned
minimum.  This is the derived itinerary to test next, not raw parity agreement.

There is also a local transition test.  Define the nonnegative corridor slack

```math
S_t=Y_t-M-h_A(t)+\varepsilon m_A.
```

Let

```math
B=m_A+\varepsilon m_A-M.
```

Then corridor survival is exactly $S_t\ge0$ for every $t$, and the slack
recurrence is

```math
S_{t+1}
=
c_{w_t}S_t
+(w_t-\alpha_t)(A_t+1/2)
+(1/2-w_t)B,
```

where $c_0=1/2$ and $c_1=3/2$.  Equivalently,

```math
\begin{array}{ll}
(w_t,\alpha_t)=(0,0): & S_{t+1}=S_t/2+B/2,\\
(w_t,\alpha_t)=(1,1): & S_{t+1}=3S_t/2-B/2,\\
(w_t,\alpha_t)=(1,0): & S_{t+1}=3S_t/2+A_t+1/2-B/2,\\
(w_t,\alpha_t)=(0,1): & S_{t+1}=S_t/2-A_t-1/2+B/2.
\end{array}
```

At a negative mismatch $(w_t,\alpha_t)=(0,1)$, survival at the next coordinate
therefore forces

```math
S_t
\ge
2A_t+1-B
=M+m_A+2h_A(t)+1-\varepsilon m_A.
```

After normalizing by $m_A$, a negative mismatch on an AB ridge requires a large
prepaid surplus before the mismatch occurs.  This is the current sharp local
proof target: legal pinned suffixes should not be able to bank enough surplus
before all required negative ridge mismatches while maintaining the exact
dyadic entrance.

There is an even sharper first-step consequence at a global minimizer $p$.
Since $Y_p=M$, a zero branch $w_p=0$ would give $Y_{p+1}=M/2<M$, impossible.
Thus $w_p=1$.  Also, for large $n$, $\alpha_p=1$: the near-well bound
$h_A(p)\le\varepsilon m_A$ gives $A_p<(1+\varepsilon)m_A<2m_A$, so an AB zero
branch would force $A_{p+1}=A_p/2<m_A$, contradicting the AB minimum.  Hence
the first step out of a bad global trough is forced to be a matched `11` step.

Since

```math
S_p=\varepsilon m_A-h_A(p),
```

survival at $p+1$ gives

```math
0\le S_{p+1}=\frac32S_p-\frac12B,
```

so

```math
B\le3(\varepsilon m_A-h_A(p)).
```

Equivalently,

```math
M\ge m_A-2\varepsilon m_A+3h_A(p).
```

Since the moving-envelope branch also has $M\le m_A$, this implies

```math
\varepsilon m_A\le B\le3\varepsilon m_A,
\qquad
h_A(p)\le\frac23\varepsilon m_A.
```

In particular, a bad pinned survivor cannot have its global minimum separated
below $m_A$ by a fixed fraction.  It must live in the near-AB-minimum band
$M=m_A+O(m_A/n)$, and the trough itself must be an even sharper AB near-well.
The remaining hard case is therefore not arbitrary centered scale; it is the
near-minimum credit corridor where every negative ridge mismatch requires
$\Omega(m_A)$ prepaid slack.

## Immediate Blackboard Tasks

1. **Exploit global trough forcing.**  Make the implications precise in each
   branch:

   ```math
   Y_p=M
   \quad\Longrightarrow\quad
   h_A(p)\le\varepsilon m_A.
   ```

   and

   ```math
   Y_t-M\le\delta m_A
   \quad\Longrightarrow\quad
   h_A(t)\le(\delta+\varepsilon)m_A.
   ```

   Then use the forced `11` first step to isolate the only remaining band:
   $M=m_A+O(m_A/n)$.

2. **Prove prepaid negative-mismatch pressure.**  Treat the recurrence for
   $S_t$ as a borrow/repay process with wall $S_t\ge0$.  At each negative
   mismatch on an AB ridge, corridor survival requires

   ```math
   S_t\ge2A_t+1-B.
   ```

   The key question is whether legal pinned suffixes can build this much
   surplus before all required negative ridge mismatches.

3. **Define the derived itinerary.**  Replace raw bit agreement by level-set
   containment or active-contact labels:

   ```math
   \{h_A\ge\lambda m_A\}
   \subseteq
   \{Y-M\ge(\lambda-\varepsilon)m_A\}.
   ```

   Decide whether this itinerary has finite Christoffel/Ostrowski structure
   strong enough to prove incompatibility with the dyadic pin.

4. **Return to interval-residue avoidance.**  For each active minimizer $p$,
   keep the exact interval

   ```math
   I_p
   =
   \{x:\ f\le z_p(x)\le1,\ z_p(x)\le z_t(x),\
   z_t(x)-z_p(x)\ge a_t-\varepsilon\}.
   ```

   Prove $Q(s)\notin\bigcup_p I_p$ directly if the weighted itinerary route
   stalls.

5. **Keep the tropical/cyclic-numerator fallback.**  The same interval
   formulation can support a tropical/Farkas finite certificate or a cyclic
   numerator proof if the automatic/Sturmian analogy becomes only explanatory.

## Fast Probe Ideas

These probes are not expected to prove L5, but can falsify bad formulations.

1. For sampled bad intervals or near-bad cells, record the level-set
   containment profile for several $\lambda$ values.  Check whether ridge
   sets are always shadowed by quotient-height sets in a way that creates a
   small derived alphabet.
2. Record the signed mismatch injections in the recurrence for $S_t$ and test
   whether candidate bad cells require a long credit-first borrow/repay
   schedule around AB ridges.
3. Compute the Ostrowski coordinates of the AB active cell contacts and compare
   them with the dyadic residue class $Q(s)\bmod 2^L$.
4. Measure whether the derived itinerary length scales with row length or
   only with cap/suffix parameters.  A usable rigidity route needs a uniform
   large-row mechanism.
5. Search for row families where the dyadic predicate complexity grows too
   quickly for common-factor rigidity to say anything.  That would push the
   proof back toward direct tropical/affine separation.

## Spike Round 1: Agreement Reduction

### Blackboard Refinement

The clean primitive object is an interval-residue theorem, not yet a
common-factor theorem.

For each possible active minimizer $p$, define

```math
I_p
=
\left\{
x:
f\le z_p(x)\le1,\quad
z_p(x)\le z_t(x),\quad
z_t(x)-z_p(x)\ge a_t-\varepsilon
\ \text{for all }t
\right\}.
```

Because every $z_t(x)$ is affine in the single variable $x$, each $I_p$ is an
ordinary interval, possibly empty.  The exact pinned L5 target is therefore

```math
Q(s)=r_2(s)\notin \bigcup_p I_p
```

for every legal low-entry / long-suffix branch.  This formulation is sharper
than saying "automatic word versus Sturmian word": the suffix map
$s\mapsto r_2(s)$ is a $2$-adic residue map plus an Archimedean size
constraint, not itself a time-indexed automatic word ready to compare with AB.

Thus the automatic/Sturmian route has one missing bridge:

```text
Q(s) in a forbidden interval I_p
  -> long structured agreement of some derived predicate.
```

The derived predicate cannot be assumed to be the raw parity word.  More likely
candidates are:

- active-cell labels;
- signs of lower-envelope guard inequalities;
- endpoint/contact labels for the interval $I_p$;
- Ostrowski or Christoffel phase coordinates of the active AB contacts.

The first exact theorem attempt should therefore be stated as:

```text
legal dyadic suffix residue avoids the forbidden active-cell intervals.
```

If a common-factor or automatic/Sturmian argument is real, it should emerge
from the boundary/contact structure of these intervals rather than from the raw
parity word.

### Probe: Literal Bit Agreement

New diagnostic:

```bash
uv run python tools/analyze_l5_agreement_reduction.py \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  > working_data/l5_agreement_reduction_probe_20260618.md
```

This checks literal agreement between each sampled word and the same-row AB
mechanical word.  It is a falsification probe for the simplest possible
common-factor bridge.

Result:

| group | count | Hamming all min/q50/q90/max | Hamming suffix | Hamming contact windows | aligned run | common factor |
|---|---:|---:|---:|---:|---:|---:|
| all | `15210` | `0.270/0.472/0.517/0.629` | `0.186/0.465/0.558/0.721` | `0.111/0.481/0.593/0.852` | `2/6.0/9/18` | - |
| bad interval nonempty | `2387` | `0.270/0.472/0.517/0.607` | `0.233/0.465/0.558/0.674` | `0.111/0.444/0.556/0.778` | `3/6.0/9/18` | `5/9.0/13/21` |
| scale pass | `20` | `0.382/0.483/0.517/0.539` | `0.372/0.477/0.535/0.535` | `0.259/0.481/0.556/0.556` | `4/5.5/10/10` | - |

Read: bad-interval records do not show long literal parity agreement with AB.
The median longest common factor in bad-interval records is only `9` bits, and
the best sampled value is `21` bits.  This rules out the naive bridge:

```text
bad pinned-cell behavior -> long raw AB parity-word common factor.
```

The automatic/Sturmian idea remains viable only if the agreement object is a
derived itinerary.  The next probe should therefore compute active-cell guard
sign words or endpoint/contact itineraries, not raw bit common factors.

### Updated Tractability Read

This spike makes the route more specific but also harder.  The likely proof is
not "use common-factor theorem on parity words."  The likely proof, if it
exists, is:

```text
interval-residue avoidance
  -> active-contact itinerary rigidity
  -> automatic/mechanical incompatibility or direct tropical separation.
```

That is still tractable enough to pursue, because the interval-residue theorem
is one-dimensional and exact.  The main danger is that the active-contact
itinerary may be too sparse or too local to invoke known sequence-rigidity
results.  If that happens, the same interval formulation should feed a direct
tropical/Farkas or cyclic-numerator proof instead.

## Spike Round 2: Weighted Corridor

### Blackboard Refinement

The slack recurrence exposes a two-stage obstruction.

First, any bad survivor's global trough must be essentially the AB trough:

```math
M=m_A+O(m_A/n).
```

More precisely, if $p$ is a global minimizer, then the first step from $p$ is
forced to be a matched `11` step, and corridor survival gives

```math
M\ge m_A-2\varepsilon m_A+3h_A(p).
```

Thus fixed-scale cases with $M\le(1-c)m_A$ are eliminated by local algebra.
The hard case is a near-minimum corridor where

```math
B=m_A+\varepsilon m_A-M=O(m_A/n).
```

Second, in that hard case a negative mismatch on an AB ridge requires large
prepaid slack:

```math
(w_t,\alpha_t)=(0,1)
\quad\Longrightarrow\quad
S_t\ge2A_t+1-B.
```

With $B=O(m_A/n)$, this is an $\Omega(m_A)$ credit requirement.  Positive
mismatches can create credit, so the contradiction cannot be "negative
mismatches exist."  The remaining proof target is a no-indefinite-shielding
lemma:

```text
legal pinned suffixes cannot realize the required credit-first weighted
borrow/repay schedule between successive AB near-well contacts.
```

This is currently the sharpest blackboard formulation of the L5 crux.

### Weighted Prefix Balance

The wall slack $S_t$ is useful for inequalities, but the clean recurrence is
for

```math
G_t=S_t-B=Y_t-A_t,
\qquad
\eta_t=w_t-\alpha_t,
\qquad
c_t=c_{w_t}.
```

Then

```math
G_{t+1}=c_tG_t+\eta_t(A_t+1/2).
```

For any interval $[a,b)$, with

```math
C_{r,s}=\prod_{j=r}^{s-1}c_j,
```

we have

```math
G_b
=
C_{a,b}G_a
+
\sum_{t=a}^{b-1}
C_{t+1,b}\eta_t(A_t+1/2).
```

Thus a negative mismatch at a ridge cannot be paid by future balance.  It
requires already-realized weighted positive mismatches in its prefix cone.  In
particular, if $r<t$ is the last near-well/contact point before a negative
mismatch, then survival at $t$ forces

```math
\sum_{\substack{r\le i<t\\(w_i,\alpha_i)=(1,0)}}
C_{i+1,t}(A_i+1/2)
\ge
2A_t+1-2B
-C_{r,t}G_r
+
\sum_{\substack{r\le i<t\\(w_i,\alpha_i)=(0,1)}}
C_{i+1,t}(A_i+1/2).
```

This is the exact prefix-cone form of the shielding requirement.

Another useful local normalization is

```math
U_t=\frac{G_t}{A_t+1}.
```

The exact updates are

```math
\begin{array}{ll}
00: & U_{t+1}=U_t\frac{A_t+1}{A_t+2},\\
11: & U_{t+1}=U_t,\\
10: & U_{t+1}=\frac{3U_t(A_t+1)+2A_t+1}{A_t+2},\\
01: & U_{t+1}=\frac{U_t-2}{3}+\frac{1}{3(A_t+1)}.
\end{array}
```

Matched `11` steps preserve $U$, matched `00` steps leak it, a positive
mismatch refreshes it toward the needed scale, and a negative mismatch spends
it.  Negative survival requires

```math
U_t\ge2-\frac{1+2B}{A_t+1}.
```

The free recurrence permits shielding: a `10` before a ridge can build nearly
the credit a later `01` spends.  Therefore the final proof cannot be a
standalone recurrence lemma.  It must use the exact dyadic pin or a
Christoffel/Ostrowski phase-order constraint to exclude the required
credit-first order.

### Probe: Weighted Downcrossing

New diagnostic:

```bash
uv run python tools/analyze_l5_weighted_downcrossing.py \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  > working_data/l5_weighted_downcrossing_probe_20260618.md
```

This checks the corridor quantity

```math
S_t=Y_t-M-h_A(t)+\varepsilon m_A
```

and the exact slack recurrence.  The recurrence residual is identically zero
in the diagnostic output, so the probe is using the intended coordinate.

Result:

| group | count | $M/m_A$ min/q50/q90/max | min margin/$m_A$ | min AB height | level failures |
|---|---:|---:|---:|---:|---:|
| all | `15210` | `0.3847/1626.7221/10496.8138/52001.1818` | `-1.9259/-0.6147/-0.0053/0.1124` | `0.0000/0.7271/1.6584/1.9949` | `0/2.0/3/3` |
| bad interval nonempty | `2387` | `9.5192/2946.4085/12211.1700/51761.3020` | `-1.8599/-0.2017/0.0485/0.0871` | `0.0155/0.3141/1.0744/1.9722` | `0/1.0/3/3` |
| high suffix | `15190` | `1.1294/1628.6582/10496.8138/52001.1818` | `-1.9259/-0.6147/-0.0053/0.1124` | `0.0000/0.7271/1.6584/1.9949` | `0/2.0/3/3` |
| scale pass | `20` | `0.3847/0.5833/0.5833/0.5833` | `-1.6814/-1.2463/-0.7134/-0.7134` | `0.0508/0.5824/1.1016/1.7938` | `2/3.0/3/3` |
| corridor survives | `0` | - | - | - | - |
| high suffix and scale | `0` | - | - | - | - |

Read: existing records continue to separate the theorem-branch requirements.
High-suffix records are almost always wrong-scale; scale-pass records fail the
corridor by a fixed margin; no sampled record satisfies the theorem-scale
weighted corridor.  This is not proof evidence by itself, but it confirms the
coordinate and gives the right next probe target: the credit schedule around
negative ridge mismatches.

## Spike Round 3: Credit Schedule

### Probe: First Failure Classification

New diagnostic:

```bash
uv run python tools/analyze_l5_credit_schedule.py \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  > working_data/l5_credit_schedule_probe_20260618.md
```

This walks forward from the global trough and classifies the first failure of
the slack condition $S_t\ge0$.

Result:

| group | count | $B/m_A$ min/q50/q90/max | $S_{\min}/m_A$ | min AB height | first fail distance | first mismatch distance | first negative distance |
|---|---:|---:|---:|---:|---:|---:|---:|
| all | `15210` | `-52000.0695/-1625.6098/-89.2273/0.7276` | `-1.9259/-0.6147/-0.0053/0.1124` | `0.0000/0.7271/1.6584/1.9949` | `0/0.0/0/1` | `2/2.0/5/13` | `3/7.0/12/27` |
| bad interval nonempty | `2387` | `-51760.1897/-2945.2962/-335.2630/-8.4069` | `-1.8599/-0.2017/0.0485/0.0871` | `0.0155/0.3141/1.0744/1.9722` | `0/0.0/0/0` | `2/2.0/5/13` | `3/6.0/12/27` |
| high suffix | `15190` | `-52000.0695/-1627.5459/-100.5461/-0.0170` | `-1.9259/-0.6147/-0.0053/0.1124` | `0.0000/0.7271/1.6584/1.9949` | `0/0.0/0/0` | `2/2.0/5/13` | `3/7.0/12/27` |
| scale pass | `20` | `0.5290/0.5290/0.7276/0.7276` | `-1.6814/-0.4700/0.0616/0.0616` | `0.0508/0.5824/1.1016/1.7938` | `0/0.0/1/1` | - | - |
| high suffix and scale | `0` | - | - | - | - | - | - |

First failure reasons:

| group | reason counts |
|---|---|
| all | `trough_not_near_ab_well=13698`, `survives=1506`, `first_11_b_drain=6` |
| bad interval nonempty | `trough_not_near_ab_well=1849`, `survives=538` |
| high suffix | `trough_not_near_ab_well=13684`, `survives=1506` |
| scale pass | `trough_not_near_ab_well=14`, `first_11_b_drain=6` |

First mismatch events:

| group | event counts |
|---|---|
| all | `none=13704`, `10=1505`, `01=1` |
| bad interval nonempty | `none=1849`, `10=537`, `01=1` |
| high suffix | `none=13684`, `10=1505`, `01=1` |
| scale pass | `none=20` |

Read:

- High-suffix samples can survive the slack test, but only because they are
  wrong-scale: $B/m_A<0$, equivalently $M>(1+\varepsilon)m_A$.  These are not
  theorem-branch corridor candidates.
- Scale-pass samples have $B/m_A\approx0.53$ or $0.73$, far from the hard
  $O(1/n)$ band.  They fail before any real credit-shielding issue: either the
  trough is not an AB near-well, or the forced first `11` step drains too much
  because $B$ is still fixed-scale.
- No sampled record enters the true hard regime:

  ```math
  B/m_A=O(1/n),
  \qquad
  S_{\min}\ge0,
  \qquad
  \text{failure delayed until a negative ridge mismatch.}
  ```

This matches the blackboard conclusion.  The local algebra eliminates the
large scale band; the remaining proof debt is the asymptotic near-minimum
credit-shielding schedule, which current finite records do not appear to
sample.

The updated credit-schedule probe also records the first mismatch after the
global trough.  Among records that reach a mismatch after the trough, the first
mismatch is almost always positive `10`; the scale-pass records never reach a
first mismatch before failing.  This supports the refined target:

```text
hard survivor
  -> first mismatch after each near-well must be positive credit
  -> every later negative ridge mismatch must lie in the prefix cone of enough
     earlier positive credit.
```

The next proof step should formalize this as a cyclic phase-order condition,
then ask how the dyadic suffix pin can forbid it.

### Local First-Mismatch Lemma

The hard branch gives an elementary first-mismatch lemma.  Suppose at a
near-well contact $r$ one has

```math
0\le S_r\le B,
\qquad
B=O(\varepsilon m_A).
```

Before the first mismatch, every step is matched.  The matched updates are

```math
00:\ S_{t+1}=S_t/2+B/2,
\qquad
11:\ S_{t+1}=3S_t/2-B/2.
```

Both preserve the bound $0\le S_t\le B$ as long as survival holds.  But a
negative mismatch requires

```math
S_t\ge2A_t+1-B.
```

For large rows, the right side is $\Omega(m_A)$ while $B=O(m_A/n)$.  Therefore
the first mismatch after such a contact cannot be `01`; it must be a positive
credit event `10`.

This turns the hard L5 branch into a cyclic dominance condition:

```text
after every relevant AB near-well contact, positive 10 credit must precede
any negative 01 debit that would need to spend credit.
```

The proof debt is now to show that the exact dyadic suffix pin and low-entry
window cannot realize this positive-first ordering around all required
near-well contacts.

## Spike Round 4: Phase Order

### Probe: Near-Well Arc Ordering

New diagnostic:

```bash
uv run python tools/analyze_l5_phase_order.py \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  > working_data/l5_phase_order_probe_20260618.md
```

This scans AB near-well arcs and records whether positive `10` credit precedes
negative `01` debit before the next near-well contact.

Result:

| group | arcs | arc length | start slack | min slack | first mismatch distance | neg before pos |
|---|---:|---:|---:|---:|---:|---:|
| all | `201738` | `8/11.0/27/233` | `-0.0457/21473.6637/362809.1725/4136975570.0236` | `-1.9259/2612.2925/74514.7721/726382464.3135` | `0/1.0/3/15` | `144529` |
| high suffix | `201478` | `8/11.0/27/233` | `-0.0457/21546.1536/363325.4813/4136975570.0236` | `-1.9259/2627.6119/74693.6183/726382464.3135` | `0/1.0/3/15` | `144315` |
| scale pass | `260` | `8/11.0/27/89` | `0.0616/14.8318/151.1895/858.5316` | `-1.6814/0.9914/22.3280/253.3561` | `0/1.0/4/6` | `214` |
| hard band | `0` | - | - | - | - | `0` |

First mismatch events:

| group | event counts |
|---|---|
| all | `01=144529`, `10=56653`, `none=556` |
| high suffix | `01=144315`, `10=56607`, `none=556` |
| scale pass | `01=214`, `10=46` |
| hard band | - |

Read: the ambient sampled records often have negative-before-positive
near-well arcs; this is consistent with their failure to satisfy the hard
corridor.  The theorem hard branch would have to live in the empty `hard band`
group and satisfy the positive-first condition.  The probe therefore supports
the language of the next lemma but does not test it directly.

## Spike Round 5: Credit Cones And Dyadic Pinning

### Reviewer Synthesis

The clean next lemma is not yet the final dyadic contradiction.  It is a
contact credit-cone necessity.  Let $r$ be a low-credit near-well contact in
the hard branch:

```math
0\le S_r\le B,
\qquad
B=O(m_A/n),
\qquad
G_r=S_r-B\le0.
```

For a later dangerous negative mismatch $t$, with
$(w_t,\alpha_t)=(0,1)$, survival before the next reset/contact forces the
exact prefix-cone condition

```math
\sum_{\substack{r\le i<t\\(w_i,\alpha_i)=(1,0)}}
C_{i+1,t}(A_i+1/2)
\ge
2A_t+1-2B
-C_{r,t}G_r
+
\sum_{\substack{r\le i<t\\(w_i,\alpha_i)=(0,1)}}
C_{i+1,t}(A_i+1/2).
```

Thus, when $A_t\gg B$, a dangerous `01` cannot be the first mismatch after a
low-credit contact.  It must have prior `10` credit in its weighted prefix
cone.  In the normalized coordinate

```math
U_t=\frac{G_t}{A_t+1},
```

negative survival requires

```math
U_t\ge2-\frac{1+2B}{A_t+1},
```

while matched steps from a low-credit contact keep $U_t\le0$.  This is the
precise algebraic content of the positive-first rule.

The dyadic translation is the next place where the Collatz integer pin must
enter.  Let $\mathsf R_r(w)$ be the rooted parity-cylinder residue of the
pinned word from contact $r$, and let $\mathsf R_r(\alpha)$ be the
corresponding rooted AB residue.  If the two parity continuations agree for
$k$ steps and first differ at $r+k$, then

```math
k=\nu_2(\mathsf R_r(w)-\mathsf R_r(\alpha)).
```

The positive-first condition becomes the residue/phase condition

```math
\alpha_{r+\nu_2(\mathsf R_r(w)-\mathsf R_r(\alpha))}=0.
```

That is, after every relevant low-credit contact, the first dyadic mismatch
must land on an AB zero, not an AB one.

Pulling this agreement condition back to the low-entry entrance gives the
candidate congruence cone.  If the prefix from $b$ to $r$ has cyclic length
$d_r$, odd count $o_{b,r}$, and affine offset $H_{b,r}$, and if
$\mathsf A_r=\mathsf R_r(\alpha)$ is the rooted AB parity-cylinder residue,
then agreement through $k$ steps from $r$ imposes

```math
Q
\equiv
3^{-o_{b,r}}
\left(2^{d_r}\mathsf A_r-H_{b,r}\right)
\pmod {2^{d_r+k}}.
```

The hoped-for final contradiction is now concrete:

```text
the low-entry singleton residue Q cannot lie in all congruence cones needed
to make every relevant near-well contact positive-first.
```

This is an interval-residue problem with extra local valuation constraints,
not a free recurrence problem.  The free recurrence permits shielding; only
the exact dyadic pin and the AB/Christoffel phase can forbid the required
shielding order.

### Current Critical Gap

The local credit-cone lemma assumes a low-credit contact

```math
0\le S_r\le B.
```

An AB near-well contact alone is not enough.  If earlier positive credit passes
through the near-well, it can pay a later `01`.  The next proof round therefore
has two coupled obligations:

1. show that every hard survivor has enough relevant low-credit near-well
   contacts to reset the cone; and
2. prove that the exact singleton residue cannot satisfy the resulting
   valuation/phase requirements across those contacts.

This is now the sharp L5 debt.

## Spike Round 6: Low-Credit Contacts And Valuations

### Blackboard Refinement

The local credit-cone step is now essentially closed.  To avoid conflict with
the low-entry entrance index, write

```math
\mathcal B=m_A+\varepsilon m_A-M
```

for the credit width in this subsection.  In a hard corridor survivor,

```math
S_t\ge0,
\qquad
\mathcal B=O(m_A/n).
```

If at some time $r$,

```math
0\le S_r\le\mathcal B,
```

and $t=r+k$ is the first mismatch between the pinned word $w$ and the AB word
$\alpha$, then the mismatch must be positive:

```math
(w_t,\alpha_t)=(1,0).
```

Indeed, before the first mismatch every step is matched.  Conditional on
survival, matched steps preserve the slab $0\le S\le\mathcal B$:

```math
00:\ S'=\frac12S+\frac12\mathcal B,
\qquad
11:\ S'=\frac32S-\frac12\mathcal B.
```

Thus $S_t\le\mathcal B$ at the first mismatch.  A negative mismatch would
require

```math
S_t\ge2A_t+1-\mathcal B,
```

which is impossible in the hard branch because $A_t\ge m_A\gg\mathcal B$.
This lemma only needs low credit; near-wellness is needed to supply or locate
such contacts, not for the local first-mismatch proof itself.

The global trough supplies at least one low-credit near-well contact.  If
$p$ is a global minimizer of $Y$, bad survival gives

```math
S_p=\varepsilon m_A-h_A(p)\ge0,
```

and since $M\le m_A$,

```math
\mathcal B=m_A+\varepsilon m_A-M\ge\varepsilon m_A.
```

Therefore

```math
0\le S_p\le\varepsilon m_A\le\mathcal B.
```

So the unresolved issue is not existence of one low-credit contact.  It is
whether one global cone already contradicts the pinned residue, or whether the
proof needs a reset-density lemma that supplies enough independent low-credit
contacts.

### Exact Dyadic Child Cone

The valuation translation can be stated one bit more sharply than the previous
agreement-cone form.  Let $b$ be the low-entry entrance index, let the prefix
from $b$ to $r$ have cyclic length $d_r$, odd count $o_{b,r}$, and affine
offset $H_{b,r}$:

```math
2^{d_r}q_r=3^{o_{b,r}}Q+H_{b,r}.
```

Let $\mathsf A_r=\mathsf R_r(\alpha)$ be the rooted AB parity-cylinder
residue.  If the first mismatch after $r$ occurs at distance $k$, then

```math
k=\nu_2(\mathsf R_r(w)-\mathsf A_r),
```

and the positive-first condition is not just agreement modulo $2^{d_r+k}$; it
selects the child congruence

```math
Q\equiv
3^{-o_{b,r}}
\left(2^{d_r}\mathsf A_r-H_{b,r}+2^{d_r+k}\right)
\pmod {2^{d_r+k+1}},
\qquad
\alpha_{r+k}=0.
```

Thus a hard survivor must put the singleton entrance $Q=r_2(s)$ in the
positive child of every relevant low-credit contact cone.

There is also a sharper Archimedean form at the first positive mismatch
$t=r+k$.  Matched low-credit transport gives

```math
0<A_t-q_t\le\mathcal B,
```

where $A_t=m_A+h_A(t)$ is the real AB envelope coordinate.  Pulling this back
to the entrance gives a small-unknown interval representation

```math
Q=
3^{-o_{b,t}}
\left(2^{d_t}(A_t-\delta_t)-H_{b,t}\right),
\qquad
0<\delta_t\le\mathcal B.
```

The dyadic child condition simultaneously prescribes the first nonzero address
bit of the same pullback.  Two independent low-credit contacts would therefore
force two small-unknown Archimedean representations and two positive-child
2-adic representations of the same $Q$ at AB-zero phases.  This looks like
the cleanest next obstruction: either prove enough independent low-credit
contacts, or prove that even the global-trough cone is incompatible with the
legal singleton residue/window.

### Probe: Contact Valuations

New diagnostic:

```bash
uv run python tools/analyze_l5_contact_valuation.py \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  > working_data/l5_contact_valuation_probe_20260618.md
```

Result:

| group | contacts | low credit | valuation mismatches | surviving first-`01` | first-`01` downcross |
|---|---:|---:|---:|---:|---:|
| all | `245169` | `28` | `0` | `0` | `2` |
| global min | `45630` | `18` | `0` | `0` | `0` |
| low credit | `28` | `28` | `0` | `0` | `2` |
| low-credit global min | `18` | `18` | `0` | `0` | `0` |
| hard band | `0` | `0` | `0` | `0` | `0` |

Read: the valuation identity is exact in the finite records: the first parity
mismatch distance equals the $2$-adic valuation of the rooted
parity-cylinder residue difference.  Low-credit global minima have first
mismatch `10` in every sampled case.  The only low-credit first-`01` contacts
immediately downcross, so they are not hard-branch survivors.  The true hard
band remains unsampled; this probe validates the local coordinate and the
survival-aware positive-first rule, not the final theorem.

### Updated Local Verdict

The local theorem should now be named as a closed or nearly closed component:

```text
low credit + corridor survival
  -> first mismatch positive
  -> valuation lands on an AB zero
  -> entrance residue lies in the positive child cone.
```

The remaining L5 debt is global:

```text
hard survivor
  -> enough independent low-credit cones,
```

or else:

```text
the global-trough cone alone is incompatible with the legal singleton residue.
```

The recurrence alone still permits one long surplus excursion carrying credit
through many contacts, so a standalone credit argument does not close L5.  The
next step should be a direct congruence-cone/intersection analysis using the
exact child cone above, with reset-density as the fallback.

## Spike Round 7: Panel Review And Cone Selectivity

### Panel Synthesis

The four-review panel agrees on the following refinement.

First, the interval-residue theorem remains the primitive proof-facing target.
The credit-cone machinery is a proof engine for that target, not a replacement
statement.

Second, the single global-trough cone is locally sharp but not automatically
contradictory.  For a hypothetical survivor with $Q=r_2(s)$, the positive
child congruence is exactly the pulled-back statement that the first rooted
mismatch after the global trough is positive.  When the child modulus is within
the suffix length, this is generally a nonempty suffix cylinder.  It cuts one
bit of the suffix language; it does not empty the legal window by itself.

Third, "many low-credit contacts" is not the right independence notion.  If
several low-credit indices lie in the same matched run before the same first
positive mismatch, they all produce the same child bit.  Independence should
mean one of:

- distinct reset episodes with distinct first-positive targets;
- non-nested or contradictory child congruences after reduction to the entrance
  scalar $Q$;
- incompatible Archimedean small-$\delta$ pullback intervals attached to
  different reset episodes.

Fourth, there is a reset-free route worth keeping on the blackboard.  The full
cycle identity

```math
\left(1-\frac{3^u}{2^n}\right)G_r
=
\sum_i C_{i+1,r+n}\eta_i(A_i+1/2)
```

with $G_p\in[-\mathcal B,0]$ at the global trough turns the hard branch into a
narrow signed-kernel cancellation problem.  This might avoid proving reset
density if the AB phase order gives a sign/magnitude gap.

### Probe: Global-Trough Cone Selectivity

New diagnostic:

```bash
uv run python tools/analyze_l5_global_cone_selectivity.py \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  > working_data/l5_global_cone_selectivity_probe_20260618.md
```

This checks whether the positive child cone from the global trough intersects
the fake bad entrance intervals in the current ridge-basin records.

Result:

| group | records | first events | cone bits | bad interval hits | width bits | width < modulus | $q_b-\beta$ |
|---|---:|---|---:|---:|---:|---:|---:|
| all | `15210` | `10=15209`, `01=1` | `45/61.0/78/209` | `0` | `0/8.0/12/24` | `2386` | `7524/4430012.0/65654151/2662264423` |
| bad interval | `2387` | `10=2386`, `01=1` | `45/61.0/78/209` | `0` | `0/8.0/12/24` | `2386` | `7524/4430012.0/65654151/2662264423` |
| bad positive child | `2386` | `10=2386` | `45/61.0/78/209` | `0` | `0/8.0/12/24` | `2386` | `7524/4430012.0/65654151/2662264423` |

Read: no fake bad interval intersects the global-trough positive child cone in
these records.  However, in the current data this mostly reflects the same
one-sided order certificate already seen earlier: the singleton representative
lies above the fake interval, and the child modulus is deeper than the
interval endpoint.  The theorem hard band is still unsampled.  The result
therefore supports the certificate pattern, but does not prove the single-cone
route by itself.

### Updated Next Targets

The next proof attempt should choose one of three precise targets:

1. **One-cone plus distance.**  Prove that the global-trough positive child
   class misses the Archimedean small-$\delta$ interval and legal low-prefix
   window.  A useful sufficient form is a uniform interval-width/lattice-gap
   estimate, not merely the congruence.
2. **Full-cycle signed-kernel gap.**  Use the cyclic identity for $G$ to show
   that the AB phase cannot support the required narrow cancellation with
   $G_p\in[-\mathcal B,0]$.
3. **Distinct reset-episode incompatibility.**  Prove the hard survivor has at
   least two distinct reset episodes and show their child cones plus
   small-$\delta$ pullback intervals have empty common legal intersection.

The third target should not be phrased as "many low-credit contacts" without
this distinct-target reduction.  Raw contact count can collapse to one child
bit.

## Spike Round 8: One-Cone Distance Probe

The sharpest concrete next step is the first Round 7 target: combine the
global-trough positive child cone with the Archimedean small-$\delta$ interval
from the same first positive mismatch.

At the global trough $r$, let $t=r+k$ be the first mismatch.  In the hard
branch the local lemma forces $(w_t,\alpha_t)=(1,0)$, and the real coordinate
gives

```math
0<A_t-q_t\le\mathcal B.
```

Pull this interval back to the entrance:

```math
q_b=P_{tb}q_t+H_{tb},
```

so the allowed one-cone Archimedean window is

```math
P_{tb}(A_t-\mathcal B)+H_{tb}
\le q_b <
P_{tb}A_t+H_{tb}.
```

The one-cone distance target is therefore:

```text
the positive child residue class from the global trough
misses this pulled-back small-delta interval inside the legal low-prefix
window.
```

New diagnostic:

```bash
uv run python tools/analyze_l5_one_cone_distance.py \
  working_data/l5_ridge_basin_rows89_145_233_C24_20260618.csv \
  working_data/l5_ridge_basin_row233_147_B24_C32_20260618.csv \
  > working_data/l5_one_cone_distance_probe_20260618.md
```

Result:

| group | records | first events | $\mathcal B/m_A$ | $\delta/m_A$ | cone bits | $t$-mod bits | cone hits | side | $\mathcal B_*/m_A$ | $\Delta/(D m_A)$ | parity gap$/m_A$ | actual/parity | $\Delta/(D\mathcal B)$ | $(\Delta/D-\mathcal B)/m_A$ |
|---|---:|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| all | `15210` | `10=15209`, `01=1` | `-52000.0695/-1625.6098/-89.2273/0.7276` | `1.0518/1.5084/1.7168/2.4091` | `24/29.0/29/34` | `17/22.0/25/28` | `0/0.0/0/0` | `none=15190`, `below=20` | `1.0518/1.5084/1.7168/2.4091` | `1.0518/1.5084/1.7168/2.4091` | `0.0013/0.0067/0.0093/0.0244` | `94.6585/266.2225/419.1297/1818.8150` | `1.9881/2.3595/2.8698/3.3109` | `0.5227/0.9695/0.9892/1.6814` |
| positive child | `15209` | `10=15209` | `-52000.0695/-1625.6098/-89.2273/0.7276` | `1.0518/1.5084/1.7168/2.4091` | `24/29.0/29/34` | `17/22.0/25/28` | `0/0.0/0/0` | `none=15189`, `below=20` | `1.0518/1.5084/1.7168/2.4091` | `1.0518/1.5084/1.7168/2.4091` | `0.0013/0.0067/0.0093/0.0244` | `94.6585/266.2225/419.1297/1818.8150` | `1.9881/2.3595/2.8698/3.3109` | `0.5227/0.9695/0.9892/1.6814` |
| global low credit | `6` | `10=6` | `0.5290/0.5290/0.5290/0.7276` | `1.0518/1.0518/1.0518/1.4986` | `29/29.0/29/29` | `21/23.5/25/27` | `0/0.0/0/0` | `below=6` | `1.0518/1.0518/1.0518/1.4986` | `1.0518/1.0518/1.0518/1.4986` | `0.0093/0.0093/0.0093/0.0093` | `113.5558/113.5558/113.5558/161.7940` | `1.9881/1.9881/1.9881/2.0596` | `0.5227/0.5227/0.5227/0.7710` |
| hard band | `0` | - | - | - | - | - | - | - | - | - | - | - | - | - |

Read: no record has the positive child cone hitting the pulled-back
small-$\delta$ interval.  This is the first probe that directly targets the
one-cone plus Archimedean distance theorem rather than only the fake
active-cell interval.  It supports the certificate pattern, but current
records still do not populate the theorem hard band.  In the records where
the interval exists, every miss is on the low side:

```math
q_t<A_t-\mathcal B.
```

Thus the sharper observed certificate is a first-positive overspend bound,
not a generic nearest-lattice miss.  The critical width $\mathcal B_*$ is the
amount of credit needed for the positive-child lattice to first hit the
interval.  In the low-credit records sampled here, $\mathcal B_*/m_A$ is
fixed-scale, while the theorem hard branch would have
$\mathcal B/m_A=O(1/n)$.

The exact mismatch-coordinate probe confirms that the denominator-cleared
lattice gap and the pulled-back critical width are the same object in all
records where they are defined:

```math
\Delta_t/D=\mathcal B_*.
```

Thus the current algebra target can be stated directly in either coordinate.
The parity-only comparison is also clarifying.  The nearest odd
positive-child integer below $A_t$ is much closer to $A_t$ than the actual
low-entry residue class: in the global-low-credit rows the actual gap is
about $113$ to $162$ times the parity-only gap.  Thus the obstruction is not
just "positive child near an AB zero"; it must use the phase imposed by the
legal singleton/low-prefix residue.
The visual map of the proof space is saved at
`working_data/l5_problem_space_visual_20260618.md`.

### Updated Next Step

The immediate blackboard target should be:

```text
One-Cone Distance Lemma:
for a hard survivor, the global-trough positive child residue class cannot
intersect the pulled-back interval
[P_{tb}(A_t-\mathcal B)+H_{tb},\ P_{tb}A_t+H_{tb})
inside the legal low-prefix window.
```

Equivalently, in the strongest observed orientation:

```text
One-Cone Overspend Lemma:
the global-trough positive child forced by the legal singleton residue has
A_t-q_t>\mathcal B
at the first positive mismatch.
```

A denominator-cleared version may be the cleanest theorem statement.  Let
$D=2^n-3^u$, let $\rho^A_t=D A_t$ be the AB numerator at the first positive
mismatch $t$, and let $R_t$ be the corresponding positive-child residue class
for $q_t$.  If $o=o_{b,t}$ is the odd count from the entrance to $t$, then the
pulled-forward child lattice has step $2\cdot3^o$:

```math
q_t\equiv R_t\pmod {2\cdot3^o}.
```

Define the lattice gap

```math
\Delta_t
=
\min\{\rho^A_t-Dy>0:\ y\equiv R_t\pmod {2\cdot3^o}\}.
```

Then one-cone distance is exactly the residue-gap inequality

```math
\Delta_t>D\mathcal B.
```

This is the next blackboard target.  For the large-row theorem, a weaker
macroscopic gap statement should already suffice.  The hard branch has
$\mathcal B/m_A=O(1/n)$, so it would be enough to prove, under the hard
survivor hypotheses, a row-uniform lower bound

```math
\Delta_t/(D m_A)\ge c_0>0.
```

The sampled global-low-credit records have
$\Delta_t/(D m_A)=\mathcal B_*/m_A\ge1.0518$, far stronger than needed for
an asymptotic contradiction.  The proof should therefore focus on excluding
microscopic gaps for the specific legal low-entry positive-child residue,
not on optimizing constants and not on the parity-only positive-child class.

An equivalent singleton formulation may be the best blackboard coordinate.
Let $v=w_t\cdots w_{b-1}$ be the cyclic segment from the first positive
mismatch $t$ to the suffix entrance $b$, with length $\ell$, odd count $o$,
and accelerated offset $c_v$, so

```math
q_b={3^o q_t+c_v\over 2^\ell}.
```

In the singleton branch $q_b=r_2(s)$, hence

```math
q_t={2^\ell r_2(s)-c_v\over 3^o}.
```

The macroscopic one-cone gap is therefore equivalent to the transported
suffix phase inequality

```math
3^o\rho^A_t-D(2^\ell r_2(s)-c_v)
\ge c_0\,3^o\rho^A_{\min}.
```

This isolates the true missing ingredient: the zero-address suffix residue,
after transport back to the first positive mismatch, must stay a fixed
$m_A$-scale distance below the AB coordinate.

If this fails, the next fallback is the reset-free signed-kernel identity from
Round 7, not raw reset-density.  Distinct reset episodes should remain a third
route only after the one-cone and signed-kernel attempts are exhausted.

## Working Verdict

The theorem-facing L5 centered-cell target is interval-residue avoidance:

```math
\left\{
x\in\mathbb Z:
x\equiv r_2(s)\pmod {2^L},
x\ \text{satisfies the legal low-prefix window}
\right\}
\cap
\bigcup_{p=0}^{n-1}I_p
=\emptyset,
```

with the singleton corollary $Q(s)=r_2(s)\notin\bigcup_p I_p$ after the
long-suffix size bound.  This centered-cell target is distinct from the
pullback-positivity target $q_b<\Lambda_{\mathrm{all},b}(f,\varepsilon)$,
though either target would close the contradiction once centered-cell import
is in force.

The literature does not close this directly.  Spike Round 1 shows that the
literal common-factor adaptation is too naive:

```text
bad pinned-cell survival
  does not imply
long raw AB parity-word agreement.
```

The better current proof engine is:

```text
bad pinned-cell survival
  -> near-AB-minimum weighted corridor
  -> global trough is a low-credit contact
  -> positive-child valuation cone
  -> impossible cone/interval requirements under exact dyadic pinning.
```

The automatic/Sturmian literature remains useful as background for why dyadic
and mechanical phase structures should be incompatible, but the active proof
should now be driven by the exact interval-residue formulation plus the
contact credit-cone/valuation lemma.  If the single global cone plus
Archimedean distance is too weak, the fallback is not raw reset density but a
distinct reset-episode lemma producing explicit cone/interval incompatibility.
If a sequence-rigidity theorem enters later, it will likely apply to a derived
level-set, active-contact, or valuation itinerary, not to raw parity words.
