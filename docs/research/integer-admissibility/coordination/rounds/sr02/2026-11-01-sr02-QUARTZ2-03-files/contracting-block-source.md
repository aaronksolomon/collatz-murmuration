# QZALT2 — Why concatenating contracting unit-witness blocks does not scale

Internal author analysis, 2026-11-01. Candidate proof/disposition for QUARTZ2; not independent review or external novelty credit. No numerical research execution. This releases the power-of-two terminal condition and allows arbitrarily many blocks, but imposes the explicit complete-block contraction hypothesis below.

Revision 2: QZREV2 found that the finite early-composition set could be empty when the original allowed choice was m0=1, for example for dictionary {0}. The corrected choice m0>=2 below guarantees that the displayed minimum delta exists. Original source SHA256 c07d4592b0543467c387405fefc838a14ae2e177300f53e1bec0533400ca6bdc is retained as contracting-block-source-v1.md. This correction changes no theorem scope or execution.

## Attempt and exact scope

An apparent way to extend finite unit misses is to concatenate their complete native parity words, changing the total word and time without bound. The registered ONYX2/04 signatures `(27,17)`, `(35,22)`, and `(46,29)` have positive determinant. Thus the actual returned words, when present, are all affine contractions. Concatenating only a fixed finite collection of such complete words cannot produce a high-precision family at unbounded starts. The following elementary semigroup argument proves the obstruction uniformly over every block count and order.

This is **not** a statement about arbitrary phased fragments of contracting periods. A contracting period can contain expanding proper prefixes; allowing independently chosen one-bit fragments would destroy the complete-block premise. It is also not a statement about a dictionary containing an expanding complete block, or a dictionary that changes with the start.

## Statement

Fix a nonempty finite dictionary `D` of nonempty binary words. Suppose each complete word W has affine map

\[
F_W(x)=c_Wx+b_W,\qquad
c_W=3^{a(W)}/2^{|W|}<1,\quad b_W\ge0.
\]

Consider any actual positive integer trajectory from X whose source word through the observed time is a prefix of a concatenation of words in D. Equivalently, its observed word is

\[
W_1\cdots W_m V,
\]

where the W_i are complete dictionary words and V is a proper prefix of a dictionary word, possibly empty. Both m and the ordering are unrestricted. The observed word must be nonempty.

There are constants `eta>0` and `X0`, depending only on D, such that **every** such native endpoint Y from every integer `X>=X0` satisfies

\[
|Y-X|\ge\eta X>0.
\tag{CB.1}
\]

The bound covers every intermediate time in a concatenated path by taking its corresponding terminal prefix. Consequently the closest-return precision within this complete-block language is at most `log(1/eta)/log X`, hence tends to zero. If an actual whole future admits such a parsing, the same conclusion applies to its actual all-time error. Without that whole-future hypothesis, no upper bound on unrestricted `Q_*` follows.

## Proof

Put

\[
c=\max_{W\in D}c_W<1,
\qquad R=\max_{W\in D}\frac{b_W}{1-c_W}\ge0.
\]

Each block obeys

\[
F_W(x)\le c_Wx+(1-c_W)R.
\]

By induction, a completed concatenation has coefficient
`C=product(c_W)` and affine offset at most `(1-C)R`; in particular

\[
F_{W_1\cdots W_m}(X)\le CX+(1-C)R,
\qquad C\le c^m.
\tag{CB.2}
\]

Let P be the finite set of all proper dictionary prefixes, including the empty prefix. Write `F_V(z)=alpha_V z+beta_V`, with the empty prefix represented by `(1,0)`. Define

\[
A=\max_{V\in P}\alpha_V\ge1,
\qquad B=\max_{V\in P}(\alpha_VR+\beta_V)\ge0.
\]

The endpoint of a completed concatenation followed by V then satisfies

\[
Y\le A c^m X+B.
\tag{CB.3}
\]

Choose one fixed integer m0>=2 such that `A c^m0<=1/2`. For every `m>=m0` and `X>=4B`, equation (CB.3) gives `Y<=3X/4`, hence `|Y-X|>=X/4`.

It remains to consider `m<m0`. There are only finitely many complete-word choices and terminal prefixes in this part of the language. Exclude the empty total word. The remaining set is nonempty: m=1 and an empty terminal prefix include every dictionary word because m0>=2. Every remaining total word has coefficient `alpha=3^a/2^n !=1`, because `n>=1` and powers of two and three are multiplicatively independent. Therefore

\[
\delta=\min |\alpha-1|>0
\]

over this finite set. Its affine offsets are nonnegative and at most B by the same composition estimate. Thus

\[
|Y-X|\ge\delta X-B\ge\delta X/2
\]

whenever `X>=2B/delta`. Taking

\[
\eta=\min(1/4,\delta/2),\qquad
X_0=\max(3,4B,2B/\delta)
\]

proves (CB.1) for every m. All constants are symbolic finite dictionary constants; none was evaluated. The actual-path premise makes the endpoint a Collatz state, while the uniform affine estimate is valid even on the larger branch-profile relaxation. The argument includes possible exact returns as inputs and excludes them only above X0 within this declared language. It assumes no global absence of cycles. □

The finite-path class is nonvacuous at unbounded block counts: for any fixed W in D and any m, the word W^m has its native dyadic cylinder, with arbitrarily large positive representatives. This does not assert whole-future parsing for every dictionary. A simple whole-future example is D={0,10} and X=(4^r-1)/3, r>=2. The first native 10 block reaches 2^(2r-2), individual zero blocks then reach 1, and repeated 10 blocks describe the known 1–2 cycle. Both words in this fixed dictionary contract. This example is a scope check, not a new near-return mechanism.

## Disposition and remaining constructive freedom

This is elementary contraction-semigroup reasoning, not a new conserved quantity or a Diophantine bound. Its application here is a precise failure of the proposed extension of finite unit-miss examples by arbitrary concatenation of their contracting complete words. Increasing the number of those blocks cannot preserve a small relative endpoint error at unbounded X.

The directly read TOPAZ2/03 theorem addresses complete classes of periodic fragments with fixed or controlled growing fragment counts and arbitrary phases. The present statement removes the count limit only by requiring completed contracting blocks. These different class restrictions must not be interchanged; the strongest-current-prior classification remains subject to the parent's refresh of later TOPAZ material.

A mixed dictionary containing expanding complete blocks is not covered. There the analogue of the common finite fixed-point ceiling R fails, and arbitrary alternation can balance the total coefficient while changing the accumulated affine offset. Such affine balance is still not a native construction: the same positive integer must admit every consecutive block and the small final displacement. This simultaneous admission, with unbounded alternation or a changing dictionary, is the remaining step in this attempted route. No claimed family with `Q_*` bounded away from zero has been supplied.
