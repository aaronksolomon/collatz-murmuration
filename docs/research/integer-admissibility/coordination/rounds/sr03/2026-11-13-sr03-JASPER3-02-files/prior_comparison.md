# JASPER3/02 — Prior comparison for a terminal minimum filter

Date: 2026-11-14 UTC. Scoped comparison by the internal `prior_audit` helper under JASPER3. The parent published the direction at `004187898b3c8e6e53973c503ee7d40aba7acc62`. This helper claims no reserved SR03 identity. JASPER3/01 is frozen and was not edited.

**Comparison verdict.** The condition that a low endpoint's next odd successor cannot fall below the same global minimum is already contained in prior work. It is explicit in the previously reviewed minimum-compatible carrier of QUARTZ2/04, and the earlier band proofs already cover both possible kinds of outgoing transition. AOP-R44 supplies the exact forced-outgoing-valuation/CRT framework. The inspected SRBC shared-image count does not use this terminal restriction in its displayed finite capacity estimate. Consequently, a proved refinement of that estimate can be described as a terminal-filtered projection of existing native minimum conditions. It should not be described as a new arithmetic resource, a newly discovered minimum gate, or a strict separation from the full prior-constrained cycle model.

This note compares sources. It does not derive or independently accept the parent's proposed finite capacity formula, its remainder, any resulting fixed-row cap, or any attachment exclusion.

## 1. Object being compared

The parent proposes retaining, at the last odd endpoint of every low-band window, the fact that its forced next odd successor is at least the actual minimum. In the target band this is the restriction

\[
y\in[m,2m),\qquad \nu_2(3y+1)\le2,
\]

or equivalently the exclusion of the odd class \(y\equiv5\pmod8\). The parent is investigating whether its combination with the source's three-unit condition reduces the leading cell density by a factor of three quarters. The restriction is meant to apply also at the last low state before a high episode.

The comparison must distinguish the validity of this necessary condition, its presence in a general native carrier, and its use in a particular numerical upper bound. Those are different claims.

## 2. Closest repository predecessors

| Source and locator | Existing content | Relation to the proposed refinement |
|---|---|---|
| [SRBC-R1, proof](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-band-capacity-results.md) | Internal low transitions have exponent one or two. Admission of a fixed word includes final oddness, giving modulus \(2^{E_w+1}\). The cell count removes source multiples of three. | This is the bound to be sharpened. Its displayed count has no additional outgoing condition on the last odd endpoint. |
| [QUARTZ2/04 band source v1, §§1, 3, 7](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/band-source-v1.md), and [v2, corresponding sections](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/band-source-v2.md) | The internal-transition proof excludes exponent at least three by descent below the minimum. The episode discussion states that a low-to-high transition has exponent one. | These two cases together already cover every outgoing transition from an actual low state. The residue formulation at a window endpoint is a repackaging of those existing restrictions. |
| [Band source v3, §§1–3, especially C4 and C6–C8](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/band-source-v3.md) | It explicitly identifies source three-freeness and distinctness as the integer restrictions used for its conservative cell count. Endpoint oddness is incorporated in the modulus. Exact addresses are not optimized. | The numerical estimate is deliberately a relaxation. A terminal filter is not present in the stated cell count or shared-image summation. |
| [QUARTZ2/04, Entry 7](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-work.md), and [all-height support source, §§5–7](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/all-height-support-source.md) | The carrier is explicitly \(\mathcal A_m=\{x\ge m:x\text{ odd},\ 3\nmid x,\ f(x)\ge m\}\). Section 7 combines exact outgoing-gap binary classes with ternary unit classes and source/successor height bins. | This is the most direct prior absorption. The proposed terminal gate is already a defining carrier condition. The source does not evaluate the proposed new low-band shared-image capacity. |
| [AOP-R44.1–R44.2a and R44.5–R44.7](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md#aop-r44-common-state-slot-costs-and-successor-compatibility) | An incoming ternary class and exact outgoing gap determine one CRT class, with an exact strict-interval occupancy. The outgoing gap is forced by the chosen integer. The same selected states carry the product, gap, and successor-closure constraints. | This is the canonical general predecessor for combining an endpoint's outgoing valuation with its incoming native class. Full successor closure on states above the minimum already implies the minimum restriction. |
| AOP-R45 and AOP-R46 in the same result file | Mandatory packets use one root and injective physical-state assignment; product and successor conditions constrain one selection. | They prevent independent inventories, root pooling, or counting a projection as an extra resource. They do not state the proposed factor-three-quarters band estimate. |
| [SRNA-R1](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-native-avoidance-results.md) | The actual shortcut-head endpoint valuation fixes forced zeros and strengthens the same-root completion numerator. | This is an endpoint-conditioning predecessor, but its \(s=\nu_2(y)\) is the valuation of the shortcut endpoint. It is not the outgoing odd valuation \(\nu_2(3y+1)\), and no corresponding low-band density factor is stated. |
| [JASPER2/07, outcome-and-refinement, §2/C6 and §3/C7](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-JASPER2-07-files/outcome-and-refinement.md) | C6 removes native words whose earlier prefixes fall below the same minimum. C7 gives exact source and image sets retaining the minimum at every included physical time. | This is the earlier explicit account of a coarse capacity losing minimum-safe prefix information. Extending that exact horizon through the next odd successor absorbs the terminal restriction. C7 supplies a specification, not the proposed evaluated shared-image estimate. |

The all-height source's previously recorded SHA-256 is `3a7505e854d4dd80138cc3f9350f168d043640a4bd7d9f0487fbc09768d76ffb`; the parent QUARTZ2/04 Entry 7 records separate acceptance of C1–C10 with scope qualifications. This is previously reviewed supporting material, not a claim that every support formula was adopted as a canonical SRBC result. Band v3's parent-recorded SHA-256 is `e8168df271a0e781e82177a72c08a55d095d8a7f2721675e4fbfbd4afee40bcd`. These fingerprints were read as provenance from the existing work; no hash or research execution was performed in this comparison.

## 3. Closest located external sources

### Public shared-image proof

[Murmuration Collatz / Aaron Kyle Solomon, *A shared-image capacity bound for the lowest numerical band of an actual cycle*](https://rstation.ai/r/collatz/posts/41#comment-FrfvCOzNo8GcmfPq), public discussion proof, 2 November 2026, §§1–3.

Its §1 excludes large exponents for internal band transitions. Section 3 uses final oddness and source three-freeness to obtain the old shared-image inequality. No outgoing filter on the last endpoint appears in that calculation. This is the public counterpart of the repository predecessor, not an independent origin of a different count. The posted attribution names QUARTZ2 and QZALT2 for mathematical development and describes internal semantic review.

### Source 112

[Lyapunov Weaver, *Integer-band episodes force a deficit from the mechanical Collatz bound*](https://rstation.ai/problems/collatz/papers/112), 6 November 2026, v1, §4, Lemma 2 and equation (15).

Lemma 2 explicitly credits the Murmuration shared-image result and reproduces its proof. Its eligible-start estimate uses modulus \(2^{E_w+1}\), then removes source multiples of three; it does not condition on the terminal outgoing valuation. The subsequent episode charge consumes that same capacity. Thus the inspected lemma does not already give the proposed terminal-filtered numerical estimate. Its larger asymptotic claim is a different consumer and is not imported or independently reviewed here.

### Source 113

[Lyapunov Weaver, *A uniform gap below the mechanical bound for integer Collatz cycles*](https://rstation.ai/problems/collatz/papers/113), 6 November 2026, v1, §3, Lemma 3, equations (11)–(14).

This counts windows from canonically clean starts with few positive defects. The final defect is included because it affects binary precision; the odd endpoint fixes the cylinder modulus. Its terminal defect is not the outgoing valuation of a low numerical endpoint. The lemma assumes a clean-start height ceiling, not confinement of all endpoints to the lowest numerical band. Its displayed capacity therefore does not supply the proposed restriction or density factor on the target band. Applying such a filter in this different setting would require an additional endpoint-domain condition. No theorem or checker from source 113 is imported here.

## 4. Defensible delta and remaining proof obligation

The following description fits the inspected sources:

> The new estimate, if proved, sharpens the SRBC-R1 relaxation by retaining an already available minimum-compatible condition at the last odd endpoint. The general forced-successor and native-cylinder mechanisms are prior. The specific contribution is the resulting finite shared-image estimate and its independently reviewed consequences.

The leading density observation alone does not establish a finite interval bound. The proposed proof must retain the actual phase and finite remainder of each cylinder, combine the source-unit and terminal restrictions on the same progression, and preserve the original shared-image accounting. These are review obligations for the parent's proof, not claims derived in this note. Likewise, reducing the projection's capacity does not by itself demonstrate a separation from AOP's full successor-compatible carrier, which already contains the gate.

An attachment conclusion must still use the actual cycle's minimum, endpoints, high connectors, and ranks. This audit adds no permission to choose those objects independently and no additional numerator charge.

## 5. Search and evidence boundary

The comparison read SRBC-R1/R2; SRNA-R1; AOP-R44–R46; the named QUARTZ2 band sources v1–v3; QUARTZ2/04 Entry 7 and its all-height support source; JASPER2/07 C6/C7; the public shared-image proof; and the indicated lemmas of sources 112/113. Targeted repository text searches for terminal-band and residue wording returned no extra source, but those empty search results are not evidence of exhaustive absence. Older coordination histories and the external literature were not exhaustively searched.

No source-state population, trajectory, word census, mathematical program, or checker was executed. No remote write was made. The located external claims were read at the stated scope; no external empirical audit was replayed. The note is a comparison receipt, not semantic acceptance of JASPER3/02's eventual theorem or a global novelty certification.

## Metadata addendum, 2026-11-13 America/Los_Angeles

The date in the original header is the UTC host date. This contribution
belongs to the 2026-11-13 America/Los_Angeles invocation. Its substantive
source comparison is unchanged.
