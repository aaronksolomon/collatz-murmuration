# IA State Packet 13 — Scope And Disposition Audit

Date: 2026-08-22

Status: active working scope audit for live WIP Packet 13.4; not a state
packet, directions file, or mathematical result

This audit answers one question: has every material statement removed from
frozen Packet 12.3 and its subsequent theorem intake either been preserved,
merged into a stronger statement, or left behind with an exact stopping
boundary that prevents accidental reuse? Packet 13 must not be declared
current or frozen until every row below has a final disposition.

## 1. Disposition Rules

The audit uses six dispositions.

| Code | Meaning | Packet-13 requirement |
|---|---|---|
| `KEEP` | Still a live dependency or exact domain firewall | State it self-containedly in the live spine. |
| `MERGE` | Still valid, but a later theorem contains the needed content | State the stronger theorem and preserve any narrower hypothesis or broader-domain distinction that survives. |
| `BOUNDARY` | The route is closed or presently noncoercive at an exact scope | Preserve the obstruction, counterexample class, or failed implication compactly in closing material. |
| `CAP` | Valid finite or numerical theorem whose live role has ended | Preserve only its exact domain and durable conclusion unless it remains a dependency. |
| `OPEN` | An unresolved implication has been reorganized | State the replacement interface and verify that it is logically equivalent or explicitly stronger/weaker. |
| `PROV` | No packet-body role remains | Account for it here and in provenance; retain the canonical source as the full record. |

`MERGE` and `BOUNDARY` are not deletion labels. A result is superseded only
inside the domain covered by the stronger theorem. Any broader source domain
is recorded explicitly.

## 2. Frozen Packet-12.3 Crosswalk

The ranges below partition all 163 stable tags in Packet 12.3. Subranges are
split wherever their disposition differs.

The sorted unique tag inventory used for this check has SHA-256
`c8b624ddae7f4dac32f0d5c649e760982caaeb8e780ecca824c5deafa745be6b`.
This is a validation fingerprint of the extracted tag list, not a new source
identity; Packet 12.3 itself remains identified by its frozen hash.

| Packet-12.3 tags | Content | Disposition | Packet-13 location or compact guard |
|---|---|---|---|
| `IA-SP12R-1.1`--`1.5` | endpoint and established-state orientation | `KEEP`/`MERGE` | Sections 1.1--1.3; updated by EIS/RWZ without weakening the sign or domain boundary. |
| `IA-SP12R-2.1`--`2.17` | rows, words, legal masks, transfer, ideals, semimodules, flat cores, boundary and sheet notation | `KEEP`/`MERGE` | Sections 2.1--2.5. Canonical reconstruction objects not needed later are defined only through their retained endpoint. |
| `IA-SP12R-3.1`--`3.10` | cyclic Smith form, legal lattice, coarea, complexity/cycle floors, sign firewall | `KEEP` | Sections 3.1--3.3. This includes `3.8a`--`3.8g` and `3.9a`--`3.9b`; only duplicate derivations are compressed. |
| `IA-SP12R-3.11`--`3.23` | positive noncoprime sheet layer | `KEEP`/`MERGE` | Section 3.3 and the separate open firewall in Section 7.5. Scalar reduced-row vanishing is still explicitly insufficient. |
| `IA-SP12R-4.1`--`4.7` | weighted obstruction walk and common zero-fiber equivalences | `KEEP` | Sections 2.3 and 3.4. Character orthogonality remains an identity, not an estimate. |
| `IA-SP12R-O1` | positive coprime zero exclusion | `OPEN` | Restated as `IA-SP13-O2` with primitive-word and nonzero legality hypotheses. |
| `IA-SP12R-5.1`--`5.6` | nearest-integer residual reconstruction | `BOUNDARY` | Section 8: every cokernel class has a canonical residual representative; reconstruction is not coercivity. |
| `IA-SP12R-5.7`--`5.8` | tower-cut order | `BOUNDARY` | Section 8: multiplication by $2^h$ preserves additive order because $D$ is odd. |
| `IA-SP12R-5.9`--`5.11` | proper-window holonomy | `BOUNDARY` | Section 8: every proper window at one root reduces to the same global holonomy. |
| `IA-SP12-C1` | clipped top-entrance indexing identity | `BOUNDARY` | Absorbed into the collision-state parity guard immediately below: the clipped collision entrance is even and cannot be the odd parent amplitude. |
| `IA-SP12R-5.12`--`5.13` | collision-state carry | `BOUNDARY` | Section 8: the proposed collision carry has even entrance parity, unlike a genuine odd parent amplitude. |
| `IA-SP12R-5.14`--`5.18` | one-level parent gauge | `BOUNDARY` | Section 8: parent integrality is equivalent to the original repayment condition. |
| `IA-SP12R-5.19`--`5.23` | finite local $2$-/$3$-adic compatibility | `BOUNDARY` | Section 8: compatible parent solutions exist at every finite depth. |
| `IA-SP12R-5.24` | exact noncompression synthesis | `BOUNDARY` | Section 8 preserves the combined theorem; individual reconstruction formulas remain in Packet 12.3. |
| `IA-SP12R-6.1`--`6.3` | sparse-support total variation and Fourier energy | `BOUNDARY` | Section 8 retains the target-blindness conclusion and its reason. |
| `IA-SP12R-6.4`--`6.8` | canonical-cube cancellation and complete-cover overlap | `BOUNDARY` | Section 8 retains exact local cancellation plus exponentially large mean overlap. |
| `IA-SP12R-6.9` | bounded-seam inversion panel | `CAP`/`BOUNDARY` | Section 9 records it as a finite mechanism boundary; no global inference is retained. |
| `IA-SP12R-6.10`--`6.12` | one-event activity capacity and census | `BOUNDARY` | `IA-SP13-N1` preserves the exact negative-capacity identity; diagnostic counts remain in Packet 12.3. |
| `IA-SP12R-6.13` | analytic nonclaim | `BOUNDARY` | Section 8 explicitly limits closure to ordinary mixing, complete-cover cube aggregation, bounded seams, and unit-capacity charging. |
| `IA-SP12R-7.1`--`7.6c` | positive weighted ideals, loss ladder, neutral deletion | `MERGE` | EIS positive mass and RWZ actual-filter algebra in Sections 2.4--2.5 and 5.2; conditional decoded-rung scope retained. |
| `IA-SP12R-7.7`--`7.10c` | exposure and first-crossing estimates | `BOUNDARY` | Section 8: $D+e$ with small $e>0$ does not imply $e=0$ or neutrality. |
| `IA-SP12R-7.11` | conditional ER/MCC closure | `KEEP`/`OPEN` | Restored as `IA-SP13-O4`; both antecedents remain explicitly unproved. |
| `IA-SP12R-7.12`--`7.15` | envelope and pseudo-orbit guards | `BOUNDARY` | `IA-SP13-N2` retains the exact defect drift; approximate neutrality is not iteration. |
| `IA-SP12R-7.16` | alternate-geometry boundary | `MERGE` | Sections 7.4 and 8 separate the valid descent architecture from its missing production theorem. |
| `IA-SP12.1R-AOP1`--`AOP2` | local-minimum floor and odd-state product | `KEEP` | Section 3.5 and `IA-SP13-5.1a`. |
| `IA-SP12.3R-AOP35`, `IA-SP12.2R-AOP20`, `IA-SP12.3R-AOP36`--`AOP37`, `IA-SP12.2R-AOP33` | proper-first-hit lattice, upper bound, budget, and all-even terminal branch | `KEEP`/`MERGE` | `IA-SP13-3.13`--`3.17`. |
| `IA-SP12.3R-AOP50`--`AOP54`, including `50a` and `53a` | ballot roots, strict-record completion, cylinder pressure | `MERGE` | Section 3.5 preserves the exact progression/record content and the pressure conclusion without the obsolete search chronology. |
| `IA-SP12.3R-AOP55` | AOP stopping boundary | `BOUNDARY` | Section 3.5: density and sublinear-window estimates do not bound the maximum residue gap. |
| `IA-SP12R-8.1`--`8.3` | common unresolved object and endpoint count | `OPEN`/`MERGE` | Sections 1.1, 3.4, and 7.1--7.2. |
| `IA-SP12R-O2`--`O4b` | positive zero, global language, Archimedean--arithmetic separator | `OPEN`/`MERGE` | Sections 7.1--7.2; EIS gives the current exact entropy-loss threshold. |
| `IA-SP12R-O5`, `O5a`, `O5b`, and `IA-SP12.3R-AOP56` | actual-orbit completion alternatives | `OPEN`/`BOUNDARY` | Section 3.5 retains the surviving first-hit debt; Sections 7.1 and 8 prevent treating numerical closeness as completion. |
| `IA-SP12R-8.4`--`8.5`, `O6a`--`O6b` | legal kernel-core construction/exclusion | `BOUNDARY`/`OPEN` | Sections 4.3, 7.2, and 8: fixed-core rational evaluation is exact, but a polynomial kernel is not automatically a legal core and moving cores escape the fixed-ray bound. |
| `IA-SP12R-8.6` | fixed-row novelty firewall | `KEEP`/`MERGE` | Section 5.1 retains strict-record row arithmetic while excluding verified-basin dependence from the live proof. |
| `IA-SP12R-8.7` | signed and noncoprime closure | `OPEN` | Section 7.5. |
| `IA-SP12R-9.1`--`9.6` | single obstruction, geometry gap, reconstruction and analytic limits | `BOUNDARY` | Consolidated in Section 8 with the specific failure mechanisms above. |
| `IA-SP12R-9.7`--`9.8` | promoted finite mechanism panels | `CAP` | Section 9 retains their status as mechanism boundaries, not general theorems. |
| `IA-SP12R-9.9` | singleton bridge theorem certificate | `KEEP`/`CAP` | Section 9 retains the full theorem-level certificate. |

This partition leaves no Packet-12.3 stable tag unclassified. Compression of
a formula into a boundary sentence is permitted only where the canonical
source remains frozen and the Packet-13 sentence states the failed inference.

## 3. August-16 Delta Crosswalk

| Delta range | Disposition | Exact reason retained in Packet 13 |
|---|---|---|
| `TB-R1` | `MERGE` | Exact endpoint enumeration is absorbed by the canonical endpoint/positive-mass section. |
| `TB-R2` | `PROV`/`BOUNDARY` | Irreducibility does not exclude a distinguished zero; it is not a live dependency. |
| `TB-R3` | `BOUNDARY` | A norm-lower-bound route is blocked by maximal legal ideals; size alone is not endpoint exclusion. |
| `TB-R4` | `BOUNDARY` | The interval kernel is nonlegal in general; unrestricted kernel elements cannot replace legal cores. |
| `TB-R5`--`TB-R7` | `BOUNDARY` | Apéry/resultant and off-diagonal identities do not force a diagonal target zero or legal containment. |
| `CCA-R1`--`CCA-R8` | `MERGE`/`PROV` | Rational-Catalan row arithmetic is in the legal dictionary; decoder/cofactor refinements have no independent current implication. |
| `CCA-R9` | `KEEP` | Strict upper-record arithmetic is used by `RWZ-R26` and retained in Sections 5.1 and 6.2. |
| `CCA-R10`--`CCA-R14` | `CAP`/`MERGE` | Their cap/decoder information remains valid, but state-window and $x<2^{75}$ consequences are not live; actual-cap and state-free RWZ theorems replace them in the decoded full-zero domain. |
| `OAC-R17` | `MERGE` | Positive mass and neutral-rung descent are absorbed by EIS/RWZ. |
| `OAC-R18` | `KEEP`/`MERGE` | Ballot containment, multiplier shift, LCP, and first-bit orientation survive in Sections 2.5 and 6.3. |
| `GES-R6a` | `BOUNDARY` | `IA-SP13-N2` keeps the exact nonneutral residue drift and the unit-permutation obstruction. |
| `XRS-R1`--`XRS-R5`, including `R1a` | `BOUNDARY`/`PROV` | General cross-row rigidity and transfer attempts do not provide the needed legal moving-core coercivity. |
| `XRS-R6`--`XRS-R11` | `MERGE`/`BOUNDARY` | Fixed legal-core transport is retained only through the exact fixed-ray interface; it does not control moving cores. |
| `XRS-R12`--`XRS-R17` | `MERGE` | Farey/record and parent-lift material is retained where required by displayed-row typing and the reconstruction boundary. |
| `XRS-R18` | `KEEP` | Section 4.3 states fixed-ray rational evaluation and the fixed-core/moving-core capacity split. |
| `XRS-R19` | `KEEP`/`BOUNDARY` | Section 4.9 states exact boundary-height channels for contiguous temporal blocks and preserves the non-temporal Farey seam gate. |

## 4. EIS-R1--R30 Crosswalk

| Result | Disposition | Packet-13 treatment |
|---|---|---|
| `EIS-R1` | `KEEP`/`MERGE` | Canonical necklace section, rotation law, and rooted/legal count in Sections 2.5 and 4.1. |
| `EIS-R2` | `KEEP` | Interval Hasse components and signed lobe decomposition in Sections 4.2 and 6.4. |
| `EIS-R3` | `BOUNDARY` | Unanchored fiber data is translation-blind; Section 8. |
| `EIS-R4` | `BOUNDARY` | Small-divisor cube saturation is noncoercive at full $D$; Section 8. |
| `EIS-R5` | `BOUNDARY` | CRT coverage weights do not single out the full-$D$ target; Section 8. |
| `EIS-R6` | `KEEP` | Positive integral mass, target residue, endpoint equality, injective lift, and nonzero wrap in Sections 2.4--2.5 and 4.1. |
| `EIS-R7` | `BOUNDARY` | Connected refinements preserve mass, so support/cardinality is not canonical; Section 8. |
| `EIS-R8` | `BOUNDARY` | Unit-gauge orbits do not identify zero; Section 8. |
| `EIS-R9` | `KEEP` | Target-anchored polynomial and fixed-ray separation; Section 4.3. |
| `EIS-R10` | `KEEP` | Exact target-specific entropy-loss threshold; Sections 4.4 and 7.2. |
| `EIS-R11` | `KEEP` | Meet/join, lobe, valuation, and CRT target-fiber identities; Sections 4.2 and 6.4. |
| `EIS-R12` | `KEEP` | Primitive shape mass and macroscopic neutral-support floors; Section 4.4. |
| `EIS-R13` | `BOUNDARY` | Fixed-small-modulus Boolean/convex target behavior is nonrigid; Section 8. |
| `EIS-R14` | `KEEP`/`BOUNDARY` | Exact affine-return formula and fixed-$M$ mixing retained with its nonuniformity at $M=D$; Section 4.5. |
| `EIS-R15` | `BOUNDARY` | Ambient rectangle mass is not actual truncated-filter mass; Section 8 and corrected RWZ algebra. |
| `EIS-R16` | `KEEP`/`BOUNDARY` | One-step singular obstruction and strict fixed-$M$ two-step hypocoercivity are stated in Section 4.5, with no growing-$M$ or fixed-weight consequence claimed. |
| `EIS-R17` | `KEEP` | The positive endpoint carry certificate, sign change, and derivative consequences are stated in Section 4.6. |
| `EIS-R18` | `KEEP`/`BOUNDARY` | The ambient Pascal kernel and confluent normal form are stated in Section 4.9; legal connectivity and positive legal confluence remain explicitly unproved. |
| `EIS-R19` | `KEEP` | The reverse-run jet and ending-zero target identity are stated in Section 4.6, with the full-depth-only limitation. |
| `EIS-R20` | `KEEP` | Prefix-cylinder capacity, weighted depth, target quotient pinning, and cylinder-local scope are stated in Section 4.7. |
| `EIS-R21` | `KEEP`/`BOUNDARY` | The exact distinct-replica threshold and random-code benchmark are stated in Section 4.7; target blindness and the absence of an actual moment bound are retained in Section 8. |
| `EIS-R22` | `KEEP` | First-critical uniqueness, critical-type count, forced triple, and their determinant-scale hypotheses are stated in Section 4.7. |
| `EIS-R23` | `KEEP`/`OPEN` | Injective critical matching, list-two interface, bi-adic congruences, genealogy, and absolute pinning condition are stated in Sections 4.8 and 7.2. |
| `EIS-R24` | `KEEP`/`BOUNDARY` | Rooted same-necklace detection, cyclic arcs, and the no-wrap pair condition are stated in Section 4.8 without claiming an estimate or legal realization. |
| `EIS-R25` | `KEEP`/`BOUNDARY` | The rooted inversion-rectangle numerator formula and pair/triple circuit consequences are stated in Section 4.9; the missing coordinate-correct legal rectification is explicit. |
| `EIS-R26` | `KEEP` | Section 4.6 states the rational carry decomposition, positive row kernel, exact cofactor denominator, and carry-integrality criterion. |
| `EIS-R27` | `KEEP`/`BOUNDARY` | Section 4.6 states pair-torsor blindness and jet/centered-core duality; Section 8 prevents reuse of pair differences as a zero-target identifier. |
| `EIS-R28` | `KEEP`/`OPEN` | Section 4.6 states the positive orbit-resolved carry, ambient current, rerooting transport, and exact arc denominator while preserving the missing canonical legal support transfer. |
| `EIS-R29` | `KEEP`/`OPEN` | Section 4.8 states capped same-fiber and uncapped zero-fiber genealogy, the pair budget, repaired four-case triple taxonomy, and the no-bit-suffix rule. |
| `EIS-R30` | `KEEP`/`OPEN` | Section 4.9 states signed canonical-Frobenius membership and the strict positive/$0/1$/filter/decoded hierarchy. |

All thirty results are therefore represented either by a live block or
by a specific impossibility/noninvariance statement. No EIS result is
declared false merely because its consequence is omitted.

## 5. RWZ-R1--R30 Crosswalk

| Result range | Disposition | Packet-13 treatment and scope guard |
|---|---|---|
| `RWZ-R1` | `MERGE` | Adjacent rotation is absorbed by EIS canonical rotation and the `RWZ-R24` firewall. |
| `RWZ-R2`--`RWZ-R5` | `BOUNDARY`/`PROV` | Backward blocks, low-height run/coarea floors, and local first-survivor estimates do not control the conditioned global legal language. |
| `RWZ-R6`--`RWZ-R7` | `KEEP` | Correct actual truncated-filter mass, edge divisors, collision, and decoded child; Section 5.2. |
| `RWZ-R8`--`RWZ-R9` | `CAP`/scoped `MERGE` | State-size and $x\lesssim2^{75}$ restrictions remain valid in their source domain but are not used; `RWZ-R22`--`R23` supersede them only for decoded full-zero cycle-facing filters. |
| `RWZ-R10`--`RWZ-R12` | `MERGE` | Actual-cap decoders, two-cap primitive form, and real envelopes supply definitions or special cases of Sections 5.2--5.4 and 6.1. |
| `RWZ-R13` | `KEEP` | Identity-prefix rigidity in Section 5.3. |
| `RWZ-R14`--`RWZ-R15` | `MERGE` | Two-cap envelope, separation, valuation, and terminal sieves are absorbed by the generalized primitive-block and jump-contraction statements. |
| `RWZ-R16` | `CAP` | Exact $r=22$ certificate remains valid over its broader neutral-filter domain; Section 8 records it without schedules. |
| `RWZ-R17` | `KEEP` | Proper multiplier-factor rigidity in Section 5.3. |
| `RWZ-R18` | `MERGE` | Terminal plateau and edge-21 analytic reductions are specializations of the live terminal/primitive machinery. |
| `RWZ-R19` | `CAP` | Exact $r=21$ certificate remains valid over its broader neutral-filter domain; Section 8 records it without schedules. |
| `RWZ-R20` | `KEEP` | Translation-repetition and long-factor rigidity supply the run barrier; Section 5.3. |
| `RWZ-R21` | `KEEP` | Primitive-block jump contraction; Sections 5.4 and 6.1. |
| `RWZ-R22` | `KEEP` | Decoded full-zero last-cap barrier and analytic $k\le2$ exclusion; Section 5.4. |
| `RWZ-R23` | `KEEP` | Multi-cap identity, one-run barrier, analytic $k=3$ exclusion, and $k\ge4$ floor; Sections 5.2--5.4. |
| `RWZ-R24` | `KEEP` | Canonical-root containment and rotation-collapse firewall; Section 6.3. |
| `RWZ-R25`--`RWZ-R26` | `KEEP` | Positive odd wrap chain, corridors, no-wrap obstruction, and strict-record order; Sections 6.1--6.2. |
| `RWZ-R27`--`RWZ-R28` | `KEEP` | Exchange zero-sum criterion, dissociation, subgroup compression, and lobe floors; Section 6.4. |
| `RWZ-R29` | `KEEP` | Mechanical envelope, rank-free entrance localization, first-cap bound, and displayed-row entrance certificate; Section 5.5. |
| `RWZ-R30` | `KEEP`/`OPEN` | Mechanical cap-run and contact recurrence, displayed $k\ge23$ floor, growing-family rank amplification, contact-state realization, and correlated-slack normal form; Sections 5.5--6.3 and 7.4. |

The key supersession boundary is asymmetric: the analytic $k\le3$ theorem is
stronger for decoded full-zero containment, while `RWZ-R16` and `RWZ-R19`
retain a broader arbitrary-neutral-filter scope. Packet 13 preserves both
facts and uses neither finite certificate in the live cycle-facing proof.

## 6. Legacy CTF And Reconstruction-Family Review

Packet 12.3 had already compressed the older Cap-Tower First-Return program.
The Packet-13 crosswalk would therefore be formally complete without listing
the underlying CTF codes, but that would leave too little information for a
future theory pass to distinguish the live lattice theorem from the closed
cap-tower architectures. The following grouped disposition covers the full
`CTF-R1`--`CTF-R19c` stack, including named lettered subresults.

| Legacy range | Disposition | Durable content or stopping boundary |
|---|---|---|
| `CTF-R1`--`CTF-R3c` | `MERGE`/`BOUNDARY` | Exact cap deletion, top-peel signs, first-return circuits, amplitude caps, and finite CRT windows are valid local structure. They neither force a full-$D$ neutral deletion nor exclude the global primitive legal zero fiber. |
| `CTF-R4` | `KEEP`/`MERGE` | Prefix-weighted noncoprime energy survives only inside the full-sheet noncoprime firewall in Sections 3.3 and 7.5. |
| `CTF-R5`--`CTF-R12a` | `BOUNDARY` | Digit walls, renormalization, class rotation, rerooting, face algebra, exchange holonomy, prefix decoders, canonical debt representatives, and finite space--scale codes reconstruct or transport the same cyclic obstruction. They do not supply a new coercive coordinate. |
| `CTF-R13`--`CTF-R13c` | `KEEP`/`MERGE` | The legal-profile lattice, covers, ideal dictionary, and rational-Catalan count remain live in Sections 2.2--2.4 and 3.1. Minimal-zero language remains conditional on actually supplying a zero ideal. |
| `CTF-R14`--`CTF-R14a` | `MERGE` | Scale-free cap calculus and sibling exchange are absorbed by EIS positive mass and RWZ actual-filter theory. A raw cap-class collision alone is not a neutral containment. |
| `CTF-R15`--`CTF-R16b` | `MERGE`/`BOUNDARY` | Odd-state normalization, coarea slack, standard-run gates, exceptional windows, and low-height rectangles contribute valid complexity and subclass restrictions. Their state- or branch-dependent hypotheses prevent unconditional row closure. |
| `CTF-R17`--`CTF-R17a` | `MERGE`/`BOUNDARY` | Complementary-source and shortest-arc pins remain local necessary conditions, now dominated in the decoded full-zero low-rank branch by RWZ's actual-cap/run-barrier chain. |
| `CTF-R17b`--`CTF-R17c` | `BOUNDARY`/`CAP` | The relaxed terminal-crossing countermodel shows the free-concatenation local data are noncoercive; the exact clumped-tile exclusion closes only its declared relaxed family. |
| `CTF-R18`--`CTF-R19a` | `MERGE`/`BOUNDARY` | Four-standard, coarea-ascent, zero-gap, sparse-descent, and one-defect theorems remain valid under their cycle-domain hypotheses. The two-defect formulas do not exclude rank two and no universal neutral-filter production follows. |
| `CTF-R19b` | `BOUNDARY` | Proper-quotient minimal atoms are unbounded, ruling out a bounded-quotient reduction of the general cap problem. |
| `CTF-R19c` | `BOUNDARY`/conditional | The rank-$41$ cap-flux reduction is conditional on the missing exposure/descent production step; it is represented by the open ER/MCC architecture, not as closure. |

The immediately related reconstruction families are also accounted for:

| Related source | Disposition | Packet-13 representation |
|---|---|---|
| `APS-R18`, `APS-R23` | `BOUNDARY` | One-level parent equivalence and the coupled parent-depth/seam normal form are included in the canonical-reconstruction guard. |
| `SZA-R1`, `R3`, `R7`, `R13` | `BOUNDARY` | Sparse support, local cube cancellation, and complete-cover redundancy appear in the developed Fourier boundary. |
| `SZA-R15`, `R17`, `R20`--`R22` | `BOUNDARY` | One holonomy, collision parity, parent-gauge collapse, and finite local-adic compatibility appear explicitly in Section 8. |
| `SSR-R1`--`SSR-R3` | `KEEP`/`MERGE` | Weighted masks, tower reconstruction, and the common zero-fiber theorem remain in Sections 2.2--2.3 and 3.4. |
| `SSR-R4`--`SSR-R5` | `BOUNDARY` | Tower cuts preserve obstruction order, and one-event-per-height charging has negative capacity; both are explicit in Section 8. |
| `SDP-R18` family and `SDN-R1`--`SDN-R8` | `KEEP`/`MERGE` | The legal lattice, common zero fiber, complexity/support floors, sign firewall, and full-sheet noncoprime boundary remain in Sections 3.1--3.4. |

No CTF-local notation is imported into Packet 13 merely by citing this audit.
The packet states the surviving mathematics in its current canonical symbols;
the full legacy formulas remain in the CTF results and theory index.

## 7. Symbol Self-Containment Review

The review found and repaired the following implicit imports:

1. $\operatorname{nint}$ and cokernel-class brackets are now typed at the
   residual definition;
2. $S_+$ is explicitly extended from ideals to finite cell sets, and
   $\rho_{\mathrm{mech}}$ is defined;
3. the two shape-span operators in the EIS mass bound are defined;
4. the fixed-modulus affine permutation matrices are typed and their matrix
   coefficient index is corrected;
5. $\operatorname{cap}_F$ and $t_{\mathrm{last}}(F)$ are defined before the
   RWZ block coordinates; and
6. the charging-boundary symbols $B(L)$ and $X$ are defined locally.
7. the inherited `RE-R2` triangular monodromy, unipotent translation, and
   branchwise gauge matrices are now typed in the exact dictionary; and
8. the critical-matching block distinguishes the proved dyadic LCP genealogy
   from the unproved ternary pair genealogy and joint valuation-tree problem.

Standard operations such as $\nu_p$, $[x]_D$, coefficient extraction
$[y^u]$, Hasse connected components, and longest common prefix retain their
ordinary mathematical meanings. All nonstandard persistent operators used by
the live conclusions now have local definitions.

## 8. Restorations Triggered By This Audit

The first compression draft was too aggressive. This review restored or
expanded the following material in Packet 13:

1. the exact AOP first-hit solution lattice, budget, proper-first-hit bound,
   terminal-even branch, and ballot-pressure stopping boundary;
2. the conditional ER/MCC closure architecture, with both hypotheses marked
   open;
3. the complete canonical-reconstruction stopping boundary: residual
   section, tower order, window holonomy, collision parity, parent-gauge
   equivalence, and finite local-adic compatibility;
4. the developed sparse-Fourier, cube-overlap, and unit-capacity charging
   limitations, including the exact negative-capacity identity;
5. the exact exposure/envelope/pseudo-orbit defect drift and its
   non-iteration consequence; and
6. the valid ground-rung subclass restrictions, separated from any claim of
   universal descent or completion.
7. the exact integral triangular-monodromy splitting formula omitted by the
   first compression; and
8. the exact last-one ternary genealogy, including its capped and uncapped
   hypotheses and its failure to reduce to bit-suffix or reverse-jet depth;
9. pair-carry translation blindness and the jet/centered-core redundancy; and
10. the signed legal-polynomial and temporal-channel gates without promoting
    either to a positive one-sided producer.

These restorations materially reduce the risk that a future handoff will
repeat a route whose exact obstruction had disappeared during condensation.

## 9. Remaining Freeze Gates

- [x] Every Packet-12.3 stable tag belongs to an explicit range above.
- [x] Every August-16 delta result belongs to an explicit range above.
- [x] Every `EIS-R1`--`EIS-R30` result has a live or boundary disposition.
- [x] Every `RWZ-R1`--`RWZ-R30` result has a live, merged, boundary, or `CAP`
  disposition.
- [x] Restored material is present in the Packet-13 body, not only here.
- [x] Verify every retained displayed formula against the current canonical
  results/proof files.
- [x] Perform an independent theorem-scope audit of Packet 13.
- [x] Refresh the working validation checkpoint after the hard-edge
  integration pass.
- [ ] Freeze and promote Packet 13.4 only after explicit user acceptance.

## 10. Formula And Independent Scope Verdict

The current packet pass compares the retained formula blocks directly with
the frozen Packet-12.3 baseline, the August-16 delta, `XRS-R18`,
`EIS-R1`--`R30`, `XRS-R19`, and `RWZ-R1`--`R30`, including the RWZ formal derivation. It
separately checks the decoded-full-zero hypotheses, fixed-$M$ versus growing-$M$
boundary, positive/sign/noncoprime firewalls, canonical-root containment, and
finite-certificate supersession scope.

Four compression defects were repaired in the packet:

1. the general affine-identity prefix theorem now retains both source
   hypotheses, including $D>2^z-1$;
2. the wrap-chain summary now states the full-$D$ neutral multi-cap domain
   explicitly and distinguishes arbitrary generator rank from the special
   rank-four order constraints without treating the latter as consequences
   of the rank floor alone; and
3. the opening inverse Knight-unit symbol is correctly typeset as $\alpha$.
4. the cyclic-multiscale EIS layer is restored with its target-specific,
   determinant-scale, ambient/legal, and nonexclusion boundaries explicit;
5. the rational carry torsor and cyclic carry section restore the absolute
   cofactor denominator erased by pair differences;
6. the exact ternary code replaces the earlier open-statistic guard, with
   capped/noncapped and tied-triple hypotheses explicit; and
7. signed legal-polynomial membership and temporal attainable channels are
   separated from the still-open positive one-sided and non-temporal gates.

The current hard-edge checkpoint is revalidated after every substantive edit;
its counts and working hash are recorded in the mutable Packet-13.4
provenance companion.

The current verdict is therefore: **live WIP Packet 13.4 contains the audited
hard-edge theorem delta and remains eligible for further review, but it has
not been promoted or frozen for use.** A final freeze audit must rerun the
scope, symbol, tag, link, and identity checks after the user declares the
packet ready.
