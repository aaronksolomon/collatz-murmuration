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

```math
\mathcal F_{\mathrm{canonical}}
=
\{\mathrm{IA\!-\!R1},\ldots,\mathrm{IA\!-\!R9}\},
\qquad
\mathcal F_{\mathrm{post}}
=
\{\mathrm{CTF\!-\!R1},\ldots,\mathrm{CTF\!-\!R4}\}.
```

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

```math
g_t=a_t+L_t-L_{t+1}\ge0.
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
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}
\left(1-2^{-L_t}\right).
```

```math
L^{[s]}=(L_t^{[s]})_{0\le t\le u_0},
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0,
\qquad
s\in\mathbb Z/d\mathbb Z.
```

```math
\operatorname{ent}_s
:=
\operatorname{ent}(w^{[s]}),
\qquad
\operatorname{end}_s
:=
\operatorname{end}(w^{[s]}).
```

```math
cu_0+kz_0=1,
\qquad
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]\big/(S^d-1,\ Y^{u_0}-2S^k),
\qquad
f_d:=2S^cY^{z_0}-3.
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
\operatorname{SNF}(C)
=
\operatorname{diag}(1,\ldots,1,|A-B|).
\tag{IA-R1.3}
```

```math
[\mathrm P]\qquad
\mathscr K_d/(f_d)
\cong
\mathbb Z/D\mathbb Z.
\tag{IA-R1.5}
```

*IA-R1.2, IA-R1.3, IA-R1.5 by exact interval cancellation, complementary-arc elimination, cyclic Smith reduction, and the unimodular temporal-to-sheet transform.*

## 3. IA-R2 — Legal Transfer, Boundary, And Green Geometry

```math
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
M:=\operatorname{ht}(L),
\qquad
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
\omega_t
:=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
\operatorname{wt}_\omega(J)
:=
\sum_{r\in J}\omega_{\pi(r)},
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
:=\nabla\mathbf r.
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
z_0<u_0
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
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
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
L\ne0,\quad
\operatorname{ht}(L)\le H,\\
D\mid\rho(L),\quad
w(L)\text{ least-period}
\end{gathered}
\right].
\tag{IA-R3.23}
```

*By IA-R3.23: coordinatewise maximal legal bridge, exact mechanical loss, and the four-quantum alternative.*

```math
\left\{
\bigl(2,(78,49)\bigr),
\bigl(3,(73,46)\bigr),
\bigl(4,(65,41)\bigr),
\bigl(\infty,(65,41)\bigr)
\right\}.
```

```math
(n_0,u_0,H)=(78,49,2)
\Longrightarrow
c_s^{\mathrm{sh}}\in\{-4,0,4\}.
```

*By exact formula evaluation of the legal loss envelope and positive-lift gate on reduced closest positive rows.*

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

```math
[\mathrm P/\mathrm I]\qquad
\frac{\mathsf U^2}{D_{\mathrm{red}}}
\le2^{71}
\Longrightarrow
\text{no nontrivial positive cycle on the reduced row}.
\tag{IA-R3.25}
```

*IA-R3.24, IA-R3.25 by a maximal-lift seam estimate and the imported verified positive basin.*

```math
[\mathrm P]\qquad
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

*By IA-R3.42: the exact dyadic valuations of positive dense repayment and direct substitution after removing its top binary digit.*

```math
\sum_{h=1}^M|\partial_zJ_h|\le2z,
```

## 5. IA-R4 — Positive Circuits And Interval Exclusion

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

*By IA-R5.10--IA-R5.12: closest-row slope localization, the span budget, continued-fraction separation, and the imported Gouillon estimate.*

```math
[\mathrm P]\qquad
\operatorname{ht}(L)=2,
\quad
I\text{ neutral with two internal sources}
\Longrightarrow
\left(
n(I),\ell(I),q_{\mathrm{first}},q_{\mathrm{last}}
\right)
=
(1,1,3,-2)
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
u_k^{\mathrm{ch}}
:=[kz^{-1}]_u,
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
:=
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
m_{\mathrm{mech}}(n,u)<2^{71}
\quad
(1\le u\le u_{\mathrm{top}}(n)).
\tag{IA-R7.3}
```

### IA-R8

```math
\begin{aligned}
\mathcal A_{\mathrm{IA}}
=\{&
\mathrm{IA\!-\!R1.0{:}R1.8},
\mathrm{IA\!-\!R2.0{:}R2.43},
\mathrm{IA\!-\!R3.0{:}R3.42},
\\
&
\mathrm{IA\!-\!R4.0{:}R4.16},
\mathrm{IA\!-\!R5.0{:}R5.17},
\mathrm{IA\!-\!R6.0{:}R6.22},
\\
&
\mathrm{IA\!-\!R7.0{:}R7.4},
\mathrm{IA\!-\!R8.0{:}R8.4},
\mathrm{IA\!-\!R9.0}
\}.
\end{aligned}
```

```math
[\mathrm P]\qquad
\begin{gathered}
\gcd(n,u)=1,\quad
D>0,\quad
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
\Longrightarrow
K=\Omega\!\left(\frac{u}{\log u}\right).
\tag{IA-R8.0e}
```

```math
J=\{1,3\},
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
J=\{1,3\}\text{ legal}
\Longrightarrow
D\nmid\rho(L_J).
\tag{IA-R8.4}
```

*IA-R6--IA-R8 by exact chord/resultant arithmetic, direct row-floor
certificates, unit-free boundary complexity, and exact cyclotomic two-cap
exclusion under their displayed family hypotheses.*

*By the proved IA-R3.29--IA-R3.33, IA-R6, IA-R7, and IA-R8 families under their displayed coprime, noncoprime, unit, low-height, prime-local, finite-field, and imported-estimate hypotheses.*

## 8. IA-R9 With Retained IA-R2.43 Companion

```math
[\mathrm I/\mathrm{CAP}]\qquad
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

```math
[\mathrm O]\qquad
\mathsf A_a^{\mathrm{br}}U'
=
d^-+b^J
\text{ with positive integral compatibility}
\Longrightarrow
\begin{cases}
\text{an interval-transfer exclusion, or}\\
\text{a positive integral height-}(M-1)\text{ repayment}.
\end{cases}
```

```math
[\mathrm O]\qquad
\text{every directed cycle of the legal quantized lifted-cylinder map}
\Longrightarrow
\text{a constant-block proper power}.
```

```math
[\mathrm O]\qquad
\text{every accepted height-two neutral core}
\Longrightarrow
\text{one of the already excluded local configurations}.
```

## 10. CTF-R1--CTF-R4 — Cap-Tower First Return

```math
D=2^n-3^u>0,
\qquad
\gcd(n,u)=1,
```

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
\widetilde L=L-e^{(h)}.
```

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
\qquad
\ell\ge1,
```

```math
\Theta_j=-3^j<0
\qquad(1\le j\le\ell),
```

```math
[\mathrm C]\qquad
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

```math
[\mathrm C]\qquad
\gcd(n,u)=1,
\quad
n=\lceil u\log_2 3\rceil,
\quad
u\ge67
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

*CTF-R2 by exact top-peel sign localization and interval contraction;

CTF-R2a by the closest-row prohibitions of $00$ and $111$.*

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
x_i:=\eta'_{t_i^{\mathrm{top}}},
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

```math
\sum_{h=1}^H\operatorname{comp}_{\mathrm{temp}}(h)
\le z,
\qquad
m+H\le z+1.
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
q\mid c_s^{\mathrm{sh}}
\quad(c_s^{\mathrm{sh}}\ne0)
\Longrightarrow
\operatorname{osc}(\boldsymbol\delta)
\ge q(\mathsf U+\mathsf V).
```

*CTF-R4 by the RT-R9 sheet-energy identity, the oscillation pairing bound,
and pointwise carry divisibility.*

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

## 11. Unabsorbed Historical Interfaces

```math
\mathcal H_{\mathrm{IAH}}
=
\left\{
\begin{aligned}
&
\mathrm{CRF\!-\!F8},
\mathrm{CRF\!-\!R18},
\mathrm{CRF\!-\!R19},
\mathrm{CRF\!-\!R20},
\mathrm{CRF\!-\!R22},
\mathrm{CRF\!-\!R23},
\\
&
\mathrm{CRF\!-\!R24},
\mathrm{CRF\!-\!R26},
\mathrm{CRF\!-\!R28},
\mathrm{CRF\!-\!R29},
\mathrm{CRF\!-\!R30},
\mathrm{CRF\!-\!R31},
\mathrm{CRF\!-\!R33},
\\
&
\mathrm{WU\!-\!R16},
\mathrm{WU\!-\!R17},
\mathrm{WU\!-\!R18},
\\
&
\mathrm{SP\!-\!R1},
\mathrm{SP\!-\!R5},
\mathrm{SP\!-\!R12},
\mathrm{SP\!-\!R13},
\mathrm{SP\!-\!R17},
\mathrm{SP\!-\!R20},
\mathrm{SP\!-\!R22},
\\
&
\mathrm{SP\!-\!R26},
\mathrm{SP\!-\!R27},
\mathrm{SP\!-\!R29},
\mathrm{SP\!-\!R36},
\mathrm{SP\!-\!R37},
\\
&
\mathrm{L1\!-\!R1},
\mathrm{L1\!-\!R3},
\mathrm{L1\!-\!R4},
\mathrm{L1\!-\!R7},
\mathrm{L1\!-\!R9},
\mathrm{L1\!-\!R10},
\mathrm{L1\!-\!R11},
\mathrm{L1\!-\!R12},
\\
&
\mathrm{L2\!-\!R19},
\mathrm{L2\!-\!R22},
\mathrm{L2\!-\!R24},
\mathrm{L2\!-\!R26},
\mathrm{L2\!-\!R29},
\mathrm{L2\!-\!R30},
\mathrm{L2\!-\!R31},
\mathrm{L2\!-\!R32},
\mathrm{L2\!-\!R33},
\\
&
\mathrm{CBR\!-\!R1},
\mathrm{CBR\!-\!C2}
\end{aligned}
\right\}.
```

```math
\mathcal H_{\mathrm{IAH}}
\centernot\Longrightarrow
\text{new canonical theorem family},
\qquad
\mathcal H_{\mathrm{IAH}}
\centernot\Longrightarrow
\text{general legal representative exclusion}.
```

```math
[\mathrm P]\qquad
W_{p_{\mathrm{sel}}}\le\Pi_{\mathrm{sel}}
\Longrightarrow
\left(
I_{p_{\mathrm{sel}}}
\cap(r_Q+\Pi_{\mathrm{sel}}\mathbb Z)=\varnothing
\iff
[\beta_{p_{\mathrm{sel}}}-r_Q]_{\Pi_{\mathrm{sel}}}
\ge W_{p_{\mathrm{sel}}}
\right).
\tag{SP-R13}
```

```math
\mathrm{SP\!-\!R13}
\centernot\Longleftrightarrow
\mathrm{WU\!-\!R17}.
```

*SP-R13 by exact one-residue interval arithmetic; the remaining IAH codes

retain only source-local interfaces not absorbed by IA-R1--IA-R9.*

```math
\begin{aligned}
\mathcal H_{\mathrm{comp}}
=\{&
\mathrm{CB\!-\!R1},
\mathrm{CB\!-\!R3},
\mathrm{CB\!-\!R5},
\mathrm{CB\!-\!R7},
\mathrm{CB\!-\!R9},
\mathrm{CB\!-\!R11},
\\
&
\mathrm{CBR\!-\!R2},
\mathrm{CBR\!-\!R3},
\mathrm{CBR\!-\!R4},
\mathrm{CBR\!-\!R5},
\mathrm{CBR\!-\!R6},
\mathrm{CBR\!-\!R8},
\mathrm{CBR\!-\!R9},
\\
&
\mathrm{CBR\!-\!R13},
\mathrm{CBR\!-\!R14},
\mathrm{CBR\!-\!R18.3},
\mathrm{CBR\!-\!R18.4},
\\
&
\mathrm{CRF\!-\!R5},
\mathrm{CRF\!-\!R6a},
\mathrm{CRF\!-\!R10},
\mathrm{CRF\!-\!R11},
\mathrm{CRF\!-\!R12},
\mathrm{CRF\!-\!R13},
\\
&
\mathrm{CRF\!-\!R16},
\mathrm{CRF\!-\!R17},
\mathrm{CRF\!-\!R32},
\mathrm{CRF\!-\!R36},
\mathrm{CRF\!-\!R48},
\\
&
\mathrm{L2\!-\!R4},
\mathrm{L2\!-\!R4A},
\mathrm{L2\!-\!R6},
\mathrm{L2\!-\!R12},
\mathrm{L2\!-\!R13},
\\
&
\mathrm{RBN\!-\!R1},
\mathrm{RBN\!-\!R2},
\mathrm{RBN\!-\!R3},
\mathrm{RBN\!-\!R5},
\mathrm{RBN\!-\!R6},
\mathrm{RBN\!-\!R8},
\mathrm{RBN\!-\!R9},
\mathrm{RBN\!-\!R11},
\\
&
\mathrm{RBN\!-\!R12a},
\mathrm{RBN\!-\!R12b},
\mathrm{RBN\!-\!R12c},
\mathrm{RBN\!-\!R12d},
\\
&
\mathrm{RE\!-\!R1},
\mathrm{RE\!-\!R4},
\mathrm{RT\!-\!R5},
\mathrm{RT\!-\!R11},
\mathrm{RT\!-\!R15},
\\
&
\mathrm{WFE\!-\!W5},
\mathrm{WFE\!-\!W8},
\mathrm{WFE\!-\!W9},
\mathrm{WFE\!-\!W10},
\\
&
\mathrm{WU\!-\!R1},
\mathrm{WU\!-\!R4},
\mathrm{WU\!-\!R5},
\mathrm{WU\!-\!R8},
\mathrm{WU\!-\!R10},
\mathrm{WU\!-\!R11},
\mathrm{WU\!-\!R15},
\mathrm{WU\!-\!R19}
\}.
\end{aligned}
```

```math
\mathcal H_{\mathrm{comp}}
\cap
\mathcal H_{\mathrm{IAH}}
=\varnothing,
\qquad
\mathcal H_{\mathrm{comp}}
\centernot\subseteq
\{\text{statements wholly absorbed by }\mathcal A_{\mathrm{IA}}\}.
```

## 12. Compressed Finite Records

```math
\begin{aligned}
\mathrm{WU\!-\!E1}:&
\quad
(n\le10^6),
\quad
(N_{\mathrm{catalog}},N_{\theta_{\mathrm{lock}}<1})
=(36,19),
\quad
(n\le18),
\quad
(N_{<},N_{=},N_{>})
=(8{,}413,2{,}331,3{,}462),
\\
\mathrm{WU\!-\!E2}:&
\quad
N_{\mathrm{primitive,\ nonintegral},\,n\le18}=26{,}787,
\quad
\min\max_j
\operatorname{dist}(\upsilon_j,\mathbb Z_{\ge0})
=\frac{128156}{255583}>\frac12,
\\
\mathrm{CBR\!-\!E2}:&
\quad
M\in\{1,2\},
\quad
\left[
\begin{aligned}
40\le n\le300:&\quad
(N_{\mathrm{sample}},N_{\mathrm{positive}})
=(155{,}220,3{,}739),\\
301\le n\le600:&\quad
(N_{\mathrm{sample}},N_{\mathrm{positive}})
=(144{,}000,2{,}135)
\end{aligned}
\right],
\quad
(N_{\mathrm{shared\ prime}},
N_{\mathrm{single\ chord}},
N_{\mathrm{not\ single\ chord}})
=(265,113,152),
\\
\mathrm{RT\!-\!E1}:&
\quad
N=5{,}874,
\quad
(\#R_{\min}^{-1}(0),\#R_{\min}^{-1}(1),
\#R_{\min}^{-1}(2),\#R_{\min}^{-1}(4),\#R_{\min}^{-1}(6))
=(5{,}852,17,2,2,1),
\\
\mathrm{RT\!-\!E2}:&
\quad
N=7{,}392,
\quad
(N_{\Sigma},N_c,N_{q\not\equiv\mathrm{const}},
N_{q\equiv\mathrm{const}})
=(3{,}944,3{,}332,10,106),
\quad
N_{\mathrm{heterogeneous\ closure}}=0.
\end{aligned}
```

```math
\begin{aligned}
\mathrm{WU\!-\!E3}:&
\quad
505\le n\le10^6,\quad
N_{\mathrm{rows}}=26,\quad
N_{\mathrm{cuts}}=130,
\\
&
\quad
N_{\mathrm{correct\ odd\ count}}=0,\quad
-29{,}399\le\Delta u\le-146,\quad
\max(\tau_B-B)=8,
\\
\mathrm{WU\!-\!E4}:&
\quad
N_{\mathrm{row/cut}}=9{,}548,\quad
\max C_B=12,
\\
\mathrm{PLC\!-\!E1}:&
\quad
n\le60,\quad z\le u<2z,\quad
\gcd(n,u)=1,\quad z\ge4,\quad
N_{\mathrm{rows}}=141,\quad
N_{\mathrm{caps}}=738{,}963,
\\
&
\quad
D\nmid R_2(Q_J),\quad
D\nmid R_3(Q_J),\quad
\forall J\ \exists p^e\parallel D:
a_p<e\ \land\ b_p<e,
\\
&
\quad
(N_{a_p<b_p},N_{a_p>b_p},N_{\mathrm{switch}})
=(18{,}093,18{,}035,73).
\end{aligned}
```

```math
\begin{aligned}
\mathrm{RT\!-\!E3}:&
\quad
(n,u)=(485,306),\quad
N_{\mathrm{sample}}=10{,}000,\quad
N_{\mathrm{positive}}=6{,}087,
\\
&
\quad
(N_{\mathrm{coarse\ match}},N_{\mathrm{complete\ key}},
N_{\mathrm{pin\ perfect}})
=(6{,}087,976,0),
\\
\mathrm{RT\!-\!E4}:&
\quad
(n,u)=(65,41),\quad
(M,\ell,N_{\mathrm{prefix}},N_{\mathrm{collision}})
\\
&
\quad
\in
\{(1,26,944{,}784,0),(2,21,1{,}534{,}626,0)\},
\\
\mathrm{RT\!-\!E5}:&
\quad
(n_0,u_0,N_L,N_{\chi},N_{\mathrm{nonsingleton}},
N_{\mathrm{closure},\,d\le13})
\\
&
\quad
\in
\left\{
\begin{aligned}
&(27,17,74{,}709,74{,}522,187,0),\\
&(29,18,209{,}034,209{,}034,0,0),\\
&(31,19,567{,}693,567{,}693,0,0),\\
&(34,21,2{,}455{,}272,2{,}455{,}272,0,0)
\end{aligned}
\right\},
\\
\mathrm{RT\!-\!E6}:&
\quad
(n_0,u_0)=(46,29),\quad
N_{\mathrm{windows}}=45,\quad
N_{\mathrm{boundary}}=333,
\\
&
\quad
N_{\mathrm{paths}}=16{,}300{,}071,\quad
N_{\mathrm{collision}\ (4D_{\mathrm{red}})}=0.
\end{aligned}
```

```math
\mathcal R_{\mathrm{CTF}}
=
\{(5,3),(7,4),(8,5),(12,7),(13,8),
(18,11),(21,13),(23,14),(27,17),(29,18)\}.
```

```math
\begin{aligned}
\mathrm{CTF\!-\!E1}:&
\quad
(H\le11),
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
(N_{\mathrm{occ}},N_{(A,B,Q)},N_{\mathrm{edge}},
N_{\mathrm{cycle}})
\\
&\quad
=(2{,}390{,}970,1{,}080{,}226,1{,}031{,}982,0),
\\
\mathrm{CTF\!-\!E4}:&
\quad
(N_{(A,B)},N_{\mathrm{pair}},N_{\det>0},N_{r=1},N_{r=2})
=(24,576,475,0,0).
\end{aligned}
```

```math
\mathrm{CTF\!-\!N1}:
\quad
32\cdot155-27\cdot183=19,
\quad
8\cdot175-9\cdot155=5,
\quad
183\ge155\le175,
```

```math
(n,u)=(12,7),
\qquad
L_+=(0,0,0,1,0,1,0,0),
\qquad
L_-=(0,0,0,1,1,0,1,0).
```

*WU-E1--WU-E4, CBR-E2, PLC-E1, RT-E1--RT-E6, CTF-E1--CTF-E4, and CTF-N1
by the displayed finite domains, exact arithmetic, exhaustive enumeration
where stated, and the declared seeded samples only.*

## 13. Disposition

```math
\begin{aligned}
\mathcal O
=\{&
\text{positive absorption of the IA-R3.42 debt},
\text{ nonconstant cycles of the IA-R3.28 map},
\\
&
\text{general accepted height-two neutral cores},
\mathrm{CTF\!-\!C1},
\mathrm{CTF\!-\!C2},
\\
&
\text{row-uniform closure of the IA-R4 interval hull},
\text{ legal conformal generation in finite relation lattices}
\}.
\end{aligned}
```

```math
\begin{aligned}
\mathcal N
=\{&
\text{unconstrained direct-loss lower bounds},
\text{ terminal floor plus a fixed basin},
\\
&
\text{Mahler measure alone},
\text{ coarse transported motifs},
\text{ fixed-radius universal pins},
\\
&
\text{legality or cap nesting without full obstruction zero},
\text{ freely mixed adjacent-minimum exclusion}
\}.
\end{aligned}
```

```math
[\mathrm H]\qquad
\mathcal C_0\subseteq\mathcal C_1\subseteq\cdots\subseteq\mathcal C_r,
\qquad
\mathcal C_0=\varnothing
\quad\text{may precede every test of a closure map on }\mathcal C_r.
\tag{Wall Effect}
```

```math
\text{Wall Effect}
\centernot\Longrightarrow
\text{an unbounded theorem}.
```
