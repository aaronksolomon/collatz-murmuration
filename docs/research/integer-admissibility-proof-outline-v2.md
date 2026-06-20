# Integer Admissibility Proof Outline v2

Date: 2026-06-18
Status audit: 2026-06-19

**Purpose.** A theorem-facing proof outline for the integer cycle admissibility
bound.  This replaces the working ledger in
`integer-admissibility-proof-outline.md`, which accumulated exploration
artifacts alongside the core logic.  The exact lemmas formerly in
`integer-admissibility-exact-lemmas.md` are folded in here.  Each lemma has a
clean statement, a status, a proof route, and an explicit list of remaining
debts.

**Current map.** This is still a working proof outline, not a final polished
proof.  The latest L1B work has replaced the old monolithic "cycle-to-cell
import" by a branch-reduction scaffold: AB minimax supplies the upper scale and
low-entry mechanism, the suffix upper-gate branch is mostly L5B bookkeeping,
and the high-suffix stable branch reduces back to L5-main.  The active
discovery crux is now L5-main: the hard-band one-cone / phase-alignment
problem for the exact low-entry singleton shadow.

---

## External Review Context

This note concerns the accelerated Collatz map, where each step records whether
the odd branch was used before dividing by $2$.  A length-$n$ parity word
$w=w_0\cdots w_{n-1}$ with $u$ odd steps defines an affine return map.  The
row $(n,u)$ is the set of all such words, and the positive-denominator regime
is $D=2^n-3^u>0$.

A positive integer cycle would give a parity word whose cyclic affine fixed
coordinates are all positive integers.  The program studies which rows and
words can remain integer-admissible after known finite and structural
exclusions.  The main theorem target is asymptotic: for all sufficiently large
positive-denominator rows, no surviving positive integer cycle candidate
exists.

Core terms used below:

- **Accelerated branches:** $C_0(x)=x/2$ and $C_1(x)=(3x+1)/2$.
- **Cyclic fixed-coordinate profile:** the real cycle coordinates
  $X_{t+1}=C_{w_t}(X_t)$ for a word $w$.
- **AB word:** the same-row balanced/mechanical extremal word used as the
  comparison profile.  Its minimum is $m_A$ and its centered heights are
  $h_A(t)=X_A(t)-m_A$.
- **Floor and centered defect:** $m(w)=\min_t X_t(w)$ and
  $G_A^-(w)$ measures how far the centered profile of $w$ drops below the
  centered AB profile.
- **AB-centered stability cell:** the dangerous regime where
  $m(w)\ge f m_A$ and $G_A^-(w)\le C_{\mathrm{AB}}/n$.
- **Triangular address and low entry:** the least residue $R$ is written in
  bits $\ell_t$; $R<2^B$ means all high address bits vanish, forcing an
  ordinary integer itinerary on the suffix beginning at $B$.
- **Integer shadow:** the quotient orbit $q_t$ determined by the triangular
  address.  On a zero-address suffix it follows the same branch maps as
  $X_t$.
- **Correction parameter:** $E$ is the homogeneous gap in the global shadow
  identity $X_t=q_t+A_tE$.  In the exact lift-zero cycle branch, $E=0$.
- **Pullback threshold:** $\Theta_{\mathrm{all}}$ is the minimum correction
  forced by the AB lower fence; proving it is positive contradicts $E=0$.

---

## Main Theorem Target

**Theorem (target).** For all sufficiently large $(n, u)$ in the positive-denominator
strip, no positive integer cycle of parity length $n$ and odd-step count $u$
exists.

The proof is by contradiction: assume a large surviving integer cycle
candidate and route it through the L1 branch architecture.  On the centered
AB-stability branch, derive a lower bound on the correction parameter $E$ and
show it forces centered AB-envelope damage incompatible with that cell.  The
remaining L1B complement branches must either be excluded directly or folded
into the same L5/L5B damage mechanisms.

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

1. **L1** gives the branch architecture.  The stable branch is the
   AB-centered dangerous cell
   $m(w) \geq f m_A$,  $G_A^-(w) \leq C_{\mathrm{AB}}/n$; the complement
   branches are low floor, centered damage, or low-entry/contact failure.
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
   proves $\Theta_{\mathrm{all}}(f, C_{\mathrm{AB}}/n) > 0$.  The current
   reduced form of this debt is the hard-band one-cone phase-separation
   problem.
6. **L5B** handles the upper-contact branch: if the shadow supplies a suffix
   upper gate, split on endpoint ridge height.
   High endpoint gives fixed centered defect directly via L6.
   Low endpoint has a final-scale local no-shield proof candidate; the
   remaining work appears to be theorem-facing bookkeeping of hypotheses and
   constants.
7. **L6** converts any pullback or shifted-margin witness into centered
   AB-envelope damage $G_A^-(w) \geq \delta_*$.
8. **L7** contradicts $G_A^-(w) \leq C_{\mathrm{AB}}/n$ for large rows.

---

## Lemma 1: Cycle-to-Centered-Cell Branch Reduction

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

### L1B: Cycle Survivor Branch Reduction

**Statement.** Every large surviving integer cycle candidate is routed into
one of the following branches:

- the centered AB stability cell
  $\mathcal{D}_{\mathrm{AB}}(f, C_{\mathrm{AB}})$;
- a low-floor branch $m(w)<f m_A$;
- a centered-damage branch $G_A^-(w)>C_{\mathrm{AB}}/n$;
- a low-entry/contact failure branch, to be excluded by the low-entry damage
  theorem or finite-front handling.

The L2--L7 contradiction chain works on the first branch.  The theorem closes
when the other branches are also discharged.

**Status.** Structured and substantially reduced, but not yet a finished
theorem statement.  AB minimax supplies the needed upper scale and feeds L2B
low-entry.  The focused low-entry damage work reduces the suffix upper-gate
case to L5B and the high-suffix escape case to L5-main.  Thus L1B is no longer
the independent hardest discovery debt; its remaining work is mostly branch
bookkeeping and complement exclusion, with a real dependency on L5-main for
the high-suffix stable branch.  Current notes:
`lemma1b-cycle-to-centered-cell-spike.md` and
`lemma1b-low-entry-damage-spike.md`.

**Proof Route.** Treat L1B as a branch reduction, not as a single opaque
import.  Use AB-centered stability in the coordinates $m(w)/m_A$ and
$G_A^-(w)$ for the stable branch, and prove a zero-address low-entry damage
alternative:

```math
\ell_t=0\quad(B\leq t<N)
\Longrightarrow
m(w)<f m_A\quad\text{or}\quad G_A^-(w)>C/n.
```

Equivalently, a high-floor centered-small survivor must have a high address
bit in the forced suffix.  In the current split:

- suffix upper gate $\Rightarrow$ L5B shifted-margin endpoint algebra gives
  fixed centered damage;
- high-suffix escape $\Rightarrow$ L5-main global pullback positivity / hard
  one-cone phase separation;
- finite-front and low-floor alternatives must be stated separately.

Avoid fixed active-well distance assumptions: the theorem-facing gate is the
numeric centered-defect bound.

**Debts.**
- State the final branch theorem with a fixed root choice, cap $B(n)$, suffix
  stop $N=n-C$, floor constant $f$, and centered constant
  $C_{\mathrm{AB}}$.
- Fix the admissible floor gate $f$ (currently calibrated around $f = 0.15$)
  as a theorem-stated constant, or keep the low-floor branch as an explicit
  alternative.
- Formalize the low-entry damage theorem and identify exactly where it invokes
  L5B versus L5-main.
- Prove complement exclusions, or explicitly keep the proof chain conditional
  on the centered-cell branch until those exclusions are available.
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

**Status.** Current central discovery crux.  The global-pullback work has
reduced the hard case to a narrow hard band with credit width $O(m_A/n)$.
Within that band, closed algebra supplies a global low-credit trough; the
first mismatch after the trough is forced to be a positive child; and the
one-cone lattice gap is the same obstruction as the pulled-back active-cell
interval.  An independent review suggests the local one-cone target may be too
strong in isolation; the leading alternative is to force two active contacts
and eliminate the singleton suffix residue.  The current snapshot is
`lemma5-crux-ledger.md`; the longer recovery note is
`lemma5-global-pullback-positivity.md`; the two-contact program is
`lemma5-two-contact-phase-program.md`.

**Debts.**
- **Main debt.** Prove $\Theta_{\mathrm{all}}(f, C_{\mathrm{AB}}/n) > 0$ in the
  supplied lift-zero low-entry branch.
- In the hard band, prove a one-cone gap or transported suffix numerator
  separation, or replace this local target by a multi-contact phase
  incompatibility.  With $t$ the first positive-child mismatch,

  ```math
  \Delta_t
  =
  \min\{\rho^A_t-Dy>0:\ y\equiv R_t\pmod {2\cdot3^o}\}
  >
  D\mathcal B
  ```

  or equivalently prove that the transported numerator

  ```math
  0<
  \Gamma_t
  =
  3^o\rho^A_t-D(2^\ell r_2(s)-c_v)
  \le
  D3^o\mathcal B
  ```

  cannot occur under the full legal low-entry singleton hypotheses.
- If the one-cone statement is too strong, prove contact generation:

  ```text
  one low-credit trough + first positive child
  => second active contact, centered damage, or scale escape.
  ```

  Then prove the two-contact eliminated numerator $\Xi_{i,j}$ cannot be as
  small as hard-band compatibility requires.
- Check the L3 singleton cap margin explicitly:

  ```math
  \log_2 m_A < B < n/3
  ```

  or improve the crude $q_B<2^{2B}$ growth bound with a row-aware multiplier
  estimate.
- Keep the AB-conditioned zero-tail damage route active as a possible bypass:
  prove row-scaled centered damage or scale escape before selecting the
  first positive-child cone.  If the proof immediately selects that cone, it
  reduces back to the $\Delta_t/\Gamma_t$ alignment problem.
- Explain why any suffix-safe or high-suffix escape still has a whole-cycle
  pullback witness, possibly outside the forced zero-address suffix.
- Separate finite-front behavior from the asymptotic argument.
- Treat trajectory and hard-band enumeration data as diagnostics only; they do
  not replace the asymptotic phase-separation proof.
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
| L1B: Cycle-to-cell branch reduction | Structured / reduced | Formalize low-entry damage and low-floor complement branches; high-suffix stable branch depends on L5-main |
| L2A: Zero-tail equivalence | Done (exact) | Notation / indexing cleanup |
| L2B: Low-entry supply | Asymptotically closed | Fix cap regime $B(n)$; compute $n_0$ from Baker constant |
| L3: Suffix fixes $q_B$ | Done (exact) | Formalize one-bit lifting; state growth condition $L > 2B$ |
| L4A: Affine suffix identity | Done (exact) | Promote to proof text with consistent indexing |
| L4B: Global shadow + cycle-lift | Done (exact) | Promote whole-cycle version alongside suffix version |
| L5 (exact part): Pullback fence | Done (exact) | None for the fence itself |
| L5 (main debt): $\Theta_{\mathrm{all}} > 0$ | **Open (current central crux)** | Prove one-cone separation, or force two contacts and prove eliminated-phase incompatibility; keep AB-conditioned zero-tail bypass as auxiliary |
| L5B: Step 4 endpoint split | Final-scale proof candidate | Formalize local no-shield lemma, constants, suffix class, and finite-front handling |
| L6: Witness-damage | Done (exact) | Notation cleanup |
| L7: Contradiction | Formal once L5/L5B close | Fix $n_0$ from $\delta_*$ and $C_{\mathrm{AB}}$ |

---

## What the Proof Still Needs

The current state is asymmetric.  L1B is no longer best read as a single
unknown import; it is a branch-reduction scaffold with a clear low-entry
damage target.  L5B looks like a subsidiary formalization problem at the final
fixed-defect scale.  The active discovery-level debt is L5-main.

**Debt A: L1B branch formalization.**  Write the branch theorem cleanly:
large survivors either enter $\mathcal{D}_{\mathrm{AB}}(f,C_{\mathrm{AB}})$,
fall below the floor gate, sustain row-scaled centered damage, or fail the
low-entry/contact requirements.  The suffix upper-gate branch is expected to
route through L5B.  The high-suffix centered branch routes through L5-main.

**Debt B: Global pullback / hard-band phase separation (L5-main).**  Prove

```math
\Theta_{\mathrm{all}}(f, C_{\mathrm{AB}}/n) > 0
```

in the lift-zero low-entry branch supplied by L2.  This is the
theorem-level core of Step 3/Step 5: the AB lower fence forces the
homogeneous correction $E$ above zero, but the exact cycle branch forces
$E = 0$, giving a contradiction — provided the threshold is shown to be
genuinely positive.  The current reduced form is the one-cone / transported
suffix alignment problem in `lemma5-crux-ledger.md`, with
`lemma5-two-contact-phase-program.md` tracking the main multi-contact
alternative.

**Subsidiary debt (L5B):** The low-endpoint residual no-gap lemma in the
upper-contact Step 4 branch.  The current local endpoint-neighbor proof
candidate is sharp enough for final-scale $c_0$; it needs polishing and
constant bookkeeping, not a fresh broad search unless a formal check breaks.

---

## Related Files

- `integer-admissibility-exact-lemmas.md` — the stable exact algebra (E1–E7)
  that has been folded into this outline; retained as a clean algebra reference.
- `lemma1b-cycle-to-centered-cell-spike.md` — active L1B branch-reduction note:
  AB/Green foundations, reviewer consensus, and L1B-direct probe queue.
- `lemma1b-low-entry-damage-spike.md` — focused L1B complement spike for the
  contrapositive zero-address suffix damage theorem.
- `lemma5-global-pullback-positivity.md` — focused recovery note for the
  L5-main global pullback positivity debt.
- `lemma5-crux-ledger.md` — standalone snapshot of the current L5 hard-band
  one-cone / phase-alignment crux and side-route attempts.
- `lemma5-interval-residue-proof-attempt.md` — proof-facing algebraic
  reduction of L5-main to centered active-cell interval avoidance by the
  legal dyadic low-prefix / suffix progression, with current one-cone,
  two-contact, and Farkas-certificate proof attempts.
- `lemma5-two-contact-phase-program.md` — formatted extraction from an
  independent review; proposes contact generation plus two-contact elimination
  of the singleton suffix phase as the leading alternative to a local
  one-cone proof.
- `hard-band-trajectory-scale-experiments.md` — diagnostic scale experiments
  for hard-band sizes and large integer trajectories; not a proof dependency.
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
