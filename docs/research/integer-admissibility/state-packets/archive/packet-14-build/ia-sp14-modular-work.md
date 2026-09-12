# Integer Admissibility - Modular Packet 14 Working Draft

Status: adopted modular Packet-14 working surface; not the canonical Packet
14 body, not current, not frozen, and not approved for handoff.

## 1. General Setup

**Status.** Assignments are definitions; every other assertion is imported
proved at its displayed domain, except the open statement (MW14.O0).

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

All models below represent the same zero fiber.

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
 x\preceq_\Gamma y\Longleftrightarrow y-x\in\Gamma_{u,z},
\qquad
J(P):=\{I\subseteq P:y\in I,\ x\preceq_\Gamma y\Rightarrow x\in I\},
\qquad
\mathcal J_{u,z}:=J(P_{u,z}),
\tag{MW14.6a}
```

The imported legal-language theorem is the three-way bijection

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
\mathbf g(L):=(g_t(L))_{t\in\mathbb Z/u\mathbb Z},
\qquad
\delta(L):=\#\{t:g_t(L)>0\},
\qquad
r_{\mathrm{def}}(L):=\delta(L),
\qquad
w(L):=(1\,0^{g_0(L)})\cdots(1\,0^{g_{u-1}(L)}).
\tag{MW14.7}
```

The common-clock zero-prefix coordinate is

```math
\mathfrak p_t(L):=\sum_{s=0}^{t-1}g_s(L).
\tag{MW14.7a}
```

The canonical legal section $\mathcal L_{u,z}$ has endpoint residue and zero
predicate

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
&:=\left\{\!\!\left\{
\left[\sum_{C\in\mathscr F}S_+(C)\right]_D:
\varnothing\ne\mathscr F
\subseteq\operatorname{ExComp}(W\mid V)
\right\}\!\!\right\},
\qquad
W,V\in\operatorname{CanZero}_{u,z}(D),\quad W\ne V.
\end{aligned}
\tag{MW14.9b}
```

Here $\operatorname{Hasse}_{\mathrm{und}}$ is the undirected Hasse graph,
$\pi_0$ its components, and the double braces retain repeated residues.

Rotation preserves $\operatorname{EndRes}_D=0$, whereas canonicalization
identifies all roots of one primitive necklace with one legal ideal.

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
\qquad
m_{\mathrm{mech}}(n,u):=\frac{\rho_{\mathrm{mech}}}{D},
\tag{MW14.11a}
```

and

```math
\rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L)).
\tag{MW14.12}
```

For an ordinary finite cell set $A\subseteq P_{u,z}$, define its
unnormalized positive mass by $W_+(A):=24S_+(A)$.

**Imported proved (`SDN-R3a`).** On a positive noncoprime row, define

```math
d:=\gcd(n,u)>1,
\qquad
(n,u,z)=d(n_0,u_0,z_0),
\qquad
F\subseteq_{\mathrm{fin}}
\{(t,h):0\le t<u,\ 1\le h\le L_t\},
\qquad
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

```math
k_*(w):=\min\left\{k\in\{0,\ldots,n\}:
k+|w[0:k]|_1\ge\operatorname{CritDepth}(D)\right\},
\qquad
p_*(w):=w[0:k_*(w)],
\qquad
\sigma_*(w):=k_*(w)+|p_*(w)|_1,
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

```math
\left.
\begin{gathered}
w=ps,\quad \operatorname{ctype}_D(w)=\vartheta,\quad
(|p|,|p|_1,|s|,|s|_1)=(k,A,N,U),\\
x:=\rho(w)/D\in\mathbb Z_{>0}
\end{gathered}
\right\}
\Longrightarrow
x\equiv-3^{-A}\rho(p)\pmod{2^k},
\qquad
x\equiv2^{k-n}\rho(s)\pmod{3^U},
\tag{MW14.14}
```

Boundary jets use exact prefix and suffix coordinates:

```math
W\in\{0,1\}^n,\qquad |W|_1=u,\qquad
1\le b\le n,\quad 1\le c\le u,
\qquad
P_b(W):=W[0:b],
\qquad
j_c(W):=\min\{j:W_j=1,\ |W[j:n]|_1=c\},
\qquad
V_c(W):=W[j_c(W):n],
\qquad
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

This module collects shared canonical theorems.

**Status convention.** Every nondefinitional assertion in this module is
imported proved at its displayed domain.

**Imported proved (`IA-R1.0`).** Define the cyclic integer matrix $C$ by

```math
m\ge1,\qquad i\in\mathbb Z/m\mathbb Z,\qquad
A_i\in2^{\mathbb Z_{\ge0}},\qquad
B_i\in3^{\mathbb Z_{\ge0}},
\qquad
(C\mathbf x)_i=A_ix_{i+1}-B_ix_i,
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
=\begin{cases}
\displaystyle\frac1\delta
\binom{u-1}{\delta-1}
\binom{z-1}{\delta-1},&1\le\delta\le\min(u,z),\\[2mm]
0,&\text{otherwise}.
\end{cases}
\tag{MW14.15c}
```

**Imported proved coarea structure (`CBR-R3`).** Put

```math
t(r):=[z^{-1}r]_u,
\qquad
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

**Imported proved asymptotic plateau floor (`CBR-R5`).** For hypothetical
coprime positive cycles with $u\to\infty$,

```math
\operatorname{plat}_{\mathrm K}(L)
:=1+\#\{1\le r<u:L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\},
\qquad
\operatorname{plat}_{\mathrm K}(L)
\ge(\sqrt{\log_2 3}-o(1))\sqrt u.
\tag{MW14.15g}
```

**Imported proved cycle-support floors (`SDP-R18l`).** In the coprime bridge
domain, a hypothetical nontrivial positive cycle obeys

```math
\sigma(L)\ge1867,
\qquad
b_{\min}(I(L)):=|\operatorname{Min}_{\Gamma}(I(L))|\ge934.
\tag{MW14.15h}
```

The larger historical row-size decimals are certificate-level context and
are not repeated here.

**Computer-assisted proved complete singleton exclusion (`CRF-R45`).** If
$e_p$ is the unit bridge vector, then on every positive row

```math
L=e_p\in\mathcal L_{u,z}
\Longrightarrow
D\nmid\rho(w(L)).
\tag{MW14.15i}
```

This excludes only legal singleton bridges, not arbitrary low-support or
low-height profiles.

The legal, mass, endpoint, carry, residual, and necklace models share the
zero fiber

```math
L\in\mathcal Z_{u,z}
\Longleftrightarrow
D\mid\rho(w(L))
\Longleftrightarrow
\rho(w(L))=xD\text{ for some }x\in\mathbb Z_{>0}.
\tag{MW14.16}
```

### 2.2 Endpoint Image Tractability module (`EIS`)

**Role.** `EIS` supplies endpoint, legal-Pascal, carry, rooted-ball, and
target-statistic structure; target-blind data appear only as limitations.

**Imported proved (`EIS-R1`).** For a rooted word $w\in\{0,1\}^n$ with
$|w|_1=u$, define

```math
w^{(j)}:=w_j\cdots w_{n-1}w_0\cdots w_{j-1},
\qquad
k_j:=|w[0:j]|_1,
\qquad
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

It presents the same full-$D$ zero fiber but is not the raw rooted residue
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

The rational carry torsor is exact:

```math
F\in\mathbb Q[X],
\qquad
\operatorname{den}(F):=\min\{c\in\mathbb Z_{>0}:cF\in\mathbb Z[X]\},
\qquad
\operatorname{Car}^{\mathbb Q}_w
=\operatorname{NumDD}_w
+\frac{\rho(w)}D\operatorname{CarKer}_{n,u}
\in\mathbb Q_{>0}[X],
\qquad
\operatorname{den}(\operatorname{Car}^{\mathbb Q}_w)
=\frac D{\gcd(D,\rho(w))}.
\tag{MW14.22}
```

**Imported proved (`EIS-R27a`).** For an oriented distinct pair in one
full-$D$ residue fiber,

```math
\begin{aligned}
w^+&\ne w^-,\qquad
[\rho(w^+)]_D=[\rho(w^-)]_D,\qquad
q:=\frac{\rho(w^+)-\rho(w^-)}D\in\mathbb Z_{>0},\\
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

Its exact saturated direct-sum complement is (MW14.24f).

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

**Imported proved (`EIS-R34`--`EIS-R34d`).** Put

```math
w\in\{0,1\}^n,\qquad |w|_1=u,\qquad
R\in\mathbb Z_{\ge0},\qquad R\le\frac{D-1}{2},
\qquad
\operatorname{cent}_D(y):=
\text{the unique }r\in(-D/2,D/2]\text{ with }r\equiv y\pmod D,
\qquad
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

### 2.3 Cross-Row Structure module (`XRS`)

**Role.** `XRS` supplies cross-row arithmetic, temporal channels, physical
cuts, target-state reconstruction, support carriers, and boundary completion.

**Status.** Nondefinitional assertions are imported proved at their displayed
domains unless marked conditional or negative.

**Imported proved (`XRS-R19`).** For a temporal block $B=[t_0,t_1)$ and a
bridge segment $(L_t)_{t_0\le t\le t_1}$, put

```math
u(B):=t_1-t_0,
\qquad
A_B:=\sum_{t=t_0}^{t_1-1}a_t,
\qquad
n(B;h_-,h_+):=u(B)+A_B+h_--h_+,
\qquad
g_t^B(L):=a_t+L_t-L_{t+1},
\qquad
W_B(L):=\prod_{t=t_0}^{t_1-1}(1\,0^{g_t^B(L)}),
\\
\operatorname{AttNum}_B(h_-,h_+)
:=\left\{\rho(W_B(L)):
L_{t_0}=h_-,\ L_{t_1}=h_+,\
g_t^B(L)\in\mathbb Z_{\ge0}\right\}.
\tag{MW14.26}
```

Temporal channels compose exactly by endpoint height:

```math
\operatorname{AttNum}_{B_1B_2}(h_0,h_2)
=\bigcup_{h_1\in\mathbb Z_{\ge0}}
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

**Imported proved (`XRS-R20`).** For a binary cut $W=UV$ and
$x\in\mathbb Z$, zero full-word defect is equivalent to

```math
\operatorname{Def}_x(UV)=0
\iff
\frac{\operatorname{Def}_x(U)}{2^{|U|}}
=-\frac{\operatorname{Def}_x(V)}{3^{|V|_1}}
=\operatorname{Disp}_x(U)\in\mathbb Z.
\tag{MW14.28}
```

**Imported proved negative boundary (`XRS-R21`).** Two-phase temporal suffix
channels can have unbounded backward multiplicity. Define

```math
a_{t_0},a_{t_0+1}\in\{0,1\},\qquad h\in\mathbb Z_{\ge0},\qquad
N:=2+a_{t_0}+a_{t_0+1}+h,
\qquad
\operatorname{BackTrace}_h(x)
:=\left\{
-\frac{y-x(2^N-9)}9:
y\in\operatorname{AttNum}_{[t_0,t_0+2)}(h,0),\quad
9\mid y-x(2^N-9)
\right\},
\tag{MW14.28a0}
```

Every $x\in\mathbb Z$ satisfying

```math
x\,2^N\equiv3+2^{1+a_{t_0}+h}\pmod9,
\tag{MW14.28a}
```

has an exact backward trace obeying

```math
|\operatorname{BackTrace}_h(x)|
\ge\left\lfloor\frac{h+a_{t_0}}{6}\right\rfloor+1.
\tag{MW14.28b}
```

Unbounded one-seam multiplicity neither activates the zero fiber nor gives
simultaneous compatibility across seams.

**Imported proved (`XRS-R22` and `XRS-R24`).** Define

```math
\begin{aligned}
m_t&:=t+U_t=\lfloor tn/u\rfloor\quad(0\le t<u),\\
\operatorname{CanWord}_{u,z}&:=\{w(L):L\in\mathcal L_{u,z}\},\\
&1\le j<n,\qquad 1\le k\le u,\\
\mathcal P_{j,k}^{\mathrm{can}}
&:=\left\{P\in\{0,1\}^j:
|P|_1=k,\ P\text{ has one-positions }
0=p_0<\cdots<p_{k-1},\ p_t\le m_t\right\},\\
\mathcal S_{j,k}^{\mathrm{can}}
&:=\left\{V\in\{0,1\}^{n-j}:
|V|_1=u-k,\ V\text{ has relative one-positions }
q_0<\cdots<q_{u-k-1},\ j+q_s\le m_{k+s}\right\}.
\end{aligned}
\tag{MW14.29a}
```

Empty one-position conditions are vacuous. Canonical physical cuts factor
the legal language exactly:

```math
\operatorname{CanWord}_{u,z}
=\bigsqcup_{k=1}^u
\mathcal P_{j,k}^{\mathrm{can}}
\mathcal S_{j,k}^{\mathrm{can}}.
\tag{MW14.29}
```

For $P\in\mathcal P_{j,k}^{\mathrm{can}}$ and
$V\in\mathcal S_{j,k}^{\mathrm{can}}$, define the anchored residues by

```math
\alpha_{j,k}(P):=[3^{u-k}\rho(P)]_D,
\qquad
\beta_j(V):=[2^j\rho(V)]_D.
\tag{MW14.29b}
```

The affine concatenation identity gives

```math
[\rho(PV)]_D=[\alpha_{j,k}(P)+\beta_j(V)]_D,
\tag{MW14.29c}
```

Define the canonical endpoint count and the cut correlation directly by

```math
\begin{aligned}
N_{\mathrm{can},D}(\zeta)
&:=\#\{W\in\operatorname{CanWord}_{u,z}:[\rho(W)]_D=\zeta\},\\
\operatorname{CutCorr}_j(\zeta)
&:=\#\left\{(k,P,V):
\begin{array}{l}
1\le k\le u,\ P\in\mathcal P_{j,k}^{\mathrm{can}},\
V\in\mathcal S_{j,k}^{\mathrm{can}},\\
[\alpha_{j,k}(P)+\beta_j(V)]_D=\zeta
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

All scalar cuts reproduce the endpoint count; a genuine cut theorem needs an
additional target-labelled anchor predicate. Recutting alone gives only

```math
\operatorname{CutCorr}_j(0)=0
\iff
N_{\mathrm{can},D}(0)=0,
\tag{MW14.X3}
```

which is equivalent to the original zero-fiber question.

**Imported proved but reconstructive (`XRS-R23`).** Exact target state
reconstructs the word:

```math
\begin{gathered}
\left.
\begin{array}{c}
B\in\{0,1\}^m,\quad |B|_1=k,\quad y,y'\in\mathbb Z,\\
T_B(y)=y'
\end{array}
\right\}
\Longrightarrow
\rho(B)=2^my'-3^ky,\\[1mm]
y_0=y_n>0,\quad
b_j:=[y_j]_2,\quad
2y_{j+1}=3^{b_j}y_j+b_j\ (0\le j<n),\quad
\sum_{j=0}^{n-1}b_j=u
\Longrightarrow
(y_j)_{j=0}^n\text{ determines }W=b_0\cdots b_{n-1}.
\end{gathered}
\tag{MW14.32}
```

Complete displacement, carry rank, and seam states are zero-reconstructive,
not rejecting, carriers in the sense of (MW14.C3)--(MW14.C4).

For $0\le t<u$, the actual physical one-positions and temporal support are

```math
p_t(L):=m_t-L_t,
\qquad
\mathbf p(L):=(p_t(L))_{0\le t<u},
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

For cyclic indices, define

```math
W\in\{0,1\}^n,
\qquad
\operatorname{Cyc}_\ell(W;s):=(W_s,\ldots,W_{s+\ell-1}),
\qquad
p_W^{\mathrm{cyc}}(\ell)
:=\#\left\{
\operatorname{Cyc}_\ell(W;s):s\in\mathbb Z/n\mathbb Z
\right\}.
\tag{MW14.32d0}
```

Its components are the exact mechanical rooted-factor fibers:

```math
|\pi_0(\mathcal G_\ell^{\mathrm{mech}})|=\ell+1,
\qquad
\operatorname{Cyc}_\ell(w_{\mathrm{mech}};s)
=\operatorname{Cyc}_\ell(w_{\mathrm{mech}};t)
\iff
s,t\text{ lie in the same component of }
\mathcal G_\ell^{\mathrm{mech}},
\qquad
|\mathcal B_\ell^{\mathrm{mech}}\cap\mathcal C|=1
\quad(\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})).
\tag{MW14.32i}
```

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

The strict upper-record row used by the displayed-row statements below is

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

**Imported proved (`XRS-R25`).** On the displayed row,

```math
1\le j<n,\quad1\le k\le u,\quad
P\in\mathcal P_{j,k}^{\mathrm{can}},\quad
V\in\mathcal S_{j,k}^{\mathrm{can}},
\qquad
[\alpha_{j,k}(P)+\beta_j(V)]_D=0
\Longrightarrow
\operatorname{EditSpan}_{\mathrm{mech}}(PV)
\ge s_{\mathrm{abs}}.
\tag{MW14.XRS25.1}
```

The localized form is

```math
0\le a\le j,\quad0\le b\le n-j,\quad
P[0:j-a]=w_{\mathrm{mech}}[0:j-a],\quad
V[b:n-j]=w_{\mathrm{mech}}[j+b:n],
\qquad
a+b<s_{\mathrm{abs}}
\Longrightarrow
[\alpha_{j,k}(P)+\beta_j(V)]_D\ne0.
\tag{MW14.XRS25.2}
```

This excludes only the displayed localized family. It does not prove
typewise support separation, control edits in two or more separated bands,
or exclude the row.

**Imported proved (`XRS-R26a`--`XRS-R26b`).** On every positive coprime row,

```math
W\in\{0,1\}^n,\quad1\le\ell<n,\quad
p_W^{\mathrm{cyc}}(\ell)=n
\Longrightarrow
|\mathcal C\cap\operatorname{Clean}_\ell(W)|\le1
\quad
(\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})).
\tag{MW14.XRS26.1}
```

If the nonempty edit set has complementary cyclic clean gaps of cardinalities
$g_1,\ldots,g_B$, and $(x)_+:=\max(x,0)$, then

```math
|\operatorname{Clean}_\ell(W)|
=\sum_{i=1}^B(g_i-\ell+1)_+.
\tag{MW14.XRS26.2}
```

On the displayed row, target alignment of a canonical cut pair implies
maximal complexity at $\ell_0$ and hence

```math
[\alpha_{j,k}(P)+\beta_j(V)]_D=0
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

**Imported proved (`XRS-R26c`--`XRS-R26d`).** On every positive coprime row,

```math
L\in\mathcal L_{u,z}\setminus\{0\}
\Longrightarrow
\{m_{a_i}-1,m_{b_i}\}
\subseteq\operatorname{Edit}_{\mathrm{mech}}(w(L)),
\qquad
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

The cover is necessary, not sufficient, and is strictly stronger than the
one-band edit-span theorem: a legal displayed-row counterexample satisfies

```math
|\mathcal C\cap
\operatorname{Clean}_{\ell_0}(w(L))|\ge2,
\qquad
\operatorname{EditSpan}_{\mathrm{mech}}(w(L))
>\ell_0>s_{\mathrm{abs}}.
\tag{MW14.XRS26.8}
```

The first inequality violates (MW14.XRS26.1), although the one-band edit-span
bound does not apply.

**Imported proved (`XRS-R27`).** The fixed-support extrema are

```math
S=\bigsqcup_{i=1}^c[a_i,b_i],\qquad
\mathcal F_{\mathrm{supp}}(S)\ne\varnothing,
\qquad
L_S^{\min}=\mathbf1_S,
\qquad
L_{S,t}^{\max}
=\begin{cases}
1+U_t-U_{a_i},&a_i\le t\le b_i,\\
0,&t\notin S.
\end{cases}
\tag{MW14.XRS27.1}
```

The remaining fixed-support structure is

```math
\mathcal F_{\mathrm{supp}}(S)
\text{ is connected by legal support-preserving unit moves},
\\
L,K\in\mathcal F_{\mathrm{supp}}(S)
\Longrightarrow
\operatorname{PhaseCov}_\ell(L)=\operatorname{PhaseCov}_\ell(K),
\quad
\operatorname{SuppPhaseCov}_\ell(L)=\operatorname{SuppPhaseCov}_\ell(K),
\\
L,K\text{ adjacent in }\mathcal F_{\mathrm{supp}}(S)
\Longrightarrow
\operatorname{EndRes}_D(L)-\operatorname{EndRes}_D(K)
\in(\mathbb Z/D\mathbb Z)^\times.
\tag{MW14.XRS27.2}
```

The singleton fibers are characterized exactly by

```math
|\mathcal F_{\mathrm{supp}}(S)|=1
\Longleftrightarrow
U_t=U_{a_i}
\quad(a_i\le t\le b_i),
\\
|\mathcal F_{\mathrm{supp}}(S)|=1
\Longrightarrow
\mathcal F_{\mathrm{supp}}(S)=\{\mathbf1_S\},
\quad
b_i-a_i+1\in\{1,2\},
\qquad
[a,a+1]\text{ legal}\Longleftrightarrow(a_{a-1},a_a)=(1,0).
\tag{MW14.XRS27.3}
```

These are the rigid height-one monomer--dimer bridges.

**Imported proved (`XRS-R28`).** On the displayed row there is a legal
fixed-support cube

```math
\mathcal C_\star\subseteq
\mathcal F_{\mathrm{supp}}([2,u-1]),
\qquad
\mathcal C_\star\cong\{0,1\}^{z-2},
\qquad
\mathcal A_{\ell_0}^{\mathrm{tr}}(L)=\mathbb Z/n\mathbb Z
\quad(L\in\mathcal C_\star),
\\
\operatorname{PhaseCov}_{\ell_0}(L)
=\operatorname{PhaseCov}_{\ell_0}(K),
\qquad
\operatorname{SuppPhaseCov}_{\ell_0}(L)
=\operatorname{SuppPhaseCov}_{\ell_0}(K)
\quad(L,K\in\mathcal C_\star),
\\
L,K\text{ cube-adjacent in }\mathcal C_\star
\Longrightarrow
\operatorname{EndRes}_D(L)-\operatorname{EndRes}_D(K)
\in(\mathbb Z/D\mathbb Z)^\times.
\tag{MW14.XRS28.1}
```

There also exist distinct rigid singleton-support bridges $L,L'$ with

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

Its authorized domains and fibers are

```math
\Omega_{b,c}=\mathcal L_{u,z}
\quad\text{or}\quad
\mathcal Z_{u,z}\subseteq\Omega_{b,c}
=\operatorname{SuppPhaseCov}_\ell^{-1}
(\operatorname{SuppPhaseCov}_\ell(\Omega_{b,c})),
\qquad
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

```math
L\in\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z},
\qquad
x_L:=\frac{\rho(w(L))}{D}
\Longrightarrow
x_L\equiv\operatorname{PrefState}_b(P)\pmod{2^b},
\qquad
x_L\equiv\operatorname{SufState}_c(V)\pmod{3^c},
\qquad
1\le x_L\le m_{\mathrm{mech}}(n,u).
\tag{MW14.XRS30.1}
```

Hence, when $2^b3^c>m_{\mathrm{mech}}(n,u)$,

```math
\begin{aligned}
x(q)=0\text{ or }x(q)>m_{\mathrm{mech}}(n,u)
&\Longrightarrow
\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}=\varnothing,\\
1\le x(q)\le m_{\mathrm{mech}}(n,u)
&\Longrightarrow
\frac{\rho(w(L))}{D}=x(q)
\quad
(L\in\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}).
\end{aligned}
\tag{MW14.XRS30.2}
```

This is quotient pinning on the zero fiber, not injectivity of the boundary
jet on the full legal language.

On the displayed row, let $(\sigma_t)$ label the cube in (MW14.XRS28.1).
Then

```math
\mathcal C_{\mathrm{tail}}
:=\{L\in\mathcal C_\star:
\sigma_t(L)=0\ (u-48\le t<u)\},
\qquad
V_{48}(w(L))=V_\star\quad(L\in\mathcal C_{\mathrm{tail}}),
\qquad
\dim\mathcal C_{\mathrm{tail}}=z-30,
\qquad
m_{\mathrm{mech}}(n,u)<2^{75}
<\operatorname{SufState}_{48}(V_\star)<3^{48},
\qquad
\mathcal C_{\mathrm{tail}}\cap\mathcal Z_{u,z}=\varnothing.
\tag{MW14.XRS30.3}
```

On the same row, the alternative reduction is conditional:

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
\le m_{\mathrm{mech}}(n,u)
\right].
\tag{MW14.XRS30.4}
```

It leaves a finite terminal language and does not exclude that language.

**Imported proved (`XRS-R31`).** Every nonempty completion fiber satisfies

```math
\operatorname{CompFib}_{b,c}(q)
\text{ is a finite distributive lattice under coordinatewise }(\min,\max),
\qquad
\text{with connected cover moves}\qquad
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
$2^b3^c>m_{\mathrm{mech}}(n,u)$. Fixed-composition injectivity gives

```math
\operatorname{NumDec}_{n,u,D}(x):=
\text{the unique }W_x\in\{0,1\}^n
\text{ with }|W_x|_1=u,\ \rho(W_x)=xD,
\qquad
(\text{when it exists}),\qquad
L_x:=\text{its canonical legal bridge when one exists},
\\
\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}
=
\begin{cases}
\{L_{x(q)}\},&
\begin{array}{l}
1\le x(q)\le m_{\mathrm{mech}}(n,u),\\
\operatorname{NumDec}_{n,u,D}(x(q))\text{ exists},\\
L_{x(q)}\text{ is canonical legal and }K_{b,c}(L_{x(q)})=q,
\end{array}\\[3mm]
\varnothing,&\text{otherwise}.
\end{cases}
\tag{MW14.XRS32.1}
```

In particular, $K_{b,c}$ is zero-reconstructive. On the accepted decoder
domain, the following partial map is idempotent:

```math
\operatorname{JetRetr}_{b,c}(q):=K_{b,c}(L_{x(q)}),
\qquad
\operatorname{im}\operatorname{JetRetr}_{b,c}
=\operatorname{Fix}\operatorname{JetRetr}_{b,c}
=K_{b,c}(\mathcal Z_{u,z}),
\qquad
\operatorname{dom}\operatorname{JetRetr}_{b,c}=\varnothing
\iff\mathcal Z_{u,z}=\varnothing.
\tag{MW14.XRS32.2}
```

The decoder therefore restates row exclusion, exhibits nonfactorization, or
reconstructs a singleton zero fiber.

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

Thus neutral descent must change $K_{b,c}$ while preserving positivity,
legality, neutrality, and decoding; the contract (MW14.O1) is open.

### 2.4 Root-Word Zero Exclusion module (`RWZ`)

**Role.** `RWZ` supplies zero-specific rotation, containment, mechanical
factor, edit-dispersion, and absolute-phase constraints.

**Status.** Nondefinitional assertions are imported proved at their displayed
domains unless marked conditional or open.

**Imported proved (`RWZ-R1`--`RWZ-R3`).** Adjacent rotations detect zeros:

```math
\operatorname{rot}(w_0\cdots w_{n-1})
:=w_1\cdots w_{n-1}w_0,
\qquad
\rho(\operatorname{rot}(w))\equiv\rho(w)\pmod D
\iff
\rho(w)\equiv0\pmod D.
\tag{MW14.38}
```

For an actual integral orbit,

```math
(x_t)_{t\in\mathbb Z/u\mathbb Z},
\qquad
\operatorname{Past}_s(\mathbf g;t):=(g_{t-s},\ldots,g_{t-1}),
\qquad
\operatorname{Past}_s(\mathbf g;t)=\operatorname{Past}_s(\mathbf g;t')
\Longrightarrow
3^s\mid x_t-x_{t'}.
\tag{MW14.39}
```

**Imported proved (`RWZ-R27`).** Canonical-root containment is exactly

```math
\exists\,W,V\in\operatorname{CanZero}_{u,z}(D):
I_V\subsetneq I_W
\iff
\exists\,W,V\in\operatorname{CanZero}_{u,z}(D),\ W\ne V:
0\in\operatorname{ExSubMass}_D(W\mid V).
\tag{MW14.42}
```

**Imported proved (`RWZ-R28`).** Exchange-component masses satisfy

```math
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),\quad W\ne V,\quad
\mathscr F,\mathscr G\subseteq\operatorname{ExComp}(W\mid V),\\
\sum_{C\in\mathscr F}S_+(C)=\sum_{C\in\mathscr G}S_+(C)
\Longleftrightarrow\mathscr F=\mathscr G,
\qquad
\sum_{C\in\mathscr F}S_+(C)\ge2^{|\mathscr F|}-1.
\end{gathered}
\tag{MW14.43}
```

This forces neither a second zero nor an exchange zero-sum.

**Imported proved (`RWZ-R30`).** On the displayed strict-record row, a
supplied decoded positive full-$D$ containment satisfies

```math
W,V\in\operatorname{CanZero}_{u,z}(D),\quad
I_V\subsetneq I_W,\quad
F:=I_W\setminus I_V,\quad
k:=|\operatorname{Min}_{\Gamma}(F)|
\Longrightarrow
k\ge23.
\tag{MW14.44}
```

**Imported proved (`RWZ-R31`).** The mechanical word has exact cyclic factor
complexity

```math
p_{w_{\mathrm{mech}}}^{\mathrm{cyc}}(\ell)=\ell+1
\qquad(1\le\ell<n).
\tag{MW14.45}
```

```math
1\le\ell<n,\qquad
s:=\operatorname{EditSpan}_{\mathrm{mech}}(W)\ge1,\qquad
s+\ell-1\le n
\Longrightarrow
p_W^{\mathrm{cyc}}(\ell)\le s+2\ell.
\tag{MW14.46}
```

On the displayed row, every affine identity word has

```math
\operatorname{EditSpan}_{\mathrm{mech}}(W)
\ge s_{\mathrm{abs}}.
\tag{MW14.47}
```

**Imported proved (`RWZ-R33`).** At $\ell_0=z+24$ on the displayed row, the
mechanical absolute-phase graph has anchored factor fibers of sizes

```math
|\mathcal C|\in\{2,7,9\}
\qquad
(\mathcal C\in\pi_0(\mathcal G_{\ell_0}^{\mathrm{mech}})).
\tag{MW14.48}
```

### 2.5 Sparse Zero-Avoidance module (`SZA`)

**Imported proved but non-closing (`SZA-R23`).** Canonical-cube increments
and information lower bounds do not independently exclude zero.

For a canonical legal cube based at $L$, define

```math
|\mathcal A(L)|=\delta(L)-1,
\qquad
\sigma\in\{0,1\}^{\mathcal A(L)},
\qquad
\sigma_t:=0\quad(t\notin\mathcal A(L)),
\qquad
L_t^\sigma=L_t+\sigma_t,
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

Cube increments are units modulo $D$, so zeros form an independent set on
each cube graph. For $k\not\equiv0\pmod D$, define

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
algebraically closed field $k$ of characteristic zero. For the affine Borel
$B^{\mathrm{aff}}:=\mathbb G_a\rtimes\mathbb G_m$, let
$\operatorname{Shift}_{\mathrm{wt}}$ be the weight-one shift and
$\operatorname{Tensor}_{\mathrm{std}}$ tensor by its standard representation.
Define

```math
(a,b)\in\mathbb Z\times\mathbb Z_{\ge0},\qquad u+a-b\ge0,
\qquad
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

Let $\operatorname{ch}:K_0(\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}))
\overset{\sim}{\longrightarrow}\mathbb Z[X]$ be the weight character.

The coefficient firewall is exact. With $A:=\mathbb Z[1/6]$,

```math
A/DA\cong\mathbb Z/D\mathbb Z,
\qquad
\frac{\rho(w)}D\in A
\iff D\mid\rho(w)
\iff\frac{\rho(w)}D\in\mathbb Z.
\tag{MW14.55}
```

`BHC-R4` supplies the positive zero-word object

```math
D\mid\rho(w)
\Longrightarrow
\operatorname{CarObj}_w\in
\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}),
\qquad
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

The extension-additive Karoubi closure has indecomposable Hall wedge

```math
\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}
:=\left\langle\operatorname{Gen}^{\mathrm{leg}}_{u,z}\right\rangle_{
\mathrm{ext},\oplus,\mathrm{summands}},
\qquad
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

For a rooted zero word and $j\le n-2$, the Hall-interior criterion is

```math
\operatorname{CarBlk}_w(j):=
\text{the physical phase-}j\text{ summand of }\operatorname{CarObj}_w,
\qquad
\operatorname{ones}_{\le j}(w):=\#\{0\le i\le j:w_i=1\},
\qquad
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

Their split canonical rerooting preserves absolute channel labels and the
transported tensor multifiltration, returning every label after one circuit.

The cyclic carry ranks obey

```math
R_t:=\dim(\operatorname{PhCar}^{\mathrm{clr}}_t(w))_{\mathrm{wt}=0},
\qquad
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

**Imported proved but non-closing (`SSR-R1`--`SSR-R5`).** For
$L\in\mathcal L_{u,z}\setminus\{0\}$, put

```math
H:=\operatorname{ht}(L):=\max_tL_t\in\{1,\ldots,z\},
\qquad
(\mathsf A\mathbf x)_t:=2^{a_t+1}x_{t+1}-3x_t,
\qquad
G:=\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z.
\tag{MW14.SSR0}
```

Its superlevel masks are

```math
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
1\le h\le H,\quad t\in\mathbb Z/u\mathbb Z.
\tag{MW14.SSR1}
```

They satisfy exactly

```math
\mathbf e^{[h+1]}\le\mathbf e^{[h]},
\qquad
e_{t+1}^{[h+a_t]}\le e_t^{[h]}
\quad(h\ge1),
\qquad
e_0^{[h]}=0,
\qquad
\mathbf e^{[H]}\ne0,
\tag{MW14.SSR2}
```

with $e_t^{[j]}:=0$ for $j>H$. These conditions are equivalent to the
nonzero legal bridge:

```math
L_t\longmapsto e_t^{[h]}=\mathbf1_{\{L_t\ge h\}},
\qquad
\mathbf e^\bullet\longmapsto L_t=\sum_{h=1}^He_t^{[h]}.
\tag{MW14.SSR3}
```

Define the class walk and the canonical snap section by

```math
g^{[0]}:=-[\mathbf1],
\qquad
g^{[h]}:=[\mathbf e^{[h]}]+2g^{[h-1]}\in G.
\tag{MW14.SSR4}
```

```math
\sigma_{\mathrm{snap}}:
G\longrightarrow
\mathsf A((-1/2,1/2)^u)\cap\mathbb Z^u,
\qquad
[\sigma_{\mathrm{snap}}(g)]=g.
\tag{MW14.SSR4a}
```

The masks determine the residual and vertical-carry vectors uniquely:

```math
\mathbf q^{[h]}:=\sigma_{\mathrm{snap}}(g^{[h]}),
\quad(0\le h\le H),
\qquad
\mathbf s^{[h]}
:=\mathsf A^{-1}
(\mathbf e^{[h]}+2\mathbf q^{[h-1]}-\mathbf q^{[h]})
\in\mathbb Z^u
\quad(1\le h\le H).
\tag{MW14.SSR4b}
```

The mask obstruction is the terminal class

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
:=
\left[
2^H\mathbf1
-\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
\right]
=-g^{[H]}\in G.
\tag{MW14.SSR5}
```

Hence

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0
\Longleftrightarrow
\mathbf q^{[H]}=0
\Longleftrightarrow
L\in\mathcal Z_{u,z}.
\tag{MW14.SSR5a}
```

For $0\le k<H$, terminal vanishing gives

```math
L\in\mathcal Z_{u,z}
\Longrightarrow
\sum_{h=k+1}^H2^{H-h}[\mathbf e^{[h]}]
=-2^{H-k}g^{[k]},
\qquad
\operatorname{ord}_G(2^jg)=\operatorname{ord}_G(g)
\quad(g\in G,\ j\ge0).
\tag{MW14.SSR6}
```

Thus a height cut transports obstruction without decreasing its order.
Using $J_h$ and $\partial_z$ from (MW14.15d)--(MW14.15e),

```math
B(L):=\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L),
\qquad
2H\le B(L)\le2z.
\tag{MW14.SSR7}
```

Every one-event-per-level set therefore satisfies

```math
X\subseteq\{1,\ldots,H\}
\Longrightarrow
|X|-B(L)\le-H<0.
\tag{MW14.SSR7a}
```

Consequently

```math
\left[
\mathbf e^\bullet\mapsto
\left(
(g^{[h]},\mathbf q^{[h]})_{h=0}^H,
(\mathbf s^{[h]})_{h=1}^H
\right)
\text{ uniquely}
\right]
\ \lor\
\left[|X|<B(L)\right]
\not\Longrightarrow
\mathcal Z_{u,z}=\varnothing.
\tag{MW14.SSR8}
```

**Imported proved but non-closing (`AOP-R1`, `AOP-R2`, `AOP-R8`,
`AOP-R21`, `AOP-R28`, `AOP-R29`).** Let

```math
T_0(x):=\frac x2,
\qquad
T_1(x):=\frac{3x+1}{2},
\qquad
T_v(x):=\frac{3^{|v|_1}x+\rho(v)}{2^{|v|}}
\quad(v\in\{0,1\}^r,\ r\ge1),
\qquad
\lambda_3:=\log_2 3,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\Lambda_{n,u}:=2^{\varepsilon_{n,u}}=\frac{2^n}{3^u}.
\tag{MW14.AOP1}
```

For a nontrivial least-period positive cycle, put

```math
\mathcal C:=(x_j)_{j\in\mathbb Z/n\mathbb Z},\qquad
x_0=x_{\min},\qquad x_{j+1}=T_{w_j}(x_j),\qquad
L:=\text{the canonical legal bridge of the necklace of }w,
\qquad
\mathcal O:=\{x_j:w_j=1\},
\qquad
x_{\min}:=\min_jx_j>1,
\qquad
r_{\mathrm{def}}(L)
=\#\{t:g_t(L)>0\}\ge92.
\tag{MW14.AOP2}
```

The strongest retained elementary odd-state spacing and product bounds are

```math
3\nmid x\quad(x\in\mathcal C),
\qquad
\mathcal O=\{x_{(0)}<\cdots<x_{(u-1)}\},
\qquad
x_{(q)}\ge x_{\min}+3q-1
\quad(0\le q<u),
\tag{MW14.AOP3}
```

```math
\Lambda_{n,u}
=\prod_{x\in\mathcal O}\left(1+\frac1{3x}\right),
\qquad
\Lambda_{n,u}^{9}
<1+\frac{3u}{x_{\min}-5/2}.
\tag{MW14.AOP3a}
```

For its coefficient first hit, define

```math
K(j):=|P_j(w)|_1,
\qquad
N:=\min\{j\ge1:j-K(j)\lambda_3>0\},
\qquad
K:=K(N),
\qquad
p_{\mathrm{FH}}:=P_N(w).
\tag{MW14.AOP5}
```

Then

```math
N=\lceil K\lambda_3\rceil,
\qquad
\varepsilon_{N,K}:=N-K\lambda_3\in(0,1),
\qquad
D_K:=2^N-3^K.
\tag{MW14.AOP5a}
```

Define

```math
\operatorname{Lift}_K(p_{\mathrm{FH}})
:=\min\left\{r\in\{1,\ldots,D_K\}:
r\equiv3^{-K}\rho(p_{\mathrm{FH}})\pmod{D_K}\right\},
\qquad
x_{\max}^{\mathrm{FH}}(p_{\mathrm{FH}})
:=
\frac{
\rho(p_{\mathrm{FH}})
-2^N\operatorname{Lift}_K(p_{\mathrm{FH}})
}{D_K}\in\mathbb Z.
\tag{MW14.AOP6}
```

Every $(x,e)\in\mathbb Z_{>0}^2$ satisfying
$T_{p_{\mathrm{FH}}}(x)=x+e$ is uniquely

```math
e_q=\operatorname{Lift}_K(p_{\mathrm{FH}})+qD_K,
\qquad
x_q=x_{\max}^{\mathrm{FH}}(p_{\mathrm{FH}})-q2^N,
\qquad
0\le q\le
\left\lfloor
\frac{x_{\max}^{\mathrm{FH}}(p_{\mathrm{FH}})-1}{2^N}
\right\rfloor.
\tag{MW14.AOP6a}
```

In particular,

```math
x_{\max}^{\mathrm{FH}}(p_{\mathrm{FH}})\le0
\Longrightarrow
\nexists(x,e)\in\mathbb Z_{>0}^2:
T_{p_{\mathrm{FH}}}(x)=x+e.
\tag{MW14.AOP6b}
```

Assume now that $N<n$ and that this prefix is completed by the cycle, so
$T_{p_{\mathrm{FH}}}(x_{\min})=x_{\min}+e_{\mathrm{FH}}$. Define

```math
\mathcal M_K
:=\frac13\sum_{t=0}^{K-1}2^{-\{t\lambda_3\}},
\qquad
\Delta_K^{\mathrm{mech}}(p_{\mathrm{FH}})
:=\mathcal M_K-\frac{\rho(p_{\mathrm{FH}})}{3^K}.
\tag{MW14.AOP7}
```

```math
\mathcal B_{K;n,u}
:=\mathcal M_K
\frac{2^{\varepsilon_{n,u}-\varepsilon_{N,K}}-1}
{2^{\varepsilon_{n,u}}-1}.
\tag{MW14.AOP7a}
```

The exact completed first-hit conditions are

```math
0<\varepsilon_{N,K}<\varepsilon_{n,u},
\qquad
\operatorname{Lift}_K(p_{\mathrm{FH}})
\le e_{\mathrm{FH}}\le\mathcal B_{K;n,u},
\tag{MW14.AOP8}
```

and

```math
\Delta_K^{\mathrm{mech}}(p_{\mathrm{FH}})
+(2^{\varepsilon_{N,K}}-1)x_{\min}
+2^{\varepsilon_{N,K}}e_{\mathrm{FH}}
=\mathcal M_K.
\tag{MW14.AOP9}
```

The upper bound in (MW14.AOP8) is strict when $K<u$. The verified-basin
import used for the remaining numerical consequence is exactly

```math
x_{\min}\ge2^{71}.
\tag{MW14.AOP9a}
```

Under (MW14.AOP9a), every proper first hit satisfies

```math
0<\frac NK-\lambda_3
<\frac{319}{1215\log 2}\frac1{2^{71}+1},
\qquad
K\ge72{,}057{,}431{,}991.
\tag{MW14.AOP10}
```

```math
\left[
\text{(MW14.AOP2)--(MW14.AOP3a) and
(MW14.AOP5)--(MW14.AOP10)}
\right]
\not\Longrightarrow
\mathcal Z_{u,z}=\varnothing.
\tag{MW14.AOP12}
```

SSR and AOP are necessary or reconstructive constraints on a supplied
cycle, not independent zero-fiber exclusions.

### 2.8 Retained older and cross-program modules

Each entry below retains only an exact packet-facing theorem or an exact
method boundary. Its status is stated locally.

**Resonant extension (`RE`) and resonant transfer (`RT`).** Status: imported
proved equivalent presentation (`RE-R1`, `RE-R2`, `RT-R6`); noncoprime
transfer remains non-closing without legal positivity and sheet decoding.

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
\mathfrak o(w)=-2^n\mathfrak c(w),
\qquad
\mathfrak o(w)=0
\Longleftrightarrow
\mathfrak c(w)=0
\Longleftrightarrow
D\mid\rho(w).
\tag{MW14.RE1}
```

For

```math
M_w=
\begin{pmatrix}3^u&\rho(w)\\0&2^n\end{pmatrix},
\qquad
U_x:=\begin{pmatrix}1&x\\0&1\end{pmatrix},
\tag{MW14.RE2}
```

the integral splitting theorem is

```math
D\mid\rho(w)
\Longleftrightarrow
\exists x\in\mathbb Z:
U_x^{-1}M_wU_x
=\begin{pmatrix}3^u&0\\0&2^n\end{pmatrix},
\qquad
x=\frac{\rho(w)}D.
\tag{MW14.RE2a}
```

Thus the class, carry, monodromy, flat-core, and Green presentations are not
independent obstructions.

For $d:=\gcd(n,u)>1$, the full/reduced/cofactor relation in (MW14.C9) gives
the exact sequence

```math
0\longrightarrow\mathbb Z/D_{\mathrm{cof}}\mathbb Z
\xrightarrow{\ [q]\mapsto[D_{\mathrm{red}}q]\ }
\mathbb Z/D\mathbb Z
\xrightarrow{\ [r]\mapsto[r]_{D_{\mathrm{red}}}\ }
\mathbb Z/D_{\mathrm{red}}\mathbb Z
\longrightarrow0.
\tag{MW14.RT1}
```

Its packet-facing boundary remains exactly (MW14.C10): reduced closure does
not imply full-$D$ closure on the legal lifted language.

**Cap-tower first return (`CTF`) and order-Apéry carry (`OAC`).** Status:
imported proved descent plus conditional closure (`OAC-R1`, `OAC-R2`,
`OAC-R4`, `OAC-R6`). Restrict this block to the active coprime positive
domain

```math
0<z<u,
\qquad
\gcd(n,u)=1,
\qquad
D=2^n-3^u>1.
\tag{MW14.OAC0}
```

For $F\subseteq I\in\mathcal J_{u,z}$, define

```math
\operatorname{Up}_I(F)
:\Longleftrightarrow
\forall x\in F\ \forall y\in I,
\quad
x\preceq_\Gamma y\Longrightarrow y\in F.
\tag{MW14.OAC0a}
```

Let $\langle c\rangle_D$ denote the unique element of
$\{0,\ldots,D-1\}$ congruent to $c\pmod D$, and put

```math
G:=\left\langle4^{-1}\rho_{\mathrm{mech}}\right\rangle_D
\in\{1,\ldots,D-1\},
\qquad
\mathfrak C^+_{u,z}:=\{I(L):L\in\mathcal Z_{u,z}\}.
\tag{MW14.OAC1}
```

Every $I\in\mathfrak C^+_{u,z}$ has the unique rung coordinate

```math
j(I):=\frac{S_+(I)-G}{D}\in\mathbb Z_{\ge0},
\qquad
S_+(I)=G+j(I)D.
\tag{MW14.OAC2}
```

If $\varnothing\ne F\subsetneq I$, $\operatorname{Up}_I(F)$, and
$J:=I\setminus F\ne\varnothing$, then

```math
I\in\mathfrak C^+_{u,z}
\Longrightarrow
\left[
J\in\mathfrak C^+_{u,z}
\Longleftrightarrow
S_+(F)=rD\text{ for some }r\in\{1,\ldots,j(I)\}
\right].
\tag{MW14.CTF1}
```

This is exact neutral descent; the hypothesis does not assert that such an
$F$ exists. Define the exposure mass

```math
E(I):=
\max\{S_+(F):F\subsetneq I,\ \operatorname{Up}_I(F)\},
\qquad
\operatorname{NoWrap}(I):\Longleftrightarrow E(I)<D,
\qquad
\operatorname{Exposed}(I):\Longleftrightarrow E(I)\ge D.
\tag{MW14.OAC3}
```

The following compact sufficient hypotheses are open:

```math
\mathrm{ER}
:\Longleftrightarrow
\forall I\in\mathfrak C^+_{u,z},\quad E(I)\ge D,
\tag{MW14.OAC4}
```

```math
\mathrm{MCC}
:\Longleftrightarrow
\forall I\in\mathfrak C^+_{u,z},\quad
E(I)\ge D
\Longrightarrow
\exists\,\varnothing\ne F\subsetneq I\ \exists r\in\{1,\ldots,j(I)\}:\quad
\operatorname{Up}_I(F),\quad S_+(F)=rD.
\tag{MW14.OAC4a}
```

Their exact conditional conclusion is

```math
\mathrm{ER}\wedge\mathrm{MCC}
\Longrightarrow
\mathfrak C^+_{u,z}=\varnothing,
\qquad
\mathfrak C^+_{u,z}=\varnothing
\Longleftrightarrow\mathcal Z_{u,z}=\varnothing.
\tag{MW14.OAC5}
```

ER and MCC remain open; (MW14.AOP2) subsumes the signed-descent defect floor,
while (MW14.C10)--(MW14.C11) govern full-sheet neutrality.

**Negative determinant cycles (`NDC`).** Status: imported proved signed
contrast (`NDC-R2`, `NDC-R10b`). Assume

```math
1\le u<n,
\qquad
z:=n-u,
\qquad
D:=2^n-3^u<0,
\qquad
\mathcal Z^-_{u,z}
:=\{L\in\mathcal L_{u,z}:|D|\mid\rho(w(L))\}.
\tag{MW14.NDC0}
```

For $L\in\mathcal L_{u,z}$, put

```math
H:=\operatorname{ht}(L),
\qquad
v_t:=2^{H-L_t},
\qquad
(\mathsf A\xi)_t:=2^{a_t+1}\xi_{t+1}-3\xi_t,
\qquad
\mu:=-\mathsf A^{-1}v.
\tag{MW14.NDC1}
```

The exact negative response criterion is

```math
L\in\mathcal Z^-_{u,z}
\Longleftrightarrow
\left[
\mu\in\mathbb Z_{>0}^u,
\quad
\mathsf A\mu=-v,
\quad
\nu_2(\mu_t)=H-L_t\ (t\in\mathbb Z/u\mathbb Z)
\right].
\tag{MW14.NDC1a}
```

Define the signed accelerated map and orbit by

```math
T(x):=
\begin{cases}
x/2,&x\equiv0\pmod2,\\
(3x+1)/2,&x\equiv1\pmod2,
\end{cases}
\qquad
\operatorname{Orb}_T(c):=\{T^j(c):j\in\mathbb Z_{\ge0}\}.
\tag{MW14.NDC2}
```

For $L\in\mathcal Z^-_{u,z}$ with primitive $w(L)$, put

```math
\mathcal C^-(L)
:=\operatorname{Orb}_T\!\left(-\frac{\rho(w(L))}{|D|}\right).
\tag{MW14.NDC2a}
```

The complete low-descent classification is

```math
\delta(L)\le2
\Longrightarrow
(\delta(L),\mathcal C^-(L))
\in
\left\{
(0,\operatorname{Orb}_T(-1)),
(1,\operatorname{Orb}_T(-5)),
(2,\operatorname{Orb}_T(-17))
\right\}.
\tag{MW14.NDC2b}
```

Hence every other negative least-period cycle satisfies

```math
\mathcal C^-(L)
\notin
\{\operatorname{Orb}_T(-1),\operatorname{Orb}_T(-5),
\operatorname{Orb}_T(-17)\}
\Longrightarrow
\delta(L)\ge3.
\tag{MW14.NDC2c}
```

The response orientation in (MW14.NDC1a) is a sign firewall: positive-$D$
mass inequalities are not imported into this domain.

**Wall unification (`WU`), reciprocal band/norm (`RBN`), and central bridge
(`CBR`).** Status: imported proved but non-closing (`WU-R19`, `WU-R20`,
`RBN-R9`, `CBR-R8`). For $v\in\{0,1\}^r$, put

```math
\mathscr C(v)
:=
\left\{
x\in\mathbb Z_{\ge0}:
T_{P_j(v)}(x)\in\mathbb Z_{\ge0}
\ (1\le j\le r)
\right\}.
\tag{MW14.WU1}
```

The parity-cylinder theorem is exactly

```math
\forall r\ge1\ \forall v\in\{0,1\}^r\ \exists!R(v)\in\{0,\ldots,2^r-1\}:
\qquad
\mathscr C(v)=R(v)+2^r\mathbb Z_{\ge0}.
\tag{MW14.WU1a}
```

For the cyclic rotations $w^{(j)}$ of a hypothetical positive cycle, define

```math
X_j:=x_j,
\qquad
R_j:=R(w^{(j)}),
\qquad
\upsilon_j:=\frac{X_j-R_j}{2^n},
\qquad
\kappa_j
:=\frac{R_{j+1}-T_{w_j}(R_j)}{2^{n-1}}.
\tag{MW14.WU1b}
```

Then the exact retained large-row reduction is

```math
n\ge505
\Longrightarrow
\forall j\in\mathbb Z/n\mathbb Z,
\qquad
0<X_j=R_j<2^n,
\qquad
\upsilon_j=\kappa_j=0.
\tag{MW14.WU2}
```

Moreover, with $B:=\lceil n/4\rceil$, some cyclic root $j_*$ satisfies,
for

```math
U:=P_B(w^{(j_*)}),
\qquad
V:=P_{n-B}(w^{(j_*+B)}),
\qquad
x:=X_{j_*},
\qquad
y:=X_{j_*+B},
\qquad
k:=|U|_1,
\tag{MW14.RBN0}
```

the reciprocal-cylinder identities and range conditions

```math
0<x<2^B,
\qquad
0<y<2^{n-B},
\qquad
2^By=3^kx+\rho(U),
\qquad
2^{n-B}x=3^{u-k}y+\rho(V).
\tag{MW14.RBN1}
```

Finally, for every sequence $(n_i,u_i,L_i)_{i\ge1}$ of least-period
integer-admissible legal bridges satisfying

```math
\gcd(n_i,u_i)=1,
\qquad
0<z_i:=n_i-u_i<u_i,
\qquad
D_i:=2^{n_i}-3^{u_i}>0,
\qquad
u_i\longrightarrow\infty,
\tag{MW14.CBR0}
```

the unit-free central-bridge bound is

```math
K_i:=\operatorname{plat}_{\mathrm K}(L_i),
\qquad
H_i:=\operatorname{ht}(L_i),
\qquad
K_i(H_i+\log u_i)=\Omega(u_i).
\tag{MW14.CBR1}
```

Thus

```math
H_i=1
\Longrightarrow
K_i=\Omega\!\left(\frac{u_i}{\log u_i}\right).
\tag{MW14.CBR1a}
```

Equations (MW14.WU2), (MW14.RBN1), and (MW14.CBR1) are necessary
cycle/bridge constraints; none is an all-row zero-fiber exclusion.

**Tractability boundary (`TB`) and Catalan cofactor avoidance (`CCA`).**
Status: `TB-R1` is an exact non-closing enumerator; `CCA-R1` is a complete
subdomain exclusion.

```math
\mathscr H_P(\mathbf T)
:=\sum_{I\in J(P)}\prod_{g\in I}T_g.
\tag{MW14.TB0}
```

In the group algebra $\mathbb Z[\mathbb Z/D\mathbb Z]$, with basis
$\{\mathbf Z^c:c\in\mathbb Z/D\mathbb Z\}$, the flat-core enumerator is

```math
\begin{aligned}
\mathcal E^{\mathrm{flat}}_{u,z}(\mathbf Z)
&:=\sum_{I\in J(P_{u,z})}
\mathbf Z^{\,1+(\alpha_D-1)\sum_{g\in I}\alpha_D^g}\\
&=\mathbf Z^1\mathscr H_{P_{u,z}}
\left(T_g=\mathbf Z^{(\alpha_D-1)\alpha_D^g}\right).
\end{aligned}
\tag{MW14.TB1}
```

```math
[\mathbf Z^0]\mathcal E^{\mathrm{flat}}_{u,z}
=|\mathcal Z_{u,z}|,
\qquad
\mathcal Z_{u,z}=\varnothing
\Longleftrightarrow
[\mathbf Z^0]\mathcal E^{\mathrm{flat}}_{u,z}=0.
\tag{MW14.TB1a}
```

Thus `TB-R1` is an exact reformulation of the target coefficient, not an
independent nonvanishing theorem.

The retained CCA conclusion is exactly

```math
u\ge3,
\qquad
(n,z)=(2u-1,u-1)
\Longrightarrow
\mathcal Z_{u,u-1}=\varnothing.
\tag{MW14.CCA1}
```

## 3. Exact Failed-Route And Scope Register

Every entry here is either a proved counterexample at the declared
information level or the exact boundary of a one-sided theorem. No open
converse is rendered as a proved non-implication.

### 3.1 Target-blind, fixed-modulus, pair-carry, and recut data

**Status: Proved negative or non-closing at the displayed information
level.** Small-modulus saturation is exact but has the wrong modulus:

```math
M\mid D,\quad1<M\le z
\Longrightarrow
\{E_M(I):I\in\mathcal J_{u,z}\}=\mathbb Z/M\mathbb Z.
\tag{MW14.F1}
```

For a same-residue pair, the integral difference carrier is

```math
C_\Delta
=\operatorname{Car}^{\mathbb Q}_{w^+}
-\operatorname{Car}^{\mathbb Q}_{w^-}\in\mathbb Z[X],
\qquad
\operatorname{den}(\operatorname{Car}^{\mathbb Q}_{w})
=\operatorname{Cof}_D(w).
\tag{MW14.F2}
```

$C_\Delta$ cancels the common affine carry offset, so the absolute values
$\operatorname{Cof}_D(w^\pm)$ are not coordinates of the pair-difference
carrier. Scalar recutting is exactly target-count invariant:

```math
\forall j\in\{1,\ldots,n-1\},\qquad
\operatorname{CutCorr}_j(0)=N_{\mathrm{can},D}(0),
\qquad
\operatorname{CutCorr}_j(0)=0
\Longleftrightarrow\mathcal Z_{u,z}=\varnothing.
\tag{MW14.F3}
```

Thus neither a smaller modulus, a pair difference, nor a changed cut supplies
an additional full-$D$ target condition.

### 3.2 Edit span, factor cardinality, and transport cover

**Status: Proved negative beyond the retained one-band theorem.** On the
displayed row,

```math
W\in\{0,1\}^n,\quad |W|_1=u,\quad
\operatorname{EditSpan}_{\mathrm{mech}}(W)<s_{\mathrm{abs}}
\Longrightarrow D\nmid\rho(W),
\tag{MW14.F4}
```

whereas (MW14.XRS26.8) gives a legal $L$ with

```math
\operatorname{EditSpan}_{\mathrm{mech}}(w(L))>s_{\mathrm{abs}},
\qquad
\exists\mathcal C\in\pi_0(\mathcal G_{\ell_0}^{\mathrm{mech}}):
|\mathcal C\cap\operatorname{Clean}_{\ell_0}(w(L))|\ge2.
\tag{MW14.F4a}
```

Hence the edit-span threshold does not imply the stronger pathwise alignment
condition. For $1\le\ell<n$, put

```math
\mathcal B_\ell^{\mathrm{mech}}
:=\{n-\ell,n-\ell+1,\ldots,n-1,0\}
\subseteq\mathbb Z/n\mathbb Z.
\tag{MW14.F5}
```

The exact phase-blind cardinality boundary is

```math
|\mathcal B_\ell^{\mathrm{mech}}|=\ell+1,
\qquad
\forall\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}}),\quad
|\mathcal C\cap\mathcal B_\ell^{\mathrm{mech}}|=1.
\tag{MW14.F5a}
```

Thus the abstract $\ell+1$ clean-start bound is sharp without absolute
placement. Legality plus complete transport cover is also consistent:

```math
\varnothing\ne\mathcal C_\star\subseteq\mathcal L_{u,z},
\qquad
\dim\mathcal C_\star=z-2,
\qquad
\forall L\in\mathcal C_\star,\quad
\mathcal A_{\ell_0}^{\mathrm{tr}}(L)=\mathbb Z/n\mathbb Z.
\tag{MW14.F6}
```

The support-enriched factorization statement is conditional, not established:

```math
\operatorname{Zero}_D=F\circ\operatorname{SuppPhaseCov}_\ell
\Longleftrightarrow
\forall L\in\mathcal Z_{u,z},\quad
|\mathcal F_{\mathrm{supp}}(\operatorname{supp}(L))|=1.
\tag{MW14.F7}
```

### 3.3 Reconstruction, completion, and same-carrier descent

**Status: Imported proved but reconstructive.** On an authorized saturated
boundary domain,

```math
2^b3^c>m_{\mathrm{mech}}(n,u)
\Longrightarrow
\left[
\forall q\in K_{b,c}(\Omega_{b,c}),\quad
|\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}|\le1
\right].
\tag{MW14.F8}
```

The bound permits one isolated zero. Define completion adjacency by

```math
L'\sim_{b,c}L
\Longleftrightarrow
\left[
K_{b,c}(L')=K_{b,c}(L),\quad
\mathbf p(L')-\mathbf p(L)\text{ is one legal unit move}
\right],
\qquad
L\in\mathcal Z_{u,z},\quad
L'\sim_{b,c}L
\Longrightarrow
L'\notin\mathcal Z_{u,z}.
\tag{MW14.F9}
```

Same-carrier neutral descent between distinct zeros is impossible:

```math
L,L'\in\mathcal Z_{u,z},\quad L'\ne L
\Longrightarrow
K_{b,c}(L')\ne K_{b,c}(L).
\tag{MW14.F10}
```

Complete orbit state is likewise reconstructive:

```math
b_j=[y_j]_2,
\qquad
2y_{j+1}=3^{b_j}y_j+b_j
\quad(0\le j<n),
\qquad y_n=y_0
\Longrightarrow
(y_j)_{j=0}^n\text{ determines }(b_j)_{j=0}^{n-1}.
\tag{MW14.F11}
```

### 3.4 Multiplicity, signed realization, rooted averages, and finite scope

**Status: Proved scope boundaries.** Rotation multiplicity is

```math
N_{\rho,D}^{\mathrm{root}}(0)=n|\mathcal Z_{u,z}|;
\qquad
|\mathcal Z_{u,z}|=1
\Longrightarrow
N_{\rho,D}^{\mathrm{root}}(0)=n,
\tag{MW14.F12}
```

so $n$ rooted zeros may still be one canonical zero. The signed projection
in (MW14.24e)--(MW14.24f) has integral coefficients, but its theorem does not
assert membership in the one-sided legal-filter set

```math
\mathfrak F^+(I)
:=\left\{
\sum_{g\in F}X^g:
F\subseteq I,\ \operatorname{Up}_I(F)
\right\}\subseteq\mathbb Z_{\ge0}[X].
\tag{MW14.F13}
```

The rooted-ball centering identities determine target average only:

```math
\sum_{\zeta\bmod D}\operatorname{SelfRes}_{w,\zeta}(R)=0,
\qquad
\sum_{\zeta\bmod D}\operatorname{PairRes}_{w,\zeta}(R)=0;
\tag{MW14.F14}
```

they impose no pointwise sign or nonvanishing condition at $\zeta=0$.
Finally, if an exact exclusion is proved only on a declared row set
$\mathscr R_0$, its scope is exactly

```math
\mathsf T_{\mathscr R_0}:
\qquad
\forall(u,z)\in\mathscr R_0,\quad\mathcal Z_{u,z}=\varnothing.
\tag{MW14.F15}
```

Thus $\mathsf T_{\mathscr R_0}$ says nothing outside $\mathscr R_0$, including
for displayed-row, finite-certificate, and CCA exclusions.

## 4. Current Open Interfaces

Every implication in this section is explicitly open.

### 4.1 Positive coprime zero exclusion

**Status: Open.** The main statement is

```math
\boxed{
\forall(u,z)\text{ satisfying }(MW14.1),\quad
\mathcal Z_{u,z}=\varnothing.
}
\tag{MW14.O0}
```

### 4.2 Carrier-changing neutral descent

**Status: Open.** On an authorized saturated boundary carrier, the required
descent statement, under (MW14.OAC0) and
$2^b3^c>m_{\mathrm{mech}}(n,u)$, is

```math
\forall L\in\mathcal Z_{u,z}\cap\Omega_{b,c},\quad
j(I(L))>0
\Longrightarrow
\exists L'\in\mathcal Z_{u,z}\cap\Omega_{b,c}:\quad
I(L')\subsetneq I(L),\quad
j(I(L'))<j(I(L)),\quad
K_{b,c}(L')\ne K_{b,c}(L).
\tag{MW14.O1}
```

The carrier inequality is forced by (MW14.F10); existence of $L'$ is not.

### 4.3 Absolute carry to positive legal rectification

**Status: Imported proved for (MW14.O2); open for (MW14.O2b).** The absolute
carry detects full-$D$ closure:

```math
D\mid\rho(w)
\Longleftrightarrow
\operatorname{Cof}_D(w)=1
\Longleftrightarrow
\operatorname{Car}^{\mathbb Q}_w\in\mathbb Z_{>0}[X].
\tag{MW14.O2}
```

For $I\in\mathfrak C^+_{u,z}$, put

```math
\operatorname{NeuFilt}(I)
:=\left\{
F:\varnothing\ne F\subsetneq I,\ \operatorname{Up}_I(F),\
D\mid S_+(F),\ I\setminus F\in\mathfrak C^+_{u,z}
\right\}.
\tag{MW14.O2a}
```

A carry-based rectification theorem would supply a canonical map

```math
\operatorname{Rect}_{u,z}
\left(\operatorname{Car}^{\mathbb Q}_{w(L)}\right)
\in\operatorname{NeuFilt}(I(L))
\qquad
(L\in\mathcal Z_{u,z},\ j(I(L))>0).
\tag{MW14.O2b}
```

No such positive $0/1$ legal rectification is proved.

### 4.4 Critical cyclic matching and absolute phase

**Status: Imported proved critical coordinates (`EIS-R22`--`EIS-R24`);
open displayed-row closure.** Define

```math
L\in\mathcal L_{u,z},\qquad w:=w(L),\qquad
p_j:=p_*(w^{(j)}),\qquad w^{(j)}=p_js_j,
\qquad
k_j:=|p_j|,
\qquad
A_j:=|p_j|_1,
\qquad
U_j:=u-A_j.
\tag{MW14.O3}
```

Define the exact cyclic matching state set

```math
\mathscr X_{\mathrm{crit}}(L)
:=\left\{
(x_j)_{j\bmod n}\in\mathbb Z_{>0}^n:
\begin{array}{l}
2x_{j+1}=3^{w_j}x_j+w_j,\\
x_j\equiv-3^{-A_j}\rho(p_j)\pmod{2^{k_j}},\\
x_j\equiv2^{k_j-n}\rho(s_j)\pmod{3^{U_j}}
\end{array}
\ (j\bmod n)
\right\}.
\tag{MW14.O3a}
```

Since every displayed-row zero satisfies the transport cover
(MW14.XRS26.6), a target-specific matching closure would prove

```math
\text{on the row (MW14.XRS25.0)},\quad
\forall L\in\mathcal L_{u,z},\quad
\left[
\forall\mathcal C\in\pi_0(\mathcal G_{\ell_0}^{\mathrm{mech}}),\
|\mathcal C\setminus\mathcal A_{\ell_0}^{\mathrm{tr}}(L)|\le1
\right]
\Longrightarrow
\mathscr X_{\mathrm{crit}}(L)=\varnothing.
\tag{MW14.O3b}
```

### 4.5 Saturated boundary rejection

**Status: Open.** The exact unresolved carrier predicate is already
(MW14.C5e). The missing rejection theorem is

```math
2^b3^c>m_{\mathrm{mech}}(n,u),\quad
\forall q\in K_{b,c}(\Omega_{b,c}),\quad
\operatorname{Hard}_{b,c}(q)
\Longrightarrow
\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}=\varnothing.
\tag{MW14.O4}
```

### 4.6 Second zero, containment, and exchange mass

**Status: Open for the first two implications.** The route requires

```math
\begin{aligned}
\mathrm{SZ}:\quad
|\mathcal Z_{u,z}|\ge1
&\Longrightarrow |\mathcal Z_{u,z}|\ge2,
\\
\mathrm{BC}:\quad
|\mathcal Z_{u,z}|\ge2
&\Longrightarrow
\exists W\ne V\in\operatorname{CanZero}_{u,z}(D):
I_V\subsetneq I_W.
\end{aligned}
\tag{MW14.O5}
```

For a supplied contained zero pair, the final exchange condition is proved:

```math
W,V\in\operatorname{CanZero}_{u,z}(D),\quad
W\ne V,\quad I_V\subsetneq I_W
\Longrightarrow
0\in\operatorname{ExSubMass}_D(W\mid V).
\tag{MW14.O5a}
```

Rotation multiplicity (MW14.F12) proves neither $\mathrm{SZ}$ nor
$\mathrm{BC}$.

### 4.7 Signed and noncoprime closure

**Status: Open beyond the exact firewalls and low-rank classification.** The
signed all-rank classification would assert

```math
\forall L\in\mathcal Z^-_{u,z},\quad
w(L)\text{ primitive}
\Longrightarrow
\mathcal C^-(L)
\in\{\operatorname{Orb}_T(-1),\operatorname{Orb}_T(-5),
\operatorname{Orb}_T(-17)\}.
\tag{MW14.O6}
```

The positive noncoprime exclusion is the separate open statement

```math
\forall n,u\in\mathbb Z_{>0},\quad
u<n,\quad D:=2^n-3^u>1,\quad\gcd(n,u)>1
\Longrightarrow
\nexists w\in\{0,1\}^n:\quad
|w|_1=u,\quad w\text{ primitive},\quad D\mid\rho(w).
\tag{MW14.O6a}
```

Reduced divisibility (MW14.C10) is insufficient for (MW14.O6a); faithful
closure remains the full-$D$ sheet condition (MW14.C11).

### 4.8 Enriched categorical incidence

**Status: Open.** A sufficient incidence contract would be a relation
$\mathcal I\subseteq\mathcal L_{u,z}\times\mathcal L_{u,z}$ satisfying

```math
\forall L\in\mathcal L_{u,z}\ \exists K\in\mathcal L_{u,z}:\quad
(L,K)\in\mathcal I,\quad
\operatorname{EndRes}_D(K)\ne0,
\quad
\left[
\operatorname{EndRes}_D(L)=0
\Longleftrightarrow
\operatorname{EndRes}_D(K)=0
\right].
\tag{MW14.O7}
```

Equivalently, an enriched carrier may satisfy the direct rejection contract
(MW14.C5). Standard `BHC-R1`--`BHC-R13` objects supply neither contract.

### 4.9 Rooted-ball pointwise residual control

**Status: Open.** Put

```math
\overline P_{w,R}
:=\frac1D\sum_{0\le j<k<n}
\operatorname{ArcOv}_{\ell_{jk},v_{jk}}(R),
\qquad
L\in\mathcal Z_{u,z}
\Longrightarrow
\operatorname{HitKer}_{w(L),R}(\rho(w(L)))=n,
\quad
\operatorname{PairRes}_{w(L),0}(R)
=\binom n2-\overline P_{w(L),R}.
\tag{MW14.O8}
```

A pointwise theorem strong enough to exclude the distinguished target would
be

```math
\exists R\in\mathbb Z_{\ge0},\quad R\le\frac{D-1}{2},\quad
\forall L\in\mathcal L_{u,z}:\qquad
\operatorname{PairRes}_{w(L),0}(R)
<\binom n2-\overline P_{w(L),R}.
\tag{MW14.O8a}
```

The target-average identities (MW14.F14) do not prove (MW14.O8a).
