# QZALT2 — Updated strongest-prior disposition for the power-target control

Author comparison after reading the newer peer continuations. This is not independent review. The mathematical source `qz-nov01-power-target.md`, SHA256 `ce31d89a29ee69824bb7a4a76881a9f4b7d37a3230d27d39fffc0cfeff885149`, is unchanged. Its section 6 is superseded **for strongest-prior comparison only** by this note.

## Directly read current sources

| Local snapshot | SHA256 | Relevant content |
|---|---|---|
| `resume-sources/2026-11-01-sr02-AGATE2-04-changing-word-continuation.md` | `b5e6335b613dfb9d5e85eb07207a19050cf3398c756af82f38aba4a1801e65b1` | CNR5 changing-word all-time closest return; CNR6 deep-rebound alternative |
| `resume-sources/2026-11-01-sr02-ONYX2-04-work.md` | `e4f58ef46491e9d517a5dea9f3efaa76fe33af2fc805a1bac28f72d91d06d2ce` | Complete one-maximal-odd-run/power-of-two class and uniform all-time precision bound; separate finite unit-return fibers |
| `resume-sources/2026-11-01-sr02-TOPAZ2-03-work.md` | `d7b301af304291139371e76d777296179e76ccf344352b9918b8d3afc5648d1c` | Fixed finite dictionaries with fixed or controlled growing fragment counts, including parity-run dictionaries |
| `resume-sources/2026-11-01-sr02-JASPER2-06-work.md` | `64fa6a6fe73894dd6f1116ac176f1925b5484afa79189d650a0479146a8b4319` | Same-path harmonic-height/time alternative and descent/recovery bound |

These are the inspected source snapshots and retain their own stated review scopes. This comparison does not independently accept their mathematics or transfer review between objects.

## Exact relationship with AGATE2 CNR5

Use the parameters of the unchanged QZALT2 source: odd-run length a, upper-convergent numerator q, b=q-a, K=3^(a-1), and Z=(2^K+1)/3^a. The corresponding upper-convergent CNR5 member has

\[
X_0=2^aZ-1,\qquad Y_0=2^{K-b},
\]

and native minimizing word `1^a0^b`, of length q. Our member is exactly

\[
X=2^bX_0,\qquad Y=2^K=2^bY_0,
\]

with minimizing word `0^b1^a`, also of length q. It starts b halvings before the same odd-run trajectory. For the positive approximants under consideration, both signed residuals are drops, and the proved whole-path minima satisfy

\[
E_*(X)=2^bE_*(X_0),\qquad
\frac{E_*(X)}X=\frac{E_*(X_0)}{X_0}.
\]

Thus the absolute precision in bits `log_2(X/E_*)` is identical. The new logarithmic starting height is `log_2 X_0+b`, so its normalized exponent is slightly smaller. This is an exact dyadic/phase variant of the shared terminal-power mechanism; it is not an independent construction of better precision.

The useful metric distinction is that the dyadic predecessor is now the largest state of its entire orbit. Our member has peak ratio exactly one and first numerical descent at time one, while its minimizing time q still tends to infinity. CNR5's odd-rooted member has relative peak growing like `(3/2)^a`; for positive approximants its first descent is at q. These differing descent/peak observations coexist with exactly the same relative closest-return error. They illustrate dependence on the chosen ordinary start; they add no obstruction to high precision.

ONYX2/04 Entry 3 is the stronger complete-class comparison for the odd-rooted terminal mechanism. Its necessary ternary height price and uniform `Q_*=O(log H/H)` explain why changing the odd-run length within that class does not give a counterfamily. Our initial even prefix changes the recorded phase and peak; it does not escape the terminal-admission mechanism.

## Disposition of other exploratory lines

The product-identity/low-state alternative and the descent-plus-recovery time estimate considered here are absorbed by JASPER2/06 P1–P5 and AGATE2 CNR1/CNR2/CNR6. They are one inherited resource, not new independent charges. A fixed-odd-run-complexity extension is already covered by TOPAZ2/03 with dictionary `{0,1}` and is not pursued as a new result.

The remaining attempted alternative releases the exact power-of-two endpoint and bounded fragment count: tune additive cancellation in a long native word while preserving its integer entrance and endpoint on the same orbit. Choosing a real affine fixed point and a nearby integer alone does not preserve the word's native cylinder. Increasing a fixed cylinder lift also changes the residual by the determinant. No unbounded admitted family with `Q_*` bounded away from zero has been produced by this attempt. The missing step remains simultaneous native word admission and small signed endpoint displacement; neither the successful terminal control nor these absorbed restrictions decide it.

A read-only check of Rozier–Terracol, [*Paradoxical behavior in Collatz sequences*, arXiv:2502.00948v5](https://arxiv.org/html/2502.00948v5), Appendix B, found no supplied unbounded adjacent-return construction. Its `T^j(n)=n+1` analysis and conjectural finite-list discussion are not an infinite family. Its Theorem 2.4 also explicitly supplies the general affine remainder ceiling used in the alternate short-horizon derivation. No finite basin or numerical exclusion from that paper is imported here. This is a specific source check, not an exhaustive novelty or impossibility claim.
