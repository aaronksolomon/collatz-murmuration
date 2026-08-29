# Integer Admissibility - Modular Packet 14 Working Draft

Status: adopted modular Packet-14 working surface; not the canonical Packet
14 body, not current, not frozen, and not approved for handoff.

This working draft reorganizes Packet 13.4, the post-13.4 delta, and later
reviewed result layers by theory workspace before final trimming.

Reader-facing rule:

```math
\text{compact disposition}
\Longrightarrow
(\text{domain},\text{ typed objects},\text{ exact claim},\text{ nonclaim}).
\tag{MW14.0}
```

## 1. General Setup

### 1.1 Row, determinant, and cycle target

Throughout the positive primitive core,

```math
0<z<u,\qquad n=u+z,\qquad \gcd(u,z)=1,\qquad
D=2^n-3^u>1.
\tag{MW14.1}
```

A rooted binary word $w=w_0\cdots w_{n-1}$ of length $n$ and weight $u$
has endpoint numerator

```math
\rho(w)=\sum_{j:w_j=1}2^j3^{\#\{i>j:w_i=1\}}.
\tag{MW14.2}
```

The integer-cycle condition in the positive row is the distinguished
full-determinant zero fiber

```math
\exists w\text{ primitive, legal}:\quad
D\mid\rho(w),\qquad x=\rho(w)/D\in\mathbb Z_{>0}.
\tag{MW14.3}
```

Equivalently, in the affine odd-state recurrence,

```math
2^nx-3^ux=\rho(w).
\tag{MW14.4}
```

The packet state is therefore organized around exact models of the same
zero fiber, not around independent target problems.

### 1.2 Common legal surface and canonical zero set

The mechanical increment word is

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
0\le t\le u,
\qquad
a_t:=U_{t+1}-U_t,
\quad0\le t<u,
\tag{MW14.5}
```

Bridge indices are cyclic modulo $u$, with the displayed representatives
$0,\ldots,u-1$.

A legal bridge/profile is an integer vector
$L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ satisfying

```math
L_t\ge0,\qquad L_0=0,\qquad L_{t+1}\le L_t+a_t.
\tag{MW14.6}
```

Let $\mathcal L_{u,z}$ be the finite set of bridges satisfying (MW14.6).

Let

```math
\Gamma_{u,z}:=\langle u,z\rangle,
\qquad
P_{u,z}:=\mathbb Z_{\ge0}\setminus\Gamma_{u,z},
\qquad
\mathcal J_{u,z}:=J(P_{u,z}),
\tag{MW14.6a}
```

where $x\preceq_\Gamma y$ means $y-x\in\Gamma_{u,z}$ and $J(P_{u,z})$
is the order-ideal lattice. A normalized $\Gamma_{u,z}$-semimodule is a set
$\Delta\subseteq\mathbb Z_{\ge0}$ with $0\in\Delta$ and
$\Delta+\Gamma_{u,z}\subseteq\Delta$. The imported legal-language theorem
is the three-way bijection

```math
\mathcal L_{u,z}
\longleftrightarrow
\mathcal J_{u,z}
\longleftrightarrow
\left\{
\Delta\subseteq\mathbb Z_{\ge0}:
0\in\Delta,\ \Delta+\Gamma_{u,z}\subseteq\Delta
\right\},
\qquad
I(L)=\mathbb Z_{\ge0}\setminus\Delta_L.
\tag{MW14.6d}
```

Every gap has unique canonical Frobenius coordinates

```math
\mathcal T_{u,z}
:=\{(a,b)\in\mathbb Z_{>0}^2:
a<z,\ b<u,\ au+bz<uz\},
\qquad
\Phi(a,b):=uz-au-bz.
\tag{MW14.6b}
```

For $g=\Phi(a,b)\in P_{u,z}$ define the normalized positive cell mass and
its additive extension by

```math
s_+(g):=\frac{2^{u+a-b}3^b}{24}
=2^{u+a-b-3}3^{b-1}\in\mathbb Z_{>0},
\qquad
S_+(A):=\sum_{g\in A}s_+(g)
\quad(A\subseteq P_{u,z}).
\tag{MW14.6c}
```

The bridge determines the zero-gap word and its rooted binary word by

```math
g_t(L):=a_t+L_t-L_{t+1},
\qquad
\delta(L):=\#\{t:g_t(L)>0\},
\qquad
w(L):=(1\,0^{g_0(L)})\cdots(1\,0^{g_{u-1}(L)}).
\tag{MW14.7}
```

The common-clock zero-prefix coordinate is

```math
\mathfrak p_t(L):=\sum_{s=0}^{t-1}g_s(L).
\tag{MW14.7a}
```

A positive coprime row has a canonical legal section
$\mathcal L_{u,z}$ of rooted necklaces. The canonical endpoint residue and
zero predicate are

```math
\operatorname{EndRes}_D(L):=[\rho(w(L))]_D,
\qquad
\operatorname{Zero}_D(L)
:=\mathbf1_{\{\operatorname{EndRes}_D(L)=0\}}.
\tag{MW14.8}
```

For any modulus $M>1$ in scope, set $A\subseteq\mathcal L_{u,z}$, and legal
ideal $I=I(L)$, use

```math
\operatorname{EndRes}_M(L):=[\rho(w(L))]_M,
\qquad
\operatorname{EndRes}_M(A)
:=\{\operatorname{EndRes}_M(L):L\in A\},
\qquad
\operatorname{EndRes}_M(I):=\operatorname{EndRes}_M(L).
\tag{MW14.8a}
```

The canonical zero set is

```math
\mathcal Z_{u,z}
:=\{L\in\mathcal L_{u,z}:\operatorname{EndRes}_D(L)=0\}.
\tag{MW14.9}
```

Its canonical zero-word presentation and ideal notation are

```math
\operatorname{CanZero}_{u,z}(D)
:=\{w(L):L\in\mathcal Z_{u,z}\},
\qquad
I_W:=I(L)\quad(W=w(L)).
\tag{MW14.9a}
```

For an ordered pair of distinct canonical zero words, define the one-sided
exchange components and their nonempty subset-mass spectrum by

```math
\begin{aligned}
\operatorname{ExComp}(W\mid V)
&:=\pi_0\!\left(
\operatorname{Hasse}_{\mathrm{und}}(I_W\setminus I_V)
\right),\\
\operatorname{ExSubMass}_D(W\mid V)
&:=\left\{
\left[\sum_{C\in\mathscr F}S_+(C)\right]_D:
\varnothing\ne\mathscr F
\subseteq\operatorname{ExComp}(W\mid V)
\right\},
\qquad
W,V\in\operatorname{CanZero}_{u,z}(D),\quad W\ne V.
\end{aligned}
\tag{MW14.9b}
```

Here $\operatorname{Hasse}_{\mathrm{und}}$ is the underlying undirected
Hasse graph and $\pi_0$ is its set of connected components. The subset-mass
spectrum is indexed by component subfamilies, so repeated residue values are
retained.

The central open positive statement is

```math
\boxed{\mathcal Z_{u,z}=\varnothing.}
\tag{MW14.10}
```

Rooted zero multiplicity and canonical zero multiplicity are distinct:
rotation preserves $\operatorname{EndRes}_D=0$, while canonicalization
collapses one primitive necklace to one legal ideal.

### 1.3 Common endpoint models

For $L\in\mathcal L_{u,z}$, put $w:=w(L)$. Define

```math
r_i(w):=\#\{j>i:w_j=1\},
\qquad
\operatorname{Num}_w(X)
:=\sum_{\substack{0\le i<n\\w_i=1}}
X^i(X+1)^{r_i(w)},
\qquad
\operatorname{Det}_{n,u}(X):=X^n-(X+1)^u.
\tag{MW14.10a}
```

Then

```math
\operatorname{Num}_w(2)=\rho(w),
\qquad
\operatorname{Det}_{n,u}(2)=D.
\tag{MW14.10b}
```

The rooted target cofactor and rational carry are

```math
\operatorname{Cof}_D(w):=\frac D{\gcd(D,\rho(w))},
\qquad
\operatorname{Car}^{\mathbb Q}_w(X)
:=
\frac{
\operatorname{Num}_w(X)
-\dfrac{\rho(w)}D\operatorname{Det}_{n,u}(X)
}{2-X}.
\tag{MW14.10c}
```

The maintained state uses the following exact presentations of the same
condition for this associated pair $(L,w(L))$:

```math
D\mid\rho(w)
\iff \operatorname{EndRes}_D(L)=0
\iff \operatorname{Cof}_D(w)=1
\iff \operatorname{Car}^{\mathbb Q}_w\in\mathbb Z[X].
\tag{MW14.11}
```

For ideal and mass coordinates, the positive endpoint difference is

```math
w_{\mathrm{mech}}:=w(0),
\qquad
\rho_{\mathrm{mech}}:=\rho(w_{\mathrm{mech}}),
\tag{MW14.11a}
```

and

```math
\rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L)).
\tag{MW14.12}
```

For an ordinary finite cell set $A\subseteq P_{u,z}$, define its
unnormalized positive mass by $W_+(A):=24S_+(A)$.

**Imported proved (`SDN-R3a`).** Separately, on a positive noncoprime row let
$d:=\gcd(n,u)>1$, $n=dn_0$, $u=du_0$, and $z=dz_0$. For a sheet cell
$(t,h)$, where $0\le t<u$ and $1\le h\le L_t$, define its weight below;
for a finite sheet-cell set $F$, define the two additive masses by

```math
\operatorname{wt}_{+}^{\mathrm{sh}}(t,h)
:=2^{t+U_t-h+1}3^{u-t},
\qquad
W_+^{\mathrm{sh}}(F)
:=\sum_{(t,h)\in F}
\operatorname{wt}_{+}^{\mathrm{sh}}(t,h),
\qquad
S_+^{\mathrm{sh}}(F):=\frac{W_+^{\mathrm{sh}}(F)}{24}.
\tag{MW14.13a}
```

Every nonempty sheet-gap cell weight is divisible by $24$, so the normalized
sheet mass is integral. Thus the ordinary and sheet normalizations are

```math
W_+(A)=24S_+(A),
\qquad
W_+^{\mathrm{sh}}(F)=24S_+^{\mathrm{sh}}(F).
\tag{MW14.13}
```

Because $\gcd(D,24)=1$, full-$D$ divisibility is unchanged by either
normalization.

**Imported proved (`EIS-R22` and `EIS-R23b`).** Put

```math
d_2(D):=n-\log_2D,
\qquad
\operatorname{CritDepth}(D):=n+u-\log_2D=u+d_2(D),
\tag{MW14.13b}
```

and, for a length-$k$, weight-$A$ prefix $p$, define
$\operatorname{pdepth}(p):=k+A$. For a rooted word $w$, let $p_*(w)$ be
its first prefix with
$\operatorname{pdepth}(p_*(w))\ge\operatorname{CritDepth}(D)$ and set

```math
\sigma_*(w):=\operatorname{pdepth}(p_*(w)),
\qquad
k_*(w):=|p_*(w)|,
\qquad
\operatorname{ctype}_D(w):=(\sigma_*(w),k_*(w)).
\tag{MW14.13c}
```

Fix a critical type $\vartheta=(\sigma,k)$ and put

```math
A:=\sigma-k,
\qquad
N:=n-k,
\qquad
U:=u-A.
\tag{MW14.13d}
```

If $w=ps$ is a target word with
$\operatorname{ctype}_D(w)=\vartheta$, $|p|=k$, $|p|_1=A$, $|s|=N$,
$|s|_1=U$, and $x:=\rho(w)/D\in\mathbb Z_{>0}$, then

```math
x\equiv-3^{-A}\rho(p)\pmod{2^k},
\qquad
x\equiv2^{k-n}\rho(s)\pmod{3^U},
\tag{MW14.14}
```

Separately, boundary jets use exact prefix and suffix coordinates. For
$1\le b\le n$, let $P_b(W):=W[0:b]$. For $1\le c\le u$, let
$j_c(W)$ be the position of the first one in the suffix containing exactly
the final $c$ one-bits and put $V_c(W):=W[j_c(W):n]$. Define

```math
\operatorname{PrefState}_b(P)
:=[-3^{-|P|_1}\rho(P)]_{2^b},
\qquad
\operatorname{SufState}_c(V)
:=[2^{-|V|}\rho(V)]_{3^c}.
\tag{MW14.14a}
```

Let $\operatorname{JetState}_{b,c}(P,V)\in[0,2^b3^c)$ be the unique CRT
representative satisfying

```math
\operatorname{JetState}_{b,c}(P,V)
\equiv\operatorname{PrefState}_b(P)\pmod{2^b},
\qquad
\operatorname{JetState}_{b,c}(P,V)
\equiv\operatorname{SufState}_c(V)\pmod{3^c}.
\tag{MW14.14b}
```

These are reconstruction or necessary-state theorems unless an independent
result proves the reconstructed state cannot occur.

### 1.4 Common carrier and reconstruction vocabulary

A carrier is any explicitly defined map

```math
K:\mathcal L_{u,z}\longrightarrow\mathcal K.
\tag{MW14.C1}
```

A domain $\Omega\subseteq\mathcal L_{u,z}$ is zero-complete when

```math
\mathcal Z_{u,z}\subseteq\Omega.
\tag{MW14.C2}
```

For a carrier $K$ defined on the full legal language, the domain is
$K$-saturated when it is a union of complete carrier fibers:

```math
K^{-1}(K(\Omega))=\Omega.
\tag{MW14.C2a}
```

An unqualified carrier-saturated domain below is saturated under the carrier
that declares its membership.

For a carrier $K:\Omega\to\mathcal Q$, its carrier image is $K(\Omega)$,
and its fiber at $q\in K(\Omega)$ is

```math
\operatorname{Fib}_K(q):=\{L\in\Omega:K(L)=q\}.
\tag{MW14.C2b}
```

It is zero-reconstructive if each carrier fiber contains at most one zero:

```math
\forall q\in K(\Omega),\qquad
|\operatorname{Fib}_K(q)\cap\mathcal Z_{u,z}|\le1.
\tag{MW14.C3}
```

Thus reconstruction is not exclusion:

```math
|\operatorname{Fib}_K(q)\cap\mathcal Z_{u,z}|\le1
\not\Longrightarrow
\operatorname{Fib}_K(q)\cap\mathcal Z_{u,z}=\varnothing.
\tag{MW14.C4}
```

An exclusion theorem for a carrier must supply a predicate
$\operatorname{Reject}_K(q)$ such that

```math
\operatorname{Reject}_K(q)
\Longrightarrow
\operatorname{Fib}_K(q)\cap\mathcal Z_{u,z}=\varnothing
\tag{MW14.C5}
```

and must prove rejection for every zero-relevant carrier value
$q\in K(\Omega)$ in a zero-complete domain.

Specialized carriers and their authorized saturation domains are defined in
their owning modules before their reconstruction or exclusion claims.

### 1.5 Sign, gcd, and scope boundary

The positive primitive branch is not the whole Collatz problem. The reusable
state keeps these branches separate:

```math
D>0,\ \gcd(n,u)=1
\quad\text{is the active zero-fiber branch;}
\tag{MW14.C6}
```

```math
D<0
\quad\text{lacks the positive-mass order used by positive descent;}
\tag{MW14.C7}
```

```math
\gcd(n,u)>1
\quad\text{has reduced-row vanishing only as a necessary condition.}
\tag{MW14.C8}
```

More explicitly, if $d=\gcd(n,u)>1$, $n=dn_0$, $u=du_0$, and

```math
D_{\mathrm{red}}=2^{n_0}-3^{u_0},
\qquad
D=D_{\mathrm{red}}D_{\mathrm{cof}},
\tag{MW14.C9}
```

then reduced-row obstruction is only necessary:

```math
D\mid\rho(w)
\Longrightarrow
D_{\mathrm{red}}\mid\rho(w),
\qquad
D_{\mathrm{red}}\mid\rho(w)\not\Longrightarrow D\mid\rho(w).
\tag{MW14.C10}
```

Least-period noncoprime closure therefore requires a full determinant
condition on the sheeted object, not only reduced-row vanishing:

```math
D\mid S_+^{\mathrm{sh}}(F)
\quad\text{is the faithful positive sheet-neutrality condition.}
\tag{MW14.C11}
```

No theorem in this working draft silently transfers a positive primitive
result to the signed or noncoprime sheet.

## 2. Workspace Modules

### 2.1 Canonical and inherited core module

This module carries theorem material used across later workspaces and not
naturally owned by one of the recent packet-14 sources.

**Imported proved (`IA-R1.0`).** Let $m\ge1$, let
$A_i\in2^{\mathbb Z_{\ge0}}$ and $B_i\in3^{\mathbb Z_{\ge0}}$, and let the
cyclic integer matrix $C$ act by

```math
(C\mathbf x)_i=A_ix_{i+1}-B_ix_i,
\qquad
A_i,B_i\text{ indexed by }i\in\mathbb Z/m\mathbb Z,
\qquad
A:=\prod_iA_i\ne B:=\prod_iB_i.
\tag{MW14.15a}
```

Then

```math
\det C=(-1)^{m-1}(A-B),
\qquad
\operatorname{SNF}(C)
=\operatorname{diag}(1,\ldots,1,|A-B|).
\tag{MW14.15b}
```

For the Collatz transfer circuit $A=2^n$ and $B=3^u$, so the cyclic
obstruction group is the single determinant group

```math
G_{u,z}\cong\mathbb Z/D\mathbb Z.
\tag{MW14.15}
```

Consequently every additive fixed-row invariant vanishing on the transfer
image factors through one cyclic class; there is no second independent
additive fixed-row obstruction.

**Imported proved (`CTF-R13c`, `SDP-R18a`).** The bijective models in
(MW14.6d) form a finite distributive lattice, and

```math
|\mathcal L_{u,z}|=\frac1n\binom nu,
\qquad
N_\delta(u,z)
:=\#\{L\in\mathcal L_{u,z}:\delta(L)=\delta\}
=\frac1\delta
\binom{u-1}{\delta-1}
\binom{z-1}{\delta-1}.
\tag{MW14.15c}
```

Here $1\le\delta\le\min(u,z)$; outside that range
$N_\delta(u,z)=0$. These formulas identify the exact finite legal object;
they are algebraic structure, not a search prescription.

**Imported proved coarea structure.** Let $t(r)$ be the unique phase with
$[t(r)z]_u=r$ and put

```math
L_r^{\mathrm K}:=L_{t(r)},
\qquad
H:=\max_tL_t,
\qquad
J_h:=\{r\in\mathbb Z/u\mathbb Z:L_r^{\mathrm K}\ge h\},
\tag{MW14.15d}
```

```math
|\partial_zJ|
:=\sum_{r\bmod u}
|\mathbf1_J(r)-\mathbf1_J(r-z)|,
\qquad
\operatorname{rise}(L)
:=\sum_t(L_{t+1}-L_t)_+.
\tag{MW14.15e}
```

Every nonzero legal bridge satisfies

```math
\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)\le2z,
\qquad
H\le\operatorname{rise}(L)\le z.
\tag{MW14.15f}
```

For hypothetical coprime positive cycles with $u\to\infty$, the retained
structural complexity bound is

```math
\operatorname{plat}_{\mathrm K}(L)
:=1+\#\{1\le r<u:L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\},
\qquad
\operatorname{plat}_{\mathrm K}(L)
\ge(\sqrt{\log_2 3}-o(1))\sqrt u.
\tag{MW14.15g}
```

In the coprime bridge domain, a hypothetical nontrivial positive cycle also
obeys the support floors

```math
\sigma(L)\ge1867,
\qquad
b_{\min}(I(L)):=|\operatorname{Min}_{\Gamma}(I(L))|\ge934.
\tag{MW14.15h}
```

The larger historical row-size decimals are certificate-level context and
are not repeated here. The singleton exclusion remains as the exact
all-positive-row finite-family theorem: if $e_p$ is the unit bridge vector,

```math
L=e_p\in\mathcal L_{u,z}
\Longrightarrow
D\nmid\rho(w(L)).
\tag{MW14.15i}
```

This excludes only legal singleton bridges, not arbitrary low-support or
low-height profiles.

The common zero-fiber theorem says that legal, mass, endpoint, carry,
residual, and canonical-necklace presentations all address the same
distinguished fiber:

```math
L\in\mathcal Z_{u,z}
\Longleftrightarrow
D\mid\rho(w(L))
\Longleftrightarrow
\rho(w(L))=xD\text{ for some }x\in\mathbb Z_{>0}.
\tag{MW14.16}
```

The inherited actual-orbit backbone remains active:

```math
\text{actual cycle}
\Longrightarrow
\text{legal zero }L\in\mathcal Z_{u,z}
\text{ satisfying the inherited orbit-spacing and first-hit constraints.}
\tag{MW14.17}
```

Finite singleton all-positive row exclusions and exact low-rank exclusions
remain active only at their certified scope.

### 2.2 Endpoint Image Tractability module (`EIS`)

**Active role.** `EIS` supplies endpoint, legal-Pascal, carry, rooted-ball,
and target-statistic structure; target-blind and fixed-modulus statements
are retained only as limitations.

**Imported proved (`EIS-R1`).** For a rooted length-$n$, weight-$u$ word
$w$, let $w^{(j)}$ be the rotation after its length-$j$ prefix and put
$k_j:=|w[0:j]|_1$. Define

```math
N_{\rho,D}^{\mathrm{root}}(r)
:=\#\{w\in\{0,1\}^n:|w|_1=u,\ \rho(w)\equiv r\pmod D\}.
\tag{MW14.18a}
```

The canonical-root relation and zero-count identity are

```math
\rho(w^{(j)})\equiv3^{k_j}2^{-j}\rho(w)\pmod D,
\qquad
N_{\rho,D}^{\mathrm{root}}(0)=n|\mathcal Z_{u,z}|.
\tag{MW14.18}
```

Let $\alpha_D\in(\mathbb Z/D\mathbb Z)^\times$ be the inverse canonical
Knight unit, characterized by

```math
\alpha_D^u=2^{-1},
\qquad
\alpha_D^z=2\,3^{-1},
\qquad
\alpha_D^n=3^{-1}.
\tag{MW14.EIS0a}
```

For every divisor $M>1$ of $D$, let $\alpha_M$ be its reduction modulo
$M$ and define

```math
\kappa_M:=24(\alpha_M-1)2^{-n}
\in(\mathbb Z/M\mathbb Z)^\times,
\qquad
\operatorname{Tgt}_{S_+}(M):=-\kappa_M^{-1}.
\tag{MW14.EIS0b}
```

**Imported proved (`EIS-R6`).** The flat-core endpoint coordinate is

```math
E_M(I)
:=1+(\alpha_M-1)\sum_{g\in I}\alpha_M^g
=1+\kappa_MS_+(I)
\quad\text{in }\mathbb Z/M\mathbb Z.
\tag{MW14.19}
```

It is a distinct presentation of the full-$D$ zero fiber, not a declaration
that $E_M(I(L))$ equals the raw rooted residue
$\operatorname{EndRes}_M(L)$:

```math
E_D(I(L))=0
\iff \operatorname{EndRes}_D(L)=0,
\qquad
E_M(I)=0
\iff S_+(I)\equiv\operatorname{Tgt}_{S_+}(M)\pmod M.
\tag{MW14.19a}
```

The integer mass, rather than its residue modulo $M$, is injective on a
fixed row:

```math
\rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L)),
\qquad
I\ne J\Longrightarrow S_+(I)\ne S_+(J).
\tag{MW14.19b}
```

Accordingly, a collision in the flat-core endpoint has a unique nonzero
integer wrap:

```math
I\ne J,\ E_D(I)=E_D(J)
\Longrightarrow
S_+(I)-S_+(J)=mD
\quad\text{for a unique }m\in\mathbb Z\setminus\{0\}.
\tag{MW14.19c}
```

**Imported proved (`EIS-R4c`).** Small determinant divisors are saturated
in the flat-core endpoint coordinate:

```math
M\mid D,\qquad1<M\le z
\Longrightarrow
\{E_M(I):I\in\mathcal J_{u,z}\}=\mathbb Z/M\mathbb Z.
\tag{MW14.20}
```

This is conditional on $M\mid D$ and does not assert that every row has a
small determinant divisor. Fixed small-modulus saturation, collision
moments, entropy, support size, and Fourier magnitudes do not decide the
distinguished full-$D$ zero fiber.

**Imported proved (`EIS-R9`).** For a nonempty legal ideal $I$, define

```math
S_I(Y):=\sum_{g\in I}Y^g,
\qquad
A_I(Y):=Y^nS_I(Y)-\sum_{j=0}^{z-1}Y^j.
\tag{MW14.21a}
```

Then the anchored polynomial detects exactly the flat-core target:

```math
E_D(I)=0\iff A_I(\alpha_D)=0\pmod D.
\tag{MW14.21}
```

**Imported proved (`EIS-R26`--`EIS-R26b`).** For every rooted length-$n$,
weight-$u$ word $w$, define

```math
\operatorname{CarKer}_{n,u}(X)
:=\frac{D-\operatorname{Det}_{n,u}(X)}{2-X},
\qquad
\operatorname{NumDD}_w(X)
:=\frac{\operatorname{Num}_w(X)-\rho(w)}{2-X}.
\tag{MW14.22a}
```

These satisfy

```math
\operatorname{CarKer}_{n,u}\in\mathbb Z_{>0}[X],
\qquad
\operatorname{NumDD}_w\in\mathbb Z[X],
\qquad
[X^{n-1}]\operatorname{CarKer}_{n,u}=1.
\tag{MW14.22b}
```

For $F\in\mathbb Q[X]$, let
$\operatorname{den}(F):=\min\{c\in\mathbb Z_{>0}:cF\in\mathbb Z[X]\}$.
The rational carry torsor is exact:

```math
\operatorname{Car}^{\mathbb Q}_w
=\operatorname{NumDD}_w
+\frac{\rho(w)}D\operatorname{CarKer}_{n,u}
\in\mathbb Q_{>0}[X],
\qquad
\operatorname{den}(\operatorname{Car}^{\mathbb Q}_w)
=\frac D{\gcd(D,\rho(w))}.
\tag{MW14.22}
```

**Imported proved (`EIS-R27a`).** Fix distinct rooted words $w^+,w^-$ in
one full-$D$ residue fiber and orient them so that
$q:=(\rho(w^+)-\rho(w^-))/D\in\mathbb Z_{>0}$. Then

```math
\begin{aligned}
C_\Delta
&:=\operatorname{Car}^{\mathbb Q}_{w^+}
-\operatorname{Car}^{\mathbb Q}_{w^-}
=q\operatorname{CarKer}_{n,u}
+\operatorname{NumDD}_{w^+}-\operatorname{NumDD}_{w^-}
\in\mathbb Z[X],\\
C_\Delta^\circ
&:=C_\Delta-q\operatorname{CarKer}_{n,u}
=\operatorname{NumDD}_{w^+}-\operatorname{NumDD}_{w^-}.
\end{aligned}
\tag{MW14.23}
```

Pair-carry data alone erase the common affine carry coset and cannot decide
its integrality. Retaining either absolute words, their residue, or one
individual rational carry restores the discarded anchor.

**Imported proved (`EIS-R31`--`EIS-R33`).** Assume additionally $z>1$ and
put

```math
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor,
\qquad
\operatorname{Span}^{\mathrm{leg}}_{u,z}
:=X^{k_{\mathrm{leg}}}(X+1)
\mathbb Z[X]_{\le n-k_{\mathrm{leg}}-2}.
\tag{MW14.24}
```

For $F\in\mathbb Z[X]_{\le n-1}$,

```math
F\in\operatorname{Span}^{\mathrm{leg}}_{u,z}
\Longleftrightarrow
\left([X^i]F=0\ (i<k_{\mathrm{leg}}),\ F(-1)=0\right).
\tag{MW14.24a}
```

The span is saturated and has the integral direct-sum complement displayed
below. Its rank and free-quotient presentation remain available in
`EIS-R31`, but are not needed separately in this packet.

The denominator-cleared raw carry is a universal signed obstruction:

```math
\widehat{\operatorname{Car}}_w
:=\operatorname{Cof}_D(w)\operatorname{Car}^{\mathbb Q}_w
\in\mathbb Z_{>0}[X],
\qquad
\widehat{\operatorname{Car}}_w
\notin\operatorname{Span}^{\mathrm{leg}}_{u,z}.
\tag{MW14.24c}
```

For $F\in\mathbb Z[X]_{\le n-1}$, set

```math
\operatorname{Low}_{<k_{\mathrm{leg}}}(F)
:=\sum_{j=0}^{k_{\mathrm{leg}}-1}[X^j]F\,X^j,
\qquad
F_{\ge k_{\mathrm{leg}}}
:=F-\operatorname{Low}_{<k_{\mathrm{leg}}}(F),
\tag{MW14.24d}
```

and define

```math
\operatorname{Proj}^{\mathrm{leg}}_{u,z}(F)
:=F_{\ge k_{\mathrm{leg}}}
-(-1)^{k_{\mathrm{leg}}}
F_{\ge k_{\mathrm{leg}}}(-1)X^{k_{\mathrm{leg}}}.
\tag{MW14.24e}
```

This is the $\mathbb Z$-linear idempotent projection in the exact splitting

```math
\mathbb Z[X]_{\le n-1}
=\operatorname{Span}^{\mathrm{leg}}_{u,z}
\oplus\left(
\mathbb Z[X]_{<k_{\mathrm{leg}}}
\oplus\mathbb ZX^{k_{\mathrm{leg}}}
\right).
\tag{MW14.24f}
```

These signed results do not produce nonnegative coefficients, $0/1$
incidence, an ideal or filter, containment, neutrality, decoding, or a
rerooting-compatible positive legal object.

**Imported proved (`EIS-R34`--`EIS-R34d`).** Fix any rooted binary word $w$
of length $n$ and weight $u$. For $R\in\mathbb Z_{\ge0}$ with
$R\le(D-1)/2$, let $\operatorname{cent}_D(y)$ be the unique representative
of $y\in\mathbb Z/D\mathbb Z$ in $(-D/2,D/2]$ and put

```math
\operatorname{Ball}_D(R)
:=\{y\in\mathbb Z/D\mathbb Z:
|\operatorname{cent}_D(y)|\le R\}.
\tag{MW14.25}
```

Let $w^{(j)}$ be the cyclic rotation of $w$ after its length-$j$ prefix,
set $\rho_j(w):=\rho(w^{(j)})$ and $k_j:=|w[0:j]|_1$, and define

```math
\operatorname{RotMul}_j(w):=3^{k_j}2^{-j}
\in(\mathbb Z/D\mathbb Z)^\times,
\qquad
\rho_j(w)\equiv\operatorname{RotMul}_j(w)\rho_0(w)\pmod D.
\tag{MW14.25a}
```

The covariant rooted-ball hit kernel is

```math
\operatorname{HitKer}_{w,R}(y)
:=\sum_{j=0}^{n-1}
\mathbf1_{\operatorname{Ball}_D(R)}
(\operatorname{RotMul}_j(w)y).
\tag{MW14.25b}
```

For every target $\zeta\in\mathbb Z/D\mathbb Z$,

```math
\sum_{j=0}^{n-1}
\mathbf1_{\operatorname{Ball}_D(R)}
\left(\rho_j(w)-\operatorname{RotMul}_j(w)\zeta\right)
=\operatorname{HitKer}_{w,R}(\rho_0(w)-\zeta).
\tag{MW14.25c}
```

For roots $j,k$, let the oriented cyclic arc from $j$ to $k$ have length
$\ell$ and contain $v$ one-bits. Its exact overlap is

```math
\begin{aligned}
\operatorname{ArcOv}_{\ell,v}(R)
&:=\left|
\operatorname{Ball}_D(R)
\cap(3^v2^{-\ell})^{-1}\operatorname{Ball}_D(R)
\right|\\
&=\#\{(x,y)\in[-R,R]^2:
3^vx\equiv2^\ell y\pmod D\}.
\end{aligned}
\tag{MW14.25d}
```

The no-wrap implication is exactly

```math
(3^v+2^\ell)R<D
\Longrightarrow
\operatorname{ArcOv}_{\ell,v}(R)
=2\left\lfloor
\frac R{\max(2^\ell,3^v)}
\right\rfloor+1.
\tag{MW14.25e}
```

For $0\le j<k<n$, let $(\ell_{jk},v_{jk})$ be the oriented cyclic arc type
from $j$ to $k$. The exact target-average pair count is

```math
\frac1D\sum_{\zeta\bmod D}
\binom{\operatorname{HitKer}_{w,R}(\rho_0(w)-\zeta)}2
=\frac1D\sum_{0\le j<k<n}
\operatorname{ArcOv}_{\ell_{jk},v_{jk}}(R).
\tag{MW14.25g}
```

Define the complete rooted neighborhood

```math
\operatorname{RootNbr}_w(R)
:=\bigcup_{j=0}^{n-1}
\operatorname{RotMul}_j(w)^{-1}\operatorname{Ball}_D(R).
\tag{MW14.25h}
```

The target-centered self- and pair-incidence residuals are

```math
\begin{aligned}
\operatorname{SelfRes}_{w,\zeta}(R)
&:=\mathbf1_{\{\rho_0(w)-\zeta\in\operatorname{RootNbr}_w(R)\}}
-\frac{|\operatorname{RootNbr}_w(R)|}{D},\\
\operatorname{PairRes}_{w,\zeta}(R)
&:=\binom{\operatorname{HitKer}_{w,R}(\rho_0(w)-\zeta)}2
-\frac1D\sum_{0\le j<k<n}
\operatorname{ArcOv}_{\ell_{jk},v_{jk}}(R).
\end{aligned}
\tag{MW14.25i}
```

Their exact centering identities are

```math
\sum_{\zeta\bmod D}\operatorname{SelfRes}_{w,\zeta}(R)=0,
\qquad
\sum_{\zeta\bmod D}\operatorname{PairRes}_{w,\zeta}(R)=0.
\tag{MW14.25j}
```

Thus raw covariant pair overlap is determined only in target average by the
cyclic arc census. The theorem does not assert that the distinguished target
$\zeta=0$ has a nonzero residual or is excluded. Pointwise behavior may still
depend on wrapped equations
$3^vx-2^\ell y=mD$ with $m\in\mathbb Z\setminus\{0\}$.

**Inactive or compacted EIS boundaries.**

```math
\{\text{target-blind statistics},\text{ fixed-}M\text{ mixing},
\text{ pair carries},\text{ signed membership},\text{ raw arc averages}\}
\not\Longrightarrow
\mathcal Z_{u,z}=\varnothing.
\tag{MW14.EIS0}
```

### 2.3 Cross-Row Structure module (`XRS`)

**Active role.** `XRS` supplies cross-row arithmetic, temporal channels,
physical cuts, target-state reconstruction, support carriers, and boundary
completion.

For rows sharing $M>1$, $\operatorname{pow}_{12}$ is the reduced-row
change-of-Knight-coordinate exponent:

```math
\gamma_{2,M}=\gamma_{1,M}^{\operatorname{pow}_{12}},
\qquad
\gcd(\operatorname{pow}_{12},
\operatorname{ord}_M(\gamma_{1,M}))=1.
\tag{MW14.26}
```

A fixed legal core may transport local zeros across infinitely many rows,
but full admissibility of that fixed core eventually fails; local inherited
zeros are not cycles.

For a temporal block $B$ with entrance and exit heights $(h_-,h_+)$,
$\operatorname{AttNum}_B(h_-,h_+)$ is the attainable numerator set for that
typed channel. Temporal channels compose by endpoint heights:

```math
\operatorname{AttNum}_{B_1B_2}(h_0,h_2)
=\bigcup_{h_1}
\left(
3^{u(B_2)}\operatorname{AttNum}_{B_1}(h_0,h_1)
+2^{n(B_1;h_0,h_1)}\operatorname{AttNum}_{B_2}(h_1,h_2)
\right).
\tag{MW14.27}
```

For a binary word $B$ and integer state $x$, define

```math
T_B(x):=\frac{3^{|B|_1}x+\rho(B)}{2^{|B|}},
\qquad
\operatorname{Def}_x(B)
:=\rho(B)-x(2^{|B|}-3^{|B|_1}),
\qquad
\operatorname{Disp}_x(B):=T_B(x)-x.
\tag{MW14.27a}
```

For a binary cut $W=UV$ and $x\in\mathbb Z$, zero full-word defect is
equivalent to

```math
\operatorname{Def}_x(UV)=0
\iff
\frac{\operatorname{Def}_x(U)}{2^{|U|}}
=-\frac{\operatorname{Def}_x(V)}{3^{|V|_1}}
=\operatorname{Disp}_x(U)\in\mathbb Z.
\tag{MW14.28}
```

**Imported proved negative boundary (`XRS-R21`).** Backward two-phase traces
can have unbounded multiplicity on every two-phase temporal suffix channel
in the domain of `XRS-R19`. For lower-mechanical increments
$a_s,a_{s+1}\in\{0,1\}$, endpoint heights $(h,0)$, and
$N:=2+a_s+a_{s+1}+h$, every integer target $x$ satisfying

```math
x2^N\equiv3+2^{1+a_s+h}\pmod9,
\tag{MW14.28a}
```

has an exact backward trace obeying

```math
|\operatorname{BackTrace}_h(x)|
\ge\left\lfloor\frac{h+a_s}{6}\right\rfloor+1.
\tag{MW14.28b}
```

This retains the quantified obstruction without the source-level witness
enumeration. The failed seam simplification is

```math
\text{fixed boundary heights and target state}
\not\Longrightarrow
|\operatorname{BackTrace}_h(x)|\le C
\text{ with }C\text{ independent of }h.
\tag{MW14.X2}
```

This does not activate the zero fiber or establish simultaneous compatibility
across multiple seams.

**Imported proved (`XRS-R22` and `XRS-R24`).** Put
$m_t:=t+U_t=\lfloor tn/u\rfloor$ for $0\le t<u$ and
$\operatorname{CanWord}_{u,z}:=\{w(L):L\in\mathcal L_{u,z}\}$. For a
physical cut $1\le j<n$ and prefix weight $1\le r\le u$, define

```math
\begin{aligned}
\mathcal P_{j,r}^{\mathrm{can}}
&:=\left\{P\in\{0,1\}^j:
|P|_1=r,\ P\text{ has one-positions }
0=p_0<\cdots<p_{r-1},\ p_t\le m_t\right\},\\
\mathcal S_{j,r}^{\mathrm{can}}
&:=\left\{V\in\{0,1\}^{n-j}:
|V|_1=u-r,\ V\text{ has relative one-positions }
q_0<\cdots<q_{u-r-1},\ j+q_s\le m_{r+s}\right\}.
\end{aligned}
\tag{MW14.29a}
```

Empty one-position lists make their inequalities vacuous, and
$\mathcal P_{j,0}^{\mathrm{can}}:=\varnothing$. Canonical physical cuts
factor the legal language exactly:

```math
\operatorname{CanWord}_{u,z}
=\bigsqcup_{r=1}^u
\mathcal P_{j,r}^{\mathrm{can}}
\mathcal S_{j,r}^{\mathrm{can}}.
\tag{MW14.29}
```

For $P\in\mathcal P_{j,r}^{\mathrm{can}}$ and
$V\in\mathcal S_{j,r}^{\mathrm{can}}$, define the anchored residues by

```math
\alpha_{j,r}(P):=[3^{u-r}\rho(P)]_D,
\qquad
\beta_j(V):=[2^j\rho(V)]_D.
\tag{MW14.29b}
```

The affine concatenation identity gives

```math
[\rho(PV)]_D=[\alpha_{j,r}(P)+\beta_j(V)]_D,
\tag{MW14.29c}
```

Define the canonical endpoint count and the cut correlation directly by

```math
\begin{aligned}
N_{\mathrm{can},D}(\zeta)
&:=\#\{W\in\operatorname{CanWord}_{u,z}:[\rho(W)]_D=\zeta\},\\
\operatorname{CutCorr}_j(\zeta)
&:=\#\left\{(r,P,V):
\begin{array}{l}
1\le r\le u,\ P\in\mathcal P_{j,r}^{\mathrm{can}},\
V\in\mathcal S_{j,r}^{\mathrm{can}},\\
[\alpha_{j,r}(P)+\beta_j(V)]_D=\zeta
\end{array}
\right\}.
\end{aligned}
\tag{MW14.30}
```

Equivalently, these counts admit the exact prefix--suffix anchor convolution
of `XRS-R22`. All cut correlations compute the same target count:

```math
\operatorname{CutCorr}_j(\zeta)
=N_{\mathrm{can},D}(\zeta)
=\operatorname{CutCorr}_k(\zeta)
\qquad(1\le j,k<n).
\tag{MW14.31}
```

Thus scalar recutting repeats the endpoint count. A genuine cut theorem must
add a target-labelled predicate $P_j(a,b,0)$ on anchor data $(a,b)$; changing
the cut alone gives only

```math
\operatorname{CutCorr}_j(0)=0
\iff
N_{\mathrm{can},D}(0)=0,
\tag{MW14.X3}
```

which is equivalent to the original zero-fiber question.

Exact target state reconstructs the word:

```math
\rho(B)=2^my'-3^ky,
\qquad
b_j=[y_j]_2,\qquad
2y_{j+1}=3^{b_j}y_j+b_j.
\tag{MW14.32}
```

Thus complete displacement, cyclic carry-rank, and seam endpoint states are
zero-reconstructive carriers in the sense of (MW14.C3)--(MW14.C4), not
exclusions.

For $0\le t<u$, the actual physical one-positions and temporal support are

```math
p_t(L):=m_t-L_t,
\qquad
\operatorname{supp}(L):=\{t\in\{1,\ldots,u-1\}:L_t>0\},
\qquad
\sigma(L):=|\operatorname{supp}(L)|.
\tag{MW14.32a}
```

For a length-$n$ word $W$, define its mechanical edit set by

```math
\operatorname{Edit}_{\mathrm{mech}}(W)
:=\{i\in\mathbb Z/n\mathbb Z:W_i\ne(w_{\mathrm{mech}})_i\}.
\tag{MW14.32b}
```

Its cyclic edit span is

```math
\operatorname{EditSpan}_{\mathrm{mech}}(W)
:=\min\left\{|J|:
J\subseteq\mathbb Z/n\mathbb Z\text{ is a cyclic interval and }
\operatorname{Edit}_{\mathrm{mech}}(W)\subseteq J\right\},
\tag{MW14.32b1}
```

with $\operatorname{EditSpan}_{\mathrm{mech}}(w_{\mathrm{mech}}):=0$.

**Imported proved (`RWZ-R32`).** For $1\le\ell<n$, put

```math
\operatorname{Shift}_{\mathrm{mech}}(n,u)
:=[u^{-1}]_n\in\{1,\ldots,n-1\},
\qquad
\mathcal B_\ell^{\mathrm{mech}}
:=\{n-\ell,\ldots,n-1,0\}\subseteq\mathbb Z/n\mathbb Z.
\tag{MW14.32c}
```

Let $\mathcal G_\ell^{\mathrm{mech}}$ be the undirected graph on
$\mathbb Z/n\mathbb Z$ having the edge

```math
\{s,s+\operatorname{Shift}_{\mathrm{mech}}(n,u)\}
\quad\Longleftrightarrow\quad
s\notin\mathcal B_\ell^{\mathrm{mech}}.
\tag{MW14.32d}
```

For $W\in\{0,1\}^n$, let
$\operatorname{Cyc}_\ell(W;s):=(W_s,\ldots,W_{s+\ell-1})$ with cyclic
indices and define

```math
p_W^{\mathrm{cyc}}(\ell)
:=\#\{\operatorname{Cyc}_\ell(W;s):s\in\mathbb Z/n\mathbb Z\}.
\tag{MW14.32h}
```

The graph has exactly $\ell+1$ path components, and its components are the
exact rooted physical-phase fibers of the mechanical factor map:

```math
\operatorname{Cyc}_\ell(w_{\mathrm{mech}};s)
=\operatorname{Cyc}_\ell(w_{\mathrm{mech}};t)
\iff
s,t\text{ lie in the same component of }
\mathcal G_\ell^{\mathrm{mech}}.
\tag{MW14.32i}
```

Moreover, $\mathcal B_\ell^{\mathrm{mech}}$ contains exactly one vertex of
each component and is a sharp contiguous transversal of the mechanical
factor fibers.

For $E\subseteq\mathbb Z/n\mathbb Z$, define its length-$\ell$ shadow and
the clean-start set of $W$ by

```math
\begin{aligned}
\operatorname{Sh}_\ell(E)
&:=\left\{s\in\mathbb Z/n\mathbb Z:
\{s,s+1,\ldots,s+\ell-1\}\cap E\ne\varnothing\right\},\\
\operatorname{Clean}_\ell(W)
&:=\mathbb Z/n\mathbb Z\setminus
\operatorname{Sh}_\ell(\operatorname{Edit}_{\mathrm{mech}}(W)).
\end{aligned}
\tag{MW14.32e}
```

For $L\ne0$, decompose its temporal support into maximal ordinary intervals

```math
\operatorname{supp}(L)
=[a_1,b_1]\sqcup\cdots\sqcup[a_c,b_c]
\tag{MW14.32f}
```

and define the ordinary physical transport bands and their active start set
by

```math
\mathcal J_i^{\mathrm{tr}}(L):=[m_{a_i}-1,m_{b_i}],
\qquad
\mathcal A_\ell^{\mathrm{tr}}(L)
:=\bigcup_{i=1}^c
\operatorname{Sh}_\ell(\mathcal J_i^{\mathrm{tr}}(L)).
\tag{MW14.32g}
```

Each band is an ordinary interval; its shadow is read modulo $n$. For
$L=0$, set $\mathcal A_\ell^{\mathrm{tr}}(0):=\varnothing$.

**Imported proved (`XRS-R26`--`XRS-R27`).** The rooted phase carrier, its
support enrichment, and fixed-support fibers are

```math
\operatorname{PhaseCov}_\ell(L)
:=\left(
\mathcal A_\ell^{\mathrm{tr}}(L)\cap\mathcal C
\right)_{\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})},
\qquad
\operatorname{SuppPhaseCov}_\ell(L)
:=\left(\operatorname{PhaseCov}_\ell(L),\operatorname{supp}(L)\right),
\tag{MW14.33}
```

```math
\mathcal F_{\mathrm{supp}}(S)
:=\{L\in\mathcal L_{u,z}:\operatorname{supp}(L)=S\}.
\tag{MW14.33a}
```

The first-surviving strict upper-record row used by the displayed-row
statements below is

```math
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),\\
\ell_0:=z+24=80{,}448{,}749{,}329,
\qquad
s_{\mathrm{abs}}:=n-2\ell_0
=57{,}079{,}295{,}959.
\end{gathered}
\tag{MW14.XRS25.0}
```

**Imported proved (`XRS-R25`).** On this displayed row, for every physical
cut $1\le j<n$, every canonical type $1\le r\le u$, and all
$P\in\mathcal P_{j,r}^{\mathrm{can}}$ and
$V\in\mathcal S_{j,r}^{\mathrm{can}}$,

```math
[\alpha_{j,r}(P)+\beta_j(V)]_D=0
\Longrightarrow
\operatorname{EditSpan}_{\mathrm{mech}}(PV)
\ge s_{\mathrm{abs}}.
\tag{MW14.XRS25.1}
```

If additionally $P$ agrees with $w_{\mathrm{mech}}[0:j]$ outside its last
$a$ positions and $V$ agrees with $w_{\mathrm{mech}}[j:n]$ outside its
first $b$ positions, where $0\le a\le j$ and $0\le b\le n-j$, then

```math
a+b<s_{\mathrm{abs}}
\Longrightarrow
[\alpha_{j,r}(P)+\beta_j(V)]_D\ne0.
\tag{MW14.XRS25.2}
```

This excludes only the displayed localized family. It does not prove
typewise support separation, control edits in two or more separated bands,
or exclude the row.

**Imported proved (`XRS-R26a`--`XRS-R26b`).** On every positive coprime row,
every length-$n$ word with maximal length-$\ell$ cyclic factor complexity
satisfies the pathwise partial-transversal bound

```math
p_W^{\mathrm{cyc}}(\ell)=n
\Longrightarrow
|\mathcal C\cap\operatorname{Clean}_\ell(W)|\le1
\quad
(\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})).
\tag{MW14.XRS26.1}
```

If the nonempty edit set has complementary cyclic clean gaps of cardinalities
$g_1,\ldots,g_B$, and $(r)_+:=\max(r,0)$, then

```math
|\operatorname{Clean}_\ell(W)|
=\sum_{i=1}^B(g_i-\ell+1)_+.
\tag{MW14.XRS26.2}
```

On the displayed row, target alignment of a canonical cut pair implies
maximal complexity at $\ell_0$ and hence

```math
[\alpha_{j,r}(P)+\beta_j(V)]_D=0
\Longrightarrow
\begin{cases}
|\mathcal C\cap\operatorname{Clean}_{\ell_0}(PV)|\le1
&\text{for every }\mathcal C\in
\pi_0(\mathcal G_{\ell_0}^{\mathrm{mech}}),\\
\displaystyle\sum_{i=1}^B(g_i-\ell_0+1)_+
\le\ell_0+1.&
\end{cases}
\tag{MW14.XRS26.3}
```

**Imported proved (`XRS-R26c`--`XRS-R26d`).** For every nonzero legal bridge
on any positive coprime row, the transport bands are pairwise disjoint, both
endpoints of each band are genuine edits, and

```math
\operatorname{Edit}_{\mathrm{mech}}(w(L))
\subseteq\bigsqcup_{i=1}^c\mathcal J_i^{\mathrm{tr}}(L),
\qquad
|\mathcal J_i^{\mathrm{tr}}(L)|
=b_i-a_i+2+U_{b_i}-U_{a_i},
\tag{MW14.XRS26.4}
```

so

```math
b_i-a_i+2
\le|\mathcal J_i^{\mathrm{tr}}(L)|
\le2(b_i-a_i+1),
\qquad
\sum_{i=1}^c|\mathcal J_i^{\mathrm{tr}}(L)|\le2\sigma(L).
\tag{MW14.XRS26.5}
```

On the displayed row, every legal zero obeys the absolute-phase transport
cover

```math
|\mathcal C\setminus\mathcal A_{\ell_0}^{\mathrm{tr}}(L)|\le1
\quad
(\mathcal C\in\pi_0(\mathcal G_{\ell_0}^{\mathrm{mech}})),
\tag{MW14.XRS26.6}
```

and consequently

```math
|\mathcal A_{\ell_0}^{\mathrm{tr}}(L)|\ge u-25,
\qquad
2\sigma(L)+c(z+23)\ge u-25.
\tag{MW14.XRS26.7}
```

The cover is necessary, not sufficient, for target alignment. Its pathwise
content is strictly stronger than the one-band edit-span theorem. More
precisely, `XRS-R26e` supplies a legal two-component bridge on the displayed
row and a mechanical path $\mathcal C$ such that

```math
|\mathcal C\cap
\operatorname{Clean}_{\ell_0}(w(L))|\ge2,
\qquad
\operatorname{EditSpan}_{\mathrm{mech}}(w(L))
>\ell_0>s_{\mathrm{abs}}.
\tag{MW14.XRS26.8}
```

The first inequality contradicts the necessary pathwise condition
(MW14.XRS26.1), certifying nonalignment even though the one-band edit-span
bound does not apply.
The exact witness coordinates and edit-span arithmetic remain in the source
result and its claim audit.

**Imported proved (`XRS-R27`).** Let
$S=\bigsqcup_{i=1}^c[a_i,b_i]$ and assume
$\mathcal F_{\mathrm{supp}}(S)\ne\varnothing$. Its coordinatewise extrema
are

```math
L_S^{\min}=\mathbf1_S,
\qquad
L_{S,t}^{\max}
=\begin{cases}
1+U_t-U_{a_i},&a_i\le t\le b_i,\\
0,&t\notin S.
\end{cases}
\tag{MW14.XRS27.1}
```

The fixed-support fiber is connected by support-preserving legal single-cell
moves, both $\operatorname{PhaseCov}_\ell$ and
$\operatorname{SuppPhaseCov}_\ell$ are constant on it, and every edge has
unit endpoint difference:

```math
L,K\text{ adjacent in }\mathcal F_{\mathrm{supp}}(S)
\Longrightarrow
\operatorname{EndRes}_D(L)-\operatorname{EndRes}_D(K)
\in(\mathbb Z/D\mathbb Z)^\times.
\tag{MW14.XRS27.2}
```

The fiber is a singleton exactly when

```math
U_t=U_{a_i}
\quad(a_i\le t\le b_i),
\tag{MW14.XRS27.3}
```

in which case $L=\mathbf1_S$ and every support component has length one or
two. Such singleton profiles are the rigid height-one monomer--dimer
bridges. A dimer $[a,a+1]$ is legal exactly when $a_{a-1}=1$ and $a_a=0$.

**Imported proved (`XRS-R28`).** On the displayed row there is a legal
fixed-support cube

```math
\mathcal C_\star\subseteq
\mathcal F_{\mathrm{supp}}([2,u-1]),
\qquad
\mathcal C_\star\cong\{0,1\}^{z-2},
\qquad
\mathcal A_{\ell_0}^{\mathrm{tr}}(L)=\mathbb Z/n\mathbb Z
\quad(L\in\mathcal C_\star).
\tag{MW14.XRS28.1}
```

Both phase carriers are constant on $\mathcal C_\star$, and every cube edge
changes the endpoint residue by a unit. The explicit cube coordinates and
endpoint-increment expansion remain in `XRS-R28a`. There also exist distinct
rigid singleton-support bridges $L,L'$ with

```math
\operatorname{PhaseCov}_{\ell_0}(L)
=\operatorname{PhaseCov}_{\ell_0}(L'),
\qquad
\operatorname{EndRes}_D(L)-\operatorname{EndRes}_D(L')
\in(\mathbb Z/D\mathbb Z)^\times.
\tag{MW14.XRS28.2}
```

Consequently neither the endpoint residue nor the complete target-indicator
vector
$(\mathbf1_{\{\operatorname{EndRes}_D(L)=\zeta\}})_{\zeta\bmod D}$
factors through $\operatorname{PhaseCov}_{\ell_0}$ or
$\operatorname{SuppPhaseCov}_{\ell_0}$ on the full displayed-row legal
language. Complete transport coverage is therefore not itself a
contradiction. These aliases do not prove nonfactorization of the separately
fixed zero predicate, the cofactor, or the rational carry denominator.

**Imported proved (`XRS-R29`).** On every positive coprime row and every
$1\le\ell<n$, the exact support-enriched carrier fiber is

```math
\operatorname{SuppPhaseCov}_\ell^{-1}
\left(\operatorname{SuppPhaseCov}_\ell(L)\right)
=\mathcal F_{\mathrm{supp}}(\operatorname{supp}(L)).
\tag{MW14.XRS29.1}
```

Therefore

```math
\exists F:\operatorname{Zero}_D
=F\circ\operatorname{SuppPhaseCov}_\ell
\iff
\left[
\operatorname{Zero}_D(L)=1
\Longrightarrow
|\mathcal F_{\mathrm{supp}}(\operatorname{supp}(L))|=1
\right],
\tag{MW14.XRS29.2}
```

equivalently,

```math
\operatorname{Zero}_D\text{ factors through }
\operatorname{SuppPhaseCov}_\ell
\iff
\text{every zero is a rigid height-one monomer--dimer bridge}.
\tag{MW14.34}
```

The exact unresolved fork is

```math
\boxed{
\begin{array}{ll}
\text{factorization:}&
\text{every zero is a rigid monomer--dimer bridge},\\
\text{nonfactorization:}&
\text{a zero lies in a deformable support fiber and has a}\\
&\text{same-carrier nonzero legal alias}.
\end{array}}
\tag{MW14.35}
```

The first branch requires exclusion of zeros throughout every non-singleton
support fiber, including its height-one minimum; it is not merely the
exclusion of bridges whose own height exceeds one.

**Imported proved (`XRS-R30`).** The boundary-state results do not apply to
an arbitrary carrier. Define the exact support-enriched boundary jet

```math
\operatorname{BoundaryJet}_{\ell;b,c}(L)
:=
\left(
\operatorname{SuppPhaseCov}_\ell(L),
P_b(w(L)),
V_c(w(L))
\right).
\tag{MW14.C5a}
```

Its authorized domain $\Omega_{b,c}\subseteq\mathcal L_{u,z}$ is either the
full legal language or a zero-complete
$\operatorname{SuppPhaseCov}_\ell$-saturated subdomain. Put

```math
K_{b,c}
:=\operatorname{BoundaryJet}_{\ell;b,c}|_{\Omega_{b,c}},
\qquad
\operatorname{CompFib}_{b,c}(q)
:=\operatorname{Fib}_{K_{b,c}}(q).
\tag{MW14.C5b}
```

For $q=(q_{\mathrm{phase}},P,V)$ in its image, set

```math
x(q):=\operatorname{JetState}_{b,c}(P,V).
\tag{MW14.C5c}
```

Put $X_{\mathrm{mech}}:=\rho_{\mathrm{mech}}/D$. If
$L\in\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}$ and
$x_L:=\rho(w(L))/D$, then

```math
x_L\equiv\operatorname{PrefState}_b(P)\pmod{2^b},
\qquad
x_L\equiv\operatorname{SufState}_c(V)\pmod{3^c},
\qquad
1\le x_L\le X_{\mathrm{mech}}.
\tag{MW14.XRS30.1}
```

Hence, when $2^b3^c>X_{\mathrm{mech}}$,

```math
\begin{aligned}
x(q)=0\text{ or }x(q)>X_{\mathrm{mech}}
&\Longrightarrow
\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}=\varnothing,\\
1\le x(q)\le X_{\mathrm{mech}}
&\Longrightarrow
\frac{\rho(w(L))}{D}=x(q)
\quad
(L\in\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}).
\end{aligned}
\tag{MW14.XRS30.2}
```

This is quotient pinning on the zero fiber, not injectivity of the boundary
jet on the full legal language.

On the displayed row (MW14.XRS25.0), write $\sigma_t$ for the labeled
coordinates of the complete-cover cube $\mathcal C_\star$ in
(MW14.XRS28.1), and let $\mathcal C_{\mathrm{tail}}$ be the subcube obtained
by imposing $\sigma_t=0$ for $u-48\le t<u$. It has a common final-48-one
suffix $V_\star$ and

```math
\dim\mathcal C_{\mathrm{tail}}=z-30,
\qquad
X_{\mathrm{mech}}<2^{75}
<\operatorname{SufState}_{48}(V_\star)<3^{48},
\qquad
\mathcal C_{\mathrm{tail}}\cap\mathcal Z_{u,z}=\varnothing.
\tag{MW14.XRS30.3}
```

The exact suffix and certificate arithmetic remain in `XRS-R30b`. On the
same row, the alternative reduction is conditional rather than an exclusion:

```math
\operatorname{Zero}_D
=F\circ\operatorname{SuppPhaseCov}_{\ell_0}
\Longrightarrow
\left[
L\in\mathcal Z_{u,z}
\Longrightarrow
|V_{48}(w(L))|\le144,
\quad
\frac{\rho(w(L))}{D}
=\operatorname{SufState}_{48}(V_{48}(w(L)))
\le X_{\mathrm{mech}}
\right].
\tag{MW14.XRS30.4}
```

It leaves a finite terminal language and does not exclude that language.

**Imported proved (`XRS-R31`).** Every nonempty completion fiber is a finite
distributive lattice of its variable middle one-position coordinates under
coordinatewise minimum and maximum. It is connected by carrier-preserving
moves

```math
p_t\longmapsto p_t-1,
\qquad
L_t\longmapsto L_t+1,
\qquad
\rho(w(L'))-\rho(w(L))=-2^{p_t-1}3^{u-1-t},
\tag{MW14.XRS31.1}
```

so every edge changes the endpoint residue by a unit modulo $D$. Therefore

```math
\operatorname{Zero}_D|_{\Omega_{b,c}}=F\circ K_{b,c}
\iff
\left[
L\in\mathcal Z_{u,z}
\Longrightarrow
|\operatorname{CompFib}_{b,c}(K_{b,c}(L))|=1
\right].
\tag{MW14.XRS31.2}
```

Factorization at zero-containing carrier values is thus reconstructive; it
does not make the carrier injective elsewhere.

**Imported proved but non-closing (`XRS-R32`).** Assume
$2^b3^c>X_{\mathrm{mech}}$. Let
$\operatorname{NumDec}_{n,u,D}(x)$ denote the unique length-$n$, weight-$u$
word $W_x$ satisfying $\rho(W_x)=xD$, when it exists, and let $L_x$ be its
canonical legal bridge when one exists. Fixed-composition endpoint
injectivity and (MW14.XRS30.2) give the exact fiber content

```math
\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}
=
\begin{cases}
\{L_{x(q)}\},&
\begin{array}{l}
1\le x(q)\le X_{\mathrm{mech}},\\
\operatorname{NumDec}_{n,u,D}(x(q))\text{ exists},\\
L_{x(q)}\text{ is canonical legal and }K_{b,c}(L_{x(q)})=q,
\end{array}\\[3mm]
\varnothing,&\text{otherwise}.
\end{cases}
\tag{MW14.XRS32.1}
```

In particular, $K_{b,c}$ is zero-reconstructive. The induced partial map
$\operatorname{JetRetr}_{b,c}(q):=K_{b,c}(L_{x(q)})$ on the accepted decoder
domain is idempotent, and

```math
\operatorname{im}\operatorname{JetRetr}_{b,c}
=\operatorname{Fix}\operatorname{JetRetr}_{b,c}
=K_{b,c}(\mathcal Z_{u,z}),
\qquad
\operatorname{dom}\operatorname{JetRetr}_{b,c}=\varnothing
\iff\mathcal Z_{u,z}=\varnothing.
\tag{MW14.XRS32.2}
```

Thus the decoder either restates row exclusion, exhibits a non-singleton
zero fiber and hence nonfactorization, or reconstructs zeros at singleton
fibers. Its stepwise arithmetic and expanded trichotomy remain source-level.

Let $p^-(q)$ and $p^+(q)$ be the coordinatewise extremal one-position
vectors of the completion lattice and define

```math
\rho^\pm(q):=\sum_{t=0}^{u-1}2^{p_t^\pm(q)}3^{u-1-t}.
\tag{MW14.XRS32.3}
```

Then the exact completion envelope and its rejection implication are

```math
\rho^-(q)\le\rho(w(L))\le\rho^+(q)
\quad(L\in\operatorname{CompFib}_{b,c}(q)),
\qquad
x(q)D\notin[\rho^-(q),\rho^+(q)]
\Longrightarrow
\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}=\varnothing.
\tag{MW14.XRS32.4}
```

The interval is only an envelope; no theorem says every interior integer is
attained. Put

```math
\operatorname{Hard}_{b,c}(q)
\iff x(q)D\in[\rho^-(q),\rho^+(q)].
\tag{MW14.C5e}
```

Finally, distinct zeros cannot share a saturated boundary carrier:

```math
L',L\in\mathcal Z_{u,z},\quad L'\ne L
\Longrightarrow K_{b,c}(L')\ne K_{b,c}(L).
\tag{MW14.XRS32.5}
```

Consequently any proper neutral legal descent between zeros must change this
carrier and independently preserve positivity, legality, neutrality, and
decoding. No such carrier-changing descent theorem is supplied here.

**Inactive or compacted XRS boundaries.** Fixed-core transport, local shared
modulus arithmetic, scalar recutting, target-state compression, and complete
carrier state are exact but do not independently exclude the zero fiber.

### 2.4 Root-Word Zero Exclusion module (`RWZ`)

**Active role.** `RWZ` supplies zero-specific rotation, displayed-row
containment, neutral-filter, mechanical-factor, edit-dispersion, and
absolute-phase constraints.

Adjacent rotations detect rooted zeros:

```math
\rho(\operatorname{rot}(w))\equiv\rho(w)\pmod D
\iff
\rho(w)\equiv0\pmod D.
\tag{MW14.38}
```

In actual integral orbits, backward blocks separate ternary pasts:

```math
\text{equal past zero-gap blocks of length }s
\Longrightarrow
3^s\mid x_t-x_{t'}.
\tag{MW14.39}
```

Under the common displayed-row cycle-facing imports, low-height run
complexity bounds force large defect rank, rise, support, and coarea floors.
On the first-surviving strict upper-record row (MW14.XRS25.0), every
hypothetical cycle satisfies the inherited displayed-row lower bounds
on $r_{\mathrm{def}}(L)$, $\sigma(L)$, $\operatorname{rise}(L)$, and
support complexity.

Here the positive-gap defect rank is the common descent rank:

```math
r_{\mathrm{def}}(L):=\delta(L).
\tag{MW14.RWZ0}
```

Neutral filters have exact edge budgets and multiplier normal forms. A
two-cap or multi-cap neutral upper filter gives

```math
\mu D
=\sum_{i=1}^k
2^{\operatorname{disp}_i}3^{\operatorname{tail}_i}\mathcal P_i,
\tag{MW14.41}
```

where each $\mathcal P_i$ is a positive odd primitive block subject to the
declared dyadic/ternary residual constraints. The displayed-row exclusions
have only branch-conditional force:

```math
\left(
\text{principal/two-/three-generator supplied-containment branch excluded}
\right)
\not\Longrightarrow
\left(\exists\,V\ne W\in\mathcal Z_{u,z}:I_V\subsetneq I_W\right)
\text{ or }
\mathcal Z_{u,z}=\varnothing .
\tag{MW14.RWZ1a}
```

Canonical-root containment is exact:

```math
\exists\,W,V\in\operatorname{CanZero}_{u,z}(D):
I_V\subsetneq I_W
\iff
\exists\,W,V\in\operatorname{CanZero}_{u,z}(D),\ W\ne V:
0\in\operatorname{ExSubMass}_D(W\mid V).
\tag{MW14.42}
```

Skew-component masses are dissociated over $\mathbb Z$, giving exponential
integer floors for exchange lobes. This does not force a second zero or an
exchange zero-sum.

For supplied decoded positive full-$D$ containments in the displayed
strict-record domain, the mechanical rank-amplification recurrences give the
packet-facing consequence

```math
k\ge23.
\tag{MW14.44}
```

The mechanical word has exact cyclic factor complexity

```math
p_{w_{\mathrm{mech}}}^{\mathrm{cyc}}(\ell)=\ell+1
\qquad(1\le\ell<n).
\tag{MW14.45}
```

If all edits from $w_{\mathrm{mech}}$ lie in one cyclic interval of size $s$,
then

```math
p_W^{\mathrm{cyc}}(\ell)\le s+2\ell.
\tag{MW14.46}
```

On the displayed row, every affine identity word has

```math
\operatorname{EditSpan}_{\mathrm{mech}}(W)
\ge s_{\mathrm{abs}}.
\tag{MW14.47}
```

The mechanical absolute-phase graph has components equal to anchored
mechanical factor fibers. At $\ell_0=z+24$ on the displayed row, component
sizes are exactly

```math
|\mathcal C|\in\{2,7,9\}
\qquad
(\mathcal C\in\pi_0(\mathcal G_{\ell_0}^{\mathrm{mech}})).
\tag{MW14.48}
```

The exact component multiplicities remain in `RWZ-R33`; their aggregate
coverage consequence is already retained in (MW14.XRS26.7).

**Inactive or compacted RWZ boundaries.** The neutral-filter branch is
active only after a supplied second canonical zero and containment:

```math
W,V\in\mathcal Z_{u,z},\quad I_V\subsetneq I_W
\Longrightarrow
\exists F\subsetneq I_W:\ S_+(F)\in D\mathbb Z.
\tag{MW14.RWZ1}
```

The displayed-row exclusions prove only branch restrictions such as

```math
I_V\subsetneq I_W
\Longrightarrow
\operatorname{gen}(F)\ge4
\quad(\operatorname{gen}(F):=\#\operatorname{Min}(F)).
\tag{MW14.RWZ2}
```

The stricter supplied-containment state instead has the stronger rank floor
(MW14.44).

They do not prove

```math
\mathcal Z_{u,z}\ne\varnothing
\Longrightarrow
\exists\,W\ne V\in\mathcal Z_{u,z}: I_V\subsetneq I_W.
\tag{MW14.RWZ3}
```

Mechanical edit span excludes one-band repairs:

```math
\operatorname{EditSpan}_{\mathrm{mech}}(W)
<s_{\mathrm{abs}}
\Longrightarrow
D\nmid\rho(W)
\tag{MW14.RWZ4}
```

on the displayed row, but gives no exclusion for two or more separated edit
bands.

### 2.5 Sparse Zero-Avoidance module (`SZA`)

**Imported proved but non-closing (`SZA-R23`).** The retained SZA layer gives
canonical-cube unit increments and exact information-coverage lower bounds;
its developed mechanisms are insufficient as standalone zero exclusion.

For a canonical legal cube based at $L$, let $\mathcal A(L)$ be its active
coordinate set. The established cube identity is
$|\mathcal A(L)|=\delta(L)-1$. Extend each cube coordinate vector by
$\sigma_t:=0$ for $t\notin\mathcal A(L)$. Then

```math
L_t^\sigma=L_t+\sigma_t,
\qquad
\sigma\in\{0,1\}^{\mathcal A(L)},
\qquad
|\mathcal A(L)|=\delta(L)-1,
\qquad
c_t(L):=2^{t+\mathfrak p_t(L)-1}3^{u-t-1}
\quad(t\in\mathcal A(L)).
\tag{MW14.49}
```

The endpoint phase is

```math
\rho(w(L^\sigma))
=\rho(w(L))-\sum_{t\in\mathcal A(L)}
\sigma_tc_t(L).
\tag{MW14.50}
```

Every cube increment is a unit modulo $D$, so the zero set is independent on
every canonical cube graph. More precisely, for
$k\not\equiv0\pmod D$, the cube character

```math
\chi_k(\sigma):=
\exp\!\left(\frac{2\pi i k\rho(w(L^\sigma))}{D}\right)
\tag{MW14.50a}
```

has a unique multilinear representative of degree
$|\mathcal A(L)|=\delta(L)-1$, with every multilinear coefficient nonzero.
This full degree is not a general circuit-hardness statement: the character
is a product of unary coordinate factors.

Consider an adaptive transcript on the declared cube. At round $i$ it may
choose $R_i\subseteq\mathcal A(L)$ from the previous transcript and observe
an arbitrary function of $\sigma|_{R_i}$. It may use arbitrarily many rounds,
nonlinear processing, and knowledge of $(n,u,z,D)$, the canonical root, and
target $0$, but it receives no endpoint-residue, exact integral-state, or
state-genealogy oracle. If such a method correctly decides distinguished-zero
membership at every cube vertex, then at every zero vertex $\sigma^\star$ it
must observe all cube coordinates:

```math
\left|\bigcup_iR_i(\sigma^\star)\right|
\ge|\mathcal A(L)|=\delta(L)-1.
\tag{MW14.51}
```

At the mechanical base, consider an adaptive exact-bit or window method whose
charged physical coverage is the union of every physical position on which
its observations depend, charging every position in a queried window. Then

```math
|\mathcal A(0)|=z-1,
\qquad
\left(
\begin{array}{c}
\text{exact endpoint recovery on the mechanical cube, or}\\
\text{correct decision for every supplied target label}
\end{array}
\right)
\Longrightarrow
\text{worst-case charged physical coverage}\ge z-1.
\tag{MW14.SZA0}
```

This mechanical-base bound is for exact endpoint recovery or decision
uniformly in a supplied target label. It is not a lower bound for deciding
the one fixed label $0$.

**Standalone-exclusion disposition.** The Fourier, connector, proper-window,
one-level parent, and valuation-reset outputs remain insufficient at their
proved information level. By (MW14.50), unit edge motion gives isolation of
adjacent cube zeros, not cube-level zero avoidance. If $e_t$ is the $t$th
cube unit and $\sigma\oplus e_t$ flips that bit, then

```math
\operatorname{EndRes}_D(L^\sigma)=0
\Longrightarrow
\operatorname{EndRes}_D(L^{\sigma\oplus e_t})\ne0,
\qquad
\not\Longrightarrow
\forall\tau\in\{0,1\}^{\mathcal A(L)},
\operatorname{EndRes}_D(L^\tau)\ne0.
\tag{MW14.SZA1}
```

The information lower bound (MW14.51) likewise proves a decision/coverage
requirement, not endpoint exclusion:

```math
\left|\bigcup_iR_i(\sigma^\star)\right|
\ge\delta(L)-1
\not\Longrightarrow
L^{\sigma^\star}\notin\mathcal Z_{u,z}.
\tag{MW14.SZA2}
```

### 2.6 Borel-Hall Categorification module (`BHC`)

**Imported proved but non-closing (`BHC-R1`--`BHC-R13`).** Work over an
algebraically closed field $k$ of characteristic zero. Let
$\operatorname{Shift}_{\mathrm{wt}}$ and
$\operatorname{Tensor}_{\mathrm{std}}$ denote the weight-one shift and
tensoring by the standard affine-Borel representation. For $b\ge0$ and
$u+a-b\ge0$, define

```math
\operatorname{PasRep}_{a,b}
:=\operatorname{Shift}_{\mathrm{wt}}^{u+a-b}
\left(\operatorname{Tensor}_{\mathrm{std}}^b(\mathbf1)\right).
\tag{MW14.53}
```

For $b\ge1$ these objects satisfy the exact Pascal sequence

```math
0\to\operatorname{PasRep}_{a,b-1}
\to\operatorname{PasRep}_{a,b}
\to\operatorname{PasRep}_{a-1,b-1}\to0,
\qquad
K_0(\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}))\cong\mathbb Z[X].
\tag{MW14.54}
```

The coefficient firewall is exact. With $A:=\mathbb Z[1/6]$,

```math
A/DA\cong\mathbb Z/D\mathbb Z,
\qquad
\frac{\rho(w)}D\in A
\iff D\mid\rho(w)
\iff\frac{\rho(w)}D\in\mathbb Z.
\tag{MW14.55}
```

On a rooted full-$D$ zero word, `BHC-R4` supplies a positive object
$\operatorname{CarObj}_w\in\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})$
with

```math
D\mid\rho(w)
\Longrightarrow
\operatorname{ch}(\operatorname{CarObj}_w)
=\operatorname{Car}^{\mathbb Q}_w.
\tag{MW14.BHC0}
```

This object is not defined as a positive integral object by the same
construction outside the zero fiber. The geometric semimodule crosswalk of
`BHC-R3` is only an indexing bijection and adds no closure order, incidence,
endpoint, or carry map beyond the legal-language bijection (MW14.6d).

The affine-Borel category has the exact quiver model

```math
\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})
\simeq
\operatorname{Rep}_{\mathrm{fin}}(0\to1\to2\to\cdots).
\tag{MW14.BHC1}
```

Assume $z>1$ for `BHC-R6`--`BHC-R10` below. Write
$\operatorname{Int}[p,q]$ for the interval representation supported on
$p,\ldots,q$, and $\operatorname{Rep}_{[p,q]}(B^{\mathrm{aff}})$ for the full
subcategory of representations supported on those weights. Put

```math
\operatorname{Gen}^{\mathrm{leg}}_{u,z}
:=\{\operatorname{PasRep}_{a,b}:(a,b)\in\mathcal T_{u,z}\},
\qquad
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor,
\tag{MW14.BHC2}
```

The legal Serre closure is the full terminal weight band:

```math
\operatorname{Serre}(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
=\operatorname{Rep}_{[k_{\mathrm{leg}},n-1]}(B^{\mathrm{aff}}).
\tag{MW14.BHC2a}
```

Let $\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}$ be the closure of these
generators under extensions, finite direct sums, and direct summands. Its
indecomposable Hall wedge is exactly

```math
\operatorname{Int}[\ell_-,\ell_+]\in
\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}
\iff
\begin{cases}
k_{\mathrm{leg}}\le\ell_-\le\ell_+\le n-1,\\
\ell_-+\ell_+\ge u+k_{\mathrm{leg}}+1,\\
(\ell_-,\ell_+)\ne(n-1,n-1).
\end{cases}
\tag{MW14.56}
```

The raw carry object itself lies outside the legal Serre, additive,
extension, and derived weight-band lifts:

```math
\operatorname{CarObj}_w
\notin\operatorname{Serre}
(\operatorname{Gen}^{\mathrm{leg}}_{u,z}).
\tag{MW14.BHC3}
```

This obstruction is already visible in its weight-zero character and gives
no beyond-$K_0$ exclusion. For $(u,z)\ne(3,2)$, the legal thick closure and
relative quotient are the terminal and initial weight bands:

```math
\begin{aligned}
\operatorname{thick}(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
&=D^b(\operatorname{Rep}_{[k_{\mathrm{leg}},n-1]}
(B^{\mathrm{aff}})),\\
D^b(\operatorname{Rep}_{[0,n-1]}(B^{\mathrm{aff}}))
\big/\operatorname{thick}(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
&\simeq D^b(\operatorname{Rep}_{[0,k_{\mathrm{leg}}-1]}
(B^{\mathrm{aff}})).
\end{aligned}
\tag{MW14.BHC4}
```

The exceptional row is explicit:

```math
(u,z)=(3,2)
\Longrightarrow
\operatorname{thick}(\operatorname{Gen}^{\mathrm{leg}}_{3,2})
=\operatorname{thick}(\operatorname{Int}[3,4])
\subsetneq D^b(\operatorname{Rep}_{[3,4]}(B^{\mathrm{aff}})).
\tag{MW14.BHC5}
```

For a rooted zero word, let $\operatorname{CarBlk}_w(j)$ denote the physical
phase-$j$ summand of $\operatorname{CarObj}_w$ and put
$\operatorname{ones}_{\le j}(w):=\#\{0\le i\le j:w_i=1\}$. For
$j\le n-2$, the exact Hall-interior criterion is

```math
\operatorname{CarBlk}_w(j)
\in\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}
\iff
j\ge k_{\mathrm{leg}}
\ \land\
2j-\operatorname{ones}_{\le j}(w)\ge k_{\mathrm{leg}}+1.
\tag{MW14.BHC6}
```

In particular, every block with
$k_{\mathrm{leg}}+2\le j\le n-2$ is Hall-legal; possible failure is confined
to $j\in\{0,\ldots,k_{\mathrm{leg}}+1,n-1\}$. This does not close those
boundary blocks or prove cyclic gluing.

For every rooted word, put $c:=\operatorname{Cof}_D(w)$. `BHC-R11` supplies
denominator-cleared phase objects satisfying

```math
\operatorname{PhCar}^{\mathrm{clr}}_t(w)
\in\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}),
\qquad
\operatorname{ch}\operatorname{PhCar}^{\mathrm{clr}}_t(w)
=c\operatorname{Car}^{\mathbb Q}_{w^{(t)}}.
\tag{MW14.57}
```

Their canonical rerooting is split, preserves absolute channel labels and
the transported tensor multifiltration, and returns every labeled channel
after one full circuit. The detailed stable-isomorphism presentation remains
in `BHC-R11a`--`BHC-R11b`.

Let
$R_t:=\dim(\operatorname{PhCar}^{\mathrm{clr}}_t(w))_{\mathrm{wt}=0}$.
The cyclic carry ranks obey

```math
2R_{t+1}=(1+2w_t)R_t+c(w_{t+1}-w_t),
\qquad
R_t\equiv w_t\oplus w_{t+1}\pmod2.
\tag{MW14.58}
```

The cyclic rank vector reconstructs $w$, $c$, and the integral-state data;
in particular,

```math
D\mid\rho(w)
\iff c=1
\iff
\begin{cases}
2R_{t+1}-R_t=1&\text{at every }0\to1,\\
3R_t-2R_{t+1}=1&\text{at every }1\to0.
\end{cases}
\tag{MW14.BHC7}
```

Thus the ranks are reconstructive, not lossy. `BHC-R13` further proves that
under independent full automorphism groups of adjacent multiplicity spaces,
every natural adjacent-channel linear map is zero and no proper nonzero line,
hyperplane, subspace, or quotient is canonical. Hence

```math
\text{standard affine-Borel/Hall data}
\Longrightarrow
\text{rank-complete reconstruction, not legal zero exclusion},
\tag{MW14.59}
```

```math
\text{rank laws alone}
\not\Longrightarrow
\text{canonical adjacent-channel incidence}.
\tag{MW14.BHC8}
```

This symmetry firewall does not cover an independently enriched geometric,
Hall, derived, or legal-incidence construction.

**Exact missing interface.** A relation
$\mathcal I\subseteq\mathcal L_{u,z}\times\mathcal L_{u,z}$ with
$(L,K)\in\mathcal I$ and $\operatorname{EndRes}_D(K)\ne0$ does not by itself
exclude $L$. An incidence-based exclusion would additionally need a proved
target-preservation or rejection implication such as

```math
(L,K)\in\mathcal I
\Longrightarrow
\left(
\operatorname{EndRes}_D(L)=0
\iff
\operatorname{EndRes}_D(K)=0
\right),
\tag{MW14.BHC9}
```

on a zero-complete legal domain, or a direct predicate satisfying the carrier
rejection contract (MW14.C5). No theorem in `BHC-R1`--`BHC-R13` supplies
either implication. Another standard closure, rank vector, or split
rerooting therefore cannot by itself exclude the zero fiber.

### 2.7 Space-scale and actual-orbit supporting modules (`SSR`, `AOP`)

**Active role.** These workspaces supply retained support theorems rather
than the newest packet architecture. Their concepts are included here by
formula, not only by route name.

**Space-scale rigidity (`SSR`).** For a legal bridge $L$ of height
$H=\operatorname{ht}(L)$, let

```math
(\mathsf A\mathbf x)_t:=2^{a_t+1}x_{t+1}-3x_t,
\qquad
G:=\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z.
\tag{MW14.SSR0}
```

Define the superlevel mask chain

```math
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
1\le h\le H,\quad t\in\mathbb Z/u\mathbb Z.
\tag{MW14.SSR1}
```

The legal mask-chain conditions are vertical nesting and horizontal
interlacing:

```math
\mathbf e^{[h+1]}\le\mathbf e^{[h]},
\qquad
e_{t+1}^{[h+a_t]}\le e_t^{[h]}
\quad(h\ge1),
\tag{MW14.SSR2}
```

with $e_t^{[j]}:=0$ for $j>H$. These conditions are equivalent to the
legal bridge:

```math
L_t\longmapsto e_t^{[h]}=\mathbf1_{\{L_t\ge h\}},
\qquad
\mathbf e^\bullet\longmapsto L_t=\sum_{h=1}^He_t^{[h]}.
\tag{MW14.SSR3}
```

The mask-chain obstruction is

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
:=
\left[
2^H\mathbf1
-\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
\right]\in G.
\tag{MW14.SSR4}
```

It is the same zero fiber, not a second target:

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0
\Longleftrightarrow
\mathbf q^{[H]}=0
\Longleftrightarrow
L\text{ is positive integer-admissible}.
\tag{MW14.SSR5}
```

The mask chain reconstructs the tower data. If $\sigma$ is the canonical
snap-residual representative of a cokernel class, then

```math
\mathbf q^{[h]}=\sigma([\mathbf q^{[h]}]),
\qquad
\mathbf s^{[h]}
=\mathsf A^{-1}
(\mathbf e^{[h]}+2\mathbf q^{[h-1]}-\mathbf q^{[h]})
\in\mathbb Z^u.
\tag{MW14.SSR6}
```

For $J_h:=\{r:L_r^{\mathrm K}\ge h\}$, the capacity barrier is only a
barrier to one-event-per-level charging:

```math
B(L):=\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)\ge2H,
\qquad
X\subseteq\{1,\ldots,H\}
\Longrightarrow
|X|-B(L)<0.
\tag{MW14.SSR7}
```

Thus:

```math
\text{mask-chain reconstruction or unit-capacity failure}
\not\Longrightarrow
\mathcal Z_{u,z}=\varnothing.
\tag{MW14.SSR8}
```

**Actual-orbit packing (`AOP`).** In a least-period nontrivial positive
cycle, local minima are odd states immediately following nonempty even runs.
Their count equals the positive-gap rank:

```math
r_{\mathrm{def}}=m\ge92.
\tag{MW14.AOP1}
```

For the actual odd-state set $\mathcal O$,

```math
\Lambda_{n,u}
=\prod_{x\in\mathcal O}\left(1+\frac1{3x}\right),
\qquad
\Lambda_{n,u}^{6}
<1+\frac{2u}{x_{\min}-1}.
\tag{MW14.AOP2}
```

Write $x_i^{\mathrm{loc}}$ for consecutive local minima,
$K_i^{\mathrm{odd}}$ for the odd steps in the $i$th excursion, and
$n_i^{\mathrm{exc}}$ for its total length. Factoring over excursions gives

```math
\Lambda_{n,u}
=
\prod_{i=1}^{r_{\mathrm{def}}}
\left(
1+
\frac{1-(2/3)^{K_i^{\mathrm{odd}}}}{x_i^{\mathrm{loc}}}
\right),
\qquad
\Lambda_{n,u}^{2}
<1+\frac{2r_{\mathrm{def}}}{x_{\min}-1}.
\tag{MW14.AOP3}
```

Each excursion row satisfies the exact affine relation

```math
2^{n_i^{\mathrm{exc}}}x_{i+1}^{\mathrm{loc}}
=
3^{K_i^{\mathrm{odd}}}x_i^{\mathrm{loc}}
+3^{K_i^{\mathrm{odd}}}-2^{K_i^{\mathrm{odd}}},
\tag{MW14.AOP4}
```

and

```math
\varepsilon_i^{\mathrm{exc}}
:=n_i^{\mathrm{exc}}-K_i^{\mathrm{odd}}\lambda_3,
\qquad
\operatorname{sgn}\varepsilon_i^{\mathrm{exc}}
=\operatorname{sgn}(x_i^{\mathrm{loc}}-x_{i+1}^{\mathrm{loc}}).
\tag{MW14.AOP4a}
```

For a coefficient first hit, let $N=\lceil K\lambda_3\rceil$,
$D_K=2^N-3^K$, and let $\operatorname{Lift}_K(w)$ be the least positive
representative of $3^{-K}\rho(w)$ modulo $D_K$. Put

```math
x_{\max}^{\mathrm{FH}}(w)
:=
\frac{\rho(w)-2^N\operatorname{Lift}_K(w)}{D_K}.
\tag{MW14.AOP5}
```

Every positive solution of $T_w(x)=x+e$ is uniquely

```math
e_q=\operatorname{Lift}_K(w)+qD_K,
\qquad
x_q=x_{\max}^{\mathrm{FH}}(w)-q2^N.
\tag{MW14.AOP6}
```

Hence $x_{\max}^{\mathrm{FH}}(w)\le0$ excludes that first-hit cylinder. On
the proper completed first-hit branch, with

```math
\mathcal M_K
:=\frac13\sum_{t=0}^{K-1}2^{-\{t\lambda_3\}},
\qquad
\Delta_K^{\mathrm{mech}}(w)
:=\mathcal M_K-\frac{\rho(w)}{3^K},
\tag{MW14.AOP7}
```

the exact budget is

```math
\Delta_K^{\mathrm{mech}}(w)
+(2^{\varepsilon_{N,K}}-1)x
+2^{\varepsilon_{N,K}}e
=\mathcal M_K,
\tag{MW14.AOP8}
```

with

```math
0<\varepsilon_{N,K}<\varepsilon_{n,u},
\qquad
\operatorname{Lift}_K(w)\le e\le
\mathcal M_K
\frac{2^{\varepsilon_{n,u}-\varepsilon_{N,K}}-1}
{2^{\varepsilon_{n,u}}-1}.
\tag{MW14.AOP9}
```

Under the verified lower basin, every proper first hit obeys

```math
0<\frac NK-\lambda_3
<1.604202733164594\times10^{-22},
\qquad
K\ge72{,}057{,}431{,}991.
\tag{MW14.AOP10}
```

The branch-permutation trace matrix is

```math
\mathsf M(\zeta)
:=\operatorname{Perm}(T_0)+\zeta\operatorname{Perm}(T_1)
\quad\text{on }\mathbb Z/D\mathbb Z,
\tag{MW14.AOP10a}
```

and the whole-language affine trace is exact zero-fiber encoding:

```math
[\zeta^u]\operatorname{Tr}\mathsf M(\zeta)^n
=
D\cdot
\#\{w\in\{0,1\}^n:|w|_1=u,\ D\mid\rho(w)\}.
\tag{MW14.AOP11}
```

Therefore:

```math
\text{actual integer orbit}
\Longrightarrow
\text{first-hit, packing, and trace constraints}
\not\Longrightarrow
\mathcal Z_{u,z}=\varnothing.
\tag{MW14.AOP12}
```

Neither module is superseded by later endpoint/cut/carrier state; both
remain lower-level constraints on any supplied cycle.

### 2.8 Retained older and cross-program modules

This module records retained workspaces without full Section-2 modules:

```math
\text{retained compact module}
\Longrightarrow
\left(\text{import formula}\right)
\text{ or }
\left(\text{inactive-route boundary}\right).
\tag{MW14.RM0}
```

Entry statuses are theory dispositions: foundational equivalent presentation,
non-closing constraint, conditional/open interface, calibration/contrast, or
complete subdomain exclusion.

**Resonant extension (`RE`) and resonant transfer (`RT`).** Status:
foundational equivalent presentation; noncoprime transfer is non-closing
without legal positivity and sheet decoding.

```math
\mathbf w:=(w_0,\ldots,w_{n-1})^{\mathsf T},
\qquad
(\mathsf A_w^{\mathrm{ph}}v)_j:=2v_{j+1}-3^{w_j}v_j,
\qquad
\mathsf A_w^{\mathrm{ph}}R=\mathbf w+2^n\kappa,
\tag{MW14.RE0}
```

with $R$ the least parity-cylinder residue profile and $[\cdot]$ denoting
class in $\operatorname{coker}\mathsf A_w^{\mathrm{ph}}$:

```math
\mathfrak o(w):=[\mathbf w],
\qquad
\mathfrak c(w):=[\kappa]
\quad\in\quad
\operatorname{coker}\mathsf A_w^{\mathrm{ph}}.
\tag{MW14.RE0a}
```

```math
\mathfrak o(w)=0
\Longleftrightarrow
\mathfrak c(w)=0
\Longleftrightarrow
D\mid\rho(w).
\tag{MW14.RE1}
```

Let $C_L(Y)$ be the declared flat semimodule/Knight-character representative
for $L$.

For $Q\mid D$ and declared $\gamma$ with
$\gamma^u\equiv2$, $\gamma^n\equiv3\pmod Q$:

```math
C_L(\gamma^{-1})=0\pmod Q
\Longleftrightarrow
\text{the chosen cyclic obstruction representative vanishes modulo }Q.
\tag{MW14.RE1a}
```

Green-source language is rational inverse language, not a separate
obstruction:

```math
\mathbf y=\mathsf G_a^{\mathrm{br}}\mathbf v,
\qquad
\mathsf G_a^{\mathrm{br}}
=(\mathsf A_a^{\mathrm{br}}\otimes\mathbb Q)^{-1}.
\tag{MW14.RE1b}
```

The triangular monodromy

```math
M_w=
\begin{pmatrix}3^u&\rho(w)\\0&2^n\end{pmatrix}
\tag{MW14.RE2}
```

splits integrally over its original lattice exactly when
$D\mid\rho(w)$. In the noncoprime sheeted transfer system,

```math
\mathscr K_d/h\mathscr K_d\cong\mathbb Z/D\mathbb Z,
\qquad
0\to\mathbb Z/D_{\mathrm{cof}}
\to\mathbb Z/D
\to\mathbb Z/D_{\mathrm{red}}\to0.
\tag{MW14.RT1}
```

Cofactor closure is equivalent to an integral periodic mixed-radix carry.
Unrestricted lifts of a fixed reduced class realize every cofactor class, so
legal positivity and sheet decoding are essential:

```math
D_{\mathrm{red}}\text{-closure of a reduced class}
\not\Longrightarrow
D\text{-closure of a legal lifted profile}.
\tag{MW14.RT2}
```

**Cap-tower first return (`CTF`).** Status: non-closing legal-descent source.
A cap is a declared upper-filter piece $F\subseteq I(L)$. Cap deletion gives
exact descent only under zero obstruction/full-$D$ neutral mass:

```math
F\subseteq I(L)\text{ upper},\quad
\operatorname{Obs}(F)=0
\quad(\text{equivalently in scope }D\mid S_+(F))
\Longrightarrow
\text{legal lower-height integral repayment}.
\tag{MW14.CTF1}
```

The first-return and digit-wall calculus supplies pins, return circuits,
coarea slack, and exact cap flux, but cap exposure alone does not supply
divisibility:

```math
S_+(F)\ge D
\not\Longrightarrow
S_+(F)\in D\mathbb Z.
\tag{MW14.CTF2}
```

Thus `CTF` remains a legal-descent and cap-flux source, not a standalone
zero-fiber exclusion.

**Order-Apery carry (`OAC`).** Status: conditional/open interface. On every
positive loss-ladder row, removable upper filters use the common normalized
positive mass

```math
S_+(F)=\sum_{x\in F}s_+(x),
\qquad
D\mid S_+(F)
\Longleftrightarrow
F\text{ is full-}D\text{ neutral}.
\tag{MW14.OAC1}
```

Decoded ideals lie on the exact rung ladder

```math
S_+(I_j)=G_0+jD.
\tag{MW14.OAC2}
```

A proper child is full zero exactly when the removed upper filter has mass
$rD$, $1\le r\le j$. The ER/MCC interface is:

```math
\mathrm{ER}:
\text{ no decoded no-wrap legal ideal represents a nontrivial positive cycle},
\tag{MW14.OAC3}
```

```math
\mathrm{MCC}:
I_j\text{ exposed cycle ideal}
\Longrightarrow
\left[
I_j\text{ directly excluded}
\ \text{or}
\exists F\subsetneq I_j:\ F\text{ upper},\ S_+(F)=rD,\ 1\le r\le j
\right].
\tag{MW14.OAC4}
```

The conditional closure theorem is therefore not an established exclusion:

```math
\mathrm{ER}\wedge\mathrm{MCC}\Longrightarrow\mathcal Z_{u,z}=\varnothing,
\qquad
\mathrm{ER}\text{ and }\mathrm{MCC}\text{ remain open hypotheses.}
\tag{MW14.OAC5}
```

**Signed descent polygon (`SDP`) and signed descent noncoprime (`SDN`).**
Status: non-closing signed obstruction and sheet-neutrality constraints.

These entries use the common descent rank $\delta(L)$. In the coprime signed
domain, the descent boundary, Brox source, bridge character, and Knight
boundary evaluation are one obstruction:

```math
\operatorname{Bd}_{\mathrm{desc}}(L;Y)
=(Y^z-1)\mathcal P_L(Y),
\qquad
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma^{-1})=0
\Longleftrightarrow
\text{signed closure class vanishes}.
\tag{MW14.SDP1}
```

Positive cap-free cycles require at least $41$ positive-gap sites under the
imported cycle-scale hypotheses:

```math
\text{nontrivial positive cycle}
\Longrightarrow
\delta(L)\ge41.
\tag{MW14.SDP2}
```

In the noncoprime sheet, write $\operatorname{ShChar}_D$ for the signed sheet
character evaluation, distinct from $\operatorname{Zero}_D$. Full positive
neutrality is

```math
\operatorname{ShChar}_D(\mathcal G_F^{\mathrm{sh}})\equiv0\pmod D
\Longleftrightarrow
D\mid S_+^{\mathrm{sh}}(F).
\tag{MW14.SDN1}
```

Reduced scalar cores are necessary but not sufficient:

```math
D\mid S_+^{\mathrm{sh}}(F)
\Longrightarrow
D_{\mathrm{red}}\mid S_+^{\mathrm{red}}(F),
\qquad
D_{\mathrm{red}}\mid S_+^{\mathrm{red}}(F)
\not\Longrightarrow
D\mid S_+^{\mathrm{sh}}(F).
\tag{MW14.SDN2}
```

**Negative determinant cycles (`NDC`).** Status: calibration/contrast, with a
complete low-descent $D<0$ classification. For $D<0$, integer admissibility
is an integral positive magnitude response:

```math
\mathsf A_a^{\mathrm{br}}\mu=-v,
\qquad
\nu_2(\mu_t)=H-L_t.
\tag{MW14.NDC1}
```

Proper cap descent preserves negative integral repayment exactly when the
cap character vanishes modulo $|D|$. The known low-descent negative cycles
are exhausted:

```math
\delta(L)\in\{0,1,2\}
\Longrightarrow
\text{cycle is }-1,-5,\text{ or }-17.
\tag{MW14.NDC2}
```

This is a signed contrast and calibration module; positive-mass inequalities
do not transfer to $D<0$.

**Wall unification (`WU`), reciprocal band/norm (`RBN`), and central bridge
(`CBR`).** Status: non-closing necessary bridge/cylinder constraints.

These workspaces retain cylinder, carry, reciprocal-cut, repayment, and
low-height source constraints:

```math
\forall w\in\{0,1\}^n,\quad
\exists!R(w)\in[0,2^n):
x\equiv R(w)\pmod{2^n}
\Longrightarrow
\text{first }n\text{ parities are }w.
\tag{MW14.WU1}
```

For hypothetical positive cycles with $n\ge505$, global phasewise lift-zero
gives

```math
0<X_j=R_j<2^n,
\qquad
\upsilon_j=\kappa_j=0
\tag{MW14.WU2}
```

at every cyclic phase, but this does not force the canonical bridge to be
zero. Reciprocal cuts satisfy exact two-sided closure equations

```math
2^By=3^kx+\rho(U),
\qquad
2^{n-B}x=3^{u-k}y+\rho(V),
\tag{MW14.RBN1}
```

and central-bridge repayment converts admissibility into exact quotient and
packing constraints such as

```math
\operatorname{plat}_{\mathrm K}(L)
\bigl(\operatorname{ht}(L)+\log u\bigr)
=\Omega(u)
\tag{MW14.CBR1}
```

for least-period positive admissible bridges in the proved scope. These are
necessary bridge-complexity and repayment conditions, not a completed
all-row zero exclusion.

**Tractability boundary (`TB`) and Catalan cofactor avoidance (`CCA`).**
Status: `TB` is a non-closing necessary gate; `CCA` is a complete subdomain
exclusion. The legal flat-core enumerator is an order-ideal specialization:

```math
\mathcal E^{\mathrm{flat}}_{u,z}(\mathbf Z)
=\mathbf Z^1\mathscr H_{P_{u,z}}
\left(T_g=\mathbf Z^{(\alpha_D-1)\alpha_D^g}\right),
\tag{MW14.TB1}
```

and the full-Apery complementary-resultant gate is necessary. The symbols
$R_2^{\mathrm{Ap}}$ and $R_3^{\mathrm{Ap}}$ denote the two complementary
resultants attached to the full-Apery flat-core gate:

```math
D\mid R_2^{\mathrm{Ap}},
\qquad
D\mid R_3^{\mathrm{Ap}}.
\tag{MW14.TB2}
```

Legal split-root saturation witnesses show that local resultant factors can
be supplied off the distinguished endpoint, so this is not a local separator:

```math
p^{v_p(D)}\mid
\gcd(R_2^{\mathrm{Ap}},R_3^{\mathrm{Ap}})
\not\Longrightarrow
\operatorname{EndRes}_D(L)=0.
\tag{MW14.TB3}
```

The Catalan cofactor module gives one complete infinite-row exclusion:

```math
(n,u,z)=(2u-1,u,u-1),\quad u\ge3
\Longrightarrow
\forall L\in\mathcal L_{u,u-1},\quad D\nmid\rho(w(L)).
\tag{MW14.CCA1}
```

It also supplies strict-record state and low-height bounds on the displayed
first surviving row, but those bounds are necessary cycle-facing constraints
unless paired with an independent exclusion theorem.

## 3. Compact Inactive And Failed-Route Register

This section records routes that should not be reopened as if undecided.
Each entry is retained at its exact mathematical stopping boundary.

### 3.1 Target-blind endpoint statistics

Endpoint-label translation preserves unanchored statistics while moving
zero:

```math
\text{unanchored statistics}
\not\Longrightarrow
0\notin \operatorname{EndRes}_D(\mathcal L_{u,z}).
\tag{MW14.62}
```

### 3.2 Fixed-modulus saturation and mixing

For fixed or small $M\mid D$, legal endpoint images are saturated or
asymptotically mixed at their proved scope. This does not scale to the
growing full determinant:

```math
\{E_M(I):I\in\mathcal J_{u,z}\}=\mathbb Z/M\mathbb Z
\quad(M\mid D,\ 1<M\le z)
\not\Longrightarrow \mathcal Z_{u,z}=\varnothing.
\tag{MW14.63}
```

### 3.3 Pair-carry and centered-core routes

Pair differences preserve only a difference inside an affine torsor and
erase the absolute carry denominator:

```math
\operatorname{Car}^{\mathbb Q}_{w^+}
-\operatorname{Car}^{\mathbb Q}_{w^-}
\quad\text{does not determine}\quad
\operatorname{Cof}_D(w^\pm).
\tag{MW14.64}
```

### 3.4 Scalar recutting and phase-blind summaries

Physical recutting preserves the canonical endpoint count and phase-blind
factor summaries can be translated without preserving the target label:

```math
\operatorname{CutCorr}_j(0)=N_{\mathrm{can},D}(0)
\quad\text{for all cuts }j.
\tag{MW14.65}
```

Thus recutting is not a new obstruction.

### 3.5 Carrier-complete reconstruction

Complete displacement state, cyclic carry-rank state, and saturated boundary
decoder state reconstruct the word or reject a carrier value. Without an
independent rejection theorem, they restate endpoint membership:

```math
\forall q,\quad |\operatorname{Fib}_K(q)\cap\mathcal Z_{u,z}|\le1
\qquad\text{but}\qquad
\exists q:\ |\operatorname{Fib}_K(q)\cap\mathcal Z_{u,z}|=1
\text{ is not excluded.}
\tag{MW14.66}
```

The distributive completion lattice and its unit endpoint edges prove that a
zero in a non-singleton fiber has a nonzero same-carrier neighbor. They do
not exclude an isolated zero vertex or produce a carrier-changing zero.

### 3.6 Standard affine-Borel closure

The standard affine-Borel and Hall closures classify legal weight bands and
rank data but do not define a canonical legal incidence map capable of
excluding the zero fiber:

```math
\text{standard }K_0,\ \operatorname{Ext},\ D^b\text{ data}
\not\Longrightarrow
\mathcal Z_{u,z}=\varnothing.
\tag{MW14.67}
```

### 3.7 Displayed-row branch exclusions

Displayed-row neutral-filter exclusions are exact inside supplied
containment/decoded-child hypotheses. The retained packet-facing bounds are
(MW14.RWZ2) and, in the stricter state, (MW14.44).

They do not force a second zero, force containment, or exclude the displayed
row.

### 3.8 SZA standalone-exclusion boundary

The Fourier, connector, window, one-level parent, and valuation-reset routes
remain insufficient as standalone exclusion mechanisms because their proved
outputs have one of the following packet-level forms:

```math
\text{unit edge increment},\qquad
\text{full cube-coordinate information demand},\qquad
\text{necessary congruence or residual state}.
\tag{MW14.SZA3}
```

None has the required exclusion form

```math
\forall L\in\mathcal L_{u,z},\qquad \operatorname{EndRes}_D(L)\ne0.
\tag{MW14.SZA4}
```

## 4. Current Open Interfaces

### 4.1 Positive coprime zero exclusion

The main open interface remains

```math
\boxed{
\forall(u,z)\text{ satisfying }(MW14.1),\quad
\mathcal Z_{u,z}=\varnothing.
}
\tag{MW14.69}
```

### 4.2 Positive signed projection to one-sided legal realization

The signed legal span and projection are exact. Open is a theorem that
couples them to nonnegative one-sided legal structure:

```math
F\in\operatorname{Span}^{\mathrm{leg}}_{u,z}
\quad\not\Longrightarrow_{\text{known}}\quad
F\text{ is a positive }0/1\text{ legal filter or decoded child.}
\tag{MW14.70}
```

### 4.3 Absolute target phase

Cut convolution and scalar recutting reduce every cut to the same endpoint
count. In the present notation, scalar recutting provides only

```math
\operatorname{CutCorr}_j(0)=N_{\mathrm{can},D}(0),
\tag{MW14.71}
```

so the missing implication has to use more than this equality:

```math
\text{legal support, absolute placement, or cyclic genealogy}
\Longrightarrow
N_{\mathrm{can},D}(0)=0.
\tag{MW14.O1}
```

### 4.4 Mechanical transport cover

Mechanical path transversals and transport covers are exact. Open is a
row-uniform theorem converting legal placement or cyclic genealogy into
failure of the required phase cover:

```math
|\mathcal C\cap\operatorname{Clean}_\ell(W)|\le1
\quad\text{plus legality}
\quad\not\Longrightarrow_{\text{known}}\quad
D\nmid\rho(W).
\tag{MW14.72}
```

### 4.5 Distinguished-zero carrier fork

The current exact fork is

```math
\begin{array}{ll}
\text{factorization:}&\text{all zeros are rigid monomer-dimers},\\
\text{nonfactorization:}&\text{some zero has a same-carrier nonzero alias}.
\end{array}
\tag{MW14.73}
```

Neither branch is excluded in general.

### 4.6 Boundary-completion rejection

The saturated boundary decoder gives at most one zero per completion fiber.
Call a carrier value unresolved when it is not rejected by the known
envelope:

```math
\operatorname{Hard}_{b,c}(q)
\iff
x(q)D\in[\rho^-(q),\rho^+(q)].
\tag{MW14.74}
```

Open is a structural theorem excluding every unresolved value in a
zero-complete saturated domain:

```math
\forall q,\quad
\operatorname{Hard}_{b,c}(q)
\Longrightarrow
\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}=\varnothing.
\tag{MW14.O2}
```

No current theorem supplies this implication.

Separately, (MW14.XRS32.5) rules out same-carrier descent between zeros. A
descent-based closure would therefore have to construct, for every zero to
which descent is applied, a proper legal zero below it with a different
$K_{b,c}$ value while preserving positivity, full-$D$ neutrality, and
decoding. No such carrier-changing construction is known.

### 4.7 Second zero, containment, and exchange mass

The surviving containment route requires a second canonical zero and a
one-sided exchange-component zero-sum:

```math
\text{second canonical zero}
\Longrightarrow
\text{canonical ballot containment}
\Longrightarrow
0\in\operatorname{ExSubMass}_D(W\mid V).
\tag{MW14.75}
```

Neither implication is forced by rotation multiplicity.

### 4.8 Signed and noncoprime closure

The signed and noncoprime branches remain separate:

```math
D<0
\quad\Longrightarrow\quad
\text{positive-mass order and neutral-filter inequalities are unavailable.}
\tag{MW14.76}
```

For the noncoprime branch, with the notation of (MW14.C9),

```math
D_{\mathrm{red}}\mid\rho(w)
\quad\text{is necessary, but a least-period survivor requires}\quad
D_{\mathrm{red}}D_{\mathrm{cof}}\mid\rho(w).
\tag{MW14.O3}
```

In sheeted mass coordinates this is the faithful full condition

```math
D\mid S_+^{\mathrm{sh}}(F),
\qquad
D_{\mathrm{red}}\mid S_+^{\mathrm{red}}(F)\text{ alone is insufficient.}
\tag{MW14.O4}
```

Positive primitive zero exclusion does not automatically prove either the
signed all-rank statement or the noncoprime full-determinant sheet statement.

### 4.9 Enriched categorical incidence

The standard affine-Borel and Hall objects in Section 2.6 are exact but
reconstructive. Open is either a canonical relation
$\mathcal I\subseteq\mathcal L_{u,z}\times\mathcal L_{u,z}$ satisfying
(MW14.BHC9) on a zero-complete legal domain, or a direct categorical rejection
predicate satisfying (MW14.C5). Existence of an incidence relation, or even of
a related pair with zero and nonzero endpoint residues, is not by itself an
exclusion theorem.
