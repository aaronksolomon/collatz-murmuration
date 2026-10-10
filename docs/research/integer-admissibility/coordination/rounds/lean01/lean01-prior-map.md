# LEAN01 selected source and dependency map

Preparation r1, 2026-10-09. Baseline:
`02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf`.
This is a locator/status map, not a compact mathematical export or second
theorem authority. Read exact source sections for definitions and proofs.
[Direction](lean01-direct.md); [roles](lean01-role-status.md).

## Selected imports and required delta

| Target | Source sections | Relationship and required formal delta | Owner |
|---|---|---|---|
| Chronological word composition | [CC-R1–R2](../../../../cycle-bounds/cycle-bounds-results.md), [BF54.3](../fr03/2026-10-09-fr03-WILLOW03-23-work.md) | Existing formulas; prove shared finite exponent-word algebra and any binary-word conversion used | LWORD1 |
| Cyclic integer realization | Same CC source, R3–R6 and R7a; [IAQH imported foundations](../../../results/IA-quotient-closure-results.md) | Existing criterion; formally derive full positive odd profile and prescribed exponents, keeping least period separate | LCYCLE1 |
| Root and legal profile | IAQH common context and R1; [CR13 T1–T2](../cr13/cr13-direct.md) | Existing chosen-cut representation; prove raw-target-to-interface transfer and do not assume unique cut | LCYCLE1 with LARCH1 interface |
| Quotient reconstruction and endpoint | IAQH R1 and R2.2–R2.3 | Existing theorem substatements; formal reconstruction, exact-gcd qualification, mass and divisibility/equality equivalence | LARCH1 |
| CR13 consumer | CR13 T1–T4 and IAQH above | Corollary/adapter to the accepted generic cycle interface; no new exclusion or unproved realization field | LARCH1 |
| Incoming consumer | WILLOW03/23 BF54.3–4 and exact local converse; [MAPLE03/14 section 2](../fr03/2026-10-09-fr03-MAPLE03-14-rev.md) | Reusable generic finite-length argument underlying the 54-edge source result; prove it on the same numerator | LREUSE1 |
| Fidelity and trust | [Integration strategy](../../../../planning/lean-integration-strategy.md), [GLR1/01](../../../../planning/2026-10-09-lean-GLR1-01-rev.md) | Prior strategy review; actual Lean statements and checks need their own exact-revision review | LCHECK1; LCR1 integrates |

No new canonical mathematical IDs are assigned by this round. Formalization
and reusable infrastructure are the intended gain; source-equivalent declarations
do not claim new mathematics. Mathematical refinements require explicit scope
and review, not silent strengthening of an implementation target.

## Exact source pins

All blobs below are at the baseline above. Refresh only when a selected source
changes, recording the delta and affected coverage; later unrelated coordination
work does not silently change this pilot.

| Source linked above | Git blob |
|---|---|
| Cycle bounds | `eb79bac106bfe8941d964d0c83a40de95b1a5655` |
| IAQH | `85598188154b393be9d1f909d176c4260e6ef9f8` |
| CR13 direction | `b5e7c139679f19ae4ed018d53c47738965f58fe2` |
| WILLOW03/23 | `38e51cf784a208096aace1ee52ae8f10bd1d439c` |
| MAPLE03/14 | `78456df92ad6673e5c9019e508b852f8cdaef6ac` |
| Integration strategy | `868d1a309d868228d30a45375fea166f1b1f0fd5` |
| GLR1/01 | `b1777888a5baa904cd00a72d09aa29a916b7afdc` |

## Intake holds and excluded imports

CC-R1's append-zero induction prose and CC-R5's pairwise-coprimality prose
require the repairs in GLR1 section 4. LCYCLE1 proposes exact text, LCHECK1
reviews it independently, and LCR1 integrates and pins the correction. Preserve
the correct theorem conclusions and their existing generality. Existing reviews
of unchanged statements can be reused; changed exported/Lean statements still
require their own semantic review.

IAQH's file-level imports include analytic and profile bounds not needed for
R1/R2.2–R2.3. Do not import its entire dependency list into the pilot. R2.4,
R2.5, R3–R7, rare-return asymptotics and external basin verification remain
outside scope. Any newly discovered essential import gets an explicit dependency
and disposition rather than an axiom hidden in the implementation.

The incoming consumer covers only the generic local predecessor equivalence.
Do not inherit FR03 populations, head/root attachments, source-injection counts
or unresolved global occupancy claims. Its oldest predecessor need not have
another predecessor. Empty-word conventions, positive-length cyclic profiles,
and repeated-period cases need separate explicit treatment at intake.

## Reviewed source freshness and intake guards

[GLR1 prelaunch review](2026-10-09-lean01-GLR1-01-rev.md) verifies the selected
IAQH common context/R1/R2 sections remained byte-identical when its source file
advanced to `d1e5fbaded3d67573075620a1aa6aff64649ce6a`; the original pins above
remain the mathematical intake baseline. Later added results are not pilot
imports. Its small dependency correction adds existing CC-R7a for the raw-target
positive-strip adapter; this is not a new mathematical result.

Use separate generic empty-word and positive-length cyclic domains, positive
exponents for the incoming-history converse, and an oldest predecessor with no
extra three-coprimality requirement. Rooting supplies the chosen-cut prefix
inequality independently of Profiles. These are signature guards supported by
the selected sources; exact future Lean statements still need their own review.
CIRRUS's CR14/FR04 review deductions are not pilot imports.

## Dependency handoff

The lead maintains one owned evolving interface map, pointing to the eventual
package crosswalk. Source pins here are the starting intake receipt. Formal
dependency views come from the Lean package where practical; this map is not
a manually maintained duplicate. Pending source/definition changes identify
exact dependent components on the board and in owned work.
