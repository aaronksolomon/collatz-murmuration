# IA State Packet 14 Formula Audit

**Date:** 2026-08-29
**Status:** Complete source-and-scope audit of the working Packet 14 formulas
**Audited packet:** `ia-sp14-modular-work.md`
**Role:** Construction provenance only; this file is not a state packet,
results file, proof file, or directions file.

## Audit Rule

The audit compares every retained `MW14.*` display against its canonical
source for domain, hypotheses, quantifier order, conclusion, and status. It
does not justify retaining a formula merely because the formula is correct;
the separate source-disposition audit in `ia-sp14-repair-todo.md` governs
relevance and compactness.

Disposition codes are:

| Code | Meaning |
|---|---|
| `D` | Definition or packet-local notation, checked for type and consistency. |
| `E` | Source-equivalent proved statement with no enlarged domain or weakened hypothesis. |
| `N` | Source-preserving normalization: equivalent notation, aggregation, or a strictly narrower/sufficient packet form. |
| `B` | Open, conditional, negative, or scope-boundary statement; not presented as a positive theorem import. |
| `R` | A defect was repaired during this audit; the accompanying code describes the final statement. |

Coverage is **279/279 retained display tags**. The former duplicate cyclic-
factor definition tagged `32h` and the process-only metadata display were
removed before the final count; the former prose-only `RWZ-R28` consequence
is now the exact formula (MW14.43).

## Source Snapshot

The hashes identify the exact source texts used for this pass. Paths are
relative to the integer-admissibility workspace.

| Alias | Canonical source | SHA-256 |
|---|---|---|
| `SP13.4` | `state-packets/ia-state-packet-13.4.md` | `dee14ce05ff9621cc8148d39ff7913b135e77b2f7837bc886dbf7ecb86bf1b40` |
| `IA-R1` | `canonical-results-consolidation/family-drafts/ia-r1-cyclic-transfer-and-obstruction-results.md` | `ff32ed9bf3c52f4b34ce526ca742ca9e0f7ff097f03e5613542e654b8397d634` |
| `EIS` | `endpoint-image-tractability/endpoint-image-results.md` | `6368c51c41e4b172fa380bae5c579ebdbd286111494566924618d4acc759cd3c` |
| `XRS` | `cross-row-structure/cross-row-structure-results.md` | `108b4197a7952eaaddf1687e8e047a004e401c62d2d5377223f1e1e33c7d2433` |
| `RWZ` | `root-word-zero-exclusion/root-word-zero-exclusion-results.md` | `0b620cd9c2d4b70e745ef64aaceb2e8e1cc5f8d7f34c51a3cbab4b873817c1dd` |
| `SZA` | `sparse-zero-avoidance/sparse-zero-avoidance-results.md` | `542cbdbb0ba17a7dce1c87799bd227b9b8211e4b6640ba5978753bbc552e69de` |
| `BHC` | `borel-hall-categorification/borel-hall-results.md` | `9bf524a119ad360098618f7c4a94a9b326d82b0c5cd37be10c60bab1853dcbe5` |
| `SSR` | `space-scale-rigidity/space-scale-rigidity-results.md` | `5f39298eff202029f73d045c3191d2282801babe7dbc479c05568b093663f450` |
| `AOP` | `actual-orbit-packing/actual-orbit-packing-results.md` | `f2b42779d9e66001029dba85a975ee42ce220fc31dde1cf70c81a566e1934fce` |
| `RE` | `resonant-extension/resonant-extension-results.md` | `e55bed6f7aef6d4f6d5ae6331beae78816cbaf611a370a4441799101b52c795f` |
| `RT` | `resonant-transfer/resonant-transfer-results.md` | `8bd3e44f66bccf71dd93ed9f71b0255be7dc64a92e0109d73a512890b7bf025d` |
| `OAC` | `order-apery-carry/order-apery-carry-results.md` | `e99a0f4a7de2c0ea4412dcf5107206f2273c80c4addc19b3f72fe09ee13fb80b` |
| `NDC` | `negative-determinant-cycles/negative-determinant-cycles-results.md` | `582c713d62a326e5e20c4a4f975e9622df7faf8cd01eac0a71af7e46d74db8a7` |
| `WU` | `wall-unification/wall-unification-results.md` | `41735a5311946598472c3fff231985fde27c9ec615cb1c14e808459d87e3392f` |
| `CBR` | `central-bridge/central-bridge-results.md` | `7e43370832ae4002bfabf8acdf445693f06c665e97cab3f423c17dbb41b4bd50` |
| `TB` | `tractability-boundary/tractability-boundary-results.md` | `8b361334fdea44ddc9333b81c1b6a9e34ecc52ce0551957e0c4f43b7e4782ed5` |
| `CCA` | `catalan-cofactor-avoidance/catalan-cofactor-avoidance-results.md` | `6d4c11793fb1175c5874b6b9c91d14cf3721b7efef99b870910376d0f26439df` |
| `CTF` | `cap-tower-first-return/cap-tower-first-return-results.md` | `6a089191a18aea59fe9b2013a5240cebf1d2300f61aeff734fa70617befe154a` |
| `SDP` | `signed-descent-polygon/signed-descent-polygon-results.md` | `1275fea4300d67d6a6c68a1437e1531529339ea9acb71af8737c3742fb7de42f` |
| `CRF` | `constrained-rho-families/constrained-rho-families-results.md` | `83afb003f6e15d64667b23f5bac5cab7b2ab05e3cb66baf578b0a0b6ac6794be` |
| `SDN` | `signed-descent-noncoprime/signed-descent-noncoprime-results.md` | `0805704d0edb53a0cb9598cf40da26c7b130f268cadc8a6beddd2b5a33eb2067` |

## Corrections Applied

| Final tag or site | Defect found | Final disposition |
|---|---|---|
| `MW14.27` | The temporal-composition union did not type the intermediate height. | `R/E`: restored `h_1` to the nonnegative-integer height domain. |
| `MW14.32d0` | The cyclic-factor count was displayed twice under different tags. | `R/D`: retained one definition and removed the duplicate. |
| `MW14.46` | The localized edit bound omitted the source interval conditions. | `R/E`: restored positive edit span, `1 <= ell < n`, and `s + ell - 1 <= n`. |
| `MW14.53` | The ambient Pascal-object parameters were not fully typed. | `R/D`: restored the integer/nonnegative domains and `u + a - b >= 0`. |
| `MW14.F1` | The packet added `M < D`, which the saturation theorem does not require. | `R/E`: removed the non-source restriction. |
| `MW14.F4` | The displayed-row edit exclusion did not state the word length and weight. | `R/E`: restored both composition hypotheses. |
| `MW14.O1` | The descent contract mixed universal and existential quantifiers without an implication. | `R/B`: restored the quantified implication. |
| `MW14.O3b` | The critical-matching implication read as all-row although its source is displayed-row. | `R/B`: made the displayed row an explicit hypothesis. |
| `MW14.O4` | The saturated-carrier contract omitted the modulus-size condition used by the decoder. | `R/B`: restored `2^b 3^c > m_mech(n,u)`. |
| `MW14.O5a` | The contained pair relied on prose for zero-pair typing. | `R/E`: typed both words in the canonical zero set. |
| `MW14.O6a` | Coprime legal-ideal notation was reused outside its defined domain. | `R/B`: stated the noncoprime target directly for primitive binary words. |
| OAC interface text | The packet called a strengthened conjunction the two source hypotheses. | `R/N/B`: labeled ER and MCC as compact sufficient open hypotheses. |

Here `<=`, `>=`, and `ell` in the prose table are plain-text renderings of the
corresponding mathematical relations and symbol; the packet retains the
typeset forms.

## Formula Crosswalk

Each tag below was inspected individually. A shared row means that the listed
formulas have the same source family and disposition; it does not assert that
they are one formula or mutually derivable.

### General setup and core

| Retained tags | Source locus | Disposition and finding |
|---|---|---|
| `MW14.1`, `MW14.2`, `MW14.3`, `MW14.4` | `SP13.4`; `IA-R1.0`, `IA-R1.7` | `D/E`; row domain, determinant, affine word map, and integral-cycle criterion agree with the source scope. |
| `MW14.5`, `MW14.6`, `MW14.6a`, `MW14.6d`, `MW14.6b`, `MW14.6c`, `MW14.7`, `MW14.7a`, `MW14.8`, `MW14.8a`, `MW14.9`, `MW14.9a`, `MW14.9b` | `SP13.4`; `CBR-R1`--`CBR-R3` | `D/N/E`; the legal bridge, ideal, word, zero fiber, and canonicalization dictionary is equivalent and remains in the positive coprime domain. |
| `MW14.10a`, `MW14.10b`, `MW14.10c`, `MW14.11`, `MW14.11a`, `MW14.12`, `MW14.13a`, `MW14.13`, `MW14.13b`, `MW14.13c`, `MW14.13d`, `MW14.14`, `MW14.14a`, `MW14.14b` | `IA-R1.7`; `EIS-R1`, `EIS-R6`, `EIS-R9`; `SP13.4` | `D/E/N`; endpoint, ideal-mass, carry, cofactor, and interval-poset presentations preserve their exact equivalences and types. |
| `MW14.C1`, `MW14.C2`, `MW14.C2a`, `MW14.C2b`, `MW14.C3`, `MW14.C4`, `MW14.C5` | `XRS-R22`--`XRS-R24`, `XRS-R30`--`XRS-R32`; `SZA-R23`; `BHC-R13` | `D/N/B`; carrier and rejection vocabulary is locally typed; rejection is explicitly a sufficient contract, not an imported theorem. |
| `MW14.C6`, `MW14.C7`, `MW14.C8`, `MW14.C9`, `MW14.C10`, `MW14.C11` | `NDC`; `SDP`; `SDN`; `SP13.4` | `D/E/B`; sign and gcd firewalls retain the source domains and do not export positive-sheet order arguments to signed or noncoprime sheets. |
| `MW14.15a`, `MW14.15b`, `MW14.15`, `MW14.15c` | `IA-R1.0`; `SP13.4` | `D/E`; Smith, cokernel, and exact legal-count statements agree with the canonical forms. |
| `MW14.15d`, `MW14.15e`, `MW14.15f`, `MW14.15g` | `CBR-R3`--`CBR-R5`; `SP13.4` | `E/N`; count, coarea, rise, and asymptotic plateau statements preserve their row and asymptotic hypotheses. |
| `MW14.15h` | `SDP-R18l` | `E`; only the strongest retained support floors are imported. |
| `MW14.15i` | `CRF-R45` | `E`; exact all-positive-row singleton exclusion, with no extension to arbitrary low support. |
| `MW14.16` | `IA-R1.7`; `EIS-R1`; `SP13.4` | `E/N`; equivalent positive zero-fiber presentations. |

### Endpoint Image Tractability

| Retained tags | Source locus | Disposition and finding |
|---|---|---|
| `MW14.18a`, `MW14.18`, `MW14.EIS0a`, `MW14.EIS0b` | `EIS-R1`; common EIS notation | `D/E`; rooted counts, rotation covariance, and Knight-unit relations preserve the stated modulus domains. |
| `MW14.19`, `MW14.19a`, `MW14.19b`, `MW14.19c` | `EIS-R6`, `EIS-R9` | `D/E/N`; legal-Pascal endpoint model and saturation are source-equivalent; the packet suppresses redundant derivations. |
| `MW14.20`, `MW14.21a`, `MW14.21` | `EIS-R22`--`EIS-R24` | `D/E`; prefix/suffix state and exact carry identities retain integer-state and cut hypotheses. |
| `MW14.22a`, `MW14.22b`, `MW14.22` | `EIS-R25`, `EIS-R26` | `D/E`; rational carry and pair-count identities retain their exact domains. |
| `MW14.23`, `MW14.24`, `MW14.24a`, `MW14.24c`, `MW14.24d`, `MW14.24e`, `MW14.24f` | `EIS-R27`--`EIS-R30` | `D/E/N/B`; pair blindness and signed realization are preserved as limitations, not zero-exclusion results. |
| `MW14.25`, `MW14.25a`, `MW14.25b`, `MW14.25c`, `MW14.25d`, `MW14.25e`, `MW14.25g`, `MW14.25h`, `MW14.25i`, `MW14.25j` | `EIS-R31`--`EIS-R34` | `D/E/N/B`; rooted-ball kernel, overlap, covariance, averages, and centered residuals retain the radius and no-wrap hypotheses and the pointwise nonclaim. |

### Cross-Row Structure

| Retained tags | Source locus | Disposition and finding |
|---|---|---|
| `MW14.26`, `MW14.27`, `MW14.27a` | `XRS-R19` | `D/R/E`; typed temporal channels and composition, with the intermediate-height repair recorded above. |
| `MW14.28` | `XRS-R20` | `E`; one-seam defect factorization retains the integer target and local affine-map definitions. |
| `MW14.28a0`, `MW14.28a`, `MW14.28b` | `XRS-R21` | `D/E/B`; exact two-phase trace lower bound and its non-closing interpretation. |
| `MW14.29a`, `MW14.29`, `MW14.29b`, `MW14.29c`, `MW14.30`, `MW14.31`, `MW14.X3` | `XRS-R22`, `XRS-R24` | `D/E/N/B`; physical-cut product, affine residues, exact correlation, cut invariance, and failure boundary preserve canonical-root scope. |
| `MW14.32` | `XRS-R23` | `E/N`; exact target-state reconstruction, with both source hypotheses restored. |
| `MW14.32a`, `MW14.32b`, `MW14.32b1`, `MW14.32c`, `MW14.32d`, `MW14.32d0`, `MW14.32i`, `MW14.32e`, `MW14.32f`, `MW14.32g`, `MW14.33`, `MW14.33a` | `RWZ-R31`; `XRS-R25`--`XRS-R29` common mechanical dictionary | `D/E/N`; one cyclic-factor definition is retained and all graph, clean-set, edit, and transport objects are typed before use. |
| `MW14.XRS25.0`, `MW14.XRS25.1`, `MW14.XRS25.2` | `XRS-R25` | `D/E`; the row constants and alignment implication remain explicitly displayed-row. |
| `MW14.XRS26.1`, `MW14.XRS26.2`, `MW14.XRS26.3`, `MW14.XRS26.4`, `MW14.XRS26.5`, `MW14.XRS26.6`, `MW14.XRS26.7`, `MW14.XRS26.8` | `XRS-R26` | `D/E/N`; graph component sizes, exact coverage, aggregate consequence, and witness boundary retain source scope; certificate enumeration is omitted. |
| `MW14.XRS27.1`, `MW14.XRS27.2`, `MW14.XRS27.3` | `XRS-R27` | `D/E`; transport cover and phase typing agree with the source. |
| `MW14.XRS28.1`, `MW14.XRS28.2` | `XRS-R28` | `D/E`; support enrichment and fixed-support fibers retain the declared legal domain. |
| `MW14.XRS29.1`, `MW14.XRS29.2`, `MW14.34`, `MW14.35`, `MW14.C5a`, `MW14.C5b`, `MW14.C5c` | `XRS-R29`, `XRS-R30` | `D/E/N`; completion, boundary-jet, and carrier definitions retain the source coordinate types. |
| `MW14.XRS30.1`, `MW14.XRS30.2`, `MW14.XRS30.3`, `MW14.XRS30.4` | `XRS-R30` | `E/N`; the mechanical multiplier notation is normalized to the common packet definition; modulus-size and displayed-row hypotheses are retained. |
| `MW14.XRS31.1`, `MW14.XRS31.2` | `XRS-R31` | `D/E/B`; completion-lattice connectivity is exact and explicitly non-closing. |
| `MW14.XRS32.1`, `MW14.XRS32.2`, `MW14.XRS32.3`, `MW14.XRS32.4`, `MW14.C5e`, `MW14.XRS32.5` | `XRS-R32` | `D/E/N/B`; exact decoder and same-carrier rigidity retain the large-modulus hypothesis and do not assert carrier-changing descent. |

### RWZ, SZA, BHC, SSR, and AOP

| Retained tags | Source locus | Disposition and finding |
|---|---|---|
| `MW14.38`, `MW14.39` | `RWZ-R1`--`RWZ-R3` | `D/E`; rooted rotation and temporal-past separation preserve integral-orbit scope. |
| `MW14.42` | `RWZ-R27` | `E/N`; canonical containment retains its exact antecedents. |
| `MW14.43` | `RWZ-R28.2`--`RWZ-R28.3` | `E/N`; integer dissociation and the exponential exchange-family floor replace the equivalent prose-only packet statement. |
| `MW14.44`, `MW14.45`, `MW14.46`, `MW14.47`, `MW14.48` | `RWZ-R30`--`RWZ-R33` | `D/R/E/N`; strongest rank floor, localized edit bound, mechanical-factor theorem, and absolute-phase constraint preserve the source domains after the recorded repair. |
| `MW14.49`, `MW14.50`, `MW14.50a`, `MW14.51`, `MW14.SZA0`, `MW14.SZA1`, `MW14.SZA2` | `SZA-R23` | `D/E/N/B`; the consolidated observation model, coverage charge, and information boundary replace superseded source presentations without strengthening the conclusion. |
| `MW14.53`, `MW14.54`, `MW14.55`, `MW14.BHC0`, `MW14.BHC1`, `MW14.BHC2`, `MW14.BHC2a`, `MW14.56` | `BHC-R1`--`BHC-R7` | `D/R/E`; affine-Borel Pascal objects, legal generators, Serre closure, and projections retain their field, weight, and `z > 1` hypotheses. |
| `MW14.BHC3`, `MW14.BHC4`, `MW14.BHC5`, `MW14.BHC6`, `MW14.57`, `MW14.58`, `MW14.BHC7`, `MW14.59`, `MW14.BHC8`, `MW14.BHC9` | `BHC-R8`--`BHC-R13` | `D/E/N/B`; phase lift, Hall closure, rank reconstruction, symmetry firewall, and incidence nonclaim preserve source status; the exceptional `(u,z)=(3,2)` case is explicit. |
| `MW14.SSR0`, `MW14.SSR1`, `MW14.SSR2`, `MW14.SSR3`, `MW14.SSR4`, `MW14.SSR4a`, `MW14.SSR4b`, `MW14.SSR5`, `MW14.SSR5a`, `MW14.SSR6`, `MW14.SSR7`, `MW14.SSR7a`, `MW14.SSR8` | `SSR-R1`--`SSR-R5` | `D/E/N/B`; tower, boundary, residual, mask-chain, reconstruction, and coarea formulas preserve their exact dependencies and reconstructive status. |
| `MW14.AOP1`, `MW14.AOP2`, `MW14.AOP3`, `MW14.AOP3a`, `MW14.AOP5`, `MW14.AOP5a`, `MW14.AOP6`, `MW14.AOP6a`, `MW14.AOP6b`, `MW14.AOP7`, `MW14.AOP7a`, `MW14.AOP8`, `MW14.AOP9`, `MW14.AOP9a`, `MW14.AOP10`, `MW14.AOP12` | `AOP-R1`--`AOP-R8`; `SP13.4` actual-orbit layer | `D/E/N`; spacing, product, first-hit lattice, budget, verified-basin hypothesis, error bound, and denominator floor retain actual-orbit scope; decimal expansions and superseded size certificates are omitted. |

### Retained older modules

| Retained tags | Source locus | Disposition and finding |
|---|---|---|
| `MW14.RE0`, `MW14.RE0a`, `MW14.RE1`, `MW14.RE2`, `MW14.RE2a` | `RE-R1`--`RE-R6` | `D/E/N/B`; exact sequence and quotient consequences are retained; representative-level information is not promoted to legal closure. |
| `MW14.RT1` | `RT-R2`--`RT-R6` | `E/N`; exact cyclic quotient statement with its typed sequence. |
| `MW14.OAC0`, `MW14.OAC0a`, `MW14.OAC1`, `MW14.OAC2`, `MW14.OAC3`, `MW14.OAC4`, `MW14.OAC4a`, `MW14.OAC5` | `OAC-R1`--`OAC-R6` | `D/E/N/B`; rung/exposure data are typed; ER and MCC are a stronger compact sufficient conjunction, explicitly open, rather than an asserted equivalent restatement of the source disjunction. |
| `MW14.CTF1` | `CTF-R5`--`CTF-R8` | `E/N/B`; retained cap obstruction has its source hypotheses and remains non-closing. |
| `MW14.NDC0`, `MW14.NDC1`, `MW14.NDC1a`, `MW14.NDC2`, `MW14.NDC2a`, `MW14.NDC2b`, `MW14.NDC2c` | `NDC-R1`--`NDC-R12`; `SDP-R18` | `D/E/N/B`; negative determinant gauge and low-descent classification remain signed-sheet statements. |
| `MW14.WU1`, `MW14.WU1a`, `MW14.WU1b`, `MW14.WU2` | `WU-R1`--`WU-R5` | `D/E/N`; lift/carry theorem retains the exact `n >= 505` hypothesis as theorem scope, not as a heuristic numerical bound. |
| `MW14.RBN0`, `MW14.RBN1` | `CRF-R45` and constrained-family dictionary | `D/E`; reciprocal-cut/singleton statement remains exactly the certified all-positive-row family. |
| `MW14.CBR0`, `MW14.CBR1`, `MW14.CBR1a` | `CBR-R3`--`CBR-R5` | `D/E/N`; coarea and plateau notation is equivalent to the source, including the asymptotic scope. |
| `MW14.TB0`, `MW14.TB1`, `MW14.TB1a` | `TB-R1`--`TB-R4` | `D/E/N/B`; enumerator and tractability boundary retain finite-domain and non-extrapolation conditions. |
| `MW14.CCA1` | `CCA-R1` | `E`; exact `z=u-1` family exclusion only. |

### Failed-route and scope register

| Retained tags | Source locus | Disposition and finding |
|---|---|---|
| `MW14.F1`, `MW14.F2`, `MW14.F3` | `EIS-R6`, `EIS-R22`--`EIS-R30`; `XRS-R20`--`XRS-R24` | `R/E/N/B`; exact small-modulus, pair-carry, and recut facts are retained only with their non-closing boundary. |
| `MW14.F4`, `MW14.F4a`, `MW14.F5`, `MW14.F5a`, `MW14.F6`, `MW14.F7` | `XRS-R25`--`XRS-R29`; `RWZ-R31`--`RWZ-R33`; `SZA-R23` | `R/E/N/B`; edit-span, phase-blind cardinality, transport, legality, and factorization limitations preserve all-row versus displayed-row scope. |
| `MW14.F8`, `MW14.F9`, `MW14.F10`, `MW14.F11` | `XRS-R30`--`XRS-R32`; `SSR-R4`--`SSR-R5` | `E/N/B`; saturated decoding, completion connectivity, same-carrier rigidity, and full-state reconstruction are recorded as reconstructive boundaries. |
| `MW14.F12`, `MW14.F13`, `MW14.F14`, `MW14.F15` | `EIS-R1`, `EIS-R29`, `EIS-R34`; all restricted-family sources | `D/E/N/B`; rotation multiplicity, ambient signed realization, target averages, and finite-scope non-extrapolation are not presented as closure theorems. |

### Current open interfaces

| Retained tags | Source locus | Disposition and finding |
|---|---|---|
| `MW14.O0` | Central IA target; `SP13.4` | `B`; positive coprime zero exclusion is visibly open. |
| `MW14.O1` | `XRS-R32` boundary; RWZ descent interface | `R/B`; carrier-changing neutral descent is a well-formed open implication. |
| `MW14.O2`, `MW14.O2a`, `MW14.O2b` | `OAC`; `IA-R1.7`; absolute-carry interface | `D/E/B`; exact carry detection is separated from the open positive legal rectification. |
| `MW14.O3`, `MW14.O3a`, `MW14.O3b` | `XRS-R25`--`XRS-R29`; `RWZ-R33` | `D/R/B`; critical cyclic matching and absolute phase remain open, with displayed-row scope explicit where required. |
| `MW14.O4` | `XRS-R30`--`XRS-R32` | `R/B`; saturated boundary rejection retains the required modulus-size hypothesis and is explicitly open. |
| `MW14.O5`, `MW14.O5a` | `RWZ-R27`, `RWZ-R28`; containment route | `R/E/B`; second-zero and ballot-containment implications are open, while exchange mass is proved only for a supplied contained zero pair. |
| `MW14.O6`, `MW14.O6a` | `NDC`; `SDP`; `SDN`; sign/gcd firewalls | `R/B`; signed all-rank and positive noncoprime closure are separate open statements in their native languages. |
| `MW14.O7` | `BHC-R13` boundary | `B`; enriched incidence is a sufficient open contract, not supplied by the standard categorical objects. |
| `MW14.O8`, `MW14.O8a` | `EIS-R31`--`EIS-R34` | `D/B`; rooted-ball pointwise residual control is separated from proved target-average identities. |

## Final Finding

After the repairs above, the audit found no retained proved formula with a
dropped source hypothesis, enlarged domain, reversed quantifier, or upgraded
truth status. Normalizations retained in the packet are either logically
equivalent, strictly narrower, or explicitly only sufficient. No additional
formula family is needed for source completeness, and the audit introduces no
new theorem content into the packet.
