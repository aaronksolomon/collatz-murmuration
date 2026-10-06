# Selected canonical draft — intrinsic prime-carrier reuse

Date: 2026-10-02. Delivery status: owned integration draft, not yet canonical.
Suggested destination: append to
`docs/research/integer-admissibility/direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md`
as **RBN-R13**. The current file ends at RBN-R12; a repository search found
no existing RBN-R13. Root must recheck namespace availability at integration.
This selection is standalone and does not inherit a coprime-row hypothesis.

Provenance: [PUMA10/15 FT7](../../2026-10-02-cr10-PUMA10-15-work.md#m4),
independently reviewed in [MART10/01](../../2026-10-02-cr10-MART10-01-rev.md).
The singleton-carrier case below uses the same proof with one full-cycle
block; it makes explicit a case not stated in PUMA's repeated-carrier setup.
The final assembled selection requires integrator semantic review.

## RBN-R13 — Intrinsic prime-carrier reuse budget

**Status: Proved.**

Let $X_0,\ldots,X_{u-1}$ be the distinct positive odd states, in cyclic order,
of one positive integer Collatz cycle taken at its least period. Write

```math
2^{e_i}X_{i+1}=3X_i+1,\qquad e_i=\nu_2(3X_i+1)\ge1,
\qquad X_u=X_0,
\qquad n=\sum_{i=0}^{u-1}e_i,\qquad z=n-u.
\tag{RBN-R13.1}
```

Thus $n$ is the number of physical steps for the convention
$T_0(x)=x/2$, $T_1(x)=(3x+1)/2$, and $u$ is the number of odd steps.
Put $D=2^n-3^u>0$ and $\Lambda=2^n/3^u>1$. No assumption
$\gcd(n,u)=1$ is needed. For an odd prime $p$, define

```math
r_p:=\#\{i\in\{0,\ldots,u-1\}:p\mid X_i\}.
\tag{RBN-R13.2}
```

**Bound Result.** For every such prime with $r_p\ge1$,

```math
p^{r_p}<2^z3^u,
\qquad
r_p<\frac{z\log2+u\log3}{\log p}.
\tag{RBN-R13.3}
```

In particular,

```math
p\ge(2^z3^u)^{1/2}\quad\Longrightarrow\quad r_p\le1.
\tag{RBN-R13.4}
```

These statements include primes dividing $D$. If $r_p=0$, the logarithmic
upper bound in RBN-R13.3 is also true, since its right side is positive.

### Proof

Order the $r=r_p\ge1$ carrier phases cyclically, and partition the entire
cycle into the consecutive arcs from each carrier to the next. For $r=1$,
use the single full-cycle arc. Let arc $s$ have $\ell_s\ge1$ odd steps,
total exponent $E_s$, and positive affine numerator $C_s$. Then

```math
\sum_{s=1}^{r}\ell_s=u,\qquad \sum_{s=1}^{r}E_s=n,
\qquad
2^{E_s}X_{\mathrm{end}(s)}
=3^{\ell_s}X_{\mathrm{start}(s)}+C_s.
\tag{RBN-R13.5}
```

Both endpoints are divisible by $p$, including for the full-cycle arc, so
$p\mid C_s$ and $p\le C_s$.

For any one arc with exponents $a_0,\ldots,a_{\ell-1}\ge1$, define
$F_0=0$ and $F_t=\sum_{j=0}^{t-1}a_j$, with $E=F_\ell$.
Iteration of RBN-R13.1 gives

```math
C=\sum_{t=0}^{\ell-1}3^{\ell-1-t}2^{F_t}.
\tag{RBN-R13.6}
```

Since $F_t\le E-(\ell-t)$,

```math
0<C
\le 2^{E-\ell}\sum_{t=0}^{\ell-1}3^{\ell-1-t}2^t
=2^{E-\ell}(3^\ell-2^\ell)
<2^{E-\ell}3^\ell.
\tag{RBN-R13.7}
```

Multiplying $p\le C_s<2^{E_s-\ell_s}3^{\ell_s}$ over the disjoint arcs
and using RBN-R13.5 proves RBN-R13.3. If $r_p\ge2$, that inequality
requires $p^2<2^z3^u$, proving RBN-R13.4. No division by $D$ occurs.

### Orbit-ceiling scale consequences

**Imported proved input (RBN-R1.1).** On the hypothetical positive-cycle
domain of RBN-R1, let $m_A$ be the row's AB mechanical floor. The imported
AB minimax inequality is $\min X\le m_A$, and RBN-R1.1 supplies the common
phase ceiling

```math
X_i\le B_{\mathrm{orb}}
:=\left(\frac32\right)^u(m_A+1)-1.
\tag{RBN-R13.8}
```

Here $m_A\ge\min X\ge1$, so in particular
$B_{\mathrm{orb}}>(3/2)^u-1$. The explicit polynomial upper estimate for
$m_A$ is not needed. This subsection applies only when this imported
ceiling is licensed for the cycle under consideration.

**Bound Result.** Fix a real constant $M\ge1$. There exists $U(M)$ such
that every cycle above with $u\ge U(M)$ and $z<u$ satisfies

```math
p>B_{\mathrm{orb}}/M\quad\Longrightarrow\quad r_p\le4.
\tag{RBN-R13.9}
```

If in addition $1<\Lambda\le L$ for a fixed constant $L>1$, there is
$U(M,L)$ such that every such cycle with $u\ge U(M,L)$ satisfies

```math
p>B_{\mathrm{orb}}/M\quad\Longrightarrow\quad r_p\le3.
\tag{RBN-R13.10}
```

The second assertion does not require the separate inequality $z<u$.

**Proof.** Absent primes have $r_p=0$, so suppose $r_p\ge1$. For
sufficiently large $u$, the quantity

```math
d_u:=u\log(3/2)+\log\left(1-(2/3)^u\right)-\log M
\tag{RBN-R13.11}
```

is positive. The rough-prime threshold implies $\log p>d_u$. Under
$z<u$, RBN-R13.3 therefore gives

```math
r_p<\frac{u\log6}{d_u}
\longrightarrow \frac{\log6}{\log(3/2)}<5,
\tag{RBN-R13.12}
```

where the limit refers to the displayed upper-bound expression. It is
eventually below five, proving the integer bound $r_p\le4$ uniformly in
the row and in $m_A$.

For bounded $\Lambda$, the exact identity
$z\log2=u\log(3/2)+\log\Lambda$ gives instead

```math
r_p<\frac{u\log(9/2)+\log L}{d_u}
\longrightarrow\frac{\log(9/2)}{\log(3/2)}<4.
\tag{RBN-R13.13}
```

This is eventually below four, giving $r_p\le3$. The displayed bounds
also show precisely the dependence of the size thresholds on $M,L$.

**Scope.** These are bounds on the number of actual odd states carrying a
specified prime, not on its valuation or the number of available states in
a relaxed inventory. They do not force a prime above $B_{\mathrm{orb}}/M$
to occur, do not forbid globally smooth cycles, and do not identify the
phase of a carrier. No hypothesis of all-state roughness, exact-product
relaxation, or a closed factor-transport component is used. No row or
nontrivial cycle is excluded without an additional compulsory carrier
demand exceeding the stated bounds.
