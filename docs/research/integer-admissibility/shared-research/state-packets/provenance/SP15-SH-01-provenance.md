# SP15-SH-01 construction provenance

Date: 2026-09-15. Status: first mathematical draft and author scope check;
not independently reviewed, adopted, submitted or frozen.

Theory body: [SP15-SH-01](../drafts/SP15-SH-01.md).
This companion is construction evidence, not a theory attachment.

## Identity and intake boundary

The draft contains eight modules and 42 tagged exports. It stands alone:
there is no dependency on an unbuilt thrust or specialized packet. Whole-file
use is the supported draft assembly. Selecting modules requires transitive
dependency closure and a fresh symbol check.

The [collection source manifest](../../../state-packets/provenance/SP15-source-manifest.json)
pins twelve source files as read on 2026-09-15, including SP14, cumulative
Delta 02 and additive Delta 03. These are working-tree content hashes,
not a claim that all sources have the same publication date or review status.
The later GC source is included for its histogram definition alone.

The [collection crosswalk](../../../state-packets/provenance/SP15-claim-crosswalk.csv)
contains 42 selected-export records and 955 contiguous baseline input spans.
Every baseline line, including untagged prose and inherited open material,
belongs to a span. Those spans are an intake safety net, **not a completed
semantic result inventory**. They remain explicitly awaiting reconciliation;
a selected extract does not automatically dispose of an entire older display.

This is a first foundations build, not a complete lossless successor collection.
Later-result intake across every workspace, work-ledger/return reconciliation,
primary allocation of all remaining libraries, and inherited open/evidence
transfers remain incomplete. In particular, no claim is made that the 42
exports exhaust all material that could qualify as foundational. Existing
baseline attachments and every authoritative source remain available unchanged.

## Selected modules and ownership

| Module | Selected mathematical content | Primary source presentation | Direct prerequisites |
|---|---|---|---|
| SH-A | Row arithmetic; full/reduced determinants; affine words; rational/integer distinction | Canonical setup in SH | None |
| SH-B | Positive coprime legal bridge, necklace, ideal and semimodule dictionary | Canonical setup in SH; selected RR/DC and EIS/CC copies | A |
| SH-C | Exact mass, mechanical loss, injectivity, zero and minimal-phase definitions | EIS/CC, OAC/DC, SDP/DC and RR/DC; common setup copies in SH | A, B |
| SH-D | Inverse Knight unit, normalized endpoint, mass target and rotation | EIS/CC | A, B, C |
| SH-E | Physical/odd/mechanical transfer, cyclic obstruction, Green inverse, rational-state cofactor and envelope | Canonical setup; RR/DC; selected TRA/SR | A, B, C, D |
| SH-F | Support, height, histogram, coordinate order, coarea and layer identity | Shared notation; CBR/DX; GC/DX definition only | B, C |
| SH-G | Legal dyadic source, relative response, exact phase/denominator characterization | RR/DC | B, C, E |
| SH-H | Generic observation, saturation, reconstruction and soundness definitions | Certificate observation vocabulary/CC | B, C |

The suffixes such as `DC.RR` and `SR.TRA` in the crosswalk identify primary
family/workspace homes; they are reservations, not existing peer-module
release IDs. Primary source theorem IDs remain unchanged. TRA's complete
primary presentation stays assigned to SR; only its cofactor/state foundations
are selected here. A later peer packet must account for its full workspace
presentation, including these selected copies or explicit SH imports.

No consumer packet has yet adopted this draft. Intended consumers are DC,
DX, CC and SR; exact consumer imports will be recorded when they are built.

## Source and scope checks

Each `SH-selection:*` row records a displayed export, its source locus and
hash, domain, dependency set, primary home and foundational role. These IDs
identify selected occurrences; they do not rename source results. Surrounding
definitions, root conventions and nonimplications form part of the export's
scope and must travel with its module.

| Check | Resolution in this draft |
|---|---|
| Sign and gcd | Only SH-A uses the general signed/noncoprime row algebra. A3 follows by affine composition; A4's signed form follows from the same recurrence, positive numerator and gcd invariance. All later modules explicitly assume SH.B1. |
| Integer realization | Rational fixed points are not called integer cycles without full determinant divisibility. Parity follows from the integral recurrence. |
| Ideal coordinates | RR-C.3 simplifies to `[zt]_u+(h-1)u`; the semimodule complement is supplied explicitly from SP14 MW14.6d. No sheet ideal is inferred. |
| Frobenius mass | The strict coprime triangle is used. SH.C3 follows by substituting `a=U_t-h+1`, `b=u-t` in the positive mass. No noncoprime boundary cell is imported. |
| Mechanical nonzero phase | SDP-R18j's proof of the primitive ground-residue statement (SDP-R18j.3) explicitly makes the mechanical numerator a unit modulo D; this is not a census observation. |
| Endpoint coordinate | EIS-R6 supplies the unit mass conversion. Equality of raw and normalized phase fibers is preserved; their numerical residue values are not identified. The Bezout construction in D1 supplies existence/uniqueness rather than hiding it in a definition. |
| Transfer scope | RR-R1 supplies the exact image and positive inverse. The diagonal gauge is not claimed unimodular; the cokernel conclusion is restricted to the stated transfer. |
| TRA extraction | E5–E7 select S105's proof steps 1–3 and S105.1 only. Factor-multiplicity rejection S105.2 and the rest of TRA remain in primary SR scope. The source's bare `qquad` typo is rendered as mathematical spacing without changing the source. |
| Geometry | GC-R1's histogram is definition-only. CBR-R3.16 uses the cyclic z-boundary, not CBR-R3.8's linear Knight variation. The zero bridge satisfies F3 trivially; height is at most total positive rise. No asymptotic plateau or cycle-support floor is smuggled into the definitions. |
| Response | RR-R2–R3 and R8 are used for exact characterization. No source existence, universal descent or phase-fiber emptiness is inferred. |
| Observation | H1 specializes SP14's general carrier vocabulary to the full legal domain; H2 states a soundness definition. Neither asserts an actual rejecting predicate. |

Source aliases used only in crosswalk secondary loci refer to the corresponding
full entries in the collection manifest. In particular, C5 uses both EIS and
SDP; F1 uses the glossary and GC; B5 uses RR and the preserved baseline.

## Retention and presentation boundary

No obsolete-result removal, mathematical demotion, or compact limitation-family
subsumption is proposed in this draft. Thus it does not attempt to compress
the recent severe method limitations into a single generic impossibility claim.
Those families require their own primary packet accounting, with independently
useful positive exports retained alongside the exact model restrictions.

The larger canonical libraries, signed/sheet constructions, carry-polynomial
families, specific certificate models, TRA counterfamilies and later thrust
results are not represented by the selected foundational extracts. They have
not been declared obsolete or silently discharged. The baseline pending rows
must be reconciled before any claim of complete collection retention.

No numerical/probe outcome or empirical-result body is included. The numerical
constants in E7 and F3 are symbolic theorem bounds. No directions or open-task
segments have been created in the theory body. Existing directions have not
been edited as part of this build.

## Review and adoption boundary

The author checked the 42 displayed exports against the stated source loci,
including definitions and hypotheses in the surrounding text. This is not an
independent mathematical review or a claim of semantic completeness of the
whole source inventory. Independent review remains required before promotion
under the accepted packet rules; no external agent or handoff was launched.

Mechanical validation is recorded in the collection
[intake record](../../../state-packets/provenance/SP15-intake.md).
Packet hashes here are draft checkpoints only and must be refreshed after edits.

Validated draft SHA-256:
`508b74b77dfeec5610f6f4c02fbbd095bfaae24cd0ee9c77568476387728e22d`.

## Header cleanup after user review

The user reviewed the descent/completion body favorably and requested that
packet-level status and baseline sourcing live outside the mathematics. The same
editorial rule is applied to all five packet headers. Exact dependency identities
and theorem-level proved/conditional/falsified labels remain mathematical content.
The removed baseline and display-identity notes are recorded here: the four local
packets use SP14 and Deltas 02–03 only; retained display IDs preserve source
identities, and SH display IDs identify exports rather than new source theorems.
No mathematical statement or source selection changed. Hashes above and in the
assembly manifest now identify the cleaned draft bytes. Independent review and
adoption status otherwise remain as recorded.
