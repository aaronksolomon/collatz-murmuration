# Actual-Orbit Packing Sources

Status: active workspace-local source register

Verification date: 2026-08-11; current publisher record rechecked after the
corrected follow-up return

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
