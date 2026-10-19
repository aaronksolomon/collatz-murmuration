# ORCA15 internal support — exact product/moment precision on native fibers

Author: internal agent `/root/arithmetic_routes`, supporting the continuing ORCA15 lineage. Date: 2026-10-18, America/Los_Angeles. Status: analytic candidate developed independently and then co-developed with ORCA15; **not independently reviewed**. No CR15 identity claimed and no remote publication performed.

Remit: attempt exact integer product admission, or a new target-required obstruction, on one original native moment/PIN assignment while retaining the distinction between fixed and variable outside histories. Sources: ORCA15/02 UF2 and PD1, final work commit `d67f0899999048e320691319b033a497433fac49`; AOP-R55–R61 blob `7726e50008a7e30f054a41757f4dc0953fee2a10`; IAHS-R5/R6 blob `d145e31d753c730af493dec72ab7d0a69198e6a2`; BISON15/08 blob `097083b47f3f9181d6038e65be63c93731446124`; latest BOBCAT15/06 PM4–PM5 blob `48fc3465f3dafd7757eb4aeae8de635f8f603ec2`. CR15 contracts and CPR1/08 were read from `cr15_pass03`.

No numerical search, generated data, Lean/Lake check, installation, paid call, or external job was run. This note records hand algebra. The local source/document commands supplied no mathematical experimental evidence.

## Orientation

The direct exact-product attempt reaches a precise local arithmetic boundary. On the **whole native moment lattice**, the number of automatic product digits beyond a common PIN precision is exactly the three-adic commonality of the original exponent powers. The bound is independent of word length and height when the exponent alphabet is bounded. On a proper mutable set, a residual product congruence can reject **the entire fixed-outside moment fiber**; if it vanishes, an explicit two-coordinate native direction gives a simple three-adic product root. None of these statements makes that root an ordinary integer, puts it inside the physical interval, or rejects the union over all outside histories.

The first-order parity observation and Hensel mechanism are inherited from ORCA PD1 and BISON/BOBCAT. The candidate extension is the exact higher-precision slope invariant, the complete first-variation statement on a mutable moment fiber, and the native-block formulation. The existing AOP-R56 divisor/square test remains the ordinary-integer test on each two-free-block slice.

## 1. Original singleton notation

Fix one original cyclic positive exponent word \(e_j\), \(j\bmod u\), with positive rational periodic profile \(q_j\):

\[
q_{j+1}=\frac{3q_j+1}{2^{e_j}}.
\]

Every \(q_j\) is a three-adic unit. Indeed its periodic denominator \(2^n-3^u\) and its actual affine numerator are units modulo three. Put

\[
b_j=3-2^{e_j},\qquad a_j=\frac{b_j}{2^{e_j}},\qquad
\sigma_j=\frac{1}{b_jq_jq_{j+1}},\qquad Q=\prod_jq_j.
\tag{S1}
\]

All \(b_j,a_j,\sigma_j,Q\) are three-adic units. Let

\[
\mathscr P(x)=\prod_j\frac{3x_j+1}{2^{e_j}}-\prod_jx_j,
\qquad
\mathscr M(x)=\sum_j\left(\frac{3x_j+1}{2^{e_j}}-x_j\right).
\tag{S2}
\]

For actual native ordinary integer inputs the values in S2 are ordinary integers. Exact product one is \(\mathscr P(x)=0\), since all starts are positive. Native odd input/output classes have increment \(2^{e_j+1}\); imposing the original PIN \(x_j\equiv q_j\pmod{3^K}\) makes their joint increment

\[
d_j=3^K2^{e_j+1}.
\tag{S3}
\]

Since \(\mathscr M(q)=0\), exact moment on a PIN vector is precisely

\[
\sum_j a_j(x_j-q_j)=0.
\tag{S4}
\]

The product derivative at the reference is

\[
\partial_j\mathscr P(q)
=-\frac{Q}{2^{e_j}q_jq_{j+1}}
=-Q a_j\sigma_j.
\tag{S5}
\]

Consequently, for \(\delta_j=x_j-q_j\in3^K\mathbb Z_3\),

\[
\mathscr P(x)
=-Q\sum_j a_j\sigma_j\delta_j+R(x),
\qquad R(x)\in3^{2K}\mathbb Z_3.
\tag{S6}
\]

This is an exact polynomial Taylor statement over \(\mathbb Z_3\): the omitted terms have degree at least two in the \(\delta_j\), and the coefficients have only three-unit denominators. It is the existing product resource, not a new conserved scalar.

## 2. The exact global slope order

Assume the exponent word is nonconstant. Define

\[
h=\min_{i,j:e_i\ne e_j}\nu_3(2^{e_i}-2^{e_j}).
\tag{S7}
\]

Then

\[
\boxed{\min_{i,j:\sigma_i\ne\sigma_j}\nu_3(\sigma_i-\sigma_j)=h.}
\tag{S8}
\]

Equivalently, for every integer \(r\ge1\), the following three statements are equivalent:

1. All \(\sigma_j\) have the same residue modulo \(3^r\).
2. All \(q_j\) have the same residue modulo \(3^r\).
3. All \(2^{e_j}\) have the same residue modulo \(3^r\).

### Proof of the equivalence

The native recurrence gives the exact identity

\[
-\frac1{\sigma_j}
=q_j\bigl(1-3(q_{j+1}-q_j)\bigr).
\tag{S9}
\]

If all \(q_j\) agree modulo \(3^r\), S9 immediately gives common slope residues. Conversely, suppose the right side of S9 equals one fixed three-unit \(c\) modulo \(3^r\). Modulo three, \(q_j\equiv c\) for every phase. If all \(q_j\equiv c\pmod{3^t}\) for \(t<r\), then \(q_{j+1}-q_j\in3^t\mathbb Z_3\), so S9 gives \(q_j\equiv c\pmod{3^{t+1}}\). Induction proves the claimed common residue through \(3^r\).

If the \(q_j\) are common modulo \(3^r\), then \(2^{e_j}=(3q_j+1)/q_{j+1}\) is common modulo \(3^r\). Conversely, if every \(2^{e_j}\equiv s\pmod{3^r}\), set \(c_0=(s-3)^{-1}\). The deviations satisfy \(s(q_{j+1}-c_0)\equiv3(q_j-c_0)\pmod{3^r}\). Traversing the whole cycle gives
\((s^u-3^u)(q_j-c_0)\equiv0\pmod{3^r}\); the coefficient is a three-unit. Hence every \(q_j\equiv c_0\pmod{3^r}\). This proves the equivalence and S8.

### Explicit order from exponent differences

Let \(g>0\) be the gcd of the nonzero integer differences \(e_i-e_j\). If both exponent parities occur, then \(h=0\). If every exponent has the same parity, then \(g\) is even and

\[
\boxed{h=1+\nu_3(g/2).}
\tag{S10}
\]

For an even difference \(d\), this follows from
\(\nu_3(2^d-1)=\nu_3(4^{d/2}-1)=1+\nu_3(d/2)\).
This last equality can be proved without importing a theorem: \(4^m-1\) has valuation one when \(3\nmid m\), by the binomial expansion of \((1+3)^m\); replacing \(m\) by \(3m\) adds exactly one valuation because \(a^2+a+1\) has valuation one whenever \(a\equiv1\pmod3\).

Thus, for example, nonconstant alphabets \(\{1,3\}\), \(\{1,7\}\), and \(\{1,19\}\) have orders one, two, and three respectively. These are algebraic examples, not numerical panels or attained physical product fibers. If \(1\le e_j\le E\), then \(h\) is bounded in terms of \(E\) alone; in the same-parity case,

\[
h\le1+\left\lfloor\log_3\frac{E-1}{2}\right\rfloor.
\tag{S11}
\]

The constant-word case has infinite common slope precision and is excluded from S7–S11. It is not a hard near-critical exception: a constant word cannot satisfy \(u<n<2u\). For positive ordinary inputs and a constant exponent, the moment also immediately rules out exponents at least three; exponent two forces every input to be one. This is an elementary inherited moment observation, not a new exclusion claim.

### A pair attaining the order can be located by predecessor powers

When \(h\ge1\), all \(q_j\) are common modulo \(3^h\), so S9 implies

\[
-\sigma_j\equiv q_j^{-1}\pmod{3^{h+1}}.
\tag{S12}
\]

Choose one original power \(s=2^{e_0}\) and \(c_0=(s-3)^{-1}\). Since \(q_j\equiv c_0\pmod{3^h}\), the preceding recurrence gives

\[
q_j\equiv \frac{s c_0}{2^{e_{j-1}}}\pmod{3^{h+1}},
\qquad
-\sigma_j\equiv
\frac{2^{e_{j-1}}}{s c_0}\pmod{3^{h+1}}.
\tag{S13}
\]

Therefore a pair whose **preceding** powers differ at exact valuation \(h\) attains the same slope-difference order. For \(h=0\), the familiar formula \(\sigma_j\equiv-2^{e_{j-1}}\pmod3\) gives the same conclusion. This makes explicit which source positions must remain modifiable.

## 3. Automatic precision on the whole moment lattice

Let \(K>h\). For every ordinary native vector satisfying all original PINs modulo \(3^K\) and exact moment,

\[
\boxed{3^{K+h}\mid\mathscr P(x).}
\tag{S14}
\]

Indeed choose one slope \(\sigma_*\); S4 and S6 give

\[
\mathscr P(x)
=-Q\sum_j a_j(\sigma_j-\sigma_*)\delta_j+R(x).
\]

The linear term is divisible by \(3^{K+h}\), and \(2K>K+h\) controls the remainder. The same divisibility is true at \(K=h\), but the clean unit-derivative conclusion below needs the strict inequality.

For \(h=0\), S14 is the already automatic common PIN product precision. For all-odd \(\{1,3\}\) words, it gives the extra digit in PD1, together with an exact explanation of why the next possible transverse digit is one level later. For exponent differences divisible by higher powers of three, the automatic precision extends accordingly. No additional precision budget is counted: this is dependence of the original product on the original moment at the fixed PIN scale.

## 4. An exact dichotomy for an entire fixed-outside mutable fiber

Fix a set \(I\) of modifiable phases with at least two members. Hold every phase outside \(I\) at its **same original ordinary native value**. Require all phases to retain their own native class and original PIN modulo \(3^K\), and require the exact original moment. Suppose this affine ordinary lattice contains a base point \(x^*\). Put

\[
r_I=\min_{i,j\in I:\sigma_i\ne\sigma_j}\nu_3(\sigma_i-\sigma_j),
\qquad 0\le r_I<K,
\tag{S15}
\]

and assume this minimum is finite. Then

\[
\boxed{\mathscr P(x)\equiv\mathscr P(x^*)
\pmod{3^{K+r_I}}}
\tag{S16}
\]

for **every** vector in this fixed-outside native moment lattice, before any cap restriction. To prove S16, apply S6 to both vectors. Their difference is supported in \(I\); subtracting one common slope modulo \(3^{r_I}\) cancels its exact moment contribution. The remaining linear term is in \(3^{K+r_I}\mathbb Z_3\), while both Taylor remainders are in \(3^{2K}\mathbb Z_3\).

Consequently:

- If \(\mathscr P(x^*)\not\equiv0\pmod{3^{K+r_I}}\), **no exact-product vector occurs anywhere in this entire fixed-outside fiber**. This includes every physical/capped subfiber of it.
- If \(\mathscr P(x^*)\equiv0\pmod{3^{K+r_I}}\), the following native two-coordinate line has a unique three-adic product root, and all its finite ternary residue classes can be lifted.

This is a conditional classification. Changing the frozen values changes the residual class in S16. It does not reject the union over all outside histories.

### Explicit integer polynomial and lift

Choose \(i,j\in I\) attaining \(r=r_I\). With \(x=x^*\), define

\[
x_i(t)=x_i+3^K2^{e_i+1}b_jt,
\qquad
x_j(t)=x_j-3^K2^{e_j+1}b_it,
\tag{S17}
\]

and leave other coordinates fixed. This preserves the exact moment because the two moment changes are \(+2\cdot3^K b_ib_jt\) and \(-2\cdot3^K b_ib_jt\). It preserves the ordinary native and PIN classes for every integer \(t\). Positivity, phase caps, reconstructed histories, root inequalities, and selected true joins still require their own permitted parameter interval; they are not implied by the congruences.

Write

\[
P(t)=\mathscr P(x(t))=A_0+A_1t+A_2t^2\in\mathbb Z[t].
\]

If \(X_{ij}\), \(Y_{ij}\) are the products of unchanged source and terminal values, respectively, then

\[
A_2=3^{2K}b_ib_j
\left(2^{e_i+e_j+2}X_{ij}-36Y_{ij}\right).
\tag{S18}
\]

The bracket is a three-unit; therefore \(\nu_3(A_2)=2K\), in particular the quadratic coefficient is nonzero. By S5 and the PIN approximation of the derivative,

\[
\frac{A_1}{3^{K+r}}
\equiv-2Qb_ib_j\frac{\sigma_i-\sigma_j}{3^r}
\not\equiv0\pmod3.
\tag{S19}
\]

The derivative approximation incurs error in \(3^{2K}\mathbb Z_3\), harmless because \(K>r\). The passing branch assumes \(3^{K+r}\mid A_0\). Thus

\[
G(t)=\frac{P(t)}{3^{K+r}}\in\mathbb Z[t],
\qquad G'(t)\not\equiv0\pmod3,
\qquad G(t)\pmod3\text{ is affine and nonconstant}.
\tag{S20}
\]

There is a unique residue \(t_m\pmod{3^m}\) satisfying \(G(t_m)\equiv0\pmod{3^m}\), for every \(m\ge1\), and these residues are compatible. The elementary induction writes a lift as \(t_m+c3^m\), \(c\in\{0,1,2\}\), and solves the unique linear congruence for \(c\). A centered ordinary representative satisfies \(|t_m|\le(3^m-1)/2\).

This proves exact finite congruence attainment. If the physical interval contains all three representatives \(-1,0,1\), it also supplies an attained passing next-digit vector and two failing next-digit vectors **on that same physical moment fiber**. Without such an interval statement the sharpness is only on the unrestricted native arithmetic lattice.

### The ordinary integer gap remains explicit

The compatible residues define one \(t_\infty\in\mathbb Z_3\), not necessarily an ordinary integer. Since the product polynomial is quadratic, an ordinary integer zero still requires its rational discriminant to be an ordinary square and the resulting root to pass the coefficient divisibility and physical tests. Those are the existing AOP-R56 joint-moment gates.

Indeed the valuations show why the three-adic square test alone supplies no rejection here:

\[
\nu_3(A_1^2-4A_2A_0)=2(K+r),
\qquad
3^{-2(K+r)}(A_1^2-4A_2A_0)\equiv1\pmod3.
\tag{S21}
\]

Thus the discriminant is always a square in \(\mathbb Q_3\) on this passing branch. The second quadratic root is also in \(\mathbb Q_3\), but has valuation \(r-K<0\); this follows from the root sum \(-A_1/A_2\) and the integral first root. Only the first root could be an ordinary integer. Separate real existence and this unique local root still do not establish a common ordinary root.

## 5. Native-block version and selected true histories

The fixed-outside assertion in §4 extends to any partition of the same original word into genuine nonempty native blocks. Write

\[
z_i=\frac{A_ix_i+B_i}{P_i},\qquad
A_i=3^{\ell_i},\quad P_i=2^{N_i},\quad B_i\in\mathbb Z_{>0}\cap\mathbb Z_3^\times,
\]

with the **actual ordered block numerator**, and let \(q_i,q_i^{\rm out}\) be its original rational start and terminal. Replace the singleton definitions by

\[
b_i=A_i-P_i,\quad a_i=b_i/P_i,
\quad \sigma_i=\frac{B_i}{b_iq_iq_i^{\rm out}},
\quad d_i=2P_i3^K.
\tag{S22}
\]

The product derivative is again \(-Qa_i\sigma_i\). The pair direction

\[
\Delta x_i=2P_i3^K b_jt,
\qquad \Delta x_j=-2P_j3^K b_it
\tag{S23}
\]

preserves native block classes, original PINs and exact moment. Its quadratic coefficient is

\[
4\cdot3^{2K}b_ib_j
\left(P_iP_jX_{ij}-A_iA_jY_{ij}\right),
\tag{S24}
\]

again of exact valuation \(2K\), and the normalized linear coefficient is exactly S19 with the block slopes. Consequently §4 applies with \(r_I\) computed from those block slopes. Native block admission preserves its entire original ordered internal itinerary; physical bounds for the translated interiors must still be checked using the block multiplier and original phase caps.

The explicit singleton identity S8 is not asserted for arbitrary block slopes. Complete repeated blocks can give identical slopes; \(r_I=\infty\) is outside this unit-tangent statement and is part of the retained singular class. AOP-R59 already handles a specific repeated-complete-word three-block ordinary-integer fiber; this note does not supersede it.

## 6. Strongest-prior disposition and next useful discriminator

- **ORCA15/02 PD1:** the mod-three predecessor parity and automatic all-odd extra digit are absorbed. S8–S14 identify the exact higher-order dependence and its exponent-gap formula; S16 concerns the whole mutable moment fiber, not just UF2's originally chosen line.
- **BISON15/08 and BOBCAT15/06 PM4–PM5:** the product quadratic, simple Hensel root, centered representatives and paid finite precision are inherited mechanisms. PM5 already jointly retains mod-seven coherence, arbitrary selected true clusters, growing past PIN, the moment, physical bounds, and reconstructed phase-zero past states below \(M\), on its selected BISON family. This note claims neither that conjunction nor first finite-digit lifting. Its scope is all original singleton words and conditional arbitrary native-block fibers, with the precise singularity order and residual obstruction stated.
- **IAHS-R5/R6:** existing two simple three-adic roots and stronger selected-family history/compensation constructions prevent interpreting a local root as exact integer admission or this algebra as domination of those witnesses.
- **AOP-R55/R56/R60:** one product and one moment are being reused. Their ordinary divisor/square and native equality selectors remain necessary; no third invariant or union exclusion has appeared.
- **Caps, root, basin, overlap and compensation:** S16 may reject a physical subfiber because it rejects its whole containing arithmetic fiber. The lifting branch acquires those physical predicates only if the actual selected representatives are proved to preserve them. Different physical witnesses cannot be spliced. In particular a pair involving the root need not preserve UF2's fixed root, and a singleton pair can break previously true incident joins.

The next substantive question is whether a target-containing collection of frozen histories makes S16's residual obstruction unavoidable, or whether an admitted changing-outside construction pays the exact ordinary square/divisibility condition on its own product polynomial. Merely taking more Hensel digits supplies neither result.

## 7. Direct approaches investigated and not promoted

An attempt to obtain a large exact-product family from rational coordinate lifts at a fixed exponent word did not give a new direction. More basically, for a fixed finite word, the positive ordinary integer product fiber is finite by successive bounding of the smallest unfixed coordinate in the strictly decreasing product factors \(3+1/x\); a limiting residual product equal to its infimum cannot occur at any finite positive vector. This has no useful uniform hard-domain size bound and is absorbed by the existing scalar/fixed-fiber perspective. It does not constrain a growing-word family.

Prime-routing connectivity is already addressed by ORCA PB1. Native product equality supplies a connected prime routing on sufficiently close coprime rows, but no target theorem here forces a disconnected component. Fixed-prime avoidance and local digits can coexist on the stronger peer families. No additional prime obstruction was established.

The two-false-join route is already closed in its declared domain by AOP-R61 and the near-critical detuning argument. Three or more false seams retain the original arithmetic coupling. This note does not present the known two-break inference as new work.

## 8. A frozen-root precision consequence with all other histories variable

As a direct consequence of S6, suppose every phase except the assigned root zero remains variable. Let the nonroot slopes all agree modulo \(3^r\), choose one of them as \(\sigma_*\), and assume

\[
s:=\nu_3(\sigma_0-\sigma_*)<r<K.
\tag{S25}
\]

Then **every** all-phase PIN-\(K\), exact-moment, exact-product vector necessarily satisfies

\[
\boxed{x_0\equiv q_0\pmod{3^{K+r-s}}.}
\tag{S26}
\]

The other phase values may vary throughout their entire native/PIN moment fiber. To prove S26, subtract \(\sigma_*\) times S4 from S6. The nonroot linear terms are in \(3^{K+r}\mathbb Z_3\); the remainder is in \(3^{2K}\mathbb Z_3\subseteq3^{K+r}\mathbb Z_3\). Exact product therefore makes
\(Q a_0(\sigma_0-\sigma_*)(x_0-q_0)\) divisible by \(3^{K+r}\). The first two factors are units and the third has exact valuation \(s\), proving the claimed root congruence.

When the root alone has one predecessor parity and every other phase has the other, one may take \(s=0,r=1\) and \(K\ge2\); exact product forces the root's additional incoming digit. More generally the gain is \(r-s\) digits. If a particular assigned integer root fails S26, its whole all-nonroot-varying fiber is empty even before physical filters. The theorem does not prove that every allowed root fails; a root already in the deeper class survives this test. In particular the numerical interval must be compared with the deeper modulus before any cap-based elimination is claimed.

## 9. A uniformly bounded free slope order after freezing a small set

The full-word order S8 does not automatically locate its attaining pair outside a frozen root or window. The following elementary propagation argument supplies a sufficient uniform alternative.

For \(E\ge2\), define

\[
H_E=\max_{1\le a<b\le E}\nu_3(2^a-2^b),\qquad B_E=H_E+1.
\tag{S27}
\]

In particular \(H_2=0\); for \(E\ge3\),
\(H_E=1+\lfloor\log_3((E-1)/2)\rfloor\).
Fix any nonempty frozen phase set \(J\) of cardinality \(f\), with mutable complement \(I\). Retain

\[
1\le e_j\le E,\qquad
n=u\log_2 3+\eta,\qquad 0<\eta\le1.
\]

If

\[
\boxed{u\ge
\max\{2(E-1)f(B_E+1),\ 3(f(B_E+1)+1)\},}
\tag{S28}
\]

then at least two mutable slopes differ, and their minimum difference order obeys

\[
\boxed{r_I\le H_E.}
\tag{S29}
\]

### Proof

Suppose instead that every mutable slope is equal modulo \(3^{B_E}\). Set \(c=-1/\sigma_*\) for one of them. From S9, any phase whose next \(t\) phase positions \(j,\ldots,j+t-1\) are all mutable satisfies \(q_j\equiv c\pmod{3^t}\), for \(t\le B_E\). The proof is the same induction as §2, but only along the named mutable interval.

Consequently, whenever the \(B_E+1\) consecutive phases starting at \(j\) avoid \(J\), both \(q_j\) and \(q_{j+1}\) equal \(c\) modulo \(3^{B_E}\), and

\[
2^{e_j}\equiv\frac{3c+1}{c}\pmod{3^{B_E}}.
\tag{S30}
\]

At most \(f(B_E+1)\) start positions have a window meeting \(J\), by the union bound over frozen phases. The nonexceptional positions exist by S28. Since \(B_E>H_E\), no two different exponents in \(\{1,\ldots,E\}\) have powers equal modulo \(3^{B_E}\). Thus all nonexceptional exponents are one fixed integer \(e_*\).

Put \(L=f(B_E+1)\). If \(e_*=1\), then \(n\le u+(E-1)L\le3u/2\), contradicting \(n>u\log_2 3>3u/2\). If \(e_*\ge2\), then \(n\ge2u-L\ge5u/3+1\), contradicting \(n\le u\log_2 3+1<5u/3+1\). The elementary strict bounds \(3/2<\log_2 3<5/3\) follow from \(8<9\) and \(27<32\). This contradiction proves S29, including exclusion of the infinite-order mutable-slope case.

The argument is independent of the location or contiguity of the frozen set. It applies, eventually for fixed \(E\), to a frozen root window of \(O(\log u)\) phases as well as to the single assigned root. It is a statement about the existence of a bounded-order product direction **outside** those frozen phases, not about exact product attainment.

### A conditional passing baseline that retains the frozen values

Suppose \(K>H_E\), S28 holds, and one ordinary native exact-moment base vector \(x^*\) agrees with the original reference at **every phase** modulo \(3^{K+H_E}\). Then its product defect is divisible by \(3^{K+H_E}\), already before using the extra moment dependence. Since \(r_I\le H_E\), the residual obstruction of §4 vanishes for the same base point regarded at PIN depth \(K\). An attaining mutable pair therefore supplies the unit quadratic lift while every frozen value stays unchanged. Any additional common dyadic factor in all native increments only multiplies the unit linear coefficient by a three-unit, so the same algebra preserves a paid common finer future cylinder.

This is a useful interface with UF3 or its frozen-window refinement: the baseline costs at most \(H_E\) additional incoming digits, and the product adjustment may use the coarser demanded depth \(K\) on the mutable coordinates. The physical cost of that baseline, the chosen centered lift, and every past/future multiplier must all be paid on the same vector before claiming a physical conjunction. No such quantitative physical construction or exact ordinary product root is asserted in this note.
