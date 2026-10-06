# Order-Apéry Carry Sources

Date: 2026-08-03

Status: authoritative workspace theorem-source map, external bibliography,
and attribution boundary

This file follows the repository
[`external-reference protocol`](../../../../references/README.md). OAC-R1--OAC-R3
and OAC-R5 are internally proved from the SDP/SDN theorem libraries and need
no external mathematical import. The coprime clause of OAC-R4 imports
`SDP-R18l`, whose cycle-facing support floor transitively uses the five
sources below. OAC-R6 is a conditional internal reduction.

## 1. Repository Theorem Sources

| Local role | Governing source |
|---|---|
| Coprime triangle, weights, ladder, atoms, carry, and no-wrap floor | [`signed-descent-polygon-results.md`](../../signed-descent-polygon/results/signed-descent-polygon-results.md), SDP-R18e--SDP-R18l |
| Sheet triangle, weights, periods, new decoding, transverse loss, atoms, carry, and bottom localization | [`signed-descent-noncoprime-results.md`](../../../shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md), SDN-R1a, SDN-R3a--SDN-R3c, SDN-R7--SDN-R7i |
| Exact external-source details for the coprime library | [`signed-descent-polygon/sources.md`](../../signed-descent-polygon/references/sources.md) |
| Exact external-source details for the noncoprime library | [`signed-descent-noncoprime/sources.md`](../../../shared-research/signed-descent-noncoprime/references/sources.md) |

## OAC-S1. Brox's Descent-Source Bound

Thomas Brox, “Collatz Cycles with Few Descents,” *Acta Arithmetica*
**92**(2) (2000), 181--188.

- DOI and publisher record:
  [10.4064/aa-92-2-181-188](https://doi.org/10.4064/aa-92-2-181-188)
- Lawful journal full text:
  [Acta Arithmetica PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9229.pdf)
- Relied locators: Lemma 3.1 and the quantitative estimate in the proof of
  Theorem 1.1.
- OAC use: logical import through NDC-R10.8 and SDP-R18l's cycle-facing
  coprime support floor.
- Inspected version: the published *Acta Arithmetica* PDF linked above.
- Verification date: inherited primary-source audit rechecked 2026-08-01.

## OAC-S2. Rhin's Effective Irrationality Measure

Georges Rhin, “Approximants de Padé et mesures effectives
d'irrationalité,” in *Séminaire de Théorie des Nombres, Paris 1985--86*,
Progress in Mathematics **71**, Birkhäuser Boston (1987), 155--164.

- DOI and publisher record:
  [10.1007/978-1-4757-4267-1_11](https://doi.org/10.1007/978-1-4757-4267-1_11)
- Stable book record:
  [Springer](https://link.springer.com/book/10.1007/978-1-4757-4267-1)
- Relied locator: the proposition on original printed p. 160, specialized by
  OAC-S3, Lemma 12.
- Open-full-text status: no independently verified lawful open copy of the
  original chapter is relied on here.
- OAC use: underlying attribution for the determinant lower bound used in
  the SDP-R18l chain.
- Inspected version: Springer bibliographic record plus the explicit
  specialization reproduced in OAC-S3's author version 1.44; the original
  chapter text was not directly inspected.
- Verification date: 2026-08-01.

## OAC-S3. Simons--de Weger's Collatz Specialization

John Simons and Benne M. M. de Weger, “Theoretical and Computational Bounds
for $m$-Cycles of the $3n+1$ Problem,” *Acta Arithmetica* **117**(1) (2005),
51--70.

- DOI and publisher record:
  [10.4064/aa117-1-3](https://doi.org/10.4064/aa117-1-3)
- Stable record and lawful published full text:
  [EuDML](https://eudml.org/doc/278746)
- Lawful updated author version:
  [version 1.44 (2010) PDF](https://deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf)
- Relied locator: Lemma 12 and its proof, updated-manuscript pp. 9--10.
- Repository translation: CC-R11 gives
  $D>10^{-3}n^{-13.3}2^n$ on the positive strip.
- OAC use: logical import through SDP-R18l.
- Inspected version: updated author manuscript version 1.44 (2010), linked
  above, checked against the EuDML published record.
- Verification date: 2026-08-01.

## OAC-S4. Hercher's Odd-Member Lower Bound

Christian Hercher, “There Are No Collatz $m$-Cycles with $m\le91$,”
*Journal of Integer Sequences* **26** (2023), Article 23.3.5.

- Stable journal record and lawful full text:
  [Journal of Integer Sequences PDF](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf)
- Lawful preprint:
  [arXiv:2201.00406](https://arxiv.org/abs/2201.00406)
- Relied locator: Corollary 29. Under the verified-basin premise
  $X_0\ge1536\cdot2^{60}=3\cdot2^{69}$, every nontrivial cycle has more
  than $1.375\cdot10^{11}$ odd members.
- OAC use: logical import through IA-R9.0 and SDP-R18l.
- Inspected version: published *Journal of Integer Sequences* PDF linked
  above.
- Verification date: 2026-08-01.

## OAC-S5. Bařina's Verified Basin

David Bařina, “Improved Verification Limit for the Convergence of the
Collatz Conjecture,” *Journal of Supercomputing* **81** (2025), Article 810.

- DOI and publisher record:
  [10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0)
- Lawful open full text:
  [Brno University of Technology repository](https://www.vut.cz/www_base/vav_priloha.php?prilohaID=298514&vavID=197809)
- Relied locator: Table 10, printed p. 12, records verification of every
  initial value below $2^{71}$.
- Repository translation: $3\cdot2^{69}<2^{71}$ supplies the premise used
  with OAC-S4 in IA-R9.0.
- OAC use: imported exact computational verification through SDP-R18l.
- Inspected version: Brno University of Technology repository PDF linked
  above, specifically Table 10 on printed p. 12.
- Verification date: 2026-08-03.

## Attribution Boundary

The external sources supply only the numerical/analytic cycle-scale chain
used by the coprime half of OAC-R4.3. The full-row weighted triangle,
positive full-$D$ character, normalized ladder, order-Apéry atom, exposure
identity, mixed-radix contact, first-crossing corner bound, and ER/MCC
reduction are project-specific.

“Order-Apéry” is local terminology chosen to emphasize minimality inside a
fixed residue class under legal order subtraction. It does not claim that
the OAC construction or carry theorem is present in the external
numerical-semigroup literature.
