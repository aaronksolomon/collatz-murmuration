# Unbounded Trajectories Sources

Date: 2026-08-03

Status: authoritative folder-local external-source register and claim-locator
map

Scope: external literature used as a logical import, verification source, or
calibration boundary in the unbounded-trajectories workspace

This file follows the repository
[`external-reference protocol`](../references/README.md) and
[`results-file standard`](../results-file-standard.md). It distinguishes
external logical imports from repository-proved machinery and from comparison
only. Third-party PDFs are not stored in this folder.

## UT-S1. Rhin's Effective Irrationality Measure

Georges Rhin, “Approximants de Padé et mesures effectives
d'irrationalité,” in *Séminaire de Théorie des Nombres, Paris 1985–86*,
Progress in Mathematics **71**, Birkhäuser Boston (1987), 155–164.

- DOI and publisher record:
  [10.1007/978-1-4757-4267-1_11](https://doi.org/10.1007/978-1-4757-4267-1_11)
- Stable book record:
  [Springer, *Séminaire de Théorie des Nombres, Paris 1985–86*](https://link.springer.com/book/10.1007/978-1-4757-4267-1)
- Relied locator: the proposition on original printed p. 160, as specialized
  by UT-S3, Lemma 12, and restated in sign-symmetric form by UT-S2,
  Proposition 31
- Status here: underlying attribution. The exact forms imported below were
  checked through UT-S2 and UT-S3 rather than reconstructed from the French
  original.
- Open-full-text status: no independently verified lawful open copy of the
  original chapter was found in the 2026-08-01 source round.

## UT-S2. Siefken's Sign-Symmetric Form

Jason Siefken, “A Minimal Subsystem of the Kari–Culik Tilings,” *Ergodic
Theory and Dynamical Systems* **37**(5) (2017), 1607–1634.

- DOI and publisher record:
  [10.1017/etds.2015.118](https://doi.org/10.1017/etds.2015.118)
- Lawful full text:
  [arXiv:1410.1572v2](https://arxiv.org/abs/1410.1572) and
  [PDF](https://arxiv.org/pdf/1410.1572)
- Relied locator: Proposition 31, author-manuscript p. 27. For integers
  $u_0,u_1,u_2$ and
  $H=\max\{|u_1|,|u_2|\}\ge2$, it records

  ```math
  |u_0+u_1\log 2+u_2\log 3|\ge H^{-13.3}.
  ```

- Repository translation: UT-R10 substitutes
  $(u_0,u_1,u_2)=(0,N,-P)$ to bound the positive open drift
  $(N\log2-P\log3)$ without a cyclic or positive-cycle hypothesis. UT-R11
  uses the same substitution for one block to reduce all candidates to
  $p\le127$.
- Status: logical import for UT-R10 and UT-R11.
- Verification: arXiv v2 and the author manuscript were inspected in the SDP
  source audit on 2026-08-01.

## UT-S3. Simons--de Weger's Collatz Specialization

John Simons and Benne M. M. de Weger, “Theoretical and Computational Bounds
for $m$-Cycles of the $3n+1$ Problem,” *Acta Arithmetica* **117**(1) (2005),
51–70.

- DOI and publisher record:
  [10.4064/aa117-1-3](https://doi.org/10.4064/aa117-1-3)
- Stable bibliographic record and lawful published full text:
  [EuDML](https://eudml.org/doc/278746)
- Lawful updated author version:
  [version 1.44 (2010) PDF](https://deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf)
- Relied locator: Lemma 12 and its proof, updated-manuscript pp. 9–10. It
  applies UT-S1 with $u_0=0$, $u_1=K+L$, and $u_2=-K$.
- Repository translation: imported CC-R11 states that for $n,u>0$ and
  $\mathcal L=n\log2-u\log3>0$,

  ```math
  \mathcal L>
  \exp[-13.3(0.46057+\log u)],
  ```

  with the consequent determinant corollary

  ```math
  2^n-3^u>10^{-3}n^{-13.3}2^n.
  ```

  UT-R8 uses the underlying two-log estimate through the direct AB envelope,
  while UT-R13.9 uses the displayed determinant corollary directly. UT-R11
  instead uses the stronger sign-symmetric UT-S2 form.
- Status: logical import for UT-R8 and UT-R13 through CC-R11; also a
  verification source for the Collatz specialization independently imported
  from UT-S2 by UT-R10--UT-R11.
- Verification: the updated author version was inspected in the SDP source
  audit on 2026-08-01.

## UT-S4. Lagarias's Rational-Cycle Framework

Jeffrey C. Lagarias, “The set of rational cycles for the $3x+1$ problem,”
*Acta Arithmetica* **56**(1) (1990), 33–53.

- DOI:
  [10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53)
- Lawful full text:
  [publisher record and download](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/56/1/106574/the-set-of-rational-cycles-for-the-3x-1-problem)
  and [EuDML](https://eudml.org/doc/206298)
- Relied locator: Theorem 2.1 and equation (2.1), printed p. 36, including the
  rational periodic coordinate attached to a parity vector
- Repository translation: UT-R8 calls $\rho(w)/(2^n-3^u)$ the rational
  shadow-cycle coordinate. Its domination identity is proved locally and does
  not import an integer-closure conclusion from Lagarias.
- Status: framework attribution and verification source; no external step is
  needed for the local subtraction proof in UT-R8.
- Verification: the primary-source locator was checked in the repository
  reference audit on 2026-07-20 and reused on 2026-08-01.

## UT-S5. Bařina's Verified Basin

David Bařina, “Improved Verification Limit for the Convergence of the
Collatz Conjecture,” *Journal of Supercomputing* **81** (2025), Article 810.

- DOI and publisher record:
  [10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0)
- Lawful open full text:
  [Brno University of Technology repository](https://www.vut.cz/www_base/vav_priloha.php?prilohaID=298514&vavID=197809)
- Relied locator: Table 10, printed p. 12, verifies every initial value below
  $2^{71}$. The conclusion on printed p. 13 says that the work pushes the
  verification limit to $2^{71}$ but is not relied on for the table's strict
  boundary wording.
- Workspace use: comparison boundary only. The high first-descent panel in
  UT-E1 begins at $2^{71}+1$ so that it does not merely resample this verified
  basin. No exact result in the current unbounded stack depends on the basin.
- Verification: the table, strict-boundary wording, and conclusion were
  checked in the repository literature matrix on 2026-07-25 and rechecked on
  2026-08-01.

## Repository Import Map

| Unbounded result | Repository imports | Scope retained |
|---|---|---|
| UT-R5 | [SP-R1](../integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-results.md#sp-r1--triangular-address-recurrence-and-zero-tail-equivalence) | Unique parity-cylinder residue modulo $2^n$ |
| UT-R8 | [AB-R8](../ab-minimax/ab-minimax-results.md#ab-r8--ab-minimax-theorem), [CB-R1--CB-R3 and CC-R11](../cycle-bounds/cycle-bounds-results.md), [CRF-R3, CRF-R6, CRF-R7, and CRF-R14](../integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md) | Fixed-row rational minimax, top-row reduction, direct envelope, explicit two-log bound, and open-shadow bridge walls; no cyclic divisibility is imported |
| UT-R9 | [CRF-R6](../integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md), [SP-R1--SP-R3](../integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-results.md) | Legal bridge coordinates for the nonmechanical inference and exact suffix pinning |
| UT-R10 | [SDP-R11--SDP-R11a](../integer-admissibility/descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md) | Exact open descent balance and positive Syracuse embedding |
| UT-R12 | The cyclic Smith-form comparison in [CRF-F3](../integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md#crf-f3--cyclic-smith-normal-form) | Comparison only; the rectangular open-chain Smith form is proved locally |
| UT-R13--UT-R14 | [CRF-R10](../integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md), [CC-R11](../cycle-bounds/cycle-bounds-results.md), [SDP-R18f--SDP-R18h](../integer-admissibility/descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md), and [SDN-R3a](../integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md) | Direct mechanical envelope, explicit two-log row floor, closure-free positive mass, $24D$ filter spacing, fixed-charge ladder, and the coprime no-wrap estimate; no full-zero decoding is assumed |
| UT-R15 | [CRF-R47](../integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md), [CBR-R2.14](../integer-admissibility/direct-exclusion/central-bridge/results/central-bridge-results.md), and [SDP-R18](../integer-admissibility/descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md) | Coprime Knight/flat-core identities and boundary extraction, evaluated in the explicit nonzero endpoint-charge fiber |
| UT-R16 | [CRF-R24](../integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md) | Mixed-radix cylinder composition only; both lift quotients are proved locally to vanish |
| UT-R19 | [SDP-R18j--SDP-R18k](../integer-admissibility/descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md) | Unit mechanical residue, closure-free charged first-phase and finite-ideal arguments, and the terminal positive-mass valuation; the full-zero primitive-ground conclusion is replaced by the exact charged gcd |
| UT-R20 | [SDP-R18k](../integer-admissibility/descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md) | Positive-filter valuation and carry corridor for fixed-charge comparable rungs; cycle closure is unused |
| UT-R21 | [IA-R2.28](../integer-admissibility/results/ia-canonical-results.md) and [SDP-R18l.7--SDP-R18l.8](../integer-admissibility/descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md) | Universal support wall and bottom-predecessor combinatorics only; the cycle-facing $1867/934$ floors and their consequences are not imported |
| UT-R22--UT-R23 | UT-R6, UT-R8--UT-R9, UT-R13--UT-R14, UT-R21, mechanical factor complexity, the charge-free predecessor classification [SDN-R7g.1--SDN-R7g.2](../integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md), and the exact sparse checker named in UT-R23 | The height bound is derived locally from the bridge gap identity and UT-R8 shadow cap, then combined with open-orbit no-repeat factor injectivity; the all-gcd one-bottom shapes are derived directly from the temporal predecessor rule, and the finite certificate is cited directly rather than through UT-E2 |
| UT-R24 | [SDN-R3b.5, SDN-R3c, SDN-R7a.1, and SDN-R7d](../integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md), with the equivalent mechanical cofactor factorization [IA-R3.29](../integer-admissibility/results/ia-canonical-results.md) | Unconditional bottom-seam-antichain exclusion, seam-cell positive mass, mechanical cofactor divisibility, and prefix-local carry algebra after replacing the periodic point by the physical start; SDN-R7c's cofactor floor is explicitly not imported |
| UT-R25 | [SDP-R18i](../integer-admissibility/descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md) and UT-R15.2c | The nonterminal resultant construction is rederived in the explicit nonzero endpoint-charge fiber; the zero-target polynomial is not substituted |
| UT-R26 | UT-R13--UT-R14, UT-R21--UT-R23, [IA-R2.28](../integer-admissibility/results/ia-canonical-results.md), and the charge-free predecessor rules in [SDN-R7g.1--SDN-R7g.2](../integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md) | The temporal bottom formula, support-to-bottom injection, and typed no-wrap mass argument are valid for ordinary and full-sheet rows; the one-bottom certificate is invoked directly, without full-zero cofactor divisibility |
| UT-R27 | UT-R22, UT-R26, the ordinary coprime bottom-weight argument UT-R14.2b, and the full-sheet noncoprime estimate [SDN-R3a.5](../integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md) | Bottom-to-height control is combined with factor injectivity and the physical open-path mass budget; no cyclic support floor is used |
| UT-R28 | UT-R13, UT-R22, UT-R26--UT-R27, and the fixed-charge ladder | The charged-level horizon and wrap budget use only positive mass, support, bottom weights, and the physical endpoint-charge identity |
| UT-R29 | UT-R13--UT-R14 and the closure-free positive-filter valuation argument of [SDN-R7f](../integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md); the global window in UT-R29.5 additionally uses [IA-R7.1](../integer-admissibility/results/ia-canonical-results.md) and [CC-R11](../cycle-bounds/cycle-bounds-results.md) | Endpoint phase pins, comparable-rung valuations, skip windows, two-sided carry lock, and atom equivalence transfer to every positive fixed-charge row; full-zero content is not imported |
| UT-R30 | UT-R22--UT-R24, UT-R26, [SDN-R7a.1](../integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md)/[IA-R3.29](../integer-admissibility/results/ia-canonical-results.md), and the charge-free two-bottom classification inside [SDN-R7g](../integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md) | The support classification and finite horizon survive; the correct charged cofactor relation is retained. SDN-R7e's full-zero cofactor content and the principal SDN-R7h--SDN-R7i conclusions do not transfer |
| Section 10 bridge consequences | [COI-R1--COI-R4](./charged-order-ideal/charged-order-ideal-results.md) | The affine leaf, all-row neutral-child/ballot theorem, protected sheet seams, and proper-power charge gate are imported at their proved finite-segment scope; no unbounded-tail transport is inferred |

## Attribution Boundary

The suffix-minimum ladder, defect-sensitive floor lift, rational-shadow
domination, support--factor obstruction, open-chain Smith form, endpoint
charge, charged-ground arithmetic, charged resultant, and two-sided descent
CRT are project-specific results proved in
[`unbounded-trajectories-results.md`](./unbounded-trajectories-results.md).
The AB, CRF, selector-phase, SDP, and SDN files supply repository imports only
under the hypotheses displayed there. In particular, no cyclic divisibility,
cycle support floor, full-zero resultant, or integer-admissibility conclusion
is transferred to an open trajectory.
