# Signed Descent Noncoprime Results

Date: 2026-08-02

Status: active proved-results layer for the noncoprime signed-descent
extension

Scope: exact torsion-sheet semimodules, finite sheet gaps, all-row descent
rank, removable-filter paths, full-$D$ sheet neutrality, a sparse sheet
descent boundary, the rank-$d$ scalar flat shadow, sheet-graded toric
presentation, proper sheet-period reduction, the all-row positive descent
floor, the full-sheet positive loss ladder, and reduced-ray decoding gates;
arbitrary-seam cleared-loss rigidity, prefix-carry valuation, exact ground
contact, sheet-atom carry corridors, two-bottom splitting, and no-wrap
higher-rung closure; two-sheet three-bottom and all-sheet last-component
ground localization; no uniform high-rank cycle exclusion

Governing work ledger:
[`signed-descent-noncoprime-work.md`](../work/signed-descent-noncoprime-work.md)

Proof and scope audit:
[`signed-descent-noncoprime-proof-audit.md`](../archive/audits/signed-descent-noncoprime-proof-audit.md)

Round proof audit:
[`signed-descent-noncoprime-seam-loss-proof-audit-2026-08-02.md`](../archive/audits/signed-descent-noncoprime-seam-loss-proof-audit-2026-08-02.md)

Loss-ladder cross-workspace audit:
[`../signed-descent-polygon/packet-09-assessment-proof-audit-2026-08-02.md`](../../../descent-completion/signed-descent-polygon/archive/audits/packet-09-assessment-proof-audit-2026-08-02.md)

Empirical calibration:
[`signed-descent-noncoprime-emp-results.md`](signed-descent-noncoprime-emp-results.md)

This file follows
[`docs/research/results-file-standard.md`](../../../../results-file-standard.md),
including its stable-label, status, scope, derivation, and reusable
named-subresult rules.

The structural statements in SDN-R1--SDN-R7i use no external literature.
SDN-R7a.6 and SDN-R7c.11 separately import the verified basin below
$2^{71}$, while SDN-R7f.12--SDN-R7f.13 use CC-R11 for the polynomial
contact window. SDN-R8 logically relies on external theorems routed through
the internal NDC-R10.8, CC-R11, and IA-R9.0 imports. The authoritative
claim-locator register is
[`sources.md`](../references/sources.md).

## External Import Boundary

SDN-R1--SDN-R7d are internally proved from the displayed repository algebra
and combinatorics, apart from the explicitly conditional basin corollaries
SDN-R7a.6 and SDN-R7c.11. SDN-R8 additionally uses:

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
   $D_{\mathrm{red}}=2^{n_0}-3^{u_0}$, cofactor determinant
   $D_{\mathrm{cof}}=D/D_{\mathrm{red}}$, and splitting boundary
   $\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})=\gcd(D_{\mathrm{red}},d)$.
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

### SDN-R3a. Full-Sheet Positive Lift And Loss Ladder

**Status: Proved on every positive SDN-R1 row. It strengthens the SDN-R3
character by a positive integer lift modulo the full determinant, without
passing to the reduced scalar core.**

Use the canonical determinant factors

```math
D_{\mathrm{red}}:=2^{n_0}-3^{u_0},
\qquad
D_{\mathrm{cof}}:=D/D_{\mathrm{red}}.
```

The full character of (SDN-R3.6) satisfies

```math
\boxed{
\chi_D(\mathbf m_{\boldsymbol p})=2,
\qquad
\chi_D(\mathbf m_{\boldsymbol q})=\frac32.}
\tag{SDN-R3a.1}
```

For the unique sheet-Frobenius coordinate in SDN-R1a, define

```math
\operatorname{wt}_{+}^{\mathrm{sh}}
\left(\Phi_d^{\mathrm{sh}}(a,b)\right)
:=
2^{u+a-b}3^b,
\tag{SDN-R3a.2}
```

and, for a finite sheet filter $F$,

```math
W_{+}^{\mathrm{sh}}(F)
:=
\sum_{x\in F}\operatorname{wt}_{+}^{\mathrm{sh}}(x).
```

Then every sheet gap obeys

```math
\boxed{
2^n\chi_D(\mathbf m_x^{-1})
\equiv
\operatorname{wt}_{+}^{\mathrm{sh}}(x)
\pmod D.}
\tag{SDN-R3a.3}
```

Consequently,

```math
\boxed{
\chi_D(\mathcal G_F^{\mathrm{sh}})\equiv0\pmod D
\iff
D\mid W_{+}^{\mathrm{sh}}(F).}
\tag{SDN-R3a.4}
```

This is a scalar positive lift of the full sheet character. The unique
$(a,b)$ coordinates retain sheet phase; (SDN-R3a.4) is not evaluation of
the insufficient rank-$d$ scalar core modulo $D_{\mathrm{red}}$.

Under the sheet cell bijection, the positive weight restricts to

```math
\operatorname{wt}_{+}^{\mathrm{sh}}(t,h)
=
2^{t+\lfloor tz/u\rfloor-h+1}3^{u-t}.
\tag{SDN-R3a.5}
```

Hence, for every legal profile,

```math
\boxed{
W_{+}^{\mathrm{sh}}(I(L))
=
6\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u).}
\tag{SDN-R3a.6}
```

Every nonempty sheet-gap cell has dyadic exponent at least three and ternary
exponent at least one, so its weight is divisible by $24$. Therefore a
nonempty neutral sheet filter has a unique $j\ge1$ with

```math
\boxed{
W_{+}^{\mathrm{sh}}(F)=24jD,
\qquad
\frac{W_{+}^{\mathrm{sh}}(F)}6=4jD.}
\tag{SDN-R3a.7}
```

Define $X_\star(n,u)$ and $W_{\mathrm{ground}}(n,u)$ by the row-arithmetic
formulas (SDP-R18g.7)--(SDP-R18g.8). Every nonzero full-zero sheet profile
has a unique $\operatorname{lev}_{4D}(L)\in\mathbb Z_{\ge0}$ such that

```math
\boxed{
\begin{aligned}
W_{+}^{\mathrm{sh}}(I(L))
&=
W_{\mathrm{ground}}(n,u)
+24D\operatorname{lev}_{4D}(L),\\
x_0(L)
&=
X_\star(n,u)-4\operatorname{lev}_{4D}(L).
\end{aligned}}
\tag{SDN-R3a.8}
```

As in SDP-R18g, each rung contains at most one rooted parity word, and a
proper sheet-neutral child is exactly a contained lower decoded rung.

**Proof.** From $cu_0+kz_0=1$ and the definitions of $\chi_D(S)$ and
$\chi_D(Y)$,

```math
\chi_D(\mathbf m_{\boldsymbol p})
=
\chi_D(S)^{-k}\chi_D(Y)^{u_0}
=2,
```

```math
\chi_D(\mathbf m_{\boldsymbol q})
=
\chi_D(S)^c\chi_D(Y)^{z_0}
=\frac32.
```

For
$x=(z-a)\boldsymbol p-b\boldsymbol q$, inversion and multiplication by
$2^n$ give (SDN-R3a.3). Since $2^n$ is a unit modulo odd $D$, summation
proves (SDN-R3a.4). Substituting the cell coordinates proves
(SDN-R3a.5)--(SDN-R3a.6).

The sheet triangle gives $u+a-b\ge3$: equality below three would force
$(a,b)=(1,u-1)$, contrary to $au+bz\le uz$ and $z<u$. Together with
$b\ge1$, this proves $24$-divisibility and (SDN-R3a.7). The mod-$4$ rooted
numerator calculation and fixed-numerator decoding use no coprimality
hypothesis, so the proof of SDP-R18g.6--SDP-R18g.14 carries over with
$W_{+}^{\mathrm{sh}}$. This proves (SDN-R3a.8) and the comparability
statement. $\square$

### SDN-R3b. Pure-Seam Full-Cofactor Exclusion

**Status: Proved for every nonempty subset of the distinguished sheet-seam
antichain on every positive SDN-R1 row. No pure-seam subset is full-$D$
neutral. Mixed seam--interior cancellation is not classified.**

For $1\le\ell<d$, let

```math
x_\ell
:=
\Phi_d^{\mathrm{sh}}
\left(
\ell z_0,(d-\ell)u_0
\right)
=
\ell\tau_{\mathrm{sh}}.
```

Its positive weight is

```math
\boxed{
\operatorname{wt}_{\mathrm{seam}}(\ell)
:=
\operatorname{wt}_{+}^{\mathrm{sh}}(x_\ell)
=
\mathsf U^\ell\mathsf V^{d-\ell},}
\tag{SDN-R3b.1}
```

where $\mathsf U:=2^{n_0}$ and $\mathsf V:=3^{u_0}$. Consecutive weights
satisfy

```math
\operatorname{wt}_{\mathrm{seam}}(\ell+1)
-
\operatorname{wt}_{\mathrm{seam}}(\ell)
=
D_{\mathrm{red}}
\mathsf U^\ell\mathsf V^{d-\ell-1},
\tag{SDN-R3b.2}
```

so every seam weight is congruent to $\mathsf V^d$ modulo
$D_{\mathrm{red}}$. If a seam-only subset $E$ is neutral modulo the full
$D$, then

```math
\boxed{
D_{\mathrm{red}}\mid|E|.}
\tag{SDN-R3b.3}
```

In particular,

```math
\boxed{
D_{\mathrm{red}}>d-1
\Longrightarrow
\text{no nonempty seam-only subset is full-$D$ neutral}.}
\tag{SDN-R3b.4}
```

In fact the reduced-cardinality gate is not needed for pure-seam exclusion.
For a nonempty $E\subseteq\{1,\ldots,d-1\}$, put

```math
P_E
:=
\sum_{\ell\in E}
\mathsf U^\ell\mathsf V^{d-1-\ell}.
```

Then

```math
W_{+}^{\mathrm{sh}}(E)=\mathsf V P_E,
\qquad
0<P_E<
D_{\mathrm{cof}}
=
\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}.
```

Since $\gcd(\mathsf V,D_{\mathrm{cof}})=1$, the proper positive subsum
$P_E$ cannot be divisible by $D_{\mathrm{cof}}$. Therefore

```math
\boxed{
E\ne\varnothing
\Longrightarrow
D_{\mathrm{cof}}\nmid W_{+}^{\mathrm{sh}}(E)
\Longrightarrow
D\nmid W_{+}^{\mathrm{sh}}(E).}
\tag{SDN-R3b.5}
```

**Proof.** Substitute the seam coordinates into (SDN-R3a.2) to obtain
(SDN-R3b.1); subtraction gives (SDN-R3b.2). Because
$\gcd(D_{\mathrm{red}},\mathsf V)=1$, reduction of a subset sum modulo
$D_{\mathrm{red}}$ gives (SDN-R3b.3). A nonempty subset has
$1\le|E|\le d-1$, proving (SDN-R3b.4). The terms defining $P_E$ form a
nonempty proper subset of the positive terms defining $D_{\mathrm{cof}}$.
Moreover
$D_{\mathrm{cof}}\equiv\mathsf U^{d-1}\pmod{\mathsf V}$, so its gcd with
$\mathsf V$ is one. This proves (SDN-R3b.5). $\square$

### SDN-R3c. Internal-Seam Rung Budget

**Status: Proved for every nonzero full-zero profile on the positive
SDN-R1 domain. It localizes the seam footprint but does not classify a
mixed neutral filter.**

For a legal profile $L$, define its nonzero internal-seam support by

```math
\mathcal S_{\mathrm{sh}}(L)
:=
\left\{
1\le\ell<d:
L_{\ell u_0}>0
\right\}.
\tag{SDN-R3c.1}
```

If $L$ lies on rung $j=\operatorname{lev}_{4D}(L)$, then

```math
\boxed{
\sum_{\ell\in\mathcal S_{\mathrm{sh}}(L)}
\mathsf U^\ell\mathsf V^{d-\ell}
\le
W_{+}^{\mathrm{sh}}(I(L))
\le
24(j+1)D.}
\tag{SDN-R3c.2}
```

Since $\mathsf U>\mathsf V$ on a positive row,

```math
\boxed{
\left|\mathcal S_{\mathrm{sh}}(L)\right|
\mathsf U\mathsf V^{d-1}
\le
24(j+1)D.}
\tag{SDN-R3c.3}
```

Consequently,

```math
24(j+1)D<\mathsf U\mathsf V^{d-1}
\Longrightarrow
\mathcal S_{\mathrm{sh}}(L)=\varnothing.
\tag{SDN-R3c.4}
```

Writing $\varepsilon_{n,u}=n-u\log_2 3$, a ground-rung profile with a
nonzero seam must in particular satisfy

```math
\boxed{
\varepsilon_{n,u}>
\log_2\!\left(\frac{25}{24}\right).}
\tag{SDN-R3c.5}
```

**Proof.** If $L_{\ell u_0}>0$, its ideal contains the bottom seam cell
$x_\ell$ of SDN-R3b, whose positive weight is
$\mathsf U^\ell\mathsf V^{d-\ell}$. The seam cells are distinct, so their
weight sum is bounded by the full ideal mass. SDN-R3a.8 and
$W_{\mathrm{ground}}\le24D$ give the second inequality in
(SDN-R3c.2). Monotonicity of
$\mathsf U^\ell\mathsf V^{d-\ell}$ proves
(SDN-R3c.3)--(SDN-R3c.4).

For $j=0$, a nonzero seam gives
$\mathsf U\mathsf V^{d-1}\le24D$. Put
$r:=\mathsf U/\mathsf V>1$. Since
$D=\mathsf V^d(r^d-1)$ and
$r^d=2^{\varepsilon_{n,u}}$, one obtains
$r^d-1\ge r/24>1/24$, proving (SDN-R3c.5). $\square$

RT-R4 may now be applied without losing the source: at a prime power
$p^e\mid D_{\mathrm{red}}$, the inner $Y$-boundary is complete; at a prime
power $p^e\mid D$ with $p\nmid D_{\mathrm{red}}$, the outer $S$-boundary is
complete. Their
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
D_{\mathrm{red}}:=2^{n_0}-3^{u_0},
```

and let $\gamma_0$ be the primitive-row Knight unit modulo
$D_{\mathrm{red}}$. Full
obstruction zero implies the exact reduced gate

```math
\boxed{
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;\gamma_0)
=0\pmod{D_{\mathrm{red}}}.
}
\tag{SDN-R5.6}
```

This implication is not reversible and does not imply that any individual
temporal sheet or sorted layer is zero modulo $D_{\mathrm{red}}$.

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
\operatorname{exc}_{\mathrm{gen}}(H^{(q)}):=z_0-\delta_q,
\qquad
\operatorname{exc}_{\mathrm{gen}}(L):=z-\delta(L).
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
\operatorname{exc}_{\mathrm{gen}}(L)
-\sum_{q=1}^d\operatorname{exc}_{\mathrm{gen}}(H^{(q)})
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
\delta_q\ge z_0-\operatorname{exc}_{\mathrm{gen}}(L)
\quad\text{for every }q.
}
\tag{SDN-R5a.2}
```

Thus arbitrary high rank transfers to at least one legal layer on the
coprime reduced row at the unavoidable factor-$d$ scale. In the near-maximal regime
$\operatorname{exc}_{\mathrm{gen}}(L)\ll z_0$, every sorted layer has high
rank. Neither conclusion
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
$\operatorname{exc}_{\mathrm{gen}}(H^{(q)})\ge0$. Equation (SDN-R5a.1)
gives
$\sum_q\operatorname{exc}_{\mathrm{gen}}(H^{(q)})
\le\operatorname{exc}_{\mathrm{gen}}(L)$; hence
$\operatorname{exc}_{\mathrm{gen}}(H^{(q)})
\le\operatorname{exc}_{\mathrm{gen}}(L)$ for every $q$, proving the second.
$\square$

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
$\zeta=1$ factor is $D_{\mathrm{red}}$ and the product of the remaining
factors is the cofactor determinant

```math
D_{\mathrm{cof}}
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
two at $(2,3/2)$ gives $D_{\mathrm{red}}$ for the trivial character and
$D_{\mathrm{cof}}$ for the remaining norm. $\square$

The factors in (SDN-R6.6) are not automatically independent integral CRT
components. Their nonsplit coupling is exactly visible when
$\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})=\gcd(D_{\mathrm{red}},d)>1$.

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

### SDN-R7a. Reduced-Ray Floor Invariance And No-New-Decoding Gate

**Status: Proved for every positive noncoprime row. The finite reduced-front
exclusion additionally imports IA-R7.3 and the verified basin below
$2^{71}$.**

The repeated mechanical word gives

```math
\boxed{
\rho_{\mathrm{mech}}(n,u)
=
D_{\mathrm{cof}}
\rho_{\mathrm{mech}}(n_0,u_0),
\qquad
D=D_{\mathrm{cof}}D_{\mathrm{red}}.}
\tag{SDN-R7a.1}
```

Consequently,

```math
\boxed{
m_{\mathrm{mech}}(n,u)
=
m_{\mathrm{mech}}(n_0,u_0).}
\tag{SDN-R7a.2}
```

If a full-row candidate quotient exists, the common mechanical floor makes
the arithmetic class in (SDP-R18g.7) nonempty on both the full and reduced
rows. Hence $X_\star$ is defined arithmetically on both rows even when the
reduced target does not decode. The top quotient and the complete candidate
quotient sequence

```math
X_\star,
\quad
X_\star-4,
\quad
X_\star-8,
\quad\ldots
```

are therefore independent of the sheet number $d$ along a fixed reduced
ray. The positive masses scale by the cofactor:

```math
W_{\mathrm{ground}}(n,u)
=
D_{\mathrm{cof}}
W_{\mathrm{ground}}(n_0,u_0).
\tag{SDN-R7a.3}
```

For a candidate quotient $x$, define the reduced and full target numerators

```math
\rho_{\mathrm{red}}^{\mathrm{tar}}(x)
:=
D_{\mathrm{red}}x,
\qquad
\rho_{\mathrm{full}}^{\mathrm{tar}}(x)
:=
Dx
=
D_{\mathrm{cof}}
\rho_{\mathrm{red}}^{\mathrm{tar}}(x).
\tag{SDN-R7a.4}
```

If $\rho_{\mathrm{red}}^{\mathrm{tar}}(x)$ decodes to a rooted reduced word
$w_{\mathrm{red}}$, then the unique full-row word with numerator
$\rho_{\mathrm{full}}^{\mathrm{tar}}(x)$ is
$w_{\mathrm{red}}^d$. Thus

```math
\boxed{
\begin{array}{c}
\text{a least-period noncoprime candidate at quotient }x\\
\text{can exist only if the reduced target fails to decode as a reduced word,}\\
\text{while the cofactor-multiplied full target does decode.}
\end{array}}
\tag{SDN-R7a.5}
```

This is the exact no-new-decoding gate. It does not prove that such a new
decoding is impossible.

The floor invariance also strengthens the finite reduced front. Let

```math
n_{\mathrm{cert}}:=114{,}208{,}327{,}603.
```

IA-R7.3 gives $m_{\mathrm{mech}}(n_0,u_0)<2^{71}$ whenever
$n_0\le n_{\mathrm{cert}}$. Every positive integral full-zero quotient lies
at or below the same floor. Therefore, conditional on the imported verified
basin,

```math
\boxed{
n_0\le n_{\mathrm{cert}}
\Longrightarrow
\text{no nontrivial positive cycle on }(dn_0,du_0)
\text{ for any }d.}
\tag{SDN-R7a.6}
```

This conclusion does not require the endpoint-zero full-gluing hypothesis of
RT-R16.

**Proof.** Split the repeated mechanical numerator into its $d$ reduced
blocks. The affine concatenation identity gives (SDN-R7a.1), and division by
$D$ proves (SDN-R7a.2)--(SDN-R7a.3). If the reduced target decodes,
SDN-R7.3 gives

```math
\rho(w_{\mathrm{red}}^d)
=
D_{\mathrm{cof}}\rho(w_{\mathrm{red}})
=
\rho_{\mathrm{full}}^{\mathrm{tar}}(x).
```

Fixed-numerator $2$-adic decoding is injective, so no other full-row rooted
word has that numerator. This proves (SDN-R7a.5). Finally, every positive
integral full-zero legal profile satisfies
$0<x_0(L)\le m_{\mathrm{mech}}(n,u)$, with equality possible only for the
mechanical profile.
Combine (SDN-R7a.2) with IA-R7.3 and the verified basin to obtain
(SDN-R7a.6). $\square$

### SDN-R7b. Concatenated-Block Low-Rung Oscillation Gate

**Status: Proved only in the endpoint-zero concatenated reduced-block domain
of CRF-R48 and IA-R3.21. No claim is made for a general SDN-R1 profile with
nonzero internal seam heights.**

Assume

```math
L_0^{[s]}=L_{u_0}^{[s]}=0
\qquad(0\le s<d),
\tag{SDN-R7b.1}
```

and retain $\mathsf U:=2^{n_0}$ and $\mathsf V:=3^{u_0}$.

Put

```math
\delta_s^{\mathrm{sh}}
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}
(L^{[s]};n_0,u_0).
```

Let $L$ be full obstruction zero at level
$j=\operatorname{lev}_{4D}(L)$. If the reduced blocks are not all identical,
then IA-R3.21 gives

```math
\operatorname{osc}
\left((\delta_s^{\mathrm{sh}})_s\right)
\ge
4(\mathsf U+\mathsf V).
\tag{SDN-R7b.2}
```

The exact CRF-R48 block-loss decomposition and nonnegativity therefore imply

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
\ge
4(\mathsf U+\mathsf V)\mathsf V^{d-1}.
\tag{SDN-R7b.3}
```

Writing

```math
\varepsilon_{n,u}=d\varepsilon_{n_0,u_0},
```

and using the level upper bound gives the exact necessary condition

```math
\boxed{
(j+1)\left(2^{\varepsilon_{n,u}}-1\right)
\ge
2^{\varepsilon_{n_0,u_0}}+1.}
\tag{SDN-R7b.4}
```

In particular, a nonconstant concatenated-block candidate requires

```math
\boxed{
\begin{array}{c|c}
j&\text{necessary row separation}\\
\hline
0&\varepsilon_{n,u}>\log_2 3,\\
1&\varepsilon_{n,u}>1,\\
2&\varepsilon_{n,u}>\log_2(5/3).
\end{array}}
\tag{SDN-R7b.5}
```

If the blocks are identical, SDN-R7 makes the word a proper power and
reduces it to the shorter row. Thus (SDN-R7b.4) is a genuine low-rung
rigidity gate on the displayed concatenated domain.

**Proof.** CRF-R48 gives

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}\delta_s^{\mathrm{sh}}.
```

All reduced losses are nonnegative and every outer coefficient is at least
$\mathsf V^{d-1}$. Equation (SDN-R7b.2) forces one reduced loss to be at
least $4(\mathsf U+\mathsf V)$, proving (SDN-R7b.3). On the other hand,
SDN-R3a.8 gives

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
\le4(j+1)D.
```

Since

```math
\frac{(\mathsf U+\mathsf V)\mathsf V^{d-1}}D
=
\frac{2^{\varepsilon_{n_0,u_0}}+1}
{2^{\varepsilon_{n,u}}-1},
```

comparison proves (SDN-R7b.4). The three displayed consequences use
$\varepsilon_{n_0,u_0}>0$. $\square$

### SDN-R7c. Cleared-Sheet Oscillation And Uniform Noncoprime Rung Floor

**Status: Proved for every positive SDN-R1 row. The cleared-loss identities
hold for every legal profile. The loss floor requires cofactor divisibility
and exclusion of one-sheet repetition; every least-period full-zero profile
satisfies both requirements.**

For $0\le s<d$, define the internal seam heights and their maximum by

```math
h_s:=L_{su_0},
\qquad
H_{\mathrm{sh}}:=\max_{0\le s<d}h_s.
\tag{SDN-R7c.1}
```

For $0\le r<u_0$, put

```math
b_r:=r+\left\lfloor\frac{rz_0}{u_0}\right\rfloor,
\qquad
\omega_r^{(0)}:=2^{b_r}3^{u_0-1-r}.
\tag{SDN-R7c.2}
```

The cleared sheet-loss vector is

```math
A_s^{[H_{\mathrm{sh}}]}
:=
\sum_{r=0}^{u_0-1}
\left(
2^{H_{\mathrm{sh}}+b_r}
-
2^{H_{\mathrm{sh}}+b_r-L_{su_0+r}}
\right)
3^{u_0-1-r}.
\tag{SDN-R7c.3}
```

Every exponent in (SDN-R7c.3) is nonnegative, and every
$A_s^{[H_{\mathrm{sh}}]}$ is a nonnegative integer. With

```math
\Theta(\boldsymbol A)
:=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}A_s,
```

one has the exact arbitrary-seam factorization

```math
\boxed{
2^{H_{\mathrm{sh}}}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\Theta\!\left(\boldsymbol A^{[H_{\mathrm{sh}}]}\right).}
\tag{SDN-R7c.4}
```

The cleared vector is constant exactly on the one-sheet repeated domain:

```math
\boxed{
A_0^{[H_{\mathrm{sh}}]}
=\cdots=
A_{d-1}^{[H_{\mathrm{sh}}]}
\iff
L_{su_0+r}=L_r
\quad
(0\le s<d,\ 0\le r<u_0).}
\tag{SDN-R7c.5}
```

In that case $H_{\mathrm{sh}}=0$ and SDN-R7 reduces the word as a proper
power. If instead

```math
D_{\mathrm{cof}}\mid
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
```

and the profile is not one-sheet repeated, RT-R9 gives

```math
\boxed{
\operatorname{osc}
\left(\boldsymbol A^{[H_{\mathrm{sh}}]}\right)
\ge
\mathsf U+\mathsf V.}
\tag{SDN-R7c.6}
```

This integral oscillation, together with the forced predecessor geometry at
a maximal seam, gives the uniform loss floor

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
>
\frac{55}{96}\mathsf V^d
=
\frac{55}{96}3^u.}
\tag{SDN-R7c.7}
```

Consequently, every least-period noncoprime full-zero profile on rung
$j=\operatorname{lev}_{4D}(L)$ satisfies

```math
\boxed{
(j+1)\left(2^{\varepsilon_{n,u}}-1\right)
>
\frac{55}{384}.}
\tag{SDN-R7c.8}
```

Equivalently,

```math
\boxed{
\varepsilon_{n,u}
>
\log_2\!\left(
1+\frac{55}{384(j+1)}
\right).}
\tag{SDN-R7c.9}
```

In particular, a least-period noncoprime ground-rung profile requires

```math
\boxed{
\varepsilon_{n,u}
>
\log_2\!\left(\frac{439}{384}\right)
=
0.1931146288\ldots.}
\tag{SDN-R7c.10}
```

If the profile came from a hypothetical nontrivial positive cycle and every
odd cycle state exceeds $2^{71}$, the standard cycle product identity also
gives

```math
\boxed{
u
>
\frac{
\log_2(439/384)
}{
\log_2(1+1/(3\cdot2^{71}))
}
>
9.48\times10^{20}.}
\tag{SDN-R7c.11}
```

The two-sheet branch has a sharper uniform constant. If $d=2$, every
nonrepeated cofactor-admissible profile satisfies

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
>
\frac34\mathsf V^2.}
\tag{SDN-R7c.12}
```

Thus a least-period two-sheet profile on rung $j$ obeys

```math
\boxed{
(j+1)(2^{\varepsilon_{n,u}}-1)>\frac3{16},}
\tag{SDN-R7c.13}
```

and its ground rung requires

```math
\boxed{
\varepsilon_{n,u}>\log_2\!\left(\frac{19}{16}\right).}
\tag{SDN-R7c.14}
```

Equation (SDN-R7c.11) retains the same verified-basin import as
SDP-R18h.8. The other SDN-R7c statements use no external literature.

**Proof.** Within sheet $s$, legality and periodicity of the mechanical
increments give

```math
L_{su_0+r}
\le
h_s+\left\lfloor\frac{rz_0}{u_0}\right\rfloor.
```

Since $H_{\mathrm{sh}}\ge h_s$, every second exponent in
(SDN-R7c.3) is at least $r$. This proves integrality and nonnegativity.
For $t=su_0+r$, the full mechanical weight factors as

```math
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}
=
\mathsf U^s\mathsf V^{d-1-s}\omega_r^{(0)}.
```

Splitting the rooted loss into sheets and clearing by
$2^{H_{\mathrm{sh}}}$ proves (SDN-R7c.4).

For (SDN-R7c.5), define the complementary numerator

```math
C_s
:=
2^{H_{\mathrm{sh}}}
\rho_{\mathrm{mech}}(n_0,u_0)
-
A_s^{[H_{\mathrm{sh}}]}
=
\sum_{r=0}^{u_0-1}
2^{H_{\mathrm{sh}}+b_r-L_{su_0+r}}
3^{u_0-1-r}.
```

The displayed dyadic exponents are strictly increasing because their
successive differences are $1+g_{su_0+r}\ge1$. Equality of the $A_s$ is
equality of the $C_s$. Fixed-numerator $2$-adic decoding therefore recovers
the same exponent list, hence the same height slice, on every sheet. The
converse is immediate. Since $h_0=L_0=0$, identical slices have zero seams
and give one-sheet repetition.

If $D_{\mathrm{cof}}$ divides the full loss, (SDN-R7c.4) makes the integral
vector $\boldsymbol A^{[H_{\mathrm{sh}}]}$ cofactor-admissible in RT-R6.
For a nonconstant vector, the integral sheet-potential normal form and
RT-R9.5 prove (SDN-R7c.6).

It remains to prove the uniform constant. Write
$H:=H_{\mathrm{sh}}$ and
$\boldsymbol A:=\boldsymbol A^{[H]}$. Since all $A_s\ge0$,
(SDN-R7c.6) gives some $m$ with $A_m\ge\mathsf U+\mathsf V$.
Every coefficient in $\Theta$ is at least $\mathsf V^{d-1}$.
Thus, for $H=0$ and $H=1$, respectively,

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}
\ge
\mathsf V^{d-1}(\mathsf U+\mathsf V)
>
2\mathsf V^d,
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}
\ge
\frac12\mathsf V^{d-1}(\mathsf U+\mathsf V)
>
\mathsf V^d.
```

Suppose $H=2$, and choose $1\le s<d$ with $h_s=2$.
The seam term in (SDN-R7c.3) gives $A_s\ge\mathsf V$, while
$a_{su_0-1}=1$ and legality give
$L_{su_0-1}\ge1$, hence $A_{s-1}\ge\mathsf U/2$.
Put $r:=\mathsf U/\mathsf V>1$. If the index $m$ above is $s$, $s-1$, or
different from both, respectively, positivity gives

```math
\frac{\Theta(\boldsymbol A)}{\mathsf V^d}
\ge
\begin{cases}
r^s(r+3/2)>5/2,\
r^{s-1}(2r+1)>3,\
(r+1)+1+r/2>7/2.
\end{cases}
```

Since $\Delta=\Theta(\boldsymbol A)/4$, every height-two seam profile has
$\Delta>5\mathsf V^d/8$.

Finally suppose $H\ge3$, and choose a maximal seam $t=su_0$.
Put $P:=\mathsf U^s\mathsf V^{d-s}$. Positivity of
$D_{\mathrm{red}}$ and $z_0<u_0$ imply $2z_0>u_0$, so the full mechanical
weights at $t,t-1,t-2$ are exactly

```math
\frac P3,
\qquad
\frac P4,
\qquad
\frac{3P}{16}.
```

Legality forces the corresponding heights to be at least
$H,H-1,H-2$. Their contribution to the rooted loss is at least

```math
P\left[
\frac13(1-2^{-H})
+
\frac14(1-2^{-(H-1)})
+
\frac3{16}(1-2^{-(H-2)})
\right].
```

The bracket increases with integer $H\ge3$ and equals $55/96$ at $H=3$.
Because $1\le s<d$ and $\mathsf U>\mathsf V$, one has
$P>\mathsf V^d$. This completes (SDN-R7c.7).

For the two-sheet sharpening, the only internal seam is $h_1=H$, and

```math
\Delta=\mathsf V\delta_0+\mathsf U\delta_1,
\qquad
B_i:=2^H\delta_i\in\mathbb Z_{\ge0},
\qquad
|B_1-B_0|\ge\mathsf U+\mathsf V.
```

The cases $H=0$ and $H=1$ already give loss greater than
$2\mathsf V^2$ and $\mathsf V^2$, respectively. For $H=2,3,4$, the forced
local entries and the resulting exact lower bounds are

| $H$ | Forced cleared entries | Minimum after the two oscillation orientations |
|---:|---|---:|
| $2$ | $B_1\ge\mathsf V$, $B_0\ge\mathsf U/2$ | $\Delta>3\mathsf V^2/4$ |
| $3$ | $B_1\ge7\mathsf V/3$, $B_0\ge9\mathsf U/4$ | $\Delta>13\mathsf V^2/16$ |
| $4$ | $B_1\ge5\mathsf V$, $B_0\ge55\mathsf U/8$ | $\Delta>3\mathsf V^2/4$ |

These bounds follow by substituting first
$B_1\ge B_0+\mathsf U+\mathsf V$ and then
$B_0\ge B_1+\mathsf U+\mathsf V$ into
$2^H\Delta=\mathsf V B_0+\mathsf U B_1$; in each orientation the strict
endpoint uses $\mathsf U/\mathsf V>1$. For $H\ge5$, the seam and its first
three predecessors have, at $H=5$, total loss at least

```math
\frac{635}{768}\mathsf U\mathsf V
>
\frac34\mathsf V^2,
```

and every contribution increases with $H$. This proves (SDN-R7c.12).

Full zero implies the required cofactor divisibility by IA-R3.29, while
least period excludes the repeated case by SDN-R7. On rung $j$,
SDN-R3a.8 and $W_{\mathrm{ground}}\le24D$ give

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
\le4(j+1)D.
```

Use
$D=\mathsf V^d(2^{\varepsilon_{n,u}}-1)$ to obtain
(SDN-R7c.8)--(SDN-R7c.10) and, when $d=2$,
(SDN-R7c.13)--(SDN-R7c.14). The cycle product bound with the verified-basin
floor gives (SDN-R7c.11). $\square$

### SDN-R7d. Seam-Height Prefix-Carry Identity

**Status: Proved for every positive integer-admissible full-zero profile on
the SDN-R1 domain. It identifies the exact binary carry depth at every
internal sheet seam but does not by itself exclude a new decoding.**

Let $x=x_0(L)$ be the rooted integral periodic point, and write the one-bit
positions of the decoded rooted word as

```math
j_t
=
t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t
\qquad(0\le t<u).
```

For $1\le s<d$, put $h_s=L_{su_0}$ and

```math
N_s:=j_{su_0}=sn_0-h_s.
\tag{SDN-R7d.1}
```

The prefix of length $N_s$ contains exactly $su_0$ one-bits. Let
$\rho_{<s}$ be its affine translation numerator and let $X_s$ be the odd
orbit state reached after that prefix. Then

```math
\boxed{
\rho_{<s}-(\mathsf U^s-\mathsf V^s)x
=
2^{sn_0-h_s}
\left(X_s-2^{h_s}x\right).}
\tag{SDN-R7d.2}
```

Consequently, a positive seam has the exact carry valuation

```math
\boxed{
h_s>0
\Longrightarrow
\nu_2\!\left(
\rho_{<s}-(\mathsf U^s-\mathsf V^s)x
\right)
=sn_0-h_s.}
\tag{SDN-R7d.3}
```

At a zero seam,

```math
\boxed{
h_s=0
\Longrightarrow
\rho_{<s}-(\mathsf U^s-\mathsf V^s)x
=2^{sn_0}(X_s-x).}
\tag{SDN-R7d.4}
```

If $X_s=x$, the orbit has returned after the proper prefix and the word has
proper period. Otherwise the right side of (SDN-R7d.4) is divisible by at
least $2^{sn_0+1}$ because $X_s$ and $x$ are odd.

**Proof.** The formula for $j_t$ is the exponent form of
SDP-R18g.1 and remains valid on the sheet row. At $t=su_0$, the floor is
$sz_0$, proving (SDN-R7d.1). Affine composition through the prefix gives

```math
2^{N_s}X_s
=
\mathsf V^s x+\rho_{<s}.
```

Subtract $(\mathsf U^s-\mathsf V^s)x$ and use
$\mathsf U^s=2^{sn_0}$ to obtain (SDN-R7d.2). If $h_s>0$, the bracket
$X_s-2^{h_s}x$ is odd, which proves the exact valuation. If $h_s=0$, both
states are odd and (SDN-R7d.4) follows. A return to the same state under a
deterministic map after $0<N_s<n$ gives a proper period. $\square$

### SDN-R7e. Exact Rung Cofactor Content And Ground First-Sheet Lock

**Status: Proved for every decoded rung on a positive noncoprime SDN-R1
row. The strict first-sheet conclusion additionally assumes that the decoded
ground word has least period.**

Assume the full arithmetic candidate class is nonempty. By SDN-R7a, the
reduced arithmetic class is then nonempty as well. Define the reduced and
full normalized ground masses by

```math
G_0^{\mathrm{red}}
:=
\frac{W_{\mathrm{ground}}(n_0,u_0)}{24},
\qquad
G_0^{\mathrm{full}}
:=
\frac{W_{\mathrm{ground}}(n,u)}{24}.
\tag{SDN-R7e.1}
```

The live coprime ground-residue theorem SDP-R18j and the reduced-ray scaling
of SDN-R7a give

```math
\boxed{
1\le G_0^{\mathrm{red}}<D_{\mathrm{red}},
\qquad
\gcd(G_0^{\mathrm{red}},D_{\mathrm{red}})=1,
\qquad
G_0^{\mathrm{full}}
=D_{\mathrm{cof}}G_0^{\mathrm{red}}.}
\tag{SDN-R7e.2}
```

Writing $\alpha:=z_0/u_0$, nonemptiness of the positive arithmetic candidate
class itself forces the strict reduced-row window

```math
\boxed{
\alpha
<
\log_2\!\left(\frac{10}{3}\right)-1
<
\frac34.}
\tag{SDN-R7e.2a}
```

For a decoded full rung $j$, write $I_j$ for its sheet ideal and put

```math
G_j^{\mathrm{red}}
:=
G_0^{\mathrm{red}}+jD_{\mathrm{red}},
\qquad
S_{+}^{\mathrm{sh}}(I_j)
:=
\frac{W_{+}^{\mathrm{sh}}(I_j)}{24}.
```

Every rung has exact cofactor content:

```math
\boxed{
S_{+}^{\mathrm{sh}}(I_j)
=
D_{\mathrm{cof}}G_j^{\mathrm{red}},
\qquad
\gcd\!\left(S_{+}^{\mathrm{sh}}(I_j),D\right)
=D_{\mathrm{cof}}.}
\tag{SDN-R7e.3}
```

If $p_j:=\min\{t:L_{j,t}>0\}$ is the first occupied phase of that rung,
then the reduced ground residue also pins the full first contact:

```math
\boxed{
\left\lfloor\frac{p_jn_0}{u_0}\right\rfloor
=
\nu_2\!\left(G_j^{\mathrm{red}}\right)+3,
\qquad
a_{p_j-1}=1.}
\tag{SDN-R7e.4}
```

Now assume the ground rung decodes, and write $p_0$ for its first occupied
phase. Then

```math
\boxed{p_0\le u_0.}
\tag{SDN-R7e.5}
```

If $p_0=u_0$, the decoded word has a proper period. Consequently every
least-period ground decoding satisfies the strict first-sheet lock

```math
\boxed{p_0<u_0.}
\tag{SDN-R7e.6}
```

In particular,

```math
\boxed{
\nu_2\!\left(G_0^{\mathrm{red}}\right)
\le n_0-5.}
\tag{SDN-R7e.7}
```

Thus a least-period noncoprime ground survivor is an interior-first new
decoding. Its first phase is the unique Beatty phase prescribed by the
primitive reduced ground residue, even though the reduced target itself does
not decode.

**Proof.** SDP-R18j applies to the reduced coprime row once SDN-R7a has
supplied nonemptiness of its arithmetic candidate class. It proves the first
two assertions in (SDN-R7e.2), while SDN-R7a.3 proves the last. Dividing the
full rung identity in SDN-R3a.8 by $24$ gives

```math
S_{+}^{\mathrm{sh}}(I_j)
=
D_{\mathrm{cof}}
\left(G_0^{\mathrm{red}}+jD_{\mathrm{red}}\right).
```

Since
$\gcd(G_0^{\mathrm{red}}+jD_{\mathrm{red}},D_{\mathrm{red}})=1$
and $D=D_{\mathrm{cof}}D_{\mathrm{red}}$, this proves (SDN-R7e.3).

Choose any member $x$ of the positive reduced arithmetic candidate class.
Its defining congruence and floor condition give

```math
3\le x<m_{\mathrm{mech}}(n_0,u_0),
```

while IA-R7.1 gives

```math
m_{\mathrm{mech}}(n_0,u_0)
\le
\frac1{2^{n_0/u_0}-3}.
```

Thus $1/(2^{n_0/u_0}-3)>3$, so the denominator is strictly less than
$1/3$ and $2^{1+\alpha}<10/3$. This proves the first inequality in
(SDN-R7e.2a).
The second is equivalent, after taking fourth powers, to
$10{,}000<10{,}368$.

The normalized weight of a sheet cell $(t,h)$ is

```math
\frac{\operatorname{wt}_{+}^{\mathrm{sh}}(t,h)}{24}
=
2^{t+\lfloor tz/u\rfloor-h-2}3^{u-t-1}.
```

At the first occupied phase, legality gives $L_{j,p_j}=1$ and
$a_{p_j-1}=1$. Strict increase of the decoded one positions makes this cell
the unique term of least dyadic order in the normalized ideal mass. Hence

```math
\nu_2\!\left(S_{+}^{\mathrm{sh}}(I_j)\right)
=
\left\lfloor\frac{p_jn}{u}\right\rfloor-3.
```

The cofactor is odd and $n/u=n_0/u_0$, so (SDN-R7e.3) proves
(SDN-R7e.4).

It remains to lock the ground contact to the first sheet. Put

```math
M_0:=\rho_{\mathrm{mech}}(n_0,u_0),
\qquad
x:=X_\star(n,u)=X_\star(n_0,u_0).
```

The reduced ground identity is

```math
M_0-D_{\mathrm{red}}x=4G_0^{\mathrm{red}}.
\tag{SDN-R7e.8}
```

Suppose first that $p_0>u_0$. The entire first reduced sheet and its terminal
seam have height zero. If $X_1$ is the odd state at that seam, SDN-R7d gives

```math
\mathsf U(X_1-x)=4G_0^{\mathrm{red}}.
```

The difference of the two odd states is a positive even integer, while
$0<4G_0^{\mathrm{red}}/\mathsf U<4$. Therefore
$X_1-x=2$ and $G_0^{\mathrm{red}}=\mathsf U/2$. Equation (SDN-R7e.4) would
then require

```math
\left\lfloor\frac{p_0n_0}{u_0}\right\rfloor=n_0+2.
```

Writing $p_0=u_0+r$, one has
$3/2<n_0/u_0<2$. For $r=1$ the additional floor is one, while for
$r\ge2$ it is at least three. It can never equal two. This proves
(SDN-R7e.5).

Now suppose $p_0=u_0$. Then the first sheet is mechanical,
$h_1=L_{u_0}=1$, and (SDN-R7e.4) gives
$\nu_2(G_0^{\mathrm{red}})=n_0-3$. The prefix identity becomes

```math
X_1=2x+q,
\qquad
q:=\frac{8G_0^{\mathrm{red}}}{\mathsf U}
\in\{1,3,5,7\}.
\tag{SDN-R7e.9}
```

Indeed, $q$ is a positive odd integer and
$G_0^{\mathrm{red}}<D_{\mathrm{red}}<\mathsf U$ makes it smaller than
eight. Moreover,

```math
G_0^{\mathrm{red}}=\frac{q\mathsf U}{8}<\mathsf U-\mathsf V
\Longrightarrow
\frac{\mathsf U}{\mathsf V}>\frac8{8-q}.
\tag{SDN-R7e.10}
```

Positive $D_{\mathrm{red}}$ gives
$z_0/u_0>\log_2 3-1>1/2$, so $a_0=0$, $a_1=1$, and the first three one
positions are $0,1,3$. Thus $x\equiv11\pmod {16}$. Since
$a_{u_0}=a_0=0$,

```math
\nu_2(3X_1+1)
=
g_{u_0}+1
=
2-L_{u_0+1}
\in\{1,2\}.
```

The four values in (SDN-R7e.9) give the following exact local alternatives:

| $q$ | $X_1\pmod {32}$ | $\nu_2(3X_1+1)$ | $L_{u_0+1}$ | necessary $\mathsf U/\mathsf V$ |
|---:|---:|---:|---:|---:|
| $1$ | $23$ | $1$ | $1$ | $>8/7$ |
| $3$ | $25$ | $2$ | $0$ | $>8/5$ |
| $5$ | $27$ | $1$ | $1$ | $>8/3$ |
| $7$ | $29$ | $3$ | impossible | $>8$ |

It remains to eliminate the first three alternatives at the asserted scope.
Let $y_0=x,y_1,\ldots,y_{u_0-1}$ be the actual odd states through the first
mechanical sheet. Only for $0\le r\le u_0-2$ use

```math
2^{a_r+1}y_{r+1}=3y_r+1;
\tag{SDN-R7e.11}
```

the terminal relation is instead

```math
3y_{u_0-1}+1=2X_1.
\tag{SDN-R7e.12}
```

For $q=1$, start the next sheet at $X_1=2y_0+1$. If $u_0\ge4$, the first
three transitions give the state/height pairs

```math
(2y_1+1,1),
\qquad
(4y_2+1,2),
\qquad
(y_3,0).
```

The orbit then shadows the first-sheet states, and the early terminal
relation (SDN-R7e.12) returns it to $(X_1,1)$ after exactly $n_0$ binary
steps and $u_0$ odd transitions. When $u_0=3$, the third transition returns
directly from $(4y_2+1,2)$ to $(X_1,1)$ with exact valuation three, giving
the same return. If $d=2$, this height-one return lands at the normalized
endpoint $2u_0=u$, contradicting $L_u=L_0=0$. If $d\ge3$, it is an internal
return, so $X_1$ lies on a reduced-row periodic orbit. The full periodic
point $x$ reaches $X_1$, hence lies on that shorter orbit as well; the
declared full word has proper period.

For $q=3$, there are two possible shadow states:

```math
(y_r+2,0)
\xrightarrow{\ a_r=1\ }
(2y_{r+1}+3,1),
\qquad
(2y_r+3,1)
\xrightarrow{\ a_r=0\ }
(y_{r+1}+2,0).
```

The opposite increment in either state has excessive dyadic valuation.
Starting from $(2y_0+3,1)$ therefore forces $a_r=0$ at even $r$ and
$a_r=1$ at odd $r$, only for $0\le r\le u_0-2$; append the universal
terminal value $a_{u_0-1}=1$ separately. If $u_0$ is even, this gives
$z_0=u_0/2$, contrary to positivity. If $u_0$ is odd, it gives
$z_0=(u_0+1)/2$. Positive $D_{\mathrm{red}}$ then leaves only
$u_0\in\{3,5\}$: indeed,
$\log_2 3>19/12$ (equivalently $3^{12}>2^{19}$) forces $u_0<6$.
Both rows have
$\mathsf U/\mathsf V<8/5$, contrary to (SDN-R7e.10).

Finally take $q=5$. By (SDN-R7e.2a), $\alpha<3/4$. The necessary ratio
$\mathsf U/\mathsf V>8/3$ implies
$u_0\ge10$: for $u_0\le8$,

```math
\frac{\mathsf U}{\mathsf V}
<
\left(\frac{2^{7/4}}3\right)^{u_0}
\le
\frac{2^{14}}{3^8}
<
\frac83,
```

while for $u_0=9$ the interval leaves only $z_0=6$, and
$\gcd(9,6)=3$.

For a shadow state $Z=2^hy_r+c$, put

```math
E:=h+a_r+1,
\qquad
R:=3c+1-2^h.
```

Equation (SDN-R7e.11) gives
$3Z+1=2^Ey_{r+1}+R$. This is an exact finite carry rule: if
$\nu_2(R)<E$, the next height is $E-\nu_2(R)$; if
$\nu_2(R)>E$, the next height is zero. Equality is impossible: after
division by $2^E$, the odd base state and odd residual cancel to even order,
so the actual valuation exceeds the maximal exponent $E$ allowed by a
nonnegative next shadow height.

Starting from $A:=(h,c)=(1,5)$, every initial mechanical pair $01$ returns
to $A$:

```math
(1,5)\xrightarrow{\ 0\ }(1,7)
\xrightarrow{\ 1\ }(1,5).
```

An even phase with increment one must exist. If $u_0$ is odd, the universal
terminal increment $a_{u_0-1}=1$ is at an even phase. If $u_0$ is even and
every even increment were zero, $\alpha>1/2$ and absence of consecutive
zeros would force the pure alternating word, giving $z_0=u_0/2$ contrary
to $D_{\mathrm{red}}>0$.

Let $2m$ be the first such even phase. Since
$\alpha>\log_2 3-1>4/7$, one has $m\le3$; otherwise the last preceding
even zero would give $\alpha<m/(2m-1)\le4/7$. Minimality gives the exact
three alternatives

```math
m=1:\ \frac23\le\alpha<\frac34,
\qquad
m=2:\ \frac35\le\alpha<\frac23,
\qquad
m=3:\ \frac47<\alpha<\frac35.
```

Each interval gives $a_{2m+1}=0$, and $\alpha>1/2$ then gives
$a_{2m+2}=1$. The already proved $u_0\ge10$ ensures
$2m+2\le8\le u_0-2$, so all three transitions lie in the valid range of
(SDN-R7e.11). The carry rule gives

```math
(1,5)\xrightarrow{\ 1\ }(2,7)
\xrightarrow{\ 0\ }(2,9)
\xrightarrow{\ 1\ }(1,3).
```

Thereafter $(1,3)$ on input zero has $(E,\nu_2(R))=(2,3)$ and goes to
$(0,2)$, whereas input one has the forbidden equality $(3,3)$. From
$(0,2)$, input one has $(E,\nu_2(R))=(2,1)$ and returns to $(1,3)$,
whereas input zero has the forbidden equality $(1,1)$. Thus the increment
tail alternates through $r=u_0-2$, while
$a_{u_0-1}=1$ is again appended separately. Counting increments gives

```math
z_0=
\begin{cases}
u_0/2+1,&u_0\text{ even},\\
(u_0+1)/2,&u_0\text{ odd}.
\end{cases}
```

In the even case, $\log_2 3>19/12$ makes positivity force $u_0\le10$, and
$u_0\ge10$ leaves the noncoprime reduced pair $(u_0,z_0)=(10,6)$. In the
odd case, the same bound makes positivity force $u_0\le5$, contradicting
$u_0\ge10$. Both are impossible.
This eliminates $q=5$.
Thus $p_0=u_0$ forces only the proper-period $q=1$ alternative, proving
(SDN-R7e.6). Finally, $p_0\le u_0-1$ gives

```math
\left\lfloor\frac{p_0n_0}{u_0}\right\rfloor
\le n_0-2;
```

combine this with (SDN-R7e.4) to obtain (SDN-R7e.7). $\square$

### SDN-R7f. Sheet-Atom Reformulation And Comparable-Rung Carry Corridor

**Status: Proved for positive noncoprime SDN-R1 rows. The carry statements
apply to every comparable pair of decoded sheet rungs; they constrain, but
do not construct, a lower decoded rung. The final polynomial row window
imports CC-R11.**

Call a nonzero full-zero sheet ideal a **sheet zero atom** when it has no
proper nonzero full-zero sheet subideal. By SDN-R7e, every decoded rung has
normalized mass

```math
S_{+}^{\mathrm{sh}}(I_j)
=
G_0^{\mathrm{full}}+jD,
\qquad
0<G_0^{\mathrm{full}}<D.
\tag{SDN-R7f.1}
```

Here and below, existence of a decoded rung makes the arithmetic candidate
class nonempty, as required by SDN-R7e.

Consequently the following are equivalent:

1. every decoded rung $j\ge1$ contains a decoded lower rung;
2. every sheet zero atom lies on rung zero; and
3. every sheet zero atom $A$ satisfies

   ```math
   \boxed{S_{+}^{\mathrm{sh}}(A)<D.}
   \tag{SDN-R7f.2}
   ```

Every decoded ground ideal is itself a sheet zero atom. Thus higher-rung
comparability is exactly an atomic mass bound on the full sheet ideal
lattice.

Now suppose $0\le i<j$ are decoded rungs with

```math
I_i\subsetneq I_j,
\qquad
r:=j-i.
```

Write $M$ and $L$ for the child and parent profiles and put

```math
e_t(L):=t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t,
\qquad
p:=\min\{t:L_t>M_t\},
\qquad
q:=\max\{t:L_t>M_t\}.
\tag{SDN-R7f.3}
```

The first and last differing phases obey the exact carry corridor

```math
\boxed{
\nu_2(r)=e_p(L)-2,
\qquad
\nu_3(r)\ge u-q-1.}
\tag{SDN-R7f.4}
```

The ternary inequality is an equality whenever $L_q-M_q$ is odd, and in
all cases

```math
\boxed{2^{e_p(L)-2}3^{u-q-1}\mid r.}
\tag{SDN-R7f.5}
```

In particular,

```math
\boxed{
r\text{ odd}
\Longrightarrow
p=2,\quad M_2=0,\quad L_2=1,
\qquad
3\nmid r
\Longrightarrow
q=u-1.}
\tag{SDN-R7f.6}
```

Thus a skip coprime to six joins both temporal ends. Put
$\operatorname{odd}(r):=r/2^{\nu_2(r)}$. Its first contact also gives the
quantitative skip barrier

```math
\boxed{
\operatorname{odd}(r)D\ge3^{u-p-1}.}
\tag{SDN-R7f.7}
```

With $\lambda:=D/3^u=2^{\varepsilon_{n,u}}-1$, this implies

```math
\boxed{
\operatorname{odd}(r)\lambda
\ge
3^{-\nu_2(r)-3},
\qquad
r
\ge
\left(\frac1{27\lambda}\right)^{\log_3 2}.}
\tag{SDN-R7f.8}
```

In particular, adjacent comparability requires $\lambda\ge1/27$.

There is also an exact two-sided cofactor carry lock. If $p_j$ and $q_j$ are
the first and last occupied phases of the parent, put

```math
r_j
:=
\nu_2\!\left(S_{+}^{\mathrm{sh}}(I_j)\right)
=
\nu_2\!\left(G_j^{\mathrm{red}}\right)
=
e_{p_j}(L)-2,
\qquad
\tau_j:=u-q_j-1.
\tag{SDN-R7f.9}
```

Then

```math
\boxed{
\nu_3\!\left(G_j^{\mathrm{red}}\right)\ge\tau_j,
\qquad
2^{r_j}3^{\tau_j}\mid r.}
\tag{SDN-R7f.10}
```

The ternary inequality is an equality when $L_{q_j}$ is odd. Hence

```math
\boxed{
j<2^{r_j}3^{\tau_j}
\Longrightarrow
I_j\text{ contains no decoded lower rung}.}
\tag{SDN-R7f.11}
```

Such a rung is carry-locked and must be excluded directly rather than by
descent.

For an adjacent comparable drop, $r=1$ forces both lock orders to vanish.
Together with (SDN-R7f.6), this gives the exact endpoint condition

```math
\boxed{
I_{j-1}\subsetneq I_j
\Longrightarrow
r_j=\tau_j=0,
\quad
p_j=2,
\quad
q_j=u-1,
\quad
L_2=1.}
\tag{SDN-R7f.11a}
```

Finally define

```math
P(n,u):=1+\frac{250}{3}un^{13.3}.
\tag{SDN-R7f.12}
```

Every decoded rung satisfies $j<P(n,u)$. Hence every comparable filter is
confined to logarithmic temporal windows:

```math
\boxed{
p\le2+\log_2 P(n,u),
\qquad
q\ge u-1-\log_3 P(n,u).}
\tag{SDN-R7f.13}
```

**Proof.** Equation (SDN-R7f.1) is (SDN-R7e.3) rewritten using
$D=D_{\mathrm{cof}}D_{\mathrm{red}}$. Every nonzero full-zero ideal
contains a sheet zero atom because its ideal lattice is finite. By
SDN-R3a, a proper full-zero subideal is exactly deletion of a nonempty
neutral upper filter, and its rung is lower by the normalized filter mass
divided by $D$. Thus every higher rung contains a lower rung exactly when no
atom lies above ground. Equation (SDN-R7f.1) makes ground equivalent to
normalized mass below $D$, proving the three-way equivalence. The same mass
bound prevents a ground ideal from containing a nonempty neutral filter, so
every decoded ground ideal is atomic.

For a comparable pair, the normalized sheet-filter mass is

```math
S_{+}^{\mathrm{sh}}(I_j\setminus I_i)=rD.
```

At the first differing phase $p$, the top added cell has normalized weight

```math
2^{e_p(L)-2}3^{u-p-1}.
```

It is the unique added term of least dyadic order: lower cells in its column
have larger dyadic exponents, while the parent one positions $e_t(L)$ are
strictly increasing. Since $D$ is odd, its valuation is $\nu_2(r)$.

At the last differing phase $q$, put $R_q:=L_q-M_q$. The terms of least
ternary order sum to

```math
2^{e_q(L)-2}\left(2^{R_q}-1\right)3^{u-q-1},
```

and every earlier column has one more factor of three. This proves
(SDN-R7f.4); when $R_q$ is odd, $3\nmid2^{R_q}-1$, proving the equality
clause. Since $3\nmid D$, coprimality of two and three gives
(SDN-R7f.5).

If $r$ is odd, then $e_p(L)=2$. Since $e_p(L)\ge p$, and the rooted first
two phases satisfy
$L_0=M_0=L_1=M_1=0$, while legality and $z/u>1/2$ give
$\lfloor2z/u\rfloor=1$; hence $p=2$, $L_2=1$, and $M_2=0$. If $3\nmid r$,
(SDN-R7f.4) gives $q=u-1$. This proves (SDN-R7f.6).

The first-contact term is at most the whole positive filter mass, so

```math
rD
\ge
2^{e_p(L)-2}3^{u-p-1}
=
2^{\nu_2(r)}3^{u-p-1},
```

which proves (SDN-R7f.7). Since $e_p(L)\ge p$, one has
$p\le2+\nu_2(r)$. Dividing by $3^u$ gives the first inequality in
(SDN-R7f.8). The second follows by combining
$r\ge2^{\nu_2(r)}$ with
$r\ge(27\lambda)^{-1}(2/3)^{\nu_2(r)}$ at their intersection; when
$27\lambda>1$, it follows already from $r\ge1$.

Finally, SDN-R7e makes the first occupied parent cell the unique term of
least dyadic order in the whole normalized parent mass, with order $r_j$.
Every sheet filter inside the parent therefore has mass divisible by
$2^{r_j}$. Its mass is $rD$, while both $D$ and $D_{\mathrm{cof}}$ are odd,
so the displayed dyadic order equals that of $G_j^{\mathrm{red}}$ and
$2^{r_j}\mid r$.

Every parent cell also has ternary exponent at least $\tau_j$. The complete
last-column coefficient in the parent mass is
$2^{e_{q_j}(L)-2}(2^{L_{q_j}}-1)$, so
$\nu_3(S_{+}^{\mathrm{sh}}(I_j))\ge\tau_j$, with equality when
$L_{q_j}$ is odd. Since

```math
D_{\mathrm{cof}}\equiv\mathsf U^{d-1}\not\equiv0\pmod3,
\qquad
D\not\equiv0\pmod3,
```

this proves the ternary assertion for $G_j^{\mathrm{red}}$, and every
filter mass $rD$ gives $3^{\tau_j}\mid r$. Combining the coprime dyadic and
ternary divisors proves (SDN-R7f.10). No integer $1\le r\le j$ has the
required product divisibility when $j<2^{r_j}3^{\tau_j}$, proving
(SDN-R7f.11). If $r=1$, both orders vanish. Equation (SDN-R7f.6) fixes the
first and last differing phases, while $r_j=\tau_j=0$ fixes the first and
last occupied parent phases, proving (SDN-R7f.11a).

The row-uniform IA-R7.1 envelope combined with CC-R11 gives

```math
m_{\mathrm{mech}}(n,u)
<
\frac{1000}{3}un^{13.3}.
```

The decoded quotient is positive and decreases by four per rung, so

```math
4j<X_\star(n,u)<m_{\mathrm{mech}}(n,u),
```

and therefore $j<P(n,u)$. For a comparable drop $r\le j$, apply this bound
to the two valuations in (SDN-R7f.4) to obtain (SDN-R7f.13). $\square$

### SDN-R7g. Bottom-Gap Cofactor Gate And No-Wrap Higher-Rung Closure

**Status: Proved for positive noncoprime SDN-R1 rows. Every decoded
full-zero sheet ideal has at least two global bottom gaps, and the displayed
no-wrap condition excludes every rung $j\ge2$.**

For a nonempty sheet ideal $I=I(L)$, define its global bottom-gap count by

```math
b_{\min}^{\mathrm{sh}}(I)
:=
\left|\operatorname{Min}_{\mathrm{sh}}(I)\right|.
```

The exact temporal formula is

```math
\boxed{
b_{\min}^{\mathrm{sh}}(I)
=
\left|
\left\{
t:
L_t>0,
\quad
L_{t-1}=0\ \text{or}\ a_{t-1}=1
\right\}
\right|.}
\tag{SDN-R7g.1}
```

If this count is one, then for some phase $p$ one has exactly

```math
\boxed{
L=e_p
\quad\text{or}\quad
L=e_p+e_{p+1}.}
\tag{SDN-R7g.2}
```

The singleton requires $a_{p-1}=1$; the adjacent pair additionally has
$a_p=0$. Both profiles have height one.

Neither profile can be full zero on a noncoprime row. Consequently every
decoded noncoprime sheet rung satisfies

```math
\boxed{b_{\min}^{\mathrm{sh}}(I_j)\ge2.}
\tag{SDN-R7g.3}
```

The boundary case is also rigid. If
$b_{\min}^{\mathrm{sh}}(I_j)=2$, then the temporal support has exactly two
connected components:

```math
\boxed{
b_{\min}^{\mathrm{sh}}(I_j)=2
\Longrightarrow
\#\pi_0\{t:L_{j,t}>0\}=2.}
\tag{SDN-R7g.3a}
```

Each component is a height-one singleton or a height-one adjacent pair
across a zero mechanical increment. Consequently there are nonnegative
integers $A_i,B_i$ and coefficients $c_i\in\{1,5\}$ such that

```math
\boxed{
S_{+}^{\mathrm{sh}}(I_j)
=
c_1 2^{A_1}3^{B_1}
+
c_2 2^{A_2}3^{B_2},
\qquad
D_{\mathrm{cof}}\mid
c_1 2^{A_1}3^{B_1}
+
c_2 2^{A_2}3^{B_2}.}
\tag{SDN-R7g.3b}
```

Normalize the sheet-cell weight as in SDN-R7e and put

```math
s_{+,\min}^{\mathrm{sh}}(I)
:=
\min_{x\in I}
\frac{\operatorname{wt}_{+}^{\mathrm{sh}}(x)}{24}.
```

Assume the exact no-wrap condition

```math
S_{+}^{\mathrm{sh}}(I_j)
-
s_{+,\min}^{\mathrm{sh}}(I_j)
<D.
\tag{SDN-R7g.4}
```

Then

```math
\boxed{j\in\{0,1\}.}
\tag{SDN-R7g.5}
```

Thus no decoded no-wrap noncoprime rung exists at level $j\ge2$, without
using the coprime support floor of SDP-R18l. At the remaining level one, if
$b:=b_{\min}^{\mathrm{sh}}(I_1)$, then

```math
\boxed{
(b-1)G_0^{\mathrm{red}}<D_{\mathrm{red}}.}
\tag{SDN-R7g.6}
```

Every bottom cell $m\in\operatorname{Min}_{\mathrm{sh}}(I_1)$ also obeys

```math
\boxed{
D_{\mathrm{cof}}G_0^{\mathrm{red}}
<
\frac{\operatorname{wt}_{+}^{\mathrm{sh}}(m)}{24}
<
D_{\mathrm{cof}}
\left(D_{\mathrm{red}}-(b-2)G_0^{\mathrm{red}}\right)
\le D.}
\tag{SDN-R7g.7}
```

**Proof.** Equation (SDN-R7g.1) is SDN-R2.5 with the child profile zero.
Positive $D$ gives $z/u>\log_2 3-1>1/2$, so the mechanical increment word
has no consecutive zeros. If a supported phase is not counted in
(SDN-R7g.1), its predecessor is supported and the intervening increment is
zero. The preceding increment is therefore one, so that predecessor is a
bottom phase. With only one bottom phase, support can consequently extend
from its first phase across at most one zero increment. Legality fixes both
occupied heights to one and proves (SDN-R7g.2).

For the singleton, its normalized mass is a monomial $2^A3^B$. For the
adjacent pair, $a_p=0$ makes the two normalized cell weights have ratio
$2/3$, so, after extracting the smaller ternary power, their sum is

```math
5\cdot2^A3^B.
```

Here all displayed exponents are nonnegative. The geometric cofactor is odd,
and reduction of its geometric sum modulo three gives
$D_{\mathrm{cof}}\equiv\mathsf U^{d-1}\not\equiv0\pmod3$. It is therefore
coprime to six and satisfies

```math
D_{\mathrm{cof}}\ge\mathsf U+\mathsf V\ge7.
```

It therefore divides neither possible normalized mass. But SDN-R7e.3 says
$D_{\mathrm{cof}}$ divides the normalized mass of every decoded rung.
Indeed, coprimality with $2^A3^B$ would force
$D_{\mathrm{cof}}=1$ in the singleton case and
$D_{\mathrm{cof}}\mid5$ in the adjacent-pair case, both contrary to
$D_{\mathrm{cof}}\ge7$. This proves (SDN-R7g.3).

Suppose next that $b_{\min}^{\mathrm{sh}}(I)=2$ and the temporal support is
connected. After the first occupied phase, exactly one supported phase is
preceded by a mechanical increment one. Since consecutive zeros do not
occur, the complete internal increment word and all legal height vectors are
the following finite list. Put

```math
K:=
2^{p+\lfloor pz/u\rfloor-3}3^{u-p-1},
```

the normalized bottom weight in the first supported phase. The last column
records the odd coefficient after stripping powers of two and three from the
component mass.

| Internal word | Legal height vector | Normalized component mass | Stripped coefficient |
|---|---|---:|---:|
| $1$ | $(1,1)$ | $7K/3$ | $7$ |
| $1$ | $(1,2)$ | $3K$ | $1$ |
| $10$ | $(1,1,1)$ | $29K/9$ | $29$ |
| $10$ | $(1,2,1)$ | $35K/9$ | $35$ |
| $10$ | $(1,2,2)$ | $13K/3$ | $13$ |
| $01$ | $(1,1,1)$ | $23K/9$ | $23$ |
| $01$ | $(1,1,2)$ | $3K$ | $1$ |
| $010$ | $(1,1,1,1)$ | $85K/27$ | $85$ |
| $010$ | $(1,1,2,1)$ | $97K/27$ | $97$ |
| $010$ | $(1,1,2,2)$ | $35K/9$ | $35$ |

Indeed, successive bottom-cell weights change by the factor
$2^{1+a_t}/3$, and a height-two column contributes $3/2$ times its bottom
weight. These two rules give every table entry directly. If the internal
word has $\ell$ transitions, its component ends by phase $p+\ell\le u-1$,
so $K/3^\ell$ remains an integral $2,3$-monomial.

There is no positive reduced row with $u_0\le2$. At $u_0=3$, positivity and
coprimality force $(u_0,z_0)=(3,2)$. For $d=2$ this gives
$D_{\mathrm{cof}}=\mathsf U+\mathsf V=59$, which divides none of the table
coefficients; for $d\ge3$ it is already at least $2617$. On every other row,
$u_0\ge4$ gives $\mathsf V\ge81$, $\mathsf U\ge128$, and
$D_{\mathrm{cof}}\ge209$. Because the cofactor is coprime to six, its
divisibility would force it to divide the stripped coefficient. Every
coefficient is at most $97$, a contradiction. Thus the support is not
connected.

If the support is disconnected, the first phase of each component is a
bottom phase. Exactly two bottom phases therefore means exactly two
components and no internal increment one in either component. Absence of
consecutive zeros restricts each component to a singleton or one adjacent
zero-increment pair, and legality fixes height one. This proves
(SDN-R7g.3a)--(SDN-R7g.3b).

Now write

```math
S:=S_{+}^{\mathrm{sh}}(I_j)
=
G_0^{\mathrm{full}}+jD,
\qquad
b:=b_{\min}^{\mathrm{sh}}(I_j).
```

Under (SDN-R7g.4), every bottom-cell weight is strictly greater than
$S-D$. The bottom cells are distinct and their weights sum to at most $S$,
so

```math
b(S-D)<S.
```

Since $G_0^{\mathrm{full}}>0$, this implies
$j<b/(b-1)$. Equation (SDN-R7g.3) makes the right side at most two, proving
(SDN-R7g.5).

At $j=1$, the same strict inequality gives

```math
(b-1)G_0^{\mathrm{full}}<D.
```

Use
$G_0^{\mathrm{full}}=D_{\mathrm{cof}}G_0^{\mathrm{red}}$ and
$D=D_{\mathrm{cof}}D_{\mathrm{red}}$ to obtain (SDN-R7g.6). Finally,
(SDN-R7g.4) makes every bottom-cell normalized weight greater than
$G_0^{\mathrm{full}}$. Subtracting the other $b-1$ bottom weights from
$S=G_0^{\mathrm{full}}+D$ gives the strict upper bound in (SDN-R7g.7); the
last weak bound uses $b\ge2$. $\square$

### SDN-R7h. Two-Sheet Ground Three-Bottom Floor

**Status: Proved for decoded two-sheet profiles with two bottom gaps whose
first occupied phase lies in the first reduced sheet. The ground corollary
additionally assumes least period.**

Assume $d=2$ and let a decoded sheet profile have

```math
b_{\min}^{\mathrm{sh}}(I)=2,
\qquad
p:=\min\{t:L_t>0\}<u_0.
```

Then the profile has proper sheet period. Consequently every least-period
two-sheet ground decoding satisfies

```math
\boxed{b_{\min}^{\mathrm{sh}}(I_0)\ge3.}
\tag{SDN-R7h.1}
```

**Proof.** Put

```math
J_t
:=
t+\left\lfloor\frac{tz_0}{u_0}\right\rfloor
=
\left\lfloor\frac{tn_0}{u_0}\right\rfloor,
\qquad
c_0:=1,
\qquad
c_1:=5.
```

By SDN-R7g.3a--SDN-R7g.3b, the support consists of two disconnected
height-one components beginning at phases $p<q$. Encode a singleton by
$\delta=0$ and a zero-increment adjacent domino by $\delta=1$. The
normalized mass of one component is

```math
T(t,\delta)
=
c_\delta
2^{J_t-3}
3^{2u_0-t-1-\delta}.
\tag{SDN-R7h.2}
```

Factoring the common powers from $T(p,\delta_p)+T(q,\delta_q)$ shows that
full cofactor divisibility is equivalent to

```math
\boxed{
\mathsf U+\mathsf V
\mid
c_{\delta_p}3^B
+
c_{\delta_q}2^A,}
\qquad
A:=J_q-J_p,
\qquad
B:=q-p+\delta_q-\delta_p.
\tag{SDN-R7h.3}
```

The omitted common factor is a $2,3$ monomial and
$D_{\mathrm{cof}}=\mathsf U+\mathsf V$ is coprime to six. Also $p\ge2$,
$J_p\ge3$, and $J_{u_0-1}=n_0-2$.

Suppose first that $q<u_0$. Then

```math
A\le n_0-5,
\qquad
B\le u_0-2.
```

The positive right side of (SDN-R7h.3) is therefore at most

```math
\frac5{9}\mathsf V+
\frac5{32}\mathsf U
<
\mathsf U+\mathsf V,
```

so it cannot be divisible by $\mathsf U+\mathsf V$.

It remains to write $q=u_0+r$, where $0\le r<u_0$. If $r>p$, put

```math
A':=J_r-J_p,
\qquad
B':=r-p+\delta_q-\delta_p.
```

Then $A=n_0+A'$ and $B=u_0+B'$. Reduction modulo
$\mathsf U+\mathsf V$ turns (SDN-R7h.3) into

```math
c_{\delta_p}3^{B'}
-
c_{\delta_q}2^{A'}
\equiv0
\pmod{\mathsf U+\mathsf V}.
\tag{SDN-R7h.4}
```

Here

```math
1\le A'\le n_0-5,
\qquad
0\le B'\le u_0-2,
```

so the two positive terms in (SDN-R7h.4) are respectively smaller than
$\mathsf V$ and $\mathsf U$. Their difference has absolute value below
$\mathsf U+\mathsf V$ and is nonzero by unique prime factorization with
$c_{\delta}\in\{1,5\}$. This is impossible.

If $r<p$, put

```math
A':=J_p-J_r,
\qquad
B':=p-r+\delta_p-\delta_q.
```

Now $A=n_0-A'$ and $B=u_0-B'$. Multiplication by the unit
$2^{A'}3^{B'}$ reduces (SDN-R7h.3) to

```math
c_{\delta_p}2^{A'}
-
c_{\delta_q}3^{B'}
\equiv0
\pmod{\mathsf U+\mathsf V}.
\tag{SDN-R7h.5}
```

If $\delta_p=0$, then $A'\le n_0-2$. If $\delta_p=1$, the domino condition
$a_p=0$ and $a_{u_0-1}=1$ give $p\le u_0-2$ and
$J_{p+1}=J_p+1\le n_0-2$, sharpening this to
$A'\le n_0-3$. Hence
$c_{\delta_p}2^{A'}<\mathsf U$. Disconnectedness gives

```math
q-p\ge2+\delta_p,
\qquad
B'\le u_0-2-\delta_q,
```

and therefore $c_{\delta_q}3^{B'}<\mathsf V$. Again the difference is
nonzero and has absolute value below the modulus, a contradiction.

Finally let $r=p$. If $\delta_p=\delta_q$, the two components are exact
$u_0$-shifts, so $L_{t+u_0}=L_t$ and the profile has proper sheet period. If
$(\delta_p,\delta_q)=(0,1)$, the right side of (SDN-R7h.3) is congruent to
$-2\mathsf V$ modulo $\mathsf U+\mathsf V$. If
$(\delta_p,\delta_q)=(1,0)$, multiplying it by three gives residue
$2\mathsf V$. Both residues are nonzero because
$0<2\mathsf V<\mathsf U+\mathsf V$. Thus unequal component types cannot
decode, and equal types give proper period.

Every least-period two-sheet ground decoding has $p_0<u_0$ by SDN-R7e and
has at least two bottom gaps by SDN-R7g. The two-bottom case has just been
shown to have proper period, proving (SDN-R7h.1). $\square$

### SDN-R7i. Two-Bottom Last-Sheet Localization

**Status: Proved for every decoded noncoprime profile with two bottom gaps
whose first occupied phase lies in the first reduced sheet. The ground
separation corollary additionally assumes least period and $d\ge3$.**

Assume

```math
b_{\min}^{\mathrm{sh}}(I)=2,
\qquad
p:=\min\{t:L_t>0\}<u_0,
```

and let $q$ be the first phase of the second support component. Then that
component begins strictly inside the last reduced sheet:

```math
\boxed{
q=(d-1)u_0+r,
\qquad
1\le r<u_0.}
\tag{SDN-R7i.1}
```

Consequently all internal seam heights vanish. If a least-period ground
decoding has $d\ge3$ and exactly two bottom gaps, then its reduced blocks are
nonconstant and SDN-R7b gives the stronger separation

```math
\boxed{
\varepsilon_{n,u}>\log_2 3.}
\tag{SDN-R7i.2}
```

**Proof.** Retain the component code
$\delta\in\{0,1\}$ and $c_0=1,c_1=5$ from SDN-R7h, but allow every
$d\ge2$. With

```math
J_t:=t+\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
```

the two component masses are

```math
T_d(t,\delta)
=
c_\delta2^{J_t-3}3^{du_0-t-1-\delta}.
```

Write $q=su_0+r$, where $0\le r<u_0$. Since
$J_{su_0+r}=sn_0+J_r$, factoring the common $2,3$ monomial reduces cofactor
divisibility to

```math
D_{\mathrm{cof}}\mid
c_{\delta_p}3^B+c_{\delta_q}2^A,
\qquad
A:=J_q-J_p,
\qquad
B:=q-p+\delta_q-\delta_p.
\tag{SDN-R7i.3}
```

As before, $p\ge2$, $J_p\ge3$, and $J_r\le n_0-2$. If $s\le d-2$, then

```math
A\le(s+1)n_0-5,
\qquad
B\le(s+1)u_0-2.
```

Therefore the positive right side of (SDN-R7i.3) is at most

```math
\frac5{32}\mathsf U^{s+1}
+
\frac5{9}\mathsf V^{s+1}
<
\mathsf U^{d-1}+\mathsf V^{d-1}
\le
D_{\mathrm{cof}},
```

contradicting divisibility. Hence $s=d-1$.

It remains to exclude $r=0$. In that case the right side of
(SDN-R7i.3) is

```math
c_{\delta_p}
\frac{\mathsf V^{d-1}}{3^{p-\delta_q+\delta_p}}
+
c_{\delta_q}
\frac{\mathsf U^{d-1}}{2^{J_p}}.
```

If $\delta_p=0$, the first coefficient is at most $1/3$; if
$\delta_p=1$, it is at most $5/9$. The second coefficient is at most $5/8$
because $J_p\ge3$. The sum is again strictly smaller than
$\mathsf U^{d-1}+\mathsf V^{d-1}\le D_{\mathrm{cof}}$, a contradiction.
This proves (SDN-R7i.1).

For a least-period ground decoding, SDN-R7e gives $p_0<u_0$. Equation
(SDN-R7i.1) leaves the first and last support components strictly inside
their sheets and every middle sheet empty, so all internal seams have height
zero. When $d\ge3$, the first, empty middle, and last reduced blocks are
nonconstant. SDN-R7b on its exact endpoint-zero ground domain then gives
(SDN-R7i.2). $\square$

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
the exact augmentation gate modulo $D_{\mathrm{red}}$; it is necessary but
not sufficient.
The toric difference-of-powers factors are the sheet-character norm, not an
unexplained residue of the coprime presentation.

SDN-R3a lifts that full character to the same positive $24D$-quantized
filter mass and $4D$ loss ladder as in the coprime workspace. SDN-R7a proves
that the quotient ladder is unchanged along a reduced ray and isolates a
least-period survivor as a genuinely new cofactor decoding. SDN-R7b forces
nonconstant endpoint-zero block tuples off low rungs. SDN-R7c now supplies
the scope-safe arbitrary-seam replacement: after clearing the maximum seam
height, cofactor admissibility forces integral sheet oscillation unless the
word is repeated, and every least-period profile has rooted loss greater
than $55\cdot3^u/96$. SDN-R7d identifies each positive seam height with an
exact loss of binary agreement at the corresponding formal reduced-prefix
boundary. SDN-R7e imports the new primitive coprime ground residue only on
the reduced row, restores its exact full cofactor content, and pins the first
phase of every full rung. Candidate nonemptiness itself forces

```math
\frac{z_0}{u_0}<\log_2\!\left(\frac{10}{3}\right)-1<\frac34,
```

while every least-period ground survivor is interior-first in the first
reduced sheet and has
$\nu_2(G_0^{\mathrm{red}})\le n_0-5$.

SDN-R7f reformulates higher-rung descent as an exact sheet-zero-atom mass
bound and gives every already comparable pair an exact dyadic/ternary carry
corridor, quantitative skip barrier, and two-sided carry lock. SDN-R7g uses
the nontrivial cofactor to exclude every one-bottom profile. Therefore every
decoded sheet ideal has at least two bottom gaps, and every no-wrap rung
$j\ge2$ is now excluded. If there are exactly two bottom gaps, they lie in
two disconnected height-one singleton/domino components and obey the exact
two-token cofactor congruence. The surviving no-wrap higher branch is only
rung one; wrapped carry-open and carry-locked atoms remain. SDN-R7h excludes
the two-bottom least-period ground branch when $d=2$, so such a ground
survivor has at least three bottoms. SDN-R7i places every all-sheet
two-bottom ground survivor's second component strictly inside its last sheet;
for $d\ge3$ this enters SDN-R7b's endpoint-zero domain and forces
$\varepsilon_{n,u}>\log_2 3$.

The opening exhaustive panel is consistent with this boundary: $2{,}665$
reduced-core zeros appear among $72{,}674$ bounded legal profiles, while none
is full-$D$ zero. The separate arbitrary-seam implementation panel audited
$74{,}657$ legal profiles and found one nonrepeated cofactor-admissible case,
which saturated the predicted sheet-oscillation floor and failed none of the
exact identities. Both panels are empirical calibration only.

Independently of that panel, SDN-R8 puts every hypothetical nontrivial
positive least-period cycle in the regime $\delta\ge41$. Combined with
SDN-R5a, some sorted reduced-row layer then has rank at least
$\lceil41/d\rceil$, and every layer satisfies
$\delta_q\ge z_0-\operatorname{exc}_{\mathrm{gen}}(L)$. These rank transfers
do not imply an individual
layer zero or a proper full-$D$ neutral filter.

The following remain open:

1. exclude the remaining interior-first ground decoding under the exact
   reduced-row window, Beatty first-phase pin, valuation cap, and
   $\log_2(439/384)$ full-row separation threshold, using the stronger
   R7h/R7i bottom constraints on the two-sheet and two-bottom branches;
2. exclude the remaining no-wrap rung-one atom satisfying SDN-R7g.6--7;
3. prove the atomic mass bound or an order-preserving carry-completion
   theorem for wrapped higher rungs that pass the SDN-R7f corridor, while
   excluding carry-locked atoms directly;
4. convert the SDN-R7c arbitrary-seam loss floor and the SDN-R7d prefix
   carries into a proper sheet stabilizer or a full-$D$ comparable child;
5. control the legal braid matching between the $d$ sorted coprime layers;
6. classify mixed seam--interior neutral filters and cyclotomic sheet
   cancellation without treating the factors as independent CRT components;
7. extend the full modular character to $D<0$ only after an explicit audit of
   the all-sign RT hypotheses.

No noncoprime high-rank cycle exclusion, uniform neutral-filter existence
theorem, or all-sign sheet-character theorem is claimed.

## Source Map

| Result | Principal internal dependencies |
|---|---|
| SDN-R1--SDN-R1a | CTF-R13 fixed-clock cells; direct sheet-degree proof |
| SDN-R2 | SDN-R1--SDN-R1a; SDP-R18c clock identity |
| SDN-R3 | SDN-R1--SDN-R2; IA-R1.0; RT-R2; RT-R4 |
| SDN-R3a | SDN-R1a, SDN-R3, the full sheet character, and the row-arithmetic proof of SDP-R18g |
| SDN-R3b | SDN-R1a seam coordinates, SDN-R3a positive weight, reduction modulo $D_{\mathrm{red}}$, and the proper positive cofactor-subsum argument |
| SDN-R3c | SDN-R3a rung mass and the bottom seam weights of SDN-R3b |
| SDN-R4 | RT-R2 temporal intertwiner; direct sparse-boundary algebra |
| SDN-R5--SDN-R5a | SDP-R18 flat-core method; IA-R1 augmentation; direct order-statistic and convex-uncrossing proofs |
| SDN-R6 | SDN-R1 degree relation; SDP-R18b column gauge; IA-R1.0 Smith form |
| SDN-R7 | SDN-R1 ray translation; elementary affine monodromy iteration |
| SDN-R7a | IA-R3.29 mechanical cofactor factorization, fixed-numerator decoding, IA-R7.3, and, only for (SDN-R7a.6), the imported verified basin |
| SDN-R7b | CRF-R48 endpoint-zero block-loss decomposition, IA-R3.21, and SDN-R3a |
| SDN-R7c | IA-R3.29, RT-R6/RT-R9 integral cofactor oscillation, fixed-numerator decoding, and SDN-R3a; only (SDN-R7c.11) uses the verified basin |
| SDN-R7d | The decoded one-position formula and elementary affine prefix composition |
| SDN-R7e | SDP-R18j on the coprime reduced row, SDN-R3a/SDN-R7a reduced-ray scaling, SDN-R7d, IA-R7.1, and direct finite carry dynamics |
| SDN-R7f | SDN-R3a/SDN-R7e, finite sheet-ideal minimality, and direct first/last-contact valuations for the normalized sheet weights; only (SDN-R7f.12)--(SDN-R7f.13) additionally use IA-R7.1/CC-R11 |
| SDN-R7g | SDN-R2.5 bottom-gap geometry, SDN-R7e cofactor divisibility, and the positive no-wrap mass inequality |
| SDN-R7h | SDN-R7e/SDN-R7g, the two-component normalized mass formula, and direct reduction modulo $\mathsf U+\mathsf V$ |
| SDN-R7i | SDN-R7g two-token geometry, the geometric cofactor size bound, SDN-R7e ground first-sheet lock for the ground corollary, and SDN-R7b on the resulting endpoint-zero domain |
| SDN-R8 | NDC-R10.8/Brox descent-source bound; CC-R11; IA-R9.0; SDP-R8 numerical endpoint audit |

No external source is used directly in SDN-R1--SDN-R7i except the verified
basin imported only by the finite reduced-front corollary SDN-R7a.6 and the
cycle-scale corollary SDN-R7c.11, and CC-R11 in the polynomial contact
window SDN-R7f.12--SDN-R7f.13. The complete records for SDN-R8's imported
chain are in
[`sources.md`](../references/sources.md).
