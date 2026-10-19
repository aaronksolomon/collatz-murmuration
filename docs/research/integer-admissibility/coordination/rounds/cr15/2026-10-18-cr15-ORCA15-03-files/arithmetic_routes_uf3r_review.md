# Independent delta review of UF3-R

Reviewer: internal agent `/root/arithmetic_routes`, noncoauthor of UF3-R, supporting ORCA15. Date: 2026-10-18, America/Los_Angeles. Disposition: **ACCEPT within the stated scope**.

Exact reviewed artifact: `/workspace/scratch/ab29802e6911/support03/uf3-root-occurrences.md`, 11,909 UTF-8 bytes, SHA-256 `cc45a3317449d8a8bd4f6a915807b1ae471062b41d186f76ac7251e7a5b21fa8`. This is a separate delta review; the unchanged UF3 dependency remains accepted at SHA-256 `e04a37e8ceec13e42e90d017993dfe6d356e9f5b02da245715e090664a41deb0` by the earlier receipt `arithmetic_routes_uf3_review.md`, SHA-256 `ab7772fd365a928a5d5bea5b7d4a1566f878ea2a9cd58d584f7e478daef8a0a2`.

Independence: the reviewer did not construct UF3-R, select its frozen interval or product domination argument, or provide its constants. The separately co-developed product/moment slope note does not supply a premise of UF3-R. Review consisted of hand algebra and source/document reads; no numerical search, generated data, formal check, installation, external call, or remote publication occurred.

## 1. Moment repair and the remaining positive direction

The frozen interval has exactly \(m=K+F+1\) phases, because the imposed size condition implies \(m<u\). The inequalities

\[
p_*>u/3-1-m\ge u/6,
\qquad r_*>u/[2(E-1)]-m\ge u/[4(E-1)]
\]

follow from \(u\ge6(m+1)\), \(u\ge4(E-1)m\), and the original detuning count estimates. In particular more than two exponent-one phases remain available.

The unchanged \(2Q_{\rm hist}\)-moment divisibility and moment-error bound allow the same bounded corrections on those remaining exponent-one phases. No frozen coordinate is modified. The uniform baseline error remains \(C\), since the correction size and original class step are the same as in accepted UF3.

For the positive direction, the weighted total supplied by the remaining higher-exponent phases exceeds \(u\); this permits positive weights on all remaining exponent-one phases while reserving one weight equal to one. Dividing the total among the nonreserved phases uses the same bound \(p_*-1>u/12\) and yields the stated weight ceiling \(12Vc+1\). Thus the direction is positive exactly outside the frozen interval, zero inside it, and has exact zero moment.

## 2. Every declared root occurrence

A center's phase interval is \([j-K,j+F]\) modulo \(u\), with length less than one cycle. It contains phase zero precisely when \(j\in\{-F,\ldots,K\}\). These are exactly the frozen centers. Every forward or backward affine transfer coefficient is positive, so each such center's strict negative displacement from its reference remains negative at its root-labeled occurrence. The earlier physical proof supplies positivity and the basin bound. Therefore every declared root occurrence satisfies \(T<z<q_0\le M\), including the mechanical equality case \(q_0=M\).

This is an occurrence-level cap statement on every declared local history. It does not identify different histories sharing an index label. The oldest-past-state unit qualification and the fully priced \(K+1\) replacement remain necessary and are correctly retained.

## 3. Product domination and the enlarged price

The endpoint displacement bounds follow directly from
\(4J_{E,m}Q_{\rm hist}-C\ge A_mC\). The lower endpoint is strictly below the reference at every phase, so its product exceeds one.

At the upper endpoint, choose the first free phase \(j_*=K+1\). Every frozen phase precedes it by between one and \(m\) steps along the original word. Iterating
\(q_{i+1}+1\le(3/2)(q_i+1)\), with \(q_i>1\), gives
\(q_{j_*}<2(3/2)^m q_j\) at every frozen phase. This uses only that short interval and does not import a global height or reference-ratio bound.

The frozen logarithmic excess is at most
\(16mC(9/4)^m/(3q_{j_*}^2)\). The free phase decreases the logarithm by more than
\(A_mC/(14q_{j_*}^2)=48mC(9/4)^m/(7q_{j_*}^2)\), because its value is below \(2q_{j_*}\). The comparison \(48/7>16/3\) is strict. Hence that one free phase dominates all frozen excess, and all remaining free phases help. The upper product is strictly below one.

All the bounds used here, notably \(q_j>2C\) and \(q_j>B\), follow from the new threshold. The enlarged radius is charged through \(\beta_{E,m}\); the argument does not use a free increase in available displacement.

The real product remains strictly decreasing because every free coordinate increases. The reserved unit weight still makes full lattice admission require an integer parameter. Thus there is one real product root and at most one integer parameter root, with ordinary integer attainment still open.

## 4. Growing depths

The ceiling bound
\(J_{E,m}\le A_m(c_E/2+1)\) is valid for \(A_m\ge1\), so
\(\beta_{E,m}\le\gamma_EA_m\). For \(K=F=\ell\), direct multiplication yields

\[
A_{\rm hist}B
\le216\,2^{-E}\gamma_E(2\ell+1)
\left(243\,2^{2E-4}\right)^\ell.
\]

This agrees with the displayed constants \(C_E^{\rm occ}\) and \(G_E\). The logarithmic choice with the denominator \(2\log_{G_E}u+1\) bounds \(2\ell+1\) and therefore implies the finite inequality. At sufficiently large rows the depth is positive, the frozen-phase count conditions hold, and \(K+F<u\). The rate tends to infinity with the explicitly stated \(O_E(\log\log u)\) loss. No optimality or survival of all other word exclusions is being inferred.

## 5. First loss, source comparison, and retained limitations

The UF3 first-wrong-valuation argument uses only the same root rounding, the same modulus, and a threshold of the same form. Replacing \(\beta_E\) by the larger \(\beta_{E,m}\) preserves every inequality. Hence \(F\le j_{\rm first\ wrong}\le u-K-1\) remains valid, with cap and basin paid up to the source of that step. The local delay of \(F-1\) additional correct exponents at every false assigned join also survives.

The comparison to earlier selected-family occurrence-root bounds is appropriately retained. The new result is the specified uniform bounded-word, growing two-sided history, fixed-window moment and product-range conjunction. It is not the first instance of an occurrence-level root cap.

Acceptance does not extend to exact product, R53 compensation at the mixed endpoint, global distinctness, consistent overlap, all-word hard-target coverage, or a generic obstruction to every root/word repair. The manuscript expressly excludes those conclusions. The proper first loss remains a refinement for the displayed nonreference root. No mathematical correction is required for this reviewed revision.
