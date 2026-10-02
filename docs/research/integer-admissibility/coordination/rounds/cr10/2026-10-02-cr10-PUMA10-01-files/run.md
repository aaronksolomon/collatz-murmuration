# PUMA10/01 bounded check R0 — preregistration

Owner/token: PUMA10 / `PUMA10-c2bba809-106d-49ef-90e5-4a04cfbcd483`.
Status: registered before research execution. No central E1 run.
Source object: PUMA10/01 M1, commit `8c5c44ef85244dade8a8cb2c33036ee4d9e08015`.
Purpose: falsify indexing, rooting, containment or numerator errors in P1–P2 and the proposed shared-defect periodic-swap family. This is a deterministic sanity check, not a census of zero parents or an empirical scale law.

## Frozen proposed family

For integers r>=3, r+2<=d<2r and m>=3, set v=1^r 0^(d-r), v'=1^(r-1) 0 1 0^(d-r-1). Change the last zero in the first block only to one, producing v* and v'*. Define W=v* v^(m-1), W'=v'* v'^(m-1). The intended row is n=md,u=mr+1,z=m(d-r)-1; retain only D>1 and gcd(n,u)=1 when labeling the pair cycle-facing legal. The proposed difference of their parity arrays is d-periodic with zero period sum. Every indexed block length divisible by d should therefore agree. Intended containment: W' is the child, each moved one occurring one position later.

Put A=3^r,B=2^d,a=2^(r-1),D=B^m-3A^m. The proposed numerator difference Delta obeys

(B-A) Delta = a D + 2 a B A^(m-1).

This predicts gcd(D,Delta)=1 for every positive D, not a neutral filter. Each word remains an actual legal word, not a freely assigned affine numerator. Full zero-parent, containment-minimal zero, original integer-orbit and cycle-ceiling hypotheses are NOT supplied.

## Allowed checks and caps

One local CPU process; Python standard library only; no package install, network, service or paid call. Hard cap 100,000 candidate records, n<=20,000 for named large constructed words, output <=200KB. Stop on the first failed asserted identity, cap exhaustion, or 35 seconds of process time. No enlarged rerun is authorized by this record.

1. All binary words with 1<=n<=9, grouped by each single indexed window length. Verify that observed fiber sizes equal the uniform-residue-class formula, and that gcd(n,k)=1 fibers are singletons. At most 8,194 word/length records.
2. Construct all r=3..10, d=r+2..2r-1, m=3..12 with positive D and coprime row; verify prefix legality, reconstructed bridge constraints, proper containment, exact numerator formulas, gcd(D,Delta)=1 and all indexed length-d and length-2d window counts. At most 400 constructed pairs.
3. Named approaching-critical prototypes d/r in {8/5,65/41,485/306}; use 90-digit Decimal logarithms only to select a candidate m one or more integers beyond ln(3)/(d ln(2)-r ln(3)), requiring gcd(d,mr+1)=1. Verify 2^(dm)>3^(rm+1) exactly. Skip a prototype exceeding n=20,000, do not extend the cap. Check the same exact identities and record actual criticality, row size and word length separately. Decimal values are diagnostics, never exact proof certificates.

## Outcomes and successor

A failed identity/rooting/containment/gcd check falsifies the corresponding claim and must be preserved. Passing checks support only the displayed formulas; the infinite family and near-critical transport require an analytic proof. A skipped large prototype is a cap disposition, not a failed family. A neutral or zero parent is not expected or required; do not label these legal rational controls as integer cycles. Productive successor: prove the explicit coprime near-critical scale construction, or retain only the positive-domain finite/general conditional family with its failed transport boundary. Save code and compact output beside this record and request independent proof review.
