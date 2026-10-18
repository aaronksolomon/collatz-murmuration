# Coordination agents

Shared operating contract for `docs/research/integer-admissibility/coordination/`.
Read once at initial invocation with local AGENTS, direct, prior map and board;
on resume read relevant changes. User instructions take precedence; explicit
local exceptions override corresponding defaults. Root AGENTS governs Codex
engineering/integration, not researcher startup. Proposals, README and history
are optional references, not extra operational authority.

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
never recycle an ID or inherit identity/token from another author's files.

Use flat `rounds/TOPIC/YYYY-MM-DD-TOPIC-ID-NN-TYPE.md` and optional matching
`YYYY-MM-DD-TOPIC-ID-NN-files/`. NN starts at 01, increases across dates/types
within topic/ID and never wraps. Types: work/rev/prop/int. Use America/Los_Angeles
dates; headers record remit, source, status, next discriminator and return.
No agent folders, empty artifact directories, separate queue or redundant manifest.

## Atomic claim and publication

**Maintainer instruction, 2026-10-18:** Do not invoke the GitHub connector tools
`github_create_tree` / `create_tree` or `github_create_branch` / `create_branch`
(including namespaced variants), request approval to use them, or retry them:
their user-prompt flows hang. Make authorized
direct repository writes through local Git when available, otherwise through
the established direct GitHub API write route. This tool restriction does not
change ownership, immutable tokens, atomic initial publication or non-force
race handling below. If no permitted write route is available, preserve owned
work and report the missing capability; do not fall back to the prohibited tools.

Fresh reserved researchers **claim before research**. Generate and retain a
unique claim token; all retries and resumes use that same token:
1. Fetch main; inspect reservation, prior owner/token, first contribution and
   dirty paths. Prepare owned initial work, only own `claim:ID` fields and a
   new own `status:ID` row. Publish them atomically against current head, non-force.
2. Verify remote token, contribution and markers. On head race, refetch/reapply
   owned changes only. On lost response check the **same token** before retry:
   present means success; another owner/token is a collision—preserve it and
   request reassignment. Research requires verified claim.
3. Claim fields are immutable afterward. Later edits target exact `status:ID`,
   never the first bare-ID occurrence.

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

## Cooperative scientific work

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
routing only; ordinary partials stay in owned work. Include necessary board edits
with owned publication. After verified claim, a board race permits publishing
owned work and noting/deferring the stale own row; initial-claim atomicity still
applies. Newer owned work prevails; no distributed lock/status-file family.

Return for an explicit stop, actual execution limit or demonstrated lack of useful
authorized work after considering alternatives. Do not invent limits or treat one
pending reply as global blockage. Record claims/status, gain/failure, remaining
freedom, source/dependency cutoff, genuine reason and exact continuation.
Mark `awaiting-resume` on every actual return even when the contribution completed;
completion/parked route belongs in owned work. Do not imply background activity.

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
