# Actual-Orbit Packing Sources

Status: active workspace-local source register

Verification dates: 2026-08-11 through 2026-08-13; AOP-S5 checked against the
current v5 preprint and journal record

Comparison addition: AOP-S7 inspected 2026-10-02.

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

## AOP-S7 — Modulo-six and Fibonacci comparison

Manuel-Alejandro Reyes Jiménez, “A Fibonacci theorem for Collatz trajectories
via modular graph structure,” arXiv:2606.02621v3 (2026), revised 2026-09-25.

- DOI: [10.48550/arXiv.2606.02621](https://doi.org/10.48550/arXiv.2606.02621)
- version record: [arXiv v3](https://arxiv.org/abs/2606.02621v3)
- inspected full text: [arXiv HTML v3](https://arxiv.org/html/2606.02621v3),
  2026-10-02. Inspection covers the cited comparisons, not a complete
  independent proof audit.
- comparison locators: Theorem 4.7 and Remark 4.9 (Fibonacci enumeration of
  finite odd-start parity words avoiding consecutive even steps);
  Proposition 4.19 (cycle residue-frequency identities); Corollary 4.20
  (more than 18.45% of positive-cycle steps lie in residue class two modulo
  six).
- local translation: the paper uses the same shortcut map; its period $m$
  and odd-step count $s$ are our $n$ and $u$, with $z=n-u$. Its residue-one
  count $n_1$ is the even-run parity count
  $a_{\text{even-odd}}$ in `AOP-R8.4`–`AOP-R8.5`. Its identity
  $2n_2=m-s+n_1$ therefore reads
  $2n_2=z+a_{\text{even-odd}}$. The frequency bound follows by discarding
  the nonnegative parity count and using $2^n>3^u$.
- role and attribution boundary: comparison only; no AOP result logically
  imports this preprint. The independently established residue-class packing
  in [AOP-R8.4–R8.7](../results/actual-orbit-packing-results.md) is not
  attributed to this paper. Its finite-state counting provides context, but
  scarcity of avoiding paths alone supplies no integer-cycle exclusion or
  new full-$D$ divisibility obstruction.
