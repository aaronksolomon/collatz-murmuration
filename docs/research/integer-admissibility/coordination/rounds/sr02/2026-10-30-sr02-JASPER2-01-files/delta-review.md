# Independent delta review — JASPER2/01 §4, separated block exchange

Date: **2026-10-30**, America/Los_Angeles.
Reviewer: **independent noncoauthor helper**, execution lineage `/root/independent_math_review`; no reserved SR02 researcher identity claimed.
Reviewed object: [JASPER2/01](../2026-10-30-sr02-JASPER2-01-work.md), newly appended **§4, T2**, through §4.5.
Reviewed whole-file SHA-256: **032d4eceae1119598b7ee27ec09bbff506e9f5c594242728aad3b64241167d84**.
Disposition: **ACCEPT T2 as stated. No mathematical correction required.**
Status: independent analytic and exact-text delta review of candidate work; not canonical adoption, external-novelty certification, or a formal check.

The [earlier review](independent-review.md) is preserved unchanged, SHA-256 **fe3275175c8b488895e44ecff373c848ca728df04f8f6b3ad130735889becc6a**. Its review of K1/K2/T1 is reused; this document does not rewrite that disposition.

## 1. Independence, inputs and review scope

The reviewer did not construct or coauthor T2. The assignment provided the completed proposed statement and proof for independent adversarial inspection. The exact appended text was read, its whole-file hash was obtained as a document-identification check, and every algebraic and inequality step below was checked analytically. No research code, numerical search, Lean/formal checker, installation, or external model was run. No remote file or board was changed.

The inherited mathematical inputs are the already reviewed affine concatenation law, one-block numerator injectivity/diameter, feasible count rectangle, and SRAT-R3 bound $D>2^{10446}$. For the source comparison, RWZ-R17 and its proof were directly inspected at blob `697a98dcd882bb78991d0fd5e1029f5b414854f8`. Its complementary determinant argument is an appropriate baseline. The quantitative $g^{13}$ bound is justified by the new entry's own proof, rather than by the bare conclusion of RWZ-R17 that a proper multiplier is not the identity modulo $D$.

This review concerns exactly the rooted linear factorizations $W=PAMBS$ and $W'=PBMAS$ stated in T2: two disjoint blocks are exchanged, and all surrounding and intervening symbols remain fixed. It does not certify an unstated rerooting convention, a general composition of exchanges, or a repair that changes block counts.

## 2. T2.2 — Correct separated-exchange multiplier

For equal signatures of $A,B$, expansion gives

```math
\rho(AMB)
=3^{a+v}\rho(A)+2^h3^a\rho(M)+2^{h+\ell}\rho(B),
```

and the same expression with $A,B$ exchanged. Thus the middle numerator cancels and

```math
\rho(BMA)-\rho(AMB)
=\bigl(2^{h+\ell}-3^{a+v}\bigr)
 \bigl(\rho(A)-\rho(B)\bigr).
```

The sign agrees with T2.2. The external multiplier is $2^{|P|}3^{|S|_1}$, a unit modulo $D$. Consequently the exact neutrality test uses

```math
g=\gcd(D,2^{h+\ell}-3^{a+v}),
\qquad D/g\mid\rho(A)-\rho(B).
```

The use of the unchanged one-block diameter $H(a,b)$ is valid. T1's adjacent multiplier cannot be substituted here; the draft explicitly avoids that mistake.

## 3. T2.3–T2.4 — Complementary signatures and the signed eliminant

The count pairs $(h+\ell,a+v)$ and $(h+c,a+w)$ sum to $(n,u)$ and are feasible signatures. Both are nonempty and proper because each contains one of the two nonempty exchanged blocks. For $A\ne B$, both $a,b$ are positive, so their determinants are nonzero.

Reduction of $D$ using the first determinant proves that $g$ also divides the second. Cross multiplication and cancellation of the unit factor $2^h3^a$ then give

```math
g\mid 2^\ell3^w-2^c3^v.
```

Removing the common powers of two and three produces exactly the signed integer $F$ in T2.3. Its sign conventions are correct.

The residual one count $s=u-2a$ is odd, and

```math
\delta_o=v-w=2v-s\ne0.
```

Thus unique prime factorization forbids $F=0$. This step is essential: without a nonzero eliminant, divisibility would supply no size bound. The fixed-row parity supplies the needed hypothesis without an additional restriction on $M$ or the outside context.

### Same-sign case

When $\delta_\ell,\delta_o$ have the same sign, or one is zero, $|F|$ is the absolute difference of powers of two and three with exponents at most $r$ and $s$. The terms are unequal, hence

```math
|F|<\max(2^r,3^s).
```

### Opposite-sign case

The critical bound is valid. If $\delta_\ell\delta_o<0$, then

```math
|F|=2^{|\delta_\ell|}3^{|\delta_o|}-1.
```

Let $\delta_e$ be the difference of the zero counts. Since $\delta_\ell=\delta_o+\delta_e$, opposite signs imply

```math
|\delta_e|=|\delta_\ell|+|\delta_o|.
```

Moreover, $|\delta_e|\le r-s$ and $|\delta_o|\le s$, so

```math
|\delta_\ell|+2|\delta_o|
=|\delta_e|+|\delta_o|
\le r.
```

Because $3<4$ and $|\delta_o|>0$, the product before subtracting one is strictly below $2^r$. Thus $|F|<2^r$ in this case. Together the cases prove T2.4. Empty middle or empty outside context is harmless: the argument reduces to a same-sign difference of powers. Both cannot be empty on the odd-one-count row.

## 4. T2.5 — The complementary-cut bound

For two nonempty complementary signatures, both determinant differences are nonzero. Divisibility gives the two strict maximum bounds in §4.3. Selecting the maximizing base in each leaves exactly the four cases considered.

- Two dyadic bounds give $g^2<2^n$, hence $g^{13}<2^{8n}$.
- Two ternary bounds give $g^2<3^u<2^n$, with the same consequence.
- The mixed bounds $g<2^j$, $g<3^{u-t}$ give

```math
g^{13}<2^{8j}3^{5(u-t)}
\le2^{8(j+u-t)}\le2^{8n},
```

using $3^5<2^8$ and $u-t\le n-j$. The reversed mixed choice uses $t\le j$ and gives the identical conclusion.

All required feasibility inequalities follow from the actual count decomposition; neither signature is an independently chosen incompatible marginal. The proof also covers a zero odd count on one complementary signature in its general formulation, because the weak middle inequality allows exponent zero. In the T2 application each signature in fact has at least $a\ge1$ ones.

The strict inequality $g^{13}<2^{8n}$ is therefore established. No prime factorization, gcd census, or logarithmic numerical approximation is needed.

## 5. The two count regimes and the determinant comparison

If $a\le1290$, then

```math
H(a,b)<2^{1929}3^{1290}<2^{3993}.
```

The combined exponent arithmetic is exact:

```math
8(10456)+13(3993)=135557
<135564=13(10428).
```

Hence $(gH)^{13}<2^{13(10428)}$, which proves $gH<2^{10428}$.

For $a\ge1291$, T2.4 and the one-block diameter give the two products in §4.4. Their exponents satisfy

```math
10456-\frac25a-b
\le\frac{49698}{5}<9940,
```

and

```math
b+\frac85(6597-a)
\le\frac{52093}{5}<10419.
```

Both are strictly below $10428$. The cases $a=0$ or $b=0$ have only one word of the given signature and cannot occur under $A\ne B$.

The unchanged licensed bound $D>2^{10446}$ is stronger than the resulting $gH<2^{10428}$. Therefore the nonzero integer difference $\rho(A)-\rho(B)$ has magnitude below $D/g$ and cannot be divisible by it. This proves T2.1 for every feasible placement and signature in the stated factorization.

## 6. Extension, provenance and limits

T2 is a real extension of T1's quantified move class. For nonempty $M$, the multiplier contains the middle counts. T1's bound on the adjacent block gcd does not control it. Nor can T1 be iterated to obtain T2, because nonzero changes in successive phases may cancel. T2 supplies the additional signed elimination and complementary-cut estimates needed to cover the separated exchange directly.

The exact conclusions remain properly limited:

- A single unequal equal-count exchange cannot preserve the full numerator phase on this row.
- In particular, the two exchanged words cannot both have numerator divisible by $D$.
- A nonzero phase might nevertheless be changed into zero by such an exchange; the target-labeled equation remains necessary.
- Two or more exchanges, other replacement classes, and unrestricted redesign are not excluded.
- The argument imposes no native-integer, first-hit, canonical-root, height, or seam requirement. It supplies no target-covering physical rejection or full-row exclusion.

The draft states these limits accurately. External novelty and canonical promotion remain unassessed. The next question concerning cancellation of multiple exchanges is properly identified as a new discriminator rather than an established consequence.

## Final verdict

**ACCEPT the exact SHA-256-pinned §4 T2.** The algebra, cross-sign residual bound, nonvanishing argument, complementary-signature hypotheses, quantitative cut bound, both exponent regimes, and scope all pass independent review. There is no required mathematical correction. The earlier K1/K2/T1 review remains unchanged; later composition results require separate delta review.
