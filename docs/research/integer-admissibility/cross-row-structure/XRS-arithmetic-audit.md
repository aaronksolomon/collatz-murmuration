# XRS Cross-Row Arithmetic Audit

Date: 2026-08-16

Status: Group B verification complete; `FS-1`--`FS-3`, `FS-12`, and
`FR-2`--`FR-4` proved after scope and symbol reconciliation; promoted as
`XRS-R1`--`XRS-R5`, with `FR-2` retained as corollary `XRS-R1a`

## Sources And Boundary

The audited byte-exact sources are:

- [cross-row-factor-return-20260815.txt](./snapshots/cross-row-factor-return-20260815.txt),
  SHA-256
  `bfb33a3cf0bd41a577d045f8ba128ac6ef75ae39f9b3760eb6c69167f98ccc29`;
- [cross-row-farey-return-20260815.txt](./snapshots/cross-row-farey-return-20260815.txt),
  SHA-256
  `86971dbed257473f755fd3d5139b3b9744a9370bb34edb8d6884e98a66065e99`.

Temporary claim keys and routing come from the
[2026-08-15 intake map](../theory-return-intake-2026-08-15.md). This audit
addresses only Group B. It does not verify legal-core transport, coupled
Farey defects, proposed computations, or strategy.

## Claim Disposition

| Claim | Disposition | Promotion |
|---|---|---|
| `FS-1` | Proved for a primitive base row, every divisor $M>1$ of its determinant, and an arbitrary second positive row. The order criterion is exact for composite $M$ as well as primes. | `XRS-R1.1`--`XRS-R1.2` |
| `FS-2` | Proved. The valuation formula must include zero in the maximum when no positive depth survives. | `XRS-R1.3`--`XRS-R1.5` |
| `FS-3` | Proved for two primitive rows sharing $M$. The transport exponent is a unit modulo the Knight-unit order. Congruent row coordinates give the identical local unit by uniqueness. | `XRS-R2` |
| `FS-12` | Proved and sharpened. Under the received $n_2>1$ hypothesis, the binary and ternary valuations are exact, not merely divisibilities; necessarily $n_2\ge3$. | `XRS-R5` |
| `FR-2` | Proved. In the primitive domain it follows from `XRS-R1`; the direct elimination proof extends it to nonprimitive rows. It is recorded as corollary `XRS-R1a`, not an independent architecture. | `XRS-R1a` |
| `FR-3` | Proved with the received first-$U$-then-$V$ concatenation convention. Generator values determine the cocycle uniquely. | `XRS-R3` |
| `FR-4` | Proved after narrowing its wording. Semimodule rigidity concerns additive ambient monoid maps intertwining the named translations. Weight rigidity requires an affinely spanning cell domain; no claim is made for a degenerate one-dimensional or tiny domain. | `XRS-R4` |

## Symbol And Type Reconciliation

| Received notation | Canonical disposition |
|---|---|
| Rows $R=(n,u)$ and $S=(m,v)$ | Indexed rows $(n_i,u_i)$; bare $R$ remains reserved for the parity-cylinder residue profile. |
| $D_R,D_S$ | Theorem-local indexed determinants $D_i:=2^{n_i}-3^{u_i}$. |
| $\Delta(R,S)=nv-mu$ | Family-local descriptive $\operatorname{rdet}_{12}:=n_1u_2-n_2u_1$; this avoids the several canonical $\Delta$ families and is distinct from the fixed-point cross determinant $\Omega(U,V)$. |
| $\gamma_R$ modulo an arbitrary divisor $M$ | $\gamma_{i,M}$, explicitly the reduction of the canonical Knight unit of row $i$. |
| $h_M$ and $h_{p^j}$ | Write $\operatorname{ord}_M(\gamma_{i,M})$ and $\operatorname{ord}_{p^j}(\gamma_{i,p^j})$ directly, as required by the glossary's no-independent-order-glyph rule. |
| $\mathscr O(D_R)$ | No persistent symbol; use “prime-power Knight-order data” descriptively. |
| Unit-transport exponent $c$ | Family-local descriptive $\operatorname{pow}_{12}$; bare $c$ remains available for established sheet/source roles. |
| Scalar cocycle $c(w)$ | Descriptive theorem-local $\operatorname{coc}(w)$ with letter values $c_0,c_1$; this avoids collision with established source vectors and sheet coefficients. |
| Cell coordinates $(p,q)$ | Canonical Frobenius cell coordinates $(a,b)$; $p$ remains the rational-prime type. |
| LTE differences $\ell,k$ | Retained as theorem-local positive integers, within the glossary's local-integer convention. |

No new global persistent symbol is required, so the canonical glossary is
unchanged.

## Verification Of `FS-1`, `FS-2`, And `FR-2`

Let $(n_1,u_1)$ be primitive, let $M>1$ divide $|D_1|$, and reduce its
canonical Knight unit modulo $M$. If $a u_1+b n_1=1$, then

```math
\gamma_{1,M}=2^a3^b,
\qquad
\gamma_{1,M}^{u_1}=2,
\qquad
\gamma_{1,M}^{n_1}=3.
```

Thus $\langle\gamma_{1,M}\rangle=\langle2,3\rangle$. For a second row,

```math
2^{n_2}3^{-u_2}
=\gamma_{1,M}^{u_1n_2-n_1u_2}
=\gamma_{1,M}^{-\operatorname{rdet}_{12}}.
```

This is one modulo $M$ exactly when
$\operatorname{ord}_M(\gamma_{1,M})$ divides
$\operatorname{rdet}_{12}$, proving `FS-1`.

Apply this criterion to $p^{e'}$ for every
$1\le e'\le v_p(D_1)$. The largest surviving depth, with zero adjoined for
the empty case, is exactly
$v_p(\gcd(|D_1|,|D_2|))$. This proves `FS-2`, including repeated prime
powers.

For `FR-2`, let $g=\gcd(|D_1|,|D_2|)$ and assume
$\operatorname{rdet}_{12}\ne0$. Direct elimination modulo $g$ gives

```math
2^{\operatorname{rdet}_{12}}\equiv1\pmod g,
\qquad
3^{\operatorname{rdet}_{12}}\equiv1\pmod g,
```

with negative exponents harmless because $\gcd(g,6)=1$. Hence $g$ divides
both positive-power expressions at absolute exponent. This proof needs no
primitivity. At absolute row determinant $1$, $2$, or $3$, the two powers
have gcd one. The mediant of a determinant-one pair has determinant one with
each parent, giving pairwise coprime row determinants.

## Verification Of `FS-3`

Assume both rows are primitive and share $M$. Choose $A,B\in\mathbb Z$ with

```math
A u_2+B n_2=1,
\qquad
\operatorname{pow}_{12}:=A u_1+B n_1.
```

Then

```math
\gamma_{2,M}
=2^A3^B
=\gamma_{1,M}^{\operatorname{pow}_{12}}.
```

Since $\operatorname{ord}_M(\gamma_{1,M})$ divides
$\operatorname{rdet}_{12}$,

```math
\operatorname{pow}_{12}u_2\equiv u_1,
\qquad
\operatorname{pow}_{12}n_2\equiv n_1
\pmod{\operatorname{ord}_M(\gamma_{1,M})}.
```

Any common divisor of $\operatorname{pow}_{12}$ and the order therefore
divides both $u_1$ and $n_1$, so it is one. Thus exponentiation by
$\operatorname{pow}_{12}$ is an automorphism
of the cyclic Knight subgroup. If the two row coordinates are congruent
modulo that order, $\gamma_{1,M}$ itself satisfies the two defining equations
for row two; uniqueness gives $\gamma_{2,M}=\gamma_{1,M}$.

## Verification Of `FR-3` And `FR-4`

Both $D_w$ and $\rho(w)$ satisfy the established affine concatenation law.
The combination

```math
c_0D_w+(c_0+c_1)\rho(w)
```

takes the values $c_0,c_1$ on the generating letters $0,1$. Any scalar
cocycle with the same law and generator values is therefore equal to this
combination by induction on word length. This proves `FR-3`; it does not
classify nonlinear, multiword, state-dependent, or order-selecting objects.

For the first part of `FR-4`, additivity on $\mathbb Z_{\ge0}$ forces
$\phi(x)=x\phi(1)$. Translation intertwining consequently gives

```math
u'=\phi(1)u,
\qquad
z'=\phi(1)z.
```

Primitivity of both generator pairs forces $\phi(1)=1$. This excludes only
literal additive ambient transport, not arbitrary maps between finite gap
sets.

For the weight part, suppose an affine lattice map sends $(a,b)$ to
$(a',b')$ and, on three noncollinear cells, satisfies

```math
2^{u'+a'-b'}3^{b'}
=2^{A}3^{B}2^{u+a-b}3^b.
```

Unique factorization gives $b'=b+B$ and
$a'=a+A+B+u-u'$ at every tested cell. Three noncollinear points determine
the affine map, so its linear part is the identity. This proves the claimed
Farey-shear exclusion on every affinely spanning cell domain and exposes the
missing hypothesis in the received blanket wording.

## Verification Of `FS-12`

Suppose distinct rows have the same determinant with
$n_1>n_2>1$. Then $u_1>u_2$; put
$\ell=n_1-n_2$ and $k=u_1-u_2$. Equality rearranges to

```math
2^{n_2}(2^\ell-1)=3^{u_2}(3^k-1).
```

Taking binary valuations gives
$n_2=\nu_2(3^k-1)$. Since $n_2>1$, $k$ is even, and the binary LTE identity
gives

```math
n_2=2+\nu_2(k).
```

Thus $n_2\ge3$ and $2^{n_2-2}\parallel k$. Taking ternary valuations gives
$u_2=\nu_3(2^\ell-1)$. Positivity of $u_2$ forces $\ell$ even, and ternary
LTE gives

```math
u_2=1+\nu_3(\ell).
```

Hence $3^{u_2-1}\parallel\ell$, with the independent parity condition
$2\mid\ell$. The received divisibilities follow, and the exceptional
$n_2=1$ branch is deliberately outside the promoted statement.

## Promotion Boundary

- `XRS-R1`--`XRS-R2` classify shared determinant factors and their Knight
  evaluation points; they do not transport a legal core or a zero.
- `XRS-R1a` eliminates common additive torsion at small row determinant; it
  does not exclude nonlinear cross-row relations.
- `XRS-R3`--`XRS-R4` close only their explicitly stated linear or additive
  classes.
- `XRS-R5` is a conditional separation theorem for identical determinants;
  it neither proves nor assumes that a distinct equal-determinant pair
  exists.
- Group C and Group D claims remain unpromoted.
