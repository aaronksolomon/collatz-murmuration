# Research Priorities

Active research queue for Collatz and generalized Collatz exploration. This
document is separate from `TODO.md`, which tracks repository modernization,
workspace cleanup, documentation, and code structure.

Use this list for mathematical experiment sequencing. When a thread produces
stable formulas, helper code, or regression examples, port those artifacts back
into package modules, tests, or focused research notes.

## Current IAP / L1B / L5 Probe Order (2026-06-28)

The current proof-outline v4 bottleneck is the L1B-to-L5 interface: complement
branch closure, D3/L5B theorem lift, and the L5-main selector separation
problem.  All IAP proof documents are now organized under
`docs/research/integer-admissibility/`.  Treat
`docs/research/integer-admissibility/l1b-work.md` as the working L1B handoff
note and `docs/research/integer-admissibility/floor-phase-selector-work.md` /
`docs/research/integer-admissibility/terminal-carry-rigidity-proof-work.md` as
the floor-phase proof ledgers.

**Floor-phase selector status (2026-06-28):** The normal form, top-interval
reformulation, Beatty formula (corrected, $X$ is odd), Christoffel recursion,
$D<M$ criterion, Hensel one-candidate reduction, backward deficit ray, and
discrete-log forbidden set are all proved (Lemmas A–E in the terminal-carry
ledger).  Sweep n≤10000 shows zero violations; protection is universally via
Hensel non-lift with slack ≥ 1 for all n > 147.  The tight-lift finite front
(slack = 1 at $(131,82)$, $(139,87)$, $(147,92)$) is certifiable directly.
The AB Beatty defect path $\eta_k = [-N3^{-u}-h]_{2^k}$ is the algebraic
object; the target is $\eta_m^\pm \notin [-L+1,0]$ via boundary-branch
repulsion within bounded q-span.  Boundary-branch repulsion is empirically
supported (max observed q-span = 12); the automaton closure step (Lemma F via
symbolic finite-state descent) is the remaining proof target.

The immediate research/probe order is:

1. **D3/L5B theorem lift audit.**  Verify theorem-scope hypotheses for the
   local L5B no-shield lemma: suffix length $N-B\ge2$, exact internal indexing,
   endpoint tie policy, no singleton leakage, and finite/front exceptions.
2. **Survivor funnel probe on stress rows.**  Track counts through
   low-entry -> floor gate -> stability gate -> HSE -> terminal-deficit-1 ->
   no absorber -> no ridge -> harmful-middle -> selector failure.  The decisive
   statistic is whether candidates ever reach a harmful-middle / selector
   failure after all routing filters.
3. **Adversarial bounded-excursion DP.**  Do not attempt a Sturmian-only proof.
   Search for the weakest singleton invariant that excludes the formal
   all-ones/no-up-mismatch obstruction: fixed weight, bounded ones-run, prefix
   surplus, predecessor feasibility, and $q_B<2^{2B}$-type constraints.
4. **Floor-phase top-interval avoidance.**  Keep this as a tractable special
   case of L5-main: prove or structurally explain why
   $X=[N3^{-u}]_{2^{n-p^*}}$ avoids $[M-h,M-h+L-1]$ for theorem-scope rows.
5. **Large-defect complement.**  Audit the AB high-band Barina condition and
   use the discrepancy recurrence to look for mismatch-history invariants.
   This remains a genuine open branch, not near closure.

### TNH-Gen Research Tasks

For all substantial Collatz proof/review runs, include
`working_data/tnh_gen_problem_space_primer_20260622.md` first, then current
problem notes.  Prompts should ask for broad directions, reductions,
invariants, simplifications, and failure modes unless deliberately auditing a
specific subclaim.

Launch or maintain these five broad review packets when useful:

1. **D3/L5B theorem-lift audit:** ask for missing hypotheses, indexing risks,
   finite exceptions, and the shortest clean theorem statement.
2. **Singleton invariant search:** ask what 2-adic/predecessor/run-length
   invariant could replace the failed Sturmian-only bounded-excursion route.
3. **Large-defect complement review:** ask for routes from the defect normal
   form and discrepancy recurrence to an exclusion or Barina high-band bridge.
4. **Floor-phase interval avoidance:** ask for Beatty/Ostrowski/Christoffel or
   mixed 2-adic approaches to excluding the top interval.
5. **L1B/L5 broad route review:** ask for independent solution directions,
   simplifications, alternative normal forms, or proof architecture changes.

## Current Ranking And Session Policy

The $Q_{\text{odd}}$ boundedness push produced a useful negative result:
after powers of $3$ are stripped from the denominator, every orbit lies in a
fixed odd-denominator numerator fiber `p -> p/2` or `(3p+q)/2`.  This makes
the rational boundedness problem at least as hard as ordinary integer Collatz
and does not provide a more tractable ambient space.

The Hercher / Knight / integer-admissibility probes are also mostly negative as
signal searches.  They indicate that word geometry strongly structures
$\rho$, but $D\mid\rho$ and realized integer near-returns behave like a sparse
denominator-residue overlay.  Weak correlations exist, but not a robust route.

The active priority has split into two useful tracks.  The shifted-$\rho$
recurrence remains the clean numerator-structure track: dyadic affine cascade,
Haar/Walsh recurrences, multiplicative-cascade tail behavior, and fixed-row
moment dynamic programs.  In parallel, integer-supply and generalized `mx+q`
work should be treated as active structure-mining, not only as comparison
controls.  The repeated negative result is narrower: direct
$D\mid\rho$ / $\rho\bmod D$ signal hunting mostly dissolves into residue
complexity.

Recent update: assuming local ladder, the Hercher-facing high-frontier probe has
produced a concrete theorem target rather than another broad signal search.  For
$R=\rho_{\min}/\rho_{\min,\text{AB}}\ge 0.90$, adversarial `min-eff` searches
support the conservative bound $E/m\ge 0.80$, where $E$ is the effective
Hercher block count.  This is best treated as a recurrence-side structural
statement with possible later Hercher-cycle use; fixed small top-$k$
concentration bounds have been rejected.

Assuming this theorem for exploration, the first application should be a narrow
Hercher-local-minimum affine test: ask whether the effective block spread
improves any residual or reciprocal-load inequality for high-$R$ candidates.
Do not treat it as a direct $D\mid\rho$ or boundedness tool without that
intermediate leverage.

First application result: the high-$R$ / $E/m\ge0.80$ condition strongly
separates reciprocal load and block spread from random fixed-row words, but it
does not visibly improve residual density, missing denominator bits, or
denominator absorption.  Its value remains structural unless a specific
Hercher/Simons inequality can use the load-spread constraint.

Integer-supply update: the broad supply thread now lives in
`integer-supply/trajectory-structure-supply.md`, with the focused theorem candidate in
`integer-supply/integer-tree-cylinder-program.md`.  The current read is stronger than a
generic dashboard result: row supply matches the near-critical parity
large-deviation slope, conditional $m$ is mostly fixed-row-like, high AB floor
is a low-Haar-loss placement tail, and endpoint return is weakly coupled to
floor/loss.  A naive outgoing-prefix continuation model failed, but
two-sided Haar-rooted cylinders show large integer-vs-symbolic lift.  The
active question is whether these integer-favored cylinders suppress the
low-loss/high-floor completion tail.

Latest integer-cylinder update: the simple named-cylinder tail channel has
been narrowed.  Raw visible cylinder bits do not create a proof-sized symbolic
low-loss/high-floor tail, and root-visible matched controls can carry as much
dangerous tail as the named cylinders.  The robust signal is instead the
recurrence-backed scale/cap obstruction: dangerous high-floor/low-loss cohorts
have small candidate minimum scale, only about `2.2--2.4` bits of profile
slack in sampled frontiers, and $\Xi/R$ caps near `0.02` after an `+8` bit
scale gap.  The active proof-facing target is therefore a certified
candidate-minimum/profile-slack envelope plus a finite-minimum/integrality
cutoff; triangular residue and cylinders are supporting supply strata.

Step 3 closure-cocycle update: the integer-contact thread has a sharper
proof-sequence successor in `integer-admissibility/step3-closure-cocycle-proof-sequence.md`.  The
central variables are now the fixed-coordinate orbit $X_j(w)$, the
cylinder-residue orbit $R_j(w)$, the carry/source cocycle $\kappa_j$, and the
normalized base-lift closure error $K_j(w)$.  For this thread, prioritize the
foundational lemma sequence and restricted AB-perturbation barrier before
returning to broad data scans.

Latest Step 3 update: low-entry supply now closes asymptotically for fixed
linear caps.  AB minimax and Lemma M put a genuine cycle minimum below the cap,
the residue-lift identity forces a lift-zero root, and the triangular address
lemma turns that root into a zero high-address tail.  The current hard bridge
has moved downstream: prove that the supplied low-entry shadow violates the
AB-centered lower fence through global pullback or the Step 4 upper-contact
branch.  Treat H2/H4 only as audit families, not theorem coordinates.

Centered-envelope update: the bridge has narrowed to the exact suffix-affine
coordinate

```math
X_{B+t}=P_tX_B+H_t.
```

The centered probes then produced a fortunate simplification.  The active
theorem target is no longer scale transfer as the first step; it is direct
centered AB-envelope damage:

```math
\ell_j=0\ (B\le j<n-C)
\quad\Longrightarrow\quad
G_A^-(w)\gg 1/n.
```

The current Step 4 object is the shifted AB-ridge lower-hull margin
$\mu_s(X;f)$.  The strong continuum template is:

```math
\inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta.
```

Empirically, forced low-entry records place low word height against high
shifted AB-ridge coordinates.  Expanded basins, the lower-hull $\tau_R$
diagnostic, and scale transfer $X_B\gg R_H+\operatorname{edge}_n$ remain useful
mechanisms and fallback routes, but after the endpoint split the current
proof-facing statement is the shifted-margin / endpoint-height obstruction.
The existing AB $C/n$ work
should be followed through the centered defect coordinate $G_A^-$ directly.
Active-well localization is only a derived interpretation and must specify its
distance scale; avoid importing generic H2-shell complexity into the Step 3
theorem statement.

Latest Lemma 5 refinement: the shifted-margin obstruction now splits by the
upper endpoint AB ridge height.  High-endpoint bad cells give fixed centered
defect immediately and are incompatible with Lemma 1's
$G_A^-(w)\le C_{\text{AB}}/n$ stability cell for large rows.  The remaining
mechanical Step 4 debt is the low-endpoint residual:

```text
low endpoint ridge + forced zero-address suffix + upper-band endpoint
  -> adjusted-envelope no-gap.
```

This makes Lemma 1 and the suffix-band upper gate $M$ more central.  Lemma 1
should be split into the centered-cell coordinate statement
$m(w)\ge f m_A$, $G_A^-(w)\le C_{\text{AB}}/n$ and the harder
cycle-to-cell import.  Lemma 2 should be split into the exact zero-tail
equivalence and the now-closed asymptotic low-entry supply theorem, with the
older entry-barrier route kept only as a diagnostic fallback for generic
AB-like words.
Do not treat the high-endpoint centered-defect discharge as bypassing Lemma 5;
it is a case split inside the Lemma 5 proof.

Latest global-pullback refinement: the integer-contact bridge is no longer a
suffix-only problem.  Low entry gives an exact rooted integer shadow

```math
X_{j+t}=q_t+A_tE,
\qquad
E=\frac{T_j(R_j)-R_j}{1-3^u/2^n}.
```

Lemma 1 supplies a global AB lower fence, so small centered damage forces

```math
E\ge
\Theta_{\text{all}}(f,C/n)
:=
\max_t
\frac{(f+h_A(j+t)/m_A-C/n)m_A-q_t}{A_t}.
```

The new main theorem target in the supplied exact-cycle branch is
$\Theta_{\text{all}}(f,C/n)>0$.  The suffix upper gate remains important as a
Step 4 exploitation branch, but high suffix can merely move damage outside the
suffix.  Use `tools/probe_high_suffix_escape.py` to track suffix slack and
global slack separately.

Latest L5 cap-residue update: the leading L5-main route is now the
cap-residue exclusion split in `integer-admissibility/lemma5-cap-residue-sublemmas.md`.  The three
debts are legal fiber normalization, cap endpoint dominance, and the dyadic
cap-residue gap.  The live hard-core spike is
`integer-admissibility/lemma5-cap3-followon-spike.md`, with `integer-admissibility/lemma5-cap-residue-core-spike.md` now
serving as the long source ledger.  The local Cap-3 floor/P-bucket algebra is
now reduced to the harmful-middle selector

```text
Q_b in H_p
  -> L5B upper gate, centered damage, or finite listed exception.
```

The equivalent contact-residue form is
$(R_p+d_p\mathbb Z)\cap[C_p,F_p]\ne\emptyset$.  This makes
`integer-admissibility/lemma5b-final-scale-proof.md` part of the active Cap-3 bridge, not only a
Step 4 side branch.  The old right-side sign branch $q_p(Q_b)>m_A$ remains a
useful sufficient pattern in data, but it is no longer the sharp theorem
target.
The multi-contact / $\Xi_{i,j}$ program remains the main fallback if the
cap-residue gap fails, but raw contact generation is no longer the primary
proof debt because current data shows many generated contacts are same-fiber
or too weak.

Immediate L5 experiment ranking:

1. Prove the bridge from a theorem-scope $Q_b\in H_p$ hit to the L5B
   upper-contact suffix class, centered damage, or a finite exception.
2. Polish `integer-admissibility/lemma5b-final-scale-proof.md`: suffix-class hypotheses, indexing,
   strictness, constants, finite-front handling, and especially the endpoint
   no-shield invariant $r_i<K\Rightarrow S_M>K$.  Treat the stronger budget as
   a diagnostic unless extra endpoint-position hypotheses are available.
3. Extend probes from selected active cells to all active roots/endpoints and
   audit `harmful_middle_status` / `harmful_middle_route` labels.
4. Stress adversarial cap-residue searches for synthetic or high-row
   candidates with `harmful_middle_status=prefix_in_h`, positive $H_p$, or
   $\log_2(\delta/W)$ near `0`.
5. Keep two-contact $\Xi_{i,j}$ diagnostics on real and synthetic near-hard
   records as the fallback discriminator.
6. Plot the carry-mechanical coordinate
   $K_k=3^{S_k}r_2(s)+c_k-2^kA_{b+k}$ against $\Phi_k=nS_k-uk$.
7. Audit the singleton cap margin $\log_2 m_A<B<n/3$ and improve the
   row-aware growth bound if the crude $q_B<2^{2B}$ estimate is tight.
8. Treat pure low-address entropy starvation as diagnostic only unless it is
   strengthened by AB-centered hard-band hypotheses.

Possible unbounded-trajectory extension: the same AB-shadow machinery may have
a finite-stopping analogue distinct from the cycle closure argument.  For a
finite trajectory word $w$,

```math
T_w(x)=\frac{3^u x+\rho(w)}{2^n}
```

gives descent whenever $D(n,u)=2^n-3^u>0$ and

```math
x>\frac{\rho(w)}{D(n,u)}.
```

Thus a proof that every sufficiently large integer trajectory is eventually
shadowed by a positive-denominator prefix whose fixed-point threshold is no
larger than the AB envelope, with that envelope below a verified finite
stopping front, would rule out divergent orbits.  This is not currently the
main Step 3 path: it replaces exact low-entry / near-return closure by a
uniform prefix-selection theorem for arbitrary trajectories.  Keep it as a
separate exploration thread unless a probe shows that actual long trajectory
prefixes reliably enter row regimes where the AB threshold is small compared
with the starting value.

AB-neighborhood weighting update: the direct Lemma-D-style attempt to control
floor-weighted Lorenz prefixes by local AB moves has been sharpened and should
not be treated as a simple positive route.  Small Hamming shells around AB have
structured positive residuals: the winners are low weighted-loss,
low-deficit-area survivors that preserve most of the AB floor while shifting a
few early low-$\rho$ coordinates.  Plain Hamming distance, direct rooted
transport, and local arc profiles do not separate the residual-positive class
alone.  The best compact read is local-global: classify the AB move locally,
but bound its effect through low-$\rho$ rank displacement.  This parks the
naive weighted-move lemma as a direct proof path and makes it supporting
evidence for the rooted-word / cylinder-supply program.

Clarification for a possible Hercher analogue: the interesting generalization
is not to `mx+q` maps.  It is to search, inside the positive-integer primitive
local-minimum cycle setting, for a second Hercher-style admissibility
restriction where diffusion or block-spread is forced by local-minimum
structure, positivity, ordering, and reciprocal/load inequalities.  Treat this
as a future targeted integer-admissibility experiment over primitive rooted
word classes.

Generalized fiber check: `tools/probe_generalized_fiber_divisibility.py`
extends the same least-offset question to odd multipliers $m$ and offsets $q$.
For each word,
$q_0=|2^n-m^u|/\gcd(|2^n-m^u|,\rho_m)$ is the least admitting offset.  Exact
small rows recover the known `3x-1` cycles as $q_0=1$ controls, and factor-rich
rows such as the `m=5` family give structured low-offset subgraphs.  Low
$q_0$ is not consistently predicted by the current $\rho_{\min}$, block
diffuseness, local-minimum, or run statistics, so this is not a solved
structure-to-divisibility route.  But it remains valuable as generalized
Collatz structure in its own right, especially when combined with integer
supply and `Q_{\text{odd}}` fiber pictures.

Current working order:

1. **IAP floor-phase and terminal-carry closure.**  The floor-phase selector
   theorem is now the most tractable L5-main special case, with all surrounding
   lemmas proved and the target reduced to a single statement:
   $\eta_m^\pm \notin [-L+1,0]$ via boundary-branch repulsion within bounded
   q-span.  Use `integer-admissibility/floor-phase-selector-work.md` for the
   proof ledger, `integer-admissibility/terminal-carry-rigidity-proof-work.md`
   for Lemmas A–F and the automaton closure target.  The active tool is
   `tools/certify_lemma_f.py` and `tools/lemma_f_symbolic_automaton.py`; the
   next target is designing the quotient from extremal traces and showing no
   accepted AB/Sturmian path stays in the bad mismatch cylinder past q-span
   $B_{\rm rep} \le 12$.
2. **D3 L5B theorem lift.**  Scope audit for the local no-shield lemma:
   every theorem-scope L5B suffix must have $N-B \geq 2$, exact internal
   indexing, consistent endpoint tie policy, no singleton or front leakage.
   Local algebra is theorem-ready; remaining debt is scope alignment.
   See `integer-admissibility/l1b-work.md` §1.4 and `tools/audit_theorem_scope.py`.
3. **Survivor funnel on stress rows.**  Run `tools/probe_survivor_funnel.py`
   on near-convergent rows to determine whether L5-main is ever reached
   after all routing filters (low-entry → floor gate → stability gate →
   HSE → terminal-deficit-1 → no absorber → no ridge → harmful-middle →
   selector failure).
4. **Adversarial bounded-excursion DP.**  See
   `integer-admissibility/l1b-work.md` §4.  For each row and each start $s$,
   compute $\min_w \max_{j\leq v}(Y_{s+j}-Y_s)$ under singleton constraints.
   Reveals which invariant (fixed weight, bounded run, prefix surplus,
   predecessor feasibility, $q_B < 2^{2B}$) is sufficient to exclude the
   all-ones obstruction.
5. **Step 3 integer-itinerary / AB-mismatch bridge.**  Work from
   `integer-admissibility/step3-closure-cocycle-proof-sequence.md`,
   `integer-admissibility/step3-closure-cocycle-probe-log.md`, and
   `integer-admissibility/step3-integer-itinerary-ab-mismatch-spike.md`, with new append work in
   `integer-admissibility/step3-centered-envelope-working-log.md` and the theorem-facing ledger in
   `integer-admissibility/integer-admissibility-proof-outline.md`.  The immediate target is the
   global pullback barrier:

   ```math
   \Theta_{\text{all}}(f,C/n)>0.
   ```

   The shifted-margin lower-hull lemma remains the upper-contact / Step 4
   exploitation branch:

   ```math
   \inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta.
   ```

6. **Tail/cap certification with integer-supply strata.**  Keep
   `integer-supply/integer-tree-cylinder-program.md` as the active theorem candidate, but do
   not treat named cylinders as the main symbolic mechanism.  The immediate
   target is a certified scale/cap optimizer for high-floor / low-loss fixed-row
   words, maximizing candidate minimum and profile slack.  The concise
   proof-facing H2 artifact is `docs/research/ab-minimax/ab-h2-large-row-deficit-proof.md`.
   Pair the resulting envelope with finite minimum/integrality checks.
   Use triangular residue counters and Haar-root-visible cylinders to test
   whether actual integer supply reaches the certified dangerous strata.
3. **Shifted-$\rho$ dyadic recurrence / Haar cascade.**  Formalize the exact
   affine recursion, martingale normalization, Haar/Walsh scale recurrences,
   tail mechanism, and fixed-row moment dynamic programs.  Keep the compact
   recurrence overview in `rho-cascade/rho-dyadic-affine-cascade.md` and the active
   row-conditioned analysis in `rho-cascade/rho-fixed-row-cascade-analysis.md`, including
   the high-frontier effective-diffuseness theorem target.  Treat this as the
   main source of new structural information about $\rho$.

   **New sub-direction: cascade characteristic function to modular density.**
   The moment DP and the modular DP (`probe_rho_modular_dp.py`) share the same
   right-to-left recurrence.  The moment DP outputs $\mathbb E[\rho^r]$; the
   modular DP outputs $\Pr(D\mid\rho)$.  The bridge is the characteristic
   function:
   $$\Pr(D\mid\rho) = \frac{1}{D}\sum_{k=0}^{D-1}\hat\mu(k/D), \qquad
     \hat\mu(\xi) = \mathbb E[e^{2\pi i \xi\rho}].$$
   The cascade factorizes $\hat\mu(\xi)$ as a product over bit positions.
   A literature review (2026-06-08) found no prior work doing this for the
   Collatz parity cascade specifically.  Active questions: (a) does the product
   formula give a tractable closed form for small rows; (b) does it explain the
   zero-candidate rows by showing $\hat\mu(k/D) = -1/(D-1)$ for all
   $k \ne 0$; (c) can it bound or predict $\Pr(D\mid\rho)$ for rows outside
   the modular DP's feasible range.  See
   `docs/research/collatz-literature-survey.md` §7 for context.

   **CF probe survey results (2026-06-08):** Five probe families across 14
   rows ($D$ up to 500 K) all failed to find a generic spectral signal:
   Gaussian/moment approximation gives $1/D$ regardless of row class;
   subgroup coset structure does not explain $|\hat\mu|$; cascade-generator
   orbits carry no elevated CF mass; $\text{rms}\times\sqrt{D}$ and peak
   phase are unstructured and do not separate zero from open rows.  One exact
   positive result: for $n=2u$ rows, arithmetic-progression singletons
   $\{a,a+2,\ldots,a+2(u-1)\}$ satisfy $\rho_\text{AP}(a)=2^a\cdot D
   \equiv 0\pmod{D}$, which fully explains the elevated singleton-subclass
   density.  The obstruction in zero rows is not detectable by any aggregate
   spectral statistic tried.  If revisited, the natural next step is a direct
   algebraic identity forcing $\sum_k\hat\mu(k/D)=0$ for zero rows.
   Full survey: `docs/research/rho-cf-spectrum-probe-survey.md`.
4. **Negative integer-admissibility overlay.**  Frame the Hercher / Knight /
   divisibility probes as evidence that word shape does not strongly condition
   $D\mid\rho$.  A future useful target is a negative/equidistribution theorem
   for $\rho\bmod D$ over structured word classes, not another broad signal
   hunt.
5. **Finite-stopping / no-divergence shadow analogue.**  Keep this as a
   low-priority but potentially high-leverage cousin of Step 3.  The theorem
   shape is: above a verified threshold $X_0$, every trajectory has some
   positive-denominator prefix $w$ with $\rho(w)/D(n,u)<x$, hence
   $T_w(x)<x$.  AB minimax can supply a row-wise worst-case fixed-point
   threshold, but the missing bridge is a uniform prefix-selection result for
   arbitrary trajectories rather than cycle-supplied near-return windows.  A
   first probe should replay many large starts and record the first
   positive-denominator descent prefix, its row, AB threshold, and margin
   against the start value.
6. **Integer-supply cross-domain dashboard.**  Maintain saved forward terminal
   supply and survey supplied words against AB, random fixed-row baselines,
   $\rho$/Haar mass, Hercher quantities, and modular context.  The immediate
   practical search direction is now in service of the cylinder program:
   diverse forward terminal supply, rooted-cylinder atlases, cumulative
   concentration tables, and conditional low-loss extension tails.
6. **Block-level residual and cycle-condition sharpening.**  Study
   $\rho(b)-D(n,u)x$, $D\mid\rho$, parity-cylinder distance, reciprocal-load
   pressure, local-minimum count, and rise/fall spacing in the same tables.
   Keep this parked unless it is driven by a concrete metric or negative
   theorem.
7. **Symbolic power cosets as algebraic support.**  Use the PCS notebooks and
   `generalized-cycles/symbolic-power-coset-mining.md` to clarify admissible parity cylinders,
   affine semigroup/coset structure, and symbolic constraints on prefix
   recurrences.  Keep this supporting and formula-driven unless it exposes a
   concrete admissibility invariant.
8. **Generalized `mx+d` extensions.**  Use generalized maps both as comparison
   laboratories and as a legitimate generalized-Collatz project.  The new
   $Q_{\text{odd}}$ fiber result makes stable denominator fibers literal
   `3x+q` systems, and recent `mx+q` rasters show a mixture of chaotic residue
   texture and regular islands worth preserving.
9. **Torus cycle closure equation.**  Promote from visualization track to a
   concrete analytic thread.  The cycle condition telescopes to an exact torus
   equation $\sum_{j:\text{odd}} \log_2(1+1/(3N_j)) = \log_2(2^n/3^u)$; its
   right side is $\approx D/(3^u\ln 2)$ for near-critical rows, giving an
   exponential squeeze on both the peak and minimum trajectory values for any
   cycle.  Active next steps: add $\Xi$, $R$, and torus address $\theta(b)$
   columns to the cross-domain dashboard; run Experiments 1--3 in
   `torus-analytic/torus-cycle-closure-equation.md`.
9. **Direct $Q_{\text{odd}}$ boundedness.**  Park as a negative/clarifying
   result.  Reuse the fixed-fiber recurrences and denominator facts as
   background, but do not widen this into another main proof search.
10. **Local ladder proof closure.**  Park proof effort unless a recurrence-side
   or integer-admissibility use appears.  If it does, return to the proof with
   a clearer payoff.

Rationale:

- The dyadic/$\rho$ recurrence work gives real numerator structure: martingale
  normalization, tail behavior, rooted forcing recurrences, and fixed-row
  extremal geometry.  It should now be developed directly before asking what
  survives integer admissibility.
- Direct $Q_{\text{odd}}$ boundedness is not a simpler ambient problem.  It
  decomposes into fixed odd-denominator `3x+q` numerator systems and contains
  ordinary Collatz as the $q=1$ fiber.
- Denominator absorption and $D\mid\rho$ remain useful for integer-cycle
  questions, but current evidence says they are not well predicted by word
  shape alone.
- PCS/power-coset work is worth preserving because it may supply the algebraic
  language for admissible prefixes and affine cylinders, but it should feed the
  Hercher-$\rho$ bridge rather than become a separate cleanup sink.
- Hercher / Simons, generalized `mx+d`, and torus directions are still
  valuable comparison routes, but they should be activated by concrete
  admissibility, block-residual, or near-return questions.
- AB minimax and local ladder remain useful infrastructure for fixed-row cyclic
  numerator geometry.  They should not drive the next cycle of work unless a
  boundedness or integer-admissibility use appears.
- Knight's high-cycle result marks the balanced/Christoffel high-rational-cycle
  layer as known nearby literature.  Use it as a calibration point for the
  Hercher-$\rho$ bridge: the possible value here is not rediscovering the high
  cycle, but asking how $\rho_{\min}$ frontiers, block-term concentration, and
  positive-integer near-return windows diverge from that rational frontier.
- The first exact small-row divisibility-tree probe is negative for a direct
  ladder-to-integrality route: $\gcd(D,\rho)$ is broadly distributed through the
  $\rho_{\min}$ ascent landscape, and primitive exact hits are absent in the
  checked positive rows.  Treat this as evidence that any future progress on
  $D\mid\rho$ needs residue/distribution machinery for structured weighted
  sums, not only a sharper fixed-row numerator ordering.

## P1 Sequence Structure Survey

- [x] Reframe the active exploration target after the first AB weighted-survivor
  collapse test failed at reachable rows.
- [x] Build a shared comparison panel for integer near-return windows, random
  fixed-row rational necklaces, balanced-block controls, exact small rows, and
  selected generalized `mx+d` hits or near misses.
- [x] Put local-minimum block summaries next to row, weighted-floor, and residue
  summaries on that panel: $m$, $L-m$, run-pair profiles, block alphabets,
  $(n,u)$, $D$, weighted loss, and $\gcd(D,\rho)$ where feasible.
- [x] Test which statistics separate realized integer windows from broad
  $Q_{\text{odd}}$ parity-word geometry before promoting another narrow proof
  target.
- [x] Keep the Hercher / Simons leverage question open: ask whether rational
  block extremals, rational negative controls, or residue contrasts suggest a
  concrete integer m-cycle admissibility test.  Current answer: weak/noisy
  signal only; park as integer-admissibility overlay.
- [x] Test the local-minimum defect frame from
  `hercher/integer-admissibility-defect-program.md`: stratify exact and sampled rows by
  $L-m$ and ask whether absorption, residual distance, or Hercher-facing block
  constraints first push candidates away from the maximal-alternation boundary.
- [x] Move the Hercher admissibility question to
  `hercher/hercher-local-minimum-affine-program.md`: construct the local-minimum affine
  system and study the integer feasible region rather than quotient absorption
  statistics.  The first affine-system probe exists; active effort now shifts
  back to the shifted-$\rho$ recurrence.

Expected artifacts:

- active framing in `docs/research/sequence-structure-survey.md`;
- a compact cross-family survey table or tool, currently
  `tools/sequence_structure_panel.py` with its first note in
  `docs/research/cross-family-sequence-panel.md`;
- a narrowed follow-up only after the panel shows structure surviving the
  integer / rational / generalized contrasts.

Current reading:

- AB minimax remains a structural rational-cycle theorem and fixed-row extremal
  baseline, but the first weighted-loss survivor program did not turn it into a
  small arithmetic survivor class;
- Simons--de Weger and Hercher gain force by staying in the positive-integer
  m-cycle class, where local minima, reciprocal block estimates, verified
  thresholds, and congruence or residue restrictions remain available;
- the broader survey should expose where rational $Q_{\text{odd}}$ geometry is
  informative and where it is only a negative control because integer
  admissibility has been relaxed away;
- the current answer is mostly negative: $Q_{\text{odd}}$ gives clean rational
  coordinates and exact residue tests, but the observed integer constraints
  appear to live in the carry-back from rational coordinates to positive
  integer trajectory cylinders;
- the next route should stop asking for better $\gcd(D,\rho)$ statistics and
  instead ask whether the local-minimum affine system imposes size, ordering,
  spacing, or feasibility constraints when $m$ is large.

## P1 Integer Near-Return Survey

- [x] Scan medium-size integer excursions for pairwise near returns before the
  orbit falls below its starting value.
- [x] Rank the best near-return windows by absolute and relative endpoint gap.
- [x] Compare their cyclicized parity windows with same-row AB words where the
  AB model applies.
- [x] Decide whether pairwise integer near returns give a useful lower-end
  benchmark for what an AB-style verified-range argument must beat.
- [ ] Profile each promising row by the best realized return score and the
  largest AB floor ratio among comparably good long positive windows.
- [x] Add candidate-count and AB-floor quantiles to those row profiles so
  sparse long-row supply is not confused with a falling high-floor frontier.
- [ ] Improve positive long-row supply before interpreting the row $(317,200)$
  AB profile: either condition seed scans on sufficiently long large excursions
  or use a large-endpoint window rule that keeps nontrivial trajectory tails.
- [x] Run a controlled weighted-defect pilot around AB / mechanical words to
  distinguish weighted-loss drops from harmless centered-range excursions.
- [x] Add a rooted weighted-prefix pilot: AB-anchored recovery times and AB
  prefix-deficiency depth/area at the minimum-weight root.
- [x] Compare that pilot against the retained high-floor positive near-return
  survivor tables for rows $(65,41)$, $(149,94)$, and $(233,147)$.
- [x] Test whether weighted-loss and minimum-root early-mass filters collapse
  exact small-row and sampled larger-row survivors into an AB / mechanical
  language.
- [ ] Revisit broader weighted-loss or root-exposure statistics only if the
  sequence-structure survey shows a cross-family reason to sharpen that lens.
- [ ] Separate row arithmetic from word supply: estimate how often above-seed
  excursions realize the next positive and negative convergent-row candidates.
- [ ] Test whether an affine return-error inequality plus extremal bounds on
  the additive term can exclude some bad rows before a wide search.

Expected artifacts:

- reviewed integer-survey notes in `docs/research/near-neutral-trajectories.md`;
- reusable near-return diagnostics in `collatz.bridge_analysis` or `tools/`;
- focused row-profile tables for positive near returns after the medium-size
  survey metric is understood.

Current reading:

- the first scans make pairwise near returns a useful empirical lower-end
  benchmark, because the best long positive returns found so far sit well below
  the same-row AB floor;
- that does not yet measure the hardest AB-facing case. The next statistic is
  adversarial within each row: among long positive windows whose endpoint return
  is still competitive, how large can the cyclic AB-floor ratio remain?
- special rows predict return-error supply, but supply alone is not an
  exclusion theorem because the additive term can compensate for multiplicative
  row drift;
- the first AB defect pilot says coherent delayed recovery is expensive, but
  one giant drop saturates and repeated sorted drop/recovery blocks can become
  cheaper rather than additive.  The next statistic must track rooted weighted
  prefix suppression before recovery;
- the first AB-anchored recovery panel does track the retained survivors:
  above-seed row-$(233,147)$ witnesses are much slower to recover AB-scale
  prefix mass than row-$(65,41)$ survivors, while the denser row-$(233,147)$
  fixed-floor side table is milder;
- the first survivor-class tractability test is negative at reachable scales:
  exact rows regain nearby non-AB tight survivors by row $(18,11)$, shallow
  AB-local swaps keep low-loss `00` defects on the larger near-neutral rows,
  and random AB-band samples do not collapse to the upper mechanical AB word
  under the current weighted-loss plus early-mass filters.

## P1 Row-Guided Generalized Cycles

- [x] Run an initial bounded scan of promising `(m,n,u)` rows where
  `|2^n-m^u|` is small or factor-rich.
- [x] Compare `d_min(b;m)` hit rates against random-residue baselines.
- [x] Use rare low-offset `mx+d` cycles to probe structured near misses.
- [x] Record the first reviewed examples needed to choose follow-up row
  families.
- [x] Extend the comparison around the `m=5`, `(7,3)` and `(14,6)` rows with
  prime-denominator controls.

Expected artifacts:

- structured tables or CSVs under `tmp/` until they are reviewed;
- reviewed survey notes in `docs/research/generalized-cycle-row-guided-hits.md`;
- reusable scanner improvements in `tools/` when behavior stabilizes;
- tested helper functions in `collatz/` only after their contracts are clear.

Related current tools:

- `tools/probe_generalized_cycle_rows.py`
- `tools/search_generalized_cycle_hits.py`
- `tools/classify_generalized_cycles.py`
- `tools/probe_cycle_obstructions.py`
- `tools/profile_generalized_factor_absorption.py`
- `tools/profile_generalized_factor_neighborhoods.py`

Current reading:

- the `m=5`, `(14,6)` row shows prime-level absorption close to random
  baselines;
- its low-offset words form a thin one-swap subgraph rather than a broad local
  search basin;
- generalized rows remain useful comparison laboratories, but not evidence that
  direct $Q_{\text{odd}}$ residue probing will bound ordinary cycles.
- the new least-offset fiber probe gives the clean formula
  $q_0=|2^n-m^u|/\gcd(|2^n-m^u|,\rho_m)$ and indicates that low-offset
  divisibility is still noisy relative to current word-shape features.

## P1 Structured Hit Tables

- [x] Build an initial structured hit table for rare generalized cycles.
- [ ] Include `m`, `(n,u)`, $D$, factorization, $\rho$,
  $\gcd(D,\rho)$, `d_min`, parity word, coordinates, sign, height, and simple run/AB
  summaries.
- [ ] Keep random-baseline comparisons next to observed hit tables so apparent
  structure is not overread.
- [ ] Promote a reproducible comparison table once row-level baseline and
  word-structure summaries are in place.

Expected artifacts:

- reviewed table schema in `docs/research/` or `tools/`;
- small reproducible smoke examples in tests if table-building logic becomes
  reusable package behavior.

## P2 $Q_{\text{odd}}$ Denominator Persistence

- [x] Record the current status of the $Q_{\text{odd}}$ route as infrastructure
  and negative control rather than the active cycle-bound path.
- [x] Revisit the $Q_{\text{odd}}$ denominator-persistence thread after the
  row-guided generalized-cycle scanner has produced enough examples to compare.
  **Parked:** generalized `mx+q` scan now has enough structure; the
  denominator-persistence thread remains a negative/clarifying route per the
  current session policy.
- [x] Separate elementary prime divisibility of `2^n - 3^u` from the
  Collatz-specific question of which factors survive in reduced rational
  cycle denominators.  **Done:** separation is recorded in
  `generalized-cycles/qodd-boundedness-recurrence.md` and `theoretical-overview-map.md`.
- [ ] Look for reusable examples from rational notebooks before extending the
  search.
- [x] Track the broader rational boundedness question separately: whether every
  $x \in Q_{\text{odd}}$ has a bounded or eventually periodic accelerated
  orbit.  **Parked:** `generalized-cycles/qodd-boundedness-recurrence.md` concludes this is at
  least as hard as integer Collatz; reuse only the fixed-fiber recurrence
  formulas.

Related notes:

- `docs/notebook-theme-map.md`
- `docs/research/cycles.md`
- `docs/research/speculative-geometry-idea-space.md`

## P2 AB Minimax and Cycle-Bound Follow-Up

- [x] Treat the AB minimax theorem, finite bound, and exact tools as preserved
  infrastructure while the active exploratory target broadens to sequence
  structure and integer admissibility.  **Current posture.**
- [ ] Revisit the AB minimax/cycle-bound program only after newer cyclic
  quotient, $\gcd(D,\rho)$, generalized `mx+d`, or m-cycle block evidence
  exposes a sharper admissible class.
- [ ] Feed the integer near-return row profiles into that revisit: compare AB
  floor ratios at fixed positive rows against the verified-range scale rather
  than reading only the easiest low-floor examples.
- [x] Treat the current word-frequency route as a negative result unless a
  stronger weighted-drop or arithmetic survivor-class statement replaces it.
  **Done:** survivor-class tractability test is negative; collapse program
  parked per `surveys/near-neutral-trajectories.md` and `priorities.md` session policy.
- [x] Treat minimum-root weighted loss plus the first AB-timed early-mass
  filters as diagnostics, not a survivor-class collapse theorem, unless a
  sharper constraint changes the sampled AB-band behavior.  **Done:** confirmed
  negative at reachable scales.
- [x] Check whether AB-balanced words correlate with unusually small `d_min`
  or absorbed denominator factors.  **Done:** low $q_0$ is not consistently
  predicted by current $\rho_{\min}$, block diffuseness, local-minimum, or
  run statistics per `rho-cascade/rho-divisibility-tree-probe.md`.
- [ ] Fold `ab-minimax/ab-minimax-cross-session-insights.md` into
  `ab-minimax/ab-minimax-development-notes.md` where useful, especially the
  ballot-condition and BA-to-AB transfer observations.
- [x] Keep theorem/proof edits in standalone research notes, not notebooks.
  **Current practice.**

Related notes:

- `docs/research/ab-minimax-proof.md`
- `docs/research/ab-minimax-development-notes.md`
- `docs/research/cycle-length-bound-proof.md`
- `docs/research/cycle-length-bounds-reference.md`

## P3 Analytic Residue Bridge

- [x] Survey analytic viewpoints for the finite cyclic constraint
  $D\mid\rho_k(b)$: Fourier analysis on $\mathbb Z/D\mathbb Z$, primewise
  $p$-adic structure, transfer operators for weighted word sums, and adelic
  packaging of Archimedean near-neutrality with finite residue constraints.
- [x] Identify the concrete object to estimate before invoking a broader
  analogy: a structured high-floor word class and the distribution of its
  cyclic numerators modulo prime-power factors of $D$.
- [x] Prefer a small testable bridge over a broad ungrounded analogy: one prime
  factor, one structured word family, one residue-distribution question.

Related notes:

- `docs/research/analytic-embedding-literature-map.md`
- `docs/research/analytic-residue-bridge.md`
- `docs/research/cycles.md`
- `docs/research/near-neutral-trajectories.md`
- `docs/research/cyclic-matrix-lattice-program.md`
- `tools/probe_residue_families.py`

## P2 Notebook Direction Mining

- [x] Mine the symbolic power-coset notebooks for research directions that have
  not yet been represented in the active thread map.
- [ ] Mine the less-explored partition-layer, sequence-parity, tree, and
  rational notebooks for research directions that have not yet been represented
  in the active thread map.
- [ ] Promote only concrete questions, stable formulas, or reproducible
  examples; leave notebook-only exploratory sprawl out of the research queue.

Related notes:

- `docs/notebook-theme-map.md`
- `docs/notebook-inventory.md`
- `docs/research/thread-map.md`
- `docs/research/symbolic-power-coset-mining.md`
