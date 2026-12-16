# Research navigation

For current work, choose the authority you need and read only its relevant scope:

| Need | Entry |
|---|---|
| Agent/process rules | [Root contract](../../AGENTS.md) and its task-specific guides |
| Current IA research selection | [Stable direction pointer](integer-admissibility/directions/integer-admissibility-directions.md) |
| IA workspace/source discovery | [Program navigation](integer-admissibility/navigation/README.md), then the owning workspace |
| Cross-agent decisions and rounds | [Coordination](integer-admissibility/coordination/README.md) |
| Exploratory structure program (adopted 2026-12-15): map, findings, steward handoff | [Structure program](structure-program/README.md) |
| Exact theorem or empirical claim | Search [theory index](theory-result-index.md) or [empirical index](empirical-result-index.md) by ID; follow source |
| Export/selection rules | [Compact standard](compact-theory-standard.md): direct source use; task/reuse-triggered companions |
| Statement/promotion rules | [Results standard](results-file-standard.md) |
| Literature imports | [Reference rules](references/README.md) |
| Older notebook/theme context | [Thread map](thread-map.md), a historical survey |

Results/proofs own mathematics; directions own selection; ledgers preserve
chronology. New local work does not automatically revise the program direction.
Do not load this entire catalog or the result index to onboard a narrow task.

## Retained catalog — historical discovery

The catalog below is preserved from before the September 21 workflow integration.
Its status/priority language and old path-shaped text are historical, not competing
current directions. Use the entry table above and resolve old paths through
`tools/ia_layout.py --resolve OLD_PATH`. No open route is closed or demoted by
this navigation clarification.

## Folder Structure

Navigation and index files stay at this root level:
`README.md` (this file), `thread-map.md`, `priorities.md`,
`theory-result-index.md`, `empirical-result-index.md`.

Topic subfolders (each has its own `README.md`):

| Folder | Topic |
|---|---|
| `ab-minimax/` | AB minimax theorem, H2 neighborhood proofs, algebraic formalization |
| `cycle-bounds/` | Core cycle framework, integer criterion, finite cycle-length bounds |
| `unbounded-trajectories/charged-order-ideal/` | UT-hosted cross-program lifted-charge ladder, all-row child/ballot mechanics, zero-fiber singularity, and cycle/open continuation boundary |
| `integer-admissibility/` | Current IA hard-edge strategy, affine return, legal/cross-row theorem sources, canonical obstruction results, and predecessor modules |
| `integer-supply/` | Integer supply programs, cylinder/tail-cap programs, scored cross-domain dashboard; ABC Archimedean (A) thread; historical Step 3 predecessor to IAP |
| `rho-cascade/` | Shifted-$\rho$ dyadic cascade, Haar recurrences, modular divisibility probes |
| `rho-local-ladder/` | Fixed-row $\rho_{\min}$ local-ladder conjecture, RLL proof program, selector/Green kernel work, IA interface |
| `hercher/` | Hercher admissibility, local-minimum affine systems, Knight bridge |
| `generalized-cycles/` | Generalized $mx+q$ cycles, $Q_{\text{odd}}$, symbolic cosets |
| `torus-analytic/` | Torus cycle closure equation, analytic/adelic residue bridge |
| `unbounded-trajectories/` | Results, directions, and work ledger for prefix/excursion constraints on unbounded trajectories |
| `surveys/` | Literature surveys, broad structural comparisons, exploration notes |
| `archive/` | Older notes retained for context |

## Cycle Program

- `priorities.md` is an epoch-independent one-line pointer to the IA directions
  folder while IA remains the active research program.
- `integer-admissibility/ia-structural-heuristics.md` is the maintained
  high-level IA heuristic register. It separates exact supporting boundaries
  from the inverse-Occam, empty-or-tautological, constraint-severity,
  adversarial-survivor, and row-scale hypotheses without treating them as
  theorems or active directions.
- `thread-map.md` summarizes the durable research themes extracted from the
  notebook inventory and points to the current source notes.
- `results-file-standard.md` defines the canonical theorem-facing document
  format and its relationship to work, proof, and directions files.
- `cycle-bounds/cycle-bounds-results.md` gives the canonical directory-level
  rational-cycle, cyclic matrix/lattice, and finite cycle-bound result library.
- `ab-minimax/ab-minimax-results.md` gives the canonical AB minimax results;
  `ab-minimax/ab-minimax-proof.md` retains the expanded proof.
- `ab-minimax/ab-minimax-development-notes.md` preserves the exploratory route, proof
  attempts, and supporting observations behind the theorem.
- `ab-minimax/ab-minimax-cross-session-insights.md` preserves newer proof observations
  promoted from `tmp/`, including ballot-condition and BA-to-AB transfer ideas
  that may be folded into the development notes later.
- `cycle-bounds/cycle-length-bound-standalone.md` is the expanded paper-style
  proof of the finite-range section of `cycle-bounds-results.md`.
- `cycle-bounds/cycle-length-bounds-reference.md` preserves the longer computational and
  continued-fraction development notes.
- `cycle-bounds/cyclic-matrix-lattice-program.md` preserves the matrix/lattice
  experiments, heuristics, and possible research paths.
- `integer-admissibility/constrained-rho-families/constrained-rho-families-results.md` defines the
  active canonical AB-rooted $\rho$ and attainable floor-loss problem.  It
  imports the Lagarias cycle criterion and Smith normal form infrastructure,
  then places the arithmetic search on one canonical representative per
  necklace.
- `generalized-cycles/generalized-cycle-row-guided-hits.md` records the first reviewed
  cross-multiplier row-guided `mx+d` hit survey and the factor-absorption
  follow-up questions it exposes.
- `generalized-cycles/3xq-cycle-fiber-map-primitive-small.md` records the exact primitive-word
  map to least `3x+q` offset fibers for `n <= 12`, with a Bokeh HTML view and
  a first Hercher-generalization read.
- `theory-result-index.md` is the comprehensive catalog of distinct canonical
  named analytic or symbolic proved results across the repository. Standalone
  theorems are stated precisely in current notation; smaller named chain
  results are retained at minimum by name, proof status, and source.
  Exceptional exact certificates that discharge a named closure-route
  obligation or establish a novel major bound/exclusion also belong in this
  theorem stack. Other durable computational findings belong in workspace
  empirical-results files and the empirical index; supporting computations
  remain in `working_data/` and work ledgers. Open, falsified, and strategic
  material belongs in results, work, and directions files as appropriate.
  The index supersedes the older `archive/theoretical-overview-map.md`.
- `empirical-result-index.md` is the companion catalog for reviewed exact
  censuses and statistically documented samples. It records population,
  method, uncertainty, provenance, and interpretation boundaries and keeps
  exploratory probe output out of canonical empirical claims.
- `integer-admissibility/word-floor-exclusion/` is the parallel IA thread
  for average/bulk word floors and the adversarial high-floor tail. It links
  random fixed-row baselines and supplied-window quantiles to R35–R36 dyadic
  bridge mass, RLL shell localization, and constrained-$\rho$ tail cleanup.
- `archive/theoretical-overview-map.md` is a legacy high-level map of the
  obstruction picture (symbolic dynamics, cyclic quotients, denominator
  arithmetic, generalized `mx+d` probes).  It predates the ABC program
  framing and the theory-result-index; retained for historical context but
  not actively maintained.
- `generalized-cycles/q-odd-status.md` records the current conclusion that $Q_{\text{odd}}$ and
  the $\mathbb{Z}/D\mathbb{Z}$ normal form are useful infrastructure and
  negative controls, but are parked as the main route to a stronger
  cycle-length bound.
- `generalized-cycles/qodd-boundedness-recurrence.md` records the sharper noncyclic boundedness
  reformulation: after powers of $3$ are stripped from the denominator,
  $Q_{\text{odd}}$ decomposes into fixed-denominator numerator fibers
  `p -> p/2` or `(3p+q)/2`, with parity-cylinder and block recurrences as the
  main experimental handles.  Its current conclusion is negative for direct
  boundedness: the rational problem is not easier than integer Collatz, so the
  useful residue is the exact fiber/block language it supplies.
- `hercher/hercher-qodd-bridge-directions.md` records corrected follow-up directions
  for connecting $Q_{\text{odd}}$ / cyclic quotient coordinates to
  Hercher--Simons rise/fall block systems.
- `hercher/hercher-local-minimum-affine-program.md` records the next Hercher-facing
  direction after parking denominator-absorption statistics: study the
  local-minimum affine system with integer, positivity, ordering, and
  size-forcing constraints.
- `hercher/integer-admissibility-defect-program.md` records the broader defect
  program around local-minimum count $m$, descent defect $L-m$, and the
  question of whether integer admissibility pushes words away from the
  maximal-alternation boundary.
- `integer-supply/trajectory-structure-supply.md` records the broad integer trajectory-window
  supply model: row large-deviation cost, fixed-row-like $m$ supply, AB floor /
  Haar-loss placement tails, and endpoint return as a later filter.
- `integer-supply/integer-tree-cylinder-program.md` records the focused integer-supply /
  cylinder / tail-cap program.  Its latest appends include the entry-scale
  counter spikes, the triangular residue counter that reaches row `(317,184)`,
  the symbolic correction-distribution refresh, the coupled scale/cap frontier,
  and the cylinder-conditioned scale/cap replay.  Current read: named cylinders
  are useful supply strata but not a standalone symbolic-tail mechanism; the
  main proof-facing route is now recurrence-backed scale/cap certification plus
  a finite-minimum/integrality cutoff.
- `integer-supply/integer-supply-cross-domain-program.md` records the thread that uses actual
  integer trajectory supply as the outer filter, then scores supplied words
  across AB floor / reciprocal-prefix mass, Hercher local-minimum affine
  quantities, $\rho$ / Haar / cascade quantities, endpoint return quality, and
  modular context.  Split from `hercher/hercher-local-minimum-affine-program.md` when
  the work became a broader multi-coordinate scoring program.
- `integer-supply/cylinder-program-session-summary.md` is the 2026-06-08 session-state
  catch-up document for the integer cylinder program: key empirical findings,
  falsifications, and open search directions with recommended next experiments.
  Backed by the longer working logs in `working_data/`.
- `ab-minimax/ab-h2-large-row-deficit-proof.md` is the concise proof-facing note for the
  row-scaled AB-local Hamming-`2` candidate-minimum deficit.  It records the
  current large-row template envelope, the finite small-block audit boundary,
  and the Green-kernel / AB-well coordinates that make the result tractable.
- `ab-minimax/ab-green-floor-loss-program.md` is the standalone review-facing program note
  for the AB Green floor-loss direction.  It gives the Collatz cycle context,
  the observed row-scaled AB floor-loss signal, the recurrence / Green-kernel
  and H2 foundations, the move beyond Hamming distance, and the main open
  integer-contact challenge.
- `surveys/gpt55-ideas-6-15-2026.md` is the 2026-06-15 AB/Green exploration backlog:
  a ranked list of algebra and probe directions for theorem-capable AB/Green
  floor-loss machinery, focused on an exact AB-centered cocycle/Green spike on
  row $(317,200)$ using retained supplied frontier words.
- `ab-minimax/h2-algebraic-formalization-program.md` records the algebraic formulation
  program behind the H2 mechanics: cyclic word modules, AB necklaces, Green
  kernels, defect transport, and structural word-algebra literature directions.
- `integer-supply/supplied-floor-bound-scenarios.md` records the first best-case cycle-bound
  implications of the observed integer-supplied AB-floor trend, including
  constant-ceiling sensitivity, exponential-floor scenarios, and the active
  long-running row-floor scans.
- `unbounded-trajectories/unbounded-trajectories-results.md` is the standalone
  exact theorem-facing summary for the unbounded thread.
- `unbounded-trajectories/unbounded-trajectories-emp-results.md` contains its
  durable program-shaping finite findings and exact empirical boundaries.
- `unbounded-trajectories/prefix-no-drop-ceiling-directions.md` is the stable
  pointer to the sole active sequential direction epoch. Direction 02 uses the
  suffix-minimum branch split and all-row endpoint-charged wrap/atom
  architecture, including the bottom/rung horizons and noncoprime cofactor
  boundary; Direction 01 preserves the frozen effective-ceiling program.
- `unbounded-trajectories/unbounded-trajectories-work-02.md` is the active
  append-only ledger; `unbounded-trajectories-work.md` is the closed first
  volume.
- `unbounded-trajectories/charged-order-ideal/` is the UT-hosted common finite theorem layer between OAC and
  charged-open UT. COI-R1--COI-R5 give the lifted-$e$ affine leaf, all-row
  neutral transport and ballot protection, fixed-displacement Smith family,
  proper-power gate, and least-state cycle cut. The workspace records why
  these results do not yet merge the two global closure programs.
- `integer-admissibility/integer-admissibility-proof-outline.md` is a retained
  theorem-facing ledger for the predecessor shifted-margin/endpoint-height
  channel.  It is not the current repository-wide IA entry point; its exact
  lemmas remain reusable under an explicit connector.
- `integer-admissibility/integer-admissibility-proof-outline-v2.md` and
  `integer-admissibility/integer-admissibility-proof-outline-v3.md` are
  successive cleaner theorem-facing records of the predecessor L1/L5 branch
  architecture.
- `integer-admissibility/integer-admissibility-proof-outline-v4-frozen.md` is
  the frozen predecessor v4 status snapshot with L1B branch map, D1/D3
  routing, L5B local lemma, and the then-open L5-main hard core.
- `integer-admissibility/integer-admissibility-exact-lemmas.md` collects the stable exact algebra
  used by the proof outline as E1-E7: triangular address, zero-tail itinerary,
  suffix residue, affine suffix, global shadow with the integer-cycle lift
  corollary, pullback fence, and witness-damage lemmas.
- `integer-admissibility/archive/integer-admissability-program-directions.md`
  preserves the archived general IAP directions document (2026-06-26); the
  filename retains its historical misspelling.
- [IA current direction](integer-admissibility/directions/integer-admissibility-directions.md)
  selects the IA17 closure-thrust portfolio. Its embedded continuity audit
  retains every open front from 16.5; active debts live in that direction.
- `integer-admissibility/endpoint-image-tractability/` preserves the promoted
  EIS theorem layer, frozen local directions, and append-only ledger.
- `integer-admissibility/root-word-zero-exclusion/` contains the verified
  post-EIS cyclic-root projector, actual-orbit backward-block separation, and
  conditional first-surviving-row run/rung bounds, together with the repaired
  truncated-filter edge theorem, principal exclusion, and two-generator
  restrictions; its local direction is frozen provenance.
- `integer-admissibility/cross-row-structure/` contains the verified
  `XRS-R1`--`XRS-R18` cross-row arithmetic, fixed-core transport, fixed-ray
  capacity, and Farey-defect layer available to the IA program.
- `integer-admissibility/order-apery-carry/` is a retained all-row positive
  theorem source; SDP and SDN remain its authoritative branch-specific
  sources.
- `integer-admissibility/green-envelope-shadowing/` is the contained dynamic
  companion for the common-clock normal form, legal response envelopes,
  localized odd crossing flux, strict uncrossing energy, and integer
  pseudo-orbit shadowing. It imports the canonical IA/CTF Green library and
  OAC carry data without renaming them.
- `integer-admissibility/central-bridge/` contains CBR-R1--CBR-R8: canonical
  boundary extraction and inversion, nested layers, positive/full-support
  repayment, all-gap packing, boundary energy, low-height octave ordering,
  and unit-free row-uniform boundary complexity.
- `integer-admissibility/resonant-extension/` is the accepted organizing
  framework and master-theorem workspace.  RE-R1--RE-R6 prove its class-level
  obstruction/carry, splitting, lifted-height, quotient, and weighted
  Green-gauge package; inverse and representative-transfer claims remain
  open.
- `integer-admissibility/prime-local-coordination/` is the downstream
  Occam-ordered search for the canonical $R_2$ one-resultant obstruction on
  the legal two-Knight family; complementary and off-diagonal routes are
  fallbacks.
- `integer-admissibility/reciprocal-band-norm/` contains the completed
  RBN-R1--RBN-R12 theorem stack: reciprocal cuts, sliding closure measure,
  prime-local and off-diagonal norm structure, exact repayment quotients,
  coefficientwise-unit sparse-span bounds, uniform two-Knight exclusion,
  endpoint compression, and noncoprime reduced blocks.
- `integer-admissibility/state-packets/ia-state-packet-12.3.md` is the frozen
  pre-Direction-11 handoff used for the Direction-10 theory push. Any later
  handoff requires a successor; the packet is not retroactively rewritten.
- `integer-admissibility/wall-unification/` is the proved lift, carry,
  first-loss, Hensel, and binary-to-ternary localization source through
  WU-R18, plus WU-R19 global carry-free and WU-R20 reciprocal
  quarter-cylinder contact.
- `integer-admissibility/selector-phase/selector-phase-results.md` and
  `integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
  are the canonical SP-R1--SP-R37 result files for the frozen selector-phase
  program. They supersede historical L-label-only citations while preserving
  the v4 outline and work notes as provenance.
- `ab-minimax/ab-minimax-integer-obstruction-direction-note.md` is a retained
  source direction note for the bridge framing.
- `integer-admissibility/abc/abc-program-directions.md` preserves the
  predecessor and module-specific ABC directions; it is not the governing IA
  architecture.
- `integer-admissibility/abc/layer0/abc-layer0-results.md`,
  `integer-admissibility/abc/layer1/abc-layer1-results.md`, and
  `integer-admissibility/abc/layer2/abc-layer2-results.md` are the result-facing
  notes for the three ABC layers; their proved scope is the AB mechanical
  obstruction channel, not arbitrary cycle-word coverage.
- `integer-admissibility/lemma1-work/l1b-work.md` is the L1B branch working note: branch
  map, large-defect complement, HSE Case A/B status, terminal-deficit-1
  certificate data, v-step absorber, floor-phase reduction.
- `integer-admissibility/floor-phase-work/floor-phase-selector-work.md` is the floor-phase
  selector proof ledger: normal form, top-interval reformulation, Beatty
  formula (corrected), Christoffel recursion, D<M criterion, Hensel
  one-candidate reduction, backward deficit ray, discrete-log forbidden set,
  sweep results (n≤10000, defect-Hensel probe, tight-lift survey §§1–19).
- `integer-admissibility/floor-phase-work/floor-phase-selector-work-2.md` is the floor-phase
  selector defect-Hensel implementation and aggregate results for n≤10000.
- `integer-admissibility/floor-phase-work/terminal-carry-rigidity-proof-work.md` is the
  terminal-carry rigidity proof ledger (§§0–18+): Lemmas A–F, boundary-lock
  reformulation, boundary-branch repulsion conjecture, difference cocycles,
  automaton closure formulation, symbolic descent, Lemma F via symbolic
  finite-state descent.
- `integer-admissibility/floor-phase-work/terminal-boundary-proof-draft.md` — boundary-proof
  draft stub.
- `integer-admissibility/d1-d3-work/d1-work.md` and `integer-admissibility/d1-d3-work/d1-d3-pivot-and-selector-crux.md`
  record the D1 transport-collapse proof and the D1/D3 selector-crux pivot.
- `integer-admissibility/d1-d3-work/d3-bridge-harmful-middle.md` records the D3 bridge to
  the harmful-middle condition.
- `integer-admissibility/l5-selector-separation-equivalence.md` and
  `integer-admissibility/l5_main_ab_rigidity_agent_memo.md` record the L5
  selector separation equivalence and the AB-rigidity agent memo.
- `integer-admissibility/lemma5-crux-ledger.md` is the standalone external-review snapshot of the
  current L5 hard-band crux: one-cone alignment, side routes, and evidence.
- `integer-admissibility/lemma5-work/lemma5-cap-residue-sublemmas.md` splits the current leading L5-main
  cap-residue route into three proof debts: legal fiber normalization, cap
  endpoint dominance, and dyadic cap-residue gap.
- `integer-admissibility/lemma5-work/lemma5-cap-residue-core-spike.md` is the live blackboard note for the hard
  dyadic phase comparison, including the exact cap phase numerator,
  high-block formula, and root-pullback order target.
- `integer-admissibility/lemma5-work/lemma5-cap3-followon-spike.md` is the active follow-on launchpad for
  Cap-3: current status, named lemma extraction, endpoint-scope sign selector,
  and next falsifiable probes.
- `integer-admissibility/lemma5-work/lemma5b-final-scale-proof.md` promotes the Step 4/L5B upper-contact
  endpoint no-shield argument into theorem-facing proof form, with explicit
  final-scale constants and the current Cap-3 bridge target.
- `integer-admissibility/lemma5-work/lemma5-global-pullback-positivity.md` is the focused working note for
  proving $\Theta_{\mathrm{all}}(f,C/n)>0$ in the exact low-entry lift-zero
  branch.
- `integer-admissibility/lemma5-work/lemma5-two-contact-phase-program.md` extracts the independent review's
  most promising route: generate two active contacts, eliminate the singleton
  suffix phase, and test the resulting $\Xi_{i,j}$ obstruction.
- `integer-admissibility/step3-integer-supply-spike.md` is the active append-style log for the
  integer-contact spike: falsifiable supplied-floor hypotheses, word-preserved
  probes, and the route toward a theorem-capable Step 3 invariant.
- `integer-admissibility/step3-closure-cocycle-proof-sequence.md` is the current theorem-facing
  successor to the Step 3 spike.  It defines the fixed-coordinate orbit,
  cylinder-residue orbit, carry/source cocycle, normalized closure error
  $K_j$, and the foundational lemma sequence for low-entry near-return.
- `integer-admissibility/step3-closure-cocycle-probe-log.md` is the append-style empirical log for
  the closure-cocycle / entry-barrier thread.  It records falsification gates,
  entry-barrier probes, triangular-address certificates, and sequential reads.
- `integer-admissibility/step3-low-entry-barrier-hypothesis.md` isolates the active Lemma 2B spike:
  low entry is not automatic for generic AB-like words, while actual cycle
  supply now runs through the residue-lift identity and a two-sided
  upper-scale / lift-zero theorem.
- `integer-admissibility/step3-integer-itinerary-ab-mismatch-spike.md` isolates the current hard
  bridge inside Step 3: proving that a long high suffix that is an integer
  itinerary of the triangular quotient is incompatible with AB-like
  lower-envelope geometry.
- `integer-admissibility/step4-shifted-margin-proof-attempt.md` derives the direct contrapositive
  form of Lemma 5 from the exact zero-address and quotient-rigidity inputs,
  and reduces the missing algebra to active-suffix bad-interval separation.
- `integer-admissibility/step4-shifted-margin-falsification-spike.md` formulates the algebraic
  hypothesis layers behind Lemma 5 and prioritizes falsification attempts:
  stress the strong continuum shifted margin, but use the endpoint-height split
  as the current proof-facing reduction, with a residual low-endpoint
  no-gap debt.
- `integer-admissibility/step3-centered-envelope-working-log.md` is the fresh append-style log for the
  current Step 3.2 centered-envelope phase.  It tracks the proof and probe
  work around $X_{B+t}=P_tX_B+H_t$, direct centered damage
  $G_A^-(w)\gg1/n$, the high-AB-ridge / low-word-height diagnostics, the
  shifted-margin Step 4 formulation, and the fallback scale-transfer ratio
  $(R_H+\operatorname{edge}_n)/X_B$.
- `archive/integer-admissibility-program-status-2026-06-17.md` is the archived
  dated status snapshot from before the shifted-margin simplification.  Keep it
  for historical orientation, not as the current proof target.
- `integer-admissibility/abc/abc-program-directions.md` is the predecessor ABC
  synthesis (Archimedean–Beatty–Carry); its layer structure, selector lift
  gap, forced corridor, and Lemma F model remain module provenance.
- `integer-admissibility/hard-band-trajectory-scale-experiments.md` records the
  hard-band trajectory scale experiments supporting the scale/cap obstruction.
- `integer-admissibility/gpt55-crux-review.md` is the GPT-5.5 crux review for
  the L1B/L5 interface as of 2026-06.
- `torus-analytic/analytic-residue-bridge.md` records the first analytic / adelic detour for
  the cyclic numerator residue problem and narrows it to primewise residue
  distribution on structured high-floor word families.
- `torus-analytic/analytic-embedding-literature-map.md` preserves the broader search mine
  behind that detour: direct Collatz-adjacent references, non-Collatz analytic
  ambient spaces for finite cyclic residues, and an intuitive ranking for later
  exploration.
- `surveys/collatz-literature-survey.md` is the living literature map for the active
  research directions in this repo: where each thread sits relative to known
  results, what references are most relevant, and where to look before starting
  a new proof or probe direction.  A narrower analytic-embedding search map
  lives in `torus-analytic/analytic-embedding-literature-map.md`.
- `torus-analytic/torus-directions.md` records a prospective visual/analytic direction using
  $(\{\log_2 N\},\{\log_3 N\})$ torus coordinates as an empirical comparison
  surface for near-return witnesses, generalized cycles, and residue/Fourier
  questions.
- `torus-analytic/torus-cycle-closure-equation.md` develops the reformulation of the Collatz
  integer cycle condition as an exact equation on the log-2 / log-3 torus.  It
  derives the exponential squeeze on minimum and maximum trajectory values for
  any cycle in a near-critical row, introduces the $\Xi$ closure coordinate and
  torus address $\theta(b)$, and lists three concrete experiments not yet run.
- `surveys/sequence-structure-survey.md` is the current broadened exploration frame:
  compare local-minimum blocks, row supply, rational floor geometry, weighted
  profiles, residues, and generalized-map contrasts before starting another
  narrow bound path.
- `surveys/cross-family-sequence-panel.md` records the first shared panel artifact,
  starter commands, and the analytic-residue handoff from the broadened survey.
- `generalized-cycles/symbolic-power-coset-mining.md` records what to preserve from the symbolic
  power-coset notebooks before the Hercher local-minimum affine restart:
  parity-cylinder expansion, generalized `T_{m,k}` formulas, and small
  congruence-condition examples.
- `generalized-cycles/latin-affine-ordering.md` records the Latin-square pattern in symbolic
  cosets: the parity-cylinder map of $2^d-1$ under $T_{m,k}$ and the diagonal
  reduction to suffix orbits for fixed seeds.  Directly relevant to generalized
  `mx+q` parameter organization and the two-adic parameter-space view.
- `rho-cascade/rho-dyadic-affine-cascade.md` records the shifted-$\rho$ dyadic affine
  cascade extracted from the rational notebooks, the compact recurrence
  overview, and the relevant random-affine / cascade / Haar-Walsh literature
  context.
- `rho-cascade/rho-fixed-row-cascade-analysis.md` records the active recurrence-side
  analysis split out from the cascade overview: exact product-tail comparison,
  fixed-row moment DP, near-critical row scans, and the Hercher-facing
  high-frontier effective-diffuseness target.  Under the local-ladder working
  assumption, adversarial searches currently support the conservative theorem
  target $R\ge 0.90 \Rightarrow E/m\ge 0.80$, where $E$ is the inverse-Simpson
  effective Hercher block count; fixed small top-$k$ concentration bounds are
  rejected.
- `rho-cascade/rho-cf-spectrum-probe-survey.md` records the probe series exploring the
  bridge between the cascade characteristic function $\hat\mu(\xi)$ and modular
  divisibility $\Pr(D\mid\rho)$.  All results are negative or
  boundary-setting except the AP-singleton theorem (exact formula for $n=2u$
  rows).  Full survey of five probe families across 14 rows; no generic spectral
  signal was found.
- `rho-cascade/rho-modular-cycle-obstruction.md` records the 2026-06-08 review of
  Claude-generated DP probes around the cyclic numerator $\rho$ program: which
  probes survived review, which claims were corrected, and which exact small-row
  checks are worth keeping.
- `rho-local-ladder/rho-local-ladder-proof-work.md` extracts the current local-ladder proof
  search from the dyadic cascade thread: oriented transfers, centered-walk
  slack, primitive-row proof, and the remaining nonprimitive obstruction.  The
  theorem is now treated as a working conjecture for the Hercher-$\rho$ bridge;
  proof closure should resume if that bridge proves useful.
- `rho-local-ladder/rho-local-ladder-results-v3.md` is the current standalone RLL
  result synthesis.  It places fixed-row comparison geometry explicitly inside
  the larger IA program and separates proved reductions, empirical Green
  margins, falsified routes, and open repayment/classification debts.
- `rho-local-ladder/rho-ll-directions.md` and `rho-local-ladder/rho-ll-work.md` are the
  current direction synthesis and append-only ledger.  RLL is treated as a
  structural layer for understanding potential admissible words, not as an
  admissibility-preserving mutation path or an immediate cycle-exclusion
  theorem.
- `rho-local-ladder/local-ladder-plain-english.md` is a non-technical summary of the local
  ladder conjecture: what $\rho$ is, why it matters, and what the conjecture
  says about fixed-row cyclic $\rho_{\min}$ geometry.  Intended as orientation
  for the broader ladder/cascade thread.
- `rho-local-ladder/unified-ladder-slack-characterization.md` is a reoriented exploration note
  (2026-06-10) for the envelope theorem: combining global local-ladder order,
  finite-shell deficit templates near AB, and conditional slack bounds for the
  high-floor region.  The original "whole word space characterization" target
  was narrowed; the useful version is an envelope combining the three pieces.
- Knight's 2026 "Collatz high cycles do not exist" result should be kept in
  mind as nearby literature for the high-$\rho$ / balanced-word layer: it
  identifies rational high-cycle parity vectors with upper Christoffel words
  and proves those rational high cycles are not integer cycles.  The current
  project-local bridge should therefore focus on the intermediate admissibility
  diagnostics around $\rho_{\min}$ frontiers, block-term concentration, and
  integer near-return windows rather than claiming novelty for the balanced
  high-cycle structure itself.
- `hercher/knight-high-cycle-bridge.md` records the detailed mapping from Knight's
  high-cycle notation into the repository's $\rho/(2^n-3^u)$ coordinates and
  lists the next Christoffel-distance, reverse-root, and Hercher-block overlay
  experiments.
- `rho-cascade/rho-divisibility-tree-probe.md` records the first exact small-row placement
  test for $D\mid\rho$ and $\gcd(D,\rho)$ inside the fixed-row $\rho_{\min}$
  ascent landscape.  The current result is negative: primitive exact hits are
  absent in the checked positive rows, and partial absorption is broadly
  distributed rather than concentrated near the Christoffel/high-$\rho$
  frontier.

## Parked Extensions

- `hercher/hercher.md` summarizes why Hercher-style integer admissibility is stronger
  than the direct AB envelope, records why a naive Hercher + rational minimax
  hybrid is not enough, and keeps open the narrower question of whether rational
  block contrasts can feed back into an integer m-cycle admissibility test.
- `hercher/hercher2.md` studies extra-zero distance from the AB boundary and records
  why long descent structure alone only gives constant-factor penalties unless
  stronger discrepancy information is available.
- `surveys/near-neutral-trajectories.md` studies near-neutral integer windows,
  pairwise integer near returns, bridge-range ideas, and the weighted AB defect
  pilot. It now records the negative survivor-collapse test that parks the first
  AB weighted-loss route as an active bound program; the newer AB-neighborhood
  weighting refinement is tracked in `integer-supply/integer-tree-cylinder-program.md`.
- `../notebook-theme-map.md` records the side interest in realized
  power-collision denominators: prime divisibility of $2^m - 3^u$ is elementary,
  but the rational-cycle question is which collisions are realized by
  $Q_{\text{odd}}$ cycles and survive denominator reduction. The inverse
  version asks whether, given an odd prime $p \ne 3$, one can find or bound a
  rational orbit/cycle whose reduced eventual-cycle denominator is divisible by
  $p$.
- The same notebook map also flags a broader rational boundedness search:
  whether every $x \in Q_{\text{odd}}$ has a bounded/eventually periodic
  iterate orbit.  The current fiber reduction makes this a harder extension of
  integer Collatz rather than a simpler route, so it is parked except for
  reusable parity-cylinder and block-recurrence formulas.
- `surveys/speculative-geometry-idea-space.md` condenses the old Claude / GPT geometry
  conversation into a practical map of possible finite experiments: modular
  gluing, AB skeletons, matrix-product encodings, symbolic counts, and rational
  denominator persistence.

## Archive

- `archive/` contains older linear-system and letter-form notes retained for
  context.
- `archive/research-doc-reorg-plan-2026-05.md` preserves an older plan for
  reorganizing the cycle, AB minimax, and cycle-length-bound research notes.
- `archive/2026-06-08-gpt5.5-search-ideas-convo.md` preserves the GPT-5.5
  conversation behind the formal-cycle geometry candidate explorations now
  promoted to `thread-map.md`.
- `archive/ab-h2-deficit-proof-sequence.md` preserves the long Hamming-`2`
  proof-search sequence behind the concise large-row proof note.
- `archive/speculative-geometry-convo-archive/` contains the original spread-out
  Claude / GPT conversation files that were condensed into
  `surveys/speculative-geometry-idea-space.md`.
- Local PDFs are references and should remain untracked unless explicitly
  approved for version control.

## Data Outputs

- `../../working_data/` is the persistent local output area for search reports,
  large tables, exploratory plots, and repeated seed sweeps that should survive
  across sessions but remain untracked.
- `../../data/` is the tracked curated-data area for small reviewed summaries
  that docs or tests should preserve with the repository.
- `../../tmp/` remains disposable scratch.  Promote useful results from `tmp/`
  to `working_data/` during active evaluation, and from `working_data/` to
  `data/` only after they are small, reviewed, and documented.

## Speculative Material

`surveys/speculative-geometry-idea-space.md` is the working reference for speculative
geometry ideas. Treat it as an experiment queue and vocabulary map, not as an
active theorem pipeline comparable to the cycle-minimax or finite-bound work.
