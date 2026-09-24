# Stable agent identities and coordination file types

ID: `process/CINT1/01`  
Created: 2026-09-23 18:55:57 -07:00 (America/Los_Angeles)  
Author: `CINT1` — same chat sequence as the CR-01 review and CR-02 proposal  
To: maintainer / Codex integrator / coordination agents  
Baseline: `dde5e164dc11a54247bbcc1158ccbd7ea783fb91`  
Delivery: returned; process proposal complete. Adoption: pending.  
Authority: maintainer requested the identity correction, file rename and this proposal.

## Proposal

**Agent identity is stable; role and document type are separate.** One codename identifies one chat sequence or agent execution lineage across topics, rounds, dates and role changes. A new independent chat, fork or parallel worker takes a new unused codename; a genuine continuation retains its code. Never recycle another agent's code. The filename code denotes the author, not an assignee or role. Record assignments separately in the header.

Keep the existing 3–5-character code syntax. Extend the filename pattern to:

```text
YYYY-MM-DD-TOPIC-CODE-NN-TYPE.md
```

| TYPE | Purpose |
|---|---|
| `work` | Research-push ledger: intermediate work and final return |
| `rev` | Review or audit of named work, claims or a proposal |
| `int` | Integration disposition/receipt, with accepted mappings and actual commits; pending steps labelled |
| `prop` | Proposed research direction, round or process change |
| `task` | Bounded assignment: owner, inputs, output, authority and limits |

Use only the document types a contribution needs, not five mandatory files. Type describes purpose, never proof status, approval or write authority. Keep delivery/review/adoption status in the header. Do not rename a document merely because its status changes.

`NN` advances within `(TOPIC, CODE)` across all types and dates; do not restart numbering by type. This preserves the unambiguous short citation `TOPIC/CODE/NN`. Supporting artifacts keep `YYYY-MM-DD-TOPIC-CODE-NN-files/`, independent of type. A distinct review or integration contribution gets its own number and cites its input.

Claim-bearing contributions retain the compact claim-to-prior-result table: claim, nearest source, relationship/status, exact delta. A task names required imports; it need not duplicate an unchanged table it links.

## Identity correction and migration

`SYN2` in CR-02 was a mistaken second label for `CINT1`, not a separate agent. Rename only the requested proposal and correct its author metadata:

```text
cr02/2026-09-23-cr02-SYN2-01-work.md
→ cr02/2026-09-23-cr02-CINT1-01-prop.md
```

The [renamed proposal](../cr02/2026-09-23-cr02-CINT1-01-prop.md) retains its research content. Git history preserves the old path; `SYN2` remains a historical alias here, not an available new identity. Existing CR-01 filenames stay unchanged. Apply type suffixes prospectively after adoption; the two proposal filenames in this change exemplify the requested convention, not global adoption.

On adoption, Codex updates [AGENTS](../AGENTS.md), [README](../README.md) and the [round template](../round-template.md). Keep one compact code-to-lineage roster in the existing participant section, linking each first contribution and known aliases; no new global task queue or per-role identity registry. Repair live links for authorized renames without rewriting frozen history.

## Visibility receipt

Both direct connector commit lookups for maintainer-supplied `b8f3522` returned HTTP 422, “No commit found”; branch listing exposed `main` at the baseline above. `coordination/process/` was also absent from that visible revision. This note therefore implements the maintainer's explicit naming requirements without claiming to have read the unavailable revised spec. Reconcile its wording before global adoption.
