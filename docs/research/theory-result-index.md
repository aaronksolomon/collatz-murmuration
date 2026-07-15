# Theory Result Index

Concise catalog of named lemmas and theorems across the research notes,
grouped by topic folder. This is an index, not a proof source — for full
derivations follow the file pointer in each entry.

Built in stages; see `TODO.md` ("Priority: P0 Theory-Result Index") for the
staging checklist and what remains. Results that live only in an `archive/`
subfolder are omitted by convention (treated as superseded/non-canonical)
unless a non-archived doc still actively relies on them.

## Status Taxonomy

- **Open** — stated, not yet proved, disproved, or certified.
- **Proved** — complete symbolic/logical argument.
- **Data-supported** — no counterexample found in computational search; not a proof.
- **Certified** — verified by an automated certificate/checker over a stated finite range (range given).
- **Falsified** — counterexample found / disproved.
- **Superseded** — replaced by a later cleaner/stronger statement; kept for provenance only.

---

## AB Minimax And Cycle Bounds

### Foundational Cycle Framework

`cycle-bounds/cycles.md`, citing Lagarias (1990).

- **Unique rational cycle per parity vector** — *Proved.* Every cyclic parity
  word $b$ of length $n$, one-count $u$, has a unique rational solution
  $x(b)=\rho(b)/D(n,u)$, $D=2^n-3^u\ne0$ (Lagarias 1990 Thm 2.1; rederived via
  the sparse cyclic matrix in `cycle-bounds/cyclic-matrix-lattice-program.md`).
- **Integer cycle criterion / one-root equivalence** — *Proved.* $x(b)$ is an
  integer cycle of ordinary $3x+1$ iff $D\mid\rho_k(b)$ for every rotation
  $k$; equivalently it is enough to check any one root, because the rooted
  recurrence and oddness of $D$ propagate divisibility around the cycle.
  The quotients $\rho_k(b)/D$ have the prescribed parities.  This is classical
  Lagarias rational-cycle infrastructure, not a new RLL result.

### Cyclic Matrix Lattice

`cycle-bounds/cyclic-matrix-lattice-program.md`.

- **Smith Normal Form Theorem** — *Proved.*
  $\operatorname{SNF}(A_b)=\operatorname{diag}(1,\ldots,1,|2^n-3^u|)$ for every
  nonempty cyclic parity word $b$; cokernel
  $\mathbb Z^n/A_b\mathbb Z^n\cong\mathbb Z/|2^n-3^u|\mathbb Z$. Confirms
  $D\mid\rho_k(b)$ is the complete integer-lattice obstruction. Regression-checked
  exhaustively through length 11 and by random sampling through length
  $10^6$ (computation supports but is not needed for the proof, which is exact).
- **Generalization to odd-multiplier $mx+k$ matrices** — *Open.* Three-step
  proof sketch given; not carried out.

### Constrained Canonical $\rho$ Families

`integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`.

- **Exact canonical rooted defect formula (R1)** — *Proved.* At the canonical
  AB-floor root,
  $F_r(g)=\sum_t\omega_t2^{-L_t}$ and
  $\Delta_{\mathrm{AB}}^{\mathrm{root}}
  =M_{u,z}-F_r=\sum_t\omega_t(1-2^{-L_t})$.
- **Separable defect convexity (R2)** — *Proved.* The formal rooted value is
  separable discrete convex in the defect heights, with
  $\Delta^2(\omega_t2^{-k})=\omega_t2^{-k-2}>0$; the corresponding rooted
  loss is separable discrete concave.
- **Weighted support bounds (R3)** — *Proved.* If $L_t\ge h$ on $I$, then
  $\Delta_{\mathrm{AB}}^{\mathrm{root}}
  \ge(1-2^{-h})\sum_{t\in I}\omega_t$.
- **Canonical rooted-loss congruence (R4)** — *Proved.* Integer admissibility is
  equivalent to
  $\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)
  \equiv M_{u,z}-D\pmod{2D}$.
  This uses the imported Lagarias/one-root criterion above; positive floor
  loss alone is not exclusion.
- **Injectivity of canonical rooted AB loss (R5)** — *Proved.* At fixed row, the
  loss determines $F_r/D$; deterministic rational parity dynamics then
  determine the rooted word.  The canonical loss spectrum is therefore a
  lossless encoding rather than a quotient by equal values.
- **Mechanical trough identity (F5)** — *Proved.*  The zero bridge is the
  lower-mechanical AB word at the trough root from the AB minimax mechanical
  equality case, so $M_{u,z}=\rho_{\min}(w_A)=Dm_A$.
- **Minimal-cycle primitive reduction (F6)** — *Proved.*  A parity word written
  at the least period of a cycle is primitive: if $w=v^k$, the affine maps
  $T_v$ and $T_v^k$ have the same unique fixed point, so the orbit already
  closes after $v$.
- **Legal maximum-rooted bridge bijection (R6)** — *Proved.*  With mechanical
  increments $a_t$, rooted gaps and bridges are inverse under
  $g_t=a_t+L_t-L_{t+1}$.  Legal maximum-rooted bridges are exactly the
  nonnegative integral endpoint-zero arrays satisfying
  $L_{t+1}\le L_t+a_t$.
- **Universal isolation and support walls (R7)** — *Proved.*  Every nonzero
  bridge has
  $\Delta_{\mathrm{AB}}^{\mathrm{root}}>3^{u-1}/4$ and
  $\Delta_{\mathrm{AB}}^{\mathrm{root}}/D
  >1/[12(\Lambda_{n,u}-1)]$; support $s$ satisfies
  $s<12(\Lambda_{n,u}-1)\Delta_{\mathrm{AB}}^{\mathrm{root}}/D$.  If
  $\Lambda_{n,u}-1<1/12$, the exact AB floor-preserving window contains only
  AB.
- **Laminar interval-token decomposition (R8)** — *Proved.*  The exact loss is
  $\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t$; the level sets are interval
  families whose tokens transfer one zero between their two AB boundaries.
- **Unrestricted rooted rank-one minimum (R9)** — *Proved.*  Among nonzero
  legal maximum-rooted bridges, the minimum loss is
  $\min_{a_{p-1}=1}\omega_p/2$ and is realized by a singleton bridge.
  R12 separately proves singleton primitivity; the canonical maximum-plateau
  tie-break remains a debt.
- **Scaling and band-depth laws (R10)** — *Proved.*  With
  $S_u(\Lambda_{n,u})
  =(\Lambda_{n,u}-1)/(\Lambda_{n,u}^{1/u}-1)$, the crude wall satisfies
  $1/(4S_u)\le G_0/m_A<1/(2S_u)$, hence $G_0/m_A\asymp1/u$ near criticality.
  At an admissible band
  $\Delta_{\mathrm{AB}}^{\mathrm{root}}/D=\alpha_{u,z}+2j$, support obeys
  $s<12(\Lambda_{n,u}-1)(\alpha_{u,z}+2j)$.
- **One-interval and two-token syndromes (R11)** — *Proved for legal
  maximum-rooted bridges.*  A unit interval $[p,q)$ is legal exactly when
  $a_{p-1}=1$, has loss $W[p,q)/2$, and has the exact modulus-$4D$
  admissibility syndrome.  Token-rank two consists exactly of two strictly
  disjoint level-one intervals or a level-two interval nested in a level-one
  interval; their losses and residue conditions are explicit.  Primitivity
  and the canonical plateau tie-break are not included.
- **Singleton primitivity (R12)** — *Proved.*  Every legal singleton bridge
  changes the periodic mechanical gap word by $-e_{p-1}+e_p$.  Any
  nontrivial repetition would make both the mechanical word and this signed
  defect periodic, contradicting its unique negative and positive entries.
  R13 separately resolves the canonical maximum-plateau tie-break.
- **Exact singleton canonicalization (R13)** — *Proved.*  If
  $d=\gcd(u,z)$ and $u_0=u/d$, all maximum-walk rerootings of a singleton are
  singleton phases in one class modulo $u_0$.  Their weights grow by
  $2^{(u+z)/d}/3^{u/d}>1$, so the minimum-$F$ canonical root is uniquely the
  final phase in that class.  Global canonical rank-one optimality remains
  open outside C2.
- **Canonical-loss census through $n=12$ (C1)** — *Certified exhaustive.* All
  $608$ necklaces in the $43$ positive-$D$ rows reconstruct exactly; the six
  admissibility hits are repetitions of the trivial all-one gap word, with no
  nontrivial hit.
- **Low-loss primitive templates through $n=18$ (C2)** — *Certified
  exhaustive.* The extended census covers $26{,}911$ necklaces in $99$
  positive-$D$ rows and has no nontrivial admissibility hit.  In all $26$
  audited IA AB-strip rows, the minimum positive primitive canonical loss is
  a single unit spike $L=e_p$, with exact loss
  $2^{p+\lfloor pz/u\rfloor-1}3^{u-1-p}$.  Universal rank-one optimality is
  now proved for unrestricted legal maximum-rooted bridges by R9, and
  singleton primitivity by R12; the canonical tie-break refinement remains
  Open.

### AB Minimax Theorem

`ab-minimax/ab-minimax-proof.md`.

- **AB Minimax Theorem** — *Proved.* On every row $v\le u<2v$, $D>0$, the
  balanced upper-mechanical $A/B$ necklace ($A=10$, $B=110$) maximizes
  $\min_i x_i(b)$ over all cyclic parity words of length $n$, one-count $u$.
- Supporting lemmas, all *Proved* and internal to this proof: Lemma 1
  (zero-runs of length $\ge2$ admit a strict-ascent move), Lemma 2 (one-runs
  of length $\ge3$ admit a strict-ascent move after zero-cleanup), Corollary 3
  (every minimax word reduces to an $A/B$ necklace), Lemma 4 (ceiling-root
  exists for any cyclic gap vector), Lemma 5 (the mechanical gap vector attains
  the ceiling arc-sum profile), Proposition 6 (sharp inner $A/B$ minimax).

### Finite Cycle-Length Bound

`cycle-bounds/cycle-length-bound-proof.md`.

- **Finite Cycle-Length Bound Theorem** — *Proved.* For every row $2\le n\le
  N=114{,}208{,}327{,}603$, $M(n,u(n))\le 2^{71}$, where $M(n,u)$ is the
  AB-row minimum coordinate.
- Lemma 1 (Direct AB Envelope) — *Proved.*
- Lemma 2 (Finite Best-Approximation Reduction) — *Proved.*
- Lemma 3 (Exact Continued-Fraction Certificate) — *Certified*, range:
  exact rational/continued-fraction arithmetic for $\lambda=\log_2 3$ ($m=40$
  atanh terms) certifying every top-row ratio $n/u(n)$ for $n\le N$, i.e. up to
  denominator $U=72{,}057{,}431{,}990$; reproduced in `collatz.cycle_bounds`
  and `tests/test_cycle_bounds.py`.
- Lemma 4 (Threshold Inequality) — *Proved.*

#### Lemma M — Monotonicity of AB Minimum in $u$
- **File**: cycle-bounds/cycle-length-bounds-reference.md §"Lemma M: Monotonicity in $u$" (original development); restated with clean proof in cycle-bounds/cycle-length-bound-standalone.md §2.2
- **Content**: For fixed $n\ge2$ and feasible odd-step counts $1\le u'<u\le u(n)$ with $D(n,u),D(n,u')>0$, the AB row-minimum coordinate satisfies $M(n,u')<M(n,u)$. Consequently it suffices to control the single top row $M(n,u(n))$ for each length $n$.
- **Status**: Proved
- **Note**: Proof by one-step induction: adding a 1-bit to any word strictly increases every cyclic numerator $\rho_k$ while strictly decreasing the denominator $D$, so every coordinate $x_k$ strictly increases, hence the minimum $M$ strictly increases. Imported into the cycle-length bound proof; also cross-referenced in `surveys/near-neutral-trajectories.md` (top-row reduction step).

- **Finite Cycle Exclusion Corollary** — *Proved*, conditional on the
  externally cited Barina (2025) verification below. No positive integer
  Collatz cycle other than $\{1,2\}$ can have length $\le N=114{,}208{,}327{,}603$.
- **H3 (external numerical verification)** — *Certified* (external), range:
  Barina (2025), all positive integers below $2^{71}$ verified to reach
  $\{1,2\}$.

### AB H2 Large-Row Hamming-2 Deficit

`ab-minimax/ab-h2-large-row-deficit-proof.md`.

- **Active Factorization Lemma** (every below-AB active minimizer lies on the
  factorized tail side, not the open bridge) — *Proved.*
- **Zero-Slack Template Monotonicity** (longer zero-slack bridge extensions
  exceed their primitive corridor) — *Proved.*
- **Edge-Tail Bound** ($K_{\text{edge}}\le3/4$, with a $\Lambda_0$-dependent
  lower bound) — *Proved.*
- **Positive-Slack Template Separation**, for strip $a/b\le1/2$, $b\ge4$
  (`1`, `101` branches closed unconditionally; `1011` branch closed when
  $R_0(5b+39)>75$) — *Proved*, conditional on the stated strip inequality.
- **Template-Cover Normal Form** (every near-edge exact Hamming-2 active
  certificate falls into one of 7 listed templates, or a finite small-$b$
  audit) — *Data-supported.* Certified by the audit tool
  `tools/probe_scale_cap_ab_h2_template_cover_audit.py` on the specific rows
  $(12,7),(16,10),(20,12),(23,14),(24,14),(27,17),(32,20),(40,24),(40,25)$,
  finding zero near-edge uncovered certificates; not proved exhaustive over
  all rows.
- **AB H2 Large-Row Deficit Theorem** (overall claim:
  $M(A)-M(B)\ge c/n$ for every Hamming-2 residual word covered by the
  template-cover normal form) — *Proved*, conditional on the (Data-supported)
  template-cover normal form above.

## Integer Admissibility Program — Floor-Phase / L1B / D1-D3

All entries below exclude `integer-admissibility/archive/`. Source files live
under `integer-admissibility/floor-phase-work/`, `lemma1-work/`, and
`d1-d3-work/` unless noted.

### Parity Cylinder And Closure Gap

`integer-admissibility/closure-gap-results.md`.

- **Finite Parity-Cylinder Theorem** — *Proved.* Every rooted word of length $n$ is realized by a unique residue class modulo $2^n$; the proof lifts one binary digit at a time, using the fact that the two candidate lifts have opposite next parities.
- **One-Step Modulus-Loss Identity** — *Proved.* For the canonical residues of consecutive rotations, $R_{j+1}\equiv C_{w_j}(R_j)\pmod{2^{n-1}}$; after one shortcut step only the inherited next $n-1$ parity constraints remain.
- **Carry Alphabet** — *Proved.* Writing $R_{j+1}=C_{w_j}(R_j)+\kappa_j2^{n-1}$ gives $\kappa_j\in\{0,1\}$ on a zero branch and $\kappa_j\in\{-2,-1,0,1\}$ on a one branch.
- **Periodic Closure-Gap Recurrence** — *Proved.* With $g_j=(R_j-X_j)/2^{n-1}$, $g_{j+1}=a_{w_j}g_j+\kappa_j$ and $g_{j+n}=g_j$. These are exact algebraic identities, not an exclusion theorem.

### Floor-Phase Normal Form Chain

`floor-phase-work/floor-phase-selector-work.md`.

- **Normal Form** ($H_{p^*}=\varnothing\iff T\ge L$, $T=[X+h]_M$) — *Proved.*
- **Top-Interval Reformulation** ($T<L\iff X\in[M-h,M-h+L-1]$) — *Proved.*
- **No-Wrap Lemma** ($X+h<M\Rightarrow T\ge L$) — *Proved.*
- **Beatty Formula for $X$** ($X$ odd, exact Beatty-support sum) — *Proved.*
- **Christoffel Recursion for $X$** — *Proved* (recursion only, not closure).
- **$D<M$ Criterion** — *Proved.*
- **Hensel One-Candidate Reduction** (at most one deficit candidate survives
  past depth $h_0$) — *Proved.*
- **Backward Deficit Ray** — *Proved.*
- **Forbidden Discrete-Log Set** — *Proved* (equivalence only, not avoidance).
- **LD/M Exclusion Lemma** — *Proved*, but *Superseded* in practical role:
  closes 0 of 9971 theorem-scope rows ($n\le10000$); retired as the primary
  route in favor of the Hensel-protection target below.
- **Sharp defect-Hensel one-bit conjecture** ($v_2(r+s_hD)=h_0$) —
  *Falsified*: $51.6\%$ of candidate-present rows have `first_lift_succeeds`.
- **Revised Hensel-protection target** ($s_h<L\Rightarrow v_2(r+s_hD)<m$) —
  *Certified*, range $n\le10000$ (9971 rows, zero violations); the stronger
  tight-lift slack-$\ge1$ statement is only *Certified* for $n\le147$ (all
  tight cases $m\le6$).

### Terminal Carry Rigidity And Lemma F

`floor-phase-work/terminal-carry-rigidity-proof-work.md`,
`lemma-f-automaton-summary.md`, `terminal-boundary-proof-draft.md`.

- **Lemma A** (signed-window equivalence,
  $H_{p^*}\ne\varnothing\iff\eta_m^\pm\in[-L+1,0]$) — *Proved.*
- **Lemma B** (terminal Beatty decomposition) — *Proved* (structural
  decomposition, not yet exclusion).
- **Lemma C** (exact prefix-carry transition over gap alphabet $\{1,2\}$) —
  *Proved.*
- **Lemma D** ($\sigma_J\notin\{-1,0\}$) — *Falsified* and *Superseded* by
  Lemma D.1: data shows extreme terminal carry is allowed.
- **Lemma D.1** (exact boundary-pair localization:
  $H_{p^*}\ne\varnothing\iff(\kappa_J=0\wedge a_J=0)\vee(\kappa_J=2^{d_0}-1\wedge
  c_J\le L-1)$ outside the finite front) — *Proved.*
- **Lemma E** (lower-residue transition: a boundary pair forces an all-zero or
  all-maximal appended block suffix) — *Proved.*
- **Boundary Lock Incompatibility Conjecture** — *Superseded* by the Boundary
  Branch Repulsion Conjecture (constructs the explicit forced branch rather
  than only excluding constant suffixes).
- **Boundary Branch Repulsion Conjecture** ($B_{\rm rep}\le12$) —
  *Data-supported*, later absorbed into the certified automaton/Lemma F
  treatment below rather than proved directly.
- **Automaton closure / bad-cycle realizability audit** — *Certified*, range
  $n\le5000$ and $n\le10000$ (`state_bits=12`): 0 realizable full-bad mismatch
  cycles among the 10 audited candidates at both scales.
- **Lemma F — Symbolic Finite-State Descent** — *Certified*, **not** Proved in
  closed form. Machine-checked descent certificate: `bad_scc_count=0`,
  `bad_cycle_count=0`, `max_rank=1`, `max_bad_path_q_span=4` ($\le12$), over
  terminal language `beatty-observed-factors`, range $n\in[4,10000]$,
  `state_bits=12`, `certificate_bound=12`. The ledger explicitly notes a
  closed-form human proof without the finite-state certificate remains a
  separate possible strengthening.
- **Terminal Boundary Exclusion Theorem** (positive-$D$ symbolic finite-state
  form: $H_{p^*}=\varnothing$ on the stated positive-$D$ theorem scope) —
  *Certified*, conditional on Lemma F's certificate, same range $n\le10000$.
  Negative-$D$/sign-transport rows are explicitly out of scope — *Open*.

### L5 Selector Separation

`floor-phase-work/l5-selector-separation-equivalence.md`.

- **Exact active-cell interval definition**
  ($I_p=[\alpha_p,\beta_p]\cap\mathbb Z$ from floor/cap/order/center bounds) —
  *Proved* as a definition / algebraic setup, not as a positivity theorem.
  For a fixed entrance $b$ and active phase $p$, transport to $b$ gives
  $(\ell_p,o_p,c_p)$ with $\Pi_p=3^{o_p}$ and
  $q_p(Q)=(2^{\ell_p}Q-c_p)/\Pi_p$. The cell is the set of integers $Q$
  satisfying:
  floor $q_p(Q)\ge f m_A$,
  cap $q_p(Q)\le m_A$,
  order $q_t(Q)\ge q_p(Q)$ for all comparison phases $t$,
  and center $q_t(Q)-q_p(Q)\ge h_t$ where
  $h_t=(x_t-m_A)-\varepsilon m_A$.
  Here $x_t$ is the AB fixed coordinate at cyclic phase $t$,
  $x_t=\rho_t/D$, $m_A=\min_t x_t$ is the AB row floor, and
  $\varepsilon=\text{centered\_gate}/n$ is row-scale only.
  The comparison phase set is the full cyclic phase set $t\in\{0,\dots,n-1\}$;
  no restricted subset is used in the constructor.  The segment data depends on
  both entrance and phase: $\ell_p=(b-p)\bmod n$, while $o_p$ and $c_p$ are the
  odd-count and affine offset of that cyclic segment.  For each comparison
  phase $t$, the shared affine coefficient is
  $A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t$ with
  $B_{p,t}=-c_t\Pi_p+c_p\Pi_t$; $A_{p,t}>0$ contributes a lower bound,
  $A_{p,t}<0$ contributes an upper bound, and $A_{p,t}=0$ is only a
  feasibility check.  The currently observed special role of phase $t=2$ in
  negative-selector cells is empirical, not a built-in anchor of the
  construction.
  Equivalently,
  $\alpha_p$ is the maximum of all lower bounds contributed by floor/order/center,
  and $\beta_p$ is the minimum of all upper bounds contributed by cap/order/center.
- **L5 Selector Separation Equivalence**
  ($H_p=\varnothing\iff\tau_p=[\beta_p-r_Q]_{3^{o_p}}\ge W_p$) — *Proved*
  (the algebraic reduction only).
- **Separation inequality $\tau_p\ge W_p$ itself** — *Open*: "no standard
  theorem appears to prove the required $O(m_A/n)$ separation directly";
  *Data-supported* only by small randomized-control smoke tests on 3 rows.

### L1B Branch Map

`lemma1-work/l1b-work.md` and related spikes; cross-checked against
`integer-admissibility/selector-phase/proof-outline-v4.md` (frozen after the 2026-07-09 scope correction).
Reuses the Floor-Phase Normal Form Chain and Lemma A–F machinery above inside
the L1B branch context.

- **L1B branch decomposition** (low-floor / large-defect / stable(HSE), HSE
  split into Case A/B) — *Proved* as an exact, exhaustive case split; the
  v4-frozen snapshot calls it a "structural scaffold, not a closed theorem"
  since the resulting branches are independently Open/Proved.
- **Low-floor branch** — *Certified* for $m_A<2^{71}$, i.e.
  $n\le114{,}208{,}327{,}603$ (Barina 2025 discharge); *Open* beyond.
- **Large-defect branch** — *Open.* No Hercher bridge, integer-supply route,
  or Barina discharge found; the discrepancy recurrence is the flagged tool.
- **HSE Case A / Local Shifted-Margin Lemma** (fixed constants
  $f=3/20,M=1/4,c_0=1/100,K=11/100,\gamma_0=53/200$) — *Proved* locally; the
  **D3 theorem-scope lift** (suffix length $N-B\ge2$, indexing, endpoint tie
  policy, no singleton leakage) remains *Open* bookkeeping debt.
- **HSE Case B = L5-main** — *Open*, confirmed by two independent reviews to
  be identical to the L5-main crux; a prefix-gap shortcut was shown not viable.
- **Cancellation Lemma** ($F(s,e)=0$ for same-word blocks) — *Proved.*
- **All-ones obstruction** (formal local blocker to a bounded-excursion proof)
  — *Open*: identified, not resolved.
- **Floor-phase probe**, 305 rows, $n\le300$ — *Data-supported*: zero
  violations for $n>35$, 3 violations at small $n\le35$.
- **Terminal-deficit-1 / asymptotic collapse claim** ("$L$ is not structural")
  — *Data-supported*: length-sweeps show monotone collapse, not a fixed-$L$
  theorem.
- **Shield-to-cap ledger**, $L=32$, 172 records across 3 rows — *Certified*
  over that exact dataset: 172/172 deficit-1, 160 terminal-absorber, 12
  positive-ridge, 0 in the hard "shield + no-ridge" branch.
- **"Terminal shield + no positive ridge" branch** — *Open*: a theorem
  obligation at the L1B–L5-main interface, not yet realized in any tested
  record.

### D1 / D3

`d1-d3-work/d1-work.md`, `d1-work.md`, `d1-d3-pivot-and-selector-crux.md`,
`d3-bridge-harmful-middle.md`.

- **Transport-collapse identity** ($(A_t+b_t)/a_t=\Omega$) — *Proved* (exact
  algebraic identity). `d1-work.md`
- **D1, theorem-scope $h_p=0$ case** (exact AB floor minimum as primary
  phase) — *Proved*; this is the case the v4-frozen snapshot calls "D1
  proved." `d1-work.md`
- **Normalized-height invariant**, general $h_p>0$ case
  ($h_i/a_i\ge h_p/a_p$) — *Open* as a proof; *Data-supported* over 965+
  tested entrance records (rows $(13,8)$–$(485,306)$, stress row
  $(1539,971)$), zero violations. `d1-work.md`
- **Harmless-tie lemma** ($h_i=0$ tie case) — *Proved.* `d1-work.md`
- **D2 selector trichotomy / empty-$H_p$ equivalence**
  ($H_p=\varnothing\iff\tau_p\ge W_p$) — *Proved* as an equivalence; the
  underlying **selector-alignment lemma** ($\tau_p\ge W_p$ universally) is
  *Open* ("no algebraic proof"), *Data-supported* on rows $89,1024,4096$
  (zero selector hits, large margins). `d1-d3-pivot-and-selector-crux.md`
- **D3 harmful-middle bridge skeleton (D3.1–D3.6)** — *Open* overall.
  **D3.5** (adjacent transition classification) — *Proved* locally, matching
  probe output. **D3.1, D3.2, D3.3, D3.6** — *Open*; the proposed D3.3
  endpoint-identity shortcut is *Falsified* on the row-$(1024,646)$ frontier
  (fails on 96/96 non-hit records, though those records are not themselves
  counterexamples to D3). `d3-bridge-harmful-middle.md`
- **Selector-separation equivalence** (restated cleanly) — *Proved.*
  `d1-d3-pivot-and-selector-crux.md`
- **Reduced-gap criterion**
  ($H_p=\varnothing\iff1\le\delta_p\le B_p-W_p$) — *Proved* (exact
  equivalence). **Empty-$H_p$ panels** (rows $89$: 6/6, $1024$: 128/128+15/15,
  $4096$: 96/96) — *Certified* over those exact panels: zero harmful-middle
  hits, slack $\ge873$–$3945$ bits. `d3-bridge-harmful-middle.md`

### Overall Status Snapshot

Per `integer-admissibility/selector-phase/proof-outline-v4.md`: the
floor-phase/terminal-carry chain down to Lemma F is the most complete
sub-program (*Certified* end-to-end through $n\le10000$, conditional on
accepting Lemma F's finite-state certificate as sufficient, rather than a
closed-form human proof). L1B's low-floor branch is *Certified* through the
Barina range; large-defect and HSE Case B (=L5-main) remain the open hard
core. D1 is proved only in the theorem-scope $h_p=0$ case. D3/L5B is a "local
proof candidate" with three of its six sub-lemmas (D3.1, D3.3, D3.6) still
open.

## Integer Admissibility Program — Lemma 5 / L5-Main

**Overall verdict:** L5-main — the central crux of the whole IAP — remains
*Open*. Every "closed" or "theorem-ready" result below is a local algebraic
identity or a conditional sub-lemma, not a proof that the full
selector-separation/positivity statement holds. Source files live under
`integer-admissibility/lemma5-work/` unless noted; `archive/` excluded.

### IAP Top-Level Structure

`integer-admissibility/selector-phase/proof-outline-v4.md`.

The outline uses a debt/lemma scheme (L1A, L1B, L2A, L2B, L3, L4A, L4B,
L5-fence, L5-main, L5B, L6, L7, plus named debts D1–D5), not a flat
"Lemma 1–5" numbering.

#### Main Theorem (Target)
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: For every parity word $b$ in the AB stability cell $\mathcal{D}_{\mathrm{AB}}(f,C_{\mathrm{AB}})$ of a positive-denominator row $(n,u)$ with $D=2^n-3^u>0$, there is no positive integer $x$ satisfying $T_b(x)=x$, for all $n$ sufficiently large.
- **Status**: Open

#### $u < v$ Sub-Case Discharge
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: For rows $(n,u)$ with $u < v$ (below the balanced strip $v \le u < 2v$), the AB minimax bound gives $m_A = \rho_{\min}(n,u)/D < 2^{71}$; Barina's certificate then discharges all positive integer cycles without IAP carry machinery.
- **Status**: Proved

#### L1A — AB Stability Cell Definition
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: The centered AB stability cell $\mathcal{D}_{\mathrm{AB}}(f,C_{\mathrm{AB}})=\{w:m(w)\ge f m_A,\;G_A^-(w)\le C_{\mathrm{AB}}/n\}$ (working values $f=0.15$, $C_{\mathrm{AB}}=10$) immediately implies the per-step global lower fence $X_t(w)\ge f m_A+h_A(t)-C_{\mathrm{AB}}m_A/n$ at every step $t$.
- **Status**: Proved
- **Note**: Exact definition and fence; no proof debt. This fence is the algebraic linchpin that restricts what the integer shadow orbit can do at every step simultaneously.

#### L2A — Triangular Address and Low Entry
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: For a rooted word $w$, the parity-cylinder least residue $R\in[0,2^n)$ has binary bits $\ell_t$ generated by the triangular recurrence $q_t=(3^{S_t}R^{<t}+A_t^{\text{pref}})/2^t$, $\ell_t\equiv w_t-q_t\pmod 2$; **$R<2^B$ if and only if $\ell_t=0$ for all $t\ge B$**, and when this holds the suffix shadow $q_t$ follows the shortcut Collatz branch rule $q_{t+1}=C_{w_t}(q_t)$ for $t\ge B$.
- **Status**: Proved
- **Note**: This is the key structural transition from the integer-supply approach to the IAP. It converts the question "does an integer supply a dangerous word?" into a geometric question about the zero-address suffix forcing displacement of the lower-envelope minimum away from the AB shadow phase. Exact proof in v4-frozen §3.2; verified by `tools/certify_integer_itinerary_shadow_identity.py`.

#### L2B — Asymptotic Low-Entry Supply
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: For every fixed linear cap $B(n)=\lfloor\alpha n\rfloor$ with $\alpha>0$, the AB minimax envelope combined with Baker's theorem on linear forms in logarithms gives $m_A<2^{B(n)}$ for all sufficiently large positive-denominator rows, forcing low entry ($R_j=X_j<2^B$) at the minimum root of any cycle candidate.
- **Status**: Proved
- **Note**: Asymptotically closed; an explicit finite-front debt remains (handled by D5/L7).

#### L3 — Suffix Residue / Singleton Branch
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: For a suffix word $s=w_B\cdots w_{N-1}$ of length $L=N-B$, the parity-cylinder entrance value is uniquely determined: $q_B\equiv r_2(s)\pmod{2^L}$ where $r_2(s)$ is the unique residue whose first $L$ accelerated parities equal $s$; when $L>2B$ and $R<2^B$, this upgrades to the exact singleton $q_B=r_2(s)$.
- **Status**: Proved
- **Note**: The singleton condition $L>2B$ is the "long suffix" hypothesis that pins the entrance to a single integer rather than a residue class. Proof by one-bit lifting.

#### L4A — Affine Suffix Identity
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: On a zero-address suffix ($\ell_t=0$ for $t\ge B$), both the rational fixed-point orbit $X_{B+t}$ and the integer shadow $q_{B+t}$ follow the same branch maps; their difference propagates as $X_{B+t}-q_{B+t}=P_t(X_B-q_B)$ where $P_t=3^{S_t}/2^t$.
- **Status**: Proved
- **Note**: Exact; verified with zero residuals by `tools/certify_integer_itinerary_shadow_identity.py`. Consequence: the rational/integer gap is purely multiplicative on the zero-address suffix.

#### L4B — Global Shadow Identity and Cycle-Lift Corollary
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: $X_t=q_t+A_t E$ for all $t$, where $E=(T_w(R)-R)/\delta$ is the normalized return gap and $A_t=\prod_{m<t}a_{w_m}$; the cycle-lift corollary gives $X_j=R_j+2^n k_j$ at every root $j$, so if $0<X_j<2^B\le 2^n$ then $k_j=0$ and low entry $R_j=X_j<2^B$ follows.
- **Status**: Proved
- **Note**: Exact; verified with zero residuals by `tools/certify_integer_itinerary_shadow_identity.py`. This corollary is what makes low-entry a consequence of a small cycle floor rather than an assumption.

#### L5-Fence — Pullback Fence
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: Under the stability cell hypothesis, $E\ge\Theta_{\mathrm{all}}(f,\sigma)$ where $\sigma=C_{\mathrm{AB}}/n$ is the defect tolerance and $\Theta_{\mathrm{all}}$ is an explicit positive function of $f$, $\sigma$, and the suffix profile; i.e., the normalized return gap is bounded below by a computable positive threshold.
- **Status**: Proved
- **Note**: Exact algebraic consequence of L4A/L4B plus the stability cell fence. The debt is proving $\Theta_{\mathrm{all}}>0$ in the worst-case active cell — that is L5-main (D4, Open).

#### L6 — Witness Implies Centered Damage
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: If $m(w)\ge f m_A$ and $X_t(w)\le(f+h_A(t)/m_A-\eta)m_A$ for some $t$ and $\eta>0$, then $G_A^-(w)\ge\eta$; i.e., any step-wise undershoot of the AB height profile by $\eta$ translates to a centered defect of at least $\eta$.
- **Status**: Proved
- **Note**: Exact elementary inequality; converts any step-wise witness into a centered AB-envelope damage bound, creating a contradiction with the stability cell hypothesis for all $n>C_{\mathrm{AB}}/\eta$.

#### L7 — AB Stability Contradiction
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md
- **Content**: Given $\Theta_{\mathrm{all}}>0$ (L5-main, D4), the return gap $E\ge\Theta_{\mathrm{all}}>0$ contradicts the near-return condition for large rows; for $n>n_0=217{,}932{,}343{,}849$ this contradiction closes the cycle exclusion.
- **Status**: Proved (formally, conditional on D1–D4 being closed; L7 constants and finite-front closure are computed via D5)
- **Note**: *Certified* for the finite-front threshold $n_0=217{,}932{,}343{,}849$ (D5, 2026-06-25). The conditional form "L7 is proved once D4 closes" is the v4-frozen characterization.

#### E1–E7 Exact Lemmas
- **File**: integer-admissibility/archive/integer-admissibility-exact-lemmas.md
- **Content**: Seven exact algebraic lemmas (triangular address, zero-tail itinerary, suffix residue, affine suffix, global shadow with cycle-lift corollary, pullback fence, witness-damage) that were the original compact statement of the IAP structural backbone.
- **Status**: Superseded
- **Note**: Notational pointer still used in v4-frozen, but source file is archived. The individual results above (L2A, L3, L4A, L4B, L5-fence, L6) are the current canonical statements.

#### L2B Low-Entry Supply (Proved)
- **File**: integer-admissibility/selector-phase/proof-outline-v4.md §4
- **Content**: For any fixed linear cap $B(n)=\lfloor\alpha n\rfloor$, the AB minimax envelope gives $m_A<2^B$ for all sufficiently large rows, so every cycle candidate has low entry; an explicit finite-front debt remains.
- **Status**: Proved
- **Note**: Asymptotically closed using Baker's theorem (linear forms in logarithms) applied to the positive-denominator row constraint. This is what replaced the original integer-supply Lemmas A–E as the mechanism for routing all large cycles to the low-entry branch.

### Certificate Levels (Program Framework)

`integer-admissability-program-directions.md`. This is a structural framework,
not itself a theorem.

- **Level 0** (row metadata) — descriptive only, no exclusion claim.
- **Level 1** (cold-row discharge: AB minimax + Barina, $m_A<2^{71}$) —
  *Certified*, the only currently theorem-backed discharge mechanism, valid
  through $n\le114{,}208{,}327{,}603$.
- **Level 2** (hot-row probe) — diagnostic only; always concludes
  inconclusive unless every branch is independently certified.
- **Level 3** (partial hot-row certificate) — *Open* in general; some
  branches certified per row, others explicitly open.
- **Level 4** (full hot-row exclusion certificate, subcertificates R0–R10) —
  *Open*; long-term target, none achieved yet.
- **Hot/cold row criterion** — *Certified* as a discharge mechanism for cold
  rows. First post-Hercher hot row: $(n,u)=(217{,}976{,}794{,}617,
  137{,}528{,}045{,}312)$.

### Cap-Residue Sublemma Split

`lemma5-cap-residue-sublemmas.md`.

- **L5-Cap-1** (Legal Fiber Normalization) — *Open* (assessed low difficulty,
  not yet proved from theorem constants).
- **L5-Cap-2** (Cap Endpoint Dominance) — *Open* in general; the equivalent
  D1 floor-feasibility reformulation is *Certified* only on a selected
  finite frontier, e.g. row $(1024,646)$, $B=24,C=8$ (96 rows, 5480
  endpoints, 0 negative margins) — not the theorem-wide statement.
- **L5-Cap-3** (Dyadic Cap-Residue Gap, $P_p>0$ no-wrap) — *Open*, the hard
  core. *Data-supported*: 0 hits across rows $(89,56),(145,91),(1024,646),
  (4096,2584)$ and prefix-stress sweeps (best stress $\log_2(\delta/W)=7.10$).

### Cap-3 / Harmful-Middle Selector Reduction

`lemma5-cap-residue-core-spike.md`, `lemma5-cap3-followon-spike.md`. The
current most-developed route.

- **Cap3-Sign Identity** ($Q_b>\beta_p\iff P_p>0\iff q_p(Q_b)>m_A$) —
  *Proved* (elementary algebra, conditional on $D>0$ transport convention).
- **Cap3-Singleton Range** — *Proved* (elementary algebra, conditional on
  stated one-window hypotheses).
- **P-side interval certificate**
  ($1\le[P_p]_{d_pM}\le(M-W_p)d_p$) — *Proved* as an equivalence to Cap-3,
  but the underlying positivity/no-wrap claim itself is only
  *Data-supported* (0 failures on sampled frontier records at rows 1024/4096).
- **Harmful-middle set $H_p=\varnothing$** — *Open*, demoted from an earlier
  over-strong claim in the same files (*Superseded*). *Data-supported* only:
  zero uncertified-bad-$H$ hits on all scored active-cap records tested.
- **D2 Selector Trichotomy** (finite-exception $\vee$ fixed-centered-damage
  $\vee$ L5B-upper-gate) — *Open*; "remains open until the proof shows that
  all theorem-scope hits are routed."

### L5B Local No-Shield / Final-Scale Lemma

`lemma5b-final-scale-proof.md`. Despite the filename, this proves a narrow
local sub-statement, not full L5B or L5-main.

- **L5B Local No-Shield Adjacency Lemma**
  ($r_i<K\Rightarrow S_M\ge K+\gamma_0$) — *Proved*, for the suffix class with
  $N-B\ge2$ and stated transition-table hypotheses, fixed constants
  $f=3/20,M=1/4,c_0=1/100$; independently confirmed by two external algebra
  reviews.
- **High-Endpoint Branch** ($r_i\ge K\Rightarrow G_A^-(w)\ge c_0$) —
  *Proved* (direct from the witness-damage lemma, conditional).
- **D3 Cap-3 Bridge** (connecting Cap-3 harmful-middle hits to this L5B
  class) — *Open.*

### Global Pullback Positivity

`lemma5-global-pullback-positivity.md`.

- **$\Theta_{\text{all}}(f,C_{\text{AB}}/n)>0$** (L5-main positivity target)
  — *Open*, the central unproved statement restated.
- **Forbidden Entrance Cell / Pinned Order / Strip-Avoidance dichotomy** —
  *Open*, reformulations only. *Data-supported* on parent-separation samples
  (rows 89/145/233, 0 counterexamples among thousands of intervals), but the
  sampled records are explicitly flagged wrong-scale
  (`scale_gate_pass=false` on all), so this does not yet stress-test the
  actual theorem branch.
- **Middle-band gap** ($M<s_J\le U$) — *Open*, not discharged by either
  branch.

### Two-Contact Program

`lemma5-two-contact-phase-program.md`. Exploratory/diagnostic, deprioritized
relative to Cap-3.

- **Two-Contact Elimination identity** ($\Xi_{i,j}$ cancels the singleton
  phase) — *Proved* (pure algebra).
- **Contact Generation Lemma** — *Open*, proposed target only, no proof
  attempted.

### Positive Reset Bridge

`lemma5-positive-reset-bridge.md`.

- **Negative-Reset Exit Lemma** ($G_A^-(w)>2/3-K_\Delta/n$) — *Proved*
  (conditional algebra).
- **Positive-Reset Shield identity** — *Proved* as algebra, but has the
  wrong sign for centered damage; overall bridge remains *Open*.
- **Positive-Reset Bridge Target** — *Open*; weakly *Data-supported* (no
  counterexamples on rows 1024/4096, but none of the sampled records are
  actual cap members, so the true L5 bad window is untested).

### Other Open Tracks (IAP Directions)

`integer-admissability-program-directions.md`.

- **Selector Lift Gap Conjecture** ($\Delta_p>0$, 2-adic/Hensel reframing of
  L5-main) — *Open.*
- **Phase Mismatch Principle** (AB/Sturmian real phase vs. 2-adic integer
  itinerary phase align only shallowly) — *Open*, heuristic framing with 5
  candidate invariants, all *Open*.
- **Track 2b: Rho-Local Ladder Rigidity** ($G:=A_q-2A_r>0$ for nonbalanced
  gap necklaces, 5 priority sub-lemmas) — *Open*, not yet integrated into the
  main certificate path.

### Overall L5-Main Status

`lemma5-crux-ledger.md`, an external-review snapshot.

- **L5-main selector-separation inequality**
  ($[\beta_p-r_Q]_{3^{o_p}}\ge W_p$ for every theorem-scope cell) — *Open.*
  Framed as possibly having "reached an integer lattice-alignment wall"; 8
  known approaches surveyed, none closed.
- **Raw parity/Sturmian common-factor route** — *Falsified.*
- High-row diagnostic data (rows up to $(301994,190537)$) — *Data-supported*
  only; explicitly not proof-facing.

### Bottom Line

Combining this stage with Stage 2: the floor-phase/L1B/D1/D3 chain is solid
down to a *Certified* (not closed-form *Proved*) Lemma F, and the cold-row
discharge mechanism is *Certified* through $n\le114{,}208{,}327{,}603$. The
hot-row / L5-main selector-separation problem — the actual remaining barrier
to a full IAP theorem — is *Open*, with strong zero-counterexample data
support across many rows but no derivation from first principles in any
reviewed file.

## Rho Cascade And Hercher

### Rho-Cascade: Fixed-Row Exact Formulas

#### Rooted Fixed-Row Extrema Theorem
- **File**: rho-cascade/rho-dyadic-affine-cascade.md, rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: For leading-one words in fixed row $(n,u)$, the rooted minimum $\rho_{\min}(n,u)=3^u-2^u$ is attained by $1^u 0^{n-u}$, and the rooted maximum $\rho_{\max}(n,u)=3^{u-1}+2^{n-u+1}(3^{u-1}-2^{u-1})$ is attained by $1\cdot 0^{n-u}\cdot 1^{u-1}$.
- **Status**: Proved

#### Adjacent-Swap Rooted Monotonicity
- **File**: rho-cascade/rho-dyadic-affine-cascade.md
- **Content**: An adjacent $01\to 10$ swap at positions $i,i+1$ changes the rooted cyclic numerator by $-2^i 3^r$ (where $r$ is the one-count strictly to the right), so moving a one-bit left strictly decreases rooted $\rho$ and moving it right strictly increases it.
- **Status**: Proved

#### AP Singleton Theorem
- **File**: rho-cascade/rho-cf-spectrum-probe-survey.md
- **Content**: For an arithmetic-progression singleton $\{a,a+2,\ldots,a+2(u-1)\}$ in row $(n,u)$, $\rho_{\text{AP}}(a)=2^a(4^u-3^u)$; in particular when $n=2u$, $4^u-3^u=D$ so every AP-singleton word in a row $(2u,u)$ is a cycle word.
- **Status**: Proved

### Rho-Cascade: Dyadic Affine Cascade Structure

#### $G_k$ Martingale Theorem
- **File**: rho-cascade/rho-dyadic-affine-cascade.md
- **Content**: The mean-normalized layer variable $G_k=F_k/(4/3)^k$, where $F_k=(2^{n+3}-\rho)/3^u$, is an exact martingale under fair dyadic branching: $E[G_{k+1}\mid G_k]=G_k$ with constant layer mean $E[G_k]=5$.
- **Status**: Proved

#### Variance Recurrence
- **File**: rho-cascade/rho-dyadic-affine-cascade.md
- **Content**: The centered layer variance satisfies the exact recurrence $V_{k+1}=\tfrac{5}{4}V_k+d_k^2$ where $d_k=\tfrac{5}{2}+\tfrac{1}{3(4/3)^{k+1}}$; every centered moment $m_r(k)$ satisfies a closed polynomial recurrence in lower moments.
- **Status**: Proved

#### Walsh Scale-Energy Closed Forms
- **File**: rho-cascade/rho-dyadic-affine-cascade.md
- **Content**: The low Walsh block satisfies $W_k^{\text{low}}[0]=5(8/3)^k$, the high-block $j=0$ component satisfies $W_k^{\text{high}}[0]=\tfrac{20}{3}(8/3)^{k-1}+\tfrac{2^k}{3}$ for $k\ge 1$, and the high-to-low ratio converges to $1/2$ from above.
- **Status**: Proved

### Rho-Cascade: Local Ladder

#### Centered-Walk Endpoint Theorem (AB Global Maximum)
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: For any fixed row $(n,u)$, the root $r$ with $S_r=\max S$ gives $R(g)\le H(u,z)=\sum_{t=0}^{u-1}2^{t+\lfloor tz/u\rfloor}3^{u-1-t}$, with equality at the lower mechanical / Christoffel gap word.
- **Status**: Proved
- **Note**: This is the AB minimax theorem recast as an endpoint statement; the local-ladder conjecture is the separate claim that it is reachable by unit transfers from any nonbalanced word.

#### Oriented Transfer Lemma
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: When a unit is transferred from gap $g_q$ to $g_{q-1}$, the rooted value $F_q$ becomes $B+(F_q-B)/2$ while every other $F_i$ strictly increases; the transfer strictly increases $R(g)$ if and only if $A_q(g)>2\min_i A_i(g)$.
- **Status**: Proved

#### Zero-Return Structural Lemma
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: If $\Delta_t=P_q(t)-P_r(t)\le 1$ for every $1\le t<u$ (no surplus height), then the gap necklace $g$ is cyclically balanced.
- **Status**: Proved

#### Zero-Free Profile Lemma
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: For any extremal pair $q\in\arg\min S$, $r\in\arg\max S$: if $\Delta_t\ge 1$ for every $1\le t<u$ and $g$ is nonbalanced, then $A_q-2A_r>0$.
- **Status**: Proved

#### Tight-Corridor Lemma
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: If a resonant loss occurs at length $mU$ ($\Delta_{mU}=0$) and $\Delta_{mU+s}=1$ for every $1\le s<U$, then the $q$-corridor after $q+mU$ is upper mechanical and the $r$-corridor is lower mechanical.
- **Status**: Proved

#### Exact Zero-Shift Tail Identity
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: For a zero return $a$ ($\Delta_a=0$), $A_{q+a}-2A_{r+a}=3^{u-1}x_a$ where $x_a=T_a/W_a$ is the normalized zero-tail height.
- **Status**: Proved

#### Zero-Return Weight Exactness
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: At any zero return $t=a_j$, the weight satisfies $W_{a_j}=\beta_j W_0=\lambda^{a_j/u}\cdot 3^{u-1}$ exactly, with no corridor deviation from the geometric form.
- **Status**: Proved

#### Antisymmetry Closure ($\ell=2$, Symmetric Case)
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: For an extremal pair with $r\equiv q+a_1\pmod{u}$ and $u=2a_1$, if $H_{a_1}=0$ then $H_s=0$ for all $s$, forcing $g$ to be cyclically balanced; no nonbalanced necklace with a symmetric $\ell=2$ configuration can have a plateau-optimized extremal pair with exactly one interior zero return.
- **Status**: Proved

#### Exact Period-Lift Formula
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: For a $d$-fold repetition $g=h^d$ of a primitive block $h$, $a_q(g)-2a_r(g)=G(a_q(h)-2a_r(h))-(G-1)$ where $G=1+\lambda_0+\cdots+\lambda_0^{d-1}$ and $\lambda_0=2^{U+Z}/3^U$; the lifted slack is positive whenever $a_q(h)-2a_r(h)>(G-1)/G$.
- **Status**: Proved

#### Primitive Row Slack Theorem (Local Ladder — Primitive Case)
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: In every primitive positive-multiplier row ($\gcd(u,z)=1$), for any nonbalanced necklace $g$ and centered-walk extremal pair $(q,r)$, $A_q>2A_r\ge 2\min_i A_i$, so the oriented transfer at $q$ strictly increases $R(g)$.
- **Status**: Proved

#### Local Ladder Conjecture
- **File**: rho-local-ladder/rho-local-ladder-results-v3.md
- **Content**: Every primitive, mixed, nonbalanced gap necklace $g$ in a
  positive-multiplier row admits an oriented adjacent unit transfer $g'$ such
  that $R(g')>R(g)$; the balanced Christoffel/AB necklace is the unique global
  endpoint.
- **Status**: Open
- **Note**: The current theorem-facing formulation is for primitive, mixed,
  nonbalanced words.  Coprime rows, zero-free cases, terminal-full $N=2$, and
  the known $N=4$ exceptional family are closed.  General mixed zero-return
  repayment remains open.  RLL is fixed-row structural geometry inside IA,
  not an admissibility-preserving mutation path.

#### Exact Terminal-Full Height Repayment
- **File**: rho-local-ladder/rho-local-ladder-results-v3.md (R31)
- **Content**: In terminal-full geometry,
  $(A_q-2A_r)/B=\sum_{\Delta_t=2}\theta^t2^{h_t-1}
  -\sum_{\Delta_t=0,\,0<t<u}\theta^t$.
- **Status**: Proved

#### Common Baseline-Tail Kernel
- **File**: rho-local-ladder/rho-local-ladder-results-v3.md (R32)
- **Content**: Column-floor $m$-periodicity and $\tau=md$ make every aligned
  $\tau$-block share one baseline tail, so
  $C_j=\sum_t\kappa_t2^{-h_{j,t}}$ for a block-independent positive kernel
  $\kappa$.
- **Status**: Proved

#### Orbit-Density / $\Gamma$ Criterion
- **File**: rho-local-ladder/rho-local-ladder-results-v3.md (R33)
- **Content**: If a terminal-full $\tau$-orbit contains $p$ active phases,
  then $H=2p/N$ and
  $\Gamma>0\Longleftrightarrow2p+d\log_2\lambda>N$.
- **Status**: Proved

#### Optimized Distributed Green Margin
- **File**: rho-local-ladder/rho-local-ladder-results-v3.md (E2)
- **Content**: The plateau-optimized implication
  $\Gamma_j>0\Rightarrow\mathcal R_j>\Theta(a,H,N)$ is the current
  monodromy sign target; raw predecessor dominance is too strong.
- **Status**: Data-supported
- **Note**: Held on all $150/150$ optimized $\Gamma$-positive edges in the
  audited rational abstract selector panel.  The panel is a geometry audit,
  not a census of legal integer gap words.

#### Surplus Gap Inequality (Telescoping Form)
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: After telescoping the normalized affine recurrence, positivity of $A_q-2A_r$ is equivalent to $\sum_{j=0}^{\ell-1}\beta_j n_j>\sum_{j=1}^{\ell-1}\beta_j$ where $\beta_j=\lambda^{a_j/u}$ and $n_j\ge 0$ measures interval non-tightness; the equivalence is proved, but the positivity of the excess is Open.
- **Status**: Open
- **Note**: This is the final unresolved inequality needed to close the nonprimitive local-ladder conjecture.

#### Minimum Primitive Slack Conjecture
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md (local-ladder-plain-english.md)
- **Content**: For every nonbalanced positive-row primitive block $(U,Z)$ with $\gcd(U,Z)=1$, the minimum normalized slack satisfies $a_q(h)-2a_r(h)\ge\lambda_0=2^{U+Z}/3^U>1$, with minimum achieved by the near-Christoffel one-surplus family.
- **Status**: Open
- **Note**: Data-supported for all Beatty-row family members checked including $(3,2),(5,3),(8,5),(13,8)$. Proving this closes the period-lift direction of the nonprimitive case.

#### Zero-Return Chain Lemma (Candidate)
- **File**: rho-local-ladder/rho-local-ladder-proof-work.md
- **Content**: For a nonbalanced necklace with plateau-optimized extremal pair, every complete zero-return chain has weighted chain excess $x_0=\sum_{j=0}^{\ell-1}\beta_j e_j>0$; equality forces all intervals to be tight mechanical corridors and phase alignment forces the balanced necklace.
- **Status**: Open

#### Repayment-Chain Lemma (Candidate)
- **File**: rho-local-ladder/rho-local-ladder-proof-targets-20260624.md
- **Content**: Every negative zero-return block $E_m<0$ is repaid within a bounded forward chain $\sum_{k=m}^{m+L}E_k\ge 0$, or the chain structure forces the necklace to be periodic (balanced), which is excluded.
- **Status**: Open
- **Note**: Data-supported for all tested rows through $u+z\le 18$. The per-block form $E_m\ge 0$ is **Falsified**: a counterexample exists at $(U,Z,d)=(3,2,4)$.

#### Orbit Infeasibility Lemma (Candidate — Problem 1)
- **File**: rho-local-ladder/rho-local-ladder-proof-targets-20260624.md
- **Content**: For the dipole coboundary in all-inner-ones necklaces, if $\text{cum}[j^*]\ge 2$ for some $j^*$, then for every shift $h$ some $h$-orbit has cumulative $c$-range $>1$.
- **Status**: Open
- **Note**: Zero violations across 29 positive-multiplier primitive rows through $U=15$, $d\le 5$; row $(3,2)$ verified through $d=12$. Proving this closes Problem 1.

#### Phase Rigidity Conjecture (Problem 3)
- **File**: rho-local-ladder/rho-local-ladder-proof-targets-20260624.md
- **Content**: If a nonbalanced necklace has an unrepaid zero-return chain of length $L$, its quotient block structure must be $(L+1)$-fold periodic, hence the whole necklace must be globally balanced (contradiction).
- **Status**: Open

### Rho-Cascade: Frontier Analysis And Diffuseness

#### $G_A^-$ Well-Ordering (AB-Level)
- **File**: rho-cascade/ga-minus-gap-ordering.md
- **Content**: For all positive-denominator rows with $b\ge 2$ and $n\le 30$: every gap necklace class strictly below the $x_{\min}$-maximum has at least one $G_A^-$ move that strictly increases $x_{\min}=\min_k\rho_k/D$; the unique sink is the upper mechanical gap vector $g^\uparrow$.
- **Status**: Data-supported
- **Note**: Zero failures across all 40 rows checked ($n\le 30$, largest gap-vector set 462). No proof attempted.

#### High-Frontier Effective Diffuseness Theorem (Target)
- **File**: rho-cascade/rho-fixed-row-cascade-analysis.md
- **Content**: Assuming local ladder, for near-critical positive rows, every parity necklace with $R=\rho_{\min}/\rho_{\min,\text{AB}}\ge 0.90$ has normalized Hercher effective block count $E/m\ge 0.80$ (block contribution shares $p_i$ satisfy $\sum_i p_i^2\le 5/(4m)$).
- **Status**: Open
- **Note**: Data-supported with high confidence across adversarial beam searches on rows up to $(240,151)$; conditional on local-ladder assumption; constants not yet pinned to proof-quality bounds.

#### Finite-Shell Diffuse-Cone Lemma (Target)
- **File**: rho-cascade/rho-fixed-row-cascade-analysis.md
- **Content**: For near-critical positive rows and fixed AB-defect shell radius $s$, words in the radius-$s$ AB shell with $R\ge\theta$ satisfy $E/m\ge c_s(\theta)$, block entropy $\ge h_s(\theta)$, and top-2 scaled block contribution $\le C_s(\theta)$.
- **Status**: Open
- **Note**: More tractable sub-target of the High-Frontier Effective Diffuseness Theorem; proposed proof route is perturbation analysis around the Christoffel endpoint.

#### Candidate Theorem v0 (Block Dispersion at High Frontier)
- **File**: rho-cascade/rho-fixed-row-cascade-analysis.md
- **Content**: In near-critical positive rows, if $R(b)\ge 0.9$ then the largest Hercher run-block contribution share satisfies $S(b)\le 1/3$ and the minimum active-root bridge value satisfies $H_*(b)\le -1$.
- **Status**: Data-supported
- **Note**: Exact rows through $(24,15)$: zero violations. Superseded as a theorem target by the more precise effective-diffuseness form.

#### Finite-Shell Deficit Envelope (Target)
- **File**: rho-local-ladder/unified-ladder-slack-characterization.md
- **Content**: For fixed positive-denominator density strip $\Lambda\le\Lambda_0$ and shell size $S$, the deficit $\Delta_S(n,u)=M(A)-\max\{M(b):b\ne A,\,b\in\mathcal{B}_S(A)\}$ satisfies $\Delta_S(n,u)\ge c_S/n$ with $c_S>0$ depending on $S$, the density strip, and $\Lambda_0$ but not on $n$.
- **Status**: Open
- **Note**: Calibrated exact data consistent with this form through rows up to $(20,12)$; the H2 case is the stated proof-ready first instance.

### Rho-Cascade: Modular / Divisibility Probes

#### Residue Equidistribution (Quantitative)
- **File**: rho-cascade/rho-cf-spectrum-probe-survey.md
- **Content**: Across 17 exact rows ($D$ up to 3.6M) and 9 sampled rows ($D$ up to $2.97\times 10^9$, $n$ up to 35), the values $\rho(b)\bmod D$ are statistically indistinguishable from $\binom{n}{u}$ independent uniform draws from $\mathbb{Z}/D\mathbb{Z}$: CF rms ratio 0.895–1.008, Poisson occupancy accurate to $\le 0.25$ pp.
- **Status**: Data-supported
- **Note**: The sole systematic deviation is the exact algebraic exclusion of $r=0$ for zero rows, which is an unconditional finite computation. The general zero-row conjecture ($D\mid\rho$ impossible for all positive-$D$ rows with $D>1$) remains Open.

#### Rho-Height and Denominator Divisibility Orthogonality
- **File**: rho-cascade/rho-divisibility-tree-probe.md
- **Content**: In primitive positive-denominator rows through $(24,15)$, no nontrivial $D\mid\rho$ hit occurs; partial absorption $\gcd(D,\rho)>1$ is approximately uniformly spread across the $\rho_{\min}$ ascent landscape, not concentrated at the high Christoffel frontier.
- **Status**: Data-supported
- **Note**: Negative experimental conclusion. Exact rows checked: $(5,3),(6,3),(8,5),(10,6),(12,7),(15,9),(18,11),(20,12),(24,15)$ — zero nontrivial exact hits.

### Hercher: External Foundational Results

#### Hercher $m$-Cycle Local-Minimum Bound
- **File**: hercher/hercher.md
- **Content**: Every nontrivial positive integer Collatz cycle has at least 92 local minima ($m\ge 92$).
- **Status**: Proved
- **Note**: External result: Hercher 2023, *Journal of Integer Sequences* 26, Article 23.3.5. Cited throughout; not reproved in this folder.

#### Hercher Odd-Count Lower Bound ($K>1.375\times 10^{11}$)
- **File**: hercher/hercher.md
- **Content**: Conditional on Barina's verification through $2^{71}$, every nontrivial positive integer Collatz cycle has more than $1.375\times 10^{11}$ odd members.
- **Status**: Proved
- **Note**: Derived from Hercher 2023 applied to Barina 2025; cited, not reproved here.

#### Theorem 27 — Hercher Global Ratio Bound
- **File**: hercher/hercher.md
- **Content**: For a nontrivial positive integer cycle, the ratio $(K+L)/K$ is constrained to lie in an interval of width less than $1/(4\log(2)X_0)$ above the algebraic value $\delta$.
- **Status**: Proved
- **Note**: External theorem from Hercher 2023; cited but not reproved. Theorem 27 alone does not remove dangerous continued-fraction rows; Corollary 29 is needed for that.

#### Corollary 29 — Hercher Residue-Class Sharpening
- **File**: hercher/hercher.md
- **Content**: A residue-class computation sharpens the interval restriction on $(K+L)/K$ for nontrivial integer cycles beyond what the global reciprocal-sum estimate (Theorem 27) provides, removing the dangerous rows.
- **Status**: Proved
- **Note**: External corollary from Hercher 2023; not reproved here.

### Hercher: Knight High-Cycle Bridge

#### Steiner No-Circuit Result
- **File**: hercher/knight-high-cycle-bridge.md
- **Content**: The rational circuit cycle value $x_{\mathrm{circ}}(n,u) = \rho_{\min}(n,u)/D$ (the smallest rational cycle member in row $(n,u)$) is not a positive integer: $D \nmid \rho_{\min}(n,u)$.
- **Status**: Proved
- **Note**: External result by Steiner; not proved in this folder.

#### Knight No-High-Cycle Theorem
- **File**: hercher/knight-high-cycle-bridge.md
- **Content**: For each coprime row $(k,x)$ with $2^k-3^x>0$, the nontrivial rational high cycle (parity vector = upper Christoffel word with ones at positions $\lfloor(k/x)i\rfloor$) is not a positive integer cycle.
- **Status**: Proved
- **Note**: External result: Knight, "Collatz high cycles do not exist," *Discrete Mathematics* 349(3), 2026, Article 114812. Not proved in this folder; treated as a guardrail for near-frontier work.

#### High-Cycle / Upper Christoffel Word Identification
- **File**: hercher/knight-high-cycle-bridge.md
- **Content**: For a coprime row $(k,x)$ with $2^k-3^x>0$, the parity vector maximizing the smallest rational cycle member is the upper Christoffel word with ones at $\lfloor(k/x)i\rfloor$; this coincides with the AB/balanced-word frontier and the fixed-row $\rho_{\min}$ maximizer.
- **Status**: Proved
- **Note**: Part of Knight 2026; confirms the project's AB frontier identification.

### Hercher: Defect Program And Open Questions

#### AB Boundary Characterization ($r=0$ iff no `00`)
- **File**: hercher/hercher2.md
- **Content**: Every AB word (blocks $A=10$, $B=110$) satisfies $\ell_i=1$ for all $i$, so $m=L$ and defect $r(b)=L-m=0$; the AB extremizer lives exactly on the no-`00` boundary.
- **Status**: Proved

#### Maximal-Local-Minimum Exclusion Conjecture ($r=0$ excluded)
- **File**: hercher/hercher2.md, hercher/integer-admissibility-defect-program.md
- **Content**: No nontrivial positive integer Collatz cycle has defect $r=L-m=0$; every nontrivial cycle contains at least one descent of length $\ell_i\ge 2$ (at least one `00` substring).
- **Status**: Open
- **Note**: Described as "mathematically attractive" and a "theorem target"; no proof given. Small-row data too sparse and family-specific to yield a theorem.

#### Density Defect Conjecture ($L-m\ge\theta L$)
- **File**: hercher/hercher2.md, hercher/integer-admissibility-defect-program.md
- **Content**: Every nontrivial positive integer Collatz cycle satisfies $L-m\ge\theta L$ for some positive constant $\theta$, meaning the extra-zero density is bounded away from zero.
- **Status**: Open

#### Low-Defect Denominator Obstruction Conjecture
- **File**: hercher/integer-admissibility-defect-program.md
- **Content**: For each fixed defect $r=L-m$, there exists $B(r)$ such that no positive integer Collatz cycle with $D(n,u)>B(r)$ has defect $r$; connecting rational balance and local-minimum count to integer admissibility.
- **Status**: Open
- **Note**: Described as a "realistic first target"; no proof or computational certification given.

#### AB-Only Integer Cycle Exclusion Sub-Problem
- **File**: hercher/hercher2.md
- **Content**: Within the reduced AB-only affine system (maps $A(x)=(3x+1)/4$, $B(x)=(9x+5)/8$), ruling out nontrivial cycles would prove $L-m>0$ for every nontrivial integer cycle in the AB strip.
- **Status**: Open
- **Note**: Small-scale computation found only the trivial repeated-$A$ cycle through 18 blocks; no nontrivial integral example appeared in checked block alphabets.

#### $Q_{\text{odd}}$ Absorption Non-Theorem
- **File**: hercher/hercher-qodd-bridge-directions.md, hercher/integer-admissibility-defect-program.md
- **Content**: The statistics $D$, $\rho$, $\gcd(D,\rho)$, AB-nearness, floor, and coarse defect buckets in the $Q_{\text{odd}}$ rational model do not currently combine into a theorem-ready integer admissibility obstruction class; empirical probes show no clean low-defect exclusion.
- **Status**: Data-supported
- **Note**: Described as a "negative/clarifying result"; the $Q_{\text{odd}}$ primary route is parked.

#### Reverse-Tree Diffusion Non-Forcing Result
- **File**: hercher/hercher-local-minimum-affine-program.md
- **Content**: For any parity prefix $s \in \{0,1\}^k$, the integer preimage set $\mathcal{A}(s) = \{x \in \mathbb{Z}^+ : T^j(x) \bmod 2 = s_j,\; j=1,\ldots,k\}$ being nonempty does not force high diffusion index $E/m \ge E_0$ for any $E_0 > 0$; low-diffusion prefixes ($E/m \ll 1$) are freely supplied by the positive integer reverse tree.
- **Status**: Data-supported
- **Note**: Based on exact enumeration of reverse-tree prefixes from terminal values 17 and 1 up to depth 18, floor 5; described as "a useful negative control."

#### Near-Knight Signal (Conditional Diagnostic)
- **File**: hercher/knight-high-cycle-bridge.md, hercher/hercher-local-minimum-affine-program.md
- **Content**: Among AB-targeted integer near-return windows, $\mathrm{corr}(\mathrm{floor}(b),\, \mathrm{prox}(b, b_{\mathrm{Knight}})) \in [0.19, 0.53]$, where $\mathrm{prox}(b, b_{\mathrm{Knight}}) = n - d_H(b, b_{\mathrm{Knight}})$ counts bits matching the upper Christoffel word $b_{\mathrm{Knight}}$; the correlation is anti-correlated with the largest block-term share $\max_i p_i$ and weakens under less targeted sampling.
- **Status**: Data-supported
- **Note**: Explicitly described as "a small conditional near-Knight signal, not yet a theorem-shaped one"; correlations weaken under less targeted protocols.

## Integer Supply, Generalized Cycles, Torus-Analytic

### Historical Context And ABC Program

**Historical arc and supersession:**
The integer-supply program began as "Step 3" of a three-step cycle-exclusion
program (Step 1: row/denominator; Step 2: symbolic/floor; Step 3: integer
trajectory supply as an outer filter).  The Step 3 approach tried to prove
*empirically/probabilistically* that integers do not supply the dangerous
high-floor word classes.  Empirical probes discovered that high AB floor
correlates with low Haar-weighted loss, which fed back into the IAP.

The IAP then discovered the **triangular address** (L2A), which replaced the
supply approach with a structural argument: low entry ($x<2^B$) is *equivalent*
to the parity-cylinder residue having a long zero-address suffix
($\ell_t=0$ for $t\ge B$), and this suffix geometrically displaces the
lower-envelope minimum away from the AB shadow phase.  This structural
incompatibility made probabilistic supply arguments unnecessary.  The step3
working files (`step3-*.md`) are consequently archived in
`integer-admissibility/archive/`.

The term "Step 3" in archived filenames refers to the earlier three-step
decomposition, **not** to a step in the IAP proof chain (L1–L7).

**Current synthesis — ABC program:**
The three threads converged into the **ABC program** (Archimedean--S-adic--Sturmian
selector space, $S=\{2,3,\infty\}$):

- **A (Archimedean):** real/floor window geometry — AB envelope, Haar-weighted
  loss, torus closure coordinate $\Xi=R$
- **B (Beatty/S-adic):** mechanical word structure — Ostrowski/Christoffel
  cap geometry, Sturmian support language, Beatty defect path $\eta_k$
- **C (Carry):** 2-adic integer admissibility — parity cylinder, terminal carry
  alignment, selector gap obstruction (L5-main)

Synthesis document: `integer-admissibility/abc-program-directions.md`
(2026-06-25/29). Orientation: `docs/explanations/integer-admissibility-explainer.md`
explains the full arc from integer supply through AB minimax to closure-cocycle
and the triangular address.

**Status of the candidate lemmas below:** Lemmas A, B, D, E and the hypotheses
(AB-Envelope, Scale-Gap, Integrality Bottleneck, Floor-Weighted Lorenz) are
**Superseded** as proof routes — the IAP structural path (L2A + L2B) handles
the low-entry routing without needing supply-side proofs.  Lemma C and the
Top-1 Product Lemma are algebraic identities that remain valid and are still
used in the Archimedean (A) thread.  The empirical data remains useful as
motivation and negative-control background.

### Integer Supply: Transition Results

#### Entry Barrier Conjecture (Structural Form)
- **File**: docs/explanations/integer-admissibility-explainer.md §5, integer-supply/integer-tree-cylinder-program.md
- **Content**: AB-like high-floor structure forces all parity-cylinder residue roots $R_j$ to be large: $\log_2 R_j \ge n - C(\epsilon)$ for any word with floor ratio $\ge \epsilon$; equivalently, no AB-local word has low entry ($R_j < 2^B$ for $B \ll n$).
- **Status**: Open; Data-supported in the tested rows.
- **Note**: L2A proves that low entry is equivalent to a zero-address suffix, and L2B routes sufficiently large cycle candidates to low entry at a minimum root. Neither result proves that high-floor or AB-local words cannot have low entry; that incompatibility is the open AB Itinerary Bridge / L5-main problem below. The 51-bit empirical gap at row $(89,56)$ motivated the conjecture.

#### AB Itinerary Bridge Conjecture
- **File**: docs/explanations/integer-admissibility-explainer.md §6, integer-admissibility/archive/step3-integer-itinerary-ab-mismatch-spike.md
- **Content**: A long integer-itinerary suffix (the high suffix of a parity word being an actual integer parity itinerary of the derived quotient $q_B$) is incompatible with AB-like lower-envelope geometry; equivalently, a zero-address suffix displaces the lower-envelope minimum away from the AB shadow phase by an amount that contradicts stability cell membership.
- **Status**: Open
- **Note**: This is the key transition conjecture from integer supply to IAP — it is essentially what L5-main / selector separation is trying to prove in structural form. The step3-integer-itinerary-ab-mismatch-spike.md (archived) was the original working file for this bridge; the proof obligation migrated to L5-main.

### Integer Supply: Cylinder Program

#### Lemma C — High Floor Is Low Haar Loss
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: At fixed row, high AB floor is equivalent (up to normalization) to a low-Haar-weighted-loss condition: the floor ratio equals $2^{-\text{loss bits}}$, and the floor/loss equivalence is a symbolic identity independent of integer supply.
- **Status**: Proved
- **Note**: Algebraic tautology; depends on AB maximizing $\rho_{\min}$ (proved in the AB Minimax Theorem). Still active in the A (Archimedean) thread.

#### Top-1 Floor/Correction Product Lemma
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: For any fixed-row parity word $b$, $\operatorname{floor}(b)\cdot\operatorname{top1}(b)\le\operatorname{top1}(b_{\text{AB}})$; equivalently, $\operatorname{floor}(b)\ge\theta$ implies $\operatorname{top1}(b)\le\operatorname{top1}(b_{\text{AB}})/\theta$.
- **Status**: Proved
- **Note**: Uses $x\log(1+c/x)$ monotonicity plus AB maximizing $\rho_{\min}$; confirmed on rows $(8,5),(10,6),(15,9),(18,11),(20,12)$. Still active in the A (Archimedean) thread.

#### Lemma A — Row Supply Is First-Order Bernoulli
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: For near-critical rows, the probability that an integer trajectory window has row $(n,u)$ is controlled at the large-deviation scale by the parity row cost $D(u/n\|1/2)$.
- **Status**: Superseded
- **Note**: Data-supported empirical regularity (confidence "medium-high"). Superseded as a proof route by L2B (asymptotic low-entry supply via Baker's theorem), which handles row routing without supply-side statistics.

#### Lemma B — Conditional $m$ Is Fixed-Row-Like
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: Given row $(n,u)$, the local-minimum count $m$ in integer-supplied trajectory windows concentrates near the random run-count baseline $m \approx \lfloor u(1-u/n) \rfloor$, far below the AB extremal level $m = L$ (where $r = L - m = 0$), ruling out a hidden supply of words with AB-alternation-level $m$.
- **Status**: Superseded
- **Note**: Data-supported (confidence "medium-high"). Superseded as a proof route: the IAP structural path does not rely on bounding the supply of high-$m$ words; instead L2A+L2B handle low-entry routing directly.

#### Lemma D — Integer Supply Has Rooted Cylinder Concentration
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: For integer-supplied words $b$ rooted at the Haar minimum, the cylinder probability ratio $\Pr[b \in C \mid \text{integer-supplied, Haar-rooted}]\,/\,\Pr[b \in C \mid \text{uniform on row } (n,u)]$ differs significantly from 1 on AB-structure cylinders $C \subset \{0,1\}^n$.
- **Status**: Superseded
- **Note**: Multiple failed proof attempts documented. Superseded: the triangular address (L2A) provides a direct structural reason why low-entry integers have constrained suffix geometry, making the cylinder-concentration route unnecessary.

#### Lemma E — Favored Integer Cylinders Do Not Support Enough Low Loss
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: Inside the integer-favored cylinders $C_{\mathrm{fav}}$ (those maximizing $\Pr[b \in C \mid \text{integer-supplied}]$), the high-floor conditional probability satisfies $\Pr[\mathrm{floor}(b) \ge f_0 \mid b \in C_{\mathrm{fav}}] \ll e^{-cn}$ for any AB-envelope floor threshold $f_0 > 0$, exponentially smaller than the unconditioned symbolic tail $\Pr[\mathrm{floor}(b) \ge f_0]$.
- **Status**: Superseded
- **Note**: Was the "hard target" of the cylinder program; route undermined when root-visible controls matched named cylinders. Superseded by the triangular address structural route.

#### AB-Envelope Equivalence Hypothesis
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: Along record near-critical rows, $|\log_2 m_A(n,u) - B(n)| \lesssim 0.47$, where $m_A = \rho_{\min}(n,u)/D$ is the AB row-minimum coordinate (in bits) and $B(n)$ is the correction-budget row cap.
- **Status**: Superseded
- **Note**: Data-supported on rows $(5,3)$–$(317,200)$. Superseded as a main route; retained as empirical motivation for the A-thread.

#### Scale-Gap Hypothesis
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: For integer-supplied trajectory windows, the actual local-minimum scale exceeds the rational candidate cycle-coordinate scale $\log_2(\rho_{\min}(b)/D)$ by a large row-dependent gap.
- **Status**: Superseded
- **Note**: Supported by 250k Xi/descent CSV tables; median gaps 33.9–38.2 bits. Superseded as a main route; the gap is now explained structurally by L2B (cycle floor is forced small, not by supply arguments).

#### Floor-Weighted Lorenz Conjecture
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: The AB word is the asymptotic extremizer of the floor-weighted Lorenz correction prefix $\operatorname{floor}(b)\cdot L_k(b)$ for all rows and all $k$.
- **Status**: Superseded
- **Note**: The exact literal form is **Falsified** at row $(18,11)$ for $k=2,3,5$. Weaker form unproved. Superseded as a main route.

#### Integrality Bottleneck Hypothesis
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: Among parity words near the AB envelope, the divisibility condition $D\mid\rho(b)$ is rarely satisfied, and among those that satisfy it, local affine order forces lower floor.
- **Status**: Superseded
- **Note**: No evidence yet recorded. Superseded: the divisibility probes across the repo confirm near-equidistribution of $\rho\bmod D$, so no divisibility-based supply argument is viable; the IAP avoids divisibility-side reasoning entirely.

#### AB-Local Candidate-Minimum Deficit Claim
- **File**: integer-supply/integer-tree-cylinder-program.md
- **Content**: Inside the strict high-floor AB-local weighted ball ($W=0.35$, $S=3$ swaps), the AB necklace is the candidate-minimum maximizer, and the nearest non-AB competitor is always a Hamming-2 move with $\Delta m=-1$, $\Delta d_1=+1$, $\Delta d_0=+1$.
- **Status**: Data-supported
- **Note**: The fixed 0.04-bit margin version is **Falsified** at row $(32,20)$. The structural statement (AB dominates, canonical H2 nearest competitor) survives; this is background support for the H2 deficit proof in ab-minimax/, which is the active theorem-facing version of this observation.

### Generalized Cycles ($3x+q$)

#### Low-Offset No-Long-Cycle Conjecture
- **File**: generalized-cycles/generalized-cycle-row-guided-hits.md
- **Content**: There exists a threshold $q^*$ such that for primitive generalized $mx+q$ cycles with positive offset below $q^*$, no cycle length beyond the known length-11 family occurs (exact quantifiers over multiplier set and sign convention still to be fixed).
- **Status**: Open
- **Note**: Computational scans through lengths up to 24 with $q<11$, $m=3$ found no new hits; but broader scans with $q\le 999$, $m\le 25$ found a hit at $q=9$ ($m=13$, $n=12$), constraining any all-multiplier threshold to $q^*\le 9$ within the scanned range. The document explicitly defers naming this a theorem until quantifiers are fixed.

### Torus-Analytic

#### Torus Cycle Closure Equation
- **File**: torus-analytic/torus-cycle-closure-equation.md
- **Content**: For any integer Collatz cycle of length $n$ with $u$ odd steps, $\prod_{j:\text{odd}}(3N_j+1)/N_j=2^n$, equivalently $\sum_{j:\text{odd}}\log_2(1+1/(3N_j))=\log_2(1+D/3^u)$ where $D=2^n-3^u$; no approximation is made.
- **Status**: Proved
- **Note**: Complete algebraic derivation written out in the document with no approximations.

#### Exponential Squeeze (Lower Bound on Peak Trajectory Value)
- **File**: torus-analytic/torus-cycle-closure-equation.md
- **Content**: For any integer Collatz cycle in a near-critical row with $D\ll 3^u$, the maximum odd-step trajectory value satisfies $N_{\max}\gtrsim 3^{u-1}/D\approx 2^n/(3D)$ and symmetrically $N_{\min}\lesssim u\cdot 2^n/(3D\ln 2)$.
- **Status**: Proved
- **Note**: Follows directly from the proved Torus Cycle Closure Equation by elementary bounding inequalities; the $\lesssim$/$\gtrsim$ notation reflects a leading-order approximation valid at small $D/3^u$, not an omitted proof step.

#### Torus-Geometric Reading of High-Floor Word Non-Closure
- **File**: torus-analytic/torus-cycle-closure-equation.md
- **Content**: A high-floor near-critical parity word with $u\approx 0.63n$ cannot satisfy the torus closure equation $\Xi=R$ because the correction sum $\Xi$ from a trajectory near scale $2^n/D$ is suppressed to order $uD/2^n$, which equals $R\approx D/2^n$ only if $u\approx 1$, contradicting the near-critical row count.
- **Status**: Open
- **Note**: Document explicitly states "the argument is not yet a theorem because it assumes the trajectory values stay near the cycle scale throughout."

#### Furstenberg $\times 2,\times 3$ Measure Conjecture (external reference)
- **File**: torus-analytic/torus-directions.md
- **Content**: Any non-atomic Borel probability measure on $[0,1)$ jointly invariant under $x\mapsto 2x\bmod 1$ and $x\mapsto 3x\bmod 1$ must be Lebesgue measure.
- **Status**: Open
- **Note**: Well-known open problem in the external literature; cited for context only. The topological (closed-set) version by Furstenberg is proved, but the measure version is the conjecture.

## Surveys And Cross-Cutting

### Surveys Folder

The `surveys/` folder contains seven orientation and literature survey documents
(`near-neutral-trajectories.md`, `proof-state-survey.md`, etc.).  These files
document background results and external references but define no new named
lemmas.  The single named result cross-referenced there (Lemma M — the
monotonicity-in-$u$ result, used as the top-row reduction step) is already
indexed in the Finite Cycle-Length Bound section above. The $G_k$ Martingale
is a separate result indexed in the Rho Cascade section.

### ABC Program — Theorem Targets

`integer-admissibility/abc-program-directions.md` (2026-06-25/29).

These five targets are the active theorem-facing goals of the ABC program;
none is proved.  The document doubles as the synthesis note for the
Archimedean--S-adic--Sturmian research thread.

#### Target A — AB Active-Phase Theorem
- **File**: integer-admissibility/abc-program-directions.md §5.1, §8
- **Content**: Active AB phases $T_{\mathrm{act}}$ (the valley phases where the AB rational orbit touches the floor envelope) can be characterized exactly in continued-fraction / Ostrowski coordinates: $p \in T_{\mathrm{act}} \Longleftrightarrow$ a bounded carry condition holds in the Ostrowski expansion of $p$ relative to the row convergent data.
- **Status**: Open
- **Note**: Layer 1 deliverable of the original ABC synthesis.  The selector-cell analysis in §3 shows that only $p \in T_{\mathrm{act}}$ generate nontrivial harmful windows.  There is now partial Layer 1 / 1.5 progress on a narrower theorem-facing branch: for determinant-one parent rows with $Qn-Pu=1$, the active phase is algebraically identified as $p=P+2=q_{Q+1}+1$ (see the Layer 1 / 1.5 results below).  This is not yet a characterization of the full set $T_{\mathrm{act}}$ in Ostrowski/continued-fraction terms, so Target A remains open.  For the current survivor-band parent-ray route, it is best regarded as strategically deferred rather than an immediate blocker; its main value now is as a structural theorem for a broader or more uniform later-layer argument.

#### Target B — Rho Local Ladder Theorem
- **File**: integer-admissibility/abc-program-directions.md §8
- **Content**: Binary gap order (local unit-transfer from the gap-minimum position to the gap-maximum position) implies $\rho$-profile order: $g' = \mathrm{transfer}(g) \Rightarrow \rho_{\min}(g') > \rho_{\min}(g)$; the AB necklace is the row-floor maximizer.  More precisely, the one-sided Archimedean defect satisfies $G_A^-(w) \le C \cdot \Delta_1(w, w_A)$, where $\Delta_1$ is the distance to the nearest ladder step from $w_A$.
- **Status**: Open
- **Note**: Formalizes the rho local ladder lemmas (primitive case already Proved in the Rho Cascade section) into a global characterization.  The nonprimitive case remains the main gap.

#### Target C — Selector-Gap Positivity Theorem
- **File**: integer-admissibility/abc-program-directions.md §3–4, §8
- **Content**: For all active phases $p \in T_{\mathrm{act}}$ in the theorem regime, the selector gap is nonnegative: $\tau_p - W_p \ge 0$, i.e., $\tau_p = [\beta_p - r_Q]_{3^{o_p}} \ge W_p$.  Stronger conjectured form: $\tau_p - W_p = \text{positive carry term} + \text{finite-front error}$, with the carry term controlled by local AB / Ostrowski data.
- **Status**: Open
- **Note**: This is the theorem-facing form of L5-main / selector separation.  Equivalent to $H_p = \varnothing$ for all active phases, which is the goal of the entire selector-gap program.  Layer 3 deliverable.

#### Target D — Transducer Avoidance Theorem
- **File**: integer-admissibility/abc-program-directions.md §5.2, §8
- **Content**: For AB-like suffix words $s$, the 2-adic suffix map $s \mapsto r_2(s) \bmod 3^{o_p}$ avoids the harmful modular interval $H_p = [\alpha_p, \beta_p] \cap (r_Q + \Pi_p\mathbb{Z})$ determined by the same segment data; i.e., the transducer output $r_2(s) \bmod 3^{o_p} \notin [\alpha_p, \beta_p]$ for every active phase $p$.
- **Status**: Open
- **Note**: Layer 2 deliverable.  The suffix map $s \mapsto r_2(s)$ is studied via a finite transducer on AB/near-AB words; modular avoidance would directly imply $H_p = \varnothing$ by the 3-adic compatibility residue mechanism.

#### Target E — S-Adic Target-Avoidance Theorem
- **File**: integer-admissibility/abc-program-directions.md §5.5, §8
- **Content**: Lifting each active phase to the S-adic solenoid space $\mathbb{R}/\mathbb{Z} \times \mathbb{Z}_2 \times \mathbb{Z}_3$ (where $S=\{2,3,\infty\}$), define a lifted point $\mathcal{P}_p$ and a harmful target window $\mathcal{H}_p$.  Prove $\mathcal{P}_p \notin \mathcal{H}_p$ for all active phases in all sufficiently large theorem-regime rows (outside a finite certificate set).
- **Status**: Open
- **Note**: Layer 4 deliverable.  The S-adic lift rephrases the selector-gap inequality $\tau_p \ge W_p$ as a target-avoidance statement in a natural mixed arithmetic space, potentially admitting compactness or ergodic arguments.

### ABC Program — Selector Lift Gap

#### AB/Sturmian Selector Lift Gap Conjecture
- **File**: integer-admissibility/abc-program-directions.md §10
- **Content**: For every theorem-scope row $(n,u)$ and every active AB phase $p$, every harmful selector candidate $s_p \in H_p$ satisfies the 2-adic valuation shortfall $v_2(R_p + s_p D) < m_p$, where $m_p = n - p$ is the required lift depth, $R_p$ is the phase AB remainder, and $D = 2^n - 3^u$.  Stronger form: the valuation excess $v_2(R_p + s_p D) - h_p$ is bounded by a function of the local AB / Ostrowski symbolic state $\mathcal{O}(p)$, remaining far below $m_p - h_p$ outside a finite front.
- **Status**: Open
- **Note**: Introduced in §10 (2026-06-27); refines the L5-main gap conjecture from an interval-avoidance criterion ($H_p = \varnothing$) into a valuation-bounding criterion over Ostrowski states.  The selector lift gap $\Delta_p = m_p - v_2(R_p + s_p D) > 0$ is the key quantity.  Empirical observation: candidate-present phases may lift several bits but remain far below the required depth $m_p$.

---

## ABC Layer 0 — Off-Critical Exclusion

Compact result-facing reference:
`integer-admissibility/abc-layer0-results.md`.

- **L0.1 — Direct AB Envelope Bound** — *Proved.*
  For positive-$D$ rows with $z=n-u$ and $\varepsilon(n,u)=n-u\log_2 3$:
  $M(n,u)<z/\varepsilon(n,u)$, where $M(n,u)$ is the AB row minimum coordinate.
  Source: `cycle-length-bound-standalone.md`.

- **L0.2 — Barina Basin Closure** — *Certified.*
  If $M(n,u)<2^{71}$, the row is excluded without selector or carry analysis,
  using L0.1 plus Barina (2025) external verification.

- **L0.3 — Layer 0 Exclusion Criterion** — *Proved/certified.*
  Combining L0.1 and L0.2: $\varepsilon(n,u)>z/2^{71}\Rightarrow M(n,u)<2^{71}$,
  so the row is excluded by pure Layer 0 reasoning.  The theorem-facing ABC
  work is reduced to the survivor strip $0<\varepsilon(n,u)\le z/2^{71}$.

- **L0.4 — Survivor-Band Handoff** — *Established program input.*
  Layer 0 hands the problem to Layers 1/1.5 and 2 on the strip
  $0<\varepsilon(n,u)\le z/2^{71}$.  All rows outside are cold/off-critical
  and discharged before any selector/carry analysis.

---

## ABC Layer 1.5 — Sturmian Cylinder And Arrival Theory

All results below are from the Layer 1 / 1.5 algebraic push (2026-07-01 to
2026-07-02). Source ledger:
`integer-admissibility/abc-layer1-work.md`.
Compact result-facing reference:
`integer-admissibility/abc-layer1-results.md`.

### Gap-Word Rotation Coding And Wall-Depth Lemma

- **Gap-word rotation coding** — *Proved* (standard Sturmian / rotation coding).
  For $1 < r = n/u < 2$, $s = r-1$: $g_j = 1 + \mathbf{1}_{\{\{jr\}\ge 1-s\}}$.
  Every centered local word $w$ determines a connected cylinder component
  $I_w(s)=[A_w(s),B_w(s))$ with $w$ at $j$ iff $\theta_j=\{jr\}\in I_w(s)$.

- **General wall-depth lemma** (H.1) — *Proved.*
  Define depth $\delta_w = d_j - u A_w(s)$ where $d_j = jn-q_j u$.
  Then $w$ occurs at $j$ iff $0 \le \delta_w < u(B_w(s)-A_w(s))$.
  Wall crossings occur exactly at depth $0$ (left wall) and at the cylinder
  width (right wall).

### Main Cylinder And Wall-Neighborhood

- **Main-cylinder determinant theorem** (H.2) — *Proved.*
  For $\frac{1}{2}<s<\frac{3}{5}$, the cylinder is
  $I_{2212121}(s)=[s,3-4s)$. Setting $\delta = d_j-(n-u)$ and $M=8u-5n$:
  **2212121** occurs at $j$ iff $0\le\delta<M$.  Writing $J=j-1$,
  $P=q_j-1$: $\delta=Jn-Pu$, so the cylinder condition is exactly
  $0\le Jn-Pu<8u-5n$ (intrinsic determinant window).

- **Radius-3 wall-neighborhood theorem** (H.3) — *Proved.*
  The complete wall partition in $\frac{1}{2}<s<\frac{3}{5}$:
  **2122121** iff $3u-2n\le\delta<0$;
  **2212121** iff $0\le\delta<8u-5n$;
  **2212122** iff $8u-5n\le\delta<5u-3n$.
  Wall graph: **2122121** $\xrightarrow{\delta=0}$ **2212121** $\xrightarrow{\delta=M}$ **2212122**.

### Determinant-One Cylinder Forcing

- **Determinant-one cylinder forcing** (D.3/K.1) — *Proved.*
  If $Qn-Pu=1$ (CF parent determinant relation) and $8u-5n>1$, then at
  $j=Q+1$ the rotation phase is $\theta_j = s+1/u$, depth $\delta=1$, and
  the wall-depth theorem forces the local context to be exactly **2212121**.
  Moreover $q_{Q+1}=P+1$, so the active phase $p=P+2$ satisfies
  $p-1=q_{Q+1}$ (support adjacency).  Support adjacency and the active-main
  wall class are algebraic consequences of $Qn-Pu=1$ plus $p=P+2$.

- **Semiconvergent chain determinant invariance** (E.1) — *Proved.*
  For seed $(A,B)$ with $QA-PB=1$ and chain $(n_k,u_k)=(A+kP,B+kQ)$:
  $Qn_k-Pu_k=1$ for every $k$.  Determinant-one is a chain invariant.
  Cylinder margin: $M_k=(8B-5A)+k(8Q-5P)$; since $P/Q<8/5$, $8Q-5P>0$,
  so $M_k$ grows linearly with depth $k$.

### Positive-Delta Boundary Theory

- **Positive-Delta determinant perturbation** (E.2/F.2) — *Proved.*
  From a determinant-one row, replacing $u$ by $u-\Delta$ gives determinant
  $\delta_\Delta=1+P\Delta$ and margin $M_\Delta=M_0-8\Delta$.
  Same-cylinder survival (no-wrap): $(P+8)\Delta<M_0-1$, equivalently
  $k>(((P+8)\Delta+1-(8B-5A))/(8Q-5P))$ along the chain.

- **Epsilon boundary sign identity** (D.5) — *Proved.*
  $\varepsilon(n,u_{\max}-\Delta)=\varepsilon(n,u_{\max})+\alpha\Delta$ where
  $\alpha=\log_2 3$.  Any slack $\mathcal{S}_\kappa=\kappa z-\varepsilon$ decreases by
  $(\alpha-\kappa)\Delta>0$ per boundary step when $\kappa<\alpha$.
  Consequence: below $n\approx 10^{22}$, the Layer 0 survivor band
  ($\kappa=2^{-71}$) contains only $\Delta=0$ rows.

- **Arrival-region theorem for determinant rays** — *Proved.*
  For chain $(n_k,u_k)$ and boundary offset $\Delta$, the same-cylinder
  onset depth is $k_{\mathrm{cyl}}(\Delta)=\lceil((P+8)\Delta+1-(8B-5A))/(8Q-5P)\rceil$
  and the CF-small onset depth is
  $k_{\mathrm{CFsmall}}(\Delta)=\lceil P\Delta+(Q+\Delta-B)/Q\rceil$.
  The wide-window same-cylinder region is $k_{\mathrm{cyl}}(\Delta)\le k<k_{\mathrm{CFsmall}}(\Delta)$.
  For good parents near $\log_2 3$: $k_{\mathrm{cyl}}(\Delta)\approx 21.08\Delta$,
  $k_{\mathrm{CFsmall}}(\Delta)\approx P\Delta$.  Wide-window length is $\approx P\Delta$;
  this is a long parametric region for large $P$, not a finite artifact.

### CF-Small Branch Classification

- **CF-small bounded-defect classification** — *Proved.*
  For a main-cylinder occurrence with $(P,J)$, defect $\delta=Jn-Pu$, and
  support scale $\kappa=J/u$: the CF-small condition $\delta J<u$
  (equivalently $\delta\kappa<1$) implies (a) $\delta<1/\kappa$ (bounded
  defect at fixed scale); (b) $|n/u-P/J|<1/J^2$ (convergent/semiconvergent
  quality); (c) in the survivor band, $P/J$ comes from the CF tree of
  $\log_2 3$; (d) all rows with fixed $(P,J,\delta)$ lie on a Diophantine ray.
  The wide-window complement $\delta\ge 1/\kappa$ requires carry/selector
  analysis (Layer 2).

### Active/Cap Endpoint Compression

- **Dominant endpoint slack** (J.3) — *Proved as algebraic reduction.*
  When the center lower endpoint for phase $t$ and the cap upper endpoint
  dominate, active emission is equivalent to a single integer slack:
  $\Phi^{\mathbb{Z}}_{p,t}=A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_t\ge0$,
  where $A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t$,
  $B_{p,t}=-c_t\Pi_p+c_p\Pi_t$, $h_t=x_t-(1+\varepsilon)m_A$.
  Real form: $\Phi_{p,t}=\Pi_p\Pi_t(q_t(Q_p^{\mathrm{cap}})-x_t+\varepsilon m_A)$.
  Which endpoint wins is the open endpoint-dominance lemma (Layer 2).

- **Parent-anchor factorization** (L.5) — *Proved.*
  For $p=P+2$, the anchor comparison is $t=2$ (since $t=p-P=2$).
  Transport factors through the parent-anchor segment $2\to p$:
  $q_2(Q)=(2^P q_p(Q)-C_*)/\Pi_*$.
  At the $p$-cap endpoint: $q_2(Q^{\mathrm{cap}}_p)=(2^P m_A-C_*)/\Pi_*$.
  Coefficient: $A_{P+2,2}=2^h\Pi_{P+2}(2^P-\Pi_*)$, independent of entrance
  offset $h$ in sign.

### Active-Context Finiteness (Conditional)

- **Conditional active-context finiteness** (H.4) — *Open; remaining input is Layer 2-dependent.*
  If active/cap emission implies $3u-2n\le d_j-(n-u)<5u-3n$, then by
  H.3 the active radius-3 context is one of exactly
  $\{$**2122121**, **2212121**, **2212122**$\}$.
  If the negative-selector branch further implies $0\le d_j-(n-u)<8u-5n$,
  the context is exactly **2212121**.
  The remaining prerequisite is the **dominant-endpoint support-adjacency
  lemma**: that cleared endpoint inequalities force $p=q_j+1$ (or a bounded
  finite list of support-adjacent translates).  The Layer 1.5 ledger now
  identifies this as part of the parent-anchor endpoint interface handed to
  Layer 2: endpoint dominance, depth localization, and support adjacency are no
  longer treated as a pure Sturmian/local-language problem.  Once that Layer 2
  input is proved, active-context finiteness follows immediately from H.2–H.3.

### Layer 1.5 To Layer 2 Handoff

- **Handoff object** (L.7) — *Precise formulation of Layer 2 input.*
  Row: determinant-one or positive-defect determinant ray.
  Parent $P/Q$, active phase $p=P+2$, anchor $t=2$, entrance $h=b-p$,
  depth $\delta=Jn-Pu$.  Dominant slack: $\Phi^{\mathbb{Z}}_{P+2,2}(h,\delta)$.
  Layer 2 must prove: (1) $t=2$ lower dominance; (2) cap upper dominance;
  (3) monotone or finite-residue behavior of $\Phi^{\mathbb{Z}}_{P+2,2}$;
  (4) contiguous determinant-one negative $h$-blocks; (5) defect penalty
  for $\delta>1$ explaining absence of the determinant-one block in
  positive-defect same-cylinder rows.

---

## ABC Layer 2 — Parent-Anchor Obstruction Theory

Source ledger: `integer-admissibility/abc-layer2-work.md`.
Compact result-facing reference: `integer-admissibility/abc-layer2-results.md`.
The setting is: $p=P+2$, $b=p+h$, $t=2$, $\mu=2^P/\Pi_*+\epsilon$,
$\chi=C_*/\Pi_*$, where $P/Q$ is a CF parent and $(P,\Pi_*,C_*)$ is the fixed
parent-anchor segment $2\to p$.  Layer 1/1.5 results (R1–R12 and handoff) are
recorded in the preceding section.

- **L2-R1 — Gate-Gap / Integer-Slack Equivalence** — *Proved.*
  $\Gamma^{\mathrm{ctr}}_{p,t}=\lceil-\Phi^{\mathbb{Z}}_{p,t}/A_{p,t}\rceil$;
  in particular $\Gamma^{\mathrm{ctr}}_{p,t}\le0\iff\Phi^{\mathbb{Z}}_{p,t}\ge0$.
  Gate-sign and integer slack are the same obstruction, not independent diagnostics.

- **L2-R2 — Parent-Anchor Clearance Formula And Obstruction Ladder** — *Proved.*
  Normalized clearance $\Psi(h)=\mu m_A-x_2-\chi$.  Real and integer slacks:
  $\Phi^{\mathbb{R}}_{P+2,2}=\Pi_p\Pi_2\Psi(h)$,
  $\Phi^{\mathbb{Z}}_{P+2,2}=\Pi_p\Pi_2\Psi(h)-A_{P+2,2}\theta_p$.
  Obstruction ladder: $\Psi<0\Rightarrow\Phi^{\mathbb{Z}}<0\Rightarrow
  \Gamma^{\mathrm{ctr}}>0\Rightarrow\alpha_p>\beta_p$ (active interval empty
  before selector filtering).

- **L2-R3 — Profile Cyclic Affine Recurrence** — *Proved.*
  $x_{j+1}=a_j x_j+b_j$ with $a_j\in\{1/2,3/2\}$, $b_j=w_j/2$; transport
  products $R_{i\to j}=3^{o_{i,j}}/2^{\ell_{i,j}}$; pairwise Green form
  $x_2-x_t=(1-R_{2,t})S_{\mathrm{cyc}}/(1-R_{\mathrm{cyc}})-S_{2,t}$.

- **L2-R4 — Positive-Defect Response Equation** — *Proved.*
  Inhomogeneous cyclic recurrence $z_{j+1}=a_j^\Delta z_j+F_j^\Delta$; forcing
  supported exactly on AB word-flip positions $S_\Delta=\{k:w_k^\Delta\ne w_k^0\}$.
  Cyclic solution via Green operator: $z=G_\Delta F^\Delta$.

- **L2-R5 — Old-Minimizer Witness Bound** — *Proved.*
  $y_2^\Delta=x_2^\Delta-m_A^\Delta\ge y_2^0+(z_2-z_{r_0})$, using the baseline
  minimizer $r_0$ as a fixed witness without tracking the new minimizer.

- **L2-R6 — Exact Three-Term Clearance Decomposition** — *Proved; verified numerically.*
  $\Psi_\Delta=\Psi_0-\mathcal{C}_\Delta$ exactly, where
  $\mathcal{C}_\Delta=(z_2-\mu_\Delta z_{r_0})+\mu_\Delta\sigma_\Delta
  +(\chi_\Delta-\chi_0)-(\mu_\Delta-\mu_0)m_A^0$.
  Zero transport-corrected residual on all 9 sampled cells of the $(1997,1259)$
  panel.

- **L2-R7 — Tropical Minimum Form Of $\sigma_\Delta$** — *Proved.*
  $\sigma_\Delta=\max_s(z_{r_0}-z_s-g_s^0)$; a tropical max of Green contrasts;
  the argmax phase is the new minimizer $r_\Delta$.

- **L2-R8 — Unified Word-Perturbation Obstruction Functional** — *Proved.*
  $\mathcal{C}_\Delta=G_{\mathrm{prof}}+\mu_\Delta\sigma_\Delta+T_{\mathrm{drift}}$
  where $G_{\mathrm{prof}}=z_2-\mu_\Delta z_{r_0}$ (global linear Green response),
  $\mu_\Delta\sigma_\Delta$ (tropical minimum response), and $T_{\mathrm{drift}}$
  (local transport cocycle); all three induced by the same word perturbation.

- **L2-R9 — Transport Cocycle Formula** — *Proved.*
  $C(v)=\sum_{i=0}^{L-1}v_i\,2^i\,3^{O_i^{\mathrm{after}}(v)}$; drift term
  $T_{\mathrm{drift}}=(C(v^\Delta)-C(v^0))/\Pi_*-(\epsilon_\Delta-\epsilon_0)m_A^0$
  when $\Pi(v^\Delta)=\Pi(v^0)=\Pi_*$.

- **L2-R10 — Repointing Identity** — *Proved as algebraic reduction; minimizer identification is numerical (T1).*
  At argmax $r_\Delta$: $\mathcal{C}_\Delta=z_2-\mu_\Delta z_{r_\Delta}
  -\mu_\Delta g_{r_\Delta}^0+T_{\mathrm{drift}}$.
  Repointed closure: $\Psi_\Delta<0\iff
  z_2-\mu_\Delta z_{r_\Delta}+T_{\mathrm{drift}}>\Psi_0+\mu_\Delta g_{r_\Delta}^0$.

- **L2-R11 — Witness Sufficient Criterion** — *Proved.*
  Switch margin $S(s)=z_{r_0}-z_s-g_s^0$; if
  $z_2-\mu_\Delta z_{s_*}+T_{\mathrm{drift}}>\Psi_0+\mu_\Delta g_{s_*}^0$
  for some fixed witness $s_*$ then $\Psi_\Delta<0$.

- **L2-R12 — Moving Two-Arc Kernel** — *Proved.*
  Kernel $K_h(k)=R^\Delta_{k+1\to2}-\mu_\Delta R^\Delta_{k+1\to s_h}$ has
  constant sign on each of the two arcs cut by $\{2,s_h\}$.

- **L2-R13 — Two-Arc Factorization And Good-Sign Regime** — *Proved (arc factorization and sign pattern); Open (source-mass alignment, T3).*
  Arc sign scalar $B_h=\mu_\Delta R^\Delta_{2\to s_h}$; good-sign regime
  $A_\Delta<B_h<1$ gives $C_I(h)>0$, $C_{II}(h)<0$.
  The transported source-mass alignment assumptions $M_I(h)\ge0$,
  $N_{II}(h)\ge0$ are theorem target T3, not yet proved.

- **L2-R14 — Reflected Interval Product Formula For $B_h$** — *Proved.*
  $B_h=R^\Delta_{p\to s_h}+\epsilon_\Delta R^\Delta_{2\to s_h}$; at leading order
  good-sign is two-sided arc contraction $R^\Delta_{p\to s_h}<1$ and
  $R^\Delta_{s_h\to p}<1$.

- **L2-R15 — Exponential Discrepancy Dictionary** — *Proved (dictionary and leading-order arc-contraction equivalences; exact good-sign requires centered-gate correction from L2-R14).*
  $R^\Delta_{a\to b}=3^{D_\Delta(a\to b)}$, so $R<1\iff D_\Delta<0$;
  good-sign at leading order is two-sided negative interval discrepancy,
  an AB/Sturmian balance condition on the reflected interval.

- **L2-R16 — Reflected Minimizer Law** — *Numerical evidence / theorem target (T1).*
  On all tested positive-defect parent-anchor panels,
  $r_\Delta=p+\kappa-h\pmod{n}$ for a row-dependent constant $\kappa$.
  Verified on 455 cells: 325 on the $(84/53,1054/665)$-parent h64 panel
  at rows $(149,93),(485,305),(1997,1259),(3929,2477),(7205,4545)$; 130 on the
  extended $1054/665$-parent panel at rows $(1539,970),(4701,2965)$.
  Good-sign holds on 115/130 cells of the extended panel; failures
  concentrated in small rows.
  Named exception: **boundary cancellation case** $(4701,2965)$, $h=32$ —
  reflected minimizer and good-sign hold but closure fails due to large
  $T_{\mathrm{drift}}$ at a $\Pi$-change event.

### Theorem Targets T1–T5

- **T1 — Reflected Minimizer Theorem**: $r_\Delta=p+\kappa-h\pmod{n}$ for
  positive-defect same-cylinder parent-anchor class.
- **T2 — Reflected Interval-Balance / Good-Sign Theorem**: $A_\Delta<B_h<1$
  holds beyond a finite small-row regime, as an AB/Sturmian count inequality
  on the reflected window (L2-R15).
- **T3 — Exponential Transported Source-Mass Bound**: aligned transported arc
  masses $M_I(h)\ge0$, $N_{II}(h)\ge0$ in the good-sign regime (closes the
  arc factorization of L2-R13 together with T2).
- **T4 — Transport-Spike / $\Pi$-Change Classification**: large $T_{\mathrm{drift}}$
  events tied to $\Pi$-change or segment-word-flip events; explicit local bound
  via the L2-R9 cocycle formula.
- **T5 — Small-Row Boundary-Cancellation / Finite-Exception Handling**: cases
  such as the boundary cancellation case $(4701,2965)$ should either vanish by
  scale or be finitely auditable.

---

## Notation And Glossary

Quick-reference table for symbols and terms used in the Content fields above.
For full derivations follow the file pointers in each entry.

### Row And Word Parameters

| Symbol / Term | Definition |
|---|---|
| $n$ | Length of parity word (number of Collatz steps per cycle period); row index |
| $u$ | One-count of parity word (number of odd steps); $0 < u < n$ |
| $v$ | Balanced-strip threshold: the AB minimax applies on $v \le u < 2v$ |
| $z$ | Complement count $z = n - u$ (number of even steps) |
| $D$, $D(n,u)$ | Cyclic denominator $2^n - 3^u$; positive-denominator rows have $D > 0$ |
| Row $(n,u)$ | Pair indexing all parity words of length $n$ with $u$ odd steps |
| Parity word $b$ | Binary string $b \in \{0,1\}^n$ encoding the parities of Collatz iterates in one period |
| AB word / $A/B$ necklace | Balanced upper-mechanical parity word built from blocks $A=10$, $B=110$; the row-floor maximizer |
| Gap necklace $g$ | Cyclic sequence of gap sizes between consecutive 1-bits in a parity word |

### Rational Cycle Quantities

| Symbol / Term | Definition |
|---|---|
| $\rho(b)$, $\rho_k(b)$ | Cyclic numerator of $b$; $\rho_k$ is the numerator at rotation $k$ |
| $x(b)$ | Rational cycle value $x(b) = \rho(b)/D$ |
| $x_t$ | AB fixed/profile coordinate at cyclic phase $t$: $x_t=\rho_t/D$ in the AB cocycle profile |
| $\rho_{\min}(n,u)$ | Minimum cyclic numerator over leading-one words in row $(n,u)$ |
| $m_A$, $M(n,u)$ | AB row-minimum coordinate $m_A = \min_i x_i(b_A) = \rho_{\min}(n,u)/D$ |
| $h_A(t)$ | AB height profile $h_A(t) = X_A(t) - m_A$ at step $t$ |
| $x_{\mathrm{circ}}(n,u)$ | Rational circuit cycle value $\rho_{\min}(n,u)/D$ (smallest rational member in row) |

### AB Stability Cell And Defect

| Symbol / Term | Definition |
|---|---|
| $G_A^-(w)$ | One-sided Archimedean envelope defect: $\frac{1}{m_A}\max_t(h_A(t)-h_w(t))_+$ |
| $\mathcal{D}_{\mathrm{AB}}(f,C_{\mathrm{AB}})$ | AB stability cell $\{w : m(w)\ge f m_A,\; G_A^-(w)\le C_{\mathrm{AB}}/n\}$ |
| $f$ | Floor-ratio lower bound in the stability cell (working value $0.15$) |
| $C_{\mathrm{AB}}$ | Stability-cell defect tolerance (working value $10$) |
| $r(b)$, $r$ | Defect $r = L - m$: difference between local-minimum count $L$ and Hercher's $m$; also rotation index |
| $\Delta_S(n,u)$ | Finite-shell deficit: AB lead over the nearest Hamming-$S$ competitor |

### Integer Shadow And Triangular Address

| Symbol / Term | Definition |
|---|---|
| $R$ | Parity-cylinder least residue $R \in [0,2^n)$; the integer orbit seed |
| $R_j$ | Parity-cylinder residue at minimum root $j$ of a cycle candidate |
| $\ell_t$ | Triangular address bit at step $t$: $\ell_t \equiv w_t - q_t \pmod{2}$ |
| $B$ | Low-entry cap $B(n) = \lfloor \alpha n \rfloor$; $R < 2^B$ is the low-entry condition |
| $q_t$ | Integer shadow at step $t$: the value the integer orbit takes on the zero-address suffix |
| $X_t(w)$ | Rational fixed-point orbit value at step $t$ for word $w$ |
| $A_t$ | Product of branch maps $\prod_{m<t} a_{w_m}$; used in $X_t = q_t + A_t E$ |
| $E$ | Normalized return gap $(T_w(R)-R)/\delta$; measures how far the orbit misses exact return |
| $P_t$ | Propagation factor $3^{S_t}/2^t$: multiplicative gap between rational orbit and integer shadow |
| $T_w$ | Return map induced by parity word $w$ on the parity cylinder |
| $C_0, C_1$ | Accelerated Collatz maps: $C_0(x)=x/2$ (even) and $C_1(x)=(3x+1)/2$ (odd) |
| $\Theta_{\mathrm{all}}(f,\sigma)$ | Pullback fence threshold: positive lower bound on $E$ under stability cell hypothesis |

### Selector-Gap / Cap Geometry

| Symbol / Term | Definition |
|---|---|
| $T_{\mathrm{act}}$ | Set of active AB phases (valley positions where the AB orbit touches the floor envelope) |
| $\ell_p, o_p, c_p$ | Segment data at active phase $p$: cap depth, 3-adic exponent, affine offset |
| $\Pi_p$ | Cap modulus $3^{o_p}$ at phase $p$ |
| $j$, $q_j$ | Support index and support point for the AB/Sturmian support: $q_j=\lfloor jn/u\rfloor$ and gap word $g_j=q_{j+1}-q_j$ |
| $b$ | Entrance position used to build the transport-to-entrance table and hence the active-cell interval for phase $p$ |
| $\varepsilon$ | Centering parameter in the active-cell constructor: $\varepsilon=\text{centered\_gate}/n$ |
| $h_t$ | Center threshold at comparison phase $t$: $h_t=(x_t-m_A)-\varepsilon m_A$ |
| Comparison phase $t$ | Cyclic comparison index used in order/center inequalities; the constructor ranges over the full cyclic set $t\in\{0,\dots,n-1\}$ |
| $q_p(Q)$ | Transported cap coordinate at phase $p$: $q_p(Q)=(2^{\ell_p}Q-c_p)/\Pi_p$ |
| Transport dependence on $b$ | For entrance $b$ and phase $p$, $\ell_p=(b-p)\bmod n$; $o_p$ and $c_p$ are computed from the AB bits on that cyclic segment, so $(\ell_p,o_p,c_p)$ depend on the pair $(b,p)$ rather than on $p$ alone |
| Floor inequality | Lower endpoint family $q_p(Q)\ge f m_A$, i.e. $Q\ge \left\lceil(c_p+\Pi_p f m_A)/2^{\ell_p}\right\rceil$ |
| Cap inequality | Upper endpoint family $q_p(Q)\le m_A$, i.e. $Q\le \left\lfloor(c_p+\Pi_p m_A)/2^{\ell_p}\right\rfloor$ |
| Order inequalities | For each comparison phase $t$, $q_t(Q)\ge q_p(Q)$; equivalently $A_{p,t}Q+B_{p,t}\ge0$ with $A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t$ and $B_{p,t}=-c_t\Pi_p+c_p\Pi_t$ |
| Center inequalities | For each comparison phase $t$, $q_t(Q)-q_p(Q)\ge h_t$ where $h_t=(x_t-m_A)-\varepsilon m_A$; equivalently $A_{p,t}Q+B_{p,t}-\Pi_t\Pi_p h_t\ge0$ |
| Sign rule for $A_{p,t}$ | In the constructor, $A_{p,t}>0$ contributes a lower bound, $A_{p,t}<0$ contributes an upper bound, and $A_{p,t}=0$ gives only a feasibility check |
| $\alpha_p, \beta_p$ | Lower and upper cap endpoints at phase $p$; $\alpha_p$ is the max of all lower bounds from floor/order/center and $\beta_p$ is the min of all upper bounds from cap/order/center. In particular $\beta_p = \lfloor(\Pi_p m_A + c_p)/2^{\ell_p}\rfloor$ when the cap bound is the active upper endpoint |
| $W_p$ | Harmful window width $W_p = \beta_p - \alpha_p + 1$ at phase $p$ |
| $r_Q$ | 3-adic compatibility residue $r_Q \equiv 2^{-\ell_p}c_p \pmod{\Pi_p}$ |
| $H_p$ | Harmful middle set $[\alpha_p,\beta_p]\cap(r_Q+\Pi_p\mathbb{Z})$; $H_p=\varnothing$ is the selector exclusion target |
| $\tau_p$ | Selector gap value $[\beta_p - r_Q]_{\Pi_p}$; $\tau_p \ge W_p \Leftrightarrow H_p=\varnothing$ |
| $\Lambda_p$ | Central mixed formula value; $\Lambda_p = \tau_p$ (proved identity) |
| $\mathrm{SelGap}_A(w)$ | Global selector gap $\min_{p\in T_{\mathrm{act}}}(\tau_p - W_p)$; target: $\ge 0$ |
| $P_p, Q_b$ | Cap residue and boundary quantities; $P_p > 0$ iff cap does not wrap (L5-Cap-3) |
| $\delta_p, B_p$ | Reduced-gap and upper-width bounds at phase $p$ in the cap-3 criterion |
| `window_type` | Endpoint-provenance label for a nontrivial active cell: `source_family(lower)-to-source_family(upper)`. Thus `center-to-cap` means the lower endpoint is set by a center inequality and the upper endpoint by a cap inequality |
| Phase `2` in current data | Not a special constructor phase.  Its repeated appearance as winning comparison phase on current negative-selector cells is an empirical observation, not a definition |

### Selector Lift Gap

| Symbol / Term | Definition |
|---|---|
| $m_p$ | Required 2-adic lift depth at phase $p$: $m_p = n - p$ |
| $h_p$ | Low-depth ceiling $h_p \approx \lceil\log_2 W_p\rceil$ |
| $R_p$ | Phase AB remainder at active phase $p$ |
| $s_p$ | Low-depth selector candidate in $H_p$ |
| $\Delta_p$ | Selector lift gap $m_p - v_2(R_p + s_p D)$; target: $\Delta_p > 0$ |
| $\mathcal{O}(p)$ | Local AB / Ostrowski symbolic state at phase $p$ |
| $v_2(\cdot)$ | 2-adic valuation |

### Carry / Terminal Boundary

| Symbol / Term | Definition |
|---|---|
| $\kappa_J$ | Terminal carry value at boundary position $J$ |
| $a_J, c_J$ | Terminal carry alignment quantities at position $J$ (Lemma D.1) |
| $\eta_m^\pm$ | Signed window coordinate at depth $m$; characterizes $H_{p^*}\ne\varnothing$ (Lemma A) |

### Rho Cascade And Ladder

| Symbol / Term | Definition |
|---|---|
| $G_k$ | Mean-normalized layer variable $G_k = F_k/(4/3)^k$ in the dyadic affine cascade |
| $F_k$ | Cascade layer value $(2^{n+3}-\rho)/3^u$ |
| $H(u,z)$ | Centered-walk endpoint sum $\sum_{t=0}^{u-1}2^{t+\lfloor tz/u\rfloor}3^{u-1-t}$ |
| $A_q - 2A_r$ | Oriented transfer slack; positive iff transferring a gap unit from $q$ to $r$ increases $R(g) = \min_i F_i(g)$ |
| $\lambda_0$ | Per-period growth factor for a primitive block: $\lambda_0 = 2^{U+Z}/3^U$ |

### Hercher / Cycle-Size Parameters

| Symbol / Term | Definition |
|---|---|
| $K$ | Number of odd members in a nontrivial integer Collatz cycle |
| $L$ | Number of local minima in the Hercher cycle model; also suffix length $L = N - B$ in IAP |
| $m$ | Local-minimum count in a parity word / cycle; also the Hercher $m$-cycle parameter |
| $\delta$ | Algebraic value of $(K+L)/K$ for a cycle |
| $N_j$ | Odd-step trajectory value at step $j$ of an integer Collatz cycle |
| $N$, $N_0$ | Barina range cap $N_0 = 114{,}208{,}327{,}603$; cycle lengths $n \le N_0$ discharged by cold-row mechanism |
| $n_0$ | Finite-front threshold for L7: $n_0 = 217{,}932{,}343{,}849$; for $n > n_0$, L7 closes cycle exclusion given D4 |

### Diffuseness And Torus

| Symbol / Term | Definition |
|---|---|
| $E/m$ | Diffusion index (Hercher): number of distinct contributing blocks divided by total blocks $m$ |
| $p_i$ | Block contribution share for run-block $i$; $\sum_i p_i^2$ measures concentration |
| $\Xi$ | Torus closure coordinate (correction sum); must equal $R$ for an integer cycle to close |
| $d_H(b, b')$ | Hamming distance between parity words $b$ and $b'$ |
| $\mathrm{prox}(b, b') $ | Proximity $n - d_H(b,b')$: number of matching bits |

### Algebraic Structures

| Symbol / Term | Definition |
|---|---|
| $\operatorname{SNF}(A_b)$ | Smith Normal Form of cyclic parity matrix $A_b$; $= \mathrm{diag}(1,\ldots,1,|D|)$ |
| $A_b$ | Cyclic parity matrix for word $b$; integer solutions to $A_b x = 0$ are Collatz cycles |
| Christoffel word | Lower or upper mechanical word with slope $u/n$; coincides with AB extremizer in the balanced strip |
| Beatty / Ostrowski | Beatty sequence and Ostrowski numeration (continued-fraction base of $u/n$) used in cap geometry and selector analysis |
| ABC program | Unified framework: **A** (Archimedean floor/envelope), **B** (Beatty/S-adic mechanical words), **C** (Carry/2-adic admissibility); $S=\{2,3,\infty\}$ |
| Cold row / hot row | Cold: $m_A < 2^{71}$, discharged by AB minimax + Barina.  Hot: $m_A \ge 2^{71}$, requires full IAP certificate |
| Hercher bridge | First post-Barina hot row at $(n,u) = (217{,}976{,}794{,}617,\; 137{,}528{,}045{,}312)$
