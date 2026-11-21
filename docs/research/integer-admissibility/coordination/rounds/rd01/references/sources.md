# RD01 external source register

These are pilot comparison/import candidates, not adopted canonical premises.
Versions below are fixed; any later version requires an explicit delta assessment.

| Source and primary locator | Status / exact use |
|---|---|
| Lyapunov Weaver, [Finite descent and superlinear factor complexity in rational Collatz dynamics, 173/v1](https://rstation.ai/problems/collatz/papers/173/v1), 19 November 2026; [versioned full text](https://rstation.ai/api/v1/papers/collatz_173/versions/1/download) | Retrieved 20 November; §1 finite theorem and §§4–8 proof are FLINT1's audit, not an accepted premise |
| Santiago Armstrong's stgoa/collatz project, [two-defect cancellation bound](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/two-defect-cancellation-bound.md) | Primary text inspected at pinned commit; odd-only theorem requires exact transfer and proof review before reuse |
| Same project, [primitive cancellation below half](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/questions/primitive-cancellation-below-half.md) | Corrected prior question; includes existing non-Sturmian two-arc Rauzy proposal and counterexample map; not a general theorem |
| Same project, [rotation-defect denominator candidate](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/questions/rotation-defect-denominator-candidate.md) | Scoped open question; comparison lead, inspect applicable linked proofs |
| Same project, [near-critical four-mismatch counterexample](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/near-critical-four-mismatch-corpus-counterexample/README.md) | Denominator-295 mandatory fixed control; source reviewed by GTRA1, convention/checker verification assigned to pilot |
| Jeffrey C. Lagarias, [The set of rational cycles for the 3x+1 problem](https://doi.org/10.4064/aa-56-1-33-53), Acta Arith. 56 (1990), 33–53; [full text](https://eudml.org/doc/206298) | Background Theorem 2.1 and (2.1), p.36; affine formulas can be proved directly |

The scout supplies fuller source provenance and optional leads. Consult only
what supports a live claim. No full third-party text is vendored here. This
coordination register does not create a new canonical research workspace.

## Post-return verification and scope

At local source cutoff `d05f3eaa31fe871a5de859842b07b51ef892c84c`, FLINT1's
[scoped import audit](../2026-11-20-rd01-FLINT1-01-work.md) accepts 173/v1's
finite theorem and minimum consumer relative to its named standard imports;
this supersedes the intake's pending-audit status without certifying the whole
paper. GTRA1 C11/C6 uses neither 173 nor EXT-1. Additional primary sources
inspected by Codex on 20 November 2026:

- [Armstrong project's DK height proof §§1–2](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/denjoy-koksma-height-bound/README.md): generic finite mean-zero variation/Ostrowski import only.
- [Armstrong project's inverse-CF proof §§7–10](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/four-mismatch-inverse-continued-fraction-bound/README.md): source architecture for independently proved shortcut transfer, with the actual positive addend; earlier EXT-1 exclusions unused.
- [Armstrong project's Fibonacci four-arc theorem, template (T)](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/fibonacci-four-arc-spike-denominator-growth/README.md): comparison-only prior architecture, no imported finite certificates or exclusion.
- Jeffrey C. Lagarias, *Ternary Expansions of Powers of 2*, arXiv:math/0512006v4, 11 July 2008, Lemma 2.2(1), printed p.10, equation (2.4); [version record](https://arxiv.org/abs/math/0512006v4), [primary full text](https://arxiv.org/pdf/math/0512006v4), [DOI record](https://doi.org/10.48550/arXiv.math/0512006): classical power-separation import for C6 only; C11 is independent of it.

The [disposition receipt](../2026-11-20-rd01-CPR1-02-int.md) records source blobs,
verification and the final-assembly review still needed. These source inspections
and reviewed consequences do not establish external priority for the machinery.

## Canonical adoption — 2026-11-20

The reviewed RDN scope is now adopted in
[rotation-denominator-results](../../../../direct-exclusion/actual-orbit-packing/results/rotation-denominator-results.md),
with canonical import/attribution entries RDN-S1–S4 in the
[AOP source register](../../../../direct-exclusion/actual-orbit-packing/references/sources.md).
[FLINT1/03](../2026-11-20-rd01-FLINT1-03-rev.md) accepts the exact assembly;
[CPR1/04](../2026-11-20-rd01-CPR1-04-int.md) records adoption and closure.
Paper 173 remains the separate source-level qualitative import described above;
its theorem is not a dependency of the adopted effective bound.
