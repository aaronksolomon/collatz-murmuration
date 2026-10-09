# KITE13/05 prerecord — full critical-slope 41-window grammar capacity

- Identity: KITE13 active, 2026-10-09 America/Los_Angeles, immutable claim KITE13-20261009-F5T9Q2R7M4J8.
- Problem: improve KITE13/04 finite spectral test without assuming a prime determinant or actual cycle. Height-two binary departure profiles on the mechanical input at slopes p=k/u in the open Farey interval (7/12,24/41), containing the critical p*=log_2(3)-1.
- Analytical premise to verify: 7/12 and 24/41 are Farey neighbors (24*12-7*41=1); for 41-letter floor codings, their open interval has no rational slope with denominator <=41. Thus the order of discontinuity points -tp mod1 (t=0..41) is invariant and the set of 41-letter factors is constant throughout the interval.
- Bounded exact finite certificate: choose p0=179/306 in the interval, enumerate the at most 42 distinct length-41 floor-coded words by sampling rational midpoints between sorted breakpoints {-tp0} (t=0..41); multiply 41 fixed 3x3 integer transition matrices for each. Seek one common small integer vector v>0 with (P_f v)_i >= ceil(sqrt(3^41)) v_i for every enumerated factor f and coordinate i.
- Command/environment: local Python 3 fractions.Fraction for exact floor coding and breakpoints, integer 3x3 matrices; deterministic search v in small box [1,20]^3 normalized first component (or rational feasibility if needed); exact integer comparison; no packages beyond present sympy if already available.
- Limits: 42 factor words, each 41 letters, 3x3 matrices, at most 8000 candidate vectors; no cycle / endpoint or unbounded word enumeration, no network, GPU, installation, or external job. Abort and report negative if no short vector within limit.
- Checkpoints: check exact factor count/duplicate words, ratio/farey proof, min margin and minimizing witness factor(s), small common integer vector. For positive result prove uniform growth of the *path-count grammar* under concatenation; explicitly DO NOT infer one cyclic word with all distinct factors or endpoint.
- Expected outcomes: common cone witness (uniform positive capacity); no common vector in the box (inconclusive for spectral capacity); or failure of language-stability premise (correct explicitly).
- Status: prerecord before computation.

## Results — completed exact 42-factor certificate

- Breakpoint/factor count: **42** distinct residues and **42** distinct 41-letter factors.
- Rational sample slope: p0=179/306, strictly inside (7/12,24/41), denominator greater than 41.
- Common positive column vector: w=(1,2,1).
- Exact certified uniform value: mu=6,948,727,664.
- For *every one of the 42 factors*, every coordinate satisfies P_f w >= mu w. All 126 coordinate comparisons used exact integer arithmetic.
- Minimum ratio: exactly mu, attained only at the first coordinate of factor 01010110101101010110101101010110101101011 (sample sorted-factor index 1).
- Tightest raw inequality at mu: margin 0; no negative margin.
- For every factor, the first column of P_f is entrywise >=w, and all 3x3 entries are strictly positive. Minimum first-column-to-w-coordinate ratio is exactly 1,024,696,597.
- Exact threshold test: mu^2=48,284,816,148,438,896,896, whereas 3^41=36,472,996,377,170,786,403, so mu^2-3^41=11,811,819,771,268,110,493 >0; in particular mu^(1/41)>sqrt(3).
- No actual Collatz cycle, integer endpoint, trajectory or cyclic distinct-factor word was constructed or searched.

### Compact integer-only reproducibility route

Represent breakpoint intercepts as residues r_t=(-179t) mod306 for t=0,...,41; sort these 42 integers. For consecutive residues r,s (using 306 as last upper boundary), use the exact midpoint x=(r+s)/612. Its 41-letter factor is

~~~math
c_j=\left\lfloor\frac{r+s+2(j+1)179}{612}\right\rfloor-
\left\lfloor\frac{r+s+2j179}{612}\right\rfloor,\quad j=0,\ldots,40.
~~~

Let

~~~math
T_1=\begin{pmatrix}1&0&0\\1&1&0\\0&1&1\end{pmatrix},
\quad
T_0=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix},
\quad P_f=T_{c_{40}}\cdots T_{c_0}.
~~~

Check all 42 matrices against P_f(1,2,1)^T >=6948727664(1,2,1)^T, and all first columns against (1,2,1)^T. This is a finite 42×41 multiplication/126-comparison certificate; no rounding/floating point is needed.

**Analytic extension beyond a finite panel.** The fractions 7/12 and 24/41 satisfy 24×12-7×41=1. Any reduced rational strictly between them has denominator at least 12+41=53 (Farey-neighbor fact). Therefore no pair of the 42 discontinuities -tp mod1, t=0,...,41, can cross as p varies over this interval: a crossing would require (t-t')p integer, i.e. a rational with denominator at most 41. Between crossings the floor-coded factor strings remain constant. Hence the 42-factor language and the common vector inequality hold for EVERY real p in (7/12,24/41), including the irrational critical p*=log_2(3)-1, since 2^19<3^12 and 3^41<2^65. No extrapolation from a single rational slope is needed.

**Derived capacity scope.** Every consecutive length-41 block in any mechanical coding with p in this interval has transfer P_f satisfying P_f w>=mu w. Starting at height 0, the first length-41 block produces an endpoint-count vector P_f(1,0,0)^T>=w. For u=41m+r, 0<=r<41 and m>=1, m-1 further blocks therefore produce >=mu^(m-1) legal paths ending at height 0. Extend over the last r phases by staying at height 0 (i.e. b=c). Every resulting full path has H0=Hu=0, 0<=H_t<=2, b_t in {0,1}, sum b=k, and distinct paths yield distinct b words. This gives at least mu^(floor(u/41)-1) *genuinely legal rooted* binary height<=2 profiles on every sufficiently long rational row in the slope interval. On coprime (u,k) rows, every such word is primitive. This is an endpoint-*free* legal-language existence/size bound, not integer factor distinctness inside one word.

**Status:** completed bounded computation; mathematical extrapolation uses the explicit Farey stability proof. Independent semantic review remains pending, particularly the factor-language completeness and the first-column rooted-path step.

