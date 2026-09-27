# CR-05F1 — propagation-closed periodic corridor fiber

Type: `direct`; **launched and frozen** after explicit maintainer invocation.
Created: 2026-09-26 19:21 -07:00 (America/Los_Angeles).  
Relation to CR-05: focused offshoot of CR-05, not a replacement direction.  
Prepared by: FLDR1 on maintainer instruction.  
Source baseline: `ee2f2bcc013aa9a571ac5eea1bd0c06397a60568`.  
Team: three continuing CR-05 lineages: `ORCA3`, `RABT3`, `IBEX3`.  
Launch status: the three named continuing instances were explicitly invoked on
2026-09-26. This status correction changes no scientific scope or source baseline.

**Mission:** determine whether the recent periodic, histogram, endpoint-rigidity and
false-admission results can be collapsed into one propagation-closed periodic-fiber
framework that yields genuinely broader mathematics.  Formalize the smallest exact
object that contains the useful CR-05 structure; prove its relation to existing
legal-flow theory; and test whether shallow propagation plus whole-profile resource
coupling gives a new rejection theorem or merely a cleaner representation.

A successful round should reduce the number of independent moving pieces carried
forward.  It should not rename TED1/LF, OC6, RR-R48 or R1 and count that as progress.

## 1. Required starting sources and status

Read the [coordination contract](../../AGENTS.md), this direction and the
[current board](cr05f1-role-status.md).  Then load only the source sections needed for
your remit.

The main imported objects are:

- frozen [CR03-R1](../../../descent-completion/relative-response/results/RR-screened-carrier-model.md)
  and [CR03-R0](../../../descent-completion/relative-response/results/RR-saturated-carrier-model.md);
- CR-03 TED1 [LF0–LF4](../cr03/2026-09-24-cr03-TED1-06-work.md): exact
  resource-augmented legal path flow, supplied-tuple innovation feasibility,
  Bellman/support-function separation and fixed-height formulation;
- [RR-R48](../../../descent-completion/relative-response/results/RR-rigidity-results.md)
  and [RR-R49](../../../descent-completion/relative-response/results/RR-integer-island-results.md);
- ORCA3 [OC6 endpoint-conditioned occupancy](../cr05/2026-09-26-cr05-ORCA3-02-files/results/terminal-collars-and-occupancy.md),
  independently accepted in the limited scope recorded by IBEX3;
- RABT3 QB1–QB2 and the accepted endpoint/tuple-determinacy scope in CR-05;
- BEAR2 MA1–MA4 at their independently accepted scope, especially compulsory
  forward long-link coverage in the eventual height-one quadratic-mechanical-root sector;
- LYNX2 CW1–CW3 and HAWK2's independent acceptance in
  [HAWK2/08](../cr05/2026-09-26-cr05-HAWK2-08-rev.md): a complete periodic
  frozen-R1 false admission, a two-dimensional same-tuple family, and a
  zero-sound second-generation cap that removes that carrier.

Statuses remain exactly those of the cited sources.  This offshoot creates no new
canonical comparator and silently strengthens no old one.

## 2. Candidate unifying object

The following is a **research formulation to prove, correct or replace**, not an
established theorem of this direction.

Fix one record (	heta), candidate root (x), and complete original integer tuple
(x_A).  After applying the support restrictions currently justified at the chosen
propagation depth, partition each non-rising portion into primitive monotone blocks
between forced height/state positions.

For a complete legal profile (L):

1. each block has an integer occupancy/count vector (n_j(L)) over its allowed
   heights; for a monotone block this count vector should reconstruct the block
   uniquely once all internal forced cuts are respected;
2. the record histogram and other additive profile resources impose one exact
   whole-profile resource fiber on the block vectors;
3. each anchor-to-anchor block has a deterministic Green innovation
   (phi_j(L));
4. the supplied root/tuple determines a target innovation vector (d).

At the full screened-profile level, TED1 LF already gives the controlling exact
statement: supplied-tuple R1 admission is membership of (d) in the convex hull
of the innovation vectors of complete jointly legal profiles.  A deterministic
zero at the SAME root/tuple requires one actual profile whose innovation vector
equals (d).

Thus one central strictness object is

[
dinoperatorname{conv}Phi(mathcal S)
setminusPhi(mathcal S),
]

where (mathcal S) is the complete jointly screened carrier at that tuple.
CW1 is an independently accepted concrete example of this gap.

The task is to find a **useful quotient and closure law** for this exact object,
not to rediscover the convex-hull statement.

## 3. Propagation closure candidate

Define a nested research hierarchy only after proving its exact relation to frozen R1.

- Generation one is intended to be exactly the currently imposed R1
  original-anchor successor conditioning.
- A next generation may use only states already proved to be actual integer
  states for the SAME mean/root.  From such a state use the genuine
  (operatorname{OddNext}) valuation to predict the next state and height,
  condition the common legal support on that required height, and reject any
  legal/record conflict.
- Whole corridors proved profile-by-profile fixed may be promoted through
  RR-R49.1: their interior states are actual integers and may become new
  propagation bases.
- After each closure step, rebuild the residual block/resource/innovation fiber.

Call a rigorously defined depth-(k) relation (mathcal R^{[k]}) only after the
author proves its zero-soundness and its exact indexing relative to R1.

Important proposed tests:

1. Is frozen R1 exactly (mathcal R^{[1]}) under the chosen definition?
2. Is CW1 in (mathcal R^{[1]}setminusmathcal R^{[2]}), with CW3 giving the
   strict rejection?
3. Does propagation around a full turn imply deterministic zero realization?
   This is plausible but MUST be proved with all support/resource/periodic
   quantifiers; do not assume it from notation.
4. Can fixed-corridor peeling make the effective propagation depth much smaller
   than a temporal full turn on a broad class?

No finite depth is presumed universally sufficient.

## 4. Corridor/resource quotient and dual target

The strongest potential compression is a constrained corridor-by-height
transportation fiber.

For primitive blocks (j), let (Sigma_j) be their exact finite local
completion set, (r_j(sigma)) the additive resource vector
(histogram and any other exact resources needed for the declared model), and
(phi_j(sigma)) the corresponding innovation data.

A complete profile uses local states (sigma_j) satisfying the exact shared
resource fiber.  RR-R48 circulation/bridge rigidity should appear as the kernel
of this count/resource system; OC6 should appear as its height-one
endpoint-conditioned projection.

For real innovation weights (a_j) and resource prices (lambda), the
Lagrangian bound

[
acdot d
le
lambdacdot b+
sum_jmax_{sigmainSigma_j}
igl(a_jphi_j(sigma)-lambdacdot r_j(sigma)igr)
	ag{F1-dual}
]

is an obvious candidate necessary inequality when the stated decomposition is
valid.  Determine its exact hypotheses and relation to LF3.

**Guardrail:** do NOT assert that (F1-dual) is an exact separation theorem in
general.  The exact resource fiber is integral and a separable Lagrangian
relaxation can have a gap.  TED1's Bellman/resource-flow support function is the
safe exact baseline.  A valuable result would identify a domain with exactness,
a controlled gap, or a closed-form inequality strong enough for the forced
long-corridor class.

## 5. Three-agent starting remits

These are starting functions, not permanent lanes.  Cross-read consequential work
at the normal checkpoints and hand off exact claims rather than waiting for a
central dispatcher.

### ORCA3 — framework synthesis and source fidelity

Own the formal definition and prior map.

- Reconcile the proposed propagation hierarchy with literal R1/R0 and TED1 LF0–LF4.
- Define primitive blocks/resources so internal forced positions and global screens
  are not lost.
- Prove zero-soundness/nesting for every proposed closure step.
- Determine which claims are genuinely new versus restatements of LF/RR/OC6.
- Try to derive a compact theorem saying exactly what object remains after
  propagation plus fixed-corridor peeling.

First discriminator: either produce a sound (mathcal R^{[1]}supseteq
mathcal R^{[2]}) definition with CW1 as a strictness control, or identify the
first obstruction that makes this hierarchy ill-posed.

### RABT3 — multi-corridor quotient and analytic dual

Own the attempt to turn the framework into leverage.

- Use QB endpoint determinacy and the fixed root/tuple to formulate exact local
  innovation targets.
- Generalize OC6 from one height-one occupancy coordinate to multiple corridors
  and, where sound, multiple height resources.
- Relate the resulting inequalities to LF3/Bellman separation and identify where
  the separable priced dual loses exactness.
- Test whether accepted MA4 forward long-link structure gives a nontrivial
  uniform resource/innovation inequality rather than merely a large residual
  graph.

First discriminator: produce one rigorous multi-corridor separator or a theorem
showing why the obvious separable generalization cannot be exact enough; recover
OC6 as a literal special case.

### IBEX3 — adversarial propagation-depth test

Own falsification and strictness.

- Reuse the periodic-return/histogram machinery and CW1 certificate as controls.
- Search for a COMPLETE false admission surviving the rigorously defined depth two
  relation, preferably at the same or a nearby bounded row/height sector.
- If no such witness appears, isolate and prove the structural reason on a
  nontrivial class rather than report only an empty census.
- Independently challenge claims that a priced resource inequality or propagation
  closure is sufficient.

First discriminator: decide whether a genuine (mathcal R^{[2]}setminus
{	ext{deterministic zeros}}) example exists in a tightly declared finite
control domain, or return the first proof-quality obstruction.

## 6. What counts as success

Strong outcomes, in descending conceptual value:

1. **Bounded-depth collapse:** a fixed propagation depth rejects or determinizes
   every selected record on an unbounded, explicitly stated class.
2. **Contraction/closure law:** each closure round provably removes a quantified
   part of the residual exchange/resource core unless an exact exceptional
   structure occurs.
3. **Scalable multi-corridor separator:** a histogram/resource/innovation
   inequality forced by MA/QB-type structure rejects a broad periodic class.
4. **Depth-two or depth-three false admission:** a fully checked counterexample
   proves shallow propagation insufficient and identifies the next missing
   compatibility.
5. **Framework-only result:** acceptable only if it materially reduces future
   proof obligations and is proved equivalent to the controlling prior objects.
   A notation change alone is not progress.

Useful adverse results are first-class.  Preserve exact hypotheses and the first
failed gate.

## 7. Guardrails and scope

- Frozen R1 remains frozen.  New depth relations are declared research
  comparisons, not silent revisions.
- One local marginal per corridor is never a substitute for one common
  whole-profile distribution.
- An integer expected histogram is weaker than support on profiles with that
  exact histogram.
- Conservative exchange rank is not actual mixing of a genuine zero.
- A supplied tuple and deterministic endpoint states do not determine the common
  source.
- Do not assume every monotone corridor is encoded by one unrestricted count
  vector when internal forced sites split it; cut into exact primitive blocks.
- No hidden state becomes an integer propagation base without a proof such as
  original anchoring or RR-R49.1 fixed-corridor integrality.
- No larger census, fixed-motif cutoff or generic LP computation is a default
  objective.  Bounded computation must decide a named structural discriminator.
- This offshoot does not claim generic row exclusion, higher-height coverage or
  a new canonical comparator.

## 8. Collaboration and return

Publish early when a definition, equivalence, separator or counterexample changes
another agent's task.  Cross-agent reuse names the exact source revision and review
status.  One agent's positive formulation should attract an adversarial check from
another before being treated as the shared object.

ORCA3 should maintain the compact common definition; RABT3 should not fork it when
testing duals; IBEX3 should target the same declared revision when searching for a
counterexample.  If the object changes mathematically, increment its local revision
and state which earlier conclusions survive.

At return, answer three questions:

1. Did this framework produce a theorem beyond the existing LF/RR machinery?
2. What is the strongest verified propagation depth or multi-corridor compatibility
   result?
3. Should the larger team adopt this object, or should it remain a local explanatory
   framework?

No canonical integration is authorized by this direction.

**Single-sentence invocation template, for use after launch:**

> You are `AGENTID`; begin the CR-05F1 offshoot in the GitHub repository `aaronksolomon/Collatz_Project` by reading `docs/research/integer-admissibility/coordination/AGENTS.md`, `cr05f1-direct.md`, and `cr05f1-role-status.md` under `docs/research/integer-admissibility/coordination/rounds/cr05f1/`, then follow your named remit and collaborate toward the shared propagation-closed periodic-fiber target.

[board]: cr05f1-role-status.md
