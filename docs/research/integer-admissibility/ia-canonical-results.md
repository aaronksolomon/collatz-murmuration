# Integer Admissibility Canonical Results

Date: 2026-07-22

Status: active partial canonical results draft; IA-R1--IA-R6 are proved on
the reviewed pilot and first four wave scopes; the repository-wide IA result
survey is incomplete

This file follows
[`results-file-standard.md`](../results-file-standard.md), including its
stable-label, status, scope, derivation, and reusable named-subresult rules.
It is a consolidation layer above the permanent source results files, not a
replacement for them. A source theorem retains authority for its original
statement and hypotheses.

This file contains only theoretically proved, imported proved, or exact
computer-assisted proved claims. Conjectures and other unproved positive
claims are maintained separately in
[`ia-canonical-conjectures.md`](./ia-canonical-conjectures.md) and are not
available as theorem dependencies. Exact statements that a proved theorem
does not establish an open consequence may remain here as scope boundaries.

The current draft covers the completed 37-label pilot recorded in
[`canonical-results-consolidation/pilot-audit-report.md`](./canonical-results-consolidation/pilot-audit-report.md)
and the nineteen-label live-dependency wave recorded in
[`canonical-results-consolidation/wave-1-dependency-report.md`](./canonical-results-consolidation/wave-1-dependency-report.md).
The four-label arithmetic-obstruction wave is recorded in
[`canonical-results-consolidation/wave-2-dependency-report.md`](./canonical-results-consolidation/wave-2-dependency-report.md).
The thirteen-label closure wave and its reciprocal minimality audit are
recorded in
[`canonical-results-consolidation/wave-3-dependency-report.md`](./canonical-results-consolidation/wave-3-dependency-report.md)
and
[`canonical-results-consolidation/wave-3-minimality-audit.md`](./canonical-results-consolidation/wave-3-minimality-audit.md).
The noncoprime CRF wave is recorded in
[`canonical-results-consolidation/wave-4-dependency-report.md`](./canonical-results-consolidation/wave-4-dependency-report.md).
Results outside those audits have not been declared noncanonical; they enter
in later dependency-ordered survey waves.

## 1. Setting And Canonical Coordinates

Fix integers

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

Put

```math
d=\gcd(n,u)=\gcd(z,u),
\qquad
n=dn_0,
\quad
u=du_0,
\quad
z=dz_0,
```

and

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_0=\mathsf U-\mathsf V,
\qquad
S_d=\frac{\mathsf U^d-\mathsf V^d}{\mathsf U-\mathsf V}.
```

Thus $D=D_0S_d$. Choose $c,k\in\mathbb Z$ with
$cu_0+kz_0=1$, and define the sheet ring and transfer element

```math
\mathscr K_d
=\mathbb Z[S,S^{-1},Y]/(S^d-1,Y^{u_0}-2S^k),
\qquad
h=2S^cY^{z_0}-3.
```

The canonical coordinate order is:

```math
\text{physical phase}
\longrightarrow
\text{odd phase}
\longrightarrow
\text{temporal bridge order}
\longrightarrow
\text{Knight or sheet order}.
```

Every map between these orders is explicit in
[`pilot-translation-audit.md`](./canonical-results-consolidation/pilot-translation-audit.md).
In particular, no proof below uses an implicit cyclic reversal or root change.

## 2. Imported Proved Foundations

The following source files are imported under their exact local hypotheses:

- [Resonant Extension](./resonant-extension/resonant-extension-results.md):
  RE-R1--RE-R6;
- [Resonant Transfer](./resonant-transfer/resonant-transfer-results.md):
  RT-R1--RT-R14 and the proved RT-R15.1--RT-R15.5 identity, including
  RT-R7.7--RT-R7.9;
- [Constrained Rho Families](./constrained-rho-families/constrained-rho-families-results.md):
  CRF-R6, CRF-R6a, CRF-R8, CRF-R35, CRF-R42, CRF-R46--CRF-R50, and CRF-R53;
- [Reciprocal Band And Norm](./reciprocal-band-norm/reciprocal-band-norm-results.md):
  RBN-R7, RBN-R9.3, and RBN-R12d; and
- [Central Bridge](./central-bridge/central-bridge-results.md): CBR-R2--CBR-R4,
  CBR-R5--CBR-R15, CBR-R16.1--CBR-R17.6, CBR-R18.1--CBR-R19.4, and CBR-C2
  on its exact finite domain.

CBR-R13.5 supplies the geometric span weights and amplitude cap for the
quantitative CBR pin corollaries. RT-R5 imports WU-R4. These dependencies
remain visible rather than being hidden inside a canonical statement.

## 3. IA-R1 — Cyclic Transfer And Obstruction

**Status: Proved from RT-R1--RT-R2 and translation lemmas T1, T2, and T7.**

Let $m\ge1$, let $A_i$ be positive powers of $2$, let $B_i$ be positive
powers of $3$, and consider

```math
A_iy_{i+1}-B_iy_i=q_i,
\qquad i\pmod m.
\tag{IA-R1.1}
```

Write $A=\prod_iA_i$, $B=\prod_iB_i$, and assume $A\ne B$. For a directed
interval $I=[r,s)$, put

```math
\Theta_I(q)
=\sum_{j=r}^{s-1}
\left(\prod_{i=r}^{j-1}A_i\right)
\left(\prod_{i=j+1}^{s-1}B_i\right)q_j.
```

Then

```math
\boxed{A_Iy_s-B_Iy_r=\Theta_I(q),}
\tag{IA-R1.2}
```

interval contraction is associative, and the cyclic matrix $C$ of
(IA-R1.1) satisfies

```math
\boxed{
\det C=(-1)^{m-1}(A-B),
\qquad
\operatorname{SNF}(C)
=\operatorname{diag}(1,\ldots,1,|A-B|).}
\tag{IA-R1.3}
```

For a positive-$D$ Collatz row, the temporal mechanical circuit has
$A=2^n$ and $B=3^u$. The unimodular temporal-to-sheet map $\Psi_d$ satisfies

```math
\boxed{h\Psi_d(v)=\Psi_d(\mathcal G_av),}
\tag{IA-R1.4}
```

and

```math
\boxed{
\mathscr K_d/h\mathscr K_d
\cong\mathbb Z/D\mathbb Z,
\qquad
\operatorname{SNF}(m_h)
=\operatorname{diag}(1,\ldots,1,D).}
\tag{IA-R1.5}
```

When $d=1$, this quotient is exactly the RE-R4 Knight quotient:

```math
\boxed{
\mathscr K_1/h\mathscr K_1
\cong
\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3).}
\tag{IA-R1.6}
```

### Proof

Multiply the equation at $j$ by the earlier $A_i$ and later $B_i$ products
in $\Theta_I$; all interior terms cancel, proving (IA-R1.2) and associativity.
The cyclic determinant has only the all-$A_i$ and all-$B_i$ permutations.
Every proper determinantal divisor is one because suitable proper minors are
respectively powers of two and powers of three. This proves (IA-R1.3).

RT-R2 constructs a permutation monomial basis of $\mathscr K_d$ in which
multiplication by $h$ is $\mathcal G_a$, giving (IA-R1.4). Evaluation at the
RT scalar character is a surjection onto $\mathbb Z/D\mathbb Z$, while the
determinant of $m_h$ has absolute value $D$; equal finite orders give
(IA-R1.5). If $d=1$, then $S=1$, $Y^u=2$, and

```math
Y^n-3=Y^{u+z}-3\equiv2Y^z-3=h\pmod{Y^u-2},
```

which proves (IA-R1.6). $\square$

### Canonical companions retained unchanged

- **RE-R1 — Imported proved.** All-rooted-word obstruction and canonical
  bounded carry representative.
- **RE-R2 — Imported proved.** Filtered integral monodromy splitting and its
  unique unipotent splitting parameter.
- **RE-R4 — Imported proved.** Finite-support arithmetic relation lattices
  and their legal-realization boundary.
- **RE-R6 — Imported proved.** Exact class-level unification and the explicit
  class-versus-representative boundary.

These statements remain canonical because (IA-R1.5) alone does not preserve
bounded carry, filtered splitting, legality, support, locality, or norm data.

## 4. IA-R2 — Legal Transfer, Boundary, And Green Geometry

**Status: Proved from RE-R3, RE-R5, RT-R4, RT-R8, CRF-R35, CRF-R47,
CRF-R50, and translation lemmas T2--T5 and T8--T9.**

Let $L=(L_t)_{t\bmod u}$ be a legal canonical bridge rooted at an odd step,
let $\boldsymbol\gamma=(\gamma_t)_t$ be its zero-gap word, and let $a_t$ be
the mechanical increment word. With

```math
D_L=\operatorname{diag}(2^{L_t}),
```

one has the exact integral gauge

```math
\boxed{
\mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a,
\qquad
\mathcal G_ay=2^{-L}.}
\tag{IA-R2.1}
```

If $\mathcal G_a\alpha=\mathbf1$, then

```math
\boxed{
\mathcal G_a(\alpha-y)=\mathbf1-2^{-L},}
\tag{IA-R2.2}
```

which is the CRF-R35 mechanical Green equation.

On a coprime row, let $r_t=tz\bmod u$ and let $H_{r_t}=L_t$. The lifted
height $\mathfrak h_t=nt-uj_t$ satisfies

```math
\boxed{
\mathfrak h_t=r_t+uL_t,
\qquad
\mathcal P_L(Y)=\sum_tY^{-\mathfrak h_t}.}
\tag{IA-R2.3}
```

At the Knight unit $\gamma$,

```math
\boxed{
F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D.}
\tag{IA-R2.4}
```

For maximal constant-height Knight runs $[a_j,b_j]$ of height $h_j$,

```math
\boxed{
(1-Y^{-1})\mathcal P_L(Y)
=\sum_j
\left(
Y^{-a_j-uh_j}-Y^{-(b_j+1)-uh_j}
\right).}
\tag{IA-R2.5}
```

For every row and every $V\in\mathscr K_d$, define

```math
\partial_dV=((Y-1)V,(S-1)V)=(Q_Y,Q_S).
```

Then

```math
\boxed{
V=J_YQ_Y-2J_SQ_S,}
\tag{IA-R2.6}
```

and a pair $(P,Q)$ is a boundary pair exactly when

```math
\boxed{(S-1)P=(Y-1)Q.}
\tag{IA-R2.7}
```

When $d=1$, $Q_S=0$, and the inner boundary class is the class of the CBR
polynomial

```math
Q_L^\partial=(Y-1)\mathcal V_L-d_0(Y^u-2).
\tag{IA-R2.8}
```

On the CRF-R48 concatenated reduced-block domain, the sheet boundary has
temporal coefficients and weighted trace

```math
\boxed{
q_{j,s}=v_{j+1,s}-v_{j,s},
\qquad
\sum_s\omega_s^{(0)}q_{j,s}
=-2^M(\Delta_{j+1}-\Delta_j).}
\tag{IA-R2.9}
```

The legal maximum-rooted bridge language itself is exact. With

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor,
```

a height array comes from a legal maximum-walk rooted gap word exactly when

```math
\boxed{
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t,}
\tag{IA-R2.10}
```

and then

```math
\boxed{\gamma_t=a_t+L_t-L_{t+1}.}
\tag{IA-R2.10a}
```

Put

```math
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

The rooted loss has the exact laminar coarea decomposition

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t.}
\tag{IA-R2.11}
```

Every superlevel set is a disjoint union of ordinary intervals. A unit
interval $[p,q)$ changes the mechanical gap word only at its two endpoints,
so (IA-R2.11) is an exact additive syndrome of legal laminar interval tokens.

### Proof

The bridge identity $\gamma_t=a_t+L_t-L_{t+1}$ gives (IA-R2.1) by direct
substitution; subtracting from $\mathcal G_a\alpha=\mathbf1$ gives
(IA-R2.2). Bridge reconstruction gives
$j_t=\lfloor tn/u\rfloor-L_t$, hence
$nt-uj_t=r_t+uL_t$ and (IA-R2.3). Evaluation using $\gamma^u=2$ and
$\gamma^n=3$ gives (IA-R2.4). Multiplying each constant run by
$1-Y^{-1}$ telescopes to its two endpoints, proving (IA-R2.5); the closing
endpoint is included before equal exponents are collected.

The sheet relation gives
$J_Y(Y-1)-2J_S(S-1)=1$, which proves (IA-R2.6). The same Bézout identity
splits the two-term boundary complex and yields (IA-R2.7). At $d=1$, T4 and
CBR-R2.14 give (IA-R2.8). Finally, multiplication by $S-1$ is the cyclic
block difference in temporal coordinates; pairing it with the reduced
mechanical weights proves (IA-R2.9).

Taking first differences of
$P(t)=\lfloor tz/u\rfloor-L_t$ proves (IA-R2.10a); nonnegative gaps are
equivalent to the step inequality in (IA-R2.10), and nonnegative $L$ is
equivalent to maximum rooting. Expanding
$1-2^{-L_t}=\sum_{h=1}^{L_t}2^{-h}$ and interchanging the finite sums proves
(IA-R2.11). The endpoint statement follows by taking first differences of a
unit interval. $\square$

### Canonical companions retained unchanged

- **CBR-R2 — Imported proved.** Degree-$<u$ boundary reconstruction, legality
  decoder, valuation formulas, and primitive content.
- **CBR-R3 — Imported proved.** Nested legal layers, coarea, Green pairing,
  and two exact boundary ledgers.
- **CRF-R48 — Imported proved.** Full legal concatenation, block loss, and
  Fourier decomposition, rather than only its cyclic derivative.
- **RT-R5 — Imported proved from WU-R4 and RT-R2.** Carry-completed
  representative transfer with its sign, support, and locality boundary.
- **CRF-R6 and CRF-R8 — Imported proved.** Equations IA-R2.10--IA-R2.11
  retain their exact legal-language and laminar-token conclusions.
- **CRF-R6a — Imported proved.** On coprime rows the maximum-walk odd root is
  unique, so no maximum-plateau tie-break is needed. Noncoprime canonical
  rooting retains its separate tie-break.

The signed boundary pair reconstructs $V$ but does not make either component
a positive or legal source independently.

## 5. IA-R3 — Integral Repayment And Noncoprime Sheets

**Status: Proved from RT-R3, RT-R4, RT-R6, RT-R9, RT-R12--RT-R14, CRF-R42,
CRF-R46, CRF-R48--CRF-R49, CRF-R53, RBN-R7, IA-R2.9--IA-R2.11, and
negative translation T10.**

Put $A=2S^cY^{z_0}$ and define

```math
W_{\mathrm{in}}
=\sum_{j=0}^{u_0-1}3^{u_0-1-j}A^j,
```

```math
W_{\mathrm{out}}
=\sum_{\ell=0}^{d-1}
(\mathsf U S)^\ell\mathsf V^{d-1-\ell},
\qquad
W=W_{\mathrm{in}}W_{\mathrm{out}}.
```

Then

```math
\boxed{hW=D,}
\tag{IA-R3.1}
```

and for $V\in\mathscr K_d$,

```math
\boxed{
hU=V\text{ for some }U\in\mathscr K_d
\iff
WV\in D\mathscr K_d,
\qquad
U=WV/D.}
\tag{IA-R3.2}
```

Repayment is equivalent to simultaneous integral repayment of the compatible
boundaries:

```math
\boxed{
hU=V
\iff
\begin{cases}
hB_Y=(Y-1)V,\\
hB_S=(S-1)V,
\end{cases}}
\tag{IA-R3.3}
```

with $U=J_YB_Y-2J_SB_S$. The outer sheet quotient has the exact extension

```math
\boxed{
0\longrightarrow\mathbb Z/S_d\mathbb Z
\longrightarrow\mathbb Z/D\mathbb Z
\longrightarrow\mathbb Z/D_0\mathbb Z
\longrightarrow0.}
\tag{IA-R3.4}
```

It splits exactly when

```math
\boxed{\gcd(D_0,S_d)=\gcd(D_0,d)=1.}
\tag{IA-R3.5}
```

When $d=1$, put $f=Y^u-2$ and $h=2Y^z-3$. For
$Q\in\mathbb Z[Y]_{<u}$,

```math
\boxed{
Q(\gamma)\equiv0\pmod D
\iff
\exists!\,B_Q\in\mathbb Z[Y]_{<u}:
Q=hB_Q\text{ in }\mathbb Z[Y]/(f).}
\tag{IA-R3.6}
```

The exact Green numerator gives

```math
\boxed{DB_Q=[QW_{\mathrm{in}}]_{Y^u=2}.}
\tag{IA-R3.7}
```

### Noncoprime potential, seams, and legal closure

On cyclic sheet vectors define

```math
(\mathcal T_d\mathbf r)_j=\mathsf U r_{j+1}-\mathsf V r_j,
\qquad
(\nabla\mathbf r)_j=r_{j+1}-r_j.
```

For every integral block-defect vector $\boldsymbol\delta$,

```math
\boxed{
S_d\mid\Theta(\boldsymbol\delta)
\iff
\boldsymbol\delta=q\mathbf1+\mathcal T_d\mathbf r
\quad(q\in\mathbb Z,\ \mathbf r\in\mathbb Z^d).
}
\tag{IA-R3.8}
```

Its only ambiguity is
$\mathbf r\mapsto\mathbf r+k\mathbf1$,
$q\mapsto q-D_0k$. Every representation satisfies

```math
\boxed{
\langle\boldsymbol\delta,\nabla\mathbf r\rangle
=\frac{\mathsf U+\mathsf V}{2}\|\nabla\mathbf r\|_2^2.
}
\tag{IA-R3.9}
```

If $\mathbf r$ is nonconstant, then

```math
\boxed{\operatorname{osc}(\boldsymbol\delta)\ge\mathsf U+\mathsf V.}
\tag{IA-R3.10}
```

Equality holds exactly when a gauge shift makes
$\mathbf r=\mathbf1_A$ for a nonempty proper cyclic sheet set $A$; the
nonconstant defect values are $\mathsf U$ at entrances, $D_0$ inside,
$-\mathsf V$ at exits, and zero outside.

In the IA-R2.9 concatenated legal-block domain, put
$B_j=-2^M(\delta_{j+1}-\delta_j)$, with $S$ acting as the cyclic sheet
shift. Then

```math
\boxed{
\mathbf B=-2^M\mathcal T_d\nabla\mathbf r,
\qquad
\langle S\mathbf r,\mathbf B\rangle
=2^{M-1}(\mathsf U+\mathsf V)\|\nabla\mathbf r\|_2^2.
}
\tag{IA-R3.11}
```

If $\mathbf r$ is nonconstant, some nonempty proper superlevel set $A$
satisfies

```math
\langle\boldsymbol\delta,\nabla\mathbf1_A\rangle
\ge\frac{\mathsf U+\mathsf V}{2}|\partial A|,
```

and some cyclic component $[a,b)$ of $A$ obeys

```math
\boxed{\delta_{a-1}-\delta_{b-1}\ge\mathsf U+\mathsf V.}
\tag{IA-R3.12}
```

For legal reduced blocks of height at most $H$, define

```math
\mathcal M_0=\sum_s\omega_s^{(0)},
\quad
B_H=(1-2^{-H})\mathcal M_0,
\quad
C_H^{\mathrm{sh}}=\left\lfloor B_H/\mathsf U\right\rfloor.
```

Every cofactor-admissible legal loss vector has

```math
\boxed{|c_j^{\mathrm{sh}}|\le C_H^{\mathrm{sh}}<u_0/3.}
\tag{IA-R3.13}
```

Put
$\chi_{\mathrm{sh}}(K)=[\mathsf U^{-1}\Delta_0(K)]_{D_0}$. If
$4C_H^{\mathrm{sh}}<D_0$, centered code differences recover the carries
uniquely: with

```math
h_j=\operatorname{cent}_{D_0}
\left(\chi_{\mathrm{sh}}(K^{(j)})
-\chi_{\mathrm{sh}}(K^{(0)})\right),
```

cofactor closure is equivalent to

```math
\boxed{
d\mid\sum_jh_j,\quad
c_0^{\mathrm{sh}}=-\frac1d\sum_jh_j,\quad
c_j^{\mathrm{sh}}=c_0^{\mathrm{sh}}+h_j,\quad
|c_j^{\mathrm{sh}}|\le C_H^{\mathrm{sh}},
}
\tag{IA-R3.14}
```

```math
\boxed{
r_0=0,\quad
r_{j+1}=r_j+c_j^{\mathrm{sh}},\quad
r_d=0,
}
\tag{IA-R3.15}
```

and constancy in $j$ of

```math
\boxed{
q_j=\Delta_0(K^{(j)})
-(\mathsf U r_{j+1}-\mathsf V r_j).
}
\tag{IA-R3.16}
```

For the least cylinder pair $(R(K),H(K))$ and
$\tau(K)=H(K)-R(K)$,

```math
\boxed{
\chi_{\mathrm{sh}}(K)-\chi_{\mathrm{sh}}(K')
\equiv\tau(K')-\tau(K)\pmod{D_0}.
}
\tag{IA-R3.17}
```

Write the integral lifts of the least cylinder pairs as

```math
\widehat R_j=R_j+\mathsf U k_j,
\qquad
\widehat H_j=H_j+\mathsf V k_j.
```

The cofactor class vanishes exactly when some $a\in\mathbb Z$ gives constant
seams

```math
\boxed{\widehat H_j-\widehat R_{j+1}=a\qquad(j\bmod d).}
\tag{IA-R3.18}
```

A common lift-gauge shift sends $a\mapsto a-D_0t$. The full integer
obstruction vanishes exactly when

```math
\boxed{a\equiv0\pmod{D_0},}
\tag{IA-R3.19}
```

in which case a common gauge gives exact cyclic gluing
$\widehat H_j=\widehat R_{j+1}$.

For IA-R3.20--IA-R3.23 assume additionally that $z_0<u_0$, the condition used
by the RT-R13 legal-quantization branch. Every maximum-walk legal reduced
block then begins with parity bits `11`, hence

```math
\boxed{
R(K)\equiv3\pmod4,
\qquad
c_j=\widehat R_j-\widehat R_{j+1}\in4\mathbb Z.
}
\tag{IA-R3.20}
```

Combining (IA-R3.9) with this quantization gives the exact alternative

```math
\boxed{
\begin{array}{ll}
\text{either}&K^{(0)}=\cdots=K^{(d-1)}
\text{ and the concatenated word is a proper power},\\[1mm]
\text{or}&
\operatorname{osc}(\boldsymbol\delta)\ge4(\mathsf U+\mathsf V).
\end{array}}
\tag{IA-R3.21}
```

For height cap $H$, every legal bridge is bounded coordinatewise by the legal
bridge

```math
K_t^{\max,H}
=\min\left\{H,\left\lfloor\frac{tz_0}{u_0}\right\rfloor\right\}.
```

Thus the exact legal envelope is

```math
\boxed{
B_H^{\mathrm{leg}}
=\sum_{t=0}^{u_0-1}\omega_t^{(0)}
\left(
1-2^{-\min\{H,\lfloor tz_0/u_0\rfloor\}}
\right).
}
\tag{IA-R3.22}
```

Therefore

```math
\boxed{
B_H^{\mathrm{leg}}<4(\mathsf U+\mathsf V)
\Longrightarrow
\text{no least-period noncoprime integer-admissible bridge of height }\le H.
}
\tag{IA-R3.23}
```

Exact formula evaluation on reduced closest positive rows gives first
survivors $(78,49)$ for $H=2$, $(73,46)$ for $H=3$, and $(65,41)$ for
$H=4$ or unrestricted height. At $(78,49)$ the carry alphabet is
$\{-4,0,4\}$.

Under full integer gluing, the positive block-boundary orbit
$x_j=R_j+\mathsf U k_j$ satisfies

```math
\boxed{
\max_jk_j\le
\left\lfloor\frac{\mathsf V-1}{D_0}\right\rfloor,
\qquad
x_j<\frac{\mathsf U^2}{D_0}.
}
\tag{IA-R3.24}
```

Using the imported verification below $2^{71}$,

```math
\boxed{
\frac{\mathsf U^2}{D_0}\le2^{71}
\Longrightarrow
\text{no nontrivial positive cycle on this reduced row}.
}
\tag{IA-R3.25}
```

The first reduced closest row where this ceiling exceeds the verified basin
is $(65,41)$, where
$\log_2(\mathsf U^2/D_0)=71.4551448\ldots$.

Finally, if distinct legal blocks $K,K'$ first differ at phase $p$, then

```math
\boxed{
v_2(R(K)-R(K'))
=\left\lfloor\frac{pn_0}{u_0}\right\rfloor
-\max\{K_p,K_p'\}.
}
\tag{IA-R3.26}
```

Adjacent distinct height-$H$ blocks in a constant-seam tuple satisfy

```math
\boxed{
p<
\frac{u_0}{n_0}
\left(H+\log_2\frac{u_0}{3}+1\right).
}
\tag{IA-R3.27}
```

Under full gluing, states
$(K,k)$ with
$0\le k\le\lfloor(\mathsf V-1)/D_0\rfloor$ form a finite set, and

```math
\boxed{
H(K)+\mathsf V k=R(K')+\mathsf U k',
\quad
k'=\left\lfloor\frac{H(K)+\mathsf V k}{\mathsf U}\right\rfloor.
}
\tag{IA-R3.28}
```

The residue of $R(K')$ modulo $\mathsf U$ is forced by the first equation.
Cylinder uniqueness therefore makes (IA-R3.28) a deterministic finite
partial map, not an exclusion of its nontrivial directed cycles.

### Universal cofactor and cyclotomic gates

Let $M_{u,z}$ be the mechanical numerator and, for a legal canonical bridge
$L$ on a noncoprime row, put

```math
\Delta(L)=M_{u,z}-F(L)\in\mathbb Z_{\ge0}.
```

The exact factorization

```math
M_{u,z}=S_dM_{u_0,z_0}
```

gives the universal necessary gate

```math
\boxed{
D\mid F(L)\Longrightarrow S_d\mid\Delta(L).
}
\tag{IA-R3.29}
```

For a legal singleton $e_p$,

```math
\Delta(e_p)=\frac{\omega_p}{2}.
```

Since $S_d>1$, $\gcd(S_d,6)=1$, and $\omega_p/2$ is a positive
$2$-$3$ monomial,

```math
\boxed{
\gcd(n,u)>1
\Longrightarrow
D\nmid F(e_p)
\quad\text{for every legal singleton }e_p.
}
\tag{IA-R3.30}
```

Now retain the CRF-R48 concatenated reduced-block domain. Let $K$ be any
legal reduced bridge for which $K+e_p$ is legal. Form $L$ by using $K+e_p$
in the blocks indexed by a nonempty proper subset
$E\subsetneq\{0,\ldots,d-1\}$ and $K$ elsewhere. With

```math
\delta
=\Delta_0(K+e_p)-\Delta_0(K)
=\omega_p^{(0)}2^{-K_p-1},
```

one has

```math
\boxed{
\Delta(L)
=S_d\Delta_0(K)
+\delta\sum_{j\in E}\mathsf U^j\mathsf V^{d-1-j},
\qquad
S_d\nmid\Delta(L).
}
\tag{IA-R3.31}
```

Consequently $D\nmid F(L)$. The background and the number of defective
blocks are unrestricted; the proper-subset and common-unit-defect hypotheses
are essential.

For a general CRF-R48 defect polynomial

```math
f(Y)=\sum_{j=0}^{d-1}\delta_jY^j,
```

write

```math
\Phi_e(\mathsf U,\mathsf V)
=\mathsf V^{\varphi(e)}\Phi_e(\mathsf U/\mathsf V).
```

Then

```math
S_d=\prod_{\substack{e\mid d\\e>1}}\Phi_e(\mathsf U,\mathsf V),
```

and cofactor closure implies, for every $e\mid d$ with $e>1$,

```math
\boxed{
\Phi_e(\mathsf U,\mathsf V)
\mid
\operatorname{Res}_Y(f(Y),\Phi_e(Y)).
}
\tag{IA-R3.32}
```

If exactly two defect coefficients $\delta_i,\delta_j$ are nonzero units
modulo $S_d$, with $i<j$ and

```math
q=\frac d{\gcd(d,j-i)},
```

then cofactor closure also implies

```math
\boxed{
S_d\mid\delta_j^q-(-1)^q\delta_i^q.
}
\tag{IA-R3.33}
```

Equations (IA-R3.32)--(IA-R3.33) are necessary gates. A zero component
resultant is an exact cyclotomic cancellation pattern, not an exclusion, and
divisibility of a nonzero resultant is not sufficient for legal
admissibility.

### Proof

The two geometric-series identities give

```math
hW_{\mathrm{in}}=\mathsf U S-\mathsf V,
\qquad
(\mathsf U S-\mathsf V)W_{\mathrm{out}}=D,
```

and hence (IA-R3.1). If $hU=V$, then $WV=DU$. Conversely, if $WV=DZ$,
multiplication by $h$ gives $DV=DhZ$; torsion-freeness of $\mathscr K_d$
gives $V=hZ$, proving (IA-R3.2). Commutativity gives the forward direction
of (IA-R3.3). In the reverse direction, injectivity of multiplication by $h$
makes the two repayments curl-free, and IA-R2.6 reconstructs $U$.

RT-R6 applies augmentation $S\mapsto1$ to the outer sheet circuit. Its
kernel is cyclic of order $S_d$ and its target is cyclic of order $D_0$,
which proves (IA-R3.4); the standard cyclic-extension criterion gives
(IA-R3.5). At $d=1$, IA-R1.6 identifies evaluation at $\gamma$ with the
quotient by $h$, proving (IA-R3.6). Multiplying by the geometric cofactor and
using $hW_{\mathrm{in}}=D$ proves (IA-R3.7).

RT-R9.1 integrates the RT-R6 sheet carries to prove (IA-R3.8) and its exact
gauge ambiguity. Expanding
$\langle\mathcal T_d\mathbf r,\nabla\mathbf r\rangle$ proves (IA-R3.9);
integer coarea gives (IA-R3.10), its equality classification, and the
superlevel chord (IA-R3.12). IA-R2.9 and cyclic summation by parts give
(IA-R3.11). The height envelope bounds the RT-R6 weighted averages and hence
the carries in (IA-R3.13). Reduction modulo $D_0$, centered decoding,
zero-sum integration, and the constant-intercept test prove
(IA-R3.14)--(IA-R3.17).

RT-R12 converts (IA-R3.8) in both directions to the constant-seam equations.
Its fixed-point calculation shows that the seam is integrally absorbable
exactly modulo $D_0$, proving (IA-R3.18)--(IA-R3.19). IA-R2.10 forces the
initial parity bits `11`; reduction modulo four proves (IA-R3.20).
Substitution in (IA-R3.9) gives the four-quantum alternative
(IA-R3.21), including identical-block recovery in the zero-carry case.
Coordinatewise monotonicity on the exact IA-R2.10 legal envelope proves
(IA-R3.22)--(IA-R3.23).

At a maximal lift, the incoming seam gives
$\mathsf U k\le(\mathsf V-1)+\mathsf V k$, proving (IA-R3.24); the imported
verified basin gives (IA-R3.25). Cylinder uniqueness at the first differing
parity bit proves (IA-R3.26), and comparison with (IA-R3.13) proves
(IA-R3.27). The gluing equation then forces both the next residue and lift,
proving the deterministic finite-map statement (IA-R3.28).

Splitting the mechanical sum into $d$ reduced periods proves
$M_{u,z}=S_dM_{u_0,z_0}$ and hence (IA-R3.29). For a singleton the loss is a
single $2$-$3$ monomial, while $S_d$ is coprime to six, proving
(IA-R3.30). CRF-R48 splits the repeated-background loss as in (IA-R3.31);
the remaining geometric sum is positive and strictly smaller than $S_d$,
and $\delta$ is a unit modulo $S_d$, proving nondivisibility.

Modulo each homogeneous cyclotomic factor, the CRF-R48 Fourier root is a
common root of $f$ and $\Phi_e$; the integral resultant Bézout identity gives
(IA-R3.32). In the two-defect case, divide by the unit
$\delta_i\vartheta^i$, raise
$\vartheta^{j-i}=-\delta_i\delta_j^{-1}$ to its order
$q=d/\gcd(d,j-i)$, and clear $\delta_j^q$ to obtain (IA-R3.33). $\square$

### Canonical companions retained unchanged

- **CBR-R4 — Imported proved.** Coefficientwise positive primitive
  repayment, exact odd-orbit recovery, and least-period full-support boundary
  repayment under its successively stronger hypotheses.
- **CRF-R48 — Imported proved.** Legal noncoprime block loss and Fourier data.
- **RBN-R12d — Imported proved negative boundary.** The folded operator has
  cokernel $(\mathbb Z/D_0\mathbb Z)^d$ and determinant $D_0^d$, not the
  cyclic order-$D$ sheet quotient.
- **RT-R11 — Computer-assisted proved.** On every reduced closest positive
  row with $2\le u_0\le306$, $(23,14)$ is the first height-two legal-loss
  wall crossing. Its 11,169 bridges have distinct losses and translated
  codes; all 12 decoder-reaching unordered pairs fail the constant-intercept
  test. The exact certificate, checker, and finite boundary remain
  source-authoritative.
- **RT-R15 — Imported proved identity.** Under the CBR-R4 positive dense
  repayment, top-layer peel produces a nonnegative integral vector and the
  exact boundary debt
  $b_t^J=\mathbf1_J(t)-2^{a_t}\mathbf1_J(t+1)\in\{-2,-1,0,1\}$.
  No positive-integral absorption claim is part of this result.

Unrestricted cofactor lifts do not prove legal noncoprime realizability, and
integral repayment alone does not prove positivity or full support.

## 6. IA-R4 — Positive Circuits And Finite Pin Descent

**Status: Proved from RT-R7, RT-R7.7--RT-R7.9, and RT-R10. The named CBR
corollaries also import CBR-R13.5 under their original CBR-R9 hypotheses.**

Consider a bounded cyclic circuit

```math
A_iv_i-B_iv_{i+1}=q_i,
\qquad
0\le v_i\le Y_i,
\tag{IA-R4.1}
```

where every $A_i\ge2$ is a power of two and every $B_i\ge3$ is a power of
three. Let $\bar\mu_i$ be the least nonnegative solution of the two adjacent
CRT pins and put $N_i=A_{i-1}B_i$. Every nonnegative integral solution has
the unique form

```math
\boxed{
v_i=\bar\mu_i+N_iv_i',
\qquad
v_i'\in\mathbb Z_{\ge0},}
\tag{IA-R4.2}
```

where

```math
\boxed{
A_{i-1}v_i'-B_{i+1}v_{i+1}'
=\frac{q_i-A_i\bar\mu_i+B_i\bar\mu_{i+1}}{A_iB_i}.}
\tag{IA-R4.3}
```

The residual circuit has the same determinant. Iteration decides bounded
nonnegative solvability after at most

```math
\boxed{
R=\left\lceil\log_6(1+\max_iY_i)\right\rceil}
\tag{IA-R4.4}
```

levels.

For strictly positive solutions, put

```math
\epsilon_i=\mathbf1_{\{\bar\mu_i=0\}},
\qquad
\mu_i^+=\bar\mu_i+\epsilon_iN_i.
```

Then

```math
\boxed{
v_i=\mu_i^++N_it_i,
\qquad
t_i\in\mathbb Z_{\ge0},}
\tag{IA-R4.5}
```

and the nonnegative and positive defects satisfy

```math
\boxed{
d_i^+=d_i^0-A_{i-1}\epsilon_i+B_{i+1}\epsilon_{i+1}.}
\tag{IA-R4.6}
```

If $\Phi_i>0$ are coordinate weights, $W_i=\Phi_iN_i$, and
$G_{\mathrm{raw}}+\sum_i\Phi_iv_i=0$, then

```math
G^0=G_{\mathrm{raw}}+\sum_i\Phi_i\bar\mu_i,
\qquad
G^+=G_{\mathrm{raw}}+\sum_i\Phi_i\mu_i^+,
```

and

```math
\boxed{
G^+=G^0+\sum_iW_i\epsilon_i,
\qquad
0=G^0+\sum_iW_iv_i'
=G^++\sum_iW_it_i.}
\tag{IA-R4.7}
```

The positive correction circuit

```math
A_{i-1}t_i-B_{i+1}t_{i+1}=d_i^+
\tag{IA-R4.8}
```

satisfies

```math
\boxed{
d_i^+=0\ \forall i
\iff
(\mu_i^+)_i\text{ is the exact positive integral solution}.}
\tag{IA-R4.8a}
```

It also has the signed demands

```math
\boxed{
d_i^+>0
\Longrightarrow
t_i\ge\left\lceil\frac{d_i^+}{A_{i-1}}\right\rceil,
\qquad
d_i^+<0
\Longrightarrow
t_{i+1}\ge\left\lceil\frac{-d_i^+}{B_{i+1}}\right\rceil.}
\tag{IA-R4.9}
```

Assume the defect vector is nonzero. For a proper maximal zero-defect block
$\mathcal I=(v_0,\ldots,v_\ell)$, define

```math
\tau_{v_j}
=\left(\prod_{h=0}^{j-1}A_{v_h-1}\right)
\left(\prod_{h=j}^{\ell-1}B_{v_h+1}\right).
```

The correction on $\mathcal I$ is either zero or has the unique form
$t_v=s_{\mathcal I}\tau_v$ with $s_{\mathcal I}\ge1$. Let
$\lambda_{\mathcal I}$ be the maximum of zero and all applicable demands

```math
\left\lceil
\frac{d_i^+}{A_{i-1}\tau_i}
\right\rceil
\quad(d_i^+>0,\ i\in\mathcal I),
\qquad
\left\lceil
\frac{-d_i^+}{B_{i+1}\tau_{i+1}}
\right\rceil
\quad(d_i^+<0,\ i+1\in\mathcal I),
```

and put

```math
\mathcal W_{\mathcal I}=\sum_{v\in\mathcal I}W_v\tau_v,
\qquad
\mathcal L_1
=\sum_{\mathcal I}\lambda_{\mathcal I}\mathcal W_{\mathcal I}.
```

Then

```math
\boxed{G^++\mathcal L_1>0\Longrightarrow\text{no positive integral solution}.}
\tag{IA-R4.10}
```

If $W_i\ge W_{\min}>0$ for every $i$, then

```math
\boxed{G^+=0\quad\text{or}\quad G^+\le-W_{\min}.}
\tag{IA-R4.10a}
```

Finally, put

```math
R_i^{(r)}
=\sum_{j=0}^{r-1}q_{i+j}
\left(\prod_{\ell=0}^{j-1}B_{i+\ell}\right)
\left(\prod_{\ell=j+1}^{r-1}A_{i+\ell}\right).
```

The $r$-edge composition is

```math
\boxed{
\left(\prod_{j=0}^{r-1}A_{i+j}\right)v_i
-\left(\prod_{j=0}^{r-1}B_{i+j}\right)v_{i+r}
=R_i^{(r)},}
\tag{IA-R4.11}
```

and forward radius $r$ and backward radius $s$ pin $v_i$ modulo

```math
\boxed{
N_i^{(s,r)}
=\left(\prod_{j=1}^{s}A_{i-j}\right)
\left(\prod_{j=0}^{r-1}B_{i+j}\right).}
\tag{IA-R4.12}
```

A symmetric radius-$r$ window uniquely determines $v_i$ whenever
$6^r>Y_i$.

The positive-cost principle has the following all-radius extension, which
allows arbitrary positive integral coefficients. Consider

```math
A_it_i-B_it_{i+1}=d_i,
\qquad
t_i\in\mathbb Z_{\ge0}.
\tag{IA-R4.13}
```

For $I=[r,s)$, put

```math
A_I=\prod_{i=r}^{s-1}A_i,
\quad
B_I=\prod_{i=r}^{s-1}B_i,
\quad
\Theta_I(\mathbf d)
=\sum_{j=r}^{s-1}d_j
\left(\prod_{h=r}^{j-1}B_h\right)
\left(\prod_{h=j+1}^{s-1}A_h\right).
```

Then

```math
\boxed{A_It_r-B_It_s=\Theta_I(\mathbf d).}
\tag{IA-R4.14}
```

and

```math
\boxed{
\Theta_I>0\Longrightarrow
t_r\ge\left\lceil\frac{\Theta_I}{A_I}\right\rceil,
\qquad
\Theta_I<0\Longrightarrow
t_s\ge\left\lceil\frac{-\Theta_I}{B_I}\right\rceil.
}
\tag{IA-R4.15}
```

Let $\ell_i^{(R)}$ be the maximum of zero and all bounds in (IA-R4.15)
forced at endpoint $i$ by intervals of length at most $R$. If

```math
\mathfrak G_0+\sum_iW_it_i=0,
\qquad
W_i>0,
```

then

```math
\boxed{
\mathfrak G_0+\sum_iW_i\ell_i^{(R)}>0
\Longrightarrow
\text{no nonnegative integral solution}.
}
\tag{IA-R4.16}
```

At $R=1$ this recovers IA-R4.9. At $R=2$,

```math
\boxed{\Theta_{[i,i+2)}=A_{i+1}d_i+B_id_{i+1}.}
\tag{IA-R4.17}
```

### Proof

The two adjacent equations in (IA-R4.1) give coprime dyadic and ternary pins,
so CRT yields (IA-R4.2). Substitution and division by $A_iB_i$ gives
(IA-R4.3). Every $N_i\ge6$, so the caps decrease by at least a factor of six
at each iteration, proving (IA-R4.4).

If $\bar\mu_i=0$, positivity replaces it by the full modulus $N_i$ and shifts
the digit by one; otherwise nothing changes. Substitution gives
(IA-R4.5)--(IA-R4.7). Rearranging (IA-R4.8) and dropping the remaining
nonnegative term proves (IA-R4.9). On a zero-defect edge, coprimality gives
$A_{i-1}t_i=B_{i+1}t_{i+1}$, so propagation produces one primitive block
profile; its forced positive cost proves (IA-R4.10). The exact budget gives
(IA-R4.10a) according as every digit vanishes or at least one is positive.
The definition of $d_i^+$ gives (IA-R4.8a), while the nonzero determinant
makes the homogeneous correction unique. Repeated elimination gives
(IA-R4.11), and the coprime endpoint coefficients give the CRT modulus
(IA-R4.12). Its symmetric value is at least $6^r$, proving uniqueness under
the cap.

For (IA-R4.13), successive substitution eliminates every interior coordinate
and proves (IA-R4.14). Nonnegativity gives (IA-R4.15). Every solution
simultaneously satisfies $t_i\ge\ell_i^{(R)}$; multiplying by the positive
weights and comparing with the exact budget proves (IA-R4.16). Radius-two
substitution gives (IA-R4.17). $\square$

### Named CBR corollaries retained in the canonical list

Under $A_i=a_i$, $B_i=b_i$, $v_i=y_i$, and the CBR-R9 contracted-system
hypotheses:

- CBR-R16.1--CBR-R16.3 and CBR-R17.4 follow from
  IA-R4.5--IA-R4.8a;
- CBR-R16.4 and CBR-R17.1--CBR-R17.3 follow from
  IA-R4.7--IA-R4.10a after
  importing the CBR-R13.5 span weights and their lower bound; and
- CBR-R17.5--CBR-R17.6 follow from IA-R4.11--IA-R4.12 after importing the
  CBR amplitude cap.

These named source statements remain canonical so their exact geometric
quantities and hypotheses are directly recoverable.

Finite descent is an algorithmic equivalence, not a no-acceptance theorem.
It proves neither pin-perfect exclusion nor a row-uniform determining radius.

## 7. IA-R5 — Low-Height Span Circuits And Closest-Row Localization

**Status: Proved from CBR-R4--CBR-R5, CBR-R7, CBR-R9, CBR-R13--CBR-R14,
CBR-R18.1--CBR-R19.4, and RBN-R9.3 under the hypotheses displayed below.**

Let $L$ be a coprime, least-period, integer-admissible nonzero legal bridge
under the positive-$D$ CBR-R2 row hypotheses, and assume $M=M(L)\le2$. In
Knight order write

```math
q_t=[X^{r_t}]Q_L^\partial,
\qquad
\beta_t=[X^{r_t}]B_{Q_L^\partial}.
```

The repayment recurrence is

```math
\boxed{q_{t+1}=2^{1+a_t}\beta_t-3\beta_{t+1}.}
\tag{IA-R5.1}
```

Every source-free run of length $\ell$ forces

```math
\boxed{3^\ell\mid\beta_t,
\qquad |\beta_t|\ge3^\ell.}
\tag{IA-R5.2}
```

All quotient coefficients are positive. If

```math
U_r=2^{M-H_r^{\mathrm K}}x_{\pi(r)},
```

then positivity is equivalent to the strict factor-two ordering

```math
\boxed{U_0<U_1<\cdots<U_{u-1}<2U_0.}
\tag{IA-R5.3}
```

List the $K=K(L)$ nonzero source positions cyclically as $s_i$, and put

```math
m_i=s_{i+1}-s_i,
\qquad
\alpha_i=m_i+\sum_{t=s_i}^{s_{i+1}-1}a_t,
\qquad
y_i=\frac{\beta_{s_i}}{3^{m_i-1}}.
```

Then every $y_i$ is a positive integer and the repayment contracts exactly
to

```math
\boxed{
2^{\alpha_i}y_i-3^{m_{i+1}}y_{i+1}=q_{s_{i+1}},
\qquad i\pmod K.}
\tag{IA-R5.4}
```

Its cyclic matrix has

```math
\boxed{
\det\mathcal C_{\mathrm{span}}=D,
\qquad
\operatorname{SNF}(\mathcal C_{\mathrm{span}})
=\operatorname{diag}(1,\ldots,1,D),}
\tag{IA-R5.5}
```

and the adjacent pins are

```math
\boxed{
\begin{aligned}
y_i&\equiv2^{-\alpha_i}q_{s_{i+1}}
&&\pmod{3^{m_{i+1}}},\\
y_i&\equiv-3^{-m_i}q_{s_i}
&&\pmod{2^{\alpha_{i-1}}}.
\end{aligned}}
\tag{IA-R5.6}
```

Put

```math
\alpha=2^{1/u},
\qquad
\Lambda_{n,u}=\frac{2^n}{3^u},
\qquad
\eta=\Lambda_{n,u}^{1/u},
```

and define

```math
\mathcal A_\alpha(L)
=\sum_{r=0}^{u-1}
\left(1-2^{-H_r^{\mathrm K}}\right)\alpha^{u-1-r}.
```

The exact positive span-area budget is

```math
\boxed{
\sum_{i=1}^K
\alpha^{r_{s_i}}y_i3^{m_i}(\eta^{m_i}-1)
=2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right].}
\tag{IA-R5.7}
```

It implies the repayment-mass floor

```math
\boxed{U_0\ge u,
\qquad x_{\min}\ge\frac{u}{2^M}.}
\tag{IA-R5.8}
```

Writing

```math
\varepsilon_{n,u}=n-u\log_2 3,
```

the low-height closest-row conclusion is

```math
\boxed{
0<\varepsilon_{n,u}<1,
\qquad
n=\lceil u\log_2 3\rceil.}
\tag{IA-R5.9}
```

For $u\ge67$, its lower-mechanical increment word contains neither `00` nor
`111`. Every contracted span satisfies

```math
\boxed{
m_i3^{m_i}(\eta-1)\le4,
\qquad
y_i\le\frac{4}{3(\eta-1)}.}
\tag{IA-R5.10}
```

If $n/u$ is not a continued-fraction convergent of $\log_2 3$, then

```math
\boxed{
\eta-1\ge\frac{\log2}{2u^2},
\qquad
m_i3^{m_i}\le\frac{8u^2}{\log2}.}
\tag{IA-R5.11}
```

For every closest row, including upper convergents, the imported Gouillon
estimate RBN-R9.3 gives, with its exact source constants,

```math
\boxed{
\eta-1\ge\frac{e^{-\mathcal L_G(u)}}u,
\qquad
m_i3^{m_i}\le4u e^{\mathcal L_G(u)}.}
\tag{IA-R5.12}
```

Hence $m_{\max}=O(\log u)$ and $K=\Omega(u/\log u)$ throughout this
low-height closest-row domain.

### Proof

Coefficient comparison in
$Q_L^\partial=(2X^z-3)B_{Q_L^\partial}$ gives (IA-R5.1). Iteration across a
zero-source run, coprimality of two and three, and CBR-R4 full support give
(IA-R5.2). A sign change in (IA-R5.1) costs a distinct source coefficient of
magnitude at least five. The $M\le2$ boundary alphabet has at most one such
coefficient, so cyclic parity of sign changes and
$B_{Q_L^\partial}(1)>0$ prove positivity. Since
$B_{Q_L^\partial}=\partial_uU$, this is exactly (IA-R5.3).

Dividing the first repayment coefficient of each span by its forced
$3^{m_i-1}$ factor and eliminating the internal zero sources proves
(IA-R5.4). The determinant has only its dyadic and ternary cyclic terms;
coprime complementary minors give (IA-R5.5), and reduction of adjacent
equations gives (IA-R5.6).

Evaluating the repayment at $\alpha^u=2$ and summing the geometric response
on every span gives the left side of (IA-R5.7). Evaluating the canonical
boundary by weighted scalar coarea gives its right side. Positivity and
integrality make all $u$ repayment coefficients at least one, proving
(IA-R5.8).

For $M=1$, torus closure and (IA-R5.8) give
$\varepsilon_{n,u}<2/(3\log2)<1$. For $M=2$, CBR-R18 combines the baseline
span cost from (IA-R5.7), the divisibility costs from (IA-R5.6), and the
three-level area--pin incidence inequality to rule out
$\varepsilon_{n,u}>1$; irrationality rules out equality. This proves
(IA-R5.9).

Balancedness gives the two forbidden mechanical factors. Each positive term
in (IA-R5.7) is at most its right side, proving (IA-R5.10). Legendre's
theorem gives (IA-R5.11) off the convergents, while RBN-R9.3 gives
(IA-R5.12). Taking logarithms and using $\sum_i m_i=u$ gives the final
locality bounds. $\square$

### Canonical companions retained unchanged

- **CBR-R5 — Imported proved through CBR-R5.6, with externally dependent
  CBR-R5.7.** Full $\ell^p$ all-gap packing and the correctly
  sequence-quantified asymptotic plateau-rank obstruction remain beyond
  IA-R5.1--IA-R5.2. For sequences encoding hypothetical nontrivial positive
  cycles, CBR-R5.7 imports Laurent to prove
  $\log(1/\delta_j)=O((\log u_j)^2)$ and discharge the CBR-R5.6 hypothesis.
- **CBR-R6 — Imported proved.** Constant-coefficient Fourier repayment
  energy and boundary work; this remains a live sign-changing/high-rank
  input.
- **CBR-R8 — Imported proved using RBN-R9.3.** Explicit unit-free row-uniform
  boundary-complexity inequalities.
- **CBR-R13 and CBR-R14 — Imported proved.** Full rearrangement bounds,
  amplitude lower bounds, divisibility costs, source motifs, and
  neutral-segment restrictions beyond IA-R5.6--IA-R5.7.
- **CBR-R9 — Imported proved.** Exact low-height boundary normal forms,
  adjacent gcd restriction, and signed compressed closure beyond
  IA-R5.4--IA-R5.6.
- **CBR-R18.3 and CBR-R18.4 — Imported proved.** Exact baseline-span,
  divisibility-cost, and three-level area--pin incidence inequalities used by
  the closest-row proof.
- **CBR-C2 — Computer-assisted proved on its exact declared 5,874-record
  domain.** The universal strict span--pin target is false; restoring actual
  Knight exponents still leaves 22 negative height-two cases. No sampled
  residual is thereby asserted integer admissible.

Closest-row localization is not a cycle exclusion. The family supplies no
pin-perfect exclusion, row-uniform determining radius, or high-rank sign
control.

## 8. IA-R6 — Chord Resonance And Prime-Depth Span Obstruction

**Status: Proved from CBR-R10--CBR-R12 and CBR-R15, with RBN-R7 and the
already admitted CBR-R2, CBR-R4, and CBR-R9 foundations.**

### Coprime row chord arithmetic

Assume $gcd(n,u)=1$ and let $gamma$ be the Knight unit satisfying

```math
\gamma^u=2,
\qquad
\gamma^n=3
\quad\text{in }(\mathbb Z/D\mathbb Z)^\times.
```

For $1\le k<u$, define

```math
j_k^{\mathrm{ch}}z\equiv k\pmod u,
\qquad
1\le j_k^{\mathrm{ch}}<u,
```

and

```math
N_k^{\mathrm{ch}}
=\frac{nj_k^{\mathrm{ch}}-k}{u},
\qquad
D_k^{\mathrm{ch}}
=2^{N_k^{\mathrm{ch}}}-3^{j_k^{\mathrm{ch}}}.
\tag{IA-R6.1}
```

Then

```math
\boxed{
2^{N_k^{\mathrm{ch}}}\gamma^k
\equiv3^{j_k^{\mathrm{ch}}}\pmod D,}
\tag{IA-R6.1a}
```

and

```math
\boxed{
1-\gamma^k
\equiv2^{-N_k^{\mathrm{ch}}}D_k^{\mathrm{ch}}
\pmod D,}
\tag{IA-R6.2}
```

and every chord with exponent separation $k$ obeys

```math
\boxed{
\gamma^a-\gamma^{a+k}
\equiv
2^{-N_k^{\mathrm{ch}}}D_k^{\mathrm{ch}}\gamma^a
\pmod D.}
\tag{IA-R6.3}
```

At full prime-power depth,

```math
\boxed{
\gcd(D,D_k^{\mathrm{ch}})
\mid\gcd(2^k-1,3^k-1).}
\tag{IA-R6.4}
```

In particular the shared gcd is one for $k=1,2,3$, and it divides five for
$k=4$.

### Positive rational chord geometry

Let $L$ be a legal CBR bridge whose rational boundary repayment

```math
B_Q^{\mathbb Q}
=\frac1D[Q_L^\partial W_2]_{X^u=2}
```

is coefficientwise positive. If
$B_Q^{\mathbb Q}=\partial_uU$, then

```math
\boxed{U_0<U_1<\cdots<U_{u-1}<2U_0.}
\tag{IA-R6.5}
```

With $d_r=2^{M-H_r^{\mathrm K}}$ and
$x_{\pi(r)}=U_r/d_r$, these are positive rational odd-phase coordinates
satisfying the exact odd-step recurrence. They are positive odd integers if
$L$ is integer admissible.

For the physical block $W_{r,k}$ of $j_k^{\mathrm{ch}}$ odd steps, put

```math
\widetilde U_{r+k}
=2^{\lfloor(r+k)/u\rfloor}U_{(r+k)\bmod u}.
```

Then

```math
\boxed{
2^{N_k^{\mathrm{ch}}}\widetilde U_{r+k}
=3^{j_k^{\mathrm{ch}}}U_r+d_r\rho(W_{r,k}),}
\tag{IA-R6.6}
```

and

```math
\boxed{
2^{N_k^{\mathrm{ch}}}(\widetilde U_{r+k}-U_r)
=d_r\rho(W_{r,k})-D_k^{\mathrm{ch}}U_r.}
\tag{IA-R6.7}
```

The exact partial closure budget is

```math
\boxed{
\mathscr E(W_{r,k};x_{\pi(r)})
=\log_2\frac{\widetilde U_{r+k}}{U_r}
+\frac{j_k^{\mathrm{ch}}\varepsilon_{n,u}-k}{u},
\qquad
0<\mathscr E(W_{r,k};x_{\pi(r)})<\varepsilon_{n,u}.}
\tag{IA-R6.7a}
```

Every proper chord and its complement have positive closure mass, giving

```math
\boxed{
\left|
\log_2\frac{\widetilde U_{r+k}}{U_r}-\frac ku
\right|<\varepsilon_{n,u}.}
\tag{IA-R6.8}
```

Consequently

```math
\boxed{
2^{k/u-\varepsilon_{n,u}}
<\frac{U_k}{U_0}
<2^{k/u+\varepsilon_{n,u}}.}
\tag{IA-R6.9}
```

If

```math
\Delta_r=
\begin{cases}
U_{r+1}-U_r,&0\le r<u-1,\\
2U_0-U_{u-1},&r=u-1,
\end{cases}
```

then the adjacent specialization is

```math
\boxed{
\left|
\log_2\left(1+\frac{\Delta_r}{U_r}\right)-\frac1u
\right|<\varepsilon_{n,u}.}
\tag{IA-R6.9a}
```

### Contracted prime-depth obstruction

Now take any CBR-R9 contracted system, without assuming boundary
admissibility:

```math
a_iy_i-b_iy_{i+1}=q_i,
\qquad
a_i=2^{\alpha_i},
\quad
b_i=3^{m_{i+1}}.
\tag{IA-R6.10}
```

Let $mathcal C_{\mathrm{span}}$ be its matrix and set

```math
\mathbf N^{\mathrm{span}}
=\operatorname{adj}(\mathcal C_{\mathrm{span}})\mathbf q.
```

For every $p\mid D$,

```math
\boxed{
\operatorname{rank}_{\mathbb F_p}
\overline{\mathcal C_{\mathrm{span}}}=K-1.}
\tag{IA-R6.11}
```

Its left and right kernels are one-dimensional, and every nonzero kernel
vector has full coordinate support. If $p^e\parallel D$, define

```math
d_p=\min\left\{e,\min_i v_p(N_i^{\mathrm{span}})\right\}.
```

This is the RBN-R7 distinguished Knight depth and equals $v_p(G_D)$. If
$d_p<e$, then

```math
\boxed{
\mathcal C_{\mathrm{span}}
\frac{\mathbf N^{\mathrm{span}}}{p^{d_p}}
\equiv0\pmod p,
\qquad
v_p(N_i^{\mathrm{span}})=d_p\ \text{for every }i.}
\tag{IA-R6.12}
```

Define the scalar elimination numerator

```math
\Theta_0^{\mathrm{span}}(\mathbf q)
=\sum_{j=0}^{K-1}
q_j
\left(\prod_{t=0}^{j-1}b_t\right)
\left(\prod_{t=j+1}^{K-1}a_t\right).
\tag{IA-R6.13}
```

Then

```math
\boxed{
D y_0=\Theta_0^{\mathrm{span}}(\mathbf q),
\qquad
\mathcal C_{\mathrm{span}}\mathbf y=\mathbf q
\text{ has an integral solution}
\iff D\mid\Theta_0^{\mathrm{span}}(\mathbf q).}
\tag{IA-R6.14}
```

Moreover

```math
\boxed{
d_p=\min\{e,v_p(\Theta_0^{\mathrm{span}}(\mathbf q))\}.}
\tag{IA-R6.14a}
```

### Finite-field chord order and cosets

For $p\mid D$, let $overline\gamma_p$ be the Knight unit modulo $p$. Then

```math
\boxed{
\mathsf K_p
=\langle\overline\gamma_p\rangle
=\langle2,3\rangle,
\qquad
o_p^{\mathrm K}
=\operatorname{lcm}(\operatorname{ord}_p(2),
\operatorname{ord}_p(3)).}
\tag{IA-R6.15}
```

A length-$d$ chord is resonant modulo $p$ exactly when

```math
\boxed{o_p^{\mathrm K}\mid d.}
\tag{IA-R6.16}
```

For a $p$-adic unit lift $\widehat\gamma$ and
$o_p^{\mathrm K}\mid d$,

```math
\boxed{
v_p(\widehat\gamma^d-1)
=v_p(\widehat\gamma^{o_p^{\mathrm K}}-1)
+v_p(d/o_p^{\mathrm K}).}
\tag{IA-R6.17}
```

A nonresonant chord of length $d$, phase $a$, and dyadic layer weight $w$
has value

```math
\boxed{
w\overline\gamma_p^a(1-\overline\gamma_p^d)
\in(1-\overline\gamma_p^d)\mathsf K_p.}
\tag{IA-R6.17a}
```

An anchored one-chord equation

```math
A+w\overline\gamma_p^a(1-\overline\gamma_p^d)=0
```

with a nonresonant chord has a phase solution exactly when

```math
\boxed{
-\frac{A}{w(1-\overline\gamma_p^d)}\in\mathsf K_p.}
\tag{IA-R6.18}
```

If $A,w\in\mathsf K_p$, this is equivalent to
$-(1-\overline\gamma_p^d)\in\mathsf K_p$.

Two nonresonant homogeneous chords have a relative-phase solution exactly
when

```math
\boxed{
-\frac{1-\overline\gamma_p^{d_2}}
{1-\overline\gamma_p^{d_1}}
\in\mathsf K_p.}
\tag{IA-R6.19}
```

For equal lengths this is equivalent to
$-1\in\mathsf K_p$, or equivalently to even $o_p^{\mathrm K}$.

### Proof

The definition of $j_k^{\mathrm{ch}}$ gives
$uN_k^{\mathrm{ch}}=nj_k^{\mathrm{ch}}-k$. Substitution of
$\gamma^u=2$ and $\gamma^n=3$ proves IA-R6.2--IA-R6.3. At a prime power
dividing both $D$ and $D_k^{\mathrm{ch}}$, raising the two defining
equalities in the two cross-orders gives $2^k=3^k=1$, proving IA-R6.4 at
full prime-power depth.

RBN-R7 gives $Q_L^\partial=(2X^z-3)B_Q^{\mathbb Q}$. Canceling the unit
$X-1$ against the CBR-R2 inverse-boundary identities gives the exact rational
odd-step recurrence and IA-R6.5. Exact branch composition gives IA-R6.6;
subtraction gives IA-R6.7. A proper block and its complement both have
positive closure mass, so subtracting their proportional row-excess shares
gives IA-R6.8 and its specializations IA-R6.9--IA-R6.9a. CBR-R4 supplies the
odd-integral upgrade only under admissibility.

The Smith form in IA-R5.5 gives rank $K-1$ modulo every $p\mid D$.
The kernel recurrences have only powers of two and three as coefficients, so
nonzero kernel vectors have full support. Dividing the adjugate identity by
the minimal depth proves IA-R6.12; span reconstruction uses only $p$-adic
units, identifying this depth with RBN-R7. Eliminating all but $y_0$ gives
IA-R6.13--IA-R6.14a, and unit propagation makes its one scalar divisibility
condition sufficient for every coordinate.

Finally, Bézout for $gcd(n,u)=1$ expresses the Knight unit as a product of
powers of two and three, proving IA-R6.15. Multiplicative order and odd-prime
LTE prove IA-R6.16--IA-R6.17. Dividing each declared chord equation by its
nonzero chord factor reduces solvability to membership in the cyclic Knight
subgroup, proving IA-R6.18--IA-R6.19. $\square$

### Exact boundary

The rational chord branch assumes coefficientwise positivity; row arithmetic
does not supply it. The scalar contracted obstruction decides integrality,
not bridge legality or positivity. The coset criteria decide only the
displayed one-chord and two-chord equations, not arbitrary many-chord legal
sources.

## 9. Canonical Source Map Through Wave 4

| Canonical family | Direct foundations and realizations | Retained companions | Deferred pilot label |
|---|---|---|---|
| IA-R1 | RT-R1, RT-R2, RE-R3, RE-R5 | RE-R1, RE-R2, RE-R4, RE-R6 | none |
| IA-R2 | RE-R3, RE-R5, RT-R4, RT-R5, RT-R8, CRF-R35, CRF-R47, CRF-R50 | CBR-R2, CBR-R3, CRF-R48 | none |
| IA-R3 | RT-R3, RT-R4, RT-R6, RT-R9.1--RT-R9.4, RT-R12, RT-R13.1--RT-R13.4, RT-R14, CRF-R42, CRF-R46, CRF-R49, CRF-R53, RBN-R7 | CBR-R4, CRF-R48, RBN-R12d, RT-R11, proved RT-R15.1--RT-R15.5 core | none |
| IA-R4 | RT-R7, RT-R7.7--RT-R7.9, RT-R10, CBR-R16.1--CBR-R17.6 | named CBR corollaries remain visible | none |
| IA-R5 | CBR-R5, CBR-R7, CBR-R9, CBR-R13, CBR-R14, CBR-R18, CBR-R19 | CBR-R5, CBR-R6, CBR-R8, CBR-R9, CBR-R13, CBR-R14, CBR-R18.3--CBR-R18.4, CBR-C2 | none |
| IA-R6 | CBR-R10, CBR-R11, CBR-R12, CBR-R15 | none; all four complete source statements are direct canonical corollaries | none |
| No pilot target | none | none | CRF-R49 pending its CRF-R46 dependency wave |

The one-row-per-label authoritative map, including exact source status,
scope, disposition, relation proof, role, and notes, remains
[`pilot-dispositions.csv`](./canonical-results-consolidation/pilot-dispositions.csv)
for the pilot and
[`wave-1-dispositions.csv`](./canonical-results-consolidation/wave-1-dispositions.csv)
for the first post-pilot wave, and
[`wave-2-dispositions.csv`](./canonical-results-consolidation/wave-2-dispositions.csv)
for the arithmetic-obstruction wave, and
[`wave-3-dispositions.csv`](./canonical-results-consolidation/wave-3-dispositions.csv)
for the noncoprime closure and interval-hull wave, and
[`wave-4-dispositions.csv`](./canonical-results-consolidation/wave-4-dispositions.csv)
for the remaining noncoprime CRF wave. CRF-R49 retains its updated pilot row.

## 10. Exact Open Boundary

The reviewed pilot proves no:

- uniform legal noncoprime lift-rigidity or exclusion theorem;
- transfer of positivity, locality, support, or bounded carry through an
  abstract quotient;
- pin-perfect exclusion or row-uniform pin radius;
- high-rank closure theorem;
- completion of the quantitative exclusion catalog; or
- global exclusion of nontrivial Collatz cycles.

The next expansion surveys the remaining noncoprime CRF inputs, followed by
quantitative and external imports, and then historical, diagnostic, and
negative results.
