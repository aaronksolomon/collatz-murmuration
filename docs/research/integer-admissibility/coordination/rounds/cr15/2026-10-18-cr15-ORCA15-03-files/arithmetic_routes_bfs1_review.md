# Independent review of BFS1's compensated product-digit straddle

Reviewer: internal agent `/root/arithmetic_routes`, supporting ORCA15. Date: 2026-10-18, America/Los_Angeles. Disposition: **ACCEPT within the explicitly declared scope**, with the R55 limitation below retained. No mathematical correction is required for the reviewed revision.

Exact target: `/workspace/scratch/ab29802e6911/support03/product_geometry_pass03.md`, 26,576 UTF-8 bytes, SHA-256 `dc153c45f76a4acd17316e7f523618f4639d72c73cdcde7f216aacf245fbd621`. The accepted theorem/proof is §§2–7: zero-based byte interval `[2839,21378)`, 18,539 bytes, SHA-256 `fbc613d50dab35ce14c53f5d850606b3c033d731d1038e46636f727cd703d971`. This receipt does not review subsequent BFS2/BFS3 amendments or promote §8's separate alternative.

Independence: the reviewer did not construct BFS1, propose its three-constraint rounding, its group totals, its smoothing pair, or its constants. The reviewer separately co-developed a more general product/moment slope theorem; BFS1 §5's first-digit calculation is checked here as an inherited dependent resource, and this receipt does not serve as an independent review of that separate higher-precision theorem. No numerical search, generated data, optimization run, Lean/Lake work, installation, external-model call, reserved identity claim, or remote publication occurred. Proof checking was analytic, with read-only source and document checks.

## 1. What is accepted, and the stronger R55 boundary

BFS1 constructs two ordinary integer vectors on the **same qualifying original binary word**, with the same fixed assigned root. Each jointly has the declared native outgoing valuations, original PIN depth \(K\), exact moment, source/terminal/past caps and basin, nearly balanced positive and negative reference displacement masses, and product congruence through \(3^{K+m}\). Their exact rational products lie strictly on opposite sides of one.

Both displayed products are unequal to one. The construction does not produce an ordinary integer point between them with product one. It also does not pay global distinctness, common overlap of different reconstructed histories, many true joins, all reconstructed root occurrences below \(M\), or the full endpoint.

**Additional strongest-prior qualification:** by BFS1.19, the endpoint with \(\Pi>1\) has \(H<0\). It therefore fails the necessary positive-first-variation condition for a nonzero exact-product displacement, which follows from AOP-R55's strict convexity identity \(\log\Pi=-H+\mathcal C\), \(\mathcal C>0\). The \(\Pi<1\) endpoint instead has \(H>\mathcal C\) and passes the corresponding lower-curvature necessity. Thus the accepted range straddle is on the stated native/PIN/moment/physical/R53 carrier. It cannot be transferred to a carrier additionally restricted by the stronger R55 first-variation test. This does not invalidate any displayed BFS1 conclusion and is not an independent source of product conservation.

## 2. Integer group totals and the real starting point

For binary exponents, \(4\mathcal M=2S_1-S_2+2p+r\). The count estimates \(p\ge4\) and \(r-p\ge3\) follow from the stated logarithm bounds and \(u\ge12\). Both groups therefore contain a nonroot phase.

Choosing \(S_1^*\) in its native progression nearest the reference total gives error at most \(2\zeta\). The definition \(S_2^*=2S_1^*+2p+r\) is compatible with its progression because the baseline moment is in \(2\zeta\mathbb Z\), so \(4\mathcal M(a)\in8\zeta\mathbb Z\). The two integer parameter totals consequently differ from their reference parameter totals by the same \(\rho_*\in[-1/2,1/2]\).

Fixing the root parameter to zero and adjusting one nonroot parameter in each group constructs the stated feasible real point. Its nonroot parameters lie in \([-1/2,5/2]\), and only the root and those two coordinates have nonzero state displacement. The bound of \(32\zeta\) on its total absolute displacement is conservative and valid. Every vector achieving the selected group totals has exact moment and total signed displacement at most \(6\zeta\).

## 3. Three-constraint extreme-point rounding

The nonempty bounded polytope consists of the nonroot parameter box \([-16,16]^{u-1}\), the two exact group totals, and the prescribed linear first variation. At an extreme point at most three coordinates are strictly inside the box: with more, a nonzero perturbation supported there could satisfy all three homogeneous equalities and remain inside the box in both signs. This argument also covers dependent constraint rows.

Every coordinate at a box endpoint is an integer. Among the at most three nonintegral coordinates, the fractional parts within each group sum to an integer. A nonempty such group must contain at least two, so all nonintegral coordinates lie in one group. Rounding them to adjacent integers with the appropriate number of ceilings preserves their sum, keeps the box bounds, and changes each coordinate by less than one.

The state change from this rounding is supported on at most three coordinates and is less than \(8\zeta\) on each. Combining it with the feasible point's first variation proves \(|H(b)|\le20\zeta/q_{\min}^2\). The parameter box gives \(|b_j-q_j|\le136\zeta\). At least \(u-4\) nonroot coordinates remain at parameters \(\pm16\), each with absolute state displacement at least \(60\zeta\). These inequalities are simultaneous on the one rounded integer vector.

## 4. Same-current transverse pair and product-digit repair

The general first-digit formula agrees with the exact native moment relation. Modulo three, \(2^{e_j+1}\equiv3-2^{e_j}\). A constant predecessor parity therefore makes the first product digit constant along the full moment kernel; opposite predecessor parity gives the displayed unit pair direction. The claim is about the unconstrained arithmetic kernel, with physical admission still separately required.

For BFS1's stronger same-current requirement, let \(t\) count cyclic transitions \(12\), also equal to the count of \(21\). Current-two phases split into predecessor-one and predecessor-two populations of sizes \(t\) and \(r-t\), with \(r-t\ge r-p\ge3\). Removing the root leaves a transverse pair except when \(t=1\) and the root is the only current-two/predecessor-one position. In that exception all current-one phases are nonroot, and their predecessor classes have sizes one and \(p-1\ge3\). Thus the claimed pair always exists.

Opposite moves on this pair preserve both group totals and the root. The product function normalized by \(\zeta\) is three-adically analytic on all \(\mathbb Z_3\), since every varying source remains a unit. Clearing its unit denominator exhibits an integer local polynomial numerator with a unit linear coefficient modulo three and higher coefficients divisible by three. Hence the derivative is a unit throughout, and the elementary digit lift gives a unique residue class modulo \(3^m\).

The centered ordinary representative satisfies the quoted bound. Its two coordinate changes give \(|\widehat b_j-q_j|\le140N_*\) and \(|H(\widehat b)|\le24N_*/q_{\min}^2\). These are ordinary bounded changes; positivity and physical bounds follow later from the displayed threshold, rather than from local-field existence alone.

## 5. The smoothing pair near the reference minimum

Let \(q_a=q_{\min}>16\). The outgoing exponent at \(a\) must be one, because exponent two would reduce it. Its preceding exponent is two, and a preceding pattern \(12\) would also contradict minimality. Hence the two preceding exponents are both two, with reference values

\[
q_{a-1}=(4q_{\min}-1)/3,\qquad
q_{a-2}=(16q_{\min}-7)/9.
\]

If these phases avoid the root, they form the required same-current pair. Their separation is \(4(q_{\min}-1)/9\), and both lie below \(2q_{\min}\).

If one is the root, phase \(a\) and the next available current-one phase give the replacement pair. If \(e_{a+1}=1\), use \(a,a+1\). Otherwise \(e_{a+1}=2\), and \(q_{a+2}=(9q_{\min}+5)/8\); its next exponent must be one, because a second two would yield \((27q_{\min}+23)/32<q_{\min}\). These phases cannot be either preceding root position because \(u\ge12\). Both alternatives have separation at least \(q_{\min}/8\) and reference values below \(2q_{\min}\).

The lower curvature bound \(-\omega'(v)\ge3/(8v^3)\) then yields
\(\omega(q_{\rm lo})-\omega(q_{\rm hi})\ge3/(512q_{\min}^2)>1/(256q_{\min}^2)\). This is a coordinate selection at the actual reference minimum; it does not change the original root convention.

## 6. Exact real signs with the same product digits

The final smoothing moves are multiples of the same-current native step and of \(3^{K+m}\), so they preserve the root, both group totals, native/PIN classes, and the already paid product congruence. This remains true if the Hensel and smoothing pairs overlap.

The smoothing amplitude lies between \(16384N_*\) and \(32768N_*\). Together with the derivative separation, it changes the first variation by more than \(64N_*/q_{\min}^2\) in either direction. Combining this with the previous \(24N_*\) error gives BFS1.19. All final source errors are below \(B_*=2^{16}N_*\).

The reference product identity gives \(\sum_jq_j^{-1}\le2/\kappa\). The Taylor remainder bound follows from \(f''(v)\le7/(9v^3)\), the segment bound \(v\ge q_j/2\), and integration of \(1-s\). Its stated coefficient eight is conservative. The threshold makes the remainder strictly smaller than \(N_*/(8q_{\min}^2)\), far below the first-variation separation. The two exact logarithmic product signs therefore follow, with no rounding, numerical evaluation, or intermediate-value claim over integers.

## 7. R53 compensation and the physical gates

After both pair moves, at least \(u-8\ge4\) of the original large endpoint coordinates remain unchanged. Thus the total absolute reference displacement is at least \(240\zeta\), while its signed sum is at most \(6\zeta\). Consequently

\[
\frac{\min(P_+,P_-)}{\max(P_+,P_-)}
\ge\frac{240-6}{240+6}=\frac{39}{41}.
\]

Every common positive box containing both the vector and the reference contains \(q_{\min}\) and its exponent-one successor, which exceeds \(3q_{\min}/2\). Its lower/upper ratio is therefore below \(2/3\), and its AOP-R53 coefficient is smaller still. Both R53 compensation inequalities hold on each vector. The near-zero signed sum is a construction condition, not an additional universally conserved scalar.

The single displayed physical threshold is stronger than \(\kappa>T+3\cdot4^KB_*\). Together with the original cap margin and positive reference lower bound, this pays all assigned sources, actual outgoing terminals, and reconstructed depth-\(K\) past states on both final vectors. The oldest past state may lack the final three-unit digit; the separately priced \(K+1\) version is correctly stated. Only the assigned source root is below \(M\); other reconstructed root occurrences retain their \(U_0\) cap.

The root stays at its same strict lower reference-class rounding. Full indexed joining would force it to equal the periodic rational root, and one false join would contradict exact moment. Hence each vector has at least two false joins. The proof does not assert an unconditional three-break floor.

## 8. Growing-depth corollary and final scope

The quantity \(12^K3^m\) equals \(4^K N_*\). Its displayed upper bound makes the large term in BFS1.1 at most \(u/12\). With \(u>6T\), the right side is below \(u/4<\kappa\) on the upper-convergent sector. The equal-depth logarithmic choice therefore works eventually, retaining the explicit proper-depth condition. The incoming and product precisions are distinguished, and the extra oldest-state digit changes the paid price.

The selected upper-convergent word supply is not asserted to survive every word-level exclusion. The pointwise theorem covers every original canonical binary word satisfying its actual threshold; it does not cover all exponents, all detunings, or the full target population.

The strongest-prior comparison must preserve the fact that IAHS-R6 already pays compensation with stronger selected-family distinctness and true-history structure, while BISON/BOBCAT already supply finite product lifts. BFS1's accepted conjunction is the uniform qualifying binary-word compensation, product digits, and ordinary product straddle with its stated physical gates. The R55 restriction in §1 of this receipt is essential when interpreting any range-only nonfiring statement. Exact ordinary product and a target-required obstruction across changing outside histories remain open.
