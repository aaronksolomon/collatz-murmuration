# Persistent agent IDs and coordination corrections

Lane ID: `process/CINT1/02`  
Type: `int`  
Created: 2026-09-23 20:33:20 -07:00 (America/Los_Angeles)  
Agent: `CINT1`; the same continuing chat as the [first CR-01 review](../rounds/cr01/2026-09-23-cr01-CINT1-01-work.md)  
Remit: implement the maintainer's persistent-ID decision and approved documentation repairs  
Baseline: `e71d31e4f62908de39a1fcd2ea0eb42bea968b0d`  
Delivery: returned. Decision: adopted by explicit maintainer instruction.  
Authority: “persistent cross round agent IDs. one ID per agent instance”; approved repairs and subsequent request to continue. The specific authorization covers the live coordination contract, protocol and template changes below.

## Decision

**One agent instance has one persistent ID across rounds.** A continuing chat or execution lineage retains its ID when its topic, remit, model or document type changes. Independent instances, forks and parallel executions take distinct unused IDs. Never recycle an ID; receiving the same context or assignment does not make a new execution the old instance. Record the first-contribution or lineage reference and current role separately.

This supersedes ONLY the round-scoped, purpose-bearing identity decision in [NAME1/01](2026-09-23-process-NAME1-01-int.md). Its typed suffixes and numbering rule remain: `work`, `rev`, `int`, `prop`, `task`; `NN` advances within `(TOPIC, AGENTID)` across types and dates. IDs retain the existing 3–8 uppercase-alphanumeric syntax. Topic-local sequences do not make identity topic-local. The filename identifies the author, not the task's assignee.

Keep `rounds/TOPIC/` and `process/` unchanged. Do not bulk-rename published files. `CINT1` remains this instance's ID; `SYN2` is its documented mistaken alias, not a new agent. Do not infer that other legacy role codes denote the same instance without evidence. The live [AGENTS contract](../AGENTS.md), [protocol](../README.md) and [template](../round-template.md) implement this decision.

## Approved repairs and preservation

| Item | Current correction | Preserved material |
|---|---|---|
| CR-02 prior-result table | [CINT1/02 proposal addendum](../rounds/cr02/2026-09-23-cr02-CINT1-02-prop.md): five required columns, explicit relationships and dispositions/owners, accepted canonical CR-01 sources | Original proposal and its mathematical target |
| CR-01 stale handoff | [CINT1/02 integration addendum](../rounds/cr01/2026-09-23-cr01-CINT1-02-int.md): acceptance/integration are complete; no pending adoption request remains | Original review and verification evidence |
| Moved AR-02 source links | [CINT1/01 source-link erratum](../rounds/ar02/2026-09-23-ar02-CINT1-01-rev.md): working RR/TFT/TRA targets | Hash-protected PS return and original-link-base mapping |

The [layout registry](../../planning/IA-layout.json) explicitly protects the earlier PS, CR-01, CR-02 and naming records. Therefore corrections use new numbered contributions and live navigation, rather than changing frozen bytes or resetting their checksums. The earlier raw-GitHub link failure is real, but the repository's historical-origin resolver already knows its intended target; it is not evidence that the source is missing. No protected file or layout hash is changed.

## Access and validation boundary

Connector reads and Git-object writes succeeded at the stated baseline. Commit `b8f3522dc754de6b06af135db300a3c2148ea4af` is now accessible; the old “unavailable” passages remain historical intake records, not current access reports. Publication is a non-force update after checking the branch head; the delivered commit is recorded by Git history and the chat return.

This change repairs the three named issues, not every historical link in the repository. Validation covers the bounded diff, current policy consistency, the five-column map, the new local link targets and preservation of all paths outside the declared change set. It does not claim a full test-suite run, a new mathematical review, or a replay of earlier research computations. No research agent was dispatched, no theorem was promoted, and no scientific direction was changed.
