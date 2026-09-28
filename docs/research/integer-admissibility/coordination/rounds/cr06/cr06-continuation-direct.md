# CR-06 continuation — Zero coverage and the cost of arithmetic repair

Created: 2026-09-27 20:41 -07:00 (America/Los_Angeles).
Status: DRAFT for the maintainer-agreed continuation; publication does not resume agents.
Authority: maintainer requested this new direction after agreeing the coverage-first setup.
Same CR06 round, same twelve agent lineages, same theory-only compute hold.
Contract: [coordination AGENTS](../../AGENTS.md).
Board: [cr06-role-status](cr06-role-status.md).
Predecessor: [frozen first-push direction](cr06-direct.md), preserved unchanged.
Upon explicit adoption for re-entry, this file replaces the predecessor's tactical
mission and starting remits for this push; it creates no second board or new round.

## 1. Shared target

> Assuming a positive integer cycle, what unavoidable cost does its bridge pay
> to evade the current full-$D$ rejection mechanisms, and why can that cost
> not be sustained cyclically?

**Zero coverage is the central investment.** Transform/annihilator work and
shield/reset work serve that question. Protect the highly irregular,
annihilator-resistant case from being deferred while simple families improve.

Start from one hypothetical deterministic zero on the canonical domain:
```math
n=u+z,\quad 0<z<u,\quad \gcd(u,z)=1,\quad D=2^n-3^u>1,
\qquad L\in\mathcal Z_{u,z}.
```
Use the standing legal-bridge definitions and inherited cycle-facing gates.
No height, rank, short-period, sparse-defect, or midpoint assumption is supplied
by this direction. Any restriction to such a class owns a coverage obligation.
Noncoprime/signed extensions remain separately typed.

Seek an unavoidable alternative, a quantitative global incompatibility, or a
counterfamily/method limit exposing the exact missing premise. A contradiction
proof is a working architecture, not a requirement to announce exclusion.
Direct routes outside repayment remain available when they attack the same
unresolved zero-specific compatibility more effectively.

## 2. Intuition to test, not an additional premise

For a hypothetical accelerated odd cycle,
```math
2^{e_i}x_{i+1}=3x_i+1,\qquad \sum_i e_i=n,\qquad x_u=x_0,
```
hence
```math
n\log2-u\log3
=\sum_{i=0}^{u-1}\log\!\left(1+\frac1{3x_i}\right).
```
This familiar exact balance explains the near-critical selection for large
states; it is not a new independent obstruction. Here $e_i$ denotes the
accelerated exponent. The same
integer states must generate the prescribed valuations, legal bridge and return.

**Working hypothesis: incompatible repairs.** A long quiet repayment region
demands divisibility beyond the allowed amplitude. A shield can evade that
test but forces follower/reset restrictions. Dense boundaries can evade gaps
but may collapse under a short transform. A resistant candidate must sustain
the necessary complexity or shielding while satisfying the same legal,
integer and cyclic constraints. We do not know that this necessarily exhausts
a resource; discovering that implication, or falsifying it, is the task.

The maintainer's sampled observation that trajectories miss return by tens or
hundreds of bits motivates this hypothesis, but supplies no uniform bound.
Before using a severity diagnostic, identify its exact quantity, scale and
normalization: endpoint displacement, valuation deficit, divisibility
precision, or excess over an admissible amplitude. Separate transfer
amplification and typical failure from conditioned worst-case survival.
No new sampling is authorized. Do not replace coverage with a rarity,
independence, entropy, or random-residue heuristic.

## 3. Source cutoff and strongest-prior map

Baseline: main at 6bcde723d5293e9f62a33960dfff27922eab6240, including
IBEX4/01. Read only sources needed for the chosen discriminator, then rebase
on relevant new contributions. Linked work owns its exact hypotheses and
review status; this direction promotes no new result.

| Input / source | What it supplies | Remaining obligation |
|---|---|---|
| [RBN-R7–R11](../../../direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md); [COBR4/01 C1–C3](2026-09-27-cr06-COBR4-01-work.md) | Integral repayment, amplitude windows, one unit-terminated gap rejection | Force a violation on a zero-necessary class; a passing complete decoder can reconstruct. |
| [WOLF4/02 T12–T15](2026-09-27-cr06-WOLF4-02-work.md) | Shield/follower law; internal nearest resets; oriented descent | Control multi-gap breaks and the exceptional wrap; retain coefficient grammar. |
| [ORCA4/03 O18–O23](2026-09-27-cr06-ORCA4-03-work.md) | Midpoint endpoint transfer; survivor grammar; FOX4 family exclusion | Midpoint results do not automatically cover deterministic zeros. |
| [HAWK4/02 H18–H25](2026-09-27-cr06-HAWK4-02-work.md) | Short annihilators, family exclusions, conditional residual-density bounds | Audit late extensions; nonzero residual, coefficient size and ternary-unit hypotheses; general zero coverage. |
| [IBEX4/01 I1–I5](2026-09-27-cr06-IBEX4-01-work.md) | Short-shift defects and piecewise-periodic composition | Find an unavoidable useful shift or control shielding/resistant complexity. |
| [ORCA4/04](2026-09-27-cr06-ORCA4-04-rev.md); [WOLF4/01 R1–R2](2026-09-27-cr06-WOLF4-01-work.md) | Independent audits at their stated scopes | Do not extend a review to later or transformed statements. |
| [ORCA4/01 O5–O12](2026-09-27-cr06-ORCA4-01-work.md); [FOX4/02](2026-09-27-cr06-FOX4-02-rev.md) | Affine/fractional and exact-tuple reconstruction boundaries | New pointwise information or genuinely cheaper rejection is required. |
| [LYNX4/02 L4.22](2026-09-27-cr06-LYNX4-02-work.md); [TIGR4/03](2026-09-27-cr06-TIGR4-03-work.md) | Legal near-critical/order-misalignment adversaries | Temporal depth does not force a repayment gap; omitted arithmetic gates matter. |

[IA17](../../../directions/ia-directions-17.md) and
[IA structural heuristics](../../../reference/ia-structural-heuristics.md)
remain the portfolio and failure baseline. Review central new inputs early,
without blocking independent work. HAWK4's late annihilator extensions,
IBEX4's composition claims and WOLF4's later orientation/descent extension
retain their applicable independent-review debts.

## 4. Three coupled questions

### A. Coverage and the resistant case — leading question

From a hypothetical zero, prove or refute a useful exhaustive alternative:

1. some affordable transform exposes a rejectable residual;
2. avoiding rejection requires shields whose accumulated cost is bounded;
3. persistent resistance to every permitted transform forces a different
   zero-specific restriction or contradiction.

This is a proposed research decomposition, not an established trichotomy.
Quantify the transform/certificate family, costs and alternatives. Include
zero residuals, coefficient growth, non-unit residuals, tall bridges and
irregular backgrounds among possible escapes until disposed of.

A possible target is
```math
\forall L\in\mathcal Z_{u,z}\quad
\exists C\in\mathscr C_{u,z}:
\quad \operatorname{Reject}(C,L)
\quad\text{with a stated certificate/information bound}.
```
Give zero-soundness, certificate verification and coverage arguments.
Different zeros may require different certificates; no universal short period
or common plateau is presumed. Distinguish analytic existence from an
implementable selection policy; retain selection debt when relevant.

Find a quantity whose arithmetic survival forces a lower bound and whose
legal/cyclic realization forces an incompatible upper bound **on the same
bridge**. High complexity alone is not a cost. Do not import a complexity
upper bound, independence assumption or generic minimality simplification.

### B. Transforms and preserved arithmetic structure

For a zero-sound polynomial $Q$, investigate
```math
R=[A Q]_{X^u=2},\qquad
Q(\gamma)\equiv0\pmod D\ \Longrightarrow\
R(\gamma)\equiv0\pmod D.
```
Seek useful residuals beyond alternating/height-one midpoint families:
other short recurrences, piecewise motifs, partial shielding, adaptive
transforms or another arithmetic representation. Track support, coefficient
height, valuations, operator cost and $R\ne0$ explicitly.

IBEX4 gives the operational statistic
```math
d_p(Q)=\#\{j\in\{p,\ldots,u-1\}:q_j\ne q_{j-p}\},
\qquad
\#\operatorname{supp}[(X^p-1)Q]_{X^u=2}\le p+d_p(Q).
```
Under the declared nonzero/unit-residual and polynomial-coefficient
hypotheses, current theory forces complexity of order $u/(\log u)^2$.
Establish new reach beyond that prior, or a precise failure of those
hypotheses. Polynomial coefficient height is a substantive restriction:
coefficients exponential in bridge height need separate bounds.

**First composition gate:** WOLF4's general recurrence/follower law and its
special difference-of-powers reset classification have different scopes.
A transformed coefficient can be a sum of several endpoint terms. Prove the
preserved coefficient grammar or derive a replacement reset theorem before
applying the special two-motif classification. Identify polynomial exponent
order, temporal order and repayment order explicitly at each transfer.

### C. Shielding, breaks and global repair cost

Extend internal nearest-reset analysis to multi-gap break regions and the
cyclic wrap. Seek an exact reset relation, a monotone quantity, or a summed
height/coarea/valuation/resource inequality with no double charging.

A long gap can force divisibility; removing a common factor of three does not
settle mixed valuations or eliminate the shield. Determine how shielding can
be renewed and whether legal geometry bounds its total renewal. Prove the
common-witness transfer before combining any cost with B.

Adversarial objective: construct the strongest legal repair family satisfying
the arithmetic gates relevant to the claimed limit. A counterexample to a
geometry-only implication need not be a zero. A claimed full-$D$ or PCF
survivor must satisfy those gates; state every omission. Do not demand an
actual integer cycle as the price of a useful method-limit result.

## 5. Same-agent re-entry remits

These are starting responsibilities, not exclusive lanes or a serial pipeline.
Retain identities and contribution numbering; update only one's own board row
when actually resumed. Rebase before selecting a distinct discriminator.
At least one substantive branch must continue attacking resistant-class
coverage even if family exclusions progress quickly.

| Agent | Starting role | First discriminator |
|---|---|---|
| ORCA4 | A: coverage / synthesis | Formulate and attack one zero-sound exhaustive alternative; distinguish deterministic coverage from midpoint calibration. |
| OTTR4 | A: phase / coarea / global budget | Find a cost bounded by legal coarea or justified zero-specific minimality and forced by arithmetic survival; reject absorbed identities. |
| TIGR4 | A: legality / order coupling | Seek zero-specific restrictions on the irregular two-order background; test coverage implications against known anti-alignment families. |
| RAVN4 | A: integer genealogy | Identify a partial state/valuation restriction constraining resistant backgrounds before reconstruction; quantify its gain beyond unary port selection. |
| HAWK4 | B: annihilator extension | Generalize H18–H25 beyond all-unit simple backgrounds; expose the first irreducible non-unit or large-height case. |
| IBEX4 | B: global defect composition | Turn short-shift defects into a zero-necessary alternative or summed budget; establish coefficient-grammar transfer before importing special reset motifs. |
| LYNX4 | B: elegance / transform selection | Seek a principled low-cost transform/certificate family with quantified scope; test whether apparent compression merely encodes the bridge. |
| BEAR4 | B: adversary / independent audit | Audit late annihilator claims and attack coverage through shielded residuals or high transform complexity; preserve declared arithmetic gates. |
| WOLF4 | C: reset structure | Derive exact multi-impulse reset relations and limits of oriented descent, including wrap exceptions. |
| COBR4 | C: direct arithmetic | Strengthen repayment rejection for mixed valuations or alternate representatives; seek a uniform early failure rather than a complete decoder. |
| FOX4 | C: adversarial repair | Construct a cyclic legal repair grammar evading proposed summed costs; distinguish ambient survivors from full-$D$ lifts. |
| RABT4 | C: closure / adversarial transfer | Stress-test global charging and same-witness composition; pursue the single full-$D$ seam when its outcome changes coverage or a named method limit. |

Peer review is claim-based and independent of material coauthorship. Suggested
early cross-checks: BEAR4 audits HAWK4/IBEX4 inputs; FOX4 or RABT4 attacks
WOLF4's new reset statements; ORCA4/OTTR4 audit zero-coverage implications.
These requests do not invoke peers or make review the only assigned work.
Agents may pivot and collaborate under the existing contract.

## 6. Stop rules and return

Do not resume as leading investments:

- support-circuit elimination or affine restatements of the existing target;
- temporal-collar depth as a surrogate for repayment-order sparsity;
- exact fixed-root/complete-tuple decoding labelled as compression;
- repeated simple-family exclusions without a new coverage implication;
- an assumed complexity cost, or midpoint-to-zero transfer without proof.

An orthogonal theorem advancing zero coverage outranks the proposed
annihilator/reset architecture. Refuting the repair-cost hypothesis on a
precise domain is a successful outcome.

Each return states, compactly:

1. strongest exact claim/counterfamily; domain, quantifiers and review status;
2. strongest prior, genuine delta and source revision;
3. zero-sound transfer and coverage gained, or the exact remaining debt;
4. hardest survivor, first falsifier and whether information is reconstructed;
5. one explanatory paragraph: **what is being repaired, what does the repair
   force elsewhere, and where can a cycle still escape?**
6. next decisive paper discriminator; indispensable compute proposal only.

Synthesis should distinguish verified, conditional and pending claims,
account for all active branches, and recommend at most three investments.
Report progress by obligations removed, not theorem counts or larger ranges.

## 7. Resources and activation

Theory-only hold unchanged: paper arguments, source inspection, symbolic
constructions, review and precise proposals are permitted. No new enumeration,
solver, numerical experiment, paid model call or external job is authorized.
Routine file inspection/publication is not research computation.

This is the requested direction draft. Adoption and individual re-entry
instructions remain distinct from publication. No agent is invoked, board row
reset, canonical result promoted, or IA strategy epoch changed by this file.
