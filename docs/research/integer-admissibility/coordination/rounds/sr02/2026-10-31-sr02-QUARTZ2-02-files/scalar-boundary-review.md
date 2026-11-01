# QZREV2 — Independent analytic review of the uniform scalar-budget boundary

**Reviewer:** QZREV2, independent noncoauthor.  
**Date:** 2026-11-01 UTC.  
**Disposition:** **ACCEPT the analytic witness for the precisely projected scalar model, conditional on the stated Stage 2 output facts.** Their independent numerical reproduction is a separate task and is not supplied by this review. **RESTRICT** the conclusion to the fixed-old-width defect floors and the explicitly retained scalar equations and intervals; no underlying word or delay profile is realized.

No numerical research code, trajectory, scalar table, search, optimization, or formal checker was executed. Existing output files and primary source statements were read. Hashes below are document-integrity checks.

## 1. Exact projection being tested

For each proper orientation `i = 1,...,9`, let `j = 9-i`, with counts

\[
(N,A)=(485+1054i,306+665i),\qquad (M,B)=(485+1054j,306+665j).
\]

Write

\[
D_i=2^N-3^A,\quad D_j=2^M-3^B,\quad
Q_i=2^N/3^A,\quad Q_j=2^M/3^B,
\quad \Lambda=2^{10456}/3^{6597}=Q_iQ_j.
\]

The Stage 2 procedure has projected the registered component-capacity inequalities, using the **fixed old width** `W_* = 1929371`, to a single strict defect floor `Delta > L` for each block. Its scalar numerator upper bound is `U_A = F_A - 3^A L`. This review retains:

- the fixed counts, old root bounds, positive four-unit gap, and endpoint residues;
- the prescribed canonical orientation as a scalar label;
- the exact endpoint numerator equations for the one pair of endpoint integers;
- the ordinary numerator interval `3^A-2^A <= p < U_A`, and its return-block counterpart;
- equivalently, the selected strict defect floors on the numerators in those equations.

The projection does **not** retain a word, a native address, a complete delay vector, actual intermediate states, or all unprojected relations among support, component count, delay levels, and defect. It also does not recompute the capacity at the witness's smaller actual entrance interval. This is the declared conservative fixed-width projection, not every scalar consequence of the more detailed theorem.

In particular, assigning `r` its minimum floor and naming an arbitrary `c_d` would not realize the original delay data. Relations such as an upper bound on the defect at a prescribed support count remain unpaid. The later clarification in the assignment correctly removes such labels from the witness claim; no assertion about a realized `r,c_d` profile is accepted here.

## 2. Read-only output dependencies

The Stage 2 log reports the optimized floors, the resulting branch caps, and no native attainment certificate. The receipt records strict rational brackets for its individual cap components. Read and hashed:

| Existing output | SHA256 |
|---|---|
| `2026-10-31-sr02-QUARTZ2-02-files/capacity-run.log` | `719d66ce45a15dbb334fb210eec79fe021b2fe83c6a5939233daa5be0f865ea1` |
| `2026-10-31-sr02-QUARTZ2-02-files/capacity-receipt.json` | `8016679459e30d691c97476526f2c38e585be4c130937c882b16da58b38acb17` |

The proof below needs only these output facts:

1. For every `i >= 1`, the ascending four-gap rational bound
   \[
   G_i=\frac{U_i-4\,2^{N_i}}{D_i}
   \]
   is greater than `228535`. The reported minimum final proper minimum cap is `228535`; each such final cap is at most its own strict gap-cap component. The individual recorded gap-cap components also support this comparison.
2. For `i=0`, the recorded strict integer gap cap is `66513`, with bracket `66513 < G_0 <= 66514`. The separately residue-rounded value is `66511`; these two values must not be conflated.
3. The full-first-hit Stage 2 residue-rounded cap is `930707`, below its strict rational numerator cap.

These are **read output premises**, not newly reproduced computations. If their independent verification failed, the corresponding conditional witness proof would need to be revisited. The algebra does not itself certify the arithmetic implementation.

## 3. Proper endpoint tuple and exact equations — ACCEPT

Use the same endpoint pair on each surviving proper orientation:

\[
m_0=68059,\qquad y_0=68063,\qquad d=4.
\]

Set `c=y_0` for the early orientations `i<=4`, and `c=m_0` for `i>=5`. These are scalar orientation assignments, not a claim that a realized cyclic word has that canonical cut.

Both endpoints meet the old root allowances; `m_0` is exactly the adopted high-minimum lower bound. Moreover

\[
m_0\equiv7\pmod{12},\qquad y_0\equiv11\pmod{12},
\]

and `d=4` satisfies the positive four-unit gap condition and the upper bound 980.

Define the required **integer** numerators

\[
p=D_i m_0+4\,2^N,\qquad
s=D_j m_0-4\,3^B.
\tag{S1}
\]

Then, identically,

\[
2^N y_0=3^A m_0+p,\qquad
2^M m_0=3^B y_0+s.
\]

Thus the exact same-endpoint scalar equations, and their paired elimination identities, hold on one tuple. These are affine equations with assigned numerators, not an assertion that either numerator is the composition numerator of a parity word.

## 4. Proper numerator upper bounds — ACCEPT, conditional on the output facts

For the ascending block, `p<U_i` is equivalent to `m_0<G_i`. For every `i>=1`, the recorded comparison `G_i>228535>68059` proves it.

For the return block, define

\[
H_j=\frac{U_j+4\,3^B}{D_j}.
\]

Then `s<U_j` is equivalent to `m_0<H_j`, and the exact relation is

\[
H_j-G_j
=\frac{4(2^M+3^B)}{2^M-3^B}
=4\frac{Q_j+1}{Q_j-1}>0.
\tag{S2}
\]

For `j>=1`, the earlier comparison already gives `H_j>G_j>228535>m_0`.

The exceptional complement `j=0` occurs at orientation `i=9`. Here `Q_j=Q=2^485/3^306`. The adopted source gives `1<Q<501/500`, so

\[
\frac{Q+1}{Q-1}=1+\frac{2}{Q-1}>1001.
\]

Combining this with the recorded strict bracket for `G_0` yields

\[
H_0>66513+4004=70517>68059.
\]

The short return block therefore also satisfies its strict numerator upper bound. No equality case is lost in this argument.

## 5. Proper numerator lower bounds — ACCEPT by exact source inequalities

The reference numerator satisfies

\[
\frac{F_u}{3^u}
=\sum_{t=0}^{u-1}\frac{2^{\lfloor t\lambda\rfloor}}{3^{t+1}}
>\frac u6=\frac{6597}{6}.
\]

The adopted SRNP-R5 fixed arithmetic gives `F_u/D < 960000` (its stated integer interval has upper endpoint 959978). Therefore

\[
\Lambda-1=\frac{F_u/3^u}{F_u/D}
>\frac{6597}{6\cdot960000}
=\frac{733}{640000}.
\tag{S3}
\]

SRNP-R8 supplies `(Q-1)960407 < 983`. Since `983*975 = 958425 < 960407`,

\[
Q-1<\frac1{975},\qquad Q<\frac{976}{975}.
\tag{S4}
\]

The proper reciprocal coefficients decrease with their index, so each is at most `Q`. Complementary products equal `Lambda`; consequently every proper block reciprocal coefficient obeys

\[
Q_j\ge\frac{\Lambda}{Q},
\]

and the strict bounds (S3)–(S4) give

\[
Q_j-1>
\frac{640733\cdot975-640000\cdot976}{640000\cdot976}
=\frac{74675}{624640000}
>\frac1{10000}.
\tag{S5}
\]

The integer arithmetic in this displayed derivation was checked analytically; no new power computation or numerical script was run.

For the return numerator in (S1),

\[
\frac{s}{3^B}=(Q_j-1)m_0-4
>\frac{68059}{10000}-4
=\frac{28059}{10000}>1.
\]

Hence `s > 3^B > 3^B-2^B`, which is stronger than its required lower interval endpoint.

For the ascending numerator, `D_i>0` and `2^N>3^A` give

\[
p>4\,2^N>3^A>3^A-2^A.
\]

Thus both ordinary numerator lower bounds hold strictly on every proper orientation `i=1,...,9`.

## 6. Full-first-hit projected witness — ACCEPT, conditional on the output cap

Use `m=c=68059` and assign the integer numerator

\[
\rho=Dm.
\]

The full affine return equation is then exact as a scalar identity. The reported Stage 2 cap `930707` is strictly below the underlying rational cap, so

\[
m<930707<\frac{U_{\mathrm{full}}}{D}
\]

and `rho<U_full` follows. Also (S3) implies `Lambda-1>1/1000`, so

\[
\frac{\rho}{3^u}=(\Lambda-1)68059>\frac{68059}{1000}>1.
\]

Therefore `rho > 3^u > 3^u-2^u`. The endpoint residue and old root allowances also hold. This supplies a full-first-hit **projected tuple**, not a full-first-hit native word or cycle.

## 7. What is proved, and what remains unpaid

Conditional on the separately verified Stage 2 arithmetic, the projected scalar system is nonempty on **every surviving proper orientation `i=1,...,9`**, and on the full-first-hit branch. The excluded `i=0` ascending branch is not restored; its role in the proof is only as the possible return block of `i=9`.

The assigned numerators are strictly below the selected `U` values. Thus their defined scalar defects satisfy every selected strict floor `Delta>L`. Exact endpoint equations already imply the corresponding paired caps. No independently selected endpoint is substituted into another block's budget.

The conclusion is that the selected fixed-width, depth-complete **defect floors plus these scalar endpoint budgets alone** cannot exclude the remaining branches. It is stronger than merely observing that each upper cap exceeds the minimum, because an explicit common endpoint tuple satisfies both block numerator intervals and equations simultaneously.

It does not assert any of the following: discrete numerator membership in a word language; a compatible advanced-slot profile; native entrance addresses; fixed-head or fixed-tail hull admission; all intermediate three-unit states; actual canonical placement; or survival of the strongest adopted target constraints. A numerator interval has many integers that may not be attained by any appropriate word. Matching its endpoints and exact scalar equations does not supply that missing realization.

The word “complete” applies only to the depth choice in the registered conservative capacity model and the resulting projected floors. It does not mean all root-dependent refinements, unprojected component relations, word information, prior mathematics, or other research directions have been exhausted.

**Final disposition:** ACCEPT the analytic solvency proof at the explicitly delimited projection, with the stated Stage 2 output dependencies. RESTRICT numerical certification to the independent reproduction task and reject any interpretation of this tuple as an attained integer affine-word realization or a strongest-prior survivor. No additional execution is authorized or performed by this review.
