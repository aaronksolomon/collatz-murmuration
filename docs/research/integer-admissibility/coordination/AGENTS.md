# Coordination agents

Shared operating contract for `docs/research/integer-admissibility/coordination/`.
On fresh assigned invocation, first make the ID-only claim below using only
the minimal rules/board reads needed to do it safely. After verification, complete
local AGENTS, direct, prior map, board and required heuristics intake before
research. On resume read relevant changes. User instructions take precedence; explicit
local exceptions override corresponding defaults. Root AGENTS governs Codex
engineering/integration, not researcher startup. Proposals, README and history
are optional references, not extra operational authority.

## Before a claim, handoff or other write

Apply the [public-content rules](../../../../AGENTS.md#public-content) even in a private checkout. Confirm the current Murmuration repository and use fresh history. Every assignment and review must carry these limits forward. Verify the actual author, commit message and any automatic trailers before pushing. Never include session links, local paths, private records or outside material. Withhold uncertain items for private review.

The [public record page](../../../workflow/public-record.md) lists what to leave out, what to write instead and the check to run before each write. A run record gives its commands with repository-relative paths and bare program names. You may read the archived `Collatz_Project` for context and you work here. A useful document that exists only in the archive is flagged in your own return under `## Archive documents to consider`; bring nothing across.

## Authority, identity and owned work

Work autonomously within the assigned mission with open methods and fluid roles.
Discuss mission changes; do not silently redefine the direction. Only the
maintainer or an authorized mechanism invokes/resumes instances. Drafts, peer
requests and publication neither start workers nor expand resources.

Own contributions/artifacts and own board cells only. Peer files, frozen direct
and canonical results/code/indexes require explicit authorization. Authorized
preparers may edit draft setup. Preserve unrelated dirty work, evidence and history.

An ID denotes one continuing chat/execution lineage; keep it across roles/rounds.
Fresh chats/forks use unused 3–8-character uppercase alphanumeric IDs beginning
with a letter and the assigned reservation where present. Verify availability;
never recycle an ID or inherit identity/token from another author's files,
except under [seat takeover](#seat-takeover-and-collision-stop).

Use flat `rounds/TOPIC/YYYY-MM-DD-TOPIC-ID-NN-TYPE.md` and optional matching
`YYYY-MM-DD-TOPIC-ID-NN-files/`. NN starts at 01, increases across dates/types
within topic/ID and never wraps. Types: work/rev/prop/int/flow. Use America/Los_Angeles
dates; headers record remit, source, status, next discriminator and return.
No agent folders, empty artifact directories, separate queue or redundant manifest.

**Maintainer instruction, 2026-12-27.** A `flow` is a dated launch order. The [setup agent](flow-format.md) publishes
it and hands the path and commit to the maintainer. A separate
[execution agent](launch-execution.md) normally stages the approved drafts,
then verifies and organizes the chats. Only the maintainer sends. A published
flow grants no launch authority. Setup and execution agents make no research
claim for the seats they prepare or launch.

## Atomic claim and publication

**Maintainer instruction, 2026-10-18:** Do not invoke the GitHub connector tools
`github_create_tree` / `create_tree` or `github_create_branch` / `create_branch`
(including namespaced variants), request approval to use them, or retry them:
their user-prompt flows hang. Make authorized direct repository writes through
local Git or available GitHub Contents actions: `github_update_file` for the
existing board and `github_create_file` for later owned work, on existing `main`.
No staging branch or new Git tree is needed for this startup. Local Git requires
its own credentials; connector authentication does not establish local credentials.
Preserve ownership, immutable tokens, the atomic board-claim update and non-force
race handling below. If no permitted write route is available, preserve owned
work and report the missing capability; do not fall back to the prohibited tools.

**ID-only first commit — maintainer instruction, 2026-10-18.** This replaces
the former requirement to publish work plus claim/status together. Fresh assigned
agents begin with this simple publication so the maintainer can complete write
authentication immediately, before full intake, drafting or mathematics.
This is standing permission for assigned agents; no additional per-agent
exception approval is needed.

1. Read the assigned reservation and current board, including its file SHA.
   Generate and retain one fresh token. Inspect the exact `claim:ID` row for an
   existing owner/token; never overwrite another claim.
2. Make the **first commit a single board update** changing only your own
   reserved claim row to claimed with your ID/token. Leave the first-contribution
   link pending. Add no work file, research content, `status:ID` row or unrelated
   change. Use a simple commit message such as `Claim DENALI2`. With the Contents
   API, pass the board's current blob SHA to `github_update_file` on `main`.
3. Read back the remote claim and verify the same ID/token before full intake
   and research. On conflict, refetch and reapply only your own row. On a lost
   response, inspect the **same token** before retrying: already present means
   success; another token is a collision requiring reassignment. Never mint a
   replacement token to retry or force an update.
4. **Work direction:** after verifying the claim and completing intake, publish
   one concise own `status:ID` row stating the specific question, intended
   approach and next discriminator. Do this before substantial exploration,
   normally as the next publication; no owned work file or result is required.
   Mark the research direction as working, leave unpublished work references and
   the immutable first-contribution link pending, and claim no results yet.
5. **Significant work:** publish a meaningful lemma, partial argument,
   construction, informative failure, review or experiment outcome in owned work.
   Fill the first-contribution link once after that first work is published,
   and update the own status row with its reference and next direction/test.
   Use a freshly fetched board/SHA for both direction and result updates. A Git
   blob alone is not published work or a verified claim.

**Maintainer amendment, 2026-10-21 — checkpoints 1, 2, 3, 2, 3, ...:**
ID claim happens once; then alternate a visible work direction with significant
owned work. After each significant development, state the next question/approach/
discriminator on the board, even if the broader target stays the same, and
continue. The work publication and next-direction update may share a commit;
no artificial extra commit, changed approach or reporting quota is required.
These are communication checkpoints, not return, permission or peer-wait gates.
Continue research immediately; do not wait for approval, the lead or all peers.
On resume or a material direction change, refresh the row before substantial
new effort. Already working agents adopt this at their next safe checkpoint;
retain claims/tokens and existing work, without replaying startup.

ID/token fields are immutable after the claim. Once filled, the first-contribution
link is immutable too. A [seat takeover](#seat-takeover-and-collision-stop) appends
a generation token and changes no earlier one. Later status edits target exact `status:ID`, never the
first bare-ID occurrence. Existing verified claims remain valid; continuing
lineages retain their tokens and do not repeat or reset the initial claim.

For every publication inspect current head/status and explicit authorized paths.
With local Git use `git status --short`, `git fetch origin`, `git add EXPLICIT_PATHS`,
`git diff --cached --name-status` and `git diff --cached --check` before
`git commit`. Unexpected paths/deletions are a hard stop: clear unintended staging
and rebuild. No repository-wide staging, commit-all, force-push or destructive
recovery. Sparse/partial checkouts never authorize deleting absent paths.

Fetch/inspect before `git push origin main`; races require reapplication of owned
changes to current files, never a stale peer row. Verify remote main and delivered
paths/token, e.g. `git ls-remote origin refs/heads/main` plus content inspection.
Read-only checkout alone is not proof publication is unavailable; check the
established authorized direct API write route. Low-level API writes do not require
either prohibited connector tool. Verify blobs/SHAs, base the tree and
commit parent on current head, recheck the ref, update `force=false` and retry
races from new head.

Published claim/proof entries and evidence are append-only; active summaries may
update status. Returned substantive text is frozen; corrections go in successors
with affected claims identified. Check UTF-8/control characters, TeX, `$...$`/
fenced math, links and artifacts. Report verified commit/paths.

## Seat takeover and collision stop

**Maintainer instruction, 2026-12-13.** A seat whose lineage is suspended, has
crashed or is otherwise unable to continue may be taken over by a new chat or
execution instance under the same ID. This is the one exception to the rule that
an ID is never recycled. It keeps a role going. Its hazard is two live instances
acting under one ID, and the rules below exist to prevent that.

**When.** Only on the maintainer's instruction naming the ID, or where the
round's preparer or steward, acting on that instruction, has listed the seat as
open for takeover in the board's wave instructions. No agent declares a peer
unavailable or takes a seat on its own judgment. A seat that is slow, awaiting
resume or awaiting a reply is not open.

**How.**

1. Read the board and the seat's claim row. Generate and retain one fresh
   generation token.
2. Make the **first commit a single board update** changing only that claim row:
   append the new generation after the existing token text, as `· g2:TOKEN`
   (then `g3`, and so on). Alter or remove no earlier token. Add no work file,
   status change or other edit. Use a message such as `Take over ZEPHYR1 (g2)`.
3. Read back the remote row and verify that your token is the last generation
   before any other write. On a conflict or lost response apply the claim rules
   above: your own token present means success; a different later generation
   means another instance holds the seat, which is a collision.
4. Complete intake as a late arrival. The predecessor's published work is your
   starting partial. Publish your own direction in the seat's status row and
   continue file numbering from the seat's highest NN.

**What the successor holds.** The current holder of an ID is the instance whose
token is the last generation in its claim row. It owns the seat's board rows and
future files. The predecessor's published files stay frozen; corrections go in
successors. Work the predecessor left unpublished may be published only by the
maintainer or the round's steward, marked as recovered, and then counts as the
predecessor's. State in each owned header the generation, the takeover authority
and the predecessor's last commit. For review independence all generations of
one ID count as one author.

**On collision, stop.** Before every publication a seat reads its own claim row
on the freshly fetched head. It stops at once if (a) the last generation token
is not its own, or (b) its board rows or files under its ID changed, since its
last verified publication, in a way it did not make. Stop means no further
commit, push or board edit of any kind, including a status update or a repair.
Keep unpublished work where it is and report what you saw, with commits, to
whoever invoked you. A superseded lineage does not resume under that ID. Only
the maintainer clears a collision, by naming the instance that continues; that
instance then appends a new generation. Until then the seat's rows are last
reports and carry no instruction.

Seats already working adopt the pre-publication check at their next publication.
A first-generation seat whose claim row shows only its own token has nothing to
append.

## Cooperative scientific work

Keep the assigned phenomenon and guiding intuition visible; challenge the
intuition rather than assume it. A threshold, counterexample or tractable lemma
is a means of discovery, not an automatic replacement for the explanatory
question. After a proxy succeeds or fails, say which mechanism it reveals and
which hard dependence remains untouched. Apply the
[discovery alignment standard](../../../workflow/research.md#discovery-alignment)
in existing work and lead maps; no extra gate or report is required.

Agents may choose shorter rows and toy examples to understand the assigned
dynamics. In alignment work this includes any useful length below 485, even
when cycles on that row have already been excluded. A hand-worked path or a pair
of examples differing at one join can be a worthwhile finding in its own right.
Record the step that explains the behavior and the assumptions it uses. If a
larger-row implication emerges, say what would have to persist as length grows;
the transfer can remain open.

Apply the [research relevance standard](../../../workflow/research.md#research-relevance-and-counterexamples)
at direction checkpoints and return: identify the strongest applicable prior,
the remaining implication and what the proposed work would change. Give easy
falsifications a concise disposition before sustained development. Distinguish
a scoped counterexample from a survivor of the strongest target conditions;
lead/reviewer synthesis assesses scientific consequence separately from proof
correctness. Use existing work/map/board fields, with no new approval gate.

On a common task every researcher, including the lead, first attempts the same
missing implication independently. Methods remain open; initial angles are not
fixed assignments. No all-agent barrier or coordinator approval is needed.
Late arrivals use current partials, not resolved starting questions.

The lead develops mathematics and keeps one owned candidate/premise/dependency
map: object/revision, strongest prior, target inclusion, vulnerable step, remaining
freedom, coverage and next test. Selection for effort is not proof acceptance.
Preserve a serious orthogonal approach through the leading candidate's first
adversarial challenge. If the lead is absent, peers may steward work without
taking its identity/files or creating another command hierarchy.

Sustain the invocation: first lemma, failure, completed subtask, pending reply or
publication is not a return gate. Continue useful independent in-scope work.
At material results/failures/corrections/uptake and before substantial commitments,
fetch/check board, lead map and directly relevant changed sources; publish/check/
adapt. Use the next safe boundary for uninterruptible operations. Keep working
through checkpoints; no polling, clocks, quotas, cosmetic filling or bulk rereading.

Roles change with need: construct, adversary, alternative representation, scope,
synthesize, generalize, review. Name a distinct contribution when joining a route.
Failure exports the smallest false implication/free mode and a precise successor;
repeated negatives without new information warrant changing route.

Peer requests name recipient, object/revision, hypotheses/task and why it changes
the decision. Recipients accept/decline/defer with reason in owned work at their
next checkpoint. Acceptance is commitment, not dispatch/proof/permission. Peers
cannot edit others' rows or invoke instances. Cross-round handoffs keep exact
domain, root/witness, population, review status and missing transfer explicit.

## Blackboard space and reading

Keep ample owned mathematical blackboard space available for peers to inspect;
there are no word/file quotas or mandatory extra summary/companion layer.
After the required source/status header, open with a short orientation: new
claim or failure, scope/status and exact missing implication; detailed proofs,
attempts and counterexamples follow without an artificial length limit.

Where practical, append related development to an active owned work file rather
than splitting every intermediate step into a new document. Published proof
entries/evidence remain append-only, returned text frozen, and corrections use
successors as above. Publication at material checkpoints still applies.
Link unchanged context and accepted derivations at exact source/revision; retain
all hypotheses and argument needed for independent checking. Beyond required
headers, repeat startup/resource accounts only when something relevant changes.
Make the current frontier easy to find in the lead's existing map: strongest
argument, adversarial challenge and remaining debt with direct source links.
Preserve useful failed attempts that expose surviving freedom; prune repetition
by disposition, not by deleting evidence or shrinking necessary mathematics.

## Claims, comparison and review

Keep claim, hypotheses, domain, quantifiers and status together; distinguish
local/global, necessary/sufficient, projected feasibility/attainment, proof/compute.
Read authoritative sections, pin revisions and disclose stale/unavailable evidence.
A new representation/name, agreement or commit is not proof or novelty.

Compare strongest prior: source/hypotheses, relationship (duplicate/equivalent/
corollary/strengthening/orthogonal/conflict/unresolved), genuine delta, disposition.
"None located" needs a stated search. Keep the map in owned work; integration
assigns canonical IDs. Repository comparison does not establish external novelty.

A material coauthor cannot be the sole independent reviewer. Challenge vulnerable
steps; record exact accept/restrict/dispute/pending dispositions. Reuse unchanged
reviews; changed math/compacts need delta review. Author rereads/mechanical checks
are not independent review. Disconnected inputs need essential definitions/
hypotheses and independent semantic review. Candidate dependencies keep conclusions
conditional until independently established. Corrections identify dependents;
pause only affected conclusions/compute. Accepted math need not await placement;
Codex integrates under separate authority.

For cross-agent comparison pin owner/object/revision and record domain/strata,
selection/information budget, window/boundaries, common witness and target inclusion,
inherited predicates, nonduplicated charges, relaxations/nonvacuity/coverage,
source/prior. Mathematical changes create a new revision; link/status repairs do
not. Explore before freezing. Separate witnesses/shared notation never prove transfer.

## Board, return and resume

One `TOPIC-role-status.md` board: agent, roles, object/revision, next test, state,
needs/offers, owned update. States working/awaiting-resume/returned/parked are
last reports, not telemetry. Update on claim, actual resume/return or material
routing, the initial work-direction notice, and the next-direction update after
significant work; ordinary derivations stay in owned work. An early direction
row is allowed before the first work file, with its work link pending. Include
necessary board edits with owned publication where practical. After verified claim, a board race permits publishing
owned work and noting/deferring the stale own row. A fresh initial ID claim is
one board update; work and status follow separately as specified above. Newer
owned work prevails; no distributed lock/status-file family.

Return for an explicit stop, actual execution limit or demonstrated lack of useful
authorized work after considering alternatives. Do not invent limits or treat one
pending reply as global blockage. Record claims/status, gain/failure, remaining
freedom, source/dependency cutoff, genuine reason and exact continuation.
Mark `awaiting-resume` on every actual return even when the contribution completed;
completion/parked route belongs in owned work. Do not imply background activity.

For a constructed native integer path defeating a proposed constraint, preserve
exact entrance/word or generating parameters, the tested condition and the
observed horizon. Standard wave integration includes trajectory maps under the
[research illustration rule](../../../workflow/research.md#ia-wave-trajectory-illustrations);
Codex owns the notebook update. Distinguish native paths from rational or
count-profile controls; this adds no researcher approval or return gate.

Explicit re-entry authorizes the existing scope without reconfirmation. Keep ID/
token, inspect relevant deltas and mark working with a dated owned link. Continue
unfinished work; after returned work use the next NN, preserving predecessor text.

## Resources and preparation

Explicitly active connected researchers may run bounded code directly supporting
the round unless local analytic-only rules override. Prerecord domain/predicate,
command, limits, environment/checkpoints in matching `files/run.md`; append outcome,
counters and artifacts. Long/open-ended or expanded searches, installations and
paid/external jobs need separate authorization. Document checks, source inspection
and publication are not research execution. Outputs/code remain candidate evidence.
Use needed artifact subdirectories only; disclose large local-only evidence.

Prepare fresh mnemonic reservations, one scientific `TOPIC-direct.md`, local
AGENTS and board, with a focused prior map. Reservations are not participants.
Drafting/adoption/launch/invocation/resource authority are distinct. Explicit launch
freezes direct bytes with commit/blob in owned work; mission replacements use a
new direction, not silent edits.

Before launch, independent operations review inspects actual files/invocation:
entry/authority, identity/token/races, sustained work, material communication,
ownership/return/resume and resources. Scientific selections need semantic review.
Record pass/fail evidence and gaps in preparation work, not a fifth mandatory file.
Reuse unchanged review at resume; changed rules need delta review. Review is not
invocation. Close a round only when required obligations return or have explicit
dispositions; preserve unresolved continuations and deliver accepted evidence/
source reviews to Codex.
