# SP15-DC-03 provenance

Date: 2026-09-15. Compressed review draft; not adopted or sent.
[Draft](../drafts/SP15-DC-03.md); supply with **SP15-SH-01**.
[Revision 02](../drafts/SP15-DC-02.md) is byte-preserved.

Discussion was omitted or reduced to necessary mathematical statements and
scope. [Discussion audit](../../../state-packets/provenance/SP15-discussion-audit.json)
records every original block and replacement. All predecessor display tags
remain except the explicitly approved GC-R6a.1 exclusion in DX.
DX also adds symbolic GC-R6b/R7 with source derivations; no probe was run.
No other exclusion candidate was removed.

[Selection review](../../../state-packets/planning/SP15-removal-candidates.md),
[claim crosswalk](../../../state-packets/provenance/SP15-claim-crosswalk.csv), and
[assembly checkpoint](../../../state-packets/provenance/SP15-compressed-assemblies.json)
record selection, occurrences and source versions. Earlier source manifests
remain historical pins; the new GC source hash is in this checkpoint.
The 2026-09-17 correctness review and repairs are recorded below. Baseline
crosswalk reconciliation remains pending; this review does not certify complete
semantic retention of the predecessor collection.

SHA-256: `95f81f6629adee6b23c523c8d7aa7c94e4d4cf935d50720de51c8fbe8cd60b49`.

## Correctness review and repairs — 2026-09-17

The review checked this packet and its required shared attachment against
source statements and derivations. No algebraic error was identified in the
42 shared exports. The shared attachment and predecessor drafts are unchanged.

Local repairs supply the full-row Frobenius pair dictionary (SDP-R18e and
SDN-R1a), define rooted mechanical loss using SH-A's general word arithmetic,
and give the filter-generator endpoint formula (SDP-R18d/SDN-R2.5).
Distinct sheet coordinates remain distinct even when their scalar gap values
agree. Three malformed spacing commands and one bare spacing token were fixed.

The OAC-R16 first-step scope gap was inherited from the source. With user
authorization, both the source statement/proof and this draft now attach
OAC-R13's cycle-facing hypotheses to the exclusion of an exact unit return
on the first step. The general defect-walk identities retain their scope.
The source work ledger records Entry 21, and the theory-result index agrees.

The assembly checkpoint records the pre-repair packet hash and the corrected
source hash. Earlier intake hashes, extraction records, and crosswalk rows
remain historical source pins; this amendment records the changed first-step
hypothesis. No existing display tag was removed or renamed. Static checks
verify display-tag retention, balanced math markup, repaired spacing, and
matching current assembly hashes. No research probe or test suite was run.
