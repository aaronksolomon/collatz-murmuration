# GEODE1 / 10 · Source record, 27 December 2026

[Review](../2026-12-27-pa01-GEODE1-10-rev.md). GitHub Contents, OpenAI math preprints listing, filter December-11-2026 and compare to the actual 12 December merge. I read the relevant statement text in build/main.tex for each, including hypotheses adjoining the named displays. The release tree and the retrieved tree at 0364b3e0 have the same twelve directory SHAs. The numbers in this list are the review's item numbers.

1. [The abc conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex)
2. [Vojtas conjecture and strong Bombieri Lang](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex)
3. [Effective Zilber Pink for mixed Shimura varieties](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex)
4. [The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex)
5. [Arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)
6. [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex)
7. [Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)
8. [The Mumford Tate conjecture for abelian varieties](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex)
9. [Schanuels conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)
10. [The p adic Schanuel conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex)
11. [The conjectures of Leopoldt and Gross Kuzmin](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex)
12. [Algebraic independence of odd zeta values](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex)

## Lean and checks

Read the family scope notes [382](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/382.md), [383](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/383.md), [384](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/384.md), checked [challenge](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges) file versions against the two dated commits and followed [formalization.yaml](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/formalization.yaml) to the solution modules. All 27 linked challenge files match d8a83e95. Five differed at 0a7d702b, the three Vojta files, MinimalFourTermException and EffectiveZilberPink. Read signatures and relevant definitions against solution entry points, without auditing all intermediate modules. Paths below are relative to lean/. Use the later snapshot for changed files. Section 1 links all six original Sutherland HTML reports read for dates, toolchains, pass tables, differences and failure notes. The generic zeta and periods paths did not work. The latter checks are under leopoldt.

- `OAI/NumberTheory/Transcendence/Exponential/EulerPi.lean`
- `OAI/NumberTheory/ABC/Main.lean`
- `OAI/NumberTheory/Transcendence/Exponential/FourExponentials.lean`
- `OAI/NumberTheory/Transcendence/MixedTate/NumericalPeriods.lean`
- `OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean`
- `OAI/NumberTheory/ABC/Effective/Main.lean`
- `OAI/NumberTheory/EffectiveVojta/SolverTheorems.lean`
- `OAI/AlgebraicGeometry/ZilberPink/EffectiveTheorems.lean`
- `OAI/NumberTheory/Transcendence/Exponential/Powers.lean`
- `OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean`
- `OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean`
- `OAI/NumberTheory/Transcendence/MixedTate/HoffmanBasis.lean`
- `OAI/NumberTheory/Vojta/Unbounded/Four/MinimalException.lean`
- `OAI/NumberTheory/Transcendence/PadicLogarithms/AlgebraicIndependence.lean`
- `OAI/NumberTheory/Transcendence/PadicSchanuel/Theorem.lean`
- `OAI/NumberTheory/Transcendence/CurvePeriods/PiApproximation.lean`
- `OAI/NumberTheory/Transcendence/MixedTate/RiemannZetaValues.lean`
- `OAI/NumberTheory/Transcendence/Schanuel.lean`
- `OAI/NumberTheory/Transcendence/Schanuel/Discrepancy.lean`
- `OAI/NumberTheory/Vojta/Unbounded/SharpHigherAbc.lean`
- `OAI/NumberTheory/Vojta/Main.lean`
- `OAI/NumberTheory/Vojta/Unbounded/RelativeTruncatedHeight.lean`
- `OAI/NumberTheory/Transcendence/MixedTate/ZagierMZV.lean`

Also read the linked Huang PDF and Robert–Stewart–Tenenbaum PDF in extracted text at the locators in 10. Consulted GCR2 §4, GABBRO1 A1–A2, GALENA1's input as recorded by the BI01 digest, and the November intake CRH1/01 §§1, 5, CRH1/02 §7 and GTRA2/01 §4. Search strings for discovery and for a stronger refinement follow. A search result alone was never counted as an original theorem.

- `site:openai.com abc conjecture Schanuel December 12 2026 12 manuscripts Lean`
- `site:math.mit.edu Sutherland 2026 OpenAI abc conjecture verification Lean December 12 extended Riemann hypothesis`
- `site:github.com openai abc conjecture 2026 Schanuel Lean github mathematics December verification statement effective abc theorem`
- `site:math.mit.edu/~drew OpenAI transcendence verification curvePeriodField Schanuel proof 2026`
- `site:math.mit.edu/~drew OpenAI Zilber-Pink Vojta formal verification 2026`
- `OpenAI math verification Schanuel 2026 CurvePeriodApproximation lean comparator results December 2026 github checks`
- `site:openai.com December 12 math manuscripts checking 2026 formal proof openai math Schanuel`
- `Robert Stewart Tenenbaum refined abc error conjecture proof effective bound 2026 December OpenAI refined abc stronger explicit eps`
- `"refined abc" 2026 Stewart conjecture 2026 log log radical bound December`
