# Signed Descent Polygon Sources

Date: 2026-08-01

Status: authoritative folder-local external-source register and claim-locator
map

Scope: external literature used as a logical import, verification source, or
mathematical comparison in the signed-descent-polygon workspace

This file applies the repository
[`external-reference protocol`](../../../../references/README.md) and
[`results-file standard`](../../../../results-file-standard.md). For every relied
claim it records complete bibliographic data, an exact locator, a DOI or stable
publisher record, and lawful online full text when available. It does not
replace the compact citation block required in a relying results file.

The source-status terms used below are:

- **Logical import:** an external theorem occurs in a repository proof chain.
- **Verification source:** an external statement independently checks a
  formulation or translation, but the named repository result has its own
  proof.
- **Comparison only:** literature confirms the ambient framework or identifies
  a known analogue; no repository result depends on it.

Third-party PDFs are not stored in this folder. The linked lawful full texts
are the versions inspected for the locators below.

## SDP-S1. Rhin's Effective Irrationality Measure

Georges Rhin, “Approximants de Padé et mesures effectives
d'irrationalité,” in *Séminaire de Théorie des Nombres, Paris 1985–86*,
Progress in Mathematics **71**, Birkhäuser Boston (1987), 155–164.

- DOI and publisher record:
  [10.1007/978-1-4757-4267-1_11](https://doi.org/10.1007/978-1-4757-4267-1_11)
- Stable book record:
  [Springer, *Séminaire de Théorie des Nombres, Paris 1985–86*](https://link.springer.com/book/10.1007/978-1-4757-4267-1)
- Relied locator: the proposition on original printed p. 160, as explicitly
  specialized by SDP-S3, Lemma 12, and restated in sign-symmetric form by
  SDP-S2, Proposition 31
- Source status here: underlying attribution. The exact formulation imported
  by SDP-R15 was verified in SDP-S2 rather than reconstructed from the French
  original.
- Open-full-text status: no independently verified lawful open copy of the
  original chapter was found in this round.

## SDP-S2. Siefken's Sign-Symmetric Form

Jason Siefken, “A Minimal Subsystem of the Kari–Culik Tilings,” *Ergodic
Theory and Dynamical Systems* **37**(5) (2017), 1607–1634.

- DOI and publisher record:
  [10.1017/etds.2015.118](https://doi.org/10.1017/etds.2015.118)
- Lawful full text:
  [arXiv:1410.1572v2](https://arxiv.org/abs/1410.1572) and
  [PDF](https://arxiv.org/pdf/1410.1572)
- Relied locator: Proposition 31, author-manuscript p. 27. For integers
  $u_0,u_1,u_2$ and
  $H=\max\{|u_1|,|u_2|\}\ge2$, it records the universal absolute bound

  ```math
  |u_0+u_1\log 2+u_2\log 3|\ge H^{-13.3}.
  ```
- SDP use: logical import in SDP-R15, with the local substitution displayed in
  that result. The Kari–Culik conclusions of the paper are not used.
- Verification: arXiv v2 and the author manuscript were inspected on
  2026-08-01.

## SDP-S3. Simons--de Weger's Collatz Specialization

John Simons and Benne M. M. de Weger, “Theoretical and Computational Bounds
for $m$-Cycles of the $3n+1$ Problem,” *Acta Arithmetica* **117**(1) (2005),
51–70.

- DOI and publisher record:
  [10.4064/aa117-1-3](https://doi.org/10.4064/aa117-1-3)
- Stable bibliographic record and lawful published full text:
  [EuDML](https://eudml.org/doc/278746)
- Lawful updated author version:
  [version 1.44 (2010) PDF](https://deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf)
- Relied locator: Lemma 12 and its proof, updated-manuscript pp. 9–10; the
  proof applies the proposition on p. 160 of SDP-S1 with
  $u_0=0$, $u_1=K+L$, and $u_2=-K$.
- SDP use: verification source for the Collatz specialization. SDP-R15 imports
  the sign-symmetric absolute statement from SDP-S2, so it does not inherit a
  positive-cycle hypothesis from SDP-S3.
- Verification: the updated author version was inspected on 2026-08-01.

## SDP-S4. Semimodules, Lattice Paths, And Generator Counts

Julio José Moyano-Fernández and Jan Uliczka, “Lattice Paths with Given Number
of Turns and Semimodules over Numerical Semigroups,” *Semigroup Forum*
**88**(3) (2014), 631–646.

- DOI and publisher record:
  [10.1007/s00233-013-9559-7](https://doi.org/10.1007/s00233-013-9559-7)
- Stable bibliographic record:
  [University of Osnabrück](https://osnascholar.ub.uni-osnabrueck.de/handle/unios/6568)
- Lawful full text:
  [arXiv:1209.4797v4](https://arxiv.org/abs/1209.4797) and
  [PDF](https://arxiv.org/pdf/1209.4797)
- Verification: arXiv v4 was inspected on 2026-08-01. Page numbers below are
  the printed pages of that 15-page manuscript.

| External claim | Exact locator | SDP translation and status |
|---|---|---|
| Every semimodule has a unique minimal generator set; normalization gives the unique representative containing zero; normalized minimal generator sets are lean. | §2, Lemmas 2.1–2.2 and Corollary 2.3, pp. 2–3 | Ambient vocabulary for $\Delta_L$ and $\mu_{\Gamma_{u,z}}(\Delta_L)$; comparison only because SDP-R18–SDP-R18a prove the bridge-specific statements locally. |
| Lean sets correspond to rational lattice paths below the diagonal. | Lemma 3.4, p. 4 | Ambient path model; the legal-bridge bijection and the precise map $L\mapsto\Delta_L$ are project-specific. |
| Exactly one cyclic path rotation is admissible, and semimodules with $r+1$ minimal generators are counted by $\frac1{r+1}\binom{\alpha-1}{r}\binom{\beta-1}{r}$. | Proposition 3.5 and Theorem 3.6, p. 6 | With $(\alpha,\beta,r)=(z,u,\delta-1)$ this is SDP-R18a.3. It is an exact external agreement, not a logical dependency of the local composition proof. |
| The total number of normalized classes is the rational Catalan number $\frac1{\alpha+\beta}\binom{\alpha+\beta}{\alpha}$. | Theorem 3.7, p. 7 | With $(\alpha,\beta)=(z,u)$ this agrees with CTF-R13c and SDP-R18a.4; verification source only. |
| Semimodule syzygy is generated by adjacent intersections and is periodic up to translation with period dividing the minimal-generator count. | Definition 4.1, Theorem 4.2, and Corollary 4.3, pp. 8–10; §5, pp. 10–11; Remark 5.7, pp. 13–14 | Supports the work-ledger observation that syzygy gives rank-preserving symmetry, not a rank-descent mechanism; comparison only. |

## SDP-S5. Graded Resolutions, Duality, And Syzygy Symmetry

Julio José Moyano-Fernández and Jan Uliczka, “Duality and Syzygies for
Semimodules over Numerical Semigroups,” *Semigroup Forum* **92**(3) (2016),
675–690.

- DOI and publisher record:
  [10.1007/s00233-015-9700-x](https://doi.org/10.1007/s00233-015-9700-x)
- Stable bibliographic record:
  [University of Osnabrück](https://osnascholar.ub.uni-osnabrueck.de/handle/unios/7786)
- Lawful full text:
  [arXiv:1312.5627v1](https://arxiv.org/abs/1312.5627) and
  [PDF](https://arxiv.org/pdf/1312.5627)
- Verification: arXiv v1 was inspected on 2026-08-01. Page numbers below are
  the printed pages of that 16-page manuscript.

| External claim | Exact locator | SDP translation and status |
|---|---|---|
| A $\langle\alpha,\beta\rangle$-semimodule corresponds to a graded $\mathbb F[t^\alpha,t^\beta]$-submodule of $\mathbb F[t]$. | Introduction, p. 1, and §4, p. 6 | Ambient monomial-module dictionary for SDP-R18b; comparison only. |
| The minimal graded free resolution of the module associated to a lean set is periodic of period two up to degree shift. | Theorem 4.1, p. 8 | External resolution context for SDP-R18b. The exact finite $k[X,Z]$ presentation, determinant, Smith form, and Collatz gauge are proved locally and are not asserted by this theorem. |
| Duality and semimodule syzygy are related, and on isomorphism classes with $q\ge3$ generators they generate a dihedral group of order $2q$. | §6, Lemma 6.1 and Proposition 6.2, pp. 14–15 | A genuine group-action lens on each fixed-rank stratum. It supplies symmetry, not a monotone operation across ranks, and no current SDP theorem depends on it. |

## Claim-To-Source Boundary

| SDP claim or lens | External record | Attribution disposition |
|---|---|---|
| Absolute two-logarithm lower bound in SDP-R15 | SDP-S1 through the verified formulation SDP-S2, Proposition 31; SDP-S3, Lemma 12 is a Collatz cross-check | Logical import from SDP-S2; original attribution SDP-S1 |
| Normalized semimodules and unique minimal generators | SDP-S4, §2 | Known ambient foundation |
| Legal bridge $\leftrightarrow$ embedded normalized semimodule | SDP-R18.4–SDP-R18.6 | Project-specific, proved locally |
| CTF cell poset $\leftrightarrow$ numerical-semigroup gap poset | SDP-R18.7–SDP-R18.8 | Project-specific, proved locally |
| Flat core, gap numerator, valuation law, and coarea identity | SDP-R18.1–SDP-R18.13 | Project-specific, proved locally |
| Descent rank equals minimal generator number | SDP-R18a.1–SDP-R18a.2, with ambient terminology from SDP-S4 | Project-specific identification, proved locally |
| Rational Narayana rank distribution and rational Catalan total | SDP-S4, Theorems 3.6–3.7 | Independently proved locally in SDP-R18a; exact literature agreement under $(\alpha,\beta,r)=(z,u,\delta-1)$ |
| Semimodule syzygy periodicity and dual-syzygy group action | SDP-S4, §5; SDP-S5, §6 | External comparison lens; not a descent theorem |
| Graded semimodule module and two-periodic resolution | SDP-S5, §4 and Theorem 4.1 | Known ambient framework |
| Cyclic $k[X,Z]$ presentation, $X^z-Z^u$ determinant, Collatz specialization, and Knight-unit gauge | SDP-R18b | Project-specific, proved locally |
| Cap filling, generator-excess monotonicity, and the exact $d_0$ boundary formula | SDP-R18c | Project-specific, proved locally; no external import |
| Removable upper-filter antichains, the exact filter-generator formula, and the neutral-filter polynomial test | SDP-R18d | Project-specific, proved locally from the SDP-R18 gap-poset dictionary; no external import |
| Frobenius-coordinate joins and the principal-cone path valuation for arbitrary filter rank | SDP-R18e | Project-specific, proved locally from the two-generator gap-poset order and elementary polynomial valuation; no external import |
| Positive Frobenius weights, exact no-wrap certificates, and the two-sided seam gate for neutral filters | SDP-R18f | Project-specific, proved locally from CTF-R13a and SDP-R18d--SDP-R18e; no external import |
