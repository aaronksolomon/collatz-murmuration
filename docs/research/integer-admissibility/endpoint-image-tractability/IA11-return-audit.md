# IA Direction 11 Theory-Return Audit

Date: 2026-08-17

Status: completed claim, overlap, proof, and notation audit

Source snapshot:
[`IA11-sync-return-20260817.txt`](./snapshots/IA11-sync-return-20260817.txt),
SHA-256
`7e682580413a5bb1b6db48c20b1fbfc1e09a2a25862d3426f9a46f5ae9ed7657`.

## Disposition Summary

| Return package | Disposition | Canonical home |
|---|---|---|
| Canonical legal necklace section and rotation coverage | Verified and promoted as a combined corollary of `CRF-R6`--`CRF-R6a` and `AOP-R7.2` | `EIS-R1` |
| Meet--join/component collision identity | Verified for every finite poset; promoted with the flat-core specialization | `EIS-R2` |
| Target-blindness of collision/fiber data | Verified after restricting the claim to unanchored, translation-invariant data | `EIS-R3` |
| Unit subset-sum lemma, cube saturation, multiplicity, and first miss | Verified; promoted with the explicit condition $M\mid D$ and the `SZA-R7` unit-direction bridge | `EIS-R4` |
| CRT coverage complex | Verified; notation repaired and promoted | `EIS-R5` |
| Fixed Bézout-ray rational evaluation, span, exact coverage, and sublinear-degree exclusion | Verified after separating fixed-ray hypotheses from arbitrary transport notation | `XRS-R18` |
| Quantitative cross-row additive bandwidth | Verified as a direct strengthening of `XRS-R1a`, not a separate architecture | `XRS-R1a.5` |
| Scalar cocycle rigidity | Existing theorem; no duplicate promotion | `XRS-R3` |
| Farey torsion firewall and one-obstruction seam system | Existing `XRS-R1a`, `XRS-R13`, and `XRS-R15`--`XRS-R17`; strategic interpretation retained only in the ledger/direction | Existing XRS stack |
| Carry-defect permutation barrier | Existing theorem and discussion; no duplicate promotion | `GES-R6a` |
| Complete Catalan-row exclusion | Existing theorem; the scale comparison is retained as route interpretation, not a new exclusion | `CCA-R1` |
| Row-local nontraction principle | Accepted only as a typed synthesis of named mechanisms, not as a universal impossibility theorem | Direction 11 and ledger |

## Proof Repairs And Scope Controls

1. The collision decomposition includes the diagonal $K=U$ separately; the
   connected dichotomy concerns nonempty $U\setminus K$.
2. Minimal signed connected-component circuits are an organizing object, not
   a proved classification of all such circuits.
3. Small-divisor saturation is conditional on $M\mid D$. It does not promise
   a small divisor of any prescribed size on every row.
4. `IA-11/D4` is therefore discharged only through the available
   linear-modulus range, not for all growing determinant factors.
5. The multiplicity exponent is used only when
   $\lfloor(z-1)/(M-1)\rfloor\ge1$; under $M\le z$ this condition is
   automatic.
6. The fixed-ray theorem uses the inverse Knight unit $\alpha$ and a fixed
   positive Bézout pair $aU-bZ=1$. It does not identify the rational number
   $3^b/2^{a+b}$ with an ordinary integer before reduction modulo $D$.
7. The moving-core exclusion depends on flat-core coefficients in
   $\{-1,0,1\}$ and on one fixed ray. It is not a theorem for arbitrary
   cross-row families.
8. The statement that neighboring-row maps carry a vanishing fraction of an
   obstruction additionally needs a row family with $\log_2|D_i|\sim n_i$.
   Only the unconditional image bound is promoted.
9. The return's recommendation to call D4 and D5 globally discharged is
   narrowed: D4 is linear-scale partial discharge, while only the fixed-ray
   fixed-core branch of D5 is discharged.

## Symbol Reconciliation

| Received notation | Canonical disposition |
|---|---|
| $Z_{u,z}(M)$ | Replaced by descriptive $\operatorname{Hit}_{u,z}(M)$ to avoid the established twisted Fourier sum $Z_\chi$ and pervasive row coordinate $Z$ |
| $\mathcal K_{u,z}$ | Replaced by $\operatorname{CovCx}_{u,z}$ to avoid the arithmetic quotient/rung-set $\mathcal K$ family |
| $\omega_g$ for flat-core cell weight | Kept theorem-local as $\omega_M(g)$; canonical $\omega_t$ remains the rooted mechanical weight |
| $E(I)$ | Typed by modulus as $E_M(I)$ |
| $R_{a,b}(P)$ | Replaced by $\operatorname{RayInt}_{a,b}(P)$ to avoid the canonical cylinder residues $R_j$ |
| $R_\Delta$ | Typed as $\operatorname{RayInt}_{a,b}(C_\Delta)$ |
| $F_j$ for uncovered cofactor | Replaced by descriptive $\operatorname{uncov}_{D_j}(\Delta)$ |
| $r_{12}$ | Existing canonical $\operatorname{rdet}_{12}$ |
| $\mathfrak b(u,z)$ | Not promoted; the proposed hardness parameter has no present cross-workspace use |

No frozen state packet was edited. No computation was run or authorized by
this audit.
