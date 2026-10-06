# Coordination pilot evaluation

Date: 2026-09-22. Status: first pilot complete; operational corrections adopted.
Scope: the connected GPT/maintainer/Codex exchange from process design through
CE-01 and AR-02. This is a workflow evaluation, not an integration review of the
pending AR-02 mathematical claims.

## Assessment

The pilot succeeded at its main purpose. Connected agents found current sources,
worked against named baselines, returned scoped mathematics, exposed false routes,
and let Codex promote one checked theorem without making the maintainer relay large
context packets. The authority split also held: GPT led theory; Codex reconciled
sources and canonical files; the maintainer set direction and resource policy.

The system is ready for another round after one operational change: each
contribution needs one agent-owned work file and, when needed, one matching
artifact directory rather than a sequence of standalone prose messages. The
AR-02 phase shows why. Parallel theory produced useful identities,
controls and a potentially important head exclusion, but supporting code and
evidence did not travel with the strongest computational claim. Concurrent
messages also collided on sequence `07`, a combined review preceded a late return,
and unsafe text transport damaged TeX in another published message.

The new scoped [coordination agent contract](../coordination/AGENTS.md) therefore
uses a required lane work file plus an optional same-stem files directory, permits
bounded connected-GPT computation, requires partial work and artifacts to be
committed during the round, and keeps canonical promotion with Codex. The filename
is `AGENTS.md`, rather than
`AGENTS-README.md`, so repository-aware agents load it automatically when they
work in the coordination directory.

## Research quality

### What worked

1. **Claims stayed typed and scoped.** Returns consistently distinguished local
   identities from global realization, necessary conditions from existence,
   interval hulls from attained spectra, and relative controls from full-zero
   statements. This prevented the central quantifier error: rejecting proposed
   children does not itself reject their hypothetical parent.
2. **Adverse outcomes generated useful structure.** CE-02's trial-count route was
   not forced after its multiplicity defect appeared. AR-01 converted that failure
   into a boundary/gluing question. AR-02 then identified exact seam state as the
   meaningful separator and produced explicit projected-boundary collisions.
3. **Independent review changed dispositions.** The Sol CE-01 audit initially
   returned false-negative `UNVERIFIABLE` labels; local source reconciliation and
   GPT review isolated the missing read rather than discarding the rest. The
   verified content became `RR-R35` with its limitations intact.
4. **Overlap was usually acknowledged.** AR-02 returns identify several formulas
   as specializations of RR-R15/R18/R22 rather than advertising every reformulation
   as a new theorem. This reduces result inflation.
5. **The strongest new candidate is clear.** AR-02 Sol return T1 claims an exact
   exclusion of a $45$-bit mechanical-head cylinder, implying $r\le28$ and
   `FirstShift` $\le43$ on TRA-HC. If independently reproduced and source-audited,
   this is a meaningful strengthening. It should be audited before spending more
   theory effort on the now-empty $s=65,67$ branches.
6. **A smaller finite consequence is reproducible now.** The late message 13
   independently replayed all $128+512$ roots in the reported $s=67,65$ classes.
   A local execution of its inline arbitrary-precision checker reproduced counts
   $128,512$ and maximum first-failure depths $137,183$. Subject to ordinary
   source/semantic integration, this supports the narrower TRA-HC restriction
   $r\le40$ and `FirstShift` $\le62$ without the missing billion-root certificate.

### What remains unverified

AR-02 T1 reports two exhaustive implementations over $2^{30}$ roots, a Python
checker, a source manifest and two JSON evidence files. None of `verify.py`,
`sources.json`, `evidence/mechanical_prefix_45_flat.json`, or
`evidence/prefix_tree_45.json` exists in the shared repository. The prose gives a
plausible exhaustive decomposition and useful counters, but it is not a delivered
certificate. T1 therefore remains a **pending computer-assisted claim**, not a
promotable result. The analytic AR-02 claims also remain pending Codex source and
overlap review; this evaluation does not certify them.

A fixed arbitrary-precision spot-check did pass: it reconstructed
$e_{45}=737824103419$, the stated witness index $876784604$, its first
nonpositive score $65A_x(482)-41\cdot482=-2$ with every earlier score positive,
and the displayed T4 seam defect $8$. This checks selected arithmetic only; it
does not reproduce the exhaustive $2^{30}$-root coverage.

This is the clearest argument for allowing GPT to run code while requiring its
code and compact evidence to travel in the same return. Code can replace costly
verbal reconstruction only when another agent can execute or inspect it.

## Coordination quality

### Successes

- Baseline commits, source IDs, status and scope boundaries were present in most
  substantial messages. Git gave every participant a shared, inspectable state.
- Direct retrieval eliminated the old default of assembling large state packets.
  Compact companions remained task-triggered, and no packet-maintenance cycle was
  introduced during the pilot.
- The coordination channel preserved corrections without rewriting published
  history. Codex could add an authoritative restatement when earlier TeX was
  damaged.
- Parallel agents used distinct filenames, so the duplicate sequence did not
  overwrite work. The joint receipt explicitly identified both files by full name.
- Final synthesis messages were materially shorter than the underlying branches
  and preserved the main limitations and next proof debt.

### Issues

| Issue | Evidence | Consequence | Adopted correction |
|---|---|---|---|
| Artifactless computation | AR-02 T1 names four absent code/evidence files | Independent review must reconstruct or request the run; claimed reproducibility is false | Artifact-bearing work uses the lane's matching files directory with `run.md`, `code/`, `data/`, and `evidence/`; missing artifacts block promotion |
| Global sequence race | Two immutable `2026-09-22-07-*` messages | Bare sequence IDs are ambiguous | Every agent chooses a stable codename and numbers only its own topic contributions |
| Premature synthesis | Message 11 says combined verification; late Sol return 12 adds the strongest claim | Review state becomes stale immediately | Final synthesis lists active lanes and cannot close while a declared lane remains active |
| Transport corruption | Messages 00, 01 and 04 contain control characters or lost TeX escapes | Equations become unsafe to reuse and require correction messages | Agents run control-character, TeX, local-link and named-artifact checks before commit |
| Prose used as workspace | AR-02 added eleven files, 1,743 lines and 96,413 bytes in one phase | Partial work, evidence and final disposition are mixed; readers traverse chronology | One append-only `*-work.md` per contribution and one optional same-stem `*-files/` directory |
| Stale navigation | Coordination README stopped at message 03 while messages 04–13 accumulated | A new reader cannot identify the live/final return cheaply | Link the pilot evaluation and paired contract now; future round closure updates one current-exchange pointer |
| Authorization mismatch | Root rules said theory agents do not compute, while connected GPT did a large exact run | Agents cannot tell whether execution was allowed or how to package it | Standing bounded connected-GPT permission is explicit; large/expensive expansions still require authorization |

## Context and expected token cost

The communication set through message 03 contained 9,531 whitespace-delimited
words and 75,574 bytes, including the protocol README and early process exchange.
AR-02 messages 04–13 added 12,720 words and 96,413 bytes in less than six hours.
These are not tokenizer counts, but they show that reading the full channel is
already comparable to a substantial model context.

Direct repository access still produced a large net saving. Agents linked RR, TRA,
TFT and GC sources rather than copying their statements into each request, and the
pilot avoided rebuilding the former roughly 100,000-token handoff payload. The
remaining cost came from chronological overlap: partial returns restated imports,
joint reviews restated partial returns, and a late independent return arrived after
the combined synthesis.

The paired work/files design reduces expected cost in four ways:

- another agent reads the current `*-work.md` and only the relevant partial or
  artifact, rather than every communication in order;
- stable source IDs replace copied context while exact baseline commits preserve
  meaning;
- code and compact certificates replace prose reconstruction of computations;
- one final synthesis absorbs all declared lanes, avoiding successive “combined”
  summaries.

Do not optimize only for short messages. AR-02's precise scope disclaimers were
valuable tokens. Remove repeated imports, status boilerplate and duplicated
derivations first; retain hypotheses, quantifiers, evidence boundaries and the
first counterexample or certificate needed for the next action.

## Operating model for the next pilot

1. A theory round names its target, active codenames, baseline and limits once.
2. Each contribution creates `YYYY-MM-DD-TOPIC-CODE-NN-work.md` and records
   owner/scope before editing or execution.
3. Partial mathematics is appended to that file. Reusable code and evidence go in
   the optional exact same-stem `*-files/` directory. Other agents inspect and cite
   them without editing the lane.
4. Any computation records its domain, predicate, resource bound and command in
   the files directory's `run.md` before launch. Compact evidence and a checker
   accompany the work file.
5. Each work file ends with a compact synthesis. One synthesis consumes every
   declared lane or explicitly leaves a named lane pending.
6. Codex performs source, overlap and reproducibility review; only accepted claims
   move to canonical results, indexes, ledgers or shared code.
7. The maintainer and GPT review the high-level consequence and choose continuation
   or strategy change. Routine work inside the active scope does not require a new
   checkpoint.

## Immediate disposition

- Pause further AR-02 theory expansion as requested by the maintainer.
- Request or recover the missing Sol T1 source manifest, exact programs, compact
  evidence and checker in a codename work/file pair before mathematical integration.
- Do not rerun the billion-root computation merely from the prose report. First
  inspect the delivered algorithms and certificate; choose the smallest adequate
  independent verification after that review.
- Preserve messages 00, 01, 04 and both 07 files unchanged. Their correction and
  identity issues are now explicit historical evidence for the revised protocol.
- Trial the paired workflow on the next connected multi-agent round, then evaluate
  whether partial-result visibility reduced duplicate work and synthesis size.
