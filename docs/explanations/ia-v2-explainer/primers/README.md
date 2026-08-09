# IA V2 Foundational Section Drafts

Date: 2026-07-29; assembly checkpoint updated 2026-07-30

Status: reviewed assembly sources; expanded document assembled

These files are complete candidate replacements for sections of the IA V2
explainer. They are drafted and reviewed here before integration so that
foundational exposition, theorem scope, notation, and figures can be assessed
without repeatedly rewriting the main document.

The reader contract and section budgets are governed by
[`../primer-reintegration-plan.md`](../primer-reintegration-plan.md). The
presentation benchmark is the V1 explainer. These are not detachable
textbook-style primer boxes: each file works the required foundation into the
professional explanation of the actual RE, V2, or RT construction.

| Section | Standalone file | Status |
|---|---|---|
| §1 Orientation | `section-01-orientation-and-v1-handoff.md` | Assembled |
| §2 Cyclic operator | `../pilots/2026-07-29-snf-cokernel-primer-codex.md` | Accepted; assembled |
| §3 Monodromy splitting | `section-03-monodromy-splitting.md` | Assembled |
| §4 Knight ring | `section-04-knight-ring.md` | Assembled; quotient visual pending |
| §5 Bridge gauge | `section-05-bridge-gauge.md` | Assembled; lattice visual pending |
| §6 Six realizations | `section-06-six-realizations.md` | Assembled |
| §7 Boundary polynomial | `section-07-boundary-polynomial.md` | Assembled |
| §8 Integral quotient | `section-08-integral-factorization.md` | Assembled; $p$-adic figure rebuild pending |
| §9 Gap packing | `section-09-gap-packing.md` | Assembled |
| §10 Low-rank exclusions | `section-10-low-rank-exclusions.md` | Assembled |
| §11 Twisted sheets | `section-11-twisted-sheet-ring.md` | Assembled |
| §12 Green factorization | `section-12-green-factorization.md` | Assembled |
| §13 Two boundaries | `section-13-two-boundary-complex.md` | Assembled |
| §14 Scope and notation | `section-14-scope-status-notation.md` | Assembled |

## Current checkpoint

- All 14 expanded sections were assembled into
  [`../ia-v2-explainer.md`](../ia-v2-explainer.md) on 2026-07-30.
- The compact preassembly draft, its 14 figures, and its generator are
  preserved under [`../archive/`](../archive/).
- The assembled document is approximately 25,000 words. Its section domains,
  result scopes, notation transitions, links, anchors, math formatting, and
  figure references have been checked against the RE, V2, and RT sources.
- These standalone files remain the reviewed assembly sources. Run
  `tools/assemble_ia_v2_explainer.py` after changing one of them.

Three planned foundational visuals remain final-refinement blockers:

1. replace the quotient-ring clock with a basis-reduction and evaluation
   diagram for §4;
2. rebuild the weighted-lattice figure around the actual gauge map for §5;
3. replace `fig_2adic_depth.png` with the full valuation, compatible-residue,
   and orbit-recovery visual specified in the expansion plan for §8.

The current §8 valuation figure is retained only as a visible placeholder.
Its caption correctly limits it to a schematic integer-valuation layer, but
it does not yet explain $p$-adic distance or the compatible residue tower.

## Review gates

Before a standalone section is promoted:

1. every theorem and example must be checked against its canonical source;
2. all concepts outside the reader contract must be explained before use;
3. status, hypotheses, and proved-versus-open boundaries must be explicit;
4. notation must agree with
   `docs/research/integer-admissibility/ia-canonical-symbol-glossary.md`;
5. figures must demonstrate the mechanism described in the prose and remain
   legible at normal Markdown width;
6. the section must pass a tone review against V1.
