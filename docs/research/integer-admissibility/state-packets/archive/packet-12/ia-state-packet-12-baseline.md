# Integer Admissibility — State Packet 12

Date: 2026-08-09

Revision: Packet 11 corrigendum separating CTF top entrances from top coordinates

Status: accepted for handoff; current task-neutral standalone research-state packet

Current through: 2026-08-08

Named-result boundary: `SDP-R1`--`SDP-R18l`, `SDN-R1`--`SDN-R8`,
`OAC-R1`--`OAC-R16`, `GES-R1`--`GES-R6`, `COI-R1`--`COI-R5`, and
`UT-R13`--`UT-R30`, with selected CTF results through `CTF-R19c`,
`CTF-CF41`, strengthened
`CRF-R44`--`CRF-R45`, `APS-R1`--`APS-R24` (including named
subresults), `SZA-R1`--`SZA-R5`, `APS-E1`--`APS-E2`, and inherited
IA, NDC, CBR, CRF, and finite-result boundaries retained where they
shape row exclusion

Scope: important proved structure, finite boundaries, unresolved theoretical
interfaces, and closed or insufficient routes toward row exclusion. This
packet is an orientation artifact, not a second results ledger and not a
repository-wide IA strategy reconciliation.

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

Canonical proofs and repository paths are indexed in the Packet 12
provenance companion. Every result retained below nevertheless states its
own mathematical content; result codes supply provenance, not missing
definitions. This packet contains no copied proof or source-navigation layer.

The order below follows mathematical dependency and scope. It does not rank
open questions, recommend a research route, or prescribe work.

## 1. Fast Orientation

The workspace studies signed Collatz cycles through one descent obstruction
with two positive integral realizations. On a coprime row,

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

On $d:=\gcd(n,u)>1$, the faithful terminal equivalence is

```math
\text{full-}D\text{ obstruction zero}
\longleftrightarrow
\mathcal V_L^{[H]}\in f_d\mathscr K_d
\longleftrightarrow
\mathcal B_{L,H}^{\mathrm{sh}}\in f_d\mathscr K_d.
```

Brox sources, the lifted-height character, and the Knight boundary are
unit-multiple presentations on coprime rows. The torsion-sheet character is
the noncoprime replacement; reduced-row zero is necessary, not sufficient.

For $D>0$, the same legal ideal has normalized weight $S_+$. Endpoint-zero
decodings lie on the full-zero ladder; an odd segment $x\mapsto x+e$ lies on
the charged ladder:

```math
e=0:\quad S_+(I_j)=G_0+jD,
\qquad
e>0:\quad S_c(I_j)=G_e+jD.
```

Neutral deletion is exactly a proper upper filter of weight $rD$. A
cycle-facing ideal is either no-wrap or exposed. OAC reduces positive
exclusion to eliminating no-wrap decodings and forcing/excluding an exact
carry on exposed decodings; GES expresses carry defects as integer
pseudo-orbit drift and envelope flux. COI/UT extend this structure to
charged first crossings.

SDP/SDN supply the semimodule, gap ideal, rank, character, and filter
calculus. OAC/GES supply the carry and crossing geometry. COI/UT supply the
charged endpoint bridge.

The OAC layer leaves an exact-carry existence or rigidity interface; it is
one sufficient closure route, not the sole current presentation. The APS
layer sharpens positive closure to an exact collision between two canonical
bounded residuals at the inverse-top parent, followed by one integral seam
charge whose class order is $D/\gcd(D,h_I)$. Unit charge and maximal
cokernel order alone do not exclude the collision. The SZA layer proves that
the legal pushforward is necessarily sparse and far from uniform, identifies
the exact target Fourier coefficient, and recasts terminal closure as
simultaneous compatibility across nested affine and dyadic suffix data.
Target-specific cancellation and multiscale nonintersection remain open.

The sign split remains essential. Descent closure is sign-uniform; the
positive Green cone, positive weights, and current sheet character are not.
The negative calibration boundary is $-1,-5,-17$. On every positive
least-period cycle branch, SDN-R8 gives $\delta\ge41$.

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

Put

```math
r_t^{\mathrm{clk}}:=[tz]_u,
\qquad
\operatorname{Cell}(L):=\{(t,h):0\le t<u,\ 1\le h\le L_t\},
```

```math
I(L):=\{r_t^{\mathrm{clk}}+u(h-1):(t,h)\in\operatorname{Cell}(L)\}.
```

Section 6.6 identifies this indexed cell ideal with the complement of the
normalized semimodule $\Delta_L$.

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

Write $M_{u,z}:=\rho_{\mathrm{mech}}(n,u)$. For a legal cell $(t,h)$ put

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
(a,b):=(U_t-h+1,u-t),
```

```math
\operatorname{wt}_{+}(a,b):=2^{u+a-b}3^b,
\qquad
s_{+}(a,b):=\frac{\operatorname{wt}_{+}(a,b)}{24}
=2^{u+a-b-3}3^{b-1}.
```

For an ordinary or typed sheet ideal $I$, let $W_{\mathrm{row}}(I)$ denote
its full positive row weight, let
$s_{+,\mathrm{row}}(x):=\operatorname{wt}_{+}^{\mathrm{row}}(x)/24$,
and put

```math
S_+(I):=\frac{W_{\mathrm{row}}(I)}{24}
=\sum_{x\in I}s_{+,\mathrm{row}}(x),
\qquad
b_{\min}(I):=|\operatorname{Min}(I)|,
```

```math
s_{+,\min}^{\mathrm{bot}}(I)
:=\min_{x\in\operatorname{Min}(I)}s_{+,\mathrm{row}}(x).
```

On an ordinary coprime ideal,
$s_{+,\mathrm{row}}=s_+$,
$S_+(I)=\sum_{x\in I}s_{+}(x)$, and
$s_{+,\min}^{\mathrm{bot}}(I)=\min_{x\in\operatorname{Min}(I)}s_{+}(x)$.

```math
\operatorname{NoWrap}(I)
\iff S_+(I)-s_{+,\min}^{\mathrm{bot}}(I)<D,
\qquad
\operatorname{Exposed}(I)
\iff S_+(I)-s_{+,\min}^{\mathrm{bot}}(I)\ge D.
```

For a positive integer-admissible profile define its temporal state and
common-clock exponent/state by

```math
x_t(L):=X_{j_t},
\qquad
\mathfrak p_t(L):=U_t-L_t,
\qquad
X_t^{\mathrm{clk}}(L):=2^{\mathfrak p_t(L)}x_t(L).
```

If the rooted segment maps $x$ to $x+e$, then

```math
\rho(L)=Dx+2^ne,
\qquad
S_c(I(L)):=S_+(I(L))
=\frac{M_{u,z}-\rho(L)}4.
```

For a nonempty lifted-$e$ fiber define $G_e\in\{1,\ldots,D\}$ by

```math
4G_e\equiv M_{u,z}-2^ne\pmod D.
```

Thus $S_c$ denotes the same row weight on a fixed lifted-charge fiber;
$e=0$ recovers the full-zero notation $S_+$. For $e>0$, retain the lifted
endpoint charge, not only $[2^ne]_D$.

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

For $D>0$,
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

Assume $D>0$, $\gcd(n,u)=1$, and positive integral repayment unless
displayed otherwise. Only CTF results with a distinct positive-cone or
closure role are retained.

| Layer | Results | Role |
|---|---|---|
| Cap closure | CTF-R1--CTF-R1a | Relate integral cap deletion to minimal-height obstruction |
| First return | CTF-R2--CTF-R3b | Give local pins, product identity, and two-sided CRT localization |
| Coarea | CTF-R15a, CTF-R16, CTF-R18, CTF-R18a, CTF-R18c | Bound height, top complexity, and slack |
| Quotient boundary | CTF-R19b | Refute proper-quotient rank control |
| Cap flux | CTF-R19c, CTF-CF41 | Express exact cap response and the remaining coprime closure implication |

### 4.1 Cap closure and first return

$[\mathrm P]$ **CTF-R1--CTF-R1a — cap closure and minimality.** For
$s^{(h)}:=\mathbf v\mathbf1_{\{L\ge h\}}$ and
$\widetilde L:=L-\mathbf1_{\{L\ge h\}}$,

```math
D\mid\operatorname{Char}_a(s^{(h)})
\iff
(\mathsf A_a^{\mathrm{br}})^{-1}s^{(h)}\in\mathbb Z^u
\iff
\widetilde L\text{ has positive integral repayment}.
\tag{CTF-R1}
```

Hence minimal positive height gives

```math
L\text{ primitive, nontrivial, admissible, height-minimal}
\Longrightarrow
\forall\,0\le k<H:\quad
D\nmid\operatorname{Char}_a(\operatorname{Cap}_k(L)).
\tag{CTF-R1a}
```

**CTF entrance-coordinate convention.** Put
$J_{\mathrm{top}}:=\{t:L_t=H\}$,
$e_t^{\mathrm{top}}:=\mathbf1_{J_{\mathrm{top}}}(t)$, and
$\eta':=(\eta-e^{\mathrm{top}})/2$. A CTF top entrance $t_i$ is the phase
immediately preceding entry into $J_{\mathrm{top}}$:

```math
L_{t_i}=H-1,
\qquad
L_{t_i+1}=H,
\qquad
g_{t_i}=0,
\qquad
x_i:=\eta'_{t_i}=\frac{\eta_{t_i}}2.
\tag{IA-SP12-C1}
```

By contrast, at a top coordinate $t\in J_{\mathrm{top}}$,
$e_t^{\mathrm{top}}=1$ and
$\eta'_t=(\eta_t-1)/2$. A top entrance and a top coordinate must not be
identified.

$[\mathrm P]$ **CTF-R2--CTF-R2a — first-repayment pins.** At a top
entrance, let $\ell\ge1$ be the first positive peeled-source distance and
$\sigma=1$ internally, $\sigma=2$ at exit. Then

```math
\Theta_j=-3^j\quad(1\le j\le\ell),
\qquad
\Theta_{\ell+1}=\sigma4^\ell-3^\ell>0.
\tag{CTF-R2}
```

For entrance/repayment states $x,y$,

```math
\begin{array}{c|c|c}
\text{type}&\text{factorization}&\text{pin}\\
\hline
\text{internal}&3x-1=4^\ell k,\ 2y-1=3^\ell k&k\equiv5\pmod6\\
\text{exit }a=0&3x-1=2\cdot4^\ell k,\ y-1=3^\ell k&k\equiv1\pmod3\\
\text{exit }a=1&3x-1=2\cdot4^\ell k,\ 2y-1=3^\ell k&k\equiv1\pmod6.
\end{array}
```

On the closest-row domain,

```math
(A,B,q)\in
\{(8,9,1),(32,27,7),(8,9,5),(16,9,5),(32,27,23)\}.
\tag{CTF-R2a}
```

$[\mathrm P]$ **CTF-R3--CTF-R3b — product, coarea, and CRT
localization.** Top-entrance contraction gives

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

For a block $I=[p,q)$, put

```math
A_I:=\prod_{j=p}^{q-1}A_j,
\qquad
B_I:=\prod_{j=p}^{q-1}B_j,
\qquad
A_Ix_q-B_Ix_p=q_I.
```

At $x_{i_*}=\min_i x_i$, every backward block $I^-$ ending at $i_*$ and
every forward block $I^+$ with $A_{I^+}>B_{I^+}$ satisfy

```math
A_{I^-}>B_{I^-},
\qquad
\left\lceil\frac{q_{I^-}}{A_{I^-}-B_{I^-}}\right\rceil
\le x_{i_*}\le
\left\lfloor\frac{q_{I^+}}{A_{I^+}-B_{I^+}}\right\rfloor,
\qquad
x_{i_*}\equiv A_{I^-}^{-1}q_{I^-}\pmod{B_{I^-}},
\qquad
x_{i_*}\equiv-B_{I^+}^{-1}q_{I^+}\pmod{A_{I^+}}.
\tag{CTF-R3a}
```

A proper two-sided window therefore fixes one CRT class modulo
$B_{I^-}A_{I^+}$ inside the displayed interval. With

```math
Y_{n,u,H}
:=\frac{2^{H-1}}
{3(2^{1/u}-1)(2^{\bar\varepsilon_{n,u}}-1)},
\qquad
r_*:=\max\{1,1+\lfloor\log_6Y_{n,u,H}\rfloor\},
```

```math
1\le x_i\le Y_{n,u,H},
\qquad
m_{\mathrm{top}}(L)>2r_*
\Longrightarrow
\text{every }x_i\text{ is fixed by its proper radius-$r_*$ window}.
\tag{CTF-R3b}
```

### 4.2 Coarea, quotient boundary, and cap flux

$[\mathrm P]$ **CTF-R15a and CTF-R16 — coarea forcing.**

```math
H+m_{\mathrm{top}}(L)+\operatorname{slack}_{\mathrm{co}}(L)=z+1,
\qquad
1\le e_{\mathrm{exc}}(L)\le\operatorname{slack}_{\mathrm{co}}(L),
\tag{CTF-R15a.2,7}
```

```math
\operatorname{slack}_{\mathrm{co}}(L)(H+\log u)=\Omega(u).
\tag{CTF-R16.11}
```

*By* contraction of standard top runs and the full-$D$ exceptional-source
pins of CTF-R15b.

$[\mathrm P]$ **CTF-R18, CTF-R18a, and CTF-R18c — slack bounds.**

```math
m_{\mathrm{top}}(L)
\le4e_{\mathrm{exc}}(L)
\le4\operatorname{slack}_{\mathrm{co}}(L),
\qquad
H+5\operatorname{slack}_{\mathrm{co}}(L)\ge z+1,
\tag{CTF-R18.2--3}
```

```math
G_I^{\mathrm{gap}}\le\operatorname{slack}_{\mathrm{co}}(L)
\tag{CTF-R18a.2}
```

for the first minimum-to-maximum interval $I$. On the hypothetical
nontrivial positive-cycle domain,

```math
\operatorname{slack}_{\mathrm{co}}(L)\ge40,
\tag{CTF-R18c.1}
```

and along every such sequence with $u\to\infty$,

```math
\operatorname{slack}_{\mathrm{co}}(L)
\ge
\frac{\log_2u-\log_2\log_2u}{\log_2(27/17)}-O(1).
\tag{CTF-R18c.2}
```

$[\mathrm P]$ **CTF-R19b — proper-quotient rank counterfamily.** For every
$m\ge1$, on

```math
(n,u,z)=(32m+5,20m+3,12m+2),
\qquad 5\mid D,
\tag{CTF-R19b.1}
```

there are $3m$ area-one profiles that are inclusion-minimal projected-zero
and projected-cap-primitive modulo $5$, with

```math
\delta\in\{12m+1,12m+2\}.
\tag{CTF-R19b.4}
```

Thus projected minimality, cap-primitivity, and shortest-source pinning
$\nRightarrow$ uniform rank control. No full-$D$ zero or positive integral
repayment is claimed.

$[\mathrm P]$ **CTF-R19c — endpoint cap flux and response.** For
$e^{(h)}:=\mathbf1_{\{L\ge h\}}$, let the cyclic components of
$\{L\ge h\}$ be $[p_j+1,q_j]$ and put

```math
\vartheta_{a,t}
:=\left(\prod_{i=0}^{t-1}2^{a_i+1}\right)3^{u-1-t},
\qquad
\operatorname{Pot}^{\mathrm{cap}}_t
:=\vartheta_{a,t}\eta_t\pmod D.
```

Then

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

For

```math
\rho_k:=\left((\mathsf A_a^{\mathrm{br}})^{-1}
\operatorname{Cap}_k(L)\right)_0,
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

With

```math
f_1(L):=\#\{t:a_t=1,\ L_{t+1}=L_t\},
\qquad
d_-(L):=\#\{t:L_{t+1}<L_t\},
```

```math
\delta(L)=f_1(L)+d_-(L).
\tag{CTF-R19c.8}
```

Flat defects counted by $f_1$ are invisible to every cap boundary.

$[\mathrm O]$ **CTF-CF41 — cap-flux closure interface.**

```math
\left[
\begin{gathered}
D>1,\quad L\ne0,\quad
(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf v(L)\in\mathbb Z_{>0}^u,\\
D\mid\operatorname{Char}_a(\mathbf v(L)),
\quad \delta(L)\ge41
\end{gathered}
\right]
\stackrel{?}{\Longrightarrow}
\exists\,0\le k<H:\quad
D\mid\operatorname{Char}_a(\operatorname{Cap}_k(L)).
\tag{CTF-CF41}
```

*By* SDP-R18c, compatible cap deletion preserves $\delta\ge41$; hence
CTF-CF41 plus SDN-R8 excludes the positive coprime cycle branch.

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
| General restrictions | SDP-R4--SDP-R7 | Classify a boundary and impose lift, CRT, and norm constraints |
| Tight-ray sector | SDP-R9--SDP-R12a | Control quotient-$1$ contacts and open return segments |
| Negative rank three | SDP-R13, SDP-R15--SDP-R17a | Funnel, finite reduction, complete coprime exclusion, maximal CRT, and content |
| Coprime all-rank baseline | SDP-R18--SDP-R18f | Identify semimodule, gap-poset, flat-core, toric, cap-monotonicity, neutral-filter, and positive-weight presentations |
| Noncoprime all-rank baseline | SDN-R1--SDN-R8 | Transport the geometry, character, loss, and carry laws to torsion sheets and retain the all-row positive rank floor |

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

### 6.5 Complete coprime rank-three closure

$[\mathrm{CAP}]$ **SDP-R15--SDP-R16 — complete coprime rank-three
closure.**

```math
\text{primitive signed circuit},\quad \delta=3
\Longrightarrow
u\le63,
\qquad
n\le100.
\tag{SDP-R15.1}
```

```math
\nexists\text{ primitive coprime negative circuit with }\delta=3.
\tag{SDP-R16}
```

*By* SDP-R15's determinant collapse and exact finite certificate. With
SDN-R8 on $D>0$, no primitive coprime signed rank-three circuit exists; in
particular, SDP-R13.5 has no new periodic solution.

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
I(L):=\mathbb Z_{\ge0}\setminus\Delta_L
=
\{r_t^{\mathrm{clk}}+u(h-1):(t,h)\in\operatorname{Cell}(L)\}.
\tag{SDP-R18.7--8}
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
\operatorname{exc}_{\mathrm{gen}}(L):=z-\delta(L)=\sum_t(g_t-1)_+.
\tag{SDP-R18c.1}
```

For a cap deletion at height $1\le h\le H$, put
$e_t=\mathbf1_{\{L_t\ge h\}}$ and $L'=L-e$. An exit of the superlevel is
**thick** when $e_t=1$, $e_{t+1}=0$, and $g_t\ge2$; let $b_h(L)$ count
such exits. Then

```math
\delta(L')=\delta(L)+b_h(L),
\qquad
\operatorname{exc}_{\mathrm{gen}}(L')=\operatorname{exc}_{\mathrm{gen}}(L)-b_h(L),
\tag{SDP-R18c.2}
```

so cap filling never lowers semimodule generator number. Moreover,

```math
d_0(L):=\#\{t:a_t=0,\ L_{t+1}<L_t\},
```

```math
\delta(L)=z-\operatorname{rise}(L)+d_0(L),
\qquad
\operatorname{exc}_{\mathrm{gen}}(L)=\operatorname{rise}(L)-d_0(L).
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

$[\mathrm P]$ **SDN-R3a--SDN-R3c — full-sheet ladder and seam bounds.**

```math
\chi_D(\mathcal G_F^{\mathrm{sh}})\equiv0\pmod D
\iff D\mid W_+^{\mathrm{sh}}(F).
\tag{SDN-R3a.4}
```

```math
S_+^{\mathrm{sh}}(I_j)=G_0^{\mathrm{full}}+jD,
\qquad \#\{L_j\}\le1.
\tag{SDN-R3a.8}
```

```math
\varnothing\ne E\subseteq\{1,\ldots,d-1\}
\Longrightarrow
D\nmid\sum_{\ell\in E}\mathsf U^\ell\mathsf V^{d-\ell}.
\tag{SDN-R3b.5}
```

```math
\sum_{\ell:L_{\ell u_0}>0}\mathsf U^\ell\mathsf V^{d-\ell}
\le24(j+1)D.
\tag{SDN-R3c.2}
```

```math
j=0,\quad \exists\ell\;L_{\ell u_0}>0
\Longrightarrow
\varepsilon_{n,u}>\log_2\frac{25}{24}.
\tag{SDN-R3c.5}
```

Pure-seam neutrality is false; mixed seam--interior neutrality remains open.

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
modulo $D_{\mathrm{red}}$. Full obstruction zero implies only the reduced gate

```math
\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;\gamma_0)
=0\pmod{D_{\mathrm{red}}};
\tag{SDN-R5.6}
```

the converse and individual-layer vanishing are false as general
implications. With layer ranks $\delta_q$, $\operatorname{exc}_{\mathrm{gen},q}=z_0-\delta_q$, and
$\operatorname{exc}_{\mathrm{gen}}(L)=z-\delta(L)$, the exact braid defect is

```math
\varepsilon_{\mathrm{br}}(L)
:=\sum_{q=1}^d\delta_q-\delta(L)
=\operatorname{exc}_{\mathrm{gen}}(L)-\sum_{q=1}^d\operatorname{exc}_{\mathrm{gen},q}
\ge0,
\tag{SDN-R5a.1}
```

```math
\max_q\delta_q\ge\left\lceil\frac{\delta(L)}d\right\rceil,
\qquad
\delta_q\ge z_0-\operatorname{exc}_{\mathrm{gen}}(L)\quad\forall q.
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

At the Collatz gauge, the $\zeta=1$ factor is $D_{\mathrm{red}}$ and the remaining norm
is $D_{\mathrm{cof}}=D/D_{\mathrm{red}}$. These factors are the RT sheet characters, not independent
integral CRT components when $\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})=\gcd(D_{\mathrm{red}},d)>1$.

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

$[\mathrm P]$ **SDN-R7a--SDN-R7b — reduced-ray and endpoint-zero gates.**

```math
\rho_{\mathrm{mech}}(n,u)
=D_{\mathrm{cof}}\rho_{\mathrm{mech}}(n_0,u_0),
\qquad D=D_{\mathrm{cof}}D_{\mathrm{red}}.
\tag{SDN-R7a.1}
```

```math
\text{reduced target decodes}
\Longrightarrow
\text{full target decodes as a repeated word},
\tag{SDN-R7a.4}
```

```math
\text{least-period noncoprime decoding}
\Longrightarrow
\text{new cofactor decoding}.
\tag{SDN-R7a.5}
```

On the endpoint-zero concatenated-block domain,

```math
L\text{ nonconstant on rung }j
\Longrightarrow
(j+1)(2^{\varepsilon_{n,u}}-1)
\ge2^{\varepsilon_{n_0,u_0}}+1.
\tag{SDN-R7b.4}
```

$[\mathrm P]$ **SDN-R7c--SDN-R7d — arbitrary-seam oscillation and prefix
carry.** For every least-period full-zero rung,

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
>\frac{55}{96}3^u,
\qquad
(j+1)(2^{\varepsilon_{n,u}}-1)>\frac{55}{384}.
\tag{SDN-R7c.7--8}
```

```math
j=0
\Longrightarrow
\varepsilon_{n,u}>\log_2\frac{439}{384};
\qquad
d=2
\Longrightarrow
(j+1)(2^{\varepsilon_{n,u}}-1)>\frac3{16}.
\tag{SDN-R7c.10,13}
```

At seam $s$ of height $h_s$,

```math
\rho_{<s}-(\mathsf U^s-\mathsf V^s)x
=2^{sn_0-h_s}(X_s-2^{h_s}x).
\tag{SDN-R7d.2}
```

```math
h_s>0
\Longrightarrow
\nu_2\!\left(\rho_{<s}-(\mathsf U^s-\mathsf V^s)x\right)=sn_0-h_s,
\tag{SDN-R7d.3}
```

```math
h_s=0
\Longrightarrow
\text{proper return or excess carry}
\nRightarrow
\text{exclusion}.
\tag{SDN-R7d.4}
```

$[\mathrm P]$ **SDN-R7e--SDN-R7f — cofactor content, sheet atoms, and
carry lock.**

```math
S_+^{\mathrm{sh}}(I_j)
=D_{\mathrm{cof}}(G_0^{\mathrm{red}}+jD_{\mathrm{red}}),
\qquad
\gcd(S_+^{\mathrm{sh}}(I_j),D)=D_{\mathrm{cof}}.
\tag{SDN-R7e.3}
```

```math
0<G_0^{\mathrm{red}}<D_{\mathrm{red}},
\qquad
\frac{z_0}{u_0}<\log_2\frac{10}{3}-1.
\tag{SDN-R7e.2--2a}
```

```math
p_j\text{ first occupied}
\Longrightarrow
\left\lfloor\frac{p_jn}{u}\right\rfloor
=\nu_2(G_j^{\mathrm{red}})+3.
\tag{SDN-R7e.4}
```

For $I_i\subsetneq I_j$ and $r:=j-i$,

```math
\nu_2(r)=e_p(L_j)-2,
\qquad
\nu_3(r)\ge u-q-1,
\qquad
2^{e_p(L_j)-2}3^{u-q-1}\mid r.
\tag{SDN-R7f.4--5}
```

```math
r_j:=\nu_2(G_j^{\mathrm{red}}),
\qquad
\tau_j:=u-q_j-1.
\tag{SDN-R7f.9}
```

```math
2^{r_j}3^{\tau_j}\mid r,
\qquad
j<2^{r_j}3^{\tau_j}
\Longrightarrow
\nexists\,i<j:\ I_i\subsetneq I_j.
\tag{SDN-R7f.10--11}
```

Sheet higher-rung comparability is equivalent to
$S_+^{\mathrm{sh}}(A)<D$ for every sheet zero atom $A$.

$[\mathrm P]$ **SDN-R7g--SDN-R7i — bottom-gap and last-sheet
localization.**

```math
I\text{ decoded noncoprime}
\Longrightarrow
b_{\min}(I)\ge2.
\tag{SDN-R7g.3}
```

```math
b_{\min}(I)=2
\Longrightarrow
\begin{cases}
I=I_1\sqcup I_2,\\
\operatorname{ht}(I_1)=\operatorname{ht}(I_2)=1,\\
I_1,I_2\text{ singleton or domino},\\
\text{two-token cofactor congruence},
\end{cases}
\qquad
\nexists\,\text{connected two-bottom support}.
\tag{SDN-R7g.3a--3b}
```

```math
\operatorname{NoWrap}(I_j)
\Longrightarrow
j\in\{0,1\}.
\tag{SDN-R7g.5}
```

For first occupied phase in sheet zero,

```math
d=2,\quad I_0\text{ least period}
\Longrightarrow
b(I_0)\ge3,
\tag{SDN-R7h.1}
```

```math
d\ge3,\quad b(I_0)=2
\Longrightarrow
q=(d-1)u_0+r,\quad1\le r<u_0,
\quad
\varepsilon_{n,u}>\log_2 3.
\tag{SDN-R7i.1--2}
```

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

## 6A. Positive Loss, Carry, And Charged-Crossing Spine

Unless displayed otherwise, assume $0<z<u$ and $D>1$ and use the ideal,
weight, wrap, common-clock, and charged-fiber notation of Section 2.

### 6A.1 Coprime loss ladders

- $[\mathrm P]/[\mathrm{CAP}]$ **CRF-R44--CRF-R45 — singleton
  exclusion.**

  ```math
  \forall L\,
  [D>0,\ L\text{ legal singleton}]
  \Longrightarrow D\nmid\rho(L).
  \tag{CRF-R45}
  ```

  *By* CRF-R42 on $d>1$ and a complementary-resultant tail plus exact finite
  certificate on $d=1$.

- $[\mathrm P]$ **SDP-R18g--SDP-R18h — coprime loss ladder and no-wrap
  restriction.** For $\gcd(u,z)=1$, $u,z\ge2$, and decoded rung $I_j$,

  ```math
  W_+(I_j)
  =6\Delta_{\mathrm{mech}}^{\mathrm{root}}(L_j;n,u)
  =W_{\mathrm{ground}}+24jD,
  \qquad \#\{L_j\}\le1,
  \tag{SDP-R18g.3,10}
  ```

  ```math
  I_i\subsetneq I_j
  \iff S_+(I_j\setminus I_i)=(j-i)D,
  \qquad x_0(L_i)-x_0(L_j)=4(j-i).
  \tag{SDP-R18g.11,14}
  ```

  ```math
  \#\operatorname{Rung}_D(n,u)<1+\frac{250}{3}un^{13.3},
  \tag{SDP-R18h.10}
  ```

  ```math
  \operatorname{NoWrap}(I_j)
  \Longrightarrow [j\in\{0,1\}\ \lor\ b(I_j)=1],
  \qquad
  j=0\Longrightarrow\varepsilon_{n,u}>\log_2\frac{49}{48}.
  \tag{SDP-R18h.3,7}
  ```

- $[\mathrm P]/[\mathrm{CAP}]$ **SDP-R18i — consecutive-core gate.**

  ```math
  \begin{gathered}
  m\ge1,\quad m+\ell\le u-1,\quad
  \operatorname{supp}_{\mathrm K}(L)=[m,m+\ell],\\
  \operatorname{ht}(L)=1,\quad \text{full closure}
  \end{gathered}
  \Longrightarrow
  D\mid\operatorname{Res}\!\left(
  2+X^m-X^{m+\ell},X^{u-m}-X^\ell+1
  \right),
  \tag{SDP-R18i.1--3}
  ```

  ```math
  0<|\operatorname{Res}|\le3^{\ell/2}(\sqrt6)^u;
  \qquad (m,\ell)=(1,3)\Longrightarrow\text{no full-$D$ profile}.
  \tag{SDP-R18i.4}
  ```

- $[\mathrm P]$ **SDP-R18j--SDP-R18k — ground residue, atoms, and carry
  corridor.** Put $G_0:=W_{\mathrm{ground}}/24$:

  ```math
  1\le G_0<D,
  \qquad \gcd(G_0,D)=1,
  \qquad S_+(I_j)=G_0+jD,
  \tag{SDP-R18j.3--4}
  ```

  ```math
  I_0\text{ decoded, first occupied phase }p_0
  \Longrightarrow
  \left\lfloor\frac{p_0n}{u}\right\rfloor=\nu_2(G_0)+3,
  \tag{SDP-R18j.6}
  ```

  ```math
  [\forall j\ge1,\ \exists i<j:\ I_i\subsetneq I_j]
  \iff
  [\forall A\text{ full-zero atom},\ S_+(A)<D].
  \tag{SDP-R18j.7}
  ```

  For $I_i\subsetneq I_j$, $r:=j-i$, and first/last changed phases $p,q$,

  ```math
  \nu_2(r)=e_p(L_j)-2,
  \qquad \nu_3(r)\ge u-q-1,
  \qquad 2^{e_p(L_j)-2}3^{u-q-1}\mid r,
  \tag{SDP-R18k.2,4}
  ```

  ```math
  \operatorname{odd}(r)(\Lambda_{n,u}-1)\ge3^{-\nu_2(r)-3},
  \qquad
  r=1\Longrightarrow\Lambda_{n,u}-1\ge\frac1{27},
  \tag{SDP-R18k.7}
  ```

  ```math
  j<2^{\nu_2(S_+(I_j))}
  \Longrightarrow
  \nexists\,i<j:\ I_i\subsetneq I_j.
  \tag{SDP-R18k.10}
  ```

- $[\mathrm P]$ **SDP-R18l — cycle-facing support closure.**

  ```math
  L\text{ cycle-facing}
  \Longrightarrow
  \sigma(L)\ge1867,
  \qquad b(I(L))\ge934,
  \tag{SDP-R18l.2,8}
  ```

  ```math
  I_0\text{ cycle-facing}
  \Longrightarrow
  \Lambda_{n,u}>\frac{1915}{48},
  \tag{SDP-R18l.4}
  ```

  ```math
  \begin{aligned}
  I_j\text{ cycle-facing and no-wrap}&\Longrightarrow j\in\{0,1\},\\
  I_1\text{ cycle-facing and no-wrap}&\Longrightarrow
  \frac{G_0}{D}<\frac1{933},\quad
  G_0<s_{+}(m)<D\quad(m\in\operatorname{Min}(I_1)).
  \end{aligned}
  \tag{SDP-R18l.9}
  ```

  *By* IA-R8.0c, IA-R9.0, and the exact bottom-cell injection; the
  asymptotic ground/rung-one clauses additionally import IA-R3.36.

### 6A.2 Order-Apéry carry

- $[\mathrm P]$ **OAC-R1--OAC-R4 — common ideal, atom, contact, and
  exposure laws.** The full-row domain is

  ```math
  \mathcal T_{u,z}^{\mathrm{cl}}
  =
  \{(a,b)\in\mathbb Z_{>0}^2:
  a<z,\ b<u,\ au+bz\le uz\},
  \tag{OAC-R1.1--2}
  ```

  with equality points
  $(\ell z_0,(d-\ell)u_0)$, $1\le\ell<d$. For every removable upper filter,

  ```math
  F\text{ neutral}
  \iff
  D\mid S_+(F),
  \tag{OAC-R2.1}
  ```

  and every decoded rung satisfies

  ```math
  S_+(I_j)=G+jD,
  \qquad
  0<G<D,
  \qquad
  \#\{I_j\}\le1.
  \tag{OAC-R2.3}
  ```

  For a nonzero full-zero ideal $A$,

  ```math
  A\text{ order-Apéry atom}
  \iff
  \nexists\,\varnothing\ne F\subsetneq A:
  S_+(F)\in D\mathbb Z_{>0},
  \tag{OAC-R2.2}
  ```

  ```math
  S_+(A)<D
  \iff
  A\text{ lies on rung }0.
  \tag{OAC-R2.4}
  ```

  For

  ```math
  N(\mathbf e):=\sum_{t=0}^{u-1}2^{e_t}3^{u-1-t},
  ```

  with distinct strictly increasing $\mathbf e,\mathbf e'$ and first/last
  differences $p,q$,

  ```math
  \nu_2(N(\mathbf e)-N(\mathbf e'))
  =\min(e_p,e'_p),
  \qquad
  \nu_3(N(\mathbf e)-N(\mathbf e'))\ge u-q-1.
  \tag{OAC-R3.1}
  ```

  ```math
  e_q-e'_q\text{ odd}
  \Longrightarrow
  \nu_3(N(\mathbf e)-N(\mathbf e'))=u-q-1.
  \tag{OAC-R3.2}
  ```

  Finally,

  ```math
  \max_{F\subsetneq I,\ F\text{ upper}}S_+(F)
  =S_+(I)-s_{+,\min}^{\mathrm{bot}}(I),
  \tag{OAC-R4.1}
  ```

  ```math
  b_{\min}(I)
  =
  \#\{t:L_t>0,\ L_{t-1}=0\ \lor\ a_{t-1}=1\},
  \qquad
  \sigma(L)\le2b_{\min}(I),
  \tag{OAC-R4.2}
  ```

  ```math
  I_j\text{ cycle-facing, decoded, no-wrap}
  \Longrightarrow
  j\in\{0,1\}.
  \tag{OAC-R4.3}
  ```

- $[\mathrm P]$ **OAC-R5 — first-crossing corner bound.**

  ```math
  F\subsetneq I\text{ inclusion-minimal},\quad
  S_+(F)\ge D,\quad
  r:=|\operatorname{Min}(F)|\ge2
  \Longrightarrow
  D\le S_+(F)<\frac{r}{r-1}D.
  \tag{OAC-R5.1}
  ```

  ```math
  D\mid S_+(F)\Longrightarrow S_+(F)=D,
  \qquad
  r\ge D+1\Longrightarrow S_+(F)=D.
  \tag{OAC-R5.2}
  ```

- $[\mathrm C]$ **OAC-R6 — positive-closure criterion.** Define

  ```math
  \mathrm{ER}:
  \quad
  \nexists\,I\text{ cycle-facing, decoded, no-wrap},
  ```

  ```math
  \mathrm{MCC}:
  \quad
  I_j\text{ cycle-facing, decoded, exposed}
  \Longrightarrow
  \left[
  I_j\text{ excluded}
  \ \lor\
  \exists F\subsetneq I_j,
  S_+(F)=rD,\ 1\le r\le j
  \right].
  ```

  ```math
  \mathrm{ER}\land\mathrm{MCC}
  \Longrightarrow
  \nexists\text{ nontrivial positive integer cycle}.
  \tag{OAC-R6}
  ```

- $[\mathrm P]$ **OAC-R7--OAC-R7b — exact bottom spectrum.** For
  $1\le k<z$, put

  ```math
  \tau_k:=\left\lceil\frac{ku}{z}\right\rceil,
  \qquad
  \beta_k:=(k,u-\tau_k),
  \qquad
  \vartheta_k:=s_{+}(\beta_k).
  ```

  ```math
  \vartheta_{[1]}<\cdots<\vartheta_{[z-1]}
  \Longrightarrow
  \widetilde{\mathcal E}^{\mathrm S}_m
  :=\min_{b_{\min}(I)=m}S_+(I)
  =
  \sum_{i=1}^{m}\vartheta_{[i]},
  \tag{OAC-R7.1}
  ```

  with a unique height-one minimizer. Also,

  ```math
  s_{+}(a,b)
  =
  \frac{2^n}{24}
  2^{-(uz-au-bz+\varepsilon_{n,u}b)/u},
  \tag{OAC-R7a.1}
  ```

  ```math
  \frac{\vartheta_{k+1}}{\vartheta_k}
  =
  \begin{cases}
  4/3,&\tau_{k+1}-\tau_k=1,\\
  8/9,&\tau_{k+1}-\tau_k=2
  \end{cases}
  \tag{OAC-R7a.2}
  ```

  Let $K_m$ index the $m$ smallest $\vartheta_k$ and
  $T_m:=\{\tau_k:k\in K_m\}$, and let $I_m$ be the unique minimizer. Define

  ```math
  \widetilde{\mathcal E}^{\mathrm S,(2)}_m
  :=\min_{b_{\min}(I)=m,\ I\ne I_m}S_+(I).
  ```

  Writing unavailable moves as $+\infty$,

  ```math
  \widetilde{\mathcal E}^{\mathrm S,(2)}_m
  -
  \widetilde{\mathcal E}^{\mathrm S}_m
  =
  \min\{
  \delta_m^{\mathrm{swap}},
  \delta_m^{\rightarrow},
  \delta_m^{\uparrow}
  \},
  \tag{OAC-R7b.1}
  ```

  where

  ```math
  \delta_m^{\mathrm{swap}}
  =
  \begin{cases}
  \vartheta_{[m+1]}-\vartheta_{[m]},&m<z-1,\\
  +\infty,&m=z-1,
  \end{cases}
  \quad
  \delta_m^{\rightarrow}
  =
  \min_{\substack{k\in K_m\\a_{\tau_k}=0}}
  \frac23\vartheta_k,
  \quad
  \delta_m^{\uparrow}
  =
  \min_{\substack{k\in K_m\\\tau_k-1\in T_m}}
  \frac12\vartheta_k.
  ```

- $[\mathrm P]$ **OAC-R8--OAC-R11 — state corridor and comparable-carry
  rank.** Put

  ```math
  \Gamma_{\mathrm{zg}}(n,u)
  :=
  \log_2\left(
  1+\frac{2}
  {3(2^{\varepsilon_{n,u}/u}-1)}
  \right).
  ```

  ```math
  \Gamma_{\mathrm{zg}}(n,u)
  <\log_2\left(1+\frac{2000}{3}n^{14.3}\right).
  \tag{OAC-R8.3}
  ```

  For every positive integer-admissible profile,

  ```math
  x_t
  \le
  \frac{2^{L_t+1}}
  {3(2^{\varepsilon_{n,u}/u}-1)}.
  \tag{OAC-R8.1}
  ```

  ```math
  \operatorname{NoWrap}(L),\quad
  \forall\,s\le t<s+\ell,
  a_t+L_t-L_{t+1}=0
  \Longrightarrow
  \ell\le L_s+\Gamma_{\mathrm{zg}}(n,u).
  \tag{OAC-R8.2}
  ```

  For a comparable exact carry $F$ of rung drop $h$,

  ```math
  |\operatorname{Min}(F)|=1
  \Longrightarrow
  u\le2\nu_2(h)+\nu_3(h)+\Gamma_{\mathrm{zg}}+3,
  \tag{OAC-R9.1}
  ```

  so no principal exact carry is cycle-facing. If the filter has $r$
  generators,

  ```math
  u<
  2\cdot4^{r-1}
  \bigl(\nu_2(h)+\Gamma_{\mathrm{zg}}+3\bigr)
  +\nu_3(h)+1.
  \tag{OAC-R11.1}
  ```

  ```math
  \{(n_k,u_k,L_k)\}_{k\ge1}\text{ cycle-facing},
  \quad
  u_k\to\infty
  \Longrightarrow
  r_k\to\infty;
  \qquad
  \text{imported cycle floor}
  \Longrightarrow r\ge14.
  ```

  For odd normalized mass,

  ```math
  p=2,\qquad L_2=1.
  \tag{OAC-R10.1}
  ```

  ```math
  I_0,I_1\text{ decode},\quad
  \operatorname{NoWrap}(I_1)
  \Longrightarrow
  I_0\cap I_1=\varnothing.
  \tag{OAC-R10.2}
  ```

- $[\mathrm P]$ **OAC-R12--OAC-R14 — transverse residue and binary seam.**
  For a nonrepeated noncoprime no-wrap rung-one profile with nonzero repeated
  minimum core, put

  ```math
  H_r^{\min}:=\min_{0\le s<d}L_{su_0+r},
  \qquad
  \operatorname{def}_{\mathrm{tr}}(L)
  :=G_0^{\mathrm{red}}+D_{\mathrm{red}}
  -S_+^{(0)}(I(H^{\min})).
  ```

  Let $L^{\mathrm{rep}}$ repeat $H^{\min}$ across all sheets and put
  $F_{\mathrm{tr}}:=I(L)\setminus I(L^{\mathrm{rep}})$:

  ```math
  S_+(F_{\mathrm{tr}})
  =
  D_{\mathrm{cof}}\operatorname{def}_{\mathrm{tr}}(L),
  \qquad
  1\le\operatorname{def}_{\mathrm{tr}}(L)<D_{\mathrm{red}}.
  \tag{OAC-R12.1}
  ```

  Every cycle-facing row satisfies

  ```math
  \frac12<\frac zu<\frac23.
  \tag{OAC-R13.1}
  ```

  For every removable filter $F$,

  ```math
  8\nmid(S_+(F)-D),
  \tag{OAC-R13.3}
  ```

  ```math
  S_+(F)=mD
  \Longrightarrow
  m\not\equiv1\pmod8.
  \tag{OAC-R13.4}
  ```

  For

  ```math
  (c_0,c_1,c_2)=((1,u-2),(1,u-3),(1,u-4)),
  \qquad
  h_2(I):=|I\cap\{c_0,c_1,c_2\}|,
  ```

  the adjacent-rung constraints are

  ```math
  I_j,\ I_{j-1}\text{ decoded}
  \Longrightarrow
  (h_2(I_{j-1}),h_2(I_j))=(3,0),
  \tag{OAC-R14.2--3}
  ```

  ```math
  \nexists\,j:\ I_{j-1},I_j,I_{j+1}\text{ all decode}.
  \tag{OAC-R14.4}
  ```

  For a complete nested exact-carry descent,

  ```math
  \#\text{steps}=O((\log n)^2),
  \qquad
  \max\text{ skip}
  \ge\frac{j}{O((\log n)^2)}.
  \tag{OAC-R14.5}
  ```

- $[\mathrm P]$ **OAC-R15--OAC-R16 — cover-star budget and defect walk.**
  If $F$ is an inclusion-minimal first crossing,

  ```math
  S_+(F)=D+e,\qquad
  r:=|\operatorname{Min}(F)|,
  ```

  Its child and $r$ covers bracket the lower-rung target by
  $-e,d_1,\ldots,d_r$, where the $d_i$ are distinct positive integers and

  ```math
  (r-1)e+\frac{r(r+1)}2\le D,
  \qquad
  \min\{e,d_i\}\le\frac{D}{2r-1}
  \quad\text{for some }i.
  \tag{OAC-R15.3--4}
  ```

  Bracketing $\nRightarrow$ decoding. Every supplied exact higher carry
  $S_+(\widehat F)=mD$ admits a finite walk

  ```math
  (0,0)\longrightarrow(q_1,e_1)
  \longrightarrow\cdots\longrightarrow(m,0).
  \tag{OAC-R16.2}
  ```

  A nonprincipal rank-$r$ step satisfies

  ```math
  q'=q+1,
  \qquad
  0\le e'<\frac{D-e}{r-1},
  \qquad
  e+(r-1)e'+\frac{r(r+1)}2\le D.
  \tag{OAC-R16.3--4}
  ```

  Defect walk $\nRightarrow$ higher-carry existence.

### 6A.3 Green envelope and integer shadowing

- $[\mathrm P]$ **GES-R1--GES-R2 — common-clock normal form.** For a
  positive integer-admissible legal profile $L$,

  ```math
  0=\mathfrak p_0\le\cdots\le\mathfrak p_u=z,
  \qquad
  2X_{t+1}^{\mathrm{clk}}-3X_t^{\mathrm{clk}}
  =2^{\mathfrak p_t},
  \tag{GES-R1.1--2}
  ```

  ```math
  \tau_L(h):=\min\{t:\mathfrak p_t(L)\ge h\}
  \ge\left\lceil\frac{hu}{z}\right\rceil,
  \tag{GES-R1.5}
  ```

  ```math
  2^{\mathfrak p_t(L)}
  =
  1+\sum_{h=1}^{z}
  2^{h-1}\mathbf1_{\{t\ge\tau_L(h)\}}.
  \tag{GES-R1.6}
  ```

  For distinct decoded $L,M$, with
  $\Delta_t:=X_t^{\mathrm{clk}}(M)-X_t^{\mathrm{clk}}(L)$,

  ```math
  2\Delta_{t+1}-3\Delta_t
  =
  2^{\mathfrak p_t(M)}-2^{\mathfrak p_t(L)},
  \qquad
  \Delta_t\ne0.
  \tag{GES-R2.1}
  ```

  On the OAC ladder,
  $x_0(M)-x_0(L)=4r\Rightarrow\Delta_0=4r$.

- $[\mathrm P]$ **GES-R3--GES-R5 — legal upper envelope and crossing
  flux.** For distinct positive integer-admissible legal $L,M$, orient
  $L_{\max}\in\{L,M\}$ by
  $x_{\max}:=x_0(L_{\max})=\max\{x_0(L),x_0(M)\}$ and define

  ```math
  X_t^\vee:=\max(X_t^L,X_t^M),
  \qquad
  X_t^\wedge:=\min(X_t^L,X_t^M).
  ```

  The exponent path selected by $X^\vee$ is legal. At each sign crossing,
  the selected upper source gains a positive odd flux
  $f_t^{\mathrm{cr}}$ and the lower source loses the same flux. The global
  flux satisfies

  ```math
  \Phi_{\mathrm{cr}}
  :=\sum_t2^t3^{u-1-t}f_t^{\mathrm{cr}}
  \in4\mathbb Z_{\ge0},
  \tag{GES-R4.1}
  ```

  ```math
  S_+(I(\widehat L))-S_+(I(L_{\max}))
  =\frac{\Phi_{\mathrm{cr}}}{4},
  \tag{GES-R4.4}
  ```

  ```math
  \Phi_{\mathrm{cr}}=4rD
  \Longrightarrow
  x_0(\widehat L)=x_{\max}-4r.
  \tag{GES-R4.5}
  ```

  ```math
  \Phi_{\mathrm{cr}}\in4D\mathbb Z
  \nRightarrow
  I(\widehat L)\subset I(L_{\max}).
  ```

  With

  ```math
  s_t^L:=2^{\mathfrak p_t(L)},
  \quad
  s_t^M:=2^{\mathfrak p_t(M)},
  \quad
  s_t^\vee:=2^{\mathfrak p_t^\vee}+f_t^{\mathrm{cr}},
  \quad
  s_t^\wedge:=2^{\mathfrak p_t^\wedge}-f_t^{\mathrm{cr}},
  ```

  source uncrossing obeys

  ```math
  \sum_t\bigl[(s_t^L)^2+(s_t^M)^2\bigr]
  -
  \sum_t\bigl[(s_t^\vee)^2+(s_t^\wedge)^2\bigr]
  =
  12\sum_{t\in\mathcal C(L,M)}
  |\Delta_t\Delta_{t+1}|>0.
  \tag{GES-R5.3}
  ```

- $[\mathrm P]$ **GES-R6 — carry defect as pseudo-orbit drift.** If a
  decoded parent deletes $F$ with

  ```math
  S_+(F)=mD+e,
  \qquad
  0\le e<D,
  ```

  the nearest child rung target $x^\dagger=x+4m$ satisfies

  ```math
  T_w(x^\dagger)
  =
  x^\dagger+\frac{4e}{2^n},
  \tag{GES-R6.2}
  ```

  and every prefix $(\ell,o)$ transports discrepancy by

  ```math
  \frac{3^o}{2^\ell}\frac{4e}{D}.
  \tag{GES-R6.3}
  ```

  For a strict first crossing with corner rank $r\ge5$, the integer target
  leaves the child parity itinerary before period end. Departure
  $\nRightarrow$ rejoining or neutral envelope flux.

### 6A.4 Charged endpoint bridge and first crossings

For this subsection, let a positive odd segment map $x$ to $x+e$.

- $[\mathrm P]$ **COI-R1--COI-R2 — lifted-charge ladder and neutral
  transport.**

  ```math
  S_c(I_j)=G_e+jD,
  \qquad
  x_j=X_{\star,e}-4j,
  \qquad
  \#\{I_j\}\le1.
  \tag{COI-R1.3--5}
  ```

  ```math
  e=0
  \Longrightarrow
  S_c=S_+,
  \qquad
  G_0=D_{\mathrm{cof}}G_0^{\mathrm{red}}
  \quad(d>1).
  \tag{COI-R1.6}
  ```

  For a neutral child of skip $r$,

  ```math
  (j,x,x+e)
  \longmapsto
  (j-r,x+4r,x+4r+e).
  \tag{COI-R2.2}
  ```

  ```math
  e,\quad x+4j,\quad x+e+4j,\quad [M_{u,z}-2^ne]_D
  \quad\text{are invariant}.
  \tag{COI-R2.3}
  ```

  On $n=\lceil u\lambda_3\rceil$, the child remains first-crossing ballot-safe
  iff it retains height one at every phase $t$ satisfying

  ```math
  \left\{\frac{tz}{u}\right\}
  \le\frac{t\varepsilon_{n,u}}u.
  \tag{COI-R2.5}
  ```

  ```math
  d>1
  \Longrightarrow
  \{\text{internal seam phases}\}
  \subseteq
  \{\text{barrier phases}\}
  \Longrightarrow
  \text{ballot-safe neutral filter avoids the seam antichain}.
  \tag{COI-R2.8}
  ```

- $[\mathrm P]$ **COI-R3--COI-R5 — endpoint class, proper powers, and cycle
  cut.** The open path matrix has Smith form $(1,\ldots,1)$; adjoining
  $x_n-x_0=e$ gives

  ```math
  \operatorname{SNF}=\operatorname{diag}(1,\ldots,1,D),
  \qquad
  \operatorname{ord}([2^ne]_D)=\frac{D}{\gcd(D,e)}.
  \tag{COI-R3.2}
  ```

  On $d>1$,

  ```math
  e=0\Longrightarrow D_{\mathrm{cof}}\mid S_c,
  \qquad
  e>0\text{ physical first crossing}
  \Longrightarrow D_{\mathrm{cof}}\nmid S_c.
  \tag{COI-R3.5--6}
  ```

  ```math
  w=v^r,\quad r\ge2,\quad v\text{ primitive with counts }(N,U)
  \Longrightarrow
  \frac{2^{rN}-3^{rU}}{2^N-3^U}\mid e.
  \tag{COI-R4.2}
  ```

  ```math
  0<|e|<\frac{2^{rN}-3^{rU}}{2^N-3^U}
  \Longrightarrow
  w\ne v^r\quad(r\ge2).
  \tag{COI-R4.3}
  ```

  For every least-period positive integer cycle, root at its least state and
  cut at the first $D_t>0$:

  ```math
  t=\lceil u_t\lambda_3\rceil,
  \qquad
  0<t-u_t\lambda_3<1.
  \tag{COI-R5.2}
  ```

- $[\mathrm P]$ **UT-R13--UT-R18 — charged loss, first-crossing, and
  endpoint order.** For a rising first crossing $x\mapsto x+e$,

  ```math
  \frac D{2^n}x+e+
  \frac{W_{\mathrm{row}}(I)}{6\cdot2^n}
  <\frac u3,
  \qquad
  e<\frac u3.
  \tag{UT-R13.7--8}
  ```

  The fixed-charge fiber is a unique $24D$ ladder. On a coprime row, a
  no-wrap profile is one-bottom or lies on $j\in\{0,1\}$, and a neutral
  filter of mass $24rD$ acts by

  ```math
  (x,x+e)\longmapsto(x+4r,x+4r+e).
  \tag{UT-R15.5}
  ```

  With $\gamma^u=2$, $\gamma^n=3\pmod D$ and
  $\theta_{\mathrm K}=\gamma^{-1}$, the charged Knight equations are

  ```math
  \mathcal P_L(\gamma)\equiv3e\pmod D,
  \qquad
  C_L(\theta_{\mathrm K})
  \equiv6e(1-\theta_{\mathrm K})\pmod D.
  \tag{UT-R15.1--2}
  ```

  For a height-one interval core
  $Q_{m,\ell}(X)=2+X^m-X^{m+\ell}$,

  ```math
  \gamma Q_{m,\ell}(\gamma)-12e(\gamma-1)
  \equiv0\pmod D.
  \tag{UT-R15.2b--2c}
  ```

  For $n\ge505$, the quarter cut $B=\lceil n/4\rceil$ has zero composition
  lifts. Every suffix minimum $M>1$ satisfies

  ```math
  M\equiv3\pmod4,
  \qquad
  M\equiv3^{-p}(1+2^h)\pmod{2^{h+1}}.
  \tag{UT-R17.2--3}
  ```

  Finally,

  ```math
  \gcd(D,\rho(w))=\gcd(D,e),
  \qquad
  \operatorname{ord}([\rho(w)]_D)
  =\frac{D}{\gcd(D,e)}>\frac{3D}{u}.
  \tag{UT-R18.1--2}
  ```

- $[\mathrm P]$ **UT-R19--UT-R20 and UT-R29 — charged residue, atoms, and
  all-row carry corridor.**

  ```math
  \gcd(G_e,D)=\gcd(M_{u,z}-2^ne,D),
  \qquad
  \gcd(\gcd(G_e,D),e)=1.
  \tag{UT-R19.2--2a}
  ```

  For first and last occupied phases $p_j,q_j$,

  ```math
  \left\lfloor\frac{p_jn}{u}\right\rfloor
  =\nu_2(S_c(I_j))+3,
  \qquad
  \nu_3(S_c(I_j))\ge u-q_j-1.
  \tag{UT-R29.1}
  ```

  Every decoded rung preserves the displayed gcd type. Higher-rung
  comparability satisfies

  ```math
  \nu_2(r)=e_p(L)-2,
  \qquad
  \nu_3(r)\ge u-q-1,
  \qquad
  2^{e_p(L)-2}3^{u-q-1}\mid r,
  \tag{UT-R29.2--3}
  ```

  ```math
  \operatorname{odd}(r)(2^{\varepsilon_{n,u}}-1)
  \ge3^{-\nu_2(r)-3},
  \tag{UT-R29.4}
  ```

  ```math
  r=1
  \Longrightarrow
  \varepsilon_{n,u}\ge\log_2\frac{28}{27}.
  \tag{UT-R20.4}
  ```

  Put

  ```math
  r_j^{(2)}:=\nu_2(S_c(I_j)),
  \qquad
  \tau_j:=u-q_j-1.
  ```

  ```math
  2^{r_j^{(2)}}3^{\tau_j}\mid r,
  \qquad
  j<2^{r_j^{(2)}}3^{\tau_j}
  \Longrightarrow
  \nexists\,i<j:\ I_i\subsetneq I_j.
  \tag{UT-R29.7--8}
  ```

  Charged higher-rung comparability is equivalent to

  ```math
  \forall A\text{ charged atom},
  \quad
  S_c(A)\le D,
  \tag{UT-R19.4}
  ```

  with strict inequality when $G_e<D$.

- $[\mathrm P]/[\mathrm{CAP}]$ **UT-R21--UT-R23 and UT-R26 — support,
  one-bottom closure, and wrap horizon.** For
  $s:=\sigma(L)$ and
  $B_s(n):=\lceil s+2+14.3\log_2n\rceil$,

  ```math
  n\le(2s+2)B_s(n).
  \tag{UT-R22.2}
  ```

  A one-bottom profile is a height-one singleton or adjacent pair, and

  ```math
  L\text{ rising first crossing}
  \Longrightarrow
  b(I(L))\ge2.
  \tag{UT-R23.1,UT-R26.3}
  ```

  *By* the factor-complexity tail and exact sparse certificate,

  ```math
  \operatorname{NoWrap}(I_j)
  \Longrightarrow
  j\in\{0,1\},
  \tag{UT-R26.6}
  ```

  ```math
  n\ge65{,}536
  \Longrightarrow
  L\ne0,\quad L\text{ wrap},\quad j\ge2.
  \tag{UT-R26.8}
  ```

- $[\mathrm P]$ **UT-R24--UT-R25 — charged seams and consecutive-core
  resultant.** On a positive noncoprime row,

  ```math
  \sum_{\ell:L_{\ell u_0}>0}
  \mathsf U^\ell\mathsf V^{d-\ell}
  \le24(j+1)D,
  \tag{UT-R24.1}
  ```

  ```math
  \#\{\text{positive seams}\}<4(u-3e),
  \qquad
  j=0,\ \exists\text{ seam}
  \Longrightarrow
  \varepsilon_{n,u}>\log_2\frac{25}{24}.
  \tag{UT-R24.3--4}
  ```

  Pure-seam neutral charged filters are impossible. At seam $s$,

  ```math
  h_s>0
  \Longrightarrow
  \nu_2(\text{prefix discrepancy})=sn_0-h_s;
  \tag{UT-R24.6}
  ```

  $h_s=0$ cannot return to the physical start. On the coprime nonterminal
  consecutive-core domain, put

  ```math
  Q(X):=2+X^m-X^{m+\ell},
  \qquad
  A(X):=XQ(X)-12e(X-1),
  ```

  ```math
  F(X):=
  X^{u-m}-X^\ell+1
  -6eX^{u-m-1}(X-1).
  ```

  ```math
  D\mid\operatorname{Res}(A,F),
  \qquad
  0<|\operatorname{Res}(A,F)|
  \le
  (288e^2-48e+6)^{(u-m)/2}
  (72e^2-12e+3)^{(m+\ell+1)/2}.
  \tag{UT-R25.1--2}
  ```

  ```math
  D\mid\operatorname{Res}(A,F)
  \nRightarrow
  \text{row exclusion}.

  ```

- $[\mathrm P]$ **UT-R27--UT-R28 — bottom and charged-level growth.** For
  $b:=b(I(L))$ and
  $B_b(n):=\lceil b+2+14.3\log_2n\rceil$,

  ```math
  n\le(4b+2)B_b(n),
  \qquad
  b>\frac12\sqrt n-O(\log n).
  \tag{UT-R27.2--3}
  ```

  Every nonzero rising first crossing satisfies

  ```math
  n<65{,}536(j+1)^2,
  \qquad
  j+1>\frac{\sqrt n}{256}.
  \tag{UT-R28.2}
  ```

  For no-wrap profiles,

  ```math
  \varepsilon_{n,u}>\log_2\frac{49}{48},
  \qquad
  u>\frac{3x}{49}+3e.
  \tag{UT-R27.5,UT-R28.7}
  ```

- $[\mathrm P]$ **UT-R30 — charged two-bottom horizon and cofactor gate.**

  ```math
  b_{\min}(I)=2
  \Longrightarrow
  \sigma(L)\le4,\quad
  \operatorname{ht}(L)\le2,\quad
  n<2048.
  \tag{UT-R30.1--2}
  ```

  More precisely,

  ```math
  b_{\min}(I)=2
  \Longrightarrow
  \begin{cases}
  S_c(I)=c2^A3^B,
  &c\in\{1,7,13,23,29,35,85,97\},\\
  S_c(I)=K(c_{\delta_p}3^B+c_{\delta_q}2^A),
  &K=2^\alpha3^\beta,\ c_0=1,\ c_1=5,
  \end{cases}

  ```

  corresponding respectively to connected support or two disconnected
  height-one components. On $d>1$,

  ```math
  4S_c(I)\equiv-2^ne\pmod{D_{\mathrm{cof}}},
  \qquad
  \gcd(S_c(I),D_{\mathrm{cof}})
  =\gcd(e,D_{\mathrm{cof}}),
  \qquad
  D_{\mathrm{cof}}\nmid S_c(I).
  \tag{UT-R30.3}
  ```

  Therefore the full-zero conclusions SDN-R7h--SDN-R7i
  $\nRightarrow$ the charged physical fiber.

## 6B. Adversarial Pseudocycles And The Coupled Parent Obstruction

The following theorem layer is formula-complete but proof-compact. All APS statements concern the transfer operator and legal bridge objects defined here; they do not assert existence of a Collatz cycle.

Fix a positive binary-clock row

```math
n>u>0,
\qquad
z:=n-u,
\qquad
0<z<u,
\qquad
D:=2^n-3^u>1.
```

Put

```math
\varepsilon_{n,u}:=n-u\log_2 3>0.
```

Temporal indices lie in $\mathbb Z/u\mathbb Z$. Put

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
a_t:=U_{t+1}-U_t\in\{0,1\}.
```

Let $L=(L_t)_t$ be a maximum-rooted legal bridge of height
$H:=\operatorname{ht}(L)$:

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
g_t:=a_t+L_t-L_{t+1}\in\mathbb Z_{\ge0}.
```

Write

```math
\mathsf A:=\mathsf A_a^{\mathrm{br}},
\qquad
(\mathsf Ax)_t=2^{a_t+1}x_{t+1}-3x_t,
```

```math
v_t:=2^{H-L_t},
\qquad
\mathbf v:=\mathbf v(L)=(v_t)_t,
\qquad
\boldsymbol\eta:=\mathsf A^{-1}\mathbf v\in\mathbb Q_{>0}^u.
```

For $q\in\mathbb Z^u$, use the canonical rooted transfer character

```math
\operatorname{Char}_{a,t}(q)
:=
\sum_{j=0}^{u-1}
\left(\prod_{i=0}^{j-1}2^{a_{t+i}+1}\right)
3^{u-1-j}q_{t+j},
```

so that

```math
\operatorname{Char}_{a,t}(\mathsf Ax)=Dx_t.
```

No coprimality hypothesis on $(u,z)$ is imposed unless a result says so.

### APS-R1. Canonical Nearest-Lattice Shadow And Quantized Residual

**Status: Proved for every bridge in the common result context.**

**Bound Result.** Define the coordinatewise nearest-integer shadow, signed
rounding error, transfer residual, and centered character residue by

```math
m_t^{\mathrm{snap}}
:=
\left\lfloor\eta_t+\frac12\right\rfloor,
\qquad
\xi_t^{\mathrm{snap}}
:=m_t^{\mathrm{snap}}-\eta_t,
\tag{APS-R1.1}
```

```math
\mathbf q^{\mathrm{snap}}
:=
\mathsf A\mathbf m^{\mathrm{snap}}-\mathbf v
=
\mathsf A\boldsymbol\xi^{\mathrm{snap}}
\in\mathbb Z^u,
\tag{APS-R1.2}
```

```math
\mathfrak r_t^{\mathrm{snap}}
:=
D(\eta_t-m_t^{\mathrm{snap}})
=-D\xi_t^{\mathrm{snap}}.
\tag{APS-R1.3}
```

Then nearest integers are unique and

```math
-\frac12<\xi_t^{\mathrm{snap}}<\frac12,
\qquad
-\frac D2<\mathfrak r_t^{\mathrm{snap}}<\frac D2,
\tag{APS-R1.4}
```

```math
q_t^{\mathrm{snap}}
=
2^{a_t+1}\xi_{t+1}^{\mathrm{snap}}
-3\xi_t^{\mathrm{snap}},
\qquad
\operatorname{Char}_{a,t}(\mathbf q^{\mathrm{snap}})
=-\mathfrak r_t^{\mathrm{snap}}.
\tag{APS-R1.5}
```

The residual is an exact local representative of integrality:

```math
\boxed{
\mathbf q^{\mathrm{snap}}=0
\Longleftrightarrow
\boldsymbol\eta=\mathbf m^{\mathrm{snap}}
\Longleftrightarrow
\boldsymbol\eta\in\mathbb Z^u.}
\tag{APS-R1.5a}
```

The residual alphabet is

```math
a_t=0
\Longrightarrow
q_t^{\mathrm{snap}}\in\{-2,-1,0,1,2\},
\tag{APS-R1.6}
```

```math
a_t=1
\Longrightarrow
q_t^{\mathrm{snap}}\in\{-3,-2,-1,0,1,2,3\}.
\tag{APS-R1.7}
```

Finally,

```math
\boxed{
\boldsymbol\eta\notin\mathbb Z^u
\Longrightarrow
\operatorname{dist}_\infty(\boldsymbol\eta,\mathbb Z^u)
\ge\frac17.}
\tag{APS-R1.8}
```

### APS-R2. Exact Dyadic Valuation Of The Green Numerator

**Status: Proved for every bridge in the common result context.**

**Bound Result.**

Put

```math
N_t^{\mathrm{Green}}
:=
\operatorname{Char}_{a,t}(\mathbf v)
=D\eta_t,
\qquad
k_t:=H-L_t.
```

Then

```math
\boxed{
\nu_2(N_t^{\mathrm{Green}})=k_t=H-L_t.}
\tag{APS-R2.1}
```

### APS-R3. Valuation-Coherent Top Correction And Excursion Gap

**Status: Proved for every nearest shadow satisfying the displayed
valuation-coherence hypothesis.**

**Bound Result.** Assume

```math
m_t^{\mathrm{snap}}>0,
\qquad
\nu_2(m_t^{\mathrm{snap}})=k_t
\qquad(t\in\mathbb Z/u\mathbb Z).
\tag{APS-R3.1}
```

Then there is a unique
$\boldsymbol\sigma^{\mathrm{snap}}\in\{-1,0,1\}^u$ such that

```math
\mathbf q^{\mathrm{snap}}=2\boldsymbol\sigma^{\mathrm{snap}},
\qquad
\operatorname{supp}\boldsymbol\sigma^{\mathrm{snap}}
\subseteq J_H:=\{t:L_t=H\}.
\tag{APS-R3.2}
```

Writing
$m_t^{\mathrm{snap}}=2^{k_t}y_t$ with $y_t$ positive and odd gives

```math
\boxed{
2^{g_t+1}y_{t+1}-3y_t
=1+2\sigma_t^{\mathrm{snap}}.}
\tag{APS-R3.3}
```

If $\boldsymbol\sigma^{\mathrm{snap}}\ne0$, then every correction changes
the sign of $\boldsymbol\xi^{\mathrm{snap}}$:

```math
\sigma_t^{\mathrm{snap}}=1
\Longrightarrow
\xi_t^{\mathrm{snap}}<0<\xi_{t+1}^{\mathrm{snap}},
\tag{APS-R3.4}
```

```math
\sigma_t^{\mathrm{snap}}=-1
\Longrightarrow
\xi_t^{\mathrm{snap}}>0>\xi_{t+1}^{\mathrm{snap}}.
\tag{APS-R3.5}
```

Consequently the nonzero corrections alternate cyclically, their number is
even, and

```math
E_t^{\mathrm{snap}}
:=\mathbf1_{\{\xi_t^{\mathrm{snap}}>0\}},
\qquad
\boxed{
\sigma_t^{\mathrm{snap}}
=E_{t+1}^{\mathrm{snap}}-E_t^{\mathrm{snap}}.}
\tag{APS-R3.5a}
```

Moreover,

```math
\boxed{
\boldsymbol\eta\notin\mathbb Z^u
\Longrightarrow
\operatorname{dist}_\infty(\boldsymbol\eta,\mathbb Z^u)
\ge\frac27.}
\tag{APS-R3.6}
```

### APS-R4. Endpoint Valuation Tomography

**Status: Proved for every nonzero valuation-coherent residual in APS-R3.**

**Bound Result.** Put

```math
\omega_t:=2^{t+U_t}3^{u-1-t},
\qquad
p:=\min\operatorname{supp}\boldsymbol\sigma^{\mathrm{snap}},
\qquad
q:=\max\operatorname{supp}\boldsymbol\sigma^{\mathrm{snap}}.
```

Then

```math
\mathfrak r_0^{\mathrm{snap}}
=
-2\sum_{t=0}^{u-1}\sigma_t^{\mathrm{snap}}\omega_t,
\tag{APS-R4.1}
```

```math
\boxed{
\nu_2(\mathfrak r_0^{\mathrm{snap}})=p+U_p+1,
\qquad
\nu_3(\mathfrak r_0^{\mathrm{snap}})=u-1-q.}
\tag{APS-R4.2}
```

Hence

```math
\boxed{
|\mathfrak r_0^{\mathrm{snap}}|
\ge
2^{p+U_p+1}3^{u-1-q}.}
\tag{APS-R4.3}
```

If $H>0$, then

```math
p\ge\left\lceil\frac{Hu}{z}\right\rceil,
\qquad
\boxed{
|\mathfrak r_0^{\mathrm{snap}}|
\ge
2^{H+\lceil Hu/z\rceil+1}3^{u-1-q}.}
\tag{APS-R4.4}
```

### APS-R5. Positive Excursion And Defect-Quotient Circuits

**Status: Proved for every nonzero valuation-coherent residual in APS-R3.**

List the correction phases cyclically as
$p_0,\ldots,p_{s-1}$, where $s\ge2$ is even, and orient them so that
$\sigma_{p_{i+1}}^{\mathrm{snap}}=-\sigma_{p_i}^{\mathrm{snap}}$. Define

```math
\ell_i^{\mathrm{exc}}
:=p_{i+1}-p_i\pmod u\in\{1,\ldots,u-1\},
```

```math
G_i^{\mathrm{exc}}
:=
\sum_{t=p_i}^{p_{i+1}-1}g_t,
\qquad
N_i^{\mathrm{exc}}
:=
\sum_{t=p_i}^{p_{i+1}-1}(a_t+1)
=\ell_i^{\mathrm{exc}}+G_i^{\mathrm{exc}},
\tag{APS-R5.1}
```

and

```math
R_i^{\mathrm{exc}}
:=
|\mathfrak r_{p_i}^{\mathrm{snap}}|
\in\left(0,\frac D2\right).
```

Then

```math
\boxed{
2^{N_i^{\mathrm{exc}}}R_{i+1}^{\mathrm{exc}}
+3^{\ell_i^{\mathrm{exc}}}R_i^{\mathrm{exc}}
=2D3^{\ell_i^{\mathrm{exc}}-1}.}
\tag{APS-R5.2}
```

Equivalently, with
$x_i^{\mathrm{exc}}:=R_i^{\mathrm{exc}}/D$ and
$\lambda_i^{\mathrm{exc}}:=2^{N_i^{\mathrm{exc}}}/3^{\ell_i^{\mathrm{exc}}}$,

```math
\boxed{
x_i^{\mathrm{exc}}
+\lambda_i^{\mathrm{exc}}x_{i+1}^{\mathrm{exc}}
=\frac23,
\qquad
0<x_i^{\mathrm{exc}}<\frac12,
\qquad
\prod_i\lambda_i^{\mathrm{exc}}=\frac{2^n}{3^u}>1.}
\tag{APS-R5.3}
```

Moreover,

```math
\nu_2(R_i^{\mathrm{exc}})=1,
\qquad
\nu_3(R_i^{\mathrm{exc}})=\ell_{i-1}^{\mathrm{exc}}-1.
\tag{APS-R5.4}
```

Thus

```math
M_i^{\mathrm{exc}}
:=
\frac{R_i^{\mathrm{exc}}}
{2\,3^{\ell_{i-1}^{\mathrm{exc}}-1}}
\in\mathbb Z_{>0},
\qquad
\gcd(M_i^{\mathrm{exc}},6)=1,
\tag{APS-R5.5}
```

and the exact defect-quotient circuit is

```math
\boxed{
2^{\ell_i^{\mathrm{exc}}+G_i^{\mathrm{exc}}}
M_{i+1}^{\mathrm{exc}}
+3^{\ell_{i-1}^{\mathrm{exc}}}M_i^{\mathrm{exc}}
=D.}
\tag{APS-R5.6}
```

It obeys

```math
\sum_i\ell_i^{\mathrm{exc}}=u,
\qquad
\sum_iG_i^{\mathrm{exc}}=z.
\tag{APS-R5.7}
```

### APS-R6. Two-Correction Determinant Split

**Status: Proved for the correction-rank-two branch of APS-R5.**

**Bound Result.** Assume $s=2$. Abbreviate
$N_i:=N_i^{\mathrm{exc}}$ and $\ell_i:=\ell_i^{\mathrm{exc}}$. Then

```math
N_0+N_1=n,
\qquad
\ell_0+\ell_1=u,
```

```math
\boxed{
R_0^{\mathrm{exc}}
=2\,3^{\ell_1-1}(2^{N_0}-3^{\ell_0}),
\qquad
R_1^{\mathrm{exc}}
=2\,3^{\ell_0-1}(2^{N_1}-3^{\ell_1}).}
\tag{APS-R6.1}
```

In particular,

```math
2^{N_0}>3^{\ell_0},
\qquad
2^{N_1}>3^{\ell_1}.
\tag{APS-R6.2}
```

Put

```math
\varepsilon_i:=N_i-\ell_i\log_2 3,
\qquad
\varepsilon:=\varepsilon_{n,u}=n-u\log_2 3.
```

Then $\varepsilon_0,\varepsilon_1>0$,
$\varepsilon_0+\varepsilon_1=\varepsilon$, and

```math
\boxed{
4(2^{\varepsilon_i}-1)
<3(2^\varepsilon-1)
\qquad(i=0,1).}
\tag{APS-R6.3}
```

Equivalently, for

```math
A_{\mathrm{split}}(\varepsilon)
:=
\log_2\left(1+\frac34(2^\varepsilon-1)\right),
```

```math
\boxed{
\varepsilon-A_{\mathrm{split}}(\varepsilon)
<\varepsilon_i
<A_{\mathrm{split}}(\varepsilon).}
\tag{APS-R6.4}
```

### APS-R7. Minimal Top-Peel Pseudocycle

**Status: Proved for every positive exact repayment satisfying the displayed
minimal-height hypothesis.**

**Bound Result.**

Assume $L$ has positive integral repayment
$\mathbf y:=\mathsf A^{-1}\mathbf v\in\mathbb Z_{>0}^u$, has $H>0$, and
is height-minimal on its fixed row:

```math
\nexists\,K\in\operatorname{Legal}(a):
\operatorname{ht}(K)<H,
\quad
\mathsf A^{-1}\mathbf v(K)\in\mathbb Z_{>0}^u.
\tag{APS-R7.1}
```

Let

```math
J:=\{t:L_t=H\},
\qquad
e_t^J:=\mathbf1_J(t),
\qquad
L_t^-:=\min\{L_t,H-1\},
\qquad
v_t^-:=2^{H-1-L_t^-},
```

and import the IA-R3.42 top peel

```math
\mathbf y':=\frac{\mathbf y-\mathbf e^J}{2}\in\mathbb Z_{\ge0}^u,
\qquad
\mathsf A\mathbf y'=\mathbf v^-+\mathbf b^J,
\qquad
b_t^J=e_t^J-2^{a_t}e_{t+1}^J.
\tag{APS-R7.2}
```

Put

```math
\mathbf h^J:=\mathsf A^{-1}\mathbf b^J,
\qquad
\mathbf k^J:=\operatorname{nint}(\mathbf h^J),
\qquad
\mathbf m^-:=\mathbf y'-\mathbf k^J.
```

Then $\mathbf m^-$ is the coordinatewise nearest-integer shadow of
$\boldsymbol\zeta:=\mathsf A^{-1}\mathbf v^-$ and its transfer residual is

```math
\boxed{
\mathbf q^-
:=
\mathsf A\mathbf m^--\mathbf v^-
=
\mathbf b^J-\mathsf A\mathbf k^J
\ne0.}
\tag{APS-R7.3}
```

Consequently,

```math
\boxed{
\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf b^J,\mathbb Z^u)
\ge\frac17.}
\tag{APS-R7.4}
```

If $\mathbf m^-$ is positive and valuation-coherent for $L^-$, then there
is a nonzero alternating
$\boldsymbol\sigma^-\in\{-1,0,1\}^u$ with

```math
\operatorname{supp}\boldsymbol\sigma^-
\subseteq
\{t:L_t\ge H-1\},
\qquad
\boxed{
\mathbf b^J-2\boldsymbol\sigma^-
\in\mathsf A\mathbb Z^u,}
\tag{APS-R7.5}
```

and $\boldsymbol\sigma^-$ satisfies APS-R3--APS-R5 for the peeled bridge.

### APS-R8. Periodic Near-Resonant Green Normal Form

**Status: Proved for every bridge in the common result context.**

Define the rational common-clock response and zero-prefix coordinate by

```math
X_t^{\mathrm{clk},\mathbb Q}(L)
:=2^{U_t-H}\eta_t,
\qquad
\mathfrak p_t(L):=U_t-L_t.
\tag{APS-R8.1}
```

Put

```math
\alpha_{n,u}^{\mathrm{clk}}:=2^{z/u},
\qquad
r_{n,u}^{\mathrm{nr}}
:=\frac{3}{2\alpha_{n,u}^{\mathrm{clk}}}
=2^{-\varepsilon_{n,u}/u}\in(0,1),
\tag{APS-R8.2}
```

Write $\{x\}:=x-\lfloor x\rfloor$ for the fractional part. Put

```math
Y_t^{\mathrm{nr}}(L)
:=(\alpha_{n,u}^{\mathrm{clk}})^{-t}
X_t^{\mathrm{clk},\mathbb Q}(L),
```

and

```math
b_t^{\mathrm{nr}}(L)
:=
2^{-1-z/u-L_t-\{tz/u\}}.
\tag{APS-R8.3}
```

Then $Y_{t+u}^{\mathrm{nr}}=Y_t^{\mathrm{nr}}$ and

```math
\boxed{
Y_{t+1}^{\mathrm{nr}}
-r_{n,u}^{\mathrm{nr}}Y_t^{\mathrm{nr}}
=b_t^{\mathrm{nr}}.}
\tag{APS-R8.4}
```

For

```math
\overline f:=\frac1u\sum_{t=0}^{u-1}f_t,
\qquad
\widehat f(k)
:=\frac1u\sum_{t=0}^{u-1}
f_t e^{-2\pi ikt/u},
```

the constant and nonconstant modes are

```math
\boxed{
\overline{Y^{\mathrm{nr}}}
=
\frac{\overline{b^{\mathrm{nr}}}}
{1-r_{n,u}^{\mathrm{nr}}},}
\tag{APS-R8.5}
```

```math
\boxed{
\widehat{Y^{\mathrm{nr}}}(k)
=
\frac{\widehat{b^{\mathrm{nr}}}(k)}
{e^{2\pi ik/u}-r_{n,u}^{\mathrm{nr}}}
\qquad(1\le k<u).}
\tag{APS-R8.6}
```

The exact integral-repayment condition is

```math
\boxed{
\boldsymbol\eta\in\mathbb Z_{>0}^u
\Longleftrightarrow
(\alpha_{n,u}^{\mathrm{clk}})^tY_t^{\mathrm{nr}}
\in
2^{\mathfrak p_t(L)}(2\mathbb Z+1)
\quad(0\le t<u).}
\tag{APS-R8.7}
```

### APS-R9. Even-Rank Defect-Circuit Integrality Collapse

**Status: Proved for every even-rank abstract APS-R5 composition in the
common result context.**

Let $s\ge2$ be even, and assume

```math
\ell_i\in\mathbb Z_{>0},
\qquad
G_i\in\mathbb Z_{\ge0},
\qquad
\sum_{i=0}^{s-1}\ell_i=u,
\qquad
\sum_{i=0}^{s-1}G_i=z.
\tag{APS-R9.1}
```

Put

```math
A_i:=2^{\ell_i+G_i},
\qquad
B_i:=3^{\ell_{i-1}},
```

and let $\mathsf C_{\ell,G}$ be the cyclic bidiagonal matrix defined by

```math
(\mathsf C_{\ell,G}\mathbf M)_i
:=B_iM_i+A_iM_{i+1}.
```

Then

```math
\boxed{
\det\mathsf C_{\ell,G}
=\prod_iB_i-\prod_iA_i
=3^u-2^n
=-D.}
\tag{APS-R9.2}
```

Consequently the unique rational solution of

```math
\mathsf C_{\ell,G}\mathbf M=D\mathbf1
\tag{APS-R9.3}
```

automatically satisfies

```math
\boxed{
\mathbf M\in\mathbb Z^s,
\qquad
\gcd(M_i,6)=1
\quad(0\le i<s).}
\tag{APS-R9.4}
```

### APS-R10. Closest-Row Localized Valuation-Failure Family

**Status: Proved for every integer $u\ge5$ on the coprime row $z=u-1$.**

**Bound Result.** Put

```math
n:=2u-1,
\qquad
z:=u-1,
\qquad
D:=2^{2u-1}-3^u,
\tag{APS-R10.1}
```

and define the height-two legal bridge

```math
L=(0,0,1,1,2,0,\ldots,0).
\tag{APS-R10.2}
```

Its canonical APS-R1 nearest shadow and residual are

```math
\boxed{
\mathbf m^{\mathrm{snap}}
=(4,8,7,6,5,4,\ldots,4),
\qquad
\mathbf q^{\mathrm{snap}}=\mathbf e_2.}
\tag{APS-R10.3}
```

The target and actual dyadic valuations differ exactly at phases $1$ and
$2$:

```math
\boxed{
\nu_2(m_t^{\mathrm{snap}})-(2-L_t)
=
\begin{cases}
1,&t=1,\\
-1,&t=2,\\
0,&t\notin\{1,2\}.
\end{cases}}
\tag{APS-R10.4}
```

Consequently the cyclic valuation-failure support has constant size two,
while its complementary coherent window and covering radius obey

```math
\boxed{
W_{mathrm{coh}}=u-2,
\qquad
R_{mathrm{fail}}=\left\lfloor\frac{u-1}{2}\right\rfloor.}
\tag{APS-R10.5}
```

#### APS-R10a. Closest-Row Family Fails Both Inverse-Peel Gates

**Status: Proved for the APS-R10 family.**

The unique maximum phase of (APS-R10.2) is $4$, but

```math
g_3(L)=a_3+L_3-L_4=0.
```

Thus $J=\{4\}$ is the only nonempty candidate inverse top set and violates
the inverse-lift entrance condition:

```math
\boxed{
g_3(L)+e_3^J-e_4^J=-1<0.}
\tag{APS-R10a.1}
```

Even without legality, its required residual class is nonzero:

```math
\operatorname{Char}_{a,0}
(\mathbf e_4+2\mathbf q^{\mathrm{snap}})
=272\,3^{u-5}.
\tag{APS-R10a.2}
```

For $u=5$, $D=269\nmid272$. For $u\ge6$,

```math
0<272\,3^{u-5}<D,
```

and therefore

```math
\boxed{
D\nmid
\operatorname{Char}_{a,0}
(\mathbf e_4+2\mathbf q^{\mathrm{snap}}).}
\tag{APS-R10a.3}
```

### APS-R11. Canonical Inverse-Top Snap Collision

**Status: Proved for every legal inverse top lift in the common result
context.**

**Bound Result.**

Let $K$ be a legal bridge of height $H$, put

```math
\mathbf v:=\mathbf v(K),
\qquad
\boldsymbol\eta:=\mathsf A^{-1}\mathbf v,
\qquad
\mathbf m:=\mathbf m^{\mathrm{snap}}(K),
\qquad
\mathbf q:=\mathbf q^{\mathrm{snap}}(K),
```

and let
$\varnothing\ne J\subseteq\{t:K_t=H\}$ with $0\notin J$. Put
$\mathbf e^J:=(\mathbf1_J(t))_t$ and $K^+:=K+\mathbf e^J$. Then

```math
\boxed{
K^+\text{ is legal}
\Longleftrightarrow
g_t(K)+e_t^J-e_{t+1}^J\ge0
\quad(t\in\mathbb Z/u\mathbb Z).}
\tag{APS-R11.1}
```

Assume (APS-R11.1), and define

```math
\mathbf c^{\mathrm{col}}
:=\mathbf e^J+2\mathbf q.
\tag{APS-R11.2}
```

Then the following are equivalent:

```math
\boxed{
\begin{aligned}
&K^+\text{ has positive integral repayment},\\
&\mathbf c^{\mathrm{col}}\in\mathsf A\mathbb Z^u,\\
&D\mid\operatorname{Char}_{a,0}(\mathbf c^{\mathrm{col}}).
\end{aligned}}
\tag{APS-R11.3}
```

Put

```math
b_t^J:=e_t^J-2^{a_t}e_{t+1}^J,
\qquad
\mathbf h^J:=\mathsf A^{-1}\mathbf b^J,
\qquad
\mathbf k^J:=\operatorname{nint}(\mathbf h^J),
```

```math
\mathbf q^{\mathrm{top}}(J)
:=\mathbf b^J-\mathsf A\mathbf k^J.
\tag{APS-R11.4}
```

Then (APS-R11.3) is also equivalent to the exact residual collision

```math
\boxed{
\mathbf q^{\mathrm{snap}}(K)
=\mathbf q^{\mathrm{top}}(J).}
\tag{APS-R11.5}
```

When these conditions hold, define the collision state

```math
\mathbf s^{\mathrm{col}}
:=\mathsf A^{-1}\mathbf c^{\mathrm{col}}
\in\mathbb Z^u.
\tag{APS-R11.6}
```

For

```math
Y_{\mathrm{snap}}(n,u)
:=
1+\frac{2}{3(2^{\varepsilon_{n,u}/u}-1)},
\tag{APS-R11.7}
```

one has

```math
\boxed{
0\le s_t^{\mathrm{col}}<Y_{\mathrm{snap}}(n,u)
<1+\frac{2000}{3}n^{14.3},
\qquad
s_t^{\mathrm{col}}\equiv e_t^J\pmod2.}
\tag{APS-R11.8}
```

In particular,

```math
t\in J
\Longrightarrow
s_t^{\mathrm{col}}\in2\mathbb Z_{\ge0}+1.
\tag{APS-R11.9}
```

If $K^+$ is a positive integral repayment of positive height that is
height-minimal on its fixed row, then

```math
\boxed{
\mathbf q^{\mathrm{snap}}(K)\ne0.}
\tag{APS-R11.10}
```

### APS-R12. Valuation-Defect Transport And Residual Walls

**Status: Proved whenever the APS-R1 nearest shadow is coordinatewise
positive.**

For a legal bridge $K$ of height $H$, put

```math
k_t:=H-K_t,
\qquad
r_t^{\mathrm{snap}}:=\nu_2(m_t^{\mathrm{snap}}),
\qquad
\delta_t^{\mathrm{snap}}:=r_t^{\mathrm{snap}}-k_t.
\tag{APS-R12.1}
```

If $q_t^{\mathrm{snap}}=0$ and
$m_t^{\mathrm{snap}}=2^{r_t^{\mathrm{snap}}}y_t$ with $y_t$ odd, then

```math
\boxed{
\delta_{t+1}^{\mathrm{snap}}
=
\begin{cases}
-(g_t+1),&\delta_t^{\mathrm{snap}}>0,\\
\delta_t^{\mathrm{snap}}-(g_t+1),&\delta_t^{\mathrm{snap}}<0,\\
\nu_2(3y_t+1)-(g_t+1),&\delta_t^{\mathrm{snap}}=0.
\end{cases}}
\tag{APS-R12.2}
```

Thus

```math
\delta_t^{\mathrm{snap}}>0, q_t^{\mathrm{snap}}=0
\Longrightarrow
\delta_{t+1}^{\mathrm{snap}}<0,
\tag{APS-R12.3}
```

```math
\delta_t^{\mathrm{snap}}<0, q_t^{\mathrm{snap}}=0
\Longrightarrow
\delta_{t+1}^{\mathrm{snap}}<\delta_t^{\mathrm{snap}}<0.
\tag{APS-R12.4}
```

On every maximal cyclic interval disjoint from
$\operatorname{supp}\mathbf q^{\mathrm{snap}}$, the nonzero valuation-defect
support is therefore a possibly empty suffix.

If both endpoints are coherent, then

```math
\boxed{
\delta_t^{\mathrm{snap}}=delta_{t+1}^{\mathrm{snap}}=0,
\quad k_t\ge1
\Longrightarrow
q_t^{\mathrm{snap}}=0.}
\tag{APS-R12.5}
```

The residual also obeys

```math
\boxed{
q_t^{\mathrm{snap}}
\equiv
m_t^{\mathrm{snap}}+\mathbf1_{\{K_t=H\}}
\pmod2,}
\tag{APS-R12.6}
```

and

```math
\boxed{
q_t^{\mathrm{snap}}\ne0
\Longrightarrow
\min\{k_t,r_t^{\mathrm{snap}},a_t+1+r_{t+1}^{\mathrm{snap}}\}\le1.}
\tag{APS-R12.7}
```

### APS-R13. Collision-State Dense-Or-Zero Dichotomy

**Status: Proved for every snap collision in APS-R11.**

**Bound Result.**

Put

```math
r_{\mathrm{snap}}
:=|\operatorname{supp}\mathbf q^{\mathrm{snap}}|,
\qquad
B_{\mathrm{snap}}(n,u)
:=\left\lceil\log_2Y_{\mathrm{snap}}(n,u)\right\rceil.
\tag{APS-R13.1}
```

Then

```math
\operatorname{supp}\mathbf c^{\mathrm{col}}
=J\cup\operatorname{supp}\mathbf q^{\mathrm{snap}},
\qquad
-6\le c_t^{\mathrm{col}}\le7.
\tag{APS-R13.2}
```

On every interval $I=[p,p+\ell)$ with
$c_t^{\mathrm{col}}=0$ for $t\in I$,

```math
\boxed{
2^{N_I}s_{p+\ell}^{\mathrm{col}}
=3^\ell s_p^{\mathrm{col}},
\qquad
N_I:=\sum_{t\in I}(a_t+1),}
\tag{APS-R13.3}
```

and therefore

```math
2^{N_I}\mid s_p^{\mathrm{col}},
\qquad
3^\ell\mid s_{p+\ell}^{\mathrm{col}}.
\tag{APS-R13.4}
```

If $s_t^{\mathrm{col}}>0$ for every $t$, then

```math
\boxed{
|J\cup\operatorname{supp}\mathbf q^{\mathrm{snap}}|
\ge
\left\lceil\frac{u}{B_{\mathrm{snap}}(n,u)}\right\rceil.}
\tag{APS-R13.5}
```

If $s_t^{\mathrm{col}}>0$ and $s_{t+1}^{\mathrm{col}}=0$, exactly one of

```math
(s_t^{\mathrm{col}},e_t^J,q_t^{\mathrm{snap}})=(1,1,-2),
\tag{APS-R13.6}
```

```math
a_t=1,
\qquad
(s_t^{\mathrm{col}},e_t^J,q_t^{\mathrm{snap}})=(2,0,-3)
\tag{APS-R13.7}
```

holds. If $s_t^{\mathrm{col}}=0$ and $s_{t+1}^{\mathrm{col}}>0$, exactly one
of

```math
a_t=0:
\quad
(q_t^{\mathrm{snap}},s_{t+1}^{\mathrm{col}})=(1,1)\text{ or }(2,2),
\tag{APS-R13.8}
```

```math
a_t=1:
\quad
(q_t^{\mathrm{snap}},s_{t+1}^{\mathrm{col}})=(2,1)
\tag{APS-R13.9}
```

holds. Consequently every zero component consumes distinct negative-entry
and positive-exit residual phases, so

```math
\boxed{
\#\{\text{zero components of }\mathbf s^{\mathrm{col}}\}
\le\left\lfloor\frac{r_{\mathrm{snap}}}{2}\right\rfloor.}
\tag{APS-R13.10}
```

In particular,

```math
\boxed{
r_{\mathrm{snap}}=1
\Longrightarrow
\mathbf s^{\mathrm{col}}>0,
\qquad
|J|+1
\ge
\left\lceil\frac{u}{B_{\mathrm{snap}}(n,u)}\right\rceil.}
\tag{APS-R13.11}
```

### APS-R14. Predecessor Divisibility And Conditional Ternary Tomography

**Status: Proved for every selected top phase of an APS-R11 snap collision.**

**Bound Result.** Define

```math
B_{\mathrm{snap},3}(n,u)
:=1+\left\lfloor\log_3Y_{\mathrm{snap}}(n,u)\right\rfloor.
\tag{APS-R14.1}
```

Fix $r\in J$. Let $p$ be the preceding phase in the cyclic support of
$\mathbf c^{\mathrm{col}}$, let
$d:=d_{\mathrm{cyc}}(p,r)\in\{1,\ldots,u\}$ be the least positive cyclic
distance, and put

```math
N_{p,r}:=\sum_{t=p}^{r-1}(a_t+1),
```

where the sum follows the cyclic interval $[p,r)$. Then

```math
\boxed{
2^{N_{p,r}}s_r^{\mathrm{col}}
=3^{d-1}\left(3s_p^{\mathrm{col}}+c_p^{\mathrm{col}}\right).}
\tag{APS-R14.2}
```

Consequently

```math
\boxed{
3^{d-1}\mid s_r^{\mathrm{col}},
\qquad
d\le1+\left\lfloor\log_3s_r^{\mathrm{col}}\right\rfloor
\le B_{\mathrm{snap},3}(n,u).}
\tag{APS-R14.3}
```

If $3\nmid c_p^{\mathrm{col}}$, then the predecessor distance is recovered
exactly:

```math
\boxed{
\nu_3(s_r^{\mathrm{col}})=d-1.}
\tag{APS-R14.4}
```

If $3\mid c_p^{\mathrm{col}}$, then instead

```math
\nu_3(s_r^{\mathrm{col}})
=
\begin{cases}
d+\nu_3(s_p^{\mathrm{col}}+1),&c_p^{\mathrm{col}}=3,\\
d+\nu_3(s_p^{\mathrm{col}}+2),&c_p^{\mathrm{col}}=6,\\
d+\nu_3(s_p^{\mathrm{col}}-1),&c_p^{\mathrm{col}}=-3,\\
d+\nu_3(s_p^{\mathrm{col}}-2),&c_p^{\mathrm{col}}=-6,
\end{cases}
\tag{APS-R14.5}
```

with $(c_p^{\mathrm{col}},s_p^{\mathrm{col}})\ne(-3,1),(-6,2)$.

Let $G_J^{>B}$ be the set of cyclic gaps between consecutive phases of $J$
whose lengths exceed $B_{\mathrm{snap},3}(n,u)$. Then

```math
\boxed{
r_{\mathrm{snap}}(K)
\ge |G_J^{>B}|.}
\tag{APS-R14.6}
```

### APS-R15. Parent Snap Collapse Of The Inverse-Top Minimax

**Status: Proved for every legal inverse top lift in APS-R11.**

Let $K^+:=K+\mathbf e^J$ and write

```math
\mathbf v^-:=\mathbf v(K),
\qquad
\mathbf v^+:=\mathbf v(K^+)=2\mathbf v^--\mathbf e^J,
```

```math
\boldsymbol\eta^\pm:=\mathsf A^{-1}\mathbf v^\pm,
\qquad
\mathbf m^\pm:=\operatorname{nint}(\boldsymbol\eta^\pm),
\qquad
\mathbf q^\pm:=\mathsf A\mathbf m^\pm-\mathbf v^\pm.
\tag{APS-R15.1}
```

For $\mathbf c^{\mathrm{col}}$ from APS-R11.2, define

```math
\widehat{\mathbf s}^{\mathrm{col}}
:=\operatorname{nint}
(\mathsf A^{-1}\mathbf c^{\mathrm{col}}),
\qquad
\widehat{\mathbf q}^{\mathrm{col}}
:=\mathsf A\widehat{\mathbf s}^{\mathrm{col}}
-\mathbf c^{\mathrm{col}}.
\tag{APS-R15.2}
```

Then

```math
\boxed{
\mathsf A^{-1}\mathbf c^{\mathrm{col}}
=2\mathbf m^--\boldsymbol\eta^+,
\qquad
\widehat{\mathbf s}^{\mathrm{col}}
=2\mathbf m^--\mathbf m^+,
\qquad
\widehat{\mathbf q}^{\mathrm{col}}=-\mathbf q^+.}
\tag{APS-R15.3}
```

Put

```math
r_t^{\mathrm{near}}(K,J)
:=\operatorname{cent}_D
\operatorname{Char}_{a,t}(\mathbf c^{\mathrm{col}}),
\qquad
\mu(K,J):=
\max_t\frac{|r_t^{\mathrm{near}}(K,J)|}{D}.
\tag{APS-R15.4}
```

The full phase orbit and minimax objective are exactly the negative parent
snap residues and parent nearest-lattice distance:

```math
\boxed{
r_t^{\mathrm{near}}(K,J)
=-\mathfrak r_t^{\mathrm{snap}}(K^+),
\qquad
\mu(K,J)
=\lVert\mathbf m^+-\boldsymbol\eta^+\rVert_\infty
=\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf v(K^+),\mathbb Z^u).}
\tag{APS-R15.5}
```

Consequently,

```math
\boxed{
\mathbf c^{\mathrm{col}}\in\mathsf A\mathbb Z^u
\Longleftrightarrow
\mathbf q^+=0
\Longleftrightarrow
K^+\text{ is integer-admissible}.}
\tag{APS-R15.6}
```

### APS-R16. Cycle-Facing $9/59$ Transfer-Lattice Gap

**Status: Proved for every integer source on a row satisfying
$1/2<z/u<2/3$.**

**Bound Result.** Assume

```math
\frac12<\frac zu<\frac23.
\tag{APS-R16.1}
```

For $\mathbf v\in\mathbb Z^u$, put

```math
\boldsymbol\eta:=\mathsf A^{-1}\mathbf v,
\qquad
\mathbf m:=\operatorname{nint}(\boldsymbol\eta),
\qquad
\boldsymbol\xi:=\mathbf m-\boldsymbol\eta,
\qquad
\mathbf q:=\mathsf A\boldsymbol\xi.
\tag{APS-R16.2}
```

Then

```math
\boxed{
\mathbf v\notin\mathsf A\mathbb Z^u
\Longrightarrow
\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf v,\mathbb Z^u)
=\lVert\boldsymbol\xi\rVert_\infty
\ge\frac9{59}.}
\tag{APS-R16.3}
```

If $\lVert\boldsymbol\xi\rVert_\infty<1/6$, then

```math
\boxed{
a_t=0\Longrightarrow q_t=0,
\qquad
a_t=1\Longrightarrow q_t\in\{-1,0,1\}.}
\tag{APS-R16.4}
```

Every phase with $q_t=\sigma\in\{-1,1\}$ forces

```math
\boxed{
(a_t,a_{t+1},a_{t+2})=(1,1,0),
\qquad
(q_t,q_{t+1},q_{t+2})=(\sigma,0,0).}
\tag{APS-R16.5}
```

#### APS-R16a. Strict Upper-Best $1/6$ Gap

**Status: Proved under APS-R16.1 and the displayed upper-best hypothesis.**

**Bound Result.** Put

```math
\varepsilon_{n,u}:=n-u\log_2 3
```

and assume

```math
\boxed{
\varepsilon_{n,u}
<\lceil\ell\log_2 3\rceil-\ell\log_2 3
\quad(1\le\ell<u).}
\tag{APS-R16a.1}
```

Then

```math
\boxed{
\mathbf v\notin\mathsf A\mathbb Z^u
\Longrightarrow
\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf v,\mathbb Z^u)
\ge\frac16.}
\tag{APS-R16a.2}
```

#### APS-R16b. Transfer-Only $1/6$ Counterexample

**Status: Exact counterexample on a cycle-facing mechanical row; no legal
bridge-source realization claimed.**

For

```math
(u,z,n)=(17,11,28),
\qquad
D=139295293,
```

let $q_3=1$, $q_6=-1$, $q_9=1$, $q_{12}=-1$, with all other $q_t=0$, and

```math
\mathbf r=
(-11359440,-17039160,-12779370,-19169055,
20447032,15335274,23002911,-17571640,-13178730,
-19768095,19997752,14998314,22497471,-17950720,
-13463040,-20194560,-15145920).
\tag{APS-R16b.1}
```

Exact substitution gives

```math
\boxed{
2^{a_t+1}r_{t+1}-3r_t=Dq_t
\quad(t\in\mathbb Z/17\mathbb Z),
\qquad
\frac{\lVert\mathbf r\rVert_\infty}{D}
=\frac{23002911}{139295293}<\frac16.}
\tag{APS-R16b.2}
```

Thus mechanical transfer dynamics alone cannot prove the $1/6$ gap on all
cycle-facing rows.

### APS-R17. Canonical All-Height Residual Tower

**Status: Proved for every positive-height legal bridge in the common result
context.**

For a legal bridge $L$ of height $H$, define, for $0\le h\le H$,

```math
L_t^{[h]}:=\min\{L_t,h\},
\qquad
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
v_t^{[h]}:=2^{h-L_t^{[h]}},
\tag{APS-R17.1}
```

```math
\boldsymbol\eta^{[h]}:=\mathsf A^{-1}\mathbf v^{[h]},
\qquad
\mathbf m^{[h]}:=\operatorname{nint}(\boldsymbol\eta^{[h]}),
```

```math
\mathbf q^{[h]}:=\mathsf A\mathbf m^{[h]}-\mathbf v^{[h]},
\qquad
\boldsymbol\xi^{[h]}:=\mathbf m^{[h]}-\boldsymbol\eta^{[h]}.
\tag{APS-R17.2}
```

For $1\le h\le H$, put

```math
\mathbf s^{[h]}:=2\mathbf m^{[h-1]}-\mathbf m^{[h]}.
\tag{APS-R17.3}
```

Then

```math
\boxed{
\mathbf v^{[h]}=2\mathbf v^{[h-1]}-\mathbf e^{[h]},
\qquad
\mathbf q^{[h]}
=\mathbf e^{[h]}+2\mathbf q^{[h-1]}
-\mathsf A\mathbf s^{[h]}.}
\tag{APS-R17.4}
```

Writing $\operatorname{cent}$ for coordinatewise centering modulo
$\mathbb Z$, the error tower is

```math
\boxed{
\boldsymbol\xi^{[h]}
=\operatorname{cent}
\left(
2\boldsymbol\xi^{[h-1]}
+\mathsf A^{-1}\mathbf e^{[h]}
\right).}
\tag{APS-R17.5}
```

#### APS-R17a. Cycle-Facing First-Hit Separation

**Status: Proved for a fixed-row height-minimal positive integral bridge on
the cycle-facing strip.**

**Bound Result.** If $L$ is positive integral and height-minimal on its fixed
row, and $1/2<z/u<2/3$, then

```math
\boxed{
\mathbf q^{[H]}=0,
\qquad
\mathbf q^{[h]}\ne0,
\qquad
\lVert\boldsymbol\xi^{[h]}\rVert_\infty\ge\frac9{59}
\quad(1\le h<H).}
\tag{APS-R17a.1}
```

### APS-R18. Top Parity Quantizer And Canonical Quantizer Collision

**Status: Proved for every binary mask, with the parent equivalence restricted
to legal inverse top lifts.**

For $\mathbf e\in\{0,1\}^u$, put

```math
\boldsymbol\alpha(\mathbf e):=\mathsf A^{-1}\mathbf e,
\qquad
\Pi_{\mathbf e}(\boldsymbol\alpha)
:=2\operatorname{nint}
\left(\frac{\boldsymbol\alpha+\mathbf e}{2}\right)-\mathbf e,
\tag{APS-R18.1}
```

```math
\mathbf q^{\mathrm{par}}(\mathbf e)
:=
\frac{
\mathsf A\Pi_{\mathbf e}(\mathsf A^{-1}\mathbf e)-\mathbf e
}{2}.
\tag{APS-R18.2}
```

Then $\Pi_{\mathbf e}(\boldsymbol\alpha)$ is the unique coordinatewise
nearest point to $\boldsymbol\alpha$ in
$\mathbf e+2\mathbb Z^u$, and

```math
\boxed{
\mathbf q^{\mathrm{par}}(\mathbf e)\in\mathbb Z^u,
\qquad
\mathsf A^{-1}\mathbf q^{\mathrm{par}}(\mathbf e)
=\frac{
\Pi_{\mathbf e}(\boldsymbol\alpha)-\boldsymbol\alpha
}{2}
\in\left(-\frac12,\frac12\right)^u.}
\tag{APS-R18.3}
```

For a top mask $\mathbf e^J$ from APS-R11,

```math
\boxed{
\mathbf q^{\mathrm{par}}(\mathbf e^J)
=\mathbf q^{\mathrm{top}}(J).}
\tag{APS-R18.4}
```

Consequently, for every legal inverse top lift $(K,J)$,

```math
\boxed{
K+\mathbf e^J\text{ is positive integer-admissible}
\Longleftrightarrow
\mathbf q^{\mathrm{snap}}(K)
=\mathbf q^{\mathrm{par}}(\mathbf e^J).}
\tag{APS-R18.5}
```

When equality holds,

```math
\boxed{
\mathbf s^{\mathrm{col}}
=\Pi_{\mathbf e^J}
(\mathsf A^{-1}\mathbf e^J).}
\tag{APS-R18.6}
```

### APS-R19. Binary Neutral-Mask Syndeticity

**Status: Proved for every nonzero binary source with positive integral Green
response.**

**Bound Result.** Let

```math
\mathbf f\in\{0,1\}^u\setminus\{\mathbf0\},
\qquad
\mathbf x:=\mathsf A^{-1}\mathbf f\in\mathbb Z_{>0}^u,
```

```math
B_{n,u}^{\mathrm{bin}}
:=\lVert\mathsf A^{-1}\mathbf1\rVert_\infty,
\qquad
G_{n,u}^{\mathrm{bin}}
:=\min\left\{
\left\lfloor\log_2B_{n,u}^{\mathrm{bin}}\right\rfloor,
\left\lfloor\log_3B_{n,u}^{\mathrm{bin}}\right\rfloor
\right\}.
\tag{APS-R19.1}
```

Then every cyclic zero run of $\mathbf f$ has length at most
$G_{n,u}^{\mathrm{bin}}$, and

```math
\boxed{
|\operatorname{supp}\mathbf f|
\ge
\left\lceil
\frac{u}{G_{n,u}^{\mathrm{bin}}+1}
\right\rceil.}
\tag{APS-R19.2}
```

### APS-R20. Canonical Parent Obstruction And Unit-Seam Factorization

**Status: Proved for every legal inverse top lift in the common result
context.**

Let $K^+=K+\mathbf e^J$ be a legal inverse top lift and put

```math
\mathbf m:=\mathbf m^{\mathrm{snap}}(K),
\qquad
\mathbf s:=\Pi_{\mathbf e^J}(\mathsf A^{-1}\mathbf e^J),
\qquad
\Delta\mathbf q
:=\mathbf q^{\mathrm{snap}}(K)
-\mathbf q^{\mathrm{par}}(\mathbf e^J),
\tag{APS-R20.1}
```

```math
\mathbf v^+:=2\mathbf v(K)-\mathbf e^J,
\qquad
\mathbf U^\sharp:=2\mathbf m-\mathbf s\in\mathbb Z^u.
\tag{APS-R20.2}
```

Then

```math
\boxed{
\mathsf A\mathbf U^\sharp
=\mathbf v^++2\Delta\mathbf q,
\qquad
2[\Delta\mathbf q]=-[\mathbf v^+]
\ \text{in }\operatorname{coker}\mathsf A.}
\tag{APS-R20.3}
```

Moreover,

```math
\boxed{
\Delta\mathbf q=0
\Longleftrightarrow
[\Delta\mathbf q]=0
\Longleftrightarrow
\mathbf v^+\in\mathsf A\mathbb Z^u
\Longleftrightarrow
K^+\text{ is positive integer-admissible}.}
\tag{APS-R20.4}
```

For any cyclic interval $I=[p,q)$ of length $\ell$ on which
$\Delta q_t=0$, define

```math
N_I:=\sum_{t\in I}(a_t+1),
\qquad
C_t:=\operatorname{Char}_{a,t}(\Delta\mathbf q),
\qquad
S:=I^c=[q,p).
\tag{APS-R20.5}
```

There is a unique $h_I\in\mathbb Z$ such that

```math
\boxed{
C_p=2^{N_I}h_I,
\qquad
C_q=3^\ell h_I,
\qquad
\Theta_S(\Delta\mathbf q)=h_I.}
\tag{APS-R20.6}
```

Thus $|h_I|=1$ is exactly a primitive unit-charge complementary seam.

### APS-R21. Abstract Fixed-Support Primitive Unit-Seam Family

**Status: Proved for the stated abstract mechanical transfer family; no legal
bridge or joint quantizer realization is asserted.**

**Bound Result.** Put $\lambda:=\log_2 3$. Let $u\ge6$ and

```math
n:=\lceil u\lambda\rceil,
\qquad
z:=n-u,
\qquad
\frac12<\frac zu<\frac35,
\tag{APS-R21.1}
```

```math
\log_2\frac{64}{63}
<\varepsilon_{n,u}:=n-u\lambda
<\log_2\frac{28}{27}.
\tag{APS-R21.2}
```

For the rooted mechanical word $a_t$ of the common context, define
$\boldsymbol\delta^\star\in\mathbb Z^u$ by

```math
(\delta_1^\star,\ldots,\delta_5^\star)=(1,-2,1,0,1),
\qquad
\delta_t^\star=0\quad(t\notin\{1,2,3,4,5\}).
\tag{APS-R21.3}
```

Then

```math
\boxed{
\left\lVert\mathsf A^{-1}\boldsymbol\delta^\star\right\rVert_\infty
<\frac12,
\qquad
|\operatorname{supp}\boldsymbol\delta^\star|=4,
\qquad
\operatorname{zrun}_{\mathrm{cyc}}(\boldsymbol\delta^\star)=u-5,
\qquad
\Theta_{[1,6)}(\boldsymbol\delta^\star)=1,}
\tag{APS-R21.4}
```

where $\operatorname{zrun}_{\mathrm{cyc}}$ denotes longest cyclic zero-run
length. There are arbitrarily large $u$ satisfying
APS-R21.1--APS-R21.2:

```math
\boxed{
\forall U\ge1\ \exists u>U
\text{ satisfying APS-R21.1--APS-R21.2}.}
\tag{APS-R21.5}
```

### APS-R22. Maximal-Cokernel-Order Of The Unit-Seam Mismatch

**Status: Proved for the $(u,z)=(17,10)$ lift-$59469$ unit-seam pair from
APS-R20's compute support; local repair is a finite certificate.**

#### APS-R22.1. Generator status of the mismatch class

For the exact legal inverse-top pair $(K,J)$ with $(u,z)=(17,10)$ and
$\Delta\mathbf q=(0,\ldots,0,1,-2,1,0,1,0)$ from APS-R20, let
$I=[16,11)$ be the twelve-phase zero-mismatch corridor with
$(\ell_I,N_I)=(12,19)$.

From APS-R20.6, $h_I=1$, so

```math
C_{\mathrm{in}}
:=C_{16}
=2^{N_I}h_I
=2^{19}.
```

Since $D=2^{27}-3^{17}$ is odd,

```math
\gcd(2^{19},D)=1.
```

The additive order of $[\Delta\mathbf q]$ in
$\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z$ is

```math
\boxed{
\operatorname{ord}[\Delta\mathbf q]
=\frac{D}{\gcd(C_{\mathrm{in}},D)}
=D.
}
\tag{APS-R22.1}
```

Because $2[\Delta\mathbf q]=-[\mathbf v^+]$ (APS-R20.3) and $D$ is odd, the
candidate parent obstruction $[\mathbf v^+]$ also generates
$\operatorname{coker}\mathsf A$:

```math
\boxed{
\operatorname{ord}[\mathbf v^+]=D.
}
\tag{APS-R22.2}
```

In particular, $[\Delta\mathbf q]$ does not vanish modulo any nontrivial
divisor of $D$. No proper-divisor projection, common-factor extraction, or
projected-zero descent reduces the obstruction.

#### APS-R22.3. Local seam repair

On the seam phases $S=[11,16)$ with
$(a_S,\Delta q_S)=((1,0,1,0,1),(1,-2,1,0,1))$,
the open correction equation

```math
\mathsf A_S\mathbf y=-2\Delta\mathbf q_S
```

has the exact integer solution

```math
\mathbf y=(-138,-104,-154,-116,-174,-131).
\tag{APS-R22.3}
```

The corresponding corrected pseudo-parent states on phases $11,\ldots,16$ are

```math
\boxed{
(257,193,290,218,328,247),
}
\tag{APS-R22.4}
```

which are strictly positive and satisfy the exact unperturbed parent equations
on the complete seam.

### APS-R23. Coupled Parent-Depth And Seam-Order Normal Form

**Status: Proved for every nonzero legal parent bridge and its canonical
top-clipped child in the common result context.**

#### APS-R23.1. Parent-depth coordinates and forced top coupling

Let $L$ be a nonzero legal bridge of height $H\ge1$. Define its typed parent
depth path by

```math
r_t^{\mathrm{dep}}(L):=H-L_t.
\tag{APS-R23.1}
```

Then legal bridges of height $H$ are in bijection with integral paths
$\mathbf r^{\mathrm{dep}}=(r_t^{\mathrm{dep}})_{t=0}^u$ satisfying

```math
\boxed{
r_0^{\mathrm{dep}}=r_u^{\mathrm{dep}}=H,
\quad
0\le r_t^{\mathrm{dep}}\le H,
\quad
\min_{0\le t<u}r_t^{\mathrm{dep}}=0,
\quad
a_t+r_{t+1}^{\mathrm{dep}}-r_t^{\mathrm{dep}}\ge0.}
\tag{APS-R23.2}
```

The inverse is $L_t=H-r_t^{\mathrm{dep}}$, and the legal gaps are exactly

```math
g_t(L)=a_t+r_{t+1}^{\mathrm{dep}}-r_t^{\mathrm{dep}}.
\tag{APS-R23.3}
```

Put

```math
e_t^J:=\mathbf1_{\{r_t^{\mathrm{dep}}=0\}},
\qquad
K_t:=L_t-e_t^J=\min\{L_t,H-1\}.
```

Then $K$ is a legal bridge of height $H-1$, $L=K+\mathbf e^J$ is its legal
inverse top lift, and both the mask and the child source depth are forced by
the single parent-depth path:

```math
\boxed{
e_t^J=\mathbf1_{\{r_t^{\mathrm{dep}}=0\}},
\qquad
d_t^{\mathrm{clip}}
:=(H-1)-K_t
=(r_t^{\mathrm{dep}}-1)_+.}
\tag{APS-R23.4}
```

Consequently,

```math
\boxed{
v_t(K)=2^{d_t^{\mathrm{clip}}},
\qquad
v_t^+:=2v_t(K)-e_t^J=2^{r_t^{\mathrm{dep}}}=v_t(L).}
\tag{APS-R23.5}
```

#### APS-R23.2. Exact coupled pseudo-parent equation

For the canonical child $K$ and forced mask $\mathbf e^J$ above, retain the
APS-R20 definitions

```math
\Delta\mathbf q
:=\mathbf q^{\mathrm{snap}}(K)
-\mathbf q^{\mathrm{par}}(\mathbf e^J),
\qquad
\mathbf U^\sharp
:=2\mathbf m^{\mathrm{snap}}(K)
-\Pi_{\mathbf e^J}(\mathsf A^{-1}\mathbf e^J).
```

Then

```math
\boxed{
\mathsf A\mathbf U^\sharp
=2^{\mathbf r^{\mathrm{dep}}}+2\Delta\mathbf q,
\qquad
\Delta\mathbf q=0
\Longleftrightarrow
L\text{ is positive integer-admissible}.}
\tag{APS-R23.6}
```

Here $2^{\mathbf r^{\mathrm{dep}}}$ is coordinatewise. Thus the snap decoder,
the parity decoder, and the inverse-top mask are coupled functions of one
legal parent-depth path; they are not independently selectable data.

#### APS-R23.3. General seam-charge order and exact closure

**Bound Result.**

Let $I=[p,q)$ be any cyclic interval on which $\Delta q_t=0$, and let $h_I$
be the integral seam charge from APS-R20.6. Then

```math
\boxed{
\operatorname{ord}_{\operatorname{coker}\mathsf A}
 [\Delta\mathbf q]
=\frac{D}{\gcd(D,h_I)},
\qquad
\operatorname{ord}_{\operatorname{coker}\mathsf A}
 [\mathbf v(L)]
=\frac{D}{\gcd(D,h_I)}.}
\tag{APS-R23.7}
```

In particular,

```math
\boxed{
h_I=0
\Longleftrightarrow
\Delta\mathbf q=0
\Longleftrightarrow
L\text{ is positive integer-admissible},
\qquad
|h_I|=1
\Longrightarrow
\operatorname{ord}[\Delta\mathbf q]=D.}
\tag{APS-R23.8}
```

### APS-R24. Zero-Corridor Seam--Resonance Lower Bounds

**Status: Proved for every zero-mismatch corridor of a canonical coupled
parent in the common result context.**

**Bound Result.** Let $I=[p,q)$ be a cyclic zero-mismatch corridor and retain
$N_I$, $h_I$, and $S=I^c$ from APS-R20. Define

```math
\ell_I:=|I|,
\qquad
\ell_S:=|S|=u-\ell_I,
\qquad
N_S:=\sum_{t\in S}(a_t+1)=n-N_I.
```

Then

```math
\boxed{
|h_I|
<
\min\left\{
2^{N_S}\left(1-2^{-\varepsilon_{n,u}}\right),
3^{\ell_S}\left(2^{\varepsilon_{n,u}}-1\right)
\right\}.}
\tag{APS-R24.1}
```

For $h_I\ne0$, equivalently,

```math
\boxed{
N_S>
\log_2|h_I|
-\log_2\left(1-2^{-\varepsilon_{n,u}}\right),
}
\tag{APS-R24.2}
```

```math
\boxed{
\ell_S>
\log_3|h_I|
-\log_3\left(2^{\varepsilon_{n,u}}-1\right).
}
\tag{APS-R24.3}
```

Consequently, along any sequence of nonzero seams with
$\varepsilon_{n,u}\to0^+$,

```math
\boxed{
N_S>
\log_2\frac1{\varepsilon_{n,u}}
-\log_2(\log 2)+O(\varepsilon_{n,u}),
\qquad
\ell_S>
\log_3\frac1{\varepsilon_{n,u}}
-\log_3(\log 2)+O(\varepsilon_{n,u}).
}
\tag{APS-R24.4}
```

In particular, a nonzero seam with bounded $\ell_S$ cannot persist while
$\varepsilon_{n,u}\to0^+$.

## 6C. Sparse Zero-Avoidance And Multiscale First-Hit Constraints

This theorem layer records the exact sparse-support barrier, target-specific
Fourier formulation, conditional cancellation mechanism, and residual-tower
compatibility statements. It selects no research priority: all stated open
interfaces remain unavailable as premises.

Let $u,z\in\mathbb Z_{>0}$, put $n=u+z$, assume

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D:=2^n-3^u>1,
```

and let $a=(a_t)_{t\in\mathbb Z/u\mathbb Z}$ be the canonical lower
mechanical increment word. Write

```math
\mathcal L_{u,z}:=\operatorname{Legal}(a),
\qquad
N_{u,z}:=|\mathcal L_{u,z}|=\frac1n\binom nu.
```

For a declared obstruction map
$\chi:\mathcal L_{u,z}\to\mathbb Z/D\mathbb Z$, define its normalized
pushforward measure and unnormalized Fourier sum by

```math
\mu_\chi(r)
:=\frac1{N_{u,z}}\#\{L\in\mathcal L_{u,z}:\chi(L)=r\},
```

```math
\widehat\mu_\chi(k)
:=\sum_{r\bmod D}\mu_\chi(r)e^{2\pi i kr/D},
\qquad
Z_\chi(k):=N_{u,z}\widehat\mu_\chi(k).
```

The map $\chi$ may be any exact full obstruction presentation whose target
class is explicitly declared. In cycle-facing applications the bridge,
Brox/Knight, flat-core, and rooted-loss presentations are used only through
their proved equivalences and exact affine target translation.

### Imported Foundations

1. `CTF-R13c` and `SDP-R18a` prove
   $N_{u,z}=n^{-1}\binom nu$ on the coprime legal-profile domain and give its
   rational-Catalan entropy asymptotics.
2. Imported `CC-R11` gives
   $10^{-3}n^{-13.3}2^n<D<2^n$ on every positive row.
3. `APS-R17` gives the canonical truncation tower and its exact residual and
   centered-error recurrences.
4. `APS-R23` gives the canonical parent-depth coordinate
   $r_t^{\mathrm{dep}}(L)=H-L_t$ and forces the nested top data from one legal
   parent.

### SZA-R1. Sparse-Support Total-Variation And Fourier-Energy Barrier

**Status: Proved for every map $\chi$ in the common result context.**

**Bound Result.** Let $U_D$ be uniform probability measure on
$\mathbb Z/D\mathbb Z$ and put
$s_\chi:=|\operatorname{supp}\mu_\chi|$. Then

```math
\boxed{
\|\mu_\chi-U_D\|_{\mathrm{TV}}
\ge1-\frac{s_\chi}{D}
\ge1-\frac{N_{u,z}}D.}
\tag{SZA-R1.1}
```

With the Fourier normalization in the common context,

```math
\boxed{
\sum_{k\bmod D}|\widehat\mu_\chi(k)|^2
=D\sum_{r\bmod D}\mu_\chi(r)^2
\ge\frac D{s_\chi}
\ge\frac D{N_{u,z}},}
\tag{SZA-R1.2}
```

and hence

```math
\boxed{
\sum_{k=1}^{D-1}|\widehat\mu_\chi(k)|^2
\ge\frac D{N_{u,z}}-1.}
\tag{SZA-R1.3}
```

For any coprime positive-row sequence with
$u/n\to\theta_*:=1/\log_2 3$,

```math
\boxed{
\frac{N_{u,z}}D
=2^{-c_*n+o(n)},
\qquad
\frac D{N_{u,z}}
=2^{c_*n+o(n)},
\qquad
c_*:=1-\operatorname{Ent}_2(\theta_*)
=0.0500444728116696\ldots.}
\tag{SZA-R1.4}
```

If additionally $|u-\theta_*n|=O(1)$, both $o(n)$ terms in SZA-R1.4 may be
replaced by $O(\log n)$.

### SZA-R2. Exact Target Fourier Inversion And Twisted Legal Transfer

**Status: Proved for every declared target class and every phase-local
obstruction presentation below.**

For $r_*\in\mathbb Z/D\mathbb Z$, put

```math
N_\chi(r_*):=
\#\{L\in\mathcal L_{u,z}:\chi(L)=r_*\}.
```

Then character orthogonality gives

```math
\boxed{
N_\chi(r_*)
=\frac1D\sum_{k=0}^{D-1}
e^{-2\pi i kr_*/D}Z_\chi(k).}
\tag{SZA-R2.1}
```

Assume moreover that

```math
\chi(L)
\equiv\chi_0+\sum_{t=0}^{u-1}\phi_t(L_t)pmod D
\tag{SZA-R2.2}
```

for declared functions
$\phi_t:\{0,\ldots,z\}\to\mathbb Z/D\mathbb Z$. For
$x,y\in\{0,\ldots,z\}$ define

```math
T_t(k)_{x,y}
:=
\mathbf1_{\{0\le y\le x+a_t\}}
\exp\left(\frac{2\pi i k\phi_t(x)}D\right).
\tag{SZA-R2.3}
```

Then

```math
\boxed{
Z_\chi(k)
=e^{2\pi i k\chi_0/D}
\left(T_0(k)T_1(k)\cdots T_{u-1}(k)\right)_{0,0}.}
\tag{SZA-R2.4}
```

In the rooted-loss presentation one may take

```math
\phi_t(x)
\equiv\omega_t(1-2^{-x})\pmod D,
\tag{SZA-R2.5}
```

where $2^{-x}$ is the inverse power modulo the odd integer $D$ and the
constant affine translation is absorbed into $\chi_0,r_*$. Thus the twisted
transfer matrices have dimension $z+1=O(n)$ rather than $D$.

### SZA-R3. Boolean-Cube Fourier Cancellation

**Status: Proved for every additive Boolean cube contained in a legal
obstruction fiber domain.**

**Bound Result.**

Suppose $I_0$ and cells $c_1,\ldots,c_m$ satisfy

```math
I_\sigma:=I_0\cup\{c_j:\sigma_j=1\}\in\mathcal L_{u,z}
\qquad
(\sigma\in\{0,1\}^m),
```

and

```math
\chi(I_\sigma)
\equiv\chi(I_0)+\sum_{j=1}^m\sigma_jw_j\pmod D.
```

Then

```math
\boxed{
Z_{\mathrm{cube}}(k)
=e^{2\pi i k\chi(I_0)/D}
\prod_{j=1}^m\left(1+e^{2\pi i kw_j/D}\right),}
\tag{SZA-R3.1}
```

```math
\boxed{
|Z_{\mathrm{cube}}(k)|
=2^m\prod_{j=1}^m
\left|\cos\left(\pi\frac{kw_j}{D}\right)\right|.}
\tag{SZA-R3.2}
```

There is an absolute $c_0>0$ such that, with $\|x\|_{\mathbb R/\mathbb Z}$
denoting distance to the nearest integer,

```math
\boxed{
|Z_{\mathrm{cube}}(k)|
\le2^m\exp\left(
-c_0\sum_{j=1}^m
\left\|\frac{kw_j}{D}\right\|_{\mathbb R/\mathbb Z}^2
\right).}
\tag{SZA-R3.3}
```

### SZA-R4. Backward Residual-Tower Exact-Overlap Expansion

**Status: Proved for every canonical APS-R17 truncation tower.**

Retain $L^{[h]}$, $\mathbf e^{[h]}$, $\mathbf q^{[h]}$,
$\boldsymbol\xi^{[h]}$, and $\mathbf s^{[h]}$ from APS-R17, and put

```math
\boldsymbol\alpha^{[h]}:=\mathsf A^{-1}\mathbf e^{[h]}.
```

For $1\le h\le H$,

```math
\boxed{
\boldsymbol\xi^{[h-1]}
=\frac12\left(
\boldsymbol\xi^{[h]}
-\boldsymbol\alpha^{[h]}
+\mathbf s^{[h]}
\right).}
\tag{SZA-R4.1}
```

If $\mathbf q^{[H]}=0$, equivalently $\boldsymbol\xi^{[H]}=0$, then

```math
\boxed{
\boldsymbol\xi^{[0]}
=\sum_{h=1}^H2^{-h}
\left(\mathbf s^{[h]}-\boldsymbol\alpha^{[h]}\right).}
\tag{SZA-R4.2}
```

The masks are nested,

```math
\mathbf e^{[H]}\le\mathbf e^{[H-1]}
\le\cdots\le\mathbf e^{[1]},
\tag{SZA-R4.3}
```

so backward branches form a graph-directed affine system with common
contraction ratio $1/2$ and with admissible edges restricted by legal nested
masks and canonical rounding branches.

### SZA-R5. Multiscale Dyadic Suffix Code

**Status: Proved for every canonical tower with terminal residual
$\mathbf q^{[H]}=0$.**

For $1\le k\le H$, define

```math
\mathbf S_k^{\mathrm{tow}}
:=\sum_{j=0}^{k-1}2^j\mathbf s^{[H-j]}.
\tag{SZA-R5.1}
```

Then

```math
\boxed{
2^k\mathbf q^{[H-k]}
+\sum_{j=0}^{k-1}2^j\mathbf e^{[H-j]}
=\mathsf A\mathbf S_k^{\mathrm{tow}}.}
\tag{SZA-R5.2}
```

Let $r_t^{\mathrm{dep}}(L)=H-L_t$ and define

```math
E_{k,t}^{\mathrm{tow}}(\mathbf r^{\mathrm{dep}})
:=
\begin{cases}
0,&r_t^{\mathrm{dep}}\ge k,\\
2^k-2^{r_t^{\mathrm{dep}}},&r_t^{\mathrm{dep}}<k.
\end{cases}
\tag{SZA-R5.3}
```

Then

```math
\boxed{
2^k\mathbf q^{[H-k]}
+\mathbf E_k^{\mathrm{tow}}(\mathbf r^{\mathrm{dep}})
=\mathsf A\mathbf S_k^{\mathrm{tow}},}
\tag{SZA-R5.4}
```

and, because $D=\det\mathsf A$ is odd,

```math
\boxed{
\mathbf S_k^{\mathrm{tow}}
\equiv
\mathsf A^{-1}
\mathbf E_k^{\mathrm{tow}}(\mathbf r^{\mathrm{dep}})
\pmod{2^k}.}
\tag{SZA-R5.5}
```

The suffix codes obey the exact compatibility recurrence

```math
\boxed{
\mathbf S_{k+1}^{\mathrm{tow}}
=\mathbf S_k^{\mathrm{tow}}
+2^k\mathbf s^{[H-k]}.}
\tag{SZA-R5.6}
```

## 7. Unresolved Theoretical Interfaces

None of the following may be used as a premise.

### 7.1 Exact Target Cancellation

$[\mathrm O]$ For the cycle-facing obstruction map and target $r_*$,
SZA-R2 gives

```math
N_\chi(r_*)
=\frac1D\sum_{k=0}^{D-1}e^{-2\pi i kr_*/D}Z_\chi(k).
```

It remains to prove

```math
\boxed{N_\chi(r_*)=0.}
\tag{IA-SP11-O1}
```

SZA-R1 forbids deriving this from uniform mixing. No theorem supplies enough
legal independent toggles or another phase-entropy source to make SZA-R3
effective on the full legal language, and no theorem classifies every large
$|Z_\chi(k)|$ by a short ordered $2$--$3$ resonance.

### 7.2 Residual-Collision And Tower Nonintersection

$[\mathrm O]$ APS-R11 and APS-R20 reduce parent closure to the direct
collision-exclusion interface `APS-C4`,

```math
\boxed{
\mathbf e^J+2\mathbf q^{\mathrm{snap}}(K)
\notin\mathsf A\mathbb Z^u
}
\tag{IA-SP11-O2}
```

for every cycle-facing nonintegral legal bridge $K$ and nonempty legal inverse
top lift $J$. Equivalently, the terminal condition
$\mathbf q^{[H]}=0$ must be excluded from every nontrivial legal first-hit
tower. SZA-R4--SZA-R5 impose exact real affine branches and one compatible
dyadic suffix class at every scale, but no theorem excludes their simultaneous
compatibility with the legal-mask recurrence and the required ternary or
proper-window reconstruction data.

### 7.3 Structured Exceptional Reduction

$[\mathrm O]$ No proved implication has the form

```math
\boxed{
\text{large twisted coefficient or exact/near tower overlap}
\Longrightarrow
\begin{cases}
\text{proper zero subsum or shorter reduction},\\
\text{typed irreducible seam/resonance certificate}.
\end{cases}}
\tag{IA-SP11-O3}
```

APS-C1--APS-C3 are unproved candidate mechanisms inside this interface:
incompatible window reconstructions, exclusion of alternating top-debt
circuits, or extraction of a proper closed correction component. APS-R24 is
only a necessary lower bound on a surviving nonzero seam.

### 7.4 Alternative Exact-Carry Closure

$[\mathrm O]$ The retained OAC route reduces all-row positive closure to

```math
\boxed{\mathrm{ER}\land\mathrm{MCC},}
\tag{IA-SP11-O4}
```

where ER excludes every cycle-facing decoded no-wrap ideal and MCC forces or
excludes a proper exact carry from every exposed decoded ideal. Neither clause
is proved uniformly. In particular,

```math
S_+(I)-s_{+,\min}^{\mathrm{bot}}(I)\ge D
\nRightarrow
\exists F\subsetneq I:\ S_+(F)\in D\mathbb Z_{>0},
```

and GES-R3--GES-R6 do not convert integral crossing flux or pseudo-orbit
departure into a legal contained neutral child or permanent separation.

### 7.5 Noncoprime And Signed Closure

$[\mathrm O]$ On a noncoprime sheet it remains to prove

```math
\boxed{
\exists\,\varnothing\ne F\subsetneq I_d^{\mathrm{sh}}(L):
\chi_D(\mathcal G_F^{\mathrm{sh}})=0,
}
\tag{IA-SP11-O5}
```

or exclude every least-period full-$D$ zero sheet ideal without such a path.
Reduced-core vanishing modulo $D_{\mathrm{red}}$ is insufficient. General-rank
prime-power and nonsplit cyclotomic cancellation also remain open; the
positive sparse-language conclusions do not supply the separate negative
all-rank atomic classification.

## 8. Closed, False, Or Insufficient Routes

Each disposition is limited to its displayed scope.

1. $[\mathrm N]$ **Independent congruence stacking.** On coprime rows, Brox,
   Knight, bridge-character, and complement congruences are unit-multiple
   presentations of one obstruction.

2. $[\mathrm N]$ **Sign-neutral or rank-forced descent.** The positive-height
   $-17$ atom forbids unconditional signed cap descent; high rank or positive
   area does not force a proper neutral filter; and cap descent satisfies

   ```math
   \delta(L')=\delta(L)+b_h(L)\ge\delta(L).
   ```

3. $[\mathrm N]$ **Arithmetic equality determines legal geometry.** Equality
   of cokernel classes does not determine cone sign, and an arithmetic zero,
   circuit, common factor, or Graver element need not be a legal upper filter.

4. $[\mathrm N]$ **Universal loss or rational-repayment bounds.** Legal
   nonadmissible singleton families have normalized loss tending to zero, and
   positive rational repayment does not imply the strict span--pin budget.
   Admissible integral repayment remains a distinct hypothesis.

5. $[\mathrm N]$ **No-wrap, first crossing, or defect dynamics closes the
   carry route.** No-wrap does not imply exclusion; a bracket

   ```math
   D\le S_+(F)<\frac r{r-1}D
   ```

   does not imply divisibility by $D$; OAC-R16 assumes rather than creates a
   higher exact carry; and integral envelope flux or pseudo-orbit departure
   does not imply containment, neutral flux, or permanent nonrejoining.

6. $[\mathrm N]$ **Scalar or independent-CRT sheet closure.** Reduced-core
   zero modulo $D_{\mathrm{red}}$ does not imply full-$D$ sheet zero, generally

   ```math
   \gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
   =\gcd(D_{\mathrm{red}},d)>1,
   ```

   a proper sheet period reduces to a shorter proper-power base word, and
   endpoint-zero sheet conclusions do not transfer to charged first
   crossings.

7. $[\mathrm N]$ **Finite or quotient evidence gives uniform closure.** A
   finite null panel is not an all-row theorem, and proper-quotient zero data
   do not control full-modulus rank or positive integral repayment.

8. $[\mathrm N]$ **Maximal seam order or local seam repair closes the parent.**
   APS-R22--APS-R23 give

   ```math
   \operatorname{ord}([\Delta\mathbf q])
   =\frac D{\gcd(D,h_I)},
   ```

   so unit charge may generate the entire obstruction group while the global
   mismatch remains nonzero. Positive local seam phases and full cokernel
   order therefore do not imply exact parent closure.

9. $[\mathrm N]$ **Abstract fixed-support seams imply a legal asymptotic
   family.** APS-R21 constructs abstract centered unit seams, not coupled legal
   parents. Moreover APS-R24 excludes persistence of a nonzero seam with
   bounded active complement $\ell_S$ as $\varepsilon_{n,u}\to0^+$.

10. $[\mathrm N]$ **Uniform mixing or aggregate Fourier decay.** SZA-R1 gives

    ```math
    \|\mu_\chi-U_D\|_{\mathrm{TV}}\ge1-\frac{N_{u,z}}D,
    \qquad
    \sum_{k=1}^{D-1}|\widehat\mu_\chi(k)|^2
    \ge\frac D{N_{u,z}}-1.
    ```

    Thus ordinary equidistribution and simultaneous smallness of all
    nontrivial coefficients are unavailable on the sparse legal language.

11. $[\mathrm N]$ **Conditional cancellation supplies its own legal cubes.**
    SZA-R3 bounds a declared additive Boolean cube but proves neither its
    existence nor sufficient dimension in the cycle-facing legal domain.

12. $[\mathrm N]$ **Random sparse occupancy or finite spectral behavior is
    deterministic zero avoidance.** Such models calibrate finite data only;
    they do not prove that the exact closure target is absent.

## 9. Finite And Empirical Retention

Only direction-shaping promoted finite statements not absorbed by a uniform
theorem are retained.

### 9.1. APS Coupled-Seam Constraints

$[\mathrm E]$ **APS-E1 — coupled seam-charge spectrum.**

**Result Statement.** The exhaustive exact census domain is

```math
\mathcal R_1
:=\{(5,3),(8,5),(11,7),(13,8),(14,9),(17,10),(17,11)\}.
```

```math
N_{\mathrm{lift}}(\mathcal R_1)=1{,}126{,}477,
\qquad
N_{|h_I|=1}(\mathcal R_1)=42,
\qquad
N_{\mathrm{distinct\ active\ word}}(\mathcal R_1)=42,
```

```math
(u,z)=(17,11):
\quad
N_{\mathrm{lift}}=766{,}934,
\quad
N_{\mathrm{full\ order}}=765{,}117,
\quad
N_{|h_I|=1}=0,
\quad
\min|h_I|=7.
\tag{APS-E1}
```

The named
$\boldsymbol\delta^\star$ witness is unique only within its signed-rotation
template, not among coupled unit-charge seams. This is a finite exhaustive
constraint on the stated rows, not an unbounded family, an asymptotic charge
floor, or a primitive-seam classification.

$[\mathrm E]$ **APS-E2 — one-cell mismatch-jump spectrum.**

**Result Statement.** On the stored parent vertices from the first five
APS-E1 rows, join legal parents $L,L'$ when their profiles differ by one cell
and put

```math
\Delta_{\mathrm{edge}}
:=\Delta\mathbf q(L')-\Delta\mathbf q(L).
```

The exhaustive graph satisfies

```math
N_V=47{,}089,
\qquad
N_E=215{,}110,
\qquad
\operatorname{range}|\operatorname{supp}\Delta_{\mathrm{edge}}|
=
\begin{cases}
0\text{--}5,&(u,z)=(5,3),\\
4\text{--}8,&(u,z)=(8,5),\\
2\text{--}11,&(u,z)=(11,7),\\
2\text{--}13,&(u,z)=(13,8),\\
1\text{--}14,&(u,z)=(14,9).
\end{cases}
\tag{APS-E2}
```

One $(5,3)$ edge had zero mismatch jump, one $(14,9)$
edge had support one, and full-support jumps were abundant. Thus the mismatch
map is neither edge-injective nor uniformly local on this finite domain. This
does not exclude a richer degree invariant, a different topology, or a
row-uniform theorem outside the five enumerated rows.

### 9.2. Earlier Finite Constraints

- $[\mathrm{CAP}]$ **NDC-R10c — signed calibration through $n=20$.** For
  primitive negative necklaces,

  ```math
  1\le n\le20
  \Longrightarrow
  \{\text{integer cycles}\}=\{-1,-5,-17\}.
  \tag{NDC-R10c}
  ```

  No claim is made for $n>20$.

- $[\mathrm E]$ **CTF-E16 — proper-divisor cap failure.** On $(n,u)=(12,7)$,
  $D=1909=23\cdot83$, the legal bridge

  ```math
  (L_0,\ldots,L_u)=(0,0,1,2,0,0,1,0)
  ```

  satisfies

  ```math
  \operatorname{Char}_a(\mathbf v(L))\equiv0\pmod{23},
  \qquad
  \forall\,0\le k<H:\quad
  \operatorname{Char}_a(\operatorname{Cap}_k(L))\not\equiv0\pmod{23}.
  \tag{CTF-E16}
  ```

  Thus proper-divisor cap descent is false; full-$D$ cap descent is not
  refuted.

- $[\mathrm E]$ **SDN-E1 — reduced/full sheet separation.** On the promoted
  six-row capped domain of $72{,}674$ normalized legal bridges,

  ```math
  \#\left\{L:
  \operatorname{Core}_{\mathrm{desc}}^{(d)}(L;\gamma_0)=0\pmod{D_{\mathrm{red}}}
  \right\}=2665,
  ```

  ```math
  \#\left\{L:
  \chi_D(\mathcal V_L^{[H]})=0\pmod D
  \right\}=0.
  \tag{SDN-E1}
  ```

  This calibrates cofactor loss; it is not an all-row exclusion.

No routine census, raw probe count, trajectory calibration, or finite null
search is promoted into the packet.

## 10. Interpretation Boundary

The packet is accurate only with the following distinctions preserved:

- use the definitions in Section 2 and the displayed hypotheses of each
  result;
- cite the named results rather than importing proof narrative;
- $e=0$ full-zero and $e>0$ charged fibers share the order-ideal calculus
  but not all cofactor conclusions;
- use scalar coprime weights only on coprime ideals and retain typed sheet
  data on $d>1$;
- keep sign-uniform descent closure separate from the positive Green cone;
- a filter path formula linearizes a chosen filter; it does not prove filter
  existence;
- no-wrap localization, first-crossing bracketing, defect walks, envelope
  flux, and pseudo-orbit departure are not closure by themselves;
- reduced-core zero modulo $D_{\mathrm{red}}$ is not full-$D$ sheet zero;
- cyclotomic sheet factors are not independent integral CRT conditions
  without comaximality;
- cap deletion is not rank-lowering;
- computation enters only through the displayed finite scope or an explicit
  closure-directing certificate; and
- every unproved implication remains $[\mathrm O]$ even when all observed
  finite cases support it.
