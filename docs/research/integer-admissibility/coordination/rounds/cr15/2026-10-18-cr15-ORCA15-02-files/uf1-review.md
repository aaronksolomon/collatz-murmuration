# Internal independent semantic review — ORCA15/02 §2 UF1

Reviewer: `source_frontier`, an internal assistant supporting ORCA15 and not a reserved CR15 participant. I did not construct UF1. This review does not cover PB1, RSL1, or any forthcoming UF2. No numerical research, Lean/Lake check, external model, repository mutation, or remote write was used. Source reads and document hashing were the only executed checks.

## Verdict and exact reviewed bytes

**ACCEPT the mathematical UF1 construction and exact line-admission result on their stated domain. RESTRICT any broader reading of the orientation and update the strongest-prior ledger before publication as described below.** No repair to the displayed algebra, quantitative constants, CRT construction, primitive lattice direction, or root-margin proof is required.

Reviewed file:

`/workspace/scratch/ab29802e6911/cr15_resume/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-ORCA15-02-work.md`

The exact UTF-8 byte slice starts at the first byte of `## 2. UF1` and ends immediately before the first byte of `## 3. PB1`, including the intervening final blank line.

- Section 2 length: **9,663 bytes**.
- Section 2 SHA-256: **`9a126248783c8f1db8a69b78acde8fbff38c3a812bce79253756726e9ece70c7`**.
- Complete file SHA-256 at this read: `8a8c101dd0799dfebcc48904f118cba40c0be20c333aa2487db10bf66211ca95`.
- Orientation byte slice, from `## Orientation` up to but not including `## 1. Sources`: 2,764 bytes, SHA-256 `58584365388373b2a4a74f934ae0aa1713ac61f118db013aea4862fda4a58006`.

The orientation was reviewed only for assertions about UF1 and its target relationship. Mention of PB1 or the rational-lift route is not an acceptance of those claims.

## 1. Quantifiers and reference margins

The accepted domain is every original canonical legal word satisfying the displayed U1 and U3 conditions, for fixed `E >= 2`, `K >= 1`, `u > K`, `u >= 9`, and `T >= 1`. The error bounds depend on `E,K` and the sufficient detuning threshold also depends on `T`; neither depends on word height or length. No coprimality, prime determinant, gap-gcd or quotient-absorption condition was silently used.

For `D = 2^n-3^u > 0`, the original rational periodic profile is positive, satisfies the original recurrence, and has exact cyclic product and moment. Since `u > 1`, its product formula implies the strict coordinate bound `q_j > A_eta`. This applies the existing product resource; it is not a new constraint.

CAP1.2 supplies exactly `U_j-q_j >= 2^(L_j) A_eta`. The draft's proof accurately keeps the normalization `2^(-L_j)q_j`, the comparison with the original mechanical profile, the nonnegative rotated-numerator terms, and the zero-prefix term `3^(u-1)`. No cap is transferred to a different word or phase.

For a nonmechanical word, a positive height occurs at an index `1 <= t < u`. Its contribution to the root-numerator deficit is at least

\[
2^{m_t-1}3^{u-1-t}.
\]

The strict inequality `m_t > t log_2(3)-1` makes this term, divided by `D`, strictly greater than `A_eta/4`. Thus U5 is valid at the claimed uniform scale. A mechanical word has `q_0=M`; the nonmechanical argument cannot be applied there.

## 2. CRT, full declared past word and moment repair

`D` is prime to six. Every rotated numerator is odd and is also prime to three. The rational recurrence shows that `3q_j+1` has exact dyadic valuation `e_j` in the local ring. Consequently the congruence

\[
a_j\equiv q_j\pmod{3^K2^{e_j+1}}
\]

simultaneously imposes the exact outgoing singleton class and the original length-`K` incoming ternary class. A nearest ordinary representative has error at most half that period, exactly as in U6. The later quantitative margins establish positivity.

The past congruence has its literal full-word meaning: if the original length-`K` past block ending at phase `j` has parameters `(3^K,P^-,B^-)`, then the rational reference obeys `P^- q_j = B^- (mod 3^K)`, and therefore so does `x_j`. The positive odd backward converse then provides every integer positive odd predecessor with every prescribed valuation exact. This is more than a formal modular consistency check.

It remains a **fixed declared depth**. It is not equality with the licensed least full physical PIN at depth `ceil(log_3 U_j)`, and it is not an identification of the reconstructed predecessor with the independently assigned coordinate at that earlier phase. The text does not assert physical caps or the basin bound for those unassigned reconstructed past states. The oldest such predecessor is not automatically a three-unit. The three-unit assertion in U13 is valid for the displayed assigned sources and outgoing terminals.

For the rounded vector, each outgoing terminal is odd and is congruent to the next assigned source modulo `R=3^K`. Hence every seam difference is an integer multiple of `2R`, so the complete moment defect is in `2R Z`. Using the exact zero moment of `q`, the error estimate in U7 is valid because `|3/2^e-1|<1`.

There are `p >= u/3 >= 3` exponent-one phases. Their native/PIN step is `4R`, with moment increment `2R`. Distributing the integer residual over these phases is therefore exact. The displayed ceiling bound uses that `3B/2` is an integer, since `B=2^E` is even. The corrected error at an exponent-one phase is at most `2R+6RB < 7RB`, and the other errors are at most `RB`. This verifies U8 without a missing capacity or divisibility premise.

## 3. The positive direction is primitive in the intended lattice

Writing `r=u-p` for the number of non-one phases, `n/u > log_2 3 > 3/2` gives `r > u/[2(E-1)]`. Since every summand of `S` is positive and at most `B`, while `p >= u/3`, the sufficient bounds

\[
\frac1{2E}<\frac Sp\le3B
\]

hold. Therefore distributing `LS` over the exponent-one phases starts with positive floor/ceiling values at least `2B`.

If both consecutive values occur, their gcd is one. If all values equal `a`, replacing two by `a-1,a+1` preserves the sum and positivity. At least one unmodified `a` remains because `p >= 3`, so the gcd is again one. This proves the required gcd over all multiplicities, including the unchanged non-one multiplicities `L`.

For `h_j=d_j t_j`, the moment identity U11 follows exactly from

\[
(3/2^{e_j}-1)d_j=2R(3-2^{e_j}).
\]

At exponent-one phases, `h_j >= 4R(2B-1) >= 7RB` because `B >= 4`. At other phases, `h_j >= 8RL > 7RB`. The maximum is at most `48ERB^2+4R`; adding the strict U8 error is less than `H=64ERB^2`. These calculations verify the strict coordinatewise straddle U12 and its uniform error bound.

Primitivity is relative to the coordinatewise native/PIN lattice with periods `d_j`. The ordinary integer vector `h` need not have coordinate gcd one, and that ambient claim is not needed.

## 4. Original phase gates, root scope and exact product signs

The source error is less than `H` and the terminal error less than `3H/2`. U3 gives more room than either amount above the basin and below the original source/receiving-terminal caps. Thus the two full indexed vectors simultaneously satisfy every displayed U13 condition. No seam is relabeled, and each terminal is compared with `U_(j+1)` at its actual original receiving phase.

For a nonmechanical word, `M-q_0 > A_eta/4 > T+2H`, so both assigned roots are strictly below `M`. For a mechanical word, only `x_0^-` satisfies that stronger bound; `x_0^+ > M`. The draft states this exception correctly. **The two-sided range conclusion on mechanical words must therefore refer to the physical cap `x_0<2M` fiber, not to a fiber additionally imposing `x_0<M`.**

Every singleton product factor strictly decreases with its positive source. Since every coordinate of `x^-` is below its own `q` coordinate and every coordinate of `x^+` is above, U14 follows strictly. The two vectors are different complete witnesses in the same moment/native/PIN fiber, not a claimed single witness with both signs.

At least two original joins are false: all joins would force product one, while exactly one nonzero seam cannot have total moment zero. The assigned roots differ from `q_0`, so both explicitly fail the full rooted endpoint equation. No global distinctness or specified long true component is provided.

## 5. The line proves a precise admission restriction, not integer product existence

The complete line segment `x(t)=x^0+t h`, `-1 <= t <= 1`, retains the physical source/terminal caps, basin and exact real moment by convexity and linearity. Its product is continuous and strictly decreasing because every `h_j` is positive. The two strict endpoint signs therefore give one real root `t_*` in `(-1,1)`.

For a real parameter, membership in coordinate `j`'s original native/PIN class is equivalent to `t t_j` being an integer. Bezout's identity for `gcd_j(t_j)=1` makes simultaneous membership equivalent to `t` being an integer. Hence the only admissible parameter in the open segment is zero. This proves

\[
\Pi(x(t_*))=1\ \text{and all native/PIN classes}
\quad\Longleftrightarrow\quad
t_*=0\ \text{and}\ \Pi(x^0)=1.
\]

The construction does not decide the last product equality. It also says nothing about product-one points away from this line in the full multidimensional moment fiber. If the reference itself happened to be an ordinary admitted cycle vector, the construction is compatible with `x^0=q`; there is no hidden argument that assumes such a possibility away.

The scalar range conclusion is valid for the entire declared fiber containing both witnesses: any sound enclosing interval must extend strictly to both sides of one. It does not apply after adding a predicate that removes either witness, or to every refinement/dual method. In particular, no integer intermediate-value principle, discrete equality selector or native attainment result follows.

## 6. Infinite nonempty word domain

The upper-convergent rows to `log_2 3` have positive detuning tending to zero and unbounded length. Eventually `n/u < 5/3`. For `p=2u-n` and `r=n-u`, the word `1^p 2^r` has the required row and satisfies canonical prefix legality because its integer prefix is below `tn/u` on both portions.

Eventually `p,r >= 2`; its first two exponents are one while `floor(2n/u) >= 3`, so it is nonmechanical. Its single cyclic transition from one to two makes it primitive. For fixed `E,K,T`, the constant `H` stays fixed and U3 eventually holds. This proves infinitely many eligible words and attained vectors. It does not claim their endpoint survival against every adopted target constraint.

## 7. Strongest-prior and required ledger restrictions

The following source bytes were read and checked directly:

| Source | Exact Git blob | Effect on the UF1 comparison |
|---|---|---|
| AOP-integrality-results, R53 and R60 | `7726e50008a7e30f054a41757f4dc0953fee2a10` | Native progressions, paid refinements, exact moment weights and product are inherited. R60 already permits discrete equality-selector rejection. R53 already rejects both constructed single-sign reference-displacement vectors as exact-product candidates. |
| IAHS-R6/M10–M11 | `d145e31d753c730af493dec72ab7d0a69198e6a2` | Its selected R2-good binary upper-convergent family retains pairwise distinctness, long true blocks, growing partial precision, controlled false seams and balanced reference-displacement masses passing both R53 inequalities. UF1 does not supply these gates. |
| OTTER15/01 CAP1 | `ae7a1094ea625d9ae509f6c48671564f612ee47c` | CAP1.2 already proves the word-uniform original phase margin. CAP1's one-native contracting projection allows much more real freedom at other blocks and does not itself give simultaneous integer moment admission. UF1 uses its margin honestly. |
| ORCA15/01 GL1, with its consolidated peer attribution | `9d0ff2d54b051e5c3c43a0c67691c4fb7365eea2` | Supplies the positive full prescribed-past converse. UF1 does not turn that local past into shared indexed joining. |
| Live HERON15/01, §15 H15-MOM | `bbbe19b081ecde06ad78fcffd087f2d88c939368` | Already constructs both strict product signs, exact moment and every fixed-depth original past on an explicit primitive quotient-mechanical `{1,4}` family. It additionally caps the reconstructed local past states and places them above the basin, including every phase-zero occurrence below `M`. That source records asymptotic IAQH-R4 endpoint exclusion and R53 rejection of its single-sign vectors. Its final appended-delta acceptance remains as recorded by its own ledger; UF1 need not import it as a proved premise to acknowledge the overlap. |

The defensible UF1 delta is **uniform simultaneous construction and strict straddling for every canonical word in the stated bounded-alphabet/small-detuning domain**, together with the exact primitive-line admission boundary. It is not the first fixed-depth PIN/moment construction, the first product straddle, a stronger attached-history witness than IAHS-R6, or a family surviving all known product consequences.

The R53 ledger is mandatory for the intended interpretation: `x^-` has `P_+=0<P_-`, while `x^+` has `P_-=0<P_+`. For either finite positive vector and its reference one can choose a common positive compact box, so `kappa>0`; one necessary compensation inequality fails. Mixed signs of seam defects forced by moment do not repair this single sign of reference displacement. Consequently the attained straddle calibrates only the declared whole-fiber range test. It gives no nonfiring theorem for the R53-refined fiber and no exact integer product admission.

The parent reported additional late BISON15/07, BOBCAT15/06 and IBEX15/02 comparisons and is consolidating them separately. I have not independently read or accepted those documents in this receipt. The directly inspected HERON source is already sufficient to require the narrower novelty wording above.

## Final disposition

No mathematical dispute was found in the pinned §2. Preserve the mechanical-root exception, the distinction between declared depth and full physical PIN occupation, the absence of shared reconstructed past interiors, the explicit missing exact product equality, and the AOP-R53 rejection of the two supporting vectors. With the live-source comparison narrowed accordingly, the construction and its limited scalar-range consequence are accepted for an ORCA15-owned checkpoint, without canonical promotion or a cycle-facing exclusion claim.
