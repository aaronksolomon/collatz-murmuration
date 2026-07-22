# Integer Admissibility Canonical Results

Date: 2026-07-22

Status: active partial canonical results draft; IA-R1--IA-R4 are proved on the
reviewed pilot scope; the repository-wide IA result survey is incomplete

This file follows
[`results-file-standard.md`](../results-file-standard.md), including its
stable-label, status, scope, derivation, and reusable named-subresult rules.
It is a consolidation layer above the permanent source results files, not a
replacement for them. A source theorem retains authority for its original
statement and hypotheses.

The current draft covers the completed 37-label pilot recorded in
[`canonical-results-consolidation/pilot-audit-report.md`](./canonical-results-consolidation/pilot-audit-report.md).
Results outside that pilot have not been declared noncanonical; they enter in
later dependency-ordered survey waves. The complete pilot disposition data
and reverse map are in
[`pilot-crosswalk.md`](./canonical-results-consolidation/pilot-crosswalk.md).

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
  RT-R1--RT-R8, including RT-R7.7--RT-R7.9;
- [Constrained Rho Families](./constrained-rho-families/constrained-rho-families-results.md):
  CRF-R35 and CRF-R47--CRF-R50;
- [Reciprocal Band And Norm](./reciprocal-band-norm/reciprocal-band-norm-results.md):
  RBN-R7 and RBN-R12d; and
- [Central Bridge](./central-bridge/central-bridge-results.md): CBR-R2--CBR-R4
  and CBR-R16.1--CBR-R17.6.

CBR-R13.5 supplies the geometric span weights and amplitude cap for the
quantitative CBR pin corollaries. RT-R5 imports WU-R4. These dependencies are
visible imports rather than members of the pilot disposition population.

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
mechanical weights proves (IA-R2.9). $\square$

### Canonical companions retained unchanged

- **CBR-R2 — Imported proved.** Degree-$<u$ boundary reconstruction, legality
  decoder, valuation formulas, and primitive content.
- **CBR-R3 — Imported proved.** Nested legal layers, coarea, Green pairing,
  and two exact boundary ledgers.
- **CRF-R48 — Imported proved.** Full legal concatenation, block loss, and
  Fourier decomposition, rather than only its cyclic derivative.
- **RT-R5 — Imported proved from WU-R4 and RT-R2.** Carry-completed
  representative transfer with its sign, support, and locality boundary.

The signed boundary pair reconstructs $V$ but does not make either component
a positive or legal source independently.

## 5. IA-R3 — Integral Repayment And Noncoprime Sheets

**Status: Proved from RT-R3, RT-R4, RT-R6, RBN-R7, and negative translation
T10.**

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
using $hW_{\mathrm{in}}=D$ proves (IA-R3.7). $\square$

### Canonical companions retained unchanged

- **CBR-R4 — Imported proved.** Coefficientwise positive primitive
  repayment, exact odd-orbit recovery, and least-period full-support boundary
  repayment under its successively stronger hypotheses.
- **CRF-R48 — Imported proved.** Legal noncoprime block loss and Fourier data.
- **RBN-R12d — Imported proved negative boundary.** The folded operator has
  cokernel $(\mathbb Z/D_0\mathbb Z)^d$ and determinant $D_0^d$, not the
  cyclic order-$D$ sheet quotient.

Unrestricted cofactor lifts do not prove legal noncoprime realizability, and
integral repayment alone does not prove positivity or full support.

## 6. IA-R4 — Positive Circuits And Finite Pin Descent

**Status: Proved from RT-R7 and RT-R7.7--RT-R7.9. The named CBR corollaries
also import CBR-R13.5 under their original CBR-R9 hypotheses.**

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
the cap. $\square$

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

## 7. Pilot Source Map

| Canonical family | Direct foundations and realizations | Retained companions | Deferred pilot label |
|---|---|---|---|
| IA-R1 | RT-R1, RT-R2, RE-R3, RE-R5 | RE-R1, RE-R2, RE-R4, RE-R6 | none |
| IA-R2 | RE-R3, RE-R5, RT-R4, RT-R5, RT-R8, CRF-R35, CRF-R47, CRF-R50 | CBR-R2, CBR-R3, CRF-R48 | none |
| IA-R3 | RT-R3, RT-R4, RT-R6, RBN-R7 | CBR-R4, CRF-R48, RBN-R12d | none |
| IA-R4 | RT-R7, RT-R7.7--RT-R7.9, CBR-R16.1--CBR-R17.6 | named CBR corollaries remain visible | none |
| No pilot target | none | none | CRF-R49 pending its CRF-R46 dependency wave |

The one-row-per-label authoritative map, including exact source status,
scope, disposition, relation proof, role, and notes, remains
[`pilot-dispositions.csv`](./canonical-results-consolidation/pilot-dispositions.csv).

## 8. Exact Open Boundary

The reviewed pilot proves no:

- legal noncoprime lift or sheet-rigidity theorem;
- transfer of positivity, locality, support, or bounded carry through an
  abstract quotient;
- pin-perfect exclusion or row-uniform pin radius;
- high-rank closure theorem;
- completion of the quantitative exclusion catalog; or
- global exclusion of nontrivial Collatz cycles.

The next expansion surveys remaining results in dependency order: live
exclusion dependencies and current IA debts first, quantitative and external
imports second, and historical, diagnostic, and negative results third.
