# Integer Admissibility — State Packet 05

Status: abandoned draft; superseded during construction by State Packet 06
Current through: 2026-07-27

Included result state: SP-R1--SP-R37 and SP-N1; WU-R1--WU-R20 and
WU-E3--WU-E4; RE-R1--RE-R6; RBN-R1--RBN-R12; CBR-R1--CBR-R19,
CBR-C1--CBR-C2, and CBR-E1--CBR-E2; RT-R1--RT-R15 and RT-E1--RT-E6;
CTF-R1--CTF-R4 and CTF-E1--CTF-E4; PLC-E1; ER1--ER4, ER9, and ER10.
Unpromoted conjectures and work orders are excluded. Open and falsified
mechanisms are retained only as exact mathematical boundary statements.

## Program Context

```math
\begin{aligned}
[\mathrm P]&=\text{repository proved},
&
[\mathrm I]&=\text{imported proved},
&
[\mathrm C]&=\text{conditional},
\\
[\mathrm E]&=\text{finite empirical},
&
[\mathrm{CAP}]&=\text{computer-assisted proved},
&
[\mathrm O]&=\text{open},
&
[\mathrm N]&=\text{false/non-mechanism}.
\end{aligned}
```

```math
\mathcal F_{\mathrm{RE}}
=
\{\mathrm{RE\!-\!R1},\ldots,\mathrm{RE\!-\!R6}\},
qquad
\mathcal F_{\mathrm{CBR}}
=
\{\mathrm{CBR\!-\!R2},\ldots,\mathrm{CBR\!-\!R19}\}.
```

```math
\begin{aligned}
M(L)\le2
&\Longrightarrow
\text{CBR-R16--CBR-R19 positive pin--lift circuit},
\\
M(L)\ge3
&\Longrightarrow
\text{CBR-R3--CBR-R8 boundary-work system},
\\
\gcd(n,u)>1
&\Longrightarrow
\text{RBN-R12d reduced blocks and cyclotomic cofactor}.
\end{aligned}
```

```math
\mathrm{RBN\!-\!R8{:}R9}:
\quad
q_r\ne0\Longrightarrow3\nmid q_r,
qquad
\mathrm{CBR\!-\!R8}:
\quad
\text{no coefficientwise-unit hypothesis}.
```
## 1. Cycle, Row, And Exact-Return Coordinates

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2}.
```

For a rooted word $w=(w_0,\ldots,w_{n-1})$, write
$T_w=T_{w_{n-1}}\circ\cdots\circ T_{w_0}$. A row $(n,u)$ is the set of rooted
length-$n$ binary words with $u$ one-bits; roots related by cyclic rotation
remain distinct, and $w^{(j)}$ denotes the rotation beginning at phase $j$.

```math
w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n,
\qquad
u=|w|_1,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

```math
2^nT_w(x)=3^ux+\rho(w),
\qquad
X_j=\frac{\rho_j(w)}D,
\qquad
m(w)=\min_jX_j.
```

For a hypothetical integer cycle, $x_{\min}:=\min_jX_j=m(w)$ is its least
coordinate. Also put

```math
\Lambda_{n,u}=\frac{2^n}{3^u}>1.
```

$\rho_j$ denotes the translation numerator of the rotation rooted at phase
$j$. The rational cyclic profile satisfies

```math
X_{j+1}=a_{w_j}X_j+\frac{w_j}{2},
\qquad
a_0=\frac12,
\quad
a_1=\frac32.
```

Let $R_j\in[0,2^n)$ be the unique parity-cylinder residue of the same rooted
word. Put

```math
E_j=DR_j-\rho_j,
\qquad
T_{w^{(j)}}(R_j)-R_j=-\frac{E_j}{2^n}.
```

```math
[\mathrm P/\mathrm I]\qquad
D\mid\rho_j
\Longleftrightarrow
X_j\in\mathbb Z_{>0}
\Longleftrightarrow
X_j=R_j+2^n\upsilon_j\quad(\upsilon_j\in\mathbb Z_{\ge0})
\Longleftrightarrow
\text{the prescribed positive integer cycle}.
\tag{CRF-F2}
```

On this integral branch,

```math
E_j=-D2^n\upsilon_j,
\qquad
T_{w^{(j)}}(R_j)-R_j=D\upsilon_j.
```

Thus $E_j=0\Longleftrightarrow R_j=X_j\Longleftrightarrow\upsilon_j=0$ is the
**lift-zero** case at the selected root, not the general integer-cycle
criterion. Divisibility in (CRF-F2), unlike lift-zero, is rotation invariant.
Equivalently, the integer coefficient matrix $A_w$ of the $n$ cyclic branch
equations has

```math
[\mathrm P]\qquad
\operatorname{SNF}(A_w)=\operatorname{diag}(1,\ldots,1,D).
\tag{CRF-F3}
```

*CRF-F2, CRF-F3 by affine branch composition, parity-cylinder uniqueness, rotation of
the fixed-point equation, and the cyclic Smith reduction of $A_w$.*

Every positive integer cycle also satisfies the global torus closure identity

```math
[\mathrm P]\qquad
\prod_{j:X_j\ \mathrm{odd}}\left(1+\frac1{3X_j}\right)
=\frac{2^n}{3^u}=\Lambda_{n,u},
```

equivalently
$\sum_{j:X_j\ \mathrm{odd}}\log_2(1+1/(3X_j))=\log_2\Lambda_{n,u}$.

*By the Torus Cycle Closure Equation: multiply the odd-step ratios
$(3X_j+1)/X_j$ around one period and telescope the powers of two.*

The exact integral-lift defect at phase $j$ is

```math
\mathfrak d_j
=
\operatorname{dist}\!\left(
T_{w^{(j)}}(R_j)-R_j,\ D\mathbb Z_{\ge0}
\right)
=
2^{-n}\min_{k\ge0}|E_j+D2^nk|.
```

Define the scale-free integral-return quality

```math
Q_j^{\mathrm{int}}
=
\log_2
\frac{\min(R_j,T_{w^{(j)}}(R_j))}{\mathfrak d_j},
```

with $Q_j^{\mathrm{int}}=+\infty$ when $\mathfrak d_j=0$.

For comparison with existing near-return screens, define the **lift-zero
quality**

```math
Q_j
=
\log_2
\frac{\min(R_j,T_{w^{(j)}}(R_j))}
{|T_{w^{(j)}}(R_j)-R_j|},
```

with $Q_j=+\infty$ when $E_j=0$. For $E_j\ne0$, (CRF-F2) gives

```math
Q_j
=
\log_2\frac{2^n\min(R_j,T_{w^{(j)}}(R_j))}{|E_j|}.
```

This $Q_j$ measures closeness of the least representative to lift-zero; it is
not a general exact-cycle criterion when $\upsilon_j>0$. No threshold separating
“near” and “far” is canonical yet. A cycle-facing inverse theorem should use
$Q_j^{\mathrm{int}}$, or first prove a selected-root lift-zero interface such
as the one in CRF-F8.

The trivial positive cycle is $\{1,2\}$, with least parity length $2$.
“Nontrivial” excludes it.

## 2. Resonant Extension

The **Resonant Extension** is the accepted framework comprising RE-R1--RE-R6
and their WU, RBN, CBR, and SP consequences below. “Unification” refers only
to the common obstruction class in Section 10; representative-level
structure remains distinct.

### RE-R1--RE-R6 Master Module

For the physical operator

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j,
```

**RE-R1 $[\mathrm P]$.** The cyclic obstruction and canonical carry classes
coincide up to the unit $-2^n$:

```math
\mathfrak o(w):=[\mathbf w]
=-2^n[\kappa]
\in\operatorname{coker}A_w,
\qquad
\mathfrak o(w)=0
\Longleftrightarrow D\mid\rho(w).
\tag{RE-R1}
```

*By solving the cyclic branch system, applying the canonical carry
recurrence, and using the cyclic Smith form
$\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z$.*

**RE-R2 $[\mathrm P]$.** For
$M_w=\left(\begin{smallmatrix}3^u&\rho(w)\\0&2^n\end{smallmatrix}\right)$
and $U_x=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)$,

```math
U_x^{-1}M_wU_x
=
\begin{pmatrix}3^u&\rho(w)-Dx\\0&2^n\end{pmatrix},
\qquad
D\mid\rho(w)
\Longleftrightarrow
M_w\text{ splits by an integral unipotent conjugacy}.
\tag{RE-R2}
```

*By direct triangular conjugation; the unique splitting parameter is
$x=\rho(w)/D$, equivalently the filtered extension class vanishes modulo
$D$.*

**RE-R3 $[\mathrm P]$.** For every legal canonical bridge, the determinant
height and lifted-height character satisfy

```math
\mathfrak h_t=nt-uj_t=r_t+uL_t,
\qquad
F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D.
\tag{RE-R3}
```

*By substituting the exact bridge reconstruction into $nt-uj_t$ and using
$\gamma^u\equiv2$, $\gamma^n\equiv3\pmod D$ termwise in the lifted-height
occupation character.*

**RE-R4 $[\mathrm P]$.** In coprime rows, evaluation at the Knight unit gives
the exact arithmetic quotient

```math
(Y^u-2,Y^n-3)=(D,Y-\widetilde\gamma),
\qquad
\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)
\cong\mathbb Z/D\mathbb Z.
\tag{RE-R4}
```

*By Bézout reconstruction of $Y$ from $Y^u=2$ and $Y^n=3$, followed by
evaluation at $\gamma$ and equality of the two Laurent-ideal kernels.*

**RE-R5 $[\mathrm P]$.** Physical zero-phase elimination and the exact bridge
gauge give

```math
A_w\sim I_z\oplus\mathcal B_{\boldsymbol\gamma},
\qquad
\mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a,
\qquad
[\mathbf w]\longmapsto[\mathbf1]\longmapsto[2^{-L}].
\tag{RE-R5}
```

*By unimodular elimination across every zero gap and conjugation by $D_L$ on
the weighted lattice $\Lambda_L=D_L^{-1}\mathbb Z^u$; odd cokernel order
removes the $2$-primary inclusion kernel and cokernel.*

**RE-R6 $[\mathrm P]$.** The physical source, carry, odd-phase source,
weighted bridge source, lifted-height character, and triangular extension are
natural realizations of one obstruction class:

```math
[\mathbf w]
=-2^n[\kappa]
\longleftrightarrow[\mathbf1]
\longleftrightarrow[2^{-L}]
\longleftrightarrow
F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D,
\qquad
\text{all vanish}\Longleftrightarrow D\mid\rho(w).
\tag{RE-R6}
```

*By composing the natural isomorphisms and scalar characters of RE-R1 through
RE-R5.*

The obstruction source $2^{-L}$ maps to $F(L)$; CRF-R35's comparison source
$\mathbf1-2^{-L}$ is its affine complement and maps to $M_{u,z}-F(L)$.
The class-level identification does not transfer bounded carry support,
signs, sparse support, positivity, or the canonical modulo-$2D$ refinement.

The canonical WU result stack uses

```math
\upsilon_j=\frac{X_j-R_j}{2^n},
\qquad
2\upsilon_{j+1}=3^{w_j}\upsilon_j-\kappa_j.
```

The symbol $K_j$ is reserved elsewhere and is not used for this lift.

## 3. Resonant Transfer And Legal Sheet Closure

Retain the reduced-row notation

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_0=\mathsf U-\mathsf V>0,
\qquad
(\mathcal T_d\mathbf r)_j
=\mathsf U r_{j+1}-\mathsf V r_j.
```

For every integral sheet-defect vector $\boldsymbol\delta$,

```math
[\mathrm P]\qquad
S_d\mid\Theta(\boldsymbol\delta)
\iff
\boldsymbol\delta=q\mathbf1+\mathcal T_d\mathbf r,
\qquad
(q,\mathbf r)\in\mathbb Z\times\mathbb Z^d,
\tag{RT-R9.2}
```

```math
\mathbf r\mapsto\mathbf r+k\mathbf1,
\qquad
q\mapsto q-D_0k,
\tag{RT-R9.3}
```

```math
[\mathrm P]\qquad
\left\langle\boldsymbol\delta,\nabla\mathbf r\right\rangle
=
\frac{\mathsf U+\mathsf V}{2}
\left\|\nabla\mathbf r\right\|_2^2.
\tag{RT-R9.4}
```

Thus

```math
\nabla\mathbf r\ne0
\Longrightarrow
\operatorname{osc}(\boldsymbol\delta)\ge\mathsf U+\mathsf V.
\tag{RT-R9.5}
```

In the concatenated legal reduced-block domain,

```math
B_j
=-2^M(\delta_{j+1}-\delta_j),
\qquad
\mathbf B=-2^M\mathcal T_d\nabla\mathbf r,
```

```math
[\mathrm P]\qquad
\langle S\mathbf r,\mathbf B\rangle
=2^{M-1}(\mathsf U+\mathsf V)
\|\nabla\mathbf r\|_2^2,
\tag{RT-R9.7}
```

```math
\nabla\mathbf r\ne0
\Longrightarrow
\exists\,[a,b):
\delta_{a-1}-\delta_{b-1}\ge\mathsf U+\mathsf V.
\tag{RT-R9.9}
```

For legal height cap $H$, define

```math
\mathcal M_0=\sum_{s=0}^{u_0-1}\omega_s^{(0)},
\qquad
B_H=(1-2^{-H})\mathcal M_0,
\qquad
C_H^{\mathrm{sh}}
=\left\lfloor\frac{B_H}{\mathsf U}\right\rfloor.
```

Then every cofactor-admissible legal loss vector satisfies

```math
[\mathrm P]\qquad
|c_j^{\mathrm{sh}}|
\le C_H^{\mathrm{sh}}
<\frac{u_0}{3}.
\tag{RT-R9.11}
```

If $4C_H^{\mathrm{sh}}<D_0$, put

```math
\chi_{\mathrm{sh}}(K)
=
\left[\mathsf U^{-1}\Delta_0(K)\right]_{D_0},
\qquad
h_j
=
\operatorname{cent}_{D_0}
\left(
\chi_{\mathrm{sh}}(K^{(j)})
-\chi_{\mathrm{sh}}(K^{(0)})
\right).
```

Cofactor closure is equivalent to

```math
d\mid\sum_jh_j,
\qquad
c_0^{\mathrm{sh}}=-\frac1d\sum_jh_j,
\qquad
c_j^{\mathrm{sh}}=c_0^{\mathrm{sh}}+h_j,
\qquad
|c_j^{\mathrm{sh}}|\le C_H^{\mathrm{sh}},
\tag{RT-R9.13}
```

```math
r_0=0,
\qquad
r_{j+1}=r_j+c_j^{\mathrm{sh}},
\qquad
r_d=0,
\tag{RT-R9.14}
```

```math
\Delta_0(K^{(j)})
-(\mathsf U r_{j+1}-\mathsf V r_j)
=q
\qquad(j\bmod d).
\tag{RT-R9.15}
```

*RT-R9.2--RT-R9.15 by the integral cofactor criterion, cyclic integration,
sheet summation by parts, discrete coarea, and centered no-wrap decoding.*

For every nonnegative cyclic transfer circuit

```math
A_it_i-B_it_{i+1}=d_i,
\qquad
t_i\in\mathbb Z_{\ge0},
```

and every directed interval $I=[r,s)$, define

```math
A_I=\prod_{i=r}^{s-1}A_i,
\qquad
B_I=\prod_{i=r}^{s-1}B_i,
```

```math
\Theta_I(\mathbf d)
=
\sum_{j=r}^{s-1}d_j
\left(\prod_{h=r}^{j-1}B_h\right)
\left(\prod_{h=j+1}^{s-1}A_h\right).
```

Then

```math
[\mathrm P]\qquad
A_It_r-B_It_s=\Theta_I(\mathbf d),
\tag{RT-R10.3}
```

```math
\Theta_I>0
\Longrightarrow
t_r\ge\left\lceil\frac{\Theta_I}{A_I}\right\rceil,
\qquad
\Theta_I<0
\Longrightarrow
t_s\ge\left\lceil\frac{-\Theta_I}{B_I}\right\rceil.
\tag{RT-R10.4}
```

If $\ell_i^{(R)}$ is the maximum endpoint demand from intervals of length at
most $R$, then

```math
[\mathrm P]\qquad
\mathfrak G_0+\sum_iW_it_i=0,
\quad
W_i>0,
\quad
\mathfrak G_0+\sum_iW_i\ell_i^{(R)}>0
\Longrightarrow
\nexists\,\mathbf t\in\mathbb Z_{\ge0}^m.
\tag{RT-R10.5}
```

*RT-R10.3--RT-R10.5 by exact interval elimination and simultaneous positive
endpoint-cost summation.*

For a legal reduced block $K^{(j)}$ with least cylinder pair $(R_j,H_j)$,

```math
\rho_j=\mathsf U H_j-\mathsf V R_j,
\qquad
0\le R_j<\mathsf U,
\qquad
0\le H_j<\mathsf V,
```

```math
\widehat R_j=R_j+\mathsf U k_j,
\qquad
\widehat H_j=H_j+\mathsf V k_j.
```

Then

```math
[\mathrm P]\qquad
S_d\mid\Theta(\boldsymbol\delta)
\iff
\exists\,(\mathbf k,a)\in\mathbb Z^d\times\mathbb Z:
\widehat H_j-\widehat R_{j+1}=a
\quad(j\bmod d).
\tag{RT-R12.3}
```

The full integer obstruction vanishes exactly when

```math
a\equiv0\pmod{D_0},
\tag{RT-R12.5}
```

equivalently, after one common gauge change,

```math
[\mathrm P]\qquad
H_j+\mathsf V k_j
=R_{j+1}+\mathsf U k_{j+1}.
\tag{RT-R12.6}
```

*RT-R12.3--RT-R12.6 by the RT-R9 affine potential normal form, cylinder
uniqueness, and the integral positive-orbit seam criterion.*

Every maximum-rooted legal reduced block begins with $11$, hence

```math
R(K)\equiv3\pmod4.
\tag{RT-R13.1}
```

For a constant-seam tuple,

```math
c_j^{\mathrm{sh}}
=\widehat R_j-\widehat R_{j+1}
\in4\mathbb Z.
\tag{RT-R13.3}
```

Consequently,

```math
[\mathrm P]\qquad
\left(
K^{(0)},\ldots,K^{(d-1)}
\ \text{not all equal}
\right)
\Longrightarrow
\operatorname{osc}(\boldsymbol\delta)
\ge4(\mathsf U+\mathsf V).
\tag{RT-R13.4}
```

```math
\operatorname{osc}(\boldsymbol\delta)
<4(\mathsf U+\mathsf V)
\Longrightarrow
K^{(0)}=\cdots=K^{(d-1)}
\Longrightarrow
w=w_0^d.
\tag{RT-R13.5}
```

The exact legal height-$H$ envelope is

```math
B_H^{\mathrm{leg}}
=
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}
\left(
1-2^{-\min\{H,\lfloor tz_0/u_0\rfloor\}}
\right),
\tag{RT-R13.7}
```

and

```math
[\mathrm P]\qquad
B_H^{\mathrm{leg}}<4(\mathsf U+\mathsf V)
\Longrightarrow
\nexists\,
\text{least-period noncoprime integer-admissible bridge of height }\le H.
\tag{RT-R13.8}
```

```math
\begin{aligned}
H=2&:\ (n_0,u_0)_{\min}=(78,49),\\
H=3&:\ (n_0,u_0)_{\min}=(73,46),\\
H=4&:\ (n_0,u_0)_{\min}=(65,41),\\
H=\infty&:\ (n_0,u_0)_{\min}=(65,41).
\end{aligned}
```

For a positive full-gluing lift,

```math
[\mathrm P]\qquad
0\le k_j\le
\left\lfloor\frac{\mathsf V-1}{D_0}\right\rfloor,
\qquad
x_j<\frac{\mathsf U^2}{D_0}.
\tag{RT-R13.10}
```

Under the imported verified Collatz basin,

```math
[\mathrm I]\qquad
\frac{\mathsf U^2}{D_0}\le2^{71}
\Longrightarrow
\nexists\,
\text{nontrivial positive cycle on }(n_0,u_0).
\tag{RT-R13.11}
```

*RT-R13.1--RT-R13.10 by the initial legal-gap constraint, cylinder residues,
sheet work, the coordinatewise maximal legal path, and the maximal-lift seam;
RT-R13.11 by the verified basin below $2^{71}$.*

For two distinct legal reduced blocks, with

```math
p=\min\{t:K_t\ne K_t'\},
```

one has

```math
[\mathrm P]\qquad
\nu_2(R(K)-R(K'))
=
\left\lfloor\frac{pn_0}{u_0}\right\rfloor
-\max\{K_p,K_p'\}.
\tag{RT-R14.2}
```

Under full gluing the finite state and edge equations are

```math
0\le k\le
\left\lfloor\frac{\mathsf V-1}{D_0}\right\rfloor,
\qquad
H(K)+\mathsf V k
=R(K')+\mathsf U k',
\tag{RT-R14.5}
```

```math
R(K')
\equiv H(K)+\mathsf V k\pmod{\mathsf U},
\qquad
k'
=
\left\lfloor
\frac{H(K)+\mathsf V k}{\mathsf U}
\right\rfloor.
\tag{RT-R14.6}
```

Thus $(K,k)\mapsto(K',k')$ is a deterministic finite partial map.

*RT-R14.2--RT-R14.6 by first differing parity position, cylinder uniqueness,
the legal carry bound, and exact seam division.*

Under the positive dense repayment

```math
(\mathcal G_aU)_t
=2^{a_t+1}U_{t+1}-3U_t
=d_t,
\qquad
d_t=2^{M-L_t},
\qquad
\nu_2(U_t)=M-L_t,
```

put

```math
J=\{t:L_t=M\},
\qquad
e_t=\mathbf1_J(t),
\qquad
U_t'=\frac{U_t-e_t}{2}\in\mathbb Z_{\ge0}.
```

Then

```math
[\mathrm P]\qquad
(\mathcal G_aU')_t
=d_t^-+b_t^J,
\qquad
b_t^J=e_t-2^{a_t}e_{t+1}
\in\{-2,-1,0,1\}.
\tag{RT-R15.4}
```

```math
[\mathrm O]\qquad
\mathcal G_aU=d,\quad U\in\mathbb Z_{>0}^u
\centernot\Longrightarrow
\exists\,V\in\mathbb Z_{\ge0}^u:
\mathcal G_aV=d^-+b^J.
```

*RT-R15.4 by exact parity division of the CBR-R4 positive dense repayment;
RT-R15.5 records the unproved positivity-preserving absorption implication.*

## 4. Cap-Tower Descent And First Return

Fix a coprime positive row

```math
D=2^n-3^u>0,
\qquad
\gcd(n,u)=1,
```

a canonically rooted legal profile $L$ with

```math
\min_tL_t=0,
\qquad
H=\operatorname{ht}(L),
\qquad
v_t^{\mathrm{temp}}(L)=2^{H-L_t},
```

and the positive dense repayment

```math
\mathsf A_a^{\mathrm{br}}\eta=v^{\mathrm{temp}}(L),
\qquad
\eta_t>0,
\qquad
\nu_2(\eta_t)=H-L_t.
```

The exact cyclic character satisfies

```math
\operatorname{Char}_a(\mathsf A_a^{\mathrm{br}}x)=Dx_0,
\qquad
q\in\mathsf A_a^{\mathrm{br}}\mathbb Z^u
\iff
D\mid\operatorname{Char}_a(q).
```

Define

```math
\operatorname{Cap}_k(L)
=
\sum_{r=0}^k2^r\mathbf1_{\{H-L=r\}}
=
v^{\mathrm{temp}}(L)\mathbf1_{\{H-L\le k\}}.
```

For $1\le h\le H$, put

```math
e^{(h)}=\mathbf1_{\{L\ge h\}},
\qquad
s^{(h)}=v^{\mathrm{temp}}(L)e^{(h)},
\qquad
\widetilde L=L-e^{(h)}.
```

Then

```math
v^{\mathrm{temp}}(\widetilde L)
=
\frac{v^{\mathrm{temp}}(L)+s^{(h)}}2,
```

and

```math
[\mathrm P]\qquad
D\mid\operatorname{Char}_a(s^{(h)})
\iff
\xi^{(h)}
:=(\mathsf A_a^{\mathrm{br}})^{-1}s^{(h)}
\in\mathbb Z^u
\tag{CTF-R1}
```

```math
\iff
\widetilde\eta
:=\frac{\eta+\xi^{(h)}}2
\in\mathbb Z_{>0}^u,
\qquad
\mathsf A_a^{\mathrm{br}}\widetilde\eta
=v^{\mathrm{temp}}(\widetilde L),
```

with

```math
0<\xi^{(h)}<\eta,
\qquad
0<\widetilde\eta<\eta,
\qquad
\nu_2(\widetilde\eta_t)=H-1-\widetilde L_t.
```

If $L$ has minimal positive height among primitive nontrivial admissible
objects on a fixed coprime row $(n,u)\ne(2,1)$, then

```math
[\mathrm P]\qquad
D\nmid
\operatorname{Char}_a(\operatorname{Cap}_k(L))
\qquad(0\le k<H).
\tag{CTF-R1a}
```

For every $B\ge1$,

```math
[\mathrm P]\qquad
\eta
\equiv
(\mathsf A_a^{\mathrm{br}})^{-1}
\operatorname{Cap}_{B-1}(L)
\pmod{2^B}.
\tag{CTF-R1b}
```

For $e^{\mathrm{top}}=\mathbf1_{\{L=H\}}$ and
$\xi^{\mathrm{top}}=(\mathsf A_a^{\mathrm{br}})^{-1}e^{\mathrm{top}}$,

```math
v^-=\frac{v^{\mathrm{temp}}(L)+e^{\mathrm{top}}}{2},
\qquad
b^{\mathrm{top}}
=-\frac{\mathsf A_a^{\mathrm{br}}e^{\mathrm{top}}
+e^{\mathrm{top}}}{2},
```

```math
[\mathrm P]\qquad
[v^-]=\frac12[e^{\mathrm{top}}],
\qquad
[b^{\mathrm{top}}]=-\frac12[e^{\mathrm{top}}],
\qquad
[v^-]+[b^{\mathrm{top}}]=0,
\tag{CTF-R1c}
```

```math
(\mathsf A_a^{\mathrm{br}})^{-1}b^{\mathrm{top}}
=-\frac{e^{\mathrm{top}}+\xi^{\mathrm{top}}}{2}<0.
```

*CTF-R1, CTF-R1a, CTF-R1b, and CTF-R1c by legal superlevel deletion, the
cyclic-character criterion, parity and valuation rigidity, minimal-height
descent, and exact cokernel splitting of the top peel.*

Assume $a_t\in\{0,1\}$.  For

```math
\eta'=\frac{\eta-e^{\mathrm{top}}}{2},
\qquad
q^{\mathrm{peel}}=v^-+b^{\mathrm{top}},
```

```math
q_t^{\mathrm{peel}}=-1
\iff
e_t^{\mathrm{top}}=0,\quad e_{t+1}^{\mathrm{top}}=1.
```

At a top entrance, if $\ell\ge1$ is the distance to the first positive
source, then

```math
\Theta_j=-3^j<0
\qquad(1\le j\le\ell),
```

```math
[\mathrm P]\qquad
\Theta_{\ell+1}
=\sigma4^\ell-3^\ell>0,
\qquad
\sigma\in\{1,2\}.
\tag{CTF-R2}
```

The exact pin factorizations are

```math
\begin{aligned}
3x-1&=4^\ell k,
&
2y-1&=3^\ell k,
&
k&\equiv5\pmod6,
\\
3x-1&=2\cdot4^\ell k,
&
y-1&=3^\ell k,
&
k&\equiv1\pmod3,
\\
3x-1&=2\cdot4^\ell k,
&
2y-1&=3^\ell k,
&
k&\equiv1\pmod6.
\end{aligned}
```

Under the additional independently proved closest-row hypothesis and
$u\ge67$,

```math
[\mathrm C]\qquad
(A,B,q^{\mathrm{FR}})
\in
\{
(8,9,1),
(32,27,7),
(8,9,5),
(16,9,5),
(32,27,23)
\}.
\tag{CTF-R2a}
```

*CTF-R2 by exact top-peel sign localization and interval contraction;
CTF-R2a by the closest-row prohibitions of $00$ and $111$.*

Let $m$ be the number of top entrances and contract each interval to

```math
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0.
```

Then

```math
\prod_iA_i=2^n,
\qquad
\prod_iB_i=3^u,
\qquad
\frac{q_i^{\mathrm{FR}}}{B_i}\ge\frac19,
```

```math
[\mathrm P]\qquad
\prod_{i=1}^m
\left(
1+\frac{q_i^{\mathrm{FR}}}{B_ix_i}
\right)
=\frac{2^n}{3^u},
\tag{CTF-R3}
```

```math
B_ix_i\equiv-q_i^{\mathrm{FR}}\pmod{A_i},
\qquad
A_ix_{i+1}\equiv q_i^{\mathrm{FR}}\pmod{B_i},
```

```math
\sum_{h=1}^H\operatorname{comp}_{\mathrm{temp}}(h)
\le z,
\qquad
m+H\le z+1.
```

*CTF-R3 by positive first-return contraction, cyclic telescoping, and the
canonical shifted-boundary coarea ledger.*

In the noncoprime cofactor-closed setting, if

```math
2^{b_s}\mid c_s^{\mathrm{sh}}
\qquad(s\bmod d),
```

then

```math
[\mathrm P]\qquad
\operatorname{osc}(\boldsymbol\delta)
\ge
(\mathsf U+\mathsf V)
\frac{
\sum_s2^{b_s}|c_s^{\mathrm{sh}}|
}{
\sum_s|c_s^{\mathrm{sh}}|
}.
\tag{CTF-R4}
```

In particular,

```math
q\mid c_s^{\mathrm{sh}}
\quad(c_s^{\mathrm{sh}}\ne0)
\Longrightarrow
\operatorname{osc}(\boldsymbol\delta)
\ge q(\mathsf U+\mathsf V).
```

*CTF-R4 by the RT-R9 sheet-energy identity, the oscillation pairing bound,
and pointwise carry divisibility.*

The two cap-tower claims not proved are

```math
[\mathrm O]\qquad
[v^{\mathrm{temp}}(L)]=0,\quad L\ne0
\Longrightarrow
\exists\,k<H:
[\operatorname{Cap}_k(L)]=0,
\tag{CTF-C1}
```

```math
[\mathrm O]\qquad
\left(
\forall\,k<H:
[\operatorname{Cap}_k(L)]\ne0
\right)
\Longrightarrow
\nexists\,
\text{positive CTF-R2/CTF-R3 circuit}.
\tag{CTF-C2}
```

## 5. Historical Exact Interfaces

### 5.1 Finite Cycle Front

\`\`\`math
[\mathrm I]\qquad
x_{\min}>2^{71},
\qquad
n>2.179\cdot10^{11},
\qquad
u>1.375\cdot10^{11},
\qquad
N_{\min}\ge92.
\`\`\`

\`\`\`math
[\mathrm{CAP}]\qquad
n\le300
\Longrightarrow
x_{\min}>M^{\mathrm{cert}}_{n,u},
\qquad
\min_{\substack{40\le n\le300\\D>0}}
\log_2M^{\mathrm{cert}}_{n,u}
=94.07\ldots.
\tag{CB-R8}
\`\`\`

*By the imported Hercher--Barina cycle bounds and the exact AB
envelope/continued-fraction certificate.*

### 5.2 Mechanical Bridge, Loss, And First Defect

\`\`\`math
1<\frac zu<\frac43,
\qquad
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
\in\{0,1\},
\tag{AB-R6}
\`\`\`

\`\`\`math
L_0=L_u=0,
\qquad
\gamma_t=a_t+L_t-L_{t+1}\ge0,
\tag{CRF-R6}
\`\`\`

\`\`\`math
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
M_{u,z}=\sum_{t=0}^{u-1}\omega_t,
\`\`\`

\`\`\`math
F(L)=\sum_{t=0}^{u-1}\omega_t2^{-L_t},
\qquad
\Delta(L)=M_{u,z}-F(L)
=\sum_{h\ge1}2^{-h}\sum_{L_t\ge h}\omega_t,
\tag{CRF-R3}
\`\`\`

\`\`\`math
D\mid F(L)
\iff
\Delta(L)\equiv M_{u,z}-D\pmod{2D}.
\tag{CRF-R4}
\`\`\`

\`\`\`math
M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+
\Delta_{\mathrm{rot}}(\boldsymbol\gamma).
\tag{CRF-R14}
\`\`\`

\`\`\`math
[\mathrm P/\mathrm I]\qquad
\frac{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+
\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
}{
M_{u,z}
}
<
1-\frac{2^{71}}{m_A}.
\tag{CRF-R15}
\`\`\`

For
\(
p=\min\{t:L_t>0\}
\)
and
\(
e=\lfloor pn/u\rfloor-1
\),

\`\`\`math
p=1\Longrightarrow\neg(D\mid F(L)),
\qquad
x=\frac{F(L)}D
\equiv D^{-1}M_{u,z}\pmod{2^e}.
\tag{CRF-R17}
\`\`\`

*AB-R6 and CRF-R3--CRF-R17 by mechanical balancing, exact bridge
reconstruction, layer-cake loss, cyclic minimax, and the first nonzero
dyadic valuation.*

### 5.3 Green, Floor, Cylinder, And Carry Boundaries

\`\`\`math
2^{a_i+1}Z_{i+1}=3Z_i+(1-2^{-L_i}),
\qquad
Z=
\sum_{h\ge1}2^{-h}
\mathcal G_a^{-1}\mathbf1_{\{L\ge h\}}.
\tag{CRF-R35}
\`\`\`

\`\`\`math
\mu_0(E_H(L))\le\eta
\Longrightarrow
\frac{m(L)}{m_A}
\le\eta+(1-\eta)2^{-H},
\`\`\`

\`\`\`math
Q_{2,\pi_0}(L)\ge\kappa>2^{-H}
\Longrightarrow
\mu_0(E_H(L))
\ge
\frac{\kappa-2^{-H}}{1-2^{-H}}.
\tag{CRF-R36}
\`\`\`

\`\`\`math
m_{\min}(n,u)
=
\frac{3^u-2^u}{2^n-3^u},
\qquad
m_A=\Theta\!\left(\frac u\varepsilon\right),
\qquad
\frac{m_{\min}}{m_A}=\Theta(n^{-1}).
\tag{WFE-W7}
\`\`\`

\`\`\`math
0<\varepsilon\le
\log_2\!\left(
1+\frac{1-(2/3)^u}{2^{71}}
\right)
\Longrightarrow
\min_wm(w)\ge2^{71}.
\tag{WFE-N1}
\`\`\`

\`\`\`math
R_{j+1}=T_{w_j}(R_j)+\kappa_j2^{n-1},
\qquad
\kappa_j\in
\begin{cases}
\{0,1\},&w_j=0,\\
\{-2,-1,0,1\},&w_j=1,
\end{cases}
\`\`\`

\`\`\`math
g_j=\frac{R_j-X_j}{2^{n-1}},
\qquad
g_{j+1}=a_{w_j}g_j+\kappa_j,
\qquad
D\mid\rho_j\iff g_j\in2\mathbb Z_{\le0}.
\tag{CRF-F2}
\`\`\`

\`\`\`math
\{\text{finite parity words}\}
\longrightarrow
\{\text{one residue class modulo }2^n\}
\centernot\Longrightarrow
\{\text{cycle exclusion}\}.
\`\`\`

*CRF-R35--CRF-R36 by positive Green inversion; WFE-W7 and WFE-N1 by the
exact row floor and near-critical asymptotic; the carry identities by parity
cylinder reduction.*

### 5.4 Zero, Singleton, Support, And Mixed-Radix Composition

\`\`\`math
[\mathrm P/\mathrm I]\qquad
L=0
\Longrightarrow
w=w_{\mathrm{mech}}
\Longrightarrow
w=v^d
\quad(d>1)
\quad\text{or}\quad
\neg(D\mid F(L))
\quad(d=1).
\tag{CRF-F7}
\`\`\`

\`\`\`math
[\mathrm P/\mathrm I]\qquad
L=e_p
\Longrightarrow
\neg(D\mid F(L)).
\tag{CRF-R30}
\`\`\`

\`\`\`math
s(L)
<
4S_u(\Lambda_{n,u})
\left(1-\frac{2^{71}}{m_A}\right),
\qquad
S_u(\Lambda)=\sum_{j=0}^{u-1}\Lambda^{j/u}.
\tag{CRF-R32}
\`\`\`

\`\`\`math
\mathcal C(W)=(R(W),H(W)),
\qquad
W=UV,
\`\`\`

\`\`\`math
R(UV)=R(U)+2^{n_U}a_{\mathrm{bin}},
\qquad
H(UV)=H(V)+3^{u_V}b_{\mathrm{ter}}.
\tag{CRF-R24}
\`\`\`

\`\`\`math
b_{\mathrm{ter}}=0,\quad 3^{u_U}>2^{n_V}
\Longrightarrow
a_{\mathrm{bin}}=0,\quad H(U)=R(V).
\tag{CRF-R25}
\`\`\`

\`\`\`math
\rho(P)=2^BR(U)-3^kH(V).
\tag{CRF-R26}
\`\`\`

*CRF-F7, CRF-R30, and CRF-R32 by primitive-necklace reduction,
sparse-polynomial exclusion, and the cycle-facing weighted-support budget;
CRF-R24--CRF-R26 by exact binary--ternary cylinder composition.*

### 5.5 Noncoprime Blocks And Coprime Knight Caps

For
\(
d=\gcd(n,u)>1
\),
\(
(n,u,z)=d(n_0,u_0,z_0)
\),
\(
\mathsf U=2^{n_0}
\),
\(
\mathsf V=3^{u_0}
\),

\`\`\`math
\Delta(L)
=
\sum_{j=0}^{d-1}
\mathsf U^j\mathsf V^{d-1-j}
\Delta_0(K^{(j)}).
\tag{CRF-R48}
\`\`\`

\`\`\`math
S_d=
\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j},
\qquad
\delta_j=\Delta_0(K^{(j)})-\Delta_0(K),
\qquad
f(Y)=\sum_j\delta_jY^j,
\`\`\`

\`\`\`math
S_d\mid\Delta(L)
\iff
f(\mathsf U\mathsf V^{-1})\equiv0\pmod{S_d}.
\tag{CRF-R49}
\`\`\`

\`\`\`math
\delta_j=\delta\,\mathbf1_A(j),
\quad
\varnothing\ne A\subsetneq\mathbb Z/d\mathbb Z,
\quad
\delta\ne0
\Longrightarrow
S_d\nmid\Delta(L).
\tag{CRF-R53}
\`\`\`

For
\(
\gcd(n,u)=1
\),
choose
\(
q_{\mathrm K}u-k_{\mathrm K}n=1
\)
and
\(
\gamma=2^{q_{\mathrm K}}3^{-k_{\mathrm K}}\pmod D
\).
Then

\`\`\`math
\gamma^u\equiv2,
\qquad
\gamma^n\equiv3
\pmod D,
\`\`\`

\`\`\`math
D\mid F(L)
\iff
\sum_j
\left(
\gamma^{-a_j-uH_{a_j}}
-
\gamma^{-(b_j+1)-uH_{a_j}}
\right)
\equiv0\pmod D.
\tag{CRF-R50}
\`\`\`

For
\(
L_t=\mathbf1_J(r_t)
\)
with $J$ a union of $k$ Knight intervals,

\`\`\`math
Q_J(X)
=
1-(X-1)\sum_{b\in J}X^{b-1},
\qquad
D\mid F(L)
\iff
Q_J(\gamma)\equiv0\pmod D.
\tag{CRF-R51}
\`\`\`

\`\`\`math
k=1
\Longrightarrow
\neg(D\mid F(L)),
\qquad
k=2
\Longrightarrow
\neg(D\mid F(L))
\quad\text{on the Hercher--Barina cycle domain}.
\tag{RBN-R10}
\`\`\`

\`\`\`math
k\ge3
\quad\text{or}\quad
\text{heterogeneous noncoprime }\boldsymbol\delta
\quad\in\mathcal O.
\`\`\`

*CRF-R48--CRF-R53 by reduced-block decomposition and cyclotomic projection;
CRF-R50--CRF-R51 and RBN-R10 by Knight evaluation, exact resultants, and the
imported cycle front.*

### 5.6 Wall-Unification And Selector Interfaces

\`\`\`math
\upsilon_j=\frac{X_j-R_j}{2^n},
\qquad
2\upsilon_{j+1}=3^{w_j}\upsilon_j-\kappa_j,
\`\`\`

\`\`\`math
\max_j\operatorname{dist}(\upsilon_j,\mathbb Z_{\ge0})
\ge\frac15
\quad
\text{for every nonintegral profile}.
\tag{WU-R1}
\`\`\`

\`\`\`math
D\mid F(L)
\Longrightarrow
\upsilon_j=0,\quad\kappa_j=0
\qquad(j\bmod n).
\tag{WU-R19}
\`\`\`

\`\`\`math
\mathcal C(U_j)=(X_j,X_{j+B}),
\qquad
\mathcal C(V_j)=(X_{j+B},X_j)
\tag{RBN-R1.3}
\`\`\`

whenever
\(
X_j<2^B
\)
and
\(
X_{j+B}<2^{n-B}
\).

\`\`\`math
\mathscr E_j(B)
=
\sum_{s=0}^{B-1}\lambda_{j+s}^{\mathrm{cl}},
\qquad
\mathscr E_j(B)+\mathscr E_{j+B}(n-B)=\varepsilon,
\qquad
\sum_j\mathscr E_j(B)=B\varepsilon.
\tag{RBN-R2}
\`\`\`

For
\(
B=\lceil n/4\rceil
\)
and
\(
n\ge505
\),

\`\`\`math
X_B=q_B=r_2(w_B\cdots w_{n-1}),
\tag{CRF-F8}
\`\`\`

\`\`\`math
e_{\mathrm{loss}}\ge B
\Longrightarrow
x=R_{\mathrm{AB}}(B)<2^B,
\qquad
e_{\mathrm{loss}}\le\tau_B(n,u).
\tag{WU-R13}
\`\`\`

\`\`\`math
e_{\mathrm{loss}}\ge B,\quad y_B<2^{n-B}
\Longrightarrow
W=U\operatorname{Itin}_{n-B}(y_B).
\tag{WU-R14}
\`\`\`

\`\`\`math
C_B=\min\{n-B,\nu_2(\chi_B)\},
\qquad
e_{\mathrm{loss}}-B\le C_B.
\tag{WU-R16}
\`\`\`

\`\`\`math
\mathscr E(U;R)
<
\frac{k2^\varepsilon}{3R\ln2},
\qquad
2^NR-3^vH=\rho(V).
\tag{WU-R18}
\`\`\`

For selector interval
\(
I_{p_{\mathrm{sel}}}
=
[\alpha_{p_{\mathrm{sel}}},\beta_{p_{\mathrm{sel}}}]
\cap\mathbb Z
\),

\`\`\`math
W_{p_{\mathrm{sel}}}
=
\beta_{p_{\mathrm{sel}}}-\alpha_{p_{\mathrm{sel}}}+1,
\qquad
\Pi_{\mathrm{sel}}=3^{o_{\mathrm{sel}}},
\qquad
\tau_{p_{\mathrm{sel}}}
=
[\beta_{p_{\mathrm{sel}}}-r_Q]_{\Pi_{\mathrm{sel}}},
\`\`\`

\`\`\`math
W_{p_{\mathrm{sel}}}\le\Pi_{\mathrm{sel}}
\Longrightarrow
\left(
I_{p_{\mathrm{sel}}}
\cap(r_Q+\Pi_{\mathrm{sel}}\mathbb Z)=\varnothing
\iff
\tau_{p_{\mathrm{sel}}}\ge W_{p_{\mathrm{sel}}}
\right).
\tag{SP-R13}
\`\`\`

\`\`\`math
\mathcal S_{\mathrm{address}}=\{\mathrm{SP\!-\!R1{:}R5}\},
\quad
\mathcal S_{\mathrm{fence}}=\{\mathrm{SP\!-\!R6{:}R12}\},
\quad
\mathcal S_{\mathrm{floor}}=\{\mathrm{SP\!-\!R14{:}R23},\mathrm{SP\!-\!N1}\},
\`\`\`

\`\`\`math
\mathcal S_{\mathrm{terminal}}=\{\mathrm{SP\!-\!R24{:}R29}\},
\qquad
\mathcal S_{\mathrm{contact}}=\{\mathrm{SP\!-\!R30{:}R37}\}.
\`\`\`

\`\`\`math
[\mathrm{CAP}]\qquad
\mathrm{SP\!-\!R29}:
\quad
N_{\mathrm{edges}}=109,
\quad
N_{\mathrm{accepted}}=107,
\quad
N_{\mathrm{rejected}}=2.
\`\`\`

*WU-R1--WU-R19 by lift/carry conjugacy, low-entry propagation, forced
completion, and complementary suffix return; SP-R1--SP-R37 by exact address,
fence, modular, terminal, and contact reductions; SP-R29 by exhaustive
verification on its certified language.*

### 5.7 Reciprocal-Band Arithmetic

For
\(
f=X^u-2
\)
and
\(
h=2X^z-3
\),

\`\`\`math
\operatorname{Res}(f,h)=\pm D.
\`\`\`

For
\(
p^e\parallel D
\)
and
\(
p\nmid un
\),

\`\`\`math
a_p=\min\{e,d_p+s_{2,p}\},
\qquad
b_p=\min\{e,d_p+s_{3,p}\}.
\tag{RBN-R3}
\`\`\`

\`\`\`math
\mu_p(u,2)>\deg Q
\Longrightarrow
p\nmid R_2(Q).
\tag{RBN-R4}
\`\`\`

\`\`\`math
p\mid D
\Longrightarrow
X-\overline\gamma
\mid
\gcd(\overline f,\overline h),
\tag{RBN-R6}
\`\`\`

\`\`\`math
Q(\gamma)\equiv0\pmod D
\iff
Q\equiv hB_Q\pmod f,
\qquad
DB_Q=[QW_2]_{X^u=2}.
\tag{RBN-R7}
\`\`\`

If
\(
Q=\sum q_rX^r
\)
and
\(
q_r\ne0\Rightarrow3\nmid q_r
\),

\`\`\`math
\frac D{2^n}
<
\frac{2s_QH_Q}{3}\,3^{-\ell_3(Q)},
\qquad
\ell_3(Q)\ge
\left\lceil\frac{u-s_Q}{s_Q}\right\rceil.
\tag{RBN-R8}
\`\`\`

\`\`\`math
q_r\ne0\Rightarrow2\nmid q_r
\quad\text{for the dyadic dual},
\qquad
\gcd_rq_r=1
\centernot\Longrightarrow
\text{either unit hypothesis}.
\`\`\`

\`\`\`math
\ell_3(Q)\log3
<
\mathcal L_m(u)
+
\log\!\left(\frac{4s_QH_Q}{3}\right).
\tag{RBN-R9}
\`\`\`

\`\`\`math
\operatorname{coker}(m_{2X^z-3})
\cong
(\mathbb Z/D_0\mathbb Z)^d,
\qquad
D_0=2^{n/d}-3^{u/d}.
\tag{RBN-R12.7}
\`\`\`

\`\`\`math
(\mathbb Z/D_0\mathbb Z)^d
\centernot\Longrightarrow
\mathbb Z/D\mathbb Z
\quad(d>1).
\`\`\`

*RBN-R3--RBN-R12 by resultant factorization, tame Hensel separation,
integral quotient identities, unit-coefficient zero-run propagation,
two-logarithm bounds, and exponent-class decomposition.*

### 5.8 Canonical Boundary And Low-Height Span Circuit

For
\(
M=\max_rH_r^{\mathrm K}(L)
\)
and
\(
d_r=2^{M-H_r^{\mathrm K}(L)}
\),

\`\`\`math
Q_L^\partial=\partial_u\mathbf d,
\qquad
D\mid F(L)
\iff
Q_L^\partial(\gamma)\equiv0\pmod D.
\tag{CBR-R2}
\`\`\`

\`\`\`math
J_h=\{r:H_r^{\mathrm K}(L)\ge h\},
\qquad
\sum_{h=1}^M|\partial_zJ_h|\le2z,
\qquad
\sum_{h=1}^M|\partial_1J_h|=\sum_hp_h.
\tag{CBR-R3}
\`\`\`

\`\`\`math
D B_{Q_L^\partial}
=
[Q_L^\partial W_2]_{X^u=2},
\qquad
B_{Q_L^\partial}>0,
\qquad
\#\operatorname{supp}B_{Q_L^\partial}=u
\quad\text{at least period}.
\tag{CBR-R4}
\`\`\`

\`\`\`math
3^{\lceil u/K\rceil-1}
<
\frac{2}{3\delta}
\left((K+1)2^M-K\right),
\tag{CBR-R5}
\`\`\`

\`\`\`math
K(L)(\log H_Q+\log u)=\Omega(u),
\qquad
K(L)(M(L)+\log u)=\Omega(u).
\tag{CBR-R8}
\`\`\`

For
\(
M\le2
\),
list the nonzero Knight sources cyclically and put

\`\`\`math
m_i=s_{i+1}-s_i,
\qquad
\nu_i=\sum_{t=s_i}^{s_{i+1}-1}a_t,
\qquad
\alpha_i=m_i+\nu_i.
\`\`\`

Then

\`\`\`math
2^{\alpha_i}y_i-3^{m_{i+1}}y_{i+1}=q_{s_{i+1}},
\qquad
\det\mathcal C_{\mathrm{span}}=D,
\qquad
\operatorname{SNF}\mathcal C_{\mathrm{span}}
=
\operatorname{diag}(1,\ldots,1,D).
\tag{CBR-R9}
\`\`\`

\`\`\`math
B_ix_i\equiv-q_i\pmod{A_i},
\qquad
A_ix_{i+1}\equiv q_i\pmod{B_i}.
\tag{CBR-R14}
\`\`\`

\`\`\`math
y_i=\mu_i+\mathcal N_i^{\mathrm{pin}}t_i,
\qquad
a_{i-1}t_i-b_{i+1}t_{i+1}=d_i^{\mathrm{pin}},
\tag{CBR-R16}
\`\`\`

\`\`\`math
\mathfrak G_0(L)+
\sum_iW_i^{\mathrm{lift}}t_i=0,
\tag{CBR-R16.3}
\`\`\`

\`\`\`math
\mathfrak G_0(L)+\mathfrak L_1^{\mathrm{pin}}(L)>0
\Longrightarrow
\nexists\,\text{positive integral repayment}.
\tag{CBR-R17}
\`\`\`

\`\`\`math
M\le2
\Longrightarrow
0<\varepsilon_{n,u}<1
\Longrightarrow
n=\lceil u\log_2 3\rceil.
\tag{CBR-R18}
\`\`\`

For
\(
u\ge67
\)
on the closest row,

\`\`\`math
00\not\prec a,
\qquad
111\not\prec a,
\qquad
m_i3^{m_i}(2^{\varepsilon/u}-1)\le4,
\tag{CBR-R19}
\`\`\`

\`\`\`math
m_{\max}=O(\log u),
\qquad
K=\Omega(u/\log u).
\tag{CBR-R19.4}
\`\`\`

\`\`\`math
n=2u-1,\quad L=e_2
\Longrightarrow
K(L)=3,\quad M(L)=1,\quad
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}{M_{u,u-1}}
=
O(u^2(3/4)^u).
\tag{CBR-R1}
\`\`\`

\`\`\`math
\neg\exists c>0:
\frac{\Delta(L)}{M_{u,z}}
\ge
c\frac{K(L)}u,
\quad
\neg\exists c>0:
\frac{\Delta(L)}{M_{u,z}}
\ge
c\frac{M(L)^2}{u^2}.
\`\`\`

*CBR-R1--CBR-R19 by unimodular boundary reconstruction, nested coarea,
positive repayment, zero-gap divisibility, unit-free complexity, exact span
contraction, CRT pinning, and closest-row arithmetic.*

### 5.9 Compressed Finite Records

\`\`\`math
\begin{aligned}
\mathrm{ER2{:}ER4}:&
\quad nr_{0.50}\in[18.30,25.55],
\\
\mathrm{ER10}:&
\quad
(n,u,B,C,|G|)
=(233,147,24,32,62),
\quad
(\operatorname{med}\theta_{\mathrm{sh}},\theta_A,
\operatorname{med}d_{\mathrm{sh},A})
=(0.813,0.369,0.444),
\\
\mathrm{ER9}:&
\quad
Q=X^{16}-X^{10}+X^6-X^5+1,
\quad
\mathcal M(Q)=1.90179579265795\ldots,
\quad
\mathcal M(Q(X^s))=\mathcal M(Q).
\end{aligned}
\`\`\`

\`\`\`math
\begin{aligned}
\mathrm{WU\!-\!E1}:&
\quad
N_{\mathrm{catalog}}=36,
\quad
N_{\theta_{\mathrm{lock}}<1}=19,
\\
&
\quad
N_{\mathrm{bridge},\,n\le18}=26{,}911,
\quad
(\operatorname{supp}L,M,\operatorname{supp}\widehat\kappa)
=(2,1,11),
\\
&
\quad
N_{\gcd(n,u)=1}=14{,}206,
\quad
(N_{\mathrm{signed}<\mathrm{unsigned}},
N_{=},N_{>})
=(8{,}413,2{,}331,3{,}462),
\\
\mathrm{WU\!-\!E2}:&
\quad
N_{\mathrm{primitive},\,n\le18}=26{,}787,
\quad
\min\max_j\operatorname{dist}(\upsilon_j,\mathbb Z_{\ge0})
=
\frac{128156}{255583}>\frac12,
\\
\mathrm{WU\!-\!E3}:&
\quad
N_{\mathrm{rows}}=26,
\quad
N_{\mathrm{cuts}}=130,
\quad
\Delta_u\in[-29{,}399,-146],
\quad
\max C_B=8,
\quad
\mathscr E(U;R)<\varepsilon,
\\
\mathrm{WU\!-\!E4}:&
\quad
N=9{,}548,
\qquad
\max C_B=12.
\end{aligned}
\`\`\`

\`\`\`math
\begin{aligned}
\mathrm{CBR\!-\!E1}:&
\quad
40\le n\le300,
\quad
(N,N_{\mathrm{R5}},N_{\mathrm{surv}},N_{K\le5},N_{M\le2},N_{D\mid\rho})
\\
&
\quad
=(142{,}770,84{,}828,57{,}942,0,2{,}623,0),
\\
\mathrm{CBR\!-\!E2}:&
\quad
40\le n\le300,
\quad
M\in\{1,2\},
\\
&
\quad
(N,N_{\mathrm{R5}},N_{\mathrm{R7}},N_{+},N_{\gcd>1},N_{\gcd=D})
\\
&
\quad
=(155{,}220,142{,}330,9{,}151,3{,}739,260,0),
\\
&
\quad
(N_{\mathrm{shared\ prime}},N_{\mathrm{single\ chord}},
N_{\mathrm{not\ single\ chord}})
=(265,113,152),
\\
\mathrm{PLC\!-\!E1}:&
\quad
n\le60,
\quad
N_{\mathrm{rows}}=141,
\quad
N_{\mathrm{caps}}=738{,}963,
\\
&
\quad
D\nmid R_2(Q_J),
\quad
D\nmid R_3(Q_J),
\quad
\exists p^e\parallel D:\ a_p<e\land b_p<e,
\\
&
\quad
(N_{\mathrm{pp}},N_{\mathrm{clean}},N_{\mathrm{hit}},
N_{\mathrm{switch}},N_{\mathrm{partial}})
=(2{,}064{,}674,2{,}023{,}198,41{,}403,73,0).
\end{aligned}
\`\`\`

\`\`\`math
\begin{aligned}
\mathrm{RT\!-\!E1}:&
\quad
N=5{,}874,
\quad
(\#R_{\min}^{-1}(0),\#R_{\min}^{-1}(1),\#R_{\min}^{-1}(2),
\#R_{\min}^{-1}(4),\#R_{\min}^{-1}(6))
=(5{,}852,17,2,2,1),
\\
\mathrm{RT\!-\!E2}:&
\quad
N=7{,}392,
\quad
(N_{\Sigma},N_c,N_{q\not\equiv\mathrm{const}},N_{q\equiv\mathrm{const}})
=(3{,}944,3{,}332,10,106),
\\
&
\quad
N_{\mathrm{heterogeneous\ closure}}=0,
\quad
\{c:q\not\equiv\mathrm{const}\}=\{-1,1\},
\quad
c\in4\mathbb Z,
\\
\mathrm{RT\!-\!E3}:&
\quad
(n_0,u_0,N)=(485,306,10{,}000),
\quad
(N_+,N_{\mathrm{coarse}},N_{\mathrm{emb}},N_{\mathrm{exact}},N_{\mathrm{pin}})
=(6{,}087,6{,}087,218{,}799,976,0),
\\
\mathrm{RT\!-\!E4}:&
\quad
(H,\ell,N,N_{\mathrm{collision}})
\in\{(1,26,944{,}784,0),(2,21,1{,}534{,}626,0)\},
\\
\mathrm{RT\!-\!E5}:&
\quad
(n_0,u_0,N_{\mathrm{bridge}},N_\chi,N_{|\chi^{-1}|>1},N_{\mathrm{decode}})
\\
&
\quad\in
\{(27,17,74{,}709,74{,}522,187,3{,}593),
(29,18,209{,}034,209{,}034,0,432),
\\
&
\qquad
(31,19,567{,}693,567{,}693,0,184),
(34,21,2{,}455{,}272,2{,}455{,}272,0,956)\},
\\
&
\quad
N_{\mathrm{primitive\ heterogeneous},\,2\le d\le13}=0,
\\
\mathrm{RT\!-\!E6}:&
\quad
(n_0,u_0)=(46,29),
\quad
\ell\in\{13,14,15\},
\quad
N_{\mathrm{paths}}=16{,}300{,}071,
\quad
N_{\bmod 4D_0\ \mathrm{collision}}=0.
\end{aligned}
\`\`\`

\`\`\`math
\mathcal R_{\mathrm{CTF}}
=
\{(5,3),(7,4),(8,5),(12,7),(13,8),
(18,11),(21,13),(23,14),(27,17),(29,18)\},
\`\`\`

\`\`\`math
\begin{aligned}
\mathrm{CTF\!-\!E1}:&
\quad
H\le11,
\quad
(N_L,N_{\mathrm{proper}},N_{\mathrm{proper}=0},N_{\mathrm{full}=0})
=(1{,}552{,}622,5{,}347{,}050,0,0),
\\
\mathrm{CTF\!-\!E2}:&
\quad
1\le x\le2{,}000{,}000,
\quad
1\le\ell\le16,
\quad
(N_{\mathrm{edge}},N_{\mathrm{cycle}})
=(777{,}777,0),
\\
\mathrm{CTF\!-\!E3}:&
\quad
1\le x\le2{,}000{,}000,
\quad
(N_{\mathrm{occ}},N_{(A,B,Q)},N_{\mathrm{edge}},N_{\mathrm{cycle}})
\\
&
\quad
=(2{,}390{,}970,1{,}080{,}226,1{,}031{,}982,0),
\\
\mathrm{CTF\!-\!E4}:&
\quad
(N_{(A,B)},N_{\mathrm{pair}},N_{\det>0},N_{r=1},N_{r=2})
=(24,576,475,0,0).
\end{aligned}
\`\`\`

\`\`\`math
\mathrm{CTF\!-\!N1}:
\quad
32\cdot155-27\cdot183=19,
\quad
8\cdot175-9\cdot155=5,
\quad
183\ge155\le175,
\`\`\`

\`\`\`math
(n,u)=(12,7),
\qquad
L_+=(0,0,0,1,0,1,0,0),
\qquad
L_-=(0,0,0,1,1,0,1,0),
\`\`\`

\`\`\`math
\mathrm{CTF\!-\!N1}
\centernot\Longrightarrow
\text{same-bridge adjacency},
\qquad
\mathrm{CTF\!-\!N1}
\centernot\Longrightarrow
\text{directed circuit}.
\`\`\`

*ER, WU-E, CBR-E, PLC-E, RT-E, CTF-E, and CTF-N1 by the displayed exact
finite domains, exact arithmetic, exhaustive enumeration where stated, and
the declared seeded samples only.*

## 6. Mathematical Disposition Ledger

```math
\begin{aligned}
\mathcal P_{\mathrm{proved}}
=\{&
\mathrm{RE\!-\!R1{:}R6},
\mathrm{RBN\!-\!R1{:}R12},
\mathrm{WU\!-\!R1{:}R20},
\mathrm{SP\!-\!R1{:}R37},
\mathrm{CBR\!-\!R2{:}R19},\\
&
\mathrm{RT\!-\!R1{:}R10},
\mathrm{RT\!-\!R12{:}R15},
\mathrm{CTF\!-\!R1{:}R4}
\},
\\[1mm]
\mathcal P_{\mathrm{finite}}
=\{&
\mathrm{SP\!-\!R29},
\mathrm{RT\!-\!R11},
\mathrm{PLC\!-\!E1},
\mathrm{RT\!-\!E1{:}E6},
\mathrm{CTF\!-\!E1{:}E4}
\},
\\[1mm]
\mathcal P_{\mathrm{false}}
=\{&
\mathrm{CBR\!-\!R1},
\mathrm{CBR\!-\!C2},
\mathrm{SP\!-\!N1},
\mathrm{CTF\!-\!N1}
\}.
\end{aligned}
```

```math
\begin{aligned}
\mathcal M_{\mathrm{excluded}}
=\{&
L=0,\\
|\operatorname{supp}L|=1,\\
\operatorname{rank}_{\mathrm K}(L)=1,\\
\operatorname{rank}_{\mathrm K}(L)=2,\\
&
\text{height-two noncoprime rows below RT-R13.8},\
\text{positive lifts below RT-R13.11},\\
&
\text{constant-seam carries }c\notin4\mathbb Z,\
\text{heterogeneous seams with }
\operatorname{osc}(\delta)<4(\mathsf U+\mathsf V)
\},
\\[1mm]
\mathcal M_{\mathrm{not\ sufficient}}
=\{&
\text{unconstrained direct loss},\
\text{Green-response sign alone},\
\text{terminal floor alone},\\
&
\text{Mahler measure alone},\
\text{cyclotomic factor degree alone},\
\text{fixed-radius span pins},\\
&
\text{coarse transported motifs},\
\text{common-suffix collision volume},\
\text{freely mixed adjacent-minimum descent},\\
&
\text{legality or nested-cap geometry without }[v^{\mathrm{temp}}(L)]=0
\}.
\end{aligned}
```

```math
\begin{aligned}
\mathcal M_{\mathrm{open}}
=\{&
\mathrm{CTF\!-\!C1},\
\mathrm{CTF\!-\!C2},\
\mathrm{RT\!-\!R15.5},\\
&
\exists R=R(n_0,u_0,H)
\text{ or }R=R(H)
\text{ closing RT-R10},\\
&
\text{coprime }M(L)\ge3
\text{ sign-changing boundary work},\\
&
\text{coprime }M(L)\le2
\text{ pin-perfect or zero-cost circuits},\\
&
\text{noncoprime lifted-cylinder cycles surviving RT-R13},\\
&
\text{full-modulus noncoprime cyclotomic closure},\\
&
\text{legal conformal generation in the finite-exponent relation lattice}
\}.
\end{aligned}
```

The finite wall data satisfy

```math
\begin{aligned}
\mathrm{CTF\!-\!E1}:&
\quad
\#\{\text{proper cap zeros}\}
=
\#\{\text{full obstruction zeros}\}
=0,
\\
\mathrm{CTF\!-\!E2{:}E3}:&
\quad
\#\{\text{bounded positive circuits}\}=0,
\\
\mathrm{CTF\!-\!E4}:&
\quad
\#\{\text{state-unbounded circuits of rank }\le2\}=0,
\\
\mathrm{CTF\!-\!N1}:&
\quad
\#\{\text{freely mixed adjacent-minimum witnesses}\}>0.
\end{aligned}
```

Hence the present non-theorem heuristic is

```math
[\mathrm H]\qquad
\mathcal C_0
\subseteq
\mathcal C_1
\subseteq
\cdots
\subseteq
\mathcal C_r,
\qquad
\mathcal C_0=\varnothing
\quad\text{frequently precedes testing of the intended closure map on }
\mathcal C_r.
\tag{Wall Effect}
```

No implication from the Wall Effect to any unbounded theorem is asserted.
