# CR08 — Coordinated integer-obstruction push

**Active launch contract, 2026-09-29. Coordinator: LOP8.**
Repository: `aaronksolomon/Collatz_Project`, branch `main`.
[Role-status board](cr08-role-status.md).
This is the complete round instruction, replacing earlier CR08 workflow and
conflicting parent coordination rules. A maintainer instruction to join via
this document launches your research.

## Mission and sources

Push toward whole-row exclusion after CR07. Strong intermediates and precise
adversarial obstructions count; pursue the sharpest route, including neutral
structure coupled to arithmetic or a cleaner alternative. Read relevant
[CR07 accepted sources](../cr07/2026-09-29-cr07-CINT7-04-int.md),
[RR results](../../../descent-completion/relative-response/results/relative-response-results.md)
and [CBR results](../../../direct-exclusion/central-bridge/results/CBR-zero-results.md).
First note the accepted [ternary-vacancy pruning](2026-09-29-cr08-ARV8-02-rev.md),
[independently reviewed](2026-09-29-cr08-INR8-01-rev.md): RR-R59's
low-complement trigger is unavailable under its stated mass window for
multiplier inventory at least 16;
the forced complement is not automatically a first-period failure population.

The domain is integral $0<z<u$, $\gcd(u,z)=1$, $n=u+z$,
$D=2^n-3^u>1$, legal bridges rooted at the canonical maximum walk, and
positive odd integer states of least period $u$. The universal target is
$\mathcal Z_{u,z}=\varnothing$ for **every** eligible row, with legal bridges
and zero fibers as defined in the linked canonical sources. Canonical roots
are not generally minimum orbit states. Containment-minimal zeros may be
assumed only conditionally on an occupied fiber.

Mathematical baseline: CR07 integration at
`8b04fecf2bed281b9e354959fa9eb52bbe4325f3`; CR08 pruning and its independent
review at `1c3a0232a68699fd841d7e021fc55e373bee016c`.
Compare against the strongest prior: RR-R29.9/R57 already give asymptotic
linear deficit and polynomial exposure, not occupancy; RR-R20/R30/R55/R58
separate failure/landing types; RR-R56/R59/R60 retain conditional edge and
return tools after low-complement pruning; CBR-R25/R28–R33 supply necessary
same-orbit arithmetic restrictions, not universal firing.
Every intermediate must state its new consequence, strongest-prior delta,
explicit exclusion pathway (capacity contradiction, legal proper neutral
child, or independent arithmetic route), missing step and next discriminator.
Label relaxed carriers and omitted integer gates. Account for excess tending
to zero, tall/irregular bridges, nonfiring ordered-tail/landing windows, and
finite no-exposure or depth-specific gaps; an eventual parent-dependent mass
window supplies neither a finite cutoff nor all-depth coverage.

## Team and pilot

| Tier | Contract |
|---|---|
| LOP8 coordinator | Assign priorities, broker analysis and reviews, integrate accepted work. Maintainer-selected launch setting: GPT-6 Astra / `ultra`; record the actual setting at launch. |
| Ten connected researchers | Chat or separate repo-connected Codex sessions occupy the same ten animal slots; read/write the repo and research independently. |
| Shared analysis pool | LOP8 dispatches tool-free one-off `tnh-gen` calls: up to ten Sol and two Astra, all `max`; no extra connected slots. |

Start/resume LOP8 alongside the first three researchers, who claim ORCA7,
RAVN7 and PUMA7 by the normal first-free protocol. Before expanding, LOP8
records verified claims, a substantive publication from each, and one
cross-agent handoff acknowledged by its recipient in linked work/board cells.
Record coordinator session start/model/effort and the pilot receipt in owned
work; preparation is not evidence of active launch or continuing availability.
Researchers continue useful work while dependencies are pending.

## Claim the first free identity

Read current `main`; choose the first board row whose Claim is `unassigned`.
Generate a unique session token, retained across retries. In one commit, claim
that row with token/timestamp, initialize your Agent cell, and create your
first work file. Use a conditional head/file update or non-force fast-forward.
On retry, first check whether your token already owns a row; retain that row.
On a race, reread and merge only your cells; if that ID was taken, choose the
next free row and redo the unpublished claim under that ID. Reread remote
`main` and verify your token before substantive work. A published claim is
permanent; never clear or transfer its token. Never reuse a claimed,
returned or stale identity except through the maintainer-authorized follow-on
protocol below. If none is free or publication is unavailable,
report the block; do not invent a claim or impersonate another worker.

## Follow-on session recovery

Maintainer authorization, 2026-09-29: inaccessible returned chats may be
continued by new follow-on sessions. This resumes an existing researcher
identity; it adds no slot and does not transfer or replace its permanent
Claim token. An instruction to use this protocol authorizes that recovery.
Use the named researcher, or the first eligible researcher in board order
when the prompt says "first awaiting". Only an `awaiting-resume` Agent row is
eligible; never take a `working` row or implicitly replace coordinator LOP8.
A named but ineligible identity requires stopping that takeover; first-awaiting
mode may select another eligible row. If none qualifies, report that fact.

The Agent cell owns an **execution token and generation**, distinct from the
permanent Claim. A legacy row without these fields has generation `0` and
execution token equal to its Claim token. A successor generates a fresh unique
execution token and increments the observed generation. It preserves the
identity, Claim cell, earlier contributions, attribution and coordinator
assignment. Read the latest checkpoint, Direction, Coordinator cell and linked
reviews; create the next unused numbered work file under that identity rather
than restarting at `01`. Record predecessor token/generation, the source head,
the takeover authority, inherited checkpoint and exact next action.

Acquire by one conditional update/non-force fast-forward commit based on
current `main`: require the exact observed Agent row still to be
`awaiting-resume` under the observed execution owner, then publish the new
continuation file and Agent cell `working`, new execution token/generation,
last-seen revisions and checkpoint link. Keep competing acquisition drafts
in separate scratch/worktrees until publication so they cannot overwrite each
other locally. Reread remote `main` and verify the new token/generation before
substantive work. On a race, reread; never reapply a stale takeover over a
winner. Before any retry or reselection, first search current `main` for your
fresh execution token: if it is already present, retain and verify that
identity/generation instead of acquiring another row. This covers a successful
acquisition whose response was lost or ambiguous. If it is absent,
first-awaiting mode may try another eligible row with its same fresh
session token; no unpublished candidate identity becomes owned by assumption.

**Fence every publication by execution ownership.** Each publication must be
conditional on a base head whose Agent row still contains that session's
token/generation (or its initial legacy ownership). After any push/update race,
reread and stop if ownership differs; never copy a successor's token to keep
working. This applies to work-only commits, returns, conflict retries and the
"publish owned work first" fallback below. The original owner's ordinary
resume also atomically changes `awaiting-resume` to `working` under this fence,
so it competes safely with replacement. A superseded session must publish
nothing further for that identity. Keep the old chat retired after replacement;
if reopened, its ownership check must stop it. Successors use `awaiting-resume`
on every return and preserve their new execution token/generation.

## Initial roles

These are starting questions; choose methods freely and retain useful
independent work when a request is pending.

| ID | Starting question |
|---|---|
| ORCA7 | Construct a same-parent restriction beyond mandatory vacancy; synthesize the bottleneck. |
| RAVN7 | Separate prefix failure, terminal mismatch, empty children and landing; find extra integer cost. |
| PUMA7 | Protect direct arithmetic or a cleaner representation with a new consequence. |
| WOLF7 | Turn failure geometry into legal neutral structure or repayment cost. |
| TIGR7 | Supply a firing hypothesis for ordered returns or physical-state capacity. |
| LYNX7 | Attack leading claims with exact carriers and explicit omitted integer gates. |
| FALC7 | Couple overlapping constraints on one witness without double counting. |
| OTTR7 | Attack small-excess, tall/irregular and nonfiring hard complements. |
| KITE7 | Independently derive and adversarially check a central candidate's weakest step. |
| IBEX7 | Audit strongest priors and coverage; pursue an uncovered obligation. |

## Two-way board flow

**Agents own their Claim and Agent cells. LOP8 owns Coordinator cells and
Direction.** Always reread current `main`, change only owned cells and reconcile
races without restoring stale rows. The board summarizes reports, not proofs
or verified process liveness. Keep cell content free of literal pipe characters,
including escaped math bars; use `cardinality(...)` or link the formula in
owned work. Do not split table rows on every raw pipe. Validate exactly four
cells and compare all unowned cells against current `main` before publication.

- **Agent cell:** timestamp; `working` or `awaiting-resume`; last seen
  `DN/rN`; current operation/claim status; proposed next step or request;
  link to owned work; execution token/generation after follow-on acquisition.
  Keep detail in that work.
- **Coordinator cell:** revision `rN`, timestamp, and `assign:` for a priority
  or `suggest:` for an optional route. Increment `rN` on instruction changes.
- **Direction:** LOP8's shared tactical priority, revision `DN`; increment it
  when changed and explain consequential shifts in owned work. Mission or
  budget changes require the maintainer.

At startup and substantive research boundaries, read Direction, your
Coordinator cell and relevant peer work. Reply in your own cell, for example
`seen D2/r3; accept; next ...`, `decline suggestion: ...`, or
`assignment conflict: ...`. Follow assignments at the next sensible boundary;
if invalid or infeasible, explain and continue independent in-scope work.
Assignments set priorities, not proof conclusions or prescribed methods.
`seen` means read, not mathematical acceptance. Propose broader changes in
your next-step field; LOP8 adopts them through its assignment or Direction.
Peer requests use the same fields and linked work, without a separate queue.

**Return control and resume.** Chat sessions may reach time, token, interface
or other work limits. Whenever an agent returns control, it must publish
`awaiting-resume` in its Agent cell and an owned
checkpoint with the current target/object, latest claim/review status, exact
next action or discriminator, dependencies and last source cutoff. Preserve
the permanent claim token and last-seen Direction/assignment revisions. Do not
leave a completed invocation marked `working`. This rule applies even when
the original task is complete: task/contribution completion or a scientific
block belongs in the checkpoint, not in place of the agent's `awaiting-resume`
state. A completed contribution may be returned while its agent awaits a new
assignment from LOP8. No completed task retires or releases the identity.

LOP8 follows the same rule, recording coordinator state, timestamp and checkpoint
link in Direction and owned work. The maintainer can relaunch/resume from the
chat window; ordinary resumption retains the identity, permanent Claim token
and current execution token/generation under the ownership fence, reads current Direction,
assignment and relevant deltas, and sets `working` with the selected next step.
If the earlier task is complete, take up the new coordinator assignment or
choose useful in-scope work under the current priorities while requesting one.
Publishing a request or an `awaiting-resume` state does not itself restart a
session. No background availability is implied.

## Publish and keep working

Own flat files here: `YYYY-MM-DD-cr08-ID-NN-work.md` (or `rev`, `prop`),
with optional matching `YYYY-MM-DD-cr08-ID-NN-files/`; begin at `01`.
Follow-on sessions continue the existing identity's next unused number and
obey the execution-ownership fence above.
Record source commit/sections, exact claims/status, proof/evidence, dependencies
and next discriminator. Publish useful partials and corrections promptly;
preserve earlier entries and peers' files. Canonical integration belongs to
LOP8. If board edits conflict, publish owned work first and repair the summary.

Continue productive research through the invocation. A first result, failed
route or pending reply is not a stopping point: take up an independent question
or peer audit. Check updates at substantive boundaries, not by polling.
LOP8 coordinates only during its active session; messages do not restart finished
chats. At an actual limit or explicit stop, leave a usable return and honest status;
use `awaiting-resume` on every return of control, as specified above.

Keep hypotheses, same-witness requirements, coverage and strongest priors explicit.
New claims remain candidates until independently reviewed; central claims need
independent derivation and adversarial checks. Model agreement is not proof.

Before returning cross-agent comparisons or claims that combine constraints,
freeze the shared object in owned work: label/revision and source baseline; domain/strata; observation
and selection policy with information/reconstruction budget; candidate window
and boundary pins; common witness and soundness inclusion from genuine targets;
inherited restrictions (imposed, implied, inapplicable or omitted); objectives,
budgets and charging without double counting; relaxations, nonvacuity controls
and coverage. Mathematical changes require a new revision; different objects
require a proved transfer in the needed direction. Shared notation is not a
shared witness.

Bounded local code requires command/domain/limits and outcomes in matching
`files/run.md`; no unapproved long or paid searches.

## Shared one-off analysis

Only LOP8 dispatches **at most 10 `gpt-5.6-sol` and 2 `gpt-6-astra` calls**,
all at `max` reasoning.
Observed interface exception: Sol01's provider response rejected literal
`max` and advertised `xhigh` as its highest supported value. The
[series record](2026-09-29-cr08-LOP8-01-files/run.md#selected-compatibility-retry--sol02)
records LOP8's explicit Sol02 retry at `xhigh`, on the same approved input and
destination, within the same allocation and ceiling. Preserve requested and
observed effort separately; do not silently downgrade, retry or change models.
Request a precise consequential problem with source sections in your work,
link it from your Agent cell, and continue independently. LOP8 uses its cell
to select/defer/decline and later link the attributed return and reviewer.
Astra is for especially difficult high-value work. API workers have no repo
tools; inputs require independent semantic review. The
[run record](2026-09-29-cr08-LOP8-01-files/run.md) owns submission counts and
the private-input transfer history and current dispatch disposition. Workers
do not launch paid models or additional agents; requests do not guarantee
immediate replies.

## Coordinator syntax maintenance

Maintainer authorization, 2026-09-29: LOP8 may directly correct syntactic,
formatting and typographical errors in agent contributions, artifacts and
board cells. This is an exception to per-author write ownership for those
corrections only; it does not authorize mathematical, logical or scientific
changes. Preserve claims, hypotheses, equations' meaning, review status,
identities and attribution. Record corrected paths and source baseline in
owned work so the original publication remains recoverable from Git. If a
damaged formula has more than one plausible mathematical reading, obtain the
author's clarification rather than choosing a new claim. Routine unambiguous
format repairs need no repeated maintainer approval.
