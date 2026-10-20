# Proposed AOP result — word-controlled product precision and frozen-outside moment fibers

**Status: Proved conditional in independently reviewed ORCA15/03 source; newly edited destination text still requires a separate noncoauthor review. Not adopted.** **Bound Result.**

**Canonical destination:** New result after AOP-R61 in \`docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md\`. Codex assigns stable ID and applies reviewed canonical text.

**Exact source and reviews:** ORCA15/03 §§1, 4.1–4.3, blob \`42b731be09fd45411b01840ce495c22b26972196\`; complete \`arithmetic_routes_slope_precision.md\`, blob \`ec77946934c4f57c163e8315427e46d5d9fcfc36\`, independently ACCEPTED in \`product_geometry_arithmetic_review.md\` (blob \`c0cfcf1687b33dd83312f8d35e6e9a9b84b30a17\`, source §§1–8) and \`continuation-slope9-review.md\` (blob \`bd814dbdb376bb0bfee4ce73ff179041ead94307\`, §9). Assembly §§4–7 separately ACCEPTED in \`continuation-assembly47-review.md\`, blob \`c2a8c8d2f93fac022774f5248eb98f0742c317f1\`. Strongest adopted prior AOP-R55/R56/R60 and ORCA15/02 PD1. Finite product digits in prior BISON/BOBCAT sources do not supply this whole fixed-outside statement.

## Statement: global order and automatic finite precision

Fix an original cyclic, nonconstant positive-exponent word \(e=(e_j)_{j\bmod u}\), \(n=\sum_j e_j\), \(D=2^n-3^u>0\), and its rational positive periodic profile \(q_j\) satisfying \(2^{e_j}q_{j+1}=3q_j+1\). All \(q_j\) are three-adic units. Put

~~~math
b_j=3-2^{e_j},\quad a_j=b_j/2^{e_j},\quad
\sigma_j=\frac{1}{b_jq_jq_{j+1}},\qquad
\mathscr P(x)=\prod_j y_j-\prod_j x_j,\quad
y_j=\frac{3x_j+1}{2^{e_j}}. \tag{S.1}
~~~

An **ordinary native moment/PIN-\(K\) assignment** is one positive odd integer vector \(x_j\), with exact outgoing \(e_j=\nu_2(3x_j+1)\), positive odd \(y_j\), every \(x_j\equiv q_j\pmod{3^K}\) in \(\mathbb Z_3\), and \(\sum_j(y_j-x_j)=0\). This does NOT impose phase caps, a numerical root license, indexed joins, or overlapping actual histories.

For the nonconstant exponent word define

~~~math
h=\min_{i,j:e_i\ne e_j}\nu_3(2^{e_i}-2^{e_j}).
\tag{S.2}
~~~

For every \(r\ge1\), equality of all \(\sigma_j\) modulo \(3^r\), equality of all \(q_j\) modulo \(3^r\), and equality of all \(2^{e_j}\) modulo \(3^r\) are equivalent. In particular

~~~math
\min_{i,j:\sigma_i\ne\sigma_j}\nu_3(\sigma_i-\sigma_j)=h.
\tag{S.3}
~~~

When both exponent parities occur \(h=0\). Otherwise put \(g=\gcd\{|e_i-e_j|:e_i\ne e_j\}>0\), which is even, and \(h=1+\nu_3(g/2)\). For \(K>h\), every such ordinary native moment/PIN-\(K\) assignment satisfies

~~~math
3^{K+h}\mid\mathscr P(x).
\tag{S.4}
~~~

This is a LOWER bound on all attained product digits, not an assertion that every vector has exact valuation \(K+h\), or even that its admitted physical subfiber is nonempty.

## Theorem: the entire frozen-outside exact-moment fiber

Fix mutable original phases \(I\) with at least two members. Freeze all \(x_j\) for \(j\notin I\) at specified ordinary values. Assume this **same** outside, full native and all-phase PIN-\(K\) conditions, and exact moment have at least one ordinary base point \(x^*\). Put

~~~math
r_I=\min_{i,j\in I:\sigma_i\ne\sigma_j}
\nu_3(\sigma_i-\sigma_j),\qquad 0\le r_I<K.
\tag{S.5}
~~~

Every native all-phase PIN-\(K\) exact-moment vector with that SAME frozen outside has

~~~math
\boxed{\mathscr P(x)\equiv\mathscr P(x^*)\pmod{3^{K+r_I}}.}
\tag{S.6}
~~~

A nonzero common residual rules out ordinary exact-product completion **throughout this entire declared moment fiber**, even with physical conditions relaxed; any capped, basin-licensed or join-constrained subfiber is therefore empty. It does NOT imply the residual is nonzero for a genuine cycle or every changing outside assignment.

On the zero-residual branch choose \(i,j\in I\) attaining \(r_I\) and set

~~~math
x_i(t)=x_i^*+3^K2^{e_i+1}b_jt,\qquad
x_j(t)=x_j^*-3^K2^{e_j+1}b_it.
\tag{S.7}
~~~

Every other original value stays unchanged; native residue classes and exact moment remain preserved for every \(t\in\mathbb Z\). For the **ordinary integer** polynomial \(\mathscr P(x(t))=A_0+A_1t+A_2t^2\),

~~~math
3^{K+r_I}\mid A_0,\qquad
\nu_3(A_1)=K+r_I,\qquad \nu_3(A_2)=2K.
\tag{S.8}
~~~

Hence \(\mathscr P(x(t))/3^{K+r_I}\) reduces to a nonconstant affine polynomial modulo three, has one parameter root class modulo \(3^m\) for each \(m\ge1\), and one compatible root in \(\mathbb Z_3\). The discriminant is a square in \(\mathbb Q_3\), with normalized valuation \(2(K+r_I)\), while the other parameter root has negative valuation \(r_I-K\) and lies outside the specified integral PIN-\(K\) parameter line. **Neither root is proved an ordinary integer product-one point within the original physical interval.** The AOP-R56 ordinary divisibility, square and labelled history/root/cap tests remain separate.

The identical frozen-fiber and unit quadratic argument holds for genuine original native blocks \(z_i=(A_ix_i+B_i)/P_i\), with \(A_i=3^{\ell_i}\), \(P_i=2^{N_i}\), \(b_i=A_i-P_i\), and \(\sigma_i=B_i/(b_iq_iq_i^{\mathrm{out}})\), using the actual ordered block numerators. The native starting step is \(2P_i3^K\), and the moment-neutral pair uses \(+2P_i3^Kb_jt\) and \(-2P_j3^Kb_it\). Entire original block interiors remain actual native histories, subject to their own physical admission. The word-exponent equivalence (S.3) is NOT transferred to arbitrary block slopes, and repeated blocks with coincident slopes are not covered by (S.5).

If all nonroot slopes agree modulo \(3^r\) while the root slope differs from one at exact order \(s<r<K\), exact product and moment imply the separate necessary deeper root PIN

~~~math
\boxed{x_0\equiv q_0\pmod{3^{K+r-s}}.}
\tag{S.9}
~~~

A root already in that deeper class survives; no generic root-cap violation follows.

## Uniform mutable direction after freezing a small set

Let \(1\le e_j\le E\), \(E\ge2\), \(n=u\log_2 3+\eta\), \(0<\eta\le1\). Define

~~~math
H_E=\max_{1\le a<b\le E}\nu_3(2^a-2^b),\quad
B_E=H_E+1,\quad H_2=0,\quad
H_E=1+\lfloor\log_3((E-1)/2)\rfloor\ (E\ge3).
~~~

Freeze any NONEMPTY \(f\)-phase set. If

~~~math
u\ge\max\{2(E-1)f(B_E+1),\ 3(f(B_E+1)+1)\},
\tag{S.10}
~~~

two mutable singleton slopes differ at order at most \(H_E\). If \(K>H_E\) and an ordinary native moment baseline exists with all-phase PIN depth \(K+H_E\), its demanded PIN-\(K\) frozen-fiber residual passes and the above pair admits formal ternary lifting. These may be \(O(\log u)\) frozen phases on bounded-alphabet rows; the theorem does NOT cover a frozen complement of \(u-2\) phases. A \(3^K\) correction does not necessarily retain the baseline's **extra** \(H_E\) PIN digits, physical caps or true joins.

## Proof

The native product derivative and original rational recurrence give

~~~math
\partial_j\mathscr P(q)=-
\left(\prod_iq_i\right)a_j\sigma_j,\quad
-\sigma_j^{-1}=q_j[1-3(q_{j+1}-q_j)].
\tag{S.11}
~~~

The right-hand identity starts an induction from common slope residues mod three to common state residues mod \(3^r\): if all states agree mod \(3^{r-1}\), their consecutive differences have that depth, and the right side increases common depth by one. Conversely common state residues immediately give common slopes; the native recurrence gives common exponent powers. If all powers are the same \(s\) modulo \(3^r\), the cyclic state recurrence has the unique constant solution \((s-3)^{-1}\), because \(s^u-3^u\) is a three-unit. The exact \(h\) formula follows from \(\nu_3(4^a-1)=1+\nu_3(a)\), by binomial expansion and successive cubing.

With \(\Delta_j=x_j-q_j\in3^K\mathbb Z_3\), polynomial Taylor expansion has

~~~math
\mathscr P(x)=-
\left(\prod_iq_i\right)\sum_j a_j\sigma_j\Delta_j+
R(x),\quad R(x)\in3^{2K}\mathbb Z_3.
\tag{S.12}
~~~

The exact moment equals \(\sum_j a_j\Delta_j=0\) after subtracting the rational zero moment. Subtract a common slope from every linear coefficient: globally this proves (S.4) for \(K>h\). Subtract expansions for two points with the same frozen outside; the mutable changes have zero moment, the mutable slopes are common modulo \(3^{r_I}\), and \(2K>K+r_I\). This proves (S.6) for the entire fiber.

Under (S.7), the two moment changes are \(+2\cdot3^Kb_ib_jt\) and its negative. If \(X_{ij}\) and \(Y_{ij}\) denote the unchanged source and terminal complementary products, then

~~~math
A_2=3^{2K}b_ib_j
[2^{e_i+e_j+2}X_{ij}-36Y_{ij}].
\tag{S.13}
~~~

The first bracket term is a three-unit and the second divisible by nine, giving \(\nu_3(A_2)=2K\). Derivatives at the reference differ by the pair slope difference at exact order \(r_I\); errors caused by the baseline displacement start at order \(2K>K+r_I\). Hence \(\nu_3(A_1)=K+r_I\). The normalized quadratic term vanishes modulo three and the linear term is a unit. Digit lifting produces the unique three-adic parameter root. Its discriminant is dominated by \(A_1^2\): \(4A_2A_0\) has order at least \(3K+r_I>2(K+r_I)\); the second root valuation is \(r_I-K<0\). The block pair's quadratic coefficient is \(4\cdot3^{2K}b_ib_j[P_iP_jX_{ij}-A_iA_jY_{ij}]\), whose first bracket term is a three-unit, proving the parallel block claim. For (S.9), subtract the common nonroot slope times the moment: modulo \(3^{K+r}\) the nonroot terms and quadratic remainder vanish, so the root displacement must carry \(r-s\) extra factors of three.

Finally assume, for contradiction, all mutable slopes agree modulo \(3^{B_E}\). Every consecutive \(B_E+1\) mutable-phase window forces one common exponent power modulo \(3^{B_E}\) by repeated use of (S.11). At most \(f(B_E+1)\) starting windows meet the frozen set. By the definition of \(H_E\), distinct exponents in \(1,\ldots,E\) have distinct powers mod \(3^{B_E}\), so outside those exceptional starts all exponents equal one \(e_*\). If \(e_*=1\), the size bound makes \(n\le3u/2\). If \(e_*\ge2\), it makes \(n\ge5u/3+1\). Both contradict \(3/2<\log_2 3<5/3\) and \(0<\eta\le1\). Thus a mutable pair has difference order at most \(H_E\). The extra baseline PIN gives residual zero at depth \(K+r_I\), as claimed. QED.

**Scope:** This is a same-fiber method boundary, NOT target-wide exclusion. A zero residual may still fail ordinary divisibility, discriminant square, physical bounds, root and overlapping actual history. A nonzero residual for one outside assignment is not forced across variable outside histories or words. A genuine integral reference-root cycle, if present, is the residual-zero branch and is never excluded by this statement.