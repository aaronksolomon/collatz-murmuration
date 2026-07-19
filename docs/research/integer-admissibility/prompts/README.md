# Integer-Admissibility State-Packet Templates

This folder contains reusable, standalone state packets for external theory
agents.  A state packet supplies the verified mathematical state needed for a
broad theory pass; it does not supply the request for that pass.

## Template Contract

Each current template should be:

- **self-contained:** all notation, hypotheses, imported theorems, finite
  domains, and scope boundaries needed by the reader are embedded;
- **request-neutral:** it contains no requested deliverable, preferred next
  theorem, work order, or instructions to the theory agent;
- **agnostic:** it records what is established and what known mechanisms do
  not establish, without asking the reader to preserve the repository's
  current research architecture;
- **status-disciplined:** proved, imported, conditional, finite empirical,
  open, and negative statements are visibly distinguished;
- **result-addressable:** a display linked to a canonical result uses that
  result identifier in its equation tag; definitions or synthesis displays
  not owned by one result may use section-decimal tags;
- **scope-exact:** finite results state their full population and make no
  extrapolation beyond it;
- **internally consumable:** the theory agent is not expected to inspect
  repository paths, raw artifacts, prior packets, or prior conversation.

The actual theory task should be supplied separately when the packet is sent
to an agent.  Keeping state and request separate allows the same verified
packet to support independent synthesis, proof review, counterexample search,
or critique without silently leading the response.

## Files

| File | Role |
|---|---|
| [`ia-result-state-packet.md`](./ia-result-state-packet.md) | Current preferred packet.  It reflects the resonant-extension reorganization, WU-R19--WU-R20, RBN-R1--RBN-R5, and the current finite prime-local state. |
| [`ia-state-prompt-template.md`](./ia-state-prompt-template.md) | Legacy first packet retained as historical provenance.  It contains earlier organization and should not be used as the default current state. |

## Updating A Template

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

Repository provenance and update rationale belong in repository ledgers,
results files, indexes, or commit history—not in the standalone packet.
