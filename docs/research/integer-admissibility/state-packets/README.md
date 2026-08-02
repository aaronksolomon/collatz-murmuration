# Integer-Admissibility State Packets

This folder contains reusable, standalone state captures. A state packet
supplies the verified mathematical state needed for a broad theory pass; it
does not supply the request for that pass. The state is not limited to the
active research edge: it includes established negative results, closed-route
certificates, and bounded empirical knowledge that materially shapes what is
known about the domain.

## State-Packet Contract

Each current packet should be:

- **self-contained:** all notation, hypotheses, imported theorems, finite
  domains, and scope boundaries needed by the reader are embedded;
- **request-neutral:** it contains no requested deliverable, preferred next
  theorem, work order, or instructions to the theory agent;
- **agnostic:** it records what is established and what known mechanisms do
  not establish, without asking the reader to preserve the repository's
  current research architecture;
- **historically decision-complete:** it retains proved obstructions,
  falsified or closed routes, and scope-exact empirical results when their
  omission could cause a reader to repeat a known failure or misread the
  domain; implementation history and obsolete vocabulary remain outside;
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
- **precision-disciplined:** approximate decimals are rounded to at most eight
  places; exact integers and rational values are preferred, certified
  enclosures may be widened outward to eight places, and lower-precision
  source summaries are not zero-padded;
- **proportionate in empirical detail:** a primarily negative,
  search-space-shaping, or otherwise simple empirical or computer-assisted
  result may use a summary-only presentation of exactly three prose
  sentences: status plus exact domain and method; headline statistics plus at
  most one indispensable case; and the resulting exclusion together with its
  non-extrapolation boundary. Such a summary remains self-contained and
  retains its result label, but omits tables, auxiliary definitions,
  implementation detail, and secondary cases;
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
| [`ia-state-packet-09.md`](./ia-state-packet-09.md) | Current experimental task-neutral research-state packet through `SDP-R18b`. It uses a formula-first, dependency-ordered presentation while retaining the inherited IA/CTF/NDC theorem baseline, finite evidence, and scope-limited closed routes; it intentionally has no separate provenance companion. |
| [`ia-state-packet-08.md`](./ia-state-packet-08.md) | Frozen predecessor. It preserves Packet 07's complete state and adds the explicit CTF-R5a canonical-depth collapse and decorated-$011$ negative disposition needed to prevent a local affine countermodel from being read as an integral excursion. |
| [`ia-state-provenance-08.md`](./ia-state-provenance-08.md) | Packet 08's narrow corrective delta, source reconciliation, and validation record. |
| [`ia-state-packet-07.md`](./ia-state-packet-07.md) and [`ia-state-provenance-07.md`](./ia-state-provenance-07.md) | Frozen predecessor and provenance companion; retained unchanged because Packet 07 was used in a substantial GPT assessment. |
| [`ia-state-packet-06.md`](./ia-state-packet-06.md) and [`ia-state-provenance-06.md`](./ia-state-provenance-06.md) | Frozen prior packet and its construction provenance; retained unchanged because Packet 06 was already used in substantial theory work. |
| [`archive/pre-06-and-packet-06-process/`](./archive/pre-06-and-packet-06-process/) | Frozen predecessor packets and completed Packet 06 construction/audit provenance. |

## Updating A State Packet

Create a new sequential packet rather than rewriting a packet already used in
a substantial theory push.  Before declaring the new packet current:

1. reconcile every named claim against its canonical results or proof file;
2. import empirical findings only with their exact finite domain and boundary;
3. remove superseded interpretations while retaining still-valid results,
   closed-route certificates, and domain-shaping negative evidence;
4. distinguish class-level equivalence from representative-level information;
5. remove repository provenance, work priorities, conjectural debt lists, and
   agent instructions from the packet body;
6. verify project notation, equation tags, Markdown fences, and internal
   consistency.

Repository provenance and update rationale belong in a provenance companion,
repository ledger, results file, index, or commit history—not in the
standalone packet. Historical vocabulary and population genealogy also belong
outside the live state unless they are required to state a retained result or
to make a closed-route boundary independently intelligible.
