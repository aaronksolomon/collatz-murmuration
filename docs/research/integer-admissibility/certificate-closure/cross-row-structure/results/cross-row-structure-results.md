# Cross-Row Structure Results

Date: 2026-08-27; maintained through 2026-09-05

Status: active standalone arithmetic, legal-core transport, coupled Farey
defect, target-cut, target-phase, determinant-factor lift, mixed-radix
endpoint, and carrier-width results layer; no positive-cycle exclusion claimed

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. It records the verified arithmetic skeleton extracted from the
cross-row theory returns and the fixed-ray refinement from the Direction 11
return. Chronology and proposals remain in the
[`work ledger`](../work/cross-row-structure-work.md); claim-level verification and
notation repairs are in the
[`Group B arithmetic audit`](../archive/audits/XRS-arithmetic-audit.md) and
[`Group C legal-core audit`](../archive/audits/XRS-core-transport-audit.md), and
[`Group D Farey-defect audit`](../archive/audits/XRS-farey-defect-audit.md). The fixed-ray
claim and notation audit is
[`IA11-return-audit.md`](../../endpoint-image-tractability/archive/audits/IA11-return-audit.md),
and the one-seam trace audit is
[`IA-post-returns-theory-audit.md`](../../../archive/intake-through-2026-09-09/IA-post-returns-theory-audit.md). The
post-`SG` theorem additions are checked in the
[`IA 14.5 theory-spike audit`](../../../archive/intake-through-2026-09-09/IA14.5-spike-audit.md). The quotient-state
and prime adaptive-homomorphism additions are checked in the
[`IA 16 open-return audit`](../../../archive/intake-through-2026-09-09/IA16-open-return-audit.md).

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


## XRS-R27. Fixed-Support Phase Fibers And Rigidity Boundary

**Status: Proved on every positive coprime legal row. The zero-facing
reduction is conditional on factorization through the declared carrier.**

For $1\le\ell<n$, define the rooted phase carrier and its support enrichment
by

```math
\operatorname{PhaseCov}_\ell(L)
:=
\left(
\mathcal A_\ell^{\mathrm{tr}}(L)\cap\mathcal C
\right)_{\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})},
\qquad
\operatorname{SuppPhaseCov}_\ell(L)
:=
\left(\operatorname{PhaseCov}_\ell(L),\operatorname{supp}(L)\right),
\tag{XRS-R27.1}
```

and put

```math
\operatorname{EndRes}_D(L):=[\rho(w(L))]_D,
\qquad
\operatorname{Zero}_D(L):=
\mathbf1_{\{\operatorname{EndRes}_D(L)=0\}}.
\tag{XRS-R27.2}
```

For $S\subseteq\{1,\ldots,u-1\}$ let

```math
\mathcal F_{\mathrm{supp}}(S)
:=
\{L\in\mathcal L_{u,z}:\operatorname{supp}(L)=S\},
\qquad
S=\bigsqcup_{i=1}^c[a_i,b_i].
\tag{XRS-R27.3}
```

### XRS-R27a. Exact Fiber Extremes And Connectivity

**Bound Result.**

If $\mathcal F_{\mathrm{supp}}(S)\ne\varnothing$, then its coordinatewise
minimum and maximum are

```math
\boxed{
L_S^{\min}=\mathbf1_S,
\qquad
L_{S,t}^{\max}
=
\begin{cases}
1+U_t-U_{a_i},&a_i\le t\le b_i,\\
0,&t\notin S.
\end{cases}}
\tag{XRS-R27.4}
```

Every $L\ne L_S^{\min}$ admits a support-preserving legal move
$L\mapsto L-e_t$. Consequently the graph of legal single-cell moves on
$\mathcal F_{\mathrm{supp}}(S)$ is connected. Both carriers in
(XRS-R27.1) are constant on this fiber, while every edge $L\leftrightarrow K$
satisfies

```math
\boxed{
\operatorname{EndRes}_D(L)-\operatorname{EndRes}_D(K)
\in(\mathbb Z/D\mathbb Z)^\times.}
\tag{XRS-R27.5}
```

**Proof.** At a component entrance,
$0<L_{a_i}\le L_{a_i-1}+a_{a_i-1}\le1$, so
$L_{a_i}=a_{a_i-1}=1$. The all-one profile is legal, while
$L_{t+1}\le L_t+a_t$ gives
$L_t\le1+\sum_{q=a_i}^{t-1}a_q=1+U_t-U_{a_i}$; equality throughout gives
the legal maximum. If $L\ne\mathbf1_S$, lower the last coordinate exceeding
one in one component. Its incoming inequality loosens, every later positive
coordinate is one, and the support is unchanged. Iteration proves
connectivity.

By `XRS-R26.9`, the transport bands depend only on the support endpoints,
so (XRS-R27.1) is fiber-constant. A cell move changes
$\rho(w(L))$ by $\pm4s_+(c)$. Every positive cell weight has only $2$ and
$3$ as prime factors, while $\gcd(D,6)=1$, proving (XRS-R27.5). $\square$

### XRS-R27b. Singleton Monomer--Dimer Classification

**Bound Result.**

The fiber is a singleton exactly when

```math
\boxed{
U_t=U_{a_i}
\quad(a_i\le t\le b_i),
\quad\text{equivalently}\quad
a_t=0
\quad(a_i\le t<b_i).}
\tag{XRS-R27.6}
```

Because $D>0$ implies $z/u>\log_2(3)-1>1/2$,

```math
a_t+a_{t+1}=U_{t+2}-U_t\ge1
\qquad(0\le t\le u-2).
\tag{XRS-R27.7}
```

Thus the increment word has no consecutive zeros, and

```math
\boxed{
|\mathcal F_{\mathrm{supp}}(S)|=1
\Longrightarrow
L=\mathbf1_S,
\qquad
b_i-a_i+1\in\{1,2\}.}
\tag{XRS-R27.8}
```

A dimer $[a,a+1]$ is legal precisely when
$a_{a-1}=1$ and $a_a=0$.

### XRS-R27c. Alias Or Reconstruction

On any domain defined solely by a condition on
$\operatorname{PhaseCov}_\ell$, every nonempty fixed-support fiber obeys

```math
\boxed{
\begin{cases}
|\mathcal F_{\mathrm{supp}}(S)|>1
&\Longrightarrow
\operatorname{SuppPhaseCov}_\ell
\text{ is endpoint-aliased on the fiber},\\
|\mathcal F_{\mathrm{supp}}(S)|=1
&\Longrightarrow
\operatorname{SuppPhaseCov}_\ell
\text{ reconstructs }L=\mathbf1_S.
\end{cases}}
\tag{XRS-R27.9}
```

Here endpoint-aliased means that two inputs have the same carrier and
different $\operatorname{EndRes}_D$ values. In particular, if on that domain

```math
\operatorname{Zero}_D=F\circ\operatorname{SuppPhaseCov}_\ell
\tag{XRS-R27.10}
```

for some set map $F$, then

```math
\boxed{
D\mid\rho(w(L))
\Longrightarrow
L=\mathbf1_S
\text{ with every component of }S\text{ a monomer or dimer}.}
\tag{XRS-R27.11}
```

**Proof.** The carrier condition and support are constant on the entire
fiber. If the fiber is non-singleton, its connected graph has an edge and
(XRS-R27.5) gives an alias. If (XRS-R27.10) holds, the zero predicate is
constant on that fiber; it cannot equal one because adjacent residues differ
by a unit. Hence every zero fiber is singleton, and (XRS-R27.8) applies.
$\square$

For the conditional branch (XRS-R27.11), the endpoint equation becomes

```math
\boxed{
\sum_{t\in S}2^{m_t-1}3^{u-t-1}
\equiv\rho_{\mathrm{mech}}\pmod D,
\qquad
\frac{2^{m_{t+1}-1}3^{u-t-2}}
{2^{m_t-1}3^{u-t-1}}
=\frac{2^{1+a_t}}3
\in\left\{\frac23,\frac43\right\}.}
\tag{XRS-R27.12}
```

This anchored monomer--dimer congruence is a conditional target language,
not an exclusion theorem.

## XRS-R28. Complete-Cover Legal Aliases

**Status: Proved on the displayed first-surviving strict upper-record row at
$\ell_0=z+24$. The constructions are not asserted to contain a zero.**

Here

```math
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\qquad
\ell_0=80{,}448{,}749{,}329.
\tag{XRS-R28.0}
```

### XRS-R28a. Fixed-Support Legal Cube

Put

```math
S_\star=[2,u-1],
\qquad
L^{(0)}=\mathbf1_{S_\star},
\qquad
R_\star=\{t\in\{3,\ldots,u-1\}:a_{t-1}=1\}.
\tag{XRS-R28.1}
```

Then $L^{(0)}$ is legal,

```math
\mathcal J_\star^{\mathrm{tr}}=[2,n-2],
\qquad
\mathcal A_{\ell_0}^{\mathrm{tr}}(L^{(0)})
=\mathbb Z/n\mathbb Z,
\qquad
|R_\star|=z-2.
\tag{XRS-R28.2}
```

**Bound Result.** For every $\sigma\in\{0,1\}^{R_\star}$,

```math
L^\sigma
:=L^{(0)}+\sum_{t\in R_\star}\sigma_t e_t
\in\mathcal L_{u,z},
\qquad
\operatorname{supp}(L^\sigma)=S_\star,
\tag{XRS-R28.3}
```

and

```math
\boxed{
\rho(w(L^\sigma))
=\rho(w(L^{(0)}))
-\sum_{t\in R_\star}
\sigma_t2^{m_t-2}3^{u-t-1}.}
\tag{XRS-R28.4}
```

Thus the complete carrier contains a legal cube of dimension
$z-2=80{,}448{,}749{,}303$ on which both carriers in (XRS-R27.1) are
constant and every cube edge changes $\operatorname{EndRes}_D$ by a unit.

**Proof.** Positivity gives $U_1=0$, $U_2=1$, and $a_1=1$, proving legality
of $L^{(0)}$. Equation `XRS-R26.9` gives the band in (XRS-R28.2); its
three-position complement has full length-$\ell_0$ start shadow because
$\ell_0>3$. Also
$|R_\star|=\sum_{q=2}^{u-2}a_q=z-2$. If $t\in R_\star$, raising $L_t$ to
two is legal because $a_{t-1}=1$, and it only loosens the outgoing
inequality. The added height-two cell contributes
$4s_+(c_t)=2^{m_t-2}3^{u-t-1}$, proving (XRS-R28.4). $\square$

### XRS-R28b. Rigid Monomer Aliases

**Bound Result.**

There are pairwise nonadjacent legal entrance times $t_1,t_2,t_3,p$ such
that, for

```math
S=\{t_1,t_2,t_3\},
\qquad
S'=S\cup\{p\},
\qquad
L=\mathbf1_S,
\qquad
L'=\mathbf1_{S'},
\tag{XRS-R28.5}
```

```math
\boxed{
\begin{aligned}
&\mathcal F_{\mathrm{supp}}(S)=\{L\},
\qquad
\mathcal F_{\mathrm{supp}}(S')=\{L'\},\\
&\operatorname{PhaseCov}_{\ell_0}(L)
=\operatorname{PhaseCov}_{\ell_0}(L')
=\left(\mathcal C\right)_{\mathcal C\in
\pi_0(\mathcal G_{\ell_0}^{\mathrm{mech}})},\\
&\operatorname{EndRes}_D(L')-\operatorname{EndRes}_D(L)
=-2^{m_p-1}3^{u-p-1}
\in(\mathbb Z/D\mathbb Z)^\times.
\end{aligned}}
\tag{XRS-R28.6}
```

**Proof.** By (XRS-R27.7), consecutive legal entrance times differ by at
most two. Their internal physical-center gaps are at most three. The first
entrance has $(t,m_t)=(2,3)$; the last is $t=u-1$ or $u-2$, with center
$n-2$ or $n-3$. Hence the rooted center gap is at most six. Choose centers
immediately clockwise from
$0,n/3,2n/3$. Their three cyclic gaps are at most
$\lceil n/3\rceil+6<\ell_0+1$, so the three monomer shadows, each of length
$\ell_0+1$, cover the circle. The displayed row makes these entrances
pairwise nonadjacent. Moreover,
$\sum_{q=0}^{u-2}a_q=U_{u-1}=z-1$, so a fourth entrance remains
nonadjacent to all three. Adding it preserves the complete shadow.
Equation (XRS-R27.8) gives singleton fibers, and its height-one cell changes
the endpoint by the unit in (XRS-R28.6). $\square$

### XRS-R28c. Exact Factorization Boundary

The witnesses above imply

```math
\boxed{
\operatorname{EndRes}_D
\ne F\circ\operatorname{PhaseCov}_{\ell_0},
\qquad
\operatorname{EndRes}_D
\ne F\circ\operatorname{SuppPhaseCov}_{\ell_0}}
\tag{XRS-R28.7}
```

for every set map $F$. The complete target-indicator vector likewise does
not factor through either carrier. Therefore

```math
\boxed{
\mathcal A_{\ell_0}^{\mathrm{tr}}(L)=\mathbb Z/n\mathbb Z
\quad\text{and}\quad
L\in\mathcal L_{u,z}
\not\Longrightarrow\bot.}
\tag{XRS-R28.8}
```

This does not prove nonfactorization of the separately fixed zero predicate,
the cofactor, or the rational carry denominator. It also does not exclude a
distinguished-alignment theorem or target-conditioned positive descent.
Ordered transport bands recover the support; on non-singleton support fibers
they retain endpoint aliases, while on singleton fibers they reconstruct the
bridge. Exact displacement state is reconstructive by `XRS-R23`, the full
cyclic carry-rank vector is reconstructive by `BHC-R12`, and adjoining
$\operatorname{Cof}_D$ decides the zero predicate tautologically. No
classification of every intermediate enrichment is asserted.

## XRS-R29. Distinguished-Zero Support-Factorization Criterion

**Status: Proved on every positive coprime legal row for every
$1\le\ell<n$.**

The exact fibers of the support-enriched phase carrier are

```math
\boxed{
\operatorname{SuppPhaseCov}_\ell^{-1}
\left(\operatorname{SuppPhaseCov}_\ell(L)\right)
=\mathcal F_{\mathrm{supp}}(\operatorname{supp}(L)).}
\tag{XRS-R29.1}
```

Consequently,

```math
\boxed{
\exists F:\operatorname{Zero}_D
=F\circ\operatorname{SuppPhaseCov}_\ell
\iff
\left[
\operatorname{Zero}_D(L)=1
\Longrightarrow
|\mathcal F_{\mathrm{supp}}(\operatorname{supp}(L))|=1
\right].}
\tag{XRS-R29.2}
```

By `XRS-R27b`, this is equivalently

```math
\boxed{
\operatorname{Zero}_D
\text{ factors through }\operatorname{SuppPhaseCov}_\ell
\iff
\text{every zero is a rigid height-one monomer--dimer bridge}.}
\tag{XRS-R29.3}
```

**Proof.** Equal support-enriched observations have equal supports, while
`XRS-R27a` makes the phase carrier constant on every fixed-support fiber;
this proves (XRS-R29.1). If the zero predicate factors and a non-singleton
fiber contains a zero, it is identically one on that fiber. A legal cell edge
exists by connectivity, but `XRS-R27.5` prevents both endpoints from having
zero residue. Conversely, if zeros occur only on singleton fibers, define
$F=0$ on every non-singleton carrier fiber and use the unique bridge's zero
status on each singleton fiber. Distinct supports remain distinct in the
carrier, so $F$ is well defined. $\square$

Thus the exact fork is

```math
\boxed{
\begin{array}{ll}
\text{factorization:}&
\text{every zero is a rigid monomer--dimer bridge},\\
\text{nonfactorization:}&
\text{a zero lies in a deformable support fiber and has a}\\
&\text{same-carrier nonzero legal alias}.
\end{array}}
\tag{XRS-R29.4}
```

The first branch requires exclusion of zeros on every member of every
non-singleton support fiber, including its height-one minimum; it is not
equivalent merely to excluding bridges whose own height exceeds one.

## XRS-R30. Boundary-Jet State Gate And Terminal Overflow

**Status: The congruence gate is proved on every positive coprime legal row.
The terminal-overflow family and bounded-tail specialization are proved on
the displayed first-surviving strict upper-record row; the latter is
conditional on `XRS-R29` factorization.**

For a length-$n$, weight-$u$ word $W$, let

```math
P_b(W):=W[0:b],
\qquad
r_b(W):=|P_b(W)|_1
\qquad(1\le b\le n).
\tag{XRS-R30.1}
```

For $1\le c\le u$, let $j_c(W)$ be the position of the first one in the
suffix containing exactly the final $c$ one-bits, and put

```math
V_c(W):=W[j_c(W):n],
\qquad
N_c(W):=|V_c(W)|=n-j_c(W).
\tag{XRS-R30.2}
```

The boundary-jet enrichment is

```math
\operatorname{BoundaryJet}_{\ell;b,c}(L)
:=
\left(
\operatorname{SuppPhaseCov}_\ell(L),
P_b(w(L)),
V_c(w(L))
\right).
\tag{XRS-R30.3}
```

Define

```math
\operatorname{PrefState}_b(P)
:=[-3^{-|P|_1}\rho(P)]_{2^b},
\qquad
\operatorname{SufState}_c(V)
:=[2^{-|V|}\rho(V)]_{3^c},
\tag{XRS-R30.4}
```

and let $\operatorname{JetState}_{b,c}(P,V)\in[0,2^b3^c)$ be the unique
CRT representative satisfying

```math
x\equiv\operatorname{PrefState}_b(P)\pmod{2^b},
\qquad
x\equiv\operatorname{SufState}_c(V)\pmod{3^c}.
\tag{XRS-R30.5}
```

### XRS-R30a. Overflow Or Quotient Pinning

**Bound Result.** If $L\in\mathcal L_{u,z}$ and
$D\mid\rho(w(L))$, put $x_L:=\rho(w(L))/D$. Then

```math
\boxed{
x_L\equiv
\operatorname{PrefState}_b(P_b(w(L)))\pmod{2^b},
\qquad
x_L\equiv
\operatorname{SufState}_c(V_c(w(L)))\pmod{3^c},}
\tag{XRS-R30.6}
```

and

```math
\boxed{1\le x_L\le X_{\mathrm{mech}}:=\rho_{\mathrm{mech}}/D.}
\tag{XRS-R30.7}
```

If $2^b3^c>X_{\mathrm{mech}}$, write
$x_\star:=\operatorname{JetState}_{b,c}(P_b,V_c)$. Then

```math
\boxed{
x_\star=0\text{ or }x_\star>X_{\mathrm{mech}}
\Longrightarrow
\text{no legal zero has those jets},}
\tag{XRS-R30.8}
```

whereas

```math
\boxed{
1\le x_\star\le X_{\mathrm{mech}}
\Longrightarrow
x_L=x_\star
\text{ for every legal zero with those jets}.}
\tag{XRS-R30.9}
```

On the decoded positive zero domain, the pinned root state determines the
parity word by the branch recursion. This is target-conditioned
reconstruction, not injectivity of (XRS-R30.3) on the full legal language.

**Proof.** Write $W=P_bR$. Affine concatenation and
$\rho(W)=x_L(2^n-3^u)$ give modulo $2^b$

```math
-x_L3^u\equiv3^{u-r_b(W)}\rho(P_b)\pmod{2^b},
```

which is the first congruence in (XRS-R30.6). Write $W=UV_c$, with
$j=n-N_c$. Reduction modulo $3^c$ gives

```math
x_L2^n\equiv2^j\rho(V_c)\pmod{3^c},
```

which is the second. The positive-mass identity gives
$\rho(w(L))\le\rho_{\mathrm{mech}}$, proving (XRS-R30.7). If the CRT
modulus exceeds that interval, its least residue is its only possible
representative there; residue zero would next occur at the modulus itself.
This proves (XRS-R30.8)--(XRS-R30.9). $\square$

### XRS-R30b. Displayed Complete-Cover Terminal Overflow

On the displayed row (XRS-R28.0), `RWZ-R29d` gives

```math
\log_2X_{\mathrm{mech}}<74.963,
\qquad
X_{\mathrm{mech}}<2^{75}.
\tag{XRS-R30.10}
```

In the `XRS-R28a` cube, impose

```math
\sigma_t=0
\qquad(u-48\le t<u).
\tag{XRS-R30.11}
```

Exact floor arithmetic gives

```math
|R_\star\cap[u-48,u-1]|
=U_{u-1}-U_{u-49}=28.
\tag{XRS-R30.12}
```

**Bound Result.** The remaining complete-cover legal subcube has dimension

```math
\boxed{(z-2)-28=z-30=80{,}448{,}749{,}275.}
\tag{XRS-R30.13}
```

Every member has the same suffix $V_\star$ containing its final 48 one-bits.
It begins at

```math
j_\star=m_{u-48}-1=n-78,
\qquad
|V_\star|=78,
\qquad
|V_\star|_1=48,
\tag{XRS-R30.14}
```

and has relative one-positions
$m_{u-48+h}-m_{u-48}$ for $0\le h<48$. Hence

```math
\rho(V_\star)
=1{,}741{,}702{,}884{,}006{,}865{,}774{,}006{,}175,
\tag{XRS-R30.15}
```

```math
x_\star
:=\operatorname{SufState}_{48}(V_\star)
=59{,}958{,}649{,}911{,}026{,}739{,}466{,}949,
\tag{XRS-R30.16}
```

with exact certificate

```math
\boxed{
2^{78}x_\star-\rho(V_\star)
=227{,}180{,}620{,}040{,}995{,}296{,}207{,}521\cdot3^{48},}
\tag{XRS-R30.17}
```

and

```math
\boxed{2^{75}<x_\star<3^{48}.}
\tag{XRS-R30.18}
```

Therefore every bridge in the subcube is zero-free:

```math
\boxed{D\nmid\rho(w(L^\sigma)).}
\tag{XRS-R30.19}
```

**Proof.** Conditions (XRS-R30.11) fix the final 48 actual one-positions at
$m_t-1$, giving (XRS-R30.14)--(XRS-R30.15). Any zero quotient must be
congruent to $x_\star$ modulo $3^{48}$. Equations (XRS-R30.10) and
(XRS-R30.18) leave no positive representative in the mechanical state
interval. $\square$

Define on this subcube

```math
\operatorname{TailJet}_{48}(L)
:=
\left(
\operatorname{SuppPhaseCov}_{\ell_0}(L),
V_{48}(w(L))
\right).
\tag{XRS-R30.20}
```

This observation is constant, while every free cube edge changes
$\operatorname{EndRes}_D$ by the unit in (XRS-R28.4). Thus the endpoint
residue does not factor through $\operatorname{TailJet}_{48}$. The zero
predicate is instead identically zero on this particular carrier fiber and
therefore factors there trivially.

### XRS-R30c. Conditional Bounded-Tail Reduction

**Status: Conditional on
$\operatorname{Zero}_D=F\circ
\operatorname{SuppPhaseCov}_{\ell_0}$.**

**Bound Result.**

Let $\mathcal V_{48}^{\mathrm{MD}}$ be the terminal words with 48 one-bits
that occur for displayed-row rigid height-one monomer--dimer bridges. Then

```math
\boxed{
V\in\mathcal V_{48}^{\mathrm{MD}}
\Longrightarrow
|V|\le144.}
\tag{XRS-R30.21}
```

Every zero satisfies

```math
\boxed{
V_{48}(w(L))\in\mathcal V_{48}^{\mathrm{MD}},
\qquad
1\le\operatorname{SufState}_{48}(V_{48}(w(L)))
\le X_{\mathrm{mech}},}
\tag{XRS-R30.22}
```

and

```math
\boxed{
\frac{\rho(w(L))}{D}
=\operatorname{SufState}_{48}(V_{48}(w(L))).}
\tag{XRS-R30.23}
```

**Proof.** `XRS-R29` and `XRS-R27b` make every zero a height-one
monomer--dimer bridge. Then
$g_t=a_t+L_t-L_{t+1}\in\{0,1,2\}$, so 48 one-bits together with their
terminal zero gaps occupy at most $48(1+2)=144$ positions. Since
$3^{48}>2^{75}>X_{\mathrm{mech}}$, the suffix congruence in (XRS-R30.6)
pins the only possible quotient, proving (XRS-R30.22)--(XRS-R30.23).
$\square$

This is a finite target-language reduction, not an exclusion of every
terminal word and not an unconditional reduction of the zero problem.

## XRS-R31. Boundary-Completion Lattices And Unit-Fiber Firewall

**Status: Proved for the full positive coprime legal language and for every
subdomain whose membership is determined by the declared support/phase
carrier, including the displayed phase-cover survivor class.**

Let $\mathcal D$ be such a domain, fix $b,c>0$, and for
$q\in\operatorname{BoundaryJet}_{\ell;b,c}(\mathcal D)$ put

```math
\operatorname{CompFib}_{b,c}(q)
:=
\{L\in\mathcal D:
\operatorname{BoundaryJet}_{\ell;b,c}(L)=q\}.
\tag{XRS-R31.1}
```

Write the one-positions of $w(L)$ as

```math
0=p_0<p_1<\cdots<p_{u-1}<n.
\tag{XRS-R31.2}
```

By `XRS-R22`, canonical legality is equivalent to
$p_t\le m_t$, and $L_t=m_t-p_t$.

### XRS-R31a. Finite Distributive Completion Fiber

Suppose the fixed prefix has $r$ one-bits and the fixed final-$c$-one suffix
begins at physical position $j$. The only potentially variable coordinates
are $p_r,\ldots,p_{u-c-1}$ in $[b,j)$. Within the fiber,

```math
\begin{cases}
p_t\text{ is fixed by the prefix or suffix},&t<r\text{ or }t\ge u-c,\\
p_t=m_t,&t\notin\operatorname{supp}(L),\\
b\le p_t<j,\quad p_t\le m_t-1,
&t\in\operatorname{supp}(L)\text{ and }r\le t<u-c,\\
p_{t-1}<p_t<p_{t+1}.&
\end{cases}
\tag{XRS-R31.3}
```

Coordinatewise minimum and maximum preserve these conditions. Hence every
nonempty $\operatorname{CompFib}_{b,c}(q)$ is a finite distributive lattice.
It is connected by moves

```math
p_t\longmapsto p_t-1,
\qquad\text{equivalently}\qquad
L_t\longmapsto L_t+1,
\tag{XRS-R31.4}
```

that preserve the carrier and support.

**Proof.** For two strictly increasing vectors $p,p'$,

```math
\min(p_{t+1},p'_{t+1})
\ge\min(p_t,p'_t)+1,
```

and the same inequality holds for coordinatewise maximum. Fixed coordinates,
intervals, and coordinatewise upper bounds are also preserved; coordinatewise
min and max distribute. The finite fiber therefore has extremal vectors
$p^-$ and $p^+$. For $p\ne p^-$, take the least variable $t$ with
$p_t>p_t^-$. Every earlier coordinate agrees with $p^-$. If
$p_t=p_{t-1}+1$, then
$p_t=p_{t-1}^-+1\le p_t^-$, a contradiction. Lowering $p_t$ preserves the
left inequality, loosens the right inequality, and preserves every other
constraint. Iteration reaches $p^-$. $\square$

### XRS-R31b. Unit Endpoint Edges

**Bound Result.**

For the move (XRS-R31.4), with $L'$ denoting the new bridge,

```math
\boxed{
\rho(w(L'))-\rho(w(L))
=-2^{p_t-1}3^{u-1-t},}
\tag{XRS-R31.5}
```

so

```math
\boxed{
\operatorname{EndRes}_D(L')-
\operatorname{EndRes}_D(L)
\in(\mathbb Z/D\mathbb Z)^\times.}
\tag{XRS-R31.6}
```

**Proof.** In
$\rho(w(L))=\sum_t2^{p_t}3^{u-1-t}$ only the $t$th term changes. Equation
(XRS-R31.5) follows, and $\gcd(D,6)=1$ proves (XRS-R31.6). $\square$

### XRS-R31c. Connected-Unit-Fiber Criterion

Let $Q$ be any observation on a legal domain whose nonempty fibers are
connected by unit endpoint edges. Then

```math
\boxed{
\operatorname{Zero}_D=F\circ Q\text{ for some }F
\iff
\operatorname{Zero}_D(L)=1
\Longrightarrow
|Q^{-1}(Q(L))|=1.}
\tag{XRS-R31.7}
```

In particular,

```math
\boxed{
\begin{aligned}
\operatorname{Zero}_D
\text{ factors through }\operatorname{BoundaryJet}_{\ell;b,c}
&\iff
\text{every zero has a unique legal completion from its}\\
&\qquad\text{support, prefix, and suffix}.
\end{aligned}}
\tag{XRS-R31.8}
```

At a zero-containing carrier value, factorization is therefore
reconstructive; this does not make the observation injective elsewhere.

**Proof.** If factorization holds and a non-singleton fiber contains a zero,
the predicate is one throughout that fiber. Connectivity supplies an edge,
whose two residues cannot both be zero by the unit hypothesis. Conversely,
if zeros occur only in singleton fibers, label exactly their observation
values by one. $\square$

For any temporal set $J$, the partial-height observation

```math
\operatorname{HeightJet}_{\ell;J}(L)
:=
\left(
\operatorname{SuppPhaseCov}_\ell(L),
(L_t)_{t\in J}
\right)
\tag{XRS-R31.9}
```

has the same connected-lattice fibers: in one-position coordinates it merely
fixes the corresponding $p_t$. Thus (XRS-R31.7) also gives

```math
\boxed{
\operatorname{Zero}_D
\text{ factors through }\operatorname{HeightJet}_{\ell;J}
\iff
\text{every zero is reconstructed by its support and observed heights}.}
\tag{XRS-R31.10}
```

These statements classify the declared connected-unit carrier classes, not
all nonlinear or integral-genealogical enrichments.

## XRS-R32. Saturated Boundary Decoder And Completion Envelope

**Status: Proved when $2^b3^c>X_{\mathrm{mech}}$ on the full legal language
or a carrier-saturated domain containing every possible zero, including the
displayed phase-cover survivor class. The decoder is an exact endpoint
reformulation, not an exclusion theorem.**

For a carrier value $q$, let

```math
x(q):=\operatorname{JetState}_{b,c}(q)
\in[0,2^b3^c).
\tag{XRS-R32.1}
```

The established fixed-length, fixed-weight injectivity used in `XRS-R23`
implies that $x(q)D$ determines at most one length-$n$, weight-$u$ word.
Write

```math
\operatorname{NumDec}_{n,u,D}(x)=W_x
\tag{XRS-R32.2}
```

when that word exists. Explicitly, starting with $(N_0,k_0)=(xD,u)$, set

```math
w_i=[N_i]_2,
\qquad
(N_{i+1},k_{i+1})
=
\begin{cases}
(N_i/2,k_i),&w_i=0,\\
((N_i-3^{k_i-1})/2,k_i-1),&w_i=1,
\end{cases}
\tag{XRS-R32.3}
```

rejecting negative or nonintegral values, an unavailable one, or a terminal
pair other than $(N_n,k_n)=(0,0)$.

### XRS-R32a. Exact Zero Content And Reconstruction Scope

**Bound Result.** Every boundary-completion fiber satisfies

```math
\boxed{
\operatorname{CompFib}_{b,c}(q)\cap\{L:\operatorname{Zero}_D(L)=1\}
=
\begin{cases}
\{L_x\},&
\begin{array}{l}
1\le x(q)\le X_{\mathrm{mech}},\\
W_{x(q)}\text{ exists and is canonical legal},\\
\operatorname{BoundaryJet}_{\ell;b,c}(L_x)=q,
\end{array}\\[4mm]
\varnothing,&\text{otherwise}.
\end{cases}}
\tag{XRS-R32.4}
```

In particular,

```math
\boxed{
\left|
\operatorname{CompFib}_{b,c}(q)\cap
\{L:\operatorname{Zero}_D(L)=1\}
\right|\le1.}
\tag{XRS-R32.5}
```

Exact quotient pinning therefore reconstructs the aligned binary word
without a decoded-orbit hypothesis. Such a hypothesis is needed only to
interpret the reconstructed word as an actual Collatz orbit.

**Proof.** `XRS-R30.6`--`XRS-R30.9` pin every zero quotient in the fiber to
$x(q)$. Its numerator is $x(q)D$, which determines at most one word by the
fixed-composition endpoint injection. The displayed conditions are exactly
membership of that word in the carrier fiber. $\square$

### XRS-R32b. Partial Retraction And Exact Trichotomy

When $x(q)$ is in range and $W_{x(q)}$ exists and is canonical legal, define

```math
\operatorname{JetRetr}_{b,c}(q)
:=
\operatorname{BoundaryJet}_{\ell;b,c}(L_{x(q)}).
\tag{XRS-R32.6}
```

On a zero-complete carrier-saturated domain,

```math
\boxed{
\operatorname{JetRetr}_{b,c}^2
=\operatorname{JetRetr}_{b,c},
\qquad
\operatorname{im}\operatorname{JetRetr}_{b,c}
=\operatorname{Fix}\operatorname{JetRetr}_{b,c}
=\operatorname{BoundaryJet}_{\ell;b,c}
(\{L:\operatorname{Zero}_D(L)=1\}).}
\tag{XRS-R32.7}
```

Therefore the row is zero-free exactly when
$\operatorname{JetRetr}_{b,c}$ has empty domain. This is endpoint tautology:
a defined decoder already constructs a legal zero, and the map retracts to
its carrier value in one step.

Exactly one of the following holds:

```math
\boxed{
\begin{array}{ll}
\mathrm I.&
\operatorname{dom}\operatorname{JetRetr}_{b,c}=\varnothing
\quad\text{(row exclusion)},\\
\mathrm{II}.&
\text{some zero carrier fiber is non-singleton}
\quad\text{(zero-predicate nonfactorization)},\\
\mathrm{III}.&
\text{every zero carrier fiber is singleton}
\quad\text{(factorization at reconstructive zero values)}.
\end{array}}
\tag{XRS-R32.8}
```

**Proof.** If the decoder is defined at $q$, its word has numerator
$x(q)D$ and is a zero. At its carrier value $q'$, state saturation returns
the same $x(q)$ and the same word, proving idempotence. Every zero supplies a
fixed carrier value, proving (XRS-R32.7). If the domain is nonempty, either
some zero fiber is non-singleton or all are singleton; `XRS-R31c` gives the
two factorization dispositions. $\square$

### XRS-R32c. Completion-Envelope Exclusion

Let $p^-(q)$ and $p^+(q)$ be the coordinatewise extremal one-position
vectors from `XRS-R31a`, and put

```math
\rho^\pm(q)
:=
\sum_{t=0}^{u-1}2^{p_t^\pm(q)}3^{u-1-t}.
\tag{XRS-R32.9}
```

**Bound Result.** For every $L\in\operatorname{CompFib}_{b,c}(q)$,

```math
\boxed{
\rho^-(q)\le\rho(w(L))\le\rho^+(q).}
\tag{XRS-R32.10}
```

Consequently,

```math
\boxed{
x(q)D\notin[\rho^-(q),\rho^+(q)]
\Longrightarrow
\operatorname{CompFib}_{b,c}(q)
\cap\{L:\operatorname{Zero}_D(L)=1\}=\varnothing.}
\tag{XRS-R32.11}
```

**Proof.** The endpoint numerator is strictly increasing in every
one-position coordinate, so the lattice extrema minimize and maximize it. A
zero in the saturated fiber would have numerator $x(q)D$. $\square$

The interval is only an envelope; no assertion says that every interior
integer is attained. No theorem currently proves (XRS-R32.11) for every hard
carrier value.

### XRS-R32d. Same-Carrier Descent Boundary

There are no distinct $L',L\in\operatorname{CompFib}_{b,c}(q)$ with

```math
L'\subsetneq L,
\qquad
\operatorname{Zero}_D(L')=\operatorname{Zero}_D(L)=1.
\tag{XRS-R32.12}
```

Indeed (XRS-R32.5) permits at most one zero in the fiber. Any proper neutral
legal descent must therefore change the boundary carrier and independently
preserve positivity, legality, neutrality, and decoding.

## XRS-R33. Target-Covariant Boundary-Lift Law

**Status: Proved on every positive coprime legal row for every target residue
and every nonempty boundary-completion carrier.**

Fix $a\in[0,D)$, a length-$b$ prefix $P$ with $r=|P|_1$, and a suffix $V$
of length $N$ containing exactly the final $c$ one-bits. Define

```math
\operatorname{PrefState}_b(P;a)
:=\left[3^{-u}a-3^{-r}\rho(P)\right]_{2^b},
\qquad
\operatorname{SufState}_c(V;a)
:=\left[-2^{-n}a+2^{-N}\rho(V)\right]_{3^c}.
\tag{XRS-R33.1}
```

If $\rho(W)=a+xD$ for a word with boundary data $(P,V)$, then

```math
\boxed{
x\equiv\operatorname{PrefState}_b(P;a)\pmod{2^b},
\qquad
x\equiv\operatorname{SufState}_c(V;a)\pmod{3^c}.}
\tag{XRS-R33.2}
```

For $\epsilon\in\{0,1\}$, let

```math
\operatorname{PrefLift}_{b+1}(P;a)
:=\left[3^{-u}a-3^{-r}\rho(P)\right]_{2^{b+1}}.
```

Then

```math
\boxed{
\operatorname{PrefState}_{b+1}(P\epsilon;a)
\equiv
\operatorname{PrefLift}_{b+1}(P;a)+\epsilon2^b
\pmod{2^{b+1}}.}
\tag{XRS-R33.3}
```

Thus the two next bits realize both binary lifts.

Every suffix child containing exactly the final $c+1$ one-bits has the form
$V'=1\,0^gV$, $g\ge0$. With

```math
\operatorname{SufLift}_{c+1}(V;a)
:=\left[-2^{-n}a+2^{-N}\rho(V)\right]_{3^{c+1}},
```

one has

```math
\boxed{
\operatorname{SufState}_{c+1}(V';a)
\equiv
\operatorname{SufLift}_{c+1}(V;a)
+3^c2^{-(N+g+1)}
\pmod{3^{c+1}}.}
\tag{XRS-R33.4}
```

Consequently the zero ternary lift

```math
\boxed{\operatorname{SufLift}_{c+1}(V;a)}
\tag{XRS-R33.5}
```

is absent for every legal next-one gap; the two possible nonzero lift digits
are determined by the parity of $N+g+1$.

**Proof.** Affine concatenation gives

```math
\rho(PR)=3^{u-r}\rho(P)+2^b\rho(R),
\qquad
\rho(UV)=3^c\rho(U)+2^{n-N}\rho(V).
```

Reduction of $a+x(2^n-3^u)=\rho(W)$ modulo $2^b$ and $3^c$ proves
(XRS-R33.2). Since
$\rho(P\epsilon)=3^\epsilon\rho(P)+\epsilon2^b$, substitution into
(XRS-R33.1) gives an additional term
$-\epsilon3^{-(r+\epsilon)}2^b$, congruent to $\epsilon2^b$ modulo
$2^{b+1}$, proving (XRS-R33.3). Finally,
$\rho(1\,0^gV)=3^c+2^{g+1}\rho(V)$; substitution proves
(XRS-R33.4). The coefficient $2^{-(N+g+1)}$ is $1$ or $2$ modulo $3$
and never zero, proving (XRS-R33.5). $\square$

**Discussion.** Changing $a$ translates parent and child states by the same
carrier-independent residues, so the relative lift digits are target
covariant. This does not make envelope survival target independent: the
candidate set and $a+xD$ remain target dependent.

## XRS-R34. Normalized Coupled-Slack Recurrence

**Status: Proved on every positive coprime legal row for every hard
boundary-completion carrier and compatible legal child.**

Let $C$ be a nonempty carrier at modulus $M=2^b3^c$. Fix
$a\in[0,D)$ and $x\in\mathbb Z_{\ge0}$ with
$x\equiv s_M(C,a)\pmod M$, and put $T=a+xD$. Define

```math
L_M(C;x,a):=\frac{T-\rho^-(C)}M,
\qquad
H_M(C;x,a):=\frac{\rho^+(C)-T}M.
\tag{XRS-R34.1}
```

Then $L_M,H_M\in\mathbb Z$, and

```math
\boxed{
T\in[\rho^-(C),\rho^+(C)]
\iff
L_M(C;x,a)\ge0\ \text{ and }\ H_M(C;x,a)\ge0.}
\tag{XRS-R34.2}
```

Suppose both next-bit children

```math
C_1:=\{p\in C:p_r=b\},
\qquad
C_0:=\{p\in C:p_r\ge b+1\}
\tag{XRS-R34.3}
```

are nonempty. Put

```math
d_0:=\frac{\rho^-(C_0)-\rho^-(C)}M,
\qquad
d_1:=\frac{\rho^+(C)-\rho^+(C_1)}M.
\tag{XRS-R34.4}
```

Then $d_0,d_1\in\mathbb Z_{>0}$. If $J_0(C)=\{r,\ldots,q\}$ is the
maximal forward run in $p^-(C)$ satisfying
$p_{t+1}^-(C)=p_t^-(C)+1$, then

```math
\boxed{
d_0
=\sum_{t\in J_0(C)}2^{p_t^-(C)-b}3^{u-1-t-c},
\qquad
d_1
=\left(2^{p_r^+(C)-b}-1\right)3^{u-1-r-c}.}
\tag{XRS-R34.5}
```

For the state-compatible bit $\epsilon$ from `XRS-R33`,

```math
\boxed{
\begin{aligned}
(L_{2M},H_{2M})(C_0;x,a)
&=\left(\frac{L_M-d_0}{2},\frac{H_M}{2}\right),\\
(L_{2M},H_{2M})(C_1;x,a)
&=\left(\frac{L_M}{2},\frac{H_M-d_1}{2}\right).
\end{aligned}}
\tag{XRS-R34.6}
```

If only one bit-child is nonempty, the same formula holds for the compatible
child with the corresponding endpoint debits defined by direct extremal
differences; those debits can be zero. Selection of the absent child is a
terminal legal-language loss, not a budget update.

For any state-compatible suffix child $C'\subseteq C$ at modulus $3M$, put

```math
e_-:=\frac{\rho^-(C')-\rho^-(C)}M,
\qquad
e_+:=\frac{\rho^+(C)-\rho^+(C')}M.
\tag{XRS-R34.7}
```

Then $e_-,e_+\in\mathbb Z_{\ge0}$ and

```math
\boxed{
(L_{3M},H_{3M})(C';x,a)
=\left(\frac{L_M-e_-}{3},\frac{H_M-e_+}{3}\right).}
\tag{XRS-R34.8}
```

Under the two-child prefix hypothesis,

```math
\boxed{
\operatorname{Width}_{2M}(C_\epsilon)
=\frac{\operatorname{Width}_M(C)-d_\epsilon}{2}
\le\frac{\operatorname{Width}_M(C)-1}{2}.}
\tag{XRS-R34.9}
```

For a suffix child,

```math
\boxed{
\operatorname{Width}_{3M}(C')
=\frac{\operatorname{Width}_M(C)-e_--e_+}{3}
\le\frac{\operatorname{Width}_M(C)}3.}
\tag{XRS-R34.10}
```

**Proof.** Every numerator in $C$ is congruent to $T$ modulo $M$ by
(XRS-R33.2), including its two lattice extrema; this proves integrality and
(XRS-R34.2). Under the two-child hypothesis, the coordinatewise minimum lies
in $C_1$ and the maximum lies in $C_0$. Raising the lower bound on $p_r$
propagates through exactly the tight run $J_0(C)$, while imposing $p_r=b$ on
the maximum changes only $p_r$. The endpoint numerator
$\sum_t2^{p_t}3^{u-1-t}$ then gives (XRS-R34.5). Direct subtraction in
(XRS-R34.1) proves (XRS-R34.6) and (XRS-R34.8); refined state compatibility
proves divisibility by the new radix. Summing the paired budgets proves
(XRS-R34.9)--(XRS-R34.10). $\square$

**Discussion.** Width contraction alone is not an exclusion: a compatible
target can follow the recurrence to a singleton. A proper application must
force an oriented budget negative before reconstruction.

## XRS-R35. Mixed-Radix Path Envelopes And Endpoint Addresses

**Status: Proved on every positive coprime legal row for every nonempty
boundary-completion carrier and every finite legal refinement tree generated
by `XRS-R33`--`XRS-R34`.**

Let

```math
C_0\supset C_1\supset\cdots\supset C_k,
\qquad
M_i=r_iM_{i-1},
\qquad
r_i\in\{2,3\},
\qquad
\operatorname{Rad}_i:=\frac{M_i}{M_0}.
\tag{XRS-R35.1}
```

For $1\le i\le k$, put

```math
e_i^-:=\frac{\rho^-(C_i)-\rho^-(C_{i-1})}{M_{i-1}},
\qquad
e_i^+:=\frac{\rho^+(C_{i-1})-\rho^+(C_i)}{M_{i-1}},
\tag{XRS-R35.2}
```

and define the accumulated endpoint debits

```math
\operatorname{LowDeb}_i
:=\sum_{\nu=1}^i\operatorname{Rad}_{\nu-1}e_\nu^-,
\qquad
\operatorname{HighDeb}_i
:=\sum_{\nu=1}^i\operatorname{Rad}_{\nu-1}e_\nu^+.
\tag{XRS-R35.3}
```

### XRS-R35a. Accumulated-Debit Normal Form

For every $i$,

```math
\boxed{
\rho^-(C_i)=\rho^-(C_0)+M_0\operatorname{LowDeb}_i,
\qquad
\rho^+(C_i)=\rho^+(C_0)-M_0\operatorname{HighDeb}_i.}
\tag{XRS-R35a.1}
```

If $T=a+xD$ is compatible along the path, write

```math
L_i:=\frac{T-\rho^-(C_i)}{M_i},
\qquad
H_i:=\frac{\rho^+(C_i)-T}{M_i},
\qquad
W_i:=L_i+H_i.
```

Then

```math
\boxed{
\begin{aligned}
\operatorname{Rad}_iL_i&=L_0-\operatorname{LowDeb}_i,\\
\operatorname{Rad}_iH_i&=H_0-\operatorname{HighDeb}_i,\\
\operatorname{Rad}_iW_i&=W_0-\operatorname{LowDeb}_i-
\operatorname{HighDeb}_i.
\end{aligned}}
\tag{XRS-R35a.2}
```

For the root query $q:=L_0$, the pullback of the terminal integer envelope is

```math
\boxed{
\operatorname{PathEnv}(C_0\supset\cdots\supset C_k)
=\operatorname{LowDeb}_k
+\operatorname{Rad}_k[0,W_k]_{\mathbb Z}.}
\tag{XRS-R35a.3}
```

Equivalently, the path remains envelope-compatible exactly when

```math
\boxed{
\operatorname{LowDeb}_k\le q\le
W_0-\operatorname{HighDeb}_k,
\qquad
q\equiv\operatorname{LowDeb}_k
\pmod{\operatorname{Rad}_k}.}
\tag{XRS-R35a.4}
```

**Proof.** Equation (XRS-R35a.1) telescopes after
$M_{\nu-1}=M_0\operatorname{Rad}_{\nu-1}$. Substitution into the three
normalized budgets gives (XRS-R35a.2). A terminal query $q_k\in[0,W_k]$
pulls back as
$q=\operatorname{LowDeb}_k+\operatorname{Rad}_kq_k$, which is equivalent
to (XRS-R35a.3)--(XRS-R35a.4). $\square$

### XRS-R35b. Exact Endpoint-Address Recursion

For a nonempty carrier $C$ at modulus $M$, define

```math
\operatorname{Addr}_M(C)
:=
\left\{
\frac{\rho(w)-\rho^-(C)}M:w\in C
\right\}
\subseteq[0,\operatorname{Width}_M(C)]_{\mathbb Z}.
\tag{XRS-R35b.1}
```

If one legal action partitions $C$ into nonempty children $C'$ at common
child modulus $rM$, then

```math
\boxed{
\operatorname{Addr}_M(C)
=\bigsqcup_{C'}
\left(
e_-(C')+r\operatorname{Addr}_{rM}(C')
\right),}
\tag{XRS-R35b.2}
```

where
$e_-(C')=(\rho^-(C')-\rho^-(C))/M$.

**Proof.** For $w\in C'$,

```math
\frac{\rho(w)-\rho^-(C)}M
=e_-(C')
+r\frac{\rho(w)-\rho^-(C')}{rM}.
```

The children partition $C$. Fixed-composition endpoint injectivity makes the
resulting endpoint-address sets disjoint. $\square$

### XRS-R35c. Target Factorization And Exact Membership Boundary

For a hard incidence define

```math
q(C;a,x)
:=\frac{a+xD-\rho^-(C)}M.
\tag{XRS-R35c.1}
```

For every terminal payoff determined by the carrier, rejected child, fiber
size, and remaining free coordinates, the coupled-slack game values factor as

```math
\boxed{
F(C;a,x)=\widehat F_{C,M}(q(C;a,x)),
\qquad
E(C;a,x)=\widehat E_{C,M}(q(C;a,x)).}
\tag{XRS-R35c.2}
```

A complete legal refinement traversal decides exactly

```math
\boxed{q\in\operatorname{Addr}_M(C).}
\tag{XRS-R35c.3}
```

If membership holds, the attained address identifies a unique endpoint word;
if it fails, complete prefix refinement reaches an absent compatible child.

**Proof.** Given $(C,M,q)$, the radix digit of $q$ selects the compatible
prefix lift or suffix lift type, and `XRS-R34` computes every child budget
from $q$ and the carrier debits. Induction therefore proves
(XRS-R35c.2). If $q$ is attained, the unique endpoint word lies in one child
of every legal partition and supplies a full adversarial traversal. If it is
not attained, refining every remaining prefix bit partitions $C$ into its
endpoint words, so the selected address eventually has no child. $\square$

**Discussion.** The target changes which integer addresses are queried, not
the carrier decision tree. Full use of the tree is an exact endpoint-
membership oracle. Proper nonreconstructive content requires a finite-depth
path-envelope miss while the rejecting child still has nontrivial freedom.

## XRS-R36. Envelope No-Middle And Exact-State Anti-Recurrence

**Status: Proved on every positive coprime legal row in the carrier domain of
`XRS-R34`.**

For $a\in[0,D)$ define

```math
\operatorname{TgtPhase}_D(C,M;a)
:=\left[M^{-1}(a-\rho^-(C))\right]_D.
\tag{XRS-R36.1}
```

Put $W:=\operatorname{Width}_M(C)$.

### XRS-R36a. Envelope No-Middle Theorem

**Bound Result.** The envelope-hard root queries for target $a$ are

```math
q=\operatorname{TgtPhase}_D(C,M;a)+kD,
\qquad
q\in[0,W]_{\mathbb Z},
\tag{XRS-R36a.1}
```

and their number is

```math
\boxed{
N_{\mathrm{env}}(\phi;W)
=
\begin{cases}
0,&W<\phi,\\[1mm]
1+\left\lfloor\dfrac{W-\phi}{D}\right\rfloor,&W\ge\phi.
\end{cases}}
\tag{XRS-R36a.2}
```

As $a$ varies, $\operatorname{TgtPhase}_D(C,M;a)$ permutes
$\mathbb Z/D\mathbb Z$. Consequently,

```math
\boxed{
W\ge D-1
\iff
\text{every target residue has an envelope query},}
\tag{XRS-R36a.3}
```

and

```math
\boxed{
W<D
\Longrightarrow
N_{\mathrm{env}}(\phi;W)\le1
\quad\text{for every target residue}.}
\tag{XRS-R36a.4}
```

There is therefore no envelope width at which one target residue is absent
while another has multiple queries.

**Proof.** Since $M=2^b3^c$ and $\gcd(D,6)=1$, $M$ is invertible modulo
$D$. Reducing $q=(a+xD-\rho^-(C))/M$ modulo $D$ gives
(XRS-R36a.1), and counting the progression in $[0,W]$ gives
(XRS-R36a.2). The remaining statements follow from the complete residue
range $0\le\phi<D$. $\square$

### XRS-R36b. Exact-Slack Anti-Recurrence

**Bound Result.** Let a nonempty compatible path have total radix
$\operatorname{Rad}_k>1$. If

```math
(L_k,H_k)=(L_0,H_0),
```

then

```math
\boxed{
L_0=H_0=
\operatorname{LowDeb}_k=
\operatorname{HighDeb}_k=0.}
\tag{XRS-R36b.1}
```

In particular, a positive-width exact slack pair cannot recur.

**Proof.** Equation (XRS-R35a.2) gives

```math
(\operatorname{Rad}_k-1)L_0=-\operatorname{LowDeb}_k,
\qquad
(\operatorname{Rad}_k-1)H_0=-\operatorname{HighDeb}_k.
```

Every displayed quantity is nonnegative, so all vanish. $\square$

### XRS-R36c. Projective Slack Update

If $W>0$, the chosen child has positive width, and

```math
\theta:=\frac LW,
\qquad
\alpha:=\frac{e_-}W,
\qquad
\beta:=\frac{e_+}W,
```

then

```math
\boxed{
\theta'
=\frac{\theta-\alpha}{1-\alpha-\beta}.}
\tag{XRS-R36c.1}
```

**Proof.** Divide
$L'=(L-e_-)/r$ by
$W'=(W-e_--e_+)/r>0$. $\square$

**Discussion.** Equation (XRS-R36c.1) removes the explicit radix, but no
finite invariant projective interval or scale-stable type is asserted.

## XRS-R37. Determinant-Phase Shrinking Targets And Leaf Certificates

**Status: Proved on every positive coprime legal row for every finite legal
refinement tree; the actual-cycle window is conditional on the imported
verified-basin conclusion.**

For $Q\mid D$, $Q>1$, define

```math
\operatorname{TgtPhase}_Q(C,M;a)
:=\left[M^{-1}(a-\rho^-(C))\right]_Q.
\tag{XRS-R37.1}
```

### XRS-R37a. Affine Phase Recurrence

For a child $C'$ at modulus $rM$ with lower debit $e_-$,

```math
\boxed{
\operatorname{TgtPhase}_Q(C',rM;a)
=\left[
r^{-1}
\left(
\operatorname{TgtPhase}_Q(C,M;a)-e_-
\right)
\right]_Q.}
\tag{XRS-R37a.1}
```

Along the path of `XRS-R35`,

```math
\boxed{
\operatorname{TgtPhase}_Q(C_k,M_k;a)
=\left[
\operatorname{Rad}_k^{-1}
\left(
\operatorname{TgtPhase}_Q(C_0,M_0;a)
-\operatorname{LowDeb}_k
\right)
\right]_Q.}
\tag{XRS-R37a.2}
```

**Proof.** Substitute
$\rho^-(C')=\rho^-(C)+Me_-$ into (XRS-R37.1) and reduce modulo $Q$.
Iteration and (XRS-R35a.1) give (XRS-R37a.2). Inverses exist because
$Q\mid D$ and $\gcd(D,6)=1$. $\square$

### XRS-R37b. Full-Determinant Leaf Rejection

**Bound Result.** Let $h$ range over the leaves of a finite legal partition
tree and put $W_h:=\operatorname{Width}_{M_h}(C_h)$. If every leaf satisfies

```math
\boxed{
W_h<D,
\qquad
\operatorname{TgtPhase}_D(C_h,M_h;a)>W_h,}
\tag{XRS-R37b.1}
```

then the root carrier contains no endpoint with residue $a$ modulo $D$.

**Proof.** Every target-bearing leaf query is congruent to its target phase
modulo $D$ and lies in $[0,W_h]_{\mathbb Z}$. Under $W_h<D$, the least
residue in (XRS-R37b.1) is the only possible query in that interval, and it
lies outside. The leaves partition the root carrier. $\square$

### XRS-R37c. Factor-Adaptive Leaf Cover

For every leaf $h$, suppose there is a possibly leaf-dependent divisor
$Q_h\mid D$, $Q_h>1$, such that

```math
\boxed{
W_h<Q_h,
\qquad
\operatorname{TgtPhase}_{Q_h}(C_h,M_h;a)>W_h.}
\tag{XRS-R37c.1}
```

Then the root carrier contains no endpoint with residue $a$ modulo $D$.

**Proof.** A full-$D$ target endpoint satisfies the corresponding congruence
modulo every divisor $Q_h$. Equation (XRS-R37c.1) excludes it from leaf $h$
by the same one-residue argument as `XRS-R37b`; all leaves are excluded.
$\square$

### XRS-R37d. Actual-Cycle Query Window

**Status: Proved conditional on the imported verified-basin conclusion.**

**Bound Result.**

Let

```math
B:=2^{71},
\qquad
U:=\left\lfloor m_{\mathrm{mech}}(n,u)\right\rfloor.
```

Use $[A,B]_{\mathbb Z}:=\varnothing$ when $A>B$.

At a target-zero carrier, every query compatible with a hypothetical
nontrivial positive cycle belongs to

```math
\boxed{
\begin{aligned}
\mathcal Q_{\mathrm{cyc}}(C)
:={}&
\left[
\left\lceil\frac{BD-\rho^-(C)}M\right\rceil,
\left\lfloor\frac{UD-\rho^-(C)}M\right\rfloor
\right]_{\mathbb Z}\\
&\cap[0,\operatorname{Width}_M(C)]_{\mathbb Z}
\cap
\left(
\operatorname{TgtPhase}_D(C,M;0)+D\mathbb Z
\right).
\end{aligned}}
\tag{XRS-R37d.1}
```

For a general quotient window $B\le x\le U$,

```math
\boxed{M>U-B\Longrightarrow|\mathcal Q_{\mathrm{cyc}}(C)|\le1.}
\tag{XRS-R37d.2}
```

**Proof.** A zero query satisfies
$q=(xD-\rho^-(C))/M$, giving the interval and phase intersection in
(XRS-R37d.1). Admissible quotient values lie in one class modulo $M$, so
two distinct values differ by at least $M$; equivalently their queries differ
by at least $D$. Thus $M>U-B$ permits at most one. $\square$

**Discussion.** These are exact finite-tree certificate theorems. They do not
construct a row-uniform controller policy or bound the freedom remaining when
the last leaf is rejected.

## XRS-R38. Critical Internal-Edge Phase Firewall

**Status: Proved for every internal `XRS-R31b` completion-lattice cover edge
inside a positive coprime boundary carrier.**

Let $M=2^b3^c$. An internal cover move at one-position coordinate $t$ has
absolute endpoint increment

```math
\Delta_t:=2^{p_t-1}3^{u-1-t}.
\tag{XRS-R38.1}
```

**Bound Result.** If

```math
\boxed{\Delta_t\ge MD,}
\tag{XRS-R38.2}
```

then

```math
\boxed{\operatorname{Width}_M(C)\ge D.}
\tag{XRS-R38.3}
```

Consequently, a necessary condition for the unique-query regime
$\operatorname{Width}_M(C)<D$, and hence for envelope target selectivity, is

```math
\boxed{
2^{p_t-1}3^{u-1-t}<MD
\quad
\text{for every internal cover edge in }C.}
\tag{XRS-R38.4}
```

Write

```math
m_t:=\left\lfloor\frac{tn}{u}\right\rfloor,
\qquad
p_t=m_t-L_t,
\qquad
d_2(D):=n-\log_2D.
```

Then exactly

```math
\boxed{
\log_2\frac{\Delta_t}{MD}
=d_2(D)-\varepsilon_{n,u}-1-b-(c+1)\lambda_3
+(m_t-t\lambda_3)-L_t.}
\tag{XRS-R38.5}
```

Thus every internal edge in a carrier with
$\operatorname{Width}_M(C)<D$ satisfies

```math
\boxed{
L_t>
d_2(D)-\varepsilon_{n,u}-1-b-(c+1)\lambda_3
+(m_t-t\lambda_3).}
\tag{XRS-R38.6}
```

**Proof.** The two edge endpoints lie in $C$, so
$\rho^+(C)-\rho^-(C)\ge\Delta_t$. Division by $M$ proves
(XRS-R38.2)--(XRS-R38.4). Expanding
$\log_2(\Delta_t/(MD))$ and substituting
$n=u\lambda_3+\varepsilon_{n,u}$ and $p_t=m_t-L_t$ gives
(XRS-R38.5); strict negativity gives (XRS-R38.6). $\square$

**Discussion.** This theorem applies to cover edges actually realized in the
carrier. It does not prove that every unfixed coordinate supplies such an edge
or that freezing all supercritical edges contradicts legal bridge geometry.

## XRS-R39. Two-Root Determinant And Slack Coupling

**Status: Proved for every binary word split on a positive coprime row and for
every pair of compatible target-zero boundary carriers at the two
synchronized roots.**

Let $W=PV$, where $|W|=n$, $|W|_1=u$, $|P|=j$, and $|P|_1=k$. Then

```math
\boxed{
2^j\rho(VP)-3^k\rho(PV)=D\rho(P).}
\tag{XRS-R39.1}
```

If $D\mid\rho(PV)$ and

```math
x_0:=\frac{\rho(PV)}D,
\qquad
x_j:=\frac{\rho(VP)}D,
```

then

```math
\boxed{2^jx_j-3^kx_0=\rho(P).}
\tag{XRS-R39.2}
```

**Bound Result.** If synchronized root carriers give quotient intervals

```math
x_0\in[\underline x_0,\overline x_0]_{\mathbb Z},
\qquad
x_j\in[\underline x_j,\overline x_j]_{\mathbb Z},
```

then a necessary condition for a common zero word is

```math
\boxed{
\rho(P)\in
\left[
2^j\underline x_j-3^k\overline x_0,
2^j\overline x_j-3^k\underline x_0
\right]_{\mathbb Z}.}
\tag{XRS-R39.3}
```

Let the two carriers have moduli $M_0,M_j$, extrema
$\rho_0^\pm,\rho_j^\pm$, and target-zero slacks $L_0,H_0,L_j,H_j$.
Every common zero word satisfies

```math
\boxed{
2^jM_jL_j-3^kM_0L_0
=D\rho(P)-2^j\rho_j^-+3^k\rho_0^-,}
\tag{XRS-R39.4}
```

and

```math
\boxed{
2^jM_jH_j-3^kM_0H_0
=2^j\rho_j^+-3^k\rho_0^+-D\rho(P).}
\tag{XRS-R39.5}
```

**Proof.** Affine concatenation gives

```math
\rho(PV)=3^{u-k}\rho(P)+2^j\rho(V),
\qquad
\rho(VP)=3^k\rho(V)+2^{n-j}\rho(P).
```

The $\rho(V)$ terms cancel in
$2^j\rho(VP)-3^k\rho(PV)$, proving (XRS-R39.1). Division by $D$ proves
(XRS-R39.2), whose interval image is (XRS-R39.3). Substitution of
$M_iL_i=Dx_i-\rho_i^-$ and
$M_iH_i=\rho_i^+-Dx_i$ proves (XRS-R39.4)--(XRS-R39.5). $\square$

**Discussion.** At $j=1$, (XRS-R39.1) recovers the established adjacent-
rotation zero detector. The two-root equations are stronger than independent
marginal envelope tests, but no theorem here chooses $j$, forces strict
quotient contraction, or avoids eventual reconstruction.

## XRS-R40. Determinant-Factor Lift Capacity And Refinement

**Status: Proved on every positive coprime legal row for every boundary
carrier, target residue, and coprime factor pair $Q,R>1$ with $QR\mid D$.
The proper-factor separation subresult is arithmetic and asserts no legal
realization of its phase pattern.**

For a carrier $C$ at modulus $M=2^b3^c$, target $a$, and $S\mid D$, put

```math
\phi_S:=\operatorname{TgtPhase}_S(C,M;a).
\tag{XRS-R40.1}
```

Then $\phi_S=[\phi_D]_S$.

### XRS-R40a. Unrestricted Factor And Full-Determinant Equivalence

**Bound Result.** For every leaf $h$ of a finite legal refinement tree,

```math
\boxed{
\begin{aligned}
&\exists Q_h\mid D,\quad Q_h>1:\quad
W_h<Q_h,
\quad
\operatorname{TgtPhase}_{Q_h}(C_h,M_h;a)>W_h
\\[1mm]
&\hspace{20mm}\Longleftrightarrow\quad
W_h<D,
\quad
\operatorname{TgtPhase}_D(C_h,M_h;a)>W_h.
\end{aligned}}
\tag{XRS-R40a.1}
```

Consequently the leafwise `XRS-R37c` hypothesis, when $Q_h=D$ is allowed,
is equivalent to the `XRS-R37b` full-determinant hypothesis.

**Proof.** Suppose the left side holds and abbreviate the two phases by
$\phi_{Q_h}$ and $\phi_D$. Then $W_h<Q_h\le D$, so $W_h<D$. If
$\phi_D\le W_h$, then $\phi_D<Q_h$ and
$\phi_{Q_h}=[\phi_D]_{Q_h}=\phi_D\le W_h$, a contradiction. Conversely,
choose $Q_h=D$. $\square$

### XRS-R40b. Proper Composite Separation From Prime Marginals

**Bound Result.** Suppose $D$ is squarefree with at least three prime
factors. Put

```math
\phi_D:=D-1,
\qquad
W:=\max_{p\mid D}(p-1),
\qquad
Q:=\frac{D}{p_{\min}}.
\tag{XRS-R40b.1}
```

Then

```math
\boxed{
\phi_p=p-1\le W
\quad(p\mid D),
\qquad
W<Q,
\qquad
\phi_Q=Q-1>W.}
\tag{XRS-R40b.2}
```

Thus every prime marginal meets $[0,W]_{\mathbb Z}$ while one proper
composite factor rejects it.

**Proof.** Reduction of $D-1$ modulo every divisor $S\mid D$ is $S-1$.
The proper divisor $Q$ contains at least two prime factors and therefore
exceeds the largest prime factor of $D$, while $W$ is that largest prime
minus one. $\square$

**Discussion.** This is a scalable arithmetic distinction between marginal
prime phases and a joint composite phase. It does not produce a legal leaf
with this phase pattern and therefore is not a legal-tree separation theorem.

### XRS-R40c. CRT Lift Capacity

Define the determinant-factor lift digit

```math
\operatorname{PhaseLift}_{Q,R}(C,M;a)
:=
\left[
Q^{-1}(\phi_R-\phi_Q)
\right]_R
\in\{0,\ldots,R-1\}
\tag{XRS-R40c.1}
```

and, for $W\in\mathbb Z_{\ge0}$ and $0\le\phi<Q$, define

```math
\operatorname{LiftCap}_Q(W,\phi)
:=
\begin{cases}
\left\lfloor\dfrac{W-\phi}{Q}\right\rfloor,&\phi\le W,\\[2mm]
-1,&\phi>W.
\end{cases}
\tag{XRS-R40c.2}
```

Then

```math
\boxed{
\phi_{QR}
=\phi_Q
+Q\operatorname{PhaseLift}_{Q,R}(C,M;a).}
\tag{XRS-R40c.3}
```

**Bound Result.** If $W<QR$, then

```math
\boxed{
[0,W]_{\mathbb Z}\cap(\phi_{QR}+QR\mathbb Z)\ne\varnothing
\Longleftrightarrow
\phi_Q\le W
\ \land\
\operatorname{PhaseLift}_{Q,R}(C,M;a)
\le\operatorname{LiftCap}_Q(W,\phi_Q).}
\tag{XRS-R40c.4}
```

Moreover,

```math
\boxed{
\operatorname{LiftCap}_Q(W,\phi_Q)<R,}
\tag{XRS-R40c.5}
```

so after a $Q$-hit at most one lift digit modulo $R$ fits in the interval.

**Proof.** The integer on the right side of (XRS-R40c.3) belongs to
$[0,QR)$, reduces to $\phi_Q$ modulo $Q$, and reduces to $\phi_R$ modulo
$R$. CRT uniqueness proves (XRS-R40c.3). Integers in $[0,W]$ congruent to
$\phi_Q$ modulo $Q$ are exactly

```math
\phi_Q+Qt,
\qquad
0\le t\le\operatorname{LiftCap}_Q(W,\phi_Q).
```

Such an integer has phase $\phi_{QR}$ exactly when
$t\equiv\operatorname{PhaseLift}_{Q,R}\pmod R$. Since $W<QR$ gives
$\operatorname{LiftCap}_Q<R$, at most the least lift digit occurs, proving
(XRS-R40c.4)--(XRS-R40c.5). $\square$

### XRS-R40d. Boundary-Refinement Lift Cocycle

Let $C'$ be a child of $C$ with radix $s\in\{2,3\}$, child modulus $sM$,
and normalized lower debit $e_-$. Put

```math
\phi_Q'
:=\operatorname{TgtPhase}_Q(C',sM;a),
\qquad
\operatorname{PhaseWrap}_Q(C,C')
:=\frac{s\phi_Q'+e_--\phi_Q}{Q}
\in\mathbb Z.
\tag{XRS-R40d.1}
```

Then

```math
\boxed{
\operatorname{PhaseLift}_{Q,R}(C',sM;a)
=
\left[
s^{-1}
\left(
\operatorname{PhaseLift}_{Q,R}(C,M;a)
-\operatorname{PhaseWrap}_Q(C,C')
\right)
\right]_R.}
\tag{XRS-R40d.2}
```

**Proof.** `XRS-R37a` gives
$s\phi_Q'+e_-\equiv\phi_Q\pmod Q$, so the phase wrap is integral. Write
the phases modulo $QR$ using (XRS-R40c.3). The same recurrence modulo $QR$
gives

```math
s\left(\phi_Q'+Q\operatorname{PhaseLift}_{Q,R}'\right)+e_-
\equiv
\phi_Q+Q\operatorname{PhaseLift}_{Q,R}
\pmod{QR}.
```

Substitute (XRS-R40d.1), divide by $Q$, and reduce modulo $R$ to obtain
(XRS-R40d.2). $\square$

**Discussion.** Exact $(\phi_Q,\operatorname{PhaseLift}_{Q,R})$ recovers
the phase modulo $QR$. No one-sided bound on the lift digit, proper zero
rejection, or nonreconstructive carry policy is proved here.

## XRS-R41. Critical-Edge Structural Limits And Rank Width

**Status: Proved for positive coprime boundary-completion carriers. The
counterfamily is an envelope-hard structural family with quotient $x=1$ and
does not satisfy the imported actual-cycle quotient floor.**

For a nonempty completion carrier $C$, define

```math
\operatorname{Var}(C)
:=
\#\{t:p_t^{\max}(C)>p_t^{\min}(C)\},
\qquad
\operatorname{RankDiam}(C)
:=
\sum_t\left(p_t^{\max}(C)-p_t^{\min}(C)\right).
\tag{XRS-R41.1}
```

### XRS-R41a. Unbounded-Freedom Subdeterminant-Width Counterfamily

For every $m\ge7$, put

```math
(n,u,z)=(4m,2m+1,2m-1),
\qquad
D=16^m-3\cdot9^m,
\qquad
S_m=\{2,3,\ldots,m\}.
\tag{XRS-R41a.1}
```

The fixed-support fiber

```math
C_m:=\mathcal F_{\mathrm{supp}}(S_m)
\tag{XRS-R41a.2}
```

is a boundary-completion fiber at $b=c=1$ and $M=6$. Its extrema satisfy

```math
L_t^{\min}=1,
\qquad
L_t^{\max}=t-1
\quad(2\le t\le m),
\tag{XRS-R41a.3}
```

with zero coordinates outside $S_m$, and

```math
\boxed{
\begin{aligned}
\rho^+(C_m)&=16^m+3^{2m-1},\\
\rho^-(C_m)&=16^m-12^m+3\cdot9^m-2\cdot6^m,\\
\operatorname{Width}_6(C_m)
&=2\cdot12^{m-1}+2\cdot6^{m-1}-4\cdot9^{m-1}.
\end{aligned}}
\tag{XRS-R41a.4}
```

The zero-target query with quotient $x=1$ is envelope-hard. Its slacks are

```math
\boxed{
L_6=2\cdot12^{m-1}+2\cdot6^{m-1}-9^m>0,
\qquad
H_6=5\cdot9^{m-1}>0.}
\tag{XRS-R41a.5}
```

**Bound Result.** The family obeys

```math
\boxed{
\operatorname{Width}_6(C_m)<D,
\qquad
\operatorname{Var}(C_m)=m-2\longrightarrow\infty,
\qquad
\Delta_e<6D
\quad(e\text{ every realized internal edge of }C_m).}
\tag{XRS-R41a.6}
```

Hence normalized width below $D$ does not force at most two variable
coordinates or a supercritical realized edge in the structural carrier
class.

**Proof.** Here

```math
U_t=\left\lfloor\frac{t(2m-1)}{2m+1}\right\rfloor=t-1
\qquad(1\le t\le m).
```

The entrance condition at $t=2$ and `XRS-R27a` give (XRS-R41a.3). The
support and phase data are fixed throughout the fiber, every word begins in
$1$, and its last one is followed by one zero; hence the full fixed-support
fiber has the same $b=c=1$ boundary jet. Substitution in the endpoint sum and
geometric summation give (XRS-R41a.4).

All three of $D,\rho^-(C_m),\rho^+(C_m)$ are $1$ modulo $6$. Also

```math
D-\rho^-(C_m)
=12^m+2\cdot6^m-6\cdot9^m>0
\tag{XRS-R41a.7}
```

because $(4/3)^m+2(2/3)^m>6$ for $m\ge7$, while
$\rho^+(C_m)-D=10\cdot3^{2m-1}>0$. Division by $6$ proves
(XRS-R41a.5).

For $m\ge7$,

```math
\operatorname{Width}_6(C_m)<4\cdot12^{m-1},
\qquad
D>\frac{15}{16}16^m,
\qquad
\frac{4\cdot12^{m-1}}{16^m}
=\frac14\left(\frac34\right)^{m-1}<\frac{15}{16},
```

so the width is below $D$. Exactly $t=3,\ldots,m$ vary. Every realized edge
extends to a saturated chain between the extrema, and the positive normalized
edge increments on that chain sum to $\operatorname{Width}_6(C_m)$. Each is
therefore below $D$, proving (XRS-R41a.6). $\square$

**Discussion.** The hard quotient is $x=1<2^{71}$. This counterfamily does
not refute a theorem that explicitly retains the imported actual-cycle
quotient window.

### XRS-R41b. Lattice Rank-Diameter Bound

**Bound Result.** Every nonempty completion carrier at modulus $M$ satisfies

```math
\boxed{
\operatorname{Var}(C)
\le
\operatorname{RankDiam}(C)
\le
\operatorname{Width}_M(C).}
\tag{XRS-R41b.1}
```

**Proof.** A saturated chain between the coordinatewise extrema changes
coordinate $t$ exactly $p_t^{\max}-p_t^{\min}$ times, so it contains
$\operatorname{RankDiam}(C)$ edges. Every variable coordinate contributes at
least one. Each edge endpoint belongs to the same $M$-carrier, so its
normalized endpoint increment is a positive integer. The increments telescope
to $(\rho^+(C)-\rho^-(C))/M=\operatorname{Width}_M(C)$. $\square$

### XRS-R41c. Critical-Depth Variable Bound

Define

```math
\operatorname{CritDepth}_t(b,c;D)
:=
d_2(D)-\varepsilon_{n,u}-1-b-(c+1)\lambda_3
+(m_t-t\lambda_3).
\tag{XRS-R41c.1}
```

**Bound Result.** If $\operatorname{Width}_M(C)<D$, then

```math
\boxed{
\operatorname{Var}(C)
\le
\min\left\{
\operatorname{Width}_M(C),
\#\left\{0\le t<u:\operatorname{CritDepth}_t(b,c;D)<z\right\}
\right\}.}
\tag{XRS-R41c.2}
```

**Proof.** The first bound is `XRS-R41b`. Every variable coordinate occurs
on some saturated-chain edge. At an edge in coordinate $t$, `XRS-R38.5`
gives

```math
\log_2\frac{\Delta_t}{MD}
=\operatorname{CritDepth}_t(b,c;D)-L_t.
```

The width hypothesis and `XRS-R38` force $\Delta_t<MD$, whereas legal bridge
height gives $L_t\le z$. Therefore
$\operatorname{CritDepth}_t(b,c;D)<L_t\le z$. Counting the eligible
coordinates proves (XRS-R41c.2). $\square$

**Discussion.** Coarea controls total superlevel boundary, not the length of
a superlevel plateau. Existing support and minimum-generator floors do not
map variable carrier coordinates to distinct coarea events or generators.
No constant freedom bound follows from (XRS-R41c.2).

## XRS-R42. Exponential Legal-Cube Phase-Quotient Lower Bound

**Status: Proved on the row family below for exact endpoint occupancy across
all target translates. It is not a fixed-target-zero lower bound.**

For $u\ge7$, put

```math
(n,u,z)=(2u-1,u,u-1),
\qquad
D_u:=2^{2u-1}-3^u>1,
\tag{XRS-R42.1}
```

and define the legal cube

```math
\mathcal C_u^{\mathrm{cube}}
:=
\left\{
L:
L_2=1,
\quad
L_t=1+\epsilon_t\ (3\le t\le u-2),
\quad
\epsilon_t\in\{0,1\},
\quad
L_t=0\text{ otherwise}
\right\}.
\tag{XRS-R42.2}
```

Let

```math
f_u:\mathcal C_u^{\mathrm{cube}}\longrightarrow\mathbb Z/D_u\mathbb Z,
\qquad
f_u(L):=\operatorname{EndRes}_{D_u}(L).
\tag{XRS-R42.3}
```

Put

```math
\operatorname{Spread}_\rho(\mathcal C_u^{\mathrm{cube}})
:=
\max_{L\in\mathcal C_u^{\mathrm{cube}}}\rho(w(L))
-\min_{L\in\mathcal C_u^{\mathrm{cube}}}\rho(w(L)).
\tag{XRS-R42.3a}
```

**Bound Result.** The endpoint spread and image size are

```math
\boxed{
\operatorname{Spread}_\rho(\mathcal C_u^{\mathrm{cube}})
=24\cdot4^{u-4}-8\cdot3^{u-3}<D_u,
\qquad
|f_u(\mathcal C_u^{\mathrm{cube}})|=2^{u-4}.}
\tag{XRS-R42.4}
```

Consequently

```math
\boxed{
\operatorname{Per}(\operatorname{Occ}_{f_u})=\{0\}.}
\tag{XRS-R42.5}
```

For every group homomorphism
$\pi:\mathbb Z/D_u\mathbb Z\to H$, if a function $G$ determines occupancy
on every target translate by

```math
\operatorname{Occ}_{f_u+c}(0)=G(\pi(c))
\qquad(c\in\mathbb Z/D_u\mathbb Z),
\tag{XRS-R42.6}
```

then

```math
\boxed{
\ker\pi=\{0\},
\qquad
|H|\ge D_u.}
\tag{XRS-R42.7}
```

In particular, no uniformly bounded homomorphic phase quotient decides exact
occupancy throughout these translation orbits.

**Proof.** On this row $U_t=t-1$ for $1\le t<u$, so every profile in
(XRS-R42.2) is legal. Changing $\epsilon_t$ from zero to one changes the
endpoint in absolute value by

```math
2^{2t-3}3^{u-1-t}.
\tag{XRS-R42.8}
```

At the least coordinate where two cube vertices differ, this summand has
strictly smaller $2$-adic valuation than every later summand. Hence all
$2^{u-4}$ integer endpoints are distinct. Their total spread is the geometric
sum

```math
\sum_{t=3}^{u-2}2^{2t-3}3^{u-1-t}
=24\cdot4^{u-4}-8\cdot3^{u-3}.
```

Moreover,

```math
D_u-\operatorname{Spread}_\rho(\mathcal C_u^{\mathrm{cube}})
=104\cdot4^{u-4}-19\cdot3^{u-3}>0
\qquad(u\ge7),
```

where the inequality holds at $u=7$ and the ratio of its two positive terms
grows by $4/3$ thereafter. Thus reduction modulo $D_u$ preserves distinctness
and proves (XRS-R42.4).
The determinant is odd, hence
$\gcd(2^{u-4},D_u)=1$. Apply `EIS-R35f.4` to obtain (XRS-R42.5), then
`EIS-R35f.5` to obtain (XRS-R42.7). $\square$

**Discussion.** The theorem is target-covariant and all-target. It does not
bound a nonhomomorphic carrier or a policy designed only for the canonical
target zero.

## XRS-R43. Two-Root Projection Contraction And Aligned No-Gain Family

**Status: Proved for arbitrary binary blocks and finite marginal integer
state sets. The aligned family is block-arithmetic and is not asserted to be
a synchronized pair of legal boundary carriers or to satisfy the actual-cycle
window.**

Let $P$ be a binary block of length $j>1$ and weight $k$, and let
$\mathcal X_0,\mathcal X_j\subseteq\mathbb Z$ be finite and nonempty. Define

```math
\operatorname{Cross}_P(\mathcal X_0,\mathcal X_j)
:=
\left\{
(x,T_P(x)):
x\in\mathcal X_0,
\quad
T_P(x)\in\mathcal X_j
\right\}.
\tag{XRS-R43.1}
```

Call the pair set strictly contracting at root $i\in\{0,j\}$ when its
$i$th projection is a proper subset of $\mathcal X_i$.

### XRS-R43a. Exact Projection Criterion

**Bound Result.** Since $T_P$ is injective,

```math
\boxed{
\begin{aligned}
\text{strict root-$0$ contraction}
&\Longleftrightarrow
|\operatorname{Cross}_P(\mathcal X_0,\mathcal X_j)|
\le|\mathcal X_0|-1,\\
\text{strict contraction at both roots}
&\Longleftrightarrow
|\operatorname{Cross}_P(\mathcal X_0,\mathcal X_j)|
<\min\{|\mathcal X_0|,|\mathcal X_j|\}.
\end{aligned}}
\tag{XRS-R43a.1}
```

**Proof.** Projection from the graph of the injective map $T_P$ to either
coordinate is injective. Its two projected cardinalities therefore both equal
the graph cardinality. $\square$

### XRS-R43b. Scalable Aligned No-Contraction Family

Let $\operatorname{Cyl}(P)=(\operatorname{ent}(P),\operatorname{end}(P))$
be the canonical parity-cylinder pair. For $q_0\ge1$ and $m\ge2$, put

```math
\begin{aligned}
\mathcal X_0^{(m)}
&:=
\left\{
\operatorname{ent}(P)+2^j(q_0+s):0\le s<m
\right\},\\
\mathcal X_j^{(m)}
&:=
\left\{
\operatorname{end}(P)+3^k(q_0+s):0\le s<m
\right\}.
\end{aligned}
\tag{XRS-R43b.1}
```

**Bound Result.**

Then

```math
\boxed{
T_P:\mathcal X_0^{(m)}\overset{\sim}{\longrightarrow}
\mathcal X_j^{(m)},
\qquad
|\operatorname{Cross}_P(\mathcal X_0^{(m)},\mathcal X_j^{(m)})|
=m.}
\tag{XRS-R43b.2}
```

**Proof.** The affine block map gives

```math
T_P\!\left(\operatorname{ent}(P)+2^j(q_0+s)\right)
=\operatorname{end}(P)+3^k(q_0+s).
```

These values are distinct as $s$ varies, proving the bijection and
(XRS-R43b.2). $\square$

**Discussion.** `XRS-R39` plus arbitrary marginal congruence and range sets
cannot force strict two-root contraction. A contraction theorem for
synchronized legal carriers still requires a nonreconstructive prefix-image
or selector lemma. A bound by
$\max\{|\mathcal X_0|,|\mathcal X_j|\}-1$ is not a contraction criterion for
the smaller marginal.

## XRS-R44. Quotient Odometer And Prime Adaptive Homomorphism Firewall

**Status: Proved. The odometer statement applies to the coprime positive
loss ladder whenever its arithmetic candidate class is nonempty. The adaptive
statement applies to arbitrary predicates on a prime cyclic phase group.**

### XRS-R44a. Exact Static Quotient Odometer

For the canonical rung quotient

```math
x_j:=X_\star(n,u)-4j,
\qquad j\in\mathbb Z_{\ge0},
```

let $M:=2^b3^c$ with $b\ge2$ and $c\ge0$.

**Bound Result.** For all rung indices $j,k$,

```math
\boxed{
x_j\equiv x_k\pmod M
\iff
j\equiv k\pmod{2^{b-2}3^c}.}
\tag{XRS-R44a.1}
```

Thus on an interval of $N$ consecutive candidate rungs,

```math
\boxed{
\begin{aligned}
N>2^{b-2}3^c
&\Longrightarrow\text{the static quotient state has aliases},\\
N\le2^{b-2}3^c
&\Longrightarrow\text{the static quotient state pins $j$ and $x_j$}.
\end{aligned}}
\tag{XRS-R44a.2}
```

Exact quotient pinning is reconstruction-complete by `XRS-R32`; it is not a
lossy zero-exclusion invariant.

**Proof.** Since $x_j-x_k=-4(j-k)$,

```math
2^b3^c\mid x_j-x_k
\iff
2^{b-2}3^c\mid j-k,
```

which proves both statements. $\square$

### XRS-R44b. Adaptive Homomorphic Phase At Prime Determinant

Let $D$ be prime and let $\mathcal P$ be an adaptive policy on
$\mathbb Z/D\mathbb Z$. After each accumulated transcript it may select a
finite abelian group $H_t$ and a homomorphism

```math
q_t:\mathbb Z/D\mathbb Z\longrightarrow H_t
```

and observe $q_t(r)$ for the hidden phase $r$. If $\mathcal P$ decides a
nonconstant predicate of $r$ on every input, then its first nonzero query is
injective and reconstructs $r$. Equivalently,

```math
\boxed{
\text{adaptive homomorphic prime-$D$ phase information}
\Longrightarrow
\text{no information or exact phase reconstruction}.}
\tag{XRS-R44b.1}
```

**Proof.** Every $q_t$ has kernel either the whole group or $\{0\}$ because
$\mathbb Z/D\mathbb Z$ has prime order. Until a nonzero query occurs, every
reply is the identity of its target group, so the transcript and the policy's
next query are independent of $r$. A policy that halted on this common
transcript would return the same value for every $r$ and could not decide a
nonconstant predicate. Its first nonzero query must therefore occur and is
injective. $\square$

**Discussion.** The result closes only static quotient congruences and
adaptive homomorphic phase queries. Nonlinear, legality-dependent,
target-specialized observations remain outside its method class.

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
   path-cover condition for arbitrarily many edit bands, while `XRS-R28`
   proves complete cover plus legality consistent and endpoint-aliased, and
   `XRS-R30` excludes one exact complete-cover subcube by terminal-state
   overflow, while `XRS-R31`--`XRS-R32` classify boundary-completion fibers
   and their decoder but do not exclude an isolated target in every fiber;
   `XRS-R35`--`XRS-R42` and `XRS-R44` identify exact mixed-radix address, envelope-phase,
   determinant-factor lift, recurrence, leaf-certificate, critical-edge,
   rank-width, and all-target phase-quotient boundaries but do not construct
   a uniform finite-depth fixed-zero rejection policy;
6. a coercive consequence or closure-sufficient lossy quotient of the
   information-complete displacement state in `XRS-R23`;
7. that the two-root identities of `XRS-R39`, after the block-arithmetic
   limitation in `XRS-R43`, force a strict coupled quotient contraction on
   synchronized legal carriers or identify an observable root selector;
8. that one cycle transports to any second cycle; or
9. positive-cycle exclusion.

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
| XRS-R26 | [2026-08-26 IA-14.1 phase-graph return audit](../../../archive/intake-through-2026-09-09/IA14.1-phase-graph-audit.md); `RWZ-R20`, `RWZ-R32`--`RWZ-R33`, `XRS-R22`, and legal-bridge displacement coordinates |
| XRS-R27 | [2026-08-27 IA-14.2 phase-carrier alias audit](../../../archive/intake-through-2026-09-09/IA14.2-phase-alias-audit.md); `XRS-R26`, the legal-profile recurrence, the positive cell-mass identity, and $\gcd(D,6)=1$ |
| XRS-R28 | [2026-08-27 IA-14.2 phase-carrier alias audit](../../../archive/intake-through-2026-09-09/IA14.2-phase-alias-audit.md); `XRS-R26`--`XRS-R27`, exact displayed-row arithmetic, and legal monomer/cell weights |
| XRS-R29 | [2026-08-27 IA-14.2 boundary-jet audit](../../../archive/intake-through-2026-09-09/IA14.2-boundary-jet-audit.md); `XRS-R27` exact fixed-support carrier fibers and unit-edge connectivity |
| XRS-R30 | [2026-08-27 IA-14.2 boundary-jet audit](../../../archive/intake-through-2026-09-09/IA14.2-boundary-jet-audit.md); affine prefix/suffix evaluation, `RWZ-R29` mechanical state envelope, `XRS-R28` complete-cover cube, and independently reproduced exact integer certificate |
| XRS-R31 | [2026-08-27 IA-14.2 completion-lattice audit](../../../archive/intake-through-2026-09-09/IA14.2-completion-lattice-audit.md); `XRS-R22` canonical one-position legality, `XRS-R27` unit-cell mechanism, and coordinatewise lattice operations |
| XRS-R32 | [2026-08-27 IA-14.2 completion-lattice audit](../../../archive/intake-through-2026-09-09/IA14.2-completion-lattice-audit.md); `XRS-R20d`/`XRS-R23` fixed-composition endpoint injection, `XRS-R30` state saturation, and `XRS-R31` completion fibers |
| XRS-R33 | [2026-09-02 IA-14.5 coupled-slack audit](../../../archive/intake-through-2026-09-09/IA14.5-slack-audit.md); affine concatenation and `XRS-R30` target states |
| XRS-R34 | [2026-09-02 IA-14.5 coupled-slack audit](../../../archive/intake-through-2026-09-09/IA14.5-slack-audit.md); `XRS-R31a` lattice extrema and `XRS-R33` lift compatibility |
| XRS-R35 | [2026-09-03 post-SG theory-return audit](../../../archive/intake-through-2026-09-09/IA14.5-theory-audit.md); `XRS-R20d`, `XRS-R31a`, and `XRS-R34` |
| XRS-R36 | [2026-09-03 post-SG theory-return audit](../../../archive/intake-through-2026-09-09/IA14.5-theory-audit.md); `XRS-R35` and $\gcd(D,6)=1$ |
| XRS-R37 | [2026-09-03 post-SG theory-return audit](../../../archive/intake-through-2026-09-09/IA14.5-theory-audit.md); `XRS-R30.7`, `XRS-R35`--`XRS-R36`, and the conditional imported verified basin |
| XRS-R38 | [2026-09-03 post-SG theory-return audit](../../../archive/intake-through-2026-09-09/IA14.5-theory-audit.md); `XRS-R31b`, `XRS-R36a`, and exact row arithmetic |
| XRS-R39 | [2026-09-03 post-SG theory-return audit](../../../archive/intake-through-2026-09-09/IA14.5-theory-audit.md); affine concatenation and the established adjacent-rotation overlap |
| XRS-R40 | [2026-09-03 theory-spike audit](../../../archive/intake-through-2026-09-09/IA14.5-spike-audit.md); `XRS-R37`, CRT, and exact boundary phase recurrence |
| XRS-R41 | [2026-09-03 theory-spike audit](../../../archive/intake-through-2026-09-09/IA14.5-spike-audit.md); `XRS-R27`, `XRS-R31`, `XRS-R38`, and exact geometric sums |
| XRS-R42 | [2026-09-03 theory-spike audit](../../../archive/intake-through-2026-09-09/IA14.5-spike-audit.md); explicit legal cube, $2$-adic separation, and `EIS-R35f` |
| XRS-R43 | [2026-09-03 theory-spike audit](../../../archive/intake-through-2026-09-09/IA14.5-spike-audit.md); affine block evaluation and the canonical parity-cylinder pair |
| XRS-R44 | [IA 16 open-return audit](../../../archive/intake-through-2026-09-09/IA16-open-return-audit.md); OAC quotient ladder, `XRS-R32`, and the prime cyclic-group kernel dichotomy |

No external literature is newly imported by XRS-R1--XRS-R43. `XRS-R37d`
uses the same explicitly conditional verified-basin import already present in
the canonical IA results.
