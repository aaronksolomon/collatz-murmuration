# IA State Packet 13 — Provenance And Construction Record

Date: 2026-08-20

Status: audited handoff draft paired with
[`ia-state-packet-13.md`](./ia-state-packet-13.md)

This companion records sources, cutoff logic, compression decisions, and
validation. It is not required to understand the mathematics in Packet 13.

## 1. Construction Boundary

Packet 13 is a major successor to frozen Packet 12.3. It is constructed from
three cumulative inputs and one post-cutoff survey:

1. [`ia-state-packet-12.3.md`](./ia-state-packet-12.3.md), frozen SHA-256
   `b7bf11875c992a4da99336817b23828240f356e9b1b87d97d043fb76ad3e5d87`;
2. [`2026-08-16-IA-SP12.3-theory-delta.md`](../prompts/2026-08-16-IA-SP12.3-theory-delta.md),
   SHA-256
   `5969c37638c71a39e0e6fbf62f66254681b5a680c4d619b8144f4b01765c82ed`;
3. [`ia-state-packet-13-build-note.md`](./ia-state-packet-13-build-note.md),
   SHA-256
   `f8ecac0618d1b91fbb0ee32f5afa1ce88ffc67b22f84a9ae171cc74f17393b0a`;
   and
4. the theorem-result survey through 2026-08-20.

The August 16 delta already packages

```math
\{\mathrm{TB\!-!R1{:}R7},
\mathrm{CCA\!-!R1{:}R14},
\mathrm{OAC\!-!R17{:}R18},
\mathrm{GES\!-!R6a},
\mathrm{XRS\!-!R1{:}R17}\},
```

including `XRS-R1a`. These ranges were not reconstructed from their work
ledgers. Their current relevance was evaluated from the packaged delta and
canonical result files.

The only post-delta theorem ranges found were:

```math
\mathrm{XRS\!-!R18},
\qquad
\mathrm{EIS\!-!R1{:}R15},
\qquad
\mathrm{RWZ\!-!R1{:}R28}.
```

No post-cutoff empirical-results file was found.

## 2. Source Identities At Draft Intake

The following hashes identify the live sources used for this draft. Because
EIS and RWZ are active workspaces, final packet freeze requires a fresh hash
check.

| Source | Draft-intake SHA-256 |
|---|---|
| [Cross-Row Structure results](../cross-row-structure/cross-row-structure-results.md) | `71d57d6901fb119041661e3098b0eec399b29a9499cfbb75c95b43e71446e66e` |
| [Endpoint Image results](../endpoint-image-tractability/endpoint-image-results.md) | `f74c68a5be6ad94c6f8bc57e4691fa8ddaa24b373532e07c05a349e19e1152f8` |
| [Root-Word Zero Exclusion results](../root-word-zero-exclusion/root-word-zero-exclusion-results.md) | `8ab52849c89f207643b4fa9dd51b5e977229e218cf1ca33fd76b2b3ac686941b` |
| [IA canonical symbol glossary](../ia-canonical-symbol-glossary.md) | `356f841a2f7be4f9d19a25075347b703a0d3750bb6a76199ee112284978c2ef5` |
| [Theory result index](../../theory-result-index.md) | `91f85b35c24de72fb7b69ddefcd832e2d03b55861e4812decb729e748ed7040f` |

The Packet-13 build map is
[`ia-state-packet-13-build-todo.md`](./ia-state-packet-13-build-todo.md).
The exhaustive result-range release gate is
[`ia-state-packet-13-scope-audit.md`](./ia-state-packet-13-scope-audit.md).

## 3. Packet-12.3 Reuse Audit

Packet 13 reuses mathematical content, not Packet-12.3 chronology.

| Packet-12.3 layer | Disposition in Packet 13 |
|---|---|
| Fast orientation and common positive endpoint | Kept and updated with EIS positive mass and the current RWZ rank floor. |
| Rows, words, legal bridges, masks, transfer, ideals, semimodules, and flat cores | Kept in compressed self-contained form. |
| Cyclic Smith form and additive factorization | Kept. |
| Legal lattice, exact rank count, coarea, complexity, cycle-scale, support, and singleton floors | Kept selectively. |
| Sign firewall and noncoprime faithful-sheet boundary | Kept, compressed, and explicitly separated from positive mass. |
| Common zero-fiber theorem | Kept as a central equivalence. |
| Canonical tower reconstruction, proper windows, parent gauges, local-adic compatibility | Combined into one closing noncompression statement. Individual reconstruction formulas removed. |
| Fourier sparsity, canonical-cube overlap, bounded-seam inversion, activity-capacity probes | Combined into mechanism boundaries; diagnostic panel details removed. |
| Weighted-ideal loss ladder and neutral descent | Replaced in the live spine by the exact EIS positive-mass coordinate and RWZ actual-filter theory; conditional descent scope retained. |
| AOP result-by-result layer | Reduced to the exact odd-state product, local-minimum floor, proper-first-hit solution lattice and budget, terminal-even branch, and the ballot-pressure stopping boundary. Obsolete optimizer/matching/window machinery is represented only by its exact closing boundary. |
| Old open-interface list | Replaced by full-$D$ endpoint, rank-four, second-zero/containment, exchange-lobe, signed, and noncoprime interfaces. |
| Promoted finite results | Singleton theorem certificate retained; mechanism panels compressed; superseded RWZ edge certificates moved to a closing line. |

No claim was removed merely because it was old. A predecessor claim was kept
when it remains part of the live dependency spine or an exact domain
firewall; otherwise its mathematical stopping boundary was retained in the
closing section or accounted for here.

The first compression pass was judged too aggressive during the release-gate
review. Packet 13 consequently restored the actual-orbit first-hit backbone,
conditional ER/MCC closure, the full canonical-reconstruction stopping
boundary, the developed Fourier/cube/charging limits, exact defect drift, and
the scoped ground-rung subclass restrictions. The scope audit gives the
tag-range crosswalk and the location of each restoration.

## 4. August-16 Delta Disposition

| Delta range | Packet-13 treatment |
|---|---|
| `TB-R1`--`TB-R7` | The endpoint enumerator and diagonal/off-diagonal distinction inform the tractability boundary. Apéry resultants and witness details are omitted because they do not enter the current strongest implication. |
| `CCA-R1`--`CCA-R8` | Catalan arithmetic already implicit in the legal-language dictionary is deduplicated. Auxiliary decoder and cofactor details are omitted. |
| `CCA-R9`--`CCA-R14` | Strict upper-record arithmetic and the displayed row are retained. Verified-basin state-window, cap-decoder, and $x<2^{75}$ details are removed from the live argument. |
| `OAC-R17`--`OAC-R18` | Positive mass, neutral rung descent, ballot containment, multiplier shift, and longest-common-prefix orientation are retained through EIS/RWZ. The exposed-rung numerical level is omitted. |
| `GES-R6a` | The exact nonneutral residue permutation remains part of the statement that approximate neutrality does not force the target; no standalone packet entry. |
| `XRS-R1`--`XRS-R11` | Fixed-core transport and cross-row route boundaries are represented only where needed by the retained fixed-ray capacity result. |
| `XRS-R12`--`XRS-R17` | Strict-record/Farey row typing survives where used by RWZ. State reconstruction and parent least-lift detail is omitted from the packet spine. |
| `XRS-R18` | Added as the retained fixed-Bézout-ray rational evaluation and moving-core capacity theorem. |

## 5. EIS Compression Audit

`EIS-R1`--`EIS-R15` are represented by seven live blocks:

1. canonical endpoint section (`EIS-R1`);
2. interval components (`EIS-R2`);
3. positive-mass coordinate (`EIS-R6`);
4. anchored polynomial and fixed-ray capacity (`EIS-R9`, `XRS-R18`);
5. target entropy-loss threshold (`EIS-R10`);
6. target-lobe and primitive-mass geometry (`EIS-R11`--`EIS-R12`); and
7. fixed-modulus rooted returns (`EIS-R14`).

The following are closing material rather than live packet entries:

- `EIS-R3` and `EIS-R8`: translation and unit-gauge blindness;
- `EIS-R4`--`EIS-R5` and `EIS-R13`: small-modulus saturation and nonrigidity;
- `EIS-R7`: positive-mass refinement nonuniqueness; and
- `EIS-R15`: ambient principal rectangles do not type actual truncated
  filters.

Secondary cube multiplicities, Boolean dimensions, refinement formulas, and
ambient-rectangle prefix consequences are omitted.

## 6. RWZ Compression And Supersession Audit

`RWZ-R1`--`RWZ-R28` are represented by six live blocks:

1. corrected actual-filter algebra (`RWZ-R6`--`RWZ-R7`, with definitions
   absorbed from `RWZ-R10`--`RWZ-R11`);
2. affine factor rigidity (`RWZ-R13`, `RWZ-R17`, `RWZ-R20`);
3. primitive-block contraction and low-rank exclusion
   (`RWZ-R21`--`RWZ-R23`);
4. canonical-root containment (`RWZ-R24`);
5. rank-four wrap-chain arithmetic (`RWZ-R25`--`RWZ-R26`); and
6. exchange-component zero-sums and dissociation
   (`RWZ-R27`--`RWZ-R28`).

The remaining ranges are treated as follows:

| Range | Disposition |
|---|---|
| `RWZ-R1` | Deduplicated into EIS canonical rotation and RWZ canonical-root containment. |
| `RWZ-R2`--`RWZ-R5` | Omitted except for the statement that local run/coarea language did not control the conditioned global legal language. |
| `RWZ-R8`--`RWZ-R9` | Superseded in the decoded full-zero cycle-facing scope by state-free `RWZ-R22`--`RWZ-R23`. |
| `RWZ-R10`--`RWZ-R12`, `RWZ-R14`--`RWZ-R15`, `RWZ-R18` | Intermediate decoder, two-cap, envelope, separation, and terminal formulas merged into the generalized actual-filter and primitive-block blocks. |
| `RWZ-R16`, `RWZ-R19` | Valid broader-domain finite certificates, but unnecessary for the live decoded full-zero $k\le2$ closure. Retained only as one closing `[CAP]` statement. |

The supersession claim is scoped. `RWZ-R22` does not exclude arbitrary neutral
filters over nonzero parent translation fibers, whereas the finite
certificates state necessary exclusions in a somewhat broader neutral-filter
domain. Packet 13 omits their details because they do not support its live
cycle-facing implication.

## 7. Packet Architecture

Packet 13 has ten sections:

1. fast orientation;
2. exact setting and dictionary;
3. viable inherited theorem spine;
4. endpoint and tractability layer;
5. displayed-row affine and neutral-filter layer;
6. rank-four and canonical-containment frontier;
7. exact open interfaces;
8. closed, superseded, and insufficient routes;
9. promoted finite retention; and
10. current mathematical endpoint.

The packet contains no repository paths, source inventories, work order,
probe design, or strategy recommendation. Those remain here or in workspace
ledgers and directions.

## 8. Validation Record

Draft checks completed:

- [x] Packet math-format check with `tools/repair_math.py --check`.
- [x] Packet and provenance filenames follow the state-packet convention.
- [x] Initial post-delta result-file survey.
- [x] Initial EIS/RWZ supersession and condensation audit.
- [x] Exhaustive Packet-12.3, August-delta, EIS, and RWZ result-range
  disposition audit.
- [x] Source-heading and theory-index coverage for `XRS-R18`,
  `EIS-R1`--`EIS-R15`, and `RWZ-R1`--`RWZ-R28`; RWZ proof-file coverage was
  also checked. EIS and XRS carry their derivations in their results files.
- [x] Legacy `CTF-R1`--`CTF-R19c` and related APS/SZA/SSR/SDP/SDN scope
  review, including live exports, conditional branches, relaxed
  countermodels, finite-family exclusions, and exact stopping boundaries.
- [x] Packet-local symbol audit and repair for residual rounding/classes,
  finite-set mass, shape spans, fixed-modulus transition matrices, actual-cap
  coordinates, charging capacity, and signed Knight-unit notation.
- [x] Every retained displayed equation checked against its canonical source;
  the audit repaired the missing $D>2^z-1$ affine-rigidity hypothesis.
- [x] All `91` Packet-13 equation tags are unique.
- [x] Markdown fences are balanced and all local links in the packet
  construction set resolve.
- [x] Math-format and trailing-whitespace checks pass.
- [x] Independent theorem-hypothesis audit completed, especially decoded-full-zero
  scope, fixed-$M$ uniformity, and noncoprime/sign firewalls.
- [x] All live-source hashes refreshed; the XRS, EIS, RWZ, glossary, and
  theory-index identities are unchanged from Section 2.

Still required only to declare Packet 13 frozen and current:

- [ ] freeze and record Packet-13 and provenance SHA-256 identities; and
- [ ] update state-packet navigation only after the packet is declared current.
