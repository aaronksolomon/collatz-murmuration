# QZREV2 — Factor-capacity and first-hit defect prior audit

**Reviewer:** QZREV2, independent prior auditor for QUARTZ2.  
**Date:** 2026-11-01 UTC.  
**Scope:** focused source comparison for the proposed fixed-end mechanical-core obstruction and finite first-hit height/support/defect bounds. This is **not independent signoff on a final assembled theorem or numerical table**. No numerical execution, trajectory run, remote edit, basin assumption, external period/local-minimum-count floor, or source-existence premise was used.

## 1. Main disposition

The mechanism is substantially **already adopted**. In particular:

- IATI-R1 EIGER-W6 proves the finite interval inequality \(S_I\le(v_I+2)b_h\); with no local edits, it gives exactly \(S_I\le2b_h\).
- IATI-R2 BIT1 bounds selected distinct factors by changed-bit incidence plus a Hamming ball around mechanical factors.
- IATI-R4 proves the aligned bit-distance bound \(E_{\rm bit}\le2S_+\) and converts factor demand into support and original positive cost.
- UT-R22 already combines first-crossing height control, factor injectivity, \(2s\) changed physical bits, and mechanical factor complexity to obtain \(n\le(2s+2)B_s(n)\), then a square-root support and endpoint-slack bound.

The proposed use of the **actual finite entrance cap**, the **irrational first-hit reference** \(f_t=\lfloor t\log_2 3\rfloor\), and the exact first-hit defect \(\Delta\) can be a useful **finite prior corollary / specialization**. The referenced canonical statements use different reference words, populations, and costs. Therefore mechanism absorption does not by itself establish pointwise numerical dominance over the proposed finite SR02 bound. Conversely, a new numerical value from the specialization would not make factor injectivity or information-to-cost coupling a newly discovered principle.

The strongest defensible promotion description is: a root-sensitive finite first-hit specialization of adopted factor-capacity and support-cost methods, with a separately verified SR02 scalar application. The fixed-end core application should be described as a scoped consequence of the same mechanism.

## 2. Primary source map

| Source | Exact inspected identification | Most relevant statement |
|---|---|---|
| [IATI](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/results/IA-temporal-information-results.md) | Git blob `87500bf97264acf1a348e3a357d5d5ae5e637687` | R1 E05.3–8, EIGER-W6/E08.1–8; R2 E12.4–5; R4 FUJI-SUP.1–5 |
| [UT](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/unbounded-trajectories/unbounded-trajectories-results.md) | Git blob `f88bfa3073c2ee6f52682c3872dbe41f291f8e67` | UT-R8 rational-shadow ceiling; UT-R22.1–7 support-factor barrier and square-root consequences |
| [CBR zero restrictions](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md) | Git blob `c8b439268b28532b0843a965a56ac94837ab9100` | R29 one-sided factor uniqueness; R33 clean-window support/root capacity |
| [RWZ](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md) | Git blob `697a98dcd882bb78991d0fd5e1029f5b414854f8` | R3 conditional root-sensitive factor bounds; R31a exact rational-mechanical complexity; R31b localized-edit dispersion |
| [TRA all-row structure](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/shared-research/tractable-row-atlas/results/TRA-all-row-structure-results.md) | Git blob `d08d6c0501acbdd5aec8fb136771edced1faca82` | S136 factor injection; S137 explicit quadratic/temporal-change floor for \(u\ge512\) |
| [DX factor results](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/preimage-cover/results/DX-factor-results.md) | Git blob `0b6655c828c743d249e37d68ea21bd07f81dd68f` | R18 selected-start edit entropy and finite zero/low-height packing |
| [RR](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/descent-completion/relative-response/results/relative-response-results.md) | Git blob `d56e171dc1788e932a5736aa3511ebf79c2a56c6` | R29.5 finite support/rise/root-loss gate; R29.9 eventual weighted-deficit floor |
| [IA quotient closure](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/results/IA-quotient-closure-results.md) | Git blob `d1e5fbaded3d67573075620a1aa6aff64649ce6a` | R4 quotient factor counting and explicit quadratic; R14 finite defect-tolerant ordinary-factor capacity |
| [AOP](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md) | Git blob `3376cf34eddca6cef70a22285b5576c2111df4b4` | R21 exact first-hit positional defect; R28 affine budget; R40 delay-magnitude cone |
| [SRNP](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md) | Git blob `94c51247dee8be2cc1463d585cac57c8612497fb` | Distinct first-hit/canonical references, actual complementary blocks, native cylinders and current caps |

The repository theory index was used only to locate owning primary sources. Keyword search produced no hits for some identifiers; the primary files above were then fetched and read directly. No claim of exhaustive external or repository-wide novelty certification is made.

## 3. Mechanical factor bound: adopted, with a reference-word boundary

IATI-R1.E05.2–3 uses the **canonical rational** word with odd positions

\[
j_t^{\rm mech}=\lfloor tn/u\rfloor,
\qquad
w_j^{\rm mech}=\lceil(j+1)u/n\rceil-\lceil ju/n\rceil,
\]

and proves \(p_{w^{\rm mech}}(b)\le b+1\) by intercept thresholds. RWZ-R31a strengthens this to exact cyclic complexity \(p^{\rm cyc}(b)=b+1\) on a positive coprime row for \(1\le b<n\). No imported infinite Sturmian theorem is required for those statements.

The proposed first-hit reference uses \(f_t=\lfloor t\lambda\rfloor\), \(\lambda=\log_2 3\), and \(N=\lceil A\lambda\rceil\). It is not the same word as the canonical rational reference \(\lfloor tN/A\rfloor\). The same elementary threshold proof applies to the infinite irrational mechanical coding with one-positions \(\lfloor t\lambda\rfloor\), but this is a change of reference that must be stated.

There is a finite endpoint correction: the next infinite-reference one occurs at

\[
f_A=\lfloor A\lambda\rfloor=N-1.
\]

The length-\(N\), weight-\(A\) first-hit reference instead has terminal bit zero. Its first \(N-1\) symbols agree with the infinite coding. Consequently the cleanest exact finite argument counts windows entirely inside those first \(N-1\) symbols. Equivalently, the full finite reference has at most \(b+2\) length-\(b\) factors, allowing its one terminal boundary factor. A bare assertion that the whole length-\(N\) reference has at most \(b+1\) factors would need its own additional proof.

## 4. Untouched cores and edit capacity: direct prior absorption

IATI-R1 EIGER-W6 takes one canonical legal bridge and a finite interval of its odd blocks. Its physical length is \(S_I\), its local zero-letter edit count is \(v_I\), and every selected physical start is below the safe cylinder scale \(2^{b_h}\). Actual full-\(D\) attainment and primitivity supply distinct integer states. The proof gives

\[
p_{\rm finite}(W_I,b_h)\le(v_I+1)b_h+1,
\quad
S_I-b_h+1\le p_{\rm finite}(W_I,b_h),
\quad
S_I\le(v_I+2)b_h.
\]

The proposed untouched-core calculation \(L-b+1\le b+1\), hence \(L\le2b\), is precisely the zero-edit case of this argument. For an independently supplied native finite segment, full-\(D\) need not be assumed if **actual distinct bounded starting states** are proved directly. A first-descent segment and the source phases of a segment of at most one least period provide appropriate distinctness sources; an arbitrary native finite first-hit word should not silently receive that property. For a full-period target the terminal state equals the initial state, so the hypothesis must concern the selected/input states, not all \(N+1\) boundary states.

RWZ-R31b separately proves the cyclic localized-edit bound

\[
p_W^{\rm cyc}(b)\le s+2b
\]

when all edited bits fit in a cyclic interval of size \(s\) and \(s+b-1\le n\). It is another direct comparator for fixed-end completions with an untouched long middle. Its reference remains the canonical rational mechanical word.

A lower bound on maximum state from \(L\le2\lceil\log_2(H_{\max}+1)\rceil\) is a **necessary height price for that declared untouched-core class**. To turn it into a lower bound on the entrance, retain a proved peak/entrance upper estimate for the same completed word. It is not a universal exponential-launch theorem for all first-hit words or all words with the same counts.

## 5. Support, maximum delay and defect: what the proposed specialization changes

For an actual first-hit word with \(p_t\le f_t\), set

\[
d_t=f_t-p_t,\qquad d=\max_t d_t,\qquad
r=\#\{t:d_t>0\},\qquad
\Delta=\sum_t q_t(1-2^{-d_t}),\quad q_t=\tfrac13 2^{-\{t\lambda\}}.
\]

AOP-R21 already supplies this exact defect and the support price. AOP-R40 supplies the forced delay-level cost. The proposed maximum-state bound

\[
H_{\max}<2^d(3v+A)
\]

comes from the same finite affine sum and the prefix coefficient envelope; it is sensitive to the actual entrance \(v\), unlike a row-uniform polynomial cap. With \(B=\lceil\log_2(3v+A)\rceil\), \(b=B+d\) is therefore a valid strict dyadic state scale.

The aligned one-position argument giving bit distance \(E_{\rm bit}\le2r\) is the exact finite analogue of **IATI-R4.FUJI-SUP.1**. The at-most-\(bE_{\rm bit}\) contaminated-window estimate is the \(k=0\) case of **IATI-R2 BIT1**. After the terminal correction above, it yields the proposed shape

\[
N-1\le(2r+2)(B+d).
\]

When \(r>0\), first appearances of levels \(1,\ldots,d\) can be separated from the other \(r-d\) positive-delay sites. This is a **single partition of the original defect sum**, not permission to add the existing support and height lower bounds independently. The proposed joint expression

\[
12\Delta>r+d-2+2^{1-d}
\]

is consistent with that partition and AOP's positive weights. Its AM–GM elimination leads to the announced square-root shape. A final assembled proof should retain \(r>0\), address the trivial short-word branch, and identify the actual distinct-state assumption. This audit records the comparison and does not substitute for that final semantic review.

The closest existing square-root first-crossing result is **UT-R22**, not merely a general complexity slogan. Its literal domain is the rising first crossings of a hypothetical least-unbounded ladder. With canonical bridge support \(s\), it proves

\[
B_s(n)=\lceil s+2+14.3\log_2n\rceil,
\qquad n\le(2s+2)B_s(n),
\]

and then an explicit square-root support floor and additive endpoint-slack bound. Its proof uses a rational shadow ceiling, actual distinctness from the ladder, at most \(2s\) changed bits, and mechanical factor complexity. Thus it already contains the same mechanism. The proposed finite entrance-sensitive constants, the irrational first-hit defect, and coverage of descending complementary blocks are different hypotheses/coordinates. They must be compared explicitly rather than importing UT's ladder statement wholesale.

**TRA-S137** is another finite quadratic comparator. For actual least-period cycles with \(u\ge512\), canonical temporal change count \(C\), \(a=\log_3 2\), and \(B_n=\log_3((1000/3)n^{14.3})\), it proves

\[
u-1\le[a(C+1)+B_n+1](C+1).
\]

IAQH-R4 has the corresponding quotient-height version. These count changed canonical gap edges, not the proposed first-hit delayed-odd support or normalized defect. The identical square-root form is not an automatic comparison of the numerical bounds.

## 6. Stronger zero-delay BIT specialization

The proposed selected-start refinement is the appropriate strongest immediate comparison with IATI. At a zero-delay odd start, the direct finite affine formula gives

\[
x_{f_t}<2(v+A/3).
\]

The asserted SR02 entrance/count caps therefore permit the smaller common dyadic depth \(b=21\), independently of remote large delays. This is analogous to IATI-R1's height-local injection, which is likewise insensitive to remote high spikes.

Let

\[
q=\#\{0\le t<A:f_t\ge N-b\},
\qquad
V_k=(b+1)\sum_{i=0}^k\binom bi.
\]

At least \(A-r-q\) zero-delay odd starts have length-\(b\) windows wholly inside the first \(N-1\) symbols. Overcounting the union of positive-delay and terminal exclusions is safe. Changed-bit incidence on the selected finite starts is at most \(bE_{\rm bit}\le2br\), so the exact BIT argument gives

\[
A-r-q\le\frac{2br}{k+1}+V_k,
\qquad
r\ge\max\!\left\{0,
\left\lceil\frac{(k+1)(A-q-V_k)}{2b+k+1}\right\rceil\right\}.
\]

This is a legitimate **finite first-hit/root-cap specialization of adopted BIT1/SUP reasoning**. It uses finite one-word windows, not an independent collection of local paths. No source inspected in this audit contains the identical proposed eleven-count SR02 table. That observation is limited to the primary-source comparison performed here and is not an exhaustive novelty claim.

For \(r>0\), AOP-R21 gives \(\Delta>r/12\). If the scalar lower bound on \(r\) is zero, strict positivity still needs its own reason. The separate full-window bound can provide that in the proposed target regime. The joint \((r,d)\) bound, the selected-start BIT bound, and any fixed-end hull deficit constrain **the same** \(\Delta\). Retain their maximum or a justified joint optimization; do not add them.

## 7. RR, CBR and Farey-domain restrictions

**RR-R29.9 is not licensed numerically at this row.** It states: for every fixed \(0<\eta<\eta_\circ\), there exists an unspecified \(\operatorname{RowCutoff}(\eta)\) such that the weighted deficit exceeds \(\eta u\) on all later common rows. It supplies no effective cutoff placing \(u=6597\) in that range. Its finite R29.5 does remain a comparator, but requires one canonical profile's support/rise/root-loss caps and the depth condition \(2\ell_0<n\). DX-R18.2–6 supplies the exact underlying edit-entropy gates. Neither a limit density nor an eventual onset can be silently substituted for those finite tests.

**CBR-R29/R33** already give capped factor uniqueness and clean-window support/root bounds in the common deterministic-zero context. They use incoming ternary gap cylinders and the same-source envelope; R33's \(\Omega(u/\log u)\) statement has no effective numerical onset. Their finite forms are usable with their actual canonical quantities, but are not identical to the binary first-hit formula.

**RWZ-R3** uses an especially sharp root-sensitive state window, but explicitly requires the determinant-one Farey-child hypotheses of XRS-R12 and strict upper-record hypotheses of CCA-R9 in addition to its cycle context. Those cannot be imported into the SR02 target or both proper blocks without checking them. Its displayed-row basin applications are outside this audit's scope. The unconditional combinatorial RWZ-R31a/b clauses do not carry those extra state-window assumptions.

IATI-R4's asymptotic linear support/loss consequences likewise do not state a finite threshold for this particular row. The exact finite BIT/SUP inequalities are the correct comparator when an effective SR02 number is claimed.

## 8. Effect on the high proper-hit joint cap

Conditional on a final proved lower defect \(\Delta_P>\gamma_P\), \(\Delta_S>\gamma_S\) for the **actual two complementary blocks**, the bounds attach to the same trajectory and can refine the block numerator ceilings. Let

\[
Q_P=2^N/3^A,\quad Q_S=2^L/3^V,\quad
\Lambda=Q_PQ_S,\quad
\mathcal M_A=F_A/3^A,\quad\mathcal M_V=F_V/3^V.
\]

For \(m\xrightarrow{P}y\xrightarrow{S}m\), the exact endpoint equations imply

\[
(\Lambda-1)m
=\mathcal M_A+Q_P\mathcal M_V
-\Delta_P-Q_P\Delta_S,
\]

\[
(\Lambda-1)y
=\mathcal M_V+Q_S\mathcal M_A
-\Delta_S-Q_S\Delta_P.
\]

Thus positive first-hit defect floors strictly improve the corresponding **unpenalized paired first-hit numerator envelope**. To report an improvement over the already adopted global SRNP cap, compare the resulting branchwise bound with that cap and its existing first-loss correction; preserve which of \(m,y\) is the canonical cut. A verified scalar table can make that comparison concrete. The relevant populations are both actual blocks, so this is not the earlier independent-end optimization error.

The result would remain a necessary cap/defect refinement. It would not establish discrete required-numerator membership, a native middle connector, attainment of a selected hull corner, or full-row exclusion. Higher-minimum proper-hit branches, their positive gap, and the larger allowance for the noncanonical endpoint remain explicit until a newly verified bound changes them.

**Audit conclusion:** cite IATI-R1/R2/R4 and UT-R22 as the principal mechanism priors; compare finite launch-sensitive formulas and exact target populations. Retain the new scalar specialization only at its proved finite scope and classify any resulting cap improvement as a dependent prior corollary. A final assembled theorem and scalar evidence still require their own independent review.
