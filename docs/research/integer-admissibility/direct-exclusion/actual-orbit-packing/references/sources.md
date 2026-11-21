# Actual-Orbit Packing Sources

Status: active workspace-local source register

Verification dates: 2026-08-11 through 2026-08-13; AOP-S5 checked against the
current v5 preprint and journal record

## AOP-S1 — Hercher's local-minimum floor

Christian Hercher, “There Are No Collatz $m$-Cycles with $m\le91$,”
*Journal of Integer Sequences* **26** (2023), Article 23.3.5.

- stable publisher record and full text:
  [Journal article](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html)
- PDF:
  [journal PDF](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf)
- corrigendum:
  [journal corrigendum, June 14 2026](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/corrigendum.pdf)
- relied locators: Definition 5, printed p. 2, defines an $m$-cycle by its
  number of local minima; Theorem 23, printed p. 14, proves that no
  $m$-cycle exists for $m\le91$.
- logical import: `AOP-R1.2`.
- local translation: Hercher's map $C$ is the repository shortcut map
  $T_0(x)=x/2$, $T_1(x)=(3x+1)/2$. His $m$ equals the number of positive
  temporal zero gaps, hence $r_{\mathrm{def}}(L)$.
- inspected version: published Journal PDF plus the two-page journal
  corrigendum, verified 2026-08-11.

The current publisher page links the corrigendum. It repairs the derivation of
an inequality in the proof of Theorem 21 and supplies a replacement convexity
argument. It does not retract the article's Theorem 23 conclusion. The
workspace therefore imports Theorem 23 from the corrected journal record.

## AOP-S2 — Verified convergence basin

David Bařina, “Improved Verification Limit for the Convergence of the Collatz
Conjecture,” *The Journal of Supercomputing* **81** (2025), Article 810.

- DOI: [10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0)
- institutional record:
  [Brno University of Technology](https://www.fit.vut.cz/research/result/c197809/.en)
- relied claim: convergence is verified below $2^{71}$.
- logical import: `AOP-R4.1` only.
- local translation: the least state of a nontrivial positive cycle satisfies
  $x_{\min}\ge2^{71}$ and, being odd, $x_{\min}>2^{71}$.
- inspected source status: existing repository primary-source verification in
  `manuscript/attribution-ledger.md` and
  `manuscript/low-rank-extensions/source-verification.md`, rechecked for the
  present import on 2026-08-11.

## AOP-S3 — Christoffel comparison

Carlos Fernández and Santiago Ibáñez, “Christoffel words as extremal
structures in Collatz dynamics,” arXiv:2607.24844 (2026).

- full text and version record:
  [arXiv:2607.24844](https://arxiv.org/abs/2607.24844)
- comparison locator: abstract and the paper's principal
  rotation-minimum/Christoffel extremality theorem.
- role: comparison only. No AOP result logically imports this preprint.
- attribution boundary: the orbit-spacing, local-minimum product,
  valuation-class packing, excursion-row, and affine-trace statements in this
  workspace are independently derived from the theory return and are not
  attributed to AOP-S3.

## AOP-S4 — Classical $m$-cycle comparison

John Simons and Benne de Weger, “Theoretical and computational bounds for
$m$-cycles of the $3n+1$-problem,” *Acta Arithmetica* **117** (2005), no. 1,
51--70.

- DOI: [10.4064/aa117-1-3](https://doi.org/10.4064/aa117-1-3)
- metadata checked against the Crossref DOI record on 2026-08-11.
- role: historical comparison for the cycle-product/linear-form setting only.
  No AOP result logically imports this paper, and the response's SciSpace
  mirror is not used as an authority.

## AOP-S5 — Coefficient-stopping comparison

Olivier Rozier and Claude Terracol, “Paradoxical behavior in Collatz
sequences,” *Discrete Mathematics* **349** (2026), 115167.

- current preprint: [arXiv:2502.00948v5](https://arxiv.org/abs/2502.00948v5)
- journal DOI:
  [10.1016/j.disc.2026.115167](https://doi.org/10.1016/j.disc.2026.115167)
- received-return citation: arXiv v4; current arXiv version is v5, dated
  2026-05-17.
- comparison locator: Definition 1.2 defines stopping time and coefficient
  stopping time and records the coefficient-stopping-time conjecture; the
  Introduction defines paradoxical finite sequences.
- role: terminology and comparison only. `AOP-R21`--`AOP-R22` are independently
  derived and do not logically import a theorem from AOP-S5.
- inspected version: arXiv HTML v5 and current arXiv metadata, verified
  2026-08-12 and rechecked 2026-08-13.

## AOP-S6 — Explicit two-logarithm lower bound

Michel Laurent, “Linear Forms in Two Logarithms and Interpolation
Determinants II,” *Acta Arithmetica* **133** (2008), no. 4, 325--348.

- primary source:
  [publisher PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/82485)
- relied locators: Corollary 2 and Table 1, both on printed p. 328, with
  $C_2(10)=25.2$.
- specialization: $\alpha_1=3$, $\alpha_2=2$, $b_1=u$, $b_2=n$,
  $D_K=1$, $\log A_1=\log3$, and $\log A_2=1$.
- logical import: the eventual conclusion of `AOP-R23` only.
- verification: the full hypothesis and parameter check is preserved in
  [`manuscript/low-rank-extensions/source-verification.md`](../../../archive/manuscripts/manuscript/low-rank-extensions/source-verification.md),
  verified against the primary source on 2026-07-24 and reused without
  alteration here.

## SR-S1 — Siegel's numen and spectral framework

Maxwell C. Siegel, *The Collatz Conjecture & Non-Archimedean Spectral Theory*,
Part I, *p-Adic Numbers, Ultrametric Analysis and Applications* **16** (2024),
143–199, [DOI 10.1134/S2070046624020055](https://doi.org/10.1134/S2070046624020055);
Part II, same journal **17** (2025), 187–232,
[DOI 10.1134/S2070046625020062](https://doi.org/10.1134/S2070046625020062).

- Inspected full-text versions: [Part I arXiv:2007.15936v3](https://arxiv.org/html/2007.15936v3)
  and [Part II arXiv:2208.11082v2](https://arxiv.org/html/2208.11082v2).
  TOPAZ/QUARTZ primary-source checks: 2026-10-26; integration HTML access: 2026-10-28.
  Full journal theorem text was not inspected; preprint numbering is not
  transferred to the journal versions.
- Part I Definition 14/Proposition 12 supplies the numen notation; Theorem 2
  and Example 4 supply periodic-address comparison. SRNU-R1 independently
  derives the chronological reversal and retained-width affine dictionary.
- Part II Definitions 1–3/14 and Theorems 2/3 (restated 15/16) supply the
  continuous-function and bounded-functional framework. No Tauberian converse
  is a logical import of SRNU-R1–R4.
- Part I v3 Theorem 3, printed p. 40, is **not imported**: SRNU-R4 gives the
  reviewed $m=1$ counterexample to its unrestricted irrational-address
  divergence conclusion. This concerns that exact preprint statement only.
- Attribution: Siegel's numen and spectral viewpoint; classical affine cycle
  criterion already acknowledged in Part I. SRNU-R3's explicit measure and
  SRNU-R4's inverse-address domain test are TOPAZ1's local constructions,
  independently reviewed by QUARTZ1. No claim of external novelty.
- Canonical local use: [SR01-numen-results](../results/SR01-numen-results.md).
  Proof/source inspection: [QUARTZ1/03](../../../coordination/rounds/sr01/2026-10-26-sr01-QUARTZ1-03-files/topaz10-review.md).

## AOP-S7 — Absolute logarithmic separation

Qiang Wu and Lihong Wang, “On the irrationality measure of log 3,”
*Journal of Number Theory* **142** (2014), 264–273.

- DOI and publisher full-text route:
  [10.1016/j.jnt.2014.03.007](https://doi.org/10.1016/j.jnt.2014.03.007).
- Exact locator: Theorem 1, §1. For every positive epsilon it bounds the
  absolute form with integer coefficients $p,q_1,q_2$ by
  $H^{-4.1163051-\epsilon}$ when
  $H=\max(|q_1|,|q_2|)$ exceeds its effectively computable onset.
- Logical use: adopted [SRRP.LG](../results/SR02-return-precision-results.md#imported-logarithmic-separation)
  sets $p=0,q_1=n,q_2=-u$, $0\le u\le n$, and adjusts a positive constant
  over finitely many smaller nonzero forms. Both signs of detuning are covered.
  This reuses the theorem already imported by IATI-R3; it is not a new
  external theorem or a new audit of the published proof.
- Verification: the publisher's rendered Theorem 1 text and bibliographic
  record were inspected on 2026-11-12, agreeing with TOPAZ2/03's source audit.
  Neither the numerical onset nor the global small-form constant is evaluated.
- Attribution: Wu–Wang own the logarithmic-form estimate. The native
  time/depth/dictionary transfers and explicit families are repository
  deductions with their separate source and destination review records.


## RDN-S1 — Finite Denjoy–Koksma/Ostrowski input

Santiago Armstrong's `stgoa/collatz` project, Claude side lane (Opus),
“A Denjoy–Koksma height bound: B ≤ (K(h/m) − 1)·(V_h + 2δ) for every rotation
coprime to the period,” created 2026-10-19. Inspected primary version:
[commit 84e24fc, DK height proof](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/denjoy-koksma-height-bound/README.md).

- Relied locator: proof §§1–2, generic finite mean-zero bound, proper-convergent
  block control and the Ostrowski digit sum at most $K-1$; either orientation.
- Logical import: RDN-I1 and [RDN-R2](../results/rotation-denominator-results.md#rdn-r2),
  with $f=\mathbf1_B-u/n$, cyclic variation at most four, and rotation step $a$
  on the shortcut phase circle of size $n$. The source's odd-cycle-specific
  profile/variation formula is not imported as a formula for this $f$.
- Verified 2026-11-20 by primary-source inspection and source/assembly reviews
  recorded in RD01 GTRA1, QUARTZ4 and FLINT1/03. Lean source status is not a
  local build or whole-file certification. DK/Ostrowski is classical machinery;
  no priority claim for it is assigned to the local transfer.

## RDN-S2 — Classical power separation for the explicit denominator rate

Jeffrey C. Lagarias, “Ternary Expansions of Powers of 2,”
arXiv:math/0512006v4, 11 July 2008 (the inspected primary text).

- Stable version record: [arXiv v4](https://arxiv.org/abs/math/0512006v4);
  [lawful primary PDF](https://arxiv.org/pdf/math/0512006v4);
  [arXiv DOI](https://doi.org/10.48550/arXiv.math/0512006).
- Exact relied locator: **preprint** Lemma 2.2(1), printed p.10, equation (2.4).
  No journal-numbering equivalence is needed or asserted.
- Logical import: RDN-I2/I3 and the simplified [RDN-R4.2](../results/rotation-denominator-results.md#rdn-r4),
  taking the approximation denominator to be the least shortcut period $n$
  and numerator to be its odd count $u$. The proof gives the stated
  determinant separation by concavity. The determinant-sensitive RDN-R4.1
  does not use this estimate.
- Source attribution: the logarithmic-form estimate is attributed by Lagarias
  to Rhin through Simons–de Weger. Primary statement directly checked
  2026-11-20; scope reused and accepted in FLINT1/03. No new theorem or
  improved constant is attributed to RD01.

## RDN-S3 — Repetition and inverse continued-fraction architecture

Santiago Armstrong's `stgoa/collatz` project,
“Inverse continued fractions force rotation mismatch growth,”
[primary pinned source](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/four-mismatch-inverse-continued-fraction-bound/README.md),
including the 2026-11-08 repetition and positive-addend extensions.

- Exact relied architecture: proof §§7–10, integer proper-block repetition,
  four-boundary phase prefix, proper-convergent summation and positive-$q$
  extension. The source node is marked `written`, not automatically promoted
  by its repository presence.
- Local use: [RDN-R3](../results/rotation-denominator-results.md#rdn-r3)
  proves the shortcut-clock transfer with its actual positive integer states
  after denominator clearing; RDN-R4 combines it with the **same** $K(a/n)$
  in RDN-R2. Source §§1–6's EXT-1-dependent exclusions and finite certificates
  are not premises. No odd-clock mismatch count is silently identified with
  its parity-clock counterpart.
- Primary proof inspected 2026-11-20. GTRA1's local transfer, QUARTZ4's independent
  challenge and FLINT1/03's final assembly acceptance are preserved at their
  pinned source scopes. No external-priority claim for this architecture.

## RDN-S4 — Fibonacci four-arc comparison

Santiago Armstrong's `stgoa/collatz` project,
“A Fibonacci four-arc family far from mechanical words has growing denominators,”
[primary pinned source](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/fibonacci-four-arc-spike-denominator-growth/README.md).

- Locator: Statement, reusable template (T), inspected 2026-11-20.
- Role: comparison-only prior for combining factor complexity, discrepancy and
  denominator growth. Its particular family, EXT-1 strengthening and finite
  exclusion checks are not logical imports of RDN-R1–R4.
- The RDN statement and source map preserve this priority boundary. The
  separate Paper 173 minimum-scale consumer remains at its RD01 audit source
  and is not an import of the effective RDN bound or a new canonical export.

[RD01 integration/review receipt](../../../coordination/rounds/rd01/2026-11-20-rd01-CPR1-04-int.md).
