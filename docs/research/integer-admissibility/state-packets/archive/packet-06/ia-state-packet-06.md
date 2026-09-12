# Integer Admissibility — State Packet 06

Status: task-neutral standalone canonical state packet
Current through: 2026-07-27

```math
[\mathrm P]=\text{proved},
\quad
[\mathrm I]=\text{imported proved},
\quad
[\mathrm{CAP}]=\text{computer-assisted proved},
\quad
[\mathrm C]=\text{conditional proved},
\quad
[\mathrm E]=\text{finite empirical},
\quad
[\mathrm O]=\text{open},
\quad
[\mathrm N]=\text{false or insufficient mechanism},
\quad
[\mathrm H]=\text{heuristic}.
```

Result-code prefixes retain provenance while the statements themselves remain
standalone: IA means **integer admissibility**, CTF **cap-tower first return**,
CBR **central bridge**, CRF **constrained word--$\rho$ families**, SP
**selector phase**, WU **wall unification**, PLC **prime-local coordination**,
RT **resonant transfer**, and WFE **word-floor exclusion**. A code used only
in a historical disposition is a source identifier, not an unstated packet
premise.

## 1. Canonical Row, Bridge, And Sheet Coordinates

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

```math
\lambda_3:=\log_2 3,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\bar\varepsilon_{n,u}:=\frac{\varepsilon_{n,u}}u,
\qquad
\Lambda_{n,u}:=2^{\varepsilon_{n,u}}=\frac{2^n}{3^u}.
```

```math
d=\gcd(n,u)=\gcd(z,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
```

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_{\mathrm{red}}=\mathsf U-\mathsf V,
```

```math
D_{\mathrm{cof}}
=
\frac{D}{D_{\mathrm{red}}}
=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}.
```

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

Temporal indices are cyclic modulo $u$. A **maximum-rooted legal bridge** is
an endpoint-displayed height array

```math
L=(L_t)_{t\in\mathbb Z/u\mathbb Z},
\qquad
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t.
```

Its temporal zero-gap word and odd-phase physical positions are

```math
g_t:=a_t+L_t-L_{t+1}\ge0,
\qquad
j_t:=t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t,
\qquad
j_{t+1}-j_t=g_t+1.
```

```math
\operatorname{ht}(L):=\max_tL_t,
\qquad
w(L):=(1\,0^{g_0})(1\,0^{g_1})\cdots(1\,0^{g_{u-1}}).
```

```math
T_0(x):=\frac x2,
\qquad
T_1(x):=\frac{3x+1}{2},
```

```math
T_{w_{n-1}}\circ\cdots\circ T_{w_0}(x)
=
\frac{3^ux+\rho(w)}{2^n},
\qquad
\rho(L):=\rho(w(L)),
\qquad
\rho_j(w):=\rho(w^{(j)}).
```

For a rooted binary block $W$ of length $N$, $\operatorname{ent}(W)$ is the
unique least residue in $[0,2^N)$ whose first $N$ accelerated parities are
$W$, and

```math
\operatorname{end}(W):=T_W(\operatorname{ent}(W)).
```

For a cyclic row word, let $R_j:=\operatorname{ent}(w^{(j)})$ be this
least-cylinder entrance at physical phase $j$, let

```math
X_j:=\frac{\rho_j(w)}D,
\qquad
\upsilon_j:=\frac{X_j-R_j}{2^n},
```

and define the canonical physical carry $\kappa_j$ by

```math
R_{j+1}=T_{w_j}(R_j)+\kappa_j2^{n-1}.
```

A bridge is **integer-admissible** when $D\mid\rho(L)$. A cyclic word is
**least-period** or **primitive** when it is not a proper power of a shorter
cyclic word. These terms apply to a bridge through its reconstructed word
$w(L)$.

```math
\left(\mathsf A_a^{\mathrm{br}}x\right)_t
:=
2^{a_t+1}x_{t+1}-3x_t,
\qquad
\left(\mathsf A_{\mathbf g}^{\mathrm{odd}}x\right)_t
:=
2^{g_t+1}x_{t+1}-3x_t.
```

```math
\operatorname{Char}_a(q)
:=
\sum_{j=0}^{u-1}
\left(\prod_{i=0}^{j-1}2^{a_i+1}\right)
3^{u-1-j}q_j,
\qquad
[q]:=q+\mathsf A_a^{\mathrm{br}}\mathbb Z^u.
```

```math
\gcd(n,u)=1,\quad 0<z<u
\Longrightarrow
\left[
\pi(r)z\equiv r\pmod u,
\qquad
L_r^{\mathrm K}:=L_{\pi(r)},
\qquad
\operatorname{plat}_{\mathrm K}(L)
:=
1+\#\{1\le r<u:L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\}.
\right]
```

```math
(\partial^{\mathrm K}v)(X)
:=
(2v_0-v_{u-1})
+
\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r},
```

```math
v_r(L):=2^{\operatorname{ht}(L)-L_r^{\mathrm K}},
\qquad
Q_L^{\mathrm K}:=\partial^{\mathrm K}v(L).
```

```math
\omega_t
:=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
\rho_{\mathrm{mech}}(n,u)
:=
\sum_{t=0}^{u-1}\omega_t,
\qquad
m_{\mathrm{mech}}(n,u)
:=
\frac{\rho_{\mathrm{mech}}(n,u)}D.
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\sum_{t=0}^{u-1}
\omega_t
\left(1-2^{-L_t}\right).
```

```math
L^{[s]}=(L_t^{[s]})_{0\le t\le u_0},
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0,
\qquad
s\in\mathbb Z/d\mathbb Z.
```

Each $L^{[s]}$ is a maximum-rooted legal reduced bridge on $(n_0,u_0)$;
cyclic operators and sums use its restriction to $0\le t<u_0$. Define

```math
\begin{gathered}
w^{[s]}:=w(L^{[s]}),\\
\operatorname{ent}_s
:=
\operatorname{ent}(w^{[s]}),
\qquad
\operatorname{end}_s
:=
\operatorname{end}(w^{[s]}).
\end{gathered}
```

For a reduced-block tuple, its integral defect vector is the reduced
rooted-loss vector

```math
\delta_s
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]};n_0,u_0),
\qquad
\boldsymbol\delta=(\delta_s)_{s\in\mathbb Z/d\mathbb Z}.
```

```math
cu_0+kz_0=1,
\qquad
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]\big/(S^d-1,\ Y^{u_0}-2S^k),
\qquad
f_d:=2S^cY^{z_0}-3,
\qquad
\mathsf A_{f_d}^{\mathrm{ring}}:=m_{f_d}.
```

```math
\Theta(\boldsymbol\delta)
:=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}\delta_s.
```

## 2. IA-R1 — Cyclic Transfer And Obstruction

```math
A_iy_{i+1}-B_iy_i=q_i,
\qquad
i\pmod m,
```

Here $C:\mathbb Z^m\to\mathbb Z^m$ is the cyclic transfer matrix
$(Cy)_i=A_iy_{i+1}-B_iy_i$, and

```math
A:=\prod_{i=0}^{m-1}A_i,
\qquad
B:=\prod_{i=0}^{m-1}B_i.
```

Assume $m\ge1$, every $A_i$ is a nonnegative power of $2$, every $B_i$ is a
nonnegative power of $3$, and $A\ne B$.

```math
A_I:=\prod_{i=r}^{s-1}A_i,
\qquad
B_I:=\prod_{i=r}^{s-1}B_i,
\qquad
I=[r,s),
```

```math
\Theta_I(q)
:=
\sum_{j=r}^{s-1}
\left(\prod_{i=r}^{j-1}A_i\right)
\left(\prod_{i=j+1}^{s-1}B_i\right)q_j.
```

```math
[\mathrm P]\qquad
A_Iy_s-B_Iy_r
=
\Theta_I(q).
\tag{IA-R1.2}
```

```math
[\mathrm P]\qquad
\det C=(-1)^{m-1}(A-B),
\qquad
\operatorname{SNF}(C)
=
\operatorname{diag}(1,\ldots,1,|A-B|).
\tag{IA-R1.3}
```

Here $\operatorname{SNF}$ denotes Smith normal form.

```math
[\mathrm P]\qquad
\mathscr K_d/(f_d)
\cong
\mathbb Z/D\mathbb Z,
\qquad
\operatorname{SNF}
\left(
\mathsf A_{f_d}^{\mathrm{ring}}
\right)
=
\operatorname{diag}(1,\ldots,1,D).
\tag{IA-R1.5}
```

*IA-R1.2, IA-R1.3, IA-R1.5 by exact interval cancellation, complementary-arc elimination, cyclic Smith reduction, and the unimodular temporal-to-sheet transform.*

## 3. IA-R2 — Legal Transfer, Boundary, And Green Geometry

```math
M:=\operatorname{ht}(L),
\qquad
\mathsf G_a^{\mathrm{br}}
:=
(\mathsf A_a^{\mathrm{br}})^{-1},
\qquad
\alpha:=\mathsf G_a^{\mathrm{br}}\mathbf1,
\qquad
y:=\mathsf G_a^{\mathrm{br}}2^{-L}.
```

```math
[\mathrm P]\qquad
\mathsf A_{\mathbf g}^{\mathrm{odd}}
\operatorname{diag}(2^L)
=
\operatorname{diag}(2^L)
\mathsf A_a^{\mathrm{br}}.
\tag{IA-R2.1}
```

```math
[\mathrm P]\qquad
\mathsf A_a^{\mathrm{br}}(\alpha-y)
=
\mathbf1-2^{-L},
\qquad
\alpha-y
=
\sum_{h=1}^M
2^{-h}
\mathsf G_a^{\mathrm{br}}
\mathbf1_{\{L\ge h\}}.
\tag{IA-R2.2}
```

*IA-R2.1, IA-R2.2 by integral zero-gap elimination, diagonal bridge conjugacy, and Green inversion of the exact layer-cake source.*

```math
J_h:=\{r:L_r^{\mathrm K}\ge h\},
\qquad
1\le h\le M.
```

```math
[\mathrm P]\qquad
\gcd(n,u)=1,\quad
0<z<u,\quad
L\ne0,\quad
L\text{ legal}
\Longrightarrow
Q_L^{\mathrm K}
=
2^M
-
\sum_{h=1}^M
2^{M-h}
\partial^{\mathrm K}\mathbf1_{J_h},
\qquad
M\le\operatorname{plat}_{\mathrm K}(L)-2.
\tag{IA-R2.27}
```

```math
\operatorname{wt}_\omega(J)
:=
\sum_{r\in J}\omega_{\pi(r)}.
```

```math
|\partial_zJ|
:=
\sum_{r\in\mathbb Z/u\mathbb Z}
\left|\mathbf1_J(r)-\mathbf1_J(r-z)\right|,
\qquad
\operatorname{rise}(L)
:=
\sum_t\max\{0,L_{t+1}-L_t\}.
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=
\sum_{h=1}^M
2^{-h}\operatorname{wt}_\omega(J_h),
\qquad
\sum_{h=1}^M|\partial_zJ_h|
=
2\operatorname{rise}(L)
\le2z.
```

*By IA-R2.27: legal layer decomposition, no-cancellation boundary coarea, weighted summation by parts, and the temporal interpretation of Knight shift by $z$.*

## 4. IA-R3 — Integral Repayment And Noncoprime Sheets

```math
[\mathrm P]\qquad
0
\longrightarrow
\mathbb Z/D_{\mathrm{cof}}\mathbb Z
\longrightarrow
\mathbb Z/D\mathbb Z
\longrightarrow
\mathbb Z/D_{\mathrm{red}}\mathbb Z
\longrightarrow0,
\tag{IA-R3.4}
```

```math
[\mathrm P]\qquad
\left(
0\to
\mathbb Z/D_{\mathrm{cof}}\mathbb Z
\to
\mathbb Z/D\mathbb Z
\to
\mathbb Z/D_{\mathrm{red}}\mathbb Z
\to0
\right)
\text{ splits}
\Longleftrightarrow
\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
=
\gcd(D_{\mathrm{red}},d)
=1.
\tag{IA-R3.5}
```

*IA-R3.4, IA-R3.5 by inner–outer repayment factorization, augmentation of the sheet circuit, and exact cyclic cokernel orders.*

```math
[\mathrm P]\qquad
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
\Longleftrightarrow
\exists\,
q\in\mathbb Z,\ \mathbf r\in\mathbb Z^d:
\boldsymbol\delta
=
q\mathbf1
+
\mathsf A_d^{\mathrm{out}}\mathbf r,
\qquad
(\mathsf A_d^{\mathrm{out}}\mathbf r)_s
=
\mathsf U r_{s+1}-\mathsf V r_s.
\tag{IA-R3.8}
```

```math
\mathbf c^{\mathrm{sh}}
:=\nabla\mathbf r,
\qquad
c_s^{\mathrm{sh}}:=r_{s+1}-r_s
\quad(s\bmod d).
```

```math
\operatorname{osc}(\boldsymbol\delta)
:=
\max_s\delta_s-\min_s\delta_s.
```

```math
[\mathrm P]\qquad
\left\langle
\boldsymbol\delta,\mathbf c^{\mathrm{sh}}
\right\rangle
=
\frac{\mathsf U+\mathsf V}{2}
\left\|
\mathbf c^{\mathrm{sh}}
\right\|_2^2.
\tag{IA-R3.9}
```

*IA-R3.8, IA-R3.9 by solving the integral outer-sheet recurrence and cyclic expansion of its potential work.*

### IA-R3 — Lifted Cylinders And Quantized Closure

In IA-R3.18--IA-R3.28 assume $d>1$ and use a cyclic tuple of the
maximum-rooted legal reduced blocks defined above. Call the tuple
**cofactor-closed** when
$D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)$, and **fully glued** when a
common lift gauge gives
$\widehat H_s=\widehat R_{s+1}$ for every $s$.

```math
\widehat R_s=\operatorname{ent}_s+\mathsf U k_s,
\qquad
\widehat H_s=\operatorname{end}_s+\mathsf V k_s.
```

```math
[\mathrm P]\qquad
\left(
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
\right)
\Longleftrightarrow
\exists\,(\mathbf k,a)\in\mathbb Z^d\times\mathbb Z:
\widehat H_s-\widehat R_{s+1}=a
\quad(s\bmod d).
\tag{IA-R3.18}
```

```math
[\mathrm P]\qquad
\left.
\begin{gathered}
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta),\\
\widehat H_s-\widehat R_{s+1}=a
\quad(s\bmod d)
\end{gathered}
\right\}
\Longrightarrow
\left(
\text{full integral obstruction}=0
\Longleftrightarrow
a\equiv0\pmod{D_{\mathrm{red}}}
\right).
\tag{IA-R3.19}
```

*IA-R3.18, IA-R3.19 by translating the integral sheet potential into lifted-cylinder coordinates and quotienting the common lift gauge.*

```math
[\mathrm P]\qquad
z_0<u_0,
\quad
L^{[s]}\text{ maximum-rooted and legal for every }s
\Longrightarrow
\operatorname{ent}_s\equiv3\pmod4,
\qquad
\widehat R_s-\widehat R_{s+1}\in4\mathbb Z.
\tag{IA-R3.20}
```

```math
[\mathrm P]\qquad
z_0<u_0,
\quad
\text{the reduced-block tuple is cofactor-closed}
\Longrightarrow
\left[
\left(
L^{[0]}=\cdots=L^{[d-1]}
\ \land\
w=(w^{[0]})^d
\right)
\ \lor\
\operatorname{osc}(\boldsymbol\delta)
\ge4(\mathsf U+\mathsf V)
\right].
\tag{IA-R3.21}
```

*IA-R3.20, IA-R3.21 by the legal initial-cylinder residue, four-divisibility of sheet carries, quantized sheet work, and cylinder uniqueness in the zero-carry case.*

```math
\omega_t^{(0)}
:=
2^{t+\lfloor tz_0/u_0\rfloor}3^{u_0-1-t},
\qquad
B_H^{\mathrm{leg}}
:=
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}
\left(
1-
2^{-\min\{H,\lfloor tz_0/u_0\rfloor\}}
\right).
```

```math
[\mathrm P]\qquad
B_H^{\mathrm{leg}}
<
4(\mathsf U+\mathsf V)
\Longrightarrow
\nexists\,L:
\left[
\begin{gathered}
\gcd(n,u)>1,\quad
L\ne0,\quad L\text{ maximum-rooted and legal},\quad
\operatorname{ht}(L)\le H,\\
D\mid\rho(L),\quad
w(L)\text{ least-period}
\end{gathered}
\right].
\tag{IA-R3.23}
```

*By IA-R3.23: coordinatewise maximal legal bridge, exact mechanical loss, and the four-quantum alternative.*

```math
[\mathrm P]\qquad
\widehat H_s=\widehat R_{s+1},
\quad
k_s\ge0
\Longrightarrow
\max_s k_s
\le
\left\lfloor
\frac{\mathsf V-1}{D_{\mathrm{red}}}
\right\rfloor,
\qquad
\widehat R_s
<
\frac{\mathsf U^2}{D_{\mathrm{red}}}.
\tag{IA-R3.24}
```

The next statement is conditional on the imported computer-assisted theorem
that every positive integer below $2^{71}$ reaches the trivial cycle.

```math
[\mathrm C]\qquad
\frac{\mathsf U^2}{D_{\mathrm{red}}}
\le2^{71}
\Longrightarrow
\text{no nontrivial positive cycle on the reduced row}.
\tag{IA-R3.25}
```

*IA-R3.24, IA-R3.25 by a maximal-lift seam estimate and the imported verified positive basin.*

```math
[\mathrm P]\qquad
\text{the reduced-block tuple is fully glued}
\Longrightarrow
\operatorname{end}_s+\mathsf V k_s
=
\operatorname{ent}_{s+1}+\mathsf U k_{s+1},
\qquad
k_{s+1}
=
\left\lfloor
\frac{\operatorname{end}_s+\mathsf V k_s}{\mathsf U}
\right\rfloor.
\tag{IA-R3.28}
```

*By IA-R3.28: Euclidean division, the positive lift ceiling, and parity-cylinder uniqueness.*

### IA-R3.42 — Positive Top-Layer Peel

```math
(\mathsf A_a^{\mathrm{br}}U)_t
=
2^{a_t+1}U_{t+1}-3U_t
=
d_t,
\qquad
d_t=2^{M-L_t},
```

```math
J:=\{t:L_t=M\},
\qquad
e_t:=\mathbf1_J(t),
\qquad
U_t':=\frac{U_t-e_t}{2}.
```

```math
L_t^-:=\min\{L_t,M-1\},
\qquad
d_t^-:=2^{M-1-L_t^-},
```

```math
[\mathrm P]\qquad
(\mathsf A_a^{\mathrm{br}}U')_t
=
d_t^-+b_t^J,
\qquad
b_t^J
=
e_t-2^{a_t}e_{t+1}
\in\{-2,-1,0,1\}.
\tag{IA-R3.42}
```

*By IA-R3.42: the exact dyadic valuations of positive dense repayment and
direct substitution after removing its top binary digit.*

## 5. IA-R4 — Positive Circuits And Interval Exclusion

Fix $m\ge1$, positive integers $A_i,B_i$, and integral
$\delta_i$, with indices cyclic modulo $m$.

```math
A_it_i-B_it_{i+1}=\delta_i,
\qquad
t_i\in\mathbb Z_{\ge0},
```

```math
\Theta_I(\boldsymbol\delta)
:=
\sum_{j=r}^{s-1}
\delta_j
\left(\prod_{h=r}^{j-1}B_h\right)
\left(\prod_{h=j+1}^{s-1}A_h\right),
\qquad
I=[r,s).
```

```math
[\mathrm P]\qquad
A_It_r-B_It_s
=
\Theta_I(\boldsymbol\delta).
\tag{IA-R4.14}
```

```math
b\ge1,
\qquad
\ell_i^{[b]}
:=
\max\left(
\{0\}
\cup
\left\{
\left\lceil\frac{\Theta_I(\boldsymbol\delta)}{A_I}\right\rceil:
|I|\le b,\ I=[i,s),\ \Theta_I>0
\right\}
\cup
\left\{
\left\lceil\frac{-\Theta_I(\boldsymbol\delta)}{B_I}\right\rceil:
|I|\le b,\ I=[r,i),\ \Theta_I<0
\right\}
\right).
```

```math
[\mathrm P]\qquad
\operatorname{gap}_0+\sum_i\operatorname{wt}_it_i=0,
\quad
\operatorname{wt}_i>0
\Longrightarrow
\left[
\operatorname{gap}_0
+
\sum_i\operatorname{wt}_i\ell_i^{[b]}
>0
\Longrightarrow
\nexists\,\mathbf t\in\mathbb Z_{\ge0}^m
\right].
\tag{IA-R4.16}
```

*IA-R4.14, IA-R4.16 by exact interval contraction, endpoint nonnegativity, simultaneous coordinatewise hull, and the positive weighted budget.*

## 6. IA-R5 — Coprime Low-Height Branch

```math
[\mathrm P]\qquad
\gcd(n,u)=1,
\quad
0<z<u,
\quad
L\ne0,
\quad
\operatorname{ht}(L)\le2,
\quad
D\mid\rho(L),
\quad
w(L)\text{ least-period}
\Longrightarrow
0<\varepsilon_{n,u}:=n-u\log_2 3<1,
\qquad
n=\lceil u\log_2 3\rceil.
\tag{IA-R5.9}
```

*By IA-R5.9: positive low-height repayment, the exact span-area budget, the height-one torus estimate, and the height-two area–pin incidence contradiction.*

For a nonempty segment $I$ of consecutive contracted edges, let $n(I)$ and
$\ell(I)$ be its summed physical and odd-step lengths, and define its integral
source by

```math
2^{n(I)}y_{\mathrm{in}}
-
3^{\ell(I)}y_{\mathrm{out}}
=
\operatorname{source}(I).
```

The segment is **neutral** exactly when $\operatorname{source}(I)=0$.

```math
[\mathrm P]\qquad
\text{a positive integral contracted height-two system},
\quad
\operatorname{ht}(L)=2,
\quad
I\text{ neutral with two internal sources}
\Longrightarrow
\left(
n(I),\ell(I),q_{\mathrm{first}},q_{\mathrm{last}}
\right)
=
(1,1,3,-2)
\quad\text{or}\quad
(1,1,-3,2).
\tag{IA-R5.15f}
```

*By IA-R5.15f: exact segment elimination, endpoint divisibility, the low-height source alphabet, and unique factorization.*

## 7. IA-R6--IA-R8 — Arithmetic, Floor, And Complexity

### IA-R6

```math
\gcd(n,u)=1,
\qquad
q_{\mathrm K}u-k_{\mathrm K}n=1,
\qquad
\gamma:=2^{q_{\mathrm K}}3^{-k_{\mathrm K}}\pmod D.
```

```math
1\le k<u,
\qquad
u_k^{\mathrm{ch}}
:=[kz^{-1}]_u
\in\{1,\ldots,u-1\},
\qquad
n_k^{\mathrm{ch}}
:=\frac{nu_k^{\mathrm{ch}}-k}{u},
\qquad
D_k^{\mathrm{ch}}
:=2^{n_k^{\mathrm{ch}}}-3^{u_k^{\mathrm{ch}}},
```

```math
[\mathrm P]\qquad
1-\gamma^k
\equiv
2^{-n_k^{\mathrm{ch}}}D_k^{\mathrm{ch}}
\pmod D,
\tag{IA-R6.2}
```

```math
[\mathrm P]\qquad
\gcd(D,D_k^{\mathrm{ch}})
\mid
\gcd(2^k-1,3^k-1).
\tag{IA-R6.4}
```

### IA-R7

```math
m_{\mathrm{mech}}(n,u)
=
\max_{\substack{w\in\{0,1\}^n\\\sum_jw_j=u}}
\min_{0\le j<n}\frac{\rho_j(w)}D,
\qquad
u_{\mathrm{top}}(n)
:=
\left\lfloor\frac n{\lambda_3}\right\rfloor.
```

```math
[\mathrm P]\qquad
1\le u'<u\le u_{\mathrm{top}}(n)
\Longrightarrow
m_{\mathrm{mech}}(n,u')
<
m_{\mathrm{mech}}(n,u).
\tag{IA-R7.0}
```

```math
[\mathrm P]\qquad
D>0,
\quad
\frac32<\frac nu<2
\Longrightarrow
m_{\mathrm{mech}}(n,u)
\le
\frac1{3(2^{\bar\varepsilon_{n,u}}-1)}.
\tag{IA-R7.1}
```

```math
[\mathrm{CAP}]\qquad
n_{\mathrm{cert}}=114{,}208{,}327{,}603,
\qquad
2\le n\le n_{\mathrm{cert}}
\Longrightarrow
m_{\mathrm{mech}}
\left(n,u_{\mathrm{top}}(n)\right)
<2^{71}.
\tag{IA-R7.3}
```

By IA-R7.0, on the same finite length domain,

```math
1\le u\le u_{\mathrm{top}}(n)
\Longrightarrow
m_{\mathrm{mech}}(n,u)<2^{71}.
```

### IA-R8

```math
[\mathrm P]\qquad
\begin{gathered}
\text{along every sequence with }u\to\infty\text{ satisfying}\\
\gcd(n,u)=1,\quad
D>0,\quad 0<z<u,\quad
L\ne0,\quad
L\text{ legal},\\
D\mid\rho(L),\quad
w(L)\text{ least-period},\quad
K:=\operatorname{plat}_{\mathrm K}(L),\\
M:=\operatorname{ht}(L),\quad
H_Q:=\|Q_L^{\mathrm K}\|_\infty
\end{gathered}
\Longrightarrow
\left\{
\begin{aligned}
K(\log H_Q+\log u)&=\Omega(u),\\
K(M+\log u)&=\Omega(u).
\end{aligned}
\right.
\tag{IA-R8.0d}
```

```math
[\mathrm P]\qquad
M=1
\quad\text{along such a sequence}
\Longrightarrow
K=\Omega\!\left(\frac{u}{\log u}\right).
\tag{IA-R8.0e}
```

```math
J=\{1,3\},
\qquad
L_{J,t}:=\mathbf1_J(tz\bmod u),
\qquad
Q_J^{\mathrm K}(X)
=X^4-X^3+X^2-X+1
=\Phi_{10}(X).
```

```math
[\mathrm P]\qquad
\gcd(n,u)=1,
\quad
D>0,
\quad
0<z<u,
\quad
J=\{1,3\}\text{ legal}
\Longrightarrow
D\nmid\rho(L_J).
\tag{IA-R8.4c}
```

*IA-R6.2, IA-R6.4, IA-R7.0, IA-R7.1, IA-R7.3, IA-R8.0d, IA-R8.0e, and
IA-R8.4c by exact chord/resultant arithmetic, direct row-floor certificates,
unit-free boundary complexity, and exact cyclotomic two-cap exclusion under
their displayed family hypotheses.*

## 8. IA-R9 With Retained IA-R2.43 Companion

The following is an imported theorem whose premise uses the imported
computer-assisted verification through $2^{71}$.

```math
[\mathrm I]\qquad
\text{nontrivial positive integer cycle}
\Longrightarrow
u>1.375\cdot10^{11},
\qquad
n>2.179\cdot10^{11}.
\tag{IA-R9.0}
```

*By IA-R9.0: Hercher's exact odd-member theorem under the verified-convergence premise, Bařina's published verification through $2^{71}$, and $D>0$.*

```math
[\mathrm P]\qquad
\text{nontrivial positive integer cycle},
\quad
n\ge505
\Longrightarrow
0<X_j=R_j<2^n,
\qquad
\upsilon_j=0,
\qquad
\kappa_j=0
\quad
\text{for every physical phase }j.
\tag{IA-R2.43}
```

*By IA-R2.43: the canonical low-entry bound, uniform branch growth, parity-cylinder uniqueness below $2^n$, and the exact physical lift recurrence.*

## 9. Canonical Open Boundary

Under IA-R3.42, write $\mathbf d=(d_t)_t$ and
$\mathbf d^-=(d_t^-)_t$. Then $U\in\mathbb Z_{>0}^u$ satisfies
$\mathsf A_a^{\mathrm{br}}U=\mathbf d$, while the exact top peel
$U'=(U-\mathbf1_J)/2\in\mathbb Z_{\ge0}^u$ satisfies
$\mathsf A_a^{\mathrm{br}}U'=\mathbf d^-+b^J$. The open absorption
interface is:

```math
[\mathrm O]\qquad
\mathsf A_a^{\mathrm{br}}U'=\mathbf d^-+b^J
\Longrightarrow
\begin{cases}
\text{the debt-bearing system is excluded by an exact}\\
\text{interval-transfer inequality, or}\\
\exists\,\widetilde U\in\mathbb Z_{>0}^u:
\mathsf A_a^{\mathrm{br}}\widetilde U=\mathbf d^- .
\end{cases}
```

IA-R3.42 proves neither alternative universally.

For IA-R3.28, a state is the fully glued pair $(L^{[s]},k_s)$ and the next
state is the unique legal reduced block and lift satisfying its deterministic
entrance-residue update. The open finite-map rigidity claim is:

```math
[\mathrm O]\qquad
\text{every directed cycle of the IA-R3.28 legal finite partial map}
\Longrightarrow
\text{a constant-block proper power}.
```

With neutrality as defined before IA-R5.15f, the remaining open problem is:

```math
[\mathrm O]\qquad
\text{the classification of }
\left\{
I:
\begin{array}{l}
I\text{ is a nonempty proper segment of a positive integral}\\
\text{height-two contracted system, and }
\operatorname{source}(I)=0
\end{array}
\right\}
\text{ is open.}
```

## 10. CTF-R1--CTF-R4 — Cap-Tower First Return

```math
D=2^n-3^u>0,
\qquad
\gcd(n,u)=1,
```

Let $L$ be a canonically maximum-rooted legal temporal bridge in the shared
sense of Section 1, with

```math
\min_tL_t=0,
\qquad
H=\operatorname{ht}(L),
\qquad
v_t^{\mathrm{temp}}(L)=2^{H-L_t},
```

```math
\mathsf A_a^{\mathrm{br}}\eta=v^{\mathrm{temp}}(L),
\qquad
\eta_t>0,
\qquad
\nu_2(\eta_t)=H-L_t.
```

```math
\operatorname{Char}_a(\mathsf A_a^{\mathrm{br}}x)=Dx_0,
\qquad
q\in\mathsf A_a^{\mathrm{br}}\mathbb Z^u
\iff
D\mid\operatorname{Char}_a(q).
```

Throughout the CTF family, $[q]$ denotes the cokernel class declared in
Section 1; it is not a scalar least-residue bracket.

```math
\operatorname{Cap}_k(L)
=
\sum_{r=0}^k2^r\mathbf1_{\{H-L=r\}}
=
v^{\mathrm{temp}}(L)\mathbf1_{\{H-L\le k\}}.
```

```math
e^{(h)}=\mathbf1_{\{L\ge h\}},
\qquad
s^{(h)}=v^{\mathrm{temp}}(L)e^{(h)},
\qquad
\widetilde L=L-e^{(h)},
\qquad
1\le h\le H.
```

$\widetilde L$ is legal and has height $H-1$.

```math
v^{\mathrm{temp}}(\widetilde L)
=
\frac{v^{\mathrm{temp}}(L)+s^{(h)}}2,
```

```math
[\mathrm P]\qquad
\begin{aligned}
D\mid\operatorname{Char}_a(s^{(h)})
&\iff
\xi^{(h)}
:=(\mathsf A_a^{\mathrm{br}})^{-1}s^{(h)}
\in\mathbb Z^u
\\
&\iff
\left[
\widetilde\eta
:=\frac{\eta+\xi^{(h)}}2
\in\mathbb Z_{>0}^u,\quad
\mathsf A_a^{\mathrm{br}}\widetilde\eta
=v^{\mathrm{temp}}(\widetilde L)
\right].
\end{aligned}
\tag{CTF-R1}
```

```math
0<\xi^{(h)}<\eta,
\qquad
0<\widetilde\eta<\eta,
\qquad
\nu_2(\widetilde\eta_t)=H-1-\widetilde L_t.
```

For CTF-R1a, a **primitive nontrivial admissible object** means a nonzero
maximum-rooted legal bridge $K$ with $D\mid\rho(K)$ and primitive
reconstructed word $w(K)$; the established height-zero branch is excluded.

```math
[\mathrm P]\qquad
L\in
\underset{
\substack{
K\text{ primitive, nontrivial, admissible}\\
\text{on fixed coprime }(n,u)\ne(2,1)
}
}{\operatorname{argmin}}
\operatorname{ht}(K)
\Longrightarrow
D\nmid
\operatorname{Char}_a(\operatorname{Cap}_k(L))
\qquad(0\le k<H).
\tag{CTF-R1a}
```

In CTF-R1b, $\operatorname{Cap}_{B-1}(L)$ means the full source
$v^{\mathrm{temp}}(L)$ when $B-1\ge H$.

```math
[\mathrm P]\qquad
B\ge1
\Longrightarrow
\eta
\equiv
(\mathsf A_a^{\mathrm{br}})^{-1}
\operatorname{Cap}_{B-1}(L)
\pmod{2^B}.
\tag{CTF-R1b}
```

```math
e^{\mathrm{top}}
:=\mathbf1_{\{L=H\}},
\qquad
\xi^{\mathrm{top}}
:=(\mathsf A_a^{\mathrm{br}})^{-1}e^{\mathrm{top}},
```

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

```math
(\mathsf A_a^{\mathrm{br}})^{-1}v^-
=
\frac{\eta+\xi^{\mathrm{top}}}{2}>0.
```

Since $D$ is odd, top-layer deletion is possible exactly when

```math
D\mid\operatorname{Char}_a(e^{\mathrm{top}}).
```

Otherwise the nonzero classes $[v^-]$ and $[b^{\mathrm{top}}]$ cancel.

*CTF-R1, CTF-R1a, CTF-R1b, and CTF-R1c by legal superlevel deletion, the
cyclic-character criterion, parity and valuation rigidity, minimal-height
descent, and exact cokernel splitting of the top peel.*

```math
\left(\forall t,\ a_t\in\{0,1\}\right),
\qquad
\eta'=\frac{\eta-e^{\mathrm{top}}}{2},
\qquad
q^{\mathrm{peel}}=v^-+b^{\mathrm{top}},
```

```math
q_t^{\mathrm{peel}}=-1
\iff
e_t^{\mathrm{top}}=0,\quad e_{t+1}^{\mathrm{top}}=1.
```

```math
t\in
\{r:e_r^{\mathrm{top}}=0,\ e_{r+1}^{\mathrm{top}}=1\},
```

At such a top entrance,

```math
a_t=1,
\qquad
L_t=H-1,
\qquad
g_t=0.
```

All other entries of $q^{\mathrm{peel}}$ are nonnegative. Let $\ell\ge1$ be
the distance from this entrance to the first positive source inside the
entered top component. Put $A_r=2^{a_r+1}$ and $B_r=3$, and define

```math
\Theta_j
:=
\Theta_{[t,t+j)}(q^{\mathrm{peel}})
```

by the interval functional in Section 2. Then the proper prefix residuals and
first repayment residual are

```math
\Theta_j=-3^j<0
\qquad(1\le j\le\ell),
```

```math
[\mathrm C]\qquad
\left(\forall r,\ a_r\in\{0,1\}\right)
\Longrightarrow
\Theta_{\ell+1}
=\sigma4^\ell-3^\ell>0,
\qquad
\sigma\in\{1,2\}.
\tag{CTF-R2}
```

```math
x:=\eta_t',
\qquad
y:=\eta_{t+\ell+1}'.
```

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

The first factorization is the internal-repayment case. The second and third
are exit cases with final increment $a=0$ and $a=1$, respectively.

```math
[\mathrm C]\qquad
\gcd(n,u)=1,
\quad
n=\lceil u\log_2 3\rceil,
\quad
u\ge67,
\quad
a\text{ contains neither }00\text{ nor }111
\Longrightarrow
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

The first two listed cap types are internal and the last three are exits.
Here $(A,B,q^{\mathrm{FR}})$ denotes one contracted cap's dyadic multiplier,
ternary multiplier, and source; these local $A,B$ are not the full cyclic
products from Section 2.

*CTF-R2 by exact top-peel sign localization and interval contraction.*

*CTF-R2a by the closest-row prohibitions of $00$ and $111$.*

```math
\left(\forall t,\ a_t\in\{0,1\}\right),
\qquad
\{t_1^{\mathrm{top}},\ldots,t_m^{\mathrm{top}}\}
:=
\{t:e_t^{\mathrm{top}}=0,\ e_{t+1}^{\mathrm{top}}=1\},
```

```math
I_i:=[t_i^{\mathrm{top}},t_{i+1}^{\mathrm{top}}),
\qquad
x_i:=\eta'_{t_i^{\mathrm{top}}}>0,
\qquad
A_i:=\prod_{t\in I_i}2^{a_t+1},
\qquad
B_i:=3^{|I_i|},
```

```math
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0.
```

```math
\prod_iA_i=2^n,
\qquad
\prod_iB_i=3^u,
\qquad
\frac{q_i^{\mathrm{FR}}}{B_i}\ge\frac19,
```

```math
[\mathrm C]\qquad
\left(\forall r,\ a_r\in\{0,1\}\right)
\Longrightarrow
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
\operatorname{comp}_{\mathrm{temp}}(h)
:=
\#\operatorname{Comp}_{\mathrm{cyc}}\{t:L_t\ge h\}.
```

Here $\operatorname{Comp}_{\mathrm{cyc}}$ is the set of connected components
in the cyclic temporal adjacency graph.

```math
\sum_{h=1}^H\operatorname{comp}_{\mathrm{temp}}(h)
\le z,
\qquad
m+H\le z+1,
\qquad
\min_{1\le h\le H}\operatorname{comp}_{\mathrm{temp}}(h)
\le\frac zH.
```

*CTF-R3 by positive first-return contraction, cyclic telescoping, and the
canonical shifted-boundary coarea ledger.*

```math
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta),
\qquad
\mathbf c^{\mathrm{sh}}\ne0,
\qquad
b_s\in\mathbb Z_{\ge0},
\qquad
2^{b_s}\mid c_s^{\mathrm{sh}}
\qquad(s\bmod d),
```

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

```math
q\in\mathbb Z_{\ge1},
\qquad
q\mid c_s^{\mathrm{sh}}
\quad(c_s^{\mathrm{sh}}\ne0)
\Longrightarrow
\operatorname{osc}(\boldsymbol\delta)
\ge q(\mathsf U+\mathsf V).
```

*CTF-R4 by the exact sheet-energy identity IA-R3.9, the oscillation pairing
bound, and pointwise carry divisibility.*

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
\,[v^{\mathrm{temp}}(L)]=0,\quad L\ne0,\quad
\forall\,k<H:
[\operatorname{Cap}_k(L)]\ne0
\right)
\Longrightarrow
\nexists\,
\text{positive CTF-R2/CTF-R3 circuit}.
\tag{CTF-C2}
```

*CTF-C1 and CTF-C2 are conjectural cap-descent and primitive
first-return-exclusion interfaces; CTF-R1--CTF-R3 establish their reductions
but not either implication.*

## 11. Unabsorbed Historical Interfaces

Historical status changes a result's role, not its truth status. The results
below are retained because they expose exact interfaces or prevent reuse of a
failed route; none is a dependency of IA-R1--IA-R9 unless explicitly stated.

### CBR-R1 — Universal All-Legal Loss Bounds Are False

For every $u\ge4$, set

```math
n=2u-1,
\qquad
z=u-1,
\qquad
L_u=e_2=(0,0,1,0,\ldots,0).
```

Then $(n,u)$ is coprime with $D>0$, $L_u$ is a legal singleton bridge, and

```math
\Delta_{\mathrm{rot}}(L)
:=
\rho(L)-\min_j\rho_j(w(L))
\ge0
```

is the loss caused by competition among cyclic roots. For this family,

```math
\operatorname{plat}_{\mathrm K}(L_u)=3,
\qquad
\operatorname{ht}(L_u)=1,
\qquad
\rho_{\mathrm{mech}}(n,u)=2\cdot4^{u-1}-3^{u-1},
```

```math
[\mathrm P]\qquad
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L_u)
=4\cdot3^{u-3},
\qquad
\Delta_{\mathrm{rot}}(L_u)=0.
\tag{CBR-R1.2}
```

Consequently,

```math
[\mathrm N]\qquad
\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L_u)}
{\rho_{\mathrm{mech}}(n,u)}
\left[
\min\left\{
\frac{\operatorname{plat}_{\mathrm K}(L_u)}u,
\frac{\operatorname{ht}(L_u)^2}{u^2}
\right\}
\right]^{-1}
\longrightarrow0,
\tag{CBR-R1.3}
```

and

```math
[\mathrm N]\qquad
\frac{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L_u)
+\Delta_{\mathrm{rot}}(L_u)
}{
\rho_{\mathrm{mech}}(n,u)
}
\left[
\min\left\{
1,
\frac{
\operatorname{plat}_{\mathrm K}(L_u)
(\operatorname{ht}(L_u)+1)
}{u}
\right\}
\right]^{-1}
\longrightarrow0.
\tag{CBR-R1.4}
```

*CBR-R1.2, CBR-R1.3, and CBR-R1.4 by the explicit singleton bridge, its exact mechanical
weight, direct cyclic-numerator comparison, and asymptotic evaluation.*

Thus neither bound has an absolute positive constant on all nonzero legal
bridges. Since the family is not integer-admissible, admissible-only and
independently high-complexity bounds remain unrefuted.

### CBR-C2 — The Universal Strict Span–Pin Target Is False

Let $\mathcal P_{\mathrm{LH}}$ denote the following deterministic low-height
population:

- seed `20260719`: 155,220 unique exact-height-one-or-two legal bridges on the
  closest coprime positive-$D$ row at every $40\le n\le300$, generated by 100
  requests per row from each of the height-one sparse, dense, and sticky
  policies and the height-two dense, sticky, and reset policies;
- seed `20260720`: 144,000 unique bridges from the same six named policies on
  24 rows with $301\le n\le600$, selected as the top four rows in each
  width-$50$ band by the exact fraction of $D$ supported on primes at most
  $10{,}000$.

For this coprime low-height population, let $Q_L^{\mathrm K}$ be the canonical
Knight boundary polynomial from Section 1, and let $B_L^{\mathbb Q}$ be the
unique degree-$<u$ rational polynomial satisfying

```math
(2X^z-3)B_L^{\mathbb Q}
\equiv
Q_L^{\mathrm K}
\pmod{X^u-2}.
```

Define the retained-response predicate

```math
\operatorname{PosResp}(L)
:\Longleftrightarrow
[X^r]B_L^{\mathbb Q}>0
\quad(0\le r<u).
```

The source-profile and response-sign filters leave $5{,}874$ residuals
satisfying $\operatorname{PosResp}(L)$: $1{,}345$ height-one and $4{,}529$
height-two bridges with $407{,}037$ contracted edges. Let
$\operatorname{gap}_{\mathrm{span-pin}}(L)$ denote the proposed strict gap between the
rearranged least-positive adjacent-CRT pin cost and the exact available
span-area budget.

```math
[\mathrm{CAP}]\qquad
\#\{\operatorname{gap}_{\mathrm{span-pin}}>0\}=5{,}844,
\quad
\#\{\operatorname{gap}_{\mathrm{span-pin}}<0\}=30,
\quad
\#\{\operatorname{gap}_{\mathrm{span-pin}}=0\}=0.
\tag{CBR-C2.2}
```

After restoring every pin cost to its actual Knight exponent, 22 negative
height-two cases remain: nine on $(46,29)$ and thirteen on $(65,41)$.

```math
[\mathrm N]\qquad
\text{legal low height}
\centernot\Longrightarrow
\text{the proposed strict span--pin budget inequality}.
\tag{CBR-C2}
```

*CBR-C2.2 and CBR-C2 by exact bridge generation, exact Chinese-remainder
(CRT) reconstruction, integer-polynomial reduction modulo $X^u-2$, and
certified directed rounding on the two stated deterministic seeded panels.*

No sampled residual is asserted integer-admissible. The certificate refutes
the universal all-legal theorem that was proposed; it does not refute a
stronger inequality derived from integer admissibility.

### CRF-R23 — Direct Backward Evaluation Has Linear Precision Cost

For the mechanical suffix after odd block $k$, write $r_k$ for its binary
cylinder entrance and let $d_k$ be the intervening physical length. The
direct ternary backward recurrence is

```math
r_k
=
\frac{
2^{d_k}\left(r_{k+1}+q_k2^{\ell_{k+1}}\right)-1
}{3},
\qquad
q_k\in\{0,1,2\},
```

where $\ell_{k+1}$ is the remaining physical length. To compute a residue
modulo $3^J$ through $c=u-t$ remaining odd blocks, each exact division by
$3$ consumes one ternary digit, so the terminal working modulus must be

```math
3^{J+c}.
```

For a proposed zero-carry interval from $k$ through $t-1$ of length
$L=t-k$, direct evaluation requires

```math
[\mathrm P]\qquad
J+c=L+(u-t)=u-k.
\tag{CRF-R23}
```

*By iterating the one-digit precision loss at every exact division by three.*

This linear-cost law applies only to the direct recurrence; it is not an
impossibility theorem for other representations.

### CRF-R30 — The Standard-Pair Favorable-Node Route Has No Coverage

In the ordered standard-pair trace based at parity blocks $(1,10)$, write

```math
n(W):=|W|,
\qquad
u(W):=|W|_1,
\qquad
\mathsf A_W:=3^{u(W)},
\qquad
\mathsf B_W:=2^{n(W)},
\qquad
D_W:=\mathsf B_W-\mathsf A_W.
```

The ordered fixed-point cross determinant is

```math
\Omega(U,V)
:=
D_V\rho(U)-D_U\rho(V),
\qquad
\Omega(U_{\mathrm L},U_{\mathrm R})=2^\alpha3^\beta.
```

Every grammar node satisfies

```math
[\mathrm P]\qquad
\alpha=n(U_{\mathrm R})-1,
\qquad
\beta=u(U_{\mathrm L})-1.
\tag{CRF-R30}
```

Hence neither orientation of the neighboring pair can satisfy both

```math
u_U>u_V,
\qquad
v_3(\Omega(U,V))\ge u_U.
```

*By induction under the two ordered standard-pair updates from the base pair
$(1,10)$.*

Thus the two displayed predicates have no joint coverage on this grammar;
other intercept-aware grammars or structured obstructions remain open.

### SP-R13 — One-Residue Selector Alignment

Let

```math
0\le\alpha_p\le\beta_p,
\qquad
o_p,\ell_p\in\mathbb Z_{\ge0},
\qquad
c_p\in\mathbb Z,
```

and define

```math
I_p=[\alpha_p,\beta_p]\cap\mathbb Z,
\qquad
W_p=\beta_p-\alpha_p+1,
\qquad
\Pi_p=3^{o_p},
```

```math
r_Q\equiv2^{-\ell_p}c_p\pmod{\Pi_p},
\qquad
\tau_p=[\beta_p-r_Q]_{\Pi_p}.
```

Here $r_Q$ and $\tau_p$ are the least nonnegative residues. In the
one-residue active-window regime, the selector harmful-middle set is

```math
\mathcal M_p=I_p\cap(r_Q+\Pi_p\mathbb Z).
```

Therefore

```math
[\mathrm P]\qquad
\mathcal M_p=\varnothing
\Longleftrightarrow
\tau_p\ge W_p.
\tag{SP-R13}
```

*By parametrizing the active cell backward from $\beta_p$ and checking
whether an offset in $\{0,\ldots,W_p-1\}$ is congruent to $\tau_p$.*

This is not an exclusion theorem: an application must establish the
one-residue regime and $\tau_p\ge W_p$.

### Omitted Historical Family Roles

The other source results are retained only as non-premise decision records;
bare source codes add no standalone state. Their lessons fall into four
nonterminal roles:

- **Mixed-radix cylinders and Christoffel residuals.** Exact entrance/end
  composition, ordered cross-determinants, contact, and prefix-residue
  transport extend the explicit CRF-R23 and CRF-R30 interfaces above. They
  become reusable only after a live candidate is placed in the same ordered
  prefix/suffix grammar; they do not strengthen the legal lifted-cylinder
  conclusions IA-R3.18--IA-R3.21 or IA-R3.28 by themselves.
- **Sturmian determinants and run skeletons.** Exact local comparison can
  reduce comparisons of the canonical profile $L^{\mathrm K}$ and boundary
  polynomial $Q_L^{\mathrm K}$ to valley, run, or endpoint-clearance tests.
  No global routing theorem turns those tests into an improvement of
  IA-R2.27 or the complexity alternatives IA-R8.0d--IA-R8.0e.
- **Centered damage and reset geometry.** Localized profile damage has exact
  identities for the resulting change in $L$, its rooted loss
  $\Delta_{\mathrm{mech}}^{\mathrm{root}}$, and later reset after specified
  contacts. These are reusable once a live argument forces those contacts;
  neither bridge legality nor the CTF-R1 cap identities force them.
- **Selector and terminal arithmetic.** Once an active integer interval and
  one residue class are supplied, exact interval arithmetic reduces the
  harmful set $\mathcal M_p$ to zero or one candidate and then to finite
  carry/residue checks. Reuse requires a connector supplying the same
  $I_p$, $\Pi_p$, and $r_Q$ as SP-R13; the terminal certificate itself
  remains finite.

### Superseded And Diagnostic Routes

The following older results remain valid at their stated scopes but should
not be mistaken for missing pieces of the canonical theorem spine:

- **CC-R10 — imported proved, superseded strength.** Its effective
  Baker-theorem lower bound for $|2^n-3^u|$, valid for every $n\ge2$ and
  integer $u$, is weaker on the positive-$D$ IA domain than the explicit
  two-logarithm input already used in IA-R5.9 and
  IA-R8.0d--IA-R8.0e.
- **CRF-C1 and CRF-C2 — computer-assisted finite diagnostics.** They
  exhaustively cover legal cyclic gap profiles on the positive-$D$ rows with
  $2\le n\le12$ and $2\le n\le18$, respectively. They cross-check
  $L\leftrightarrow\mathbf g\leftrightarrow w(L)$ reconstruction, exact
  $\Delta_{\mathrm{mech}}^{\mathrm{root}}$, and the declared low-loss
  templates, but provide no asymptotic exclusion.
- **CBR-C1 — computer-assisted but vacuous for admissibility.** The exact
  census of nonzero legal maximum roots on the coprime IA domain
  $3\le n\le22$ finds no nonzero admissible record. It validates
  $L\leftrightarrow\mathbf g\leftrightarrow w(L)$ reconstruction and exact
  evaluation of $D\mid\rho(L)$, but gives no nonvacuous test of an implication
  whose premise is admissibility.
- **SP-R10 — proved routing partition only.** It splits candidates first by
  low floor versus large supply gap and then, on the remaining zero-address
  suffix branch, by an upper gate versus high-suffix escape. These are
  exhaustive complementary predicates: they only route a candidate toward
  interfaces such as SP-R13 and exclude none themselves.
- **SP-R23 — proved sufficient gate with no observed coverage.** It gives an
  exact special-case sufficient condition for
  $\mathcal M_p=\varnothing$, the SP-R13 conclusion, but its source-local
  inequalities held on none of the tested theorem-scope rows. It therefore
  supplies no uniform proof of $\tau_p\ge W_p$.
- **L2-R5 — proved but strictly subsumed.** Its bound for one distinguished
  phase compares a perturbed cyclic fixed profile to the value at one
  minimizer of its baseline profile. Allowing any witness phase strictly
  contains this case, which adds no restriction on the canonical minimum
  $\min_jX_j$.
- **L2-R16 — circular as a proof target.** The proposed reflected-minimizer
  law selected a reflected phase by defining its offset from the observed
  minimizer of the perturbed profile $(X_j)_j$. Using that law to locate
  $\arg\min_jX_j$ was therefore circular; a usable reflected-boundary
  predicate must fix its candidate phase independently.
- **L2-R18 — proved but oversized.** Its all-pairs interval comparison is
  an exact affine-transport test for the sign of $X_b-X_a$ between any two
  physical phases. Restricting the same test to valley/run endpoints preserves
  the minimizer comparison with a smaller state space; neither form alone
  excludes an integer-admissible bridge.

ML-R7--ML-R8 concern accelerated $mx+d$ branch maps rather than the declared
$T_0,T_1$, and CC-R9 counts primitive binary necklaces without imposing
$D\mid\rho(w)$. They are valid but supply no Collatz integer-admissibility
restriction. The Layer-0 handoff L0.4 is workflow provenance rather than
additional mathematics.

## 12. Finite And Empirical Records

Every entry in this section has status $[\mathrm E]$ unless explicitly marked
$[\mathrm N]$. Here $[\mathrm E]$ means reviewed finite evidence at exactly
the stated exhaustive, deterministic-catalog, or sampled scope. Exact integer
arithmetic does not by itself promote an entry to a row-uniform theorem.
The low-height population $\mathcal P_{\mathrm{LH}}$ is stated once in
Section 11 and is not duplicated here.

### WU-E1 — Three finite compression mechanisms fail

**Status: $[\mathrm E]$; exact finite censuses and a deterministic catalog.**
For a positive-$D$ row, set

```math
\mu_{n,u}
:=
\min_{1\le t<u}
\frac{\lfloor tn/u\rfloor+1-t\log_2 3}{t},
\qquad
X_{\mathrm{lock}}^{\mathrm{exact}}
:=
\frac1{3(2^{\mu_{n,u}}-1)},
```

and define the locking ratio

```math
\theta_{\mathrm{lock}}(n,u)
:=
\frac{X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)}
{m_{\mathrm{mech}}(n,u)},
```

The deterministic catalog is the $36$ positive-$D$ continued-fraction
convergents and intermediate semiconvergents to $\log_2 3$ with
$1<u<n\le1{,}000{,}000$ in the pinned row table. The grid in $\mu_{n,u}$ was
exact, $\varepsilon_{n,u}$ used its stored precision, and
$m_{\mathrm{mech}}$ used the exact reciprocal-prefix recurrence. On this
catalog,

```math
\#\{\theta_{\mathrm{lock}}<1\}=19,
\qquad
0.010160369946\ldots
\le
\theta_{\mathrm{lock}}
\le
1.172300702718\ldots,
```

with the endpoints at $(301994,190537)$ and $(13133,8286)$, respectively.

On the complete $26{,}911$-bridge canonical census through $n=18$, write

```math
g_t=j_{t+1}-j_t-1,
\qquad
\widehat\kappa_t
:=
\kappa_{j_t}
+
\sum_{\ell=1}^{g_t}2^\ell\kappa_{j_t+\ell},
```

where $j_t$ and $\kappa_j$ are the Section 1 odd-step positions and exact
binary carries. The record at ordinal $26881$ on $(18,11)$ satisfies

```math
\#\{t:L_t>0\}=2,
\qquad
\operatorname{ht}(L)=1,
\qquad
\#\{t:\widehat\kappa_t\ne0\}=11.
```

Restricting the same census to all $14{,}206$ coprime records, exact integer
Laurent collection after multiplication by $1-Y^{-1}$ gives signed
compressed-carry support smaller than, equal to, and larger than the
corresponding unsigned derivative support in

```math
8{,}413,\qquad 2{,}331,\qquad 3{,}462
```

records, respectively, for the Laurent obstruction

```math
\sum_{t=0}^{u-1}Y^{-(tz\bmod u)-uL_t}
```

**Boundary.** The locking statement concerns only the fixed row catalog; the
two carry statements concern only the complete declared censuses through
$n=18$. They imply nothing for all cycle-facing rows or for a separately
localized or carry-free subfamily.

### WU-E2 — Finite primitive lift-gap minimum

**Status: $[\mathrm E]$; exhaustive exact primitive-necklace census.** At
phase $j$, let $R_j$ be the canonical cylinder residue, $X_j$ the corresponding
fixed coordinate, and

```math
\upsilon_j
:=
\frac{X_j-R_j}{2^n}.
```

The orbit-wide lift gap is

```math
G_{\mathrm{lift}}
:=
\max_j
\operatorname{dist}(\upsilon_j,\mathbb Z_{\ge0}).
```

Exact Python integers and rational arithmetic evaluated $G_{\mathrm{lift}}$
on all $26{,}787$ primitive nonintegral canonical necklaces through $n=18$.
The exact finite minimum is

```math
\min G_{\mathrm{lift}}
=
\frac{128156}{255583}
=0.50142\ldots>\frac12,
```

attained at ordinal $19023$ on $(18,8)$.

**Boundary.** This is a finite minimum only. It supplies no universal
$1/2$ lift-gap theorem beyond primitive nonintegral necklaces through $n=18$.

### WU-E3 — Catalogued late-depth completions fail by weight

**Status: $[\mathrm E]$; exact deterministic catalog evidence.** The domain
is all $26$ positive-$D$ catalog rows with
$505\le n\le1{,}000{,}000$; the largest eligible row is
$(301994,190537)$. Exact integer arithmetic computed the quarter-prefix
entrance $R(U)$, endpoint $T_U(R(U))$, and forced suffix itinerary. For all
$26$ resulting words,

```math
-29{,}399
\le
\#\{\text{one-bits}\}-u
\le
-146.
```

Thus all $26$ branches with first-loss depth $e\ge\lceil n/4\rceil$ fail
$\#\{\text{one-bits}\}=u$.

At the five caps

```math
B
=
\lceil\alpha n\rceil,
\qquad
\alpha\in\{0.10,0.15,0.20,0.25,0.30\},
```

let $U$ be the mechanical prefix, $k$ its number of one-bits,
$R=R(U)>0$ its cylinder residue, $H=T_U(R)$ its endpoint, and
$\tau_B$ the maximal depth $h\in[B,n]$ for which the depth-$h$ mechanical
residue still equals its depth-$B$ residue. Across all $130$ row/cap records,

```math
\max(\tau_B-B)=8,
\qquad
3^{u-k}H<2^{n-B}R.
```

**Boundary.** The result covers only the declared catalog and five
proportional caps. It gives no asymptotic address bound and no statement for
uncatalogued, repeated-gcd, or larger cycle-facing rows.

### WU-E4 — Finite mechanical Hensel-valuation panel

**Status: $[\mathrm E]$; exact deterministic finite panel.** With mechanical
prefix residue $R_B$, define

```math
\chi_B
:=
\frac{\rho_{\mathrm{mech}}(n,u)-DR_B}{2^B}
\in\mathbb Z,
\qquad
C_B:=\min\{n-B,v_2(\chi_B)\},
```

$C_B$ is the mechanical address continuation $\tau_B-B$. The domain uses the
maximal positive-$D$ row for each $n\in\mathcal N_{\mathrm{grid}}$, where

```math
u=\left\lfloor\frac n{\log_2 3}\right\rfloor,
\qquad
\mathcal N_{\mathrm{grid}}
:=
\{505,\ldots,5000\}
\cup
\left\{
\operatorname{round}
\exp\left(
\log(5001)
+
\frac{i}{255}\bigl(\log(10^6)-\log(5001)\bigr)
\right):
0\le i<256
\right\}.
```

Removing the four rows
$(1539,971)$, $(2593,1636)$, $(3647,2301)$, and $(4701,2966)$ already present
in the $26$-row catalog leaves $4{,}748$ generic rows. Each of those rows and
the $26$ catalog rows is tested at $B=\lceil0.10n\rceil$ and
$B=\lceil0.25n\rceil$, giving $9{,}548$ row/cap records. Exact
parity-cylinder lifting and bounded modular Hensel residues give

```math
\max C_B=12
```

at $(4533,2860)$ with the quarter cap.

**Boundary.** This deterministic finite panel proves neither
$C_B=O(\log n)$ nor any universal valuation bound.

### PLC-E1 — Prime-local two-Knight census

**Status: $[\mathrm E]$; exhaustive exact finite arithmetic census.** The
domain is every row under the displayed conditions and every set
$J\subseteq\{1,\ldots,z-1\}$ having exactly two maximal consecutive Knight
intervals. Such a set defines the legal height-one cap
$L_t=\mathbf1_J(tz\bmod u)$ and its signed endpoint polynomial
$Q_J^{\mathrm K}$. The row conditions are

```math
n\le60,
\qquad
D>0,
\qquad
z\le u<2z,
\qquad
\gcd(n,u)=1,
\qquad
z\ge4.
```

There are $141$ rows and $738{,}963$ caps. For each canonical cap polynomial
$Q_J^{\mathrm K}$, define

```math
\operatorname{Res}_2(Q_J^{\mathrm K})
:=
\operatorname{Res}(Q_J^{\mathrm K},X^u-2),
\qquad
\operatorname{Res}_3(Q_J^{\mathrm K})
:=
\operatorname{Res}(Q_J^{\mathrm K},X^n-3).
```

For every $p^e\parallel D$, exact integer arithmetic and exact factorization
of $D$ compute

```math
\operatorname{depth}_p^{(2)}(Q_J^{\mathrm K})
:=
\min\{e,v_p(\operatorname{Res}_2(Q_J^{\mathrm K}))\},
\qquad
\operatorname{depth}_p^{(3)}(Q_J^{\mathrm K})
:=
\min\{e,v_p(\operatorname{Res}_3(Q_J^{\mathrm K}))\}.
```

Across all $2{,}064{,}674$ prime-power records,

```math
\#\{\operatorname{depth}_p^{(2)}<\operatorname{depth}_p^{(3)}\}
=18{,}093,
\qquad
\#\{\operatorname{depth}_p^{(2)}>\operatorname{depth}_p^{(3)}\}
=18{,}035,
\qquad
\#\{\operatorname{depth}_p^{(2)}=\operatorname{depth}_p^{(3)}\}
=2{,}028{,}546.
```

For every cap,

```math
D\nmid\operatorname{Res}_2(Q_J^{\mathrm K}),
\qquad
D\nmid\operatorname{Res}_3(Q_J^{\mathrm K}),
```

and, with

```math
K_2(J)
:=
\{p^e\parallel D:
\operatorname{depth}_p^{(2)}(Q_J^{\mathrm K})<e\},
\qquad
K_3(J)
:=
\{p^e\parallel D:
\operatorname{depth}_p^{(3)}(Q_J^{\mathrm K})<e\},
```

one has $K_2(J)\cap K_3(J)\ne\varnothing$.

**Boundary.** These statements are exact only on the displayed finite
two-Knight-cap population. They imply no all-row or higher-rank resultant
theorem and select neither norm projection as universally stronger.

### RT-E1 — Finite interval-hull exclusion hierarchy

**Status: $[\mathrm E]$; exhaustive on the stated structural population.**
On the $5{,}874$ repayment circuits in $\mathcal P_{\mathrm{LH}}$ surviving
the two Section 11 filters, let $R_{\min}$ be the first radius for which the
IA-R4.14 interval residuals make the exact IA-R4.16 weighted lower gap
positive; set $R_{\min}=0$ when the unrefined gap is positive. Exact integer
interval elimination and algebraic sign certification at
$\alpha=2^{1/u}$ give

```math
\begin{array}{c|rrrrr}
a&0&1&2&4&6\\ \hline
\#\{R_{\min}=a\}&5{,}852&17&2&2&1
\end{array}
```

Thus all $22$ negative-base-gap records are excluded.

**Boundary.** These $5{,}874$ records are not the complete language of all
legal bridges. This gives neither a row-uniform radius nor an exclusion
outside $\mathcal P_{\mathrm{LH}}$.

### RT-E2 — Finite short-decoder stratification

**Status: $[\mathrm E]$; exhaustive on the stated finite/template
languages.** The exact source population consists of:

- all $6{,}614$ ordered $d=2$ pairs from the height-two languages on
  $(5,3)$, $(8,5)$, and $(13,8)$;
- all eight $d=3$ tuples over the $(5,3)$ language;
- all $217$ tame $d=5$ repeated-background and single-replacement sources
  over $(8,5)$; and
- all $553$ analogous wild $d=13$ sources.

The last two families are exhaustive only inside those templates. Exact
integer no-wrap decoder arithmetic classifies the first failed predicate. On
all $7{,}392$ sources,

```math
\text{the no-wrap decoder accepts }\boldsymbol\delta
\Longleftrightarrow
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
```

holds. The first failed predicates are

```math
\begin{array}{c|r}
\text{outcome}&\text{sources}\\ \hline
\text{centered code-sum failure}&3{,}944\\
\text{carry-range failure}&3{,}332\\
\text{nonconstant intercept}&10\\
\text{constant intercept}&106
\end{array}
```

All $106$ acceptances are constant proper powers; there is no heterogeneous
closure in this population.

**Boundary.** The absence of heterogeneous closure holds only on the
displayed finite/template languages. Their singleton lift fibers do not
establish general representative-lift rigidity.

### RT-E3 — Seeded motif-transport calibration

**Status: $[\mathrm E]$; seeded random sample.** The sample contains $10{,}000$
unique primitive exact-height-two legal bridges on $(485,306)$, generated
with seed $20260722$. For its contracted circuit let $m_i$ be the consecutive
zero-source span lengths and $m_{\max}:=\max_i m_i$. The exact base-survival
predicate is

```math
3^{m_{\max}}D
<
2^{n+1}\lVert Q_L^{\mathrm K}\rVert_1.
```

Exactly $3{,}913$ bridges fail this predicate. Every one of the remaining
$6{,}087$ also satisfies the coefficientwise response predicate

```math
[X^r]B_L^{\mathbb Q}>0
\qquad(0\le r<u)
```

defined in Section 11.

Let $\Sigma_{\mathrm{coarse}}(L)$ be the set of mechanically transported
local height/source patterns in the contracted circuit of $L$, and let
$\Sigma_{\mathrm{source}}$ be the corresponding finite pattern set extracted
from the two $(65,41)$ source circuits. Every survivor satisfies

```math
\Sigma_{\mathrm{coarse}}(L)
\cap
\Sigma_{\mathrm{source}}
\ne\varnothing.
```

This coarse relation discards boundary, pin, and correction data. Let
$\mathcal K_{\mathrm{full}}(L)$ contain the full tuples

```math
(\text{motif word},\text{boundary data},\text{pin fields},
\text{correction fields})
```

over embeddings in $L$, and let $\mathcal K_{\mathrm{source}}$ be the source
tuple catalog. The exact counts are

```math
\sum_L
\#\left(
\mathcal K_{\mathrm{full}}(L)
\cap
\mathcal K_{\mathrm{source}}
\right)
=976,
```

**Boundary.** Sampling proves neither motif non-realizability nor a uniform
congruence-window radius.

### RT-E4 — Common-suffix collision pilots

**Status: $[\mathrm E]$; exhaustive on two finite prefix languages.** On
reduced row $(65,41)$, every legal prefix was keyed by endpoint height and
scaled partial defect modulo $2^M D_{\mathrm{red}}$. Equal keys would be
sufficient for distinct prefixes to share one common zero suffix. Exact
integer hashing examined

```math
\begin{array}{c|r|r}
\text{height cap }M&\text{prefix length}&\text{legal prefixes}\\ \hline
1&26&944{,}784\\
2&21&1{,}534{,}626
\end{array}
```

and found zero key collisions in either language.

**Boundary.** Key equality is sufficient, not necessary, for complete
reduced-class coincidence. The result does not prove injectivity of the
complete reduced-code map.

### RT-E5 — Complete height-two reduced-code fibers

**Status: $[\mathrm E]$; exhaustive on four finite languages and through
cycle length $13$.** For an endpoint-zero legal height-two reduced bridge
$L_{\mathrm{red}}$, define its reduced code

```math
\chi_{\mathrm{sh}}(L_{\mathrm{red}})
:=
[
\mathsf U^{-1}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L_{\mathrm{red}};n_0,u_0)
]_{D_{\mathrm{red}}},
```

where brackets denote the least nonnegative residue modulo
$D_{\mathrm{red}}$. Exact legality-aware enumeration and exact
decoder/potential arithmetic give

```math
\begin{array}{c|r|r|r|r}
(n_0,u_0)&\text{bridges}&\text{codes}&
\text{nonsingleton fibers}&\text{decoder pairs}\\ \hline
(27,17)&74{,}709&74{,}522&187&3{,}593\\
(29,18)&209{,}034&209{,}034&0&432\\
(31,19)&567{,}693&567{,}693&0&184\\
(34,21)&2{,}455{,}272&2{,}455{,}272&0&956
\end{array}
```

Every displayed loss is distinct. All $187$ nonsingleton fibers on $(27,17)$
have size two. No primitive heterogeneous potential cycle closes for
$2\le d\le13$.

**Boundary.** The absence statement is confined to height two on the four
rows and cycle length at most $13$. It neither bounds fiber size or support
in general nor excludes longer heterogeneous closures.

### RT-E6 — Local fiber transfer fails at observed support scale

**Status: $[\mathrm E]$; exhaustive on the stated finite window language.**
On height-two row $(46,29)$, exact integer enumeration hashed the local loss
numerator modulo $4D_{\mathrm{red}}$ over every length-$13$, $14$, or $15$
cyclic interval and every boundary-height pair admitting a common legal
exterior: $45$ windows, $333$ boundary cases, and $16{,}300{,}071$ legal
segment paths. It found no residue collision, hence no reconstructed full
fiber with one connected difference window of those lengths.

**Boundary.** The search does not cover longer or disconnected difference
supports, nor arbitrary pairs among all $831{,}061{,}215$ complete
height-two bridges on $(46,29)$.

### CTF-E1 — Complete small-row cap-tower census

**Status: $[\mathrm E]$; exhaustive on the stated finite legal languages.**
Let

```math
\mathcal R_{\mathrm{CTF}}
=
\{(5,3),(7,4),(8,5),(12,7),(13,8),
(18,11),(21,13),(23,14),(27,17),(29,18)\}.
```

Exact integer enumeration is exhaustive at height $11$ because
$\operatorname{ht}(L)\le z\le11$. Testing every nonzero endpoint-zero legal
bridge, every proper cap, and the full cap by the temporal character modulo
$D$ gives

```math
\begin{aligned}
\#\{L\ne0\}&=1{,}552{,}622,\\
\#\{\text{proper cap tests}\}&=5{,}347{,}050,\\
\#\{\text{proper cap zeros}\}&=0,\\
\#\{\text{full cap zeros}\}&=0.
\end{aligned}
```

**Boundary.** No bridge in the census satisfies the full-zero antecedent of
CTF-C1. The result therefore neither proves nor falsifies CTF-C1 and says
nothing about other rows.

### CTF-E2 — Bounded exact first-return graph

**Status: $[\mathrm E]$; exhaustive on the stated finite state box.** For
each of the three exact CTF-R2 cap families, retain every edge

```math
A x_{\mathrm{next}}-Bx=Q
```

with positive integral source and target under

```math
1\le x,x_{\mathrm{next}}\le2{,}000{,}000,
\qquad
1\le\ell\le16.
```

Exact integer construction and exact directed-cycle search scan $2{,}000{,}000$
states, find $472{,}222$ source states and $777{,}777$ edges, and find no
directed cycle.

**Boundary.** A cycle may use depth above $16$, a state above the box, or
leave and re-enter the box. This is not global cap-edge acyclicity or CTF-C2.

### CTF-E3 — Complete-language full-arc relaxation

**Status: $[\mathrm E]$; exhaustive on a finite arc catalog and state box.**
Contract every top-entrance-to-next-top-entrance interval from every CTF-E1
bridge, deduplicate its exact $(A,B,Q)$ relation, and then freely combine the
catalogued arc types on $1\le x\le2{,}000{,}000$. Free combination is a
relaxation: paths need not remain on one row or arise from one bridge. Exact
integer contraction and directed-cycle search give

```math
\begin{aligned}
\#\{\text{arc occurrences}\}&=2{,}390{,}970,\\
\#\{\text{distinct }(A,B,Q)\}&=1{,}080{,}226,\\
\#\{\text{bounded graph edges}\}&=1{,}031{,}982,\\
\#\{\text{source states}\}&=343{,}997,\\
\#\{\text{directed cycles}\}&=0.
\end{aligned}
```

**Boundary.** The arc catalog comes only from the ten CTF-E1 rows. New rows,
larger states, or paths leaving and re-entering the box remain untested;
global full-arc acyclicity and CTF-C2 remain open.

### CTF-E4 — State-unbounded rank-one/rank-two arc exclusion

**Status: $[\mathrm E]$; exhaustive on the finite CTF-E3 arc language.** The
$1{,}080{,}226$ arc types form $24$ multiplier groups. Exact integer
arithmetic tests every rank-one arc and every ordered pair. A rank-one circuit
requires

```math
A-B>0,
\qquad
(A-B)\mid Q.
```

For two arcs it requires positive states solving

```math
A_1x_2-B_1x_1=Q_1,
\qquad
A_2x_1-B_2x_2=Q_2,
```

so in particular

```math
A_1A_2-B_1B_2>0,
\qquad
A_1A_2-B_1B_2\mid A_2Q_1+B_1Q_2.
```

All $24^2=576$ ordered multiplier-group pairs were tested; $475$ have
positive determinant. There are zero rank-one and zero ordered rank-two
positive integral circuits.

**Boundary.** This state-unbounded exclusion still uses only the finite
ten-row arc catalog. It says nothing about new arc types, rank at least three,
or the vertical implication CTF-C1.

### CTF-N1 — Relaxed adjacent-minimum certificate

**Status: $[\mathrm N]$; exact negative certificate against a stronger local
claim.** On row $(12,7)$,

```math
L_+=(0,0,0,1,0,1,0,0),
\qquad
L_-=(0,0,0,1,1,0,1,0)
```

produce arc types for which

```math
32(155)-27(183)=19,
\qquad
8(175)-9(155)=5,
\qquad
183\ge155\le175.
```

Thus a freely assembled relaxed two-edge path can have a local minimum at
$155$.

**Boundary.** The two arc types come from different bridges: they are not
adjacent arcs of one bridge and do not form a directed circuit. The
certificate therefore refutes only relaxed adjacent-minimum monotonicity, not
CTF-C2.

## 13. Open And Negative Disposition

### Active open interfaces

The open boundary consists of the following exact debts. None is available as
a theorem premise.

1. $[\mathrm O]$ **IA-R3.42 peel-debt absorption.** It remains open whether
   the exact alternative in Section 9 holds. IA-R3.42 proves only the peel
   identity, integrality of $U'$, and $b_t^J\in\{-2,-1,0,1\}$.

2. $[\mathrm O]$ **IA-R3.28 finite-map rigidity.** The directed-cycle
   implication is stated exactly in Section 9; IA-R3.28 proves only the state
   update.

3. $[\mathrm O]$ **Height-two neutral segments.** The classification
   problem is stated exactly in Section 9. IA-R5.15f handles only two
   internal sources, yielding $(1,1,3,-2)$ or its simultaneous sign reverse.

4. $[\mathrm O]$ **CTF-C1 vertical cap descent.** The exact conjectural
   implication is stated in CTF-C1. CTF-R1 gives the deletion and obstruction
   identities, not the implication.

5. $[\mathrm O]$ **CTF-C2 first-return circuit exclusion.** The exact
   conjectural implication is stated in CTF-C2. CTF-R2 and CTF-R3 construct
   and constrain the circuit but do not prove its global nonexistence.

6. $[\mathrm O]$ **IA-R4 interval-hull closure.** It remains open whether
   every remaining legal positive-circuit family satisfies, at some
   controlled radius $b$, the sufficient inequality

   ```math
   \operatorname{gap}_0
   +
   \sum_i\operatorname{wt}_i\ell_i^{[b]}
   >0.
   ```

   IA-R4.14--IA-R4.16 prove the interval residuals, coordinatewise lower hull,
   and the resulting exclusion once this inequality holds; they supply no
   row-uniform radius or universal verification of the inequality.

7. $[\mathrm O]$ **Legal inverse theorem for finite relation lattices.** For a declared
   finite exponent set $\mathcal E$, let

   ```math
   \mathcal L_{\mathcal E}
   :=
   \ker\left[
   (c_\ell)_{\ell\in\mathcal E}
   \longmapsto
   \sum_{\ell\in\mathcal E}c_\ell\gamma^\ell
   \pmod D
   \right].
   ```

   Because $\mathcal E$ is finite, this kernel is a finite-rank integral
   lattice and therefore has circuits and a Graver basis. What remains open
   is whether a bridge-realizable relation
   admits a conformal circuit decomposition whose summands all preserve
   interval legality, endpoint order, cap normalization, and bridge
   realizability. Ordinary lattice conformal generation preserves none of
   those four conditions automatically.

### Exact negative and insufficient mechanisms

Each item below states only the weakest implication actually refuted by its
certificate or finite panel.

1. $[\mathrm N]$ **Unconstrained all-legal direct loss.** By CBR-R1, neither
   CBR-R1.3 nor CBR-R1.4 admits an absolute positive lower-bound constant on
   every nonzero legal bridge. The counterfamily is not integer-admissible,
   so admissible-only and independently high-complexity bounds remain
   unrefuted.

2. $[\mathrm N]$ **Floor loss into a fixed basin.** The exact fixed-row minimum is

   ```math
   m_{\min}(n,u)
   =
   \frac{3^u-2^u}{2^n-3^u}.
   ```

   Along positive-$D$ near-critical rows with
   $\varepsilon_{n,u}\to0^+$, this minimum is unbounded. Therefore minimizing
   the word floor alone cannot place every row below one fixed positive basin
   threshold. This does not refute a basin argument supplemented by an
   arithmetic or localization restriction.

3. $[\mathrm E]$ **Uniform Mahler-size continuation of the two-Knight screen.** The legal
   two-interval polynomial family

   ```math
   Q_s(X)
   :=
   X^{16s}-X^{10s}+X^{6s}-X^{5s}+1
   ```

   has
   $\mathcal M(Q_s)=1.90179579265795\ldots$ for every $s\ge1$. It therefore
   exceeds the required uniform threshold
   $\mathcal M(Q)<1.5777\ldots$ at arbitrarily large degrees. Thus the direct
   Mahler-size continuation of the two-Knight resultant gate fails. This does not
   exclude a row-specific factor, residue-field, or reciprocal-band argument.

4. $[\mathrm E]$ **Coarse transported motifs as a selective screen.** By
   RT-E3, the coarse-key intersection predicate holds for all $6{,}087$
   conditioned survivors on $(485,306)$ and selects no proper subpopulation.
   This sampled nonselectivity says nothing about all rows or fully decorated
   motif tuples.

5. $[\mathrm E]$ **Radius at most two for the low-height interval hull.** RT-E1 contains five
   negative-base-gap records with $R_{\min}>1$, of which three have
   $R_{\min}>2$ and one has $R_{\min}=6$. Hence radii one and two do not
   exclude every negative record in that finite population. The panel does
   not refute the existence of some larger universal radius.

6. $[\mathrm E]$ **Legality or cap nesting without the full-zero premise.**
   CTF-E1 finds no proper cap zero, so legality and cap nesting alone do not
   imply the CTF-C1 conclusion. It also finds no full cap zero and therefore
   does not test CTF-C1 itself.

7. $[\mathrm N]$ **Freely mixed adjacent-minimum monotonicity.** CTF-N1
   gives a relaxed two-edge interior minimum using arcs from different
   $(12,7)$ bridges. They are not same-bridge adjacent and do not close a
   circuit, so CTF-C2 remains unrefuted.
