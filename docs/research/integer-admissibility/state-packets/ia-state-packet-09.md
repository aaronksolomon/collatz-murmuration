# Integer Admissibility — State Packet 09

Date: 2026-08-01

Revision: v2

Status: task-neutral standalone research-state packet; formula-first
self-containment revision

Current through: 2026-08-01

Named-result boundary: `SDP-R1`--`SDP-R18b`, with inherited IA, CTF, NDC,
CBR, CRF, and finite-result boundaries stated where they materially shape
the spine

Scope: important proved structure, finite boundaries, unresolved theoretical
interfaces, and closed or insufficient routes. This packet is an orientation
artifact, not a second results ledger and not a repository-wide IA strategy
reconciliation.

Use the status labels literally:

```math
[\mathrm P]=\text{proved},
\quad
[\mathrm I]=\text{imported proved},
\quad
[\mathrm{CAP}]=\text{computer-assisted proved on a stated finite domain},
\quad
[\mathrm C]=\text{conditional proved},
\quad
[\mathrm E]=\text{finite empirical},
\quad
[\mathrm O]=\text{open},
\quad
[\mathrm N]=\text{false, closed, or insufficient}.
```

Canonical proofs remain in the source files listed in Section 11. Every
result retained below nevertheless states its own mathematical content;
result codes supply provenance, not missing definitions. This packet has no
separate provenance companion or copied proof layer.

The order below follows mathematical dependency and scope. It does not rank
open questions, recommend a research route, or prescribe work.

## 1. Fast Orientation

The workspace studies signed Collatz cycles through one common descent
boundary. Its organizing picture is

```math
\text{signed odd cycle}
\longleftrightarrow
\Psi_s\text{ periodic orbit}
\longleftrightarrow
\text{positive odd quotient circuit}
\longleftrightarrow
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)=0
\longleftrightarrow
\operatorname{Core}_{\mathrm{desc}}(L;\gamma)=0.
```

For coprime rows, Brox sources, the lifted-height character, and the Knight
boundary are unit-multiple presentations of this same modular obstruction.
They are useful because they retain different structure, not because they
provide independent congruences.

The sign-uniform layer is descent closure. CTF is the positive-$D$
geometric layer: it retains proper cap truncations, coarea slack, and the
positive Green cone that descent compression forgets. The cases
$-1,-5,-17$ form the low-rank negative calibration boundary; in particular,
any sign-uniform classification must account for the positive-height
$-17$ atom.

Sparse descent-polygon data display low-rank closure, while the horizontal
legal-cell, cap, and Green views retain high-rank geometry. These are dual
structural presentations of one obstruction. Neither is assigned priority in
this packet.

SDP-R18--SDP-R18b identify the common underlying object: a normalized
$\langle u,z\rangle$-semimodule whose gap ideal is the legal-cell ideal,
whose minimal generator number is $\delta$, whose flat numerator is the SDP
core, and whose cyclic monomial-ideal presentation specializes to the Collatz
quotient circuit.

## 2. Exact Setting And Dictionary

Fix

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u\ne0,
\qquad
Q=|D|,
\qquad
s=\operatorname{sgn}(D).
```

```math
\lambda_3:=\log_2 3,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\bar\varepsilon_{n,u}:=\frac{\varepsilon_{n,u}}u,
\qquad
\Lambda_{n,u}:=\frac{2^n}{3^u}.
```

Write $[r]_m\in\{0,\ldots,m-1\}$ for the least residue. Temporal indices
are cyclic modulo $u$ and physical indices modulo $n$. The lower-mechanical
increment word and a maximum-rooted legal bridge are

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor,
```

```math
L=(L_t)_{t\in\mathbb Z/u\mathbb Z},
\qquad
L_0=L_u=0,
\qquad
L_t\ge0,
\qquad
L_{t+1}\le L_t+a_t.
```

Put

```math
H=\operatorname{ht}(L),
\qquad
g_t=a_t+L_t-L_{t+1}\ge0,
\qquad
j_t=t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t,
\qquad
j_{t+1}-j_t=g_t+1,
```

```math
v_t=2^{H-L_t},
\qquad
w(L)=(1\,0^{g_0})\cdots(1\,0^{g_{u-1}}).
```

For a binary word $w$ of length $n$ with $u$ one-bits,

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2},
\qquad
T_w(x)=\frac{3^ux+\rho(w)}{2^n}.
```

The bridge is integer-admissible iff $D\mid\rho(L)$, where
$\rho(L):=\rho(w(L))$. For physical rotation $w^{(j)}$ define

```math
R_j:=\operatorname{ent}(w^{(j)}),
\qquad
X_j:=\frac{\rho_j(w)}D,
\qquad
\upsilon_j:=\frac{X_j-R_j}{2^n},
```

```math
R_{j+1}=T_{w_j}(R_j)+\kappa_j2^{n-1}.
```

Here $\operatorname{ent}(W)$ is the least nonnegative entrance realizing
the rooted parity block $W$, and
$\operatorname{end}(W):=T_W(\operatorname{ent}(W))$.

The temporal transfer operators and rooted cyclic character are

```math
(\mathsf A_a^{\mathrm{br}}x)_t
=2^{a_t+1}x_{t+1}-3x_t,
\qquad
(\mathsf A_{\mathbf g}^{\mathrm{odd}}x)_t
=2^{g_t+1}x_{t+1}-3x_t,
```

```math
\operatorname{Char}_{a,t}(q)
:=
\sum_{j=0}^{u-1}
\left(\prod_{i=0}^{j-1}2^{a_{t+i}+1}\right)
3^{u-1-j}q_{t+j},
\qquad
\operatorname{Char}_a:=\operatorname{Char}_{a,0},
```

```math
\operatorname{Char}_{a,t}(\mathsf A_a^{\mathrm{br}}x)=Dx_t,
\qquad
q\in\mathsf A_a^{\mathrm{br}}\mathbb Z^u
\iff
|D|\mid\operatorname{Char}_a(q),
\qquad
[q]:=q+\mathsf A_a^{\mathrm{br}}\mathbb Z^u.
```

Write $\mathbf v(L)=(v_t)_t=(2^{H-L_t})_t$. On $D>0$, $L$ has
**positive integral repayment** iff

```math
\eta:=(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf v(L)
\in\mathbb Z_{>0}^u.
```

For $0\le k\le H$, its cap source is

```math
\operatorname{Cap}_k(L)
:=
\sum_{r=0}^{k}2^r\mathbf1_{\{H-L=r\}}
=
\mathbf v(L)\mathbf1_{\{H-L\le k\}}.
```

It is proper when $k<H$. The positive top-arc number, exceptional count,
and coarea slack are

```math
m_{\mathrm{top}}(L)
:=\#\operatorname{comp}_{\mathrm{cyc}}\{t:L_t=H\},
\qquad
e_{\mathrm{exc}}(L)
:=\#\{\text{top arcs not of type }(A,B,q)=(8,9,5)\},
```

where the standard type has increment block $10$ and height pattern
$(H-1,H,H-1)$.

```math
\operatorname{slack}_{\mathrm{co}}(L)
:=z+1-H-m_{\mathrm{top}}(L).
```

On a coprime row with $0<z<u$, let

```math
\pi(r)z\equiv r\pmod u,
\qquad
L_r^{\mathrm K}:=L_{\pi(r)},
\qquad
\operatorname{plat}_{\mathrm K}(L)
:=1+\#\{1\le r<u:L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\},
```

```math
(\partial^{\mathrm K}q)(X)
:=(2q_0-q_{u-1})
+\sum_{r=1}^{u-1}(q_r-q_{r-1})X^{u-r},
\qquad
Q_L^{\mathrm K}:=\partial^{\mathrm K}(2^{H-L^{\mathrm K}}).
```

The mechanical weights, floor, and rooted loss are

```math
\omega_t:=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
\rho_{\mathrm{mech}}(n,u):=\sum_{t=0}^{u-1}\omega_t,
\qquad
m_{\mathrm{mech}}(n,u):=\frac{\rho_{\mathrm{mech}}(n,u)}D,
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\sum_{t=0}^{u-1}\omega_t(1-2^{-L_t}).
```

For a noncoprime row,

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
\qquad
D_{\mathrm{cof}}
=\frac D{D_{\mathrm{red}}}
=\sum_{s=0}^{d-1}\mathsf U^s\mathsf V^{d-1-s}.
```

For reduced bridges $L^{[s]}$ set

```math
\operatorname{ent}_s:=\operatorname{ent}(w(L^{[s]})),
\qquad
\operatorname{end}_s:=\operatorname{end}(w(L^{[s]})),
```

```math
\delta_s
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]};n_0,u_0),
\qquad
\boldsymbol\delta=(\delta_s)_{s\in\mathbb Z/d\mathbb Z},
```

```math
\Theta(\boldsymbol\delta)
:=
\sum_{s=0}^{d-1}\mathsf U^s\mathsf V^{d-1-s}\delta_s,
\qquad
(\mathsf A_d^{\mathrm{out}}r)_s
:=\mathsf U r_{s+1}-\mathsf V r_s.
```

```math
(\nabla\mathbf r)_s
:=r_{s+1}-r_s
:=c_s^{\mathrm{sh}},
\qquad
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
\iff\text{cofactor closure}.
```

Choose $c,k\in\mathbb Z$ with $cu_0+kz_0=1$ and define

```math
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]/(S^d-1,\,Y^{u_0}-2S^k),
\qquad
f_d:=2S^cY^{z_0}-3,
\qquad
m_{f_d}:\mathscr K_d\to\mathscr K_d,
\quad x\mapsto f_dx.
```

For sheet lift gauges $k_s\in\mathbb Z$,

```math
\widehat R_s:=\operatorname{ent}_s+\mathsf U k_s,
\qquad
\widehat H_s:=\operatorname{end}_s+\mathsf V k_s,
\qquad
x_s^{(a)}:=\widehat R_s+\frac{\mathsf U a}{D_{\mathrm{red}}}.
```

Put $r_t:=[tz]_u$.

The descent rank is

```math
\delta
=r_{\mathrm{def}}(L)
:=\#\{t:g_t>0\}.
```

List the positive-gap sites cyclically as $\tau_i$. Let $h_i>0$ be the
gap height there and $d_i>0$ the temporal distance to the next positive-gap
site. Then

```math
E_i^{\mathrm{desc}}
:=-uL_{\tau_i}-r_{\tau_i},
\qquad
\sum_i h_i=z,
\qquad
\sum_i d_i=u,
\qquad
E_{i+1}^{\mathrm{desc}}-E_i^{\mathrm{desc}}=uh_i-zd_i.
```

On a coprime row with $Q>1$, choose $q_{\mathrm K},k_{\mathrm K}\in\mathbb Z$
with $q_{\mathrm K}u-k_{\mathrm K}n=1$. The canonical Knight unit modulo $Q$
is

```math
\gamma:=2^{q_{\mathrm K}}3^{-k_{\mathrm K}},
\qquad
\gamma^u=2,
\qquad
\gamma^n=3,
\qquad
\gamma^z=\frac32.
```

The lifted-height character is

```math
\mathcal P_L(Y)
:=
\sum_{t=0}^{u-1}Y^{-uL_t-r_t}.
```

The Laurent descent boundary is

```math
\operatorname{Bd}_{\mathrm{desc}}(L;Y)
=
\sum_{t=0}^{u-1}
Y^{-uL_t-r_t}(Y^{ug_t}-1)
=
(Y^z-1)\mathcal P_L(Y),
```

and its sparse evaluation is

```math
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
=
\sum_{i=0}^{\delta-1}
(2^{h_i}-1)\gamma^{E_i^{\mathrm{desc}}}.
```

For every descent root $i$, $\mathscr H_i$ is Brox's positive source. On
a closed signed integer cycle,

```math
\mathscr H_i=QM_i,
\qquad
M_i\in2\mathbb Z+1,
\qquad
M_i>0.
```

The $M_i$ form the positive odd quotient circuit. The post-descent signed
magnitude map is

```math
\Psi_s(r)
=
\operatorname{odd}
\left(
3^{\nu_2(r+s)}\operatorname{odd}(r+s)-s
\right),
```

with $r=1$ a terminal boundary on the negative branch. If
$r_i+s=2^{p_i}M_i$ and
$h_i=\nu_2(3^{p_i}M_i-s)$, then

```math
r_{i+1}=\frac{3^{p_i}M_i-s}{2^{h_i}},
\qquad
\sum_i p_i=u,
\qquad
\sum_i h_i=z.
```

On the positive branch put $X_t^{\mathrm{odd}}:=X_{j_t}$ and define the
shifted defect state and interval gap mass

```math
W_i^{\mathrm{def}}:=\frac{X_{\tau_i}^{\mathrm{odd}}+1}{2},
\qquad
G_I^{\mathrm{gap}}:=\sum_{t\in I}g_t.
```

The tight rays are

```math
\operatorname{Ray}_s(p)=2^p-s.
```

Equivalently, they are the states with quotient $M=1$. The partial
first-return exponent $\operatorname{Ret}_s(p)$ is defined only if the
forward $\Psi_s$ orbit next reaches a tight ray; on the negative branch it
may instead reach the boundary $r=1$.

## 3. Inherited IA Theorem Spine

This section retains Packet 08's canonical `IA-R1`--`IA-R9` layer in
formula-first form. Here $D>0$ unless a display explicitly uses $|D|$.

### 3.1 Cyclic transfer and obstruction

For

```math
(Cy)_i=A_iy_{i+1}-B_iy_i=q_i,
\qquad
A=\prod_iA_i,
\qquad
B=\prod_iB_i,
```

where $i\bmod m$, $m\ge1$, and $A\ne B$. Let
$C:\mathbb Z^m\to\mathbb Z^m$ be the displayed cyclic operator. For
$I=[r,s)$ put

```math
A_I:=\prod_{i=r}^{s-1}A_i,
\qquad
B_I:=\prod_{i=r}^{s-1}B_i,
```

```math
\Theta_I(q)
:=
\sum_{j=r}^{s-1}
\left(\prod_{i=r}^{j-1}A_i\right)
\left(\prod_{i=j+1}^{s-1}B_i\right)q_j.
```

Then

```math
A_Iy_s-B_Iy_r=\Theta_I(q).
\tag{IA-R1.2}
```

```math
\det C=(-1)^{m-1}(A-B),
\qquad
\operatorname{SNF}(C)=\operatorname{diag}(1,\ldots,1,|A-B|).
\tag{IA-R1.3}
```

For the noncoprime sheet ring and transfer element,

```math
\mathscr K_d/(f_d)\cong\mathbb Z/D\mathbb Z,
\qquad
\operatorname{SNF}(m_{f_d})
=\operatorname{diag}(1,\ldots,1,D).
\tag{IA-R1.5}
```

### 3.2 IA-R2 — Legal bridges, Green geometry, and boundary

```math
\mathsf A_{\mathbf g}^{\mathrm{odd}}\operatorname{diag}(2^L)
=
\operatorname{diag}(2^L)\mathsf A_a^{\mathrm{br}}.
\tag{IA-R2.1}
```

With $\alpha=(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf1$ and
$y=(\mathsf A_a^{\mathrm{br}})^{-1}2^{-L}$,

```math
\alpha-y
=
\sum_{h=1}^{H}2^{-h}
(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf1_{\{L\ge h\}}.
\tag{IA-R2.2}
```

On the coprime legal domain,

```math
J_h:=\{r:L_r^{\mathrm K}\ge h\},
\qquad
\operatorname{wt}_\omega(J):=\sum_{r\in J}\omega_{\pi(r)},
```

```math
|\partial_zJ|
:=\sum_{r\bmod u}|\mathbf1_J(r)-\mathbf1_J(r-z)|,
\qquad
\operatorname{rise}(L):=\sum_t\max\{0,L_{t+1}-L_t\}.
```

```math
Q_L^{\mathrm K}
=
2^H-
\sum_{h=1}^{H}2^{H-h}\partial^{\mathrm K}\mathbf1_{J_h},
\qquad
H\le\operatorname{plat}_{\mathrm K}(L)-2,
\tag{IA-R2.27}
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=\sum_{h=1}^{H}2^{-h}\operatorname{wt}_\omega(J_h),
\qquad
\sum_h|\partial_zJ_h|=2\operatorname{rise}(L)\le2z.
```

For a hypothetical nontrivial positive cycle with $n\ge505$,

```math
0<X_j=R_j<2^n,
\qquad
\upsilon_j=0,
\qquad
\kappa_j=0
\quad(0\le j<n).
\tag{IA-R2.43}
```

### 3.3 IA-R3 — Integral repayment and noncoprime sheets

For $d=\gcd(n,u)$,

```math
0\longrightarrow\mathbb Z/D_{\mathrm{cof}}\mathbb Z
\xrightarrow{[r]\mapsto[D_{\mathrm{red}}r]}
\mathbb Z/D\mathbb Z
\xrightarrow{[r]\mapsto[r]}
\mathbb Z/D_{\mathrm{red}}\mathbb Z
\longrightarrow0,
\tag{IA-R3.4}
```

```math
\text{the sequence splits}
\iff
\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
=\gcd(D_{\mathrm{red}},d)=1.
\tag{IA-R3.5}
```

```math
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
\iff
\boldsymbol\delta=q\mathbf1+\mathsf A_d^{\mathrm{out}}\mathbf r,
\qquad
(\mathsf A_d^{\mathrm{out}}\mathbf r)_s
=\mathsf U r_{s+1}-\mathsf V r_s,
\tag{IA-R3.8}
```

```math
\left\langle\boldsymbol\delta,\nabla\mathbf r\right\rangle
=
\frac{\mathsf U+\mathsf V}{2}\|\nabla\mathbf r\|_2^2.
\tag{IA-R3.9}
```

For $d>1$, cofactor closure is equivalent to a constant lifted seam:

```math
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
\iff
\exists(\mathbf k,a):
\widehat H_s-\widehat R_{s+1}=a
\quad(s\bmod d).
\tag{IA-R3.18}
```

```math
x_s^{(a)}\in\mathbb Z\ \forall s
\iff
a\equiv0\pmod{D_{\mathrm{red}}}.
\tag{IA-R3.19}
```

For $z_0<u_0$,

```math
\operatorname{ent}_s\equiv3\pmod4,
\qquad
\widehat R_s-\widehat R_{s+1}\in4\mathbb Z,
\tag{IA-R3.20}
```

```math
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
\Longrightarrow
\left[
L^{[0]}=\cdots=L^{[d-1]}
\ \lor\
\operatorname{osc}(\boldsymbol\delta)\ge4(\mathsf U+\mathsf V)
\right].
\tag{IA-R3.21}
```

For $H\ge0$ define the exact legal reduced-row loss envelope

```math
\omega_t^{(0)}
:=2^{t+\lfloor tz_0/u_0\rfloor}3^{u_0-1-t},
\qquad
B_H^{\mathrm{leg}}
:=\sum_{t=0}^{u_0-1}\omega_t^{(0)}
\left(1-2^{-\min\{H,\lfloor tz_0/u_0\rfloor\}}\right).
```

```math
B_H^{\mathrm{leg}}<4(\mathsf U+\mathsf V)
\Longrightarrow
\nexists\text{ nonzero least-period admissible }L
\text{ with }\operatorname{ht}(L)\le H.
\tag{IA-R3.23}
```

For full gluing, meaning $\widehat H_s=\widehat R_{s+1}$ for every $s$,

```math
\max_s k_s\le
\left\lfloor\frac{\mathsf V-1}{D_{\mathrm{red}}}\right\rfloor,
\qquad
\widehat R_s<\frac{\mathsf U^2}{D_{\mathrm{red}}},
\tag{IA-R3.24}
```

```math
\frac{\mathsf U^2}{D_{\mathrm{red}}}\le2^{71}
\Longrightarrow
\text{no nontrivial positive cycle on the reduced row},
\tag{IA-R3.25}
```

where IA-R3.25 is conditional on the verified basin below $2^{71}$.

```math
k_{s+1}
=
\left\lfloor
\frac{\operatorname{end}_s+\mathsf V k_s}{\mathsf U}
\right\rfloor.
\tag{IA-R3.28}
```

For the positive top peel, let

```math
\mathsf A_a^{\mathrm{br}}\mathbf u=\mathbf d,
\qquad
d_t=2^{H-L_t},
\qquad
u_t>0,
\qquad
\nu_2(u_t)=H-L_t,
```

```math
J:=\{t:L_t=H\},
\qquad
e_t:=\mathbf1_J(t),
\qquad
L_t^-:=\min\{L_t,H-1\},
\qquad
d_t^-:=2^{H-1-L_t^-}.
```

Then

```math
u_t'=\frac{u_t-e_t}{2}\in\mathbb Z_{\ge0},
\qquad
\mathsf A_a^{\mathrm{br}}\mathbf u'=\mathbf d^-+\mathbf b^J,
\qquad
b_t^J=e_t-2^{a_t}e_{t+1}\in\{-2,-1,0,1\}.
\tag{IA-R3.42}
```

### 3.4 IA-R4--IA-R5 — Positive circuits and low height

For a positive contracted circuit

```math
A_it_i-B_it_{i+1}=\delta_i,
\qquad
t_i\in\mathbb Z_{\ge0},
```

put

```math
\Theta_I(\boldsymbol\delta)
:=
\sum_{j=r}^{s-1}\delta_j
\left(\prod_{h=r}^{j-1}B_h\right)
\left(\prod_{h=j+1}^{s-1}A_h\right),
\qquad I=[r,s).
```

Then

```math
A_It_r-B_It_s=\Theta_I(\boldsymbol\delta).
\tag{IA-R4.14}
```

For $b\ge1$, define the radius-$b$ interval lower hull

```math
\ell_i^{[b]}
:=
\max\left(
\{0\}
\cup
\left\{
\left\lceil\frac{\Theta_I}{A_I}\right\rceil:
I=[i,s),\ |I|\le b,\ \Theta_I>0
\right\}
\cup
\left\{
\left\lceil\frac{-\Theta_I}{B_I}\right\rceil:
I=[r,i),\ |I|\le b,\ \Theta_I<0
\right\}
\right).
```

If $\operatorname{gap}_0+\sum_i\operatorname{wt}_it_i=0$ with
$\operatorname{wt}_i>0$, then

```math
\operatorname{gap}_0+
\sum_i\operatorname{wt}_i\ell_i^{[b]}>0
\Longrightarrow
\nexists\mathbf t\in\mathbb Z_{\ge0}^m
\text{ satisfying the circuit and budget}.
\tag{IA-R4.16}
```

```math
\gcd(n,u)=1,
\quad
0<z<u,
\quad
0<\operatorname{ht}(L)\le2,
\quad
D\mid\rho(L)
\Longrightarrow
0<\varepsilon_{n,u}<1,
\qquad
n=\lceil u\log_2 3\rceil.
\tag{IA-R5.9}
```

For a neutral height-two contracted segment $I$ with exactly two internal
sources, where $n(I),\ell(I)$ are its physical and temporal lengths and
$q_{\mathrm{first}},q_{\mathrm{last}}$ its endpoint sources,

```math
(n(I),\ell(I),q_{\mathrm{first}},q_{\mathrm{last}})
\in
\{(1,1,3,-2),(1,1,-3,2)\}.
\tag{IA-R5.15f}
```

### 3.5 IA-R6--IA-R9 — Arithmetic, floor, complexity, and cycle scale

For $1\le k<u$, define the canonical chord data

```math
u_k^{\mathrm{ch}}:=[kz^{-1}]_u,
\qquad
n_k^{\mathrm{ch}}:=\frac{nu_k^{\mathrm{ch}}-k}{u},
\qquad
D_k^{\mathrm{ch}}:=2^{n_k^{\mathrm{ch}}}-3^{u_k^{\mathrm{ch}}}.
```

Then

```math
1-\gamma^k
\equiv
2^{-n_k^{\mathrm{ch}}}D_k^{\mathrm{ch}}
\pmod D,
\tag{IA-R6.2}
```

```math
\gcd(D,D_k^{\mathrm{ch}})
\mid
\gcd(2^k-1,3^k-1).
\tag{IA-R6.4}
```

The `IA-R7` mechanical floor is strictly increasing in $u$ on a fixed
positive row:

```math
u'<u\le\left\lfloor\frac n{\lambda_3}\right\rfloor
\Longrightarrow
m_{\mathrm{mech}}(n,u')<m_{\mathrm{mech}}(n,u),
\tag{IA-R7.0}
```

```math
m_{\mathrm{mech}}(n,u)
\le
\frac1{3(2^{\bar\varepsilon_{n,u}}-1)}.
\tag{IA-R7.1}
```

```math
2\le n\le114{,}208{,}327{,}603
\Longrightarrow
m_{\mathrm{mech}}
\left(n,\left\lfloor\frac n{\lambda_3}\right\rfloor\right)
<2^{71}.
\tag{IA-R7.3}
```

For every coprime positive-$D$, nonzero, least-period admissible sequence with
$u\to\infty$,

```math
\operatorname{plat}_{\mathrm K}(L)
\left(\log\lVert Q_L^{\mathrm K}\rVert_\infty+\log u\right)
=\Omega(u),
\qquad
\operatorname{plat}_{\mathrm K}(L)(H+\log u)=\Omega(u),
\tag{IA-R8.0d}
```

```math
H=1
\Longrightarrow
\operatorname{plat}_{\mathrm K}(L)
=\Omega\!\left(\frac u{\log u}\right).
\tag{IA-R8.0e}
```

For the legal two-cap $J=\{1,3\}$, defined by
$(L_J)_r^{\mathrm K}=\mathbf1_J(r)$,

```math
Q_J^{\mathrm K}(X)=X^4-X^3+X^2-X+1=\Phi_{10}(X),
\qquad
D\nmid\rho(L_J).
\tag{IA-R8.4c}
```

The imported verified basin and Hercher bound give

```math
\text{nontrivial positive cycle}
\Longrightarrow
u>1.375\times10^{11},
\qquad
n>2.179\times10^{11}.
\tag{IA-R9.0}
```

## 4. Positive CTF Theorem Spine

Assume in this section that $D>0$, $\gcd(n,u)=1$, and the displayed bridge
has positive integral repayment unless a result states a broader domain.

### 4.1 Cap descent and first return

For $s^{(h)}=v\mathbf1_{\{L\ge h\}}$ and
$\widetilde L=L-\mathbf1_{\{L\ge h\}}$,

```math
D\mid\operatorname{Char}_a(s^{(h)})
\iff
(\mathsf A_a^{\mathrm{br}})^{-1}s^{(h)}\in\mathbb Z^u
\iff
\widetilde L\text{ has positive integral repayment}.
\tag{CTF-R1}
```

For a primitive nontrivial admissible profile of minimal positive height,

```math
D\nmid\operatorname{Char}_a(\operatorname{Cap}_k(L))
\qquad(0\le k<H).
\tag{CTF-R1a}
```

For every $B\ge1$,

```math
\eta\equiv
(\mathsf A_a^{\mathrm{br}})^{-1}\operatorname{Cap}_{B-1}(L)
\pmod{2^B}.
\tag{CTF-R1b}
```

For

```math
e^{\mathrm{top}}:=\mathbf1_{\{L=H\}},
\qquad
v^-:=\frac{\mathbf v(L)+e^{\mathrm{top}}}{2},
```

```math
b^{\mathrm{top}}
:=-\frac{\mathsf A_a^{\mathrm{br}}e^{\mathrm{top}}
+e^{\mathrm{top}}}{2},
```

the top peel has cancelling nonzero half-classes

```math
[v^-]=\tfrac12[e^{\mathrm{top}}],
\qquad
[b^{\mathrm{top}}]=-\tfrac12[e^{\mathrm{top}}],
\qquad
[v^-]+[b^{\mathrm{top}}]=0,
\tag{CTF-R1c}
```

On a minimal-height primitive object,

```math
[e^{\mathrm{top}}]\ne0
\Longrightarrow
[v^-]\ne0,
\quad[b^{\mathrm{top}}]\ne0,
\quad[v^-+b^{\mathrm{top}}]=0.
\tag{CTF-R1d}
```

Top-entrance contraction gives positive arcs

```math
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0,
\qquad
\prod_iA_i=2^n,
\qquad
\prod_iB_i=3^u,
```

```math
\prod_i\left(1+\frac{q_i^{\mathrm{FR}}}{B_ix_i}\right)
=\frac{2^n}{3^u},
\qquad
m_{\mathrm{top}}+H\le z+1.
\tag{CTF-R3}
```

The closest-row local arc inventory is

```math
(A,B,q)\in
\{(8,9,1),(32,27,7),(8,9,5),(16,9,5),(32,27,23)\}.
\tag{CTF-R2a}
```

The underlying `CTF-R2` entrance residuals are

```math
\Theta_j=-3^j
\quad(1\le j\le\ell),
\qquad
\Theta_{\ell+1}=\sigma4^\ell-3^\ell>0,
\qquad
\sigma\in\{1,2\}.
\tag{CTF-R2}
```

For a block $I=[p,q)$ of first-return arcs, put

```math
A_I:=\prod_{j=p}^{q-1}A_j,
\qquad
B_I:=\prod_{j=p}^{q-1}B_j,
```

```math
q_I
:=\sum_{j=p}^{q-1}
\left(\prod_{\ell=p}^{j-1}A_\ell\right)
q_j^{\mathrm{FR}}
\left(\prod_{\ell=j+1}^{q-1}B_\ell\right),
\qquad
A_Ix_q-B_Ix_p=q_I.
```

If $x_{i_*}=\min_i x_i$, every backward block $I^-$ ending at $i_*$ obeys

```math
A_{I^-}>B_{I^-},
\qquad
x_{i_*}\ge
\left\lceil\frac{q_{I^-}}{A_{I^-}-B_{I^-}}\right\rceil,
\qquad
x_{i_*}\equiv A_{I^-}^{-1}q_{I^-}\pmod{B_{I^-}},
\tag{CTF-R3a}
```

while every forward block $I^+$ with $A_{I^+}>B_{I^+}$ gives

```math
x_{i_*}\le
\left\lfloor\frac{q_{I^+}}{A_{I^+}-B_{I^+}}\right\rfloor,
\qquad
x_{i_*}\equiv-B_{I^+}^{-1}q_{I^+}\pmod{A_{I^+}}.
```

Define

```math
\alpha:=2^{1/u},
\qquad
\vartheta:=2^{\bar\varepsilon_{n,u}},
\qquad
Y_{n,u,H}:=\frac{2^{H-1}}{3(\alpha-1)(\vartheta-1)}.
```

Then $1\le x_i\le Y_{n,u,H}$, and with

```math
r_*:=\max\left\{1,1+\lfloor\log_6Y_{n,u,H}\rfloor\right\},
```

either $m_{\mathrm{top}}(L)\le2r_*$ or every $x_i$ is uniquely fixed by its
proper radius-$r_*$ two-sided CRT window (`CTF-R3b`). Finally,

```math
x_{\min}\ge155,
\qquad
Y_{n,u,H}<155
\Longrightarrow
\text{no positive integral five-arc circuit}.
\tag{CTF-R3c}
```

For a cofactor-closed noncoprime sheet circuit with nonconstant carry
$\mathbf c^{\mathrm{sh}}$ and integers $b_s\ge0$ satisfying
$2^{b_s}\mid c_s^{\mathrm{sh}}$,

```math
\operatorname{osc}(\boldsymbol\delta)
\ge
(\mathsf U+\mathsf V)
\frac{\sum_s2^{b_s}|c_s^{\mathrm{sh}}|}
{\sum_s|c_s^{\mathrm{sh}}|}.
\tag{CTF-R4}
```

### 4.2 Digits, debt, scale, and legal cells

The multidigit identity is

```math
\eta_{\mathrm{lo},t}^{(B)}:=[\eta_t]_{2^B},
\qquad
\eta_{\mathrm{hi},t}^{(B)}
:=\frac{\eta_t-\eta_{\mathrm{lo},t}^{(B)}}{2^B},
```

```math
q_{\mathrm{dig}}^{(B)}
:=\mathsf A_a^{\mathrm{br}}\eta_{\mathrm{hi}}^{(B)}.
```

```math
\mathbf v(L)
=\mathsf A_a^{\mathrm{br}}\eta_{\mathrm{lo}}^{(B)}
+2^Bq_{\mathrm{dig}}^{(B)},
\qquad
q_{\mathrm{dig}}^{(B)}
=\mathsf A_a^{\mathrm{br}}\eta_{\mathrm{hi}}^{(B)}.
\tag{CTF-R5}
```

At

```math
B_{\mathrm{dig}}
:=1+\left\lfloor\log_2(2Y_{n,u,H})\right\rfloor,
```

define

```math
\operatorname{Code}_B(L)
:=\left[(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf v(L)\right]_{2^B},
\qquad
\operatorname{Debt}_B(L)
:=\frac{\mathbf v(L)-\mathsf A_a^{\mathrm{br}}
\operatorname{Code}_B(L)}{2^B}.
```

Then

```math
D\mid\operatorname{Char}_a(v)
\iff
\operatorname{Debt}_{B_{\mathrm{dig}}}(L)=0
\Longrightarrow
q_{\mathrm{dig}}^{(B_{\mathrm{dig}})}=0.
\tag{CTF-R5a}
```

CTF-R5b's ordered-excursion identity does not imply a legal deletion theorem.
For the exact debt recursion put $A:=\mathsf A_a^{\mathrm{br}}$,
$v:=\mathbf v(L)$, let $P_B\in\{0,\ldots,2^B-1\}^u$ solve
$AP_B\equiv v\pmod{2^B}$, and define

```math
Q_B^{\mathrm{mod}}:=\frac{v-AP_B}{2^B},
\qquad
b_B:=[Q_B^{\mathrm{mod}}]_2.
```

Then

```math
P_{B+1}=P_B+2^Bb_B,
\qquad
Q_{B+1}^{\mathrm{mod}}
=\frac{Q_B^{\mathrm{mod}}-Ab_B}{2},
\qquad
[Q_B^{\mathrm{mod}}]=2^{-B}[v].
\tag{CTF-R6}
```

For two sources $v,\widetilde v$ on one indexed row, use tilde-minus-original
differences. If

```math
\Delta y
:=(\mathsf A_a^{\mathrm{br}})^{-1}(\widetilde v-v)
\in\mathbb Z^u,
```

then the debt recursion synchronizes exactly and coalesces:

```math
\Delta y_{B+1}^{\mathrm{mod}}
=\frac{\Delta y_B^{\mathrm{mod}}-\Delta b_B}{2},
\qquad
\exists B_0\ \forall B\ge B_0:
(\Delta P_B,\Delta Q_B^{\mathrm{mod}},\Delta b_B)
=(\Delta y,0,0).
\tag{CTF-R7}
```

For a normalized legal $K$, define the deletion

```math
\mathcal D_hK:=K-\mathbf1_{\{K\ge h\}},
\qquad
\mathcal S_r(K):=\{t:K_t\ge r\}.
```

Then

```math
\mathcal S_r(\mathcal D_hK)
=\mathcal S_{\iota_h(r)}(K),
\qquad
\iota_h(r)=
\begin{cases}
r,&r<h,\\
r+1,&r\ge h,
\end{cases}
```

```math
\mathcal D_{k-1}\circ\mathcal D_j
=\mathcal D_j\circ\mathcal D_k
\qquad(1\le j<k\le H).
\tag{CTF-R9}
```

The legal profiles form the finite distributive lattice

```math
(L\wedge M)_t=\min\{L_t,M_t\},
\qquad
(L\vee M)_t=\max\{L_t,M_t\},
\tag{CTF-R13}
```

```math
|\operatorname{Legal}(a)|=\frac1n\binom nu.
\tag{CTF-R13c}
```

with its order-ideal/gap-poset realization stated canonically in SDP-R18.
For codistance layers $e^{[k]}:=\mathbf1_{\{H-L=k\}}$,

```math
\operatorname{Cap}_k(L)
=\operatorname{Cap}_{k-1}(L)+2^ke^{[k]},
```

```math
\operatorname{NCap}_k(L)
:=2^{-k}[\operatorname{Cap}_k(L)],
\qquad
\operatorname{NCap}_k
=\tfrac12\operatorname{NCap}_{k-1}+[e^{[k]}].
\tag{CTF-R14}
```

### 4.3 Coarea and descent compression

The exact coarea ledger is

```math
H+m_{\mathrm{top}}(L)+\operatorname{slack}_{\mathrm{co}}(L)=z+1,
\qquad
1\le e_{\mathrm{exc}}(L)
\le\operatorname{slack}_{\mathrm{co}}(L).
\tag{CTF-R15a}
```

The mechanical four-standard prohibition gives

```math
m_{\mathrm{top}}(L)
\le4e_{\mathrm{exc}}(L)
\le4\operatorname{slack}_{\mathrm{co}}(L),
\qquad
H+5\operatorname{slack}_{\mathrm{co}}(L)\ge z+1.
\tag{CTF-R18}
```

For the first minimum-to-maximum interval $I$,

```math
G_I^{\mathrm{gap}}\le\operatorname{slack}_{\mathrm{co}}(L).
\tag{CTF-R18a}
```

Put

```math
\zeta:=\frac zu,
\qquad
c_{\mathrm{amp}}
:=3(2^{1/u}-1)(2^{\bar\varepsilon_{n,u}}-1),
\qquad
\Gamma_{\mathrm{run}}:=\log_2\frac7{c_{\mathrm{amp}}}.
```

If $g_s=\cdots=g_{s+\ell-1}=0$ and $h=L_s$, zero-gap divisibility gives

```math
\ell<h+\Gamma_{\mathrm{run}},
\qquad
H<\left(\Gamma_{\mathrm{run}}+\frac1\zeta\right)
\left[(1+\zeta)^{\operatorname{slack}_{\mathrm{co}}(L)+1}-1\right],
\qquad
\Gamma_{\mathrm{run}}<15.3\log_2u+26.
\tag{CTF-R18b}
```

On the hypothetical positive-cycle domain,

```math
\operatorname{slack}_{\mathrm{co}}(L)\ge40,
\qquad
\operatorname{slack}_{\mathrm{co}}(L)\ge
\frac{\log_2u-\log_2\log_2u}{\log_2(27/17)}-O(1).
\tag{CTF-R18c}
```

The positive descent circuit satisfies

```math
\delta<\frac{35}{4}\operatorname{slack}_{\mathrm{co}}(L),
\tag{CTF-R19.2}
```

```math
2^{h_i+d_i}W_{i+1}^{\mathrm{def}}
-3^{d_i}W_i^{\mathrm{def}}
=3^{d_i-1}(2^{h_i}-1).
\tag{CTF-R19.6}
```

```math
\sum_i h_i=z,
\qquad
\sum_i d_i=u.
\tag{CTF-R19.7}
```

For the transported positive $\{2,3\}$-unit token set
$\mathcal T_I^{\mathrm{def}}$,

```math
\#\mathcal T_I^{\mathrm{def}}
=G_I^{\mathrm{gap}}
\le\operatorname{slack}_{\mathrm{co}}(L).
\tag{CTF-R19.10}
```

Defect rank one is absent on the hypothetical-cycle domain. For $\delta=2$,
the two instances of CTF-R19.6 together with
$h_0+h_1=z$ and $d_0+d_1=u$ are the exact two-source boundary (`CTF-R19a`).

## 5. Signed Negative Foundation

This section retains the sign audit and low-rank calibration needed by the
SDP spine.

### 5.1 Oriented character, repayment, and caps

```math
D y_t=\operatorname{Char}_{a,t}(q),
\qquad
\mathsf A_a^{\mathrm{br}}y=q.
\tag{NDC-R1.1}
```

```math
q\in\mathsf A_a^{\mathrm{br}}\mathbb Z^u
\iff
|D|\mid\operatorname{Char}_{a,0}(q),
\tag{NDC-R1.4}
```

```math
q\ge0,
\ q\ne0
\Longrightarrow
\operatorname{sgn}((\mathsf A_a^{\mathrm{br}})^{-1}q)_t
=\operatorname{sgn}(D)
\quad\forall t.
\tag{NDC-R1.3}
```

For $D<0$, integer closure is equivalent to

```math
\mu=-(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf v(L)
\in\mathbb Z_{>0}^u,
\qquad
\mathsf A_a^{\mathrm{br}}\mu=-\mathbf v(L),
\qquad
2^{g_t+1}y_{t+1}-3y_t=-1.
\tag{NDC-R2}
```

```math
\frac{2^n}{3^u}
=\prod_t\left(1-\frac1{3y_t}\right),
\qquad
m^-:=\min_t y_t\le\frac1{3-2^{n/u}}.
\tag{NDC-R2a}
```

A proper cap deletes exactly when

```math
|D|\mid\operatorname{Char}_a(\operatorname{Cap}_k(L)),
\qquad
0\le k<H,
\tag{NDC-R3}
```

and then its magnitude repayment is coordinatewise positive and strictly
smaller.

The negative top-to-top circuit is

```math
A_ir_{i+1}-B_ir_i=-q_i^{\mathrm{FR}},
\qquad
\prod_i\left(1-\frac{q_i^{\mathrm{FR}}}{B_ir_i}\right)
=\frac{2^n}{3^u}<1,
\tag{NDC-R4}
```

with the sign-reversed CTF-R3a CRT inequalities. For
$2^B>\max_t\mu_t$, define $\operatorname{Code}_B$ and
$\operatorname{Debt}_B$ as in CTF-R5a with
$A:=\mathsf A_a^{\mathrm{br}}$. The exact opposite-cone debt is

```math
\operatorname{Code}_B(v)=2^B\mathbf1-\mu,
\qquad
\operatorname{Debt}_B(\mathbf v)=-\mathsf A_a^{\mathrm{br}}\mathbf1,
\tag{NDC-R5.6}
```

```math
\operatorname{Code}_B(-\mathbf v)=\mu,
\qquad
\operatorname{Debt}_B(-\mathbf v)=0.
\tag{NDC-R5.8}
```

### 5.2 NDC-R6 — Exact atoms and cap-free calculus

The exact calibration certificates are

```math
-5:\quad(n,u,z,D)=(3,2,1,-1),
\quad L=0,
\tag{NDC-R6a}
```

```math
-17:\quad(n,u,z,D)=(11,7,4,-139),
\quad
L=(0,0,1,1,1,1,2),
\quad
\operatorname{Char}_{a,0}(\mathbf v)=68\cdot139,
\tag{NDC-R6b}
```

with exact proper-cap residues

```math
\operatorname{Char}_{a,0}(\operatorname{Cap}_0(L))\equiv95,
\qquad
\operatorname{Char}_{a,0}(\operatorname{Cap}_1(L))\equiv5
\pmod{139}.
```

The corresponding nonzero cokernel classes have

```math
\operatorname{ord}_{139}(2)=138.
\tag{NDC-R6c}
```

For either sign $s=\operatorname{sgn}(D)$, let $x_t>0$ be the signed-cycle
odd magnitude and $m:=\min_tx_t$. Then

```math
2^{g_t+1}x_{t+1}-3x_t=s,
\tag{NDC-R7.1}
```

```math
\Lambda_{n,u}
=\prod_t\left(1+\frac s{3x_t}\right),
\tag{NDC-R7.6}
```

```math
g_t=0,
\qquad
m\equiv-s\pmod4.
\tag{NDC-R7.4}
```

```math
|n-u\lambda_3|\le\tfrac16\log_2u+O_m(1).
\tag{NDC-R7.9}
```

Every new negative cycle has $m\ge9$ and

```math
\frac nu>\log_2\frac{26}{9}>\frac32.
\tag{NDC-R7.10}
```

The height-zero one-zero branch is exact:

```math
D<0,\quad z=1,\quad H=0
\Longrightarrow
(n,u,L)=(3,2,0),
\tag{NDC-R7a}
```

so the cycle is $-5$.

### 5.3 Descent-compressed exact closure

For positive-gap data $(h_j,d_j)$,

```math
\mathscr H_j
=
\sum_{\ell=0}^{\delta-1}
2^{\sum_{r<\ell}(h_{j+r}+d_{j+r})}
(2^{h_{j+\ell}}-1)
3^{\sum_{r=\ell}^{\delta-2}d_{j+r}}.
\tag{NDC-R10.1}
```

```math
Q\mid\mathscr H_j\text{ at one/every root}
\iff
\text{signed integer closure}.
\tag{NDC-R10.2}
```

```math
\min_j\mathscr H_j<Q\Longrightarrow\text{no cycle}.
\tag{NDC-R10.3}
```

With $A_j=2^{h_j+d_j}$, $B_j=3^{d_j}$,
$c_j=2^{h_j}-1$, and $M_j=\mathscr H_j/Q$,

```math
A_jM_{j+1}-B_{j-1}M_j=s c_j,
\tag{NDC-R10.5}
```

```math
x_{\tau_j}+s=2\cdot3^{d_{j-1}-1}M_j.
\tag{NDC-R10.6}
```

On $D<0$, if $\min_j\mathscr H_j=Q$ and $j$ is a minimizing root, put
$p=d_{j-1}$, $q=d_j$, $h=h_j$. Then $M_j=1$ and

```math
\nu_2\!\left(3^p-(2^h-1)\right)=h+q,
\tag{NDC-R10a}
```

with exactly the local alternatives

```math
h\ge3:\ \varnothing,
\qquad
h=2:\ \nu_2(p-1)=q,
\qquad
h=1:\ \nu_2(p)=q-1.
```

The exact low-descent boundary is

| $\delta$ | Positive | Negative |
|---:|---|---|
| $0$ | none | $-1$ |
| $1$ | $+1$ | $-5$ |
| $2$ | none | $-17$ |

(`NDC-R10b`). The finite NDC-R10c theorem is stated once in Section 9.

## 6. Signed Descent Polygon Theorem Spine

The result numbers record promotion order. Their logical organization is:

| Layer | Results | Role |
|---|---|---|
| Signed descent dynamics | SDP-R2 | Compress signed cycles to periodic descent orbits |
| Common closure class | SDP-R3 | Identify the equivalent Brox, character, and Knight presentations |
| Sign-specific cone boundary | SDP-R1 | Separate common cokernel class from ordered Green lift |
| General restrictions | SDP-R4--SDP-R8 | Classify a boundary and impose lift, CRT, norm, and rank constraints |
| Tight-ray sector | SDP-R9--SDP-R12a | Control quotient-$1$ contacts and open return segments |
| Negative rank three | SDP-R13--SDP-R17a | Funnel, finite reduction, complete coprime exclusion, maximal CRT, and content |
| All-rank algebraic baseline | SDP-R18--SDP-R18b | Identify semimodule, gap-poset, flat-core, distribution, and toric presentations |

### 6.1 Signed dynamics and common closure

$[\mathrm P]$ **SDP-R2 — descent-return conjugacy.** Primitive signed odd
cycles with at least one positive gap are in bijection, modulo rotation,
with primitive periodic $\Psi_s$ orbits. Descent rank $\delta$, rather than
the full odd-step count $u$, is the natural compressed state complexity.

$[\mathrm P]$ **SDP-R3 — exact unit equivalence.** On coprime signed rows
with $Q>1$ and $\delta\ge1$,

```math
Q\mid\mathscr H_i
\iff
\mathcal P_L(\gamma)=0
\iff
\operatorname{Char}_{a,0}(v)\equiv0
\iff
Q_L^{\mathrm K}(\gamma)\equiv0
\pmod Q.
```

Thus the Brox source, lifted-height character, bridge character, and Knight
boundary give one modular closure class in different coordinates.

$[\mathrm P]$ **SDP-R1 — signed top peel.** The geometry-localized top-peel
source and actual valuation-peel source differ by a full-source background
on the negative branch. Their cokernel classes agree, but their ordered
Green responses have opposite cone behavior. Therefore cap class alone does
not determine the signed integral lift.

### 6.2 Structural restrictions

$[\mathrm P]$ **SDP-R4 — negative height zero.** The only primitive
negative integer cycle with bridge height zero and $0<z<u$ is $-5$ on row
$(3,2)$. Together with the imported low-descent classification, the
negative calibration boundary consists of $-1,-5,-17$.

$[\mathrm P]$ **SDP-R5 — dual lift budgets.** Each descent edge has exact
binary and ternary discrete-log pins. Their lift indices have global budgets

```math
\sum_{h_i\ge3}\ell_i2^{h_i-2}\le u,
\qquad
\sum_i k_i\,2\cdot3^{p_i-1}\le z,
```

and $3\mid M_{i+1}$ exactly when $h_i$ is even.

$[\mathrm P]$ **SDP-R6 — ballot root and local CRT.** The exponent data
select a unique determinant-ballot root. A sufficiently large proper
two-sided window about its minimum reconstructs that minimum state by a
unique CRT representative. This is localization, not yet exclusion.

$[\mathrm P]$ **SDP-R7 — sparse norm gates.** The positive polynomial

```math
\operatorname{Poly}_{\mathrm{desc}}(L;X)
=
\sum_{t:g_t>0}
2^{H-L_t}(2^{g_t}-1)X^{u-r_t}
```

has exactly $\delta$ terms. Signed integer closure on a coprime row implies
that $Q$ divides both resultants against $X^u-2$ and $X^n-3$. These are
necessary common-norm gates, not independent root conditions.

$[\mathrm P]$ **SDP-R8 — positive descent floor.** Conditional only on its
explicit imported positive-cycle bounds, every hypothetical coprime
nontrivial positive cycle has

```math
\delta\ge41.
```

Thus no coprime positive rank-three circuit exists under SDP-R8's imported
hypotheses.

### 6.3 Tight-ray facts

$[\mathrm P]$ **SDP-R9 and SDP-R9a.** Adjacent positive pairs
$(2k-1,2k)$ and adjacent negative pairs $(2k,2k+1)$ merge after the stated
short transient. Every positive ray landing has odd exponent; every negative
ray landing has even exponent; both landing heights are odd.

$[\mathrm{CAP}]$ **SDP-R10.** For both signs and every $1\le p\le128$,
exact iteration reaches another ray or the negative boundary. The only ray
cycles are the positive fixed point $p=1$, the $-5$ fixed point $p=2$, and
the $-17$ two-cycle at $p=4$. Every other return is to a smaller exponent.
Nothing is claimed for $p>128$.

$[\mathrm P]$ **SDP-R11 and SDP-R11a.** The exact open-segment balance
retains the endpoint factor $2^{q-p}$. On the negative branch a
non-descending return lies in a strict low-height corridor. Uniform positive
return existence and descent would imply convergence for every Mersenne
start $2^p-1$. This implication fixes the strength boundary of any uniform
return statement.

$[\mathrm P]$ **SDP-R12 and SDP-R12a.** Immediate tight-ray contacts are
completely classified. For paired positive starts, descent requires the
two-exponent margin

```math
\operatorname{Ret}_+(2k)=\operatorname{Ret}_+(2k-1)\le2k-3,
```

not merely strict descent from $2k$. The negative two-transition contact is
an exact Diophantine equation; equal-exponent contact yields only the known
$-5$ case.

### 6.4 Negative rank three

$[\mathrm P]$ **SDP-R13 — arithmetic funnel.** For a primitive negative
rank-three circuit, the positive odd quotients obey

```math
3^{d_{i-1}}M_i-2^{h_i+d_i}M_{i+1}=2^{h_i}-1.
```

At most one $M_i$ equals $1$. The minimum quotient lies in one exact CRT
class modulo a product of a binary and ternary modulus. The unique-$M_i=1$
branch has an exact three-transition equation, and any new solution has even
ray exponent $p\ge130$. The strict branch $\min_iM_i\ge3$ has a stronger
effective finite ceiling. The ceiling is not numerical because the current
repository does not record the numerical value of the imported Baker
constant.

The rank-three trinomial also has a prime-allocation law: at each
$\ell^e\parallel Q$, its least coefficient valuation cannot occur uniquely
below $e$. This is arithmetic only. It does not by itself produce a legal
cap deletion.

$[\mathrm{CAP}]$ **SDP-R14 — exact finite exclusion.** There is no primitive
coprime negative signed cycle with $\delta=3$ and $n\le100$. The exhaustive
panel contains $60{,}134{,}575$ canonical candidates on $977$ rows; only
$161$ survive the size gate, all at $n\le19$, and none passes exact
divisibility. Nothing is claimed for $n>100$, noncoprime rows, or other
descent ranks.

### 6.5 Complete coprime rank-three closure

$[\mathrm{CAP}]$ **SDP-R15 — absolute collapse.** Every primitive negative
rank-three circuit satisfies

```math
\frac{|D|}{3^u}>2^{-16}u^{-13.3},
\tag{SDP-R15.2}
```

```math
\frac{|D|}{3^u}<3\,2^{-A_3u},
\qquad
A_3=\frac1{\lambda_3^2+\lambda_3+1},
\tag{SDP-R15.3}
```

and therefore

```math
u\le63,
\qquad
n\le100.
\tag{SDP-R15.1}
```

The analytic reduction is sign-uniform and does not require coprimality;
its finite continued-fraction front imports the exact CB-R5 certificate.

$[\mathrm{CAP}]$ **SDP-R16 — complete coprime signed rank-three exclusion.**

```math
\nexists\text{ primitive coprime negative circuit with }\delta=3.
\tag{SDP-R16}
```

Under SDP-R8's positive-branch imports, no coprime signed rank-three circuit
exists at either determinant sign. In particular, the SDP-R13.5
three-transition equation has no new periodic solution.

$[\mathrm P]$ **SDP-R17 — maximal proper-block CRT.** Root a negative
rank-three quotient circuit at $M_0=b=\min_iM_i$. The two maximal proper
blocks give

```math
\operatorname{coef}_{\mathrm L}^{\Psi}b
-\operatorname{rhs}_{\mathrm L}^{\Psi}
=2\mathfrak a_0^\Psi\mathfrak a_1^\Psi y,
\qquad
\operatorname{coef}_{\mathrm R}^{\Psi}b
+2\mathfrak b_0^\Psi\mathfrak b_1^\Psi x
=\operatorname{rhs}_{\mathrm R}^{\Psi},
\tag{SDP-R17.1}
```

and one odd CRT class

```math
b=\operatorname{Rep}_0+k\mathcal N_{\mathrm{CRT}}^\Psi,
\tag{SDP-R17.4}
```

```math
\mathcal N_{\mathrm{CRT}}^\Psi
=2\mathfrak a_0^\Psi\mathfrak a_1^\Psi
\mathfrak b_0^\Psi\mathfrak b_1^\Psi,
\tag{SDP-R17.3}
```

with sole remaining lift equation

```math
\mathscr H_0
=
|D|\left(\operatorname{Rep}_0+k\mathcal N_{\mathrm{CRT}}^\Psi\right).
\tag{SDP-R17.5}
```

If $\operatorname{coef}_{\mathrm R}^{\Psi}>0$, or if either neighboring
minimum is tied, then $k=0$. The unique-minimum
$\operatorname{coef}_{\mathrm R}^{\Psi}<0$ branch is the only local CRT
escape.

$[\mathrm P]$ **SDP-R17a — determinant content.** With
$h_{\mathrm{com}}=\gcd(h_0,h_1,h_2)$,

```math
\operatorname{cont}_{\mathrm{src}}
=\gcd\left(|D|,2^{h_{\mathrm{com}}}-1\right),
```

```math
\gcd\left(|D|,2^{h_i}-1,2^{h_j}-1\right)
=\operatorname{cont}_{\mathrm{src}}
\qquad(i\ne j),
\tag{SDP-R17a.1}
```

```math
\gcd\left(
D_{\mathrm{src}},
\mathfrak s_i^{\Psi,\mathrm{red}},
\mathfrak s_j^{\Psi,\mathrm{red}}
\right)=1.
\tag{SDP-R17a.2}
```

No automatic lift of a complementary two-term cancellation from $\ell$ to
$\ell^e$ follows.

### 6.6 Flat semimodule, gap-poset, and toric baseline

$[\mathrm P]$ **SDP-R18 — flat core.** For coprime fixed-clock legal bridges
with $0<z<u$,

```math
B_L(Y)
=
(Y-1)[u]_Y[z]_Y\operatorname{Core}_{\mathrm{desc}}(L;Y),
\tag{SDP-R18.1}
```

```math
[z]_Y\operatorname{Core}_{\mathrm{desc}}=T_z,
\qquad
[u]_Y\operatorname{Core}_{\mathrm{desc}}=T_u=\mathcal P_L,
\tag{SDP-R18.2}
```

where $T_z,T_u$ are $0/1$ residue transversals, while

```math
\operatorname{Core}_{\mathrm{desc}}(L;1)=1,
\qquad
\operatorname{coeff}(\operatorname{Core}_{\mathrm{desc}})
\subseteq\{-1,0,1\}.
\tag{SDP-R18.3}
```

The Apéry data

```math
w_t=uL_t+r_t,
\qquad
\Delta_L=\bigcup_t(w_t+u\mathbb Z_{\ge0})
\tag{SDP-R18.4}
```

give an order-reversing bijection

```math
\operatorname{Legal}(a)
\longleftrightarrow
\{\text{normalized }\langle u,z\rangle\text{-semimodules}\},
\tag{SDP-R18.5}
```

```math
L\le M\iff\Delta_M\subseteq\Delta_L,
\qquad
\Delta_{L\wedge M}=\Delta_L\cup\Delta_M,
\qquad
\Delta_{L\vee M}=\Delta_L\cap\Delta_M.
\tag{SDP-R18.6}
```

The CTF cell poset is the numerical-semigroup gap poset under

```math
(t,h)\longmapsto r_t+u(h-1),
\tag{SDP-R18.7}
```

and

```math
\mathbb Z_{\ge0}\setminus\Delta_L
=
\{r_t+u(h-1):(t,h)\in\operatorname{Ideal}(L)\}.
\tag{SDP-R18.8}
```

The semimodule numerator is

```math
C_L(Y)
:=(1-Y)\sum_{m\in\Delta_L}Y^m
=1+(Y-1)\sum_{g\notin\Delta_L}Y^g
=Y^{1-u}\operatorname{Core}_{\mathrm{desc}}(L;Y^{-1}).
\tag{SDP-R18.9}
```

It is a polynomial-valued lattice valuation, and a legal cover at $(t,h)$
changes it by

```math
C_{L^+}(Y)-C_L(Y)=(Y-1)Y^{r_t+u(h-1)}.
\tag{SDP-R18.11}
```

The core support records exact coarea:

```math
|\operatorname{supp}\operatorname{Core}_{\mathrm{desc}}|
=
1+L_{u-1}^{\mathrm K}
+\sum_{r=1}^{u-1}|L_r^{\mathrm K}-L_{r-1}^{\mathrm K}|
=1+\sum_h\nu_h.
\tag{SDP-R18.12}
```

For $|D|>1$,

```math
B_L(\gamma)=0
\iff
\operatorname{Core}_{\mathrm{desc}}(L;\gamma)=0
\iff
C_L(\gamma^{-1})=0
\pmod{|D|}.
\tag{SDP-R18.13}
```

$[\mathrm P]$ **SDP-R18a — generator number and distribution.**

```math
w_{t+1}\text{ is a minimal }\langle u,z\rangle\text{-generator}
\iff g_t>0.
\tag{SDP-R18a.1}
```

```math
\mu_{\langle u,z\rangle}(\Delta_L)=\delta.
\tag{SDP-R18a.2}
```

```math
N_\delta(u,z)
=
\frac1u\binom u\delta\binom{z-1}{\delta-1}
=
\frac1\delta
\binom{u-1}{\delta-1}\binom{z-1}{\delta-1},
\tag{SDP-R18a.3}
```

```math
\mathbb E[\delta]=\frac{uz}{n-1},
\qquad
\operatorname{Var}(\delta)
=
\frac{uz(u-1)(z-1)}{(n-1)^2(n-2)}.
\tag{SDP-R18a.5}
```

Thus fixed descent rank is a polynomial-sized boundary of an ambient legal
language whose typical rank is linear in $n$.

$[\mathrm P]$ **SDP-R18b — cyclic toric presentation and Collatz gauge.**
Normalize

```math
\alpha_i=E_i^{\mathrm{desc}}-\min_jE_j^{\mathrm{desc}},
\qquad
\beta_i=\alpha_i+uh_i=\alpha_{i+1}+zd_i.
```

For $S=k[X,Z]$, $\deg X=u$, $\deg Z=z$, the descent ideal has minimal
presentation

```math
0\longrightarrow\bigoplus_iS(-\beta_i)
\xrightarrow{\mathcal M_L}
\bigoplus_iS(-\alpha_i)
\longrightarrow I_L\longrightarrow0,
\qquad
\operatorname{col}_i(\mathcal M_L)=X^{h_i}e_i-Z^{d_i}e_{i+1}.
\tag{SDP-R18b.1}
```

```math
\det\mathcal M_L=X^z-Z^u,
\qquad
N_L(T)=-T^{-m}B_L(T).
\tag{SDP-R18b.2}
```

At the integral Collatz specialization,

```math
\det\mathsf C_L=D,
\qquad
\operatorname{SNF}(\mathsf C_L)
=\operatorname{diag}(1,\ldots,1,|D|),
\tag{SDP-R18b.3}
```

```math
\mathsf C_L\mathbf y
=s\boldsymbol{\mathfrak s}^{\Psi},
\qquad
\mathfrak s_i^\Psi=2^{h_i}-1,
\qquad
y_i=M_{i+1}.
\tag{SDP-R18b.4}
```

The toric presentation, cyclic cokernel character, flat-core evaluation,
and quotient-circuit solvability have the same modular vanishing condition.
Positivity and oddness of $\mathbf y$ remain separate NDC-R10 conditions.
For $d=\gcd(u,z)>1$, the extra difference-of-$d$th-powers factors are not
identified with the IA sheet data.

## 7. Unresolved Theoretical Interfaces

None of the following may be used as a premise.

1. $[\mathrm O]$ **Semimodule cap descent / CTF-C1.** Full positive
   obstruction zero is not known to force a proper neutral gap-ribbon fill.

   ```math
   H>0,
   \quad
   D\mid\operatorname{Char}_a(v(L))
   \stackrel{?}{\Longrightarrow}
   \exists k<H:
   D\mid\operatorname{Char}_a(\operatorname{Cap}_k(L)).
   ```

2. $[\mathrm O]$ **Primitive atomic bound / CTF-C2.** A cap-primitive
   positive profile satisfying the CTF pins, closure, and budget is not known
   to have generator number at most two.

3. $[\mathrm O]$ **Uniform tight-ray dynamics.** Uniform first-return and
   exponent descent remain open as dynamical statements, although the
   coprime rank-three periodic application is closed by SDP-R16. The
   unrestricted positive statement would settle every Mersenne start.

4. $[\mathrm O]$ **General-rank prime-power cancellation.** No theorem
   excludes structured flat-core cancellation at every prime power.
   SDP-R17a's pairwise content theorem is rank-three specific.

5. $[\mathrm O]$ **Legal semimodule decomposition.** Arithmetic vanishing
   has not been promoted to a proper legal ribbon filling. Ordinary circuit
   or Graver decomposition does not supply legal realizability.

6. $[\mathrm O]$ **Positive Green no-crossing.** It remains unknown whether
   a same-class positive-$D$ legal pair can have mixed-sign integral response
   difference.

7. $[\mathrm O]$ **Noncoprime sheet-semimodule transport.** The finite
   noncoprime rank-three front remains open, and no sheet-semimodule ring has
   yet matched SDP-R18b's extra cyclotomic factors to the IA sheet data.

### Relationship among the interfaces

SDP-R18 identifies legal bridges, gap ideals, flat cores, and cyclic toric
presentations as exact presentations of one rank-one semimodule object.
Descent rank is its minimal generator number. The unresolved atomic question
is therefore a legal ribbon-decomposition problem, not a search for another
scalar obstruction.

Coprime rank three is closed by SDP-R16. The remaining low-rank issue is the
finite noncoprime front; the general-rank issue is structured flat-core
cancellation together with legal decomposition.

The sign split remains essential. Descent closure is sign-uniform, while
the positive CTF cone argument is not. Likewise, the scalar Knight unit is
complete only on coprime rows; noncoprime work must retain sheet data.

## 8. Closed, False, Or Insufficient Routes

Each disposition is limited to the stated scope; a materially new hypothesis
may define a different claim.

1. $[\mathrm N]$ **Independent-congruence stacking.** Brox, Knight,
   bridge-character, and complement congruences are unit multiples of one
   obstruction on the coprime row.

2. $[\mathrm N]$ **Sign-neutral cap descent.** The $-17$ bridge is a
   cap-primitive positive-height negative atom. A universal signed theorem
   must classify low-rank atoms rather than demand unconditional cap descent.

3. $[\mathrm N]$ **Cap class determines cone lift.** SDP-R1 shows that the
   integral Green representative, not merely the cokernel class, carries the
   sign-specific cone information.

4. $[\mathrm N]$ **Cyclic cancellation on an open ray segment.** It erases
   the endpoint factor $2^{q-p}$ and cannot prove ray descent.

5. $[\mathrm N]$ **Arithmetic subrelation implies legal deletion.** A
   vanishing subset, common factor, circuit, or Graver element need not be a
   legal bridge component.

6. $[\mathrm N]$ **Proper-divisor cap descent.** It fails on the existing
   exact projected-zero population. This does not refute full-modulus cap
   descent.

7. $[\mathrm N]$ **Universal all-legal loss bounds.** Explicit legal but
   nonadmissible singleton families defeat the old absolute lower-bound
   forms. An admissible-only theorem remains possible.

8. $[\mathrm N]$ **Universal strict span--pin budget from legality and
   positive rational repayment.** Exact low-height witnesses violate it.
   Integer-admissible-only variants remain open.

9. $[\mathrm N]$ **Fixed radius one or two.** Existing finite interval-hull
   witnesses require larger radius. No larger universal-radius theorem is
   ruled out.

10. $[\mathrm N]$ **Raw census as theoretical explanation.** Finite
    enumeration can establish an exact bounded theorem, but it does not
    supply the missing uniform structure or legal decomposition.

11. $[\mathrm N]$ **Finite absence promoted beyond scope.** SDP-R10 and
    SDP-R14 stop at their displayed bounds; the all-length coprime
    rank-three exclusion comes instead from SDP-R15--SDP-R16.

### Retained historical results and dispositions

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L_u)=4\cdot3^{u-3},
\qquad
\Delta_{\mathrm{rot}}(L_u)=0
\quad(n,u)=(2u-1,u), L_u=e_2.
\tag{CBR-R1.2}
```

This `CBR-R1` family proves both proposed universal all-legal normalized loss
bounds false (`CBR-R1.3`--`CBR-R1.4`); it is not integer-admissible.

`CBR-C2` gives exact low-height positive-rational-repayment witnesses against
the universal strict span--pin budget. `CRF-R23` proves that direct ternary
backward evaluation through $c$ remaining odd blocks needs terminal precision
$3^{J+c}$. `CRF-R30` proves the standard-pair favorable-node predicates have
no joint coverage. The selector identity retained from `SP-R13` is

```math
\mathcal M_p=\varnothing
\iff
\tau_p\ge W_p
```

inside the one-residue active-window regime; it is not an exclusion theorem.

| Code | Retained scope/disposition |
|---|---|
| `CC-R10` | Effective all-sign determinant lower bound; weaker than the positive-domain input but essential in pre-SDP-R15 negative funnels. |
| `CC-R11` | Explicit positive-$D$ bound $D>10^{-3}n^{-13.3}2^n$ under its stated positive-row hypotheses. |
| `WFE-W7` | Exact fixed-row minimum $(3^u-2^u)/(2^n-3^u)$; it diverges on near-critical rows and cannot alone enter a fixed basin. |
| `CRF-C1`, `CRF-C2` | Exact finite diagnostics through $n\le12$ and $n\le18$; no asymptotic exclusion. |
| `CBR-C1` | Exact coprime legal census through $n\le22$ with no nonzero admissible record; admissibility implication is vacuous on that domain. |
| `SP-R10`, `SP-R23` | Exact routing partition and sufficient selector gate; neither supplies uniform selector alignment. |
| `L2-R5` | Proved but subsumed by the witness-phase formulation. |
| `L2-R16` | Reflected-minimizer target is circular because it selects its phase from the observed minimizer. |
| `L2-R18` | Exact all-pairs comparison, reducible to endpoint comparisons; no exclusion by itself. |
| `ML-R7`, `ML-R8` | Results for accelerated $mx+d$ maps, not the declared Collatz branches. |
| `CC-R9` | Primitive-necklace count without the divisibility condition. |

## 9. Finite And Empirical Retention

Every entry below is confined to its displayed finite, sampled, or relaxed
domain. These records shape interpretation but are not premises for a
row-uniform theorem.

### 9.1 Pre-CTF retained panels

| Code | Exact retained result and boundary |
|---|---|
| `WU-E1` | On the fixed $36$-row catalog through $n\le10^6$ and all $26{,}911$ positive-$D$ necklaces through $n\le18$, none of three proposed compression mechanisms is uniform. |
| `WU-E2` | On all $26{,}787$ primitive nonintegral canonical necklaces through $n=18$, $\min G_{\mathrm{lift}}=128156/255583>1/2$; no all-length bound follows. |
| `WU-E3` | Every forced quarter-prefix completion on the $26$ late-depth rows misses the required weight; uncatalogued rows are outside scope. |
| `WU-E4` | On $9{,}548$ deterministic mechanical cap records through $n\le10^6$, maximum continuation is $12$; no asymptotic valuation bound follows. |
| `PLC-E1` | Exhaustive $141$-row, $738{,}963$ two-Knight-cap census for $n\le60$ records exact prime-local/resultant coordination; it is finite only. |
| `RT-E1` | Every one of $5{,}874$ low-height rational-repayment circuits is excluded by interval radius at most $6$; this is not a complete legal language. |
| `RT-E2` | Exact no-wrap decoder matches cofactor closure on all $7{,}392$ finite/template sources; all $106$ closures are constant proper powers. |
| `RT-E3` | A $10{,}000$-bridge sampled motif panel on $(485,306)$ finds no surviving all-zero pin-defect circuit. |
| `RT-E4` | All $944{,}784$ height-one and $1{,}534{,}626$ height-two common-suffix keys on $(65,41)$ are distinct. |
| `RT-E5` | Complete height-two fibers on $(27,17),(29,18),(31,19),(34,21)$: only $(27,17)$ has $187$ size-two fibers; no heterogeneous potential cycle closes through $d\le13$. |
| `RT-E6` | Exact local search on $(46,29)$ finds no fiber collision for connected supports of lengths $13$--$15$; longer or disconnected supports remain open. |

### 9.2 CTF empirical state

| Code | Exact retained result and boundary |
|---|---|
| `CTF-E1` | Complete $10$-row language: $1{,}552{,}622$ bridges, $5{,}347{,}050$ proper caps, zero proper/full zeros; CTF-C1 is untested because its premise is absent. |
| `CTF-E2` | Depth $\le16$, state $\le2{,}000{,}000$ first-return graph: $472{,}222$ states, $777{,}777$ edges, no directed cycle. |
| `CTF-E3` | Freely mixed full-arc relaxation: $343{,}997$ states, $1{,}031{,}982$ edges, no directed cycle in the same state box. |
| `CTF-E4` | Exact state-unbounded rank-one/rank-two exclusion over all $1{,}080{,}226$ CTF-E3 arc types. |
| `CTF-E5` | Globally glued rational top-scale overshoot panel records only nonintegral rational responses. |
| `CTF-E6` | Exact finite obstruction-class height-exchange incidence; the full-zero class is absent. |
| `CTF-E7` | Complete same-class exchange anatomy: $5{,}261$ Green-order passes, zero Green falsifiers, zero proper active neutral standard-tree nodes. |
| `CTF-E8` | Shared scale-orbit pilot and period preflight; diagnostic only. |
| `CTF-E9` | Indexed-phase transport and physical-root quotient pilot; no uniform transport theorem. |
| `CTF-E10` | Fixed-index cap deletion and two-layer diamond pilot; finite legality/exchange calibration only. |
| `CTF-E11` | Normalized and rooted cell-edit charge landscape; no full-zero implication. |
| `CTF-E12` | Three-row first-return common-refinement atlas; finite exact resource only. |
| `CTF-E13` | Frozen return-patch replay falsifies the flat-gate mechanism on its exact atlas. |
| `CTF-E14` | Frozen rooted prefix-extrema replay; finite decoder calibration. |
| `CTF-E15` | Complete common-height closure incidence and atom census; full-zero class absent. |
| `CTF-E16` | Proper-divisor cap descent fails on the exact projected-zero population; no full-modulus counterexample. |
| `CTF-E17` | On row $(31,19)$, $1{,}000{,}000$ sampled profiles give $1{,}000{,}000$ distinct full residues and no same-class pair; proper-factor collisions remain abundant. |
| `CTF-E18` | Complete exceptional-skeleton census collapses to $323$ coarse cyclic shapes while every fully decorated signature remains unique. |
| `CTF-E19` | On $618{,}879$ proposed minima from $188{,}002$ CTF-E1 bridges with at least three top arcs, every root is excluded: $218{,}881$ backward-subcritical, $225{,}445$ empty CRT, $174{,}553$ terminal-crossing; all nonterminal exclusions occur by radius $3$. No bridge has full obstruction zero. |
| `CTF-N1` | A freely assembled two-edge adjacent minimum exists on row $(12,7)$, but its arcs come from different bridges and form no circuit. |

### 9.3 Signed finite theorems

| Code | Exact domain and conclusion |
|---|---|
| `NDC-R10c` | Every primitive negative necklace with $n\le20$: $16{,}100$ total, $13{,}769$ size-excluded, $2{,}331$ survivors, and only $-1,-5,-17$ divisible. |
| `SDP-R10` | Both signs, $1\le p\le128$: $256$ exact ray starts and $31{,}484$ transitions; only $+1,-5,-17$ are ray cycles. |
| `SDP-R14` | Coprime negative $\delta=3$, $n\le100$: $60{,}134{,}575$ candidates, $161$ size survivors, zero divisibility hits. |
| `SDP-R15` | Exact continued-fraction certificate plus absolute logarithmic bounds reduce every primitive negative rank-three circuit to $u\le63$, $n\le100$. |
| `SDP-R16` | Combining SDP-R15 with SDP-R14 proves the all-length coprime negative rank-three exclusion; the positive sign retains SDP-R8's imported hypotheses. |

The historical $\rho$-cascade finite divisibility panel remains a null model,
not an obstruction theorem.

## 10. Interpretation Boundary

The packet is accurate only with the following distinctions preserved:

- use the canonical notation in Section 2;
- cite SDP-R1--SDP-R18b rather than restating their proofs;
- label every new theorem proposal or imported idea as open or proposed until
  audited;
- keep coprime and noncoprime rows separate;
- keep positive CTF cone statements separate from sign-uniform descent
  closure;
- do not infer legal decomposition from arithmetic decomposition.

## 11. Canonical Sources

- [`signed-descent-polygon-results.md`](../signed-descent-polygon/signed-descent-polygon-results.md)
  — exact SDP-R1--SDP-R18b statements, proofs, and finite boundaries.
- [`signed-descent-polygon-directions.md`](../signed-descent-polygon/signed-descent-polygon-directions.md)
  — records the workspace's conjectural directions; its open proposals are
  not premises of this packet.
- [`signed-descent-polygon-work.md`](../signed-descent-polygon/signed-descent-polygon-work.md)
  — append-only discovery and verification history.
- [`signed-descent-polygon-proof-audit.md`](../signed-descent-polygon/signed-descent-polygon-proof-audit.md)
  — unification claim and notation disposition.
- [`negative-determinant-cycles-results.md`](../negative-determinant-cycles/negative-determinant-cycles-results.md)
  — signed odd-gap dynamics, Brox sources, and low-rank negative atoms.
- [`cap-tower-first-return-results.md`](../cap-tower-first-return/cap-tower-first-return-results.md)
  — positive cap filtration, coarea compression, and Green-cone interfaces.
- [`cap-tower-first-return-emp-results.md`](../cap-tower-first-return/cap-tower-first-return-emp-results.md)
  — exact finite domains and artifact provenance for CTF-E1--CTF-E19.
- [`ia-canonical-results.md`](../ia-canonical-results.md)
  — canonical IA-R1--IA-R9 theorem statements and proof imports.
- [`ia-canonical-historical-results.md`](../ia-canonical-historical-results.md)
  — older proved, finite, false, and insufficient routes retained here only
  at their lasting boundary.
- [`theory-result-index.md`](../../theory-result-index.md)
  — repository-wide named-result index and status cross-check.
- [`ia-state-packet-08.md`](./ia-state-packet-08.md)
  — pre-SDP broad IA history; use only for older context not superseded here.
