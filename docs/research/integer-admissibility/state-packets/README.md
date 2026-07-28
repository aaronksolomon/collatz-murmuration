# Integer-Admissibility State Packets

This folder contains reusable, standalone state captures. A state packet
supplies the verified mathematical state needed for a
broad theory pass; it does not supply the request for that pass.

## State-Packet Contract

Each current packet should be:

- **self-contained:** all notation, hypotheses, imported theorems, finite
  domains, and scope boundaries needed by the reader are embedded;
- **request-neutral:** it contains no requested deliverable, preferred next
  theorem, work order, or instructions to the theory agent;
- **agnostic:** it records what is established and what known mechanisms do
  not establish, without asking the reader to preserve the repository's
  current research architecture;
- **status-disciplined:** proved, imported, conditional, finite empirical,
  open, and negative statements are visibly distinguished;
- **result-addressable:** a display linked to a canonical result uses one
  complete canonical result identifier in its equation tag; compressed
  ranges, semantic suffixes, and invented local labels are not tags;
  definitions and synthesis displays not owned by one result remain untagged;
- **derivation-visible:** every significant repository-proved, imported-proved,
  or computer-assisted-proved result, or coherent group of related results,
  is followed after its full contextual statement by a standalone italicized
  derivation line naming the proof mechanism, exact imported theorem, or
  exhaustive method and domain; use `*By ...*` for a single nearby result and
  `*CODE-1, CODE-2 by ...*` for a grouped derivation. Every tagged display
  must be covered exactly once, but the derivation line need not interrupt
  each display, and a status tag or source code alone is not sufficient;
- **scope-exact:** finite results state their full population and make no
  extrapolation beyond it;
- **internally consumable:** the theory agent is not expected to inspect
  repository paths, raw artifacts, prior packets, or prior conversation.

The actual theory task should be supplied separately when the packet is sent
to an agent.  Keeping state and request separate allows the same verified
packet to support independent synthesis, proof review, counterexample search,
or critique without silently leading the response.

When instantiating a packet, append the task after the complete state text.
State whether the pass is to verify, criticize, synthesize, or pursue a named
open interface; do not edit that request into the reusable state packet.

## Files

| File | Role |
|---|---|
| [`ia-state-packet-06.md`](./ia-state-packet-06.md) | Current handoff-ready, internal-context-audited task-neutral packet. Canonical `IA-R1`--`IA-R9` first, exact open interfaces next, post-canonical CTF results, unabsorbed historical tried-route interfaces, scoped finite/empirical records, and an explicit open/negative disposition. |
| [`ia-state-packet-06-repair-todo.md`](./ia-state-packet-06-repair-todo.md) | Completed Packet 06 correctness, completeness, notation, and acceptance-audit record. |
| [`ia-state-packet-06-context-audit-todo.md`](./ia-state-packet-06-context-audit-todo.md) | Completed second-pass audit of locally undefined labels, source codes, predicates, constructions, and backward references. |
| [`ia-state-packet-06-compactness-review.md`](./ia-state-packet-06-compactness-review.md) | Completed three-stage compactness review and repair record for canonical, external/historical, and empirical state. |
| [`ia-state-packet-06-broad-results-survey.md`](./ia-state-packet-06-broad-results-survey.md) | Completed survey of canonical results, historical registers, prior packets, and promoted empirical files; no missing direction-shaping context found. |
| [`ia-state-provenance-06.md`](./ia-state-provenance-06.md) | Packet 06 canonical source lineage, notation migration, compression boundary, and negative-certificate audit. |
| [`ia-state-packet-05.md`](./ia-state-packet-05.md) | Abandoned construction draft; superseded before use by Packet 06. |
| [`ia-state-provenance-05.md`](./ia-state-provenance-05.md) | Provenance of the abandoned Packet 05 construction. |
| [`ia-state-packet-04.md`](./ia-state-packet-04.md) | Frozen pre-CTF handoff packet used for the cap-tower theory push; superseded by Packet 06. |
| [`ia-state-provenance-04.md`](./ia-state-provenance-04.md) | Packet 04 source lineage, closure-ledger audit, compression boundary, and the post-use cap-tower context audit defining requirements for Packet 05. |
| [`ia-state-packet-03.md`](./ia-state-packet-03.md) | Frozen predecessor through the pre-canonical CBR-R19 and CBR-C2 state. |
| [`ia-state-provenance-03.md`](./ia-state-provenance-03.md) | Packet 03 source lineage, update rationale, and reconciliation boundary. |
| [`ia-state-packet-02.md`](./ia-state-packet-02.md) | Frozen predecessor current through CBR-R8. |
| [`ia-state-provenance-02.md`](./ia-state-provenance-02.md) | Packet 02 source lineage, historical selector vocabulary, and finite-population genealogy removed from the live packets. |
| [`ia-result-state-packet.md`](./ia-result-state-packet.md) | Canonical predecessor and correctness baseline for packet 02. It reflects the Resonant Extension reorganization, WU-R19--WU-R20, RBN-R1--RBN-R5, and the corrected finite prime-local state, but predates CBR-R1--CBR-R8. |

## Updating A State Packet

Create a new sequential packet rather than rewriting a packet already used in
a substantial theory push.  Before declaring the new packet current:

1. reconcile every named claim against its canonical results or proof file;
2. import empirical findings only with their exact finite domain and boundary;
3. remove superseded interpretations while retaining still-valid results;
4. distinguish class-level equivalence from representative-level information;
5. remove repository provenance, work priorities, conjectural debt lists, and
   agent instructions from the packet body;
6. verify project notation, equation tags, Markdown fences, and internal
   consistency.

Repository provenance and update rationale belong in a provenance companion,
repository ledger, results file, index, or commit history—not in the
standalone packet. Historical vocabulary and population genealogy also belong
outside the live state unless they are required to state an active result.
