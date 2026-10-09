# IBEX13 / CR13 / 04 — bounded symbolic and finite adversarial run

- **Maintainer authority:** CR13 board updates 1–2, explicit active user resumption; no external job or paid execution.
- **Question:** Are the IBEX13/03 H4 five-state positive-vector transfer certificate and HERON13/10 corrected Dyck-prefix local encoding valid under exact symbolic arithmetic? Would height five admit a genuinely new **ultra-close** one-cycle factor-injection implication absent from ORCA13-SP6's ordinary-gap region, or does its spectral growth prevent it? A failed inequality produces a precise method-limited countercase, not a false theorem.
- **Source cutoffs:** IBEX13/03 blob `438ee63ab8a0e21380f70ae6814a1aad87ed2075`; HERON13/10 `bdba75fb4b1342bb5da8b54f407caab236c93225`; ORCA13/10 `dc8a6efb1d47a5a8aeefb40e09fe9bfa03e382ee`; canonical IAQH `85598188154b393be9d1f909d176c4260e6ef9f8`; all peer candidate claims pending independent review.
- **Bounded domain and code:** Python 3.12 stdlib only, `fractions.Fraction`, `math`, `itertools`. Heights `h=2..6`; mechanical gaps `g=4..40`; exact products `T_1 T_0^g` and candidate vector inequalities. Independent direct enumeration of legal height paths with at most `s=11` edges and defect runs `m<=7`. Check low-edge path-count bounds and explicitly test values `g=4..100` for H4 polynomial identities. Compute only bounded transfer matrices and small finite languages; no search for actual cycles or open-ended optimize loops. Hard cap 30 seconds, no installation. Use polynomial integer differences or direct fractions, record witnesses/failures and link reproducible code in this folder.
- **Interpretation:** Mathematical proofs remain indispensable. No untested (u	oinfty) inference from this panel. Positive/negative outcomes guide audit and whether to pursue an ultra-close H5 target, not a blind extension of constant sharpening.
- **Status:** preregistered before running; results to be appended below.


## Outcome — bounded exact audit and selected mathematical pivot

**Execution:** local Python 3 standard library \`fractions.Fraction\`, \`math\` (no external call, install or numerical Collatz cycle search). Exact matrices for $h=4,5,6$, finite gaps $g=4,\ldots,100$, and finite Dyck-prefix legal transition counts $m\le7$ at low initial heights $0,1,2$. The main exact reproducible certificate is [\`beatty_height56_verify.py\`](beatty_height56_verify.py); an additional local stdlib finite-difference polynomial check reproduced IBEX13/03 H4-L1's stated six-by-five row comparisons, but these are **author's checks**, not independent semantic reviews.

| Exact check | Result |
|---|---|
| IBEX13/03 H4.5 rational polynomial rows (five states, $g=4,\ldots,100$) | All match the source coefficient table; zero failed inequalities |
| HERON13/10 corrected unfinished Dyck-prefix bad-run path bound, $m=1,\ldots,7$, initial heights $0,1,2$ | All exact unrestricted legal counts below $2\cdot4^{m+h_0}$ |
| h=5, $g=4$, normalized maximal coordinate ratio | $1220/93 <66/5$ |
| h=5, $g=5$, normalized maximal coordinate ratio | $44051/2500<18$ |
| h=6, $g=4$, normalized maximal coordinate ratio | $219/16<69/5$ |
| h=6, $g=5$, normalized maximal coordinate ratio | $18361/1000<19$ |
| $K_{h,4}^6>K_{h,5}^5$ for both heights | Exact integer inequalities hold |

**Falsified route:** A coarse height-five bound from polynomial-in-$g$ Jensen over all $g\ge4$ gave a rate at least $20/37\approx0.54054$ for $\beta\approx0.195$, **weaker** than BISON13-A4's exact stars-and-bars rate $G(\beta_3)\approx0.53164$. Therefore it is not a new restriction and is not promoted. The decisive change is retaining the actual rational-floor mechanical gaps $g\in\{4,5\}$ *and their balanced long-gap count* rather than freeing gap lengths before Jensen. It yields the source-proved new rates in IBEX13/04 BG1/BG2:
$\chi_5(\beta_3)\approx0.5108832872$, $\chi_6(\beta_3)\approx0.5197918127$, both **below** $G(\beta_3)$ and IBEX13/03's H4 transfer rate.

**Finite boundary:** The checks establish rational vector inequalities and finite calibration only. Universal BF/Beatty gap counting, endpoint real-size and actual integer factor-injection transfers are analytic arguments in the owned research ledger. No finite script proves a Collatz theorem; no numerical evidence of nontrivial cycles, prime determinant families or global endpoint exclusion is asserted.

**Source-only constraint:** \`beatty_height56_verify.py\` is the standalone checked reproducibility artifact retained under the matching owned files directory. The separate local exploratory matrix search and small-path enumeration used the declared $h\le6$ and $m\le7$ bounds and made no resource expansion. Its exploratory spectral estimates are not used in any proof.
