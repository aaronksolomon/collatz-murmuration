# Research integration and direction rules

Status: adopted process, 2026-09-21. Read for theory intake, promotion, ledgers
or strategy changes. Paths in code spans are repository-relative.
[Root contract](../../AGENTS.md).

## Research investment and outcome trees

- Research investment includes AI reasoning tokens and rounds, human attention,
  verification, documentation, and bounded numerical computation. Prioritize
  structural theorems, elegant reductions, adversarial constructions and
  precisely scoped method limits. Extending numerical bounds or excluded row
  ranges is not an independent goal unless explicitly commissioned by the user.
  Finite cases calibrate mechanisms, falsify claims, expose missing hypotheses,
  or discharge named obligations in a general proof. After finite success,
  identify the obstruction to generalization before commissioning another round.
- Treat research directions and compute companions as compact outcome trees,
  not as linear statements of the favored route. At every genuine decision
  node, include the favored or closure outcome and the expected adversarial or
  worst-complexity outcome. Include a null, non-firing, underpowered, or
  model-invalid outcome when it is materially distinct.
- For every recorded branch, state the exact discriminator, the durable payload
  preserved from that outcome, and its named successor node or explicit
  terminal conclusion. Useful payloads include a minimal counterexample,
  counterfamily, surviving free mode, capacity or entropy lower bound,
  unsatisfied core, or exact theorem debt.
- A pause, stop condition, or theory gate is not by itself a productive
  successor. It is complete only when the branch either establishes a stated
  terminal conclusion about the problem or method class, or exports a precise
  theory question and enough preserved structure to begin the next node without
  inventing a new strategy after seeing the outcome. “A new idea is needed” is
  not a branch disposition.
- Design the expected worst case first whenever maintained heuristics predict
  survival, high complexity, or immediate failure of the hoped-for condition.
  In that setting, fast failure is a successful branch discrimination only if
  its witness has a predeclared route into the next analytic or computational
  question.
- Before activating a new direction or compute companion, perform a compact
  branch-completeness audit: What happens if the first probe fails maximally?
  What happens if its statistic is vacuous, reconstructive, or non-firing?
  What happens if the adversary realizes the nominal threshold immediately?
  For each reasonably expected outcome, what can be proved or computed next
  without post hoc strategy design?
- Keep the tree selective rather than exhaustive. Branch only where an outcome
  changes the mathematical claim, preserved evidence, or next action; use
  stable node identifiers and conditional gates so that the active route is
  auditable.
- Do not launch a probe whose reasonably expected terminal dispositions lack
  branches in its governing strategy. If a genuinely unforeseen outcome
  occurs, preserve it, pause downstream phases, and reconcile the strategy
  before further compute rather than silently extending a linear plan.

## Research relevance and counterexamples

Maintainer refinement, 2026-11-13: direct sustained effort toward the strongest
unresolved implication in the assigned scope. Before substantial development,
state briefly in existing work/direction checkpoints: the question, strongest
applicable prior, what remains undecided after that prior, and what success or
failure would change. A structural or behavioral discovery can qualify without
an immediate exclusion gain; identify its new mechanism or reusable consequence.
Difficulty, proof length, sharpness and review acceptance alone do not establish
research value. Simple lemmas and constructions can have decisive consequences.

Test a proposed lemma first against elementary constructions, exact identities
and already controlled families. When one defeats it, preserve the minimal
counterexample and prune or repair the inference. Further study needs a distinct
unresolved question; do not expand an easy falsification into a major survivor
claim merely by increasing scale or completing a redundant parameter region.

For a counterexample or claimed surviving family, name the exact implication
challenged, its satisfied hypotheses, the omitted target conditions, and whether
a stronger applicable prior already rejects the object. Keep these uses distinct:

- **Quick falsification:** disposes of a proposed inference.
- **Structural counterexample:** exposes a previously unresolved missing
  dependency, transfer failure or scoped method limitation, with its consequence.
- **Target-relevant adversary:** survives the strongest applicable tested
  conjunction on one object; list untested, unresolved and omitted conditions.
  This is not attainment of the target itself or evidence that it exists.

Already-excluded objects may establish a new scoped method limit or sharpness
result, but state that purpose and the known exclusion beside the construction.
Open paths cannot refute a lemma requiring cyclic closure. Relative return,
prescribed positive normalized precision and exact closure are different
predicates. Hypothetical hard witnesses may be analyzed conditionally; producing
an actual cycle or an unknown precise-return family is not an admission gate.

Review and integration must assess **correctness** and **scientific consequence**
separately in the existing disposition record. Say what became newly understood
or decidable after the strongest prior, what remains open, and whether to pursue,
retain compactly, absorb or prune. Lead summaries and promotion selection must
reflect that assessment. No new form, reporting quota or approval/wait gate.

## Discovery alignment

Maintainer refinement, 2026-11-19. Keep the phenomenon, guiding intuition and
concrete test distinct. The intuition suggests questions; it is not a premise.
A numerical threshold or easy-to-state conjecture is a diagnostic, not the whole
research objective. At existing direction/uptake checkpoints state which
unresolved dependence the next step investigates and what would distinguish
competing explanations. When a proxy falls, preserve the counterexample, explain
how it succeeds, and identify which underlying question it actually answers.

Favor discovery and understanding of the difficult joint dependencies over a
stream of attainable results. Explore novel representations, constructive and
adverse families, and broader mathematics where they can expose a mechanism.
A convenient class, sharper constant or metric improvement needs an explanatory
connection to the assigned question; feasibility and review acceptance do not
supply it. Difficulty is not itself merit: a simple construction or proof can be
the decisive insight. No requirement to invoke advanced theory, force exclusion,
match an intuition, obtain a record or add a reporting layer follows.

Decompose composite observables before optimizing them: show which contribution
changed, what was held fixed, and whether the mathematical population changed.
Distinguish exact laws, bounded evidence and open explanations. If a framing
change materially changes the question, record the maintainer's choice rather
than silently following the easiest surrogate. Preserve a serious alternative
through the leading explanation's first challenge.

## Return and promotion

[Coordination](../research/integer-admissibility/coordination/README.md) owns
roles, handoff modes and permission boundaries. The
[results standard](../research/results-file-standard.md) owns theorem/empirical
status, document format and promotion thresholds. Read it before creating a
research workspace or results file; each new results file must state that it
follows the standard. The [compact standard](../research/compact-theory-standard.md)
owns selective export creation, fidelity, freshness and independent review.

Repository proof scope is an evidence boundary, not a research boundary: stronger
statements or replacement architectures may be proposed with explicit proof debts.
Unless the user asks Codex to lead theory selection, competing architectures and
research-direction choices go to GPT/maintainer synthesis; Codex may surface
consequences, falsification targets and concise candidates without substituting
its own program for that synthesis.

For a return, compare input baseline, current sources and returned claims. Check
notation, hypotheses, dependencies, novelty/overlap, exact proofs, adverse
outcomes and missing evidence. Record proof status, novelty and compatibility
separately. A correct old-baseline proof need not be new; a later correction to
its premise requires affected review. Preserve unresolved claims as drafts and
send the smallest concrete issue to GPT; unaffected accepted integration proceeds.

- Keep computation agnostic.  A probe answers a stated structural question and
  reports exact definitions, domain, outputs, and counterexamples; its report
  must not choose the next proof route or infer program architecture.  Codex
  updates directions only from an explicit user/theory synthesis or when the
  user asks Codex to evaluate strategy.
- Do not append one research-ledger entry per run.  Preserve raw rows and one
  factual multi-run summary under `working_data/`, then add one compact work
  entry when the computation round is complete.
- Record each substantial theory-agent push as its own sequential work-ledger
  entry when it has historical or practical value.  Preserve the mathematical
  content compactly, label proved/conditional/conjectural claims, and preserve
  its proposed research directions in the active work ledger. The active work
  ledger is the single complete persistent research record for later
  handoffs; it must not require reconstruction of unrecorded strategy from
  chat or from a directions file. Keep research recommendations out of
  results files. Do not put interpretive questions into a factual compute
  entry.
- Do not update a canonical directions file merely because a theory-agent push
  proposes a promising route.  Record the route and its proof debts in the
  active work ledger first.  Promote it into current directions only after it
  has been explicitly reviewed and accepted as established program direction
  by the user or by a later requested synthesis.
- Preserve every open research direction across reorganizations and strategy revisions unless its closure or demotion is explicitly recorded with the supporting outcome or decision.
- Treat strategy reconciliation as a separate, user-initiated operation.
  Between explicit reconciliation points, record theory work in the designated
  work ledger, results file, and any directly required proof or result-index
  entry only.  Do not ripple ordinary theory pushes into canonical directions,
  state packets, READMEs/navigation, or other high-level summaries. A request
  to record or promote results does not itself authorize a strategy/document-
  stack reconciliation.
- After a theory return, check notation, hypotheses, dependencies, and overlap
  with existing results before promotion. Put established analytic or symbolic
  mathematics in the relevant results file, proof derivations in proof files,
  and every new named theoretical result in
  `docs/research/theory-result-index.md`. Put exceptional exact computational
  certificates in the theoretical results stack only when they discharge a
  named necessary obligation in an active closure proof or establish a novel,
  major standalone bound or exhaustive exclusion. Put other durable,
  program-shaping computational findings in a workspace empirical-results file
  or one consolidated program-level compute report and in
  `docs/research/empirical-result-index.md`; keep supporting computations only
  in `working_data/` and the active work ledger. Update program strategy and
  program-level navigation only during an explicit reconciliation pass.
- For a major program reset, first preserve a compact dated snapshot of the
  received synthesis and claim statuses. Then update the program direction
  and its stable program-level pointer without rewriting earlier append-only
  work entries, archived strategy documents, or constituent workspaces.

Mechanical repair of navigation after an already accepted change does not
reopen its adoption. It must not imply selection of a new program architecture.
Do not require a new strategy reconciliation merely to repair a broken pointer;
ordinary theory pushes still do not authorize changes to directions or summaries.

## IA wave trajectory illustrations

Maintainer instruction, 2026-11-13: when a wave constructs native integer
paths that defeat a proposed constraint, extrapolation or composition claim,
include representative **actual trajectory maps** in standard post-processing
and integration. For SR, append them to
[`ia-closure-geometry.ipynb`](../../notebooks/nb%20explainers/ia-closure-geometry.ipynb).
Preserve its existing cells and outputs, and reuse package helpers and plotting
conventions. Researchers preserve the exact construction parameters; Codex owns
the notebook integration. This is not a new researcher publication/wait gate.

Show the specific claim challenged, source/version, exact reproducible entrance
and word, native-parity verification, observed horizon, log-height trajectory
and relevant seams/merger/minimum. Pair visual near-return with endpoint
$P_{\mathrm{end}}$ and $Q_{\mathrm{end}}$ on the original entrance scale;
distinguish bounded-window best precision from all-time $Q_*$. Show a few
meaningful parameter scales when that illuminates the construction, without
turning illustration into an unrequested search. Rational or count-profile
survivors must retain those labels and must not be drawn as native integer
paths. If a full member is impractically large, preserve a faithful bounded
member or clearly labeled analytic scale view and disclose the limitation.

## Work ledgers

- **Work files** are collaborative, append-only ledgers.  Begin with a seed
  context/intro section, then add sequentially numbered entries at EOF; do not
  rewrite earlier entries to reconcile later work.  When a ledger becomes too
  large or its seed no longer gives a compact current handoff, close it with a
  final handoff entry and a status link to a successor such as `*-work-02.md`.
  Start the successor with a compact seed importing the current results and
  directions rather than restating the old ledger; restart entry numbering at
  1 and keep the predecessor as non-active provenance.

## Proofs and directions

- **Proof files** formalize established results with numbered proof steps and
  explicit markers for imported theorems/lemmas/results and unresolved debts.
- **Proof-sequence files** may serve as intermediate skeletons that assemble
  established results in proof order before the full numbered derivations are
  written; label them as intermediate rather than formal proofs.
- **Directions files** are the current forward-looking synthesis for a research
  program, layer, or domain.  Keep them standalone enough to orient new work;
  distinguish imported proved results from conjectural routes, state interfaces
  and priorities, preserve the higher-level landscape interpretation, include
  the active outcome tree and its worst-complexity branches, and link the
  governing work/results/proof files. Directions are the authoritative home of
  open interfaces and program perspective; state packets do not mirror them. A
  linear work order is sufficient only where each predecessor leaves a single
  justified continuation. Date and label the file's status, and archive
  superseded directions rather than leaving multiple files marked current. A
  workspace without sequential direction epochs may update its current file in
  place for minor clarifications only.
- For a fast-moving local research workspace, keep its established directions
  filename as a stable pointer and place sequential active epochs such as
  `directions/<workspace>-directions-01.md` under a local `directions/`
  subfolder.  A material strategy change creates the next numbered file and
  freezes the predecessor.  Keep completed computation programs and other
  superseded strategy out of the active epoch; preserve pre-sequential material
  in one clearly historical local directions file when needed.
- For fast-moving IA strategy, keep `directions/integer-admissibility-directions.md` as a
  stable pointer to sequential files under `integer-admissibility/directions/`.
  Maintain one active epoch with its debts embedded; freeze superseded epochs,
  and reconcile broader research summaries only at an explicit checkpoint.
  Use an integer epoch `N` for a new strategic architecture and a decimal
  successor `N.k` for a theorem-driven replacement that preserves the same
  architecture while materially changing its active debts, order, or compute
  boundary.  Each decimal successor receives its own directions file and
  freezes its predecessor; compute companions inherit the governing epoch
  label but retain their independent sequential `CDIR-NN` number.
- IA governance is one-way. Program-level IA directions may select and cite
  theorem or work artifacts from constituent research workspaces. Constituent
  workspace READMEs, local directions, work ledgers, results, proofs, and state
  packets must not point back to, mirror, or track the active IA epoch, IA debt
  identifiers, IA priorities, or IA compute gate. An IA epoch change therefore
  updates the IA direction stack and program-level pointers, not workspace
  files. Workspace conclusions flow upward during explicit reconciliation;
  the IA program controls which workspaces are active, not vice versa. Frozen
  historical documents may retain IA links that identify their original
  governing provenance; do not rewrite them just to apply this rule
  retroactively.
- Do not recreate `integer-admissibility/ia-current-debt-matrix.md` or another
  compatibility debt register. Current debts live only in the active IA
  direction; retired debt documents remain frozen under `archive/`.
