# Cross-Row Structure Results

Date: 2026-08-26

Status: active standalone arithmetic, legal-core transport, coupled Farey
defect, target-cut, and target-phase results layer; no positive-cycle
exclusion claimed

This file follows the
[`Research Results File Standard`](../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. It records the verified arithmetic skeleton extracted from the
cross-row theory returns and the fixed-ray refinement from the Direction 11
return. Chronology and proposals remain in the
[`work ledger`](./cross-row-structure-work.md); claim-level verification and
notation repairs are in the
[`Group B arithmetic audit`](./XRS-arithmetic-audit.md) and
[`Group C legal-core audit`](./XRS-core-transport-audit.md), and
[`Group D Farey-defect audit`](./XRS-farey-defect-audit.md). The fixed-ray
claim and notation audit is
[`IA11-return-audit.md`](../endpoint-image-tractability/IA11-return-audit.md),
and the one-seam trace audit is
[`IA-post-returns-theory-audit.md`](../IA-post-returns-theory-audit.md).

## Common Result Context

Rows have positive integer coordinates $(n_i,u_i)$ and indexed determinants

```math
D_i:=2^{n_i}-3^{u_i}\ne0.
```

For two displayed rows define the family-local row determinant

```math
\operatorname{rdet}_{12}
:=n_1u_2-n_2u_1.
```

This is not the full row determinant $D_i$, a canonical $\Delta$-family
object, or the ordered fixed-point cross determinant $\Omega(U,V)$.

When $\gcd(n_i,u_i)=1$ and $M>1$ divides $|D_i|$, let
$\gamma_{i,M}\in(\mathbb Z/M\mathbb Z)^\times$ be the reduction modulo $M$
of the canonical Knight unit of row $i$. Equivalently, it is the unique unit
satisfying

```math
\gamma_{i,M}^{u_i}=2,
\qquad
\gamma_{i,M}^{n_i}=3.
```

All divisibility statements use positive moduli and
$\gcd(a,b):=\gcd(|a|,|b|)$.

When a result invokes a legal core, it additionally uses a positive coprime
row

```math
n=u+z,qquad 0<z<u,qquad \gcd(u,z)=1,qquad D=2^n-3^u>1.
```

A fixed normalized $\Gamma_{u,z}=\langle u,z\rangle$-semimodule
$\Delta\subseteq\mathbb Z_{\ge0}$ is cofinite, contains zero, and is stable
under addition by $u$ and $z$. Put

```math
I_\Delta:=\mathbb Z_{\ge0}\setminus\Delta,
\qquad
C_\Delta(Y)
:=(1-Y)\sum_{m\in\Delta}Y^m
=1+(Y-1)\sum_{g\in I_\Delta}Y^g.
```

On every positive coprime row for which $\Delta$ is normalized and stable
under the two row generators, the established semimodule bijection gives a
legal profile with this same flat core.

When a result invokes the determinant-one Farey split, assume positive parent
coordinates satisfying

```math
(n,u)
=(n_{\mathrm{up}}+n_{\mathrm{low}},
u_{\mathrm{up}}+u_{\mathrm{low}}),
\qquad
n_{\mathrm{up}}u_{\mathrm{low}}
-n_{\mathrm{low}}u_{\mathrm{up}}=1,
\tag{XRS-C.1}
```

```math
\varepsilon_{\mathrm{up}}
:=n_{\mathrm{up}}-u_{\mathrm{up}}\lambda_3>0,
\qquad
\varepsilon_{\mathrm{low}}
:=n_{\mathrm{low}}-u_{\mathrm{low}}\lambda_3<0,
\qquad
\lambda_3:=\log_2 3,
\tag{XRS-C.2}
```

and let the child be in the positive coprime legal-row context. Define

```math
D_{\mathrm{up}}
:=2^{n_{\mathrm{up}}}-3^{u_{\mathrm{up}}}>0,
\qquad
D_{\mathrm{low}}
:=2^{n_{\mathrm{low}}}-3^{u_{\mathrm{low}}}<0.
\tag{XRS-C.3}
```

Then

```math
D
=3^{u_{\mathrm{low}}}D_{\mathrm{up}}
+2^{n_{\mathrm{up}}}D_{\mathrm{low}}>1.
\tag{XRS-C.4}
```

By XRS-R1a, $D_{\mathrm{up}}$, $|D_{\mathrm{low}}|$, and $D$ are
pairwise coprime.

## Imported Foundations And Overlap Boundary

1. `SDP-R3.1` supplies the canonical Knight unit and its two defining power
   equations on a primitive row. The reduction to arbitrary determinant
   divisors below is elementary.
2. The affine word convention and
   $\rho(UV)=3^{u(V)}\rho(U)+2^{n(U)}\rho(V)$ are established in the
   canonical word/$\rho$ stack and used explicitly by `CRF-R28`.
3. `SDP-R18f` supplies the positive Frobenius cell weight
   $\operatorname{wt}_{+}^{u,z}(a,b)=2^{u+a-b}3^b$.
4. `SDP-R18.5`--`SDP-R18.9` supply the legal-profile/semimodule bijection,
   Apéry representatives, and flat-core criterion.
5. `AOP-R7.2` makes every weight-$u$ word primitive on a coprime row.
6. `IA-R8.0` supplies the unit-free height-one plateau lower bound for
   least-period integer-admissible nonzero legal bridges.
7. `IA-R3.35` identifies the dense boundary repayment with differences of
   scaled odd-orbit coordinates under integer admissibility.
8. `CCA-R9` identifies the canonical strict-record root with $x_{\min}$, and
   `CCA-R11` supplies the first-surviving row and its conditional state
   envelope $2^{71}\le x_{\min}<2^{75}$.

No new external theorem is imported. The cross-row arithmetic, primitive
transport family, fixed-core finiteness, and recurrence derivations are given
below from these repository foundations.

## XRS-R1. Shared-Factor Order Foliation And Prime-Power Spectrum

**Status: Proved when the first row is primitive, $M>1$ divides $|D_1|$,
and the second row is arbitrary.**

The local Knight subgroup and its order satisfy

```math
\boxed{
\langle\gamma_{1,M}\rangle
=\langle2,3\rangle,
\qquad
\operatorname{ord}_M(\gamma_{1,M})
=\operatorname{lcm}
\bigl(\operatorname{ord}_M(2),\operatorname{ord}_M(3)\bigr).}
\tag{XRS-R1.1}
```

**Bound Result.** The exact shared-factor criterion is

```math
\boxed{
M\mid D_2
\iff
\operatorname{ord}_M(\gamma_{1,M})
\mid\operatorname{rdet}_{12}.}
\tag{XRS-R1.2}
```

If $p^e\parallel D_1$, then for every $1\le e'\le e$,

```math
\boxed{
p^{e'}\mid D_2
\iff
\operatorname{ord}_{p^{e'}}(\gamma_{1,p^{e'}})
\mid\operatorname{rdet}_{12}.}
\tag{XRS-R1.3}
```

Consequently,

```math
\boxed{
\nu_p\bigl(\gcd(D_1,D_2)\bigr)
=
\max\left(
\{0\}\cup
\left\{
1\le e'\le e:
\operatorname{ord}_{p^{e'}}(\gamma_{1,p^{e'}})
\mid\operatorname{rdet}_{12}
\right\}
\right).}
\tag{XRS-R1.4}
```

In particular, if $D_1$ is squarefree,

```math
\boxed{
\gcd(D_1,D_2)
=
\prod_{\substack{p\mid D_1\\
\operatorname{ord}_p(\gamma_{1,p})
\mid\operatorname{rdet}_{12}}}p.}
\tag{XRS-R1.5}
```

**Proof.** Choose $a,b\in\mathbb Z$ with $au_1+bn_1=1$. Since $M$ is
coprime to $6$,

```math
\gamma_{1,M}=2^a3^b,
\qquad
2=\gamma_{1,M}^{u_1},
\qquad
3=\gamma_{1,M}^{n_1}.
```

This proves the subgroup equality and hence the order identity in
(XRS-R1.1). For the second row,

```math
2^{n_2}3^{-u_2}
=\gamma_{1,M}^{u_1n_2-n_1u_2}
=\gamma_{1,M}^{-\operatorname{rdet}_{12}}.
```

The left side is one modulo $M$ exactly when $M\mid D_2$, proving
(XRS-R1.2). Apply the same argument modulo $p^{e'}$ to get (XRS-R1.3). Taking
the largest surviving depth, with zero included for the empty case, proves
(XRS-R1.4); the squarefree specialization is (XRS-R1.5). $\square$

**Scope note.** This theorem transports determinant divisibility only. It
does not transport a word, legal profile, flat core, or closure zero.

## XRS-R1a. Small-Row-Determinant Torsion Firewall

**Status: Proved for arbitrary positive rows with
$\operatorname{rdet}_{12}\ne0$; primitivity is not required. In the
primitive domain this is a corollary of XRS-R1.**

**Bound Result.** Put $g:=\gcd(D_1,D_2)$. Then

```math
\boxed{
g
\mid
\gcd\left(
2^{|\operatorname{rdet}_{12}|}-1,
3^{|\operatorname{rdet}_{12}|}-1
\right).}
\tag{XRS-R1a.1}
```

Hence

```math
\boxed{
1\le|\operatorname{rdet}_{12}|\le3
\Longrightarrow
\gcd(D_1,D_2)=1.}
\tag{XRS-R1a.2}
```

If the two rows have $|\operatorname{rdet}_{12}|=1$ and their mediant row is

```math
(n_3,u_3):=(n_1+n_2,u_1+u_2),
```

then

```math
\boxed{
\gcd(D_1,D_2)
=\gcd(D_1,D_3)
=\gcd(D_2,D_3)
=1.}
\tag{XRS-R1a.3}
```

For every group homomorphism
$f:\mathbb Z/|D_1|\mathbb Z\to\mathbb Z/|D_2|\mathbb Z$,

```math
\boxed{|\operatorname{im}f|\mid\gcd(D_1,D_2).}
\tag{XRS-R1a.4}
```

Writing $r:=|\operatorname{rdet}_{12}|$, one also has

```math
\boxed{
|\operatorname{im}f|
\le\gcd(D_1,D_2)<2^r,
\qquad
\log_2|\operatorname{im}f|<r.}
\tag{XRS-R1a.5}
```

Thus a determinant-one row pair has no nonzero homomorphism between its
cyclic obstruction groups.

**Proof.** Modulo $g$,
$2^{n_1}\equiv3^{u_1}$ and $2^{n_2}\equiv3^{u_2}$. Cross-power elimination
gives

```math
2^{\operatorname{rdet}_{12}}\equiv1\pmod g,
\qquad
3^{\operatorname{rdet}_{12}}\equiv1\pmod g.
```

Because $g$ is coprime to $6$, inversion replaces a negative exponent by its
absolute value and proves (XRS-R1a.1). At exponents one, two, and three, the
two displayed powers have gcd one, proving (XRS-R1a.2). The mediant has row
determinant $\operatorname{rdet}_{12}$ with the first parent and its negative
with the second, which proves (XRS-R1a.3). The image order of a homomorphism
between finite cyclic groups divides both group orders, proving
(XRS-R1a.4). Finally, (XRS-R1a.1) makes $g$ a divisor of $2^r-1$, so
$g\le2^r-1<2^r$; combine this with (XRS-R1a.4) to prove
(XRS-R1a.5). $\square$

**Scope note.** This is an additive-torsion firewall. It does not exclude
nonlinear, state-dependent, or multirow correspondences.

## XRS-R2. Shared-Modulus Knight-Unit Transport

**Status: Proved for two primitive rows and every common divisor
$M>1$ of $D_1$ and $D_2$.**

Choose $A,B\in\mathbb Z$ with

```math
A u_2+B n_2=1
```

and put

```math
\operatorname{pow}_{12}:=A u_1+B n_1.
```

Then

```math
\boxed{
\gamma_{2,M}=\gamma_{1,M}^{\operatorname{pow}_{12}}.}
\tag{XRS-R2.1}
```

```math
\boxed{
\operatorname{pow}_{12}u_2\equiv u_1,
\qquad
\operatorname{pow}_{12}n_2\equiv n_1
\pmod{\operatorname{ord}_M(\gamma_{1,M})},
\qquad
\gcd\left(
\operatorname{pow}_{12},
\operatorname{ord}_M(\gamma_{1,M})
\right)=1.}
\tag{XRS-R2.2}
```

In particular,

```math
\boxed{
\operatorname{ord}_M(\gamma_{2,M})
=\operatorname{ord}_M(\gamma_{1,M}).}
\tag{XRS-R2.3}
```

If additionally

```math
n_2\equiv n_1,
\qquad
u_2\equiv u_1
\pmod{\operatorname{ord}_M(\gamma_{1,M})},
```

then

```math
\boxed{\gamma_{2,M}=\gamma_{1,M}.}
\tag{XRS-R2.4}
```

**Proof.** The Bézout definition of the second Knight unit and the first
unit's power equations give

```math
\gamma_{2,M}=2^A3^B
=\gamma_{1,M}^{Au_1+Bn_1}
=\gamma_{1,M}^{\operatorname{pow}_{12}},
```

proving (XRS-R2.1). Since the rows share $M$, XRS-R1.2 gives

```math
\operatorname{ord}_M(\gamma_{1,M})
\mid\operatorname{rdet}_{12}.
```

Direct expansion gives

```math
\operatorname{pow}_{12}u_2-u_1=B\operatorname{rdet}_{12},
\qquad
\operatorname{pow}_{12}n_2-n_1=-A\operatorname{rdet}_{12},
```

Changing the Bézout pair $(A,B)$ changes $\operatorname{pow}_{12}$ by an
integer multiple of $\operatorname{rdet}_{12}$, so its class modulo
$\operatorname{ord}_M(\gamma_{1,M})$ is independent of that choice.
This proves the congruences. Every common divisor of
$\operatorname{pow}_{12}$ and
$\operatorname{ord}_M(\gamma_{1,M})$ then divides both $u_1$ and $n_1$,
hence is one. This proves the automorphism and order statements. Under the
final coordinate congruences,
$\gamma_{1,M}$ satisfies the defining power equations for row two; uniqueness
proves (XRS-R2.4). $\square$

**Scope note.** The power automorphism acts only on the shared local Knight
subgroup. It does not identify full row obstruction groups when their
determinants differ.

## XRS-R3. Scalar Affine-Cocycle Rigidity

**Status: Proved for every integer-valued scalar function on finite binary
words satisfying the displayed affine concatenation law.**

For a word $w$, let $n(w)$ be its length, $u(w)$ its one-count, and

```math
D_w:=2^{n(w)}-3^{u(w)}.
```

Suppose $\operatorname{coc}(\varnothing)=0$ and

```math
\operatorname{coc}(UV)
=3^{u(V)}\operatorname{coc}(U)
+2^{n(U)}\operatorname{coc}(V).
```

Put $c_0:=\operatorname{coc}(0)$ and
$c_1:=\operatorname{coc}(1)$. Then

```math
\boxed{
\operatorname{coc}(w)
=c_0D_w+(c_0+c_1)\rho(w).}
\tag{XRS-R3.1}
```

If instead $I(UV)=I(U)+I(V)$, then

```math
\boxed{
I(w)
=\bigl(n(w)-u(w)\bigr)I(0)+u(w)I(1).}
\tag{XRS-R3.2}
```

For a closed word with $\rho(w)=D_wx$,

```math
\boxed{
\operatorname{coc}(w)
=D_w\bigl(c_0+(c_0+c_1)x\bigr).}
\tag{XRS-R3.3}
```

**Proof.** Both $D_w$ and $\rho(w)$ satisfy the displayed affine
concatenation law. Their combination in (XRS-R3.1) takes the values $c_0$
and $c_1$ on the free generators because

```math
(D_0,\rho(0))=(1,0),
\qquad
(D_1,\rho(1))=(-1,1).
```

Induction on word length proves (XRS-R3.1). An ordinary additive map from the
free binary monoid is determined by the two letter counts, proving
(XRS-R3.2). Substitution of closure proves (XRS-R3.3). $\square$

**Scope note.** The theorem does not classify nonlinear, vector-valued,
state-dependent, multiword, or order-selecting observables.

## XRS-R4. Ambient Semigroup And Cell-Weight Map Rigidity

**Status: Proved for the explicitly stated additive ambient maps and for
affine weight maps on an affinely spanning cell domain.**

Let $(u,z)$ and $(u',z')$ be positive primitive generator pairs. If an
additive map $\phi:\mathbb Z_{\ge0}\to\mathbb Z_{\ge0}$ satisfies

```math
\phi(x+u)=\phi(x)+u',
\qquad
\phi(x+z)=\phi(x)+z'
\quad(x\in\mathbb Z_{\ge0}),
```

then

```math
\boxed{
\phi(x)=x,
\qquad
(u',z')=(u,z).}
\tag{XRS-R4.1}
```

If the two translation equations are interchanged, then the only possibility
is the generator swap $(u',z')=(z,u)$.

For the weight statement, let $\mathcal A\subset\mathbb Z^2$ contain three
noncollinear points, let
$\phi_{\mathrm{wt}}:\mathbb Z^2\to\mathbb Z^2$ be affine, and write
$\phi_{\mathrm{wt}}(a,b)=(a',b')$. If fixed integers $A,B$ satisfy

```math
\operatorname{wt}_{+}^{u',z'}(a',b')
=2^A3^B\operatorname{wt}_{+}^{u,z}(a,b)
\quad((a,b)\in\mathcal A),
```

then

```math
\boxed{
\phi_{\mathrm{wt}}(a,b)
=\bigl(a+A+B+u-u',\ b+B\bigr)
\quad((a,b)\in\mathbb Z^2).}
\tag{XRS-R4.2}
```

In particular, the linear part of $\phi_{\mathrm{wt}}$ is the identity; no
nonidentity Farey shear or $\mathrm{SL}_2(\mathbb Z)$ transformation
preserves all positive cell weights up to one row-global monomial on such a
domain.

**Proof.** Additivity gives $\phi(x)=cx$ for
$c:=\phi(1)\in\mathbb Z_{\ge0}$. The translation equations give
$u'=cu$ and $z'=cz$. Since both pairs have gcd one and positive entries,
$c=1$, proving (XRS-R4.1); the swapped case is identical.

For the weight statement, unique factorization in the bases two and three
gives at each point of $\mathcal A$

```math
b'=b+B,
\qquad
u'+a'-b'=A+u+a-b.
```

Thus $a'=a+A+B+u-u'$ on $\mathcal A$. An affine map agreeing with this
translation on three noncollinear points agrees everywhere, proving
(XRS-R4.2). $\square$

**Scope note.** Equation (XRS-R4.1) concerns additive maps of the complete
ambient monoid that intertwine the named translations. It does not exclude
arbitrary maps between finite gap sets. Equation (XRS-R4.2) requires affine
span two and makes no claim for a degenerate cell domain.

## XRS-R5. Identical-Determinant LTE Separation

**Status: Proved for distinct positive-coordinate rows with the same
determinant, ordered by $n_1>n_2>1$. No primitivity or determinant-sign
hypothesis is required.**

Equality $D_1=D_2$ forces $u_1>u_2$. Put

```math
\ell:=n_1-n_2,
\qquad
k:=u_1-u_2.
```

Then

```math
\boxed{
2^{n_2}(2^\ell-1)
=3^{u_2}(3^k-1).}
\tag{XRS-R5.1}
```

**Bound Result.** The exact valuation separation is

```math
\boxed{
k\equiv0\pmod2,
\qquad
n_2=2+\nu_2(k),
\qquad
2^{n_2-2}\parallel k.}
\tag{XRS-R5.2}
```

```math
\boxed{
\ell\equiv0\pmod2,
\qquad
u_2=1+\nu_3(\ell),
\qquad
3^{u_2-1}\parallel\ell.}
\tag{XRS-R5.3}
```

In particular,

```math
\boxed{
n_2\ge3,
\qquad
2^{n_2-2}\mid(u_1-u_2),
\qquad
2\cdot3^{u_2-1}\mid(n_1-n_2).}
\tag{XRS-R5.4}
```

**Proof.** Since $n_1>n_2$ and $D_1=D_2$, necessarily $u_1>u_2$.
Rearrangement gives (XRS-R5.1). Binary valuation yields

```math
n_2=\nu_2(3^k-1).
```

Because $n_2>1$, $k$ cannot be odd. Binary LTE for even $k$ gives

```math
\nu_2(3^k-1)
=\nu_2(3-1)+\nu_2(3+1)+\nu_2(k)-1
=2+\nu_2(k),
```

which proves (XRS-R5.2). Ternary valuation yields
$u_2=\nu_3(2^\ell-1)>0$, so $\ell$ is even. Apply odd-prime LTE to
$4^{\ell/2}-1$:

```math
\nu_3(2^\ell-1)
=\nu_3(4^{\ell/2}-1)
=1+\nu_3(\ell).
```

This proves (XRS-R5.3), and (XRS-R5.4) follows. $\square$

**Scope note.** The $n_2>1$ condition is essential to the promoted binary
formula. The theorem is conditional on equal determinants and does not assert
that a distinct pair exists.

## XRS-R6. Intrinsic Stabilizer And Primitive Legal-Core Transport

**Status: Proved for every fixed normalized cofinite semimodule in the legal
positive coprime-row context.**

Define the intrinsic additive stabilizer

```math
\operatorname{Stab}(\Delta)
:=\{a\in\mathbb Z_{\ge0}:\Delta+a\subseteq\Delta\}
```

and its conductor

```math
\operatorname{cond}(\Delta)
:=\min\{c\in\mathbb Z_{\ge0}:[c,\infty)\subseteq\Delta\}.
```

**Bound Result.** The stabilizer is an additive cofinite submonoid and

```math
\boxed{
[\operatorname{cond}(\Delta),\infty)
\subseteq\operatorname{Stab}(\Delta).}
\tag{XRS-R6.1}
```

Whenever positive coprime integers $(U,Z)$ belong to
$\operatorname{Stab}(\Delta)$, the same $\Delta$ is a normalized
$\langle U,Z\rangle$-semimodule and therefore gives a legal profile with the
same gap set $I_\Delta$ and polynomial $C_\Delta$.

More explicitly, choose positive integers $A_{\mathrm{tr}},B_{\mathrm{tr}}$
such that

```math
A_{\mathrm{tr}}u-B_{\mathrm{tr}}z=1,
\qquad
\lambda_3-1<\frac{A_{\mathrm{tr}}}{B_{\mathrm{tr}}}<1,
\qquad
\lambda_3:=\log_2 3.
\tag{XRS-R6.2}
```

Such a pair always exists. For any $d_{\mathrm{tr}}\in\mathbb Z_{>0}$ and
$j\in\mathbb Z_{\ge0}$ put

```math
U_j:=u+jB_{\mathrm{tr}}d_{\mathrm{tr}},
\qquad
Z_j:=z+jA_{\mathrm{tr}}d_{\mathrm{tr}},
\qquad
N_j:=U_j+Z_j.
\tag{XRS-R6.3}
```

Then

```math
\boxed{
A_{\mathrm{tr}}U_j-B_{\mathrm{tr}}Z_j=1,
\qquad
\gcd(U_j,Z_j)=1,
\qquad
\lambda_3-1<\frac{Z_j}{U_j}<1,
\qquad
D_j:=2^{N_j}-3^{U_j}>1.}
\tag{XRS-R6.4}
```

For all sufficiently large $j$, both generators lie in
$\operatorname{Stab}(\Delta)$, so this is an infinite primitive positive-row
family carrying the same legal core.

**Proof.** If $a\ge\operatorname{cond}(\Delta)$ and $x\in\Delta$, then
$x+a\ge a$ lies in $\Delta$. This proves (XRS-R6.1); zero and addition closure
are immediate. Stability under $U$ and $Z$ is exactly the semimodule
condition over $\langle U,Z\rangle$.

Because $\gcd(u,z)=1$, an integral solution of
$A_{\mathrm{tr}}u-B_{\mathrm{tr}}z=1$ exists. All solutions are obtained by
adding $(tz,tu)$ to $(A_{\mathrm{tr}},B_{\mathrm{tr}})$, so for sufficiently
large $t$ both coordinates are positive and their ratio is arbitrarily close
to $z/u\in(\lambda_3-1,1)$. This proves (XRS-R6.2). Equation (XRS-R6.4)
follows by substitution; its slope assertion holds because $Z_j/U_j$ lies
between $z/u$ and $A_{\mathrm{tr}}/B_{\mathrm{tr}}$. Both generators tend to
infinity, proving eventual stabilizer membership. Finally, the base and
direction slope inequalities give

```math
D_j
=D_0\,2^{j(A_{\mathrm{tr}}+B_{\mathrm{tr}})d_{\mathrm{tr}}}
+3^u\left(
2^{j(A_{\mathrm{tr}}+B_{\mathrm{tr}})d_{\mathrm{tr}}}
-3^{jB_{\mathrm{tr}}d_{\mathrm{tr}}}
\right)>1.
```

This completes the proof. $\square$

## XRS-R7. Inherited Local Flat-Core Zero Transport

**Status: Proved for a fixed legal core on a positive coprime base row, every
divisor $M>1$ of the base determinant, and every local zero modulo $M$.**

Let the base row be indexed by zero, let $M\mid D_0$, and suppose

```math
C_\Delta(\gamma_{0,M}^{-1})=0
\quad\text{in }\mathbb Z/M\mathbb Z.
\tag{XRS-R7.1}
```

In XRS-R6 choose

```math
d_{\mathrm{tr}}
:=\operatorname{ord}_M(\gamma_{0,M}).
\tag{XRS-R7.2}
```

For every sufficiently large $j$ the transported row is positive, primitive,
and legal for $\Delta$, and

```math
\boxed{
M\mid D_j,
\qquad
\gamma_{j,M}=\gamma_{0,M},
\qquad
C_\Delta(\gamma_{j,M}^{-1})=0
\quad\text{in }\mathbb Z/M\mathbb Z.}
\tag{XRS-R7.3}
```

Thus every legal local flat-core zero has infinitely many primitive
positive-row transports with the identical local evaluation point.

**Proof.** Equations (XRS-R6.3) and (XRS-R7.2) give
$U_j\equiv u$, $Z_j\equiv z$, and $N_j\equiv n$ modulo the displayed Knight
order. XRS-R1.2 yields $M\mid D_j$, while XRS-R2.4 yields equality of the two
reduced Knight units. XRS-R6 supplies legality for all sufficiently large
$j$, and substitution in the fixed polynomial proves (XRS-R7.3). $\square$

**Scope note.** This transports a legal local zero modulo the inherited
factor $M$. It does not assert full closure modulo $D_j$ or transport a
cycle.

## XRS-R8. Fixed-Core Full-Admissibility Finiteness

**Status: Proved for every fixed nonempty finite gap set in the positive
coprime legal-core domain.**

Assume $I_\Delta\ne\varnothing$. On every row for which $\Delta$ is legal and

```math
U>\max I_\Delta,
```

the transported Knight profile is

```math
\boxed{
L_r^{\mathrm K}=\mathbf1_{\{r\in I_\Delta\}}
\quad(0\le r<U),
\qquad
\operatorname{ht}(L)=1.}
\tag{XRS-R8.1}
```

**Bound Result.** Its canonical linear Knight plateau count satisfies

```math
\boxed{
\operatorname{plat}_{\mathrm K}(L)
\le2|I_\Delta|+1.}
\tag{XRS-R8.2}
```

Consequently,

```math
\boxed{
\#\left\{
(U,Z):
\begin{array}{l}
0<Z<U,\ \gcd(U,Z)=1,\ 2^{U+Z}-3^U>1,\\
\Delta\text{ is legal and }C_\Delta(\gamma^{-1})=0
\text{ modulo }2^{U+Z}-3^U
\end{array}
\right\}<\infty.}
\tag{XRS-R8.3}
```

That is, one fixed nontrivial flat core is fully integer-admissible on only
finitely many positive coprime rows.

**Proof.** For $0\le r<U$, the least member of $\Delta$ congruent to $r$
modulo $U$ is $r$ when $r\notin I_\Delta$ and $r+U$ when
$r\in I_\Delta$. The established Apéry identity
$a_r=r+UL_r^{\mathrm K}$ proves (XRS-R8.1). A binary indicator of a set of
$|I_\Delta|$ sites has at most $2|I_\Delta|$ linear jumps, proving
(XRS-R8.2).

If (XRS-R8.3) failed, bounded $U$ would allow only finitely many $Z$, so an
infinite subsequence would have $U\to\infty$. The gap set is nonempty, hence
the associated legal bridge is nonzero. By `AOP-R7.2` its word is primitive,
so every fully integer-admissible member lies in the least-period domain of
`IA-R8.0`. Equations (XRS-R8.1)--(XRS-R8.2) give height one and bounded
plateau count, contradicting
$\operatorname{plat}_{\mathrm K}(L)=\Omega(U/\log U)$. $\square$

## XRS-R9. Old-Modulus Persistence And Eventual Cofactor Failure

**Status: Proved conditionally on one fully admissible nontrivial base core
in the positive coprime domain.**

Assume

```math
C_\Delta(\gamma_{0,D_0}^{-1})=0
\quad\text{in }\mathbb Z/D_0\mathbb Z,
\qquad I_\Delta\ne\varnothing,
```

and use XRS-R7 with $M=D_0$. Then, for every sufficiently large $j$,

```math
\boxed{
D_0\mid D_j,
\qquad
C_\Delta(\gamma_{j,D_0}^{-1})=0
\quad\text{in }\mathbb Z/D_0\mathbb Z.}
\tag{XRS-R9.1}
```

Let $\widetilde\alpha_j\in\mathbb Z$ lift the inverse canonical Knight unit
modulo $D_j$. The reduction of $\widetilde\alpha_j$ modulo $D_0$ is
$\gamma_{0,D_0}^{-1}$, so $D_0\mid C_\Delta(\widetilde\alpha_j)$ and

```math
\boxed{
C_\Delta(\widetilde\alpha_j)=0\pmod{D_j}
\iff
\frac{D_j}{D_0}
\mid
\frac{C_\Delta(\widetilde\alpha_j)}{D_0}.}
\tag{XRS-R9.2}
```

The right-hand residue modulo $D_j/D_0$ is independent of the chosen lift.
By XRS-R8, for all sufficiently large $j$ it is nonzero. Thus every late
transport retains the complete old modulus but is obstructed by its new
cofactor.

**Proof.** Equation (XRS-R9.1) is XRS-R7. Polynomial evaluation respects
reduction modulo $D_0$, so the displayed integer quotient exists. Since
$D_j=D_0(D_j/D_0)$, ordinary integer divisibility proves (XRS-R9.2), without
any coprimality assumption between the two factors. Changing the lift by a
multiple of $D_j$ changes the polynomial value by a multiple of $D_j$ and
hence changes the quotient by a multiple of $D_j/D_0$. XRS-R8 leaves only
finitely many fully admissible rows. $\square$

**Scope note.** The theorem proves an eventual cofactor obstruction. It does
not identify a fresh prime, require the cofactor to be coprime to $D_0$, or
give a prime-order nonvanishing mechanism.

## XRS-R10. Fixed-Core Complementary-Resultant Recurrence Gate

**Status: Proved for every fixed flat-core polynomial and every positive
coprime row on which it is legal.**

For $C=C_\Delta\in\mathbb Z[Y]$ define the theorem-local complementary
resultants

```math
\operatorname{CRes}_2(C;U)
:=\operatorname{Res}(C(Y),2Y^U-1),
```

```math
\operatorname{CRes}_3(C;Z)
:=\operatorname{Res}(C(Y),3Y^Z-2).
\tag{XRS-R10.1}
```

Full admissibility on the row $(N,U)=(U+Z,U)$ implies

```math
\boxed{
D\mid\operatorname{CRes}_2(C;U),
\qquad
D\mid\operatorname{CRes}_3(C;Z).}
\tag{XRS-R10.2}
```

If $d_C:=\deg C$ and $U,Z>d_C$, both resultants are nonzero. Therefore the
quantitative gate is

```math
\boxed{
D\le
\gcd\left(
|\operatorname{CRes}_2(C;U)|,
|\operatorname{CRes}_3(C;Z)|
\right).}
\tag{XRS-R10.3}
```

**Bound Result.** As functions of their exponent variables, each sequence in
(XRS-R10.1) is an integer linear-recurrence sequence of order at most
$2^{d_C}$.

**Proof.** At the inverse Knight unit $\alpha$ modulo $D$,

```math
2\alpha^U-1=0,
\qquad
3\alpha^Z-2=0.
```

If also $C(\alpha)=0$, evaluation of the two integral resultant Bézout
identities proves (XRS-R10.2). The binomials $2Y^U-1$ and $3Y^Z-2$ are
irreducible over $\mathbb Q$, being reciprocals up to sign of the Eisenstein
polynomials $X^U-2$ and $2X^Z-3$. A common factor with $C$ would therefore
have degree $U$ or $Z$, proving eventual nonvanishing and (XRS-R10.3).

For nonconstant $C$, the flat-core formula makes it monic. If
$\beta_1,\ldots,\beta_{d_C}$ are its roots, then

```math
\operatorname{CRes}_2(C;U)
=\prod_{i=1}^{d_C}(2\beta_i^U-1),
\qquad
\operatorname{CRes}_3(C;Z)
=\prod_{i=1}^{d_C}(3\beta_i^Z-2).
```

Expansion gives at most $2^{d_C}$ exponential bases, namely the products of
subsets of the $\beta_i$. Their multiset is Galois invariant and integral,
so its characteristic polynomial has integer coefficients. This proves the
integer recurrence claim; $C=1$ gives the constant sequence one. $\square$

**Overlap boundary.** `TB-R5` is the established full-Apéry gate whose
polynomial changes with the row and whose nonvanishing holds on every row.
XRS-R10 instead freezes the flat core itself, is nontrivial only after the
displayed degree threshold, and exposes fixed recurrence sequences. Both
gcd gates permit split-root contamination and are necessary, not sufficient,
closure conditions.

## XRS-R11. Congruence-Preserving Binary Exponential Row Family

**Status: Proved for the primitive transport family of XRS-R6. No
primitive-divisor or eventual fresh-prime theorem is claimed.**

For the rows (XRS-R6.3), put

```math
\operatorname{base}_{2,\mathrm{tr}}
:=2^{(A_{\mathrm{tr}}+B_{\mathrm{tr}})d_{\mathrm{tr}}},
\qquad
\operatorname{base}_{3,\mathrm{tr}}
:=3^{B_{\mathrm{tr}}d_{\mathrm{tr}}}.
```

Then
$\operatorname{base}_{2,\mathrm{tr}}
>\operatorname{base}_{3,\mathrm{tr}}>0$ and

```math
\boxed{
D_j
=2^n\operatorname{base}_{2,\mathrm{tr}}^j
-3^u\operatorname{base}_{3,\mathrm{tr}}^j.}
\tag{XRS-R11.1}
```

**Bound Result.** This is a nondegenerate binary linear-recurrence sequence:

```math
\boxed{
D_{j+2}
=(\operatorname{base}_{2,\mathrm{tr}}
+\operatorname{base}_{3,\mathrm{tr}})D_{j+1}
-\operatorname{base}_{2,\mathrm{tr}}
\operatorname{base}_{3,\mathrm{tr}}D_j,
\qquad
\frac{\operatorname{base}_{2,\mathrm{tr}}}
{\operatorname{base}_{3,\mathrm{tr}}}>1.}
\tag{XRS-R11.2}
```

If $d_{\mathrm{tr}}=\operatorname{ord}_M(\gamma_{0,M})$ and the hypotheses
of XRS-R7 hold, then the same family simultaneously satisfies the inherited
$M$-zero (XRS-R7.3). The two fixed-core resultants sampled at $U_j$ and $Z_j$
are also integer linear-recurrence sequences by XRS-R10.

**Proof.** Substitute (XRS-R6.3) into
$D_j=2^{N_j}-3^{U_j}$ to obtain (XRS-R11.1). The slope condition in
(XRS-R6.2) is equivalent to
$2^{A_{\mathrm{tr}}+B_{\mathrm{tr}}}>3^{B_{\mathrm{tr}}}$, so the two
positive characteristic roots are distinct and have non-root-of-unity ratio.
The displayed recurrence follows. The final statements are XRS-R7 and the
arithmetic-subsequence specialization of XRS-R10. $\square$

**Exact open boundary.** No proved result here identifies, for each large
$j$, a prime divisor of $D_j/M$ at which the fixed core is nonzero. Such a
primitive-divisor, order-growth, or recurrence-gcd mechanism remains the
unproved arithmetic refinement of the existential obstruction XRS-R9.

## XRS-R12. Farey One-Jump Ordering And Linear-Stride Collapse

**Status: Proved for every legal profile on a child row with the
determinant-one upper/lower split (XRS-C.1)--(XRS-C.4). Integrality statements
additionally assume integer admissibility.**

Let $t(r)$ be the temporal phase of Knight rank
$r=[tn]_u$, and let $x_t>0$ be the legal profile's rational odd-phase state.
Define the scaled orbit coordinates

```math
\widetilde x_r
:=2^{\operatorname{ht}(L)-L_r^{\mathrm K}}x_{t(r)}
\quad(0\le r<u).
\tag{XRS-R12.1}
```

**Bound Result.**

Then

```math
\boxed{
\widetilde x_0
<\widetilde x_1
<\cdots
<\widetilde x_{u-1}
<2\widetilde x_0.}
\tag{XRS-R12.2}
```

Put

```math
\operatorname{Orb}_{\mathrm F}(L;X)
:=\sum_{r=0}^{u-1}\widetilde x_rX^{u-1-r}.
```

The determinant-one Farey difference polynomial is

```math
\boxed{
(X-1)\operatorname{Orb}_{\mathrm F}(L;X)
=
(2\widetilde x_0-\widetilde x_{u-1})
+\sum_{r=1}^{u-1}
(\widetilde x_r-\widetilde x_{r-1})X^{u-r}}
\tag{XRS-R12.3}
```

in $\mathbb Q[X]/(X^u-2)$, and every displayed coefficient is positive. If
$L$ is integer-admissible, the coordinates and coefficients are positive
integers and the established orbit-repayment identification gives

```math
\boxed{
(X-1)\operatorname{Orb}_{\mathrm F}(L;X)
=\beta_{Q_L^{\mathrm K}}^{(2)}.}
\tag{XRS-R12.4}
```

For every integer $d\ge1$,

```math
\boxed{
(X^d-1)\operatorname{Orb}_{\mathrm F}(L;X)
=(1+X+\cdots+X^{d-1})
(X-1)\operatorname{Orb}_{\mathrm F}(L;X).}
\tag{XRS-R12.5}
```

Thus every same-orientation linear $d$-stride Farey difference is a
consecutive-sum transform of the determinant-one gap vector; under
admissibility it factors through the existing dense repayment rather than
creating a new linear obstruction.

**Proof.** The determinant-one identity gives

```math
u_{\mathrm{up}}n
-n_{\mathrm{up}}u=-1,
```

so advancing by $u_{\mathrm{up}}$ temporal phases decreases Knight rank by
one. For $1\le r<u$, the complementary block from rank $r-1$ to rank $r$
has the lower-parent odd count and, after the bridge-height powers in
(XRS-R12.1) cancel, positivity of its affine numerator gives

```math
2^{n_{\mathrm{low}}}\widetilde x_r
>3^{u_{\mathrm{low}}}\widetilde x_{r-1}.
```

Because $D_{\mathrm{low}}<0$, this implies
$\widetilde x_r>\widetilde x_{r-1}$. At the unique wrap the complementary
block has one additional physical zero, so

```math
2^{n_{\mathrm{low}}+1}\widetilde x_0
>3^{u_{\mathrm{low}}}\widetilde x_{u-1},
```

and hence
$\widetilde x_{u-1}<2^{1+\varepsilon_{\mathrm{low}}}\widetilde x_0
<2\widetilde x_0$. This proves (XRS-R12.2). Multiplication by $X-1$ with
$X^u=2$ gives (XRS-R12.3). Under integer admissibility, `IA-R3.35` identifies
the scaled orbit polynomial with the positive orbit repayment and its
difference with $\beta_{Q_L^{\mathrm K}}^{(2)}$, proving (XRS-R12.4).
Equation (XRS-R12.5) is the geometric factorization of $X^d-1$. $\square$

**Overlap boundary.** `IA-R3.35` already supplies the orbit-repayment
identity, while `CBR-R7` proves positivity of the boundary repayment under a
low-height hypothesis. XRS-R12 proves that positivity without a height bound
on this determinant-one Farey child class. The higher-stride factorization is
an elimination corollary, not a second repayment theory.

## XRS-R13. Positive Farey Seam Defect And Coupled Parent System

**Status: Proved for every legal profile in the Farey common context; the
positive-odd-integer clause assumes integer admissibility.**

Root the child bridge canonically, so $L_0=0$, and put

```math
H_{\mathrm{seam}}:=L_{u_{\mathrm{up}}},
\qquad
\ell_{\mathrm{pre}}
:=n_{\mathrm{up}}-1-H_{\mathrm{seam}},
\qquad
\ell_{\mathrm{suf}}
:=n_{\mathrm{low}}+1+H_{\mathrm{seam}}.
\tag{XRS-R13.1}
```

Legality gives

```math
0\le H_{\mathrm{seam}}
\le n_{\mathrm{up}}-u_{\mathrm{up}}-1,
\qquad
\ell_{\mathrm{pre}}\ge u_{\mathrm{up}}.
\tag{XRS-R13.2}
```

Let $w_{\mathrm{pre}}$ be the first $u_{\mathrm{up}}$-odd-step physical
block, let $w_{\mathrm{suf}}$ be its complement, and write their affine
numerators as $\rho_{\mathrm{pre}}$ and $\rho_{\mathrm{suf}}$. If

```math
x:=x_0,
\qquad
y:=x_{u_{\mathrm{up}}},
```

define the theorem-local Farey seam defect

```math
\operatorname{fdef}(L)
:=2^{H_{\mathrm{seam}}+1}x-y.
\tag{XRS-R13.3}
```

Then $\operatorname{fdef}(L)>0$. Under integer admissibility it is a positive
odd integer. The two exact parent equations are

```math
\boxed{
D_{\mathrm{up}}x-\rho_{\mathrm{pre}}
=2^{\ell_{\mathrm{pre}}}\operatorname{fdef}(L),}
\tag{XRS-R13.4}
```

```math
\boxed{
\rho_{\mathrm{suf}}
=3^{u_{\mathrm{low}}}\operatorname{fdef}(L)
+2^{H_{\mathrm{seam}}+1}D_{\mathrm{low}}x.}
\tag{XRS-R13.5}
```

Equivalently,

```math
\boxed{
\begin{pmatrix}
D_{\mathrm{up}}&-2^{\ell_{\mathrm{pre}}}\\
2^{H_{\mathrm{seam}}+1}D_{\mathrm{low}}
&3^{u_{\mathrm{low}}}
\end{pmatrix}
\binom{x}{\operatorname{fdef}(L)}
=
\binom{\rho_{\mathrm{pre}}}{\rho_{\mathrm{suf}}}.}
\tag{XRS-R13.6}
```

The matrix has determinant $D$ and Smith normal form

```math
\boxed{\operatorname{diag}(1,D).}
\tag{XRS-R13.7}
```

**Proof.** The phase $u_{\mathrm{up}}$ has Knight rank $u-1$, so the wrap
inequality in XRS-R12.2 is exactly
$y<2^{H_{\mathrm{seam}}+1}x$. This proves positivity; for integral odd
states the defect is odd. The determinant-one identity also gives

```math
\left\lfloor\frac{u_{\mathrm{up}}(n-u)}u\right\rfloor
=n_{\mathrm{up}}-u_{\mathrm{up}}-1,
```

which proves the physical block lengths in (XRS-R13.1). The affine block
equations are

```math
2^{\ell_{\mathrm{pre}}}y
=3^{u_{\mathrm{up}}}x+\rho_{\mathrm{pre}},
```

```math
2^{\ell_{\mathrm{suf}}}x
=3^{u_{\mathrm{low}}}y+\rho_{\mathrm{suf}}.
```

Substitution of (XRS-R13.3) gives (XRS-R13.4)--(XRS-R13.6). Using
$\ell_{\mathrm{pre}}+H_{\mathrm{seam}}+1=n_{\mathrm{up}}$, the determinant
is the right side of (XRS-C.4), namely $D$. Since $D_{\mathrm{up}}$ is odd,
$\gcd(D_{\mathrm{up}},2^{\ell_{\mathrm{pre}}})=1$, so the gcd of all matrix
entries is one. The $2\times2$ Smith invariants are therefore $1,D$.
$\square$

**Scope note.** The Smith form proves that the coupled parent coordinates
still encode exactly one additive obstruction. The defect selection is new,
but it is not a second congruence class.

## XRS-R14. Farey Seam Interval

**Status: Proved in the XRS-R13 domain.**

**Bound Result.** The positive defect satisfies

```math
\boxed{
2^{H_{\mathrm{seam}}+1}
\frac{|D_{\mathrm{low}}|}{3^{u_{\mathrm{low}}}}x
<\operatorname{fdef}(L)
<2^{H_{\mathrm{seam}}+1}
\frac{D_{\mathrm{up}}}{2^{n_{\mathrm{up}}}}x.}
\tag{XRS-R14.1}
```

The exact interval width is

```math
\boxed{
2^{H_{\mathrm{seam}}+1}x
\frac{D}{2^{n_{\mathrm{up}}}3^{u_{\mathrm{low}}}}.}
\tag{XRS-R14.2}
```

**Proof.** Both nonempty binary blocks have positive affine numerators.
Solving (XRS-R13.4) using $2^{\ell_{\mathrm{pre}}}
=2^{n_{\mathrm{up}}}/2^{H_{\mathrm{seam}}+1}$ gives the upper bound.
Solving (XRS-R13.5) using $D_{\mathrm{low}}<0$ gives the lower bound.
Subtracting the endpoints and applying (XRS-C.4) proves (XRS-R14.2).
$\square$

## XRS-R15. Simultaneous Least Representatives In Coprime Parent Moduli

**Status: Proved for an integer-admissible profile in the Farey common
context under the displayed state-size conditions.**

Define the parent residues

```math
\mu_{\mathrm{up}}(L)
:=
\left[
-2^{-\ell_{\mathrm{pre}}}\rho_{\mathrm{pre}}
\right]_{D_{\mathrm{up}}},
```

```math
\mu_{\mathrm{low}}(L)
:=
\left[
3^{-u_{\mathrm{low}}}\rho_{\mathrm{suf}}
\right]_{|D_{\mathrm{low}}|}.
\tag{XRS-R15.1}
```

**Bound Result.**

If

```math
\boxed{
x<2^{\ell_{\mathrm{pre}}}
\min\left\{1,
\frac{|D_{\mathrm{low}}|}{D_{\mathrm{up}}}
\right\},}
\tag{XRS-R15.2}
```

then

```math
\boxed{
\operatorname{fdef}(L)
=\mu_{\mathrm{up}}(L)
=\mu_{\mathrm{low}}(L).}
\tag{XRS-R15.3}
```

This common positive odd integer is simultaneously the least positive
representative of two independently defined classes in the coprime moduli
$D_{\mathrm{up}}$ and $|D_{\mathrm{low}}|$. A row-uniform sufficient
condition is

```math
x<2^{u_{\mathrm{up}}}
\min\left\{1,
\frac{|D_{\mathrm{low}}|}{D_{\mathrm{up}}}
\right\}.
\tag{XRS-R15.4}
```

**Proof.** Reducing (XRS-R13.4) modulo $D_{\mathrm{up}}$ and
(XRS-R13.5) modulo $|D_{\mathrm{low}}|$ gives the two residue classes.
The upper bound in XRS-R14.1 gives

```math
\operatorname{fdef}(L)
<D_{\mathrm{up}}\frac{x}{2^{\ell_{\mathrm{pre}}}}.
```

Thus the first factor in (XRS-R15.2) puts the defect below
$D_{\mathrm{up}}$, while the second puts it below $|D_{\mathrm{low}}|$.
Positivity and oddness make it the least positive representative in both.
Equation (XRS-R13.2) gives
$2^{\ell_{\mathrm{pre}}}\ge2^{u_{\mathrm{up}}}$, proving the sufficient
condition (XRS-R15.4). Parent-modulus coprimality is XRS-R1a. $\square$

## XRS-R16. First-Surviving Record-Row Defect And Completion Firewall

**Status: Proved for the first-surviving strict upper-record row, conditional
on the same verified-basin import as `CCA-R11` when integer admissibility is
invoked. The legality-only counterexample is unconditional.**

Take

```math
(n,u)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312),
```

```math
(n_{\mathrm{up}},u_{\mathrm{up}})
=(114{,}208{,}327{,}604,
72{,}057{,}431{,}991),
```

```math
(n_{\mathrm{low}},u_{\mathrm{low}})
=(103{,}768{,}467{,}013,
65{,}470{,}613{,}321).
\tag{XRS-R16.1}
```

**Bound Result.**

High-precision evaluation with conservative outward rounding gives

```math
\boxed{
4.61223522489\times10^{-12}
<\frac{|D_{\mathrm{low}}|}{3^{u_{\mathrm{low}}}}
<4.61223522491\times10^{-12},}
\tag{XRS-R16.2}
```

```math
\boxed{
5.51089009574\times10^{-12}
<\frac{D_{\mathrm{up}}}{2^{n_{\mathrm{up}}}}
<5.51089009577\times10^{-12}.}
\tag{XRS-R16.3}
```

Hence every hypothetical cycle on this row obeys

```math
\boxed{
4.61223522489\times10^{-12}
<
\frac{\operatorname{fdef}(L)}
{2^{H_{\mathrm{seam}}+1}x}
<5.51089009577\times10^{-12}.}
\tag{XRS-R16.4}
```

Moreover,

```math
2^{u_{\mathrm{up}}}
\frac{|D_{\mathrm{low}}|}{D_{\mathrm{up}}}
>2^{61{,}617{,}571{,}399}.
\tag{XRS-R16.5}
```

The imported `CCA-R9` identification $x=x_0=x_{\min}$ and `CCA-R11` bound
$x<2^{75}$ therefore make XRS-R15.4 automatic, so

```math
\boxed{
\operatorname{fdef}(L)
=\mu_{\mathrm{up}}(L)
=\mu_{\mathrm{low}}(L).}
\tag{XRS-R16.6}
```

For every integer-admissible profile, the naive upper-parent completion is

```math
\boxed{
T_{w_{\mathrm{pre}}0^{H_{\mathrm{seam}}+1}}(x)
=\frac{y}{2^{H_{\mathrm{seam}}+1}}
=x-\frac{\operatorname{fdef}(L)}
{2^{H_{\mathrm{seam}}+1}}
\notin\mathbb Z.}
\tag{XRS-R16.7}
```

Finally, legality by itself gives no contraction
$\operatorname{fdef}(L)<x$. Indeed the maximal legal bridge
$L_t=\lfloor t(n-u)/u\rfloor$ has

```math
H_{\mathrm{seam}}
=n_{\mathrm{up}}-u_{\mathrm{up}}-1
=42{,}150{,}895{,}612,
```

and XRS-R14.1--XRS-R16.2 give

```math
\boxed{
\frac{\operatorname{fdef}(L)}x
>2^{42{,}150{,}895{,}575}>1.}
\tag{XRS-R16.8}
```

**Proof.** The parent determinant is one by exact integer arithmetic.
Equations (XRS-R16.2)--(XRS-R16.3) follow by 100-digit evaluation followed by
conservative outward rounding of
$1-2^{\varepsilon_{\mathrm{low}}}$ and
$1-2^{-\varepsilon_{\mathrm{up}}}$. They imply (XRS-R16.4). For
(XRS-R16.5), use
$|D_{\mathrm{low}}|>2^{n_{\mathrm{low}}}
(4.61223522489\times10^{-12})$,
$D_{\mathrm{up}}<2^{n_{\mathrm{up}}}
(5.51089009577\times10^{-12})$, and the ratio of the displayed decimal
bounds, which exceeds $1/2$. The remaining power of two is
$2^{u_{\mathrm{up}}+n_{\mathrm{low}}-n_{\mathrm{up}}}
=2^{61{,}617{,}571{,}400}$. This proves (XRS-R16.5)--(XRS-R16.6).

Equation (XRS-R16.7) is the definition of the defect after appending the
missing seam zeros; its nonintegrality follows because the defect is odd.
The displayed maximal bridge is legal and has the stated seam height.
Since the lower normalized error exceeds $4\times10^{-12}>2^{-38}$,
XRS-R14.1 proves (XRS-R16.8). $\square$

**Scope note.** Equation (XRS-R16.7) blocks only the naive placement of all
missing zeros at the seam. Legal redistribution changes
$\rho_{\mathrm{pre}}$ and hence the parent residue. Equation (XRS-R16.8)
refutes a contraction based on legality alone; it says nothing about the
additional restrictions imposed by closure.

## XRS-R17. Coupled Least-Lift Closure Normal Form

**Status: Proved as an exact equivalence for legal profiles on the row
(XRS-R16.1), with the same conditional verified-basin import in the forward
integer-admissible direction.**

For a fixed legal profile, compute $H_{\mathrm{seam}}$,
$\rho_{\mathrm{pre}}$, $\rho_{\mathrm{suf}}$, and the two least nonnegative
parent residues (XRS-R15.1). Then $L$ is integer-admissible if and only if
there is a positive odd integer $\mu$ such that

```math
\boxed{
\mu_{\mathrm{up}}(L)
=\mu_{\mathrm{low}}(L)
=\mu,}
\tag{XRS-R17.1}
```

and the two reconstructed states agree in $\mathbb Z_{>0}$:

```math
\boxed{
x_{\mathrm{up}}
:=
\frac{\rho_{\mathrm{pre}}
+2^{\ell_{\mathrm{pre}}}\mu}{D_{\mathrm{up}}}
=
\frac{\rho_{\mathrm{suf}}
-3^{u_{\mathrm{low}}}\mu}
{2^{H_{\mathrm{seam}}+1}D_{\mathrm{low}}}
:=x_{\mathrm{low}}
\in\mathbb Z_{>0}.}
\tag{XRS-R17.2}
```

Whenever these conditions hold,
$\mu=\operatorname{fdef}(L)$ and the narrow interval XRS-R16.4 follows.

**Proof.** If $L$ is integer-admissible, XRS-R16.6 gives (XRS-R17.1), and
XRS-R13.4--XRS-R13.5 reconstruct the common state $x$, proving
(XRS-R17.2).

Conversely, assume (XRS-R17.1)--(XRS-R17.2), put
$x:=x_{\mathrm{up}}=x_{\mathrm{low}}$, and define

```math
y:=2^{H_{\mathrm{seam}}+1}x-\mu.
```

The first equality in (XRS-R17.2) rearranges to the prefix affine equation
$2^{\ell_{\mathrm{pre}}}y
=3^{u_{\mathrm{up}}}x+\rho_{\mathrm{pre}}$; the second rearranges to the
suffix affine equation
$2^{\ell_{\mathrm{suf}}}x
=3^{u_{\mathrm{low}}}y+\rho_{\mathrm{suf}}$. Positivity of the prefix
numerator makes $y>0$. Thus the fixed legal word returns the positive integer
$x$ to itself. The standard endpoint criterion makes the profile
integer-admissible, while oddness of $\mu$ agrees with the seam odd phase.
The defect identity and interval are XRS-R13--XRS-R16. $\square$

**Overlap boundary.** This is an exact least-representative reorganization
of the original child closure condition, not an additional obstruction.
`APS-R23` concerns same-row inverse-top clipping, snap/parity mismatch, and a
contracted seam-charge order; XRS-R17 concerns a determinant-one split into
two different Farey-parent rows. Neither theorem implies that legal parent
completions exist, and XRS-R17 does not exclude the child row.

## XRS-R18. Fixed Bézout-Ray Rational Evaluation And Core Capacity

**Status: Proved for every fixed positive Bézout ray and the polynomial
classes stated below.**

Fix $a,b\in\mathbb Z_{>0}$ and a family of positive coprime rows

```math
N_j:=U_j+Z_j,\qquad
D_j:=2^{N_j}-3^{U_j}>1,\qquad
aU_j-bZ_j=1,
\tag{XRS-R18.1}
```

with

```math
\lambda_3-1<\frac ab<1.
\tag{XRS-R18.2}
```

Put

```math
s:=2^{a+b},\qquad
q:=3^b,\qquad
\vartheta:=\frac qs\in(0,1).
\tag{XRS-R18.3}
```

If $\alpha_j$ is the inverse canonical Knight unit modulo $D_j$, then

```math
\boxed{
\alpha_j
\equiv
(\alpha_j^{U_j})^a(\alpha_j^{Z_j})^{-b}
\equiv
2^{-a}\left(\frac32\right)^b
\equiv
\vartheta
\pmod{D_j}.}
\tag{XRS-R18.4}
```

Rational expressions here denote reduction by denominators coprime to
$D_j$.

### XRS-R18a. Signed-Polynomial Span Gate

**Status: Proved for every nonzero
$P(Y)\in\mathbb Z[Y]$ with coefficients in $\{-1,0,1\}$.**

Let $r_0$ and $r_1$ be the least and greatest occupied exponents of $P$,
put $\ell:=r_1-r_0$, and write $P(Y)=Y^{r_0}Q(Y)$. Define

```math
\operatorname{RayInt}_{a,b}(P)
:=
s^\ell Q(\vartheta)\in\mathbb Z.
\tag{XRS-R18a.1}
```

**Bound Result.** One has

```math
\boxed{
0<
\left|\operatorname{RayInt}_{a,b}(P)\right|
<
\frac{s^\ell}{1-\vartheta}.}
\tag{XRS-R18a.2}
```

If $P(\alpha_j)=0\pmod{D_j}$, then

```math
\boxed{
D_j\mid\operatorname{RayInt}_{a,b}(P),\qquad
\ell>
\frac{\log_2(D_j(1-\vartheta))}{a+b}.}
\tag{XRS-R18a.3}
```

**Proof.** The constant and leading coefficients of $Q$ are $\pm1$.
Since $q/s$ is reduced and nonintegral, the rational-root theorem gives
$Q(\vartheta)\ne0$. Clearing its denominator proves integrality in
(XRS-R18a.1), while

```math
\left|\operatorname{RayInt}_{a,b}(P)\right|
\le
s^\ell\sum_{k=0}^{\ell}\vartheta^k
<
\frac{s^\ell}{1-\vartheta}
```

proves (XRS-R18a.2). Equation (XRS-R18.4) and multiplication by the units
$s^\ell\alpha_j^{-r_0}$ prove the divisibility in (XRS-R18a.3). A nonzero
multiple of $D_j$ has magnitude at least $D_j$; combine this with
(XRS-R18a.2) and take binary logarithms. $\square$

### XRS-R18b. Collision-Span Injectivity

**Status: Proved for distinct legal order ideals on any row in
(XRS-R18.1).**

**Bound Result.** For $I\ne J$ define

```math
P_{I,J}(Y)
:=
\sum_g
\left(\mathbf1_I(g)-\mathbf1_J(g)\right)Y^g
```

and put

```math
E_{D_j}(I)
:=
1+(\alpha_j-1)\sum_{g\in I}\alpha_j^g.
```

Let $\operatorname{span}(I,J)$ be the difference between its greatest
and least occupied exponents. Then

```math
\boxed{
E_{D_j}(I)=E_{D_j}(J)
\Longrightarrow
\operatorname{span}(I,J)>
\frac{\log_2(D_j(1-\vartheta))}{a+b}.}
\tag{XRS-R18b.1}
```

Consequently, the endpoint map is injective on every family $\mathcal F$ of
legal ideals satisfying

```math
\max_{\substack{I,J\in\mathcal F\\I\ne J}}
\operatorname{span}(I,J)
\le
\frac{\log_2(D_j(1-\vartheta))}{a+b}.
\tag{XRS-R18b.2}
```

**Proof.** Endpoint equality gives
$(\alpha_j-1)P_{I,J}(\alpha_j)=0$. The factor $\alpha_j-1$ is a unit:
if a prime $p\mid D_j$ also divided it, then $\alpha_j\equiv1\pmod p$ and
$2\alpha_j^{U_j}\equiv1$ would give $2\equiv1\pmod p$. Thus
$P_{I,J}(\alpha_j)=0$, and XRS-R18a proves (XRS-R18b.1). Its contrapositive
proves (XRS-R18b.2). $\square$

### XRS-R18c. Exact Fixed-Core Coverage And Moving-Core Capacity

**Status: Proved for every legal flat core on a row in (XRS-R18.1).**

For a flat core $C_\Delta$ of degree $d$, put

```math
\operatorname{RayInt}_{a,b}(C_\Delta)
:=
s^dC_\Delta(\vartheta)\in\mathbb Z_{>0}.
\tag{XRS-R18c.1}
```

Then

```math
\boxed{
\gcd\!\left(D_j,C_\Delta(\widetilde\alpha_j)\right)
=
\gcd\!\left(
D_j,\operatorname{RayInt}_{a,b}(C_\Delta)
\right),}
\tag{XRS-R18c.2}
```

where $\widetilde\alpha_j$ is any integer lift of $\alpha_j$. In particular,

```math
\boxed{
C_\Delta(\alpha_j)=0\pmod{D_j}
\iff
D_j\mid\operatorname{RayInt}_{a,b}(C_\Delta).}
\tag{XRS-R18c.3}
```

For a fixed core define

```math
\operatorname{uncov}_{D_j}(\Delta)
:=
\frac{D_j}{
\gcd(D_j,\operatorname{RayInt}_{a,b}(C_\Delta))
}.
\tag{XRS-R18c.4}
```

**Bound Result.** Along any unbounded ray family,

```math
\boxed{
\operatorname{uncov}_{D_j}(\Delta)
\ge
\frac{D_j}{\operatorname{RayInt}_{a,b}(C_\Delta)}
\longrightarrow\infty.}
\tag{XRS-R18c.5}
```

More generally, any row-dependent legal flat core $C_j$ satisfies

```math
\boxed{
C_j(\alpha_j)=0\pmod{D_j}
\Longrightarrow
\deg C_j>
\frac{\log_2(D_j(1-\vartheta))}{a+b}.}
\tag{XRS-R18c.6}
```

Hence, as $U_j\to\infty$ along the fixed ray,

```math
\boxed{
\deg C_j=o(U_j)
\Longrightarrow
C_j(\alpha_j)\ne0\pmod{D_j}
\quad\text{for all sufficiently large }j.}
\tag{XRS-R18c.7}
```

**Proof.** The flat-core identity gives

```math
C_\Delta(y)
=
(1-y)\sum_{m\in\Delta}y^m>0
\qquad(0<y<1),
```

so (XRS-R18c.1) is positive. Equation (XRS-R18.4) shows that multiplying
$C_\Delta(\widetilde\alpha_j)$ by the unit $s^d$ produces
$\operatorname{RayInt}_{a,b}(C_\Delta)$ modulo $D_j$. This proves
(XRS-R18c.2)--(XRS-R18c.3). The gcd in (XRS-R18c.4) is at most the fixed
positive integer in (XRS-R18c.1), proving (XRS-R18c.5).

Every flat core has coefficients in $\{-1,0,1\}$ and constant term one, so
XRS-R18a with span $\deg C_j$ proves (XRS-R18c.6). Along the ray,
$Z_j/U_j\to a/b$ and

```math
D_j
=
2^{U_j+Z_j}
\left(
1-\left(\frac{3}{2^{1+Z_j/U_j}}\right)^{U_j}
\right),
```

where the parenthesized ratio stays below one. Thus
$\log_2D_j=\Theta(U_j)$, and (XRS-R18c.6) proves
(XRS-R18c.7). $\square$

**Scope note.** XRS-R18c closes the fixed-ray fixed-core branch and excludes
sublinear-degree moving cores on that ray. It does not control row-scale
moving cores, arbitrary nonlinear row families, or the synchronization of
all prime-power factors of one determinant.

## XRS-R19. Exact Temporal-Block Attainable Channels

**Status: Proved for contiguous blocks of a fixed positive coprime
lower-mechanical bridge. Application to a proposed Farey decomposition
requires an exact identification with such temporal blocks.**

On the row (XRS-C.1), let

```math
a_j:=\left\lfloor\frac{(j+1)z}{u}\right\rfloor
-\left\lfloor\frac{jz}{u}\right\rfloor
\qquad(0\le j<u)
\tag{XRS-R19.1}
```

be the lower-mechanical increments. A legal bridge segment on an absolute
temporal block $B=[s,t)$ has integer heights $(L_j)_{s\le j\le t}$ and gaps

```math
g_j:=a_j+L_j-L_{j+1}\ge0.
\tag{XRS-R19.2}
```

Put

```math
m_B:=t-s,
\qquad
A_B:=\sum_{j=s}^{t-1}a_j,
\qquad
h_-:=L_s,
\qquad
h_+:=L_t,
```

and define its physical block word by

```math
W_B(L):=\prod_{j=s}^{t-1}(1,0^{g_j}).
\tag{XRS-R19.3}
```

Then

```math
\boxed{
u(B):=u_B=m_B,
\qquad
z(B;h_-,h_+):=z_B=A_B+h_--h_+,
\qquad
n(B;h_-,h_+):=n_B=m_B+A_B+h_--h_+.}
\tag{XRS-R19.4}
```

For fixed endpoints define the exact attainable numerator channel

```math
\operatorname{AttNum}_B(h_-,h_+)
:=
\{\rho(W_B(L)):
L\text{ is a legal segment on }B
\text{ with endpoints }h_-,h_+\}.
\tag{XRS-R19.5}
```

### XRS-R19a. Exact Boundary-Height Composition

If $B=B_1B_2$ is split at an absolute cut and $h_1$ is the intermediate
height, then

```math
\boxed{
\operatorname{AttNum}_B(h_0,h_2)
=
\bigcup_{h_1}
\left(
3^{u(B_2)}\operatorname{AttNum}_{B_1}(h_0,h_1)
+2^{n(B_1;h_0,h_1)}
\operatorname{AttNum}_{B_2}(h_1,h_2)
\right).}
\tag{XRS-R19a.1}
```

For $x\in\mathbb Q$ put

```math
\operatorname{AttDef}_B(h_-,h_+;x)
:=
\{r-x(2^{n_B}-3^{u_B}):
r\in\operatorname{AttNum}_B(h_-,h_+)\}.
\tag{XRS-R19a.2}
```

Then

```math
\boxed{
\operatorname{AttDef}_B(h_0,h_2;x)
=
\bigcup_{h_1}
\left(
3^{u(B_2)}\operatorname{AttDef}_{B_1}(h_0,h_1;x)
+2^{n(B_1;h_0,h_1)}
\operatorname{AttDef}_{B_2}(h_1,h_2;x)
\right).}
\tag{XRS-R19a.3}
```

**Proof.** Summing (XRS-R19.2) proves (XRS-R19.4). Every segment on $B$
has one intermediate height and restricts to legal segments on $B_1,B_2$;
conversely two such segments with the same intermediate height concatenate
legally. The established affine word law

```math
\rho(UV)=3^{u(V)}\rho(U)+2^{n(U)}\rho(V)
```

therefore proves (XRS-R19a.1). The block determinant obeys the same
composition law,

```math
2^{n(UV)}-3^{u(UV)}
=3^{u(V)}(2^{n(U)}-3^{u(U)})
+2^{n(U)}(2^{n(V)}-3^{u(V)}),
```

which proves (XRS-R19a.3). $\square$

### XRS-R19b. Sufficient State And Relaxation Witness

The record

```math
\boxed{
(\text{absolute cut},h_-,h_+,
\operatorname{AttNum}_B)
\quad\text{or}\quad
(\text{absolute cut},h_-,h_+,
\operatorname{AttDef}_B)}
\tag{XRS-R19b.1}
```

is sufficient for exact temporal-block composition. An interval, cone, or
convex-hull relaxation may be applied only after the union over the typed
intermediate heights has been preserved. A false relaxed zero has an exact
first-interface witness

```math
(B_1,B_2,h_0,h_1,h_2,d_1,d_2),
\tag{XRS-R19b.2}
```

for which the relaxed channel contains zero while no exact attainable pair
satisfies

```math
3^{u(B_2)}d_1+2^{n(B_1;h_0,h_1)}d_2=0.
```

**Scope note.** The theorem supplies an exact sufficient state for temporal
concatenation and for the prefix/suffix cut in `XRS-R13`. It does not prove
that every continued-fraction or two-dimensional Farey seam decomposes into
these blocks. Any additional seam coordinate required by such a decomposition
must be retained before a computation is typed.

## XRS-R20. Exact One-Seam Displacement Trace

**Status: Proved for binary word cuts and, under `XRS-R19`, for typed
contiguous temporal-block channels with integer target state.**

For a binary word $W$, let $|W|$ and $|W|_1$ denote its length and weight,
and define

```math
T_W(x):=\frac{3^{|W|_1}x+\rho(W)}{2^{|W|}},
\qquad
\operatorname{Def}_x(W)
:=\rho(W)-x(2^{|W|}-3^{|W|_1}).
\tag{XRS-R20.1}
```

### XRS-R20a. Integral Seam Factorization

For $W=UV$, put $n_{\mathrm L}:=|U|$ and $u_{\mathrm R}:=|V|_1$.
Then

```math
\boxed{
\operatorname{Def}_x(UV)
=3^{u_{\mathrm R}}\operatorname{Def}_x(U)
+2^{n_{\mathrm L}}\operatorname{Def}_x(V).}
\tag{XRS-R20a.1}
```

If $x\in\mathbb Z$, then

```math
\boxed{
\operatorname{Def}_x(UV)=0
\iff
\frac{\operatorname{Def}_x(U)}{2^{n_{\mathrm L}}}
=-
\frac{\operatorname{Def}_x(V)}{3^{u_{\mathrm R}}}
\in\mathbb Z.}
\tag{XRS-R20a.2}
```

Define the state displacement

```math
\operatorname{Disp}_x(U):=T_U(x)-x.
```

On the zero fiber in (XRS-R20a.2), its common value and return law are

```math
\operatorname{Disp}_x(U)
=\frac{\operatorname{Def}_x(U)}{2^{n_{\mathrm L}}},
\qquad
T_V(x+\operatorname{Disp}_x(U))=x.
\tag{XRS-R20a.3}
```

**Proof.** Apply the affine numerator concatenation law to $UV$ and use
the identical decomposition of $2^{|UV|}-3^{|UV|_1}$ to obtain
(XRS-R20a.1). Since $\gcd(3^{u_{\mathrm R}},2^{n_{\mathrm L}})=1$, a zero
sum forces $2^{n_{\mathrm L}}\mid\operatorname{Def}_x(U)$ and
$3^{u_{\mathrm R}}\mid\operatorname{Def}_x(V)$, giving (XRS-R20a.2). Equation
(XRS-R20.1) gives
$\operatorname{Def}_x(U)=2^{n_{\mathrm L}}(T_U(x)-x)$; substitution proves
(XRS-R20a.3). $\square$

### XRS-R20b. Exact Temporal-Channel Matching

Let the typed block of `XRS-R19` split as $B=B_{\mathrm L}B_{\mathrm R}$
through intermediate height $h$, and put

```math
n_{\mathrm L}:=n(B_{\mathrm L};h_0,h),
\qquad
u_{\mathrm R}:=u(B_{\mathrm R}).
```

For fixed outer endpoint heights $h_0,h_2$ and $x\in\mathbb Z$, define

```math
\begin{aligned}
\operatorname{FwdTrace}_h(x)
&:=\left\{
\frac d{2^{n_{\mathrm L}}}:
d\in\operatorname{AttDef}_{B_{\mathrm L}}(h_0,h;x),\quad
2^{n_{\mathrm L}}\mid d
\right\},\\
\operatorname{BackTrace}_h(x)
&:=\left\{
-\frac e{3^{u_{\mathrm R}}}:
e\in\operatorname{AttDef}_{B_{\mathrm R}}(h,h_2;x),\quad
3^{u_{\mathrm R}}\mid e
\right\}.
\end{aligned}
\tag{XRS-R20b.1}
```

Then

```math
\boxed{
0\in\operatorname{AttDef}_B(h_0,h_2;x)
\text{ through channel }h
\iff
\operatorname{FwdTrace}_h(x)
\cap\operatorname{BackTrace}_h(x)\ne\varnothing.}
\tag{XRS-R20b.2}
```

**Proof.** Apply (XRS-R20a.2) to every attainable left/right word pair in
the fixed height channel. $\square$

### XRS-R20c. Coarsest Exact One-Sided Summary

Let $c_{\mathrm L},c_{\mathrm R}\in\mathbb Z_{>0}$ be coprime and, for
finite $S\subset\mathbb Z$,
put

```math
\operatorname{DivTrace}_{c_{\mathrm R}}(S)
:=\{s/c_{\mathrm R}:s\in S,\ c_{\mathrm R}\mid s\}.
```

Here $c_{\mathrm L}S+c_{\mathrm R}T
:=\{c_{\mathrm L}s+c_{\mathrm R}t:s\in S,t\in T\}$.

For finite $S,S'\subset\mathbb Z$,

```math
\boxed{
\left[
0\in c_{\mathrm L}S+c_{\mathrm R}T
\iff0\in c_{\mathrm L}S'+c_{\mathrm R}T
\quad\forall\text{ finite }T\subset\mathbb Z
\right]
\iff
\operatorname{DivTrace}_{c_{\mathrm R}}(S)
=\operatorname{DivTrace}_{c_{\mathrm R}}(S').}
\tag{XRS-R20c.1}
```

**Proof.** If $c_{\mathrm L}s+c_{\mathrm R}t=0$, coprimality gives
$c_{\mathrm R}\mid s$, and the matching partner is
$t=-c_{\mathrm L}(s/c_{\mathrm R})$. Thus the zero-matching behavior depends
only on $\operatorname{DivTrace}_{c_{\mathrm R}}(S)$. Conversely,
if the traces differ, choose any element of their symmetric difference; the
singleton containing its negative $c_{\mathrm L}$ multiple distinguishes
them. $\square$

### XRS-R20d. Dyadic Trace Is Empty Or Singleton

For fixed $m,u_\ast\in\mathbb Z_{\ge0}$ with $u_\ast\le m$, the map

```math
\boxed{
\{U\in\{0,1\}^m:|U|_1=u_\ast\}
\longrightarrow\mathbb Z/2^m\mathbb Z,
\qquad
U\longmapsto\rho(U)\bmod2^m
\quad\text{is injective}.}
\tag{XRS-R20d.1}
```

Hence, in every fixed-length, fixed-weight channel of `XRS-R20b`,

```math
\boxed{|\operatorname{FwdTrace}_h(x)|\le1.}
\tag{XRS-R20d.2}
```

**Proof.** If the remaining weight is zero, all remaining bits are zero.
Otherwise, modulo $2$, $\rho(U)$ determines the first bit because its
contribution, when present, is the odd number $3^{u_\ast-1}$. Subtract that term
when the bit is one, divide by $2$, update the remaining weight, and iterate.
This reconstructs $U$ from $\rho(U)\bmod2^m$. For fixed $x$, divisibility in
(XRS-R20b.1) fixes $\rho(U)\bmod2^m$, so at most one left word and one
displacement survive. $\square$

### XRS-R20e. Cyclic Prefix/Suffix Displacement Field

Suppose $D\mid\rho(w)$ and the resulting orbit is integral. Set
$x:=\rho(w)/D$, let $P_j$ be the length-$j$ prefix, let $S_j$ be its
complementary suffix, and define

```math
\operatorname{Disp}_j(w;x):=T_{P_j}(x)-x.
\tag{XRS-R20e.1}
```

Then $\operatorname{Disp}_j(w;x)\in\mathbb Z$,
$\operatorname{Disp}_0(w;x)=\operatorname{Disp}_n(w;x)=0$, and

```math
\boxed{
\operatorname{Def}_x(P_j)
=2^j\operatorname{Disp}_j(w;x),
\qquad
\operatorname{Def}_x(S_j)
=-3^{u-|P_j|_1}\operatorname{Disp}_j(w;x).}
\tag{XRS-R20e.2}
```

**Proof.** The first identity is (XRS-R20a.3). Apply
(XRS-R20a.2) to $w=P_jS_j$ and use
$\operatorname{Def}_x(w)=0$ for the second. Integrality and the endpoint
values follow from the integral cyclic orbit. $\square$

**Discussion.** The field in (XRS-R20e.2) is a common exact interface for
prefix divisibility and suffix return, but it is derived from the same orbit
states and is not an independent obstruction. The theorem does not bound the
backward trace, compress multiple seams, or identify a general Farey seam
with a temporal cut.

## XRS-R21. Unbounded Two-Phase Backward-Trace Multiplicity

**Status: Proved for every two-phase temporal suffix channel in the domain of
`XRS-R19`; the displayed row is an embedded positive coprime witness. No
zero-fiber activation or multiseam compatibility is claimed.**

Let $B=[s,s+2)$ have lower-mechanical increments
$a_s,a_{s+1}\in\{0,1\}$ and endpoint heights $(h,0)$. Put

```math
Q:=\left\lfloor\frac{h+a_s}{6}\right\rfloor,
\qquad
N:=2+a_s+a_{s+1}+h.
\tag{XRS-R21.1}
```

For $0\le q\le Q$, the interior height $L_{s+1}=6q$ gives the legal gaps

```math
g_s=a_s+h-6q,
\qquad
g_{s+1}=a_{s+1}+6q,
\tag{XRS-R21.2}
```

and hence the fixed-length, weight-two word and numerator

```math
V_q=1\,0^{g_s}\,1\,0^{g_{s+1}},
\qquad
\rho(V_q)=3+2^{1+a_s+h-6q}.
\tag{XRS-R21.3}
```

Because $2^6\equiv1\pmod 9$,

```math
\boxed{
\rho(V_q)\equiv3+2^{1+a_s+h}\pmod9
\qquad(0\le q\le Q),}
\tag{XRS-R21.4}
```

while the integers $\rho(V_q)$ are pairwise distinct.

**Bound Result.** For every integer target $x$ satisfying

```math
x2^N\equiv3+2^{1+a_s+h}\pmod9,
\tag{XRS-R21.5}
```

one has

```math
\boxed{
\left|\operatorname{BackTrace}_h(x)\right|
\ge Q+1
=\left\lfloor\frac{h+a_s}{6}\right\rfloor+1.}
\tag{XRS-R21.6}
```

Thus no constant independent of the seam height can bound all exact backward
traces, and singleton behavior already fails when $h+a_s\ge6$.

**Proof.** Every height and gap in (XRS-R21.2) is nonnegative, and the sum of
the two gaps is $a_s+a_{s+1}+h$, proving legality and the common length $N$.
The affine numerator formula gives (XRS-R21.3); the exponents are positive
and distinct. Since the right block has weight two, its determinant is
$D_B=2^N-9$. Equations (XRS-R21.4)--(XRS-R21.5) therefore give

```math
9\mid \rho(V_q)-xD_B
\qquad(0\le q\le Q).
```

Each $V_q$ contributes
$-(\rho(V_q)-xD_B)/9$ to $\operatorname{BackTrace}_h(x)$, and these
contributions are pairwise distinct. This proves (XRS-R21.6). $\square$

**Embedded unbounded family.** For every $H\ge0$, the row

```math
(n,u,z)=(2H+5,H+3,H+2)
\tag{XRS-R21.7}
```

is positive and coprime, has $D>1$, and has $a_j=1$ for every $j\ge1$.
At $s=u-2=H+1$, the preceding increments sum to $H$; taking no prefix gaps
therefore makes $h=H$ attainable. Concatenating the prefix with every suffix
in (XRS-R21.3) embeds the full family in legal bridges. Hence the lower bound
in (XRS-R21.6) is unbounded even on globally attainable seams.

The smallest member of this family with multiplicity at least two is
$(n,u,z)=(15,8,7)$, where $h=5$, $a_6=a_7=1$, and the two legal suffixes

```math
V_0=1\,0^6\,1\,0,
\qquad
V_1=1\,1\,0^7
```

have $N=9$, numerators $131$ and $5$, and common block determinant
$D_B=503$. At $x=4$,

```math
-\frac{131-4(503)}9=209,
\qquad
-\frac{5-4(503)}9=223,
```

so

```math
\boxed{\{209,223\}\subseteq\operatorname{BackTrace}_5(4).}
\tag{XRS-R21.8}
```

**Discussion.** This theorem analytically supersedes any conjecture of
universal singleton or uniformly bounded backward traces. It does not show
that the congruence class (XRS-R21.5) is reached by a hypothetical integral
cycle at the seam, or that aliases can satisfy the simultaneous cyclic
constraints at several seams.

## XRS-R22. Canonical Physical-Cut Product Factorization

**Status: Proved for every positive coprime row in the common legal-core
context and every physical cut $1\le j<n$. No endpoint-zero exclusion is
claimed.**

Put

```math
m_t:=\left\lfloor\frac{tn}{u}\right\rfloor
=t+\left\lfloor\frac{tz}{u}\right\rfloor
\qquad(0\le t<u).
\tag{XRS-R22.1}
```

A canonical legal word $W$ has one-positions
$0=p_0<\cdots<p_{u-1}<n$ satisfying $p_t\le m_t$. For a cut $j$ and a
prefix weight $r$, define

```math
\begin{aligned}
\mathcal P_{j,r}^{\mathrm{can}}
&:=\left\{
P\in\{0,1\}^j:
|P|_1=r,\ P\text{ has one-positions }
0=p_0<\cdots<p_{r-1},\ p_t\le m_t
\right\},\\
\mathcal S_{j,r}^{\mathrm{can}}
&:=\left\{
V\in\{0,1\}^{n-j}:
|V|_1=u-r,\ V\text{ has relative one-positions }
q_0<\cdots<q_{u-r-1},\
j+q_s\le m_{r+s}
\right\}.
\end{aligned}
\tag{XRS-R22.2}
```

An empty one-position list makes the corresponding inequalities vacuous;
$\mathcal P_{j,0}^{\mathrm{can}}:=\varnothing$. Then the canonical legal
word set factors exactly as

```math
\boxed{
\operatorname{CanWord}_{u,z}
=
\bigsqcup_{r=1}^{u}
\mathcal P_{j,r}^{\mathrm{can}}
\mathcal S_{j,r}^{\mathrm{can}}.}
\tag{XRS-R22.3}
```

Here juxtaposition of word sets denotes all concatenations $PV$.

Thus, at fixed $j$, the canonical cut type

```math
\boxed{\tau_j(P):=|P|_1}
\tag{XRS-R22.4}
```

is lossless for legal continuation. Within one nonempty type, every prefix
has the same continuation row, namely the indicator of
$\mathcal S_{j,r}^{\mathrm{can}}$.

For $P\in\mathcal P_{j,r}^{\mathrm{can}}$ and
$V\in\mathcal S_{j,r}^{\mathrm{can}}$, define

```math
\alpha_{j,r}(P):=[3^{u-r}\rho(P)]_D,
\qquad
\beta_j(V):=[2^j\rho(V)]_D.
\tag{XRS-R22.5}
```

The prefix anchor has the non-enumerative local recurrence

```math
\boxed{
\begin{aligned}
\alpha_{j+1,r}(P0)
&=\alpha_{j,r}(P),\\
\alpha_{j+1,r+1}(P1)
&=[\alpha_{j,r}(P)+2^j3^{u-r-1}]_D.
\end{aligned}}
\tag{XRS-R22.6}
```

Let

```math
\begin{aligned}
A_{j,r}(a)
&:=\#\{P\in\mathcal P_{j,r}^{\mathrm{can}}:
\alpha_{j,r}(P)=a\},\\
B_{j,r}(b)
&:=\#\{V\in\mathcal S_{j,r}^{\mathrm{can}}:
\beta_j(V)=b\},\\
N_{\mathrm{can},D}(\zeta)
&:=\#\{W\in\operatorname{CanWord}_{u,z}:
[\rho(W)]_D=\zeta\}.
\end{aligned}
\tag{XRS-R22.7}
```

**Bound Result.** The distinguished endpoint count has the exact cut
convolution

```math
\boxed{
N_{\mathrm{can},D}(\zeta)
=
\sum_{r=1}^{u}
\sum_{a=0}^{D-1}
A_{j,r}(a)B_{j,r}([\zeta-a]_D).}
\tag{XRS-R22.8}
```

In particular,

```math
\boxed{
\operatorname{Hit}_{u,z}(D)
=N_{\mathrm{can},D}(0),
\qquad
N_{\rho,D}^{\mathrm{root}}(0)
=nN_{\mathrm{can},D}(0).}
\tag{XRS-R22.9}
```

For the canonical IA-14 complexity objects, put

```math
\mathcal A_{j,r}:=\{a:A_{j,r}(a)>0\},
\qquad
\mathcal B_{j,r}:=\{b:B_{j,r}(b)>0\}.
\tag{XRS-R22.10}
```

Over nonempty types one has

```math
\boxed{
\operatorname{LangComp}(n,u)=0,
\qquad
\operatorname{AnchorAmb}(n,u)
=\operatorname{JointComp}(n,u)
=\max_{j,r}\log_2|\mathcal A_{j,r}|.}
\tag{XRS-R22.11}
```

For a target representative $\zeta$, the number of distinct target-relation
rows at $(j,r)$ is exactly

```math
\boxed{
|\mathcal A_{j,r}\cap(\zeta-\mathcal B_{j,r})|
+
\mathbf1_{\{\mathcal A_{j,r}\not\subseteq
\zeta-\mathcal B_{j,r}\}},}
\tag{XRS-R22.12}
```

where
$\zeta-\mathcal B_{j,r}:=\{[\zeta-b]_D:b\in\mathcal B_{j,r}\}$.

**Proof.** `IA-R2.10` and `IA-R2.18` identify a canonical legal word by its
one-positions and give

```math
p_t=t+\sum_{i<t}g_i
\le t+\left\lfloor\frac{tz}{u}\right\rfloor
=m_t.
```

Conversely, these inequalities reconstruct a nonnegative maximum-rooted gap
word. If $W=PV$ and $|P|_1=r$, the one-positions before the cut are those of
$P$, while every later position is $j+q_s$ with global one-index $r+s$.
The two independent families of inequalities in (XRS-R22.2) are therefore
necessary and sufficient for $PV$ to be canonical legal. This proves the
Cartesian factorization (XRS-R22.3), including the continuation statement.

The affine concatenation identity gives

```math
[\rho(PV)]_D
=[\alpha_{j,r}(P)+\beta_j(V)]_D.
\tag{XRS-R22.13}
```

Appending zero leaves $\rho(P)$ unchanged, while appending one replaces it
by $3\rho(P)+2^j$; multiplication by the appropriate remaining power of
three proves (XRS-R22.6). Counting (XRS-R22.13) over the disjoint products
proves (XRS-R22.8), and `RWZ-R24` gives (XRS-R22.9).

Within a type the legal-incidence row is constant, so the translation-
reduced language complexity is zero and the joint classes are exactly the
anchor classes. At fixed $\zeta$, the target row attached to anchor $a$ is
$\beta_j^{-1}([\zeta-a]_D)$. Distinct nonempty fibers are disjoint, while
all missing fibers give the same empty row. This proves
(XRS-R22.11)--(XRS-R22.12). $\square$

## XRS-R23. Exact Target-State Reconstruction Firewall

**Status: Proved for arbitrary binary blocks and integer endpoint states.
The cyclic statement applies to positive integral full-$D$ zeros in the
positive coprime common context. No nonexistence claim is made.**

Let $B$ have length $m$, weight $k$, and affine endpoint states
$T_B(y)=y'$. Then

```math
\boxed{\rho(B)=2^my'-3^ky.}
\tag{XRS-R23.1}
```

**Bound Result.** For fixed $(m,k,y,y')$, at most one binary block $B$
satisfies $T_B(y)=y'$.

For a full word $W$, integer target $x$, prefix $P_j$, prefix weight $r_j$,
and displacement $d_j:=T_{P_j}(x)-x$, one has

```math
\boxed{
\rho(P_j)
=2^j(x+d_j)-3^{r_j}x
=2^jd_j+x(2^j-3^{r_j}).}
\tag{XRS-R23.2}
```

Consequently, on fixed $(x,j,r_j)$ the displacement $d_j$ determines the
entire prefix $P_j$. More generally, exact endpoint states and the
length/weight signature determine every block between two seams.

For a positive integral zero put $y_j:=x+d_j$. Its complete displacement
field is equivalently characterized by

```math
\boxed{
\begin{gathered}
y_0=y_n=x>0,
\qquad b_j:=[y_j]_2\in\{0,1\},\\
2y_{j+1}=3^{b_j}y_j+b_j
\quad(0\le j<n),
\qquad
\sum_{j=0}^{n-1}b_j=u.
\end{gathered}}
\tag{XRS-R23.3}
```

The word is $W=b_0\cdots b_{n-1}$. It is the canonical legal root exactly
when its one-positions satisfy (XRS-R22.1).

**Proof.** The definition
$T_B(y)=(3^ky+\rho(B))/2^m$ proves (XRS-R23.1). The fixed-length,
fixed-weight numerator map is injective by `XRS-R20d`; hence its value in
(XRS-R23.1) determines at most one block. Equation (XRS-R23.2) is the same
identity for a prefix endpoint $x+d_j$.

For an integral branch step, $T_0(y_j)$ is integral exactly when $y_j$ is
even, whereas $T_1(y_j)$ is integral exactly when $y_j$ is odd. Thus the
state fixes $b_j=[y_j]_2$, and the displayed recurrence is necessary.
Conversely, (XRS-R23.3) constructs a positive integral closed orbit with
the displayed word and weight. Composing the steps gives

```math
2^nx=3^ux+\rho(W),
```

so $\rho(W)=xD$. The final canonical-root assertion is `XRS-R22.1`.
$\square$

**Discussion.** Exact displacements or exact seam endpoint states are
information-complete once signatures are retained. They are not a smaller
multiseam obstruction. A nontrivial continuation must derive a coercive
inequality or rigidity theorem from this field, or define a genuinely lossy
summary together with a closure bridge.

## XRS-R24. Cut-Correlation Invariance And Target-Phase Firewall

**Status: Proved in the positive coprime common context for every physical
cut. The translation clause below is an ambient cyclic-array theorem; it does
not assert that translated suffix arrays are canonically realizable.**

For $1\le j<n$, define the exact cut correlation

```math
\operatorname{CutCorr}_j(\zeta)
:=\sum_{r=1}^{u}\sum_{a=0}^{D-1}
A_{j,r}(a)B_{j,r}([\zeta-a]_D)
\qquad(\zeta\in\mathbb Z/D\mathbb Z).
\tag{XRS-R24.1}
```

**Bound Result.** Every cut gives the same complete endpoint-count function:

```math
\boxed{
\operatorname{CutCorr}_j(\zeta)=N_{\mathrm{can},D}(\zeta),
\qquad
\operatorname{CutCorr}_j=\operatorname{CutCorr}_k
\quad(1\le j,k<n).}
\tag{XRS-R24.2}
```

At the distinguished target,

```math
\boxed{
N_{\rho,D}^{\mathrm{root}}(0)<n
\iff N_{\rho,D}^{\mathrm{root}}(0)=0
\iff \operatorname{Hit}_{u,z}(D)=0
\iff \operatorname{CutCorr}_j(0)=0
\iff
\forall 1\le r\le u,\quad
\forall P\in\mathcal P_{j,r}^{\mathrm{can}},\quad
\forall V\in\mathcal S_{j,r}^{\mathrm{can}},\quad
[\alpha_{j,r}(P)+\beta_j(V)]_D\ne0,}
\tag{XRS-R24.3}
```

The equivalence holds at any one cut and hence at every cut. In the canonical
type $\tau_j(P)=r$, define

```math
\operatorname{TgtComp}_{\zeta}(n,u)
:=\max_{\substack{1\le j<n,\ 1\le r\le u\\
\mathcal P_{j,r}^{\mathrm{can}}\ne\varnothing}}
\log_2\left|
\left\{
\left\{V\in\mathcal S_{j,r}^{\mathrm{can}}:
[\alpha_{j,r}(P)+\beta_j(V)]_D=\zeta\right\}:
P\in\mathcal P_{j,r}^{\mathrm{can}}
\right\}
\right|.
\tag{XRS-R24.3a}
```

On every zero-free row all $\zeta=0$ target-relation rows are empty and

```math
\boxed{
\operatorname{Hit}_{u,z}(D)=0
\Longrightarrow
\operatorname{TgtComp}_{0}(n,u)=0.}
\tag{XRS-R24.4}
```

The converse in (XRS-R24.4) is not asserted; complexity counts distinct
rows, whereas (XRS-R24.3) tests whether any row is nonempty.

The following gives the exact loss from forgetting absolute target phase.
Let $G_D:=\mathbb Z/D\mathbb Z$, let
$f,g:G_D\to\mathbb R_{\ge0}$ be nonzero, and put

```math
(f*g)(\zeta):=\sum_{a\in G_D}f(a)g(\zeta-a),
\qquad
g_\ell(b):=g(b-\ell)
\quad(\ell\in G_D).
\tag{XRS-R24.4a}
```

Then

```math
\boxed{
(f*g_\ell)(0)=(f*g)(-\ell),
\qquad
\sum_{\zeta\in G_D}(f*g)(\zeta)
=\left(\sum_{a}f(a)\right)\left(\sum_{b}g(b)\right)>0.}
\tag{XRS-R24.5}
```

Consequently,

```math
(f*g)(0)=0
\Longrightarrow
\exists \ell\in G_D:\ (f*g_\ell)(0)>0,
\tag{XRS-R24.6}
```

although $g$ and $g_\ell$ have identical support size, value multiset, power
sums, normalized Shannon entropy, and Fourier magnitudes. For integer count
arrays, the value multiset is the fiber-size multiset of `EIS-R3`. Thus
separate translation-invariant summaries of the two factors cannot certify a
labeled zero correlation over the ambient translation orbit.

For nonzero $f,g$ put
$-\operatorname{supp}g:=\{-b:b\in\operatorname{supp}g\}$. Then

```math
\boxed{
(f*g)(0)>0
\iff
\operatorname{supp}f\cap(-\operatorname{supp}g)\ne\varnothing.}
\tag{XRS-R24.7}
```

Hence

```math
|\operatorname{supp}f|+|\operatorname{supp}g|>D
\Longrightarrow
(f*g)(0)>0,
\tag{XRS-R24.8}
```

while for every pair of positive cardinalities whose sum is at most $D$,
ambient supports of those same cardinalities can be chosen either to meet or
to avoid at zero. Support cardinalities alone can therefore force a hit, but
cannot force exclusion.

Finally, put $\omega:=e^{2\pi i/D}$ and
$\widehat f(k):=\sum_{a\in G_D}f(a)\omega^{-ka}$. Fourier inversion gives

```math
\boxed{
\operatorname{CutCorr}_j(0)
=\frac1D\sum_{r=1}^{u}\sum_{k=0}^{D-1}
\widehat A_{j,r}(k)\widehat B_{j,r}(k),}
\tag{XRS-R24.9}
```

whose principal-character contribution is

```math
\frac1D\sum_{r=1}^{u}
|\mathcal P_{j,r}^{\mathrm{can}}|
|\mathcal S_{j,r}^{\mathrm{can}}|
=\frac{|\operatorname{CanWord}_{u,z}|}{D}>0.
\tag{XRS-R24.10}
```

Therefore exact zero requires the phase-sensitive cancellation

```math
\boxed{
\sum_{r=1}^{u}\sum_{k=1}^{D-1}
\widehat A_{j,r}(k)\widehat B_{j,r}(k)
=-|\operatorname{CanWord}_{u,z}|.}
\tag{XRS-R24.11}
```

**Proof.** Equation (XRS-R24.2) is (XRS-R22.8) at each cut. A summand in
(XRS-R24.1) is positive exactly when some canonical concatenation $PV$ has
endpoint residue $\zeta$, proving (XRS-R24.3)--(XRS-R24.4).

Substitution of $g_\ell$ proves the first identity in (XRS-R24.5); summing the
convolution proves the second. If its value at zero vanishes, its positive
total supplies a nonzero value at some target, and an appropriate shift
moves that value to zero. Translation preserves the listed summaries by
`EIS-R3`, proving (XRS-R24.6).

Nonnegativity proves (XRS-R24.7), and the pigeonhole principle proves
(XRS-R24.8). When the two support sizes sum to at most $D$, place one support
and the negative of the other either disjointly or with one common element;
this proves the cardinality boundary. Standard Fourier inversion for cyclic
convolution gives (XRS-R24.9). At $k=0$ the two Fourier coefficients are the
corresponding set cardinalities, and (XRS-R22.3) gives (XRS-R24.10).
Subtracting the principal term from $\operatorname{CutCorr}_j(0)=0$ proves
(XRS-R24.11).
$\square$

**Discussion.** Because the rooted count is an integer multiple of $n$, the
D1 projector inequality $N_{\rho,D}^{\mathrm{root}}(0)<n$ is exactly the
desired emptiness statement, not a weaker quantitative regime. Recutting,
evaluating the same scalar at several cuts, or measuring
$\operatorname{TgtComp}_0$ only on known zero-free rows can return only an
exact reformulation or an empty relation. The surviving D1 content is an
independently derived absolute-phase theorem for the actual canonical arrays:
for example, typewise support separation, a strict integer correlation bound
$\operatorname{CutCorr}_j(0)<1$, or a contradiction/descent from any aligned
anchor--suffix pair. Cross-cut structure can still matter only if it controls
those internal absolute phases rather than rereading the invariant scalars
$\operatorname{CutCorr}_j(0)$.

## XRS-R25. Localized Canonical Alignment Exclusion

**Status: Proved on the displayed first-surviving strict upper-record row for
every physical cut and canonical cut type. This excludes one exactly
delimited localized family; it does not prove full typewise support
separation or row exclusion.**

Use the mechanical word $w_{\mathrm{mech}}$, physical edit set, and edit span
from `RWZ-R31`. On the displayed row put

```math
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),\\
s_{\mathrm{abs}}
:=n-2(z+24)
=u-z-48
=57{,}079{,}295{,}959.
\end{gathered}
\tag{XRS-R25.1}
```

**Bound Result.** For every physical cut $1\le j<n$, every canonical type
$1\le r\le u$, and every
$P\in\mathcal P_{j,r}^{\mathrm{can}}$,
$V\in\mathcal S_{j,r}^{\mathrm{can}}$,

```math
\boxed{
[\alpha_{j,r}(P)+\beta_j(V)]_D=0
\Longrightarrow
\operatorname{EditSpan}_{\mathrm{mech}}(PV)
\ge s_{\mathrm{abs}}.}
\tag{XRS-R25.2}
```

Equivalently,

```math
\boxed{
\operatorname{EditSpan}_{\mathrm{mech}}(PV)
<57{,}079{,}295{,}959
\Longrightarrow
[\alpha_{j,r}(P)+\beta_j(V)]_D\ne0.}
\tag{XRS-R25.3}
```

**Proof.** `XRS-R22.13` gives

```math
[\rho(PV)]_D
=[\alpha_{j,r}(P)+\beta_j(V)]_D.
```

Every such concatenation has length $n$ and weight $u$. Alignment therefore
makes $T_{PV}=\operatorname{id}\pmod D$, because
$2^n\equiv3^u\pmod D$ and both are units modulo $D$. Now apply
`RWZ-R31.5`. $\square$

### XRS-R25a. No Short Cut-Local Seam Repair

Fix $a,b\in\mathbb Z_{\ge0}$ with $a\le j$ and $b\le n-j$. Suppose $P$
agrees with $w_{\mathrm{mech}}[0:j]$ outside its last $a$ positions and $V$
agrees with $w_{\mathrm{mech}}[j:n]$ outside its first $b$ positions. Then

```math
\operatorname{Edit}_{\mathrm{mech}}(PV)
\subseteq\{j-a,\ldots,j+b-1\}
\pmod n,
```

**Bound Result.** Under these hypotheses, (XRS-R25.3) gives

```math
\boxed{
a+b<57{,}079{,}295{,}959
\Longrightarrow
[\alpha_{j,r}(P)+\beta_j(V)]_D\ne0.}
\tag{XRS-R25.4}
```

**Discussion.** The repair inside the cut-crossing interval may be
arbitrarily complicated. The theorem charges only its physical span and
retains the labeled target phase. Prefix and suffix edits distributed through
two or more separated bands remain uncontrolled; `RWZ-R31` shows why the
same factor-counting argument is already vacuous for two bands at length
$z+24$.

## XRS-R26. Absolute-Phase Path Transversal And Transport Cover

**Status: Proved for arbitrary maximal-factor words on every positive
coprime row; the aligned-pair, transport-cover, and numerical consequences
are proved on the displayed first-surviving strict upper-record row. The
phase cover is necessary, not sufficient, for target alignment.**

For $E\subseteq\mathbb Z/n\mathbb Z$ and $1\le\ell<n$, define

```math
\operatorname{Sh}_\ell(E)
:=
\left\{s:
\{s,s+1,\ldots,s+\ell-1\}\cap E\ne\varnothing
\right\},
\tag{XRS-R26.1}
```

and, for $W\in\{0,1\}^n$,

```math
\operatorname{Clean}_\ell(W)
:=
\mathbb Z/n\mathbb Z
\setminus
\operatorname{Sh}_\ell
\left(\operatorname{Edit}_{\mathrm{mech}}(W)\right).
\tag{XRS-R26.2}
```

All intervals in this result are cyclic unless explicitly called ordinary.

### XRS-R26a. Pathwise Partial Transversal

**Bound Result.**

Let $W\in\{0,1\}^n$ satisfy
$p_W^{\mathrm{cyc}}(\ell)=n$. Then

```math
\boxed{
|\mathcal C\cap\operatorname{Clean}_\ell(W)|\le1
\qquad
\left(
\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})
\right).}
\tag{XRS-R26.3}
```

Equivalently,

```math
\boxed{
\left|
\mathcal C\cap
\operatorname{Sh}_\ell
\left(\operatorname{Edit}_{\mathrm{mech}}(W)\right)
\right|
\ge|\mathcal C|-1.}
\tag{XRS-R26.4}
```

On the displayed row, put $\ell_0=z+24$. For every physical cut
$1\le j<n$, every canonical type $1\le r\le u$, and every
$P\in\mathcal P_{j,r}^{\mathrm{can}}$,
$V\in\mathcal S_{j,r}^{\mathrm{can}}$,

```math
\boxed{
[\alpha_{j,r}(P)+\beta_j(V)]_D=0
\Longrightarrow
|\mathcal C\cap\operatorname{Clean}_{\ell_0}(PV)|\le1
\quad
\left(
\mathcal C\in\pi_0
(\mathcal G_{\ell_0}^{\mathrm{mech}})
\right).}
\tag{XRS-R26.5}
```

**Proof.** At a clean start, the factor of $W$ equals the mechanical factor
at the same start. Two clean starts in one component therefore give equal
factors by `RWZ-R32.6`, contradicting
$p_W^{\mathrm{cyc}}(\ell)=n$. This proves (XRS-R26.3)--(XRS-R26.4).
For (XRS-R26.5), `XRS-R22.13` turns the displayed alignment into an affine
identity and `RWZ-R20.4` gives
$p_{PV}^{\mathrm{cyc}}(\ell_0)=n$. $\square$

### XRS-R26b. Multi-Band Cardinal Projection

Suppose the edit set is nonempty and its complementary clean gaps have
cyclic cardinalities $g_1,\ldots,g_b$. Then

```math
|\operatorname{Clean}_\ell(W)|
=\sum_{i=1}^b(g_i-\ell+1)_+.
\tag{XRS-R26.6}
```

Indeed a clean gap of $g_i$ consecutive unchanged bits contains exactly
$(g_i-\ell+1)_+$ starts of length-$\ell$ windows lying wholly inside that
gap.

**Bound Result.** Every displayed-row aligned canonical pair satisfies

```math
\boxed{
\sum_{i=1}^b(g_i-\ell_0+1)_+
\le\ell_0+1.}
\tag{XRS-R26.7}
```

The pathwise statement (XRS-R26.5) is strictly stronger: the clean starts
must form a partial transversal of the anchored components, not merely have
cardinality at most $\ell_0+1$. The zero-edit case is separate and cannot be
aligned because `RWZ-R31.2` gives only $\ell_0+1<n$ factors.

### XRS-R26c. Legal Transport Bands

**Bound Result.**

Let $L\ne0$ be a legal bridge and write its temporal support as maximal
ordinary intervals

```math
\{t:L_t>0\}
=[a_1,b_1]\sqcup\cdots\sqcup[a_c,b_c].
\tag{XRS-R26.8}
```

For $s_i:=b_i-a_i+1$, define the ordinary physical interval

```math
\mathcal J_i^{\mathrm{tr}}(L)
:=[m_{a_i}-1,m_{b_i}].
\tag{XRS-R26.9}
```

Then

```math
\boxed{
L_{a_i}=a_{a_i-1}=1,
\qquad
p_t=m_t-L_t,}
\tag{XRS-R26.10}
```

```math
\boxed{
\operatorname{Edit}_{\mathrm{mech}}(w(L))
\subseteq
\bigsqcup_{i=1}^c\mathcal J_i^{\mathrm{tr}}(L),}
\tag{XRS-R26.11}
```

and both endpoints of every $\mathcal J_i^{\mathrm{tr}}(L)$ are genuine
edits. The transport bands are pairwise disjoint and consecutive bands have
at least one unchanged physical position between them. Moreover,

```math
\boxed{
|\mathcal J_i^{\mathrm{tr}}(L)|
=m_{b_i}-m_{a_i}+2
=s_i+1+U_{b_i}-U_{a_i},}
\tag{XRS-R26.12}
```

so

```math
s_i+1\le|\mathcal J_i^{\mathrm{tr}}(L)|\le2s_i,
\qquad
\sum_{i=1}^c|\mathcal J_i^{\mathrm{tr}}(L)|\le2\sigma(L).
\tag{XRS-R26.13}
```

**Proof.** At a support entrance,
$0=L_{a_i-1}<L_{a_i}\le a_{a_i-1}\le1$, proving the first identity in
(XRS-R26.10); the second is `RWZ-R31.7`. Both actual and mechanical
one-position arrays are strictly increasing. Hence every moved original and
new one-position from the $i$th component lies between $m_{a_i}-1$ and
$m_{b_i}$, while positions indexed outside the support agree.

The entrance position $m_{a_i}-1=p_{a_i}$ is mechanically zero because
$a_{a_i-1}=1$. No actual one occupies the mechanical one-position $m_{b_i}$,
so both endpoints are genuine edits. For consecutive support components,
$a_{i+1}\ge b_i+2$ and $a_{a_{i+1}-1}=1$, giving
$(m_{a_{i+1}}-1)-m_{b_i}\ge2$. Finally, $m_t=t+U_t$ proves
(XRS-R26.12), and $0\le U_{b_i}-U_{a_i}\le s_i-1$ proves
(XRS-R26.13). $\square$

### XRS-R26d. Proper-Loss Central Band Defect

Define

```math
\mathcal A_\ell^{\mathrm{tr}}(L)
:=
\bigcup_{i=1}^c
\operatorname{Sh}_\ell(\mathcal J_i^{\mathrm{tr}}(L))
=
\bigcup_{i=1}^c
\left\{
[s]_n:m_{a_i}-\ell\le s\le m_{b_i}
\right\},
\tag{XRS-R26.14}
```

and

```math
\operatorname{CentBandDef}_\ell(L)
:=
\sum_{\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})}
\left(
|\mathcal C\setminus\mathcal A_\ell^{\mathrm{tr}}(L)|-1
\right)_+.
\tag{XRS-R26.15}
```

The statistic retains the rooted physical phases of the support-component
endpoints but discards the interior heights, exact edits, internal
cancellations, and all orbit states.

**Bound Result.**

On the displayed row,

```math
\boxed{
\operatorname{CentBandDef}_{\ell_0}(L)>0
\Longrightarrow
D\nmid\rho(w(L)).}
\tag{XRS-R26.16}
```

Equivalently, every aligned legal bridge satisfies

```math
\boxed{
|\mathcal C\setminus\mathcal A_{\ell_0}^{\mathrm{tr}}(L)|\le1
\qquad
\left(
\mathcal C\in\pi_0
(\mathcal G_{\ell_0}^{\mathrm{mech}})
\right).}
\tag{XRS-R26.17}
```

**Proof.** By (XRS-R26.11), every start outside
$\mathcal A_\ell^{\mathrm{tr}}(L)$ is clean. A positive summand in
(XRS-R26.15) therefore gives two clean starts in one mechanical path, so
(XRS-R26.3) excludes maximal factor complexity. On the displayed row,
$D\mid\rho(w(L))$ would give an affine identity and hence maximal complexity
by `RWZ-R20.4`, proving (XRS-R26.16)--(XRS-R26.17). $\square$

**Bound Result.** Using `RWZ-R33.4` and the union bound in
(XRS-R26.14), every displayed-row aligned legal bridge satisfies

```math
\boxed{
|\mathcal A_{\ell_0}^{\mathrm{tr}}(L)|
\ge u-25,}
\tag{XRS-R26.18}
```

```math
\boxed{
2\sigma(L)+c(z+23)\ge u-25.}
\tag{XRS-R26.19}
```

In particular,

```math
\boxed{
c=1
\Longrightarrow
\sigma(L)\ge28{,}539{,}647{,}980.}
\tag{XRS-R26.20}
```

Also

```math
\operatorname{rise}(L)
\ge\operatorname{ht}(L)+c-1,
\qquad
c\le\operatorname{rise}(L)-\operatorname{ht}(L)+1.
\tag{XRS-R26.21}
```

Consequently, the support--height family

```math
\boxed{
2\sigma(L)
+\left(
\operatorname{rise}(L)-\operatorname{ht}(L)+1
\right)(z+23)
<u-25
\Longrightarrow
D\nmid\rho(w(L))}
\tag{XRS-R26.22}
```

is zero-free on the displayed row.

**Proof.** Equation (XRS-R26.17) leaves at most one uncovered vertex in each
of the $\ell_0+1$ paths, proving (XRS-R26.18). Each band shadow has size at
most $|\mathcal J_i^{\mathrm{tr}}(L)|+\ell_0-1$; apply
(XRS-R26.13) and $\ell_0-1=z+23$ to obtain (XRS-R26.19). Equation
(XRS-R26.20) is its integral specialization at $c=1$. Each support component
must rise from zero to its positive maximum, so the sum of those maxima is at
most $\operatorname{rise}(L)$ and at least
$\operatorname{ht}(L)+c-1$. This proves (XRS-R26.21), and substitution into
the contrapositive of (XRS-R26.19) proves (XRS-R26.22). $\square$

### XRS-R26e. Exact Two-Band Strictness Witness

**Bound Result.**

On the displayed row put

```math
p:=61{,}407{,}470{,}770,
\qquad
q:=130{,}171{,}493{,}426,
\qquad
L:=e_p+e_q.
\tag{XRS-R26.23}
```

Then $a_{p-1}=a_{q-1}=1$, so $L$ is legal, and

```math
\operatorname{Edit}_{\mathrm{mech}}(w(L))
=
\{97{,}328{,}538{,}433,97{,}328{,}538{,}434,
206{,}316{,}935{,}742,206{,}316{,}935{,}743\}.
\tag{XRS-R26.24}
```

The factors rooted at $1$ and
$1+\operatorname{Shift}_{\mathrm{mech}}(n,u)$ are clean and equal, whence

```math
\boxed{D\nmid\rho(w(L)).}
\tag{XRS-R26.25}
```

At the same time,

```math
\boxed{
\operatorname{EditSpan}_{\mathrm{mech}}(w(L))
=108{,}988{,}397{,}310
>\ell_0
>57{,}079{,}295{,}959.}
\tag{XRS-R26.26}
```

Thus `XRS-R26` excludes a legal two-band word outside the edit-span family of
`XRS-R25`.

**Proof.** Exact floor arithmetic gives

```math
\begin{array}{c|ccc|c}
t&U_{t-1}&U_t&a_{t-1}&m_t\\ \hline
p&35{,}921{,}067{,}663&35{,}921{,}067{,}664&1
&97{,}328{,}538{,}434\\
q&76{,}145{,}442{,}316&76{,}145{,}442{,}317&1
&206{,}316{,}935{,}743.
\end{array}
```

Thus the two singleton components are legal, and `RWZ-R31.7` gives exactly
the adjacent edit pairs in (XRS-R26.24). They avoid both length-$\ell_0$
windows rooted at $1$ and
$1+\operatorname{Shift}_{\mathrm{mech}}(n,u)$. Since
$1\notin\mathcal B_{\ell_0}^{\mathrm{mech}}$, `RWZ-R32.5` makes the two
clean factors equal. Hence $p_{w(L)}^{\mathrm{cyc}}(\ell_0)<n$, which is
incompatible with $D\mid\rho(w(L))$ by `RWZ-R20.4`. The shorter of the two
cyclic intervals containing the four displayed edit positions has cardinality
$108{,}988{,}397{,}310$, proving (XRS-R26.26). $\square$

**Discussion.** The full path cover remains only a necessary condition.
Support size, height, rise, and the Knight-ordered plateau count do not
currently determine the physical transport endpoints. No theorem here forces
every cycle-facing bridge to violate (XRS-R26.17), estimates the surviving
target correlation, rules out its nonprincipal Fourier cancellation, or
produces a legal child or positive descent.


## Consequences And Exact Open Boundary

The verified cross-row spine is

```math
\text{shared determinant divisor}
\Longleftrightarrow
\text{row-determinant divisibility by a Knight order},
```

together with exact prime-power depth, power-automorphic local-unit transport,
small-row-determinant torsion separation, rigidity of the simplest scalar or
affine transport classes, and the legal-core dichotomy

```math
\text{local inherited zero: infinitely transportable},
\qquad
\text{fixed full zero: only finitely repeatable}.
```

On a determinant-one Farey child, the scaled orbit is strictly ordered in
Knight rank, its determinant-one gap vector is the existing dense repayment,
and closure selects a positive odd seam defect satisfying a two-parent
Smith-normal-form system. On the first surviving record row, this defect is
the same least positive integer in the two coprime parent moduli; the
reconstruction remains exactly equivalent to child closure. Contiguous
temporal blocks additionally admit the exact boundary-height attainable
channels of `XRS-R19`; this is a sufficient dynamic state, not a proof that
all Farey seam geometries are one-dimensional temporal cuts.

This file does **not** prove:

1. that the two Farey-parent least residues cannot match on a legal profile;
2. that the parity-illegal seam completion can be repaired by a legal parent
   completion preserving the defect;
3. a closure-driven uniform bound on Farey seam height or state contraction;
4. a primitive-divisor, order-growth, or recurrence-gcd mechanism for the
   eventual cofactor failure;
5. full displayed-row exclusion, a strict total-correlation bound, or descent
   for the canonical arrays of `XRS-R22`; `XRS-R26` gives an exact anchored
   path-cover condition for arbitrarily many edit bands, but does not prove
   that every cycle-facing legal bridge violates that condition, while
   `XRS-R24` shows that recutting and translation-blind summaries cannot
   supply the missing global step;
6. a coercive consequence or closure-sufficient lossy quotient of the
   information-complete displacement state in `XRS-R23`;
7. that one cycle transports to any second cycle; or
8. positive-cycle exclusion.

## Source Map

| Result | Received keys and repository dependencies |
|---|---|
| XRS-R1 | `FS-1`--`FS-2`; canonical Knight unit `SDP-R3.1`; direct order and prime-power proof |
| XRS-R1a | `FR-2`; direct cross-power elimination; XRS-R1 in the primitive subdomain |
| XRS-R2 | `FS-3`; XRS-R1.2 and the canonical Knight-unit uniqueness calculation |
| XRS-R3 | `FR-3`; established affine word/$\rho$ concatenation convention used by `CRF-R28`; free-monoid induction |
| XRS-R4 | `FR-4`; additive monoid classification, `SDP-R18f` cell weights, and unique factorization |
| XRS-R5 | `FS-12`; binary and ternary LTE with the displayed small-exponent boundary |
| XRS-R7 | `FS-5`; XRS-R1--XRS-R2, XRS-R6, and fixed-polynomial evaluation |
| XRS-R8 | `FS-7`; semimodule Apéry coordinates, `AOP-R7.2`, and unit-free `IA-R8.0` |
| XRS-R9 | `FS-6`, `FS-8`; XRS-R7--XRS-R8 and exact integer cofactor divisibility |
| XRS-R10 | `FS-10`; resultant Bézout identities, reciprocal Eisenstein irreducibility, and fixed-root expansion; overlap with `TB-R5` |
| XRS-R11 | `FS-11`; XRS-R6--XRS-R7 and the exact two-root recurrence calculation |
| XRS-R12 | `FR-5`--`FR-6`; determinant-one phase arithmetic, positivity of complementary affine sources, and the `IA-R3.35` scaled-orbit/repayment identity |
| XRS-R13 | `FR-7`; XRS-R12 wrap inequality, exact prefix/suffix affine equations, and the $2\times2$ Smith calculation |
| XRS-R14 | `FR-8`; positivity of the two block numerators and the determinant identity XRS-C.4 |
| XRS-R15 | `FR-9`; XRS-R13--XRS-R14, scalar least-residue conventions, and XRS-R1a parent coprimality |
| XRS-R16 | `FR-10`--`FR-11`; `CCA-R9`--`CCA-R11`, high-precision parent-error evaluation with conservative outward rounding, the exact seam completion identity, and the maximal legal bridge |
| XRS-R17 | `FR-12`; XRS-R13--XRS-R16 and the standard fixed-word endpoint criterion; overlap boundary with `APS-R23` |
| XRS-R18 | 2026-08-17 Direction-11 theory return; fixed-ray Knight evaluation, rational-root span bound, and flat-core coverage identity |
| XRS-R19 | 2026-08-23 hard-edge return; local bridge legality, affine numerator concatenation, and exact boundary-height channel composition |
| XRS-R20 | 2026-08-24 post-returns theory synthesis; affine defect concatenation, coprime seam divisibility, parity reconstruction, and `XRS-R19` |
| XRS-R21 | 2026-08-24 local proof attempt; `XRS-R19` two-phase legality, $2^6\equiv1\pmod9$, and exact `XRS-R20b` backward traces |
| XRS-R22 | 2026-08-25 IA-14 local theory round; `IA-R2.10`, `IA-R2.18`, affine numerator concatenation, and `RWZ-R24` |
| XRS-R23 | 2026-08-25 IA-14 local theory round; affine block evaluation, `XRS-R20d`, and `XRS-R22` canonical-root criterion |
| XRS-R24 | 2026-08-25 D1 theoretical boundary round; `XRS-R22`, `EIS-R3`, cyclic convolution, support intersection, and finite Fourier inversion |
| XRS-R25 | 2026-08-26 IA-14.1 absolute-phase return and verification audit; `XRS-R22` affine concatenation and `RWZ-R31` mechanical edit-span dispersion |
| XRS-R26 | [2026-08-26 IA-14.1 phase-graph return audit](../IA14.1-phase-graph-audit.md); `RWZ-R20`, `RWZ-R32`--`RWZ-R33`, `XRS-R22`, and legal-bridge displacement coordinates |

No external literature is newly imported by XRS-R1--XRS-R26.
