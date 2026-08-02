# Integer Admissibility — State Packet 09

Date: 2026-08-02

Revision: v4

Status: task-neutral standalone research-state packet; formula-first
self-containment and full-scale filter revision

Current through: 2026-08-02

Named-result boundary: `SDP-R1`--`SDP-R18f`, `SDN-R1`--`SDN-R8`, and
`CTF-R1`--`CTF-R19c`, with inherited IA, NDC, CBR, CRF, and finite-result
boundaries stated where they materially shape the spine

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

Canonical proofs and repository paths are indexed in the Packet 09
provenance companion. Every result retained below nevertheless states its
own mathematical content; result codes supply provenance, not missing
definitions. This packet contains no copied proof or source-navigation layer.

The order below follows mathematical dependency and scope. It does not rank
open questions, recommend a research route, or prescribe work.

## 1. Fast Orientation

The workspace studies signed Collatz cycles through one common descent
boundary. On a coprime row its organizing picture is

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

On a positive noncoprime row the faithful terminal equivalence is instead

```math
\text{full-}D\text{ obstruction zero}
\longleftrightarrow
\mathcal V_L^{[H]}\in f_d\mathscr K_d
\longleftrightarrow
\mathcal B_{L,H}^{\mathrm{sh}}\in f_d\mathscr K_d.
```

For coprime rows, Brox sources, the lifted-height character, and the Knight
boundary are unit-multiple presentations of this same modular obstruction.
For noncoprime rows, the faithful replacement is a torsion-sheet character;
its scalar reduced-row augmentation is necessary but not sufficient. These
coordinates retain different structure rather than independent congruences.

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

SDP-R18--SDP-R18f identify the coprime underlying object: a normalized
$\langle u,z\rangle$-semimodule whose gap ideal is the legal-cell ideal,
whose minimal generator number is $\delta$, whose flat numerator is the SDP
core, and whose removable filters have exact ordered principal-token
valuations and positive integer weights. SDN-R1--SDN-R7 transport the same
geometry, valuation, sparse boundary, and toric presentation to a finite
torsion-sheet semimodule on every noncoprime row. SDN-R8 gives the
cycle-facing floor $\delta\ge41$ without a coprimality hypothesis.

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

Write $\operatorname{Legal}(a)$ for the set of all such maximum-rooted
legal bridges for the fixed increment word $a$.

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

Write $\rho_j(w):=\rho(w^{(j)})$ for the numerator of the $j$th physical
rotation. A word, necklace, orbit, or bridge is **primitive** when it is not
a proper cyclic repetition; this is the least-period convention below.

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

The equality defines the integral entrance lift $\kappa_j$.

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

Write $\mathbf v:=\mathbf v(L)=(v_t)_t=(2^{H-L_t})_t$. On $D>0$, $L$ has
**positive integral repayment** iff

```math
\eta:=(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf v(L)
\in\mathbb Z_{>0}^u.
```

Set $\operatorname{Cap}_{-1}(L):=0$. For $k\ge0$, its cap source is

```math
\operatorname{Cap}_k(L)
:=
\sum_{r=0}^{k}2^r\mathbf1_{\{H-L=r\}}
=
\mathbf v(L)\mathbf1_{\{H-L\le k\}}.
```

Thus $\operatorname{Cap}_k(L)=\mathbf v(L)$ for $k\ge H$. It is proper
when $k<H$. The positive top-arc number, exceptional count,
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

```math
\rho_{\min}(w):=\min_{0\le j<n}\rho_j(w),
\qquad
\Delta_{\mathrm{rot}}(L):=\rho(L)-\rho_{\min}(w(L))\ge0.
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

For the torsion-sheet model put

```math
\lambda_t:=\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
\qquad
\bar r_t:=tz_0-u_0\lambda_t,
\qquad
s_t\equiv-ct-k\lambda_t\pmod d,
```

```math
G_d^{\mathrm{sh}}:=(\mathbb Z/d\mathbb Z)\times\mathbb Z,
\qquad
\boldsymbol p:=(-k,u_0),
\qquad
\boldsymbol q:=(c,z_0),
\qquad
\tau_{\mathrm{sh}}:=(1,0),
```

```math
\theta_t:=(-s_t,\bar r_t)
=t\boldsymbol q-\lambda_t\boldsymbol p,
\qquad
\Gamma_d^{\mathrm{sh}}
:=\mathbb N\boldsymbol p+\mathbb N\boldsymbol q,
```

```math
\mathsf P_d^{\mathrm{sh}}
:=\bigcup_{t=0}^{u-1}(\theta_t+\mathbb N\boldsymbol p),
\qquad
\omega_t^{\mathrm{sh}}:=\theta_t+L_t\boldsymbol p,
```

```math
\Delta_L^{\mathrm{sh}}
:=\bigcup_{t=0}^{u-1}
(\omega_t^{\mathrm{sh}}+\mathbb N\boldsymbol p),
\qquad
I_d^{\mathrm{sh}}(L)
:=\mathsf P_d^{\mathrm{sh}}\setminus\Delta_L^{\mathrm{sh}}.
```

Write $D_0:=D_{\mathrm{red}}$ and $S_d:=D_{\mathrm{cof}}$. For $D>0$,
the full sheet character is

```math
\chi_D(S):=3^{u_0}2^{-n_0},
\qquad
\chi_D(Y):=2^{c-k}3^k
\pmod D.
```

For sheet lift gauges $k_s\in\mathbb Z$,

```math
\widehat R_s:=\operatorname{ent}_s+\mathsf U k_s,
\qquad
\widehat H_s:=\operatorname{end}_s+\mathsf V k_s,
\qquad
x_s^{(a)}:=\widehat R_s+\frac{\mathsf U a}{D_{\mathrm{red}}}.
```

Put $r_t^{\mathrm{clk}}:=[tz]_u$.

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
:=-uL_{\tau_i}-r_{\tau_i}^{\mathrm{clk}},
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
\sum_{t=0}^{u-1}Y^{-uL_t-r_t^{\mathrm{clk}}}.
```

The Laurent descent boundary is

```math
\operatorname{Bd}_{\mathrm{desc}}(L;Y)
=
\sum_{t=0}^{u-1}
Y^{-uL_t-r_t^{\mathrm{clk}}}(Y^{ug_t}-1)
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

The $M_i$ form the positive odd quotient circuit. For nonzero $m$, put
$\operatorname{odd}(m):=m/2^{\nu_2(m)}$. The post-descent signed magnitude
map is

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
\exists q\in\mathbb Z,\ \mathbf r\in\mathbb Z^d:
\boldsymbol\delta=-q\mathbf1+\mathsf A_d^{\mathrm{out}}\mathbf r,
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

Here the imported basin hypothesis is the exact computational statement that
every positive integer below $2^{71}$ reaches $1$ under Collatz iteration.

```math
k_{s+1}
=
\left\lfloor
\frac{\operatorname{end}_s+\mathsf V k_s}{\mathsf U}
\right\rfloor.
\tag{IA-R3.28}
```

For the positive top peel with $H>0$, let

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

For a height-two contracted segment $I$ with exactly two internal sources,
call it neutral when its contracted source sum is zero. If
$n(I),\ell(I)$ are its physical and temporal lengths and
$q_{\mathrm{first}},q_{\mathrm{last}}$ its endpoint sources, then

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

The imported facts that every positive start below $2^{71}$ reaches $1$ and
that every nontrivial positive cycle has more than
$1.375\times10^{11}$ odd elements give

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

For $s^{(h)}=\mathbf v\mathbf1_{\{L\ge h\}}$ and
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
m_{\mathrm{top}}(L)+H\le z+1.
\tag{CTF-R3}
```

The closest-row local arc inventory is

```math
(A,B,q)\in
\{(8,9,1),(32,27,7),(8,9,5),(16,9,5),(32,27,23)\}.
\tag{CTF-R2a}
```

Starting at a top entrance, let $\ell\ge1$ be the temporal distance to the
first positive peeled source in that top component. Its value is
$\sigma=1$ internally and $\sigma=2$ at an exit. The CTF-R2 prefix and
first-repayment residuals are

```math
\Theta_j=-3^j
\quad(1\le j\le\ell),
\qquad
\Theta_{\ell+1}=\sigma4^\ell-3^\ell>0,
\qquad
\sigma\in\{1,2\}.
\tag{CTF-R2}
```

If $x$ and $y$ are the entrance and first-repayment states, respectively,
the exact local pins are

```math
\begin{array}{c|c|c}
\text{type}&\text{factorization}&\text{pin}\\
\hline
\text{internal}&3x-1=4^\ell k,\quad2y-1=3^\ell k&k\equiv5\pmod6\\
\text{exit }a=0&3x-1=2\cdot4^\ell k,\quad y-1=3^\ell k&k\equiv1\pmod3\\
\text{exit }a=1&3x-1=2\cdot4^\ell k,\quad2y-1=3^\ell k&k\equiv1\pmod6.
\end{array}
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

A radius-$r$ two-sided window uses the $r$ adjacent arcs on each side of
$i_*$; it is **proper** when their union does not exhaust the circuit. The
two displayed congruences determine its single CRT class modulo
$B_{I^-}A_{I^+}$, intersected with the displayed lower and upper bounds.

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
D\mid\operatorname{Char}_a(\mathbf v(L))
\iff
\operatorname{Debt}_{B_{\mathrm{dig}}}(L)=0
\Longrightarrow
q_{\mathrm{dig}}^{(B_{\mathrm{dig}})}=0.
\tag{CTF-R5a}
```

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

For two sources $v,\widetilde v$ on one indexed row with
$A^{-1}v,A^{-1}\widetilde v\in\mathbb Q_{>0}^u$, use
tilde-minus-original differences. If

```math
\Delta y
:=(\mathsf A_a^{\mathrm{br}})^{-1}(\widetilde v-v)
\in\mathbb Z^u,
```

put

```math
\Delta y_B^{\mathrm{mod}}
:=A^{-1}\Delta Q_B^{\mathrm{mod}}\in\mathbb Z^u.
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

Put $y_i:=x_i+5$. Across $k$ consecutive standard top arcs,

```math
y_{\mathrm{in}}=8^ks,
\qquad
y_{\mathrm{out}}=9^ks,
\qquad
s\in4\mathbb Z_{>0}.
\tag{CTF-R15b.1}
```

After contracting the standard runs, exceptional rank one has shifted source
$\widetilde q_E=Ds\in4D\mathbb Z_{>0}$. At exceptional rank two,

```math
\widehat B_2\widehat q_1+\widehat A_1\widehat q_2
=Dy_1\in4D\mathbb Z_{>0},
\qquad
\widehat A_2\widehat q_1+\widehat B_1\widehat q_2
=Dy_2\in4D\mathbb Z_{>0}.
\tag{CTF-R15b.7--8}
```

These are full-modulus, not prime-local, pins. Together with the coarea
ledger they give the proved forcing estimate

```math
\operatorname{slack}_{\mathrm{co}}(L)
\bigl(H+\log u\bigr)=\Omega(u).
\tag{CTF-R16.11}
```

For disjoint cyclic top-arc blocks $J,K$ whose concatenation is the full
circuit and neither of which is the full circuit,

```math
q_K\equiv-A_J^{-1}B_Kq_J\pmod D.
\tag{CTF-R17.3}
```

On a hypothetical nontrivial positive cycle with
$m_{\mathrm{top}}(L)\ge3$, a shortest top arc $K$ obeys

```math
0<q_K<D,
\qquad
q_K=[-A_J^{-1}B_Kq_J]_D.
\tag{CTF-R17a}
```

This is an exact global-to-local source pin, not a proof that the predicted
residue is absent from the legal local-source set.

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

On the hypothetical positive-cycle domain the first bound holds uniformly;
the second holds along every such sequence with $u\to\infty$:

```math
\operatorname{slack}_{\mathrm{co}}(L)\ge40,
\qquad
\operatorname{slack}_{\mathrm{co}}(L)\ge
\frac{\log_2u-\log_2\log_2u}{\log_2(27/17)}-O(1).
\tag{CTF-R18c}
```

The $O(1)$ constant is absolute along the stated hypothetical-cycle
sequence.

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

Order the edges of $I$ as $j=0,\ldots,|I|-1$ and define the transported
positive $\{2,3\}$-unit token set

```math
\mathcal T_I^{\mathrm{def}}
:=\left\{
\left(a+\sum_{r<j}(g_r+1),\ |I|-1-j\right):
0\le j<|I|,\ 0\le a<g_j
\right\}.
```

Then

```math
\#\mathcal T_I^{\mathrm{def}}
=G_I^{\mathrm{gap}}
\le\operatorname{slack}_{\mathrm{co}}(L).
\tag{CTF-R19.10}
```

Defect rank one is absent on the hypothetical-cycle domain, conditional on
CC-R11 and IA-R9.0. For $\delta=2$, cyclically label the roots so that
$h_1+h_2=z$ and $d_1+d_2=u$. Then

```math
DW_1^{\mathrm{def}}
=3^{u-1}(2^{h_1}-1)
+2^{h_1+d_1}3^{d_2-1}(2^{h_2}-1),
\tag{CTF-R19a.3}
```

```math
DW_2^{\mathrm{def}}
=3^{u-1}(2^{h_2}-1)
+2^{h_2+d_2}3^{d_1-1}(2^{h_1}-1).
\tag{CTF-R19a.4}
```

No current theorem makes these two necessary binomial-source equations
inconsistent.

For every $m\ge1$, the coprime positive row

```math
(n,u,z)=(32m+5,20m+3,12m+2)
```

has $5\mid D$. Exactly the $3m$ legal area-one profiles at

```math
p\in\{20j+4,20j+7,20j+10:0\le j<m\}
```

are inclusion-minimal projected-zero and projected-cap-primitive modulo
$5$. Their generator ranks are

```math
\delta(L^{(20j+4)})=12m+1,
\qquad
\delta(L^{(20j+7)})=\delta(L^{(20j+10)})=12m+2.
\tag{CTF-R19b}
```

Their shortest defect sources are the exact complement-predicted least
residues. Thus no proper-quotient combination of minimality,
cap-primitivity, and shortest-source pinning gives a uniform rank bound;
no full-$D$ zero or positive integral response is claimed.

For a full-obstruction-zero positive integral profile put
$A:=\mathsf A_a^{\mathrm{br}}$, $\mathbf v=A\eta$, and for
$1\le h\le H$ let $e^{(h)}=\mathbf1_{\{L\ge h\}}$. The cap boundary has
the exact decomposition

```math
\mathbf v\odot e^{(h)}
=A(\eta\odot e^{(h)})+\beta_h,
\qquad
\beta_{h,t}=2^{a_t+1}\eta_{t+1}
(e_t^{(h)}-e_{t+1}^{(h)}).
\tag{CTF-R19c.2}
```

If the cyclic components of $\{L\ge h\}$ are $[p_j+1,q_j]$, put

```math
\vartheta_{a,t}:=
\left(\prod_{i=0}^{t-1}2^{a_i+1}\right)3^{u-1-t},
\qquad
\operatorname{Pot}^{\mathrm{cap}}_t:=\vartheta_{a,t}\eta_t\pmod D.
```

Read $q_j+1$ cyclically and set
$\operatorname{Pot}^{\mathrm{cap}}_u:=\operatorname{Pot}^{\mathrm{cap}}_0$.
The weight recurrence
$2^{a_t+1}\vartheta_{a,t}=3\vartheta_{a,t+1}$ is exact before the terminal
edge and holds modulo $D$ across it. Hence

```math
D\mid\operatorname{Char}_a(\mathbf v\odot e^{(h)})
\iff
\sum_j
\left(
\operatorname{Pot}^{\mathrm{cap}}_{q_j+1}
-\operatorname{Pot}^{\mathrm{cap}}_{p_j+1}
\right)
\equiv0\pmod D.
\tag{CTF-R19c.5}
```

With

```math
\rho_k:=\left(A^{-1}\operatorname{Cap}_k(L)\right)_0,
\qquad -1\le k\le H,
```

```math
0=\rho_{-1}<\rho_0<\cdots<\rho_H=\eta_0,
\qquad
\rho_k\in\mathbb Z
\iff
D\mid\operatorname{Char}_a(\operatorname{Cap}_k(L)).
\tag{CTF-R19c.6--7}
```

Finally, with

```math
f_1(L):=\#\{t:a_t=1,\ L_{t+1}=L_t\},
\qquad
d_-(L):=\#\{t:L_{t+1}<L_t\},
```

```math
\delta(L)=f_1(L)+d_-(L).
\tag{CTF-R19c.8}
```

Flat defects counted by $f_1$ are invisible to every cap boundary. The open
rank-$41$ implication is

```math
\left[
\begin{gathered}
D>1,\quad L\ne0,\quad A^{-1}\mathbf v(L)\in\mathbb Z_{>0}^u,\quad
D\mid\operatorname{Char}_a(\mathbf v(L)),\\
\delta(L)\ge41
\end{gathered}
\right]
\stackrel{?}{\Longrightarrow}
\exists\,0\le k<H:
D\mid\operatorname{Char}_a(\operatorname{Cap}_k(L)).
\tag{CTF-CF41}
```

Under SDP-R18c, a compatible cap preserves the rank-$41$ hypothesis under
height descent. Repeated application would reach the empty legal ideal,
whose obstruction class is nonzero for $D>1$; thus CTF-CF41 plus SDP-R8
excludes the positive coprime cycle branch.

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
\tag{NDC-R2}
```

The negative odd magnitudes are

```math
x_t^-:=2^{L_t-H}\mu_t\in2\mathbb Z+1,
\qquad
2^{g_t+1}x_{t+1}^--3x_t^-=-1.
```

```math
\frac{2^n}{3^u}
=\prod_t\left(1-\frac1{3x_t^-}\right),
\qquad
m^-:=\min_t x_t^-\le\frac1{3-2^{n/u}}.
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
$2^B>\max_t\mu_t$, define

```math
\operatorname{Code}_B(q)
:=\left[(\mathsf A_a^{\mathrm{br}})^{-1}q\right]_{2^B},
\qquad
\operatorname{Debt}_B(q)
:=\frac{q-\mathsf A_a^{\mathrm{br}}\operatorname{Code}_B(q)}{2^B}.
```

The exact opposite-cone debt is

```math
\operatorname{Code}_B(\mathbf v)=2^B\mathbf1-\mu,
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
odd magnitude, put $m:=\min_t x_t$, and choose
$t_*\in\arg\min_t x_t$. Then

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
g_{t_*}=0,
\qquad
m\equiv-s\pmod4.
\tag{NDC-R7.4}
```

```math
\frac{3^{u-1}}Q<m<\frac1{|2^{n/u}-3|}.
\tag{NDC-R7.5}
```

Every new negative cycle has $m\ge9$ and

```math
\frac nu>\log_2\frac{26}{9}>\frac32,
\qquad
\frac zu>\frac12.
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
(\exists j:\ Q\mid\mathscr H_j)
\iff
(\forall j:\ Q\mid\mathscr H_j)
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
| Coprime all-rank baseline | SDP-R18--SDP-R18f | Identify semimodule, gap-poset, flat-core, toric, cap-monotonicity, neutral-filter, and positive-weight presentations |
| Noncoprime all-rank baseline | SDN-R1--SDN-R8 | Transport the geometry and full character to torsion sheets and retain the all-row positive rank floor |

### 6.1 Signed dynamics and common closure

$[\mathrm P]$ **SDP-R2 — descent-return conjugacy.** Primitive signed odd
cycles with at least one positive gap are in bijection, modulo rotation,
with primitive periodic $\Psi_s$ orbits. Descent rank $\delta$, rather than
the full odd-step count $u$, is the natural compressed state complexity.

```math
\frac{\{\text{primitive signed odd cycles with }\delta\ge1\}}
{\text{rotation}}
\longleftrightarrow
\frac{\{\text{primitive periodic }\Psi_s\text{ orbits}\}}
{\text{rotation}}.
\tag{SDP-R2}
```

$[\mathrm P]$ **SDP-R3 — exact unit equivalence.** On coprime signed rows
with $Q>1$ and $\delta\ge1$,

```math
Q\mid\mathscr H_i
\iff
\mathcal P_L(\gamma)=0
\iff
\operatorname{Char}_{a,0}(\mathbf v)\equiv0
\iff
Q_L^{\mathrm K}(\gamma)\equiv0
\pmod Q.
\tag{SDP-R3}
```

Thus the Brox source, lifted-height character, bridge character, and Knight
boundary give one modular closure class in different coordinates.

$[\mathrm P]$ **SDP-R1 — signed top peel.** Put

```math
\widehat\eta:=s(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf v
\in\mathbb Z_{>0}^u,
\qquad
e^{\mathrm{top}}:=\mathbf1_{\{L=H\}},
\qquad
\widehat\eta':=\frac{\widehat\eta-e^{\mathrm{top}}}{2}
\in\mathbb Z_{\ge0}^u,
```

```math
q^{\mathrm{loc}}
:=\frac{\mathbf v-\mathsf A_a^{\mathrm{br}}e^{\mathrm{top}}}{2},
\qquad
q_s^{\mathrm{act}}
:=\mathsf A_a^{\mathrm{br}}\widehat\eta'
=q^{\mathrm{loc}}-\frac{1-s}{2}\mathbf v.
\tag{SDP-R1.1}
```

Then

```math
(\mathsf A_a^{\mathrm{br}})^{-1}q^{\mathrm{loc}}
=\frac{s\widehat\eta-e^{\mathrm{top}}}{2},
\qquad
[q_s^{\mathrm{act}}]=[q^{\mathrm{loc}}].
\tag{SDP-R1.2}
```

The first vector is nonnegative for $s=1$ and strictly negative for $s=-1$.
Thus cokernel class alone does not determine the signed ordered Green lift.

### 6.2 Structural restrictions

$[\mathrm P]$ **SDP-R4 — negative height zero.** The only primitive
negative integer cycle with bridge height zero and $0<z<u$ is $-5$ on row
$(3,2)$. Together with the imported low-descent classification, the
negative calibration boundary consists of $-1,-5,-17$.

```math
D<0,\quad H=0,\quad 0<z<u
\Longrightarrow
(n,u,L)=(3,2,0).
\tag{SDP-R4}
```

$[\mathrm P]$ **SDP-R5 — dual lift budgets.** Each descent edge has exact
pins

```math
3^{p_i}M_i\equiv s\pmod{2^{h_i}},
\qquad
2^{h_i}r_{i+1}\equiv-s\pmod{3^{p_i}}.
```

For $h_i\ge3$, let $\operatorname{rep}_{2,i}$ be the least permitted
positive class of $p_i$ modulo $2^{h_i-2}$, and let
$\operatorname{rep}_{3,i}$ be the least permitted positive class of $h_i$
modulo $2\cdot3^{p_i-1}$. Define

```math
p_i=\operatorname{rep}_{2,i}+\ell_i2^{h_i-2},
\qquad
h_i=\operatorname{rep}_{3,i}+k_i\,2\cdot3^{p_i-1},
```

with $\ell_i,k_i\ge0$. Their global budgets are

```math
\sum_{h_i\ge3}\ell_i2^{h_i-2}\le u,
\qquad
\sum_i k_i\,2\cdot3^{p_i-1}\le z,
```

and $3\mid M_{i+1}$ exactly when $h_i$ is even.

$[\mathrm P]$ **SDP-R6 — ballot root and local CRT.** The exponent data
select a unique determinant-ballot root. Put

```math
W_i^{\mathrm{ret}}:=\frac{r_i+s}{2}=2^{p_i-1}M_i.
```

Orient the negative circuit in reverse so that in either sign

```math
\mathfrak a_i^{\mathrm{bal}}W_{i+1}^{\mathrm{bal}}
-\mathfrak b_i^{\mathrm{bal}}W_i^{\mathrm{bal}}
=\mathfrak q_i^{\mathrm{bal}}>0.
```

At $i_*\in\arg\min_i W_i^{\mathrm{bal}}$, every nonempty backward block
$I$ satisfies

```math
\mathfrak a_I^{\mathrm{bal}}>\mathfrak b_I^{\mathrm{bal}}.
\tag{SDP-R6}
```

The backward/forward block equations then give the CTF-R3a CRT intervals.
A sufficiently large proper two-sided window localizes, but does not
exclude, the minimum state.

$[\mathrm P]$ **SDP-R7 — sparse norm gates.** The positive polynomial

```math
\operatorname{Poly}_{\mathrm{desc}}(L;X)
=
\sum_{t:g_t>0}
2^{H-L_t}(2^{g_t}-1)X^{u-r_t^{\mathrm{clk}}}
```

has exactly $\delta$ terms. Signed integer closure on a coprime row implies
the necessary common-norm gates

```math
Q\mid\operatorname{Res}_X
(\operatorname{Poly}_{\mathrm{desc}}(L;X),X^u-2),
\qquad
Q\mid\operatorname{Res}_X
(\operatorname{Poly}_{\mathrm{desc}}(L;X),X^n-3).
\tag{SDP-R7}
```

They are not independent root conditions.

$[\mathrm P]$ **SDP-R8 — positive descent floor.** Conditional on IA-R9.0
and the positive-determinant estimate CC-R11 stated in Section 8, every
hypothetical coprime
nontrivial positive cycle has

```math
\delta\ge41.
```

Thus no coprime positive rank-three circuit exists under SDP-R8's imported
hypotheses.

### 6.3 Tight-ray facts

$[\mathrm P]$ **SDP-R9 and SDP-R9a.** For $k\ge1$,

```math
\Psi_+^2(\operatorname{Ray}_+(2k-1))
=\Psi_+(\operatorname{Ray}_+(2k)),
```

```math
\Psi_-^2(\operatorname{Ray}_-(2k))
=\Psi_-^2(\operatorname{Ray}_-(2k+1)).
\tag{SDP-R9}
```

If a transition of descent height $h$ lands on a ray, then

```math
\Psi_+(r)=\operatorname{Ray}_+(q)
\Rightarrow q\equiv h\equiv1\pmod2,
```

```math
\Psi_-(r)=\operatorname{Ray}_-(q)
\Rightarrow q\equiv0\pmod2,
\quad h\equiv1\pmod2.
\tag{SDP-R9a}
```

$[\mathrm{CAP}]$ **SDP-R10.** For both signs and every $1\le p\le128$,
exact iteration reaches another ray or the negative boundary. The only ray
cycles are the positive fixed point $p=1$, the $-5$ fixed point $p=2$, and
the $-17$ two-cycle at $p=4$. Every other return is to a smaller exponent.
Nothing is claimed for $p>128$.

```math
\{(s,p):1\le p\le128,\ \operatorname{Ret}_s(p)=p\}
=\{(+,1),(-,2),(-,4)\},
```

```math
1\le p\le128,
\quad
\operatorname{Ret}_s(p)\text{ defined},
\quad
(s,p)\notin\{(+,1),(-,2),(-,4)\}
\Longrightarrow
\operatorname{Ret}_s(p)<p.
\tag{SDP-R10}
```

$[\mathrm P]$ **SDP-R11 and SDP-R11a.** For a tight-to-tight open segment,
put $p_{\mathrm{sum}}=\sum p_i$, $h_{\mathrm{sum}}=\sum h_i$ and let
$\operatorname{src}_{\mathrm{seg}}>0$ be its iterated affine source. Then

```math
2^{h_{\mathrm{sum}}+p_{\mathrm{sum}}
-p_{\mathrm{in}}+p_{\mathrm{out}}}
-3^{p_{\mathrm{sum}}}
=-s\operatorname{src}_{\mathrm{seg}}.
\tag{SDP-R11}
```

Thus the endpoint factor $2^{p_{\mathrm{out}}-p_{\mathrm{in}}}$ cannot be
cancelled. On the negative branch a
non-descending return lies in a strict low-height corridor. Uniform positive
return existence and descent would imply convergence for every Mersenne
start $2^p-1$. This implication fixes the strength boundary of any uniform
return statement.

$[\mathrm P]$ **SDP-R12 and SDP-R12a.** Immediate contacts are

```math
\Psi_+(\operatorname{Ray}_+(p))=\operatorname{Ray}_+(q)
\iff(p,q)\in\{(1,1),(2,1)\},
```

```math
\Psi_-(\operatorname{Ray}_-(p))=\operatorname{Ray}_-(q)
\iff(p,q)=(2,2).
```

For paired positive starts, descent requires the
two-exponent margin

```math
\operatorname{Ret}_+(2k)=\operatorname{Ret}_+(2k-1)\le2k-3,
```

not merely strict descent from $2k$. For even $p$, a negative two-transition
contact is equivalent to odd $b\ge1$, even $q\ge2$, and

```math
3^{\nu_2(p)+1}(3^p-1)+2^{\nu_2(p)+2}
=2^{\nu_2(p)+b+2}(2^q+1).
\tag{SDP-R12a}
```

Equal-exponent contact yields only the known $-5$ case.

### 6.4 Negative rank three

$[\mathrm P]$ **SDP-R13 — arithmetic funnel.** For a primitive negative
rank-three circuit, the positive odd quotients obey

```math
3^{d_{i-1}}M_i-2^{h_i+d_i}M_{i+1}=2^{h_i}-1.
```

Put

```math
\mathfrak a_i^\Psi:=2^{h_i+d_i},
\qquad
\mathfrak b_i^\Psi:=3^{d_i},
\qquad
\mathfrak s_i^\Psi:=2^{h_i}-1.
```

Root at $M_0=b=\min_i M_i$ and write $M_1=b+2x$, $M_2=b+2y$. Then

```math
(\mathfrak b_2^\Psi-\mathfrak a_0^\Psi)b
\equiv\mathfrak s_0^\Psi
\pmod{2\mathfrak a_0^\Psi},
```

```math
(\mathfrak a_2^\Psi-\mathfrak b_1^\Psi)b
\equiv-\mathfrak s_2^\Psi
\pmod{2\mathfrak b_1^\Psi}.
```

Hence $b$ occupies one odd CRT class modulo

```math
2^{h_0+d_0+1}3^{d_1}.
```

At most one $M_i$ equals $1$. In that branch, rotate to its even ray exponent
$p$, put

```math
\operatorname{pre}_2(p)
:=3^{\nu_2(p)+1}\frac{3^p-1}{2^{\nu_2(p)+2}}+1,
\qquad
b_1:=\nu_2(\operatorname{pre}_2(p)),
```

```math
y_1:=\frac{\operatorname{pre}_2(p)}{2^{b_1}},
\qquad
c:=\nu_2(y_1-1).
```

The exact three-transition return condition is

```math
3^c(\operatorname{pre}_2(p)-2^{b_1})+2^{b_1+c}
=2^{b_1+c+d}(2^p+1)
\tag{SDP-R13.5}
```

for some odd $d\ge1$; every new solution has $p\ge130$. The strict branch
$\min_i M_i\ge3$ is reduced instead by the explicit determinant and
continued-fraction bounds in SDP-R15. No two-term prime-power cancellation
is promoted here to a legal cap deletion.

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
its finite front is certified by exact continued-fraction reduction.

$[\mathrm{CAP}]$ **SDP-R16 — complete coprime signed rank-three exclusion.**

```math
\nexists\text{ primitive coprime negative circuit with }\delta=3.
\tag{SDP-R16}
```

Under SDP-R8's positive-branch imports, no coprime signed rank-three circuit
exists at either determinant sign. In particular, the SDP-R13.5
three-transition equation has no new periodic solution.

$[\mathrm P]$ **SDP-R17 — maximal proper-block CRT.** Root a negative
rank-three quotient circuit at $M_0=b=\min_i M_i$. The two maximal proper
blocks use

```math
\operatorname{coef}_{\mathrm L}^{\Psi}
:=\mathfrak b_0^\Psi\mathfrak b_2^\Psi
-\mathfrak a_0^\Psi\mathfrak a_1^\Psi,
\qquad
\operatorname{rhs}_{\mathrm L}^{\Psi}
:=\mathfrak b_0^\Psi\mathfrak s_0^\Psi
+\mathfrak a_0^\Psi\mathfrak s_1^\Psi,
```

```math
\operatorname{coef}_{\mathrm R}^{\Psi}
:=\mathfrak b_0^\Psi\mathfrak b_1^\Psi
-\mathfrak a_1^\Psi\mathfrak a_2^\Psi,
\qquad
\operatorname{rhs}_{\mathrm R}^{\Psi}
:=\mathfrak b_1^\Psi\mathfrak s_1^\Psi
+\mathfrak a_1^\Psi\mathfrak s_2^\Psi.
```

They give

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
=\mathfrak b_0^\Psi\mathfrak b_1^\Psi\mathfrak s_0^\Psi
+\mathfrak a_0^\Psi\mathfrak b_1^\Psi\mathfrak s_1^\Psi
+\mathfrak a_0^\Psi\mathfrak a_1^\Psi\mathfrak s_2^\Psi
=
|D|\left(\operatorname{Rep}_0+k\mathcal N_{\mathrm{CRT}}^\Psi\right).
\tag{SDP-R17.5}
```

Here $\operatorname{Rep}_0$ is the least positive representative of the
combined class and $k\in\mathbb Z_{\ge0}$.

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

Put

```math
D_{\mathrm{src}}
:=\frac{|D|}{\operatorname{cont}_{\mathrm{src}}},
\qquad
\mathfrak s_i^{\Psi,\mathrm{red}}
:=\frac{\mathfrak s_i^\Psi}{\operatorname{cont}_{\mathrm{src}}}.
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
[m]_Y:=\frac{Y^m-1}{Y-1},
\qquad
B_L(Y):=\operatorname{Bd}_{\mathrm{desc}}(L;Y)
=\sum_i Y^{E_i^{\mathrm{desc}}}(Y^{uh_i}-1).
```

Define

```math
T_z(L;Y)
:=\sum_i\sum_{j=0}^{h_i-1}Y^{E_i^{\mathrm{desc}}+uj},
\qquad
T_u(L;Y)
:=\sum_i\sum_{j=0}^{d_i-1}Y^{E_{i+1}^{\mathrm{desc}}+zj}.
```

There is a unique
$\operatorname{Core}_{\mathrm{desc}}(L;Y)\in\mathbb Z[Y,Y^{-1}]$ such that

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

Put

```math
\Gamma_{u,z}:=\langle u,z\rangle
=\{au+bz:a,b\in\mathbb Z_{\ge0}\}.
```

The Apéry data

```math
w_t=uL_t+r_t^{\mathrm{clk}},
\qquad
\Delta_L=\bigcup_t(w_t+u\mathbb Z_{\ge0})
\tag{SDP-R18.4}
```

```math
0\in\Delta_L,
\qquad
\Delta_L+\Gamma_{u,z}\subseteq\Delta_L.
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
\operatorname{Gap}(\Gamma_{u,z})
:=\mathbb Z_{\ge0}\setminus\Gamma_{u,z},
\qquad
p\preceq_\Gamma q\iff q-p\in\Gamma_{u,z},
```

```math
(t,h)\longmapsto r_t^{\mathrm{clk}}+u(h-1),
\tag{SDP-R18.7}
```

and

```math
\operatorname{Cell}(L)
:=\{(t,h):0\le t<u,\ 1\le h\le L_t\},
```

```math
I(L):=\mathbb Z_{\ge0}\setminus\Delta_L
=
\{r_t^{\mathrm{clk}}+u(h-1):(t,h)\in\operatorname{Cell}(L)\}.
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
C_{L^+}(Y)-C_L(Y)=(Y-1)Y^{r_t^{\mathrm{clk}}+u(h-1)}.
\tag{SDP-R18.11}
```

The core support records exact coarea:

```math
|\operatorname{supp}\operatorname{Core}_{\mathrm{desc}}|
=
1+L_{u-1}^{\mathrm K}
+\sum_{r=1}^{u-1}|L_r^{\mathrm K}-L_{r-1}^{\mathrm K}|.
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

Write $\mu_{\Gamma_{u,z}}(\Delta)$ for the number of minimal
$\Gamma_{u,z}$-generators of $\Delta$.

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
\mathfrak m:=\min_j E_j^{\mathrm{desc}},
\qquad
\alpha_i=E_i^{\mathrm{desc}}-\mathfrak m,
\qquad
\beta_i=\alpha_i+uh_i=\alpha_{i+1}+zd_i.
```

For a field $k$, put

```math
S:=k[X,Z],
\qquad
\deg X=u,
\qquad
\deg Z=z,
\qquad
I_L:=\sum_i T^{\alpha_i}k[T^u,T^z]\subset k[T],
```

```math
N_L(T):=\sum_i T^{\alpha_i}-\sum_i T^{\beta_i}.
```

The descent ideal has minimal presentation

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
N_L(T)=-T^{-\mathfrak m}B_L(T).
\tag{SDP-R18b.2}
```

At the integral Collatz specialization,

```math
\operatorname{col}_i(\mathsf C_L)
=\mathfrak a_i^\Psi e_i-\mathfrak b_i^\Psi e_{i+1}.
```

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

$[\mathrm P]$ **SDP-R18c — cap filling and generator excess.** Define

```math
\kappa(L):=z-\delta(L)=\sum_t(g_t-1)_+.
\tag{SDP-R18c.1}
```

For a cap deletion at height $1\le h\le H$, put
$e_t=\mathbf1_{\{L_t\ge h\}}$ and $L'=L-e$. An exit of the superlevel is
**thick** when $e_t=1$, $e_{t+1}=0$, and $g_t\ge2$; let $b_h(L)$ count
such exits. Then

```math
\delta(L')=\delta(L)+b_h(L),
\qquad
\kappa(L')=\kappa(L)-b_h(L),
\tag{SDP-R18c.2}
```

so cap filling never lowers semimodule generator number. Moreover,

```math
d_0(L):=\#\{t:a_t=0,\ L_{t+1}<L_t\},
```

```math
\delta(L)=z-\operatorname{rise}(L)+d_0(L),
\qquad
\kappa(L)=\operatorname{rise}(L)-d_0(L).
\tag{SDP-R18c.6}
```

Thus height descent is generator ascent, not a rank-lowering induction.

$[\mathrm P]$ **SDP-R18d — removable filters.** For legal $M<L$, put

```math
F_{L/M}:=I(L)\setminus I(M).
```

This is a nonempty upper filter in the induced gap poset, and every such
filter gives one legal child. Its unique minimal antichain is

```math
\operatorname{Min}_{\Gamma}(F)
=\{x\in F:x-u\notin F,\ x-z\notin F\},
\qquad
F=\uparrow\operatorname{Min}_{\Gamma}(F).
\tag{SDP-R18d.2}
```

The filter-generator count

```math
\operatorname{fgen}_L(M):=
|\operatorname{Min}_{\Gamma}(F_{L/M})|
```

is distinct from the exterior semimodule rank $\delta(L)$. If
$R_t=L_t-M_t$, $R_0=0$, and $g_t^M=a_t+M_t-M_{t+1}$, then

```math
\operatorname{fgen}_L(M)
=\#\{1\le t<u:R_t>0,\ R_{t-1}=0\ \text{or}\ g_{t-1}^M>0\}.
\tag{SDP-R18d.4}
```

For $G_F(Y):=\sum_{x\in F}Y^x$,

```math
C_L(Y)-C_M(Y)=(Y-1)G_F(Y),
```

and for $|D|>1$,

```math
C_L(\gamma^{-1})\equiv C_M(\gamma^{-1})\pmod{|D|}
\iff
G_F(\gamma^{-1})\equiv0\pmod{|D|}.
\tag{SDP-R18d.7}
```

Thus a full-zero parent has a full-zero child exactly when its removed upper
filter is neutral. Formula SDP-R18d.4 evaluates a chosen child; it does not
find one efficiently.

$[\mathrm P]$ **SDP-R18e — principal-cone path valuation.** Assume
$u,z\ge2$. Every gap has unique Frobenius coordinates

```math
\Phi(a,b):=uz-au-bz,
\qquad
1\le a<z,\quad1\le b<u,\quad au+bz<uz,
```

with reverse product order and joins

```math
\Phi(a,b)\preceq_\Gamma\Phi(c,d)
\iff a\ge c\ \text{and}\ b\ge d,
\qquad
\bigvee_i\Phi(a_i,b_i)=\Phi(\min_i a_i,\min_i b_i).
\tag{SDP-R18e.2--3}
```

For $I=I(L)$ and $c\in I$, define

```math
U_I(c):=\{x\in I:c\preceq_\Gamma x\},
\qquad
P_{I,c}(Y):=\sum_{x\in U_I(c)}Y^x.
```

If the irredundant filter generators $c_1,\ldots,c_k$ are ordered so their
Frobenius coordinates satisfy $a_1<\cdots<a_k$ and
$b_1>\cdots>b_k$, then

```math
G_F(Y)
=\sum_{i=1}^kP_{I,c_i}(Y)
-\sum_{i=1}^{k-1}P_{I,c_i\vee c_{i+1}}(Y),
\tag{SDP-R18e.7}
```

where a join outside $I$ contributes zero. With
$\tau_{L,D}(c):=P_{I,c}(\gamma^{-1})\pmod{|D|}$,

```math
F\text{ neutral}
\iff
\sum_{i=1}^k\tau_{L,D}(c_i)
-\sum_{i=1}^{k-1}\tau_{L,D}(c_i\vee c_{i+1})
\equiv0\pmod{|D|}.
\tag{SDP-R18e.8}
```

Hence a $k$-generated neutral filter is a zero path of at most $2k-1$
principal tokens. This linearizes a chosen filter; it does not prove that
high exterior semimodule rank forces a neutral path.

$[\mathrm P]$ **SDP-R18f — positive lift, no-wrap, and seam gate.** Assume
$u,z\ge2$, $D>1$, and put $q_+:=\gamma^{-1}\pmod D$. For a Frobenius gap define

```math
\operatorname{wt}_{+}(\Phi(a,b)):=2^{u+a-b}3^b,
\qquad
W_{+}(F):=\sum_{x\in F}\operatorname{wt}_{+}(x).
```

Then

```math
2^nq_+^{\Phi(a,b)}
\equiv\operatorname{wt}_{+}(\Phi(a,b))\pmod D,
\qquad
F\text{ neutral}\iff D\mid W_{+}(F).
\tag{SDP-R18f.2--3}
```

This criterion does not assume a zero parent, a proper filter, or integral
endpoint repayments.

For a cell $(t,h)$, with $U_t:=\lfloor tz/u\rfloor$,

```math
(a,b)=(U_t-h+1,u-t),
\qquad
\operatorname{wt}_{+}(t,h)=2^{t+U_t-h+1}3^{u-t}.
\tag{SDP-R18f.4}
```

If $M<L$, $F=I(L)\setminus I(M)$, and both endpoint sources are
homogenized to a height $H\ge\max(\operatorname{ht}(L),
\operatorname{ht}(M))$, put
$v^{[H]}(L):=(2^{H-L_t})_t$ and orient
$q_F:=v^{[H]}(M)-v^{[H]}(L)$. Then

```math
\operatorname{Char}_a(q_F)=\frac{2^{H-1}}3W_{+}(F).
\tag{SDP-R18f.5}
```

A neutral filter has the positive integral root jump

```math
\Delta_F^x:=\frac{W_{+}(F)}{6D}\in\mathbb Z_{>0},
\qquad
((\mathsf A_a^{\mathrm{br}})^{-1}q_F)_0=2^H\Delta_F^x.
\tag{SDP-R18f.6}
```

When both endpoints have positive integral repayment, let $x_0(\cdot)$ be
their normalized phase-zero endpoint state. Then

```math
x_0(M)-x_0(L)=\Delta_F^x>0.
\tag{SDP-R18f.7}
```

Put

```math
P_F:=\min_{\Phi(a,b)\in F}(u+a-b),
\qquad
Q_F:=\min_{\Phi(a,b)\in F}b,
```

```math
W_{+,\mathrm{prim}}(F)
:=\frac{W_{+}(F)}{2^{P_F}3^{Q_F}}.
```

Then

```math
F\text{ neutral}
\iff D\mid W_{+,\mathrm{prim}}(F),
\qquad
2^{P_F-1}3^{Q_F-1}\mid\Delta_F^x.
\tag{SDP-R18f.8--9}
```

Thus $W_{+,\mathrm{prim}}(F)<D$ certifies nonneutrality. For a nonempty
ideal $I=I(L)$ define

```math
w_{\min}(I)
:=\min_{c\in\operatorname{Min}_{\Gamma}(I)}\operatorname{wt}_{+}(c).
```

The largest proper-filter mass is exact:

```math
\max_{\substack{F\subsetneq I\\F\text{ upper}}}W_{+}(F)
=W_{+}(I)-w_{\min}(I).
\tag{SDP-R18f.10}
```

Hence

```math
W_{+}(I)-w_{\min}(I)<D
\Longrightarrow
I\text{ has no proper neutral upper filter}.
\tag{SDP-R18f.11}
```

For a principal ambient rectangle put

```math
E(a,b):=3\cdot2^{u+1-b}(2^a-1)(3^b-2^b).
```

For ordered filter generators $(a_i,b_i)$ define

```math
E_{\mathrm{path}}(F)
:=\sum_{i=1}^kE(a_i,b_i)
-\sum_{i=1}^{k-1}E(a_i,b_{i+1}),
\qquad
W_{+}(F)\le E_{\mathrm{path}}(F).
\tag{SDP-R18f.13--14}
```

With $s_F:=u-b_1$ and $g_F:=3\cdot2^{s_F+1}$,

```math
\frac{E_{\mathrm{path}}(F)}{g_F}<D
\Longrightarrow
F\text{ is nonneutral}.
\tag{SDP-R18f.15}
```

Every neutral $k$-generated filter obeys the seam gate

```math
a_1<\frac{s_Fz}{u},
\qquad
2^{s_F}3^{Q_F-1}
\le\Delta_F^x
<\frac{k2^n}{D},
\tag{SDP-R18f.16}
```

and some generator $c_i=\Phi(a_i,b_i)$ satisfies

```math
a_ib_i\operatorname{wt}_{+}(c_i)\ge\frac Dk.
\tag{SDP-R18f.18}
```

High exterior rank and positive area alone do not force a neutral filter.
For every $u\ge8$, the coprime row $z=u-1$, $n=2u-1$ and height-one profile
$L_2=L_3=L_4=1$ has

```math
|I(L)|=3,
\qquad
\delta(L)=u-2,
\qquad
\max_{\substack{F\subsetneq I(L)\\F\text{ upper}}}W_{+}(F)
=224\cdot3^{u-4}<D.
\tag{SDP-R18f.19}
```

These profiles have $\delta\ge41$ for $u\ge43$ but are not asserted
full-$D$ zero. Full-zero no-wrap atoms instead satisfy an exact residue pin.
Define

```math
R_{u,z}^{+}:=\left[-2^n(q_+-1)^{-1}\right]_D.
```

If $C_L(q_+)=0$ and (SDP-R18f.11) holds, every
$m\in\operatorname{Min}_{\Gamma}(I(L))$ obeys

```math
W_{+}(I(L))-\operatorname{wt}_{+}(m)
=\left[R_{u,z}^{+}-\operatorname{wt}_{+}(m)\right]_D.
\tag{SDP-R18f.21}
```

Such a no-wrap ideal is automatically an inclusion-minimal nonzero
full-$D$ zero atom. The remaining alternatives are to exclude these
simultaneous least-residue pins or force a proper ordered filter path to hit
a positive multiple of $D$.

### 6.7 Torsion-sheet extension on noncoprime rows

Assume $d>1$ and $0<z<u$. The formal noncoprime transport is exact.
SDN-R1--SDN-R2 are sign-free; the full modular character statements below
use $D>0$.

$[\mathrm P]$ **SDN-R1 and SDN-R1a — sheet semimodule and gaps.** One has

```math
u_0\boldsymbol q-z_0\boldsymbol p=\tau_{\mathrm{sh}},
\qquad
z\boldsymbol p=u\boldsymbol q,
```

```math
\omega_t^{\mathrm{sh}}+\boldsymbol q
=\omega_{t+1}^{\mathrm{sh}}+g_t\boldsymbol p.
\tag{SDN-R1.2,6}
```

The map $L\mapsto\Delta_L^{\mathrm{sh}}$ is an order-reversing bijection

```math
\operatorname{Legal}(a)
\longleftrightarrow
\left\{
\Delta:
\Gamma_d^{\mathrm{sh}}\subseteq\Delta\subseteq\mathsf P_d^{\mathrm{sh}},
\quad
\Delta+\Gamma_d^{\mathrm{sh}}\subseteq\Delta
\right\}.
\tag{SDN-R1.7}
```

Define

```math
\operatorname{Gap}_d^{\mathrm{sh}}
:=\mathsf P_d^{\mathrm{sh}}\setminus\Gamma_d^{\mathrm{sh}}.
```

The cell map from the complete fixed-clock cell poset and its total finite
gap count are

```math
(t,h)\longmapsto\theta_t+(h-1)\boldsymbol p,
\qquad
I_d^{\mathrm{sh}}(L)
=\left\{
\theta_t+(h-1)\boldsymbol p:
1\le h\le L_t
\right\},
```

```math
\operatorname{Cell}(L)
\cong I_d^{\mathrm{sh}}(L),
\qquad
|\operatorname{Gap}_d^{\mathrm{sh}}|
=\frac{(u-1)(z-1)+(d-1)}2.
\tag{SDN-R1.9--11}
```

Every sheet gap has unique Frobenius coordinates

```math
\Phi_d^{\mathrm{sh}}(a,b)
:=z\boldsymbol p-a\boldsymbol p-b\boldsymbol q,
\quad
1\le a<z,
\quad
1\le b<u,
\quad
au+bz\le uz,
```

with reverse product order. Equality $au+bz=uz$ gives the distinguished
minimal antichain

```math
\Phi_d^{\mathrm{sh}}(\ell z_0,(d-\ell)u_0)
=\ell\tau_{\mathrm{sh}},
\qquad
1\le\ell<d.
\tag{SDN-R1a.4}
```

$[\mathrm P]$ **SDN-R2 — all-row rank and filter paths.** The sheet Apéry
anchor after phase $t$ is minimal exactly when $g_t>0$, so

```math
\mu_{\Gamma_d^{\mathrm{sh}}}(\Delta_L^{\mathrm{sh}})=\delta(L).
\tag{SDN-R2.2}
```

Cap deletion has the same rank monotonicity

```math
\delta(L')=\delta(L)+b_h(L).
\tag{SDN-R2.3}
```

Every legal child deletes one upper filter in $I_d^{\mathrm{sh}}(L)$, and
every upper filter gives one child. If its ordered minimal generators are
$c_1,\ldots,c_r$, set $I:=I_d^{\mathrm{sh}}(L)$, and put

```math
U_I^{\mathrm{sh}}(c):=\{x\in I:c\preceq_{\mathrm{sh}}x\},
\qquad
P_{I,c}^{w}:=\sum_{x\in U_I^{\mathrm{sh}}(c)}w(x).
```

Then for every additive weight $w$,

```math
\sum_{x\in F}w(x)
=\sum_{i=1}^rP_{I,c_i}^{w}
-\sum_{i=1}^{r-1}P_{I,c_i\vee c_{i+1}}^{w}.
\tag{SDN-R2.6}
```

Thus the $2r-1$ principal-token path formula is valid on every gcd branch.

$[\mathrm P]$ **SDN-R3--SDN-R4 — full-$D$ sheet neutrality and sparse
boundary.** In
$\mathscr K_d^{\mathrm{loc}}:=\mathscr K_d\otimes\mathbb Z[1/2]$, write
$\mathbf m_{(\sigma,r)}:=S^\sigma Y^r$ and

```math
\mathcal Q_L^{\mathrm{sh}}
:=\sum_{x\in I_d^{\mathrm{sh}}(L)}\mathbf m_x^{-1}.
```

With $e_t^{\mathrm{sh}}:=S^{s_t}Y^{u_0-1-\bar r_t}$ and

```math
\mathcal V_L^{[H]}
:=\sum_t2^{H-L_t}e_t^{\mathrm{sh}},
```

the exact valuation is

```math
\mathcal V_L^{[H]}
=\mathcal V_0^{[H]}
-2^{H-1}Y^{u_0-1}\mathcal Q_L^{\mathrm{sh}}.
\tag{SDN-R3.5}
```

For $F=I_d^{\mathrm{sh}}(L)\setminus I_d^{\mathrm{sh}}(M)$ put

```math
\mathcal G_F^{\mathrm{sh}}
:=\sum_{x\in F}\mathbf m_x^{-1}.
```

Then

```math
L,M\text{ have the same homogenized obstruction class}
\iff
\chi_D(\mathcal G_F^{\mathrm{sh}})=0\pmod D.
\tag{SDN-R3.7}
```

Combining this character with the path formula gives

```math
\tau_{L,D}^{\mathrm{sh}}(c)
:=\chi_D\left(
\sum_{x\in U_{I_d^{\mathrm{sh}}(L)}^{\mathrm{sh}}(c)}\mathbf m_x^{-1}
\right).
```

```math
F\text{ neutral}
\iff
\sum_{i=1}^r\tau_{L,D}^{\mathrm{sh}}(c_i)
-\sum_{i=1}^{r-1}
\tau_{L,D}^{\mathrm{sh}}(c_i\vee c_{i+1})
=0\pmod D.
\tag{SDN-R3.8}
```

For $\varphi_t^{[H]}:=2^{H-L_t}e_t^{\mathrm{sh}}$, the integral sparse
boundary is

```math
\mathcal B_{L,H}^{\mathrm{sh}}
:=\sum_t\varphi_t^{[H]}(2^{g_t}-1)
=(S^cY^{z_0}-1)\mathcal V_L^{[H]},
\tag{SDN-R4.2--3}
```

```math
\mathcal V_L^{[H]}\in f_d\mathscr K_d
\iff
\mathcal B_{L,H}^{\mathrm{sh}}\in f_d\mathscr K_d.
\tag{SDN-R4.4}
```

Thus dense and sparse sheet characters are the same full-$D$ obstruction.

$[\mathrm P]$ **SDN-R5 and SDN-R5a — reduced flat shadow and braid rank.**
Write $t=ju_0+r$ and define

```math
\overline{\mathcal P}_L(T)
:=\sum_{j=0}^{d-1}\sum_{r=0}^{u_0-1}
T^{-u_0L_{ju_0+r}-\bar r_r}.
```

There is a unique rank-$d$ flat core with

```math
[u_0]_T:=\frac{T^{u_0}-1}{T-1},
\qquad
\overline{\mathcal P}_L(T)
=[u_0]_T\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;T),
```

```math
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;1)=d,
\qquad
\operatorname{coeff}
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;T)
\subseteq[-d,d]\cap\mathbb Z.
\tag{SDN-R5.2,4}
```

At every reduced phase $r$, sort

```math
\{L_{ju_0+r}:0\le j<d\}
=\{H_r^{(1)}\le\cdots\le H_r^{(d)}\}.
```

The $H^{(q)}$ are legal coprime-row layers and, with the natural monomial
translation when a layer has positive minimum,

```math
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;T)
=\sum_{q=1}^d\operatorname{Core}_{\mathrm{desc}}(H^{(q)};T).
\tag{SDN-R5.5}
```

Let $\gamma_0$ be the canonical Knight unit of the coprime reduced row
modulo $D_0$. Full obstruction zero implies only the reduced gate

```math
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;\gamma_0)
=0\pmod{D_0};
\tag{SDN-R5.6}
```

the converse and individual-layer vanishing are false as general
implications. With layer ranks $\delta_q$, $\kappa_q=z_0-\delta_q$, and
$\kappa(L)=z-\delta(L)$, the exact braid defect is

```math
\varepsilon_{\mathrm{br}}(L)
:=\sum_{q=1}^d\delta_q-\delta(L)
=\kappa(L)-\sum_{q=1}^d\kappa_q
\ge0,
\tag{SDN-R5a.1}
```

```math
\max_q\delta_q\ge\left\lceil\frac{\delta(L)}d\right\rceil,
\qquad
\delta_q\ge z_0-\kappa(L)\quad\forall q.
\tag{SDN-R5a.2}
```

$[\mathrm P]$ **SDN-R6 — sheet-graded toric presentation.** Grade
$K[X,Z]$ by $\deg X=\boldsymbol p$, $\deg Z=\boldsymbol q$. Then

```math
K[\Gamma_d^{\mathrm{sh}}]
\cong K[X,Z]/(X^z-Z^u).
\tag{SDN-R6.1}
```

The $\delta$ minimal anchors have the exact cyclic presentation with columns
$Z^{d_i}e_{i-1}-X^{h_i}e_i$, where the $e_i$ are the presentation basis,
and

```math
\det\mathcal M_L=\pm(X^z-Z^u).
\tag{SDN-R6.4}
```

At the positive-$D$ Collatz specialization,

```math
\operatorname{SNF}(\mathsf C_L)
=\operatorname{diag}(1,\ldots,1,|D|).
\tag{SDN-R6.5}
```

Over a splitting field,

```math
X^z-Z^u
=\prod_{\zeta^d=1}(X^{z_0}-\zeta Z^{u_0}).
\tag{SDN-R6.6}
```

At the Collatz gauge, the $\zeta=1$ factor is $D_0$ and the remaining norm
is $S_d=D/D_0$. These factors are the RT sheet characters, not independent
integral CRT components when $\gcd(D_0,S_d)=\gcd(D_0,d)>1$.

$[\mathrm P]$ **SDN-R7 — sheet period and proper-power reduction.** One has

```math
\theta_{t+u_0}=\theta_t+\tau_{\mathrm{sh}},
```

```math
\Delta_L^{\mathrm{sh}}+\tau_{\mathrm{sh}}
=\Delta_L^{\mathrm{sh}}
\iff
L_{t+u_0}=L_t\quad\forall t.
\tag{SDN-R7.1--2}
```

More generally, a proper sheet stabilizer makes the parity word a proper
power $w=v^m$, and

```math
w\text{ is integer-admissible}
\iff
v\text{ is integer-admissible}.
\tag{SDN-R7.4}
```

Only a one-sheet reduction is immediately coprime; an aperiodic $e$-sheet
superword with $e>1$ remains noncoprime.

$[\mathrm P]$ **SDN-R8 — all-row positive descent floor.** Conditional on
the exact imported hypotheses already stated in IA-R9.0 and CC-R11, every
hypothetical nontrivial positive integer cycle represented by its least
parity period has a primitive gap word and obeys the row-uniform source bound

```math
D
<\delta\,2^{n-\operatorname{sav}_{\mathrm{Brox}}(\delta)u},
\qquad
\operatorname{sav}_{\mathrm{Brox}}(\delta)
:=\frac{\log_2 3-1}{(\log_2 3)^\delta-1}.
\tag{SDN-R8.2}
```

Combining it with CC-R11 and IA-R9.0 gives, without a coprimality
hypothesis,

```math
\delta\ge41,
\tag{SDN-R8.1}
```

This removes the positive noncoprime rank-three front; it does not supply a
neutral sheet filter.

## 7. Unresolved Theoretical Interfaces

None of the following may be used as a premise.

1. $[\mathrm O]$ **All-row full-scale neutral-filter existence.** Let $L_*$
   be an inclusion-minimal nonzero legal ideal with full-$D$ obstruction zero
   and positive integral repayment. SDN-R8 gives
   $\delta(L_*)\ge41$ on every positive cycle-facing gcd branch. It remains
   unknown how to force a nonempty proper neutral upper filter. On a coprime
   row its exact condition is

   ```math
   D\mid W_{+}(F),
   ```

   equivalently the SDP-R18e token path is zero. SDP-R18f splits this into a
   no-wrap least-residue problem and a skip-multiple problem. On a noncoprime
   row the exact condition is

   ```math
   \chi_D(\mathcal G_F^{\mathrm{sh}})=0\pmod D,
   ```

   equivalently the SDN-R3 principal sheet-token path is zero. Either filter
   would give a strict full-zero child, contradicting minimality.

2. $[\mathrm O]$ **High-rank cap-flux return / CTF-CF41.** The cap-special
   sufficient form is the exact implication stated in CTF-CF41: terminal
   full-scale cancellation and $\delta\ge41$ should force a proper integral
   state in the strictly increasing cap-response walk. CTF-R19c makes this
   an endpoint-flux statement; flat defects show that high rank alone cannot
   count flux terms.

3. $[\mathrm O]$ **Sharp atomic classification.** The stronger historical
   CTF-C2 target asks whether a cap-primitive positive profile satisfying the
   CTF-R2 pin factorizations, CTF-R3 product identity, and coarea boundary
   must have $\delta\le2$. It remains open but is not required for positive
   exclusion; $\delta\le40$ for an inclusion-minimal full-$D$ zero ideal
   suffices. Cap-primitivity and positive integral repayment alone are not
   being asserted equivalent to the full CTF-C2 pin/closure/budget system.

4. $[\mathrm O]$ **Uniform tight-ray dynamics.** Uniform first-return and
   exponent descent remain open as dynamical statements, although the
   coprime rank-three periodic application is closed by SDP-R16. The
   unrestricted positive statement would settle every Mersenne start.

5. $[\mathrm O]$ **General-rank prime-power and sheet cancellation.** No
   theorem excludes structured flat-core cancellation at every prime power
   and promotes the local data to one legal full-$D$ filter. SDP-R17a's
   pairwise content theorem is rank-three specific. For $d>1$, the inner
   $D_0$ and outer $S_d$ sheet boundaries are complete primewise but are not
   independent positive cones.

6. $[\mathrm O]$ **Positive Green no-crossing.** It remains unknown whether
   every distinct same-height pair on one positive coprime row obeys

   ```math
   L,M\in\operatorname{Legal}(a),
   \quad L\ne M,
   \quad \operatorname{ht}(L)=\operatorname{ht}(M),
   \quad[\mathbf v(L)]=[\mathbf v(M)]
   ```

   ```math
   \Longrightarrow
   (\mathsf A_a^{\mathrm{br}})^{-1}
   (\mathbf v(M)-\mathbf v(L))
   \in\mathbb Z_{>0}^u\cup\mathbb Z_{<0}^u.
   ```

7. $[\mathrm O]$ **Noncoprime sheet-path existence and rigidity.** Formal
   transport is closed by SDN-R1--SDN-R7, and the positive low-rank front is
   closed by SDN-R8. What remains is to force a proper full-$D$ neutral sheet
   path, prove an obstruction-preserving resonant cut beyond SDN-R7's exact
   proper-period case, control the legal braid between sorted layers, or
   classify the nonsplit cyclotomic sheet cancellation. The exact IA-R3.28
   lifted-cylinder partial map also lacks a proof that every directed cycle
   is a constant-block proper power.

### Relationship among the interfaces

SDP-R18--SDP-R18f identify coprime legal bridges, gap ideals, flat cores,
cyclic toric presentations, removable filters, principal-token paths, and
positive multiple-of-$D$ weights as exact presentations of one rank-one
semimodule object. Descent rank counts exterior generators; filter rank
counts interior corners of a chosen removal. SDP-R18f.19 proves that high
rank and positive area alone do not create a neutral filter: the full-$D$
equation must enter through no-wrap residue pins or a multiple-hitting
argument.

SDN-R1--SDN-R7 give exact torsion-sheet versions of the semimodule, gap
poset, filter path, sparse character, reduced flat shadow, and toric
presentation. The missing noncoprime theorem is now existence or rigidity,
not formal transport. Reduction modulo $D_0$ loses the $S_d$ cofactor.

Coprime rank three is closed by SDP-R16, and SDN-R8 extends the positive
$\delta\ge41$ floor to noncoprime rows. The sharp $\delta\le2$ atomic target
is stronger than necessary and cap descent cannot lower $\delta$ by
SDP-R18c/SDN-R2. The operative positive threshold is $41$ on every gcd
branch.

The sign split remains essential. Descent closure is sign-uniform, while
the positive CTF cone and the currently audited full sheet character are
not. The scalar Knight unit is complete only on coprime rows; noncoprime work
must retain sheet data. No all-sign sheet-neutrality theorem is claimed.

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

6. $[\mathrm N]$ **Proper-divisor cap descent.** The exact CTF-E16 witness
   has full source zero modulo $23$ and no proper cap zero modulo $23$. This
   does not refute full-modulus cap descent.

7. $[\mathrm N]$ **Proper-quotient rank control.** CTF-R19b gives
   inclusion-minimal projected-zero, projected-cap-primitive profiles with
   exact shortest-source pins and unbounded $\delta$. Full-$D$ coordination
   and the positive integral lift remain unrefuted.

8. $[\mathrm N]$ **Cap descent lowers generator rank.** SDP-R18c proves the
   reverse monotonicity: every cap deletion weakly increases $\delta$.
   Height descent can still close a high-rank branch through CTF-CF41 because
   the rank hypothesis persists.

9. $[\mathrm N]$ **Universal all-legal loss bounds.** Explicit legal but
   nonadmissible singleton families defeat the old absolute lower-bound
   forms. An admissible-only theorem remains possible.

10. $[\mathrm N]$ **Universal strict span--pin budget from legality and
   positive rational repayment.** Exact low-height witnesses violate it.
   Integer-admissible-only variants remain open.

11. $[\mathrm N]$ **Raw census as theoretical explanation.** Finite
    enumeration can establish an exact bounded theorem, but it does not
    supply the missing uniform structure or legal decomposition.

12. $[\mathrm N]$ **Finite absence promoted beyond scope.** SDP-R10 and
    SDP-R14 stop at their displayed bounds; the all-length coprime
    rank-three exclusion comes instead from SDP-R15--SDP-R16.

13. $[\mathrm N]$ **High rank or positive area forces a neutral filter.**
    SDP-R18f.19 gives coprime height-one ideals with positive area,
    $\delta\ge41$, and every proper-filter weight strictly below $D$.
    Full-$D$ zero remains an essential hypothesis.

14. $[\mathrm N]$ **Use the scalar semigroup $\langle u,z\rangle$ when
    $d>1$.** Its complement is infinite and it loses sheet phase. The finite
    torsion-sheet gap poset of SDN-R1 is the exact replacement.

15. $[\mathrm N]$ **Reduced-core zero closes the noncoprime obstruction.**
    SDN-R5 proves that zero modulo $D_0$ is only a necessary augmentation
    gate; the full character must also retain the $S_d$ sheet cofactor.

16. $[\mathrm N]$ **Independent cyclotomic CRT.** SDN-R6 identifies the
    difference-of-powers factors with sheet characters, but they need not be
    comaximal when $\gcd(D_0,S_d)=\gcd(D_0,d)>1$.

17. $[\mathrm N]$ **Noncoprime formal transport is missing.** SDN-R1--SDN-R7
    now supply the exact semimodule, rank, filter, character, sparse boundary,
    toric, and proper-period structures. The surviving debt is existence or
    rigidity of a neutral full-$D$ sheet path.

18. $[\mathrm N]$ **A proper sheet period is a new primitive survivor.**
    SDN-R7 makes it a proper-power word with the same integer-admissibility
    question on its shorter base word.

### Retained historical results and dispositions

$[\mathrm P]$ **CBR-R1 — all-legal loss counterfamily.** For every $u\ge4$,
let $e_2$ be the temporal standard basis vector at phase $2$. Then

```math
n=2u-1,
\quad z=u-1,
\quad L_u=e_2,
\quad \operatorname{plat}_{\mathrm K}(L_u)=3,
\quad H=1,
\quad Q_{L_u}^{\mathrm K}(X)=2+X-X^2,
```

```math
\rho_{\mathrm{mech}}(n,u)=2\cdot4^{u-1}-3^{u-1},
\qquad
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L_u)=4\cdot3^{u-3},
\qquad
\Delta_{\mathrm{rot}}(L_u)=0.
\tag{CBR-R1.2}
```

Hence

```math
\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L_u)}
{\rho_{\mathrm{mech}}(n,u)}
\left[
\min\left\{\frac{\operatorname{plat}_{\mathrm K}(L_u)}u,
\frac{H^2}{u^2}\right\}
\right]^{-1}
=\frac{4u^2 3^{u-3}}{2\cdot4^{u-1}-3^{u-1}}
\longrightarrow0,
\tag{CBR-R1.3}
```

```math
\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L_u)
+\Delta_{\mathrm{rot}}(L_u)}{\rho_{\mathrm{mech}}(n,u)}
\left[
\min\left\{1,
\frac{\operatorname{plat}_{\mathrm K}(L_u)(H+1)}u\right\}
\right]^{-1}
=\frac{2u3^{u-3}}{3(2\cdot4^{u-1}-3^{u-1})}
\longrightarrow0.
\tag{CBR-R1.4}
```

The bridges $L_u$ are legal but not integer-admissible.

$[\mathrm{CAP}]$ **CBR-C2 — strict span--pin failure.** For a low-height
bridge with contracted spans $m_i$, Knight positions $\sigma_i$, least
positive CRT pins $\mu_i^{\mathrm{pin}}$, and $\alpha=2^{1/u}$, define

Here $m_i$ is a contracted span's temporal length, $\sigma_i$ its Knight
phase, and $\mu_i^{\mathrm{pin}}$ the least positive solution of its adjacent
binary--ternary pin pair.

```math
\mathcal A_\alpha(L)
:=\sum_{r=0}^{u-1}(1-2^{-L_r^{\mathrm K}})\alpha^{u-1-r},
```

```math
\operatorname{gap}_{\mathrm{actual}}(L)
:=\sum_i\alpha^{\sigma_i}\mu_i^{\mathrm{pin}}3^{m_i}
\left(\Lambda_{n,u}^{m_i/u}-1\right)
-2^H\left[1-(\alpha-1)\mathcal A_\alpha(L)\right].
```

There exists a height-two legal bridge $L$ on row $(46,29)$ with positive
rational repayment for which

```math
-0.013439008067167340437470289885060701
<\operatorname{gap}_{\mathrm{actual}}(L)
<-0.013439008067167340437470289885060696.
\tag{CBR-C2}
```

Thus legality, low height, and positive rational repayment do not imply the
proposed strict span--pin inequality; integer-admissible variants remain open.

$[\mathrm P]$ **CRF-R23 — direct backward precision.** For a zero-carry
interval from odd block $k$ through $t-1$, put $J=t-k$ and $c=u-t$. Direct
backward division through the remaining blocks requires terminal modulus

```math
3^{J+c}=3^{(t-k)+(u-t)}=3^{u-k}.
\tag{CRF-R23}
```

$[\mathrm P]$ **CRF-R30 — standard-pair incompatibility.** Start from the
ordered pair $(1,10)$; a right update replaces the right word by the
left--right concatenation, and a left update replaces the left word by that
concatenation. For neighboring words in this trace, define

```math
n(W):=|W|,
\quad u(W):=|W|_1,
\quad D_W:=2^{n(W)}-3^{u(W)},
```

```math
\Omega(U,V):=D_V\rho(U)-D_U\rho(V),
\qquad
\Omega(U_{\mathrm L},U_{\mathrm R})=2^\alpha3^\beta.
```

Then

```math
\alpha=n(U_{\mathrm R})-1,
\qquad
\beta=u(U_{\mathrm L})-1,
\tag{CRF-R30}
```

so neither orientation can satisfy simultaneously
$u(U)>u(V)$ and $\nu_3(\Omega(U,V))\ge u(U)$.

$[\mathrm P]$ **SP-R13 — one-residue selector.** Put

```math
I_p=[\alpha_p,\beta_p]\cap\mathbb Z,
\quad W_p=\beta_p-\alpha_p+1,
\quad \Pi_p=3^{o_p},
```

```math
r_Q\equiv2^{-\ell_p}c_p\pmod{\Pi_p},
\quad
\tau_p=[\beta_p-r_Q]_{\Pi_p},
\quad
\mathcal M_p=I_p\cap(r_Q+\Pi_p\mathbb Z),
```

where $r_Q,\tau_p$ are least nonnegative residues. In the one-residue
active-window regime $W_p\le\Pi_p$,

```math
\mathcal M_p=\varnothing
\iff
\tau_p\ge W_p.
\tag{SP-R13}
```

This is a selector equivalence, not an exclusion theorem.

$[\mathrm I]$ **CC-R11 — positive determinant bound.** For
$n,u\in\mathbb Z_{>0}$,

```math
n\log2-u\log3>0
\Longrightarrow
D=2^n-3^u>10^{-3}n^{-13.3}2^n.
\tag{CC-R11}
```

$[\mathrm I]$ **WFE-W7 — exact fixed-row floor.** For $D>0$,

```math
\min_{\substack{w\in\{0,1\}^n\\\sum_j w_j=u}}
\min_{0\le j<n}X_j(w)
=\min_j X_j(1^u0^z)
=\frac{3^u-2^u}{2^n-3^u}.
\tag{WFE-W7}
```

Along near-critical positive rows with $\varepsilon_{n,u}\to0^+$, this
quantity is unbounded; word-floor minimization alone cannot enter a fixed
positive basin.

$[\mathrm{CAP}]$ **CBR-C1 — finite admissibility null.** On the exact
maximum-root census,

```math
\#\left\{
L\ne0:
3\le n\le22,
\ z\le u<2z,
\ \gcd(n,u)=1,
\ D>1,
\ L\text{ is maximum-rooted and legal},
\ D\mid\rho(L)
\right\}=0.
\tag{CBR-C1}
```

The census contains $72{,}168$ nonzero legal roots on $19$ rows, so any
admissible-only implication is vacuous on this domain.

$[\mathrm N]$ **L2-R16.** A reflected-minimizer target whose phase is
chosen by $p=p(\arg\min_j X_j)$ is circular and cannot independently locate
that minimizer.

## 9. Finite And Empirical Retention

Every entry below is confined to its displayed finite, sampled, or relaxed
domain. These records shape interpretation but are not premises for a
row-uniform theorem.

### 9.1 CTF finite state

Define the complete ten-row domain

```math
\mathcal R_{E1}
:=\{(5,3),(7,4),(8,5),(12,7),(13,8),
(18,11),(21,13),(23,14),(27,17),(29,18)\},
```

```math
\mathcal L_{E1}
:=\{L\ne0:L\text{ is an endpoint-zero legal bridge on some }
(n,u)\in\mathcal R_{E1}\}.
```

$[\mathrm E]$ **CTF-E1 — complete cap census.** Exact enumeration gives

```math
\#\mathcal L_{E1}=1{,}552{,}622,
\qquad
\sum_{L\in\mathcal L_{E1}}\operatorname{ht}(L)=5{,}347{,}050,
```

```math
\#\{(L,k):L\in\mathcal L_{E1},\ 0\le k<\operatorname{ht}(L),
D\mid\operatorname{Char}_a(\operatorname{Cap}_k(L))\}=0,
```

```math
\#\{L\in\mathcal L_{E1}:D\mid\operatorname{Char}_a(\mathbf v(L))\}=0.
\tag{CTF-E1}
```

Thus CTF-C1's full-zero premise is absent on this domain.

$[\mathrm E]$ **CTF-E16 — proper-divisor counterexample.** On row
$(n,u)=(12,7)$, $D=1909=23\cdot83$, and the endpoint list

```math
(L_0,\ldots,L_u)=(0,0,1,2,0,0,1,0)
```

satisfies

```math
\operatorname{Char}_a(\mathbf v(L))\equiv0\pmod{23},
\qquad
\operatorname{Char}_a(\operatorname{Cap}_k(L))\not\equiv0\pmod{23}
\quad(0\le k<H=2).
\tag{CTF-E16}
```

This refutes proper-divisor cap descent, not full-modulus CTF-C1.

$[\mathrm E]$ **CTF-E19 — complete complementary-window frontier.** Put

```math
\mathcal R_{19}
:=\{(L,t):L\in\mathcal L_{E1},\ m_{\mathrm{top}}(L)\ge3,\
L_t=\operatorname{ht}(L)\}.
```

There are $188{,}002$ underlying bridges and
$\#\mathcal R_{19}=618{,}879$. Testing all proper equal-radius CTF-R3a
windows partitions the rooted set as

```math
\begin{array}{lr}
A_{I^-}\le B_{I^-}\text{ before a two-sided window} & 218{,}881,\\
\text{two-sided CRT interval empty} & 225{,}445,\\
\nexists\text{ proper forward block }I^+\text{ with }A_{I^+}>B_{I^+}
&174{,}553,\\
\text{survives a proper two-sided window} &0.
\end{array}
\tag{CTF-E19}
```

Every nonterminal exclusion occurs by radius $3$, and no underlying bridge
has $D\mid\operatorname{Char}_a(\mathbf v(L))$.

$[\mathrm N]$ **CTF-N1 — relaxed adjacent minimum.** On row $(12,7)$,

```math
32(155)-27(183)=19,
\qquad
8(175)-9(155)=5,
```

so the freely assembled path satisfies

```math
183\ge155\le175.
\tag{CTF-N1}
```

Its two arcs come from different bridges; they are not adjacent in one
bridge and form no circuit.

### 9.2 Signed finite theorem

Let $\mathcal N^-_{\le20}$ be the set of primitive binary necklaces with
$1\le n\le20$, at least one one-bit, and $D<0$. Then

```math
\operatorname{SizePass}(w)
\iff
\delta(w)=0
\ \,\text{or}\ \,
\min_i\mathscr H_i\ge Q.
```

```math
\#\mathcal N^-_{\le20}=16{,}100,
\qquad
\#\{w\in\mathcal N^-_{\le20}:\neg\operatorname{SizePass}(w)\}=13{,}769,
```

```math
\#\{w\in\mathcal N^-_{\le20}:\operatorname{SizePass}(w)\}=2{,}331,
```

and exact divisibility among all $16{,}100$ necklaces retains only the
cycles $-1,-5,-17$ (`NDC-R10c`). Nothing is claimed for $n>20$.

### 9.3 Noncoprime sheet calibration

Let $\mathcal L_{\mathrm{SDN}}$ contain every normalized legal bridge on the
six capped rows

```math
\left{
(10,6;3),(15,9;3),(16,10;3),
(20,12;3),(24,15;2),(26,16;2)
\right},
```

where the third entry is the height cap and no internal reduced-clock seam
condition is imposed. In the full character below,
$H:=\operatorname{ht}(L)$. Then

```math
\#\mathcal L_{\mathrm{SDN}}=72{,}674.
```

$[\mathrm E]$ **SDN-E1 — reduced versus full sheet zero.** Exact exhaustive
evaluation gives

```math
\#\left\{
L\in\mathcal L_{\mathrm{SDN}}:
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;\gamma_0)
\equiv0\pmod{D_0}
\right\}
=2{,}665,
```

```math
\#\left\{
L\in\mathcal L_{\mathrm{SDN}}:
\chi_D(\mathcal V_L^{[H]})\equiv0\pmod D
\right\}
=0.
\tag{SDN-E1}
```

All $2{,}665$ reduced zeros are sheet-heterogeneous, and the scalar core
coefficient bound $[-d,d]$ is attained on every displayed gcd class. This is
an exact finite calibration of the cofactor separation, not an all-height or
all-row exclusion.

## 10. Interpretation Boundary

The packet is accurate only with the following distinctions preserved:

- use the canonical notation in Section 2;
- cite SDP-R1--SDP-R18f and SDN-R1--SDN-R8 rather than restating their proofs;
- label every new theorem proposal or imported idea as open or proposed until
  audited;
- use scalar gap weights only on coprime rows and retain the torsion-sheet
  character on noncoprime rows;
- keep positive CTF cone statements separate from sign-uniform descent
  closure;
- do not infer neutral-filter existence from a chosen filter's path formula;
- do not infer neutral-filter existence from high exterior rank or positive
  ideal area;
- do not promote reduced-core zero modulo $D_0$ to full-$D$ sheet zero;
- do not split cyclotomic sheet factors into independent integral CRT
  conditions without a comaximality proof;
- do not infer full-$D$ rank control from proper-quotient atoms; and
- do not use cap descent as a rank-lowering induction.
