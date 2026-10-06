# Signed Descent Noncoprime Sources

Date: 2026-08-02

Status: authoritative folder-local external-source register and claim-locator
map

Scope: external logical imports used by SDN-R8, by the CC-R11 polynomial
contact window SDN-R7f.12--SDN-R7f.13, and by the explicitly
basin-conditional clauses SDN-R7a.6 and SDN-R7c.11; the remaining
SDN-R1--SDN-R7i statements are internally proved

This file applies the repository
[`external-reference protocol`](../../../../references/README.md) and
[`results-file standard`](../../../../results-file-standard.md). It records complete
bibliographic data, exact claim locators, DOI or stable records, lawful full
text when available, local notation translations, and the attribution
boundary. Third-party PDFs are not stored in the repository.

## SDN-S1. Brox's Descent-Source Bound

Thomas Brox, “Collatz Cycles with Few Descents,” *Acta Arithmetica*
**92**(2) (2000), 181--188.

- DOI and publisher record:
  [10.4064/aa-92-2-181-188](https://doi.org/10.4064/aa-92-2-181-188)
- Lawful journal full text:
  [Acta Arithmetica PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9229.pdf)
- Relied locators: Lemma 3.1 and the quantitative estimate in the proof of
  Theorem 1.1; Theorem 1.1 and Corollary 1.2 provide the surrounding
  few-descents statement.
- Repository translation: NDC-R10.1--NDC-R10.8 translate Brox's odd-only
  cycle notation into $(n,u,z,D)$, positive-gap sites, and the sources
  $\mathscr H_j$. SDN-R8 uses only NDC-R10.8's positive-branch inequality.
- Status: logical import for SDN-R8 through NDC-R10.8. It is not used by
  SDN-R1--SDN-R7d.
- Verification: bibliography, locator, and translation rechecked against the
  current NDC results layer on 2026-08-01; the linked journal PDF is the
  repository's relied full-text version.

## SDN-S2. Rhin's Effective Irrationality Measure

Georges Rhin, “Approximants de Padé et mesures effectives
d'irrationalité,” in *Séminaire de Théorie des Nombres, Paris 1985--86*,
Progress in Mathematics **71**, Birkhäuser Boston (1987), 155--164.

- DOI and publisher record:
  [10.1007/978-1-4757-4267-1_11](https://doi.org/10.1007/978-1-4757-4267-1_11)
- Stable book record:
  [Springer](https://link.springer.com/book/10.1007/978-1-4757-4267-1)
- Relied locator: the proposition on original printed p. 160, specialized by
  SDN-S3, Lemma 12.
- Open-full-text status: no independently verified lawful open copy of the
  original chapter is used here.
- Status: underlying attribution for the explicit two-logarithm import
  CC-R11 used by SDN-R7f.12--SDN-R7f.13 and SDN-R8.
- Verification: locator and attribution cross-checked against the verified
  signed-descent-polygon source register on 2026-08-01.

## SDN-S3. Simons--de Weger's Explicit Collatz Specialization

John Simons and Benne M. M. de Weger, “Theoretical and Computational Bounds
for $m$-Cycles of the $3n+1$ Problem,” *Acta Arithmetica* **117**(1) (2005),
51--70.

- DOI and publisher record:
  [10.4064/aa117-1-3](https://doi.org/10.4064/aa117-1-3)
- Stable bibliographic record and lawful published full text:
  [EuDML](https://eudml.org/doc/278746)
- Lawful updated author version:
  [version 1.44 (2010) PDF](https://deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf)
- Relied locator: Lemma 12 and its proof, updated-manuscript pp. 9--10.
- Repository translation: CC-R11 converts the positive linear-form bound to

  ```math
  D>10^{-3}n^{-13.3}2^n.
  ```

- Status: logical import for SDN-R7f's polynomial contact window and SDN-R8
  through CC-R11; it is not a dependency of the exact sheet carry corridor
  or the sheet-semimodule results.
- Verification: the version and locator were verified in the
  signed-descent-polygon register on 2026-08-01 and rechecked against CC-R11
  for this use.

## SDN-S4. Hercher's Odd-Member Lower Bound

Christian Hercher, “There Are No Collatz $m$-Cycles with $m\le91$,”
*Journal of Integer Sequences* **26** (2023), Article 23.3.5.

- Stable journal record and lawful full text:
  [Journal of Integer Sequences PDF](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf)
- Lawful preprint:
  [arXiv:2201.00406](https://arxiv.org/abs/2201.00406)
- Relied locator: Corollary 29. Verification through
  $X_0\ge1536\cdot2^{60}=3\cdot2^{69}$ implies that every nontrivial cycle
  has more than $1.375\cdot10^{11}$ odd members.
- Repository translation: IA-R9.0 combines this premise with SDN-S5 and
  records
  $u>1.375\cdot10^{11}$.
- Status: logical import for SDN-R8 through IA-R9.0.
- Verification: locator and threshold were verified in the repository
  literature matrix on 2026-07-24 and rechecked against IA-R9.0 on
  2026-08-01.

## SDN-S5. Bařina's Verified Basin

David Bařina, “Improved Verification Limit for the Convergence of the
Collatz Conjecture,” *Journal of Supercomputing* **81** (2025), Article 810.

- DOI and publisher record:
  [10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0)
- Lawful open full text:
  [Brno University of Technology repository](https://www.vut.cz/www_base/vav_priloha.php?prilohaID=298514&vavID=197809)
- Relied locators: Table 10, printed p. 12, verifies every initial value below
  $2^{71}$; the conclusion on printed p. 13 states the same cutoff.
- Repository translation: $3\cdot2^{69}<2^{71}$ supplies the verification
  premise of SDN-S4, giving IA-R9.0. The same verified basin is used directly
  in SDN-R7a.6 and SDN-R7c.11.
- Status: imported exact computational verification for SDN-R8 through
  IA-R9.0 and for the explicitly conditional clauses SDN-R7a.6 and
  SDN-R7c.11.
- Verification: table, strict-boundary wording, and conclusion were verified
  in the repository literature matrix on 2026-07-25 and rechecked against
  IA-R9.0 on 2026-08-01.

## Attribution Boundary

The external chain supplies three numerical/analytic facts used by SDN-R8:

1. Brox's quantitative descent-source saving;
2. the explicit positive determinant lower bound; and
3. the global odd-member lower bound obtained from Hercher and Bařina.

Bařina's verified basin is also the sole external input to the finite
reduced-front corollary SDN-R7a.6 and the ground-cycle scale corollary
SDN-R7c.11. The CC-R11 determinant lower bound additionally supplies only
the polynomial ladder/contact window in SDN-R7f.12--SDN-R7f.13. No other
statement in SDN-R1--SDN-R7i uses external literature.

The removal of SDP-R8's coprimality restriction is project-specific. It uses
the internally proved observation that a least-period parity word has a
primitive odd-gap word and checks that NDC-R10.8, CC-R11, and IA-R9.0 have no
gcd hypothesis. The torsion-sheet semigroup, sheet-gap coordinates,
full-$D$ filter character, rank-$d$ flat core, braid-defect inequality, and
sheet-graded toric presentation are also project-specific and make no
external literature claim.
