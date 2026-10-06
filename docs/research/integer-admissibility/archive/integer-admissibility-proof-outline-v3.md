# Integer Admissibility Proof Outline v3

Date: 2026-06-21
Supersedes: `integer-admissibility-proof-outline-v2.md` (2026-06-18, audited 2026-06-20)

**Purpose.** A standalone theorem-facing proof outline for the positive integer
cycle exclusion argument, written for external review.  The document is
self-contained: it defines all objects, states the AB minimax context, gives
a proof sketch for every closed lemma, and lists the current attempted paths
for every open debt.

**Status key.**  **Done/Exact** — fully proved algebraically.
**Asymptotically closed** — proved for all sufficiently large rows.
**Proof candidate** — concrete argument that passes all current scrutiny;
bookkeeping gaps remain.  **Open** — genuine theorem debt requiring new
mathematics.

---

## Current State Summary

**Proved (exact).** L1A (cell definition), L2A (zero-tail equivalence), L3
(suffix fixes quotient), L4A/L4B (shadow identities and cycle-lift corollary),
L5A (pullback fence), L6 (witness-damage).  L2B (low-entry supply) is
asymptotically closed.

**Strong evidence but not yet theorem.** D1 (cap endpoint dominance), D3/L5B
(local no-shield adjacency lemma), and the D2 selector trichotomy framework
all have exact selected-record certifications and multiple independent reviews
confirming the algebraic core.

**Open major debts.** L5-main (global pullback positivity — the central crux),
D1 (general endpoint-family proof), D2 (Cap-3 selector bridge / empty-$H_p$
selector), D3 (Theorem D3 sublemma lift), L1B (complement exclusion),
D5/L7 (finite-front constants).

**Recommended proof sequence.** Write D1; prove D3/L5B with D1 vocabulary in
place; prove D2 using D1 and D3; assemble D4/L5-main; close D5/L7 last.
(Confirmed by external GPT-5.5 review, trace `1f2295f36206441081eed3c119d6432a`.)

**New developments (2026-06-21 — 2026-06-24).**

- **D3 formal skeleton.** `d3-bridge-harmful-middle.md` replaces the earlier
  "by construction" D3 claims with Theorem D3 and six named sublemmas
  (D3.1–D3.6) covering singleton propagation, lower-band survival, endpoint
  margin proof obligations, first-contact selection with tie policy, adjacent
  transition classification, and length-one suffix discharge.

- **Empty-$H_p$ Pivot.** The primary D2 theorem-scope selector is now
  asymptotic empty harmful-middle ($H_p = \varnothing$) via a reduced-gap
  criterion $\tau_p \geq W_p$, rather than the conditional L5B bridge.  All
  existing panels ($96{+}$ records each at rows $89$, $1024$, $4096$) pass the
  criterion.  The D3/L5B bridge is retained as the fallback for finite/front,
  low-$o_p$, tie, and outside-theorem-scope cases.

- **L5B proof in theorem-facing form.** `lemma5b-final-scale-proof.md`
  promotes the local no-shield adjacency argument to a named lemma with explicit
  adjacent-witness classification (`successor_one_one`,
  `predecessor_zero_zero`, `singleton_suffix`).  Confirmed by two independent
  GPT-5.5 algebra reviews and two probe panels (rows $(233,147)$ and
  $(317,200)$): zero no-shield failures.

- **AB symbolic-rigidity exploratory route.** `l5_main_ab_rigidity_agent_memo.md`
  (2026-06-21) records a possible H2/ladder simplification for L5-main.  Its
  exact local mismatch lemma is useful: under lower-fence survival, every
  downward mismatch $(a_t, w_t) = (1,0)$ forces
  $C_t \geq 2(f - \varepsilon)m_A + 2h_A(t) + 1$.  The broader rigidity route
  is currently paused: it does not yet supply the needed centered-envelope or
  cap-residue exclusion, and the active proof direction remains the
  cap-residue/D2 empty-$H_p$ path plus the L1B high-suffix-empty branch.

- **$G_A^-$ gap-ordering finding.** `rho-cascade/ga-minus-gap-ordering.md`
  (2026-06-22) confirms for all rows with $n \leq 30$ and $b \geq 2$: every
  gap necklace strictly below the $x_{\min}$ maximum admits at least one
  $G_A^-$ move that strictly raises $x_{\min}$; the rotations of $g^\uparrow$
  are the unique sink.  Tool: `tools/probe_ga_minus_ordering.py`.

- **Row1024 D3 margin audit (2026-06-22).** `tools/probe_l5_adversarial_cap_residue.py`
  now exports D3/L5B endpoint margin fields.  The accepted-floor-tie row1024
  run produced zero harmful-middle hits ($H^+ = 0$, $Q_b \in H = 0$), so the
  new margin fields are structurally present but empty on this sample.

- **L5-main narrowing / likely hard core (2026-06-24).** Subsequent
  hidden-pressure, collapse-window, and hidden-absorber audits indicate that
  the remaining obstruction is not an observed local repayment failure in the
  current frontiers.  The clean formulation is now a singleton AB-floor
  separation problem: after all known exits fire, prove that the transported
  singleton low-entry supply cannot sit inside the active AB window of width
  $O(m_A/n)$.  This is narrower than the old cap-residue framing, but it appears
  to be the Collatz-hard core: a mixed Archimedean / $2$-adic / Sturmian
  interval-avoidance problem tied to rational approximation of $\log_2 3$.

- **New tools.** `tools/probe_l1b_hse_interval.py` (L1B high-suffix escape
  interval certificate), `tools/probe_local_ladder_small_words.py` (small-word
  local ladder enumeration), `tools/probe_ga_minus_ordering.py` ($G_A^-$
  ordering audit), `tools/analyze_l5_hidden_pressure_ledger.py`,
  `tools/analyze_l5_branch_buckets.py`, and
  `tools/analyze_l5_hidden_absorber_classifier.py` (L5-main pressure,
  collapse-window, and hidden-absorber diagnostics).

---

## Working Definitions

### The Accelerated Collatz Recurrence

The **accelerated Collatz branches** are

```math
C_0(x) = \frac{x}{2}, \qquad C_1(x) = \frac{3x+1}{2},
```

and their homogeneous scale factors are $a_0 = 1/2$ and $a_1 = 3/2$.

A **parity word** $w = w_0 w_1 \cdots w_{n-1} \in \{0,1\}^n$ encodes an
$n$-step itinerary.  With $u = \sum_t w_t$ odd steps and
$v = n - u$ even steps, the composed **affine return map** is

```math
T_w(x) = \frac{3^u}{2^n}\,x + \frac{\rho(w)}{2^n},
\qquad
\rho(w) = \sum_{t=0}^{n-1} 3^{u - u_t - w_t}\, 2^t\, w_t,
\quad u_t = \sum_{j<t} w_j.
```

The **cyclic fixed-coordinate profile** $(X_t(w))_{t=0}^{n-1}$ is the unique
solution to $X_{t+1} = C_{w_t}(X_t)$ that closes cyclically.  Its rooted value
is

```math
X_0(w) = \frac{\rho(w)}{D}, \qquad D = 2^n - 3^u.
```

A **positive integer cycle** requires $D > 0$ which enforces $X_t(w) \in \mathbb{Z}_{>0}$
for all $t$.  Rows $(n, u)$ with $D > 0$ form the **positive-denominator strip**
($v \leq u < 2v$).  Write $m(w) = \min_t X_t(w)$ for the **floor** of $w$.

Set $\lambda = 3^u/2^n$ and $\delta = D/2^n = 1 - \lambda$.

**Coordinate motivation.**  The accelerated recurrence has an exact affine
structure: $T_w(x) = \lambda x + \tau_w$.  For any two words that share the
same branch sequence on a common suffix, their fixed-coordinate profiles differ
by a homogeneous factor that propagates multiplicatively through the suffix.
This makes it natural to compare any candidate word against a reference profile
— specifically the AB word — and track how the difference (the shadow gap
$X_t - q_t$) evolves under the recurrence.  The centered defect $G_A^-(w)$
measures how far the candidate's height profile drops below the AB reference;
the shadow identity (L4B) converts a lower fence on $X_t$ into a lower bound
on the correction parameter $E$.  The detailed algebraic derivation is in
`docs/research/step3-algebraic-formulation-spike.md` and
`docs/research/step3-integer-itinerary-ab-mismatch-spike.md`.

---

### The AB Word and AB Minimax Theorem

**Block types.**  Two building-block patterns arise naturally from the
accelerated recurrence:

```math
A = (1, 0) \qquad \text{(one odd, one even step — multiplier $3/4$)},
\qquad
B = (1, 1, 0) \qquad \text{(two odd, one even step — multiplier $9/8$)}.
```

**AB word construction.**  For a row $(n, u)$ with $v \leq u < 2v$, let

```math
a = 2v - u \quad \text{($A$-block count)}, \qquad
b = u - v \quad \text{($B$-block count)},
```

so that $2a + 3b = n$ and $a + 2b = u$.  The **AB word** $w_{\mathrm{AB}}$ is
the **upper mechanical cyclic arrangement** of $a$ copies of $A$ and $b$ copies
of $B$: the blocks are interleaved by the Beatty sequence $\lfloor k/\alpha
\rfloor$ with $\alpha = u/n$, giving the most uniform possible distribution.
When $b = 0$, the word is the all-$A$ (all-$(1,0)$) word.

**AB Minimax Theorem** (proved; see `docs/research/ab-minimax/ab-minimax-proof.md`).
On every positive-denominator row $v \leq u < 2v$ with $D > 0$,

```math
\min_t X_t(w_{\mathrm{AB}}) = \max_{w} \min_t X_t(w).
```

That is, the AB word **maximizes the floor** over all parity words in the row.
The proof has two parts: (1) any word with a zero-run of length $\geq 2$
admits a count-preserving move that strictly raises the floor; (2) within the
$A/B$-block class, the upper mechanical arrangement is the unique maximizer.

Write $m_A = \min_t X_t(w_{\mathrm{AB}})$ for the **AB floor** and
$h_A(t) = X_t(w_{\mathrm{AB}}) - m_A \geq 0$ for the **centered AB heights**.
Every cycle candidate satisfies $m(w) \leq m_A$.

---

### Derived Coordinates

For a word $w$:

- **Centered negative AB-envelope defect:**

  ```math
  G_A^-(w) = \frac{1}{m_A} \max_t \bigl(h_A(t) - h_w(t)\bigr)_+,
  \quad h_w(t) = X_t(w) - m(w).
  ```

- **Centered AB stability cell** $\mathcal{D}_{\mathrm{AB}}(f, C_{\mathrm{AB}})$:
  words with $m(w) \geq f m_A$ and $G_A^-(w) \leq C_{\mathrm{AB}}/n$.

- **Triangular address:** the residue $R(w) = \sum_t \ell_t 2^t \in [0, 2^n)$
  attached to the parity cylinder; $R < 2^B$ iff high address bits
  $\ell_t = 0$ for $t \geq B$ (**low address / zero-address suffix**).

- **Integer shadow** $q_t$: the quotient orbit determined by the triangular
  address on the zero-address suffix; satisfies the same accelerated recurrence
  as $X_t$ on that suffix.

- **Correction parameter:** $E = (T_w(R) - R)/\delta$, where $\delta = D/2^n$.
  In the exact lift-zero cycle branch, $E = 0$.

- **Pullback threshold:**

  ```math
  \Theta_{\mathrm{all}}(f, \varepsilon)
  = \max_{0 \leq t < n}
  \frac{(f + h_A(t)/m_A - \varepsilon)\, m_A - q_t}{A_t},
  \quad A_t = \prod_{j < t} a_{w_j}.
  ```

- **AB numerator profile** $\rho^A_t = D \cdot X_t(w_{\mathrm{AB}})$, with
  minimum $\rho^A_{\min} = D \cdot m_A$.  These rescaled coordinates appear in
  the hard-band transported suffix form (see L5-main, $\Gamma_t$).

- **AB parity bit** $\alpha_t = w_{\mathrm{AB},t} \in \{0,1\}$, the $t$-th
  bit of the AB word.  A **positive-child mismatch** at phase $t$ satisfies
  $(w_t, \alpha_t) = (1, 0)$: the candidate takes an odd step where the AB
  word takes an even step.

- **Normalized suffix coordinate** $y_j(x) = z_j + P_j x$ (in units of
  $m_A$), for a suffix window $J = [B, N)$: $P_j = \prod_{m < j} a_{w_{B+m}}$
  is the accumulated scale, $z_j = H_{B+j}/m_A$ is the normalized accumulated
  affine constant from L4A, and $r_j = h_A(B+j)/m_A$.  The entrance variable is
  $x = X_B/m_A$ (equivalently $x = Q_b/m_A$ in the singleton branch).

- **Shifted margin function** $\mu_s(x;\, f) = \max_{j \in J}[f + r_j -
  y_j(x)]_+$, where $[\cdot]_+ = \max(\cdot, 0)$.  By L6, $\mu_s(x_0; f)
  \geq \eta$ implies $G_A^-(w) \geq \eta$.

---

## Main Theorem Target

**Theorem (target).** For all sufficiently large $(n, u)$ in the
positive-denominator strip, no positive integer cycle of parity length $n$ and
odd-step count $u$ exists.

**Proof strategy.** Assume a large surviving positive integer cycle candidate.
Route it through the following chain and derive a contradiction.

1. **(L1)** Every large survivor lies in $\mathcal{D}_{\mathrm{AB}}$ or a
   complement branch (low floor, large centered defect, low-entry failure).
2. **(L2)** The AB minimax bound and the lift-zero constraint force a low-entry
   root $R_j < 2^B$ for a linear cap $B(n)$.
3. **(L3)** A long forced zero-address suffix pins the entrance shadow to the
   unique singleton $q_B = r_2(s)$.
4. **(L4)** The global shadow identity $X_t = q_t + A_t E$ with exact-cycle
   value $E = 0$.
5. **(L5)** The L1 lower fence forces $E \geq \Theta_{\mathrm{all}}(f,
   C_{\mathrm{AB}}/n) > 0$, contradicting $E = 0$.
6. **(L5B)** The upper-contact suffix branch separately forces
   $G_A^-(w) \geq c_0$, contradicting $\mathcal{D}_{\mathrm{AB}}$ for large rows.
7. **(L6/L7)** Any pullback or margin witness produces fixed centered damage
   exceeding $C_{\mathrm{AB}}/n$ for large rows.

---

## Lemma 1: Branch Architecture

### L1A: Centered AB Stability Cell

**Statement.** Define

```math
\mathcal{D}_{\mathrm{AB}}(f, C_{\mathrm{AB}})
= \bigl\{w : m(w) \geq f m_A,\ G_A^-(w) \leq C_{\mathrm{AB}}/n\bigr\}.
```

Membership gives the global AB lower fence: for all $t$,

```math
X_t(w) \geq f m_A + h_A(t) - C_{\mathrm{AB}} m_A/n.
```

**Status.** Done (definition).

---

### L1B: Cycle Survivor Branch Reduction

**Statement.** Every large surviving integer cycle candidate lies in one of:
- $\mathcal{D}_{\mathrm{AB}}(f, C_{\mathrm{AB}})$;
- a low-floor branch $m(w) < f m_A$;
- a centered-damage branch $G_A^-(w) > C_{\mathrm{AB}}/n$;
- a low-entry/contact failure branch.

**Status.** Open (structured scaffold in place; complement branches not
proved).  The suffix upper-gate/contact case routes to L5B.  The high-suffix
stable case is currently being attacked as a separate HSE-empty theorem:
zero-tail plus $m(w)\ge f m_A$ plus $\min_J X^w_t > M m_A$ should force a
large one-sided centered defect, hence exclude $G_A^-(w)\le C_{\mathrm{AB}}/n$
for large rows.  Routing this branch through L5-main is now fallback, not the
preferred clean closure.

**Current attempted paths.**

- **Zero-address suffix damage / HSE-empty (active).**  Prove the
  contrapositive: a high-floor, centered-small survivor must carry a high
  triangular address bit in the forced suffix, or equivalently the zero-tail
  high-suffix region is empty under centered-small.  Current local data support
  the stronger claim that high suffix plus $m(w)\ge0.15m_A$ forces fixed-size
  centered defect.  See `working_data/ga_ordering_hse_local_attempt_20260622.md`.
- **Complement accounting (open).**  AB minimax gives only $m(w)\le m_A$; it
  does not exclude the low-floor branch $m(w)<f m_A$.  Low-floor and
  large-defect complements need separate integer-supply, low-entry damage, or
  branch-routing arguments.  See `lemma1b-cycle-to-centered-cell-spike.md`.
- **Finite-front exceptions.**  Rows below the asymptotic threshold $n_0$ must
  be handled separately; exact computation or existing finite cycle-length
  bounds will supply this.

**Debts.** Formalize the branch theorem with fixed constants $f$, $C_{\mathrm{AB}}$,
$B(n)$, $N = n-C$; prove each complement branch is excluded; state finite-front
exceptions explicitly.

---

## Lemma 2: Low-Entry and Zero-Address Suffix

### L2A: Triangular Address Equivalence

**Statement.**

```math
R < 2^B \;\Longleftrightarrow\; \ell_t = 0 \text{ for all } t \geq B.
```

If $R < 2^B$, the suffix shadow satisfies the ordinary accelerated recurrence
with no address correction: $q_{t+1} = C_{w_t}(q_t)$ for $B \leq t < N$.

**Status.** Done (exact).

**Proof sketch.** The first claim is uniqueness of binary expansion in
$[0, 2^n)$.  The second follows because the triangular-address correction
terms $\ell_t 2^t$ that appear in the shadow recurrence all vanish when
$\ell_t = 0$ for $t \geq B$, leaving the unmodified branch maps.

---

### L2B: Asymptotic Low-Entry Supply

**Statement.** For every fixed linear cap $B(n) \geq \alpha n$, AB minimax
and the residue-lift identity force $m(w) < 2^{B(n)}$ for all sufficiently
large candidate cycle lengths.  Hence a lift-zero minimum root $R_j = X_j < 2^B$
exists.

**Status.** Asymptotically closed.  See `step3-low-entry-barrier-hypothesis.md`,
section "Formalization: Asymptotic Low-Entry Supply."

**Proof sketch.** AB minimax gives $m(w) \leq m_A$.  Choose $B$ so
$m_A < 2^B \leq 2^n$ (feasible for $B(n) \geq \log_2 m_A$, which is
$O(\log n)$ for near-critical rows).  If $X_j < 2^B$ at a minimum root then
the residue-lift identity gives a lift-zero root $k_j = 0$, so $R_j = X_j < 2^B$.
If no root satisfies $X_j < 2^B$, every coordinate is $\geq 2^B$, contradicting
$m(w) \leq m_A < 2^B$.

**Debts.** Fix the theorem-facing cap regime $B(n)$ and suffix deficit $C(n)$;
compute $n_0$ explicitly from the Baker constant or pair with existing
finite cycle-length bounds.

---

## Lemma 3: Long Suffix Fixes the Entrance Quotient

**Statement.** For every length-$L$ suffix word $s = s_0 \cdots s_{L-1}$ there
is a unique **parity-cylinder suffix residue** $r_2(s) \pmod{2^L}$ whose first
$L$ accelerated parities equal $s$.  Any $q_B$ realizing $s$ on the
zero-address suffix satisfies

```math
q_B \equiv r_2(s) \pmod{2^L}.
```

If additionally $0 \leq q_B < 2^L$, then $q_B = r_2(s)$ exactly
(**singleton branch**; sufficient condition $L > 2B$).

**Status.** Done (exact).

**Proof sketch.** One-bit lifting: at each step $j = 0, 1, \ldots, L-1$,
exactly one choice of the next binary digit of the running integer produces
the required parity $s_j$.  Induction gives a unique residue $\bmod 2^L$.
The singleton identity follows from the range constraint $q_B < 2^L$, which is
implied by $q_B < 2^{2B}$ (from the triangular address growth bound) when $L > 2B$.

**Role.** Removes the continuum degree of freedom in $q_B$: once the suffix is
fixed, the shadow entrance is pinned to a single integer.

**Debts.** Formalize one-bit lifting in proof prose with consistent indexing;
state the growth condition $n - C - B > 2B$ explicitly; tighten the crude
$q_B < 2^{2B}$ bound if the theorem-facing cap is tight.

---

## Lemma 4: Shadow Identities

### L4A: Affine Suffix Identity

**Statement.** On a zero-address suffix $s = w_B \cdots w_{N-1}$, define

```math
P_t = \prod_{m=0}^{t-1} a_{w_{B+m}} = \frac{3^{S_t}}{2^t},
\qquad S_t = \sum_{m=0}^{t-1} w_{B+m}.
```

Both profiles $X$ and $q$ obey the same affine composition, so

```math
X_{B+t} = P_t X_B + H_t, \qquad q_{B+t} = P_t q_B + H_t,
```

where $H_t$ is the accumulated affine constant of the suffix composition,
defined by $H_0 = 0$ and $H_{t+1} = a_{w_{B+t}}\,H_t + b_{w_{B+t}}$, with
$b_0 = 0$ and $b_1 = 1/2$ (the inhomogeneous parts of $C_0$ and $C_1$).
Their difference therefore propagates by the homogeneous factor alone:

```math
X_{B+t} - q_{B+t} = P_t (X_B - q_B).
```

**Status.** Done (exact).

**Proof sketch.** On the zero-address suffix both $X$ and $q$ follow the same
branch maps $C_{w_{B+t}}$.  Each map is affine with homogeneous factor
$a_{w_{B+t}}$; compose $t$ maps to get $P_t$ and $H_t$.  The difference
$X - q$ is governed by the homogeneous part alone and propagates as stated.

**Certification.** Symbolic certificate in
`tools/certify_integer_itinerary_shadow_identity.py` reports zero residuals on
checked rows.

---

### L4B: Global Shadow Identity and Cycle-Lift Corollary

**Statement.** Put $\Delta = T_w(R) - R$ and $E = \Delta/\delta$.  Then

```math
X_t = q_t + A_t E, \qquad A_t = \prod_{j < t} a_{w_j}.
```

**Cycle-lift corollary.** If $X_0 = R + 2^n k$ ($k \in \mathbb{Z}_{\geq 0}$),
then $E = 2^n k$.  An upper-scale bound $X_0 < 2^B \leq 2^n$ forces $k = 0$
and $E = 0$.

**Status.** Done (exact).

**Proof sketch.** The return map satisfies $T_w(x) = \lambda x + \tau_w$, so
$X_0 = \tau_w/(1-\lambda)$ gives $\Delta = T_w(R) - R = \delta(X_0 - R)$,
hence $X_0 = q_0 + E$ with $q_0 = R$.  Both $X_t$ and $q_t$ follow the same
branch maps; their difference is governed by the homogeneous factors and
equals $A_t E$.  The cycle-lift corollary follows from $D = \delta \cdot 2^n$
and integrality of $k$.

**Debts.** Promote to proof prose with consistent indexing; state the rooted
version based at the minimum root $j$ alongside the $t=0$ version.

---

## Lemma 5: Global Pullback Threshold

### L5A: Pullback Fence

**Statement.** If $m(w) \geq f m_A$ and $G_A^-(w) \leq \varepsilon$, then for
all $t$,

```math
X_t(w) \geq f m_A + h_A(t) - \varepsilon m_A.
```

Substituting the L4B shadow identity $X_t = q_t + A_t E$ and dividing by $A_t > 0$,

```math
E \geq \Theta_{\mathrm{all}}(f, \varepsilon)
= \max_{0 \leq t < n}
\frac{(f + h_A(t)/m_A - \varepsilon)\, m_A - q_t}{A_t}.
```

**Status.** Done (exact).

**Proof sketch.** From $G_A^-(w) \leq \varepsilon$: $h_w(t) \geq h_A(t) -
\varepsilon m_A$ for all $t$.  Add $m(w) \geq f m_A$ to get the coordinate
fence.  Rearranging $X_t = q_t + A_t E$ gives a lower bound on $E$ at each $t$;
take the maximum.  The fence is automatic; the hard part is proving
$\Theta_{\mathrm{all}} > 0$.

---

### L5-main: Global Pullback Positivity

**Statement (target).** In the lift-zero branch ($E = 0$) with
$G_A^-(w) \leq C_{\mathrm{AB}}/n$,

```math
\Theta_{\mathrm{all}}\bigl(f,\, C_{\mathrm{AB}}/n\bigr) > 0.
```

**Status.** Open — central crux.

**Reduction to the hard band.**  All easy cases are discharged.  The surviving
hard case has a **credit width** $\mathcal{B} = O(m_A/n)$: the shadow minimum
$M$ sits within $\mathcal{B}$ of the AB floor from below.  Within this band,
closed algebra supplies:
- a global low-credit contact $r$ with $0 \leq S_r \leq \mathcal{B}$;
- the first mismatch after $r$ is a **positive child** $(w_t, \alpha_t) = (1, 0)$;
- the crux: can the transported singleton residue $q_t$ land in the
  $O(m_A/n)$ window below the AB coordinate $A_t$?

**Transported suffix form.**  Let $v = w_t \cdots w_{b-1}$ (segment from first
positive mismatch $t$ to entrance $b$, $\ell = |v|$, odd count $o$, affine
offset $c_v$).  In the singleton branch $q_b = r_2(s)$, giving
$q_t = (2^\ell r_2(s) - c_v)/3^o$.  The hard window condition clears denominators:

```math
0 < \Gamma_t = 3^o \rho^A_t - D(2^\ell r_2(s) - c_v) \leq D 3^o \mathcal{B}.
```

**2026-06-24 narrowing.**  The current data and algebra narrow the live debt to
the **singleton AB-floor separation** theorem.  After D1/D2/D3-style exits,
collapse exits, and hidden-absorber exits have fired, prove a fixed-margin
lower separation

```math
q_t \geq m_A + c\,m_A/n
```

for the routed singleton low-entry supply and active AB-near-floor phase
(equivalently, no admissible integer supply realizes the cleared
$0 < \Gamma_t \leq D3^o\mathcal{B}$ window).

This is a useful narrowing, but it should be treated as the likely hard core
rather than as a nearly closed bookkeeping gap.  The surviving alignment is a
one-dimensional active AB floor/cap window supplied by a singleton $2$-adic
integer fiber,

```math
q_t = \frac{2^\ell r_2(s) - c_v}{3^o},
```

with the AB side controlled by the near-resonant denominator
$D = 2^n - 3^u$.  Thus the obstruction mixes Archimedean AB/Sturmian extremal
geometry with $2$-adic residue supply, and its worst cases are expected near
good rational approximants to $\log_2 3$ (equivalently $n/u \approx \log_2 3$,
or $u/n \approx \log_3 2$).

The important negative information from the current diagnostics is:

- current row1024/4096 frontiers do not approach the active cap window; the
  best observed cap-window value remains far below the target band;
- target-window, hard-slab, collapse-boundary, and hidden-absorber records are
  empty in the audited sweeps;
- the hidden-absorber classifier finds ridge records but no crossings: in the
  row1024 absorber-window sweep it found $1628$ ridge records, $28$ formal-hard
  records, and all were `no_crossing`;
- branch-bucket sweeps over collapse-window and absorber-window modes show
  $1152$ retained records, $28$ formal-hard records, all positive-reset/ridge
  type, and zero collapse-boundary records.

Interpretation: the local reset / absorber / collapse machinery is valuable as
a failure-mode filter and certification layer, but it does not presently supply
the missing integer-supply separation.  The proof structure should therefore
avoid presenting the narrow band as experimentally almost solved; it is a
cleaner formulation of the unresolved Collatz-scale difficulty.

**Current proof paths under investigation.**

1. **Cap-residue route (structured reduction and diagnostic filter — D1/D2/D3).**  Reduces
   $\Theta_{\mathrm{all}} > 0$ to the active-cell interval-residue avoidance
   problem $(Q_b + 2^L\mathbb{Z}) \cap I_p = \emptyset$, then attacks this via
   the three-debt chain D1 (endpoint dominance), D2 (selector trichotomy), D3
   (L5B gate).  The 2026-06-24 reading is that this route isolates and filters
   the narrow singleton AB-floor problem, but the final separation may require
   a direct hard-core theorem rather than another local repayment lemma.  See
   the D1/D2/D3 subsections below.
   Source ledger: `lemma5-cap-residue-core-spike.md`,
   active round plan: `lemma5-cap3-followon-spike.md`,
   proof-contract map: `lemma5-cap-residue-sublemmas.md`.

2. **One-cone lattice gap.**  Prove
   $\Delta_t = \min\{\rho^A_t - Dy > 0 : y \equiv R_t \pmod{2 \cdot 3^o}\} > D\mathcal{B}$.
   Equivalent to the hard window but may be too local for a single contact.
   Source: `lemma5-crux-ledger.md`.

3. **Two-contact phase elimination.**  Force a second active contact $j$;
   subtract to eliminate $r_2(s)$ via
   $\Xi_{i,j} = 2^{\ell_j} 3^{o_i} \rho^A_i - 2^{\ell_i} 3^{o_j} \rho^A_j
   + D(2^{\ell_j} c_i - 2^{\ell_i} c_j)$.
   Obstacle: observed second contacts often have $\Xi_{i,j} = 0$ (same cap
   fiber), reducing back to the one-cone problem.
   Source: `lemma5-two-contact-phase-program.md`.

4. **AB-conditioned zero-tail damage.**  Prove that a hard-band survivor with
   a forced zero-address suffix must have row-scaled centered damage or scale
   escape, without selecting the first positive-child cone.  If this can be
   proved at the address/envelope level before the cone is selected, it
   bypasses the $\Gamma_t$ alignment problem.
   Source: `lemma5-crux-ledger.md` (side-route spike).

5. **Reset-free signed-kernel gap.**  Use the full-cycle identity
   $(1 - 3^u/2^n) G_r = \sum_i C_{i+1,r+n} \sigma_i (A_i + 1/2)$
   to show the hard branch requires an impossible narrow signed cancellation
   at $G_r = O(m_A/n)$.
   Source: `lemma5-crux-ledger.md` (approach 4).

6. **AB symbolic-rigidity / H2-ladder route (exploratory, paused).**  A
   possible simplification is to prove a global AB symbolic gap
   $M(A)-M(w)\ge c/n$ for all non-AB words via H2 terminal-shell gap plus
   strict ladder monotonicity, then convert lower-fence survival into a large
   positive AB-relative credit event.  The proved local takeaway is the
   mismatch-credit lemma: $(a_t,w_t)=(1,0)$ under lower-fence survival implies
   $C_t\ge2(f-\varepsilon)m_A+2h_A(t)+1$.  The broader route is not currently
   the leading L5-main path because the gap-to-centered-envelope and
   credit-to-L5B/cap-residue bridges remain unproved.  Empirical $G_A^-$
   ordering on gap necklaces is recorded in `rho-cascade/ga-minus-gap-ordering.md`.
   Source: `l5_main_ab_rigidity_agent_memo.md`.

**Experimental calibration.**  The hard band is extremely thin
($\mathcal{B}/m_A = O(1/n)$) and inaccessible by plain enumeration: in the
$15{,}148$ exact low-entry records across rows $(89,56)$, $(145,91)$,
$(233,147)$, no high-suffix record passes both the floor gate
$m(w)\ge0.15m_A$ and centered gate $nG_A^-\le10$.  Among high-suffix records
that do pass the floor gate, the observed minimum $nG_A^-$ values are
$86.18$, $210.45$, and $447.34$ in the three rows.  Word-first (AB-local)
generation reaches the formal centered band but produces no singleton fiber
hits.  See `lemma5-crux-ledger.md`,
`working_data/l5_centered_corridor_probe_20260619.md`, and
`working_data/ga_ordering_hse_local_attempt_20260622.md`.

**Detailed notes.**  `lemma5-crux-ledger.md` (crux snapshot),
`lemma5-global-pullback-positivity.md` (recovery note),
`lemma5-interval-residue-proof-attempt.md` (algebraic attempts),
`lemma5-two-contact-phase-program.md` (two-contact program).

---

### Cap-Residue Route: D1, D2, D3

**D1, D2, and D3 are three named proof debts** forming the cap-residue
approach to L5-main.  They chain as follows: D1 establishes endpoint
vocabulary and cap-floor feasibility; D3 uses D1 to supply the no-shield
adjacency gate; D2 uses D1 and D3 to close the selector trichotomy that
blocks all theorem-scope cap hits; together they prove
$\Theta_{\mathrm{all}} > 0$ via the L5A pullback fence.

- **D1 (Cap Endpoint Dominance):** For every active cell $p$, the AB-floor
  cap $\widehat{U}_p$ dominates every competing upper endpoint of $I_p$.
- **D2 (Cap-3 Selector Trichotomy):** For every theorem-scope entrance
  $Q_b \in H_p$, the hit discharges by finite exception, fixed centered
  damage, or L5B upper-contact gate.  Primary target: prove $H_p = \varnothing$
  for all sufficiently large theorem-scope cells (empty-$H_p$ route).
- **D3 (No-Shield Bridge Lift / Theorem D3):** A formal theorem with six named
  sublemmas (D3.1–D3.6) that supplies the no-shield adjacency gate required by
  D2's third route and formally specifies the suffix class required by L5B.

For each active cell $p$, the hard-window interval is
$I_p = [\alpha_p, \beta_p] \cap \mathbb{Z}$ in the entrance variable $x = Q_b$.

#### D1: Cap Endpoint Dominance

**Cap-contact parameters.**  For each active cell $p$:

- $o_p$ — odd-step count on the segment from phase $p$ to the suffix entrance $b$;
- $\ell_p = b - p$ — segment length (number of steps);
- $c_p$ — accumulated affine offset: $c_p = H_{\ell_p}$ evaluated on the segment $w_p \cdots w_{b-1}$ with input $0$ (from the L4A recursion);
- $q_p(x) = (2^{\ell_p} x - c_p) / 3^{o_p}$ — transported height: the suffix coordinate at $p$ when the entrance value is $x = Q_b$;
- $\rho^A_{\min} = D \cdot m_A$ — minimum AB numerator (defined in Derived Coordinates above).

**Statement.** For each active cell $p$, the true upper endpoint is the
AB floor cap

```math
\widehat{U}_p = \frac{3^{o_p} \rho^A_{\min} + D c_p}{D 2^{\ell_p}},
\qquad m_p = \lfloor \widehat{U}_p \rfloor = \beta_p.
```

Every competing upper endpoint $V_{p,j} = N_{p,j}/Q_{p,j}$ satisfies
$N_{p,j} - m_p Q_{p,j} \geq 0$, and $\alpha_p \leq m_p$.

**Status.** Exact selected-record evidence; general theorem open.

**Current attempted paths.**

- **Integer-floor dominance reduction (main target).**  The D1 statement
  reduces to: for each constraint family $i$, the clipped cap-floor margin
  $B_{p,i} = q_i(m_p) - A_i + \tau_p + \min(A_i - m_A, \varepsilon m_A) \geq 0$.
  Center-family constraints with $A_i > (1 + \varepsilon)m_A$ are the hard spot;
  the missing ingredient is the center-family cap-floor error invariant.
  Source: `lemma5-cap-residue-sublemmas.md`.
- **Tie-handling lemma.**  In the tested frontier, every active cap record has
  a `cap:...;order:...` endpoint tie.  The harmless-tie lemma is: if
  `cap_endpoint_floor_delta = 0`, the tie is in the same integer floor band
  and D1 holds.  This is confirmed for all $5480$ tested endpoints but not yet
  proved universally.
- **Finite-front exceptions.**  Rows or cells where cap-floor feasibility fails
  must be isolated and handled separately.

**Certifications.**  Row $(1024,646)$, $B=24$, $C=8$, accepted floor-tie policy:
all $5480$ upper endpoints across $96$ frontier records pass
$N_{p,j} - m_p Q_{p,j} \geq 0$ and $\alpha_p \leq m_p$.  Zero endpoint
failures; $196{,}800$ constraint margins evaluated, zero negative.
External review (GPT-5.5, trace `667b4497ae1f488e95086d641feec578`) confirmed
the integer-floor dominance reduction and the center-family error bound.
Data: `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.endpoints.csv`,
`working_data/l5_cap3_d1_constraint_audit_accept_row1024_20260620.constraints.csv`.
Validator: `tools/validate_l5_selector_certificates.py`.

---

#### D2: Cap-3 Selector Trichotomy

**Statement.** For every theorem-scope $Q_b \in H_p$ (where $H_p$ is the
**harmful middle set**

```math
H_p = [\alpha_p, \beta_p] \cap \bigl(r_Q + 3^{o_p}\mathbb{Z}\bigr),
\qquad r_Q \equiv c_p (2^{\ell_p})^{-1} \pmod{3^{o_p}},
```

equivalently $(R_p + d_p\mathbb{Z}) \cap [C_p, F_p] \neq \emptyset$), the
hit must discharge by exactly one of:

```math
\mathrm{LegalCap}(R, p, b) \wedge Q_b \in H_p
\;\Longrightarrow\;
\mathrm{Finite}(R, p, b)
\;\vee\;
\mathrm{Damage}(R, p, b, \eta)
\;\vee\;
\mathrm{L5BGate}(R, p, b, J, i_*).
```

**Easy sidecar lemmas (exact, theorem-ready).**

- **Cap3-Sign Identity.**  Under $D > 0$ and transport $2^{\ell_p}Q_b - c_p = 3^{o_p}q_p(Q_b)$:
  $Q_b > \beta_p \Leftrightarrow P_p > 0 \Leftrightarrow q_p(Q_b) > m_A$.
- **Cap3-Singleton Range.**  If $0 \leq Q_b < M$, $0 \leq \alpha_p \leq \beta_p < M$,
  and $Q_b > \beta_p$, then $1 \leq (Q_b - \beta_p) \bmod M \leq M - W_p$, so
  $(Q_b + M\mathbb{Z}) \cap I_p = \emptyset$.  This is the observed right-side branch.

**Status.** Framework complete with executable certificate producer and
validator; theorem open (all tested panels have `selector_hit = 0`).

**Current attempted paths.**

- **Finite listed exception (implemented).**  When the transported contact
  height lands in the finite bad-$t$ progression, the hit is certified with a
  `bad_t_rank_<rank>_of_<count>` id.  First positive D2 route in the probe.
- **Fixed centered damage (implemented).**  When $G_A^-(w) - C_{\mathrm{AB}}/n > 0$
  with a positive rational margin, the hit routes out before Cap-3 applies.
- **L5B upper gate (implemented).**  When the forced suffix window $J$,
  endpoint $i_*$, and margins $\gamma = r_i - K$, $\sigma = S_M - K$ satisfy
  the high or low L5B branch.  Conditional on D3.
- **Contrapositive bad-branch analysis.**  The sign-bad set $q_p(Q_b) \leq m_A$
  is equivalent to a finite congruence class; the open question is which branch
  hypothesis excludes it.  Source: `lemma5-cap3-followon-spike.md`, round 2026-06-20B.
- **Empty-$H_p$ selector — primary theorem-scope target (2026-06-22).**
  Define the reduced residue gap

  ```math
  \tau_p = [-d_p^{-1} r_p]_{B_p},
  \qquad
  r_p = B_p \rho_{\min}^A + D c_p - d_p \beta_p,
  \quad d_p = D 2^{\ell_p},
  \quad B_p = 3^{o_p}.
  ```

  where $W_p = \beta_p - \alpha_p + 1$ is the interval width.
  Then $H_p = \varnothing \Leftrightarrow \tau_p \geq W_p$.  The asymptotic
  theorem target is: for all sufficiently large theorem-scope active cap cells,
  $\tau_p \geq W_p$.  All existing panels pass ($96{+}$ records each at rows
  $89$, $1024$, $4096$; reduced-gap slack $873{+}$ bits at row $1024$).
  The hard remaining invariant is the **selector-alignment lemma**:
  $r_p + d_p j \not\equiv 0 \pmod{B_p}$ for $0 \leq j < W_p$, for all
  sufficiently large theorem-scope cells.  The D3/L5B bridge remains the
  fallback for finite/front, low-$o_p$, tie, and outside-theorem-scope cases.
  Source: `d3-bridge-harmful-middle.md` §9–10 (2026-06-22 Empty-$H_p$ Pivot).

**Certifications.**  Row $(1024,646)$ all-scored audit: $246$ active cap-source
records, zero with $H_p > 0$ or `prefix_q_in_harmful_middle = 1`.  Row $(4096,2584)$:
$139$ active records, same result.  L5B-route smoke (`working_data/l5_cap3_d2_l5b_route_smoke_row1024_20260620.certificates.csv`):
$15$ theorem-scope no-hit rows validated cleanly.  Reduced-gap criterion:
$6/6$ row-89 smoke, $128/128$ row-1024 harmful-middle prefix, $96/96$
row-4096 harmful-middle prefix, all pass $\tau_p \geq W_p$.
D2 remains open because the selector-alignment lemma is not yet proved.
Probe: `tools/probe_l5_adversarial_cap_residue.py`;
Validator: `tools/validate_l5_selector_certificates.py`.

---

#### D3 / L5B Theorem Lift

**Status.** `d3-bridge-harmful-middle.md` (2026-06-22) promotes D3 from an
informal bridge claim to a formal theorem with six named sublemmas.  The
local adjacency algebra is theorem-ready; the remaining D3 debts are the
six sublemma proof obligations and the selector-alignment lemma (see D2).

**Theorem D3: Harmful-Middle Bridge (formal skeleton).**  Assuming D1 cap
endpoint dominance and legal singleton normalization, every theorem-scope
$Q_b \in H_p$ exits by exactly one of: **(F)** finite/front bucket;
**(D)** direct fixed centered damage ($G_A^-(w) \geq c_0$); or **(U)**
L5B upper-contact suffix ($N - B \geq 2$, $f \leq \min_j y_j(Q_b) \leq M$,
exact no-shield transition).

**Sublemmas (proof obligations).**

- **D3.1 Singleton Propagation.** The Cap-3 congruence and the transported
  suffix identities $Y_j(Q_b) = A_j Q_b + C_j$ (where $A_j = P_j$ and
  $C_j = H_{B+j}$ are the L4A homogeneous and affine coefficients at step $j$)
  hold at every internal suffix coordinate with no branch switch.  Exit policy: branch mismatch
  $\to$ **F** or **D**.

- **D3.2 Lower-Band Lemma.** $Q_b \geq \alpha_p$ implies $Y_j(Q_b) \geq f m_A$
  for every internal $j \in [B, N)$, provided $\alpha_p$ is the maximum of
  all lower-band constraints $\lceil (f m_A - C_j)/A_j \rceil$.  Missing
  constraint $\to$ add to $\alpha_p$ or classify **F**/**D**.

- **D3.3 Endpoint Margins.** Two independent sublemmas: **(a) upper
  cap-domination** $m_p \leq \Omega_M$, preferably via a D1 competing
  endpoint equal to the L5B $M$-contact endpoint
  $t_i = (M m_A - C_i)/A_i$; **(b) lower containment** $\alpha_p \geq L_f$,
  verified by $A_j \alpha_p + C_j \geq f m_A$ for all $j \in J$.
  Exportable audit fields: `l5b_alpha_minus_L_f_num/den`,
  `l5b_Omega_M_minus_beta_num/den`.  Cross-product frontier audit for
  row1024 shows the exact same-coordinate identity fails for `cap:p151`
  (96/96 unfavorable), confirming the sublemma must be conditional on
  harmful-middle membership, not a generic frontier fact.
  GPT-5.5 review (trace `2c6c4da49bf748be833c58b8247bf541`): recommendation
  to keep the two-sublemma structure; avoid claiming D1 alone proves L5B
  band membership.

- **D3.4 First-Contact Selection.** D1 endpoint dominance
  $N_{p,j} - m_p Q_{p,j} \geq 0$ implies the first active upper bound is
  the AB-floor endpoint $U_p$; ties classified into same-band, L5B-valid,
  finite/front, or direct-damage buckets.  The exact equivalence
  $N_{p,j} - m_p Q_{p,j} \geq 0 \Leftrightarrow m_p \leq V_{p,j}$ is
  mandatory and is not claimed without a floor-compatible proof.

- **D3.5 Adjacent Transition.** If $i < N - 1$: transition is
  `successor_one_one` ($w_i = a_i = 1$).  If $i = N - 1$: transition is
  `predecessor_zero_zero` ($w_{i-1} = a_{i-1} = 0$).  Otherwise:
  `singleton_suffix`, **F**, or **D**.

- **D3.6 Length-One Suffix.** $N - B < 2$ exits as **F** (one of six
  explicit finite/front buckets) or implies direct fixed centered damage.
  No D3 theorem is marked closed until this lemma is either proved or
  explicitly tabulated.

**2026-06-22 audit results.**  `working_data/d3_l5b_margin_audit_row1024_20260622`:
zero harmful-middle hits ($H^+ = 0$), confirming the CSV instrumentation
but not supplying live D3 test cases.  Cross-product endpoint audit in
`working_data/d3_l5b_endpoint_cross_product_row1024_20260622.md` and
direct margin frontier in
`working_data/d3_l5b_margin_direct_frontier_row1024_20260622.md` locate
the exact D3.3 proof obligations on non-harmful records (upper sublemma
fails on 96/96 non-hit records for `cap:p151`).  External review:
GPT-5.5, trace `6418d085c0534e608c144273697b802b` (D3 integer-floor / L5B
band), trace `2c6c4da49bf748be833c58b8247bf541` (D3 endpoint identification).

**Cautions (prohibited informal steps).**  Per `d3-bridge-harmful-middle.md`
§11, the following are not allowed without the named sublemmas: "by
construction, harmful-middle membership gives lower-band survival"; "D1
implies first upper contact is AB-floor contact"; "integer floor dominance
gives L5B upper contact"; "adjacent no-shield transition follows from D1";
"length-one suffixes are finite/front"; "legal singleton normalization means
no branch switch."

---

## Lemma 5B: Shifted-Hull Step 4 (Upper-Contact Branch)

**Context.**  L5B handles the upper-contact suffix branch when a suffix upper
gate is available.  It also supplies one of the three D2 routing mechanisms.

**Constants.**

```math
f = \tfrac{3}{20},\quad M = \tfrac{1}{4},\quad c_0 = \tfrac{1}{100},\quad
K = M - f + c_0 = \tfrac{11}{100},\quad
\gamma_0 = \tfrac{1-M}{2} - K = \tfrac{53}{200} > 0.
```

**Setup.**  Let $J = [B, N)$ be a forced zero-address suffix with $N - B \geq 2$.
In units of $m_A$, write $y_j(x) = z_j + P_j x$ ($P_j > 0$, $r_j = h_A(j)/m_A \geq 0$).
Assume the suffix amplitude lies in the upper-contact band
$f \leq \min_j y_j(x) \leq M$.  Let $i$ be the upper-contact endpoint
($t_i = \Omega_M$, $y_i(\Omega_M) = M$).
Set $e_j = P_j(\Omega_M - t_j) \geq 0$ and $g_j = r_j - e_j$.

**Statement.**  Every upper-contact suffix has fixed centered damage $G_A^-(w) \geq c_0$.

**Status.** Proof candidate in theorem-facing form (see `lemma5b-final-scale-proof.md`); local algebra confirmed by two independent GPT-5.5 reviews; D3 suffix-class supply open.

**Proof sketch.**

*High endpoint* ($r_i \geq K$): the witness-damage lemma gives
$G_A^-(w) \geq r_i + f - M \geq K + f - M = c_0$ directly.

*Low endpoint* ($r_i < K$, so $e_i = 0$):

- If $i < N - 1$: the suffix bit at $i$ cannot be $0$ (would give
  $e_{i+1} = (e_i - M)/2 = -M/2 < 0$, impossible).  The AB bit cannot be
  $0$ either (would force $r_i \geq 1 > K$, contradicting $r_i < K$).
  Hence $w_i = a_i = 1$ and the successor shielded gap is
  $g_{i+1} = \frac{3}{2} r_i + \frac{1-M}{2} \geq K + \gamma_0 > K$.
- If $i = N - 1$: the previous suffix bit cannot be $1$ (would give
  $e_i = (3 e_{i-1} + M + \lambda)/2 > 0$, contradicting $e_i = 0$).
  The previous AB bit cannot be $1$ (would give $r_i \geq \frac{1}{2} + \nu > K$).
  Hence $w_{i-1} = a_{i-1} = 0$ and $g_{i-1} = 2r_i + 1 - M \geq 1 - M > K$.
  (Here $\nu = \min\{r_j : r_j > 0, j \in J\} > 0$ is the minimum positive
  normalized AB height step; $r_i \geq 1/2 + \nu$ follows from the B-block
  recurrence forcing at least one full half-step above $1/2$ when
  $a_{i-1} = 1$.)

In both cases $S_M = \max_j g_j > K$, giving
$\mu_s(\Omega_M; f) = c_0 + S_M - K > c_0$, so $G_A^-(w) \geq c_0$ by L6.

**Certifications.**  Two independent GPT-5.5 algebra reviews (traces
`a1da9e8376bd41769fff3e3aefa93641`, `b6f7c66935014580a44fd6ad43c903ce`)
confirmed the recurrence argument.  Two smoke panels:

| panel | records | low endpoints | adjacent failures | singletons |
|---|---:|---:|---:|---:|
| $(233,147)$, $B=25$ | $4$ | $4$ | $0$ | $0$ |
| $(317,200)$, $B=46$ | $12$ | $12$ | $0$ | $0$ |

Probe: `tools/probe_step4_low_residual_shield.py`;
Tests: `tests/test_probe_step4_low_residual_shield.py`.

**Remaining D3 bookkeeping.**
- Supply the theorem-level upper-contact suffix class: forced zero-address suffix,
  $m(w) \geq f m_A$, $G_A^-(w) \leq C_{\mathrm{AB}}/n$, nonempty suffix band,
  upper gate $\min_j y_j(x) \leq M$, and $N - B \geq 2$.
- Audit whether L5B requires only the integer endpoint $\lfloor \widehat{U}_p \rfloor$
  or the true rational cap minimizer; strengthen D1 or L5B if needed.
- Handle singleton suffixes $N - B = 1$ and finite/front rows with
  $C_{\mathrm{AB}}/n \geq c_0$ as explicit exceptions.
- Keep the stronger budget $r_i + S_M \geq 1 - M$ as a diagnostic
  (it holds in the nonfinal branch unconditionally but requires an extra
  condition in the nonfinal case with $r_i < (1-M)/5$); do not use it as the
  formal theorem dependency.

**Cap-3 bridge.**  L5B supplies one of the three D2 discharge routes:

```math
Q_b \in H_p
\;\Longrightarrow\;
\text{L5B upper-contact gate, centered damage, or finite exception.}
```

The open bridge is proving that a theorem-scope $Q_b \in H_p$ hit always
enters the upper-contact suffix class.  See `lemma5-cap3-followon-spike.md`,
section "L5B Bridge Round 2026-06-20."

---

## Lemma 6: Witness Implies Centered Damage

**Statement.** If $m(w) \geq f m_A$ and for some $t$,
$f + h_A(t)/m_A - X_t(w)/m_A \geq \eta$, then $G_A^-(w) \geq \eta$.
In particular, the shifted margin $\mu_s(X_B; f) \geq \eta$ gives $G_A^-(w) \geq \eta$.

**Status.** Done (exact).

**Proof sketch.** From $m(w) \geq f m_A$: $h_w(t) = X_t(w) - m(w) \leq X_t(w)/m_A - f$.
Hence $(h_A(t) - h_w(t))/m_A \geq f + h_A(t)/m_A - X_t(w)/m_A$.  Taking the
positive part and maximizing over $t$ gives $G_A^-(w) \geq \eta$.

---

## Lemma 7: Contradiction to AB Stability

**Statement.** For large enough rows, the fixed centered defect $\delta_*$
produced by L5 or L5B satisfies $\delta_* > C_{\mathrm{AB}}/n$, contradicting
membership in $\mathcal{D}_{\mathrm{AB}}$.

**Status.** Formal once $\delta_*$ and $n_0$ are fixed.

**D5 closure protocol.**  Set $\delta_* = \min(\delta_{\mathrm{L5}}, c_0)$ and

```math
n_{\mathrm{AB}} = \lfloor C_{\mathrm{AB}} / \delta_* \rfloor + 1,
\qquad
n_0 = \max\{n_{\mathrm{AB}},\ n_{\mathrm{L2}},\ n_{\mathrm{cap}},\ n_{\mathrm{finite}}\}.
```

With working values $C_{\mathrm{AB}} = 10$ and $c_0 = 1/100$, the L5B-only
threshold is $n_{\mathrm{AB}} = 1001$ before other maxima.

**Finite/front buckets** to enumerate before closing: rows below $n_0$; rows
outside the positive-denominator strip; low-entry supply exceptions; cap-regime
failures ($L \leq 2B$); L5B singleton suffixes ($N - B = 1$); rows with
$C_{\mathrm{AB}}/n \geq c_0$; Cap-3 finite bad buckets not discharged by centered
damage or L5B.

---

## Proof Debts Summary

| Lemma | Status | Remaining Debt |
|---|---|---|
| L1A: Cell definition | Done | None |
| L1B: Branch reduction | Open (scaffold in place) | Prove complement branches; formalize low-entry damage; active target is HSE-empty under centered-small, with L5-main routing only as fallback |
| L2A: Zero-tail equivalence | Done (exact) | Notation cleanup |
| L2B: Low-entry supply | Asymptotically closed | Fix cap regime $B(n)$; compute $n_0$ from Baker constant |
| L3: Suffix fixes $q_B$ | Done (exact) | Formalize one-bit lifting; state growth condition $L > 2B$ |
| L4A: Affine suffix identity | Done (exact) | Promote to proof text |
| L4B: Global shadow + cycle-lift | Done (exact) | Add whole-cycle version alongside suffix version |
| L5A: Pullback fence | Done (exact) | None |
| L5-main: $\Theta_{\mathrm{all}} > 0$ | **Open (central crux; narrowed)** | Current target is singleton AB-floor separation inside the $O(m_A/n)$ active window.  D1/D2/D3, collapse, and hidden-absorber machinery are valuable filters, but current data show zero target-window / hard-slab / hidden-absorber crossings; the remaining band is likely Collatz-hard and tied to $2$-adic supply plus rational approximation of $\log_2 3$ |
| D1: Cap endpoint dominance | Exact selected-record evidence | Prove endpoint residuals universally; prove center-family error bound; formalize tie policy |
| D2: Cap-3 selector trichotomy | Framework complete; theorem open | Primary target: prove selector-alignment lemma $\tau_p\geq W_p$ for all theorem-scope cap cells (empty-$H_p$ route); D3/L5B bridge retained as finite/front fallback |
| D3 / L5B: No-shield lift | Formal skeleton (Thm D3 + 6 sub-lemmas); local algebra confirmed | Prove D3.1–D3.6; close D3.3 upper cap-domination and lower containment sub-lemmas; handle singletons/front; length-one suffix |
| L6: Witness-damage | Done (exact) | Notation cleanup |
| L7: Contradiction | Formal once L5/L5B close | Fix $n_0$; list finite/front buckets |

---

## Active Debt Checklist

- [ ] **D1.** Prove cap-floor feasibility and all endpoint residuals
  $N_{p,j} - m_p Q_{p,j} \geq 0$ over all theorem-scope active cells.

- [ ] **D2.** Primary: prove the selector-alignment lemma $\tau_p \geq W_p$
  for all sufficiently large theorem-scope active cap cells (empty-$H_p$
  route), with finite/front audit.  Fallback: prove the D3/L5B-based selector
  trichotomy for any theorem-scope $Q_b \in H_p$.  Conditional on D1 and D3.

- [ ] **D3.** Prove Theorem D3 via sub-lemmas D3.1–D3.6 (formal skeleton in
  `d3-bridge-harmful-middle.md`).  Key obligations: D3.3 upper cap-domination
  ($m_p \leq \Omega_M$) and lower containment ($\alpha_p \geq L_f$); D3.6
  length-one suffix finite/front table.  Audit rational vs. integer cap
  endpoint dependency for D3.4.

- [ ] **D4 / L5-main.** Prove $\Theta_{\mathrm{all}}(f, C_{\mathrm{AB}}/n) > 0$.
  Current precise target: singleton AB-floor separation in the $O(m_A/n)$
  active window after known exits.  Either prove this directly, or formalize a
  clean equivalence/hardness statement connecting the residual band to the
  mixed AB/Sturmian, $2$-adic supply, and $\log_2 3$ approximation problem.

- [ ] **D5 / L7.** Once D4 provides fixed $\delta_*$: compute $n_0$, enumerate
  finite/front buckets, complete L7.

---

## Related Files

### Core Proof Files
- `integer-admissibility-proof-outline-v2.md` — previous version (source ledger with round notes)
- `integer-admissibility-exact-lemmas.md` — stable exact algebra (E1–E7)
- `docs/research/ab-minimax/ab-minimax-proof.md` — AB minimax theorem proof

### Lemma 1
- `lemma1b-cycle-to-centered-cell-spike.md` — L1B branch-reduction note
- `lemma1b-low-entry-damage-spike.md` — L1B complement spike

### Lemma 2 / Low Entry
- `step3-low-entry-barrier-hypothesis.md` — L2B derivation record

### Lemma 5 Core
- `lemma5-crux-ledger.md` — **standalone external-review snapshot of the L5 hard-band crux**
- `lemma5-global-pullback-positivity.md` — focused recovery note
- `lemma5-interval-residue-proof-attempt.md` — algebraic reduction to interval-residue; proof attempts
- `lemma5-two-contact-phase-program.md` — two-contact elimination program
- `l5_main_ab_rigidity_agent_memo.md` — **exploratory AB symbolic-rigidity / H2 / ladder hybrid proof skeleton for L5-main** (2026-06-21; route currently paused)
- `l5-selector-separation-equivalence.md` — **tracked GPT-5.5 review of the
  singleton AB-floor / selector-separation equivalence** (2026-06-24)
- `working_data/l5_main_pivot_from_l1b_20260623.md` — L1B-to-L5 pivot note;
  records the singleton AB-floor separation reframing
- `working_data/l5_branch_bucket_audit_collapse_window_sweep_row1024_B20_B30_20260624.md` —
  collapse-window bucket audit with zero collapse-boundary records
- `working_data/l5_hidden_absorber_classifier_absorber_window_sweep_row1024_B20_B30_20260624.md` —
  exact hidden-absorber classifier audit with ridge/no-crossing outcome
- `rho-cascade/ga-minus-gap-ordering.md` — $G_A^-$ well-ordering on gap necklaces; empirical support for ladder (2026-06-22)

### Lemma 5B and Cap-Residue Route
- `lemma5b-final-scale-proof.md` — **L5B theorem-facing proof candidate** (final-scale form, 2026-06-20)
- `d3-bridge-harmful-middle.md` — **Theorem D3 formal skeleton** with sub-lemmas D3.1–D3.6 and Empty-$H_p$ Pivot (2026-06-22)
- `lemma5-cap-residue-sublemmas.md` — D1/D2/D3 proof-contract map
- `lemma5-cap-residue-core-spike.md` — Cap-3 algebra source ledger
- `lemma5-cap3-followon-spike.md` — **active Cap-3 working ledger** (round results through 2026-06-20)

### Step 4 History
- `step4-lemma5b-endpoint-separation-spike.md` — L5B blackboard source
- `step4-shifted-margin-proof-attempt.md` — historical derivation
- `step4-shifted-margin-falsification-spike.md` — falsification guide
- `step4-weighted-debt-barrier.md` — diagnostic weighted-debt identity

### Experimental / Diagnostic
- `hard-band-trajectory-scale-experiments.md` — hard-band scale experiments (diagnostic only)
- `step3-integer-itinerary-ab-mismatch-spike.md` — recurrence and AB lower-envelope bridge

### Working Data (run logs and outputs)
- `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.endpoints.csv` — 5480 D1 endpoint residuals
- `working_data/l5_cap3_d1_constraint_audit_accept_row1024_20260620.constraints.csv` — 196800 constraint margins
- `working_data/l5_cap3_d2_l5b_route_smoke_row1024_20260620.certificates.csv` — D2 L5B-route smoke
- `working_data/l5b_no_shield_budget_row233_B25_20260620.md` — L5B adjacent-certificate panel
- `working_data/l5b_no_shield_budget_row317_B46_20260620.md` — L5B adjacent-certificate panel
- `working_data/tnh_gen_d1_floor_tie_review_gpt55_20260620.md` — external D1 review (trace `667b4497ae1f488e95086d641feec578`)
- `working_data/tnh_gen_d1_endpoint_family_residual_review_gpt55_20260620.md` — D1 endpoint residual review (trace `a9aa1c567e5d4aad8eefae7ab29114cf`)
- `working_data/tnh_gen_v2_proof_cleanup_review_gpt55_20260620.md` — proof cleanup review (trace `1f2295f36206441081eed3c119d6432a`)
- `working_data/tnh_gen_l5b_cap3_bridge_gpt55_20260620.md` — L5B/Cap-3 bridge review (trace `a1da9e8376bd41769fff3e3aefa93641`)
- `working_data/tnh_gen_l5b_no_shield_gpt55_20260620.md` — no-shield algebra review (trace `b6f7c66935014580a44fd6ad43c903ce`)
- `working_data/d3_l5b_margin_audit_row1024_20260622.md` — D3 margin audit report (zero $H_p$ hits)
- `working_data/d3_l5b_margin_audit_row1024_20260622.csv` — D3 margin audit records
- `working_data/d3_l5b_margin_audit_row1024_20260622.certificates.csv` — D3 selector certificates
- `working_data/d3_l5b_margin_audit_row1024_20260622.endpoints.csv` — D3 endpoint audit
- `working_data/d3_l5b_endpoint_cross_product_row1024_20260622.md` — D3.3 same-coordinate endpoint identity audit
- `working_data/d3_l5b_margin_direct_frontier_row1024_20260622.md` — D3.3 direct upper-margin frontier
- `working_data/d3_empty_h_existing_data_summary_20260622.md` — Empty-$H_p$ pivot data summary
- `working_data/d3_empty_h_local_attempt_20260622.md` — Empty-$H_p$ local proof attempt
- `working_data/d3_empty_h_proof_attempt_20260622.md` — Empty-$H_p$ full proof attempt
- `working_data/tnh_gen_d3_integer_floor_l5b_gpt55_20260622.md` — D3 integer-floor / L5B band review (trace `6418d085c0534e608c144273697b802b`)
- `working_data/tnh_gen_d3_endpoint_identification_gpt55_20260622.md` — D3 endpoint identification review (trace `2c6c4da49bf748be833c58b8247bf541`)
- `working_data/tnh_gen_d3_empty_h_selector_gpt55_20260622.md` — Empty-$H_p$ selector review
- `working_data/tnh_gen_d3_empty_h_asymptotic_gpt55_20260622.md` — Empty-$H_p$ asymptotic review
- `working_data/tnh_gen_ga_ordering_hse_bridge_gpt55_20260622.md` — $G_A^-$ ordering / L1B HSE bridge review
- `working_data/ga_minus_ordering.md` — $G_A^-$ ordering probe data

### Tools
- `tools/probe_l5_adversarial_cap_residue.py` — adversarial cap-residue probe with D1/D2/L5B certificate producer (now exports D3/L5B margin fields)
- `tools/validate_l5_selector_certificates.py` — D1/D2 selector certificate validator
- `tools/probe_step4_low_residual_shield.py` — L5B adjacent-certificate probe (reports `successor_one_one`, `predecessor_zero_zero`, `singleton_suffix`)
- `tools/probe_ga_minus_ordering.py` — $G_A^-$ gap-vector ordering audit (empirical well-ordering check, $n \leq 30$)
- `tools/probe_l1b_hse_interval.py` — L1B high-suffix escape as one-variable interval certificate
- `tools/probe_local_ladder_small_words.py` — small-word local ladder enumeration (canonical necklaces, centered defect, $G_A^-$ envelope)
- `tests/test_probe_l5_adversarial_cap_residue.py`
- `tests/test_probe_step4_low_residual_shield.py`
- `tests/test_validate_l5_selector_certificates.py`
