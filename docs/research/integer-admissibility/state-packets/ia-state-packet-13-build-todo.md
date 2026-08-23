# IA State Packet 13 Build Map

Date: 2026-08-20

Status: active construction plan and theorem-intake map; not a state packet,
provenance companion, directions file, or mathematical result

This file starts the selective build of IA State Packet 13. IA Direction 12
remains the governing strategy. The packet itself will remain request-neutral;
priorities and construction decisions stay here and in its provenance
companion.

## 1. Fixed Build Baseline

Packet 13 begins from the following cumulative boundary, not from a fresh
survey of the whole repository.

| Layer | Canonical artifact | Fixed content | Build treatment |
|---|---|---|---|
| Frozen packet | [`ia-state-packet-12.3.md`](./ia-state-packet-12.3.md) | Theorem spine through `SZA-R22`, `SSR-R5`, and the selective AOP backbone through `AOP-R43` | Preserve as the predecessor baseline; audit only changed or removed packet statements. |
| Recent theory delta | [`2026-08-16-IA-SP12.3-theory-delta.md`](../prompts/2026-08-16-IA-SP12.3-theory-delta.md) | `TB-R1`--`TB-R7`, `CCA-R1`--`CCA-R14`, `OAC-R17`--`OAC-R18`, `GES-R6a`, and `XRS-R1`--`XRS-R17`, including `XRS-R1a` | Treat as already packaged intake. Validate imports and current status, but do not reconstruct these ranges from their workspaces. |
| Packet-13 repair note | [`ia-state-packet-13-build-note.md`](./ia-state-packet-13-build-note.md) | Missing full-cycle row bound, its proper-first-hit distinction, and the unconditional $z=u-1$ scope boundary | Import during the baseline repair pass. |
| Post-delta intake | Current result files dated after 2026-08-16 | `XRS-R18`, `EIS-R1`--`EIS-R15`, and `RWZ-R1`--`RWZ-R28` | Perform the selective disposition audit below. |

Frozen identities at build start:

| Artifact | SHA-256 |
|---|---|
| Packet 12.3 | `b7bf11875c992a4da99336817b23828240f356e9b1b87d97d043fb76ad3e5d87` |
| 2026-08-16 theory delta | `5969c37638c71a39e0e6fbf62f66254681b5a680c4d619b8144f4b01765c82ed` |
| Packet-13 build note | `f8ecac0618d1b91fbb0ee32f5afa1ce88ffc67b22f84a9ae171cc74f17393b0a` |

These hashes identify the starting inputs only. The live EIS and RWZ result
files are still active and must be hashed when the Packet-13 intake is frozen.

## 2. Initial Post-Delta Survey

The repository-wide result-file date survey found only three theoretical
result files changed or opened after the 2026-08-16 delta boundary:

| Workspace | New theorem range | Initial relevance to Packet 13 | Action |
|---|---|---|---|
| [Cross-Row Structure](../cross-row-structure/cross-row-structure-results.md) | `XRS-R18` with `XRS-R18a`--`XRS-R18c` | Live fixed-Bézout-ray capacity theorem; supplies the rational ray used by EIS | Keep as a compact new XRS delta. |
| [Endpoint Image Tractability](../endpoint-image-tractability/endpoint-image-results.md) | `EIS-R1`--`EIS-R15` | New endpoint/positive-mass dictionary, exact route limits, capacity bounds, and target-fiber structure | Selectively retain the live dictionary and full-$D$/growing-modulus interfaces; compress fixed-small-modulus consequences. |
| [Root-Word Zero Exclusion](../root-word-zero-exclusion/root-word-zero-exclusion-results.md) | `RWZ-R1`--`RWZ-R28` | New affine/filter theorem stack; closes decoded full-zero neutral-filter ranks $k\le3$ and exposes the rank-four and zero-poset frontiers | Build a selective non-obsolete RWZ delta; do not import all 28 results verbatim. |

No additional post-delta theorem range was found in TB, CCA, OAC, GES, or
AOP: their current relevant maxima are already in Packet 12.3 or the
2026-08-16 delta. No new promoted empirical-results file was found after the
same cutoff. Supporting EIS/RWZ computations remain outside the packet unless
an exact certificate is still needed by a retained theorem.

## 3. Retention Standard For The New Layers

Recent and proved is not sufficient for Packet 13. A result enters the live
theorem spine only if it defines an object used later, proves a current
strongest implication, supplies an irreplaceable hypothesis in that
implication, or states an exact tractability boundary needed to understand
the remaining open problem.

Everything else receives one of two treatments:

- **closing synthesis:** combine valid but weaker, superseded, or negative
  results into one exact route-boundary statement; or
- **provenance-only omission:** account for removal in the Packet-13
  provenance companion without putting the result in the packet body.

## 4. Condensed EIS Intake

### 4.1 Live EIS spine

The fifteen EIS results should become seven compact mathematical blocks, not
fifteen packet entries.

| Packet block | Source range | Retained content |
|---|---|---|
| Canonical endpoint section | `EIS-R1` | One legal root per primitive necklace, rotation law, and rooted/legal zero-count bridge; deduplicate against CRF/AOP. |
| Interval components | `EIS-R2` | Hasse-component assignment for ideal intervals and the signed-component collision decomposition required by the exchange frontier. |
| Positive-mass coordinate | `EIS-R6` | Integral cell mass, fixed target residue, endpoint equality, injective lift, and unique nonzero $D$-wrap. This is the central EIS-to-RWZ dictionary. |
| Anchored full-$D$ representation | `EIS-R9` plus `XRS-R18` | Target-anchored polynomial, fixed-ray rational evaluation, and the fixed-core/moving-core capacity boundary. |
| Required endpoint strength | `EIS-R10` | Exact entropy-loss threshold for a pointwise full-$D$ estimate; retain as an open-interface specification, not a work proposal. |
| Target-fiber and mass geometry | `EIS-R11`--`EIS-R12` | Meet/join-lobe identities, CRT intersection, primitive shape mass, macroscopic neutral-support floor, and bounded-motif exclusion. |
| Rooted return boundary | `EIS-R14` | Exact affine-return coefficient formula, fixed-$M$ mixing, rooted/legal zero integrality, and the explicit failure of present uniformity at growing $M=D$. |

### 4.2 EIS closing synthesis

Combine the remaining EIS results into a short closing subsection on what
endpoint tractability does not yet control.

| Source range | Compact retained boundary |
|---|---|
| `EIS-R3`, `EIS-R8` | Unanchored collision moments, entropy, Fourier magnitudes, support sizes, and unit gauges preserve too little information to identify the distinguished zero fiber. |
| `EIS-R4`--`EIS-R5`, `EIS-R13` | Small determinant divisors are saturated and highly nonrigid; CRT faces, convexity, and meet/join behavior at fixed small modulus do not control the full-$D$ target. |
| `EIS-R7` | Positive-mass support/cardinality is not canonical because exact connected refinements preserve mass. Retain only this noninvariance boundary. |
| `EIS-R15` | The ambient principal-rectangle formula does not apply to a truncated filter relative to a legal ideal. The corrected actual-filter theory begins at `RWZ-R6`. |

Omit secondary cube multiplicities, fixed-small-modulus Boolean dimensions,
individual refinement formulas, and ambient-rectangle prefix consequences
unless a retained statement needs their exact constants.

EIS packet endpoint: fixed small moduli and unanchored statistics are
tractable but noncoercive. The live problem is target-anchored, full-$D$,
growing-modulus control coupled to positive mass and actual ideal geometry.

## 5. Condensed RWZ Intake

### 5.1 Live RWZ spine

The twenty-eight RWZ results should become six dependency blocks.

| Packet block | Source range | Retained content |
|---|---|---|
| Correct actual-filter algebra | `RWZ-R6`--`RWZ-R7`, with only needed definitions from `RWZ-R10`--`RWZ-R11` | Truncated-filter mass, edge divisors, actual-cap collision, and primitive block normalization. Do not preserve the edge-by-edge decoder campaign as a separate layer. |
| Affine factor rigidity | `RWZ-R13`, `RWZ-R17`, `RWZ-R20` | Identity-prefix, multiplier-factor, and long-factor translation rigidity, merged into the chain supplying the run barrier. |
| Low-rank neutral-filter exclusion | `RWZ-R21`--`RWZ-R23` | Primitive-block contraction, last-cap run barrier, arbitrary-rank cap identity, and analytic exclusion of decoded full-zero neutral filters with $k\le3$. |
| Canonical containment firewall | `RWZ-R24` | Rotation collapse, canonical ballot containment, and the requirement of a second canonical zero necklace. |
| Rank-four arithmetic interface | `RWZ-R25`--`RWZ-R26` | Positive odd wrap-quotient chain, narrow cut corridors, and strict-record relative ordering; no absolute quotient bound or rank-four exclusion. |
| Exchange-poset interface | `RWZ-R27`--`RWZ-R28` | One-sided component zero-sum criterion, integer dissociation, subgroup compression, and the missing exchange-lobe upper bound. |

The packet may state a two-cap specialization while defining the generalized
primitive blocks, but it should not preserve `RWZ-R10`--`RWZ-R11` as a
separate historical phase when `RWZ-R23` contains the live multi-cap form.

### 5.2 RWZ closing synthesis

| Source range | Disposition | Compact closing treatment |
|---|---|---|
| `RWZ-R1` | Deduplicate | Absorb the adjacent-rotation zero identity into the EIS canonical-section/rooted-count block and the `RWZ-R24` rotation firewall. |
| `RWZ-R2`--`RWZ-R5` | Omit or one sentence | Local block injectivity, run/coarea floors, and first-surviving-row estimates do not control the conditioned global legal language and are not used by the live closure chain. |
| `RWZ-R8`--`RWZ-R9` | Superseded in the live cycle-facing scope | Verified-basin/state-size restrictions, including the $x\lesssim2^{75}$ scale, are replaced by the state-free analytic `RWZ-R22`--`RWZ-R23` route. |
| `RWZ-R10`--`RWZ-R12`, `RWZ-R14`--`RWZ-R15`, `RWZ-R18` | Merge into stronger blocks | Decoder, two-cap normal form, real envelope, separation, and terminal sieve are inputs or specializations of the retained actual-filter/multi-cap theory. Keep only formulas needed by stronger statements. |
| `RWZ-R16`, `RWZ-R19` | Provenance plus one closing line | The exact $r=22$ and $r=21$ certificates remain valid and cover a somewhat broader arbitrary-neutral-filter domain, but are unnecessary for decoded full-zero $k\le2$ closure after `RWZ-R22`. Omit schedules, tuple counts, and edge tables. |

One closing RWZ paragraph should preserve the historical correction and
supersession boundary:

> The ambient-staircase multiscale filter identity is false for truncated
> filters. The repaired actual-cap program first produced exact scalar and
> finite two-generator edge exclusions, but the later affine run barrier and
> primitive-block contraction analytically supersede that campaign for
> decoded full-zero filters with $k\le2$ and extend the exclusion to $k=3$.
> No state-size or verified-basin bound is used in the live conclusion.

### 5.3 RWZ endpoint to state exactly

On the displayed row, within a decoded full-zero parent/decoded legal-child
containment, a nonempty proper full-$D$ neutral upper filter must satisfy

```math
k\ge4.
```

This does **not** exclude the parent affine identity word, force a neutral
filter, force a second zero necklace, prove containment, exclude $k\ge4$, or
prove MCC. The surviving interfaces are:

1. **rank-four primitive realization:** reconcile the exact primitive block
   polynomials with the positive odd wrap-chain corridors and strict-record
   order;
2. **zero-fiber existence/cardinality:** rule out a singleton zero fiber or
   force a second canonical zero necklace;
3. **canonical containment:** convert two zero ideals into a one-sided
   exchange-component zero-sum;
4. **exchange-lobe coercivity:** add an upper bound on actual one-sided lobe
   mass strong enough to meet the `RWZ-R28` exponential/dissociation floors;
5. **full-$D$ anchored endpoint control:** obtain a growing-modulus or
   pointwise return estimate beyond fixed-$M$ equidistribution.

## 6. Proposed Packet-13 Architecture

The packet should be a selective consolidation, not Packet 12.3 followed by
three appended workspace summaries.

1. **Fast orientation and exact common setting.** Preserve the Packet-12.3
   problem statement, sign/domain split, and central endpoint/cycle
   equivalences. Add the corrected full-cycle row bound from the build note.
2. **Inherited theorem spine.** Import Packet 12.3 and the 2026-08-16 delta
   in dependency order, deduplicating repeated endpoint and word identities.
3. **Cross-row fixed-ray export.** Add only `XRS-R18` and its fixed-core versus
   moving-core capacity boundary.
4. **Endpoint image and positive mass.** Introduce the EIS dictionary,
   anchored/fixed-modulus tractable layer, and exact full-$D$ gaps.
5. **Affine/filter row exclusion.** Present the corrected RWZ cap algebra,
   affine rigidity, run barrier, and $k\le3$ exclusion without the obsolete
   state-bound detour.
6. **Rank-four and zero-poset frontier.** Present `RWZ-R24`--`RWZ-R28` as two
   linked but distinct surviving interfaces: primitive multi-cap realization
   and second-zero/canonical-containment coercivity.
7. **Unresolved interfaces.** State implications and missing estimates only;
   no work order or preferred route.
8. **Closed or insufficient routes.** Use combined EIS and RWZ closing
   syntheses rather than one entry per historical result. Retain the failed
   ambient-staircase substitution, multiscale scalar failure,
   state-bound-only limitations, rotation-collapse firewall, fixed-$M$
   nonuniformity, and relaxed rank-four noncoercivity only at their weakest
   exact boundaries.
9. **Promoted finite retention.** Retain only finite material still needed by
   a live theorem statement. Supporting EIS/RWZ probes and superseded edge
   certificates stay in workspace records.

## 7. Construction Checklist

### Phase A — Freeze and audit the intake

- [x] Locate and identify the Packet-12.3 recent theory delta.
- [x] Confirm the delta's exact result ranges and starting hash.
- [x] Survey result files dated after the delta cutoff.
- [x] Identify the only new theorem ranges: `XRS-R18`, `EIS-R1`--`EIS-R15`,
  and `RWZ-R1`--`RWZ-R28`.
- [x] Refresh current hashes for XRS, EIS, RWZ, the canonical glossary, and
  the theory result index after active edits settle.
- [x] Verify every retained result status against the current theory index
  and formal proof file.
- [x] Create a stable-tag/result-line Packet-12.3 disposition audit covering every
  predecessor section changed, merged, or removed.

### Phase B — Build compact theorem deltas

- [x] Convert `XRS-R18` into a self-contained compact import block.
- [x] Complete the EIS line-level Keep/Merge/Remove audit.
- [x] Complete the RWZ line-level Keep/Merge/Superseded/Remove audit.
- [x] Enforce the seven-block EIS and six-block RWZ content budgets unless a
  dependency audit proves that another standalone statement is necessary.
- [x] Reconcile EIS/RWZ notation against
  [`ia-canonical-symbol-glossary.md`](../ia-canonical-symbol-glossary.md).
- [x] Deduplicate EIS-R1/R6 identities against inherited CRF, SDP, OAC, and
  AOP statements.
- [x] Record exact dependency bridges from EIS to RWZ and from XRS-R18 to EIS.
- [x] Decide whether any superseded RWZ finite certificate needs a compact
  `[CAP]` retention line; default is omission from the live spine.

### Phase C — Draft Packet 13 and provenance

- [x] Create `ia-state-packet-13.md` only after the disposition audits are
  stable.
- [x] Keep the packet request-neutral and direction-agnostic.
- [x] Create `ia-state-provenance-13.md` with source hashes, cutoff logic,
  removed-predecessor accounting, and validation records.
- [x] Ensure the packet is self-contained without requiring Packet 12.3, the
  August 16 delta, repository access, or this planning file.
- [x] Keep construction history, paths, and hashes in provenance rather than
  the packet body.

### Phase D — Validation and handoff gate

- [x] Check stable result-code and equation-tag uniqueness.
- [x] Check Markdown fence balance, local links, math formatting, and trailing
  whitespace.
- [x] Run `tools/repair_math.py --check` on the two new packet files.
- [x] Perform an independent theorem-scope and notation audit.
- [x] Compare Packet 13 against Packet 12.3 plus both deltas and account for
  every material removal.
- [ ] Freeze final packet/provenance hashes.
- [ ] Update state-packet and IA navigation only when Packet 13 is declared
  current.

## 8. Non-Goals Of This Build Pass

- Do not create IA Direction 13 or revise IA Direction 12 merely because the
  packet exposes new frontiers.
- Do not update EIS or RWZ directions during packet construction.
- Do not launch new probes or import unpromoted probe outcomes.
- Do not make Packet 13 a chronological ledger or an exhaustive result index.
- Do not retain a theorem solely because it is recent; retain it only when it
  belongs to the live dependency spine, an exact open interface, or a route
  boundary that prevents a known false inference.
- Do not claim row closure: the strongest current displayed-row conclusion is
  the decoded full-zero neutral-filter rank floor $k\ge4$, not exclusion of
  the full affine zero or MCC.
