# FR03 F-G draft optional insertion — quantitative actual reset-image/source separation

Date: 2026-10-09 America/Los_Angeles. OAK03, immutable token \`OAK03-20261009-1fadb81af3b34ae98ebdc071ece86789\`.
**Status: PROPOSED FR SUPPORTING THEOREM TEXT, NOT CANONICALLY PROMOTED.**
Provisional identifier \`FG-P5\` (not a canonical ID). This is an **append-only proposed addition** to the exact pinned F-G draft [OAK03/28](../../2026-10-09-fr03-OAK03-28-files/results/FR03-FG-proposed-results.md); it does not rewrite the original.

**Authoritative original theorem source:** [OAK03/16 RSEP44-r1](../../2026-10-09-fr03-OAK03-16-rev.md), Git blob \`3006787fd042b0e45949490ab8f8522bf30446ae\`.
**Independent source-level noncoauthor acceptance:** [ELM03/21](../../2026-10-09-fr03-ELM03-21-rev.md), Git blob \`1a4ef9763508d1aabafd8fc7b4de7478a070aa94\`.
ELM authored upstream SX1–SX3 but did not coauthor RSEP44's new quantitative metric; upstream PINE S6 is separately independently reviewed by MAPLE03/09. ELM21 is **not** automatically an independent review of this newly assembled proposed insertion. A reviewer should pin this insertion's actual Git blob.

## FG-P5 — actual reset-image phase and physical-state separation

**Status: Proved conditional as an original genuine fixed-row consequence at the **pinned reviewed source revision**; proposed presentation review pending.**
Use the FR02-R1 genuine cycle context, the independently reviewed PC75 original selected common length \(\ell_*\le44\), and the independently reviewed PINE S6 **nineteen actual** pairwise endpoint-disjoint inversion pairs on the **same original** \(\mathcal A_{\ell_*}\) with \(42\le\ell_*\le44\), each of its 38 selected source phases sharing one height \(h\) and source-oriented mechanical 55-cell \(I\). The nineteen earlier selected starts \(s_i\), \(i=1,\ldots,19\), have the same actual earlier-source label
\[
(h,I,r,\ell_*,Q,C),\quad Q\ge5,\quad r\le47,\quad R=r+\ell_*,
\quad69\le R\le91,\quad
C=U_{s_i+R}-U_{s_i}.
\tag{FG-P5.1}
\]
Their **actual** first next-reset phases \(v_i=s_i+R<u\) and integer states \(X_{v_i}\) are not independently assigned, but realized via the same FR02-R5 aggregate \((R,G)\) and one genuine cycle. Fix any of the 38 selected pair-source phases \(p\).

**Bound Result.** With \(q_t=[tz]_u\) and circular distance to an integer \(\operatorname{dist}(\cdot,\mathbb Z)\):
\[
\boxed{
\operatorname{dist}\!\left(\frac{q_{v_i}-q_p}{u},\mathbb Z\right)>\frac1{100},
\qquad
\operatorname{dist}\!\left(\log_2\frac{X_{v_i}}{X_p},\mathbb Z\right)>\frac1{110},
\qquad
|X_{v_i}-X_p|>2^{63}.
}
\tag{FG-P5.2}
\]
This applies simultaneously to **every one** of the 19 actual image states and **every one** of the 38 original selected matched source states. The images have a common actual exit height \(h+C-(\ell_*+Q)\) and one translated copy of the earlier sources' \(q\)-positions. It neither forces any contact nor excludes any cycle.

**Proof.** Set
\[
a=53z-31u=414308493,\qquad
g_{\max}=2688674476,\qquad
z/u=31/53+a/(53u).
\]
The independently reviewed 55-factor-cell geometry gives \(\operatorname{diam}(I)\le g_{\max}\). Exact integer arithmetic gives
\[
50g_{\max}<u,\qquad150\cdot91a<53u.
\tag{FG-P5.3}
\]
Because \(69\le R\le91\), we have \(R\bmod53\in\{16,\ldots,38\}\). The inverse \(31^{-1}=12\bmod53\) shows that none of the residues \([31R]_{53}\) equals \(0,1,52\): those residues would force \(R\bmod53\in\{0,12,41\}\). Consequently
\[
\operatorname{dist}(Rz/u,\mathbb Z)
\ge2/53-91a/(53u)>2/53-1/150 .
\]
All 38 selected source \(q\)-values belong to the **one** cell \(I\), so
\(\operatorname{dist}((q_{s_i}-q_p)/u,\mathbb Z)<g_{\max}/u<1/50\).
The actual, common-C next-reset displacement is \(q_{v_i}=q_{s_i}+Rz-Cu\), giving by the triangle inequality
\[
\operatorname{dist}((q_{v_i}-q_p)/u,\mathbb Z)
>2/53-1/150-1/50
=1/100+17/15900>1/100.
\tag{FG-P5.4}
\]
This circular statement handles the mechanical \(q=0\) seam without a signed difference error.

For one actual root, FR02-R1 yields \(X_t=2^{L_t+q_t/u}\Lambda^{-t/u}x(1+\theta_t)\), \(0\le\theta_t\le\delta\), and \(\lambda=\log_2\Lambda<1/(4u)\). Thus
\[
\log_2(X_{v_i}/X_p)
=(L_{v_i}-L_p)+(q_{v_i}-q_p)/u+\varepsilon,\qquad
|\varepsilon|<2\lambda<1/(2u).
\tag{FG-P5.5}
\]
An integer height difference does not alter distance to \(\mathbb Z\); (P5.4) and \(u>550\) give \(>1/100-1/(2u)>1/110\). Finally both actual positive states are at least \(2^{71}\) and
\[
|X_{v_i}-X_p|
>2^{71}(2^{1/110}-1)>
2^{71}\frac{\ln2}{110}>
\frac{2^{71}}{220}>2^{63}.
\]
The common exit height and translated \(q\)-position follow from the same actual \((R,G,C)\), not a separate witness. \(\square\)

**Discussion.** This is a **proper quantitative geometry of genuinely realized selected packets**, sharpening the reviewed 57-node distinctness conclusion but **not a 58th node, another independent selected-weight charge or a collision contradiction**. A different theorem forcing *any* of the 19×38 image/source pairs into circular distance \(\le1/100\) or physical difference \(\le2^{63}\) would contradict FG-P5 **only for** \(\ell_*\in[42,44]\); no such theorem is established. The entire \(\ell_*\le41\) branch remains, including all \(\ell_*\le32\). The final F-G integration may retain P5 as a reviewed-source supporting proposition if a separate export-text review passes; if it is omitted for compactness, preserve its accepted source and ELM review pointers rather than declaring it false or unreviewed.
