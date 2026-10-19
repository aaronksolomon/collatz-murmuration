# Independent semantic review of ORCA15/03 §5: UF3 and UF3-R

Reviewer: internal agent `/root/arithmetic_routes`, supporting ORCA15. Date: 2026-10-19 UTC. **Disposition: ACCEPT of the exact §5 assembly below; no mathematical correction required.** This reviewer did not construct UF3 or UF3-R. The earlier independent reviews of their full source proofs are reused, and this receipt checks the newly assembled statement, its constants, scope and current-prior classification.

## Exact revision and inherited receipts

Target: `/workspace/scratch/ab29802e6911/cr15_pass03/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-ORCA15-03-work.md`, 40,889 UTF-8 bytes, full SHA-256 `2c1fd2902ffb8e9fb9322e261519b2e3be9a8cfb79a2439a97fe3db3796167a9`.

The accepted §5 is zero-based byte interval `[21632,30714)`, 9,082 bytes, SHA-256 `9352603a70c7f88d27979a4e558a1c1cbcaec381505e2a725bdbd062a4495e83`. This receipt does not review the surrounding SLOPE, BFS3 or R55 assemblies. Later edits outside the pinned section do not expand this review's scope.

The unchanged source proofs are `support03/actual-continuation-uf3.md`, SHA-256 `e04a37e8ceec13e42e90d017993dfe6d356e9f5b02da245715e090664a41deb0`, and `support03/uf3-root-occurrences.md`, SHA-256 `cc45a3317449d8a8bd4f6a915807b1ae471062b41d186f76ac7251e7a5b21fa8`. Their separate independent ACCEPT receipts are `arithmetic_routes_uf3_review.md` and `arithmetic_routes_uf3r_review.md`. The current-prior absorption is additionally checked against OTTER15B/01 blob `d7e0ae38be793ef1b55f3c6096dabc7ad3d0dde6` and `continuation-fd1-prior-review.md` §5.

## 1. The all-center history construction is preserved

The definitions of \(Q_{\rm hist},A_{\rm hist},c_E,h_E,J_E,\beta_E\) and the threshold agree with the full source. The assembly's \(K+F<u\), together with \(F\ge1\), supplies the source's proper incoming-depth guard. Its explicit lower bounds on \(u\) preserve the moment-repair counts.

The even-modulus point is handled correctly. Both the rounded next source and the rounded outgoing terminal occupy their rational reference's class modulo \(2Q_{\rm hist}\), because the latter difference has an additional factor of three after division by \(2^{e_j}\). Their ordinary seam is therefore in \(2Q_{\rm hist}\mathbb Z\); summing seams gives the needed ordinary moment divisibility. The exponent-one correction step \(4Q_{\rm hist}\) preserves the exact finer native class and changes moment by \(2Q_{\rm hist}\).

For each demanded forward prefix, the exponent sum bound leaves a factor of two after every division. The resulting states are ordinary odd integers, which pays the exact prescribed valuations. The incoming ternary class separately gives the ordinary inverse history through depth \(K\). These histories meet at the same assigned center, with the stated common amplification bound. The strict physical margin follows from \(\kappa>T+3A_{\rm hist}B\). The source/future three-unit assertion and the oldest-past qualification remain distinct.

The fixed-root family, unique real product crossing, both integer endpoint signs and at least two false joins are unchanged source conclusions. At a false seam, the history from the preceding assigned center supplies exactly the further \(F-1\) future valuations at its actual terminal, and the next assigned center supplies at least that many separately. The assembly correctly avoids claiming that the canonical root orbit visits every center or that different histories agree.

For \(K=F=\ell\), the displayed condition makes the large threshold term at most \(u/12\):

```math
3A_{\rm hist}B
=3\beta_E2^{-E}(3\cdot2^{2E})^\ell
\le u/12.
```

With \(T<u/6\), this is below \(\kappa>u/3\). The logarithmic growing-depth assertion and its separate nonempty word supply therefore retain their source meaning.

## 2. The occurrence-root extension retains its exact scope and price

The \(f=K+F+1\) centers in \(J=\{-F,\ldots,K\}\) are exactly those whose declared \([-K,F]\) histories contain phase zero. The stated size guards leave the source's required strict lower bounds on both types of correcting phases in the complement. The enlarged \(A_f,J_{E,f},\beta_{E,f}\) agree with the reviewed proof.

Freezing each relevant center strictly below its reference makes every one of its phase-zero occurrences strictly below \(q_0\), because the forward and inverse transfer multipliers are positive. No mechanical-root equality branch is accidentally removed: \(q_0=M\) still gives a strict constructed occurrence bound below \(M\).

The positive-endpoint product argument preserves the constants. The first free phase lies at forward distance at most \(f\) from each frozen center; the resulting inverse-square comparison costs at most \(4(9/4)^f\). The frozen excess has coefficient \(16/3\), whereas the chosen free decrease has coefficient \(48/7\), in the same positive units. The latter is strictly larger. The exponential price is present in the same physical threshold, rather than treated as an uncharged direction.

The base \(243\,2^{2E-4}\) and the \(O_E(\log\log u)\) loss in equal growing depths match the source. The last paragraph correctly requires a freshly paid \(K+1\) construction, including the enlarged window and guards, if every state of the demanded \(K\)-past must be a three-unit. It does not silently upgrade the oldest state of the original construction.

## 3. First-loss and current-prior classification are correct

The defect valuation criterion, equality case at the first wrong step, and lower bound from the actual root future cylinder are unchanged. The threshold gives a proper first wrong phase in the stated interval \(F\le j\le u-K-1\). Until its source, the actual affine prefix remains below its rational reference and above \(\kappa-d_0>T\); this rules out earlier basin or upper-cap failure on that same root orbit.

The new source comparison is precise: for \(F>1\), the finer nearest root is only known within \(2^{E(F-1)}\) spacings of the coarser native/PIN class. Applying UFLOSS at that radius gives the displayed reduced-denominator prefix budget. The assembly does not incorrectly apply the nearest-member theorem to the coarser class. It explicitly classifies the upper first-loss and cap/basin continuation as absorbed/dependent, retaining the distinct all-center and occurrence-root construction.

Finally, distinct odd sources in a common \(3^K\) class and a common future cylinder have difference divisible by \(3^K2^{N_s+1}\). The UF3 seam error is at most \((3/2)B+B=5B/2\), giving exactly \(2^{N_s}\le5B/(4\cdot3^K)\). The statement remains restricted to that nonzero seam and fixed displacement allowance. It does not cover repaired equality of the two sources or varying words, classes and allowances.

The accepted assembly retains every material omission: exact ordinary product, R53 compensation at this stage, global distinctness, common overlaps and target-required root selection are not asserted. Proof checking was analytic; no numerical research, generated trajectories, computer algebra, Lean/Lake check, installation or remote publication was used.
