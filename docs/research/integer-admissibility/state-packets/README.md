# Integer-Admissibility State Packets

This folder contains reusable state captures for theory agents. A state packet
supplies the critical mathematical state needed for a broad theory pass; the
request for that pass is supplied separately.

Packet 09 v4 established the target structure. Packet 10 governed the
2026-08-05 through 2026-08-08 adversarial-pseudocycle GPT theory round and is
now immutable. Packet 11 is the frozen baseline used in the subsequent SZA
theory round. Packet 12 is the accepted current handoff baseline: it is
identical in mathematical boundary to Packet 11 and adds only the explicit
distinction between a CTF top entrance and a top coordinate. Packet 11
preserves Packet 10's theorem spine, integrates `APS-R1`--`APS-R24`,
`SZA-R1`--`SZA-R5`, and the reviewed APS finite constraints, and uses
maintained canonical notation. It is consistent with the theorem boundary
accepted under Direction 08 while remaining request-neutral: strategy,
priorities, and work order stay in the directions file. The goal is not
maximal compactness or exhaustive repository coverage. The goal is an
accurate, clear, self-contained account of the full current theorem spine, the
important open interfaces, and the historical routes whose failure still
shapes the problem.

## Current Target

A current state packet is:

- **self-contained:** every retained nonstandard symbol, hypothesis, domain,
  and conclusion is defined in the packet;
- **theory-first:** proved and conditional theoretical structure receives the
  fullest treatment; empirical material is retained only where it materially
  changes the theoretical state;
- **formula-first:** use compact mathematical statements whenever they express
  the result more clearly and economically than prose;
- **spine-complete:** retain the whole live theorem spine, including inherited
  results still used by the current layer; do not mistake historical age for
  mathematical obsolescence;
- **historically guarded:** retain false, closed, or insufficient routes at
  the weakest exact boundary needed to prevent their accidental reuse;
- **request-neutral and agnostic:** contain no work order, preferred next
  theorem, computational program, or instruction to preserve the current
  research architecture;
- **status-disciplined:** distinguish proved, imported proved,
  computer-assisted proved, conditional, empirical, open, and negative
  statements; and
- **internally consumable:** a theory agent need not inspect the repository,
  an earlier packet, a prior conversation, or the provenance companion to
  understand the mathematics.

Result codes provide provenance and stable addresses. They never substitute
for a result's mathematical content.

## Packet Structure

Use the smallest set of sections that presents the dependency spine
coherently. Packet 09's organization is the default model:

1. **Fast orientation.** State the problem, the principal equivalences or
   layers, the sign/domain split, and the current mathematical endpoint.
2. **Exact setting and dictionary.** Define the common domain, canonical
   notation, operators, normalizations, and recurring predicates once.
3. **Theorem spine.** Present established results in dependency order. Preserve
   important inherited layers rather than showing only the newest workspace.
4. **Unresolved theoretical interfaces.** State exact open implications or
   missing relations. Do not turn them into priorities or work assignments.
5. **Closed, false, or insufficient routes.** Give compact exact
   counterfamilies, nonimplications, or scope boundaries. Prefer formulas and
   one decisive witness over historical narrative.
6. **Finite and empirical retention.** Keep only state-shaping finite results,
   with an exact domain, predicate, result, and non-extrapolation boundary.
7. **Interpretation boundary.** Record the few distinctions whose loss would
   cause a systematic misreading of the packet.

The numbering and section names may vary when the mathematics requires it.
The dependency structure matters more than matching a rigid template.

## Statement Test

Review every independently meaningful line or result block before retaining
it. Ask:

1. Are all nonstandard symbols defined in the packet or in this statement?
2. Are the hypotheses and domain recoverable without opening another file?
3. Does the statement give an equation, inequality, cardinality, quantified
   existence or nonexistence claim, equivalence, or exact scope boundary?
4. Is its result code only provenance, rather than missing context?
5. Is it important to the current theorem spine, an open interface, or a
   route that must remain closed?

Use these dispositions:

| Disposition | Use |
|---|---|
| **Keep** | The statement is already compact and self-contained. |
| **Define** | Add the minimal local notation or hypotheses needed to make it meaningful. |
| **Symbolize** | Replace context-dependent prose with a compact formula. |
| **Merge** | Retain the content inside a stronger adjacent statement or shared definition. |
| **Deduplicate** | Keep the result once at its natural place in the spine. |
| **Remove** | Omit diagnostic-only data, obsolete vocabulary, implementation history, superseded statements, or results with no lasting state value. |

When an important result points outside the packet, the default response is to
define or symbolize it—not to preserve an opaque label and not to remove it
merely to shorten the document.

## Compression Rules

- Use the maintained IA canonical symbol glossary. Introduce a local symbol
  only when it reduces total context and cannot be confused with an existing
  symbol; consult the frozen project glossary only to interpret inherited
  pre-canonical material.
- A formula should carry its own typed variables and hypotheses. A concise
  prose sentence may state scope or interpretation when that is shorter.
- Preserve full statements for the active theorem spine. Compress supporting
  variants only when the retained formula logically contains their reusable
  content.
- Compress negative history aggressively, but retain the actual failed
  implication, counterfamily or witness, and the boundary not refuted.
- Do not retain a census merely because it was performed. Retain it only if
  its exact outcome constrains interpretation of a live theorem or prevents a
  false inference.
- Do not copy proofs systematically. Include only the algebra needed to state
  the result and make its dependencies or scope intelligible; canonical proofs
  remain in results and proof files.
- Do not include computation plans, probe designs, artifact inventories,
  reproduction commands, research priorities, or agent instructions.
- Do not optimize for the shortest possible packet. Accuracy, mathematical
  continuity, and clarity take precedence over marginal token savings.

## Packet And Provenance Companion

Each current packet has a same-number provenance companion:

```text
ia-state-packet-NN.md
ia-state-provenance-NN.md
```

The packet contains the mathematical state. The companion contains canonical
source links, repository navigation, construction or revision boundaries,
audit links, and validation records. A canonical-sources section belongs in
the companion, not the packet body.

The companion is not required to understand or use the packet. It exists so a
repository maintainer can audit, update, or trace the compact statements.

## Updating A Packet

Create the next sequential packet after the current packet has been used in a
substantial theory push. Revisions made while evaluating an unused packet may
use a visible revision marker such as `v2` without changing its sequence
number.

For a new packet or substantial revision:

1. read the current packet, its predecessor, the canonical glossaries, and all
   result files governing the live theorem boundary;
2. construct a line-level disposition audit when the revision changes the
   compression strategy or imports a large earlier baseline;
3. reconcile every retained claim's notation, hypotheses, status, and scope
   against its canonical source;
4. preserve the complete current theorem spine and explicitly account for
   removed predecessor material;
5. move source navigation and construction history into the provenance
   companion;
6. verify equation-tag uniqueness, Markdown-fence balance, local notation,
   links, math formatting, and diff hygiene; and
7. update the folder and IA navigation pointers only when the packet is
   declared current.

The actual theory task remains separate. When using a packet, append or attach
a compact task prompt without editing the reusable packet body.

## Files

| File | Role |
|---|---|
| [`ia-state-packet-12.md`](./ia-state-packet-12.md) | Accepted current surgical corrigendum of Packet 11, adding the CTF top-entrance/top-coordinate connector without changing the theorem boundary. |
| [`ia-state-packet-12-baseline.md`](./ia-state-packet-12-baseline.md) | Frozen byte-identical copy of the accepted 7,246-line pre-refresh Packet 12 for post-build comparison; not a current handoff packet. |
| [`ia-state-provenance-12.md`](./ia-state-provenance-12.md) | Packet 12 immutable baseline, source trace, exact repair boundary, and validation record. |
| [`ia-state-packet-12-refresh-todo.md`](./ia-state-packet-12-refresh-todo.md) | Active staged plan for the post-SZA Packet 12 refresh, including bridge-local route disposition, SZA failed-route compression, cascade audit, and verification gates. |
| [`ia-state-packet-11.md`](./ia-state-packet-11.md) | Frozen exact packet used in the SZA theory round; formula-first theorem boundary through `APS-R1`--`APS-R24`, `SZA-R1`--`SZA-R5`, and finite `APS-E1`--`APS-E2`. |
| [`ia-state-provenance-11.md`](./ia-state-provenance-11.md) | Packet 11 immutable Packet 10 baseline, APS/SZA source boundaries, notation corrections, and validation record. |
| [`ia-state-packet-11-relevance-audit-2026-08-08.md`](./ia-state-packet-11-relevance-audit-2026-08-08.md) | Post-Direction-08 theorem-retention, commentary, open-interface, and insufficient-route disposition audit. |
| [`ia-state-packet-10.md`](./ia-state-packet-10.md) | Frozen exact packet actually supplied to the 2026-08-05 through 2026-08-08 APS theory round. |
| [`ia-state-provenance-10.md`](./ia-state-provenance-10.md) | Packet 10 construction and query-use provenance. |
| [`ia-state-packet-09.md`](./ia-state-packet-09.md) | Frozen pre-ladder packet and reference implementation of the target structure. |
| [`ia-state-provenance-09.md`](./ia-state-provenance-09.md) | Packet 09 canonical sources and repository-navigation companion. |
| [`ia-state-packet-09-disposition-audit.md`](./ia-state-packet-09-disposition-audit.md) | Line-by-line self-containment audit used to construct Packet 09 v2. |
| [`ia-state-packet-09-coverage-context-review-2026-08-01.md`](./ia-state-packet-09-coverage-context-review-2026-08-01.md) | Coverage/context review whose repairs produced Packet 09 v3; v4 adds the later SDP-R18f and SDN-R1--SDN-R8 boundary. |
| [`ia-state-packet-08.md`](./ia-state-packet-08.md) and [`ia-state-provenance-08.md`](./ia-state-provenance-08.md) | Frozen predecessor and provenance companion under the earlier construction model. |
| [`ia-state-packet-07.md`](./ia-state-packet-07.md) and [`ia-state-provenance-07.md`](./ia-state-provenance-07.md) | Frozen predecessor and provenance companion; retained unchanged because Packet 07 was used in a substantial GPT assessment. |
| [`ia-state-packet-06.md`](./ia-state-packet-06.md) and [`ia-state-provenance-06.md`](./ia-state-provenance-06.md) | Frozen prior packet and its construction provenance. |
| [`archive/pre-06-and-packet-06-process/`](./archive/pre-06-and-packet-06-process/) | Frozen earlier packets and Packet 06 process material. |
