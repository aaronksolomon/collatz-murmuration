# Signed Descent Noncoprime Results

Date: 2026-08-01

Status: active proved-results layer for the noncoprime signed-descent
extension

Scope: exact torsion-sheet semimodules, finite sheet gaps, all-row descent
rank, removable-filter paths, full-$D$ sheet neutrality, a sparse sheet
descent boundary, the rank-$d$ scalar flat shadow, sheet-graded toric
presentation, proper sheet-period reduction, and the all-row positive descent
floor; no high-rank cycle exclusion

Governing work ledger:
[`signed-descent-noncoprime-work.md`](./signed-descent-noncoprime-work.md)

Proof and scope audit:
[`signed-descent-noncoprime-proof-audit.md`](./signed-descent-noncoprime-proof-audit.md)

Empirical calibration:
[`signed-descent-noncoprime-emp-results.md`](./signed-descent-noncoprime-emp-results.md)

This file follows
[`docs/research/results-file-standard.md`](../../results-file-standard.md),
including its stable-label, status, scope, derivation, and reusable
named-subresult rules.

SDN-R1--SDN-R7 use no external literature. SDN-R8 logically relies on
external theorems routed through the internal NDC-R10.8, CC-R11, and IA-R9.0
imports. The authoritative claim-locator register is
[`sources.md`](./sources.md).

## External Import Boundary

SDN-R1--SDN-R7 are internally proved from the displayed repository algebra
and combinatorics. SDN-R8 additionally uses:

- Thomas Brox, “Collatz Cycles with Few Descents,” *Acta Arithmetica*
  **92**(2) (2000), 181--188, Lemma 3.1 and the quantitative estimate used in
  Theorem 1.1; [DOI and publisher record](https://doi.org/10.4064/aa-92-2-181-188),
  [lawful full text](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9229.pdf);
- the explicit two-logarithm estimate imported as CC-R11 from Rhin through
  Simons--de Weger, with exact records and locators in `sources.md`;
- Christian Hercher, “There Are No Collatz $m$-Cycles with $m\le91$,”
  *Journal of Integer Sequences* **26** (2023), Article 23.3.5,
  Corollary 29; [journal full text](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf);
  and
- David Bařina, “Improved Verification Limit for the Convergence of the
  Collatz Conjecture,” *Journal of Supercomputing* **81** (2025), Article
  810, Table 10 and conclusion;
  [DOI and publisher record](https://doi.org/10.1007/s11227-025-07337-0),
  [open full text](https://www.vut.cz/www_base/vav_priloha.php?prilohaID=298514&vavID=197809).

The last two sources enter only through IA-R9.0. No empirical result from this
workspace enters SDN-R8.

## 1. Setting And Imported Foundations

Fix

```math
1\le u<n,
\qquad
z:=n-u,
\qquad
0<z<u,
\qquad
d:=\gcd(u,z)>1.
```

Write

```math
(n,u,z)=d(n_0,u_0,z_0),
\qquad
\gcd(u_0,z_0)=1,
```

and choose $c,k\in\mathbb Z$ with

```math
cu_0+kz_0=1.
\tag{SDN-1.1}
```

For $0\le t\le u$, put

```math
\lambda_t:=\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
\qquad
\bar r_t:=tz_0-u_0\lambda_t,
```

```math
s_t\equiv-ct-k\lambda_t\pmod d,
\qquad
a_t:=\lambda_{t+1}-\lambda_t.
\tag{SDN-1.2}
```

Indices on $a_t,L_t,g_t$ are cyclic modulo $u$. A normalized legal profile is

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
g_t:=a_t+L_t-L_{t+1}\ge0.
\tag{SDN-1.3}
```

The following facts are imported under their exact hypotheses:

1. IA-R1.0 and RT-R2 give, for $D:=2^n-3^u>0$, the twisted sheet Knight ring

   ```math
   \mathscr K_d
   =
   \mathbb Z[S,S^{-1},Y]
   /(S^d-1,\;Y^{u_0}-2S^k),
   \qquad
   h:=2S^cY^{z_0}-3,
   ```

   the unimodular temporal basis $e_t$, and
   $\mathscr K_d/h\mathscr K_d\cong\mathbb Z/D\mathbb Z$.
2. RT-R4 gives the split inner/outer boundary and its prime-power
   completeness; RT-R6 identifies the reduced determinant
   $D_0=2^{n_0}-3^{u_0}$, geometric cofactor $S_d=D/D_0$, and splitting
   boundary $\gcd(D_0,S_d)=\gcd(D_0,d)$.
3. CTF-R13 gives the fixed-clock legal cell lattice. SDP-R18--SDP-R18e give
   its coprime numerical-semigroup realization, flat core, generator rank,
   and principal-cone path valuation.
4. SDP-R18c proves the cap-filling and generator-excess clock identities
   without a coprimality hypothesis; only its old semimodule interpretation
   was coprime.
5. IA-R1.0 gives the Smith form of every cyclic dyadic/ternary transfer
   matrix. SDP-R18b supplies the coprime toric presentation and its Collatz
   column gauge.

The combinatorial statements below do not require a sign for $D$. Statements
using the full modular character retain the proved positive-$D$ scope of
IA-R1.0/RT-R2.

## SDN-R1. Torsion-Sheet Semimodule And Legal-Profile Bijection

**Status: Proved for every normalized legal profile in the setting above;
no determinant-sign hypothesis is used.**

Define the additive sheet degree group and its two positive degrees by

```math
G_d^{\mathrm{sh}}
:=
(\mathbb Z/d\mathbb Z)\times\mathbb Z,
```

```math
\boldsymbol p:=(-k,u_0),
\qquad
\boldsymbol q:=(c,z_0),
\qquad
\tau_{\mathrm{sh}}:=(1,0).
\tag{SDN-R1.1}
```

Then

```math
u_0\boldsymbol q-z_0\boldsymbol p=\tau_{\mathrm{sh}},
\qquad
z\boldsymbol p=u\boldsymbol q.
\tag{SDN-R1.2}
```

The two degrees generate $G_d^{\mathrm{sh}}$, and their only integral
relation is generated by $(z,-u)$.

Put

```math
\theta_t:=(-s_t,\bar r_t)
=t\boldsymbol q-\lambda_t\boldsymbol p,
\tag{SDN-R1.3}
```

```math
\Gamma_d^{\mathrm{sh}}
:=
\mathbb N\boldsymbol p+\mathbb N\boldsymbol q,
\qquad
\mathsf P_d^{\mathrm{sh}}
:=
\bigcup_{t=0}^{u-1}
(\theta_t+\mathbb N\boldsymbol p).
\tag{SDN-R1.4}
```

For a legal profile $L$, define its sheet Apéry anchors and semimodule by

```math
\omega_t:=\theta_t+L_t\boldsymbol p,
\qquad
\Delta_L^{\mathrm{sh}}
:=
\bigcup_{t=0}^{u-1}
(\omega_t+\mathbb N\boldsymbol p).
\tag{SDN-R1.5}
```

The exact seam identity is

```math
\boxed{
\omega_t+\boldsymbol q
=
\omega_{t+1}+g_t\boldsymbol p.
}
\tag{SDN-R1.6}
```

Consequently $L\mapsto\Delta_L^{\mathrm{sh}}$ is an order-reversing
bijection

```math
\boxed{
\operatorname{Legal}(a)
\longleftrightarrow
\left\{
\Delta:
\Gamma_d^{\mathrm{sh}}\subseteq\Delta\subseteq\mathsf P_d^{\mathrm{sh}},
\quad
\Delta+\Gamma_d^{\mathrm{sh}}\subseteq\Delta
\right\}.
}
\tag{SDN-R1.7}
```

It satisfies

```math
L\le M
\iff
\Delta_M^{\mathrm{sh}}\subseteq\Delta_L^{\mathrm{sh}},
```

```math
\Delta_{L\wedge M}^{\mathrm{sh}}
=
\Delta_L^{\mathrm{sh}}\cup\Delta_M^{\mathrm{sh}},
\qquad
\Delta_{L\vee M}^{\mathrm{sh}}
=
\Delta_L^{\mathrm{sh}}\cap\Delta_M^{\mathrm{sh}}.
\tag{SDN-R1.8}
```

Define the finite sheet-gap poset

```math
\operatorname{Gap}_d^{\mathrm{sh}}
:=
\mathsf P_d^{\mathrm{sh}}\setminus\Gamma_d^{\mathrm{sh}},
```

ordered by $x\preceq_{\mathrm{sh}}y$ when
$y-x\in\Gamma_d^{\mathrm{sh}}$. The cell map

```math
\boxed{
(t,h)
\longmapsto
\theta_t+(h-1)\boldsymbol p
}
\tag{SDN-R1.9}
```

is a poset isomorphism from the complete CTF fixed-clock cell poset to
$\operatorname{Gap}_d^{\mathrm{sh}}$. Under it,

```math
\boxed{
\mathsf P_d^{\mathrm{sh}}\setminus\Delta_L^{\mathrm{sh}}
=
\left\{
\theta_t+(h-1)\boldsymbol p:
1\le h\le L_t
\right\}.
}
\tag{SDN-R1.10}
```

The total sheet-gap count is

```math
\boxed{
\left|\operatorname{Gap}_d^{\mathrm{sh}}\right|
=
\frac{(u-1)(z-1)+(d-1)}2.
}
\tag{SDN-R1.11}
```

### Proof

Equation (SDN-1.1) gives the first identity in (SDN-R1.2). Multiplying by
$d$ gives the second because $u=du_0$ and $z=dz_0$. If
$A\boldsymbol p+B\boldsymbol q=0$, the second coordinate gives
$Au_0+Bz_0=0$, hence $(A,B)=m(z_0,-u_0)$. The first coordinate then equals
$-m(kz_0+cu_0)=-m$ modulo $d$, so $d\mid m$. Thus every relation is a
multiple of $(z,-u)$. The torsion generator $\tau_{\mathrm{sh}}$ is in the
group generated by $\boldsymbol p,\boldsymbol q$; a Bézout combination of
their second coordinates, followed by a multiple of
$\tau_{\mathrm{sh}}$, gives $(0,1)$. Hence they generate the whole group.

The definitions in (SDN-1.2) give

```math
\theta_{t+1}
=
\theta_t+\boldsymbol q-a_t\boldsymbol p,
\qquad
\theta_u=\theta_0.
```

The $u$ rays $\theta_t+\mathbb Z\boldsymbol p$ are distinct: equality of
two such rays would give a proper relation between $\boldsymbol p$ and
$\boldsymbol q$, contradicting the relation calculation above. Every
element $A\boldsymbol p+B\boldsymbol q\in\Gamma_d^{\mathrm{sh}}$ can be
written with $B=t+mu$, $0\le t<u$, and then lies on the $t$th ray at or
above $\theta_t+\lambda_t\boldsymbol p$. Thus
$\Gamma_d^{\mathrm{sh}}\subseteq\mathsf P_d^{\mathrm{sh}}$.

Normalized legality gives
$0\le L_t\le\lambda_t$: the upper bound follows by summing
$L_{j+1}\le L_j+a_j$ from $L_0=0$. Hence (SDN-R1.5) lies between the two
ambient sets. Closure under $\boldsymbol p$ is automatic, while closure
under $\boldsymbol q$ is exactly (SDN-R1.6), hence exactly $g_t\ge0$.
Conversely, an intermediate semimodule has a unique least point
$\theta_t+L_t\boldsymbol p$ on every ray. The two ambient inclusions give
$0\le L_t\le\lambda_t$, and closure under $\boldsymbol q$ gives
$g_t\ge0$. This proves the bijection and order formulas.

The missing points of the $t$th ray are
$\theta_t+(h-1)\boldsymbol p$, $1\le h\le\lambda_t$. Addition by
$\boldsymbol p$ and $\boldsymbol q$ gives exactly the vertical and slanted
CTF predecessor edges, proving (SDN-R1.9)--(SDN-R1.10). Finally,

```math
\sum_{t=1}^{u-1}\left\lfloor\frac{tz}{u}\right\rfloor
=
\frac{(u-1)(z-1)+(d-1)}2,
```

the standard floor-sum identity obtained by pairing residues $tz\bmod u$
and counting the $d-1$ interior zero residues. This proves
(SDN-R1.11). $\square$

For $d=1$, $G_d^{\mathrm{sh}}=\mathbb Z$,
$\mathsf P_d^{\mathrm{sh}}=\mathbb N$, and SDN-R1 is exactly SDP-R18's
numerical-semigroup dictionary.

### SDN-R1a. Sheet-Frobenius Coordinates And Resonant Antichain

**Status: Proved on the SDN-R1 sheet-gap poset.**

Every sheet gap has unique coordinates

```math
\boxed{
\Phi_d^{\mathrm{sh}}(a,b)
:=
z\boldsymbol p-a\boldsymbol p-b\boldsymbol q,
}
\tag{SDN-R1a.1}
```

where

```math
1\le a<z,
\qquad
1\le b<u,
\qquad
au+bz\le uz.
\tag{SDN-R1a.2}
```

The order is reverse product order:

```math
\boxed{
\Phi_d^{\mathrm{sh}}(a,b)
\preceq_{\mathrm{sh}}
\Phi_d^{\mathrm{sh}}(a',b')
\iff
a\ge a',
\quad
b\ge b'.
}
\tag{SDN-R1a.3}
```

Finite joins are coordinatewise minima. The weak-boundary cases in
(SDN-R1a.2) are exactly

```math
(a,b)
=
(\ell z_0,(d-\ell)u_0),
\qquad
1\le\ell<d,
```

and they give

```math
\boxed{
\Phi_d^{\mathrm{sh}}
(\ell z_0,(d-\ell)u_0)
=
\ell\tau_{\mathrm{sh}}.
}
\tag{SDN-R1a.4}
```

These $d-1$ pure-sheet gaps form a distinguished antichain of minimal
elements and correspond to the bottom cells $(\ell u_0,1)$.

**Proof.** Put $t=u-b$. Using
$u\boldsymbol q=z\boldsymbol p$ gives

```math
\Phi_d^{\mathrm{sh}}(a,b)
=
\theta_{u-b}
+
(\lambda_{u-b}-a)\boldsymbol p.
```

Condition (SDN-R1a.2) is exactly
$0\le\lambda_{u-b}-a<\lambda_{u-b}$, so this is precisely the unique cell
on ray $u-b$. This proves existence and uniqueness. The difference of two
coordinate points is

```math
(a-a')\boldsymbol p+(b-b')\boldsymbol q.
```

If it lies in $\Gamma_d^{\mathrm{sh}}$, the only-relation calculation in
SDN-R1, together with $|a-a'|<z$ and $|b-b'|<u$, forces both displayed
coefficients to be nonnegative. This proves (SDN-R1a.3) and the join rule.

Equality $au+bz=uz$ reduces to
$u_0a+z_0b=du_0z_0$. Coprimality gives
$a=\ell z_0$ and $b=(d-\ell)u_0$, $1\le\ell<d$. Substitution and
$u_0\boldsymbol q-z_0\boldsymbol p=\tau_{\mathrm{sh}}$ give
(SDN-R1a.4). Increasing either coordinate leaves the allowed region, so
each equality point is minimal; their coordinates run in opposite
directions, so they are incomparable. $\square$

## SDN-R2. All-Row Generator Rank And Principal Sheet-Path Valuation

**Status: Proved for every SDN-R1 legal profile and every interval in its
legal lattice.**

The sheet Apéry anchor immediately after phase $t$ is minimal over
$\Gamma_d^{\mathrm{sh}}$ exactly at a positive gap:

```math
\boxed{
\omega_{t+1}
\text{ is a minimal }\Gamma_d^{\mathrm{sh}}\text{-generator}
\iff
g_t>0.
}
\tag{SDN-R2.1}
```

Consequently

```math
\boxed{
\mu_{\Gamma_d^{\mathrm{sh}}}(\Delta_L^{\mathrm{sh}})
=
\delta(L)
:=
\#\{t:g_t>0\}.
}
\tag{SDN-R2.2}
```

Thus SDP-R18c has an all-row semimodule meaning. For a legal cap deletion
$L'$, with $b_h(L)$ thick exits,

```math
\mu_{\Gamma_d^{\mathrm{sh}}}(\Delta_{L'}^{\mathrm{sh}})
=
\mu_{\Gamma_d^{\mathrm{sh}}}(\Delta_L^{\mathrm{sh}})+b_h(L).
\tag{SDN-R2.3}
```

For $M<L$, let

```math
I(L):=\mathsf P_d^{\mathrm{sh}}\setminus\Delta_L^{\mathrm{sh}},
\qquad
F_{L/M}:=I(L)\setminus I(M).
```

Then $F_{L/M}$ is an upper filter in the induced sheet-gap poset, and every
nonempty upper filter gives a unique legal child. Its unique minimal
antichain is

```math
\operatorname{Min}_{\mathrm{sh}}(F)
=
\{x\in F:x-\boldsymbol p\notin F,
\ x-\boldsymbol q\notin F\}.
\tag{SDN-R2.4}
```

The endpoint formula of SDP-R18d remains valid. With
$R_t:=L_t-M_t$, $g_t^M:=a_t+M_t-M_{t+1}$, and $R_0=0$,

```math
\boxed{
\operatorname{fgen}_L(M)
=
\#\left\{
1\le t<u:
R_t>0,
\quad
R_{t-1}=0\ \text{or}\ g_{t-1}^M>0
\right\}.
}
\tag{SDN-R2.5}
```

For $c\in I:=I(L)$, write

```math
U_I(c):=\{x\in I:c\preceq_{\mathrm{sh}}x\}.
```

Let a filter have minimal generators
$c_i=\Phi_d^{\mathrm{sh}}(a_i,b_i)$ ordered by

```math
a_1<\cdots<a_r,
\qquad
b_1>\cdots>b_r.
```

For any additive weight $w:I\to A$ into an abelian group, put
$P_{I,c}^{w}:=\sum_{x\in U_I(c)}w(x)$. Then

```math
\boxed{
\sum_{x\in F}w(x)
=
\sum_{i=1}^rP_{I,c_i}^{w}
-
\sum_{i=1}^{r-1}P_{I,c_i\vee c_{i+1}}^{w},
}
\tag{SDN-R2.6}
```

where a join term is zero when the join does not lie in $I$. Thus every
$r$-generated sheet filter has a path valuation of at most $2r-1$ principal
sheet-cone tokens.

### Proof

The anchor $\omega_{t+1}$ cannot be reduced by $\boldsymbol p$, by its
definition as the least point on its ray. From (SDN-R1.6),

```math
\omega_{t+1}-\boldsymbol q
=
\omega_t-g_t\boldsymbol p.
```

This lies in $\Delta_L^{\mathrm{sh}}$ exactly when $g_t=0$. Any
nontrivial semigroup reduction involving $\boldsymbol q$ begins with such a
subtraction, proving (SDN-R2.1)--(SDN-R2.2). Equation (SDN-R2.3) is the
clock identity SDP-R18c.2 interpreted through (SDN-R2.2).

SDN-R1 identifies legal ideals with down-sets. Differences of nested
down-sets are upper filters, and deleting an upper filter leaves a down-set.
Every finite upper filter is generated by its unique minimal antichain. The
cell predecessor calculation is unchanged from SDP-R18d and gives
(SDN-R2.5).

Finally, SDN-R1a makes the sheet-gap order a reverse product order. For
$i<j$, $c_i\vee c_j=\Phi_d^{\mathrm{sh}}(a_i,b_j)$; every nonadjacent
overlap lies in each intervening cone. At a point covered by $m$ consecutive
cones, the right side of (SDN-R2.6) counts $m-(m-1)=1$. This proves the
path identity for every additive weight. $\square$

The coprime rational-Narayana distribution does not extend by the same
rotation division: noncoprime cyclic compositions can have stabilizers. No
all-row rank distribution is claimed.

## SDN-R3. Flat Sheet-Gap Valuation And Exact Full-$D$ Neutrality

**Status: The valuation identity is proved on every SDN-R1 row. The modular
neutrality criterion is proved for $D>0$ through IA-R1.0/RT-R2.**

Assume $D>0$ for the modular clauses and retain the RT basis

```math
e_t=S^{s_t}Y^{u_0-1-\bar r_t}.
```

Let

```math
\mathscr K_d^{\mathrm{loc}}
:=
\mathscr K_d\otimes_{\mathbb Z}\mathbb Z[1/2].
```

Here $Y$ is a unit. For $x=(\sigma,r)\in G_d^{\mathrm{sh}}$, define

```math
\mathbf m_x:=S^\sigma Y^r
\in\mathscr K_d^{\mathrm{loc}}.
```

If $x=\theta_t+(h-1)\boldsymbol p$ is the cell $(t,h)$, then

```math
\boxed{
e_t
=
2^{h-1}Y^{u_0-1}\mathbf m_x^{-1}.
}
\tag{SDN-R3.1}
```

Define the flat sheet-gap enumerator

```math
\mathcal Q_L^{\mathrm{sh}}
:=
\sum_{x\in I(L)}\mathbf m_x^{-1}.
\tag{SDN-R3.2}
```

It is a $0/1$ monomial valuation and satisfies

```math
\boxed{
\mathcal Q_{L\wedge M}^{\mathrm{sh}}
+
\mathcal Q_{L\vee M}^{\mathrm{sh}}
=
\mathcal Q_L^{\mathrm{sh}}
+
\mathcal Q_M^{\mathrm{sh}}.
}
\tag{SDN-R3.3}
```

Choose one common integer $H\ge\max(L,M)$ and define the integral dense
representative

```math
\mathcal V_L^{[H]}
:=
\Psi_d\bigl((2^{H-L_t})_t\bigr)
\in\mathscr K_d.
\tag{SDN-R3.4}
```

Then

```math
\boxed{
\mathcal V_L^{[H]}
=
\mathcal V_0^{[H]}
-
2^{H-1}Y^{u_0-1}\mathcal Q_L^{\mathrm{sh}}.
}
\tag{SDN-R3.5}
```

Although the enumerator is written in the localization, the scaled right
side lies in the integral ring.

For a removable filter $F=F_{L/M}$, put

```math
\mathcal G_F^{\mathrm{sh}}
:=
\sum_{x\in F}\mathbf m_x^{-1}.
```

Let the RT scalar character be

```math
\chi_D(S)=\sigma:=3^{u_0}2^{-n_0},
\qquad
\chi_D(Y)=\gamma:=2^{c-k}3^k
\pmod D.
\tag{SDN-R3.6}
```

Then

```math
\boxed{
L\text{ and }M\text{ have the same homogenized obstruction class}
\iff
\chi_D(\mathcal G_F^{\mathrm{sh}})=0\pmod D.
}
\tag{SDN-R3.7}
```

In particular, if $L$ is obstruction zero, then $M$ is obstruction zero
exactly when the sheet filter is neutral in (SDN-R3.7).

Combining with SDN-R2, define the principal token

```math
\tau_{L,D}^{\mathrm{sh}}(c)
:=
\chi_D\left(
\sum_{x\in U_{I(L)}(c)}\mathbf m_x^{-1}
\right).
```

For the ordered minimal antichain $c_1,\ldots,c_r$,

```math
\boxed{
F\text{ is neutral}
\iff
\sum_{i=1}^r\tau_{L,D}^{\mathrm{sh}}(c_i)
-
\sum_{i=1}^{r-1}
\tau_{L,D}^{\mathrm{sh}}(c_i\vee c_{i+1})
=0\pmod D.
}
\tag{SDN-R3.8}
```

**Proof.** For the displayed cell,

```math
\mathbf m_xe_t
=
S^{-k(h-1)}Y^{u_0h-1}
=
2^{h-1}Y^{u_0-1},
```

which proves (SDN-R3.1). The cell bijection makes
$\mathcal Q_L^{\mathrm{sh}}$ a $0/1$ ideal enumerator and proves the lattice
valuation. In temporal coordinate $t$,

```math
2^H-2^{H-L_t}
=
\sum_{h=1}^{L_t}2^{H-h}.
```

Apply (SDN-R3.1), sum over cells, and apply $\Psi_d$ to obtain
(SDN-R3.5). Subtract the formulas for $L$ and $M$:

```math
\mathcal V_M^{[H]}-\mathcal V_L^{[H]}
=
2^{H-1}Y^{u_0-1}\mathcal G_F^{\mathrm{sh}}.
```

IA-R1.0/RT-R2 identify the cokernel with scalar evaluation modulo $D$.
The common factor evaluates to a unit because $D$ is odd. This proves
(SDN-R3.7); SDN-R2.6 proves (SDN-R3.8). $\square$

RT-R4 may now be applied without losing the source: at a prime power
$p^e\mid D_0$, the inner $Y$-boundary is complete; at a prime power
$p^e\mid D$ with $p\nmid D_0$, the outer $S$-boundary is complete. Their
signed components are not independent positive cones.

## SDN-R4. Integral Sheeted Descent Boundary And Full Obstruction Equivalence

**Status: The boundary identity is proved for every SDN-R1 legal profile.
Its full-cokernel interpretation is proved for $D>0$ through RT-R2.**

Fix $H\ge\max_tL_t$ and put

```math
\varphi_t^{[H]}
:=
2^{H-L_t}e_t
\in\mathscr K_d,
\qquad
\mathcal V_L^{[H]}=\sum_t\varphi_t^{[H]}.
```

The termwise descent recurrence is

```math
\boxed{
2^{g_t}\varphi_t^{[H]}
=
S^cY^{z_0}\varphi_{t+1}^{[H]}.
}
\tag{SDN-R4.1}
```

Define the integral sheet descent boundary

```math
\mathcal B_{L,H}^{\mathrm{sh}}
:=
\sum_t\varphi_t^{[H]}(2^{g_t}-1)
=
\sum_{t:g_t>0}\varphi_t^{[H]}(2^{g_t}-1).
\tag{SDN-R4.2}
```

Then

```math
\boxed{
\mathcal B_{L,H}^{\mathrm{sh}}
=
(S^cY^{z_0}-1)\mathcal V_L^{[H]}.
}
\tag{SDN-R4.3}
```

Moreover,

```math
\boxed{
\mathcal V_L^{[H]}\in h\mathscr K_d
\iff
\mathcal B_{L,H}^{\mathrm{sh}}\in h\mathscr K_d.
}
\tag{SDN-R4.4}
```

Thus the dense lifted-height character and the sparse positive-gap sheet
boundary are exact presentations of the same full-$D$ obstruction on every
positive noncoprime row.

**Proof.** RT-R2's temporal basis identity is

```math
S^cY^{z_0}e_{t+1}=2^{a_t}e_t.
```

Multiply by $2^{H-L_{t+1}}$ and use
$g_t=a_t+L_t-L_{t+1}$ to obtain (SDN-R4.1). Summing and cyclically shifting
the first terms gives (SDN-R4.3). The forward implication in
(SDN-R4.4) is immediate. Conversely,

```math
2(S^cY^{z_0}-1)=h+1.
```

If $\mathcal B=hW$, then
$\mathcal V=2\mathcal B-h\mathcal V=h(2W-\mathcal V)$, proving the reverse
implication integrally. $\square$

For $d=1$, a monomial change of orientation and a common dyadic unit recover
SDP-R3's descent boundary. For $d>1$, no scalar primitive Knight unit can
replace the sheet variables without losing the cofactor.

## SDN-R5. Rank-$d$ Flat Core And Exact Reduced Gate

**Status: The formal factorization and flatness are proved for every SDN-R1
profile. The reduced modular gate is proved for $D>0$.**

Let $T$ be an independent Laurent variable. Write $t=ju_0+r$ with
$0\le j<d$ and $0\le r<u_0$, and put

```math
\overline{\mathcal P}_L(T)
:=
\sum_{j=0}^{d-1}\sum_{r=0}^{u_0-1}
T^{-u_0L_{ju_0+r}-\bar r_r}.
\tag{SDN-R5.1}
```

There is a unique Laurent polynomial
$\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;T)$ such that

```math
\boxed{
\overline{\mathcal P}_L(T)
=
[u_0]_T\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;T).
}
\tag{SDN-R5.2}
```

The compressed scalar boundary

```math
\overline B_L(T)
:=
\sum_t
T^{-u_0L_t-\bar r_t}
(T^{u_0g_t}-1)
```

satisfies

```math
\boxed{
\overline B_L(T)
=
(T-1)[u_0]_T[z_0]_T
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;T).
}
\tag{SDN-R5.3}
```

For each temporal sheet $j$, the $u_0$ exponents in (SDN-R5.1) form a
complete residue transversal modulo $u_0$. Its quotient by $[u_0]_T$ is
flat with coefficients in $\{-1,0,1\}$ and value one at $T=1$. Therefore

```math
\boxed{
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;1)=d,
\qquad
\operatorname{coeff}
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;T)
\subseteq[-d,d]\cap\mathbb Z.
}
\tag{SDN-R5.4}
```

There is also a canonical legal-layer decomposition. At each reduced phase
$r$, sort the multiset

```math
\{L_{ju_0+r}:0\le j<d\}
```

as

```math
H_r^{(1)}\le\cdots\le H_r^{(d)}.
```

Each $H^{(q)}$ is a cyclic legal profile on the reduced coprime clock, and

```math
\boxed{
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;T)
=
\sum_{q=1}^d
\operatorname{Core}_{\mathrm{desc}}(H^{(q)};T),
}
\tag{SDN-R5.5}
```

where a layer with positive minimum uses the corresponding monomial translate
of the normalized coprime core.

Let

```math
D_0:=2^{n_0}-3^{u_0},
```

and let $\gamma_0$ be the primitive-row Knight unit modulo $D_0$. Full
obstruction zero implies the exact reduced gate

```math
\boxed{
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;\gamma_0)
=0\pmod{D_0}.
}
\tag{SDN-R5.6}
```

This implication is not reversible and does not imply that any individual
temporal sheet or sorted layer is zero modulo $D_0$.

### Proof

Within one temporal sheet, the exponents in (SDN-R5.1) are distinct and
cover every residue modulo $u_0$. Hence their sum is divisible by
$[u_0]_T$. More explicitly, if $A$ is this transversal, then

```math
\frac{\sum_{a\in A}T^a}{[u_0]_T}
=
(1-T)
\sum_{a\in A}\sum_{m\ge0}T^{a+mu_0}.
```

The double sum is the indicator of one cofinite ray in each residue class,
so its first difference is finite and has coefficients in
$\{-1,0,1\}$. Its value at one is one. Summing the $d$ sheets proves
(SDN-R5.2) and (SDN-R5.4).

The recurrence for $\bar r_t$ gives

```math
\overline B_L(T)
=
(T^{z_0}-1)\overline{\mathcal P}_L(T),
```

which proves (SDN-R5.3). To obtain the sorted layers, observe that legality
gives a bijective matching from the heights at phase $r$ to those at phase
$r+1$ in which every target is at most its source plus $a_r$. The same
inequality holds for every pair of order statistics. At the block seam, the
cyclic sheet shift preserves the multiset. Thus every sorted layer is legal,
and regrouping the same monomials proves (SDN-R5.5).

Finally, augmentation $S\mapsto1$ sends the RT ring and $h$ to the primitive
coprime ring and $2Y^{z_0}-3$. The augmented dense representative is a unit
multiple of $\overline{\mathcal P}_L(\gamma_0)$. The factor
$[u_0]_{\gamma_0}$ is a unit by the coprime Knight identities, proving
(SDN-R5.6). $\square$

In the original scalar variable $Y$, the old formal boundary factorization is

```math
B_L(Y)
=
(Y^d-1)[u_0]_{Y^d}[z_0]_{Y^d}
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;Y^d).
```

Its mass $d$ and coefficient collisions are exactly why the coprime scalar
core does not extend as a faithful normalized full-$D$ obstruction.

### SDN-R5a. Sorted-Layer Rank And Exact Braid Defect

**Status: Proved for every SDN-R5 sorted-layer decomposition; no determinant
or modular hypothesis is used.**

For the sorted layers in SDN-R5, put

```math
\widehat g_{q,r}
:=
a_r+H_r^{(q)}-H_{r+1}^{(q)},
\qquad
\delta_q
:=
\#\{r:\widehat g_{q,r}>0\},
```

```math
\kappa_q:=z_0-\delta_q,
\qquad
\kappa(L):=z-\delta(L).
```

Define the braid defect by

```math
\varepsilon_{\mathrm{br}}(L)
:=
\sum_{q=1}^d\delta_q-\delta(L).
```

Then

```math
\boxed{
\varepsilon_{\mathrm{br}}(L)
=
\kappa(L)-\sum_{q=1}^d\kappa_q
\ge0.
}
\tag{SDN-R5a.1}
```

Consequently,

```math
\boxed{
\max_q\delta_q
\ge
\left\lceil\frac{\delta(L)}d\right\rceil,
\qquad
\delta_q\ge z_0-\kappa(L)
\quad\text{for every }q.
}
\tag{SDN-R5a.2}
```

Thus arbitrary high rank transfers to at least one legal layer on the
coprime reduced row at the unavoidable factor-$d$ scale. In the near-maximal regime
$\kappa(L)\ll z_0$, every sorted layer has high rank. Neither conclusion
makes an individual layer obstruction zero.

**Proof.** Fix one reduced phase $r$. Let $x_1\le\cdots\le x_d$ be the
sorted source heights and $y_1\le\cdots\le y_d$ the sorted target heights.
The actual sheet braid supplies a permutation $\pi$ with

```math
g_i=a_r+x_i-y_{\pi(i)}\in\mathbb Z_{\ge0}.
```

The sorted matching is also legal by the order-statistic argument in SDN-R5.
For the convex function $\phi(m):=(m-1)_+$, take
$x_i\le x_j$, $y_p\le y_q$. Uncrossing the crossed pairs gives

```math
\phi(a_r+x_i-y_p)+\phi(a_r+x_j-y_q)
\le
\phi(a_r+x_i-y_q)+\phi(a_r+x_j-y_p).
```

The uncrossed pairs remain legal: the smaller target fits the smaller source,
and the larger target fits the larger source.
The inequality follows by summing the nondecreasing first differences of the
convex integer function $\phi$ across the resulting rectangle.
Iterating uncrossing proves

```math
\sum_q\phi(\widehat g_{q,r})
\le
\sum_i\phi(g_{i,r}).
```

Both matchings have the same total gap mass. For nonnegative integral gaps,

```math
\#\{g>0\}=\sum g-\sum(g-1)_+.
```

Therefore the sorted support count at phase $r$ is at least the actual one.
Sum over $r$ to obtain
$\sum_q\delta_q\ge\delta(L)$. Since $z=dz_0$, rearrangement gives
(SDN-R5a.1). The average proves the first inequality in (SDN-R5a.2).
For each layer, the gaps sum to $z_0$, so $\delta_q\le z_0$ and
$\kappa_q\ge0$. Equation (SDN-R5a.1) gives
$\sum_q\kappa_q\le\kappa(L)$; hence
$\kappa_q\le\kappa(L)$ for every $q$, proving the second. $\square$

## SDN-R6. Sheet-Graded Toric Presentation And Cofactor Identification

**Status: Proved for every SDN-R1 sheet semimodule. The Collatz cokernel
statement uses IA-R1.0 in its proved positive-$D$ scope.**

Let $K$ be a field and grade $A:=K[X,Z]$ by $G_d^{\mathrm{sh}}$ with

```math
\deg X=\boldsymbol p,
\qquad
\deg Z=\boldsymbol q.
```

Write $K[G_d^{\mathrm{sh}}]$ for the group algebra and define the fractional
monomial module

```math
K[\Delta_L^{\mathrm{sh}}]
:=
\bigoplus_{x\in\Delta_L^{\mathrm{sh}}}K\mathbf t^x
\subseteq K[G_d^{\mathrm{sh}}].
```

Then

```math
\boxed{
K[\Gamma_d^{\mathrm{sh}}]
\cong
K[X,Z]/(X^z-Z^u).
}
\tag{SDN-R6.1}
```

Let the $\delta$ minimal anchors of $\Delta_L^{\mathrm{sh}}$ be cyclically
ordered at the positive gaps. If $h_i$ is the corresponding positive gap and
$d_i$ the temporal distance from the preceding positive gap, the adjacent
degree relation is

```math
\beta_i
:=
\alpha_{i-1}+d_i\boldsymbol q
=
\alpha_i+h_i\boldsymbol p,
```

where $\alpha_i$ is the degree of the $i$th minimal anchor. It gives the exact
cyclic presentation

```math
0
\longrightarrow
\bigoplus_i A(-\beta_i)
\xrightarrow{\mathcal M_L}
\bigoplus_i A(-\alpha_i)
\longrightarrow
K[\Delta_L^{\mathrm{sh}}]
\longrightarrow0,
\tag{SDN-R6.2}
```

with columns

```math
Z^{d_i}e_{i-1}-X^{h_i}e_i.
\tag{SDN-R6.3}
```

It is a minimal $G_d^{\mathrm{sh}}$-graded presentation, and

```math
\boxed{
\det\mathcal M_L
=
\pm(X^z-Z^u).
}
\tag{SDN-R6.4}
```

At the Collatz specialization

```math
X=2,
\qquad
Z=\frac32,
```

followed by multiplication of the $i$th column by $2^{d_i}$, this is the
integral cyclic descent quotient matrix. Hence

```math
\boxed{
|\det\mathsf C_L|=|D|,
\qquad
\operatorname{SNF}(\mathsf C_L)
=
\operatorname{diag}(1,\ldots,1,|D|).
}
\tag{SDN-R6.5}
```

Over a splitting field,

```math
\boxed{
X^z-Z^u
=
\prod_{\zeta^d=1}
\left(X^{z_0}-\zeta Z^{u_0}\right).
}
\tag{SDN-R6.6}
```

At the Collatz gauge, after clearing the common dyadic denominators, the
$\zeta=1$ factor is $D_0$ and the product of the remaining factors is the
geometric cofactor

```math
S_d
=
\frac{2^n-3^u}{2^{n_0}-3^{u_0}}.
\tag{SDN-R6.7}
```

Thus the difference-of-$d$th-powers factors left open in SDP-R18b are exactly
the RT sheet characters at determinant level.

### Proof

SDN-R1 proves that the kernel of the degree map
$\mathbb Z^2\to G_d^{\mathrm{sh}}$ is generated by $(z,-u)$. This proves
(SDN-R6.1). Summing SDN-R1.6 along a block between consecutive positive gaps
gives the adjacent relation (SDN-R6.3). Every homogeneous binomial equality
in the semimodule follows one of the two directed cyclic blocks and
telescopes through these adjacent relations. No proper block has degree zero,
because that would be a relation smaller than $(z,-u)$. The presentation is
therefore exact and minimal.

The cyclic matrix has only the all-$X$ and all-$Z$ matchings. Since
$\sum_i h_i=z$ and $\sum_i d_i=u$, its determinant is (SDN-R6.4). The same
column gauge as SDP-R18b gives the integral dyadic/ternary circuit; IA-R1.0
gives its determinant and Smith form. Formula (SDN-R6.6) is the norm of
$X^{z_0}-\zeta Z^{u_0}$ over the $d$th roots of unity. Clearing powers of
two at $(2,3/2)$ gives $D_0$ for the trivial character and $S_d$ for the
remaining norm. $\square$

The factors in (SDN-R6.6) are not automatically independent integral CRT
components. Their nonsplit coupling is exactly visible when
$\gcd(D_0,S_d)=\gcd(D_0,d)>1$.

## SDN-R7. Sheet-Period And Proper-Power Reduction

**Status: Proved for every SDN-R1 legal profile; the rational fixed-point
reduction is sign-independent when the relevant determinant is nonzero.**

Translation by the pure-sheet torsion element advances one reduced temporal
block:

```math
\theta_{t+u_0}
=
\theta_t+\tau_{\mathrm{sh}}.
\tag{SDN-R7.1}
```

Consequently

```math
\boxed{
\Delta_L^{\mathrm{sh}}+\tau_{\mathrm{sh}}
=
\Delta_L^{\mathrm{sh}}
\iff
L_{t+u_0}=L_t
\quad\text{for every }t.
}
\tag{SDN-R7.2}
```

More generally, invariance under $e\tau_{\mathrm{sh}}$, for $e\mid d$, is
exactly invariance under temporal shift $eu_0$ in odd-phase coordinates. If
$e<d$, the period divides $eu_0$ and the parity word is a proper power of an
$e$-sheet superword.

If a rooted word is $w=v^m$, where $v$ has length $N$, $U$ one-bits, and
translation numerator $\rho(v)$, then

```math
\rho(w)
=
\rho(v)
\sum_{j=0}^{m-1}
2^{Nj}3^{U(m-1-j)},
```

```math
2^{mN}-3^{mU}
=
(2^N-3^U)
\sum_{j=0}^{m-1}
2^{Nj}3^{U(m-1-j)}.
\tag{SDN-R7.3}
```

Therefore $w$ and $v$ have the same rational periodic point, and

```math
\boxed{
w\text{ is integer-admissible}
\iff
v\text{ is integer-admissible}.
}
\tag{SDN-R7.4}
```

**Proof.** From (SDN-1.2),
$\lambda_{t+u_0}=\lambda_t+z_0$ and
$s_{t+u_0}=s_t-1$, which proves (SDN-R7.1). Translation permutes the
$\boldsymbol p$-rays, so equality of semimodules is equality of their least
ray anchors, proving (SDN-R7.2) and its subgroup version. Periodicity of $L$
and of the mechanical increments makes the gap word, hence the parity word,
a proper power. Finally, iterating the affine branch monodromy of $v$ gives
the two geometric-series identities in (SDN-R7.3); their common cofactor
cancels from the rational fixed point and divisibility criterion. $\square$

Only the one-sheet case reduces immediately to a coprime word. An aperiodic
$e$-sheet superword with $e>1$ remains noncoprime and must retain its sheet
character.

## SDN-R8. All-Row Positive Descent Floor

For SDN-R8 only, drop the standing assumption $d>1$: retain $0<z<u$ and
allow $d=\gcd(u,z)\ge1$.

**Status: Proved for every hypothetical nontrivial positive integer cycle
represented by its least parity period, conditional on imported NDC-R10.8,
CC-R11, and IA-R9.0. No coprimality hypothesis is used.**

Every such cycle has

```math
\boxed{\delta\ge41.}
\tag{SDN-R8.1}
```

**Proof.** A least-period parity word has a primitive odd-gap word: a proper
period of the latter would make the parity word a proper power. Therefore
NDC-R10 and Brox's row-uniform quantitative estimate apply. On the positive
branch,

```math
D
<
\delta\,2^{n-\operatorname{sav}_{\mathrm{Brox}}(\delta)u},
\qquad
\operatorname{sav}_{\mathrm{Brox}}(\delta)
:=
\frac{\log_2 3-1}{(\log_2 3)^\delta-1}.
\tag{SDN-R8.2}
```

Indeed, $D$ divides every positive Brox source, so $D$ is at most the least
source, while NDC-R10.8 bounds that source. CC-R11 gives

```math
D>10^{-3}n^{-13.3}2^n.
```

Combining the two inequalities yields

```math
\operatorname{sav}_{\mathrm{Brox}}(\delta)u
<
\log_2(1000\delta)+13.3\log_2 n.
\tag{SDN-R8.3}
```

Assume $\delta\le40$. Certified interval arithmetic recorded in SDP-R8 gives

```math
\operatorname{sav}_{\mathrm{Brox}}(\delta)
\ge
\operatorname{sav}_{\mathrm{Brox}}(40)
>
5.833\times10^{-9}.
```

IA-R9.0 gives
$u\ge u_*:=137{,}500{,}000{,}001$, while the positive-cycle strip gives
$n<2u$. At $u_*$,

```math
\operatorname{sav}_{\mathrm{Brox}}(40)u_*>802,
```

but

```math
\log_2(40{,}000)+13.3\log_2(2u_*)<521.
```

The derivative of the left side minus the right side of the forbidden
inequality is positive for $u\ge u_*$, so (SDN-R8.3) is impossible. Hence
$\delta\ge41$. $\square$

The argument is the arithmetic proof of SDP-R8 with its unused coprimality
restriction removed. The new scope is justified by the primitive-gap
observation in the first sentence and the all-row statements of NDC-R10.8,
CC-R11, and IA-R9.0.

## Consequences And Open Boundary

The exact noncoprime transport is now:

```math
\text{legal profile}
\longleftrightarrow
\text{intermediate torsion-sheet semimodule}
\longleftrightarrow
\text{finite sheet-gap ideal},
```

```math
\delta
=
\text{minimal sheet-semimodule generator number},
```

```math
\text{full obstruction zero}
\longleftrightarrow
\mathcal V_L^{[H]}\in h\mathscr K_d
\longleftrightarrow
\mathcal B_{L,H}^{\mathrm{sh}}\in h\mathscr K_d.
```

The last equivalence, and the corresponding neutral-filter character, use
the currently proved $D>0$ scope of IA-R1.0/RT-R2.

Every removable filter has an exact linear principal sheet-token path, and
neutrality is its full-$D$ character zero. The scalar rank-$d$ flat core is
the exact augmentation gate modulo $D_0$; it is necessary but not sufficient.
The toric difference-of-powers factors are the sheet-character norm, not an
unexplained residue of the coprime presentation.

The opening exhaustive panel is consistent with this boundary: $2{,}665$
reduced-core zeros appear among $72{,}674$ bounded legal profiles, while none
is full-$D$ zero. This is empirical calibration only.

Independently of that panel, SDN-R8 puts every hypothetical nontrivial
positive least-period cycle in the regime $\delta\ge41$. Combined with
SDN-R5a, some sorted reduced-row layer then has rank at least
$\lceil41/d\rceil$, and every layer satisfies
$\delta_q\ge z_0-\kappa(L)$. These rank transfers do not imply an individual
layer zero or a proper full-$D$ neutral filter.

The following remain open:

1. turn high exterior rank plus the positive cycle-facing constraints into a
   nonempty proper full-$D$ neutral sheet path;
2. prove an obstruction-preserving resonant-cut reduction beyond the exact
   proper-period case SDN-R7;
3. control the legal braid matching between the $d$ sorted coprime layers;
4. classify exact cyclotomic sheet cancellations without treating the
   factors as independent CRT components;
5. join the general sheet-gap geometry to RT-R9--RT-R16 outside their
   endpoint-zero reduced-block domain; and
6. extend the full modular character to $D<0$ only after an explicit audit of
   the all-sign RT hypotheses.

No noncoprime high-rank cycle exclusion, uniform neutral-filter existence
theorem, or all-sign sheet-character theorem is claimed.

## Source Map

| Result | Principal internal dependencies |
|---|---|
| SDN-R1--SDN-R1a | CTF-R13 fixed-clock cells; direct sheet-degree proof |
| SDN-R2 | SDN-R1--SDN-R1a; SDP-R18c clock identity |
| SDN-R3 | SDN-R1--SDN-R2; IA-R1.0; RT-R2; RT-R4 |
| SDN-R4 | RT-R2 temporal intertwiner; direct sparse-boundary algebra |
| SDN-R5--SDN-R5a | SDP-R18 flat-core method; IA-R1 augmentation; direct order-statistic and convex-uncrossing proofs |
| SDN-R6 | SDN-R1 degree relation; SDP-R18b column gauge; IA-R1.0 Smith form |
| SDN-R7 | SDN-R1 ray translation; elementary affine monodromy iteration |
| SDN-R8 | NDC-R10.8/Brox descent-source bound; CC-R11; IA-R9.0; SDP-R8 numerical endpoint audit |

No external source is used directly in SDN-R1--SDN-R7. The complete records
for SDN-R8's imported chain are in [`sources.md`](./sources.md).
