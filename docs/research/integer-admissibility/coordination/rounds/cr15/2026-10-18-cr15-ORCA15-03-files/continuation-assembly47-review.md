# Independent review of the assembled ORCA15/03 §§4–7

Reviewer: internal support agent actual_continuation, supporting ORCA15.
Date: 2026-10-19 UTC.
Disposition: **ACCEPT the exact assembled §§4–7 within their displayed scope. No mathematical correction is required.**

## 1. Exact target and independence boundary

Target: /workspace/scratch/ab29802e6911/cr15_pass03/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-ORCA15-03-work.md.

At the requested checkpoint the whole source has 40,889 UTF-8 bytes and SHA-256 2c1fd2902ffb8e9fb9322e261519b2e3be9a8cfb79a2439a97fe3db3796167a9.

**The independently accepted assembly span is the zero-based byte interval [11163,40889): 29,726 bytes, SHA-256 d30fbcd66c7319e60906c565c8af455659fd3a8f9129d34aa60cf07889d6a5d0.** It begins at the §4 heading and ends after §7 at the then-current EOF. Later appends are outside this receipt.

This reviewer did not construct the SLOPE invariant, higher-order fiber theorem, BFS rounding/product construction, or the new assembled §§4–7. This reviewer did construct the unchanged UF3 and UF3-R premises. Their independent acceptance is therefore supplied by arithmetic_routes' existing receipts, not by the present review. This review independently checks the assembly's mathematical statements, constants, source mappings, new explanation and scope transfer.

The controlling source proofs and prior receipts are:

| Proof source | Exact SHA-256 | Existing independent review |
|---|---|---|
| arithmetic_routes_slope_precision.md | 0d3a6a656c506cb09ce55dddf219870c237c40d6f0f5908dc289c0dfb9762462 | product_geometry_arithmetic_review.md for §§1–8; continuation-slope9-review.md for §9 |
| actual-continuation-uf3.md | e04a37e8ceec13e42e90d017993dfe6d356e9f5b02da245715e090664a41deb0 | arithmetic_routes_uf3_review.md |
| uf3-root-occurrences.md | cc45a3317449d8a8bd4f6a915807b1ae471062b41d186f76ac7251e7a5b21fa8 | arithmetic_routes_uf3r_review.md |
| product_geometry_pass03.md | dc153c45f76a4acd17316e7f523618f4639d72c73cdcde7f216aacf245fbd621 | arithmetic_routes_bfs1_review.md, supplemented by arithmetic_routes_bfs1_r55_supplement.md |
| product_geometry_bfs_future.md | 6def6719aded6e70d96fdf0be0ed5c5a67a7879d7a429a9c1802972949e9f704 | continuation-bfs23-review.md |
| product_geometry_bfs_root.md | afe473ae2a7b24060412c30ae5bb3e88d6c9f498cda4d31cdc5548c009d4544b | continuation-bfs23-review.md |

All these sources are in support03 and have byte-identical copies in the linked ORCA15/03 files directory. Fifteen linked source/receipt/qualification copies were checked for exact equality, including both UF3 receipts and the R55 qualifications. The earlier FD1/current-prior receipt remains separate: continuation-fd1-prior-review.md, SHA-256 34888f2b7c18b62693ba73efcc769a67db7c4af4c6b20bc6709fa158fa49a4db.

No numerical research, generated mathematical data, symbolic-computation run, formal execution, external-model job, identity claim, board mutation, canonical edit or remote publication was performed. Hashes, copied-file equality and document checks are provenance operations only.

## 2. SLOPE §4.1 and §4.2: algebra and the strict depth condition

The assembled product derivative is correct:

~~~math
\partial_j\mathscr P(q)
=-\left(\prod_iq_i\right)a_j\sigma_j.
~~~

The identity \(-\sigma_j^{-1}=q_j(1-3(q_{j+1}-q_j))\) gives the stated cyclic residue equivalence. Common slopes modulo \(3^r\) first force common reference values modulo three; agreement modulo \(3^t\) removes the difference term to order \(3^{t+1}\), successively reaching \(r\). Common reference residues give common powers \(2^{e_j}\) through the original recurrence. Conversely, a common power residue \(s\) makes the constant \((s-3)^{-1}\) the unique cyclic solution modulo \(3^r\), because the cyclic deviation multiplier has three-divisible numerator and unit denominator.

Thus the smallest nonzero slope-difference order equals the smallest exponent-power difference order, including order zero when both parities occur. The same-parity gcd formula and its examples follow from the displayed valuation identity for \(4^v-1\). Constant words are explicitly outside that finite-difference statement.

For a PIN-\(K\) vector, the polynomial Taylor remainder has order at least \(2K\). Subtracting one common slope times exact moment proves the lower bound \(3^{K+h}\mid\mathscr P\). The assembly correctly calls this a pointwise lower bound; it does not turn exactness of the slope order into physical attainment of an exact product-defect order.

On a mutable set \(I\), subtracting the two expansions at the reference cancels the fixed outside changes. Subtracting one mutable slope times the exact moment difference then proves the whole-fiber congruence modulo \(3^{K+r_I}\). It is a result on the entire integer moment fiber, not just the chosen pair line.

The **strict hypothesis \(r_I<K\)** is retained throughout. On the pair line, the displayed quadratic coefficient is

~~~math
A_2=3^{2K}b_ib_j
\left(2^{e_i+e_j+2}X_{ij}-36Y_{ij}\right).
~~~

Its bracket is a three-unit, so its order is exactly \(2K\). The reference linear term has order \(K+r_I\); replacing the reference with the base point changes it only at order \(2K\). Strict \(K>r_I\) therefore preserves its exact order and makes the normalized quadratic affine with unit derivative modulo three.

The passing residual consequently supplies the unique compatible local root and finite root classes as stated. The discriminant has order \(2(K+r_I)\) and normalized unit congruent to one modulo three. The second parameter root has order \(r_I-K<0\), by the sum of the two roots and the integrality of the first one. The assembly correctly restricts that conclusion to this parameter line; it expressly leaves lower-PIN ordinary state values and physical admission outside the conclusion.

The block extension uses the actual ordered affine numerator and native period \(2P_i\), as required. Its quadratic coefficient has order \(2K\) because \(P_iP_jX_{ij}\) is a three-unit while \(A_iA_jY_{ij}\) is three-divisible. The singleton exponent-power formula is not transferred to arbitrary block slopes. Equal-slope blocks remain outside the finite-order theorem.

## 3. SLOPE §4.3: the root digit and the small frozen set

If the nonroot slopes agree through depth \(r\), the root differs at exact order \(s<r<K\), and exact product and moment hold, only the root term survives the Taylor relation modulo \(3^{K+r}\). Its coefficient has exact order \(s\), giving the stated root PIN depth \(K+r-s\).

The assembly retains the direct FD1 treatment of the first-digit \(K=1\) endpoint. It does not apply the strict higher-order hypothesis there. A root already in the deeper residue remains a survivor.

The frozen-set count and \(H_E\) formula agree with the independently reviewed §9 source. With \(B_E=H_E+1\), at most \(f(B_E+1)\) starting windows meet a frozen phase. The mutable-window recurrence gives one common power residue for all remaining initial exponents, hence one actual exponent by the definition of \(H_E\). If it is one, the count hypothesis forces \(n\le3u/2\); otherwise it forces \(n\ge5u/3+1\). These contradict the written mean/detuning conditions.

The nonempty frozen set and sufficient count condition leave at least two mutable coordinates. The statement applies to a small set of independently frozen phase variables; it does not treat linked whole blocks as independent singleton variables.

The high-PIN interface is also correctly restricted. A base point at depth \(K+H_E\) passes the demanded depth-\(K\) residual, because the latter's slope order is at most \(H_E\). Multiplying the native steps by a common power of two preserves the three-adic unit derivative. However, the correction retains only the demanded depth \(K\), unless further divisibility is proved. The assembly explicitly charges the finer base-point size, future precision and actual correction budget.

## 4. UF3/UF3-R mapping and current first-loss attribution

The §5.1 domain, constants, specific residue and threshold match the unchanged accepted UF3 source. In particular, the modulus is the original reference class modulo

~~~math
3^K2^{E(F-1)+e_j+1},
~~~

not an arbitrary finer native residue. The moment-lattice divisibility survives its even common scale. The stated forward exponent-sum bound pays one dyadic digit after every prescribed prefix division; the ternary depth pays the chronological inverse history. The common amplification and threshold pay all declared source, terminal, past and future states on the same family.

The source product signs and unique real parameter crossing are retained at their proper scopes. They are not asserted to yield an ordinary integer product root. The false-join statement retains \(F-1\) further actual valuations on each of its two different continuations, without identifying their states or histories.

The §5.2 frozen interval, count bound, enlarged radius and error constants match UF3-R. All phase-zero occurrences are included exactly because their centers lie in \(\{-F,\ldots,K\}\), with proper-history guards retained. The positive affine sign argument applies to those frozen centers and does not require cross-center overlap.

The positive-endpoint product comparison keeps the exact price of the long frozen window. In common units, the displayed frozen excess coefficient \(16/3\) is below the displayed free decrease coefficient \(48/7\). The enlarged parameter radius is included in the physical threshold. The logarithmic rate agrees with the source's conservative sufficient bound.

The oldest-past-state qualification is stated with the enlarged modulus, window, amplification, counts and threshold. It is not paid by merely relabeling the original depth.

Most importantly, §5.3 has the correct current-prior attribution. The refined UF3 root need not be the nearest root of the coarser native/PIN class. The assembly explicitly applies UFLOSS's general radius theorem at radius \(2^{E(F-1)}\), obtaining the reduced-denominator bound

~~~math
S_j\le E(F-1)+e_0+\lfloor\log_2d_{\rm rat}\rfloor.
~~~

The upper first-loss calculation and physical-before-loss comparison are labeled dependent/absorbed. The lower delay is the actual future cylinder paid in the construction. The same-root statement does not become a generic target exclusion.

The local spacing statement is likewise labeled dependent native arithmetic, with its fixed residue, displacement and nonzero-seam hypotheses retained. It is not promoted to a replacement for the lead's stronger same-vector repair-support theorem.

## 5. BFS3 §6: one simultaneous construction with its full price

The assembled domain is binary and retains \(u\ge6(f+1)\), \(K+F<u\), the specified classes, the same frozen window and all depth definitions. It does not import the broader UF3 alphabet quantifier.

The two exact group totals have the correct moment relation and signed-error bound. The rank-three extreme-point rounding retains the frozen centers and both integer group totals. At most three fractional coordinates can remain, all in one exponent group, so the stated sum-preserving rounding is justified.

Both mutable pair selections are used at their already reviewed scopes. The first same-current/opposite-predecessor pair preserves both group totals and supplies the unit ternary derivative. Its existence uses the contiguous frozen window and the binary counts. The second pair lies near the mutable reference minimum, including the two boundary cases at the beginning of its interval. Neither correction changes a frozen value.

The gradient loss is correctly bounded using

~~~math
q_I^2\le S_fq_{\min}^2.
~~~

The smoothing error is of size \(fS_fN_{\rm hist}\), and the curvature bound is quadratic in that size. The threshold therefore correctly includes \(fS_f^2N_{\rm hist}\), not only one factor of \(S_f\). Its stated constants give

~~~math
|H(x^\pm)|\ge40fN_{\rm hist}/q_{\min}^2
~~~

with opposite signs, while the remainder upper bound is below \(fN_{\rm hist}/(8q_{\min}^2)\). Thus both strict product signs follow on the same final vectors that retain the congruence.

At least \(u-f-7\ge4\) large endpoints survive both pair corrections. Their total absolute mass is at least \(240Q_{\rm hist}\), while the signed total is at most \(6Q_{\rm hist}\). This gives \(39/41\). The reference minimum's exponent-one successor ensures every relevant common-box R53 coefficient is below \(2/3\), so both R53 inequalities are satisfied.

The same threshold is stronger than the original history threshold. Since the frozen values are unchanged, the all-occurrence root bound transfers to these exact product-corrected assignments. The statement carefully does not assign BFS the unique-real-root parameterization of the separate UF3 line.

For equal depths, the source computation gives

~~~math
A_{\rm hist}fS_f^2N_{\rm hist}
<32(2\ell+1)(59049/16)^\ell.
~~~

The displayed bound with denominator \(3\cdot2^{43}\) therefore pays the threshold on the ultra-close row supply, retaining the basin and count guards. The logarithmic growth is across changing rows and available physical intervals, not an infinite-precision construction in one fixed finite carrier.

## 6. §7 correctly rejects both endpoints under the stronger R55 necessities

For a nonreference exact-product point in the proved error box, strict convexity and the uniform remainder estimate require

~~~math
0<H(x)\le\frac{8B_f^2}{\kappa q_{\min}^2}.
~~~

The product-above endpoint fails the strict lower inequality. The product-below endpoint has first variation at least \(40fN_{\rm hist}/q_{\min}^2\), above the uniform upper bound \(fN_{\rm hist}/(8q_{\min}^2)\). Thus neither displayed endpoint passes the full stated necessary R55 interval.

The assembly preserves both consequences that matter: the original weaker R53/native/PIN/moment/history/root/digit construction is still valid, and deleting these two endpoints does not show that the whole integer carrier or the variable-outside union is empty. No intermediate-value argument over ordinary integers is introduced.

## 7. Final scope and review status

**ACCEPT the exact §§4–7 span in §1, no mathematical correction required.** The assembled statements preserve their source domains, strict boundary cases, quantitative prices, independent-review provenance and unpaid gates.

This receipt does not review later §§8+, the new CP1–CP3 note, a new compact export, or canonical adoption. Those are distinct texts with their own review obligations. The subsequently supplied CPR1/09 integration/pruning guidance is consistent with keeping this review local, preserving returned evidence, and separating source acceptance from changed compact acceptance. No new exploration campaign is opened.

No reviewed section or returned mathematical source was edited.
