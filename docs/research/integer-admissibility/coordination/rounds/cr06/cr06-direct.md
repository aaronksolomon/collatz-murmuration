# CR-06 — Finding the integer obstruction

Created: 2026-09-27 (America/Los_Angeles).
Status: preparation draft for review; NOT launched. Scientific framing and
resource decisions remain open. Prepared by Codex at the maintainer's request.
Operating contract: [coordination AGENTS](../../AGENTS.md).
Board: [review and role status](cr06-role-status.md).

## 1. Mission and preparation authority

Find a simpler, more revealing route to the remaining integer obstruction in
legal periodic Collatz bridges. Use adversarial theory to ask where a general
exclusion argument might live, which accumulated layers are essential, and
which can be collapsed or bypassed. A precise obstruction to a proposed method
is valuable; no favorable exclusion outcome is presumed.

The maintainer's concern is that the present stack has not yet collapsed enough
layers to justify spending compute on its survivors. This round should cast a
wider net than propagation plus corridor/resource separation. That framework
is available evidence, not the architecture that every contribution must adopt.

**Current authority is drafting and, when individually assigned, preparation
review.** Publication of this file does not invoke workers or authorize active
research execution. No new mathematical searches, enumerations, solver runs,
numerical experiments, paid model calls or external jobs are authorized here.
This explicit round restriction takes precedence over the standing bounded-code
permission for active rounds. Reviewers may inspect existing sources and evidence,
develop paper arguments and propose computations. A later launch must explicitly
state whether the compute hold remains; launch alone must not silently remove it.

Maintainer and GPT own the scientific choice; Codex owns repository integration.
Preparation reviewers publish owned reviews/proposals and their own board rows.
Editing this shared draft requires explicit planner authorization. No identities
or permanent mathematical lanes are assigned by this document.

## 2. Baseline and selective starting sources

Repository intake: `8af14818691fe7e21a1ff71e6ba81c95bb3bf5c2`.
Integrated review baseline: `6dac0bf4` (parent of this draft's publication).
REX1's final reviews use mathematical source cutoff
`7762f9bdabc1fb9cc6de4d6778f1ca3cb800472d`:

- [CR05 verification and pruning](../cr05/2026-09-26-cr05-REX1-02-rev.md).
- [CR05F1 verification and pruning](../cr05f1/2026-09-26-cr05f1-REX1-01-rev.md).

The reviewed canonical integration is committed at `6dac0bf4`: RR-R51–RR-R54,
PCF-R0, and matching index/ledger entries. It is published with this draft.
The [integration receipt](../../../descent-completion/relative-response/work/relative-response-work.md#entry-11--cr05-and-cr05f1-selective-integration-2026-09-26)
links the canonical files and records the restatement repairs and retained scope.
The reviews and original proofs below remain provenance and fallback sources.
Canonical placement does not strengthen their claims. Readers whose checkout
predates the integration should retrieve this baseline before citing its files.

Read only what your question needs; this is not a mandatory onboarding bundle:

| Interface | Authoritative starting source | Why it matters here |
|---|---|---|
| Literal admission and omissions | [Frozen R1](../../../descent-completion/relative-response/results/RR-screened-carrier-model.md), importing R0 | Distinguish an actual zero from what a relaxation permits. |
| Exact whole-source feasibility | [TED1 LF0–LF4](../cr03/2026-09-24-cr03-TED1-06-work.md) | Baseline against rediscovering exact path-flow or hull membership. |
| Rigidity and integer corridors | [RR-R48](../../../descent-completion/relative-response/results/RR-rigidity-results.md), [RR-R49](../../../descent-completion/relative-response/results/RR-integer-island-results.md) | What already follows from fixed ports, shared counts and integer endpoints. |
| Forced difficult arrangements | [BEAR2 MA1–MA4](../cr05/2026-09-26-cr05-BEAR2-04-work.md) and CR05 review | Nontrivial forcing, but only on its stated height/root-scale sector. |
| Complete periodic false admission | [LYNX2 CW1–CW3](../cr05/2026-09-26-cr05-LYNX2-02-files/results/periodic-r1-witness.md), [HAWK2 independent review](../cr05/2026-09-26-cr05-HAWK2-08-rev.md) | A genuine failure of frozen R1, not merely independent local marginals. |
| Propagation and exact resource coupling | [ORCA3 PCF-R0 and PF claims](../cr05f1/2026-09-26-cr05f1-ORCA3-01-work.md), [RABT3 corrected CQ claims](../cr05f1/2026-09-26-cr05f1-RABT3-01-work.md), final REX1 review above | Current synthesis and its limits; not a required representation. |
| Finite diagnostic control | [IBEX3 depth-two certificate](../cr05f1/2026-09-26-cr05f1-IBEX3-01-files/results/depth2-collapse.md) | Distinct propagation and fixed-histogram failures on one bounded sector. No replay requested. |

The [IA program pointer](../../../directions/integer-admissibility-directions.md)
retains the broader portfolio, including routes outside the current source model.
Existing review dispositions supersede earlier pending-review headers only for
the explicitly reviewed claims. Follow source proofs for mathematical use.

## 3. Open exploration, not a prescribed pipeline

Begin with your best account of where exclusion could live and the strongest
reason that account might fail. The following are invitations, not assigned
lanes, exhaustive alternatives or required deliverables:

- **Collapse the layers.** Which state, source, resource, graph or observation
  variables are eliminable? Can several compatibility conditions become one
  informative invariant or smaller exact object? Identify what a reduction
  preserves, loses and actually makes easier to prove.
- **Attack the framing.** Is the apparent obstruction intrinsic to integer
  periodicity, or introduced by convexification, supplied tuples, rooting or
  local decomposition? A direct zero-specific, cyclic, arithmetic, descent or
  other representation is welcome. It need not pass through PCF or network flow.
- **Construct the strongest adversary.** Seek a symbolic family or mechanism
  that defeats a plausible route under its actual hypotheses. Separate legal
  geometry, rational controls, full relaxation witnesses and actual integer
  zeros. A failure at one level does not automatically transfer to another.
- **Look for a global incompatibility.** Could local integer obligations force
  an impossible global balance, return, divisibility or resource demand? Or can
  an adversary keep satisfying them until nearly the whole trajectory is fixed?
  Neither outcome is assumed. Propose a concrete distinguishing statement.
- **Challenge the reconstruction barrier.** Late reconstruction and large
  computational certificates are anticipated adverse outcomes, not proved
  necessities. Can a global argument avoid detailed reconstruction? If claiming
  a limitation, specify the permitted observations, inference rules and budget.

The preceding chat's corridor/resource-conflict intuition and obstruction atlas
are hypotheses for criticism, not selected round direction. Do not merely
implement them or translate them into another notation. Protect genuinely
different approaches from premature convergence on the existing framework.

## 4. Initial claim-to-prior map

These are targets for comparison, not new claims or theorem identifiers.

| Claim / target | Strongest prior and source | Relationship | Genuine delta required | Disposition / owner |
|---|---|---|---|---|
| Simpler exact integer-compatibility object | TED1 LF and ORCA3 PCF/PF above | Unresolved; equivalence risk | Eliminate a real obligation or expose a new provable restriction, not just rename variables. | Open; reviewer selects. |
| General structural rejection | MA forcing, RR-R48/R49, frozen R1 | Unresolved strengthening or orthogonal route | Explicit unbounded domain and a new rejection/forcing implication; retain the zero-coverage debt. | Open; reviewer selects. |
| Survivor defeating stronger compatibility | CW1–CW3 and PCF hierarchy | Unresolved strengthening | Complete witness under the exact challenged conditions, or a clearly scoped symbolic counterfamily. | Open; reviewer selects. |
| Compression or reconstruction limit | PF rank/depth results and exact LF baseline | Unresolved | A useful compression theorem or a lower bound for a specified method class; cost of one implementation is insufficient. | Open; reviewer selects. |
| Compute that changes the theoretical question | IBEX bounded control above | Unresolved; calibration-only risk | A discriminator with useful favorable, adverse and inconclusive payloads. | Proposal only; compute held. |

Broader routes should identify their strongest relevant prior after a targeted
search, not treat this table as an exhaustive literature or repository survey.
No external novelty claim follows from these comparisons.

## 5. Theory/compute proposals and meaningful outcomes

Prefer a paper discriminator when it can answer the same question. A compute
proposal is welcome if it explains what theory cannot yet distinguish; proposing
no computation is an acceptable recommendation. Existing evidence may suffice.

For any proposed experiment state the mathematical alternatives, exact domain
and common witness, observed quantity, expected difficult outcome, evidence to
preserve, and why the result would change the next theoretical step. Give a
bounded cost/stop proposal and distinguish existing executable capability from
new implementation. No experiment or infrastructure build is commissioned by
this draft. Visualization proposals should identify the relationship they would
reveal, not use finite counts as a percentage of unrestricted coverage.

| Discriminator outcome | Preserve | Useful successor or conclusion |
|---|---|---|
| A simpler formulation exposes a new restriction | Equivalence/inclusion proof, exact hypotheses and removed obligations | Attack its hardest survivor; establish coverage separately. |
| Reformulation adds no distinguishing information | Exact absorption into the strongest prior | Retire that novelty claim; isolate an omitted premise or compare a genuinely different route. |
| An adversary survives the proposed conditions | Symbolic family or complete witness, surviving freedom and first missing condition | Test a different distinguishing premise, or conclude a scoped method limit. |
| Rejection occurs only after almost full reconstruction | Explicit family, reconstruction mechanism and certificate dependence | Seek a compressed global explanation; claim a lower bound only for a defined class with proof. |
| A finite control succeeds | Reusable mechanism and precise obstacle to generalization | Pursue that obstacle analytically; no automatic range enlargement. |
| A test is vacuous, underpowered or exceeds its proposed budget | Why it failed to discriminate and which cases remain unresolved | Reformulate the observable or derive a narrower theory question; no exclusion inference. |

## 6. What preparation reviews should return

Give a concise independent assessment, then develop the most consequential point:

1. Where might a general exclusion argument live, and why is that guess plausible?
2. What is the strongest adversarial objection, including the near-worst case?
3. Which layers should be collapsed, retained or bypassed before further compute?
4. What first lemma, construction or comparison would distinguish the alternatives?
5. Is any computation justified now? If so, propose the smallest decisive one;
   otherwise say what theory should precede it.

Reviewers may reject the framing, recommend a substantially different opening,
or argue that this window should pause. Do not repeat unchanged verifications or
produce an exhaustive catalogue merely to fill the round. Flag concrete defects
in reused premises and review only the affected dependencies.

The preparation synthesis should retain distinct promising alternatives and
their hardest objections, and recommend at most three next investments. It is
a basis for maintainer/GPT discussion, not automatic selection or dispatch.
Before an eventual launch, agree the mission and resource limits, resolve any
baseline access or source-version discrepancies, and freeze this direction
under the coordination contract. No strategy epoch changes are made here.
