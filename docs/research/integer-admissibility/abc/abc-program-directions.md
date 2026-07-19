# ABC Program Directions

Date: 2026-06-29; governing-status update 2026-07-18
Status: predecessor and module-specific ABC synthesis; superseded as the
governing IA architecture by the accepted resonant-extension framework

Related files:

- [`carry-lemma-f-explore.md`](./layer2/floor-phase-work/carry-lemma-f-explore.md)
- [`floor-phase-selector-work.md`](./layer2/floor-phase-work/floor-phase-selector-work.md)
- [`proof-outline-v4.md`](../selector-phase/proof-outline-v4.md)
- [`ab-layer0-work.md`](./layer0/ab-layer0-work.md)
- [`cycle-length-bound-standalone.md`](../../cycle-bounds/cycle-length-bound-standalone.md)

---

> **Scope note (2026-07-14).**  After the 2026-07-09 selection/coverage
> correction, this file records directions for the AB-derived ABC obstruction
> channel and possible extensions of it.  It is not a universal import from an
> arbitrary hypothetical cycle word.  The broader active directions are in
> [`../integer-admissibility-directions.md`](../integer-admissibility-directions.md),
> and [`../../priorities.md`](../../priorities.md) is the authoritative current
> queue.  The older general IAP directions are preserved in
> [`../archive/integer-admissability-program-directions.md`](../archive/integer-admissability-program-directions.md).
>
> **Notation repair (2026-07-17).** The selector harmful-middle interval is
> $\mathcal M_p$ and the distinct AB parent-anchor interval is $\mathcal A_p$.
> Earlier directions and work ledgers may use $H_p$ for either object.
>
> **Program reset (2026-07-18).**  The user accepted the resonant-extension
> localization/arithmetic/Archimedean framework as the governing IA
> architecture.  This file remains current provenance for the ABC module's
> proved and proposed local mechanisms, but its serial layer order and priority
> rankings are historical.  See
> [`../integer-admissibility-directions.md`](../integer-admissibility-directions.md).

---

## 0. Overview
The ABC program is the predecessor serial synthesis for the AB-derived
clearance/carry channel.

**ABC = Archimedean – Beatty – Carry.**

### Concentrated work band

Layer 0 / the canonical cycle-bound proof already excludes off-critical rows by
AB minimax floor collapse plus Barina's verified basin.  Write

$$
z=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3.
$$

In the AB-supported positive-$D$ strip, the Direct AB Envelope gives

$$
M(n,u)<\frac{z}{\varepsilon(n,u)}.
$$

With the Barina threshold $2^{71}$, every row satisfying

$$
\varepsilon(n,u)>\frac{z}{2^{71}}
$$

is discharged without selector, 2-adic carry, corridor, or Lemma F analysis.
Therefore the ABC program should concentrate on the remaining critical strip

$$
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
$$

Equivalently, any surviving large-$n$ row must satisfy

$$
0<n-u\log_2 3\le \frac{n-u}{2^{71}},
$$

so $u/n$ is extraordinarily close to $\log_3 2$ from below.  This is the
near-critical stress regime where AB/Sturmian factor exhaustion and carry-depth
obstructions become necessary.

A single finite parity word attempting to be a cycle must simultaneously satisfy:

```text
A  —  real Archimedean floor-window stability (AB minimax envelope),
B  —  Beatty/Sturmian support language constraint (gap alphabet, factor language),
C  —  2-adic carry admissibility (parity-cylinder singleton, corridor lift depth).
```

These three constraints are not independent: the same word must satisfy all three,
and the interaction between them is where the obstruction lives.

**Historical working interpretation** (after terminal-boundary / Lemma F work):

```text
A  identifies where harmful floor windows can occur.
B  determines the carry-transition language at those windows.
C  tests whether the actual integer carry can remain glued
   to the forced branch/corridor at the required 2-adic depth.

The obstruction: a formal forced branch/corridor always exists,
but the actual AB carry cannot maintain full-depth 2-adic alignment.
```

The most compact formulation of the central selector exclusion:

$$
\Lambda_p
=
\left[\left\lfloor\frac{3^{o_p}m_A+c_p}{2^{\ell_p}}\right\rfloor - 2^{-\ell_p}c_p\right]_{3^{o_p}}
\notin [0,W_p-1]
\quad\text{for every active phase }p,
$$

which is equivalent to $\tau_p \ge W_p$ (harmful window $\mathcal M_p = \varnothing$) at every
active phase.  The **selector lift gap** $\Delta_p = m_p - v_2(R_p + s_p D) > 0$
is the valuation-depth form of the same obstruction.

**Naming note.** The program was originally named "Archimedean–S-adic–Sturmian
selector space" with $S=\{2,3,\infty\}$.  The ABC label is shorter and closer to
the proof-facing structure; both names refer to the same program.

---

## 1. Core Mathematical Objects

### 1.A — Archimedean Stability Cell

Fix a row $(n,u)$ with positive denominator $D = 2^n - 3^u > 0$.  Let $w_A$ be
the AB minimax word with rational profile $X_A(t) = \rho_A(t)/D$, minimum
$m_A = \min_t X_A(t)$, and centered height $h_A(t) = X_A(t) - m_A$.

The **one-sided Archimedean defect** of a candidate word $w$:

$$
G_A^-(w)
=
\frac{1}{m_A}\max_t\bigl(h_A(t)-h_w(t)\bigr)_+.
$$

The **AB stability cell**:

$$
\mathcal{D}_{\mathrm{AB}}(f,C_{\mathrm{AB}})
=
\bigl\{w : m(w)\ge f\,m_A,\quad G_A^-(w)\le C_{\mathrm{AB}}/n\bigr\},
$$

with working values $f=0.15$, $C_{\mathrm{AB}}=10$.  Membership immediately implies
the per-step fence $X_t(w)\ge f\,m_A+h_A(t)-C_{\mathrm{AB}}\,m_A/n$ at every $t$.

The **pullback AB deficit**, which exposes the Archimedean–2-adic mismatch:

$$
\Theta_A(w,R;f,\sigma)
=
\max_t\frac{(f+h_A(t)/m_A-\sigma)m_A-q_t}{A_t^{\mathrm{hom}}}.
$$

$\Theta_A>0\Rightarrow E_{\mathrm{sh}}>0$, where $E_{\mathrm{sh}}$ is the
normalized return gap.  In a branch where an independent upper-scale bound
has forced lift zero, one also has $E_{\mathrm{sh}}=0$; Archimedean stability
then gives the contradiction.  A general lifted integer cycle is not excluded
by this template alone.

### 1.B — Beatty Support and Gap Word

The AB word is the balanced upper-mechanical sequence with support positions

$$
q_j = \lfloor j\,n/u \rfloor, \qquad j=0,\ldots,u-1,
$$

and gap word $\mathfrak g_j = q_{j+1} - q_j$.

**Slope regime.** In the positive-$D$ near-critical theorem regime ($u/n \approx
1/\log_2 3$ from above), every gap satisfies $\mathfrak g_j \in \{1,2\}$.  The gap alphabet
is binary; larger gaps cannot occur.

**Terminal index.** The terminal support position is $J$ defined by
$q_J < m \le q_{J+1}$, where $m = n - p^*$ is the required carry depth at the
floor-phase minimizer $p^*$.  The local gap context around $J$ — together with
the Ostrowski digits of $J$ — is the key input to the Lemma F automaton.

**Active phases.** An active phase $p \in T_{\mathrm{act}}$ is a valley step where
the AB rational orbit touches the floor envelope.  Active phases are the only ones
that generate nontrivial harmful windows in the C layer.  The conjecture (Target A)
is that they are exactly those phases whose Ostrowski expansion satisfies a bounded
carry condition relative to the AB valley profile.

### 1.C — Integer Shadow and Carry Formulation

For a rooted integer candidate with parity-cylinder residue $R \in [0,2^n)$, the
integer shadow $q_t$ evolves by the branch rule from $R$.  The **global shadow
identity** (SP-R5):

$$
X_t=q_t+A_t^{\mathrm{hom}}E_{\mathrm{sh}},
\qquad
A_t^{\mathrm{hom}}=\prod_{m<t}a_{w_m},
$$

where
$E_{\mathrm{sh}}=(T_w(R)-R)/(1-3^u/2^n)$ is the normalized return gap.
An integer cycle has $E_{\mathrm{sh}}=2^nk$ for some
$k\in\mathbb Z_{\ge0}$; it is lift zero only when an independent upper-scale
bound forces $k=0$.  In that lift-zero branch, the AB lower fence seeks to
force $E_{\mathrm{sh}}>0$.

**Low-entry and triangular address (SP-R1--SP-R3; historical L2A/L3).** The residue satisfies $R<2^B$ (low
entry) if and only if the triangular address bits $\ell_t=0$ for all $t\ge B$.
When this holds, the suffix shadow $q_t$ follows the ordinary accelerated branch
rule, and SP-R3 pins $q_B$ to a single residue class (then to an exact singleton when
$L > 2B$).

**Selector-cell.** For an active phase $p$, transport the suffix singleton to a
cap coordinate $Y_b$.  The segment data $(\ell_p, o_p, c_p)$ gives:

$$
q_p(Y_b)=\frac{2^{\ell_p}Y_b-c_p}{\Pi_p}, \qquad \Pi_p=3^{o_p},
$$
$$
\beta_p=\left\lfloor\frac{\Pi_p m_A+c_p}{2^{\ell_p}}\right\rfloor, \qquad
r_Q \equiv 2^{-\ell_p}c_p\pmod{\Pi_p}.
$$

The harmful middle $\mathcal M_p = [\alpha_p,\beta_p]\cap(r_Q+\Pi_p\mathbb{Z})$; $\mathcal M_p=\varnothing$ iff

$$
\tau_p = [\beta_p-r_Q]_{\Pi_p} \ge W_p = \beta_p-\alpha_p+1.
$$

### 1.ABC — Central Mixed Formula

The quantity $\Lambda_p$ defined in §0 satisfies $\Lambda_p = \tau_p$ (proved
identity).  The selector exclusion $\Lambda_p \notin [0,W_p-1]$ combines:

- $m_A$: Archimedean AB extremal scale (A leg),
- $c_p$: Sturmian segment / Beatty affine offset (B leg),
- $2^{\ell_p}$, $3^{o_p}$: 2-adic and 3-adic moduli (C leg),
- $\lfloor\cdot\rfloor$: Archimedean discretization.

The global selector gap $\mathrm{SelGap}_A(w)=\min_{p\in T_{\mathrm{act}}}(\tau_p-W_p)$;
target: $\mathrm{SelGap}_A(w)\ge 0$.

---

## 2. Layer Structure

### Layer 0 — Off-Critical / Cold Rows

Off-critical rows are already handled by the Direct AB Envelope in the canonical
cycle-bound proof.  With

$$
z=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3,
$$

the AB-supported positive-$D$ strip satisfies

$$
M(n,u)<\frac{z}{\varepsilon(n,u)}.
$$

Together with Barina's verification below $2^{71}$, this excludes every row with

$$
\varepsilon(n,u)>\frac{z}{2^{71}}.
$$

Thus Layer 0 is not the active bottleneck.  It provides the handoff boundary:
ABC work should focus on the remaining critical strip

$$
0<\varepsilon(n,u)\le\frac{z}{2^{71}}.
$$

Deliverable status: mostly discharged by `cycle-length-bound-standalone.md`; keep
`ab-layer0-work.md` as interpretation and notation alignment.

### Layer 1 — Pure AB/Beatty Geometry (B leg)

Study $w_A$, $h_A(t)$, $T_{\mathrm{act}}$ independently of integer admissibility.

Goals:
- Express $w_A$ as a mechanical/Sturmian word in row parameters.
- Classify $T_{\mathrm{act}}$ in Ostrowski coordinates.
- Relate the rho local ladder to majorization of binary gap vectors.
- Identify whether active phases lie at block boundaries, long gaps, or
  special carry return times.

Deliverable: AB active-phase theorem (Target B1 / Target A in old naming).

### Layer 1.5 — AB/Sturmian Foundation for Carry Exhaustion **(historical priority)**

The weakest point in the arbitrary-$n$ strengthening of Lemma F is not the
local carry obstruction but **exhaustion**: knowing exactly which
Beatty/Sturmian local states are possible for arbitrary rows.  This layer
answers that question.

The ideal deliverable is an interface contract:

```text
Layer 1  says what symbolic inputs are possible.
Layer C  says whether those inputs can remain integer-admissible.
```

**Deliverables:**

1. **AB support convention.** State how $w_A$ is normalized ($q_j=\lfloor jn/u\rfloor$
   phase convention); clarify rotation, reversal, complement symmetries.

2. **Gap alphabet.** Lemma: in the positive-$D$ theorem slope regime, every AB
   support gap satisfies $\mathfrak g_j \in \{1,2\}$.  Record the exact regime boundary.

3. **Local factor language.** For radius $r$, classify possible local gap factors
   $\mathfrak g_i\cdots \mathfrak g_{i+r-1}$ via the Sturmian factor theorem
   and Ostrowski generation.
   Deliverable: certified local factor language for the theorem slope window.

4. **Terminal factor language.** Classify local factors around $J$ (where
   $q_J < m \le q_{J+1}$) with descriptors $(d_0, J\bmod\beta\text{-period},
   \text{local slope, active flag})$.  **Highest-value Layer 1.5 item** — direct
   bridge to Lemma F.

5. **Active phase descriptors.** For each phase $p$, record: active/inactive,
   valley rank, local AB gap factor, Ostrowski digits of $p$, rotation coordinate,
   window/corridor type.

6. **Ostrowski descriptor schema.** Per relevant index: CF convergents of $n/u$,
   Ostrowski expansion, carry digits, return-time type, local Christoffel block.

### Layer 2 — 2-Adic Singleton Transducer (C leg)

Study the suffix map $s \mapsto r_2(s)$ and especially $r_2(s)\bmod 3^o$.  Build
a finite transducer for AB/near-AB suffixes.  Determine whether AB-like inputs
force modular avoidance in the output.

Deliverable: transducer avoidance theorem (Target D).

### Layer 3 — Selector-Gap / Corridor Analysis (A+B+C)

Study $\Lambda_p - W_p$ as the primary mixed invariant.  Compute across active
phases; search for exact symbolic formulas; separate structural positivity from
finite-front exceptions.

Upgrade: the terminal Lemma F work shows the relevant object is not just
$\Lambda_p - W_p$ but the **carry mismatch** $\Delta_i = \kappa_i - B_i$ against a
forced branch $B_i$, with full-boundary danger requiring $v_2(\Delta_i)\ge q_J-q_i$.
The key invariant is the **valuation deficit**:

$$
\operatorname{defect}_i = (q_J - q_i) - v_2(\Delta_i).
$$

For a true interval corridor $C_i$ (beyond the terminal zero/top boundary case),
define either $\operatorname{dist}_2(\kappa_i, C_i)$ or a family of branch mismatches
$\Delta_i^{(r)} = \kappa_i - B_i^{(r)}$.  The obstruction in all cases is
moving-depth failure: $v_2(\Delta_i) \not\ge \text{required phase depth}$.

Deliverable: selector-gap positivity / corridor lift gap (Target C).

### Layer 4 — S-Adic Target-Avoidance (adelic lift)

Embed each active phase in the S-adic solenoid $\mathbb{R}/\mathbb{Z}\times\mathbb{Z}_2\times\mathbb{Z}_3$,
define lifted point $\mathcal{P}_p$ and harmful target $\mathcal{H}_p$, and prove
$\mathcal{P}_p\notin\mathcal{H}_p$ for all sufficiently large theorem-regime rows.

This layer should be grounded in explicit finite carry/corridor objects before
abstracting; it is the right eventual conceptual language but should not be the
main engine yet.

Deliverable: S-adic target-avoidance theorem (Target E).

### Parallel Entrance Branch — AB-Relative Near-Equality Classification

The RLL program supplies a possible closure module for structured words, but
ABC still needs an entrance theorem that starts with an arbitrary word in a
theorem-scope row.  In canonical notation, let

```math
\rho_{\min}(w)=\min_j\rho_j(w),
\qquad
m(w)=\frac{\rho_{\min}(w)}{D},
```

and define the AB-relative losses

```math
\Delta_{\rho,\min}(w)
=
\rho_{\min}(w_A)-\rho_{\min}(w),
\qquad
\Delta_m(w)=m_A-m(w).
```

The ordinary floor-loss branch is

```math
\Delta_m(w)>\{m_A\}
\quad\Longrightarrow\quad
\lfloor m(w)\rfloor<\lfloor m_A\rfloor.
```

The residual set $0\le\Delta_m(w)\le\{m_A\}$ is the proposed entrance
domain.  The target is a near-equality classification into explicit
near-mechanical defect families, return/contact systems, imprimitive
quotients, terminal-full monodromy families, or a newly identified finite-state
class.  This target must not assume that small loss means small Hamming distance
from the distinguished AB root; existing survivor experiments already make
that coarse form implausible.

The broader candidate mechanism is a Green-response dichotomy.  Seek an exact
AB-relative defect response in which large response forces floor loss, while
anomalously small response forces cancellation identities and hence return
rigidity.  The terminal-full constant-slope Green kernel is evidence for the
second branch, not yet a general AB-relative response theorem.

Deliverable: an RLL entrance theorem, preceded by an exact near-equality census
on convergent/theorem-scope rows.  This is a parallel classification branch;
it does not replace the active Layer 2 parent-anchor clearance program.

---

## 3. Theorem Targets

All targets below are **Open**.

### Group B — Beatty Foundation

**Target B1 (AB support convention).** For row $(n,u)$ in the AB regime, the
minimax AB support is $q_j = \lfloor jn/u + \theta\rfloor$ for normalized phase
$\theta$, up to cyclic rotation.

**Target B2 (Gap alphabet).** In the positive-$D$ near-critical theorem regime,
every AB support gap satisfies $\mathfrak g_j \in \{1,2\}$.

**Target B3 (Bounded local factor).** For every fixed radius $r$, the AB local
factor language in the theorem slope window is generated by the finite Sturmian
factor set determined by the continued-fraction prefixes up to depth $r$.

**Target B4 (Terminal factor classification).** The terminal support condition
$q_J < m \le q_{J+1}$ restricts the local factor and phase data to a finite set
of Ostrowski classes — exactly those emitted by the terminal factor certificate.
This is the direct bridge to the Lemma F arbitrary-$n$ strengthening.

**Target B5 (Active phase classification).** Active phases are exactly the
rotation indices whose Ostrowski digits satisfy a bounded carry condition relative
to the AB valley profile:
$$
p \in T_{\mathrm{act}} \Longleftrightarrow \text{bounded carry in Ostrowski}(p).
$$

### Group C — Carry Obstruction

**Target C1 (Selector-gap positivity).** For all active phases in the theorem regime,
$\tau_p - W_p \ge 0$.  Stronger form:
$$
\tau_p - W_p = \text{positive carry term} + \text{finite-front error},
$$
with the carry term controlled by local AB/Ostrowski data.

**Target C2 (Selector lift gap conjecture).** For every theorem-scope row and
active AB phase $p$, every harmful candidate $s_p \in \mathcal M_p$ satisfies
$v_2(R_p + s_p D) < m_p$.  Stronger form: the valuation excess
$v_2(R_p + s_p D) - h_p \le B(\mathcal{O}(p))$ for a function of the local
symbolic state $\mathcal{O}(p)$, remaining far below $m_p - h_p$ outside a finite
front.  (See §4 for full formulation.)

**Target C3 (Forced corridor exit).** For every non-terminal phase, the
carry-corridor exit depth is bounded:
$$
v_2(\Delta_i) < q_J - q_i \quad\text{before the harmful lift completes.}
$$
The expected key question: does every nonterminal phase corridor exit faster than
the terminal boundary corridor?  If yes, Lemma F is the hardest local case.

**Target C4 (Transducer avoidance).** For AB-like suffixes $s$,
$r_2(s)\bmod 3^{o_p}\notin[\alpha_p,\beta_p]$ for every active phase $p$.

### Group ABC — Full Synthesis

**Target E (S-adic target-avoidance).** With lifted active-phase point
$\mathcal{P}_p\in\mathbb{R}/\mathbb{Z}\times\mathbb{Z}_2\times\mathbb{Z}_3$ and
harmful target $\mathcal{H}_p$:
$$
\mathcal{P}_p\notin\mathcal{H}_p
\quad\text{for all active phases in all sufficiently large theorem-regime rows.}
$$

### Group R — RLL Entrance And Green Response

**Target R1 (Exact AB-relative response).** Express $\Delta_m(w)$ as an exact
sum or Green pairing of directed defects from the AB mechanical word, with all
root-alignment and interaction terms explicit.

**Target R2 (Near-equality entrance theorem).** Classify every theorem-scope
word satisfying

```math
0\le\Delta_m(w)\le\{m_A\}
```

into a finite or theorem-controlled list of return/contact, quotient, and
affine-monodromy families.

**Target R3 (Structured closure import).** For every family emitted by R2,
either import a proved RLL closure result, prove the optimized distributed
Green inequality, or discharge the family by an independent integer-
admissibility obstruction.

**Status of R1–R3:** Open.  They formalize a possible entrance route from the
global AB layer to the existing RLL closure machinery.

---

## 4. Selector Lift Gap Framework

*Introduced 2026-06-27.*

For each active phase $p$, define core objects:

$$
W_p = \text{harmful window width}, \quad h_p \approx \lceil\log_2 W_p\rceil,
$$
$$
R_p = \text{phase AB remainder}, \quad s_p = \text{low-depth selector candidate},
$$
$$
m_p = n - p \quad(\text{required lift depth}).
$$

The **selector lift gap**:

$$
\boxed{\Delta_p := m_p - v_2(R_p + s_p D).}
$$

Target: $\Delta_p > 0$.  Candidate existence is cheap; long Hensel lift is the obstruction.

**Floor-phase model case** ($p=p^*$):

$$
R_{p^*}=r,\quad W_{p^*}=L,\quad m_{p^*}=m=n-p^*,
$$
$$
s_h=[-rD^{-1}]_{2^{h_0}},\quad h_0=\lceil\log_2 L\rceil,
$$
$$
\Delta_{p^*}=m-v_2(r+s_h D)>0.
$$

Empirically, candidate-present cases may lift several bits but remain far below
the required depth $m$.

**Conjectural general form.** Stronger than $\Delta_p > 0$: the excess lift depth

$$
v_2(R_p + s_p D) - h_p \;\le\; B(\mathcal{O}(p)),
$$

where $\mathcal{O}(p)$ is the local AB/Ostrowski symbolic state, bounded far below
$m_p - h_p$ outside a finite front.

The theoretical hierarchy:

```text
AB/Sturmian symbolic state O(p)
  -> harmful window W_p and depth h_p
  -> phase remainder R_p and candidate s_p
  -> lift depth v2(R_p + s_p D)
  -> selector lift gap Delta_p
```

---

## 5. Phase Atlas and Forced Corridor Program

*Introduced 2026-06-29.*

### 5.1 AB Floor-Loss Phase Atlas

For each phase $p$ define $m_p=n-p$, $M_p=2^{m_p}$, and identify the dangerous
residue or carry window $W_p$ for integer floor alignment.  The proposed
decomposition:

```text
Outer phases:      Archimedean floor loss dominates.
Middle phases:     formal harmful windows may exist, but carry-corridor preimages exit.
Terminal phase p*: corridor collapses to zero/top boundary branches; excluded by Lemma F.
```

Key question: is the terminal boundary obstruction the hardest local case, or do
some middle phases resist as strongly?

Report target: `--report ab-floor-loss-phase-atlas`, emitting per phase:

```text
n, u, p, phase_offset = p-p*, m = n-p,
window_width, window_location, archimedean_margin,
residue_eta, distance_to_window, hit_possible_archimedean,
hit_possible_2adic, carry_corridor_width, forced_branch_count,
max_corridor_persistence, loss_reason
```

Loss reasons: `archimedean_window_empty`, `archimedean_margin_too_large`,
`2adic_window_miss`, `carry_corridor_exits`, `terminal_boundary_repel`, `finite_front`.

### 5.2 Forced Corridor Generalization

The Lemma F terminal case uses exactly two forced branches (zero/top boundary
pair).  For general phases with internal harmful windows, the correct object is a
**forced corridor** — the preimage interval of the harmful window under the carry
recurrence — not just two branches.

For a corridor representative $B_i$, define $\Delta_i=\kappa_i-B_i$.  For an
interval corridor $C_i$, define $\operatorname{dist}_2(\kappa_i,C_i)$ or a family
$\Delta_i^{(r)}=\kappa_i-B_i^{(r)}$.  The expected obstruction in all cases:

$$
v_2(\Delta_i) \not\ge \text{required phase depth}.
$$

This makes Lemma F a model case of the general corridor program.

---

## 6. Lemma F as Local Model

The terminal-boundary Lemma F work supplies a precise local model of the ABC obstruction.

Known structure:

```text
1. Boundary danger forces formal branch agreement.
2. Formal branches exist locally; their existence is not the obstruction.
3. The actual carry must shadow the forced branch to growing 2-adic depth.
4. The mismatch Delta satisfies an exact cocycle.
5. Full-bad persistence is short in the certified automaton.
6. Clipped-bad persistence can be long; it is not the relevant danger.
7. The key distinction is moving-depth full badness, not fixed-modulus badness.
```

**Candidate general invariant:**

$$
\Phi_i = s_i - v_2(\Delta_i) + C(\text{local state}),
$$

where $C$ is a small correction depending on branch, gap, active flag, beta phase,
or residue class.  The sharpened research question:

```text
Is the selector/corridor lift gap governed by a corrected valuation-deficit law?
```

**Reusable diagnostic** for any selector/corridor problem:

```text
1. Identify the formal branch/corridor from the harmful Archimedean window.
2. Define actual-minus-forced mismatch Delta.
3. Define required depth s_i.
4. Track defect_i = s_i - v2(Delta_i).
5. Prove/certify that defect becomes positive before the harmful lift completes.
```

---

## 7. Interface Contract — B Layer to C Layer

For any row $(n,u)$ and phase/support index, Layer 1 (B leg) should provide:

| Field | Description |
|---|---|
| `row_id`, `n`, `u` | Row identifier |
| `slope_class` | Continued-fraction regime |
| `continued_fraction_prefix` | CF prefix to depth $r$ |
| `ostrowski_class` | Ostrowski digit class of index |
| `support_index j`, `q_j` | Beatty support position |
| `local_gap_factor radius r` | Gap word around $j$ |
| `terminal_flag`, `active_flag` | Phase classification |
| `phase_offset_from_p_star` | Offset from minimizer $p^*$ |
| `J_mod_beta_period` | Period class |
| `d0 = m - q_J` | Terminal offset |

Higher (C) layers append:

| Field | Description |
|---|---|
| `beta_mod_k`, `kappa_mod_k` | Carry modular data |
| `forced_branch_or_corridor_id` | Corridor label |
| `Delta_mod_k`, `v2_Delta` | 2-adic valuation of mismatch |
| `required_depth` | Depth for carry certificate |
| `defect`, `rank_or_exit_family` | Exit classification |

---

## 8. Reports to Build

| Report flag | Purpose |
|---|---|
| `ab-sturmian-foundation` | Per-row: word, support, gaps, slope, CF, Ostrowski, active, terminal |
| `ab-local-factor-language` | Local factor language by slope window and radius |
| `ab-terminal-factor-exhaustion` | Terminal factor language stabilization across increasing `max-n` |
| `ab-active-phase-support` | Per active phase: exact cap cell endpoints, transport params, local gap context |
| `ab-factor-carry-interface` | Map AB/Sturmian local factors to Lemma F bad-state families |
| `ab-floor-loss-phase-atlas` | Full phase decomposition: outer/middle/terminal loss reasons |
| `phase-carry-corridor-analysis` | Corridor width/persistence, exit depth/reason, branch count per phase |
| `ab-rho-near-equality-census` | Exact AB-relative loss, floor loss, return rank, primitivity, terminal-full class, orbit order, and optimized Green margin |

All reports use `--positive-d-only`.  For exploratory passes use `--entrance-stride 8`
or `16`; drop to `--entrance-stride 1` only for theorem-facing evidence on specific
families.

---

## 9. Historical ABC Priority Order

All priorities below are scoped to the Layer 0 survivor band

$$
0<n-u\log_2 3\le\frac{n-u}{2^{71}},
$$

unless explicitly stated otherwise.  Rows outside this band are cold/off-critical
and should be treated as already discharged by the Direct AB Envelope plus Barina
verification.

From most immediate to conceptually later:

1. **Layer 1.5 — AB/Sturmian foundation and terminal factor exhaustion** (Targets B3, B4).
   Build `ab-sturmian-foundation`, `ab-local-factor-language`, and
   `ab-terminal-factor-exhaustion` reports.  Cross-link terminal factor classes to
   Lemma F bad-state families.

2. **Lemma F obstruction family classification** — obstruction growth/stabilization
   across increasing `max-n`; family templates for bad nodes/edges.

3. **Phase atlas / forced corridor generalization** — `ab-floor-loss-phase-atlas`
   and `phase-carry-corridor-analysis` reports; determine whether nonterminal phases
   exit faster than the terminal case.

4. **Selector-gap positivity (Target C1)** and selector lift gap (Target C2) —
   full proof or certificate; requires Layer 1.5 interface to be stable.

5. **Targets B1, B5** (active-phase classification in Ostrowski) and **Target C4**
   (transducer avoidance).

6. **Target E (S-adic target-avoidance)** — conceptually the right eventual language;
   ground in concrete corridor objects first.

---

## 10. Direction Triage

### High value — continue

```
AB/Sturmian active-phase geometry and Ostrowski description
2-adic carry transducer for AB suffixes
Selector/corridor lift gap analysis and valuation-deficit dynamics
Finite-state certificates with proof-mining output
Beatty/Sturmian terminal-language exhaustion (main arbitrary-n bottleneck)
Near-bad / full-bad valuation-deficit dynamics
Forced-branch / forced-corridor analysis
Phase-atlas decomposition (outer / carry-corridor / terminal boundary loss)
S-adic target-avoidance model (conceptual; after corridor objects stabilize)
AB-relative near-equality census and RLL entrance-theorem classification
```

### Needs refinement

```
Selector gap Lambda_p - W_p:  still useful, but pair with lift depth and
  branch/corridor mismatch rather than treating as the sole obstruction.
Transducer r_2(s) mod 3^o:  still relevant for 3-adic formulation; the
  2-adic carry-depth version may be more directly proof-facing.
S-adic solenoid:  conceptually natural; ground in finite carry objects first.
```

### Lower priority / likely insufficient alone

```
Pure terminal gap-pattern enumeration without actual carry mismatch.
Pure beta-phase enumeration without carry mismatch.
Fixed low-modulus badness statistics without full-depth valuation threshold.
The naive prefix-branch residue R_i^B (collapses to Delta; tautological).
Synthetic complement generation (secondary to phase-atlas mechanics).
Raw Hamming distance, defect count, or centered range as a standalone
  near-equality classifier.
```
