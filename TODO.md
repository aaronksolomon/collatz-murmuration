# TODO

Active high-value work only.  Completed and deferred historical checklists are
preserved in [`TODO-completed.md`](./TODO-completed.md).

## Entry Rules

- Every new TODO item or initiative must include an `Added YYYY-MM-DD` date.
- Keep only current, high-value work here; move completed or superseded items
  to `TODO-completed.md` during periodic cleanup.
- Research computation must answer a stated structural question.  Expanding a
  row range is not a goal by itself.
- Active mathematical sequencing may also be reflected in
  `docs/research/priorities.md`, but theorem status belongs in results, proof,
  and theory-index files.

## P0 — IA AB-Isolation And Structural Amplification

Added 2026-07-14.

Objective: obtain a row-uniform algebraic exclusion of nontrivial integer-cycle
words.  The working loop is

```text
tractable exact data
  -> identify the obstruction mechanics
  -> formulate and prove the structural theorem
  -> extend it uniformly to all rows
  -> close integer admissibility.
```

The repository's current proof architecture is replaceable.  Existing theorems
must be used under their proved hypotheses, but future research is not confined
to those hypotheses or routes.

### Established foundation

- [x] Added 2026-07-14 — Preserve the immutable AB-isolation synthesis and
  claim-status register.
- [x] Added 2026-07-14 — Prove and index the mechanical trough identity,
  minimal-cycle primitive reduction, exact legal bridge bijection, isolation
  and support walls, laminar interval decomposition, rooted singleton minimum,
  scaling law, and band-depth law.
- [x] Added 2026-07-14 — Audit $M_{u,z}$, $m_A$, Layer 0 scope, root
  conventions, primitivity, residue/carry logic, and ABC/RLL interfaces.
- [x] Added 2026-07-14 — Correct the AB-mechanical narrow proof status: its
  final Layer 2 contradiction remains conditional on named debts.
- [x] Added 2026-07-14 — Relocate constrained-$\rho$ families under
  `docs/research/integer-admissibility/` and repair navigation.

### Algebraic obstruction program

- [ ] Added 2026-07-14 — Define the strongest useful admissibility-conditioned
  wall: every nonzero primitive legal bridge attaining the required residue is
  either impossible or loses the complete surviving Archimedean width.
- [ ] Added 2026-07-14 — Determine which of primitivity, legal laminar
  structure, exact residue compatibility, cyclic closure, and carry
  representation genuinely amplify the unrestricted $O(m_A/u)$ wall.
- [x] Added 2026-07-14 — Prove that every legal singleton bridge is primitive.
- [x] Added 2026-07-14 — Classify the canonical maximum-plateau tie-break for
  singleton bridges, the remaining refinement of the rooted rank-one theorem.
- [ ] Added 2026-07-14 — Determine whether the stronger claim that the least
  positive canonical bridge is always singleton is needed by the obstruction;
  do not pursue it merely to strengthen the finite C2 observation.
- [x] Added 2026-07-14 — Derive exact one-interval and two-token
  syndromes, including their legal nesting/disjointness and residue formulas.
- [ ] Added 2026-07-14 — Attack singleton, one-interval, and two-token
  nonattainment wherever the band bound proves those families exhaustive.
- [ ] Added 2026-07-14 — Express any successful finite obstruction pattern as
  a row-uniform theorem before expanding the compute domain.

### Directed finite computation

- [x] Added 2026-07-14 — Implement and test compressed Christoffel evaluation
  of $M_{u,z}$, modular $M_{u,z}$, and the exact eligible singleton minimum.
- [x] Added 2026-07-14 — Implement a streaming detached width-and-band probe
  and validate it against the $n\le18$ exact census.
- [x] Added 2026-07-14 — Complete the exact panels through $n\le256$ and the
  declared six-row performance panel through $n=1{,}569{,}221$.
- [x] Added 2026-07-14 — Implement compressed arbitrary interval-token sums
  when required by the one-interval/two-token algebra.
- [ ] Added 2026-07-14 — Formulate a uniform large-row obstruction with an
  explicit onset $N_0$; investigate the expected practical scale
  $10^3\lesssim N_0\lesssim10^4$ algebraically before extending computation.
- [ ] Added 2026-07-14 — Quantify the IA-required basin interface
  $X_{\mathrm{IA}}$.  Test the hypothesis that $X_{\mathrm{IA}}\approx10^4$
  suffices, while retaining Barina's $X_{\mathrm{known}}=2^{71}$ as the
  available imported verification ceiling.
- [ ] Added 2026-07-14 — Specify the finite base-case certificate for
  $n<N_0$, including its exact obstruction statement, domain, completeness,
  and checker before launching the run.
- [ ] Added 2026-07-14 — Produce the finite base-case obstruction certificate
  with streaming outputs, a detached run, and one factual series summary.
- [ ] Added 2026-07-14 — Return neutral compute packets to the GPT theory agent
  for algebraic interpretation and theorem generation.

The intended closure architecture is a uniform obstruction for $n\ge N_0$, a
finite certificate below $N_0$, and basin entry below $X_{\mathrm{IA}}$, with
$X_{\mathrm{known}}\ge X_{\mathrm{IA}}$ supplied by an imported verification
theorem.
Do not target a genuine Layer 0 survivor row without a specific unresolved
mechanism that cannot be decided by this architecture.  Survivor-scale
computation requires an explicit written justification before it is added
here.

### IA program reorientation

- [x] Added 2026-07-14 — Reconcile the canonical merged AB proof's debt table
  with later Layer 2 result claims; do not cite AB exclusion until the conflict
  is resolved.
- [ ] Added 2026-07-14 — Archive the pre-isolation IA directions after the
  first theory-agent analysis of the new algebra and proposed uniform
  obstruction; do not archive the interim reset prematurely.
- [x] Added 2026-07-14 — Publish an interim canonical IA rewrite around
  structural amplification, sparse residue/carry cells, and replaceable ABC,
  selector, and RLL modules.
- [x] Added 2026-07-14 — Leave one canonical current directions file and one
  compact current debt matrix.
- [ ] Added 2026-07-15 — Promote the interim directions to a final current
  architecture, and archive superseded strategies, only after theory-agent
  analysis identifies a credible uniform obstruction and onset $N_0$.

## P1 — Research Document Integrity

Added 2026-07-13; retained 2026-07-14.

- [x] Added 2026-07-15 — Refactor `theory-result-index.md` into an externally
  readable, comprehensive theorem-level catalog of every distinct canonical
  named proved result: precise standalone statements in current notation,
  supporting-chain name/status/source coverage, explicit hypotheses and proof
  status, and a compact local glossary, with directions, open targets,
  empirical panels, and program status removed.
- [x] Added 2026-07-13 — Establish the IA explainer and
  `docs/research/symbol-glossary.md` as the first clean terminology/symbol
  baseline.
- [ ] Added 2026-07-14 — Audit every new AB-isolation symbol and term before
  promoting it beyond constrained-$\rho$; propagate settled replacements
  through current results, directions, the theory index, and later explainers.
- [ ] Added 2026-07-13 — Complete the terminology/source audit table for
  AB-supported rows, rooted words and necklaces, branch/parity words, cyclic
  profiles, cylinder residues, transport language, and proof-status labels.
- [ ] Added 2026-07-13 — Mark stale or superseded non-archived direction and
  proof-summary documents without rewriting archived originals.
- [ ] Added 2026-07-13 — Propagate canonical terminology and corrected theorem
  status through non-archived explainers, research READMEs, and proof summaries.
- [ ] Added 2026-07-13 — Add a lightweight research-doc audit covering row
  domain, rooted/necklace distinction, theorem status, empirical labels,
  canonical links, and archived-source use.
- [ ] Added 2026-07-13 — Re-read non-archived IA documents after the program
  reorientation and consolidate remaining inconsistencies here.
- [ ] Added 2026-07-14 — Keep the theory-result index synchronized when a
  theorem is proved or its proof status changes; keep open, empirical,
  falsified, and strategic material in the appropriate results, work, or
  directions files.

## P1 — Research Data Stewardship

Added 2026-07-14.

- [ ] Added 2026-07-14 — Add the constrained-$\rho$ and IA width-band artifact
  families to the working-data indexes after the current computation round is
  stable.
- [ ] Added 2026-07-14 — Preserve one factual Markdown summary per multi-run
  probe series, cross-linked to streamed CSVs, logs, checkpoints, and wrappers.
- [ ] Added 2026-07-14 — Keep PDFs untracked and require explicit approval
  before removing any tracked or generated-looking research artifact.

## P2 — High-Value Modernization Debts

Retained 2026-07-14 from the earlier modernization ledger.

- [ ] Added 2026-07-14 — Triage remaining active notebooks and untracked
  references before moving notebooks, stripping outputs, or broadening ignore
  rules.
- [ ] Added 2026-07-14 — Review `archive/version-2.0-snapshot/` for reusable
  results, examples, and regression tests before retiring compatibility code.
- [ ] Added 2026-07-14 — Split `coll_functions.py` and `coset.py` into focused
  typed modules only when tests are added alongside the rewrite.
- [ ] Added 2026-07-14 — Convert valuable notebook assertions into focused
  tests and mark heavyweight optional-dependency tests explicitly.
- [ ] Added 2026-07-14 — Keep plotting/display dependencies outside pure
  mathematical modules and separate graph construction from rendering.
