# LEAN01 shared foundations and two consumer pilot

Adopted pilot direction r2, 2026-10-10. Status: frozen for the ready-to-launch
local execution route; individual researchers require explicit invocation.
Source baseline: `02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf`.
Owner: LCR1; five-agent implementation team and assignments on the
[board](lean01-role-status.md). [Contract](AGENTS.md); [sources](lean01-prior-map.md).

## Objective and destinations

Build a reusable Lean foundation that proves one CR13 endpoint chain and an
FR03 incoming-word consumer using the same definitions. This is formalization
of existing scoped mathematics, not a new cycle exclusion assignment.

Coordination lives here under IA for the initial waves. The planned reusable
package lives at repository-root `lean/`, with accepted modules under
`lean/Collatz/`. Round-local candidate artifacts are delivery surfaces, not
permanent theorem homes. Root-level placement lets other research workspaces
use the same library. A later public export or relocation remains a separate
decision, preserving one maintained core.

Lean supplies accepted definitions, claims and dependencies. Mathematical
notation/prose remain substantive tools of discovery and explanation for both
agents and people. Review of intended meaning remains distinct from compilation.

## Bounded deliverables

| Checkpoint | Required result | Boundary |
|---|---|---|
| Interface intake | One finite exponent-word and numerator interface, raw cyclic recurrence, chosen-root/profile adapters and exact source crosswalk | Source-derived consequences must be proved, not inserted as stronger constructor assumptions |
| A — Endpoint chain | Chronological composition; IAQH-R1 both directions and exact-gcd qualification; IAQH-R2.2–R2.3; cyclic one-root integrality; proved CR13 endpoint corollary | Divisor-gcd versus exact-gcd, positivity and itinerary explicit; least period remains separate |
| B — Independent reuse | Generic finite incoming-word congruence and positive odd predecessor-path converse underlying WILLOW03/23 BF54.3–4 | Reuse the same numerator; no FR population constants, canonical-height or global-closure claim from a local path |
| Acceptance | Independent scope review, accepted build closure, axiom audit and replay, reviewed crosswalk and two-consumer cost report | Adopted/checked/reviewed/fresh are separate fields; candidate dependencies cannot disappear from a receipt |

Checkpoint A may be adopted before B is complete. Expansion beyond this pilot
waits for B and measured costs. Each declaration identifies exactly which source
substatement it covers; do not label all of IAQH-R2 formalized. R2.4 modular
inverses, R2.5 primitivity, R3 ladders, analytic bounds, basin verification and
rare-return theory are outside this batch unless an actual required dependency
is identified and the scope is explicitly revised.

## Shared interfaces and component ownership

The following names are proposed module boundaries, finalized in intake without
silently changing mathematical scope. All paths in the table are eventual
accepted destinations relative to `lean/`. Candidate files, module imports and
namespaces use `CollatzCandidates/<same suffix>` in the assigned worktree or
owned artifact tree. LCR1 owns promotion to `Collatz/<same suffix>`, import and
namespace changes, and checks/review of the actual promoted revision. Isolation
in a branch does not override the candidate-directory convention.

Build each actual candidate by module name, for example
`lake build +CollatzCandidates.Words`, through the bounded runner in the
readiness receipt. Building an otherwise empty candidate root is not evidence
that a new module was checked. Candidate dependencies retain their exact peer
revisions and candidate status until promotion.

| Owner | Eventual accepted destination | Interface supplied |
|---|---|---|
| LWORD1 | `Collatz/Words.lean` | Finite chronological words, prefix sums, one numerator, affine composition; binary-to-odd-word adapter if required |
| LCYCLE1 | `Collatz/Cycles.lean`, `Collatz/Rooting.lean` | Raw rational/integer recurrence, cyclic integrality and positivity, prescribed exact exponents, chosen-cut existence/rotation |
| LARCH1 | `Collatz/Profiles.lean`, `Collatz/Quotient.lean`, `Collatz/Endpoint.lean` | Ordinary/quotient profile conversion, reconstruction, mass identity, endpoint equivalence and CR13 corollary; team interface map |
| LREUSE1 | `Collatz/Incoming.lean` | Generic incoming-path equivalence against the shared word algebra; second-consumer compatibility report |
| LCHECK1 | Candidate acceptance checks and validation fixtures; no production core ownership | Statement-fidelity audits, trust/build-closure checks, adversarial small examples and acceptance proposal to Codex |

LCR1 owns package/toolchain pins, accepted and candidate roots, crosswalk schema,
CI and final repository integration. LCHECK1 may implement proposed acceptance
tools in owned candidates; LCR1 integrates them after independent code review.
The mathematical lead remains a contributor and cannot self-clear the endpoint
assembly. No five-way duplicated foundation effort is required.

Prove conversions rather than assuming equalities between independently built
witnesses. Preserve chronological order, the distinguished cut and ties, signed
determinants outside the positive domain, exact exponents and separate least
period. Generic word composition and incoming paths allow length zero; cyclic
root uniqueness requires positive length. Incoming positive-history reconstruction
requires exponents at least one and permits the oldest predecessor to be divisible
by three. Odd-word coverage must not be labeled full all-binary CC coverage.
Prefer natural-number balance equations where appropriate and prove
bounds before subtraction. Use distinct names for the empty-word numerator and
the quotient-mechanical baseline. Test signed/trivial cycles, repeated words,
divisor-versus-exact-gcd examples, zero mass and modulus one on licensed domains.

The raw nontrivial-positive-cycle adapter also uses existing CC-R7a to establish
the positive strip before importing IAQH. LCYCLE1 proves chosen-cut existence
and exposes its prefix inequality from raw cyclic word data; LARCH1 derives
ordinary and quotient profiles from it. Rooting must not depend on Profiles
for the very legality statement Profiles then imports. The CR13 corollary must
identify its endpoint root with the same actual rotated cycle state, rather
than supplying an unrelated existential root.

## Dependency order and ongoing work

LWORD1 supplies the initial word interface; LARCH1 and LCYCLE1 settle their
minimum shared signatures with LREUSE1's consumer requirements. LREUSE1 can
prepare the incoming proof and LCHECK1 can audit source statements and design
checks before implementation dependencies land. Draft signatures may be used
in isolated candidates but must not be axioms in accepted modules. Integrate
small reviewed foundational changes, then compose the endpoint proof and reuse
test. Avoid waiting for all five deliveries before any useful integration.

LCYCLE1 prepares the two CC-R1/CC-R5 proof-text repairs identified by GLR1;
LCHECK1 independently reviews the exact proposed text, and LCR1 integrates the
source changes through normal result provenance. The theorem domains are
preserved. Coverage claims pin the corrected source revision.

## Acceptance and measured costs

The accepted build must explicitly include every adopted crosswalk declaration,
exclude candidate imports, and build affected consumers. Audit transitive axioms
against `propext`, `Classical.choice`, `Quot.sound`; reject proof holes and other
unapproved axioms. Replay accepted proofs with the pinned checker, recording
scope/trusted dependencies. Review statement meaning independently of all checks.

The crosswalk records source/declaration revisions, proof evidence, semantic
review, adoption and freshness separately. Formal dependency views should be
derived where possible. A certificate requires both checker soundness and a
checked acceptance proof for the actual input, plus coverage for exhaustive
claims. No such numerical certificate programme is commissioned in this pilot.

Track source/configuration/pins and compact receipts; exclude `.lake/`, build
outputs and routine logs. Preserve required evidence. A new ordinary source/metadata file above 1 MiB triggers review, with explicit
certificate exceptions; it is a warning threshold, not a hard limit. Keep worktree outputs separate.
Measure setup, proof iteration, clean project rebuild, consumer rebuild, replay,
review/integration waiting and aggregate storage/resource use. No new cache
service or full Python suite is part of this assignment.

## Outcome branches

| Discriminator | Preserved payload | Successor |
|---|---|---|
| A and B pass | Scoped proofs, independent reviews and measured reuse/cost | LCR1 adoption and a named next-batch recommendation |
| A passes; B needs a different representation | Exact conflicting consumer requirement and adapter obligation | Revise the interface or prove adapter before expanding; retain valid A evidence |
| Source statement/proof mismatch | Smallest false implication or missing hypothesis and affected dependencies | Reviewed source repair or explicitly restricted theorem; unaffected work continues |
| Build/check/replay fails or axiom policy rejects | Reproducible failing target and dependency/axiom report | Repair that component before acceptance; retain checked unaffected modules |
| A dependency is unavailable or work exceeds allowance | Conditional interface, partial code and measured bottleneck | Propose the precise missing import or revised resource/implementation task |
| Proposed gain merely restates the proposition or re-encodes a premise | Exact proof gap or circular interface | Replace with a proved adapter from raw assumptions; no consumer gate credit |

## Launch boundary

The maintainer authorized the required corrections and ready-to-launch status
on 2026-10-10. Independent review and the local environment/resource disposition
are recorded in [LCR1/03 readiness](2026-10-10-lean01-LCR1-03-int.md), which pins
this adopted direction blob. Actual worker execution starts only on an explicit
assigned invocation referencing that receipt, the frozen revision, worktree and
identity. The published reservation is not an invocation. Other hosts or
execution topologies require a recorded environment delta before using this
readiness disposition. Agents retain all ongoing-work, review, return and
publication obligations in the local and shared contracts.
