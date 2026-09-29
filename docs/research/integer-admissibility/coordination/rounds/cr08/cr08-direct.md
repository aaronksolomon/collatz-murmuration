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
low-complement trigger is unavailable for multiplier inventory at least 16;
the forced complement is not automatically a first-period failure population.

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
returned or stale identity. If none is free or publication is unavailable,
report the block; do not invent a claim or impersonate another worker.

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
or verified process liveness.

- **Agent cell:** timestamp; `working`, `returned` or `blocked`; last seen
  `DN/rN`; current operation/claim status; proposed next step or request;
  link to owned work. Keep detail in that work.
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

## Publish and keep working

Own flat files here: `YYYY-MM-DD-cr08-ID-NN-work.md` (or `rev`, `prop`),
with optional matching `YYYY-MM-DD-cr08-ID-NN-files/`; begin at `01`.
Record source commit/sections, exact claims/status, proof/evidence, dependencies
and next discriminator. Publish useful partials and corrections promptly;
preserve earlier entries and peers' files. Canonical integration belongs to
LOP8. If board edits conflict, publish owned work first and repair the summary.

Continue productive research through the invocation. A first result, failed
route or pending reply is not a stopping point: take up an independent question
or peer audit. Check updates at substantive boundaries, not by polling.
LOP8 coordinates only during its active session; messages do not restart finished
chats. At an actual limit or explicit stop, leave a usable return and honest status.

Keep hypotheses, same-witness requirements, coverage and strongest priors explicit.
New claims remain candidates until independently reviewed; central claims need
independent derivation and adversarial checks. Model agreement is not proof.
Bounded local code requires command/domain/limits and outcomes in matching
`files/run.md`; no unapproved long or paid searches.

## Shared one-off analysis

Only LOP8 dispatches **at most 10 `gpt-5.6-sol` and 2 `gpt-6-astra` calls**,
all at `max` reasoning.
Request a precise consequential problem with source sections in your work,
link it from your Agent cell, and continue independently. LOP8 uses its cell
to select/defer/decline and later link the attributed return and reviewer.
Astra is for especially difficult high-value work. API workers have no repo
tools; inputs require independent semantic review. The
[run record](2026-09-29-cr08-LOP8-01-files/run.md) owns submission counts and
the unresolved private-input transfer gate. Workers do not launch paid models
or additional agents; requests do not guarantee immediate replies.
