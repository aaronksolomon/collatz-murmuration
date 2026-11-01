# QZREV2 — Independent scope review of assembled first-hit root caps

**Reviewer:** QZREV2, independent noncoauthor reviewer of this assembled bound.  
**Date:** 2026-11-01 UTC.  
**Scope:** exact formulas, inherited hypotheses, branch coverage, strictness and residue rounding. No numerical research execution, scalar table evaluation, trajectory run, or remote edit. This is not an independent reproduction of the underlying SRNP certificates or the future scalar table.

## 1. Reviewed premises and disposition

The selected local component theorem was read in full, including its §5 same-root interval-width refinement:

- `resume-local-capacity.md`, SHA256 `b95938d6265f7179731ac8537e63724d58f71fc1e08b5d1202a1144e96141110`.
- QZNUM2's independent semantic review, `resume-defect-review.md`, SHA256 `3eead85ef3364f20f3921cc40c2ec7241d7004068938a6245bd2181321fec3d1`, including its explicitly supplied §7 full-period strengthening.
- Canonical [SRNP](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md), Git blob `94c51247dee8be2cc1463d585cac57c8612497fb`, common context and R1/R2/R4/R5/R8.

The independently accepted component theorem gives, on each actual SR02 first-hit block of length \(N\), weight \(A\), and entrance \(v\),

\[
R_N:=\left\lceil\frac{N-44}{23}\right\rceil>0,
\qquad
\Delta=\frac{F_A-\rho(W)}{3^A}>L_N:=\frac{R_N}{12}.
\]

The source is one actual native first-hit word with distinct source states. SRNP supplies \(N\ge485\), \(A\le6597\), and \(v\le961387\), so the selected depth 21 is licensed. On the full-period first-hit branch only, SRNP-R5 gives maximum advance at least two, and the reviewed strengthening is

\[
\Delta>303/8.
\]

**Verdict: ACCEPT all four proper-branch rational cap formulas and the full-period cap proposed in the assignment, subject to precisely these premises.** The component theorem's strict lower bound gives a strict numerator upper bound, which is retained throughout. No formula requires a second independent witness. The comparison with an evaluated new global integer cap remains the scalar table's task.

## 2. Proper-branch notation and actual-cycle equations

Fix one actual proper branch. Let the actual first block be

\[
P:m\longrightarrow y=m+d,
\qquad |P|=N,\quad |P|_1=A,
\]

and the **actual complementary first-hit return** be

\[
S:y\longrightarrow m,
\qquad |S|=M,\quad |S|_1=B.
\]

Here \(N+M=10456\), \(A+B=6597\), and

\[
D_P=2^N-3^A>0,\qquad D_S=2^M-3^B>0,
\qquad D_{\rm full}=2^{N+M}-3^{A+B}>0.
\]

Use lowercase \(p=\rho(P)\), \(s=\rho(S)\) to distinguish their numerators from their words. Set

\[
U_P=F_A-3^A L_N,\qquad
U_S=F_B-3^B L_M.
\]

Then \(p<U_P\) and \(s<U_S\). If either proposed upper bound were nonpositive, it would already contradict the positive actual numerator; no division by that upper bound is needed in any accepted formula.

The actual endpoints satisfy

\[
2^N y=3^A m+p,\qquad
2^M m=3^B y+s.
\]

These equations are on one native least-period cycle. SRNP-R1 explicitly proves that the returning suffix is first-hit, so the same local theorem applies to it; it is not an arbitrarily chosen completion. Its proper source states exceed its own entrance \(y\), even though its final endpoint is the smaller value \(m\). This is exactly the source-state, rather than endpoint, premise used by the interval-width proof.

## 3. Paired numerator caps — ACCEPT

Composing the two actual equations gives

\[
D_{\rm full}m=3^B p+2^N s,
\qquad
D_{\rm full}y=3^A s+2^M p.
\]

All coefficients and denominators are positive. Hence

\[
\boxed{
m<\frac{3^B U_P+2^N U_S}{D_{\rm full}},
\qquad
y<\frac{3^A U_S+2^M U_P}{D_{\rm full}}.
}
\]

The factors \(3^B,2^N\) in the minimum-rooted equation and \(3^A,2^M\) in the other-root equation are essential. Exchanging them or adding the two differently normalized block defects without these factors would change the statement.

This is an exact affine composition of two losses on disjoint consecutive source blocks of one word. It is legitimate combination, not an assumed independence or an additional third repayment charge.

## 4. Positive four-unit gap caps — ACCEPT

SRNP-R1 and R8 supply \(d=y-m>0\), \(d\in4\mathbb Z\), hence \(d\ge4\). The first-block equation can be written in either form

\[
p=D_Pm+2^Nd,
\qquad
p=D_Py+3^Ad.
\]

Since \(D_P>0\), \(p<U_P\), and \(d\ge4\),

\[
\boxed{
m<\frac{U_P-4\,2^N}{D_P},
\qquad
y<\frac{U_P-4\,3^A}{D_P}.
}
\]

These are bounds from the actual outward block \(P\). The returning block has negative displacement from its own entrance, so it must not be given the same positive-gap substitution. The uniform choice \(d\ge4\) is safe; it is a necessary coarse lattice condition, not a claim that every allowed root residue can attain gap four.

For each endpoint, intersect its paired cap with its first-block gap cap and all inherited bounds. Independent rounding of these upper bounds remains valid, but it does not prove that either endpoint cap is attained or that the two extrema can be attained simultaneously.

## 5. Residues of the second endpoint — YES, inherited for every proper branch

The conclusion

\[
\boxed{y\equiv7\text{ or }11\pmod{12}}
\]

is justified for every actual proper branch; it is not restricted to the early branches where \(c=y\).

SRNP-R1's proof states that **both actual first-hit entrances** have first two source inputs odd. An even first input would contract at the first step, and the prefix \(10\) would contract at the second step, whereas all relevant first-hit blocks have length at least 485. The two initial odd inputs force the entrance to be \(3\pmod4\). Every state of a positive cycle is prime to three: an odd step leaves the multiples of three and later steps cannot recreate three-divisibility; a positive cycle cannot contain only even steps. Combining these facts gives residues 7 or 11 modulo 12 for both \(m\) and \(y\).

Thus all three quantities \(m,y,c\) lie in those two residue classes in the proper case, with \(c\) one of the first two. This licenses individual residue rounding for \(y\) even in a late branch. It does **not** license replacing \(y\)'s inherited height allowance by the old canonical cap when \(y\ne c\).

## 6. Full-period first-hit cap and canonical rooting — ACCEPT

For the actual full-period first-hit word, put

\[
U_{\rm full}=F_{6597}-\frac{303}{8}\,3^{6597}.
\]

The full return equation is \(D_{\rm full}m=\rho(W)\), so the reviewed full-period defect gives

\[
\boxed{m<\frac{U_{\rm full}}{D_{\rm full}}.}
\]

Here \(c=m\) is justified directly. Write \(\varepsilon=n-u\lambda>0\). At every nonempty proper boundary, first-hit expansion gives \(j-a_j\lambda<0\). Therefore

\[
uj-na_j=u(j-a_j\lambda)-\varepsilon a_j<0.
\]

The initial cut is the strict maximum of the centered walk; it is the actual canonical cut. Thus the accepted formula is

\[
\boxed{c=m<U_{\rm full}/D_{\rm full}.}
\]

The full-period strengthening is valid for both low and high numerical minima. SRNP-R5's H1 exclusion is a theorem about the entire full-period-first-hit language, not merely its low-minimum sector. Conversely, it supplies neither the extra level-two slot nor the component-count improvement for a proper block. Use the generic \(L_N\) there unless an additional hypothesis is independently proved.

The full-cycle terminal state equals the initial state. This does not violate the accepted component theorem: its \(n\) source states are distinct, and the terminal boundary is not one of the factor-injected source starts.

## 7. Coverage and canonical-cut table

| Target branch | Canonical cut | Defect premise available | Scope of the assembled cap |
|---|---|---|---|
| Full-period first hit, any allowed \(m\) | \(c=m\) | Full-period \(303/8\) strengthening | Bounds the common minimum/canonical root |
| Proper split \(i=0,\ldots,4\) | \(c=y\) | Generic \(L_{N_i}\) and \(L_{N_{9-i}}\) on the two actual blocks | Use the accepted \(y\) caps for \(c\), and the \(m\) caps for the minimum |
| Proper split \(i=5,\ldots,9\) | \(c=m\), \(y>m\) | Same generic two-block premises | Use the \(m\) caps for \(c\); retain the separately proved \(y\) cap |

SRNP-R4 has already excluded the earliest \(i=0\) branch and every proper branch with \(m\le68052\). Consequently surviving proper targets have \(m\ge68059\). A ten-row table may include \(i=0\) for completeness or comparison, but must label it already excluded; its new scalar evaluation is not a new exclusion.

The low-minimum sector therefore uses the full-period line. Higher minima retain both the full-period possibility and the remaining proper alternatives. No existence of a zero seam is assumed, and none is needed for these caps.

## 8. Strict integer and residue rounding

For a proved strict rational bound \(x<K\), the safe integer upper bound is

\[
x\le\lceil K\rceil-1.
\]

Using \(\lfloor K\rfloor\) loses strictness when \(K\) is integral. If \(K=a/b\) with integers \(a\) and \(b>0\), exact strict rounding can be written

\[
x\le\left\lfloor\frac{a-1}{b}\right\rfloor.
\]

The next step is the largest integer at or below that result in \(\{7,11\}\pmod{12}\). Equivalently, the largest allowed integer strictly below \(K\) is

\[
\max_{r\in\{7,11\}}
\left[r+12\left(\left\lceil\frac{K-r}{12}\right\rceil-1\right)\right].
\]

All proposed \(U\) values are rational with explicitly controlled denominators. For the generic proper bound, clearing the factor 12 gives an integral numerator, for example

\[
U_P=\frac{12F_A-R_N3^A}{12}.
\]

The paired caps then have denominator \(12D_{\rm full}\); the first-block caps have denominator \(12D_P\). The full-period cap has numerator \(8F_{6597}-303\,3^{6597}\) and denominator \(8D_{\rm full}\). These forms permit exact strict rounding without floating-point decisions.

## 9. Comparison with the strongest adopted caps and non-additivity

The universal adopted SRNP-R2 cap is \(c\le960407\), with \(m\le c\). For late proper branches this is a cap on \(m\), not automatically on \(y\). For early proper branches it is a cap on \(y\), and \(m\le y-4\) also remains available. SRNP-R8's old gap allowance supplies the larger common \(y\le961387\) used to justify the new theorem's depth; using that older bound to derive a stronger one is not circular.

For the full-period branch, retain the sharper existing first-hit envelope \(m\le F_{6597}/D_{\rm full}\), whose exact floor is recorded in SRNP-R5 as 959978. The new full-period cap improves this rational envelope because the new subtracted term is positive. Comparing only against 960407 would omit an already stronger branch-specific baseline.

For proper branches, the accepted formulas strictly improve the corresponding unpenalized paired first-hit envelopes. Whether their evaluated residue caps improve the strongest existing branch/global cap must be decided by the registered scalar table and comparison; this note has not executed that table and asserts no new integer cap value.

The canonical first-loss correction \(\alpha=256/2187\) used by SRNP-R2 is not a new charge to add to \(L_N\) or \(303/8\). The support/component proof prices the same original numerator deficit and can include those already forced advances. Intersect separately valid root caps, or prove a disjoint incremental cost before summing. The full-period extra \(1/24\) in the reviewed strengthening is already an incremental price on its selected level-two slot and is included in \(303/8\).

**Final disposition:** ACCEPT the assembled rational formulas, branch placements and applicability described above; ACCEPT \(y\in\{7,11\}\pmod{12}\) for every proper branch. RESTRICT use of \(303/8\) to full-period first hits, preserve strict rounding and existing exclusions, and withhold any evaluated global cap or target exclusion until the scalar evidence is independently checked. No actual middle connector, discrete numerator attainment or full-row contradiction follows from these necessary caps alone.
