# QZNUM2 independent gap and one-feedback review

Reviewer: internal QZNUM2, `/root/fixed_control_verifier`.
Date: 2026-11-02 UTC.
Scope: analytic review only; no numerical research execution, census, native trajectory, or remote write.

## Source and independence

The gap claim is revision 3 §4 of `qz04-band-capacity-v3.md`, exact SHA-256

`e8168df271a0e781e82177a72c08a55d095d8a7f2721675e4fbfbd4afee40bcd`.

The one-feedback claim reviewed below is the parent's explicit proposed continuation: substitute the already derived cap 915479 into the same depth-5 shared-image inequality once, retain the same high-root threshold and 32-rank exception, and deduce the subsequent root and proper-gap bounds. This receipt states that continuation in full so its accepted payload is unambiguous. It does not rewrite revision 3, whose theorem is explicitly single-pass.

I did not author the gap refinement or this proposed feedback. This review closes the noncoauthor review requirement for the gap deduction originally supplied by QZREV2. It does not claim independent review of every premise of the numerical-band construction; those mathematical premises and the original canonical transfer have their separate proof review. I read the actual SRNP-R1/R8 statements to verify the proper-return and orientation scope.

## 1. Old-cap proper gap: ACCEPT

For an actual proper first-hit split, write its actual returning block as

\[
2^L m=3^V y+S,
\qquad S>0,
\qquad \frac{2^L}{3^V}\le Q=\frac{2^{485}}{3^{306}}.
\]

SRNP-R1/R8 supplies this return on the same cycle for every proper orientation, not just the early canonical orientation. Thus

\[
d=y-m
=\left(\frac{2^L}{3^V}-1\right)m-\frac S{3^V}
<(Q-1)m.
\]

The accepted SRNP arithmetic gives \((Q-1)960407<983\). The fixed, previously reviewed cap \(m\le c\le933143\) therefore implies

\[
d<\frac{983\cdot933143}{960407}<956,
\]

with the exact cross-products

\[
983\cdot933143=917279569
<918149092=956\cdot960407.
\]

Both actual entrances start with odd bits 11 and hence are 3 modulo 4. Therefore \(4\mid d\), and the largest positive permitted multiple below 956 is 952:

\[
\boxed{d\le952.}
\]

In early proper orientations, \(c=y=m+d\), giving \(m\ge c-952\). In late proper orientations, \(c=m\), so that same inequality holds immediately. In the full-first-hit alternative there is no distinct proper endpoint from this rule and \(c=m\); again the same lower estimate holds. Thus the high-root comparison may use \(m\ge c-952\) uniformly without inventing a seam in the full case. This deduction uses neither revision 2's new cap nor revision 3's new cap.

## 2. Exactly one shared-image feedback: ACCEPT at its supplied premises

Take revision 3's already derived uniform cap \(m\le c\le915479\). Its same-cycle shared-image inequality at the already selected depth 5 is

\[
L_5<\frac m{729}+8,
\qquad 6597-6h\le L_5.
\]

Substitution gives exactly

\[
L_5<\frac{915479}{729}+8
=1263+\frac{584}{729}<1264.
\]

Since \(L_5\) is an integer,

\[
L_5\le1263,
\qquad 6h\ge6597-1263=5334,
\qquad\boxed{h\ge889.}
\]

There is no circular premise: the input cap was proved from 933143 in the preceding pass. The new 915263 conclusion below is not substituted again. The depth, numerical band, actual cycle and cylinder hypotheses are unchanged.

For the case \(c\ge914000\), retain the old valid estimate \(m\ge c-952\). Revision 3's clean-high-slot calculation therefore still confines all clean high visits to ranks 1 through 32. There is no need to tighten the gap before applying that calculation. Removing every one of these 32 ranks leaves at least

\[
k=889-32=857
\]

advanced high visits with distinct ranks at least 33. Their minimum possible rank sum is

\[
33+34+\cdots+889
=\frac{857\cdot922}{2}=395077.
\]

The same single-slot price, with \(\log2>56/81\), gives

\[
\Delta_C>A,
\qquad
A:=\frac{857}{12}
+\frac{7\cdot857\cdot922}{243\cdot6597}.
\]

The constant and rank terms are components of one bound on these same 857 slots. No old first-hit defect, prior band defect, or extra product loss is added. Actual canonical closure and the imported inequalities \(C/D<960484\), \(1/\eta>604\) give

\[
c<960484-604A.
\]

The exact rational comparison is

\[
604A-45219=\frac{3119586}{4809213}>0.
\]

Hence \(c<915265\). Because an admissible canonical root is 7 or 11 modulo 12, the largest permitted integer below this threshold is 915263. The complementary case \(c<914000\) already lies below that result. Thus

\[
\boxed{m\le c\le915263.}
\]

All proper and full first-hit orientations remain in scope; the proof does not identify \(m\) with \(c\) in an early proper case. It places no uniform height cap on other states of the cycle.

## 3. Resulting proper gap and endpoint cap: ACCEPT

Use the improved cap only after the preceding implication has been established. The same actual returning block gives

\[
d<(Q-1)m
<\frac{983\cdot915263}{960407}<940,
\]

where

\[
983\cdot915263=899703529
<902782580=940\cdot960407.
\]

The unchanged lattice \(4\mid d\) consequently gives

\[
\boxed{d\le936.}
\]

For an early proper orientation, \(y=c\le915263\). For a late proper orientation, \(m=c\le915263\), so

\[
y=m+d\le915263+936=916199.
\]

Thus the uniform actual proper-endpoint bound is

\[
\boxed{y\le916199.}
\]

The full-first-hit case has no asserted second entrance. These statements do not apply the proper-gap formula to an optional full-period zero seam, and they do not cap every orbit value.

## Disposition and validation boundary

**ACCEPT:** revision 3 §4's \(d\le952\) and uniform \(m\ge c-952\); the explicit single feedback \(L_5\le1263\), \(h\ge889\), \(k=857\), \(m\le c\le915263\); and the subsequent actual proper bounds \(d\le936\), \(y\le916199\), conditional on the stated separately reviewed band and canonical-transfer premises.

**RESTRICT:** this is one declared logical substitution, not a depth search, iterative optimization, proof of attainability, or full-row exclusion. Later substitutions require their own explicit scope. The displayed integer arithmetic has been checked analytically here. A proposed independent exact scalar checker remains unexecuted until its registration and source publication are released by the parent.
