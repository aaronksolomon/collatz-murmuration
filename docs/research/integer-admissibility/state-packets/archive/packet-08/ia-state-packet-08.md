# Integer Admissibility — State Packet 08

Status: task-neutral standalone research-state packet
Current through: 2026-07-30
Named-result boundary: canonical `IA-R1`--`IA-R9`; CTF through `CTF-R15c`; CTF empirical through `CTF-E18`. Later CTF codes are outside this packet.

Scope: proved state, finite evidence, open interfaces, and domain-shaping historical or closed routes; inclusion does not mark a route as active.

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

Result-code prefixes retain provenance while the statements themselves remain standalone: IA means **integer admissibility**, CTF **cap-tower first return**, CBR **central bridge**, CRF **constrained word--$\rho$ families**, SP **selector phase**, WU **wall unification**, PLC **prime-local coordination**, RT **resonant transfer**, RBN **reciprocal band and local norm**, CC **cycle bounds**, and WFE **word-floor exclusion**. A code used only in a historical disposition is a source identifier, not an unstated packet premise.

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

Write $[r]_m$ for the least residue of $r$ in $\{0,\ldots,m-1\}$. Temporal indices are cyclic modulo $u$, and physical indices are cyclic modulo $n$. A **maximum-rooted legal bridge** is an endpoint-displayed height array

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
\mathbf g:=(g_t)_{t\in\mathbb Z/u\mathbb Z},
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
\qquad
T(x):=T_{[x]_2}(x)
\quad(x\in\mathbb Z_{>0}).
```

The **trivial positive integer cycle** of $T$ is $\{1,2\}$; every other periodic orbit in $\mathbb Z_{>0}$ is **nontrivial**. For a least-period positive cycle, $n$ is its parity period and $u$ is its number of $T_1$ steps.

For a binary word $W=(W_0,\ldots,W_{N-1})$, set

```math
T_W:=T_{W_{N-1}}\circ\cdots\circ T_{W_0}.
```

If $w=(w_0,\ldots,w_{n-1})$ has $u$ one-bits, then

```math
T_w(x)
=
\frac{3^ux+\rho(w)}{2^n},
\qquad
\rho(L):=\rho(w(L)).
```

For $j\in\mathbb Z/n\mathbb Z$, let

```math
w^{(j)}:=(w_j,w_{j+1},\ldots,w_{j+n-1}),
\qquad
\rho_j(w):=\rho(w^{(j)}).
```

with subscripts reduced modulo $n$.

For a rooted binary block $W$ of length $N$, $\operatorname{ent}(W)$ is the unique least residue in $[0,2^N)$ whose first $N$ accelerated parities are $W$, and

```math
\operatorname{end}(W):=T_W(\operatorname{ent}(W)).
```

For a cyclic row word, let $R_j:=\operatorname{ent}(w^{(j)})$ be this least-cylinder entrance at physical phase $j$, let

```math
X_j:=\frac{\rho_j(w)}D,
\qquad
\upsilon_j:=\frac{X_j-R_j}{2^n},
```

and define the canonical physical carry $\kappa_j$ by

```math
R_{j+1}=T_{w_j}(R_j)+\kappa_j2^{n-1}.
```

A bridge is **integer-admissible** when $D\mid\rho(L)$. A cyclic word is **least-period** or **primitive** when it is not a proper power of a shorter cyclic word. These terms apply to a bridge through its reconstructed word $w(L)$.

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

Each $L^{[s]}$ is a maximum-rooted legal reduced bridge on $(n_0,u_0)$; cyclic operators and sums use its restriction to $0\le t<u_0$. Define

```math
\begin{gathered}
w^{[s]}:=w(L^{[s]}),\\
w^{\mathrm{cat}}
:=
w^{[0]}w^{[1]}\cdots w^{[d-1]},\\
\operatorname{ent}_s
:=
\operatorname{ent}(w^{[s]}),
\qquad
\operatorname{end}_s
:=
\operatorname{end}(w^{[s]}).
\end{gathered}
```

For a reduced-block tuple, its integral defect vector is the reduced rooted-loss vector

```math
\delta_s
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]};n_0,u_0),
\qquad
\boldsymbol\delta=(\delta_s)_{s\in\mathbb Z/d\mathbb Z}.
```

Choose $c,k\in\mathbb Z$ with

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

Here $C:\mathbb Z^m\to\mathbb Z^m$ is the cyclic transfer matrix $(Cy)_i=A_iy_{i+1}-B_iy_i$, and

```math
A:=\prod_{i=0}^{m-1}A_i,
\qquad
B:=\prod_{i=0}^{m-1}B_i.
```

Assume $m\ge1$, every $A_i$ is a nonnegative power of $2$, every $B_i$ is a nonnegative power of $3$, and $A\ne B$.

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

The two nonzero maps are

```math
[r]_{D_{\mathrm{cof}}}\longmapsto[D_{\mathrm{red}}r]_D,
\qquad
[r]_D\longmapsto[r]_{D_{\mathrm{red}}}.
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
\boldsymbol\delta
=
q\mathbf1+\mathsf A_d^{\mathrm{out}}\mathbf r,
\quad
q\in\mathbb Z,
\quad
\mathbf r\in\mathbb Z^d
\Longrightarrow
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

In IA-R3.18--IA-R3.28 assume $d>1$ and use a cyclic tuple of the maximum-rooted legal reduced blocks defined above. Call the tuple **cofactor-closed** when $D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)$, and **fully glued** when a common lift gauge gives $\widehat H_s=\widehat R_{s+1}$ for every $s$.

```math
\widehat R_s=\operatorname{ent}_s+\mathsf U k_s,
\qquad
\widehat H_s=\operatorname{end}_s+\mathsf V k_s.
```

For a constant seam $a$, its associated rational boundary orbit is

```math
x_s^{(a)}
:=
\widehat R_s+\frac{\mathsf U a}{D_{\mathrm{red}}}.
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
\left(x_s^{(a)}\right)_{s\in\mathbb Z/d\mathbb Z}
\in\mathbb Z^d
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
w^{\mathrm{cat}}=(w^{[0]})^d
\right)
\ \lor\
\operatorname{osc}(\boldsymbol\delta)
\ge4(\mathsf U+\mathsf V)
\right].
\tag{IA-R3.21}
```

*IA-R3.20, IA-R3.21 by the legal initial-cylinder residue, four-divisibility of sheet carries, quantized sheet work, and cylinder uniqueness in the zero-carry case.*

For $H\in\mathbb Z_{\ge0}$, put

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

The next statement is conditional on the imported computer-assisted theorem that every positive integer below $2^{71}$ reaches the trivial cycle.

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

Assume

```math
\begin{gathered}
\gcd(n,u)=1,\qquad
0<z<u,\qquad
L\ne0,\qquad
L\text{ maximum-rooted and legal},\\
D\mid\rho(L),\qquad
w(L)\text{ least-period},\qquad
M=\operatorname{ht}(L),\qquad
a_t\in\{0,1\},\\
U\in\mathbb Z_{>0}^u,\qquad
(\mathsf A_a^{\mathrm{br}}U)_t
=
2^{a_t+1}U_{t+1}-3U_t
=
d_t,
\qquad
d_t=2^{M-L_t},\qquad
v_2(U_t)=M-L_t.
\end{gathered}
```

Here $v_2$ is the $2$-adic valuation on nonzero integers. Define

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
U'\in\mathbb Z_{\ge0}^u,
\qquad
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

## 5. IA-R4 — Positive Circuits And Interval Exclusion

Fix $m\ge1$, positive integers $A_i,B_i$, and integral $\delta_i$, with indices cyclic modulo $m$.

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
L\text{ legal},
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

Under the IA-R5.9 hypotheses with $\operatorname{ht}(L)=2$, put

```math
r_t:=[tz]_u,
\qquad
q_t:=[X^{r_t}]Q_L^{\mathrm K},
```

and enumerate the nonzero source phases cyclically by

```math
0\le t_1^\star<\cdots<t_m^\star<u,
\qquad
t_{m+1}^\star:=t_1^\star+u.
```

The associated positive integral contracted system is

```math
\begin{gathered}
\ell_i:=t_{i+1}^\star-t_i^\star,\qquad
n_i^{\mathrm{sp}}
:=
\ell_i+\sum_{t=t_i^\star}^{t_{i+1}^\star-1}a_t,\qquad
y_i\in\mathbb Z_{>0},\\
2^{n_i^{\mathrm{sp}}}y_i
-
3^{\ell_{i+1}}y_{i+1}
=
q_{t_{i+1}^\star}
\quad(i\bmod m).
\end{gathered}
```

For a nonempty segment $I$ of consecutive equations, $n(I)$ and $\ell(I)$ are the corresponding sums of the dyadic and ternary exponents, and its integral source is defined by

```math
2^{n(I)}y_{\mathrm{in}}
-
3^{\ell(I)}y_{\mathrm{out}}
=
\operatorname{source}(I).
```

The segment is **neutral** exactly when $\operatorname{source}(I)=0$. If the eliminated source sum has exactly two nonzero internal summands, write $q_{\mathrm{first}}$ and $q_{\mathrm{last}}$ for their source coefficients in cyclic order; at height two,

```math
q_{\mathrm{first}},q_{\mathrm{last}}
\in\{\pm1,\pm2,\pm3\}.
```

```math
[\mathrm P]\qquad
I\text{ has exactly two internal sources},
\quad
\operatorname{source}(I)=0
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
0<z<u,
\qquad
q_{\mathrm K},k_{\mathrm K}\in\mathbb Z,
\qquad
q_{\mathrm K}u-k_{\mathrm K}n=1,
\qquad
\gamma
:=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}
\in(\mathbb Z/D\mathbb Z)^\times.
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

*IA-R6.2, IA-R6.4 by exact Knight-unit chord arithmetic and prime-power resonance.*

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

*IA-R7.0, IA-R7.1 by strict bit-insertion monotonicity and the direct mechanical-floor envelope.*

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

*By IA-R7.3: exact rational atanh enclosures for $\log2$ and $\log3$, interval continued-fraction arithmetic, and the IA-R7.1 threshold comparison on every $2\le n\le n_{\mathrm{cert}}$; IA-R7.0 gives the displayed all-row consequence.*

### IA-R8

Put

```math
\mathcal L:=n\log2-u\log3>0,
\qquad
c_{\mathrm{LF}}:=1+\frac2{\log3},
\qquad
C_{\mathrm G}:=7200(3.409+1.705)\log3<40{,}452.
```

The imported two-logarithm estimate used below is

```math
[\mathrm I]\qquad
\gcd(n,u)=1,\quad D>0,\quad0<z<u
\Longrightarrow
\log\mathcal L
\ge
-C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}.
\tag{RBN-R9.3}
```

*By RBN-R9.3: Gouillon's explicit lower bound for two logarithms in the displayed coprime positive-$D$ strip.*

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

*IA-R8.0d, IA-R8.0e by the displayed Gouillon estimate, unit-free integral repayment-gap packing, the exact boundary norm bound, and asymptotic rearrangement.*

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

*By IA-R8.4c: the exact cyclotomic resultant values and their incompatibility with the positive-$D$ modulus on the displayed legal two-cap domain.*

## 8. IA-R9 With Retained IA-R2.43 Companion

Let $X_{\mathrm{known}}$ mean that every positive integer $x<X_{\mathrm{known}}$ reaches the trivial cycle. The exact imported inputs are

```math
[\mathrm I]\qquad
X_{\mathrm{known}}=2^{71},
```

and Hercher's implication

```math
[\mathrm I]\qquad
X_{\mathrm{known}}>3\cdot2^{69}
\Longrightarrow
\left(
\text{nontrivial positive integer cycle}
\Longrightarrow
u>1.375\cdot10^{11}
\right).
```

Since $2^{71}>3\cdot2^{69}$ and $D>0$ gives $n>u\log_2 3$, these imports yield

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

Under IA-R3.42, write $\mathbf d=(d_t)_t$ and $\mathbf d^-=(d_t^-)_t$. Then $U\in\mathbb Z_{>0}^u$ satisfies $\mathsf A_a^{\mathrm{br}}U=\mathbf d$, while the exact top peel $U'=(U-\mathbf1_J)/2\in\mathbb Z_{\ge0}^u$ satisfies $\mathsf A_a^{\mathrm{br}}U'=\mathbf d^-+b^J$, where

```math
b_t^J\in\{-2,-1,0,1\}.
```

$[\mathrm N]$ **Exact formal boundary.** Current theory defines neither a universal correction class nor a universal exclusion/absorption predicate for $b^J$. Thus no quantified peel-absorption implication is part of the current state or available as a premise.

For the reduced row, let $\mathcal K_{\mathrm{red}}$ be the finite set of maximum-rooted legal reduced bridges and put

```math
\mathcal S
:=
\mathcal K_{\mathrm{red}}
\times
\left\{
0,\ldots,
\left\lfloor\frac{\mathsf V-1}{D_{\mathrm{red}}}\right\rfloor
\right\}.
```

Define the partial map $F:\mathcal S\rightharpoonup\mathcal S$ by

```math
\begin{gathered}
r(K,k):=\operatorname{end}(w(K))+\mathsf V k,\\
k':=\left\lfloor\frac{r(K,k)}{\mathsf U}\right\rfloor,
\qquad
e':=r(K,k)-\mathsf U k',\\
F(K,k):=(K',k')
\quad\Longleftrightarrow\quad
\operatorname{ent}(w(K'))=e'
\text{ for a legal reduced block }K'.
\end{gathered}
```

Cylinder uniqueness makes $K'$ unique when it exists, so $F$ is finite and partial. IA-R3.28 is exactly the transition equation for a fully glued tuple. Write $\operatorname{pr}_1(K,k):=K$. The open rigidity claim is

```math
[\mathrm O]\qquad
\forall\,(K,k)\in\mathcal S,\quad
\forall\,r\in\mathbb Z_{\ge1},\quad
F^r(K,k)=(K,k)
\Longrightarrow
\operatorname{pr}_1\!\left(F^j(K,k)\right)=K
\quad(0\le j<r).
```

For $d>1$, such a constant block orbit gives $w^{\mathrm{cat}}=(w(K))^d$, a proper power.

$[\mathrm N]$ **Exact formal boundary.** IA-R5.15f classifies neutral segments with exactly two internal sources. Current theory defines no quantified classification claim for neutral height-two segments with more internal sources.

## 10. Cap-Tower First Return

```math
D=2^n-3^u>0,
\qquad
\gcd(n,u)=1,
```

Let $L$ be a canonically maximum-rooted legal temporal bridge in the shared sense of Section 1, with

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

Throughout the CTF family, $[q]$ denotes the cokernel class declared in Section 1; it is not a scalar least-residue bracket.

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

For CTF-R1a, a **primitive nontrivial admissible object** means a nonzero maximum-rooted legal bridge $K$ with $D\mid\rho(K)$ and primitive reconstructed word $w(K)$; the established height-zero branch is excluded.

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

In CTF-R1b, $\operatorname{Cap}_{B-1}(L)$ means the full source $v^{\mathrm{temp}}(L)$ when $B-1\ge H$.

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

*CTF-R1, CTF-R1a, CTF-R1b, and CTF-R1c by legal superlevel deletion, the cyclic-character criterion, parity and valuation rigidity, minimal-height descent, and exact cokernel splitting of the top peel.*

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

All other entries of $q^{\mathrm{peel}}$ are nonnegative. Let $\ell\ge1$ be the distance from this entrance to the first positive source inside the entered top component. Put $A_r=2^{a_r+1}$ and $B_r=3$, and define

```math
\Theta_j
:=
\Theta_{[t,t+j)}(q^{\mathrm{peel}})
```

by the interval functional in Section 2. Then the proper prefix residuals and first repayment residual are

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

The first factorization is the internal-repayment case. The second and third are exit cases with final increment $a=0$ and $a=1$, respectively.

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

The first two listed cap types are internal and the last three are exits. Here $(A,B,q^{\mathrm{FR}})$ denotes one contracted cap's dyadic multiplier, ternary multiplier, and source; these local $A,B$ are not the full cyclic products from Section 2.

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

Here $\operatorname{Comp}_{\mathrm{cyc}}$ is the set of connected components in the cyclic temporal adjacency graph.

```math
\sum_{h=1}^H\operatorname{comp}_{\mathrm{temp}}(h)
\le z,
\qquad
m+H\le z+1,
\qquad
\min_{1\le h\le H}\operatorname{comp}_{\mathrm{temp}}(h)
\le\frac zH.
```

*CTF-R3 by positive first-return contraction, cyclic telescoping, and the canonical shifted-boundary coarea ledger.*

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

*CTF-R4 by the exact sheet-energy identity IA-R3.9, the oscillation pairing bound, and pointwise carry divisibility.*

### Extended exact CTF mechanics

Unless a theorem-local scope says otherwise, fix

```math
A:=\mathsf A_a^{\mathrm{br}},
\qquad
(Ax)_t:=2^{a_t+1}x_{t+1}-3x_t,
\qquad
a\in\{0,1\}^u,
\qquad
z:=\sum_ta_t,
\qquad
n:=u+z,
\qquad
D:=2^n-3^u>0,
```

with cyclic indices in $\mathbb Z/u\mathbb Z$. A normalized legal profile in this block satisfies

```math
L\in\mathbb Z_{\ge0}^u,
\qquad
\min_tL_t=0,
\qquad
L_{t+1}\le L_t+a_t,
\qquad
H:=\max_tL_t,
```

```math
v_t^{\mathrm{temp}}(L):=2^{H-L_t},
\qquad
y(L):=A^{-1}v^{\mathrm{temp}}(L)\in\mathbb Q_{>0}^u,
\qquad
\operatorname{cl}_A(q):=q+A\mathbb Z^u.
```

Here $[q]_2\in\{0,1\}^u$ means coordinatewise parity, whereas $[q]=\operatorname{cl}_A(q)$ is a cokernel class. Write $e_t^{\mathrm{coord}}$ for the $t$th standard coordinate vector and use target-minus-source differences $\Delta X:=\widetilde X-X$. The theorem-local scopes below replace the more restrictive coprime integral-repayment setup at the start of Section 10; those conditions are not inherited unless restated.

Let $L$ be a nonzero maximum-rooted legal bridge of least height among the primitive nontrivial admissible objects on one fixed coprime $(n,u)\ne(2,1)$, assume $H>0$, and retain the top-peel objects $e^{\mathrm{top}},v^-,b^{\mathrm{top}},\eta'$ defined above. Then

```math
[\mathrm P]\qquad
\begin{gathered}
D\nmid\operatorname{Char}_a(e^{\mathrm{top}}),
\qquad
[v^-]\ne0,
\qquad
[b^{\mathrm{top}}]\ne0,
\qquad
[v^-]+[b^{\mathrm{top}}]=0,
\\
AX=v^-\ \text{and}\ AY=b^{\mathrm{top}}
\text{ have no integral solutions},
\qquad
A\eta'=v^-+b^{\mathrm{top}},
\quad
\eta'\in\mathbb Z_{\ge0}^u.
\end{gathered}
\tag{CTF-R1d}
```

*CTF-R1d by CTF-R1a top-cap nonvanishing, CTF-R1c class splitting, and the CTF-R2 coupled peel.*

Assume $u\ge2$, $0<z<u$, $\gcd(n,u)=1$, a normalized legal $L$ with positive integral dense repayment $A\eta=v^{\mathrm{temp}}(L)$ and the first-return circuit

```math
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0,
\qquad
A_i=2^{p_i},
\qquad
B_i=3^{d_i}
\qquad(0\le i<m),
```

obtained from the binary-strip top-to-top construction above. For a consecutive block $I=[p,q)$, define

```math
A_I:=\prod_{j=p}^{q-1}A_j,
\qquad
B_I:=\prod_{j=p}^{q-1}B_j,
```

```math
q_I
:=
\sum_{j=p}^{q-1}
\left(\prod_{\ell=p}^{j-1}A_\ell\right)
q_j^{\mathrm{FR}}
\left(\prod_{\ell=j+1}^{q-1}B_\ell\right),
\qquad
A_Ix_q-B_Ix_p=q_I>0.
```

Choose $i_\star$ with $x_{i_\star}=\min_i x_i$ and put $I_r^-=[i_\star-r,i_\star)$ for $1\le r\le m$ and $I_s^+=[i_\star,i_\star+s)$ for $1\le s\le m$. Then

```math
[\mathrm C]\qquad
\begin{gathered}
A_{I_r^-}>B_{I_r^-},
\\
x_{i_\star}
\ge
\left\lceil\frac{q_{I_r^-}}{A_{I_r^-}-B_{I_r^-}}\right\rceil,
\qquad
x_{i_\star}
\equiv A_{I_r^-}^{-1}q_{I_r^-}\pmod{B_{I_r^-}},
\\
A_{I_s^+}>B_{I_s^+}
\Longrightarrow
\left[
x_{i_\star}
\le
\left\lfloor\frac{q_{I_s^+}}{A_{I_s^+}-B_{I_s^+}}\right\rfloor,
\quad
x_{i_\star}
\equiv-B_{I_s^+}^{-1}q_{I_s^+}\pmod{A_{I_s^+}}
\right],
\\
\exists s:\ A_{I_s^+}>B_{I_s^+},
\qquad
x_{i_\star}\in2\mathbb Z+1.
\end{gathered}
\tag{CTF-R3a}
```

The paired congruences select one CRT class modulo $B_{I_r^-}A_{I_s^+}$. On the hypothetical positive-cycle branch with $n\ge505$, also $1\le x_{i_\star}<2^n$. The radius-$r$ two-sided window at a circuit vertex is the paired block data $(A_I,B_I,q_I)$ for its length-$r$ backward and forward blocks; it is proper when $2r<m$.

Under the same circuit hypotheses, put

```math
\varepsilon_{n,u}:=n-u\log_2 3,
\qquad
\alpha:=2^{1/u},
\qquad
\vartheta:=2^{\varepsilon_{n,u}/u}=\frac{2^{n/u}}3,
```

```math
Y_{n,u,H}
:=
\frac{2^{H-1}}{3(\alpha-1)(\vartheta-1)},
\qquad
r_\star
:=
\max\left\{
1,\
1+\left\lfloor\log_6Y_{n,u,H}\right\rfloor
\right\}.
```

If $\ell_i$ is the distance from entrance $i$ to its first positive repayment, then

```math
[\mathrm C]\qquad
\begin{gathered}
0<\eta_t\le2Y_{n,u,H},
\qquad
1\le x_i\le Y_{n,u,H},
\\
m\le2r_\star
\quad\text{or every }x_i\text{ is uniquely determined by its proper
radius-}r_\star\text{ two-sided CRT window},
\\
\ell_i
\le
\left\lfloor
\log_4\left(\frac{3Y_{n,u,H}-1}{2}\right)
\right\rfloor.
\end{gathered}
\tag{CTF-R3b}
```

For an internal repayment, replace $2$ by $5$ in the last denominator.

Under the closest-row hypotheses $n=\lceil u\log_2 3\rceil$, $u\ge67$, and

```math
(A_i,B_i,q_i^{\mathrm{FR}})
\in
\{(8,9,1),(32,27,7),(8,9,5),(16,9,5),(32,27,23)\},
```

every positive integral circuit satisfies

```math
[\mathrm C]\qquad
x_{\min}\ge155;
\qquad
Y_{n,u,H}<155
\Longrightarrow
\text{no positive integral five-arc circuit}.
\tag{CTF-R3c}
```

*CTF-R3a by block contraction, extremality, and endpoint CRT; CTF-R3b by the positive bridge eigenfunctional and proper-window modulus growth; CTF-R3c by the six neighboring odd-endpoint CRT classes and successor exclusion.*

Assume $A\eta=v^{\mathrm{temp}}(L)$ with $\eta\in\mathbb Z_{>0}^u$ and the positive binary-strip top-to-top circuit displayed above. For every digit depth $B\ge1$, define coordinatewise

```math
\eta_{\mathrm{lo},t}^{(B)}:=[\eta_t]_{2^B},
\qquad
\eta_{\mathrm{hi},t}^{(B)}
:=\frac{\eta_t-\eta_{\mathrm{lo},t}^{(B)}}{2^B}\ge0,
```

```math
\eta=\eta_{\mathrm{lo}}^{(B)}+2^B\eta_{\mathrm{hi}}^{(B)},
\qquad
0\le\eta_{\mathrm{lo},t}^{(B)}<2^B,
\qquad
q_{\mathrm{dig}}^{(B)}:=A\eta_{\mathrm{hi}}^{(B)}.
```

Then

```math
[\mathrm C]\qquad
\begin{aligned}
v^{\mathrm{temp}}(L)
&=A\eta_{\mathrm{lo}}^{(B)}+2^Bq_{\mathrm{dig}}^{(B)},\\
q_{\mathrm{dig},t}^{(B)}
&=
\frac{
v_t^{\mathrm{temp}}(L)
-2^{a_t+1}\eta_{\mathrm{lo},t+1}^{(B)}
+3\eta_{\mathrm{lo},t}^{(B)}
}{2^B}.
\end{aligned}
\tag{CTF-R5}
```

At

```math
B_{\mathrm{dig}}
:=
1+\left\lfloor\log_2(2Y_{n,u,H})\right\rfloor,
```

one has $Y_{n,u,H}>2^H$, $B_{\mathrm{dig}}\ge H+2$, and $q_{\mathrm{dig},t}^{(B_{\mathrm{dig}})}\in\{-3,\ldots,3\}$, improved to $q_{\mathrm{dig},t}^{(B_{\mathrm{dig}})}\ge-1$ when $a_t=0$. The top entrances have zero high digit, so every top-to-top interval is a zero-boundary segment and decomposes uniquely into primitive nonnegative excursions; a departure has $(a_t,q_{\mathrm{dig},t}^{(B_{\mathrm{dig}})})=(0,2)$ and a return has $q_{\mathrm{dig},t}^{(B_{\mathrm{dig}})}=-3$. Here a primitive excursion is a zero-endpoint high-digit segment with strictly positive interior high digit.

For CTF-R5a assume in addition the positive-determinant binary strip $u\ge2$, $0<z<u$, $\gcd(u,z)=1$, and let $L$ be canonically rooted and legal. Define $\operatorname{Code}_B(L)\in\{0,\ldots,2^B-1\}^u$ uniquely by

```math
A\operatorname{Code}_B(L)
\equiv
v^{\mathrm{temp}}(L)
\pmod{2^B},
```

and define

```math
\operatorname{Debt}_B(L)
:=
\frac{v^{\mathrm{temp}}(L)-A\operatorname{Code}_B(L)}{2^B},
```

one has

```math
[\mathrm P]\qquad
\begin{gathered}
D\mid\operatorname{Char}_a(v^{\mathrm{temp}}(L))
\iff
\operatorname{Debt}_{B_{\mathrm{dig}}}(L)=0,
\\
D\mid\operatorname{Char}_a(v^{\mathrm{temp}}(L))
\Longrightarrow
\left[
\operatorname{Code}_{B_{\mathrm{dig}}}(L)=\eta,\quad
\eta_{\mathrm{hi}}^{(B_{\mathrm{dig}})}=0,\quad
q_{\mathrm{dig}}^{(B_{\mathrm{dig}})}=0
\right].
\end{gathered}
\tag{CTF-R5a}
```

For same-row, phase-aligned $L,\widetilde L$ and $B>\max\{\operatorname{ht}(L),\operatorname{ht}(\widetilde L)\}$, equality of their codes implies $L=\widetilde L$; on the integral sheet, their repayment vectors and all digit carries also agree.

Consequently, on the integer-admissible branch at the canonical depth $B_{\mathrm{dig}}$, every high-digit state and every digit carry is zero. The preceding primitive-excursion decomposition is a general conditional digit identity and is vacuous on this branch. In particular, the decorated local pattern

```math
(a,v^{\mathrm{temp}},q)=(011,111,(2,1,-3))
```

does not define an integral CTF-R5 excursion merely because it satisfies the local affine recurrence; it supplies neither an arbitrary-scale integral atom nor a legality-preserving contraction.

Return to this positive integral top-to-top circuit and put $M_{\mathrm{top}}:=\max_i\eta_{t_i^{\mathrm{top}}}$ and

```math
B_{\mathrm{top}}
:=
1+\left\lfloor
\log_2\max\{2^H,M_{\mathrm{top}}\}
\right\rfloor,
```

so $H<B_{\mathrm{top}}\le B_{\mathrm{dig}}$. At this depth, top entrances again have zero high digit; the carry alphabet and unique ordered primitive excursions are exactly as above with $B_{\mathrm{dig}}$ replaced by $B_{\mathrm{top}}$. Moreover

```math
[\mathrm C]\qquad
\eta_{\mathrm{hi}}^{(B_{\mathrm{top}})}\ne0
\iff
\max_t\eta_t\ge2^{B_{\mathrm{top}}}
>
\max\{2^H,M_{\mathrm{top}}\}.
\tag{CTF-R5b}
```

*CTF-R5 by Euclidean digit division and interval contraction; CTF-R5a by CTF-R3b, odd-modulus uniqueness, and source-code rigidity; CTF-R5b by the top-adaptive zero-boundary recurrence. None supplies a legality-preserving excursion deletion.*

For CTF-R6 temporarily let $A\in M_u(\mathbb Z)$ have odd determinant and $A\equiv I\pmod2$, and let $v\in\mathbb Z^u$. Initialize $P_0=0$, $Q_0^{\mathrm{mod}}=v$; for $B\ge1$, let $P_B\in\{0,\ldots,2^B-1\}^u$ be the unique solution of $AP_B\equiv v\pmod{2^B}$ and put

```math
Q_B^{\mathrm{mod}}:=\frac{v-AP_B}{2^B},
\qquad
b_B:=[Q_B^{\mathrm{mod}}]_2
\quad(B\ge0).
```

Then

```math
[\mathrm P]\qquad
\begin{gathered}
P_{B+1}=P_B+2^Bb_B,
\qquad
Q_{B+1}^{\mathrm{mod}}
=\frac{Q_B^{\mathrm{mod}}-Ab_B}{2},
\\
v=A\sum_{j=0}^{B-1}2^jb_j+2^BQ_B^{\mathrm{mod}},
\qquad
\operatorname{cl}_A(Q_B^{\mathrm{mod}})
=2^{-B}\operatorname{cl}_A(v).
\end{gathered}
\tag{CTF-R6}
```

For the canonical binary bridge and legal source, $b_0=e^{\mathrm{top}}$, $Q_1^{\mathrm{mod}}=q^{\mathrm{peel}}$, and $P_B\equiv A^{-1}\operatorname{Cap}_{B-1}(L)\pmod{2^B}$. If $B>H$, then

```math
-3\le Q_{B,t}^{\mathrm{mod}}\le3,
\qquad
a_t=0\Longrightarrow Q_{B,t}^{\mathrm{mod}}\ge-1.
```

One scale step expands a difference support $S$ only into $S\cup(S-1)$. On the positive rational-response locus,

```math
\operatorname{cl}_A(v)=0
\iff
Q_B^{\mathrm{mod}}=0\text{ for some }B.
```

```math
\operatorname{Step}_A^{\mathrm{debt}}(q)
:=\frac{q-A[q]_2}{2},
```

one has $\operatorname{Step}_A^{\mathrm{debt}}(Az) =A\lfloor z/2\rfloor$; hence its terminating basin inside $A\mathbb Z^u$ is exactly $A\mathbb Z_{\ge0}^u$.

Return to a positive rational response $y=A^{-1}v$ on one fixed indexed row and define

```math
Z_B^{\mathrm{ar}}:=\left\lfloor\frac y{2^B}\right\rfloor,
\qquad
\beta_B:=Z_B^{\mathrm{ar}}-2Z_{B+1}^{\mathrm{ar}}\in\{0,1\}^u,
\qquad
\operatorname{Carry}_B^{\mathrm{ar}}:=AZ_B^{\mathrm{ar}}.
```

The positive supports $\{t:Z_{B,t}^{\mathrm{ar}}>0\}$ are nested decreasing, and

```math
[\mathrm P]\qquad
\begin{gathered}
\operatorname{Carry}_{B+1}^{\mathrm{ar}}
=
\operatorname{Step}_A^{\mathrm{debt}}
(\operatorname{Carry}_B^{\mathrm{ar}}),
\\
Q_B^{\mathrm{mod}}=\operatorname{Carry}_B^{\mathrm{ar}}
\text{ for one }B
\iff
y\in\mathbb Z_{>0}^u
\iff
\text{equality holds for every }B,
\\
\operatorname{Sync}_{B+1}
=
\frac{\operatorname{Sync}_B-A(b_B-\beta_B)}2,
\qquad
\operatorname{Sync}_B
:=Q_B^{\mathrm{mod}}-\operatorname{Carry}_B^{\mathrm{ar}}.
\end{gathered}
\tag{CTF-R6a}
```

For two positive rational responses on one fixed odd-determinant indexed row, use target-minus-source differences. If $\Delta y:=\widetilde y-y\in\mathbb Z^u$, then

```math
[\mathrm P]\qquad
\begin{gathered}
\Delta Q_{B+1}^{\mathrm{mod}}
=
\frac{\Delta Q_B^{\mathrm{mod}}-A\Delta b_B}{2},
\qquad
A^{-1}\Delta Q_B^{\mathrm{mod}}\in\mathbb Z^u,
\\
\exists B_0\ \forall B\ge B_0:
\quad
\Delta P_B=\Delta y,\quad
\Delta Q_B^{\mathrm{mod}}=0,\quad
\Delta b_B=0.
\end{gathered}
\tag{CTF-R7}
```

For every nonempty cyclic interval $I=[s,t)$, use one of the three state/bit pairs

```math
(F_B,c_B)
\in
\left\{
(Q_B^{\mathrm{mod}},b_B),\
(\operatorname{Carry}_B^{\mathrm{ar}},\beta_B),\
(\operatorname{Sync}_B,b_B-\beta_B)
\right\}.
```

Then

```math
[\mathrm P]\qquad
\Theta_I(F_{B+1})
=
\frac{\Theta_I(F_B)-A_Ic_{B,t}+B_Ic_{B,s}}2.
\tag{CTF-R7a}
```

For every positive-height legal $L$ on a fixed positive-$D$ binary row, no integral-repayment hypothesis is needed for the deletion $\widetilde L=L-e^{(h)}$. With $v:=v^{\mathrm{temp}}(L)$, $y:=A^{-1}v$, and $\widetilde y:=A^{-1}v^{\mathrm{temp}}(\widetilde L)$,

```math
[\mathrm P]\qquad
\begin{gathered}
v^{\mathrm{temp}}(\widetilde L)=\frac{v+s^{(h)}}2,
\qquad
\widetilde y=\frac{y+A^{-1}s^{(h)}}2,
\qquad
0<\widetilde y<y,
\\
\operatorname{cl}_A(v^{\mathrm{temp}}(\widetilde L))
=\frac12\left(\operatorname{cl}_A(v)+\operatorname{cl}_A(s^{(h)})\right).
\end{gathered}
\tag{CTF-R7b}
```

For the same rational profile, put

```math
e:=e^{\mathrm{top}},
\qquad
q^{\mathrm{peel}}:=\frac{v-Ae}{2},
\qquad
x:=A^{-1}q^{\mathrm{peel}}=\frac{y-e}{2}.
```

At the cyclic top entrances $t_i$, let $I_i=[t_i,t_{i+1})$, $x_i:=x_{t_i}=y_{t_i}/2>0$, and $q_i^{\mathrm{FR}}:=\Theta_{I_i}(q^{\mathrm{peel}})$. Then

```math
[\mathrm P]\qquad
\begin{gathered}
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0,
\qquad
\frac{q_i^{\mathrm{FR}}}{B_i}\ge\frac19,
\\
\prod_i
\left(
1+\frac{q_i^{\mathrm{FR}}}{B_ix_i}
\right)
=\frac{2^n}{3^u}.
\end{gathered}
\tag{CTF-R7c}
```

The pin congruences and CRT windows require the synchronized integral sheet.

*CTF-R6 and CTF-R6a by unique dyadic lifting and coordinatewise binary division; CTF-R7 by same-class stabilization; CTF-R7a by interval contraction; CTF-R7b by legal deletion and positive Green geometry; CTF-R7c by source-side first repayment and cyclic telescoping.*

For CTF-R8 assume $D>1$. For $0\le s\le u$, define

```math
(\mathcal R_sx)_t:=x_{t+s},
\qquad
E_s(a):=\sum_{j=0}^{s-1}(a_j+1),
\qquad
\mu_s(a):=3^s2^{-E_s(a)}\pmod D.
```

Then indexed phase transport is exact:

```math
[\mathrm P]\qquad
\begin{gathered}
\mathsf A_{\mathcal R_sa}^{\mathrm{br}}\mathcal R_s
=
\mathcal R_s\mathsf A_a^{\mathrm{br}},
\qquad
(\mathsf A_{\mathcal R_sa}^{\mathrm{br}})^{-1}\mathcal R_s
=
\mathcal R_s(\mathsf A_a^{\mathrm{br}})^{-1},
\\
\operatorname{Char}_{\mathcal R_sa}(\mathcal R_sq)
\equiv
\mu_s(a)\operatorname{Char}_a(q)
\pmod D,
\\
\mu_{r+s}(a)
\equiv
\mu_r(\mathcal R_sa)\mu_s(a)\pmod D,
\qquad
\mu_u(a)\equiv1\pmod D.
\end{gathered}
\tag{CTF-R8}
```

The cocycle line has $r,s\ge0$ and $r+s\le u$. Within their stated domains, the scale fields transport by

```math
\begin{aligned}
\widetilde P_B&=\mathcal R_sP_B,
&
\widetilde Q_B^{\mathrm{mod}}&=\mathcal R_sQ_B^{\mathrm{mod}},
&
\widetilde b_B&=\mathcal R_sb_B,
\\
\widetilde Z_B^{\mathrm{ar}}&=\mathcal R_sZ_B^{\mathrm{ar}},
&
\widetilde{\operatorname{Carry}}_B^{\mathrm{ar}}
&=\mathcal R_s\operatorname{Carry}_B^{\mathrm{ar}},
&
\widetilde{\operatorname{Sync}}_B&=\mathcal R_s\operatorname{Sync}_B.
\end{aligned}
```

Thus zero-class status, additive class order, and simultaneously transported scale-field invariants are preserved.

For CTF-R8a assume additionally $\gcd(u,z)=1$, freeze the lower-mechanical clock

```math
a_t^{\mathrm{ref}}
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor,
```

and let $L$ be normalized and legal for this clock. Define

```math
g_t:=a_t^{\mathrm{ref}}+L_t-L_{t+1},
\qquad
C_k:=u\sum_{t=0}^{k-1}g_t-kz
\quad(0\le k<u).
```

The $C_k$ are pairwise distinct. Let

```math
s_*:=\operatorname*{arg\,max}_{0\le k<u}C_k,
\qquad
\mathbf g^{\mathrm{root}}:=\mathcal R_{s_*}\mathbf g,
\qquad
L_t^{\mathrm{root}}
:=
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}g_{r+s_*}
\quad(0\le t\le u),
```

and put

```math
H':=\max_tL_t^{\mathrm{root}},
\qquad
\chi^{\mathrm{src}}(L)
:=
\operatorname{Char}_{a^{\mathrm{ref}}}
(v^{\mathrm{temp}}(L)).
```

Then $L^{\mathrm{root}}\ge0$, $L_0^{\mathrm{root}}=L_u^{\mathrm{root}}=0$, and inverse phase $p\equiv-s_*\pmod u$ reconstructs $L$: put

```math
\mathbf g^{(p)}:=\mathcal R_p\mathbf g^{\mathrm{root}},
\qquad
d_0:=0,
\qquad
d_{t+1}:=d_t+a_t^{\mathrm{ref}}-g_t^{(p)},
\qquad
L_t=d_t-\min_{0\le j<u}d_j.
```

Moreover

```math
[\mathrm P]\qquad
\chi^{\mathrm{src}}(L^{\mathrm{root}})
\equiv
2^{H'-H+L_{s_*}}\mu_{s_*}(a^{\mathrm{ref}})
\chi^{\mathrm{src}}(L)
\pmod D.
\tag{CTF-R8a}
```

Negative exponents are read in $(\mathbb Z/D\mathbb Z)^\times$. Fixed-clock rerooting is not coordinate rotation and may change all derived source, cap, return, and scale fields.

For CTF-R9 let $K$ be any normalized legal profile on a fixed binary row and define, for $1\le h\le\operatorname{ht}(K)$,

```math
\mathcal D_hK:=K-\mathbf1_{\{K\ge h\}}.
```

For a normalized legal $L$ of height $H$ and $S\subseteq\{1,\ldots,H\}$, put

```math
c_S(x):=\left|S\cap\{1,\ldots,x\}\right|,
\qquad
L_t^S:=L_t-c_S(L_t).
```

If $(h_1,\ldots,h_m)$ orders $S$, the valid current threshold for the $i$th deletion is

```math
\widehat h_i
:=
h_i-\left|\{q<i:h_q<h_i\}\right|.
```

Every deletion order has endpoint $L^S$. Put

```math
N(K):=DA^{-1}v^{\mathrm{temp}}(K).
```

For $1\le j<k\le H$,

```math
[\mathrm P]\qquad
\begin{gathered}
\mathcal D_{k-1}\circ\mathcal D_j
=
\mathcal D_j\circ\mathcal D_k,
\qquad
\mathcal D_{\widehat h_m}\circ\cdots\circ
\mathcal D_{\widehat h_1}(L)=L^S,
\\
v_t^{\mathrm{temp}}(L^S)
=
2^{c_S(L_t)-|S|}v_t^{\mathrm{temp}}(L),
\\
\sum_i\Delta v_i^{\mathrm{temp}}
=
v^{\mathrm{temp}}(L^S)-v^{\mathrm{temp}}(L),
\qquad
\sum_i\Delta N_i
=
N(L^S)-N(L),
\\
\sum_i\operatorname{cl}_A(\Delta v_i^{\mathrm{temp}})
=
\operatorname{cl}_A
\left(
v^{\mathrm{temp}}(L^S)-v^{\mathrm{temp}}(L)
\right).
\end{gathered}
\tag{CTF-R9}
```

Here $\Delta v_i^{\mathrm{temp}}$ is the target-minus-source normalized source increment and $\Delta N_i:=DA^{-1}\Delta v_i^{\mathrm{temp}}$ along the adjusted deletion path. The map $S\mapsto L^S$ is injective, so this fixed-profile deletion closure is an oriented Boolean lattice.

For CTF-R10 fix two profiles on one positive-$D$ binary indexed row, use target-minus-source $\Delta$, and put

```math
v:=v^{\mathrm{temp}}(L),
\qquad
M:=DA^{-1}v\in\mathbb Z^u,
\qquad
\widetilde v:=v^{\mathrm{temp}}(\widetilde L),
\qquad
\widetilde M:=DA^{-1}\widetilde v,
\qquad
\Delta M:=\widetilde M-M.
```

For a common subdivision $I=J_1\cdots J_r$ in cyclic order, define

```math
W_k
:=
\left(\prod_{j<k}A_{J_j}\right)
\left(\prod_{j>k}B_{J_j}\right),
```

so the native interval data are reconstructed exactly. If $I_0,\ldots,I_{m-1}$ are the common-refinement intervals in cyclic order starting at $t_0$, use the same weight formula with $J_j=I_j$. Then

```math
[\mathrm P]\qquad
\begin{gathered}
A_I=\prod_kA_{J_k},
\qquad
B_I=\prod_kB_{J_k},
\qquad
\Theta_I(q)=\sum_kW_k\Theta_{J_k}(q),
\\
\Delta M_{t_0}
=
\sum_iW_i\Delta\Theta_{I_i}(v).
\end{gathered}
\tag{CTF-R10}
```

For positive-height profiles, the common refinement is the sorted union of their top-entrance boundaries. The peeled formula requires $p=(v-Ae^{\mathrm{top}})/2$ and the correction

```math
2\Delta\Theta_I(p)
=
\Delta\Theta_I(v)
-
\left(A_I\Delta e_t^{\mathrm{top}}
-B_I\Delta e_s^{\mathrm{top}}\right).
```

Only on the integral-response sheet do native arcs imply $B_ix_i\equiv-q_i^{\mathrm{FR}}\pmod{A_i}$ and $A_ix_{i+1}\equiv q_i^{\mathrm{FR}}\pmod{B_i}$.

For CTF-R11 discard the determinant-sign and response-integrality assumptions and instead assume

```math
u\ge2,
\qquad
0<z<u,
\qquad
\gcd(u,z)=1,
```

freeze $a^{\mathrm{ref}}$, and let $L'=L+\sigma\mathbf1_{\{j\}}$, $j\in\mathbb Z/u\mathbb Z$, $\sigma\in\{-1,+1\}$, with both $L,L'$ normalized and legal. If the source is stored by its canonical rooted gap $\bar{\mathbf g}$ and inverse phase $p_0$, reconstruct $\mathbf g=\mathcal R_{p_0}\bar{\mathbf g}$. The accepted edit gives

```math
[\mathrm P]\qquad
g'_t
=
g_t+\sigma
\left(
\mathbf1_{\{t=j\}}-\mathbf1_{\{t=j-1\}}
\right).
\tag{CTF-R11}
```

The normalized target presentation is recovered from

```math
P_k^{\mathrm{norm}}
:=
\sum_{t=0}^{k-1}(a_t^{\mathrm{ref}}-g'_t),
\qquad
L'_k
:=
P_k^{\mathrm{norm}}
-
\min_{0\le r<u}P_r^{\mathrm{norm}}.
```

For

```math
C'_k:=u\sum_{t=0}^{k-1}g'_t-kz,
\qquad
s':=\operatorname*{arg\,max}_{0\le k<u}C'_k,
```

the maximizer is unique, $\bar{\mathbf g}'=\mathcal R_{s'}\mathbf g'$, $p'\equiv-s'\pmod u$, and

```math
L_t^{\prime,\mathrm{root}}
=
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}\bar g'_r.
```

Thus

```math
H^{\prime,\mathrm{root}}
:=
\max_tL_t^{\prime,\mathrm{root}},
\qquad
e_t^{\prime,\mathrm{root}}
:=
\mathbf1_{\{
L_t^{\prime,\mathrm{root}}=H^{\prime,\mathrm{root}}
\}}.
```

For a finite integer block $\mathbf d$, let

```math
\mathcal E(\mathbf d)
:=
(\ell,\operatorname{Tot},\operatorname{Lo},
\operatorname{Hi},\operatorname{ArgHi}),
```

where $\ell$ is length, $\operatorname{Tot}$ is the total, $\operatorname{Lo}$ and $\operatorname{Hi}$ are the minimum and maximum prefix sums including the empty prefix, and $\operatorname{ArgHi}$ is the earliest maximizing prefix. If $E_i=(\ell_i,T_i,m_i,M_i,r_i)$, define

```math
E_1\otimes E_2
:=
\left(
\ell_1+\ell_2,\
T_1+T_2,\
\min\{m_1,T_1+m_2\},\
\max\{M_1,T_1+M_2\},\
r
\right),
```

```math
r
:=
\begin{cases}
r_1,&M_1\ge T_1+M_2,\\
\ell_1+r_2,&M_1<T_1+M_2.
\end{cases}
```

This law is associative with identity $(0,0,0,0,0)$. An associative prefix-extrema tree has $O(u)$ build time and storage. Its two leaf updates and target-root query use $O(\log u)$ time and $O(\log u)$ new nodes. Materializing all rooted levels or the complete top mask requires $O(u)$ time, including its $\Omega(u)$ output cost; the logarithmic query is not a locality claim.

*CTF-R8 and CTF-R8a by operator conjugacy and the centered-walk cycle lemma; CTF-R9 by adjusted layer-deletion commutation and telescoping; CTF-R10 by associative interval composition; CTF-R11 by a two-leaf prefix-extrema update.*

For any integral $A$ with odd determinant and $A\equiv I\pmod2$, define

```math
\operatorname{FD}_A^-
:=
\{q\in\mathbb Z^u:A^{-1}q\in(-1,0]^u\}
```

and let $\operatorname{rep}_A^-(c)$ be its unique representative of $c\in\operatorname{coker}A$. Then

```math
\operatorname{Step}_A^{\mathrm{debt}}(q)
:=
\frac{q-A[q]_2}{2}.
```

```math
[\mathrm P]\qquad
\operatorname{Step}_A^{\mathrm{debt}}
\left(\operatorname{rep}_A^-(c)\right)
=
\operatorname{rep}_A^-(2^{-1}c).
\tag{CTF-R12}
```

For the canonical positive-$D$ binary bridge, let $v\in\mathbb Z^u$ satisfy $A^{-1}v\in\mathbb Q_{>0}^u$. Then

```math
Q_B^{\mathrm{mod}}
=
\operatorname{rep}_A^-
\left(
2^{-B}\operatorname{cl}_A(v)
\right)
```

for all sufficiently large $B$, with eventual alphabet

```math
a_t=0\Longrightarrow Q_{B,t}^{\mathrm{mod}}\in\{-1,0,1,2\},
\qquad
a_t=1\Longrightarrow Q_{B,t}^{\mathrm{mod}}\in\{-3,-2,-1,0,1,2\}.
```

Since $\operatorname{coker}A\cong\mathbb Z/D\mathbb Z$, a class of additive order $m\mid D$ has exact vector period $\operatorname{ord}_m(2)$. With $\operatorname{ord}_1(2):=1$,

```math
\operatorname{FD}_A^-
=
\bigsqcup_{m\mid D}
\frac{\varphi(m)}{\operatorname{ord}_m(2)}
\text{ cycles of length }\operatorname{ord}_m(2).
```

Thus the eventual debt dynamics is a permutation, not a strict-descent mechanism.

For CTF-R12a let $y,\widetilde y\in\mathbb Q_{>0}^u$ be responses on one fixed indexed bridge row with $\Delta y:=\widetilde y-y\in\mathbb Z^u$. Choose $B_0$ such that $\Delta Q_B^{\mathrm{mod}}=\Delta b_B=0$ for every $B\ge B_0$, and set $S:=\operatorname{supp}(\Delta Q_0^{\mathrm{mod}})$. Then

```math
[\mathrm P]\qquad
\begin{gathered}
\Delta y
=
\sum_{B=0}^{B_0-1}2^B(\widetilde b_B-b_B),
\qquad
\widetilde b_B-b_B\in\{-1,0,1\}^u,
\\
\operatorname{supp}(\Delta Q_B^{\mathrm{mod}})
\subseteq
\bigcup_{j=0}^B(S-j),
\qquad
\operatorname{supp}(\Delta b_B)
\subseteq
\operatorname{supp}(\Delta Q_B^{\mathrm{mod}}).
\end{gathered}
\tag{CTF-R12a}
```

*CTF-R12 by half-open fundamental-domain uniqueness and the cyclic cokernel classification; CTF-R12a by CTF-R6 reconstruction and finite same-class coalescence.*

For the structural clauses of CTF-R13, retain only a fixed binary bridge clock; the obstruction clauses additionally assume its positive-$D$ operator. Display the root twice and define

```math
\operatorname{Legal}(a)
:=
\left\{
L:
L_0=L_u=0,\qquad
L_t\in\mathbb Z_{\ge0},\
L_{t+1}\le L_t+a_t\ (0\le t<u)
\right\}.
```

Pointwise minimum and maximum make this a finite distributive lattice. Put

```math
U_t:=\sum_{r=0}^{t-1}a_r.
```

The finite legality poset has cells

```math
(t,h),
\qquad
1\le t<u,
\qquad
1\le h\le U_t,
```

with vertical relations $(t,h-1)\prec(t,h)$ for $h>1$ and slanted relations

```math
(t,h-a_t)\prec(t+1,h)
\qquad
(1\le t<u-1,\ h>a_t).
```

The map $L\mapsto I(L):=\{(t,h):1\le h\le L_t\}$ is a lattice isomorphism onto its order ideals. At one common height $H_{\mathrm{hom}}\ge z$, define

```math
v_t^{\mathrm{temp},[H_{\mathrm{hom}}]}(L)
:=
2^{H_{\mathrm{hom}}-L_t},
\qquad
\operatorname{Obs}_{H_{\mathrm{hom}}}(L)
:=
\operatorname{cl}_A
\left(
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L)
\right).
```

Then

```math
[\mathrm P]\qquad
\begin{gathered}
\operatorname{Obs}_{H_{\mathrm{hom}}}(L\wedge M)
+
\operatorname{Obs}_{H_{\mathrm{hom}}}(L\vee M)
=
\operatorname{Obs}_{H_{\mathrm{hom}}}(L)
+
\operatorname{Obs}_{H_{\mathrm{hom}}}(M),
\\
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L)
=
2^{H_{\mathrm{hom}}}\mathbf1
-
\sum_{(t,h)\in I(L)}
2^{H_{\mathrm{hom}}-h}e_t^{\mathrm{coord}},
\\
\operatorname{cl}_A
\left(
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L)
\right)=0
\iff
\operatorname{cl}_A(v^{\mathrm{temp}}(L))=0,
\\
\operatorname{Obs}_{H_{\mathrm{hom}}}(L)=0
\iff
\sum_{(t,h)\in I(L)}
2^{-h}\operatorname{cl}_A(e_t^{\mathrm{coord}})
=
\operatorname{cl}_A(\mathbf1).
\end{gathered}
\tag{CTF-R13}
```

Every upward cover adds a unique cell $(t,h)$ and is characterized by

```math
h=L_t+1,
\qquad
h\le L_{t-1}+a_{t-1},
\qquad
L_t^+=L_t+1,
\qquad
L_{t'}^+=L_{t'}\ (t'\ne t).
```

For each poset cell $c=(t,h)$, put

```math
L_{t'}^{\downarrow c}
:=
\begin{cases}
\max\{0,h-U_t+U_{t'}\},&1\le t'\le t,\\
0,&t'=0\text{ or }t<t'\le u.
\end{cases}
```

Then $I(L^{\downarrow c})=\mathord\downarrow c$, the nonzero join-irreducibles are exactly these profiles, and

```math
L
=
\bigvee_{c\in\operatorname{Max}I(L)}
L^{\downarrow c}.
```

At common height $H_{\mathrm{hom}}\ge z$, the cover charge is

```math
[\mathrm P]\qquad
\begin{gathered}
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L^+)
-
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L)
=
-2^{H_{\mathrm{hom}}-h}e_t^{\mathrm{coord}},
\\
\operatorname{Obs}_{H_{\mathrm{hom}}}(L^+)
-
\operatorname{Obs}_{H_{\mathrm{hom}}}(L)
=
-2^{H_{\mathrm{hom}}-h}
\operatorname{cl}_A(e_t^{\mathrm{coord}}),
\\
\operatorname{ord}
\left(
-2^{H_{\mathrm{hom}}-h}
\operatorname{cl}_A(e_t^{\mathrm{coord}})
\right)
=D.
\end{gathered}
\tag{CTF-R13a}
```

Thus no legal cover is neutral when $D>1$.

For CTF-R13b let $G:=\operatorname{ht}(L)>0$, $1\le h_0\le G$, $k:=G-h_0$, and define

```math
\mathcal D_{h_0}L:=L-\mathbf1_{\{L\ge h_0\}},
\qquad
\operatorname{Ribbon}_{h_0}(L)
:=
\{(t,L_t):1\le t<u,\ L_t\ge h_0\}.
```

Then $I(\mathcal D_{h_0}L)=I(L)\setminus\operatorname{Ribbon}_{h_0}(L)$ and

```math
\begin{aligned}
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(\mathcal D_{h_0}L)
-
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L)
&=
2^{H_{\mathrm{hom}}-G}\operatorname{Cap}_k(L),
\\
\operatorname{Obs}_{H_{\mathrm{hom}}}(\mathcal D_{h_0}L)
-
\operatorname{Obs}_{H_{\mathrm{hom}}}(L)
&=
2^{H_{\mathrm{hom}}-G}
\operatorname{cl}_A(\operatorname{Cap}_k(L)).
\end{aligned}
```

Define

```math
\mathcal Z_{H_{\mathrm{hom}}}
:=
\{L\in\operatorname{Legal}(a):
\operatorname{Obs}_{H_{\mathrm{hom}}}(L)=0\}.
```

If $\mathcal Z_{H_{\mathrm{hom}}}\ne\varnothing$ and $\operatorname{Obs}_{H_{\mathrm{hom}}}(0)\ne0$, this finite fiber has an inclusion-minimal nonzero member $L_*$, and

```math
[\mathrm C]\qquad
\begin{gathered}
M\in\operatorname{Legal}(a),\quad M<L_*
\Longrightarrow
\operatorname{Obs}_{H_{\mathrm{hom}}}(M)\ne0,
\\
\operatorname{cl}_A(\operatorname{Cap}_k(L_*))\ne0
\qquad
(0\le k<\operatorname{ht}(L_*)).
\end{gathered}
\tag{CTF-R13b}
```

Thus inclusion-minimal zero ideals are cap-primitive; this does not imply height minimality, uniqueness, or exchange indecomposability. Here **cap-primitive** means $\operatorname{cl}_A(\operatorname{Cap}_k(L))\ne0$ for every $0\le k<\operatorname{ht}(L)$.

For CTF-R13c discard the determinant-sign condition: let $u,z\ge1$, $z\le u$, $\gcd(u,z)=1$, $n=u+z$, and let $a$ be the lower-mechanical increment word. Then

```math
[\mathrm P]\qquad
\begin{gathered}
\#\operatorname{Legal}(a)
=
\frac1u\binom{n-1}{u-1}
=
\frac1n\binom{n}{u},
\\
\#\operatorname{Legal}_{>0}(a)
:=
\#\bigl(\operatorname{Legal}(a)\setminus\{0\}\bigr)
=
\frac1n\binom{n}{u}-1.
\end{gathered}
\tag{CTF-R13c}
```

Thus the first count includes the zero profile. For any sequence of these coprime rows with $n\to\infty$, put $\theta_n:=u/n$ and assume $0<\epsilon_{\mathrm{dens}}<1/2$ and $\epsilon_{\mathrm{dens}}\le\theta_n\le1-\epsilon_{\mathrm{dens}}$. Define

```math
\operatorname{Ent}_2(\theta)
:=
-\theta\log_2\theta
-(1-\theta)\log_2(1-\theta).
```

Uniformly on this domain,

```math
\log_2\#\operatorname{Legal}(a)
=
n\operatorname{Ent}_2(\theta_n)
-\frac32\log_2n
-\frac12\log_2
\left(
2\pi\theta_n(1-\theta_n)
\right)
+O_{\epsilon_{\mathrm{dens}}}(n^{-1}).
```

If additionally $\mathcal L_{n,u}:=n\log2-u\log3>0$, so $D=2^n-3^u>0$, the imported proved CC-R11 bound states

```math
[\mathrm I]\qquad
10^{-3}n^{-13.3}2^n<D<2^n.
\tag{CC-R11}
```

*By CC-R11: the explicit Rhin two-logarithm estimate and $D=2^n(1-e^{-\mathcal L_{n,u}})$.*

Consequently, for each fixed $m\in\mathbb Z_{>0}$,

```math
\log_2
\frac{\#\operatorname{Legal}(a)^m}{D}
=
n\left(m\operatorname{Ent}_2(\theta_n)-1\right)
+O_{\epsilon_{\mathrm{dens}},m}(\log n).
```

These are cardinality budgets, not equidistribution or collision theorems.

*CTF-R13 by ideal-lattice equivalence and coordinatewise valuation; CTF-R13a by cover classification and the unit bridge character; CTF-R13b by ribbon deletion and finite minimality; CTF-R13c by the cycle lemma, stars and bars, Stirling, and CC-R11.*

For CTF-R14 let $L$ be normalized and legal on the fixed positive-$D$ binary row, with height $H$. For $0\le k\le H$, define

```math
e^{[k]}:=\mathbf1_{\{H-L=k\}},
\qquad
\operatorname{Cap}_{-1}(L):=0,
```

```math
\operatorname{Cap}_k(L)
:=
\operatorname{Cap}_{k-1}(L)+2^ke^{[k]},
\qquad
\operatorname{NCap}_k(L)
:=
2^{-k}\operatorname{cl}_A(\operatorname{Cap}_k(L)).
```

Set $\operatorname{NCap}_{-1}(L):=0$. Then, for $0\le k\le H$,

```math
[\mathrm P]\qquad
\operatorname{NCap}_k(L)
=
\frac12\operatorname{NCap}_{k-1}(L)
+
\operatorname{cl}_A(e^{[k]}).
\tag{CTF-R14}
```

If $\operatorname{cl}_A(v^{\mathrm{temp}}(L))=0$ and $L$ is cap-primitive, then

```math
\operatorname{NCap}_{-1}(L)
=
\operatorname{NCap}_H(L)
=0,
\qquad
\operatorname{NCap}_k(L)\ne0
\quad(0\le k<H).
```

Define every $k=-1$ object below to be zero and, for $0\le k\le H$, put

```math
\operatorname{RespCap}_k:=A^{-1}\operatorname{Cap}_k(L),
\qquad
\operatorname{CeilCap}_k:=\left\lceil\operatorname{RespCap}_k\right\rceil,
```

```math
\operatorname{Flow}_k
:=
\operatorname{CeilCap}_k-\operatorname{CeilCap}_{k-1},
\qquad
\operatorname{Debt}_k^+
:=
A\operatorname{CeilCap}_k-\operatorname{Cap}_k(L).
```

Positive Green monotonicity and exact subtraction give

```math
\operatorname{Flow}_k\in\mathbb Z_{\ge0}^u,
\qquad
2^ke^{[k]}
=
A\operatorname{Flow}_k
+
\operatorname{Debt}_{k-1}^+
-
\operatorname{Debt}_k^+.
```

Moreover,

```math
\begin{aligned}
a_t=0
&\Longrightarrow
\operatorname{Debt}_{k,t}^+\in\{-2,-1,0,1\},
\\
a_t=1
&\Longrightarrow
\operatorname{Debt}_{k,t}^+\in\{-2,-1,0,1,2,3\},
\end{aligned}
```

```math
\operatorname{Debt}_k^+=0
\iff
A^{-1}\operatorname{Cap}_k(L)\in\mathbb Z^u
\iff
\operatorname{cl}_A(\operatorname{Cap}_k(L))=0.
```

If $A^{-1}v^{\mathrm{temp}}(L)=\eta\in\mathbb Z_{>0}^u$, then

```math
\sum_{k=0}^H\operatorname{Flow}_k=\eta.
```

For every nonempty cyclic interval $I=[s,t)$, define

```math
\operatorname{GapDebt}_{k,I}(L)
:=
\Theta_I(\operatorname{Debt}_k^+).
```

It satisfies $-B_I<\operatorname{GapDebt}_{k,I}(L)<A_I$. If $e^{[k]}$ vanishes on $I$, then

```math
\begin{gathered}
A_I\operatorname{Flow}_{k,t}
-
B_I\operatorname{Flow}_{k,s}
=
\operatorname{GapDebt}_{k,I}
-
\operatorname{GapDebt}_{k-1,I},
\\
B_I\operatorname{Flow}_{k,s}
\equiv
-
\left(
\operatorname{GapDebt}_{k,I}
-
\operatorname{GapDebt}_{k-1,I}
\right)
\pmod{A_I},
\\
A_I\operatorname{Flow}_{k,t}
\equiv
\operatorname{GapDebt}_{k,I}
-
\operatorname{GapDebt}_{k-1,I}
\pmod{B_I}.
\end{gathered}
```

These formulas do not make the wall alphabet uniform in the row and do not exclude a cap-primitive zero tower.

For CTF-R14a let $L$ have positive height $H$ and let

```math
L^{\langle k\rangle}
:=
L-\mathbf1_{\{L\ge H-k\}}
\qquad(0\le k<H).
```

If two distinct proper raw cap classes collide, define

```math
Z
:=
A^{-1}
\left(
\operatorname{Cap}_j(L)-\operatorname{Cap}_i(L)
\right).
```

Then

```math
[\mathrm P]\qquad
\begin{gathered}
0\le i<j<H,
\qquad
\operatorname{cl}_A(\operatorname{Cap}_i(L))
=
\operatorname{cl}_A(\operatorname{Cap}_j(L))
\\
\Longrightarrow
\left[
Z\in2\mathbb Z_{>0}^u,\quad
\operatorname{cl}_A(v^{\mathrm{temp}}(L^{\langle i\rangle}))
=
\operatorname{cl}_A(v^{\mathrm{temp}}(L^{\langle j\rangle})),\quad
A^{-1}v^{\mathrm{temp}}(L^{\langle j\rangle})
-
A^{-1}v^{\mathrm{temp}}(L^{\langle i\rangle})
=\frac Z2\in\mathbb Z_{>0}^u
\right].
\end{gathered}
\tag{CTF-R14a}
```

Both children are legal of height $H-1$. A normalized-state or projected collision does not meet the raw-class hypothesis, and the sibling exchange alone gives no legal decomposition.

*CTF-R14 by cap-layer normalization, canonical representatives, positive Green monotonicity, and interval contraction; CTF-R14a by raw-class equality, odd-cokernel division, and strict positive Green geometry.*

For CTF-R15 assume the positive integral CTF-R2--CTF-R3 branch and put $X_t^{\mathrm{odd}}:=2^{L_t-H}\eta_t$. For $1\le h\le H$, let $J_h:=\{t:L_t\ge h\}$; if $E$ is a nonempty union of cyclic components of $J_h$, put $e_E:=\mathbf1_E$, $s_E:=v^{\mathrm{temp}}(L)e_E$, and $L^E:=L-e_E$. Then, at every common height $H_{\mathrm{hom}}\ge H$,

```math
[\mathrm C]\qquad
\begin{gathered}
X_t^{\mathrm{odd}}\in2\mathbb Z_{\ge0}+1,
\qquad
2^{g_t+1}X_{t+1}^{\mathrm{odd}}-3X_t^{\mathrm{odd}}=1,
\qquad
x_i=X_{t_i}^{\mathrm{odd}}\equiv3\pmod4,
\\
L^E\text{ is legal and canonically rooted},
\\
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L^E)
-
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L)
=
2^{H_{\mathrm{hom}}-H}s_E,
\\
\operatorname{Obs}_{H_{\mathrm{hom}}}(L)=0
\Longrightarrow
\left[
\operatorname{Obs}_{H_{\mathrm{hom}}}(L^E)=0
\iff
\operatorname{cl}_A(s_E)=0
\right].
\end{gathered}
\tag{CTF-R15}
```

*CTF-R15 by exact repayment valuations, bridge-equation normalization, top-entrance reduction modulo four, component-boundary legality, and odd-cokernel invariance under powers of two.*

For CTF-R15a put $c_h:=\operatorname{comp}_{\mathrm{temp}}(h)$, $m_{\mathrm{top}}(L):=c_H$, and

```math
\operatorname{slack}_{\mathrm{co}}(L)
:=
z+1-H-m_{\mathrm{top}}(L).
```

A top-to-top arc is **standard** exactly when $(a_t,a_{t+1})=(1,0)$, $(L_t,L_{t+1},L_{t+2})=(H-1,H,H-1)$, and its contraction is $(A_i,B_i,q_i^{\mathrm{FR}})=(8,9,5)$. If $e_{\mathrm{exc}}(L)$ counts all other top-to-top arcs, then

```math
[\mathrm C]\qquad
\begin{gathered}
\operatorname{slack}_{\mathrm{co}}(L)
=
\bigl(z-\operatorname{rise}(L)\bigr)
+
\sum_{h=1}^{H-1}(c_h-1)
\ge1,
\\
\text{standard arc:}\qquad
8x_{i+1}-9x_i=5,
\\
1
\le
e_{\mathrm{exc}}(L)
\le
\operatorname{slack}_{\mathrm{co}}(L),
\qquad
\operatorname{rank}_{\mathrm{exc}}(L)
:=
e_{\mathrm{exc}}(L)
\text{ after maximal standard-run contraction}.
\end{gathered}
\tag{CTF-R15a}
```

Thus zero slack is impossible and slack one has exceptional rank one.

*CTF-R15a by coarea component counting, the unused terminal mechanical one-edge, exact standard-arc contraction, and injection of exceptional arcs into the coarea-slack budget.*

For CTF-R15b put $y_i:=x_i+5$. Across $k$ consecutive standard arcs, and for any common entrance bound $x_i\le Y^\sharp$, use the following notation: in exceptional rank one put $k=m_{\mathrm{top}}-1$ and let $(A_E,B_E,q_E^{\mathrm{FR}})$ be the exceptional arc after contraction of the standard run; in exceptional rank two write the contracted shifted circuit with coefficients $\widehat A_i,\widehat B_i$ and sources $\widehat q_i$ as displayed below.

```math
[\mathrm C]\qquad
\begin{gathered}
y_{\mathrm{in}}=8^ks,
\qquad
y_{\mathrm{out}}=9^ks,
\qquad
s\in4\mathbb Z_{>0},
\\
4\cdot
8^{
\left\lceil
m_{\mathrm{top}}/
\operatorname{slack}_{\mathrm{co}}(L)
\right\rceil-1
}
\le
Y^\sharp+5,
\\[2pt]
\text{rank one, }k=m_{\mathrm{top}}-1:\qquad
A_E=2^{u+z-3k},
\qquad
B_E=3^{u-2k},
\qquad
\widetilde q_E
:=
q_E^{\mathrm{FR}}+5(A_E-B_E)
=Ds\in4D\mathbb Z_{>0},
\\[2pt]
\text{rank two:}\qquad
\widehat A_1y_2-\widehat B_1y_1=\widehat q_1,
\qquad
\widehat A_2y_1-\widehat B_2y_2=\widehat q_2,
\\
\widehat A_1\widehat A_2=2^{u+z},
\qquad
\widehat B_1\widehat B_2=3^u,
\\
\widehat B_2\widehat q_1+\widehat A_1\widehat q_2
=Dy_1\in4D\mathbb Z_{>0},
\qquad
\widehat A_2\widehat q_1+\widehat B_1\widehat q_2
=Dy_2\in4D\mathbb Z_{>0}.
\end{gathered}
\tag{CTF-R15b}
```

These are exact full-modulus pins, not prime-local projections.

*CTF-R15b by shifting the standard recurrence, coprime $8^k/9^k$ divisibility, longest-run pigeonholing, and full-product elimination in exceptional ranks one and two.*

For CTF-R15c define

```math
\varepsilon:=\varepsilon_{n,u},
\qquad
\vartheta:=2^{\varepsilon/u},
\qquad
G_\vartheta(d):=\sum_{j=0}^{d-1}\vartheta^j,
\qquad
C_H:=\max\{2,2^{H-1}\},
```

```math
S_{u,m}(\vartheta)
:=
G_\vartheta(u-2m+2)
+
(m-1)G_\vartheta(2),
```

```math
\widehat Y_{n,u,H,m_{\mathrm{top}}}^{\mathrm{ES}}
:=
\frac{4C_H}{3\varepsilon\log 2}
S_{u,m_{\mathrm{top}}}(\vartheta)
+
C_Hu,
\qquad
Y^\sharp
:=
\min\left\{
Y_{n,u,H},
\widehat Y_{n,u,H,m_{\mathrm{top}}}^{\mathrm{ES}}
\right\}.
```

Then every top entrance satisfies the following bound. If $m_{\mathrm{top}}>2r_{\mathrm{CRT}}$, each proper two-sided radius-$r_{\mathrm{CRT}}$ top-arc window determines a least nonnegative CRT representative $c_i$ modulo a modulus at least $36^{r_{\mathrm{CRT}}}$, and

```math
[\mathrm C]\qquad
\begin{gathered}
x_i<Y^\sharp,
\qquad
r_{\mathrm{CRT}}
:=
1+\left\lfloor\log_{36}Y^\sharp\right\rfloor,
\\
m_{\mathrm{top}}>2r_{\mathrm{CRT}}
\Longrightarrow
\left[
1\le c_i\le Y^\sharp,
\quad
c_i\equiv3\pmod4
\right]
\text{ for every proper two-sided radius-}r_{\mathrm{CRT}}\text{ window},
\\
2^B>2Y^\sharp
\Longrightarrow
\eta_{\mathrm{hi},t}^{(B)}=0
\text{ at every phase of every standard arc}.
\end{gathered}
\tag{CTF-R15c}
```

Identical decorated proper windows would force a periodic temporal gap word, and all nontrivial high-digit activity is confined to at most $\operatorname{slack}_{\mathrm{co}}(L)$ exceptional arcs. The proved amplitude bound uses the additive term $C_Hu$; no singleton-lift theorem or finite carry language follows.

*CTF-R15c by mechanical interval balance, positive-source summation, minimal-entrance closure, proper two-sided CRT, deterministic continuation, and high-digit localization.*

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

*CTF-C1 and CTF-C2 are conjectural cap-descent and primitive first-return-exclusion interfaces; CTF-R1--CTF-R15c refine their reductions but prove neither implication.*

## 11. Unabsorbed Historical Interfaces

Historical status changes a result's role, not its truth status. The results below are retained because they expose exact interfaces or prevent reuse of a failed route; none is a dependency of IA-R1--IA-R9 unless explicitly stated.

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

*CBR-R1.2, CBR-R1.3, and CBR-R1.4 by the explicit singleton bridge, its exact mechanical weight, direct cyclic-numerator comparison, and asymptotic evaluation.*

Thus neither bound has an absolute positive constant on all nonzero legal bridges. Since the family is not integer-admissible, admissible-only and independently high-complexity bounds remain unrefuted.

### Shared Low-Height Deterministic Population

Let $\mathcal G_{\mathrm{LH}}$ be the frozen Python 3.12 deterministic corpus generated, in class order $i=0,\ldots,5$, by the policies `h1_sparse`, `h1_dense`, `h1_sticky`, `h2_dense`, `h2_sticky`, and `h2_reset`.

```math
a_s
:=
\left\lfloor\frac{(s+1)z}{u}\right\rfloor
-
\left\lfloor\frac{sz}{u}\right\rfloor,
\qquad
c_s:=\min\{H,K_s+a_s\},
\qquad
K_0=K_u=0.
```

For $0\le s<u-1$, set $K_{s+1}=0$ when $c_s=0$; otherwise let $r$ be the next `random()` value and $J_c$ the next `randrange(c+1)` value, called only in the displayed branch:

```math
\begin{array}{c|c|l}
\text{policy}&H&K_{s+1}\\ \hline
\texttt{h1\_sparse}&1&\mathbf1_{\{r<0.18\}}\\
\texttt{h1\_dense}&1&\mathbf1_{\{r<0.68\}}\\
\texttt{h1\_sticky}&1&
\mathbf1_{\{r<0.93\}}\ (K_s=1),\
\mathbf1_{\{r<0.52\}}\ (K_s=0)\\
\texttt{h2\_dense}&2&J_{c_s}\\
\texttt{h2\_sticky}&2&
K_s=c_s=2:\ 2\ (r<0.92),\ J_1\ (r\ge0.92);\
\text{otherwise }c_s\ (r<0.72),\ J_{c_s}\ (r\ge0.72)\\
\texttt{h2\_reset}&2&
c_s=2:\ 2\ (r<0.58),\ 1\ (0.58\le r<0.70),\ 0\ (r\ge0.70);\
c_s=1:\ \mathbf1_{\{r<0.48\}}
\end{array}
```

Panel $0$ uses seed $20260719+100003n+997i$, $100$ requests per policy, and one row $(n,u(n))$ for each $40\le n\le300$, where

```math
u(n):=
\max\left\{
u:
2^n>3^u,
\quad
\gcd(n,u)=1,
\quad
n-u\le u<2(n-u)
\right\}.
```

Panel $1$ uses seed $20260720+100003n+997i$, $1{,}000$ requests per policy, and

```math
\begin{aligned}
\mathcal R_1=\{&
(303,191),(304,191),(317,200),(347,218),(351,220),(388,243),\\
&(389,245),(392,247),(423,266),(424,267),(426,265),(446,281),\\
&(453,284),(454,285),(489,308),(499,314),(503,317),(509,321),\\
&(537,338),(544,343),(560,353),(573,361),(588,367),(596,375)
\}.
\end{aligned}
```

Rows, policies, and requests are processed in the displayed order; retain only the first occurrence of each legal bridge having the policy's exact target height. The panels contain $155{,}220$ and $144{,}000$ bridges. For $L\in\mathcal G_{\mathrm{LH}}$, let $Q_L^{\mathrm K}$ be its canonical Knight boundary polynomial, let $m_{\max}(L)$ be the largest cyclic gap between its nonzero Knight-ordered coefficients, and let $B_L^{\mathbb Q}$ be the unique degree-$<u$ rational polynomial satisfying

```math
(2X^z-3)B_L^{\mathbb Q}
\equiv
Q_L^{\mathrm K}
\pmod{X^u-2}.
```

Define

```math
\begin{aligned}
\operatorname{BaseSurv}(L)
&:\Longleftrightarrow
3^{m_{\max}(L)}D
<
2^{n+1}\lVert Q_L^{\mathrm K}\rVert_1,\\
\operatorname{PosResp}(L)
&:\Longleftrightarrow
[X^r]B_L^{\mathbb Q}>0
\quad(0\le r<u),\\
\mathcal P_{\mathrm{LH}}
&:=
\{L\in\mathcal G_{\mathrm{LH}}:
\operatorname{BaseSurv}(L)\land\operatorname{PosResp}(L)\}.
\end{aligned}
```

Of the $299{,}220$ generated bridges, $18{,}590$ satisfy $\operatorname{BaseSurv}$ and $5{,}874$ lie in $\mathcal P_{\mathrm{LH}}$; the latter comprise $1{,}345$ height-one and $4{,}529$ height-two positive rational-repayment circuits with $407{,}037$ contracted edges.

### CBR-C2 — The Universal Strict Span–Pin Target Is False

**Status: $[\mathrm N]$; summary only:** on all $5{,}874$ circuits in $\mathcal P_{\mathrm{LH}}$, exact span contraction, adjacent CRT reconstruction, reduction modulo $X^u-2$, and certified algebraic sign evaluation at $\alpha=2^{1/u}$ compute the proposed decreasing-rearrangement gap and its restored actual-orientation counterpart; precisely, in Knight order let $q_t=[X^{tz\bmod u}]Q_L^{\mathrm K}$, list its nonzero positions cyclically as $s_1,\ldots,s_K$ with $s_{K+1}=s_1+u$, take $\mu_i$ as the least positive simultaneous CRT representative below, and put:

```math
\begin{gathered}
m_i:=s_{i+1}-s_i,
\qquad
\nu_i:=\sum_{t=s_i}^{s_{i+1}-1}a_t,
\qquad
\alpha_i:=m_i+\nu_i,
\qquad
\sigma_i:=s_iz\bmod u,
\\
\mu_i\equiv-3^{-m_i}q_{s_i}\pmod{2^{\alpha_{i-1}}},
\qquad
\mu_i\equiv2^{-\alpha_i}q_{s_{i+1}}\pmod{3^{m_{i+1}}},
\\
Z_i:=\mu_i\left(\alpha^{nm_i}-3^{m_i}\right),
\qquad
\mathcal A_\alpha(L):=
\sum_{r=0}^{u-1}\left(1-2^{-L_r^{\mathrm K}}\right)\alpha^{u-1-r},
\\
\mathcal B_\alpha(L):=
2^{\operatorname{ht}(L)}
\left[1-(\alpha-1)\mathcal A_\alpha(L)\right],
\\
Z_{(1)}^\downarrow\ge\cdots\ge Z_{(K)}^\downarrow
:=\operatorname{sort}_{\downarrow}(Z_1,\ldots,Z_K),
\\
\operatorname{gap}_{\mathrm{rearr}}(L)
:=
\sum_{j=1}^K\alpha^{j-1}Z_{(j)}^\downarrow-\mathcal B_\alpha(L),
\qquad
\operatorname{gap}_{\mathrm{actual}}(L)
:=
\sum_{i=1}^K\alpha^{\sigma_i}Z_i-\mathcal B_\alpha(L),
\end{gathered}
```

The rearranged target is positive on $5{,}844$ records and negative on $30$, while $22$ of those $30$ remain negative in actual orientation; certified witnesses on row $(46,29)$ satisfy $-0.08983830<\operatorname{gap}_{\mathrm{rearr}}<-0.08983829$ and $-0.01343901<\operatorname{gap}_{\mathrm{actual}}<-0.01343900$.

Thus legal low height with positive rational repayment does not imply the proposed strict span--pin budget inequality, but none of these residuals is asserted integer-admissible, so an inequality derived from integer admissibility remains unrefuted.

### CRF-R23 — Direct Backward Evaluation Has Linear Precision Cost

For the mechanical suffix after odd block $k$, write $r_k$ for its binary cylinder entrance and let $d_k$ be the intervening physical length. The direct ternary backward recurrence is

```math
r_k
=
\frac{
2^{d_k}\left(r_{k+1}+q_k2^{\ell_{k+1}}\right)-1
}{3},
\qquad
q_k\in\{0,1,2\},
```

where $\ell_{k+1}$ is the remaining physical length. To compute a residue modulo $3^J$ through $c=u-t$ remaining odd blocks, each exact division by $3$ consumes one ternary digit, so the terminal working modulus must be

```math
3^{J+c}.
```

For a proposed zero-carry interval from $k$ through $t-1$ of length $L=t-k$, direct evaluation requires

```math
[\mathrm P]\qquad
J+c=L+(u-t)=u-k.
\tag{CRF-R23}
```

*By iterating the one-digit precision loss at every exact division by three.*

This linear-cost law applies only to the direct recurrence; it is not an impossibility theorem for other representations.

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

*By induction under the two ordered standard-pair updates from the base pair $(1,10)$.*

Thus the two displayed predicates have no joint coverage on this grammar; other intercept-aware grammars or structured obstructions remain open.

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

Here $r_Q$ and $\tau_p$ are the least nonnegative residues. In the one-residue active-window regime, the selector harmful-middle set is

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

*By parametrizing the active cell backward from $\beta_p$ and checking whether an offset in $\{0,\ldots,W_p-1\}$ is congruent to $\tau_p$.*

This is not an exclusion theorem: an application must establish the one-residue regime and $\tau_p\ge W_p$.

### Superseded And Diagnostic Routes

The following older results remain valid at their stated scopes but should not be mistaken for missing pieces of the canonical theorem spine:

- **CC-R10 — imported proved, superseded strength.** Its effective Baker-theorem lower bound for $|2^n-3^u|$, valid for every $n\ge2$ and integer $u$, is weaker on the positive-$D$ IA domain than the explicit two-logarithm input already used in IA-R5.9 and IA-R8.0d--IA-R8.0e.
- **CRF-C1 and CRF-C2 — computer-assisted finite diagnostics.** They exhaustively cover legal cyclic gap profiles on the positive-$D$ rows with $2\le n\le12$ and $2\le n\le18$, respectively. They cross-check $L\leftrightarrow\mathbf g\leftrightarrow w(L)$ reconstruction, exact $\Delta_{\mathrm{mech}}^{\mathrm{root}}$, and the declared low-loss templates, but provide no asymptotic exclusion.
- **CBR-C1 — computer-assisted but vacuous for admissibility.** The exact census of nonzero legal maximum roots on the coprime IA domain $3\le n\le22$ finds no nonzero admissible record. It validates $L\leftrightarrow\mathbf g\leftrightarrow w(L)$ reconstruction and exact evaluation of $D\mid\rho(L)$, but gives no nonvacuous test of an implication whose premise is admissibility.
- **SP-R10 — proved routing partition only.** It splits candidates first by low floor versus large supply gap and then, on the remaining zero-address suffix branch, by an upper gate versus high-suffix escape. These are exhaustive complementary predicates: they only route a candidate toward interfaces such as SP-R13 and exclude none themselves.
- **SP-R23 — proved sufficient gate.** It gives an exact special-case sufficient condition for $\mathcal M_p=\varnothing$, the SP-R13 conclusion, but supplies no uniform proof of $\tau_p\ge W_p$.
- **L2-R5 — proved but strictly subsumed.** Its bound for one distinguished phase compares a perturbed cyclic fixed profile to the value at one minimizer of its baseline profile. Allowing any witness phase strictly contains this case, which adds no restriction on the canonical minimum $\min_jX_j$.
- **L2-R16 — circular as a proof target.** The proposed reflected-minimizer law selected a reflected phase by defining its offset from the observed minimizer of the perturbed profile $(X_j)_j$. Using that law to locate $\arg\min_jX_j$ was therefore circular; a usable reflected-boundary predicate must fix its candidate phase independently.
- **L2-R18 — proved but oversized.** Its all-pairs interval comparison is an exact affine-transport test for the sign of $X_b-X_a$ between any two physical phases. Restricting the same test to valley/run endpoints preserves the minimizer comparison with a smaller state space; neither form alone excludes an integer-admissible bridge.

ML-R7--ML-R8 concern accelerated $mx+d$ branch maps rather than the declared $T_0,T_1$, and CC-R9 counts primitive binary necklaces without imposing $D\mid\rho(w)$. They are valid but supply no Collatz integer-admissibility restriction.

## 12. Finite And Empirical Records

Every entry in this section has status $[\mathrm E]$ unless explicitly marked $[\mathrm N]$. Here $[\mathrm E]$ means reviewed finite evidence at exactly the stated exhaustive, deterministic-catalog, or sampled scope. Exact integer arithmetic does not by itself promote an entry to a row-uniform theorem. The low-height population $\mathcal P_{\mathrm{LH}}$ is stated once in Section 11 and is not duplicated here.

### WU-E1 — Three finite compression mechanisms fail

**Status: $[\mathrm E]$; summary only.** Exact rational, $80$-decimal-digit, binary64, and integer calculations test three proposed compression mechanisms on the fixed $36$-row positive-$D$ continued-fraction/intermediate-semiconvergent catalog through $n\le1{,}000{,}000$, all $26{,}911$ canonical positive-$D$ binary necklaces through $n\le18$, and their $14{,}206$-record coprime subpopulation.

The exact locking bound falls below the mechanical minimum on $19/36$ catalog rows; one height-one support-two record has all $11$ collapsed-carry coordinates nonzero; and signed Laurent support is smaller than, equal to, or larger than unsigned derivative support in $8{,}413$, $2{,}331$, and $3{,}462$ coprime records, with observed support changes ranging from $14/2$ compression to $2/12$ expansion.

Thus none of the three mechanisms gives uniform compression on its declared finite domain, while all-row, separately localized, and carry-free subfamilies remain untested.

### WU-E2 — Finite primitive lift-gap minimum

**Status: $[\mathrm E]$; compact summary retaining the exact minimizer.** Exact integer and rational arithmetic evaluates the orbit-wide lift gap

```math
G_{\mathrm{lift}}
:=
\max_j
\operatorname{dist}
\left(
\frac{X_j-R_j}{2^n},
\mathbb Z_{\ge0}
\right)
```

on all $26{,}787$ primitive nonintegral canonical necklaces through $n=18$.

```math
\min G_{\mathrm{lift}}
=
\frac{128156}{255583}
=0.50142\ldots>\frac12
```

is attained at ordinal $19023$ on $(18,8)$ by $\mathbf g=(0,1,0,2,0,0,2,5)$ with $\boldsymbol\kappa=(0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0)$.

This exact finite minimum supplies no universal $1/2$ lift-gap theorem beyond primitive nonintegral necklaces through $n=18$.

### WU-E3 — Catalogued late-depth completions fail by weight

**Status: $[\mathrm E]$; summary only.** Exact integer arithmetic tests the $26$ rows $\mathcal R_{\mathrm{late}}=\{(1539,971),(2593,1636),(3647,2301),(4701,2966),(5755,3631),(6809,4296),(7863,4961),(8917,5626),(9971,6291),(11025,6956),(12079,7621),(13133,8286),(14187,8951),(15241,9616),(16295,10281),(17349,10946),(18403,11611),(19457,12276),(20511,12941),(21565,13606),(22619,14271),(23673,14936),(24727,15601),(75235,47468),(125743,79335),(301994,190537)\}$ and, separately, all $130$ combinations of those rows with caps $B=\lceil\alpha n\rceil$, $\alpha\in\{0.10,0.15,0.20,0.25,0.30\}$.

Every forced quarter-prefix completion misses the required row weight by between $146$ and $29{,}399$ ones, while every row/cap record has positive prefix residue, maximum address continuation $8$, and strict failure of the tested closure budget; the five capwise continuation maxima are $8,4,5,3,4$.

Thus the catalog supplies no successful weight-correct late-depth completion, but it gives no asymptotic address bound and no statement for uncatalogued, repeated-gcd, or larger cycle-facing rows.

### WU-E4 — Finite mechanical Hensel-valuation panel

**Status: $[\mathrm E]$; summary only.** With $R_B$ the mechanical prefix residue, exact incremental parity-cylinder lifting computes the continuation $C_B=\min\{n-B,v_2((\rho_{\mathrm{mech}}-DR_B)/2^B)\}$ on $9{,}548$ records: the union, with duplicate rows removed, of the maximal positive-$D$ row at each $n=505,\ldots,5{,}000$, a round-to-even $256$-point logarithmic grid from $5{,}001$ through $10^6$, and the $26$ late-catalog rows, each at the tenth and quarter caps.

The counts with $C_B\ge1,2,4,6,8,10,12$ are respectively $4{,}682,2{,}315,585,142,46,10,1$, and the maximum $C_B=12$ occurs at $(4533,2860)$ with the quarter cap.

The panel therefore finds only short mechanical continuation on this deterministic domain, but proves neither $C_B=O(\log n)$ nor a universal valuation bound.

### PLC-E1 — Prime-local two-Knight census

**Status: $[\mathrm E]$; exhaustive exact finite arithmetic census.** The domain is every row under the displayed conditions and every set $J\subseteq\{1,\ldots,z-1\}$ having exactly two maximal consecutive Knight intervals. Such a set defines the legal height-one cap $L_t=\mathbf1_J(tz\bmod u)$ and its signed endpoint polynomial $Q_J^{\mathrm K}$. The row conditions are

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

There are $141$ rows and $738{,}963$ caps. For each canonical cap polynomial $Q_J^{\mathrm K}$, define

```math
\operatorname{Res}_2(Q_J^{\mathrm K})
:=
\operatorname{Res}(Q_J^{\mathrm K},X^u-2),
\qquad
\operatorname{Res}_3(Q_J^{\mathrm K})
:=
\operatorname{Res}(Q_J^{\mathrm K},X^n-3).
```

For every $p^e\parallel D$, exact integer arithmetic and exact factorization of $D$ compute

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

**Decisive cases.** The first witness with $\operatorname{depth}_p^{(2)}>\operatorname{depth}_p^{(3)}$ is

```math
(n,u)=(13,8),\qquad
J=[2,2]\sqcup[4,4],\qquad
p=7,\qquad
\left(
\operatorname{depth}_p^{(2)},
\operatorname{depth}_p^{(3)}
\right)
=(1,0).
```

The first witness to the reverse strict inequality is

```math
(n,u)=(18,11),\qquad
J=[1,1]\sqcup[3,5],\qquad
p=11,\qquad
\left(
\operatorname{depth}_p^{(2)},
\operatorname{depth}_p^{(3)}
\right)
=(0,1).
```

**Boundary.** These statements are exact only on the displayed finite two-Knight-cap population. They imply no all-row or higher-rank resultant theorem and select neither norm projection as universally stronger.

### RT-E1 — Finite interval-hull exclusion hierarchy

**Status: $[\mathrm E]$; exhaustive on the stated structural population.** On the $5{,}874$ repayment circuits in $\mathcal P_{\mathrm{LH}}$, let $R_{\min}$ be the first radius for which the IA-R4.14 interval residuals make the exact IA-R4.16 weighted lower gap positive; set $R_{\min}=0$ when the unrefined gap is positive. Exact integer interval elimination and algebraic sign certification at $\alpha=2^{1/u}$ give

```math
\begin{array}{c|rrrrr}
a&0&1&2&4&6\\ \hline
\#\{R_{\min}=a\}&5{,}852&17&2&2&1
\end{array}
```

Thus all $22$ negative-base-gap records are excluded.

**Decisive case.** The hardest bridge is on $(65,41)$:

```math
\begin{aligned}
K_\star=(&0,0,1,1,2,2,2,1,1,2,2,2,2,0,0,0,0,0,1,1,0,\\
&1,0,0,0,0,1,1,2,1,1,2,2,2,1,2,2,2,0,0,1,0).
\end{aligned}
```

It has $R_{\min}=6$, and its final certified gap lies in the outward-rounded interval

```math
\left[
0.23563001,
\quad
0.23563002
\right].
```

**Boundary.** These $5{,}874$ records are not the complete language of all legal bridges. This gives neither a row-uniform radius nor an exclusion outside $\mathcal P_{\mathrm{LH}}$.

### RT-E2 — Finite short-decoder stratification

**Status: $[\mathrm E]$; exhaustive on the stated finite/template languages.** For $(n_0,u_0)$ put $z_0=n_0-u_0$ and

```math
a_s^{(0)}
:=
\left\lfloor\frac{(s+1)z_0}{u_0}\right\rfloor
-
\left\lfloor\frac{sz_0}{u_0}\right\rfloor,
```

```math
\mathcal B_{n_0,u_0}
:=
\left\{
(K_0,\ldots,K_{u_0}):
K_0=K_{u_0}=0,
\quad
0\le K_s\le2,
\quad
K_{s+1}\le K_s+a_s^{(0)}\ (0\le s<u_0)
\right\}.
```

The sizes of $\mathcal B_{5,3},\mathcal B_{8,5},\mathcal B_{13,8}$ are $2,7,81$. For a finite $\mathcal B$, put

```math
\begin{aligned}
\mathcal T_d(\mathcal B)
:={}&
\{(K,\ldots,K):K\in\mathcal B\}\\
&{}\cup
\left\{
(J_0,\ldots,J_{d-1}):
\exists\,K,K'\in\mathcal B,\ K\ne K',
\quad
\exists\,j\in\{0,\ldots,d-1\},
\quad
J_j=K',\ J_i=K\ (i\ne j)
\right\}.
\end{aligned}
```

The exact source population is

```math
\begin{aligned}
\mathcal S={}&
\mathcal B_{5,3}^2
\sqcup
\mathcal B_{8,5}^2
\sqcup
\mathcal B_{13,8}^2
\sqcup
\mathcal B_{5,3}^3\\
&\sqcup
\mathcal T_5(\mathcal B_{8,5})
\sqcup
\mathcal T_{13}(\mathcal B_{8,5}).
\end{aligned}
```

The first three summands contain $6{,}614$ ordered pairs; the remaining summands have sizes $8,217,553$, totaling $7{,}392$. The last two are exhaustive only inside the displayed templates. For a source tuple $(K^{(j)})_{j\in\mathbb Z/d\mathbb Z}$, let $L^{(j)}:=(K_s^{(j)})_{0\le s<u_0}$ and put

```math
\begin{gathered}
(n,u)=d(n_0,u_0),
\qquad
\mathsf U:=2^{n_0},
\qquad
\mathsf V:=3^{u_0},\\
D_{\mathrm{red}}:=\mathsf U-\mathsf V,
\qquad
D_{\mathrm{cof}}
:=
\frac{\mathsf U^d-\mathsf V^d}{\mathsf U-\mathsf V},\\
H:=\max_{j,s}L_s^{(j)},
\qquad
\omega_s^{(0)}
:=
2^{s+\lfloor sz_0/u_0\rfloor}3^{u_0-1-s}.
\end{gathered}
```

Define

```math
\delta_j
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{(j)};n_0,u_0),
\qquad
\chi_j
:=
[\mathsf U^{-1}\delta_j]_{D_{\mathrm{red}}},
```

where $\mathsf U^{-1}$ is the inverse modulo $D_{\mathrm{red}}$ and brackets select the least nonnegative residue. Let $h_j$ be the unique representative of $\chi_j-\chi_0$ satisfying

```math
-\frac{D_{\mathrm{red}}-1}{2}
\le h_j\le
\frac{D_{\mathrm{red}}-1}{2}.
```

With

```math
C_H^{\mathrm{sh}}
:=
\left\lfloor
\frac{
(1-2^{-H})
\sum_{s=0}^{u_0-1}\omega_s^{(0)}
}{\mathsf U}
\right\rfloor,
```

every source satisfies $4C_H^{\mathrm{sh}}<D_{\mathrm{red}}$. The exact no-wrap decoder checks, in order,

```math
\begin{gathered}
d\mid\sum_jh_j,
\qquad
c_0=-\frac1d\sum_jh_j,
\qquad
c_j=c_0+h_j,
\qquad
|c_j|\le C_H^{\mathrm{sh}},\\
r_0=0,
\qquad
r_{j+1}=r_j+c_j,
\qquad
r_d=0,\\
q_j
:=
\delta_j-(\mathsf U r_{j+1}-\mathsf V r_j)
\quad\text{is independent of }j.
\end{gathered}
```

Exact integer arithmetic classifies the first failed check. On all $7{,}392$ sources,

```math
\text{the no-wrap decoder accepts }\boldsymbol\delta
\Longleftrightarrow
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
```

holds. The terminal decoder outcomes are

```math
\begin{array}{c|r}
\text{outcome}&\text{sources}\\ \hline
\text{centered-difference sum failure}&3{,}944\\
\text{carry-range failure}&3{,}332\\
\text{nonconstant intercept}&10\\
\text{constant intercept}&106
\end{array}
```

All $106$ acceptances are constant proper powers; there is no heterogeneous closure in this population. The companion lift-image classification has $7{,}392$ reduced-class groups, all singleton.

**Decisive case.** The ten deepest heterogeneous near-hits are the complete $d=2$ pairs over $(13,8)$ with $C_H^{\mathrm{sh}}=1$. Their intercept oscillations are $17{,}941$ in six orientations and $11{,}417$ in four. One exact case is

```math
\begin{gathered}
K^{(0)}=(0,0,0,0,0,0,0,1,0),
\qquad
K^{(1)}=(0,0,1,1,1,2,0,0,0),\\
\boldsymbol\delta=(1024,4212),
\qquad
\mathbf c^{\mathrm{sh}}=(1,-1),
\qquad
\mathbf r=(0,1),
\qquad
\mathbf q=(-7168,10773).
\end{gathered}
```

It reaches bounded cyclic carry and fails only intercept constancy, with exact oscillation $17{,}941$.

**Boundary.** The absence of heterogeneous closure holds only on the displayed finite/template languages. Their singleton lift fibers do not establish general representative-lift rigidity.

### RT-E3 — Seeded motif-transport calibration

**Status: $[\mathrm E]$; summary only.** On $(n,u,z)=(485,306,179)$, the deterministic Python 3.12 sample uses the CBR-C2 height-two policies `h2_dense`, `h2_sticky`, and `h2_reset` cyclically across attempts $i=1,\ldots,10{,}000$, with independent seed $20260722+1000003i$, and exact integer arithmetic constructs every primitive contracted circuit and its CRT pin defects.

The outputs are $10{,}000$ distinct height-two bridges, of which $3{,}913$ fail $\operatorname{BaseSurv}$ and $6{,}087$ satisfy both $\operatorname{BaseSurv}$ and $\operatorname{PosResp}$; the calibrated local two-edge type occurs $976$ times, but no surviving circuit has every pin defect zero.

The calibration therefore supplies repeated local transport data but neither a probability model, an exhaustive bridge language, a uniform transport law, nor a congruence-window radius.

### Shared notation for RT-E4--RT-E6

For RT-E4--RT-E6, on a reduced row $(n_0,u_0)$ put

```math
z_0:=n_0-u_0,
\qquad
D_{\mathrm{red}}:=2^{n_0}-3^{u_0},
\qquad
\omega_s^{(0)}
:=
2^{s+\lfloor sz_0/u_0\rfloor}3^{u_0-1-s},
```

and define the exact reduced loss of an endpoint-zero legal profile $K=(K_s)_{s=0}^{u_0}$ by

```math
\Delta_0(K)
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}
\left((K_s)_{0\le s<u_0};n_0,u_0\right)
:=
\sum_{s=0}^{u_0-1}
\omega_s^{(0)}\left(1-2^{-K_s}\right).
```

### RT-E4 — Common-suffix collision pilots

**Status: $[\mathrm E]$; compact summary with shared RT-E4--RT-E6 notation retained above.** Exact integers enumerate all $944{,}784$ legal height-one prefixes of length $26$ and all $1{,}534{,}626$ legal height-two prefixes of length $21$ on $(n_0,u_0,z_0)=(65,41,24)$, keyed by terminal height and reduced weighted prefix loss modulo $2^M D_{\mathrm{red}}$ before appending a common zero suffix.

Every key is distinct in both languages, so the complete height-two pilot has $1{,}534{,}626$ keys and zero reconstructed reduced-class collisions.

Key equality is only sufficient for complete reduced-class coincidence, so this finite pilot does not prove injectivity of the complete reduced-code map.

### RT-E5 — Complete height-two reduced-code fibers

**Status: $[\mathrm E]$; compact summary with shared reduced-loss notation retained above.** Exact legality-aware enumeration computes the reduced-code fibers of all $74{,}709$, $209{,}034$, $567{,}693$, and $2{,}455{,}272$ height-two bridges on $(27,17),(29,18),(31,19),(34,21)$ and exhausts the bounded potential decoder for every primitive cycle length $2\le d\le13$.

Row $(27,17)$ has exactly $187$ nonsingleton fibers, all of size two, whereas the other three code maps are injective on their complete displayed languages; no primitive heterogeneous potential cycle closes on any of the four rows through length $13$.

These statements neither identify the first nonsingleton row nor bound general fiber size or support, and they do not exclude longer heterogeneous closures.

### RT-E6 — Local fiber transfer fails at observed support scale

**Status: $[\mathrm E]$; summary only.** On height-two row $(46,29)$, exact integer hashing exhausts all $45$ interior windows of lengths $13,14,15$, all $333$ compatible boundary-height cases, and all $16{,}300{,}071$ legal segment paths, reconstructing every modular collision against a common legal exterior.

There are zero collisions and hence zero full reduced-code fibers at these support lengths, while the identical procedure first reproduces all $187$ known $(27,17)$ fibers and their exact quotient set as a positive control.

The exclusion does not cover longer or disconnected difference supports or arbitrary pairs among the $831{,}061{,}215$ complete height-two bridges on $(46,29)$.

### CTF-E1 — Complete small-row cap-tower census

**Status: $[\mathrm E]$; summary only.** With $\operatorname{Legal}_+(n,u)$ denoting the complete nonzero endpoint-zero legal language, exact integer enumeration exhausts the $1{,}552{,}622$ bridges in $\mathcal L_{10}:=\bigsqcup_{(n,u)\in\mathcal R_{10}}\operatorname{Legal}_+(n,u)$ for $\mathcal R_{10}=\{(5,3),(7,4),(8,5),(12,7),(13,8),(18,11),(21,13),(23,14),(27,17),(29,18)\}$ and tests all $5{,}347{,}050$ proper caps and every full cap by the temporal character modulo $D$.

There are zero proper-cap zeros and zero full-cap zeros, so every bridge in the census is cap-primitive and the full-zero class is empty.

Because the antecedent of CTF-C1 never occurs, the census neither proves nor falsifies CTF-C1 and says nothing about another row.

### CTF-E2 — Bounded exact first-return graph

**Status: $[\mathrm E]$; summary only.** Exact integer construction exhausts the three CTF-R2 cap families for depths $1\le\ell\le16$ and positive integral source and target states at most $2{,}000{,}000$, then performs an exact directed-cycle search.

The retained graph has $472{,}222$ source states and $777{,}777$ edges and contains no directed cycle.

A circuit may exceed depth $16$, exceed the state box, or leave and re-enter it, so this is neither global cap-edge acyclicity nor CTF-C2.

### CTF-E3 — Complete-language full-arc relaxation

**Status: $[\mathrm E]$; summary only.** Exact contraction of all $2{,}390{,}970$ top-return arc occurrences from the $1{,}552{,}622$ CTF-E1 bridges yields $1{,}080{,}226$ distinct $(A,B,Q)$ types, which are freely mixed on positive states at most $2{,}000{,}000$ before exact directed-cycle search.

The relaxed graph has $343{,}997$ source states and $1{,}031{,}982$ edges and contains no directed cycle.

The arc language still comes only from the ten CTF-E1 rows, so new types, larger states, and paths leaving and re-entering the box remain untested and CTF-C2 remains open.

### CTF-E4 — State-unbounded rank-one/rank-two arc exclusion

**Status: $[\mathrm E]$; compact summary retaining the exact circuit criteria.** Exact integer arithmetic tests every rank-one arc and every ordered pair among the $1{,}080{,}226$ CTF-E3 arc types in their $24$ multiplier groups, using the exact circuit equations and their necessary divisibility gates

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

All $576$ ordered multiplier-group pairs are tested, including all $475$ with positive determinant, and exact residue joining plus state reconstruction finds zero rank-one and zero ordered rank-two positive integral circuits.

This state-unbounded exclusion still uses only the finite ten-row arc catalog and says nothing about new arc types, rank at least three, or the vertical implication CTF-C1.

### Shared domains for CTF-E5--CTF-E16

Retain the CTF-E1 domains $\mathcal R_{10}$ and $\mathcal L_{10}$, and put $H(L):=\max_tL_t$. All CTF-E5--CTF-E7 and CTF-E15--CTF-E16 source, response, character, cap, and class calculations use exact Python integers and exact rational arithmetic. On $\mathcal L_{10}$,

```math
\#\{L:\operatorname{Char}_a(v^{\mathrm{temp}}(L))\equiv0\pmod D\}=0.
```

For the three-row pilot put

```math
\mathcal R_3:=\{(5,3),(7,4),(8,5)\}.
```

Write $\operatorname{ord}_{\mathbb Z/D\mathbb Z}(r)$ for the additive order of $r\bmod D$. For each row, its frozen indexed-source population is the union, with exact deduplication, of

```math
\begin{aligned}
\mathcal U_0&:=\{1,2,3,4\}^u,\\
\mathcal U_1&:=D\{1,2\}^u,\\
\mathcal U_2&:=
\{\operatorname{ord}_{\mathbb Z/D\mathbb Z}
(\operatorname{Char}_a(v)\bmod D)\,v:
v=v^{\mathrm{temp}}(L),\ L\in\operatorname{Legal}_+(n,u)\},\\
\mathcal U_4&:=
\{(2^{\max_sL_s-L_t})_t:
L\in\{0,1,2\}^u,\ \min_tL_t=0,\
L_{t+1}\le L_t+a_t\},
\end{aligned}
```

together with the eleven positive legal sources on $\mathcal R_3$. The normalized dyadic subpopulation of $\mathcal U_0$ is retained as a separate control stratum. The union contains $1{,}402$ distinct indexed sources. CTF-E8--CTF-E14 use exact integer, modular, and rational arithmetic; all reported quantities are exact on their stated finite domains.

### CTF-E5 — globally glued top-scale overshoot

**Status: $[\mathrm E]$; summary only:** exact rational reconstruction exhausts $\mathcal L_{10}$, sets $y=A^{-1}v^{\mathrm{temp}}(L)$, splits its top-entrance intervals at the first dyadic scale above both $2^{H(L)}$ and the largest top-entrance response, classifies maximal positive high-path excursions and the decorated $(a,v^{\mathrm{temp}},q)=(011,111,(2,1,-3))$ atom, and independently tests the full-wall modular debt with exact integer numerators over $D$.

Among $339{,}136$ overshooting profiles there are $1{,}198{,}812$ primitive excursions, including $11{,}800$ non-elementary excursions and six decorated atoms; the maximum excursion length is $5$, the maximum high state is $1$, and the full-wall debt and full-zero population both have size zero.

Thus the finite mechanics exhibit non-elementary top-scale overshoot but every response is nonintegral, so they provide no integral CTF-R5b excursion, test neither CTF-C1 nor CTF-C2, and make no claim beyond $\mathcal L_{10}$.

### CTF-E6 — native-height obstruction-class incidence

**Status and domain: $[\mathrm E]$; exhaustive on $\mathcal L_{10}$.** The native-height class of $L$ is $(n,u,\operatorname{Char}_a(v^{\mathrm{temp}}(L))\bmod D)$. For every $L$ with a lower positive class member, let $\widetilde L$ be the lexicographically least member of minimum positive height; exact recurrence verifies $A^{-1}(v^{\mathrm{temp}}(\widetilde L)-v^{\mathrm{temp}}(L))\in\mathbb Z^u$.

```math
\begin{aligned}
\#\{\text{classes / singleton classes / mixed-height classes}\}
&=1{,}541{,}084/1{,}529{,}673/10{,}442,\\
\#\{L:0<H(\widetilde L)<H(L)\}
&=10{,}543,\\
\#\{L:H(L)-H(\widetilde L)=1\}
&=6{,}260.
\end{aligned}
```

There are no exchange-integrality failures, and every selected difference has support cardinality and least cyclic span between $4$ and $18$. The simultaneous minima occur on $(n,u,D)=(8,5,13)$ in residue class $12$:

```math
\begin{aligned}
L&=(0,0,1,1,2,0),&
\widetilde L&=(0,0,1,1,1,0),\\
v^{\mathrm{temp}}(\widetilde L)-v^{\mathrm{temp}}(L)
&=(-2,-2,-1,-1,0),&
A^{-1}\!\left(v^{\mathrm{temp}}(\widetilde L)-v^{\mathrm{temp}}(L)\right)
&=(-30,-46,-35,-53,-40).
\end{aligned}
```

**Boundary.** The full zero class is empty, the deterministic target minimizes height and then lexicographic order rather than support, and no integer-admissible or beyond-$\mathcal R_{10}$ conclusion follows.

### CTF-E7 — same-native-class exchange anatomy

**Status and domain: $[\mathrm E]$; exhaustive on every unordered pair of distinct positive members of one native-height class in $\mathcal L_{10}$.** For $\{L,M\}$ put $\Delta v:=v^{\mathrm{temp}}(M)-v^{\mathrm{temp}}(L)$ and $\Delta y:=A^{-1}\Delta v\in\mathbb Z^u$, modulo simultaneous sign. Support-inclusion minimality excludes a realized same-row exchange with strictly smaller nonempty source support; realized conformal decompositions use signed exchanges present on the row, whereas ambient decompositions permit all of $\mathbb Z^u$ in the same closed orthant.

```math
\begin{aligned}
\#\{\text{positive unordered pairs / exchanges modulo sign}\}
&=11{,}667/7{,}193,\\
\#\{\text{support-minimal / row-minimum-support exchanges}\}
&=399/13,\\
\#\{\text{realized / ambient conformally indecomposable}\}
&=6{,}339/0.
\end{aligned}
```

All pairs pass exact exchange, contraction, holonomy, and divided-closure checks. On $(n,u,D)=(8,5,13)$ in residue class $12$,

```math
\begin{aligned}
L&=(0,0,1,1,1,0),&
M&=(0,0,1,1,2,0),\\
\Delta v&=(2,2,1,1,0),&
\Delta y&=(30,46,35,53,40),
\end{aligned}
```

is support-minimal, row-minimum, and realized-conformally indecomposable, but ambiently decomposes as $\Delta y=(1,0,0,0,0)+(29,46,35,53,40)$.

**Boundary.** Neither ambient nor realized conformal decomposition is a legal edit path; the zero class is absent, and the census establishes no generator set, grammar, or result beyond the ten complete languages.

### CTF-E8 — scale-orbit pilot and period preflight

**Status: $[\mathrm E]$; summary only.** Exact transient and cycle certificates exhaust the $1{,}402$ shared pilot sources, while an algebraic preflight computes every class-shadow period on $\mathcal L_{10}$ without materializing each full orbit.

The eleven positive legal profiles contribute $324$ logical visits reducing to $193$ states and have maximum pilot period $23$ with zero certificate failures, whereas the all-profile preflight finds $1{,}545{,}942$ periods above $100{,}000$ and maximum period $12{,}363{,}284$.

The pilot validates the exact recurrences but the large preflight periods provide no motif dictionary or full-panel finite-state compression claim.

### CTF-E9 — indexed transport and physical-root quotient

**Status: $[\mathrm E]$; compact summary after the CTF-R8 transport definitions.** Exact recomputation exhausts every cyclic shift of the $1{,}402$ pilot sources and compares bridge, response, character, orbit, cap, and return data with the indexed transport formulas.

All $6{,}593$ object/shift, $23{,}486$ state, and $24{,}314$ paired-state checks pass; the $58$ typed presentations have $14$ physical roots, including the exact row-$(5,3)$ quotient $6\to2$, and all inverse reconstructions pass.

The truncated height box may omit other fixed-clock presentations, so the quotient proves no cross-row compression law, grammar, or connectivity statement.

### CTF-E10 — cap deletion and two-layer diamonds

**Status: $[\mathrm E]$; compact summary using the CTF-R9 cap-deletion law.** Exact integer and rational arithmetic exhausts every cap layer of the $55$ positive $\mathcal U_4$ profiles on $(5,3),(7,4),(8,5)$ and verifies legality, source/response factorization, cap-tree reindexing, and both orders of every two-layer diamond.

All $80$ deletion edges and $25$ diamonds pass and complete the $58$-node typed language; five edges are neutral, the $(5,3)$ panel has two of them and one commuting diamond, and every node response is nonintegral.

The three-row census contains no integral-to-integral deletion and proves neither full-zero descent nor a finite grammar for intermediate histories.

### CTF-E11 — normalized and rooted cell-edit graphs

**Status: $[\mathrm E]$; compact summary using the normalized and rooted edit definitions of CTF-R10--CTF-R11.** Exact arithmetic tests both signs of every unit-coordinate edit on all $58$ $\mathcal U_4$ profiles, maps the $93$ accepted undirected edge occurrences to $14$ rooted vertices, and verifies charge telescoping.

All $120$ fundamental cycles and $42$ same-residue paths telescope; the graphs contain five neutral edges and $34$ neutral composites, while row $(7,4)$ has no neutral edge and realizes its two same-residue pairs only through composites of lengths $2$ and $4$.

These three finite languages establish neither a legal lift to a missing residue, larger-box connectivity, nor a universal legal generator set.

### CTF-E12 — first-return common-refinement atlas

**Status: $[\mathrm E]$; compact summary using the CTF-R10 common-refinement definition.** Exact rational and integer arithmetic exhausts $80$ cap-deletion, $93$ normalized-cell, and $93$ rooted-occurrence transitions plus $332$ rejected controls on the frozen three-row panel and reconstructs every native arc on the common refinement.

All $423$ reconstruction checks pass across $266$ accepted transitions, of which $189$ have positive endpoints and yield $306$ intervals; the four observed anatomy counts are $79$ unchanged, $76$ mixed split/merge, $18$ concatenating, and $16$ subdividing, and every positive endpoint response is nonintegral.

The anatomy labels are not motifs, and the absence of integral endpoints supplies no adjacent-integral or proper-CRT evidence beyond this panel.

### CTF-E13 — frozen flat return-patch replay

**Status: $[\mathrm E]$; summary only.** Exact integer and rational arithmetic retrospectively replays all $598$ CTF-E12 transition/control records, fitting cap and normalized flat rules on $(5,3)$, scoring $(7,4)$, and freezing before the unaugmented $(8,5)$ replay.

The cap rule reconstructs all $50/50$ positive transitions and the normalized rule all $85/85$, while every one of the $54$ rooted occurrences is residual; on the decisive frozen row $(8,5)$ all $87$ indexed transitions reconstruct and all $39$ rooted occurrences remain residual, with zero false reconstructions.

The replay predicts no other row or alternative flat grammar, and because every activated rule has causal width $u$, it supplies neither a subglobal motif nor a memory lower bound.

### CTF-E14 — rooted prefix-extrema block replay

**Status: $[\mathrm E]$; summary only.** Exact prefix-extrema block reconstruction exhausts all $93$ rooted edge occurrences, using $35$ occurrences on $(5,3),(7,4)$ for calibration and freezing before $58$ replays on $(8,5)$.

All $93$ transitions reconstruct with zero raw fallback, but every frozen replay contains a residual node and only one of the $47$ unique target-specific $(8,5)$ block states occurs in the calibration dictionary.

This retrospective transfer failure does not exclude a coarser lossless quotient and proves no cross-row grammar, subglobal causality, or memory lower bound.

### CTF-E15 — complete common-height closure incidence

**Status and domain: $[\mathrm E]$; exhaustive on $\mathcal L_{10}$ plus one zero control per row.**

**Exact computation.** Homogenize $L$ to height $z$ by

```math
v_t^{\mathrm{temp},[z]}(L):=2^{z-L_t},
\qquad
\operatorname{Obs}_z(L):=
\operatorname{cl}_A(v^{\mathrm{temp},[z]}(L)).
```

For the CTF-E15--CTF-E16 rows, where $0<z<u$ and $\gcd(u,z)=1$, put

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
\qquad(0\le t<u).
```

The canonical standard-word tree $\mathcal T_{u,z}(s)$ has node interval $[s,s+u)$ and leaves $\mathcal T_{1,\epsilon}(s)=[s,s+1)$, $\epsilon\in\{0,1\}$. Otherwise its unique ordered Farey parents satisfy

```math
\begin{gathered}
(u_{\mathrm L},z_{\mathrm L})+(u_{\mathrm R},z_{\mathrm R})=(u,z),
\qquad
u_{\mathrm L}z_{\mathrm R}-z_{\mathrm L}u_{\mathrm R}=1,\\
\frac{z_{\mathrm L}}{u_{\mathrm L}}
<
\frac zu
<
\frac{z_{\mathrm R}}{u_{\mathrm R}},
\end{gathered}
```

and its consecutive children are

```math
\mathcal T_{u_{\mathrm L},z_{\mathrm L}}(s),
\qquad
\mathcal T_{u_{\mathrm R},z_{\mathrm R}}(s+u_{\mathrm L}).
```

The root leaves spell $(a_0,\ldots,a_{u-1})$. For every tree node $I=[r,t)$,

```math
A_I:=\prod_{j=r}^{t-1}2^{a_j+1},
\qquad
B_I:=3^{t-r}.
```

A full fixed-height fiber consists of profiles with equal $\operatorname{Obs}_z$. For every source profile, every unordered pair of proper cap depths is also compared by its raw class $\operatorname{cl}_A(\operatorname{Cap}_k(L))$. Within one repeated fiber, put

```math
d_1(L,M):=\sum_t|L_t-M_t|.
```

The pair $\{L,M\}$ is an interval atom when no third fiber member lies coordinatewise between $L$ and $M$, and a strict-rank atom when no third member $K$ satisfies

```math
\max\{d_1(L,K),d_1(K,M)\}<d_1(L,M).
```

A canonical standard-seam split uses the two children of the root standard-word node and mixes the two endpoint profiles across that seam; it is neutral only if the mixed profile remains in the endpoint fiber.

**Statistics and decisive finite cases.**

```math
\begin{aligned}
\#\{\text{positive profiles plus controls}\}&=1{,}552{,}632,\\
\#\{\text{full fixed-height classes}\}&=1{,}547{,}396,\\
\#\{\text{repeated fibers}\}&=5{,}211,\\
\#\{\text{repeated-fiber members}\}&=10{,}447,\\
\#\{\text{neutral unordered pairs}\}&=5{,}261.
\end{aligned}
```

| row | repeated fibers | members | neutral pairs | maximum fiber |
|---|---:|---:|---:|---:|
| $(21,13)$ | 2 | 4 | 2 | 2 |
| $(27,17)$ | 5,092 | 10,209 | 5,142 | 3 |
| $(29,18)$ | 117 | 234 | 117 | 2 |

All other rows have only singleton fibers. There are $5{,}186$ doubletons and $25$ tripletons; the latter occur on row $(27,17)$ and supply the maximum fiber-size case.

```math
\begin{aligned}
\#\{\text{proper-depth pairs tested}\}&=7{,}483{,}743,\\
\#\{\text{raw proper-cap collisions}\}&=0,\\
\#\{\text{interval atoms}\}&=5{,}261,\\
\#\{\text{strict-rank atoms}\}&=5{,}237,\\
\#\{\text{depth-one strict-rank decompositions}\}&=24,\\
\#\{\text{neutral standard-seam splits}\}&=0.
\end{aligned}
```

The $24$ decompositions use the third member of $24$ tripletons. Of the $5{,}261$ pairs, $1{,}019$ have equal native height and $4{,}242$ have different native heights. Every exact integral response is fully supported and strictly one-signed. No repeated fiber contains a zero control, and the full fixed-height zero class is empty.

The row-$(21,13)$ input-ordinal pair $(7{,}840,2{,}842)$ gives the exact doubleton witness

```math
\begin{aligned}
z&=8,&D&=502{,}829,\\
L&=(0,0,1,1,2,0,0,0,0,0,0,0,1,0),\\
M&=(0,0,0,0,1,1,1,2,2,2,3,3,4,0),\\
\operatorname{Obs}_8(L)&=\operatorname{Obs}_8(M)=165{,}479,\\
(H(L),H(M),d_1(L,M))&=(2,4,20).
\end{aligned}
```

For $\Delta v=v^{\mathrm{temp},[8]}(M) -v^{\mathrm{temp},[8]}(L)$,

```math
\begin{aligned}
\Delta v={}&(0,0,128,128,64,-128,-128,-192,-192,-192,
-224,-224,-112),\\
A^{-1}\Delta v
={}&(-1024,-1536,-1152,-1664,-1216,-896,-1408,\\
&\quad -1088,-1728,-1344,-1056,-1696,-1328).
\end{aligned}
```

This pair is both an interval atom and a strict-rank atom.

**Boundary.** No nonzero full-zero profile occurs. This finite result proves neither universal fiber atomicity nor raw-cap injectivity, does not instantiate CTF-R14a or the minimal-zero clause of CTF-R13b, and makes no claim beyond $\mathcal R_{10}$.

### CTF-E16 — factor-conditioned descent and charged standard trees

**Status: $[\mathrm E]$; two independent exhaustive exact computations on the stated finite domains.**

#### Factor-conditioned cap descent

**Status: $[\mathrm E]$; summary only:** exact integer enumeration tests every profile in $\mathcal L_{10}$ on the thirteen governing proper-prime-power panels and the complete row-$(27,17)$ divisor ladder, calling a profile projected zero when its common-height character vanishes modulo $q\mid D$ and $q$-cap-primitive when every proper cap character is nonzero modulo $q$.

Among $74{,}943$ projected-zero profile-modulus records, $35{,}627$ have a proper cap zero and $39{,}316$ are $q$-cap-primitive; all $277$ inclusion-minimal records and all $28$ largest-factor projected-zero profiles are cap-primitive, and the row-$(12,7)$ profile $L=(0,0,1,2,0,0,1,0)$ is zero modulo $q=23$ with every proper cap nonzero modulo $23$.

Thus proper-divisor cap descent is false on this exact finite domain, but no record is a full-modulus zero profile, so the result neither refutes CTF-C1 nor transfers beyond the displayed projected panels.

#### Charged standard-tree anatomy

**Domain and exact computation.** The population is all $5{,}261$ full same-class CTF-E15 pairs: $1{,}019$ equal-native-height pairs and $4{,}242$ cross-height pairs. Put

```math
\Delta v:=v^{\mathrm{temp}}(M)-v^{\mathrm{temp}}(L),
\qquad
\Delta y:=A^{-1}\Delta v\in\mathbb Z^u.
```

A Green-order pass means every coordinate of $\Delta y$ is strictly positive or every coordinate is strictly negative. In the canonical binary standard-word tree, an interval node $I=[s,t)$ is active when $\operatorname{supp}(\Delta v)\cap I\ne\varnothing$ and neutral when its exact interval charge

```math
\Theta_I(\Delta v)
=A_I\Delta y_t-B_I\Delta y_s
```

vanishes modulo $D$. For consecutive children $I=I_{\mathrm L}I_{\mathrm R}$, every occurrence verifies

```math
\Theta_I
=
B_{I_{\mathrm R}}\Theta_{I_{\mathrm L}}
+A_{I_{\mathrm L}}\Theta_{I_{\mathrm R}}.
```

Every node and child-composition occurrence is reconstructed with exact integers.

**Statistics and decisive case.**

```math
\begin{aligned}
\#\{\text{Green passes / falsifiers}\}&=5{,}261/0,\\
\#\{\text{first-return refinement intervals}\}&=14{,}447,\\
\#\{\text{standard-node / internal-node occurrences}\}
&=173{,}831/84{,}285,\\
\#\{\text{inactive exact-zero nodes}\}&=34{,}157,\\
\#\{\text{active exact-nonzero nodes}\}&=139{,}674,\\
\#\{\text{proper active neutral nodes}\}&=0.
\end{aligned}
```

Both root children are active and nonneutral for all pairs. After orienting $\Delta y$ positively, their charge signs are

```math
(+,+):\ 3{,}515,\qquad
(+,-):\ 1{,}083,\qquad
(-,+):\ 663,\qquad
(-,-):\ 0.
```

The maximum exact condition ratio is attained by the following row-$(29,18)$ pair. Here $D=149{,}450{,}423$ and the input ordinals are $(1{,}096{,}385,574{,}149)$:

```math
\begin{aligned}
L&=(0,0,1,1,2,2,0,0,0,0,0,0,0,0,0,1,1,1,0),\\
M&=(0,0,0,0,1,2,2,3,3,4,3,3,4,2,3,1,0,0,0),\\
\Delta y={}&(-8192,-12288,-9216,-13312,-9728,-7168,\\
&-10752,-8448,-13568,-10624,-8448,-13568,\\
&-10624,-16896,-13056,-10240,-15360,-11264).
\end{aligned}
```

Thus

```math
\frac{\max_t|\Delta y_t|}{\min_t|\Delta y_t|}
=\frac{16896}{7168}=\frac{33}{14}.
```

At its root seam $5$, $\Theta_{\mathrm{root}}=-8192D$, while its two active children satisfy

```math
\Theta_{\mathrm L}=155{,}648\not\equiv0\pmod D,
\qquad
\Theta_{\mathrm R}=-5{,}751{,}761{,}920
\equiv76{,}804{,}577\not\equiv0\pmod D.
```

Its $35$ nodes comprise $30$ active nonzero and $5$ inactive zero nodes, with no proper active neutral node.

**Boundary.** The $39{,}316$ proper-divisor counterexamples do not test full-modulus CTF-C1, whose nonzero full-zero antecedent is absent. Green no-crossing remains open beyond the $5{,}261$ exact pairs, and the charged census proves no finite seam kernel, cone theorem, or compressed grammar. Profile-modulus records and node occurrences are not counts of distinct profiles or abstract node types.

### CTF-E17 — sampled row-$(31,19)$ obstruction separation

**Status: $[\mathrm E]$; summary only:** on $(n,u,z)=(31,19,12)$, where $D=985{,}222{,}181$ and the positive legal language has size $4{,}552{,}274$, CPython 3.12.4 MT19937 seed $20260730$ samples stars-and-bars profiles exactly uniformly without replacement, canonically roots and validates them, and computes $\operatorname{Obs}_{12}$ with exact integers until $1{,}000{,}000$ distinct positive profiles are accepted.

The run uses $1{,}129{,}076$ draws, finds $1{,}000{,}000$ distinct full residues and zero full same-class pairs against the independent-uniform birthday baseline $507.49923179$, while proper factors retain abundant collisions and the cyclic full-residue gap has minimum $1$ attained $2{,}655$ times and unique maximum $13{,}962$.

Thus this large sample exhibits strong full-modulus separation but supplies no new Green pair, constrains none of the unsampled $3{,}552{,}274$ profiles without an additional statistical model, and proves neither injectivity, equidistribution, coarse spacing, nor a result on another row.

### CTF-E18 — complete exceptional-skeleton geometry

**Status: $[\mathrm E]$; summary only:** exact Python-integer reconstruction exhausts all $1{,}552{,}622$ nonzero endpoint-zero legal profiles in $\mathcal L_{10}$ and classifies all $5{,}261$ CTF-E15 same-class pairs by coarea slack, standard and exceptional arcs, exceptional rank, full-modulus rank-one and rank-two pins, fully decorated skeleton signatures, and the coarse cyclic signature obtained by replacing each exceptional block with its temporal length, dyadic exponent, and following standard-run length, with zero structural falsifiers or integrity failures.

There are no zero-slack profiles; exceptional ranks $1,2,3,4,5$ contain $1{,}072{,}021$, $379{,}312$, $90{,}250$, $10{,}571$, and $468$ profiles, so $1{,}451{,}333$ have rank at most two, yet no rank-one shifted source vanishes modulo $D$ and no rank-two record has both elimination numerators zero modulo $D$; every exact decorated skeleton is unique, while the coarse projection collapses to $323$ cyclic shapes with largest class $731{,}530$.

Thus coarea bounds exceptional mechanisms and coarse geometry compresses strongly while arithmetic source and codistance data retain profile specificity, but the result is exhaustive only on the ten CTF-E1 rows, contains no nonzero full-zero profile, gives no all-row rank or signature law, and uses a postselected $323$-shape projection.

### Historical $\rho$-cascade divisibility null model

**Status: $[\mathrm E]$; summary only.** Exact modular dynamic programming exhausts every fixed-weight word on $\{(6,3),(8,5),(10,5),(11,6),(12,6),(13,8),(15,9),(16,9),(16,10),(19,11),(21,13),(22,13),(23,14),(24,15)\}$, while independent NumPy PCG64 seed-$42$ streams sample words with replacement on $(16,9),(19,11),(21,13),(22,13),(24,15),(27,17),(29,18),(32,20),(35,22)$ at respective sizes $1{,}000,5{,}000,20{,}000,20{,}000,100{,}000,500{,}000,500{,}000,500{,}000,500{,}000$ and compute $\rho(b)\bmod D$, $D=2^n-3^u$, exactly.

Eleven of the fourteen exhaustive rows have no residue zero; on those rows the normalized character-Fourier RMS lies in $[0.895,1.008]$ and retained exact occupancy differs from the independent-uniform prediction by at most $0.029$, while the sampled occupancy error is at most $0.25$ percentage points and the observed-to-predicted collision ratio lies in $[0.921,0.987]$ on the five panels with at least $100{,}000$ samples.

Thus the allowed nonzero residues show no stable bias, subgroup concentration, or anomalous occupancy signal that isolates divisibility beyond the exact exclusion of zero, but these finite panels are not an equidistribution or Poisson theorem, explain no zero residue probabilistically, and do not transfer to the later legal-profile obstruction map.

### CTF-N1 — Relaxed adjacent-minimum certificate

**Status: $[\mathrm N]$; summary-only exact negative certificate.** On row $(12,7)$, profiles $L_+=(0,0,0,1,0,1,0,0)$ and $L_-=(0,0,0,1,1,0,1,0)$ supply arc types satisfying $32(155)-27(183)=19$ and $8(175)-9(155)=5$.

The freely assembled two-edge path has $183\ge155\le175$, so relaxed adjacent-minimum monotonicity is false.

The arcs come from different bridges, are not same-bridge adjacent, and form no directed circuit, so the certificate does not refute CTF-C2.

## 13. Open And Negative Disposition

### Open interfaces

IA-R3.42 supplies the peel identity, $U'\in\mathbb Z_{\ge0}^u$, and $b_t^J\in\{-2,-1,0,1\}$, but no defined universal correction class or exclusion/absorption predicate. This unformalized gap is not an open statement and is unavailable as a premise. Likewise, IA-R5.15f classifies exactly the two-internal-source neutral motif but defines no broader quantified height-two classification claim.

The following exact open statements are likewise unavailable as premises.

1. $[\mathrm O]$ **IA-R3.28 finite-map rigidity.** The directed-cycle implication is stated exactly in Section 9; IA-R3.28 proves only the state update.

2. $[\mathrm O]$ **CTF-C1 vertical cap descent.** CTF-R13b and CTF-R15 do not prove CTF-C1: CTF-R15 lowers any union of positive-superlevel components legally but preserves zero obstruction only when that component charge vanishes, and no such proper charge is forced; CTF-E16 refutes only proper-divisor analogues.

3. $[\mathrm O]$ **CTF-C2 first-return circuit exclusion.** The exact conjectural implication is stated in CTF-C2. CTF-R2--CTF-R15c do not imply it.

4. $[\mathrm O]$ **Green no-crossing for full same-class legal profiles.** For two distinct legal profiles on one fixed row with the same common-height obstruction class, it remains open whether

   ```math
   A^{-1}
   \left(
   v^{\mathrm{temp},[z]}(M)
   -
   v^{\mathrm{temp},[z]}(L)
   \right)
   \in
   \mathbb Z_{>0}^u\cup\mathbb Z_{<0}^u.
   ```

   Finite evidence and geometry only: CTF-E15--CTF-E18.

5. $[\mathrm O]$ **Legal inverse theorem for finite relation lattices.** On a coprime positive-$D$ row, fix a finite $\mathcal E\subset\mathbb Z$ and define

   ```math
   \operatorname{ev}_{\gamma,\mathcal E}:
   \mathbb Z^{\mathcal E}\longrightarrow\mathbb Z/D\mathbb Z,
   \qquad
   (c_\ell)_{\ell\in\mathcal E}
   \longmapsto
   \sum_{\ell\in\mathcal E}c_\ell\gamma^\ell,
   ```

   ```math
   \mathcal L_{\mathcal E}
   :=
   \ker\operatorname{ev}_{\gamma,\mathcal E}.
   ```

   Because $\mathcal E$ is finite, this kernel is a finite-rank integral lattice and therefore has circuits and a Graver basis. For $\mathbf g,\mathbf c\in\mathbb Z^{\mathcal E}$, write $\mathbf g\sqsubseteq\mathbf c$ when $g_\ell c_\ell\ge0$ and $|g_\ell|\le|c_\ell|$ for every $\ell$, and put

   ```math
   \operatorname{Gr}(\mathcal L_{\mathcal E})
   :=
   \left\{
   \mathbf g\in\mathcal L_{\mathcal E}\setminus\{\mathbf0\}:
   \nexists\,
   \mathbf h\in\mathcal L_{\mathcal E}\setminus\{\mathbf0,\mathbf g\}
   \text{ with }\mathbf h\sqsubseteq\mathbf g
   \right\}.
   ```

   Define bridge realizability by

   ```math
   \mathbf c\in\mathcal B_{\mathcal E}
   \Longleftrightarrow
   \exists\,L:
   \left[
   \begin{gathered}
   \mathbf c\in\mathcal L_{\mathcal E},\quad
   L\ne0,\quad L\text{ maximum-rooted and legal},\quad
   D\mid\rho(L),\\
   \operatorname{supp}(Q_L^{\mathrm K})\subseteq\mathcal E,\\
   Q_L^{\mathrm K}(X)
   =
   \sum_{\ell\in\mathcal E}c_\ell X^\ell
   \end{gathered}
   \right].
   ```

   ```math
   [\mathrm O]\qquad
   \forall\,
   \mathbf c\in\mathcal B_{\mathcal E},\quad
   \exists\,r\in\mathbb Z_{\ge1},\
   \mathbf g^{(1)},\ldots,\mathbf g^{(r)}
   \in
   \operatorname{Gr}(\mathcal L_{\mathcal E})
   \cap\mathcal B_{\mathcal E}:
   \qquad
   \mathbf c=\sum_{j=1}^r\mathbf g^{(j)},
   \qquad
   \mathbf g^{(j)}\sqsubseteq\mathbf c
   \quad(1\le j\le r).
   ```

   Ordinary Graver decomposition omits the required membership $\mathbf g^{(j)}\in\mathcal B_{\mathcal E}$, so it does not prove this open statement.

### Exact negative and insufficient mechanisms

Each item below states only the weakest implication actually refuted by its certificate or finite panel.

1. $[\mathrm N]$ **Unconstrained all-legal direct loss.** By CBR-R1, neither CBR-R1.3 nor CBR-R1.4 admits an absolute positive lower-bound constant on every nonzero legal bridge. The counterfamily is not integer-admissible, so admissible-only and independently high-complexity bounds remain unrefuted.

2. $[\mathrm N]$ **Floor loss into a fixed basin.** The imported exact fixed-row endpoint theorem is

   ```math
   [\mathrm I]\qquad
   m_{\min}(n,u)
   :=
   \min_{\substack{w\in\{0,1\}^n\\\sum_jw_j=u}}
   \min_{0\le j<n}\frac{\rho_j(w)}D
   =
   \frac{3^u-2^u}{2^n-3^u}.
   \tag{WFE-W7}
   ```

   *By WFE-W7: the clumped word $1^u0^{n-u}$ realizes the exact rooted fixed-row minimum.*

   Along positive-$D$ near-critical rows with $\varepsilon_{n,u}\to0^+$, this minimum is unbounded. Therefore minimizing the word floor alone cannot place every row below one fixed positive basin threshold. This does not refute a basin argument supplemented by an arithmetic or localization restriction.

3. $[\mathrm E]$ **Uniform Mahler-size continuation of the two-Knight screen.** For a monic polynomial $Q$ with roots counted with multiplicity, put

   ```math
   \mathcal M(Q):=\prod_{Q(\alpha)=0}\max\{1,|\alpha|\}.
   ```

   The screen exhausts the $4{,}845$ choices

   ```math
   1\le c_1<d_1<c_2<B\le20,
   \qquad
   Q(X)=X^B-X^{B-c_1}+X^{B-d_1}-X^{B-c_2}+1.
   ```

   It uses IEEE-754 binary64 shifted unit-circle quadrature at $4{,}096$ points, refinement at $8{,}192$ and $16{,}384$ points, and independent numerical root products through degree $128$. The decisive exhaustive case is

   ```math
   Q_s(X)
   :=
   X^{16s}-X^{10s}+X^{6s}-X^{5s}+1
   =
   Q_1(X^s),
   \qquad s\ge1,
   ```

   with

   ```math
   \mathcal M(Q_s)
   =
   \mathcal M(Q_1)
   \approx1.90179579
   >
   1.57767161
   \qquad(s\ge1).
   ```

   The equality $\mathcal M(Q_1(X^s))=\mathcal M(Q_1)$ is exact; the displayed decimals are numerical and have no interval-arithmetic certificate. Thus the direct uniform Mahler-size gate fails at arbitrarily large degrees at the tested precision. This does not exclude a row-specific factor, residue-field, or reciprocal-band argument.

4. $[\mathrm E]$ **Radius at most two for the low-height interval hull.** RT-E1 contains five negative-base-gap records with $R_{\min}>1$, of which three have $R_{\min}>2$ and one has $R_{\min}=6$. Hence radii one and two do not exclude every negative record in that finite population. The panel does not refute the existence of some larger universal radius.

5. $[\mathrm E]$ **Legality or cap nesting without the full-zero premise.** CTF-E1 finds no proper cap zero, so legality and cap nesting alone do not imply the CTF-C1 conclusion. It also finds no full cap zero and therefore does not test CTF-C1 itself.

6. $[\mathrm N]$ **Freely mixed adjacent-minimum monotonicity.** CTF-N1 gives a relaxed two-edge interior minimum using arcs from different $(12,7)$ bridges. They are not same-bridge adjacent and do not close a circuit, so CTF-C2 remains unrefuted.

7. $[\mathrm E]$ **Proper-divisor cap descent.** CTF-E16 refutes the proper-divisor cap-descent implication on its exact projected-zero population. No record in that panel is a full-modulus counterexample.

8. $[\mathrm N]$ **Canonical-depth or decorated-$011$ excursion contraction.** CTF-R5a makes the canonical-depth high-digit state and carry identically zero on every integer-admissible bridge, so its primitive-excursion decomposition is vacuous there. CTF-E5 finds six decorated $(011,111,(2,1,-3))$ atoms only among nonintegral rational responses on $\mathcal L_{10}$; therefore neither the local recurrence nor those finite specimens establish an integral arbitrary-scale atom, a legality-preserving deletion, or CTF-C2.
