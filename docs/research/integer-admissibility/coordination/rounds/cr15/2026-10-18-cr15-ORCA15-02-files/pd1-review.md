# Internal independent semantic review — ORCA15/02 §6 PD1

Reviewer: `source_frontier`, an internal assistant supporting ORCA15, not a reserved CR15 participant. I did not construct PD1. This receipt reviews the actual final §6 bytes and the UF2 line definitions used there; it does not independently accept the whole UF2 construction or review my coauthored rational-lift support.

**Verdict: ACCEPT PD1, including D1–D7 and the revised source consolidation, on the expressly limited one-product-digit / one-line scope.** The initial source-label error has been corrected in the final bytes reviewed here. No remaining mathematical repair is required.

No numerical research, search panel, Lean/Lake check, external model or remote write was performed. The calibration below was checked by exact hand algebra. Executed operations were source/document reads and document hashes.

## 1. Exact reviewed text and pins

Reviewed file:

`/workspace/scratch/ab29802e6911/cr15_resume/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-ORCA15-02-work.md`

The reviewed UTF-8 byte slice begins at the first byte of `## 6. PD1` and continues through its final blank line, ending immediately before any following level-two section header. At this read §6 was the final section, so the slice ended at EOF.

- Final §6 length: **6,765 bytes**.
- Final §6 SHA-256: **`9c998ce503b3b6b6c38254b12d949c3de5c2c48ffe2803fda6b3feaf943ff36b`**.
- Complete file SHA-256 at this read: `b32317518dfe7c062cf406f66d34e12629dd0df86171dbc8c1820e8b98bde04e`.

The earlier 5,800-byte §6, SHA-256 `10822dd7bbf09be178eef3346e5ac34c05e4eb76c6576b79f45ed34fb179f589`, contained the same D1–D7 mathematics but misattributed TWO4 to IAHS-R6 and lacked the BISON15/08 consolidation. It is superseded by the final reviewed slice above.

Source checks relevant to this receipt:

| Source | Exact Git blob | Scope checked |
|---|---|---|
| AOP-integrality-results | `7726e50008a7e30f054a41757f4dc0953fee2a10` | Existing original product, native refinements and exact moment-fiber interpretation, including no equality transfer from a bound or congruence |
| IA-height-two-sparse-seam-results | `d145e31d753c730af493dec72ab7d0a69198e6a2` | IAHS-R5/R5.4 TWO4 local roots versus ordinary integer admission; IAHS-R6/M10–M11 product congruences on stronger selected ordinary-history families |
| IBEX15/02 §5 PINM3 | `63ff96ecadf6af07b1d450a92a2946f341154b05` | Native outputs gain one incoming ternary digit; deliberate loss of that digit at every assigned receiver forces every indexed join false while retaining the separately repaired moment |
| BISON15/08 PINDIG1 | `097083b47f3f9181d6038e65be63c93731446124` | Its signed two-source moment line, unit normalized product derivative, finite-digit lifting, original physical/PIN guards, passing/failing controls and stated pending independent-review status |

## 2. Normalized displacements and exact moment reduction

The positive rational periodic reference is the original word's own profile. Its denominator is prime to three and every entry is a three-unit. Since `x_j = q_j (mod 3^K)` with `K >= 1`, every source is a three-unit too, and

\[
\delta_j=(x_j-q_j)/3^K\in\mathbb Z_3.
\]

In fact these are ordinary rational numbers with denominators prime to three; using the three-adic ring makes their reduction precise without assigning an unrelated real root a local-field label.

Subtracting the reference's exact moment from that of the same assigned native vector gives the exact rational identity

\[
0=\sum_j(3/2^{e_j}-1)(x_j-q_j)
 =3^K\sum_j(3/2^{e_j}-1)\delta_j.
\]

All coefficients are three-adically integral. Modulo three each `3/2^(e_j)-1` equals `-1`, so

\[
\sum_j\delta_j\equiv0\pmod3.
\]

This checks D2. It does not assert that the unweighted sum is exactly zero as a rational number.

## 3. Product expansion and the predecessor-parity classes

The exact outgoing recurrence gives

\[
y_j=q_{j+1}+3^{K+1}2^{-e_j}\delta_j.
\]

Thus every terminal agrees with its own original rational receiver through `3^(K+1)`. Since the reference is periodic and all its entries are units,

\[
\prod_jy_j\equiv\prod_jq_j\pmod{3^{K+1}}.
\]

On the source side,

\[
\prod_jx_j
=\left(\prod_jq_j\right)
  \prod_j\left(1+3^K\delta_j/q_j\right)
\equiv\left(\prod_jq_j\right)
  \left(1+3^K\sum_j\delta_j/q_j\right)
\pmod{3^{K+1}}.
\]

Every cross term is divisible by `3^(2K)`, which is contained in `3^(K+1)` because `K >= 1`. Inverting the final unit factor is valid, with its quadratic correction divisible by the same modulus. Therefore

\[
\Pi(x)\equiv1-3^K\sum_j\delta_j/q_j\pmod{3^{K+1}}.
\]

The original incoming recurrence, including cyclic wrap, is

\[
2^{e_{j-1}}q_j=3q_{j-1}+1.
\]

It gives `q_j^(-1) = 2^(e_(j-1)) (mod 3)`, not `2^(e_j)`. This verifies both the sign and the index in D1–D3.

Let `S_P` and `S_O` be the sums of normalized displacements over phases with even and odd predecessor exponents. Exact moment supplies `S_P+S_O=0 (mod 3)`. The new product digit supplies `S_P-S_O=0 (mod 3)`. Since two is invertible modulo three, these equations hold together exactly when both sums vanish separately. D4 is therefore an if-and-only-if for this one product congruence.

When all exponents are odd, `P` is empty and the product digit is automatic from the exact moment. The same algebra also makes it automatic when the other parity class is empty, though that additional case is not needed for the stated calibration. This establishes a limitation of the digit test on the declared relaxation. It does not assert an all-odd family surviving every separate target predicate, or imply that every narrower exponent population contains the automatic branch.

## 4. The three UF2 line branches are exact and properly limited

The UF2 definitions used here are `x(t)=x^0+t w`, `w_0=0`, and

\[
w_j=3^K2^{e_j+1}v_j.
\]

Consequently D5's displacement formula is exact for every integer parameter, with `v_0=0`. The same line has exact moment, so D4 reduces the additional product digit to

\[
A+B_1t=0\pmod3.
\]

The displayed three cases exhaust the affine equation over the field with three elements:

- If `B_1` is nonzero, exactly one ordinary residue class can pass this digit.
- If `B_1=0` and `A` is nonzero, no integer parameter on this line passes; in particular there is no exact ordinary product root on this line.
- If both vanish, every integer parameter passes this digit and no further precision follows from this calculation.

No occurrence of these branches on a selected nearcritical row was assumed or computed. An attained parameter passing the congruence is not an exact product root. Rejecting one line does not reject the rest of its multidimensional moment fiber or the union over words and directions. UF2's unique real product root has not been shown rational, integral, or equal to any separately admissible three-adic parameter.

## 5. Hand calibration, with every claimed gain and loss checked

For `e=(1,1,3)`, `u=3`, `n=5` and `D=5`. The cyclic affine numerator at phase zero is

\[
3^2+2\cdot3+2^2=19,
\]

giving `q_0=19/5`. Its two succeeding phases are `31/5` and `49/5`, and the exponent-three step returns to `19/5`. The floor prefixes are `0,1,3`, while the original exponent prefixes are `0,1,2`, so the heights are exactly `(0,0,1)`.

The displayed ordinary equations are

\[
3\cdot23+1=2\cdot35,\qquad
3\cdot11+1=2\cdot17,\qquad
3\cdot29+1=8\cdot11.
\]

Each successor is odd, making the prescribed exponents exact. All six displayed occurrences are positive odd three-units. Every source and reference is two modulo three, the correct PIN1 class at every original phase.

The positive native one-step incoming predecessors can also be written explicitly: `61 -> 23` at incoming exponent three, `7 -> 11` at incoming exponent one, and `19 -> 29` at incoming exponent one. They do not equal the corresponding separately assigned preceding coordinates. Thus the PIN claim supplies actual past histories without supplying shared joining.

The normalized displacements for `K=1` are

\[
\delta=(32/5,8/5,32/5)\equiv(1,1,1)\pmod3.
\]

Their sum is zero modulo three, and their exact weighted moment is

\[
\tfrac12\tfrac{32}{5}
+\tfrac12\tfrac85
-\tfrac58\tfrac{32}{5}=0.
\]

Both ordinary sums are 63. Comparing each terminal with its own next assigned source gives the seam differences `(24,-12,-12)`, so every original join is false.

Cancelling the common source/terminal factor 11 gives

\[
\Pi(x)=\frac{35\cdot17}{23\cdot29}
=\frac{595}{667},\qquad
\Pi(x)-1=-\frac{72}{667}.
\]

The numerator is `-8*3^2` and the denominator is prime to three. Hence the three-adic valuation of the defect is exactly two: the digit through nine passes and the congruence through twenty-seven fails. Exact product equality fails.

The mechanical word at this row has prefix exponents `0,1,3`, so its numerator is `9+6+8=23`, yielding `M=23/5` and original physical caps `(46/5,46/5,92/5)`. Each of the three assigned sources exceeds its own cap. The small values also do not supply the hard basin. This is an attained arithmetic calibration outside UF2's large-row/physical hypothesis set, not a physically admitted exact-product counterexample.

## 6. Final comparison, including the BISON line distinction

The updated source labels are correct: IAHS-R6 contains the adopted M10/M11 ordinary-history product-congruence statement, while TWO4 and its local-root warning belong to IAHS-R5/R5.4. These sources already prohibit treating real or local roots as ordinary exact integer admission.

IBEX PINM3 uses the same fact that a native terminal gains one ternary digit. It deliberately makes every assigned receiver miss that digit, thereby certifying every indexed join false while keeping exact moment. PD1 asks a different dependent question about the aggregate product of the same vector. Neither implication should be counted as a new independent arithmetic resource, and false joining by itself does not imply product failure.

BISON15/08 directly realizes the nonzero-slope phenomenon on its own narrower selected `{1,4}` source. Its two reserved exponent-one phases have predecessor exponents four and one. With `K=h`, its signed displacements `+4(7*3^h)t` and `-4(7*3^h)t` normalize to `+28t` and `-28t`. Thus the even-predecessor group has slope `28=1 (mod 3)`. Its normalized integer product polynomial has a unit derivative, so it pays every finite requested sequence of digits under its stated size bound and retains the declared local physical/PIN/moment gates. It also supplies next-digit passing and failing controls.

That is stronger constructive modular attainment on that source than PD1's bare nonzero-slope formula. Its own source still records independent semantic review pending, and PD1 does not use it as a theorem premise. Crucially, BISON's line changes two sources with **opposite signs**. It does not prove `B_1 != 0` for UF2's particular root-frozen direction with nonnegative nonroot displacements. The final §6 comparison is accepted with this explicit distinction.

PD1's retained contribution is the general original-predecessor-parity characterization, the exact first-digit diagnostic on any specified UF2 line, the automatic all-odd branch, and its fully checked small calibration. It supplies no new modular-lifting method, no new scalar, no exact integer product attainment and no variable-word exclusion. The final text preserves those limitations.
