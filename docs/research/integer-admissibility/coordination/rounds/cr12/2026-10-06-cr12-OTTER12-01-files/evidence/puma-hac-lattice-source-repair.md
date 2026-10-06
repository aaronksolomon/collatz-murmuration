# OTTER12 source repair — PUMA12/08 shifted-lattice divisibility

## Source, method, and disposition

Source read: [PUMA12/08](../../2026-10-06-cr12-PUMA12-08-work.md), PUMA12/08 “harmonic shifted-lattice
absorption and HSO13 capacity,” author cutoff
`3a0aef2a2bbac0250b31eed3485f8f136dd7552a`. The inspected sections are its
Setup, P12-HAC.1–.3; global harmonic derivation P12-HAC.7–.11; and the
exact-cell congruence/capacity P12-HAC.19–.24.

This is a narrow independent analytic source repair supporting the owned
OTTER12 task. No remote edits, new identity, research scan, or numerical
execution were performed. No actual nontrivial integer cycle is claimed
as a counterexample.

**Disposition:** delete the unsupported $R_{\rm sh}\mid D$ and
$\gcd(R_{\rm sh},6)=1$ assertions. The CRT equality in HAC.20 is
false when $3\mid R_{\rm sh}$. The full exact-$(1,1)$ modulus
$12R_{\rm sh}$, and hence the stated low-packet count capacities,
are nevertheless valid through the actual incoming-one recurrence.
The global harmonic derivation HAC.7–.11 does not require the false
claims and survives this correction.

## 1. What SL actually gives

With


```math

a=\gcd_t(e_t-1),\quad Q=2^a-1,\quad
G=\gcd_t\frac{X_t+1}{2},\quad
C=\gcd(D,Q),\quad R_{\rm sh}=Q/C,

```


accepted SL supplies


```math

G\mid Q,\qquad Q/G\mid D,\qquad R_{\rm sh}\mid G,
\qquad X_t\equiv-1\pmod{2G}.
\tag{PR1}

```


The factor known to divide $D$ by definition is $C$, and the
factor supplied by SL is $Q/G$. Neither fact implies that the
complementary quotient $R_{\rm sh}=Q/C$ divides $D$.

For each prime $p$, its actual valuation is


```math

v_p(R_{\rm sh})=
\max\{v_p(Q)-v_p(D),0\}.
\tag{PR2}

```


Thus $R_{\rm sh}$ is odd, but it need not be prime to three or
divide $D$. It should also not be treated as necessarily coprime to
$D$: partially absorbed prime powers can leave a residual factor
sharing that prime with $D$.

## 2. A structural contradiction to the asserted 3-coprimality

Every row determinant $D=2^n-3^u$ is prime to three. If $a$ is
even, then $3\mid Q=2^a-1$, whereas $3\nmid C=\gcd(D,Q)$.
Consequently


```math

v_3(R_{\rm sh})=v_3(Q)>0.

```


In that allowed alphabet branch,


```math

\gcd(R_{\rm sh},6)=3,
\qquad R_{\rm sh}\nmid D.
\tag{PR3}

```


For odd $a$, $3\nmid Q$, and the displayed gcd is one.
Accordingly the generic HAC.3 assertion is not a consequence of the
definitions. This is a symbolic check of the source's algebra; it does
not assume or exhibit a nontrivial integer cycle on an even-a row.

## 3. Correct CRT, and why incoming-one transport is stronger

For odd $R_{\rm sh}$, the actual least common multiple is


```math

\boxed{
\operatorname{lcm}(12,2R_{\rm sh})
=\frac{12R_{\rm sh}}{\gcd(3,R_{\rm sh})}.
}
\tag{PR4}

```


It equals $4R_{\rm sh}$ when three divides $R_{\rm sh}$, not
$12R_{\rm sh}$. Therefore the CRT justification printed in
HAC.20 cannot be retained as written.

The HSO13 packet carries an **exact incoming exponent one**, which
repairs the full conclusion. Since every actual predecessor satisfies
$2R_{\rm sh}\mid X_{t-1}+1$,


```math

2(X_t+1)=3(X_{t-1}+1)

```


implies $3R_{\rm sh}\mid X_t+1$. The exact outgoing exponent one
gives $4\mid X_t+1$. As $R_{\rm sh}$ is odd,


```math

\boxed{X_t\equiv-1\pmod{12R_{\rm sh}}}
\tag{PR5}

```


for every exact-$(1,1)$ packet state. In fact the same argument with
the stronger global factor $G$ gives $X_t\equiv-1\pmod{12G}$.
No assumption $R_{\rm sh}\mid D$ or
$\gcd(R_{\rm sh},3)=1$ is needed.

## 4. Literal replacement text

Replace the paragraph following P12-HAC.2 and the displayed HAC.3 with:

> Then $R_{\rm sh}\mid G\mid Q$, so $R_{\rm sh}$ is odd.
> The complementary factor $C=\gcd(D,Q)$ divides $D$.
> No assertion that $R_{\rm sh}$ divides $D$, or that it is prime
> to three, is made.

Replace the CRT justification in P12-HAC.20 with:

> Every packet state has exact incoming and outgoing exponents $(1,1)$.
> Its predecessor satisfies $2R_{\rm sh}\mid X_{t-1}+1$. The incoming
> recurrence $2(X_t+1)=3(X_{t-1}+1)$ therefore gives
> $3R_{\rm sh}\mid X_t+1$, while its outgoing exponent one gives
> $4\mid X_t+1$. Since $R_{\rm sh}$ is odd, all packet states
> occupy the single residue class $-1\pmod{12R_{\rm sh}}$.

These replacements preserve the intended exact-cell modulus while using
the actual genealogy that licenses the additional factor of three.

## 5. Downstream conclusions that survive the repair

### Low-packet count capacity

The repaired residue statement still puts distinct positive low-packet
states in one progression of step $12R_{\rm sh}$, with
$X\le L_R=(4R-1)/5$. The source's conservative count bound


```math

E_-\le1+\frac{L_R}{12R_{\rm sh}}
=1+\frac{4R-1}{60R_{\rm sh}}

```


is therefore valid. Its corresponding lower bound for the high count,
and the conditional absorption bound when all packet states are low,
remain valid after the proof replacement. This preserves their
necessary-condition scope; it does not force the packet to be low.

### Global harmonic absorption

HAC.7–.11 uses only the stronger global residue
$X\equiv-1\pmod{2G}$, positive distinctness, and closure. Ordered
states satisfy


```math

X_{(j)}\ge2Gj-1\ge G(2j-1).

```


With $\phi(x)=\ln(1+1/(3x))$, the displayed inference


```math

u\phi(R)<\frac1{3G}\sum_{j=1}^u\frac1{2j-1}

```


is sound. The bound
$\sum_{j=1}^u(2j-1)^{-1}\le1+\tfrac12\ln(2u-1)$ and
$\phi(R)>1/(3R+1)$ give its stated row-scale upper bound on $G$.
Using $Q/G\mid D$ to express determinant absorption is also valid.
None of those steps invokes $R_{\rm sh}\mid D$ or its asserted
3-coprimality. This narrow receipt does not independently promote the
later CC-R11 numerical corollaries, which were outside the requested
source-repair scope.

## 6. Final audit boundary

The source has a repairable lattice justification error. It does not
invalidate the exact dynamic-cell modulus, the resulting low count
capacity, or the directly inspected global harmonic absorption argument.
The correction depends on keeping the exact incoming-one label; it may
not be transferred to an untyped residue carrier that lacks that actual
predecessor genealogy.
