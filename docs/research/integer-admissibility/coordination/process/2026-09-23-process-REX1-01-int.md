# Coordination clarification — agent lineage and shared-object revisions

Lane ID: `process/REX1/01`  
Type: `int`  
Created: 2026-09-23 20:55:35 -07:00 (America/Los_Angeles)  
Persistent agent ID: `REX1`  
Assigned remit: minor coordination-process patch: make persistent-instance identity unambiguous and define the shared-object R0 gate precisely enough for CR-02 and later multi-lane rounds  
Actor / lineage: new independent ChatGPT conversation; maintainer assigned `REX1` in the current chat; first contribution: this file  
To: maintainer / connected GPT and Codex coordination participants  
Baseline: `e7f55c749b2b9121d289198e65c8ecd7607bd157`  
Topic / round: `process`; applies prospectively to coordination rounds  
Owned paths: this integration receipt and the linked CR-02 R0 clarification; maintainer explicitly authorized the bounded live contract/template patch  
Delivery: returned  
Review: process review by maintainer implicit in requested patch; mathematical review not applicable  
Integration: live `AGENTS.md` and `round-template.md` patched in commits `b757427753f9683476bc351e1b095ef62bbb2951` and `1d75d176a93d86f8ac5394a5d3c124ed0350dcd2`; README update follows this receipt  
Disposition: continue under clarified identity/R0 rules

## Disposition → delta → next

**Adopt two clarifications without changing the persistent-ID decision or any mathematics.**

1. **Identity is lineage-based, not context-based.** A new chat/execution/fork does not inherit the author ID of the proposal it reads or continues merely because topic, remit, model, prompt context or project is the same. It must retain an ID already established for THAT continuing actor lineage or receive an unused ID. The maintainer assigned this new chat `REX1`; it is not `CINT1`.
2. **Shared multi-lane objects use a frozen mathematical revision receipt.** When several lanes must attack the same carrier/comparator, the designated owner publishes `R0` before any cross-lane strictness, coverage, forcing or method-limit result is returned. Exploratory work may proceed earlier. Returned claims cite the exact revision they actually use.

No published historical contribution is renamed or reattributed.

## Identity rule

Before writing a new typed primary document, the actor must answer:

> Is this the same continuing chat/execution lineage that already owns the proposed AGENTID?

If yes, retain that ID across topic/remit/model changes. If no or not established, use an unused/self-selected ID after collision check or an explicit maintainer-assigned ID. Do not infer identity from:

- the ID on the source document being continued;
- receiving the same prompt/context or role;
- being the same model family;
- working in the same round;
- carrying forward another agent's research proposal.

The first contribution may self-identify as a new independent instance and cite itself as the first-contribution reference. Later contributions cite that first contribution.

## Shared-object revision rule

`R0` is local to a round's common mathematical object. It is NOT an agent ID, file contribution number, theorem/result ID, proof-status label or second result registry. Use a round-qualified form such as `CR02-R0` when ambiguity is possible.

A minimum R0 receipt freezes:

1. domain/carrier family and declared parameter strata;
2. observation/selection policy and information/reconstruction accounting;
3. candidate set/window and exact boundary pins;
4. one common witness/state system plus the soundness inclusion from genuine targets into that system;
5. the inherited comparator ledger, with relevant restrictions marked `imposed`, `implied`, `inapplicable` or `omitted`;
6. the common objective(s), budget/demand quantities and charge/no-double-charge rules;
7. deliberate relaxations, nonvacuity/control requirements and coverage boundary;
8. source baseline and applicable claim-to-prior-result-map revision.

A change to items 1–7 that changes the feasible witness class, selection/coverage semantics or claimed objective advances the shared revision to `R1`, `R2`, etc. A source-link repair, canonical-result promotion, proof-status update or prose clarification does not advance the mathematical revision if the actual model is unchanged.

Claims retain the revision scope under which they were proved. Later strengthening never retroactively upgrades an `R0` result to `R1`. A lane may explore or attack a proposed future revision, but must label that object explicitly rather than call it the shared baseline.

## Scope boundary

This clarification changes coordination semantics only. It does not certify a carrier, dispatch an agent, promote a theorem, change CR-02's mathematical targets, or require all multi-lane rounds to serialize research. The gate is on the scope of RETURNED shared-model claims, not on exploratory reasoning.

The CR-02-specific instantiation is recorded in [cr02/REX1/01](../rounds/cr02/2026-09-23-cr02-REX1-01-prop.md).
