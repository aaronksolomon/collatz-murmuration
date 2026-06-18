# Integer Admissibility Proof Outline v2

Date: 2026-06-18

**Purpose.** A theorem-facing proof outline for the integer cycle admissibility
bound.  This replaces the working ledger in
`integer-admissibility-proof-outline.md`, which accumulated exploration
artifacts alongside the core logic.  The exact lemmas formerly in
`integer-admissibility-exact-lemmas.md` are folded in here.  Each lemma has a
clean statement, a status, a proof route, and an explicit list of remaining
debts.

---

## Main Theorem Target

**Theorem (target).** For all sufficiently large $(n, u)$ in the positive-denominator
strip, no positive integer cycle of parity length $n$ and odd-step count $u$
exists.

The proof is by contradiction: assume a large surviving integer cycle
candidate, place it in the AB-centered stability cell, derive a lower bound on
the correction parameter $E$, and show it forces centered AB-envelope damage
incompatible with that cell.

---

## Notation

Fix a positive-denominator row $(n, u)$, so $D = 2^n - 3^u > 0$.  Put
$\lambda = 3^u/2^n$ and $\delta = 1 - \lambda = D/2^n$.

For $b \in \{0, 1\}$, the accelerated branch and its homogeneous factor are

```math
C_b(x) = \frac{(1+2b)x + b}{2}, \qquad a_b = \frac{1+2b}{2}.
```

For a parity word $w = w_0 \cdots w_{n-1}$ with $\sum_t w_t = u$, the rooted
return map is $T_w(x) = \lambda x + \tau_w$, and its real fixed coordinate is

```math
X_0(w) = \frac{\tau_w}{1 - \lambda}.
```

The **cyclic fixed-coordinate profile** is $X_{t+1} = C_{w_t}(X_t)$.  Write
$m(w) = \min_t X_t(w)$ and $h_w(t) = X_t(w) - m(w)$.

Let $m_A$ be the AB-word floor in the same row, and $h_A(t) = X_A(t) - m_A$
the centered AB height.  The **centered negative AB-envelope defect** is

```math
G_A^-(w) = \frac{1}{m_A} \max_t \bigl(h_A(t) - h_w(t)\bigr)_+.
```

The **parity-cylinder least residue** $R$ for the rooted word is written in
triangular address bits $R = \sum_{t=0}^{n-1} \ell_t 2^t$, $\ell_t \in \{0,1\}$.

For a selected suffix beginning at $B$ and ending before $N \leq n$, write
$s = w_B \cdots w_{N-1}$, $L = N - B$.

---

## Proof Chain Overview

Assume a large surviving integer cycle candidate.

1. **L1** places it in the AB-centered dangerous cell:
   $m(w) \geq f m_A$,  $G_A^-(w) \leq C_{\mathrm{AB}}/n$.
2. **L2** supplies a low-entry root $R_j < 2^B$ and a long zero-address
   suffix.
3. **L3** shows the long zero-address suffix forces $q_B = r_2(s)$, removing
   continuum entrance freedom.
4. **L4** gives the global shadow identity
   $X_t = q_t + A_t E$ and the cycle-lift corollary $E = 2^n k$; L2 + upper-scale
   gives $k = 0$ hence $E = 0$.
5. **L5** applies the L1 lower fence to the shadow to force
   $E \geq \Theta_{\mathrm{all}}(f, C_{\mathrm{AB}}/n)$.
   In the lift-zero branch ($E = 0$), the proof closes if the main L5 debt
   proves $\Theta_{\mathrm{all}}(f, C_{\mathrm{AB}}/n) > 0$.
6. **L5B** handles the upper-contact branch: if the shadow supplies a suffix
   upper gate, split on endpoint ridge height.
   High endpoint gives fixed centered defect directly via L6.
   Low endpoint has a final-scale local no-shield proof candidate; the
   remaining work is theorem-facing bookkeeping of hypotheses and constants.
7. **L6** converts any pullback or shifted-margin witness into centered
   AB-envelope damage $G_A^-(w) \geq \delta_*$.
8. **L7** contradicts $G_A^-(w) \leq C_{\mathrm{AB}}/n$ for large rows.

---

## Lemma 1: Cycle-to-Centered-Cell Import

### L1A: Centered Stability Cell (definition)

**Statement.** Define the centered AB stability cell

```math
\mathcal{D}_{\mathrm{AB}}(f, C_{\mathrm{AB}})
= \bigl\{w : m(w) \geq f m_A,\; G_A^-(w) \leq C_{\mathrm{AB}}/n \bigr\}.
```

The global AB lower fence follows immediately from membership: for every $t$,

```math
X_t(w) \geq f m_A + h_A(t) - C_{\mathrm{AB}} m_A / n.
```

**Status.** Definition only; no debt.

---

### L1B: Cycle Survivor Import

**Statement.** Every large surviving integer cycle candidate (not excluded by
any prior finite bound) lies in $\mathcal{D}_{\mathrm{AB}}(f, C_{\mathrm{AB}})$
for some fixed $f > 0$ and row-scale constant $C_{\mathrm{AB}}$.

**Status.** The hardest global debt.  Partial foundations exist from AB
minimax / Green floor-loss theory.  The key missing piece is connecting
cycle-survival directly to $G_A^-(w) \leq C_{\mathrm{AB}}/n$.

**Proof Route.** Use AB-centered stability in the coordinates $m(w)/m_A$
and $G_A^-(w)$.  Avoid fixed active-well distance assumptions: the
theorem-facing gate is the numeric centered-defect bound.

**Debts.**
- State exact hypotheses under which a cycle survivor must satisfy
  $G_A^-(w) \leq C_{\mathrm{AB}}/n$.
- Fix the admissible floor gate $f$ (currently calibrated at $f = 0.15$;
  must become a theorem-stated constant).
- Import or prove the floor side $m(w) \geq f m_A$ in the same theorem,
  not as a downstream assumption.
- Separate the asymptotic row argument from finite-front exceptions.
- Any active-well localization corollary must specify the protected distance
  scale or the AB well spacing; it is downstream of the centered gate.

---

## Lemma 2: Low-Entry and Zero-Address Suffix

### L2A: Triangular Address Equivalence (exact)

**Statement.**
```math
R < 2^B \;\Longleftrightarrow\; \ell_t = 0 \text{ for all } t \geq B.
```
If $R < 2^B$, the suffix of the low-entry integer shadow is an ordinary
accelerated integer itinerary:
```math
q_{t+1} = C_{w_t}(q_t) \qquad (B \leq t < N).
```

**Proof.** The first claim is the uniqueness of binary expansion in
$[0, 2^n)$.  The second follows because the triangular-address corrections
are controlled by $\ell_t$; on the zero-address suffix they vanish, leaving the
ordinary branch recurrence.

**Status.** Done.

---

### L2B: Asymptotic Low-Entry Supply

**Statement.** For every fixed linear cap $B(n) \geq \alpha n$, AB minimax
and Lemma M give $m(w) < 2^{B(n)}$ for all sufficiently large candidate
lengths.  The residue-lift identity then forces a lift-zero minimum root,
hence $R_j = X_j < 2^B$: low entry.

**Status.** Asymptotically closed for fixed linear caps.  See
`step3-low-entry-barrier-hypothesis.md`, "Formalization: Asymptotic
Low-Entry Supply."

**Proof Route.** AB minimax supplies $m(w) \leq m_A$.  Choose $B$ so that
$m_A < 2^B \leq 2^n$.  If $X_j < 2^B$ at a minimum root then $k_j = 0$ and
$R_j = X_j < 2^B$.  Conversely if no root has $R_j < 2^B$ then every
coordinate is at least $2^B$, contradicting $m(w) \leq m_A < 2^B$.

**Debts.**
- State the theorem-facing cap regime $B(n)$ and suffix deficit $C(n)$.
- If explicit finite thresholds are needed, compute $n_0(\alpha)$ from the
  Baker constant or pair with existing finite cycle-length bounds.

---

## Lemma 3: Long Suffix Fixes the Entrance Quotient (exact)

**Statement.** For every length-$L$ suffix word $s = s_0 \cdots s_{L-1}$
there is a unique residue $r_2(s) \pmod{2^L}$ whose first $L$ accelerated
parities are $s$.  Hence any $q_B$ realizing $s$ satisfies
```math
q_B \equiv r_2(s) \pmod{2^L}.
```
If additionally $0 \leq q_B < 2^L$, then $q_B = r_2(s)$ exactly.  A
sufficient condition for uniqueness is $L > 2B$, since $0 < R < 2^B$ implies
$q_B < 2^{2B}$ after $B$ accelerated steps.

**Proof.** Construct $r_2(s)$ by one-bit lifting: at each stage, exactly one
choice of the next binary digit gives the correct parity.  Induction gives a
unique residue mod $2^L$.  Uniqueness in $[0, 2^L)$ follows from the range
constraint.

**Status.** Exact.

**Role.** Removes the fake-continuum degree of freedom in $q_B$ for a long
forced zero-address suffix.

**Debts.**
- Move the one-bit lifting definition into proof prose with consistent indexing.
- Tighten or replace the crude $2^{2B}$ growth bound if needed.
- State the growth condition $n - C - B > 2B$ or its optimized version.

---

## Lemma 4: Shadow Identities (exact)

### L4A: Affine Suffix Identity

**Statement.** On a zero-address suffix $s = w_B \cdots w_{N-1}$, define
```math
P_t = \prod_{m=0}^{t-1} a_{w_{B+m}} = \frac{3^{S_t}}{2^t}, \qquad
S_t = \sum_{m=0}^{t-1} w_{B+m},
```
and $H_t$ by the affine composition
$C_{w_{B+t-1}} \circ \cdots \circ C_{w_B}(x) = P_t x + H_t$.  Then

```math
X_{B+t} = P_t X_B + H_t, \qquad q_{B+t} = P_t q_B + H_t,
```

and therefore

```math
X_{B+t} - q_{B+t} = P_t (X_B - q_B).
```

**Proof.** Both $X$ and $q$ follow the same branch maps on the zero-address
suffix.  Compose affine maps; the common homogeneous factor is $P_t$ and the
accumulated inhomogeneous term is $H_t$.  Subtract to get error propagation.

**Status.** Exact.  Symbolic certificate in
`tools/certify_integer_itinerary_shadow_identity.py` reports zero residuals.

---

### L4B: Global Shadow Identity and Cycle-Lift Corollary

**Statement.** Put $\Delta = T_w(R) - R$ and $E = \Delta/\delta$.  Then

```math
X_t = q_t + A_t E, \qquad A_t = \prod_{m=0}^{t-1} a_{w_m}.
```

**Proof.** Since $T_w(x) = \lambda x + \tau_w$ and $X_0 = \tau_w/(1-\lambda)$,

```math
\Delta = T_w(R) - R = \delta(X_0 - R),
```

so $X_0 = q_0 + E$.  Both profiles follow the same branch maps; their
difference evolves homogeneously to give $X_t - q_t = A_t E$.

**Cycle-lift corollary.** If $X_0 = R + 2^n k$ for $k \in \mathbb{Z}_{\geq 0}$,
then $\Delta = D k$ and $E = 2^n k$.  Hence $E = 0$ iff $k = 0$.  If an
independent upper-scale bound gives $0 < X_0 < 2^B \leq 2^n$, then $k = 0$
and $R = X_0 < 2^B$, so L2A supplies low entry.

**Status.** Exact.

**Debts.**
- Promote to final proof prose with consistent indexing throughout.
- State the rooted version (based at the minimum root $j$) alongside the
  version based at $t = 0$.

---

## Lemma 5: Global Pullback Threshold (main proof debt)

**Statement (exact part — E6 / L5A).** If $m(w) \geq f m_A$ and
$G_A^-(w) \leq \varepsilon$, then every coordinate satisfies

```math
X_t(w) \geq f m_A + h_A(t) - \varepsilon m_A.
```

In the shadow coordinates from L4B, this forces

```math
E \geq \Theta_{\mathrm{all}}(f, \varepsilon)
:= \max_{0 \leq t < n}
\frac{(f + h_A(t)/m_A - \varepsilon) m_A - q_t}{A_t}.
```

**Proof.** From $G_A^-(w) \leq \varepsilon$ we get $h_w(t) \geq h_A(t) - \varepsilon m_A$.
Combine with $m(w) \geq f m_A$ to get the coordinate fence.  Substitute
$X_t = q_t + A_t E$ and divide by $A_t > 0$; maximize over $t$.

**Status (exact part).** Done.  This is the pullback fence.  Its
contrapositive: if $E \leq \Phi$ and $\Theta_{\mathrm{all}}(f, \varepsilon) > \Phi$,
then the word cannot belong to $\mathcal{D}_{\mathrm{AB}}$.

---

**Statement (main proof debt — L5-main).** In the lift-zero exact-cycle branch,
L2B and the cycle-lift corollary give $E = 0$.  The theorem therefore requires

```math
\Theta_{\mathrm{all}}(f, C_{\mathrm{AB}}/n) > 0.
```

**Status.** Sharp theorem target.  Empirically supported on checked rows and
caps; not proved asymptotically.  The current recovery note is
`lemma5-global-pullback-positivity.md`.

**Debts.**
- **Main debt.** Prove $\Theta_{\mathrm{all}}(f, C_{\mathrm{AB}}/n) > 0$ in the
  supplied lift-zero low-entry branch.  The most promising approach is to
  combine the AB ridge geometry (lower fence from L1A) with the exact shadow
  $q_t$ orbit, showing the maximum over $t$ must be positive for large enough
  rows.
- Explain why any suffix-safe or high-suffix escape still has a whole-cycle
  pullback witness, possibly outside the forced zero-address suffix.
- Determine whether the proof uses AB ridge geometry, integer-shadow excursion
  bounds, discrete suffix congruence, or the global phase/order relation among
  these structures.
- Separate finite-front behavior from the asymptotic argument.
- If extending later to near-cycles, identify the corresponding nonzero $\Phi$
  separately.

---

## Lemma 5B: Shifted-Hull Step 4 (upper-contact branch)

**Context.** L5B is the Step 4 upper-contact branch, separate from the L5-main
global pullback positivity debt.  It is used when a suffix upper gate is
available and the proof wants a fixed centered-defect witness from the shifted
AB ridge geometry.

**Setup.** For a zero-address suffix $J = [B, N)$, floor gate $f$, and suffix
upper gate $M$, define the admissible suffix band

```math
I_s(f, M) = \bigl\{X : f m_A \leq \min_{j \in J} Y_j(X) \leq M m_A \bigr\},
```

and the shifted AB-ridge margin

```math
\mu_s(X; f) = \max_{j \in J} \Bigl[f + h_A(j)/m_A - Y_j(X)/m_A\Bigr].
```

If $m(w) \geq f m_A$, then $G_A^-(w) \geq \mu_s(X_B; f)$ (this is L6 below).

**Statement.** There exist fixed constants $f, M, c_0 > 0$ with
$0 < M < 1$ and

```math
K = M - f + c_0 < \frac{1 - M}{2}
```

such that every dangerous forced suffix $s$ in the upper-contact branch splits
as follows.  Let $i_*$ be the upper-pullback endpoint and write
$r_i = h_A(i)/m_A$.

- **High-endpoint case:** $r_{i_*} \geq K$.  Then directly,
  $G_A^-(w) \geq r_{i_*} + f - M \geq c_0$, contradicting L1 for large rows.
- **Low-endpoint case:** $r_{i_*} < K$.  The final-scale local no-shield lemma
  should force a neighboring witness with shifted margin $> c_0$, again giving
  fixed centered defect by L6.

**Status.** Final-scale proof candidate, not yet polished into theorem prose.
The local endpoint-neighbor argument in
`step4-lemma5b-endpoint-separation-spike.md` closes the residual when
$|J|\geq2$, $r_j\geq0$, $0<M<1$, and $K<(1-M)/2$.  Strong
$\eta\approx1$ shifted-margin probes remain useful diagnostics, but the final
large-row theorem only needs a fixed small $c_0$.

**Proof Route.** For each suffix, $\mu_s(X; f)$ is a maximum of affine
functions of $X_B$.  Its bad cells are controlled by the upper-pullback endpoint
$i_*$.  High endpoint is discharged by L1 + L6.  In the residual case use the
endpoint excursion $e_j$ and the shielded field $g_j = r_j - e_j$.  At an
upper-contact endpoint, $e_i = 0$ and $r_i < K$.  The suffix recurrence forces
either the successor or predecessor to have $g_j > K$, provided
$K < (1-M)/2$.  This gives the needed shifted-margin witness.

**Debts.**
- Identify the theorem-level dangerous upper-contact suffix class precisely.
  The correct filters are L1 coordinates $m(w) \geq f m_A$,
  $G_A^-(w) \leq C_{\mathrm{AB}}/n$, not scalar Green or broad floor gates.
- Treat suffix band membership as supplied by L5 / global pullback: the lower
  gate comes from $m(w) \geq f m_A$; the upper gate $M$ is the upper-contact
  branch hypothesis.
- Promote the local low-endpoint no-shield proof into formal notation:
  suffix index set $J=[B,N)$, strict high/residual split, endpoint boundary
  cases, AB-height fact $r_j\geq0$, and the consequence that an AB-zero step
  near a trough forces the previous height inequality.
- Fix final constants satisfying $0<M<1$ and $M-f+c_0<(1-M)/2$; for the
  working values $f=0.15$, $M=0.25$, the local range is $c_0<0.275$.
- Decide whether fake continuum cells need separate treatment.  Current
  probes show the high-$\eta$ bad intervals are high-endpoint discharges and
  contain no observed admissible amplitudes.
- Keep weighted-debt and strong-$\eta$ diagnostics as stress tools rather than
  theorem-critical dependencies unless the local proof candidate fails.
- Handle finite-row/front exceptions.

---

## Lemma 6: Witness Implies Centered Damage (exact)

**Statement.** If $m(w) \geq f m_A$ and for some coordinate $t$,

```math
f + h_A(t)/m_A - X_t(w)/m_A \geq \eta,
```

then $G_A^-(w) \geq \eta$.  In particular, $\mu_s(X_B; f) \geq \eta$ gives
$G_A^-(w) \geq \eta$, and the high-endpoint condition $Y_{i_*}(X_B) \leq M m_A$
gives $G_A^-(w) \geq r_{i_*} + f - M$.

**Proof.** From $m(w) \geq f m_A$,

```math
h_w(t)/m_A = (X_t(w) - m(w))/m_A \leq X_t(w)/m_A - f.
```

Hence $(h_A(t) - h_w(t))/m_A \geq f + h_A(t)/m_A - X_t(w)/m_A$.  Taking the
positive part and maximizing gives the result.

**Status.** Done.

**Debts.** None beyond aligning notation in the final proof.

---

## Lemma 7: Contradiction to AB Stability

**Statement.** For large enough rows, the fixed centered defect $\delta_*$
produced by L5 or L5B satisfies $\delta_* > C_{\mathrm{AB}}/n$.  This
contradicts L1: a cycle candidate cannot simultaneously lie in
$\mathcal{D}_{\mathrm{AB}}$ and sustain $G_A^-(w) \geq \delta_*$.

**Status.** Formal once the defect constant $\delta_*$ and the threshold $n_0$
are fixed.

**Debts.**
- Determine the explicit threshold $n_0$ from the final defect constant
  $\delta_*$ and $C_{\mathrm{AB}}$.
- Pair with finite verification or existing finite cycle-length bounds to cover
  small rows.

---

## Proof Debts Summary

| Lemma | Status | Remaining Debt |
|---|---|---|
| L1A: Cell definition | Done | None |
| L1B: Cycle-to-cell import | Open (hard) | Show cycle survivors satisfy $G_A^- \leq C_{\mathrm{AB}}/n$; fix $f$ as theorem constant |
| L2A: Zero-tail equivalence | Done (exact) | Notation / indexing cleanup |
| L2B: Low-entry supply | Asymptotically closed | Fix cap regime $B(n)$; compute $n_0$ from Baker constant |
| L3: Suffix fixes $q_B$ | Done (exact) | Formalize one-bit lifting; state growth condition $L > 2B$ |
| L4A: Affine suffix identity | Done (exact) | Promote to proof text with consistent indexing |
| L4B: Global shadow + cycle-lift | Done (exact) | Promote whole-cycle version alongside suffix version |
| L5 (exact part): Pullback fence | Done (exact) | None for the fence itself |
| L5 (main debt): $\Theta_{\mathrm{all}} > 0$ | **Open (hard)** | Prove global pullback separation in lift-zero branch |
| L5B: Step 4 endpoint split | Final-scale proof candidate | Formalize local no-shield lemma, constants, suffix class, and finite-front handling |
| L6: Witness-damage | Done (exact) | Notation cleanup |
| L7: Contradiction | Formal once L5/L5B close | Fix $n_0$ from $\delta_*$ and $C_{\mathrm{AB}}$ |

---

## What the Proof Still Needs

There are two hard, discovery-level open debts.  L5B now looks like a
subsidiary formalization problem at the final fixed-defect scale; the stronger
$\eta\approx1$ shifted-margin statement remains a useful stress target but is
not required for the large-row theorem.

**Debt A: Cycle-to-cell import (L1B).**  Prove that every large surviving
integer cycle candidate lies in $\mathcal{D}_{\mathrm{AB}}(f, C_{\mathrm{AB}})$.
This is the global import of cycle survival into the centered AB-stability
coordinates.  It requires showing both $m(w) \geq f m_A$ and
$G_A^-(w) \leq C_{\mathrm{AB}}/n$ hold simultaneously for any cycle
survivor not already excluded by finite bounds.

**Debt B: Global pullback separation (L5, main part).**  Prove

```math
\Theta_{\mathrm{all}}(f, C_{\mathrm{AB}}/n) > 0
```

in the lift-zero low-entry branch supplied by L2.  This is the
theorem-level core of Step 3/Step 5: the AB lower fence forces the
homogeneous correction $E$ above zero, but the exact cycle branch forces
$E = 0$, giving a contradiction — provided the threshold is shown to be
genuinely positive.

**Subsidiary debt (L5B):** The low-endpoint residual no-gap lemma in the
upper-contact Step 4 branch.  The current local endpoint-neighbor proof
candidate is sharp enough for final-scale $c_0$; it needs polishing and
constant bookkeeping, not a fresh broad search unless a formal check breaks.

---

## Related Files

- `integer-admissibility-exact-lemmas.md` — the stable exact algebra (E1–E7)
  that has been folded into this outline; retained as a clean algebra reference.
- `lemma5-global-pullback-positivity.md` — focused recovery note for the
  L5-main global pullback positivity debt.
- `step3-low-entry-barrier-hypothesis.md` — detailed derivation record for
  L2B (asymptotic low-entry supply).
- `step4-lemma5b-endpoint-separation-spike.md` — current focused workspace for
  the final-scale L5B endpoint split and local no-shield proof candidate.
- `step4-shifted-margin-proof-attempt.md` — historical derivation log for L5B.
- `step4-shifted-margin-falsification-spike.md` — active falsification guide
  for the stronger Step 4 continuum bound.
- `step4-weighted-debt-barrier.md` — historical/diagnostic entry for the exact
  weighted-debt identity behind strong L5B stress tests.
- `step3-integer-itinerary-ab-mismatch-spike.md` — the algebraic bridge
  between integer-itinerary suffix damage and AB lower-envelope geometry.
- `integer-admissibility-proof-outline.md` — the earlier working ledger;
  contains evidence anchors, tool command trail, and commit history.
