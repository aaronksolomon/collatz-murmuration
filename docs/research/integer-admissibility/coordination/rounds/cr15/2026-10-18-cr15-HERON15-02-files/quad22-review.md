# Independent bounded review of QUAD22 and its carrier restrictions

Reviewer: internal HERON15 contributor h15r2_continuation. Date: 2026-10-19. This is a local, nonpublishing review; it claims no new CR identity.

## 1. Exact objects, independence and disposition

The main reviewed object is [polynomial-support.md](polynomial-support.md), exactly **32,803 bytes**, SHA256 **572b6691d727aa70fbd6e83c1c27ffc0d364196fb00a86f2fa3876a440ba3233**, Git blob **f2a76b3f3b8239c23bd56880db65fc766657afce**. I reviewed **§9 QUAD22**, with its explicit inputs from §§3.4 and 4. This receipt does not independently accept the earlier polynomial classification in §§2–8.

The parent separately requested review of additions not present in those bytes:

- the expanded root and the actual return $r-378k$;
- the even/odd parameter split at the fixed canonical root $r$, and next-turn first-exponent loss;
- the necessary ordinary positive-height support bound $\sigma>1134k$;
- exclusion of mechanical and appropriately qualified sublinear-support carriers.

Those additions are frozen mathematically in §§3–5 below. Acceptance of them does not automatically extend to an assembled manuscript with changed hypotheses.

I also reviewed [quad22-initial-run.md](quad22-initial-run.md), exactly **4,187 bytes**, SHA256 **aa5b5eca239194891a071a47cf55f9c73386882342090278838499dff61ddf7d**, by h15r2_prior. Its rejection of the particular clumped word is accepted in §6.

I did not coauthor QUAD22, its polynomial route, the parent's new polynomial application of the return/cap interface, or the prior contributor's clumped-word obstruction. I **did** coauthor earlier general return and cap arguments. Accordingly this receipt independently checks the new polynomial arithmetic and applications, while treating the general affine-return/cap interface as inherited input. It is not an independent review of that inherited proof.

The bounded syntax/finite-prefix observation in §7 is my constructive contribution during this review. It is excluded from my independent acceptance and requires another noncoauthor's review if promoted.

All mathematical checks here were analytic and by hand. Tool execution was limited to source/document reads, byte counts, hashes and writing this note. There was no numerical research execution, finite search, symbolic algebra execution, Lean/Lake check or formal verification.

### Verdict

| Claim | Disposition |
|---|---|
| QUAD22 identities, ordinary native progression and attained two-step continuation at $z$ | **ACCEPT** |
| Parent's expanded root, return and canonical-root parity split | **ACCEPT**, for the stated root and $u<n<2u$ |
| $\sigma>1134k$ from an actual outside history and the same licensed root cap | **ACCEPT**, with ordinary heights |
| Mechanical full carrier excluded | **ACCEPT** under those hypotheses |
| $\sigma=o(u)$ excluded by the support bound alone | **RESTRICT**: retain the same full exact-product assignment and ultra-close condition, which give $u<6048k+3$ |
| Particular clumped syntax cannot be an actual capped ultra-close carrier | **ACCEPT**, for every $k\ge1$ |
| Abstract canonical suffix syntax is nonempty | **ACCEPT** as word syntax; it supplies no QUAD22 outside history |
| QUAD22 supplies a complete surviving hard-domain carrier | **NOT ESTABLISHED** |

There is no algebraic flaw in the reviewed QUAD22 formulas. An unconditional exclusion of support sublinear in $u$, or an assertion that a complete outside history has been supplied, would exceed the proved scope.

## 2. Scalar arithmetic and ordinary local attainment

Let $F(x)=(3x+1)/4$ and

$$
t=\frac{(3s+1)(7s-4)}{12},\qquad
z=\frac{(7s-4)(3s+4)}{21},\qquad
r=\frac{(21s-5)(3s+4)}{112}.
$$

The claimed formula $F(t)=s(21s-5)/16$ follows from
$(3s+1)(7s-4)+4=s(21s-5)$.

Both sides of $zF(s)F(t)=rst$ equal

$$
\frac{s(21s-5)(3s+4)(3s+1)(7s-4)}{1344}.
$$

For the moment identity, putting both sums over denominator $336$ gives the same numerator $777s^2+403s-172$. The printed pairwise differences are correct. At $s\ge3$, all five are positive, including the factor $105s-256$. Hence

$$
t>F(t)>z>r>s>F(s)>0.
$$

In particular, all six displayed boundary values are distinct and all three assigned boundary joins are false.

For $s=2016k+1$, $k\ge1$, the exact expansions are:

| Value | Polynomial |
|---|---|
| $s$ | $1+2016k$ |
| $F(s)$ | $1+1512k$ |
| $t$ | $1+6216k+7112448k^2$ |
| $F(t)$ | $1+4662k+5334336k^2$ |
| $z$ | $1+5568k+4064256k^2$ |
| $r$ | $1+3510k+2286144k^2$ |

These verify integrality, oddness and the common residue $1\bmod3$. The sources $s,t$ are $1\bmod8$, so their two independently assigned singleton words have exact exponent two. The stated denominator-step argument is valid as well.

The displayed terminal $z$ is $1\bmod32$ (in fact $1\bmod64$), so $F(z)$ is $1\bmod8$. Thus the two actual exponents starting at $z$ are both exactly two. This is an attained local fact about the ordinary integers in the progression. It does not depend on an outside history.

The actual two-step endpoint is

$$
F(F(z))=\frac{9z+7}{16}=r-\frac{3(s-1)}{16}=r-378k.
$$

If an actual outside path from the same $r$ to the same $z$ is supplied, its concatenation with these two steps realizes the entire word for one turn. Its last two actual sources are $z,F(z)$, while the independently assigned last two sources are $s,t$. False assigned joins therefore do not themselves identify a wrong actual exponent in this suffix.

Once the same outside history exists, forming the assigned full source vector from its actual internal sources followed by $s,t$ makes product and moment telescope to the two verified boundary identities. Before that history exists, the displayed boundaries are not a full source vector. The incoming PIN1 discussion in §9.2 is correct conditionally: the last outside exponent is even because its actual terminal is $1\bmod3$, and the three assigned incoming sources have the required residues. It supplies no higher PIN or overlap.

## 3. Parent's fixed-root parity and first loss on repetition

For a canonical positive-exponent word of length $u$ with $u<n<2u$, write

$$
E_j=\sum_{i<j}e_i,\qquad m_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad L_j=m_j-E_j\ge0.
$$

At phase zero, $1\le e_0=E_1\le m_1=1$, hence $e_0=1$.

The root polynomial gives

$$
r\equiv1+2k\pmod4,\qquad r-378k\equiv1\pmod4.
$$

Consequently:

- For even $k$, the actual first exponent at $r$ is at least two. This root cannot realize a canonically placed word with $e_0=1$.
- For odd $k$, the actual first exponent at $r$ is exactly one. This pays the first exponent only; it supplies no rest of the outside word.
- If an actual outside path and the two actual final exponents are supplied, the resulting endpoint $r-378k$ is $1\bmod4$. Its actual next exponent is at least two, so the very first exponent on repetition disagrees with the word's $e_0=1$.

This concerns the specified numerical root and canonical placement. It does not reject every rotation or alternative placement of the polynomial boundary data. For odd $k$, $\nu_2(-378k)=1$, consistent with the inherited exact first-loss comparison; no different valuation mechanism is being claimed.

## 4. Negative return forces ordinary positive-height support

Assume there is an actual outside history $r\to z$, that its concatenation with the final exponents $(2,2)$ is the same canonical full word, and that its original numerical root satisfies $r\le M$. Set

$$
D=2^n-3^u>0,\qquad
\rho=\sum_{j<u}3^{u-1-j}2^{E_j},\qquad
\rho_m=\sum_{j<u}3^{u-1-j}2^{m_j},\qquad M=\rho_m/D.
$$

The inherited affine-return identity, applied to this attained one-turn trajectory, gives

$$
\Delta=\frac{\rho-Dr}{2^n}=-378k.
$$

Since $Dr\le\rho_m$,

$$
378k=|\Delta|
\le\frac{\rho_m-\rho}{2^n}
=\sum_{j<u}w_j(1-2^{-L_j}),\qquad
w_j=\frac{3^{u-1-j}2^{m_j}}{2^n}.
$$

The sign and weak inequality here are correct, including the endpoint case $r=M$. Every weight obeys

$$
0<w_j\le\frac13
\left(\frac{3}{2^{n/u}}\right)^{u-j}<\frac13,
$$

because $D>0$ and $j<u$. Define

$$
\sigma=\#\{0\le j<u:L_j>0\}.
$$

The positive return magnitude forces $\sigma>0$. Terms with $L_j=0$ vanish, and each remaining term is strictly less than $1/3$. Hence

$$
\boxed{\sigma>1134k.}
$$

The strict bound does not assert $0<0$ in an empty-support case: that case has already been contradicted by $378k>0$. Mechanical words are therefore excluded outright under these hypotheses.

The final $(2,2)$ suffix and $D>0$ imply $n/u>\log_2 3>3/2$. Since also $n/u<2$, its source heights satisfy

$$
L_{u-2}=4-\lceil2n/u\rceil=0,\qquad
L_{u-1}=2-\lceil n/u\rceil=0.
$$

Together with $L_0=0$, this gives $\sigma\le u-3$. If desired, the integer form is $u\ge1134k+4$; the weaker $u>1134k$ suffices for the applications below.

This is a necessary geometric condition on an actual carrier. It is not an existence theorem and is not a new independent conserved resource. It applies the inherited affine return and original root cap to the polynomial defect.

### Ordinary height versus other coordinates

The count is specifically of the original ordinary heights $L_j=m_j-E_j$. One cannot rename a sparse perturbation in another height coordinate as sparse ordinary support. In particular, a quotient-mechanical baseline may itself have many positive ordinary heights. For a literal QUAD22 full word, the exponent-two suffix also forces the gap gcd to be one; an unchanged gap-three word such as a $\{1,4\}$ word is not this same full carrier.

## 5. The required qualification for sublinear-support exclusion

The inequality $\sigma>1134k$ alone excludes $\sigma=o(k)$ along an unbounded parameter family. It does **not** by itself exclude $\sigma=o(u)$: that inference also requires an upper bound on $u/k$.

For the same full assigned positive vector, exact product gives

$$
2^\eta=\prod_{j<u}\left(1+\frac1{3x_j}\right)
>1+\frac1{3s}.
$$

If the same row is ultra-close, $0<\eta<1/u$, then

$$
2^\eta<2^{1/u}\le1+\frac1u,
$$

and therefore $u<3s=6048k+3$. Combining this with the support bound gives

$$
\boxed{\frac{\sigma}{u}>
\frac{1134k}{6048k+3}
=\frac3{16}\left(1-\frac1s\right).}
$$

Thus on any unbounded QUAD22 family satisfying those simultaneous hypotheses,
$\liminf\sigma/u\ge3/16$. This is the licensed exclusion of support sublinear in $u$.

If an actual outside history already exists, QUAD22's two boundary identities automatically furnish the requisite full assigned product by telescoping. Still, the derivation must retain that same-vector premise and the ultra-close row condition rather than presenting density as a consequence of the return bound alone.

The mechanical-cap bound in §9.5 also checks. On the same exact-product vector,
$M<u(s+1/3)$. Root placement gives $u>r/(s+1/3)$ even if the licensed root uses the weak cap $r\le M$, because the bound on $M$ is strict. The height-zero assigned source $t$ gives

$$
u>\frac{t}{2(s+1/3)}
=\frac{7s-4}{8}
=1764k+\frac38.
$$

This lower bound and $u<6048k+3$ are compatible. Compatibility of these scalar inequalities does not show that an actual outside history or all of its target gates can be attained.

## 6. Independent acceptance of the clumped-word obstruction

The prior contributor's 4,187-byte note is correct as stated. Here is a short hand comparison making the all-parameter contradiction explicit.

Assume the word is the particular syntax witness

$$
e=1^a2^{n-u},\qquad a=2u-n,
$$

with at least two final twos, and assume all the actual outside, original root-cap and ultra-close hypotheses of that note. The one-turn return gives $u>1134k$.

An actual initial run of $a$ exponent-one steps satisfies

$$
x_a+1=\frac{3^a(r+1)}{2^a}.
$$

Since $x_a$ is odd, $2^{a+1}\mid r+1$, so $2^{a+1}\le r+1$.

But $\log_2 3<8/5$, since $3^5<2^8$, and $\eta<1/u<1$. Thus

$$
a+1=(2-\log_2 3)u+1-\eta
>\frac25u>\frac{2268}{5}k>450k.
$$

For every $k\ge1$,

$$
0<r+1=2+3510k+2286144k^2
\le2289656k^2
<2^{22}k^2
\le2^{22+2k}
\le2^{24k}
<2^{450k}
<2^{a+1},
$$

using the elementary inequality $k\le2^k$. This contradicts the necessary divisibility.

The contradiction holds for every $k\ge1$ under the stated simultaneous conditions. It does not contradict the abstract canonical legality of the clumped word, including its availability on upper-convergent rows. That syntax is already inherited from ORCA15/02 §2.5, blob 851bcb2023128eed9896c7ede5bde81fd57f2e26 at source cutoff 9902124b3256da40584409eea3dd0af7bcdb9174. It also does not exclude arbitrary canonical words ending in $(2,2)$.

The source's bounded-outside-length argument separately checks: $z/r\le4^\ell/2^N$ bounds $N$ if $\ell$ is uniformly bounded, because $r/z\to9/16$. A fixed word recurring infinitely often would give a polynomial affine endpoint identity whose leading coefficients force $2^{N+4}=3^{\ell+2}$, impossible. This is only a necessary unbounded-length condition.

## 7. Constructive bounded residual: syntax and a finite native prefix only

This section is a new contribution, not my independent acceptance. It identifies exactly what the clumped-word obstruction leaves open at the level of syntax and a finite initial cylinder.

For $u\ge8$ and $3/2<n/u<5/3$, define ordinary heights

$$
L_j=
\begin{cases}
1,&2\le j\le u-3,\\
0,&\text{otherwise},
\end{cases}
\qquad
e_j=(m_{j+1}-m_j)+L_j-L_{j+1}.
$$

All mechanical differences are one or two. Relative to that mechanical word, only the step at $j=1$ changes from two to one and the step at $j=u-3$ changes from one to two. The complete word therefore still uses only exponents one and two, is canonically legal by construction, begins with $(1,1,1,2)$ and ends with $(2,2)$. Its maximum ordinary height is one, and its positive-height support is $\sigma=u-4$.

For QUAD22 parameters $k\equiv21\bmod32$,

$$
r\equiv1+54k\equiv47\pmod{64}.
$$

This is exactly the native cylinder of the four-letter prefix $(1,1,1,2)$. In particular, after the first three exponent-one steps,

$$
x_3+1=\frac{27(r+1)}8\equiv2\pmod8,
$$

so $x_3\equiv1\bmod8$ and the fourth exponent is exactly two. Thus this bounded-height syntax has a nonempty ordinary parameter progression paying the specified finite prefix. Whenever $u-4>1134k$, it also passes the necessary support-count inequality.

No actual path from $r$ to $z$ is supplied by this construction. Neither the exact full affine endpoint condition, the weighted deficit inequality at the displayed numerical root, the full assigned cap conditions, the full scalar source vector, nor all basin and target gates have been established for it. In particular, the support-count bound is only necessary; passing it does not verify its stronger weighted precursor.

The observation blocks an inference from the clumped-word obstruction to rejection of all bounded-height or all short-initial-run syntax. It is not an attained hard-domain carrier. Finding such a carrier would require the missing outside history and every same-word, same-vector condition.

## 8. Final scope and source comparison

The accepted new polynomial conclusions are: the explicit defect $-378k$; the fixed-canonical-root parameter split and immediate next-turn first loss; the conditional ordinary support requirement; its positive-density consequence with the same ultra-close exact-product vector; and rejection of the particular clumped carrier for every parameter.

The general small-carry mechanism is already represented in RT-R14, blob 3098f1581e523c0c783ac5eac01143a629dcfd70 at cutoff 9902124b3256da40584409eea3dd0af7bcdb9174. The exact rational first-loss mechanism is already represented in TRA-S113, blob 918fb722c083ff3e4a97d4611a336587408fc020. This review credits the new application and its quantitative polynomial restrictions, not those inherited mechanisms as new independent resources.

The task remains a conditional carrier problem over arbitrary legal canonical outside words and their original numerical root. No complete QUAD22 outside carrier was found or claimed in this bounded review. The closing ordinary periodic branch of the general interface is unaffected; this particular polynomial family has a strictly negative return whenever its missing outside history is supplied.
