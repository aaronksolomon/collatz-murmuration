# Compact theory companion standard

Date: 2026-09-19. Status: user-adopted workspace workflow.

## September 21 transition

The maintainer retired routine state-packet maintenance. Results/proofs remain
authoritative; reviewed local compact companions and the theory index are the
maintained access layer. Connected theory reads them directly. Disconnected/API
inputs select needed compact statements and prerequisite definitions directly,
without creating another maintained packet layer.

Existing packets and their exact identities remain preserved fallback sources
where reviewed compact coverage is missing. Check their source compatibility and
review status before use; convert the needed claims on demand. No bulk conversion,
packet rebuild or collection-wide adoption is required. The packet compression
and semantic-review rules cited below still apply to declared compact coverage;
older descriptions of packet production below are superseded by this transition.

## Existing mathematical contract

Use the [packet-building rules](integer-admissibility/state-packets/reference/packet-build-rules.md)
as the compression contract: §2 for content boundaries, §3 for explicit
definitions/imports and self-containment, §4 for lossless accounting of the
declared coverage, §5 for complete limitation summaries, and §8 for semantic
review. These checks now begin at result production. Packet-family allocation
and collection-wide completeness remain packet concerns, not requirements to
rebuild all source theory whenever one result changes.

## Layers and authority

| Layer | Purpose |
|---|---|
| Results/proofs | Authoritative statements, full derivations and useful mathematical explanation. |
| Compact companion | Minimal usable statements with exact definitions, domains, hypotheses and statuses. |
| Packet | Coherent composition of reviewed compact modules with shared context and explicit versioned imports. |
| Focused prompt | A tailored target plus pertinent selections from packets and their prerequisites for use. |

Results/proofs remain authoritative under the [results standard](results-file-standard.md).
Companions export the same theorem identities; they introduce no new result
codes or duplicate index entries. A discrepancy is resolved against the source,
with any actual mathematical correction made there first.

## File and statement contract

Place `<stem>-compact.md` beside `<stem>-results.md` in the source `results/`
folder, or use a short matching stem for an established differently named file.
Include a source identity, declared covered IDs, common mathematical context,
and tagged statements in dependency order. Exact reviewed revisions/hashes and
change/review records belong in existing workspace provenance, outside the
reusable mathematical body.

For every covered result preserve its source result/equation IDs and reusable
subresults; status; objects and coordinate conventions; domains and quantifier
order; all hypotheses and parameter dependence; exact conclusions, strictness,
boundary cases and truth-critical limitations. State shared context once, and
carry its required portion whenever selecting a statement. Preserve sign/gcd
branches, rooting, integrality, uniformity and method-model restrictions.

The objective is minimum mathematical overhead with unchanged usable content.
Prefer exact operators, quantified formulas and meaningful reusable abstractions.
Canonical notation takes precedence over local shorthand. A new symbol should
compress a concept, not hide its assumptions. Keep indispensable scope prose
when notation alone would be ambiguous. Do not weaken conclusions, erase useful
weaker-hypothesis cases, or discard a counterfamily's positive exports to shorten
the file. Equivalent merged statements require a reviewed source/scope mapping.

Omit proofs, derivations, examples and motivation by default. Keep an explicit
construction when it is the result's mathematical witness/content; its proof
belongs in the source. Open research targets belong in directions/prompts;
any permitted conditional or falsified statement retains its exact status.
An unproved hypothesis must never become an asserted import through compression.

## Maintenance and review

Maintain a companion when creating or materially revising a result. Convert
older statements when needed for an actual handoff. Declare partial coverage
explicitly; losslessness applies to that declared set, without pretending it
covers the whole source. Do not create empty companions or bulk-convert archives.

Changing a covered source claim requires updating its companion and reviewing
the affected interface. Until then mark that export stale and do not assemble
it as current. Preserve already frozen packets/prompts; record their source
versions rather than silently changing historical bytes.

An independent reviewer compares each new/changed compact statement with its
authoritative source under the packet rules above. A separate review of the
assembled prompt checks relevance, correctness, compactness and self-containment
under [focused prompt rules §10](integer-admissibility/state-packets/reference/packet-build-rules.md#10-focused-prompt-building-and-review).
One independent reviewer may perform both reviews, reporting both verdicts.
The author's reread and tag/link checks do not substitute for semantic review.
Reuse concise workspace review records; do not add a report for every theorem.

This workflow changes production and selection, not mathematical status or
submission authorization. No historical packet becomes current, complete or
reviewed merely because its source now has a compact companion.
