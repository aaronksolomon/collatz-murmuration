# Research Thread Map

High-level map of the main research directions represented by the notebooks,
tools, and research notes. The detailed notebook-by-notebook triage remains in
`../notebook-theme-map.md`; this note records the durable themes that should
guide documentation and extraction work.

## Current entry

For current IA selection use the [stable direction pointer](integer-admissibility/directions/integer-admissibility-directions.md)
and [program navigation](integer-admissibility/navigation/README.md). Search the
[theory index](theory-result-index.md) for authoritative sources by result ID.

The survey below is preserved historical context. “Active,” “current,” priorities
and suggested next steps describe the surveyed era, not today's adopted program.
This clarification does not close or demote any retained research route.

## IA Obstruction Program — Historical Direction 07 Synthesis

On the strip $0<z=n-u<u$, $D=2^n-3^u>1$, Direction 07 organizes every
positive gcd branch as one full-$D$ weighted order-ideal problem. The coprime
SDP and noncoprime SDN constructions remain the exact theorem sources, while
the Order-Apéry Carry (`OAC`) workspace is the common positive closure layer.

The established reduction is

```math
\text{cycle-facing decoded full-zero ideal}
\Longrightarrow
\begin{cases}
\text{no-wrap order atom on rung }0\text{ or }1,\\
\text{exposed parent with a first-crossing core}.
\end{cases}
```

OAC-R1--OAC-R2 give the common weighted triangle, mass ladder $G+jD$, and
atom equivalence. OAC-R3 gives the mixed-radix front/rear decoder contact.
OAC-R4 proves the exact exposure split and all-row no-wrap reduction.
OAC-R5 shows that a nonprincipal inclusion-minimal crossing filter lies below
$2D$ and within $D/(r-1)$ of an exact carry. OAC-R6 proves conditionally that
the two open master theorems below close the positive-cycle problem.

The active P0 pair is:

1. **Extremal rigidity (ER):** exclude the no-wrap rung-zero/rung-one atoms
   by weighted mechanical-extremizer stability and, on sheets, two-rung
   new-decoding/period rigidity.
2. **Monotone carry completion (MCC):** on exposed parents, combine
   first-crossing corner structure with carry-lock status to produce a legal
   upper filter of exact mass $rD$ or exclude the parent.

Noncoprimality is no longer a separate second-stage program. Proper sheet
period, genuinely new cofactor decoding, transverse loss, seam carries, and
mixed seam--interior coupling are typed constraints inside ER and MCC. Pure
seam-only neutrality and high no-wrap rungs are already closed. The separate
all-rank negative-determinant classification is unchanged.

**Current program orientation:**

- `integer-admissibility/integer-admissibility-directions.md`
- `integer-admissibility/order-apery-carry/`
- `integer-admissibility/signed-descent-polygon/`
- `integer-admissibility/signed-descent-noncoprime/`

Cap, resultant, prime-local, Green, interval, and reciprocal-band modules
remain available as scoped proof mechanisms. They become active only when
they discharge ER, MCC, or the typed sheet connector; none is the governing
statement-level architecture.

**Historical arc:** The integer-supply program began as "Step 3" of an earlier
three-step cycle-exclusion program (Step 1: row/denominator; Step 2:
symbolic/floor; Step 3: integer supply as outer filter).  Empirical Step 3 work
discovered the AB floor--Haar-loss connection, which fed back into the IAP and
sharpened the floor-phase/selector formulation.  The IAP in turn discovered the
Beatty/Sturmian cap geometry, yielding the former three-tier ABC intersection.
Filenames prefixed `step3-` refer to this earlier Step 3 decomposition, **not**
to a step in the IAP proof chain (L1--L7).

**Named result index:** `theory-result-index.md` catalogs every distinct
canonical named proved result; standalone results receive precise statements,
and smaller chain results retain at least their name, proof status, and source.

---

## Charged Order-Ideal Cross-Program Bridge

The `unbounded-trajectories/charged-order-ideal/` workspace records the completed test of charge
zero as a bridge between OAC cycles and UT first crossings.  COI-R1 gives one
lifted-$e$ affine leaf

```math
S(I_j)=G_e+jD,
\qquad
x+4j=X_{\star,e},
```

and COI-R2 proves on every gcd row that a neutral filter acts by

```math
(j,x,x+e)
\longmapsto
(j-r,x+4r,x+4r+e).
```

The top-row ballot test is also all-row.  Its protected cells include every
distinguished bottom seam cell on a noncoprime row.  COI-R3 shows that all
fixed-displacement systems have Smith form
$\operatorname{diag}(1,\ldots,1,D)$; zero is a singular target and decoder
stratum, not an additional matrix-rank jump.  COI-R4 excludes proper-power
physical rising crossings, and COI-R5 places the first positive-denominator
cut of any least-period positive cycle in the same finite charged system.

This is the maximal current unification.  Rung descent raises the physical
start by exactly $4r$, and an open child does not inherit the parent tail.
IA Direction 07 and UT Direction 02 therefore remain separate closure fronts
sharing this theorem layer.  A merger is gated on continuation transport,
original-orbit realization, or a theorem turning ballot failure into actual
descent below the source root.

Current sources:

- `unbounded-trajectories/charged-order-ideal/charged-order-ideal-results.md`
- `unbounded-trajectories/charged-order-ideal/charged-order-ideal-directions.md`
- `unbounded-trajectories/charged-order-ideal/charged-order-ideal-work.md`

---

## Unbounded Trajectory Charged Open-Descent Thread

Core question: can the exact structure of a hypothetical least-unbounded
suffix-minimum ladder force descent, recurrence, or an impossible realized
parity cylinder without assuming cyclic closure?

Current written source:

- `unbounded-trajectories/unbounded-trajectories-results.md`
- `unbounded-trajectories/prefix-no-drop-ceiling-directions.md` (stable
  direction pointer)
- `unbounded-trajectories/directions/ut-directions-02.md` (active epoch)
- `unbounded-trajectories/directions/ut-directions-01.md` (frozen predecessor)
- `unbounded-trajectories/unbounded-trajectories-work-02.md`
- `unbounded-trajectories/unbounded-trajectories-work.md` (closed volume 1)

Current framing:

- a least unbounded start has a strictly rising suffix-minimum ladder tending
  to infinity;
- from each suffix minimum, either every prefix remains supercritical or the
  first positive denominator is a near-resonant top-row crossing;
- a rising crossing has an exact endpoint-charged SDP mass balance and a
  fixed-charge $24D$ ladder even though $D\nmid\rho$;
- COI-R2 gives neutral children exact translation and ballot tests on every
  typed positive row, while the dyadic--ternary carry corridor, phase pins,
  parent lock, and atom criterion also hold on every positive row;
- factor injectivity forces square-root-scale bridge support and additive
  endpoint slack; the all-row bottom floor is
  $\tfrac12\sqrt n-O(\log n)$ and every fixed charged rung has a finite
  horizon;
- the singleton/adjacent one-bottom branch is completely excluded on every
  gcd row, two bottoms are confined to $n<2048$, and every rising first
  crossing with $n\ge65{,}536$ is nonzero, wrap, and on $j\ge2$; and
- on noncoprime rows, charged seam weight and prefix carry are controlled,
  bottom-seam-antichain neutral filters are excluded, and the physical
  cofactor residue is explicit, while mixed/strict-interior sheet geometry
  remains open. UT-R25 separately supplies the nonzero charged resultant on
  the coprime nonterminal consecutive-core domain.

The active P0 debts are multi-block correction rescue, all-row
wrap/charged-atom and finite-front geometry, noncoprime
mixed/strict-interior sheet geometry, and exclusion of an infinite realized
supercritical ballot tail. UT-E1
supplies two exact finite first-descent panels with zero observed correction
rescues; it is not a uniform theorem. UT-E2 retains the exact sparse census
through $u=500$ as durable calibration, while UT-R23 cites its raw artifacts
directly as the finite half of a computer-assisted proof. The earlier
effective-ceiling probes remain archived calibration under Direction 01
rather than the lead theorem sequence.

---

## Active $\rho$ Recurrence / Haar Cascade

Core question: what can be proved about the shifted $\rho$ recurrence itself,
before denominator divisibility and integer admissibility are reintroduced?

Current framing:

```text
rho is the structured object;
D | rho and realized integer near-returns behave like a sparse residue overlay.
```

The RLL subprogram supplied fixed-row $\rho_{\min}$ comparison geometry,
extremal-return structure, selector/Green reductions, and a map of failed
convexity routes.  Its full ascent conjecture is now parked as optional
structural infrastructure rather than an IA prerequisite.  The active branch
is `integer-admissibility/constrained-rho-families/`: one canonical AB-floor root per necklace,
legal floor-defect bridges, exact rooted loss, and attainable residues modulo
$2D$.  Lagarias's classical criterion and the repository Smith normal form
result make this canonical-root arithmetic reduction lossless.  Governing
sources are
`integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`,
`integer-admissibility/constrained-rho-families/constrained-rho-families-directions.md`, and
`integer-admissibility/constrained-rho-families/constrained-rho-families-work-03.md`; prior
Entries 25–29 remain in `constrained-rho-families-work-02.md`, Entries 1–24
remain in `constrained-rho-families-work.md`, and the completed RLL
infrastructure remains in `rho-local-ladder/`.

The active route is row-level IA routing: R32 weighted-support reduction,
an exact quarter-cap/mechanical-contact interface, the R18–R26 scalar
classifier, finite-source rotational response for support-one/two families,
and intercept-aware factor recurrences only for residual quarter rows.

Current written source:

- `rho-cascade/rho-dyadic-affine-cascade.md`
- `rho-cascade/rho-fixed-row-cascade-analysis.md`
- `integer-supply/integer-supply-cross-domain-program.md`
- `rho-cascade/rho-divisibility-tree-probe.md`
- `generalized-cycles/qodd-boundedness-recurrence.md`
- `hercher/knight-high-cycle-bridge.md`
- `hercher/hercher-local-minimum-affine-program.md`
- `integer-supply/trajectory-structure-supply.md`
- `integer-supply/integer-tree-cylinder-program.md`
- `ab-minimax/ab-h2-large-row-deficit-proof.md`

Current tool/package surface:

- `collatz.rho_cascade`
- `tools/probe_rho_divisibility_tree.py`
- `tools/probe_rho_integer_tree.py`
- `tools/probe_knight_near_frontier.py`
- `tools/probe_hercher_local_affine.py`

Current recurrence-side read:

- the shifted coordinate $F=(2^{n+3}-\rho)/3^u$ has exact two-branch affine
  recursion;
- the mean-normalized layer $G_k=F_k/(4/3)^k$ is an exact dyadic martingale by
  pair averaging;
- typical branch paths contract because the random multiplier has
  $E[\log A]<0$, while the layer mean is carried by rare zero-heavy histories;
- fixed-row conditioning can now be computed by dynamic programming over
  one-count, giving exact moments without enumerating all words;
- assuming local ladder, the current Hercher-facing high-frontier probe gives a
  conservative effective-diffuseness theorem target: for
  $R=\rho_{\min}/\rho_{\min,\text{AB}}\ge 0.90$, the normalized effective
  Hercher block count $E/m$ appears bounded below by $0.80$.  Adversarial
  `min-eff` searches through rows up to `(240,151)` have not broken this
  constant; fixed small top-$k$ concentration bounds are rejected.

Current integer-admissibility read:

- `rho-cascade/rho-divisibility-tree-probe.md` and `probe_rho_integer_tree.py` indicate that
  $\rho$ geometry organizes numerator height, but $D\mid\rho$ and near-return
  integer placement mostly behave as a denominator/residue overlay;
- `tools/probe_generalized_fiber_divisibility.py` extends this to generalized
  odd-multiplier maps: every word has an exact least offset
  $q_0=|2^n-m^u|/\gcd(|2^n-m^u|,\rho_m)$, but low $q_0$ is not consistently
  predicted by the current $\rho$-height, block-diffuseness, local-minimum, or
  run statistics;
- the available Hercher/Knight panels show weak, conditional signals at best,
  probably from complex coupling between word shape and residue classes;
- $Q_{\text{odd}}$ boundedness is parked as a negative/clarifying route:
  fixed-denominator fibers are exact `3x+q` numerator systems, not an easier
  ambient boundedness problem.
- `integer-supply/integer-supply-cross-domain-program.md` is the active way to keep the
  sparse overlay organized: use actual integer-supplied words as the outer
  filter, then score them across $\rho$/Haar mass, AB floor, Hercher local-minimum
  fields, endpoint return, reverse-tree supply, and modular context.  The
  current $(317,200)$ survey shows supplied words below the random fixed-row
  high-floor tail, with high weighted-loss and AB-prefix-deficit signatures.

Immediate artifact:

- keep `rho-cascade/rho-dyadic-affine-cascade.md` as the compact recurrence overview;
- use `rho-cascade/rho-fixed-row-cascade-analysis.md` for exact martingale tail
  comparisons, fixed-row moment DP, high-frontier effective-diffuseness probes,
  and row-conditioned follow-up;
- use `collatz.rho_cascade` for reproducible recurrence computations;
- leave integer admissibility as a future overlay: ask later whether the
  residue layer is provably equidistributed or independent enough over
  structured word classes;
- use `tools/supply_cross_domain_survey.py` and
  `tools/tailored_trace_reverse_probe.py` to maintain the current
  integer-supply dashboard and saved-terminal replay workflow;
- use `integer-supply/trajectory-structure-supply.md` for the broad row / $m$ / floor / return
  factorization, and `integer-supply/integer-tree-cylinder-program.md` for the focused
  Haar-rooted two-sided cylinder mechanism;
- if the effective-diffuseness theorem is assumed true, the best application is
  not direct divisibility.  First test whether Hercher local-minimum affine
  inequalities improve when high-$R$ words must satisfy $E/m\ge 0.80$; if not,
  record the result as a structural $\rho$ theorem with limited cycle leverage.

Latest integer-tree read: broad probes suggest row supply is first-order
Bernoulli large deviation, conditional $m$ is mostly fixed-row-like, high floor
is a low-Haar-loss placement tail, and endpoint return is weakly coupled to
floor/loss.  A naive one-sided prefix-continuation model failed.  Two-sided
Haar-rooted cylinders still show real integer-vs-symbolic lift, but the
latest cylinder-conditioned scale/cap replay says named cylinder bits are not a
standalone symbolic-tail mechanism: root-visible matched controls can carry
comparable dangerous tails.  The active theorem target has shifted to the
recurrence-backed scale/cap frontier: certify that high-floor / low-loss words
have small candidate minimum and small profile slack, then combine that with a
finite-minimum/integrality cutoff.  Triangular residue counters and
root-visible cylinders remain supply-side strata for checking whether integer
windows reach the dangerous classes.

Latest AB-neighborhood read: a direct weighted-move/Lemma-D route was tested
inside small AB Hamming shells.  AB is not a literal local maximizer of
floor-weighted Lorenz prefixes in all reachable rows; structured local
rearrangements can produce small positive residuals.  The positive witnesses
are low weighted-loss, low prefix-deficit survivors, but neither direct
transport nor a compact local arc profile is enough to classify them.  The
compressive global coordinate is low-$\rho$ rank displacement.  The newer
scale/cap-local pass sharpens this into a proof-facing candidate edge: high
floor Hamming-`2` competitors appear to lose candidate-minimum scale against AB
by order $1/n$.  The proof-facing note is
`ab-minimax/ab-h2-large-row-deficit-proof.md`: the large-row analytic envelope now reduces
to finite local templates in the two-impulse cyclic $\rho$ recurrence and
positive Green-kernel coordinates.  The long derivation record is archived at
`archive/ab-h2-deficit-proof-sequence.md`.

## Step 3 Closure-Cocycle / Integer-Itinerary Bridge

Core question: can the integer-contact gap be turned into a theorem strong
enough to lower the cycle floor bound?

Current framing:

```text
low base entry
  <=> zero high triangular address tail
  <=> high suffix is an integer parity itinerary of q_B

low-entry shadow
  => X_{j+t}=q_t+A_tE

AB-like high-floor / low-Green geometry
  => global AB lower fence
  => pullback threshold Theta_all
```

Current written source:

- `integer-admissibility/step3-closure-cocycle-proof-sequence.md`
- `integer-admissibility/step3-closure-cocycle-probe-log.md`
- `integer-admissibility/step3-low-entry-barrier-hypothesis.md`
- `integer-admissibility/step3-integer-itinerary-ab-mismatch-spike.md`
- `integer-admissibility/step3-centered-envelope-working-log.md`
- `integer-admissibility/integer-admissibility-proof-outline.md`
- `integer-admissibility/integer-admissibility-exact-lemmas.md`
- `integer-admissibility/step4-shifted-margin-proof-attempt.md`
- `integer-admissibility/step4-shifted-margin-falsification-spike.md`
- `archive/integer-admissibility-program-status-2026-06-17.md`
- `integer-admissibility/step3-integer-supply-summary.md`
- `integer-admissibility/step3-algebraic-formulation-spike.md`

Current tool surface:

- `tools/probe_closure_entry_barrier.py`
- `tools/probe_closure_entry_certificate.py`
- `tools/summarize_closure_entry_frontier.py`
- `tools/probe_low_entry_language_certificate.py`
- `tools/probe_integer_itinerary_shadow_phase.py`
- `tools/analyze_shadow_phase_separation.py`
- `tools/certify_integer_itinerary_shadow_identity.py`
- `tools/certify_step4_lower_hull.py`
- `tools/probe_step4_shifted_margin.py`
- `tools/probe_step4_bad_interval.py`
- `tools/probe_step4_ceiling_fields.py`
- `tools/probe_step4_mismatch_pressure.py`
- `tools/probe_high_suffix_escape.py`
- `tools/probe_step4_discrete_tail_admissibility.py`

Current read:

- the base-residue reduction and $K_j$ endpoint identity are exact;
- low-entry near-return lives in the upper-left of the $(e_j,c_j)$ plane;
- AB-like high-floor samples stay at row-scale entry and have high triangular
  address-bit certificates;
- exact forced low-entry language has low floor and poor return quality in the
  tested rows;
- H2/H4/swap-depth labels are only audit families, not theorem coordinates;
- the current bridge uses the affine suffix form
  $X_{B+t}=P_tX_B+H_t$ and the one-dimensional shifted-margin lower hull
  $\mu_s(X;f)$ on an admissible suffix band;
- the newer global bridge uses the whole rooted shadow
  $X_{j+t}=q_t+A_tE$ and the pullback threshold
  $\Theta_{\text{all}}(f,C/n)$;
- the existing AB $C/n$ work should be reused only through centered
  defect stability, $G_A^-=O(1/n)$, rather than through generic H2 shell
  classification or unstated fixed-distance active-well assumptions;
- the current centered probes show a stronger route: forced low-entry records
  are far outside the $G_A^-=O(1/n)$ cell because the integer shadow cannot
  clear the global AB lower fence with the allowed correction;
- `integer-admissibility-proof-outline.md` is the retained quick entry point
  for this predecessor global-pullback/shifted-margin module.  It is no longer
  the repository-wide IA priority document.

Immediate artifact:

- work from the top of the proof ledger: split Lemma 1 into the centered-cell
  coordinate statement and the harder cycle-to-cell import; Lemma 2 now has
  exact zero-tail equivalence plus asymptotic AB-minimax low-entry supply for
  fixed linear caps, with entry-barrier probes kept as diagnostics for generic
  AB-like words;
- attack the falsifiable global pullback hypothesis: in the Lemma 1 centered
  cell and supplied lift-zero low-entry branch, the shadow threshold should
  satisfy $\Theta_{\text{all}}(f,C/n)>0$;
- finish promoting the triangular itinerary, finite suffix residue, and affine
  suffix identities to clean lemmas;
- use the direct centered-envelope damage lemma as the consequence of global
  pullback separation

  ```math
  E<\Theta_{\text{all}}(f,C/n)
  \Rightarrow G_A^-(w)\gg 1/n;
  ```

- prove or falsify the current endpoint-height Step 4 lemma

  ```text
  high endpoint -> fixed centered defect by Lemma 1;
  low endpoint -> residual adjusted-envelope no-gap.
  ```

- use `integer-admissibility/step4-weighted-debt-barrier.md` as the current short entry point for
  Lemma 5 / Step 4: the exact reductions lead to a one-dimensional
  threshold-forces-band-exit / bad-interval infeasibility problem, now
  sharpened to the endpoint coupled-gap barrier, exact weighted-debt identity,
  and no-indefinite-shielding proof debt;
- use `integer-admissibility/step4-shifted-margin-proof-attempt.md` as the detailed derivation log
  behind that shorter weighted-debt barrier note;
- use `integer-admissibility/step4-shifted-margin-falsification-spike.md` as the active guide:
  try to break the strong continuum lemma algebraically, but treat the
  low-endpoint residual as the proof-facing target after the endpoint split;
- use `tools/probe_step4_ab_phase_null.py` and
  `tools/probe_step4_weighted_debt.py` for the current Lemma 5 diagnostics:
  the former tests AB phase sensitivity, while the latter verifies the exact
  local debt identity behind the coupled-gap recurrence;
- keep expanded basins, lower-hull $\tau_R$, and scale transfer as diagnostics
  or fallback proof mechanisms, not as the current theorem-facing Step 4
  statement.

## IA Pre-OAC Module Map (Retained)

This section retains the pre-Direction-07 module map and its then-current
questions. It is source provenance, not the active strategy statement; the
active OAC synthesis is the first section of this file.

The retained core question was to prove that no nonzero legal primitive
canonical bridge can meet the integer-admissibility residue while its full
rooted-plus-rotation loss leaves every cycle coordinate above $2^{71}$.

Accepted architecture: the master cyclic extension is organizational; the
proof work splits into first-loss localization, exact higher-rank arithmetic,
and Archimedean support.  A valid closure makes these coordinates commute on
one candidate population rather than stacking them as independent filters.

Current exact coordinate:

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=
\sum_t\omega_t(1-2^{-L_t}),
\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\equiv M_{u,z}-D\pmod{2D}.
```

Current cycle-facing wall:

```math
M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
+\Delta_{\mathrm{rot}}(\boldsymbol\gamma),
\qquad
u>1.375\times10^{11}.
```

Proved infrastructure includes the legal bridge bijection, exact rooted and
total loss, laminar intervals, R46--R54 higher-rank arithmetic gates, the
WU-R1--WU-R18 lift/carry/localization stack, WU-R19 global carry-free, and
WU-R20 reciprocal contact. Singleton closure is complete; singleton Green
maximizer classification is no longer an active debt.

The immediate open problems are:

1. prove $D\nmid\operatorname{Res}(Q_J,X^u-2)$ for every legal two-Knight cap;
2. prove that every admissible nonzero legal bridge forces a bounded-rank cap
   or explicitly bounded Laurent circuit;
3. use the WU late/early split and Christoffel/Green structure to prove that
   bounded-circuit reduction;
4. extend exact arithmetic to other rank-two families only when the reduction
   produces them;
5. complete noncoprime master synthesis only where it compresses an active
   cyclotomic component family.

Terminal overflow is off the final cycle branch by WU-R19. Forced
suffix density, raw signed support, universal locking, and uniform
two-interval Mahler size are not governing routes.

Current written sources:

- `integer-admissibility/integer-admissibility-directions.md`
- `integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `integer-admissibility/constrained-rho-families/constrained-rho-families-directions.md`
- `integer-admissibility/resonant-extension/resonant-extension-results.md`
- `integer-admissibility/resonant-extension/resonant-extension-work.md`
- `integer-admissibility/prime-local-coordination/prime-local-coordination-directions.md`
- `integer-admissibility/snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md`
- `integer-admissibility/wall-unification/wall-unification-results.md`
- `integer-admissibility/wall-unification/closure-gap-results.md`
- `integer-admissibility/ab-mechanical-obstruction-proof/ab-obstruction-proof-full.md`

Current implementation surface:

- `collatz/christoffel.py`
- `tools/probe_constrained_rho_floor_loss.py`
- `tools/probe_ia_width_band.py`
- `tools/probe_floor_phase_selector.py`
- `tools/audit_theorem_scope.py`

Selector, terminal-overflow, ABC, and RLL work remains available as conditional
module infrastructure.  Earlier claims that one of those routes is the active
global bottleneck are historical, not governing.

---

## Finite-Stopping / No-Divergence Shadow Analogue

Core question: can the same AB-shadow language help rule out divergent
integer trajectories, not only large cycles?

Current framing:

```text
cycle route:
  exact return / low-entry closure is the bottleneck

no-divergence route:
  find a positive-denominator prefix whose affine shadow already descends
```

For a trajectory prefix with word $w$ and row $(n,u)$,

```math
T_w(x)=\frac{3^u x+\rho(w)}{2^n}.
```

When $D(n,u)=2^n-3^u>0$, this prefix is a descent certificate exactly when

```math
x>\frac{\rho(w)}{D(n,u)}.
```

The AB minimax theorem gives a row-wise worst-case shadow threshold
$\rho(w)/D(n,u)\le M_{\text{AB}}(n,u)$ for positive-denominator rows.  A
finite-stopping theorem would follow from a uniform prefix-selection statement:
every sufficiently large integer trajectory eventually realizes a
positive-denominator prefix with $M_{\text{AB}}(n,u)<x$ or, more strongly,
below a verified finite stopping threshold.

Current read:

- this is structurally plausible because it avoids exact denominator
  divisibility and near-return closure;
- it is not a corollary of the Step 3 cycle program, because arbitrary
  trajectories are not constrained by cycle-supplied low-entry windows;
- the hard point is proving that every large trajectory enters a useful
  positive-denominator prefix regime soon enough.

Immediate artifact:

- build a replay probe over large starts that records the first
  positive-denominator descent prefix, the corresponding AB threshold, and the
  margin $x-\rho(w)/D(n,u)$;
- compare actual trajectory prefixes against row-wise AB shadows and
  fixed-row random/AB baselines;
- keep this as an exploration thread unless the data shows a uniform
  prefix-selection pattern.

## Candidate Explorations From Formal-Cycle Geometry

These are high-level candidate explorations distilled from a 2026-06-08 GPT-5.5
conversation about possible Fermat-proof-structure analogies.  They are
blue-sky in motivation but finite and testable in the repository's current
language.  The source conversation has been archived as
`archive/2026-06-08-gpt5.5-search-ideas-convo.md`.

The shared framing is:

```text
do not only search for integer trajectories;
search for structure in the failure of formal rational cycles to land on integers.
```

### Primewise Residue Spectra And Transfer Operators

Core question: for fixed row $(n,u)$ and factors $q^a\mid D(n,u)$, how does the
pushforward of structured parity-word families under
$b\mapsto \rho(b)\bmod q^a$ differ from random residue behavior?

Existing base:

- `cycle-bounds/cycle-bounds-results.md` proves the fixed-word integer obstruction
  is a single cyclic quotient condition;
- `torus-analytic/analytic-residue-bridge.md` frames primewise residue distribution and finite
  Fourier coefficients;
- `rho-cascade/rho-divisibility-tree-probe.md` and `tools/probe_residue_families.py` give
  first negative/generic calibration tables.

Initial artifact: `tools/probe_residue_spectrum.py` reports entropy, near-zero
mass, Fourier coefficients, and same-size baselines for selectable word
families.  A stronger next step is a finite automaton or transfer operator that
counts local constraints without enumerating every word.

Payoff criterion: either find a structured residue bias surviving calibration,
or build enough evidence for a negative/equidistribution theorem over broad
fixed-row classes.

### Mutation-Graph Obstruction Landscapes

Core question: on the fixed-row necklace graph where adjacent unequal cyclic
bits are swapped, does

```math
\delta(b)=\operatorname{dist}(\rho(b),D(n,u)\mathbb Z)
```

look random, or does it form valleys, clusters, or barriers tied to
Christoffel/AB distance, weighted loss, or local-minimum blocks?

Existing base:

- `rho-cascade/rho-divisibility-tree-probe.md` already places $\gcd(D,\rho)$ in a
  fixed-row $\rho_{\min}$ ascent graph;
- `rho-local-ladder/rho-local-ladder-proof-work.md` and `rho-cascade/rho-fixed-row-cascade-analysis.md`
  describe the numerator-side local-ladder geometry;
- the AB-neighborhood sections of `integer-supply/integer-tree-cylinder-program.md` show that
  local moves can expose structured low-loss survivors.

First useful artifact: for exact small rows, compute connected components and
local minima of $\delta$ on the mutation graph, then compare low-$\delta$
records with floor, weighted loss, Christoffel distance, and residue factors.

Payoff criterion: low-obstruction words are not isolated random accidents, or
their randomness becomes a useful negative control.

### Torus-Plus-Finite Obstruction Dashboard

Core question: can the real closure equation and the finite residue obstruction
be measured on the same records?

Existing base:

- `torus-analytic/torus-cycle-closure-equation.md` gives the Archimedean closure coordinate
  $\Xi=R$ and torus address $\theta(b)$;
- `torus-analytic/analytic-residue-bridge.md` gives the finite obstruction side
  $D\mid\rho(b)$ and primewise residues;
- `integer-supply/integer-supply-cross-domain-program.md` and
  `tools/supply_cross_domain_survey.py` already aggregate AB floor, Haar loss,
  Hercher fields, and integer-supply provenance.

Initial artifact: `tools/probe_torus_residue_bridge.py` prototypes a
formal-cycle table with candidate $\Xi/R$, torus address, $\delta/|D|$,
$\rho\bmod q^a$, AB floor, weighted loss, and source family.  The formal
candidate $\Xi/R$ column is expected to be `1`; actual integer-window $\Xi/R$
should be attached later through the existing integer trajectory probes.

Payoff criterion: identify whether near-residue hits also satisfy the real
closure correction geometry, or show that the two conditions are mostly
orthogonal.

### Negative Residue-Randomness Theorem Target

Core question: can the repeated negative signal be turned into a theorem-shaped
statement: structured word classes that look dangerous for numerator height are
still residue-random modulo most factors of $D(n,u)$?

Existing base:

- `torus-analytic/analytic-residue-bridge.md` records small-factor rows behaving close to
  random cyclic-group baselines;
- `rho-cascade/rho-divisibility-tree-probe.md` shows partial absorption broadly distributed
  rather than concentrated at the high-$\rho$ frontier;
- `archive/theoretical-overview-map.md` frames the denominator/residue layer as a
  sparse overlay on top of numerator geometry.

First useful artifact: formalize null models and calibration columns for
residue probes: exact fixed-row baseline, necklace baseline, size-matched
family baseline, and factor-size correction.

Payoff criterion: retire broad denominator-absorption hunting as a main proof
route, while preserving sharp exceptions as named follow-ups.

### Generalized `mx+q` Residue Comparison Lab

Core question: is ordinary Collatz at $m=3$ exceptional or typical when the
same formal-cycle residue spectra are measured across odd multipliers?

Existing base:

- `generalized-cycles/generalized-cycle-row-guided-hits.md` and
  `generalized-cycles/3xq-cycle-fiber-map-primitive-small.md` record generalized closure/fiber
  experiments;
- `tools/probe_generalized_fiber_divisibility.py` computes least admitting
  offsets for odd-multiplier maps;
- `archive/theoretical-overview-map.md` explains the generalized denominator
  $2^n-m^u$ and least-offset interpretation.

First useful artifact: run the residue-spectrum and local-obstruction summaries
for selected odd multipliers and compare entropy, zero-hit rates, factor
absorption, and known cycle-rich rows.

Payoff criterion: either identify an $m=3$-specific obstruction signature or
use cross-$m$ universality as a negative control for Collatz-specific claims.

## Parked Hercher-$\rho$ Integer-Admissibility Bridge

Core question: can the numerator structure learned from the $\rho$ cascade and
the local-ladder conjecture become useful after translating it into
Hercher / Simons integer-admissibility coordinates?

Current written source:

- `surveys/sequence-structure-survey.md`
- `generalized-cycles/qodd-boundedness-recurrence.md`
- `rho-cascade/rho-dyadic-affine-cascade.md`
- `rho-local-ladder/rho-local-ladder-proof-work.md`
- `hercher/hercher-local-minimum-affine-program.md`
- `hercher/knight-high-cycle-bridge.md`
- `rho-cascade/rho-divisibility-tree-probe.md`

Current comparison lenses:

- local-minimum blocks: $m$, $(k_i,\ell_i)$, $L-m$, and repeated balanced
  block alphabets;
- rows and Diophantine supply: $(n,u)$, $D=2^n-3^u$, return quality, and which
  promising rows are realized by integer trajectories;
- cyclic floor and weighted profiles as diagnostics rather than a theorem-ready
  collapse criterion;
- integer divisibility, block congruences, and residue absorption where the
  rational class must be filtered back toward $\mathbb Z$;
- generalized `mx+d` and $Q_{\text{odd}}$ contrasts that show which structure
  persists after integer admissibility is relaxed.

Parked artifact:

- use `tools/profile_hercher_rho_bridge.py` and
  `tools/probe_hercher_rho_admissibility.py` as the first Hercher-$\rho$
  bridge experiments under the local-ladder working conjecture;
- decompose $\rho$ and $\rho_{\min}$ by rise/fall blocks and compare arbitrary
  fixed-row words, local-ladder/high-$\rho$ neighborhoods, and
  Hercher-admissible/integer-realized profiles;
- ask whether symbolic $\rho$ tails and extremal structure survive the
  integer-admissibility filters or are systematically suppressed.

Current read: row $(65,41)$ integer windows can still overlap the sampled
high-$\rho_{\min}$ block frontier, while the saved rows $(149,94)$, $(233,147)$,
and especially $(317,200)$ move downward.  The latest percentile probe suggests
that $m$ alone is not the suppressing coordinate; block-term concentration and
long-run placement are better suspects.  But the signals are weak and
search-family dependent.  This is no longer the active route unless a novel
metric or a negative/equidistribution theorem becomes the target.

Literature guardrail: Knight's 2026 high-cycle paper already identifies the
rational high-cycle parity vector with an upper Christoffel word and proves
those high cycles are not integer cycles.  The detailed local mapping is in
`hercher/knight-high-cycle-bridge.md`.  Treat this as confirming that the
balanced/high-$\rho$ layer is known structural territory.  The live question is
whether actual integer near-return windows show a measurable departure from the
fixed-row high-$\rho$ frontier after conditioning on local-minimum block data.

### Possible Hercher Analogue With Diffusion

The intended generalization is **not** to `3x+q` or broader `mx+q` maps.
Hercher's force comes from staying inside the positive-integer cycle regime and
using primitive local-minimum cycle word/block structure to derive
integer-admissibility restrictions by mechanisms independent of $\rho$.  The
analogous question for the current project is whether primitive word diffusion
supplies another integer-admissibility restriction:

```text
primitive word / local-minimum block structure
  + positive integer cycle constraints
  => required diffusion or forbidden concentration.
```

Equivalently, look for a contrapositive theorem:

```text
too much concentration in rise/fall block contributions
  => no positive integer cycle word.
```

The natural coordinates are Hercher-native, not rational-fiber-native:
local-minimum count $m$, rise/fall blocks $(k_i,\ell_i)$, reciprocal descent
loads, top-block contribution shares, inverse-Simpson effective block count
$E/m$, maximum run concentration, and positivity/order constraints at the
local minima.  A first experiment should filter to primitive rooted word
classes, apply increasingly Hercher-like necessary conditions, and ask whether
low diffusion is eliminated.  If yes, the theorem target is a Hercher-style
integer restriction.  If no, diffusion remains a structural $\rho$ statistic
with limited integer-cycle leverage.

Latest divisibility-tree read: `rho-cascade/rho-divisibility-tree-probe.md` places
$\gcd(D,\rho)$ inside exact small-row $\rho_{\min}$ ascent graphs.  It finds no
nontrivial primitive exact hits through the checked rows and shows partial
absorption broadly distributed by rank/depth.  This supports the current split:
the $\rho$ ladder organizes numerator height, while divisibility still needs a
different residue mechanism.

Important clarification: this concerns cyclic closure $D\mid\rho$ in the
ordinary integer fiber.  It does not contradict the $Q_{\text{odd}}$ recurrence
fact that every finite word is realized by infinitely many integer numerators
inside every stable denominator fiber.  Finite parity-cylinder realization and
cyclic fixed-point integrality are different conditions.

## Cycle Obstructions And AB Minimax

Core question: use parity-word structure, cyclic $\rho$ sums, and denominator
arithmetic to rule out positive integer cycles.

Current written sources:

- `cycle-bounds/cycle-bounds-results.md`
- `rho-cascade/rho-dyadic-affine-cascade.md`
- `rho-local-ladder/rho-local-ladder-proof-work.md`
- `ab-minimax/ab-minimax-results.md`
- `ab-minimax/ab-minimax-proof.md`
- `ab-minimax/ab-minimax-development-notes.md`
- `ab-minimax/ab-minimax-cross-session-insights.md`
- `cycle-bounds/cycle-length-bound-standalone.md`
- `cycle-bounds/cycle-length-bounds-reference.md`

Package and tool surface:

- `collatz.cycles`
- `collatz.cycle_bounds`
- `collatz.bridge_analysis`
- `tools/probe_cycle_obstructions.py`
- `tools/probe_generalized_cycle_rows.py`
- `tools/survey_integer_near_cycles.py`
- `tools/probe_weighted_drop_defects.py`
- `tools/probe_weighted_recovery_profiles.py`
- `tools/probe_weighted_survivor_classes.py`

Extraction direction:

- keep theorem statements and proof status in standalone docs;
- keep exact formulas and stable row computations in tested package code;
- treat notebooks as provenance and examples, not as the source of truth;
- use the shifted-$\rho$ dyadic cascade as numerator-side structure: its
  fixed-row pullback gives rooted $\rho$ extrema and swap monotonicity, while
  denominator-sensitive divisibility remains separate;
- track the local-ladder proof separately in `rho-local-ladder/rho-local-ladder-proof-work.md`,
  but treat it as parked: a strong conjectural description of fixed-row cyclic
  $\rho_{\min}$ geometry whose proof should resume only after a clearer use
  appears;
- keep AB and the local-ladder conjecture as rational fixed-row extremal
  baselines while the active exploratory target shifts back to the shifted
  $\rho$ recurrence / Haar cascade itself.

Current empirical bridge:

- `surveys/near-neutral-trajectories.md` now records an integer near-return survey that
  starts from above-seed excursions and measures long windows which nearly close
  in endpoint distance;
- the first positive row-ladder examples fall well below the same-row AB floor,
  so they are useful lower-end witnesses, but the AB-facing pressure point is
  the largest AB-floor ratio among still-good positive near returns in each row;
- the first weighted-defect pilot around AB says coherent delayed-recovery
  clusters are costly, while centered range, raw defect count, and repeated
  sorted drop/recovery blocks are poor proxies for exact weighted loss;
- the next pilot measures AB-anchored rooted recovery times and prefix
  deficiency at the minimum-weight root, and it already compares those profiles
  against retained integer near-return survivor tables;
- a first survivor-class tractability probe says the current weighted-loss plus
  minimum-root early-mass filters do not rapidly collapse reachable survivors
  into an AB / upper-mechanical language: small exact rows already admit nearby
  non-AB tight survivors, and sampled AB-band survivors can stay far from the
  distinguished AB word;
- the conclusion is to park that collapse program unless a sharper
  integer-admissibility ingredient appears, not to keep widening the same filter
  panel;
- special near-neutral rows predict where candidates should be supplied. It is
  still open whether row arithmetic and bounds on the additive term can exclude
  classes of bad rows before search.

## Rational And Extended Cycle Space

Core question: understand accelerated Collatz dynamics over
$Q_{\text{odd}}$ and related rational extensions, especially eventual
periodicity, denominator persistence, and realized factors of
$2^n - 3^u$.

Current status:

- direct $Q_{\text{odd}}$ boundedness is parked as a negative/clarifying
  route: after the denominator's $3$-part is exhausted, each orbit lies in a
  fixed denominator fiber with numerator map `p -> p/2` or `(3p+q)/2`;
- use `generalized-cycles/qodd-boundedness-recurrence.md` as the reference reformulation: after the
  denominator transient, generalized `3x+q` fibers are exact numerator
  systems, not an easier rational relaxation;
- reuse this only as background for parity-cylinder, residual, and block
  recurrence formulas in the Hercher-$\rho$ bridge.

Notebook sources:

- `notebooks/rationals.ipynb`
- `notebooks/rationals{1-2}.ipynb`
- `notebooks/nb rho functions/rho_dyadic_word_recursion.ipynb`
- `notebooks/fractional multiplier.ipynb`
- `notebooks/fractional multiplier2.ipynb`
- `notebooks/nb cycles/reverse_noncyclic_rational.ipynb`

Open themes:

- distinguish elementary prime divisibility from denominator factors that
  survive in reduced rational cycles;
- preserve the dyadic word-recursion view of shifted $\rho$ coordinates as a
  generator/diagnostic, while keeping the denominator-normalized $\rho/D$
  cycle coordinate separate;
- track the broader bounded/eventually periodic orbit question for
  $Q_{\text{odd}}$ as a parked, harder-than-integer extension rather than the
  next active route.

## Generalized `mx+d` Near Misses

Core question: use generalized accelerated maps to find rare low-offset cycles,
structured near misses, and regular islands in the broader `mx+q` / `Q_{\text{odd}}`
fiber space.  This is no longer only a control track for ordinary `3x+1`.
The direct $D\mid\rho$ route has produced many negative and residue-chaotic
results, but generalized `mx+q` still appears to have durable finite
structure worth studying on its own terms.

Current written sources:

- `cycle-bounds/cycle-bounds-results.md`
- `cycle-bounds/cyclic-matrix-lattice-program.md`
- `generalized-cycles/generalized-cycle-row-guided-hits.md`
- `generalized-cycles/3xq-cycle-fiber-map-primitive-small.md`

Current tool surface:

- `tools/map_3xq_cycle_fibers.py`
- `tools/render_mxq_signed_log_raster.py`
- `tools/probe_low_q_mxq_random.py`
- `tools/search_generalized_cycle_hits.py`
- `tools/classify_generalized_cycles.py`
- `tools/probe_generalized_cycle_rows.py`
- `tools/probe_generalized_fiber_divisibility.py`
- `tools/compare_prefix_to_generalized_cycle.py`
- `tools/probe_latin_affine_ordering.py`

Reviewed starting point:

- the first cross-multiplier row ranking singles out the `m=5`, `(n,u)=(7,3)`
  row because $5^3=2^7-3$ and several necklaces absorb its denominator;
- the scaled `m=5`, `(14,6)` row is the next factor-rich comparison row, while
  prime-denominator rows are useful controls.
- the least-offset fiber formula recovers known `3x-1` cycles as $q_0=1$
  controls, but the first exact rows show low-offset divisibility remains a
  sparse arithmetic overlay rather than a stable word-shape signal.
- the primitive `3x+q` map removes repeated traversals such as `1010=(10)^2`
  and `111=(1)^3`; up to `n=12`, primitive positive $q_0=1$ hits occur only
  at the expected `q=-1` lengths `1`, `3`, `11` and the ordinary `q=1`
  length `2`.
- recent `mx+q` signed-log rasters of the general $Q_{\text{odd}}$-fiber
  picture are visually mixed: much of the space looks residue-chaotic, but
  there are regular islands.  Preserve these raster-backed observations and
  their exact point data instead of reducing them to a yes/no divisibility
  search.
- working conjecture to formalize: for a fixed low-offset regime there exists
  a threshold $q^*$ such that offsets $q<q^*$ admit no primitive cycles longer
  than the known length-`11` family.  The quantifiers still need to be pinned
  down: multiplier set, sign convention, primitive/rooted convention, and
  whether the claim is about all positive offsets below $q^*$ or a specific
  `3x+q`/`mx+q` slice.
- calibration: in the positive `3x+q` convention, an exact primitive-necklace
  scan through length `24` with odd `q<11` found only short hits at lengths
  `2`, `3`, `4`, and `5`; a broader `q<=101` scan already finds longer hits
  at `q=11` and `q=25`, so the strict threshold and convention matter.
- saved raster calibration: the exact point table behind
  `working_data/mxq_signed_log_raster/mxq_signed_log_points_n_le_18_m_le_25.csv.gz`
  has `13` positive points with `q<=25` and length `n>11`.  The remembered
  `q=25` point is the `m=3`, `n=16` hit; length-`14` low-offset hits also
  occur at `q=11` and `q=23`.  Across all odd `m<=25` in this saved range, the
  first positive long-cycle offset is `q=9` at `m=13`, `n=12`, so an all-`m`
  bounded statement must currently use a stricter threshold than the fixed
  `3x+q` calibration.
- row-guided random calibration: `probe_low_q_mxq_random.py` ranks rows by
  small-offset random-residue pressure, samples primitive fixed-row words, and
  verifies hits exactly.  A first `m<=99`, `n<=99`, `q<=25`, `20<=n` run sampled
  `2,470,266` words in the top `500` rows and found two positive longer hits,
  both in `m=5`: `(n,u,q)=(21,9,9)` and `(20,8,17)`.  Exact row checks show each
  of those two rows has exactly one primitive-necklace positive hit with
  `q<=25`, moving the current sampled frontier to `q^*=18` and length `21`.
  Exact full-row averages are `mean(log2 q)=16.14` for `(21,9)` and `17.75`
  for `(20,8)`, while the next-lowest sampled non-hit row in that run only
  reached sampled `q=61`.
- focused `m=5` follow-up: exact enumeration of every eligible `m=5`, `n<=24`,
  `q<=25` row checked `376471` primitive necklaces and found `23` positive
  hits.  The only hits beyond length `14` are the two new rows
  `(n,u,q)=(21,9,9)` and `(20,8,17)`.  A farther `m=5`, `25<=n<=99`,
  `q<=25` random pass over the top `500` rows sampled `9990238` primitive
  words and found no positive hits; its lowest sampled minimum was `q=219`.
- intermediate-offset `m=5` calibration: raising the exact window to `q<300`
  through `n<=24` finds `200` positive hits in `35` rows and moves the exact
  frontier to length `24`: `(24,10)` at `q=87,249`, `(24,9)` at `q=131`, and
  `(24,8)` at `q=267`.  A `25<=n<=99`, `q<300` random pass over the top `500`
  `m=5` rows sampled `4995259` primitive words and found no positive hits; its
  lowest sampled minimum was `q=643`.
- broad `m=5,7`, `q<=999` calibration: a `25<=n<=100` random pass over the top
  `1000` pressure-ranked rows sampled `9990082` primitive words and found one
  positive hit, at `m=5`, `(n,u,q)=(26,10,563)`.  Exact row verification checks
  `204248` primitive necklaces and finds four positive hits, all at `q=563`.
  Matched exact short catalogues through `n<=24`, `q<=999` give `547` positive
  hits for `m=5` and `133` for `m=7`; both reach length `24`, but the sampled
  length-`26` frontier remains an `m=5` phenomenon.
- equalized distribution calibration: `survey_mxq_q_distributions.py` captured
  all sampled `q_abs` values for top-`200` pressure-ranked rows of
  `m=3,5,7`, with `5991524` primitive-word samples retained in
  `working_data/low_q_mxq_random/q_distribution_m3_m5_m7_n25_100_q999_rows200_samples10000_seed20260605.csv.gz`.
  In this aggregate sample, `m=3` has the lower low tail and the only
  `q<=999` samples; the `m=5` frontier therefore looks row-bucket-specific
  rather than a broad sampled-distribution shift.  Plotting notebook:
  `notebooks/nb cycles/q_distribution_m3_m5_m7.ipynb`.
- `generalized-cycles/latin-affine-ordering.md` adds a finite two-adic parameter-space view:
  the Latin-square pattern in symbolic cosets is the parity-cylinder map of
  $2^d-1$ under `T_{m,k}`; diagonal structure reduces to suffix orbits for
  fixed seeds under `T_{k+2\delta,k}`.  This is directly relevant to generalized
  `mx+q` parameter organization.

Research priority:

- build structured hit tables and raster-backed summaries with random-residue
  baselines before drawing conclusions about apparent structure;
- turn the bounded-low-offset/no-long-cycle conjecture into a reproducible
  scan target with explicit parameters;
- keep regular islands even when prime-level factor absorption looks random:
  the useful object may be the finite parameter geometry, not a single
  $\gcd(D_m,\rho_m)$ predictor.

## Analytic Residue Bridge

Core question: connect real weighted-floor geometry for structured parity words
to the finite cyclic-numerator constraints modulo
$D=2^n-3^u$.

Current written source:

- `torus-analytic/analytic-residue-bridge.md`
- `torus-analytic/analytic-embedding-literature-map.md`

Practical first target:

- choose one structured high-floor word family, one prime-power factor
  $p^a\mid D$, and one residue-distribution statistic for
  $\rho_k(b)\pmod{p^a}$ before trying to package the real and finite sides in a
  broader adelic language.

Current status:

- the broad literature mine is parked for later;
- the active practical work is back on weighted drops and high-floor survivor
  structure in `surveys/near-neutral-trajectories.md`.

## Symbolic Cosets And Partition Layers

Core question: represent Collatz dynamics through affine cosets, symbolic
transforms, lambda layers, and partition/lattice views.

Notebook sources:

- `notebooks/nb symbolic cosets/*`
- `notebooks/nb partition layers/*`
- `notebooks/nb lattices/lattice_explore.ipynb`
- `notebooks/nb ab graphs and trees/*`

Extraction direction:

- split pure coset data models and symbolic transforms from notebook display
  and persistence helpers;
- convert stable symbolic formulas into small typed functions with regression
  tests.

Current mining note:

- `generalized-cycles/symbolic-power-coset-mining.md` records the useful subset of the symbolic
  power-coset notebooks: parity-cylinder expansion, generalized
  `T_{m,k}` iterate polynomials, small congruence-condition examples, and the
  limited Hercher-facing role of this machinery.

## Trees, Branches, And Parity Structure

Core question: understand reverse trees, branch behavior, parity images, parity
ratios, and binary sequence structure.

Notebook sources:

- `notebooks/nb trees/*`
- `notebooks/coll_extension.ipynb`
- `notebooks/branch_point_explore.ipynb`
- `notebooks/nb sequence parity/*`
- `notebooks/nb parity ratios/*`
- `notebooks/unique binary sequences.ipynb`

Current cleanup status:

- parity-ratio notebooks now have purpose/status headers;
- `parity_ratios1.ipynb`, `parity_ratios4.ipynb`, and `parity_ratios5.ipynb`
  are the retained active variants;
- `parity_ratios2.ipynb`, `parity_ratios3.ipynb`, and
  `rats_explore_ipad.ipynb` are archive candidates after checking for unique
  examples.

Extraction direction:

- move reusable sequence statistics and plotting scaffolding into package
  modules;
- keep generated image artifacts only when they are curated evidence.

## Torus Cycle Closure Equation

Core question: reformulate the Collatz integer cycle condition as an exact
equation on the log-2 / log-3 torus, derive its quantitative consequences for
near-critical rows, and use the resulting coordinates as new entries in the
cross-domain survey.

The embedding $N \mapsto (\{\log_2 N\}, \{\log_3 N\})$ gives a skew product:
both steps rotate the $y$-coordinate by $\beta = 1-\log_3 2$; only odd steps
advance the $x$-coordinate by $\alpha = \log_2 3 - 1$.  The key analytic
content comes from the `+1` additive corrections rather than the pure
multiplicative structure.

The cycle identity $\prod_{j:\text{odd}} (3N_j+1)/N_j = 2^n$ (exact
product-telescoping) factors into a pure-multiplicative term $3^u$ and
additive corrections, giving the **torus closure equation**:

```math
\sum_{j:\text{odd}} \log_2\!\left(1 + \frac{1}{3N_j}\right)
  = \log_2\!\left(1 + \frac{D}{3^u}\right),
\qquad D = 2^n - 3^u.
```

For near-critical rows with small $D$, the right side is $\approx D/(3^u\ln 2)$.
The left side is bounded by $u/(3 N_{\min} \ln 2)$ from above and
$1/(3 N_{\max} \ln 2)$ from below, giving an exponential squeeze on both the
minimum and maximum trajectory values that any cycle in this row must contain.

Two new coordinates produced by this construction:

- $\Xi(b, N_0)$: the computable left side for any trajectory window; measures
  how close the window is to torus cycle closure independently of $Q$ bits and
  AB floor;
- $\theta(b) = \{\log_2(\rho(b)/D)\}$: the torus address of the candidate cycle
  starting point $x_0 = \rho(b)/D$; reduces to $\{\log_2 x_0\}$ for exact
  integer cycles.

Current written sources:

- `torus-analytic/torus-cycle-closure-equation.md` (primary; contains derivation, squeeze,
  AB floor connection, and three concrete experiments)
- `torus-analytic/torus-directions.md` (embedding setup and visual exploration targets)
- `torus-analytic/analytic-residue-bridge.md` (complementary finite-arithmetic side)

Key connections:

- the $\Xi$ coordinate is a new column for `tools/supply_cross_domain_survey.py`
  and the `integer-supply/integer-supply-cross-domain-program.md` dashboard;
- the torus address $\theta(b)$ places AB words and integer-supplied words in a
  common geometric frame for comparison;
- the exponential squeeze gives trajectory-value lower bounds as a function of
  $D$, linking Diophantine approximation quality directly to cycle feasibility;
- the continuous torus Fourier question from `torus-analytic/torus-directions.md` is the
  spectral version of this same structure; the closure equation is the
  time-domain statement;
- `5x+1` verified closed orbits can be used to calibrate the $\Xi$ vs $R$ gap
  (they satisfy $\Xi = R$ exactly by definition).

Current status: derivation complete; experiments not yet run.  Active next
steps are Experiments 1--3 in `torus-analytic/torus-cycle-closure-equation.md`:
$\Xi/R$ on saved terminals, $\theta(b)$ distribution, and peak-value squeeze
verification.

## External Bounds And Reference Material

Core question: connect local cycle-obstruction work to the literature on
verified ranges, cycle-member lower bounds, and Hercher-style arguments.

Current written sources:

- `hercher/hercher.md`
- `hercher/hercher2.md`
- `surveys/sequence-structure-survey.md`

Open bridge question:

- the m-cycle literature gains force by staying in the positive-integer class;
  keep asking whether rational $Q_{\text{odd}}$ block extremals or negative
  controls reveal a statistic worth carrying back to a Hercher / Simons-style
  admissibility argument.

Reference handling:

- PDFs and extracted paper text should remain local unless explicitly approved
  for version control;
- durable summaries and comparisons belong in `docs/research/`.
