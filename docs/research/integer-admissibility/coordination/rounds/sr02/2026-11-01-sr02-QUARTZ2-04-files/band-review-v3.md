# QZREV2 — Independent review of shared source/image capacity, revision 3

Review date: 2026-11-02 UTC. Source wave: QUARTZ2/04, 2026-11-01 America/Los_Angeles. Analytic review only; no numerical research program, native iteration, search, formal checking or remote write.

## 1. Exact source and review independence

Reviewed file: qz04-band-capacity-v3.md.

~~~text
SHA-256 e8168df271a0e781e82177a72c08a55d095d8a7f2721675e4fbfbd4afee40bcd
~~~

The file was read in full and its document hash checked. Its prerequisite revision 2 has SHA-256 2aa69f491b7c0f804b07d9aacb517fc457517d51e3f8d2476b1cbe081b530b1b and is independently accepted in qz04-band-review.md, SHA-256 a08dedf01cddbac986f45cf54924e9c7f907a004038d95d52a847f7abde93f5c. That unchanged review is reused.

**Independence qualification:** I previously derived the same small $d\le952$ feedback corollary now used in C.11, in qz04-prior-audit.md, SHA-256 b7797575d5f7748e442898204926cddd9fc0d446a2fb846b017042534a5db5c6. I can check its arithmetic here, but this receipt must not be its sole independent review. A separate noncoauthor should accept C.11's application of the SRNP return inequality, old cap and four-unit lattice. I did not author the new shared-cell/shared-image inequality or its rank specialization.

| Component | Disposition |
|---|---|
| C.2–C.10: interval cells, strict lattice count, shared source/image capacity, $h\ge885$ | **ACCEPT independently.** |
| C.11: old-cap $d\le952$ and $m\ge c-952$ | **Mathematically confirmed; prior reviewer-authored component. Separate independent acceptance required.** |
| C.12–C.16: rank localization, one canonical defect and $m\le c\le915479$ | **ACCEPT independently conditional on C.11 as the stated input.** No mathematical correction is required. |
| C.17 and all-branch scope | **ACCEPT independently.** |
| Later feedback or new scalar specializations | **Not reviewed by implication.** This receipt covers the pinned single-pass source only. |

## 2. Word cells are genuine connected intervals

Revision 2 proves that each of the first $b$ cumulative floors of the increasing, right-continuous degree-one lift has at most one threshold on the initial coordinate interval. Their joint vector therefore partitions $I=[m,2m)$ into at most $b+1$ half-open intervals.

The additional assertions in C.2 are sound:

1. The vector is coordinatewise nondecreasing, so it cannot leave a value and later return to it.
2. A fixed exponent word recovers the vector by summing its exponent-minus-one labels. Consequently the same word cannot occur on two separated cells.
3. Right continuity assigns a threshold to the right-hand word. Coincident thresholds do not create an isolated third word; empty cells can simply be omitted.

Thus every retained $J_w$ is one nonempty half-open interval of positive length, the cells partition the entire real band, and their lengths sum to $m$. The proof does not assert that all points in a cell are native integer sources.

## 3. C.4: the strict three-unit lattice constant is correct

For an interval of length $\ell>0$ and one class of step $M$, the maximum number of representatives is $K=\lceil\ell/M\rceil$. Half-open endpoints matter here: two representatives separated by exactly the interval length cannot both be included.

The representatives have consecutive progression indices. Since $M$ is a power of two, every three consecutive representatives contain one multiple of three. With fewer than $K$ representatives the bound remains valid because $K-\lfloor K/3\rfloor$ is nondecreasing in integer $K$. Therefore

\[
N_w\le K-\lfloor K/3\rfloor
\le\frac{2K+2}{3}
<\frac{2\ell_w}{3M_w}+\frac43.
\]

The last inequality is strict even when $\ell_w/M_w$ is an integer, since $\lceil t\rceil<t+1$ always holds. The constant $4/3$ is a safe worst-case boundary allowance; no equidistribution or average residue proportion is used.

The exact cylinder modulus remains $M_w=2^{E_w+1}$. Its factor two comes from oddness of the terminal odd state, as already reviewed in revision 2. Counting source representatives with this modulus is legitimate even though the final state itself is not a physical source among the preceding $E_w$ parity bits.

## 4. C.6–C.8: image lengths can be shared

On one word cell every one of the $b$ odd-to-odd branch exponents is fixed. Hence the iterate is one affine map

\[
F_m^b(x)=\frac{3^b x+\rho_w}{2^{E_w}},
\]

with positive derivative $3^b/2^{E_w}$. There is no additional discontinuity inside that cell: a branch change at an earlier iterate would change the fixed exponent word. Its image is a half-open interval contained in $I$.

The reviewed $F_m$ is injective as a map of $I$ to itself, despite its gap. Its iterates are injective. If images of two disjoint cells shared a point, two different source points would have the same iterate, contradicting injectivity. Thus the image intervals are genuinely disjoint, including their assigned endpoints, and their total length is at most $m$. Surjectivity is neither true nor needed.

The normalization is exact:

\[
\frac{\ell_w}{M_w}
=\frac{\ell_w}{2^{E_w+1}}
=\frac{|F_m^b(J_w)|}{2\cdot3^b}.
\]

Summing gives

\[
\sum_w\frac{\ell_w}{M_w}\le\frac{m}{2\cdot3^b}.
\]

The number $L_b$ of actual internal cyclic starts is at most the sum of the eligible source counts in these disjoint cells. Applying the strict count from §3 therefore yields

\[
\boxed{L_b<\frac{m}{3^{b+1}}+\frac{4(b+1)}3.}
\]

This is one improved capacity calculation. The source lengths and image lengths are linked by the same affine map; they are not two independent budgets added together.

For comparison, replacing every $M_w$ by the rounded lower modulus $M_b$ and using only $\sum_w\ell_w=m$ also proves the intermediate C.5 estimate. The displayed $b=6$ calculation gives $L_6<1894958/3072<617$, hence $L_6\le616$ and $h\ge855$. Its contribution is not added to the stronger image result.

## 5. The selected depth and cyclic endpoint accounting

For $1\le b<u$, each high odd state is contained in exactly $b+1$ of the cyclic windows of $b$ transitions. Arbitrary overlap is permitted. Thus

\[
u-(b+1)h\le L_b.
\]

At the selected depth $b=5$, with the imported old cap held at $m\le933143$,

\[
L_5<
\frac{933143}{729}+8
=1288+\frac{23}{729}.
\]

Its integer value is therefore at most 1288, and

\[
6h\ge6597-1288=5309,\qquad h\ge885.
\]

This count uses odd-to-odd windows, not physical windows of length five. It includes both odd endpoints, permits high states to spoil overlapping windows, and uses distinct actual integer starts from least period. No peak bound or assumed word grammar has been inserted. The two explicitly displayed depths do not establish optimality over depths.

## 6. C.11: correct narrow input, with the independence qualification retained

The canonical SRNP-R8 bound is $(Q-1)960407<983$. Its actual returning first-hit block gives $y<Qm$. Using only $m\le933143$,

\[
d=y-m<(Q-1)m
<\frac{983\cdot933143}{960407}<956.
\]

The final cross-products, $917279569<918149092$, are correct. Both actual proper entrances are $3\bmod4$, so $d$ is a positive multiple of four and $d\le952$ follows.

For early proper orientations $c=y=m+d$, while for late proper and full-first-hit orientations $c=m$. Hence $m\ge c-952$ in every branch. Neither the revision-2 output cap nor the new revision-3 output is used.

This is a valid deduction, but it is the same one I supplied in the earlier audit. The independent acceptance obligation for this narrow component is therefore assigned elsewhere, as disclosed in §1.

## 7. Revised canonical rank threshold and the single defect

Retain the independently reviewed canonical clean-slot estimate

\[
X_j<2^{r_j/u}(c+2203).
\]

Given C.11 and $c\ge914000$, a high clean slot has

\[
2(c-952)\le2m\le X_j,
\]

and consequently

\[
s(j)=u-r_j
<u\log_2\left(1+\frac{3155}{913048}\right)<33.
\]

The rational certificate is correct:

\[
6597\cdot81\cdot3155=1685896335
<1687312704=33\cdot56\cdot913048,
\]

using $\ln2>56/81$ and $\ln(1+x)<x$. Therefore all clean high slots are among ranks 1 through 32.

Removing those 32 ranks regardless of their actual status leaves at least $885-32=853$ high advanced slots, all of distinct ranks at least 33. Their minimum rank sum is

\[
33+\cdots+885=\frac{853\cdot918}{2}.
\]

The already accepted single-slot inequality

\[
q_j(1-2^{-d_j})>
\frac1{12}+\frac{\ln2}{12u}s(j)
\]

then gives precisely

\[
\Delta_C>
\frac{853}{12}
\frac{7\cdot853\cdot918}{243\cdot6597}.
\]

The proof charges the same canonical slot contributions once. It does not add the original first-hit defect, AOP run-tail loss, or a second product cost.

## 8. Resulting scalar ceiling and its exact scope

From the canonical return identity and imported bounds $C/D<960484$, $1/\eta>604$,

\[
c<
960484-
604\left(\frac{853}{12}
+\frac{7\cdot853\cdot918}{243\cdot6597}\right).
\]

The source's exact subtraction is correct:

\[
604\left(\frac{853}{12}
+\frac{7\cdot853\cdot918}{243\cdot6597}\right)-44999
=\frac{2835162}{4809213}>0.
\]

It gives $c<915485$. The largest integer below that threshold in residue classes 7 or 11 modulo 12 is $915479$. The case $c<914000$ already satisfies this ceiling. Thus, conditional on C.11 as reviewed input, the conclusion is

\[
\boxed{m\le c\le915479}.
\]

All proper and full-first-hit orientations, including both minimum sectors, are covered. No neutral seam, extra local minimum, external period floor, verified basin, all-state height ceiling or return-connector existence is assumed. The conclusion does not cap every other cycle state or exclude any remaining first-hit branch.

The only capacity input is the previous $933143$ cap. Any later deliberate feedback using $915479$, or any new depth, rank threshold or scalar floor, is a separate theorem or calculation and is not accepted by this receipt merely because the present proof is accepted.

## 9. Episode refinement and prior classification

For $0<h<u$, the maximal cyclic low runs contain exactly

\[
L_b=\sum_i(\ell_i-b)_+
\]

internal windows. Since $\ell_i\le b+(\ell_i-b)_+$, the strict capacity implies

\[
u-h<bq+\frac{m}{3^{b+1}}+\frac{4(b+1)}3.
\]

This accepts C.17. The no-high whole-cycle case must retain the separate cyclic count rather than inserting an arbitrary seam, as the source does. No-high and no-low treatments do not create an additional visit or a connector.

Revision 2's prior classification continues to apply. The native cylinder and affine transport are existing infrastructure; the new improvement retains the actual word cells and their common disjoint image rather than giving every word a fresh copy of the whole band. The normalization in C.6 is compatible with the usual transport between binary source cylinders and ternary endpoint restrictions. It is not a new independent arithmetic resource.

AOP-R38's run-tail-to-first-hit-defect transfer remains an appropriate partial comparator. It does not supply the present band-derived native visit count or the all-branch canonical localization. The inspected novelty claim should remain a scoped repository comparison, not external novelty certification.

## Disposition

**ACCEPT independently** the new cell/image theorem, its strict constants, the $h\ge885$ specialization and episode refinement. **ACCEPT independently conditional on C.11** the revised rank transfer and $m\le c\le915479$ consequence. C.11 is mathematically correct but requires a different independent reviewer because of my prior authorship of that narrow corollary. No proof repair was found. No numerical-reproduction or feedback-completeness claim is made.
