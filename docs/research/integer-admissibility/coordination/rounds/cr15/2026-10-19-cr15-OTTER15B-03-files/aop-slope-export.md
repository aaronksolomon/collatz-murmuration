# Proposed AOP result — word-controlled product precision and fixed-outside moment fibers

**Status: Proved conditional in independently reviewed ORCA15/03 source; this edited destination export is NOT yet independently reviewed or adopted.** **Bound Result.**
**Canonical destination:** append as a new separately labelled theorem after AOP-R61 in `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md`. Codex chooses result number, checks conflicts, and performs canonical edits.
**Source:** ORCA15/03 §§1, 4.1–4.3, Git blob `42b731be09fd45411b01840ce495c22b26972196`; full proof `ORCA15-03-files/arithmetic_routes_slope_precision.md` blob `ec77946934c4f57c163e8315427e46d5d9fcfc36`. Independent source reviews `product_geometry_arithmetic_review.md` blob `c0cfcf1687b33dd83312f8d35e6e9a9b84b30a17` (source §§1–8) and `continuation-slope9-review.md` blob `bd814dbdb376bb0bfee4ce73ff179041ead94307` (source §9), plus `continuation-assembly47-review.md` blob `c2a8c8d2f93fac022774f5248eb98f0742c317f1`. All mathematical reviews are analytic, not Lean.
**Strongest prior:** AOP-R55/R56/R60 original product/moment and native integer fibers, ORCA15/02 PD1; BISON15/08 and BOBCAT15/06 previously lift finite product digits on selected word families. This result identifies the *entire fixed-outside fiber's* residual, the global word-determined first variable slope order and an exact strict-depth quadratic direction, not a second conserved scalar.

## Original cyclic setting and word slope order

Fix an original cyclic nonconstant positive-exponent word `e_j` (indices mod `u`) with `n=sum e_j`, `D=2^n-3^u>0` and its positive rational periodic profile `q_j`, defined by `2^{e_j}q_{j+1}=3q_j+1`. Put
~~~math
b_j=3-2^{e_j},quad a_j=b_j/2^{e_j},qquad
sigma_j=rac{1}{b_jq_jq_{j+1}},quad
mathscr P(x)=prod_jy_j-prod_jx_j,quad
y_j=rac{3x_j+1}{2^{e_j}}.
	ag{S.1}
~~~
Every `q_j`, `b_j`, `a_j`, `sigma_j` is a three-adic unit. A native assignment is a vector of **positive odd ordinary integers** `x_j` having the exact outgoing valuation `e_j`, with `y_j` positive odd; requiring `x_j congruent q_j mod 3^K` is the ORIGINAL depth-`K` incoming PIN. Original caps, rooted occurrence bounds, interval restrictions and true indexed joins are additional, not part of the unrestricted lattice.

For a nonconstant word define
~~~math
h=min_{i,j:e_i
e e_j}
u_3(2^{e_i}-2^{e_j}).
	ag{S.2}
~~~
For every `r>=1`, the following three conditions are equivalent: all `sigma_j` have one residue mod `3^r`; all `q_j` do; all powers `2^{e_j}` do. In particular,
~~~math
min_{i,j:sigma_i
esigma_j}
u_3(sigma_i-sigma_j)=h.
	ag{S.3}
~~~
If both exponent parities occur, `h=0`; if all exponents have the same parity and their nonzero differences have positive gcd `g`, then `h=1+nu_3(g/2)`. Constant exponent words are excluded from this finite-order statement.

For an ordinary native all-phase PIN-`K` assignment with **exact first moment** `sum_j(y_j-x_j)=0`, if `K>h` then
~~~math
3^{K+h}midmathscr P(x).
	ag{S.4}
~~~
This is only a guaranteed **lower precision**: a particular point may have more digits, and existence inside an original finite cap box is not implied.

## Entire frozen-outside moment fiber

Let `I` be at least two original mutable phases. Freeze every `x_j` for `j notin I` at a specific set of ordinary native values. Suppose at least one ordinary positive native, all-phase PIN-`K`, **exact-moment** base assignment `x^*` with that same frozen outside exists. Set
~~~math
r_I=min_{i,jin I:sigma_i
esigma_j}
u_3(sigma_i-sigma_j),
qquad 0le r_I<K<infty.
	ag{S.5}
~~~
Every other ordinary assignment in that **entire same frozen-outside native/PIN-`K` exact-moment lattice** obeys
~~~math
oxed{mathscr P(x)equivmathscr P(x^*)pmod{3^{K+r_I}}.}
	ag{S.6}
~~~
If the common residual `mathscr P(x*) mod 3^{K+r_I}` is nonzero, then **all** exact-product repairs in this declared fiber are impossible, even allowing arbitrary native-typed integer coordinates and ignoring physical bounds. This excludes every more restricted original-cap/history/receiver subfiber too, but not a changed frozen outside, different word, residue class, root or cut.

If the residual is zero, choose `i,j in I` attaining `r=r_I` and put
~~~math
x_i(t)=x_i^*+3^K2^{e_i+1}b_j t,qquad
x_j(t)=x_j^*-3^K2^{e_j+1}b_i t,qquad tinmathbb Z.
	ag{S.7}
~~~
All other coordinates stay fixed, and the moment, native congruences and PIN-`K` classes remain exact for all integer parameters. Define `P(t)=mathscr P(x(t))=A_0+A_1t+A_2t^2` in `Z[t]`. Then
~~~math
3^{K+r}mid A_0,quad 
u_3(A_1)=K+r,quad

u_3(A_2)=2K,quad
3^{-(K+r)}P(t)pmod 3
 hbox{is nonconstant affine}.
	ag{S.8}
~~~
Consequently there is one compatible parameter class mod `3^m` for every `m>=1` and one root in `Z_3`, with a centered representative `|t_m|<3^m/2`. The quadratic discriminant has `nu_3(A_1^2-4A_2A_0)=2(K+r)` and a square three-adic unit after normalization. Its *other* parameter root has negative valuation `r-K` and fails this integral PIN-`K` parameter line. **Neither 3-adic root is thereby a positive real or ordinary-integer exact-product completion.** Native positivity, phase/root caps, past/future availability, selected true joins, ordinary rational-square/discriminant divisibility and the bounded parameter interval must be checked on the same candidate.

There is a native-block version: for an original true internal block `z_i=(A_ix_i+B_i)/P_i`, `A_i=3^{ell_i}`, `P_i=2^{N_i}`, `b_i=A_i-P_i` and `sigma_i=B_i/(b_iq_iq_i^{out})`, use genuine ordered block numerator `B_i` and each root's native step `2P_i3^K`. The moment-neutral pair steps are `+2P_i3^Kb_jt` and `-2P_j3^Kb_it`; its quadratic coefficient again has exact valuation `2K`. The residual/simple-lift conclusions hold whenever **these block slopes differ** at order `r_I<K`. Interior physical constraints are separate. Singleton exponent equivalence (S.3) is not claimed for general blocks or coincident repeated-block slopes.

## Root precision and small-frozen-set corollaries

If the nonroot slopes are all equal modulo `3^r`, while the root differs from one of them at exact order `s<r<K`, exact product together with exact moment and PIN-`K` forces
~~~math
oxed{x_0equiv q_0pmod{3^{K+r-s}}.}
	ag{S.9}
~~~
A root already in this deeper class survives. The additional PIN does **not** reject a numerical root until its original root-cap interval is compared with the actual residue progression.

For bounded alphabet `1<=e_j<=E`, `E>=2`, define
~~~math
H_E=max_{1le a<ble E}
u_3(2^a-2^b),qquad
B_E=H_E+1.
~~~
Here `H_2=0`, and `H_E=1+floor(log_3((E-1)/2))` for `E>=3`. Suppose `n=u log_2 3+eta` with `0<eta<=1`. Freeze any nonempty `f` phases, not necessarily consecutive. If
~~~math
ugemax{2(E-1)f(B_E+1),,3(f(B_E+1)+1)},
	ag{S.10}
~~~
then **some two remaining mutable slopes** differ at order at most `H_E`. If `K>H_E` and there is an ordinary exact-moment native baseline having *all-phase* PIN precision `K+H_E`, it automatically passes the residual (S.6) for demanded precision `K` and admits the same pair's formal 3-adic lift. The lift need not preserve the **extra** `H_E` baseline digits, original physical bounds or selected true joins. This controls a bounded/few-frozen phase set only; it does not cover a frozen complement of size `u-2`.

## Proof

The reference product derivative is
~~~math
partial_jmathscr P(q)=
-left(prod_iq_iight)a_jsigma_j,
quad -sigma_j^{-1}=q_j[1-3(q_{j+1}-q_j)].
	ag{S.11}
~~~
The second identity implies slope agreement mod `3^r` iff reference-state agreement mod `3^r`: the right side gives the base mod 3 and raises it inductively one digit via the factor 3. The recurrence converts reference-state agreement to common powers `2^{e_j}`. Conversely when every power is a common unit `s`, the unique cyclic solution mod `3^r` is constant `(s-3)^{-1}`: its deviation recurrence has factor `3/s`, and `s^u-3^u` is a unit. The formula for `h` follows from `nu_3(4^v-1)=1+nu_3(v)` by binomial expansion and cubing.

For any vector `x-qin(3^K Z_3)^u`, polynomial Taylor expansion gives
~~~math
mathscr P(x)=
-left(prod_iq_iight)sum_j a_jsigma_j(x_j-q_j)
+R(x),qquad R(x)in3^{2K}Z_3.
	ag{S.12}
~~~
Exact moment subtracts one common slope `sigma_*` times `sum_j a_j(x_j-q_j)=0`. Taking global `sigma_*` yields (S.4). For two points on the fixed-outside moment lattice, subtract the expansions: changes outside `I` vanish, the mutable moment contributions sum to zero, and all mutable slopes are equal mod `3^{r_I}`. Since `2K>K+r_I`, the difference of defects vanishes mod `3^{K+r_I}`, proving (S.6).

The pair in (S.7) has changes in moment `+2,3^Kb_ib_jt` and `-2,3^Kb_ib_jt`. Its quadratic coefficient is
~~~math
A_2=3^{2K}b_ib_jigl(2^{e_i+e_j+2}X_{ij}-36Y_{ij}igr),
	ag{S.13}
~~~
with `X,Y` the unchanged ordinary source/terminal complementary products. The first term in parentheses is a three-unit and the second multiple of nine. Thus `nu_3(A_2)=2K`. Its linear coefficient equals the derivative slope difference to order `K+r`, because the difference between actual `x^*` and `q` costs another `K` factors of three. Therefore `nu_3(A_1)=K+r` and its normalized residue is a unit; the quadratic term vanishes mod 3 after normalization. Elementary Hensel digit lifting gives one root class mod each `3^m` and a `Z_3` root. The discriminant's leading term has order `2(K+r)`; its correction `4A_2A_0` has order at least `3K+r>2(K+r)`. The other root parameter has valuation `r-K<0`.

For a true native block, differentiating `z_i/x_i` produces slope `B_i/(b_iq_iq_i^{out})`; the pair increments preserve entire block native cylinders. Their quadratic coefficient is
`4,3^{2K}b_ib_j(P_iP_jX_{ij}-A_iA_jY_{ij})`, with a unit first term and a 3-divisible second term, so the same argument applies.

For (S.9) subtract the common nonroot slope times moment in (S.12) modulo `3^{K+r}`. The nonroot terms and quadratic remainder vanish; the root term has coefficient valuation `s`, hence must carry at least `K+r-s` digits.

For (S.10), assume all mutable slopes agree mod `3^{B_E}`. An interval of `B_E+1` mutable phases implies reference values at its initial two positions agree mod `3^{B_E}` by repeated use of (S.11), hence its initial power is the common residue. At most `f(B_E+1)` cyclic windows meet the frozen set. Distinct exponents `1,ldots,E` have distinct powers mod `3^{B_E}`. Therefore all but at most `f(B_E+1)` exponents equal one `e_*`. The size bound forces either `nle3u/2` if `e_*=1` or `nge5u/3+1` if `e_*ge2`, contradicting `3/2<log_2 3<5/3` and `0<eta<=1`. Hence a mutable pair has order at most `H_E`. An extra baseline PIN depth `K+H_E` makes the initial product residual zero mod `3^{K+r_I}`, supplying the conditional passing branch. QED.

**Scope:** A selected residual can reject every integer in ONE frozen-outside moment fiber, not the union of all different outside histories, words or roots. The passing branch is only a local 3-adic lift, not a physical ordinary exact-product point. Constant words and singular coincident block slopes require separate treatment. The genuine zero-defect rational periodic cycle branch is retained; if it exists as an integer assignment it passes every congruence and is not excluded.