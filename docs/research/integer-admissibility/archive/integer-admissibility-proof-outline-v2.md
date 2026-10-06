# Integer Admissibility Proof Outline v2

Date: 2026-06-18
Status audit: 2026-06-20

**Purpose.** A theorem-facing proof outline for the integer cycle admissibility
bound.  This replaces the working ledger in
`integer-admissibility-proof-outline.md`, which accumulated exploration
artifacts alongside the core logic.  The exact lemmas formerly in
`integer-admissibility-exact-lemmas.md` are folded in here.  Each lemma has a
clean statement, a status, a proof route, and an explicit list of remaining
debts.

**Current map.** This is a working proof outline, not a near-final proof.  The
current proof state is plausible and increasingly well-instrumented, but still
conditional on several large theorem debts.  The data support is exact on the
tested panels and meaningful for guiding the algebra, but it is narrow relative
to the intended asymptotic theorem.  In particular, the recent D1/Cap endpoint
audits clear the observed row `(1024,646)` frontier blocker; they do not prove
the general D1 endpoint theorem.

The latest L1B work has replaced the old monolithic "cycle-to-cell import" by
a branch-reduction scaffold: AB minimax supplies the upper scale and low-entry
mechanism, the suffix upper-gate branch is routed toward L5B, and the
high-suffix stable branch reduces back to L5-main.  These routes are not
closed.  L5B has a promising local no-shield proof candidate, but it may still
fail when lifted to the full theorem hypotheses.  The active discovery crux
remains L5-main: the hard-band one-cone / phase-alignment problem for the
exact low-entry singleton shadow, unless D1/D2/L5B routing ultimately bypasses
more of that branch than is currently justified.

**Handoff calibration, 2026-06-20.**

- **Proved / exact algebra:** L1A definition, L2A zero-tail equivalence, L3
  suffix residue uniqueness, L4 shadow identities, L5 pullback fence, and L6
  witness-damage implication.
- **Strong but empirical / selected-record support:** D1 endpoint audits on
  row `(89,56)` and the row `(1024,646)`, `B=24`, `C=8` frontier; current
  Cap-3 selector panels; L5B no-shield stress panels.  These are exact
  computations on selected records, not theorem proofs.
- **Plausible proof candidates:** D1 floor endpoint lemma, L5B adjacent
  no-shield lemma, and the D2 selector certificate framework.
- **Open major debts:** L1B complement theorem, D1 general endpoint-family
  proof, D2 Cap-3 selector bridge, D3/L5B theorem lift and dependency audit,
  D4/L5-main positivity / assembly, and D5 finite-front constants.
- **Recommended restart sequence:** audit D3/L5B dependencies first; then prove
  D1 endpoint-family residuals; then attack D2 selector routing; only then
  assemble L5-main/L7.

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
   Low endpoint has a final-scale local no-shield proof candidate.  This is
   promising but not closed: the theorem lift still has to verify the exact
   suffix class, endpoint dependency, singleton/front exclusions, and whether
   the argument needs only an integer endpoint or true rational cap dominance.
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
The theorem-facing candidate is now `lemma5b-final-scale-proof.md`; the
blackboard source remains `step4-lemma5b-endpoint-separation-spike.md`.  The
local endpoint-neighbor argument should close the residual once the
transition-indexing/no-shield invariant is made explicit.  In endpoint slack
notation this missing invariant is $r_{i_*}<K\Rightarrow S_M>K$.  The
stronger budget $r_{i_*}+S_M\ge1-M$ remains a useful diagnostic and possible
strengthened branch under extra endpoint-position hypotheses, but it is not
the universal local theorem.  Strong $\eta\approx1$ shifted-margin probes
remain useful diagnostics, but the final large-row theorem only needs a fixed
small $c_0$.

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
- Formalize the endpoint no-shield invariant
  $r_{i_*}<K\Rightarrow S_M>K$ from forced zero-address recurrence structure
  and exact endpoint indexing.  Keep the stronger budget
  $r_{i_*}+S_M\ge1-M$ as a diagnostic or optional strengthened route, not as
  the required local theorem.
- Fix final constants satisfying $0<M<1$ and $M-f+c_0<(1-M)/2$; for the
  working values $f=0.15$, $M=0.25$, the local range is $c_0<0.275$.
- Decide whether fake continuum cells need separate treatment.  Current
  probes show the high-$\eta$ bad intervals are high-endpoint discharges and
  contain no observed admissible amplitudes.
- Keep weighted-debt and strong-$\eta$ diagnostics as stress tools rather than
  theorem-critical dependencies unless the local proof candidate fails.
- Handle finite-row/front exceptions.

**Cap-3 bridge.**  The Cap-3 harmful-middle obstruction has been reduced to a
contact-residue interval hit:

```math
(R_p+d_p\mathbb Z)\cap[C_p,F_p]\ne\emptyset.
```

The intended selector is now:

```text
Q_b in H_p
  -> L5B upper gate, centered damage, or finite listed exception.
```

Thus L5B is no longer only Step 4 bookkeeping; it is also one of the explicit
routing mechanisms needed to close the remaining Cap-3 selector debt.  The
open bridge is to prove that a theorem-scope harmful-middle hit supplies the
upper-contact suffix class above, unless it is already a centered-damage or
finite-exception case.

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

**D5 closure protocol.**  Once L5-main and L5B provide fixed contradiction
margins, set

```math
\delta_*=\min(\delta_{\mathrm{L5}},\delta_{\mathrm{L5B}}),
```

where $\delta_{\mathrm{L5B}}$ is the final L5B constant $c_0$ and
$\delta_{\mathrm{L5}}$ is the fixed centered damage margin produced by
$\Theta_{\mathrm{all}}>0$ or by the Cap-3 route.  The row threshold for the
AB-stability contradiction is then

```math
n_{\mathrm{AB}}
=\left\lfloor\frac{C_{\mathrm{AB}}}{\delta_*}\right\rfloor+1.
```

The theorem-level lower cutoff should be recorded as

```math
n_0=\max\{n_{\mathrm{AB}}, n_{\mathrm{L2}}, n_{\mathrm{cap}}, n_{\mathrm{finite}}\},
```

where $n_{\mathrm{L2}}$ is the low-entry/Baker supply threshold,
$n_{\mathrm{cap}}$ is the threshold needed for the selected cap regime
$B(n)$ and long-suffix hypotheses, and $n_{\mathrm{finite}}$ is supplied by
finite verification or by existing finite cycle-length bounds.  If the working
values $C_{\mathrm{AB}}=10$ and $c_0=1/100$ survive final calibration, then the
L5B-only stability threshold is $n_{\mathrm{AB}}=1001$ before taking the other
maxima.

Finite/front buckets to list explicitly before closing L7:

- rows below $n_0$;
- rows outside the positive-denominator strip used by L2/L5;
- low-entry supply exceptions before $n_{\mathrm{L2}}$;
- cap-regime failures where $L>2B$, bounded representatives, or singleton
  collapse are not available;
- L5B singleton suffixes $N-B=1$ and finite/front rows with
  $C_{\mathrm{AB}}/n\ge c_0$;
- Cap-3 finite bad buckets not discharged by centered damage or the L5B gate.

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
| L5B: Step 4 endpoint split | Open proof candidate | Audit endpoint dependency; formalize local no-shield lemma, constants, suffix class, singleton/front handling, and failure fallback |
| L6: Witness-damage | Done (exact) | Notation cleanup |
| L7: Contradiction | Formal once L5/L5B close | Fix $n_0$ from $\delta_*$ and $C_{\mathrm{AB}}$ |

---

## Active Checkoff Debt List

Current short list for the next proof rounds:

- [ ] **D1: L5-Cap-1 / L5-Cap-2 contracts.**  Prove legal fiber
  normalization and cap-floor feasibility as theorem-safe lemmas, including
  bounded representatives, singleton collapse, active endpoint hypotheses,
  all constraint-family residual inequalities, and tie handling.
- [ ] **D2: Cap-3 selector bridge.**  Prove that every theorem-scope
  $Q_b\in H_p$ hit routes to an L5B upper gate, fixed centered damage, or a
  finite listed exception.
- [ ] **D3: L5B no-shield theorem lift.**  First audit whether L5B needs only
  the integer endpoint, the adjacent cap blocker, or true rational cap
  minimizer status.  Then promote the local adjacency proof to theorem prose
  with exact suffix indexing, constants, singleton/front handling, and strict
  high/low endpoint split.
- [ ] **D4: L1B / L5-main bridge.**  Write the branch theorem around
  $\Theta_{\mathrm{all}}(f,C_{\mathrm{AB}}/n)>0$, with one-cone separation
  and two-contact elimination as the two active routes.
- [ ] **D5: L7 constants and finite-front closure.**  Once L5/L5B provide a
  fixed defect $\delta_*$, compute the row threshold from
  $C_{\mathrm{AB}}/n<\delta_*$ and list the finite/front buckets that need
  separate coverage.

Round note, 2026-06-20: D1--D5 now have proof-contract checklists in their
active notes, but they are all still open theorem debts.  They should not be
read as mostly closed cleanup items until the corresponding theorem statements
are proved or finite buckets are fully discharged.

Certificate-ledger note, 2026-06-20: the row `(1024,646)`, `B=24`, `C=8`
prefix stress now writes `96` selector certificate rows, all blocked by the
same cap/order endpoint tie.  The first proof cleanup target inside D1 is
therefore the integer-floor tie lemma for harmless cap/order ties, or a
Cap-3 restatement using the true tied endpoint.

D1 floor-tie update, 2026-06-20: the paired row `(1024,646)`, `B=24`, `C=8`
rerun shows all `96` tied frontier rows have `cap_endpoint_floor_delta=0`.
Under conservative policy they remain `blocked_endpoint_tie`; under
`--accept-floor-certified-ties` they become theorem-scope rows with
`selector_certificate_status=no_selector_hit` and `selector_hit=0`.  Thus the
local obstruction is not a detected lower order endpoint; it is the proof debt
of promoting selected floor-tie certificates to the D1 all-endpoints
integer-floor dominance lemma.

External D1 review, 2026-06-20: `tnh-gen` / `gpt-5.5` returned
`working_data/tnh_gen_d1_floor_tie_review_gpt55_20260620.md` with trace
`667b4497ae1f488e95086d641feec578`.  It confirms the correct D1 lemma is
integer-valued:

```math
\left[
\widehat U_p\in\mathcal U_p,\quad
m_p=\lfloor\widehat U_p\rfloor,\quad
\forall V\in\mathcal U_p,\ V\ge m_p
\right]
\Longrightarrow
\lfloor U_p^*\rfloor=m_p.
```

Equivalently, for each competing endpoint $V=N/Q$, the exact residual target
is $N-m_pQ\ge0$.  Raw rational cap dominance is stronger than needed unless a
later D3/L5B step uses cap as the true rational minimizer.

D3 adjacent-certificate update, 2026-06-20: `lemma5b-final-scale-proof.md`
now contains the named local no-shield adjacency lemma.  In the final-scale
constant regime $f=0.15$, $M=0.25$, $c_0=0.01$, $K=0.11$, the two L5B smoke
panels have zero adjacent-certificate failures and zero singleton suffixes
under the low-endpoint filter.  The probe
`tools/probe_step4_low_residual_shield.py` now records whether each low
endpoint is certified by `successor_one_one` ($w_i=a_i=1$) or
`predecessor_zero_zero` ($w_{i-1}=a_{i-1}=0$), with focused tests in
`tests/test_probe_step4_low_residual_shield.py`.

This narrows D3: the local recurrence algebra is theorem-ready, but the D3
theorem lift remains open until the upper-contact suffix class is shown to
have $N-B\ge2$, exact internal transition indexing on the selected adjacent
step, and no singleton/front leakage.  The optional stronger budget
$r_i+S_M\ge1-M$ remains diagnostic only.

Endpoint-list audit update, 2026-06-20: the accepted floor-tie row `(1024,646)`,
`B=24`, `C=8` panel now writes
`working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.endpoints.csv`.
Across `5480` upper endpoints on the `96` frontier records, every endpoint is
floor-safe, $\alpha_p\le m_p$ holds, no endpoint lies rationally below the cap,
and the true rational minima are exactly `cap:p151` and `order:p151:t663`.
The selected-record blocker is therefore an exact rational tie; the remaining
D1 debt is theorem-wide endpoint enumeration and residual proof, not this
local row1024 frontier.

D1 validator update, 2026-06-20: `tools/validate_l5_selector_certificates.py`
now validates D1 at both ledger levels.  For certificate rows it requires the
row aggregate fields `alpha_le_cap_floor=1`, `endpoint_floor_safe_all=1`, and
`endpoint_min_floor_residual>=0` when they are present.  With
`--endpoint-audit-csv`, it also validates every emitted endpoint row by
recomputing the exact residual $N_{p,j}-m_pQ_{p,j}$ from the endpoint numerator,
endpoint denominator, and cap floor.  The combined check

```bash
uv run python tools/validate_l5_selector_certificates.py \
  working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.certificates.csv \
  --accept-floor-certified-ties \
  --endpoint-audit-csv \
  working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.endpoints.csv
```

passes on `96` theorem-scope certificate rows and `5480` endpoint residual
rows.  This is still selected-record certification, but it is now the right
executable shape for the D1 theorem: enumerate $\mathcal U_p$ and prove every
residual is nonnegative.

D1 floor-feasibility reduction, 2026-06-20: `lemma5-cap-residue-sublemmas.md`
now restates Cap-2 in the cleaner form needed for proof.  Let
$q_i(x)=a_ix+b_i$ and $m_p=\lfloor\widehat U_p\rfloor$ for the cap endpoint at
the proposed active minimizer $p$.  Since the cap inequality gives
$m_p\le\widehat U_p<m_p+1$, D1 is equivalent to proving that $m_p$ satisfies
all other active-cell inequalities:

```math
q_p(m_p)\ge fm_A,
```

```math
q_i(m_p)-q_p(m_p)\ge0,
```

and

```math
q_i(m_p)-q_p(m_p)
\ge (A_i-m_A)-\varepsilon m_A.
```

This gives $\alpha_p\le m_p$ and $\lfloor U_p^*\rfloor=m_p$ directly.  The
endpoint residuals $N-m_pQ\ge0$ are exactly these constraint evaluations for
negative-slope upper endpoints after clearing the positive denominator.  The
next D1 proof step is therefore to prove cap-floor feasibility from the
unrouted theorem hypotheses, or route any violating constraint family before
Cap-3.

External D1 endpoint-family review, 2026-06-20:
`working_data/tnh_gen_d1_endpoint_family_residual_review_gpt55_20260620.md`
with trace `a9aa1c567e5d4aad8eefae7ab29114cf` confirms this reduction but
adds the missing hard spot.  Equal-slope order/center constraints are
feasibility checks, not endpoints, and lower constraints must also hold at
$m_p$ to prove $\alpha_p\le m_p$.  For $a_i<a_p$, the clean order residual is

```math
R^{\mathrm{ord}}_{p,i}
=3^{o_i}c_p-3^{o_p}c_i-m_p
\left(2^{\ell_p}3^{o_i}-2^{\ell_i}3^{o_p}\right)\ge0.
```

The center residual is stricter:

```math
R^{\mathrm{cen}}_{p,i}
=D R^{\mathrm{ord}}_{p,i}
-3^{o_p+o_i}\left(\rho_i-\rho_{\min}-\varepsilon\rho_{\min}\right)\ge0.
```

AB-minimality alone does not prove this when
$A_i>(1+\varepsilon)m_A$.  In cap-slack notation it asks for the transported
error bound

```math
q_i(m_p)-A_i
\ge
-\varepsilon m_A-{s_p\over D3^{o_p}}.
```

So D1 is not merely endpoint bookkeeping: the remaining proof core is this
center-family cap-floor error invariant, plus lower/equal-slope feasibility.

D1 three-prong review/probe update, 2026-06-20: two independent agents and the
`tnh-gen` algebra review agree on the same core.  D1 should be treated as an
integer transported-endpoint domination theorem.  A compact candidate invariant
is the clipped cap-floor margin

```math
B_{p,i}
=q_i(m_p)-A_i+\tau_p+\min(A_i-m_A,\varepsilon m_A),
\qquad
\tau_p=m_A-q_p(m_p).
```

If $B_{p,i}\ge0$ for all active constraints and $q_p(m_p)\ge fm_A$, then
$m_p$ is feasible and D1 holds.  If a center constraint fails, it gives a
fixed centered undercut candidate; the remaining delicate obstruction is a
low-AB order failure that likely routes through a two-contact/L5B or finite
exception branch.

The probe now writes `--constraint-audits-csv` ledgers evaluating every active
inequality at $m_p$.  The accepted row1024 prefix panel
`working_data/l5_cap3_d1_constraint_audit_accept_row1024_20260620.constraints.csv`
contains `196800` exact constraint margins across `96` theorem-scope frontier
rows: `0` negative margins, `96` zero equal-slope order self-margins, and `0`
order-pass/center-fail pairs.  This is selected-record evidence, but it is now
the exact falsifier screen D1 needs.

D2 selector-contract update, 2026-06-20:
`tools/validate_l5_selector_certificates.py` now enforces the theorem-facing
route contract when selector route fields are present.  In theorem scope,
`selector_hit=1` must have `selector_exact_route_certified=1`, an allowed
route in

```text
finite_exception, fixed_centered_damage, l5b_upper_gate
```

and no missing-certificate reason.  It rejects `unclassified_hit`,
`missing_exception_id`, `missing_centered_margin`, and
`missing_l5b_certificate` as proof failures.  It also rejects exact selector
routes on non-hit rows.  The current row1024 accepted-floor-tie audit remains
a clean no-hit panel: `96` theorem-scope rows, all `selector_hit=0`.

D2 finite-route update, 2026-06-20:
`probe_l5_adversarial_cap_residue.py` now certifies the finite bad-bucket
route when the exact bad-branch arithmetic proves that the transported contact
height lands inside the finite bad `t` progression:

```text
contact_height_divisible=1,
contact_bad_rank is present,
contact_bad_rank_above_count=0.
```

Such a row is emitted with `selector_strict_route=finite_exception`,
`selector_certificate_status=certified_finite_exception`,
`selector_exact_route_certified=1`, and a deterministic
`finite_exception_id=bad_t_rank_<rank>_of_<count>`.  The validator checks the
finite id and rank/count fields.  This supplies the first positive certified
D2 route.

D2 centered-damage update, 2026-06-20:
`probe_l5_adversarial_cap_residue.py` now certifies the centered-damage route
when the exact centered defect exceeds the AB-stability threshold.  The route
is emitted only with a positive rational margin

```math
G_A^-(w)-{C_{\mathrm{AB}}\over n}>0,
```

recorded as `centered_damage_margin_num` and
`centered_damage_margin_den` in the selector certificate ledger.  The validator
checks that both numerator and denominator are positive for
`selector_strict_route=fixed_centered_damage`.  Hard-band failures without a
positive centered-damage margin remain uncertified.

D2 L5B-route update, 2026-06-20:
`probe_l5_adversarial_cap_residue.py` now also has an exact L5B upper-gate
certificate producer.  For a theorem-scope `l5b_upper_gate` candidate it emits
the forced suffix window $J$, selected endpoint $i_*$, endpoint ridge $r_i$,
shielded maximum $S_M$, and exact margins

```math
\gamma=r_i-K,\qquad \sigma=S_M-K.
```

The route is marked certified only if the L5B pullback endpoint agrees with the
selected cap endpoint and either the high branch has $\gamma\ge0$ or the low
branch has the adjacent local no-shield certificate and $\sigma>0$.  The
validator checks these fields on `l5b_upper_gate` ledgers.  A row1024 smoke
ledger,
`working_data/l5_cap3_d2_l5b_route_smoke_row1024_20260620.certificates.csv`,
validated cleanly with `15` theorem-scope no-hit rows; this confirms the
producer/validator path but does not supply a live L5B-hit witness.  D2 remains
open as the theorem-level trichotomy for all theorem-scope $Q_b\in H_p$ hits.

Formal proof sequence skeleton:

1. Establish L1A/L1B branch import into the centered AB-stability cell, while
   explicitly routing low-floor and large-defect complements.
2. Apply L2--L4 to pass from low entry to the pinned singleton shadow and the
   global identity $X_t=q_t+A_tE$ with exact-cycle value $E=0$.
3. Prove D1 cap normalization and endpoint dominance contracts: bounded
   representatives, singleton/no-wrap handling, q/t consistency, and the
   endpoint-tie policy exposed by the certificate ledger.
4. Prove D3/L5B as a local adjacent-witness theorem for upper-contact
   suffixes, with exact suffix indexing and a fixed no-shield slack.
5. Prove D2, the Cap-3 selector trichotomy: theorem-scope $Q_b\in H_p$ hits
   route to finite exceptions, fixed centered damage, or the L5B upper gate,
   each with an exact certificate.
6. Assemble D4/L5-main: one-cone separation or two-contact elimination,
   together with D1/D2/L5B, gives $\Theta_{\mathrm{all}}>0$ on the stable
   lift-zero branch.
7. Close D5/L7 by choosing $\delta_*$, computing $n_0$, and covering finite/front
   buckets.

Proof cleanup review, 2026-06-20:

- Write D1 first.  The certificate ledger shows endpoint ties are the current
  formal blocker before Cap-3 selector hits can be called theorem-scope in the
  historical prefix panel.
- Keep D2 conditional on D1.  A positive $H_p$ count is not a failure; only a
  theorem-scope `selector_hit` with no finite/centered/L5B route is a selector
  counterexample.
- Write L5B as a local lemma after D1 vocabulary is fixed and before the final
  D2 selector trichotomy, because D2 needs exact suffix windows, endpoint
  slack, and finite/front labels as route certificates.
- Keep L1B/L5-main separate from Cap-3/L5B routing.  L5-main closes the stable
  centered branch; L5B closes upper-contact suffix routes; neither should be
  used silently to prove the complement import.
- Leave L7 until the end.  Its proof is mechanical once fixed defect constants
  and finite/front buckets are explicit.

External proof cleanup review, 2026-06-20:

- `tnh-gen` / `gpt-5.5` returned
  `working_data/tnh_gen_v2_proof_cleanup_review_gpt55_20260620.md`
  with trace `1f2295f36206441081eed3c119d6432a`.
- The review agreed that the active hard core is the exact selector
  trichotomy

  ```math
  \mathrm{LegalCap}(R,p,b)\wedge Q_b\in H_p
  \Longrightarrow
  \mathrm{Finite}\vee \mathrm{Damage}\vee \mathrm{L5BGate}.
  ```

- It also flagged the formal-order risk above: L5-main should be written as an
  assembly after D1/D2/L5B, or those statements must be explicit sublemmas
  inside L5-main.  The skeleton has been reordered accordingly.

---

## What the Proof Still Needs

The current state is asymmetric, and it should be read conservatively.  L1B is
no longer best read as a single unknown import; it is a branch-reduction
scaffold with a clear low-entry damage target.  D1 and L5B are now sharply
formulated, with exact selected-record support, but neither is a theorem.  D2
and L5-main remain substantial open problems.  The overall proof is therefore
plausible and data-supported on small/selected but meaningful panels, not
closed.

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

**Debt C: D1 endpoint theorem.**  Promote the selected-record endpoint audit
to a theorem over all theorem-scope active cells.  The exact target is: with
$m_p=\lfloor\widehat U_p\rfloor$ and every competing upper endpoint
$V_{p,j}=N_{p,j}/Q_{p,j}$,

```math
N_{p,j}-m_pQ_{p,j}\ge0,
\qquad
\alpha_p\le m_p.
```

The row `(1024,646)`, `B=24`, `C=8` endpoint-list audit found zero failures
on `5480` selected endpoints, but the theorem must enumerate $\mathcal U_p$
and prove the residual inequalities generally.

**Debt D: D3/L5B theorem lift.**  The low-endpoint residual no-gap lemma in
the upper-contact Step 4 branch has a plausible adjacent-witness proof
candidate.  It is not merely polishing.  The next required audit is whether
L5B uses only the integer endpoint $\beta_p=\lfloor\widehat U_p\rfloor$, the
adjacent cap blocker $\beta_p+1>\widehat U_p$, or true rational cap minimizer
status $U_p^*=\widehat U_p$.  If it needs the last, L5B or D1 must be
strengthened.

**Debt E: D2 selector bridge.**  Turn the Cap-3 certificate framework into a
theorem: every theorem-scope $Q_b\in H_p$ hit must route to a finite listed
exception, fixed centered damage, or a certified L5B upper gate.  Current
panels have no selector hits in the tested frontier, but absence of hits is
not a proof.

**Debt F: Finite/front and constants.**  Once fixed defect margins exist,
compute the large-row threshold and list finite/front buckets.  This is
mechanical only after the preceding debts provide theorem-level constants.

**Handoff warning.**  Do not describe L5, Cap-1/2/3, D1, D2, or L5B as closed.
The correct status is: exact algebraic scaffold plus promising local proof
candidates plus exact selected-record evidence.  The next thread should start
from the D3 dependency audit and D1 endpoint-family proof, not from final proof
assembly.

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
