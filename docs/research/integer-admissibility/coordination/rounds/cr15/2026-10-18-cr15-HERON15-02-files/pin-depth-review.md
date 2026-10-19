# Independent review: QUAD22's exact residue depth and finite-word calibration

Reviewer: internal HERON15 contributor h15r2_continuation. Date: 2026-10-19. No remote publication or new CR identity claim is made by this receipt.

## 1. Exact reviewed object, independence and verdict

The exact reviewed main is [2026-10-18-cr15-HERON15-02-work.md](../2026-10-18-cr15-HERON15-02-work.md), **65,909 bytes**, SHA256 **483e2baa382a56b6749307a4ac2c6f603af0607c30ac61a20f08a310037d3cd8**, Git blob **c8d7f291e09559b653e56fbd2c26d41b2ff0a987**.

I read **all of §16, including §16.1**. The initial §16 through QPIN.7 was first reviewed in the **64,154-byte** snapshot, SHA256 **f13a356708eba16a935d556fbdf905d8344831a0383a19083c3b9d58d63a69f8**, Git blob **d2d1ef94685166f5f8ca0792d5b7416b0a47886c**. A document hash check verified that this complete 64,154-byte prefix is unchanged in the current main. Section 16.1 is the sole later mathematical extension reviewed by this receipt.

The underlying QUAD22 arithmetic is also pinned in §9 of [polynomial-support.md](polynomial-support.md), **32,803 bytes**, SHA256 **572b6691d727aa70fbd6e83c1c27ffc0d364196fb00a86f2fa3876a440ba3233**.

The parent constructed both the exact PIN-depth calculation and the general permutation/CRT extension. I did not coauthor either. I previously coauthored general affine-return material and one specific four-step finite-prefix calibration. This receipt independently accepts the new PIN calculation and the distinct general permutation/CRT argument; it does not independently reaccept those earlier coauthored interfaces or my particular earlier example.

**Verdict: ACCEPT all of §16, including QPIN.1–QPIN.8, the cap-dependent depth corollary and §16.1's quantified finite-word/parameter statement, with the printed scope limitations. No mathematical correction is required.**

All checks were analytic and by hand. Source/document reads, byte counts and hashes were the only executed checks. There was no numerical research execution, finite search, computer algebra execution, Lean/Lake check or formal verification.

## 2. Fixed word, assigned vector and reference

Fix a positive QUAD22 parameter $k$, with $s=2016k+1$, and suppose an actual positive odd outside history of length $\ell=u-2\ge1$ takes the displayed $r$ to the displayed $z$. Append the two actual exponent-two steps at $z,F(z)$, where $F(x)=(3x+1)/4$. Let the resulting full word have sum $n$ and $D=2^n-3^u>0$.

For clarity, let $y_j$ denote the actual trajectory, and let $X_j$ be the assigned full source vector:

$$
X_j=y_j\quad(0\le j<\ell),\qquad
X_\ell=s,\qquad X_{\ell+1}=t.
$$

Thus $y_0=r$, $y_\ell=z$ and $y_u=r-378k$, while the assigned last two sources are $s,t$.

The cyclic rational reference phases $q_j$ belong to this same complete word, with

$$
q_u=q_0,\qquad 2^{e_j}q_{j+1}=3q_j+1.
$$

Their denominators are three-units because $D\equiv2^n\not\equiv0\pmod3$; division by powers of two preserves that property. Consequently their ordinary congruences modulo $3^h$ are well-defined.

Write $a=\nu_3(k)$, which is finite because $k\ge1$. No canonical placement, ultra-close condition, ordinary-height bound or phase cap is used for the exact valuations in §§3–6 below.

## 3. Exact root and actual outside depths

The attained full return gives

$$
r-q_0=\frac{2^n\,378k}{D}.
$$

The factorization $378=2\cdot3^3\cdot7$, together with the three-unit denominator and power of two, proves

$$
\nu_3(r-q_0)=a+3.
$$

There is no possible cancellation against $D$ at three.

For the actual outside prefix, affine propagation gives

$$
y_j-q_j=\frac{3^j}{2^{E_j}}(r-q_0).
$$

Therefore

$$
\nu_3(X_j-q_j)=a+3+j
\quad(0\le j\le u-3),
$$

and, at the actual outside terminal,

$$
\nu_3(z-q_{u-2})=a+3+(u-2)=a+u+1.
$$

The indexing includes the actual root as $j=0$ and excludes the terminal $z$ from the assigned outside-source list, as required. At the smallest permitted length $u=3$, there is one assigned outside source, and the terminal depth is $a+4$; no phases overlap or disappear in that boundary case.

## 4. The first free source is the shallower congruence

The exact expansions give

$$
z-s
 =3552k+4064256k^2
 =3k(1184+1354752k).
$$

Here $1184\equiv2\pmod3$ and $1354752\equiv0\pmod3$, so the factor in parentheses is a three-unit for every integer $k$. Hence

$$
\nu_3(z-s)=a+1.
$$

In

$$
s-q_{u-2}=(s-z)+(z-q_{u-2}),
$$

the two summands have unequal valuations $a+1$ and $a+u+1$. Since $u\ge3$, the latter is strictly larger. There can be no cancellation of the leading ternary digit, and therefore

$$
\nu_3(s-q_{u-2})=a+1.
$$

Thus the first false assigned join $z-s$ has exactly the same ternary valuation as the assigned source error at $s$.

## 5. The second free source has the same exact minimum

The independently assigned difference is

$$
t-F(s)
 =4704k+7112448k^2
 =3k(1568+2370816k).
$$

The coefficients satisfy $1568\equiv2\pmod3$ and $2370816\equiv0\pmod3$. Consequently

$$
\nu_3(t-F(s))=a+1.
$$

The first free exponent is exactly two, so the reference recurrence gives

$$
F(s)-q_{u-1}
=\frac34(s-q_{u-2}).
$$

Its valuation is $a+2$. Therefore the decomposition

$$
t-q_{u-1}
=(t-F(s))+(F(s)-q_{u-1})
$$

again has unequal summand valuations, and

$$
\nu_3(t-q_{u-1})=a+1.
$$

Both printed coefficient factorizations and both strict valuation comparisons are correct.

## 6. Exact all-phase residue criterion

The outside sources have depths at least $a+3$, while each free source has depth exactly $a+1$. Thus

$$
\boxed{\min_{j<u}\nu_3(X_j-q_j)=a+1=1+\nu_3(k).}
$$

For each integer $h\ge1$,

$$
X_j\equiv q_j\pmod{3^h}\ \text{for every }j
\quad\Longleftrightarrow\quad
h\le1+\nu_3(k).
$$

This is an equivalence, not only a necessary bound. At the first failing depth $h=a+2$, both free sources fail, while every assigned outside source still passes. The original numerical root $r$ has depth $a+3$, exactly two digits more than the all-phase minimum. The word “root” in this statement denotes the initial assigned root $r$.

The conclusion is uniform over every outside word satisfying the actual attachment hypothesis. No existence of such a word is inferred. The scope is the original cyclic reference residues; it does not independently assert reconstructed past caps, common physical histories, consistency of overlaps or a joined cycle.

## 7. The cap-dependent corollary has the correct strict constant

Add canonical placement, the ultra-close condition $0<\eta<1/u$ and the original cap of the assigned free source $t$. The same outside attachment already supplies the full assigned exact product. The original source height at $t$ is zero, and QH.2 gives

$$
u>\frac{7s-4}{8}=1764k+\frac38.
$$

If the all-phase residue depth $h$ is attained, the exact criterion above implies

$$
3^h\le3^{a+1}\le3k.
$$

Since $1764=3\cdot588$, the strict length inequality yields

$$
\boxed{3^h\le3k<\frac{u}{588}.}
$$

Thus $3^h\ge u/588$ is incompatible with the simultaneous conditions. There is no rounding error or equality exception.

This part uses the cap at $t$, the same-vector product and the ultra-close canonical domain. It does not use a licensed root cap, a pointwise height ceiling, an outside-length upper bound or a basin condition. The calculation of exact residue depth in the preceding sections remains valid without these additional cap hypotheses.

## 8. §16.1 — every fixed finite root word has a parameter class

Fix a nonempty finite positive exponent word of length $v$, with sum $N\ge1$. The QUAD22 root can be written as

$$
r(k)=1+2f(k),\qquad
f(k)=1755k+1143072k^2.
$$

These are exactly half the nonconstant coefficients of
$r(k)=1+3510k+2286144k^2$.

For distinct integers $k,k'$,

$$
f(k')-f(k)
=(k'-k)\bigl(1755+1143072(k'+k)\bigr).
$$

The second factor is odd, since $1755$ is odd and $1143072$ is even. It is also nonzero. Hence

$$
\nu_2(f(k')-f(k))=\nu_2(k'-k).
$$

Because $f$ is an integer polynomial, it defines a map on residues modulo $2^N$. Distinct parameter classes have differences with binary valuation less than $N$, so their images remain distinct. This is injectivity of a finite set of $2^N$ residues into itself, hence bijectivity.

The inherited exact native-cylinder criterion assigns the prescribed finite word exactly one odd root residue modulo $2^{N+1}$. The extra final bit records oddness of the terminal state. For example, writing the finite word's affine endpoint as $(3^v x+B)/2^N$, the defining residue is

$$
3^v x+B\equiv2^N\pmod{2^{N+1}};
$$

the usual positive-exponent prefix induction is equivalent to all the prescribed exponents being exact. The power $3^v$ is invertible modulo $2^{N+1}$, so the odd class is unique.

The map $r(k)=1+2f(k)$ carries parameter residues modulo $2^N$ bijectively onto odd root residues modulo $2^{N+1}$. Thus **exactly one parameter class modulo $2^N$** gives the prescribed finite itinerary. The modulus in the parent statement is correct; no extra factor of two is needed for the parameter.

Every positive parameter in this class has a positive ordinary root and therefore realizes the actual finite word. This supplies finite actual continuation, not an endpoint relation to the separately prescribed $z$.

## 9. CRT independently fixes the exact parameter valuation

Fix also an integer $h\ge1$. Impose

$$
k\equiv3^{h-1}\pmod{3^h}.
$$

Every integer in this class has $\nu_3(k)=h-1$, because it is $3^{h-1}$ times a number congruent to one modulo three.

The binary modulus $2^N$ is coprime to $3^h$. CRT therefore combines this class with the unique finite-word parameter class into one residue class modulo $2^N3^h$. That class contains infinitely many positive parameters. All previously proved ordinary local QUAD22 boundary properties remain valid, because they hold for every positive $k$.

The quantifiers are important and are correctly printed: **for each fixed finite positive word and each fixed depth $h$, infinitely many positive parameters satisfy both that actual root word and $\nu_3(k)=h-1$.** No one parameter is required to realize different incompatible words.

The parameter valuation is exactly what the conditional all-phase depth theorem requires. Without a complete outside attachment, however, there is no supplied full reference word/vector to which that all-phase conclusion can be applied. The extension pays the finite actual root word and the parameter divisibility together; it does not supply the complete outside endpoint, the original canonical weighted heights, physical caps, global reconstructed histories or overlaps.

In particular, this finite-word/CRT result does not restore any of the full height-one carriers excluded by §15. Its substantive consequence is that arbitrary finite root-word tests and prescribed parameter divisibility alone cannot settle the missing full attachment.

## 10. Exact-assembly disposition and limitations

**ACCEPT §16 through QPIN.7 in the unchanged 64,154-byte prefix and ACCEPT the distinct extension §16.1/QPIN.8 in the full 65,909-byte main pinned in §1.** The printed mathematical statements, constants, phase indices, strict inequalities and scope limitations match the accepted arguments above. No correction is required.

The extension's noncoauthor review is legitimate despite my earlier construction of one particular finite-prefix example: I did not construct the polynomial permutation proof, the all-finite-word quantifier or its CRT conjunction. This receipt does not count as independent acceptance of my earlier example or of the inherited general affine interface.

These accepted statements retain conditional outside-history attainment and distinguish ordinary reference congruences from a common physically admitted history. They neither construct a full QUAD22 carrier nor exclude the general ordinary periodic-reference branch or the broader positive-cycle target.

This receipt covers only the exact snapshots and named scope above. A later main addition or documentary publication step does not expand the mathematical acceptance.
