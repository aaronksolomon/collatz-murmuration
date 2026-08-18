# XRS Legal-Core Transport Audit

Date: 2026-08-16

Status: Group C verification complete; `FS-4`--`FS-8` and the exact parts of
`FS-10`--`FS-11` proved after dependency, overlap, and symbol reconciliation;
promoted as `XRS-R6`--`XRS-R11`; eventual fresh-prime detection remains open

## Source And Boundary

The audited byte-exact source is
[cross-row-factor-return-20260815.txt](./snapshots/cross-row-factor-return-20260815.txt),
SHA-256
`bfb33a3cf0bd41a577d045f8ba128ac6ef75ae39f9b3760eb6c69167f98ccc29`.
Temporary claim keys and routing come from the
[2026-08-15 intake map](../theory-return-intake-2026-08-15.md).

This audit addresses only Group C. It imports the verified Group B arithmetic
`XRS-R1`--`XRS-R2`, the established legal-profile/semimodule correspondence,
coprime-word primitivity, and the canonical unit-free plateau bound. It does
not verify Farey coupled defects, launch a computation, or reconcile strategy.

## Claim Disposition

| Claim | Disposition | Promotion |
|---|---|---|
| `FS-4` | Proved and made constructive. The intrinsic stabilizer is cofinite. A positive determinant-one Bézout direction gives an explicit congruence family in which every row is primitive, repairing the return's unstated primitive-lattice lemma. | `XRS-R6` |
| `FS-5` | Proved for a fixed legal core, a positive coprime base row, every $M>1$ dividing its determinant, and a local flat-core zero modulo $M$. Taking the family stride equal to the local Knight order preserves the determinant factor and the identical evaluation point. | `XRS-R7` |
| `FS-6` | Proved with a scope repair. Taking $M=D_0$ transports the complete old modulus as a local zero, not a cycle. Full closure is equivalent to a quotient divisibility by $D_j/D_0$; no coprimality of the factors is needed. | `XRS-R9.1`--`XRS-R9.2` |
| `FS-7` | Proved for every fixed nonempty gap set. On every sufficiently large legal row, the Knight profile is its binary indicator, has height one, and has bounded linear plateau count. `AOP-R7.2` supplies least period and `IA-R8.0` then forces finiteness of full admissibility. | `XRS-R8` |
| `FS-8` | Proved as an existential eventual cofactor failure along the inherited-$D_0$ family. It does not identify a fresh prime or its order. | `XRS-R9` |
| `FS-10` | Proved as a fixed-flat-core complementary-resultant gate. The two resultants are eventually nonzero and are integer linear-recurrence sequences. This is distinct from, but overlaps with, the row-varying full-Apéry gate `TB-R5`. | `XRS-R10` |
| `FS-11` | The exact family and binary-recurrence specialization are proved after replacing arbitrary slope increments by a determinant-one direction, which guarantees primitivity. The proposed primitive-divisor/order-growth/recurrence-gcd mechanism and eventual prime witness remain conjectural and are not promoted. | `XRS-R11`; open boundary retained |

## Symbol And Type Reconciliation

| Received notation | Canonical disposition |
|---|---|
| Fixed normalized semimodule $\Delta$ | Retained theorem-locally, now clearly distinct from Group B's retired cross-row determinant and compatible with the established $\Delta_L$ type. |
| $\Sigma(\Delta)$ | Replaced by descriptive $\operatorname{Stab}(\Delta)$; no new global sigma-family is introduced. |
| $c_\Delta$ | Replaced by $\operatorname{cond}(\Delta)$; conductor remains local to the fixed semimodule. |
| Gap set $I$ and core $C(Y)$ | Typed as $I_\Delta$ and $C_\Delta(Y)$, matching the established $I(L)$/$C_L$ flat-core objects. |
| Order glyphs $h$, $h_D$ | No independent order invariant. Write $\operatorname{ord}_M(\gamma_{0,M})$ directly; $d_{\mathrm{tr}}$ is only the typed stride in one constructed family. |
| Transport increments $a,b$ | Typed as $A_{\mathrm{tr}},B_{\mathrm{tr}}$ and required to satisfy $A_{\mathrm{tr}}u-B_{\mathrm{tr}}z=1$. This determinant-one condition is what guarantees primitive rows. |
| Height $H$ and plateau count $K$ | Canonical $\operatorname{ht}(L)$ and $\operatorname{plat}_{\mathrm K}(L)$. |
| Cofactor $Q_j$ | No new $Q$ object, since $Q$ is an established boundary-polynomial family. Use the quotient $D_j/D_0$ directly. |
| $R_{2,C}$, $R_{3,C}$, $G_C$ | The theorem-local names $\operatorname{CRes}_2(C;U)$ and $\operatorname{CRes}_3(C;Z)$ distinguish these reciprocal-binomial resultants from the canonical repayment resultants $\operatorname{Res}_2(Q)$ and $\operatorname{Res}_3(Q)$; write their gcd directly. |
| Family index $k$ | Replaced by theorem-local $j$ to avoid the established sheet Bézout/cap-level uses of $k$. |
| Binary recurrence roots | Written descriptively as $\operatorname{base}_{2,\mathrm{tr}}$ and $\operatorname{base}_{3,\mathrm{tr}}$ rather than reusing the canonical $P$/$Q$ polynomial types. |

No new global persistent symbol is required, so the canonical glossary is
unchanged.

## Stabilizer And Primitive-Family Verification

For a cofinite $\Delta\subseteq\mathbb Z_{\ge0}$, every
$a\ge\operatorname{cond}(\Delta)$ satisfies

```math
x+a\ge a\ge\operatorname{cond}(\Delta)
\quad(x\in\Delta),
```

so $\Delta+a\subseteq\Delta$. Hence its intrinsic stabilizer is cofinite. If
$U,Z$ lie in that stabilizer, closure under the two generators makes the same
$\Delta$ a normalized $\langle U,Z\rangle$-semimodule, with unchanged gap set
and flat core.

The received assertion about infinitely many primitive points needed a proof.
Choose one integer solution of

```math
A_{\mathrm{tr}}u-B_{\mathrm{tr}}z=1.
```

Adding $(tz,tu)$ preserves the identity, makes both entries positive, and
makes $A_{\mathrm{tr}}/B_{\mathrm{tr}}$ approach the base slope $z/u$.
Therefore the pair can be chosen inside the strict positive-row cone. For
any positive stride set

```math
U_j=u+jB_{\mathrm{tr}}d_{\mathrm{tr}},
\qquad
Z_j=z+jA_{\mathrm{tr}}d_{\mathrm{tr}}.
```

Then

```math
A_{\mathrm{tr}}U_j-B_{\mathrm{tr}}Z_j=1,
```

so every row is primitive, not merely an unspecified subsequence. Its slope
stays between the base and direction slopes, and both generators eventually
enter the stabilizer.

## Local-Zero And Cofactor Verification

Take

```math
d_{\mathrm{tr}}
=\operatorname{ord}_M(\gamma_{0,M}).
```

The transported coordinates are congruent to the base coordinates modulo
this order. `XRS-R1.2` gives $M\mid D_j$, and `XRS-R2.4` gives the identical
reduced Knight unit. Because the polynomial itself is fixed, every base local
zero therefore persists modulo $M$.

For $M=D_0$, choose an integer lift $\widetilde\alpha_j$ of the inverse
Knight unit modulo $D_j$. Its reduction modulo $D_0$ is the base evaluation
point, so $D_0\mid C_\Delta(\widetilde\alpha_j)$. Ordinary divisibility gives

```math
D_j\mid C_\Delta(\widetilde\alpha_j)
\iff
\frac{D_j}{D_0}
\mid
\frac{C_\Delta(\widetilde\alpha_j)}{D_0}.
```

This does not require $\gcd(D_0,D_j/D_0)=1$. Changing the lift changes the
right quotient by a multiple of $D_j/D_0$, so the obstruction is well-defined.

## Fixed-Core Finiteness Verification

Let $I_\Delta$ be nonempty and fixed. Once $U>\max I_\Delta$, the least
$\Delta$-member in residue class $r\pmod U$ is $r$ outside the gap set and
$r+U$ inside it. The Apéry formula therefore gives

```math
L_r^{\mathrm K}=\mathbf1_{\{r\in I_\Delta\}},
\qquad
\operatorname{ht}(L)=1,
\qquad
\operatorname{plat}_{\mathrm K}(L)\le2|I_\Delta|+1.
```

An infinite collection of positive rows has a subsequence with $U\to\infty$.
The bridge is nonzero because $I_\Delta$ is nonempty. On a coprime row,
`AOP-R7.2` makes its word primitive, so a full flat-core zero lies in the
least-period domain of `IA-R8.0`. That theorem requires

```math
\operatorname{plat}_{\mathrm K}(L)
=\Omega\!\left(\frac{U}{\log U}\right)
```

at height one, contradicting the fixed upper bound. Thus the full-zero rows
are finite, and the inherited-$D_0$ family must fail at its new cofactor for
all sufficiently large indices. The empty gap set is correctly excluded:
its core is $C_\Delta=1$ and has no local or full zero modulo a nontrivial
determinant.

## Resultant And Recurrence Verification

At the inverse Knight unit on row $(U+Z,U)$,

```math
2\alpha^U-1=0,
\qquad
3\alpha^Z-2=0.
```

A full fixed-core zero is therefore a common modular root with each
reciprocal binomial. The integral resultant Bézout identities imply
$D$-divisibility of both resultants. The two binomials are irreducible over
$\mathbb Q$, as reciprocals of $X^U-2$ and $2X^Z-3$; hence neither can share
a characteristic-zero root with $C$ once its exponent exceeds $\deg C$.

For monic $C$ with roots $\beta_1,\ldots,\beta_d$,

```math
\operatorname{CRes}_2(C;U)
=\prod_i(2\beta_i^U-1),
\qquad
\operatorname{CRes}_3(C;Z)
=\prod_i(3\beta_i^Z-2).
```

Expanding over root subsets gives at most $2^d$ exponential bases. Their
multiset is Galois invariant and integral, so both resultant sequences obey
integer linear recurrences of order at most $2^d$.

Along the determinant-one transport family,

```math
D_j
=2^n\left(2^{(A_{\mathrm{tr}}+B_{\mathrm{tr}})d_{\mathrm{tr}}}\right)^j
-3^u\left(3^{B_{\mathrm{tr}}d_{\mathrm{tr}}}\right)^j.
```

The slope condition makes the first characteristic root strictly larger
than the second, so this is a nondegenerate order-two recurrence. These facts
do not supply the return's desired eventual prime witness. Primitive-divisor,
order-growth, and cross-recurrence-gcd claims remain open.

## Overlap And Promotion Boundary

`TB-R5` already gives a complementary resultant gate through the full Apéry
polynomial $A_L$, which changes with the row and is nonzero on every legal
row. `XRS-R10` is not a duplicate: it uses the row-independent flat core
$C_\Delta$, obtains nonvanishing only beyond a degree threshold, and exposes
two fixed recurrence sequences. Both remain vulnerable to split-root
contamination and provide necessary rather than sufficient closure tests.

The promoted Group C package proves legal-core transport, full-zero
finiteness, and existential eventual cofactor failure. It does not promote
the theory return's proposed arithmetic explanation of that failure, does not
claim that cycles transport, and does not exclude a first positive cycle.
