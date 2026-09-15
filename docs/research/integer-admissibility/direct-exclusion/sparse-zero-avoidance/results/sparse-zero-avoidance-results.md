# Sparse Zero-Avoidance Results

Date: 2026-08-09; updated 2026-08-26

Status: active theorem-facing layer for the IA sparse zero-avoidance program

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Strategy is maintained in
[`sparse-zero-avoidance-directions.md`](../directions/sparse-zero-avoidance-directions.md),
and chronological provenance is maintained in the
[`work ledger`](../work/sparse-zero-avoidance-work.md).

## Common Result Context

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

## Imported Foundations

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

## SZA-R1. Sparse-Support Total-Variation And Fourier-Energy Barrier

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

**Proof.** If $A=\operatorname{supp}\mu_\chi$, then

```math
\|\mu_\chi-U_D\|_{\mathrm{TV}}
\ge\mu_\chi(A)-U_D(A)
=1-\frac{s_\chi}{D}.
```

Since at most one support point is created per legal bridge,
$s_\chi\le N_{u,z}$, proving SZA-R1.1. Parseval gives the equality in
SZA-R1.2. Cauchy--Schwarz on the $s_\chi$ nonzero masses gives
$\sum_r\mu_\chi(r)^2\ge1/s_\chi$, proving SZA-R1.2; subtracting
$|\widehat\mu_\chi(0)|^2=1$ gives SZA-R1.3. Formula SZA-R1.4 is exactly the
ratio asymptotic `CTF-R13c.6`--`CTF-R13c.7`. $\square$

**Discussion.** Uniform or total-variation equidistribution is impossible on
this legal language. The result does not identify which nontrivial
frequencies carry the forced energy and does not imply target-specific
cancellation or zero avoidance.

## SZA-R2. Exact Target Fourier Inversion And Twisted Legal Transfer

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

**Proof.** For $y\in\mathbb Z/D\mathbb Z$,
$D^{-1}\sum_k e^{2\pi i k(y-r_*)/D}$ is the indicator of $y=r_*$. Summing
over $L$ proves SZA-R2.1. A legal bridge is exactly a path with
$L_0=L_u=0$, $0\le L_t\le z$, and
$L_{t+1}\le L_t+a_t$. Expanding the matrix product in SZA-R2.4 sums the
phase in SZA-R2.2 once over every such path, proving the identity. The rooted
loss decomposition proves SZA-R2.5. $\square$

**Discussion.** SZA-R2 is an exact representation, not a cancellation
estimate. Computing or bounding the target coefficient remains open.

## SZA-R3. Boolean-Cube Fourier Cancellation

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

**Proof.** Expanding independently in each $\sigma_j$ proves SZA-R3.1.
The identity $|1+e^{2\pi ix}|=2|\cos(\pi x)|$ proves SZA-R3.2. On
$[-1/2,1/2]$, the function
$-\log|\cos(\pi x)|/x^2$ has a positive finite limit at zero and tends to
$+\infty$ at the endpoints. Its positive infimum supplies $c_0$ and proves
SZA-R3.3. $\square$

**Discussion.** The theorem gives a genuine minor-arc mechanism only when a
legal family contains a sufficiently large independent cube. No linear cube
dimension or major-arc inverse theorem is asserted.

## SZA-R4. Backward Residual-Tower Exact-Overlap Expansion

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

**Proof.** APS-R17.5 and the definition of centering give

```math
\boldsymbol\xi^{[h]}
=2\boldsymbol\xi^{[h-1]}
+\boldsymbol\alpha^{[h]}-\mathbf s^{[h]}.
```

Solving proves SZA-R4.1. Iteration from
$\boldsymbol\xi^{[H]}=0$ proves SZA-R4.2. The definition
$e_t^{[h]}=\mathbf1_{\{L_t\ge h\}}$ proves SZA-R4.3. $\square$

**Discussion.** Exact closure is an exact membership/overlap question in this
restricted affine system. Dimension or entropy estimates alone do not decide
that membership.

## SZA-R5. Multiscale Dyadic Suffix Code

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

**Proof.** Reverse induction on the APS-R17.4 residual recurrence, beginning
with $\mathbf q^{[H]}=0$, proves SZA-R5.2. At phase $t$,
$e_t^{[H-j]}=1$ exactly when $j\ge r_t^{\mathrm{dep}}$. Summing the resulting
geometric tail proves SZA-R5.3--SZA-R5.4. Reduction modulo $2^k$ and
invertibility of $\mathsf A$ modulo $2^k$ prove SZA-R5.5. The definition in
SZA-R5.1 proves SZA-R5.6. $\square$

**Discussion.** SZA-R5 supplies one unique dyadic class at every suffix
scale. It does not prove incompatibility with the real centered cells, ternary
windows, or legal branch recurrence.

## SZA-R6. Terminal-Tower First-Return CRT Connector

**Status: Proved for every positive-height, height-minimal legal bridge in the
common result context whose canonical APS-R17 tower has terminal residual
$\mathbf q^{[H]}=0$.**

Let $L$ have height $H>0$, let $\mathsf A=\mathsf A_a^{\mathrm{br}}$, and
write $\mathbf m^{[H]}$ and $\mathbf v^{[H]}$ for its terminal APS-R17 tower
vectors. Then

```math
\boxed{
\boldsymbol\eta:=\mathbf m^{[H]}\in\mathbb Z_{>0}^u,
\qquad
\mathsf A\boldsymbol\eta
=\mathbf v^{[H]}=2^{H-L},
\qquad
\nu_2(\eta_t)=H-L_t.}
\tag{SZA-R6.1}
```

Put

```math
e_t^{\mathrm{top}}:=\mathbf1_{\{L_t=H\}},
\qquad
\boldsymbol\eta'
:=\frac{\boldsymbol\eta-\mathbf e^{\mathrm{top}}}{2}
\in\mathbb Z_{\ge0}^u.
\tag{SZA-R6.2}
```

If $t_1,\ldots,t_{m_{\mathrm{top}}}$ are the cyclic top entrances and
$x_i:=\eta'_{t_i}$, the canonical CTF-R2 top peel and CTF-R3 contraction are
therefore defined and satisfy

```math
\boxed{
A_i x_{i+1}-B_i x_i=q_i^{\mathrm{FR}}>0,
\qquad
A_i=2^{p_i},
\qquad
B_i=3^{d_i},
\qquad
x_i\in2\mathbb Z_{>0}+1.}
\tag{SZA-R6.3}
```

### SZA-R6a. Proper Adjacent CRT Window

**Status: Proved under SZA-R6 when $m_{\mathrm{top}}\ge3$.**

Choose $i_\star$ with $x_{i_\star}=\min_i x_i$. Write its incoming and
outgoing edges as

```math
A_-x_{i_\star}-B_-x_-=q_->0,
\qquad
A_+x_+-B_+x_{i_\star}=q_+>0.
```

Then

```math
\boxed{
A_->B_-,
\qquad
x_{i_\star}\ge
\left\lceil\frac{q_-}{A_--B_-}\right\rceil,}
\tag{SZA-R6.4}
```

and the two edges determine one exact CRT class

```math
\boxed{
\begin{aligned}
x_{i_\star}&\equiv A_-^{-1}q_-\pmod{B_-},\\
x_{i_\star}&\equiv-B_+^{-1}q_+\pmod{A_+},\\
x_{i_\star}&\equiv c_{i_\star}\pmod{M_{i_\star}},
\qquad M_{i_\star}:=A_+B_-.
\end{aligned}}
\tag{SZA-R6.5}
```

The incoming and outgoing arcs occupy only two of the at least three
contracted arcs, so their union is a proper same-bridge radius-one window.

### SZA-R6b. Amplitude-Lift Bound And Large-Rank Pinning

**Status: Proved under SZA-R6a, with the unique-window conclusion under the
additional displayed rank hypothesis.**

Let

```math
Y_{n,u,H}
:=
\frac{2^{H-1}}
{3(2^{1/u}-1)(2^{(n-u\log_2 3)/u}-1)}.
```

**Bound Result.** The interval and CRT gate

```math
\left\lceil\frac{q_-}{A_--B_-}\right\rceil
\le x_{i_\star}\le\lfloor Y_{n,u,H}\rfloor,
\qquad
x_{i_\star}\equiv c_{i_\star}\pmod{A_+B_-}
```

has at most

```math
\boxed{
1+\left\lfloor
\frac{Y_{n,u,H}}{A_+B_-}
\right\rfloor}
\tag{SZA-R6.6}
```

positive integral amplitude candidates. Put

```math
r_\star
:=\max\left\{
1,
1+\left\lfloor\log_6Y_{n,u,H}\right\rfloor
\right\}.
```

If

```math
m_{\mathrm{top}}>2r_\star,
\tag{SZA-R6.7}
```

then CTF-R3b gives a proper radius-$r_\star$ two-sided CRT window that
uniquely determines each positive integral entrance amplitude.

**Proof.** The terminal equation in APS-R17.2 gives
$\mathsf A\mathbf m^{[H]}=\mathbf v^{[H]}=2^{H-L}$. Positive Green geometry
and integral repayment valuation rigidity give SZA-R6.1. At a top coordinate
$\eta_t$ is odd, while away from the top it is even; hence SZA-R6.2 is
integral and nonnegative. At a top entrance legality gives $L_{t_i}=H-1$,
so $x_i=\eta_{t_i}/2$ is positive and odd. CTF-R2 and CTF-R3 now give
SZA-R6.3.

Minimality of $x_{i_\star}$ gives $x_-\ge x_{i_\star}$, whence

```math
0<q_-
=A_-x_{i_\star}-B_-x_-
\le(A_--B_-)x_{i_\star}.
```

This proves SZA-R6.4. Reducing the incoming equation modulo $B_-$ and the
outgoing equation modulo $A_+$ proves the first two congruences in
SZA-R6.5. Since $A_+$ is dyadic and $B_-$ is ternary, the Chinese remainder
theorem gives the final class modulo $A_+B_-$. If
$m_{\mathrm{top}}\ge3$, the two adjacent arcs do not exhaust the circuit.

CTF-R3b gives $x_{i_\star}\le Y_{n,u,H}$. Any interval of length at most
$Y_{n,u,H}$ contains at most the number of representatives in SZA-R6.6 of
one class modulo $A_+B_-$. Its proper-window dichotomy gives SZA-R6.7 and
the unique radius-$r_\star$ reconstruction. $\square$

**Discussion.** For $m_{\mathrm{top}}=1$, the sole edge is the tautological
full-lap equation $Dx_1=q_1^{\mathrm{FR}}$. For
$m_{\mathrm{top}}=2$, the adjacent two-sided pair exhausts the contracted
circuit. For $3\le m_{\mathrm{top}}\le2r_\star$, SZA-R6a gives a proper CRT
gate but SZA-R6b need not reduce it to one lift. SZA-R6 does not exclude any
of these branches and does not prove positive-cycle exclusion.

## SZA-R7. Canonical Legal Boolean Cube

**Status: Proved for every legal bridge in the common result context, for the
rooted-loss obstruction presentation.**

For $L\in\mathcal L_{u,z}$, put

```math
g_t(L):=a_t+L_t-L_{t+1},
\qquad
\delta(L):=\#\{t:g_t(L)>0\},
```

```math
\mathcal A(L)
:=\{t\in\{1,\ldots,u-1\}:g_{t-1}(L)>0\}.
\tag{SZA-R7.1}
```

Then

```math
\boxed{|\mathcal A(L)|=\delta(L)-1.}
\tag{SZA-R7.2}
```

For $\sigma\in\{0,1\}^{\mathcal A(L)}$, extend $\sigma_t=0$ for
$t\notin\mathcal A(L)$, including $\sigma_0=\sigma_u=0$, and put

```math
L_t^\sigma:=L_t+\sigma_t.
```

Every such profile is legal, and its gaps satisfy

```math
\boxed{
g_t(L^\sigma)=g_t(L)+\sigma_t-\sigma_{t+1}\ge0.}
\tag{SZA-R7.3}
```

For the rooted-loss obstruction

```math
\chi(L)
\equiv
\sum_{t=0}^{u-1}\omega_t(1-2^{-L_t})
\pmod D,
```

define

```math
c_t(L):=\omega_t2^{-L_t-1}\in\mathbb Z.
\tag{SZA-R7.4}
```

Then

```math
\boxed{
\chi(L^\sigma)
\equiv
\chi(L)+\sum_{t\in\mathcal A(L)}\sigma_tc_t(L)
\pmod D.}
\tag{SZA-R7.5}
```

Consequently the canonical local cube has exact Fourier sum

```math
\boxed{
Z_{L,\mathrm{cube}}(k)
=e^{2\pi ik\chi(L)/D}
\prod_{t\in\mathcal A(L)}
\left(1+e^{2\pi ikc_t(L)/D}\right),}
\tag{SZA-R7.6}
```

```math
\boxed{
|Z_{L,\mathrm{cube}}(k)|
=2^{\delta(L)-1}
\prod_{t\in\mathcal A(L)}
\left|\cos\left(\pi\frac{kc_t(L)}D\right)\right|.}
\tag{SZA-R7.7}
```

**Bound Result.** Let $c_0$ be the absolute constant in `SZA-R3.3`. If
$\Lambda\ge0$ and

```math
|Z_{L,\mathrm{cube}}(k)|
\ge2^{\delta(L)-1}e^{-\Lambda},
```

then

```math
\boxed{
\sum_{t\in\mathcal A(L)}
\left\|\frac{kc_t(L)}D\right\|_{\mathbb R/\mathbb Z}^2
\le\frac{\Lambda}{c_0}.}
\tag{SZA-R7.8}
```

For every $0<\tau\le1/2$,

```math
\boxed{
\#\left\{t\in\mathcal A(L):
\left\|\frac{kc_t(L)}D\right\|_{\mathbb R/\mathbb Z}
\ge\tau\right\}
\le\frac{\Lambda}{c_0\tau^2}.}
\tag{SZA-R7.9}
```

**Proof.** The final lower-mechanical increment is $a_{u-1}=1$, so
$g_{u-1}=1+L_{u-1}>0$; it accounts for the one positive incoming gap at the
fixed root. Every other positive incoming gap gives exactly one coordinate
in $\mathcal A(L)$, proving SZA-R7.2. Formula SZA-R7.3 follows by direct
substitution. If $\sigma_{t+1}=1$, then $g_t(L)>0$; otherwise the edit does
not decrease $g_t$. Hence every edited gap is nonnegative. The rooted-loss
increment from raising coordinate $t$ is
$\omega_t(2^{-L_t}-2^{-L_t-1})=c_t(L)$, proving SZA-R7.5. SZA-R3 gives
SZA-R7.6--SZA-R7.8, and threshold counting proves SZA-R7.9. $\square$

**Discussion.** The canonical cube removes the local existence debt in
`SZA-R3`. These cubes overlap across base bridges; no partition,
bounded-overlap estimate, square-function theorem, or full-sum inverse
theorem is asserted.

## SZA-R8. Bounded Dual Residual And Space--Scale Transfer

**Status: Proved for every frequency on every row in the common result
context.**

Let $\mathsf A=\mathsf A_a^{\mathrm{br}}$ and

```math
\omega_t:=2^{t+U_t}3^{u-1-t},
\qquad
\boldsymbol\omega:=(\omega_t)_{t=0}^{u-1}.
```

The transfer character identity is

```math
\mathsf A^T\boldsymbol\omega=D\mathbf e_0.
\tag{SZA-R8.1}
```

For $k\in\mathbb Z/D\mathbb Z$, define

```math
R_t^{(k)}:=\operatorname{cent}_D(k\omega_t),
\qquad
x_t^{(k)}:=\frac{R_t^{(k)}}D,
\qquad
\mathbf d^{(k)}:=\mathsf A^T\mathbf x^{(k)}.
\tag{SZA-R8.2}
```

### SZA-R8a. Bounded Dual Residual Word

**Bound Result.**

```math
\boxed{
\mathbf d^{(k)}\in\mathbb Z^u,
\qquad
d_t^{(k)}
=2^{a_{t-1}+1}x_{t-1}^{(k)}-3x_t^{(k)}.}
\tag{SZA-R8.3}
```

The coordinate alphabets obey

```math
\boxed{
a_{t-1}=0\Longrightarrow d_t^{(k)}\in\{-2,-1,0,1,2\},}
\tag{SZA-R8.4}
```

```math
\boxed{
a_{t-1}=1\Longrightarrow d_t^{(k)}\in\{-3,-2,-1,0,1,2,3\}.}
\tag{SZA-R8.5}
```

Moreover,

```math
\boxed{\mathbf d^{(k)}=0\iff k=0.}
\tag{SZA-R8.6}
```

Thus $k\mapsto\mathbf d^{(k)}$ injects the $D$ frequencies into a bounded
integer residual language.

### SZA-R8b. Exact Primal--Dual Phase Pairing

For $\mathbf v\in\mathbb Z^u$, put

```math
\boldsymbol\eta:=\mathsf A^{-1}\mathbf v,
\qquad
\mathbf m:=\operatorname{nint}(\boldsymbol\eta),
\qquad
\boldsymbol\xi:=\mathbf m-\boldsymbol\eta,
\qquad
\mathbf q:=\mathsf A\mathbf m-\mathbf v.
```

Then

```math
\boxed{
\frac{k\operatorname{Char}_{a,0}(\mathbf v)}D
\equiv
-\langle\mathbf x^{(k)},\mathbf q\rangle
\equiv
-\langle\mathbf d^{(k)},\boldsymbol\xi\rangle
\pmod1.}
\tag{SZA-R8.7}
```

For a bridge $L$ of height $H$, let
$\mathbf q^{\mathrm{snap}}(L)$ be its APS nearest-shadow residual, let $r_*$
be the rooted-loss target, and put $k_H=[k2^{-H}]_D$. Then

```math
\boxed{
e^{2\pi ik(\chi(L)-r_*)/D}
=e^{2\pi i
\langle\mathbf x^{(k_H)},\mathbf q^{\mathrm{snap}}(L)\rangle}.}
\tag{SZA-R8.8}
```

### SZA-R8c. Space--Scale Transfer Field

Define

```math
X_{t,h}^{(k)}
:=\frac1D\operatorname{cent}_D(k\omega_t2^{-h}).
\tag{SZA-R8.9}
```

Modulo $\mathbb Z$,

```math
\boxed{X_{t,h-1}^{(k)}\equiv2X_{t,h}^{(k)},}
\tag{SZA-R8.10}
```

```math
\boxed{
3X_{t+1,h}^{(k)}
\equiv2^{a_t+1}X_{t,h}^{(k)}.}
\tag{SZA-R8.11}
```

Along the upper boundary of a bridge,

```math
\boxed{
3X_{t+1,L_{t+1}+1}^{(k)}
\equiv
2^{g_t(L)+1}X_{t,L_t+1}^{(k)}
\pmod1,}
\tag{SZA-R8.12}
```

and

```math
\boxed{
X_{t,L_t+1}^{(k)}
\equiv\frac{kc_t(L)}D\pmod1.}
\tag{SZA-R8.13}
```

**Proof.** Equation SZA-R8.1 makes
$\mathsf A^T\mathbf R^{(k)}$ divisible by $D$, proving integrality.
Centering gives SZA-R8.4--SZA-R8.5. If $\mathbf d^{(k)}=0$, real
invertibility gives $\mathbf R^{(k)}=0$; the unit
$\omega_0=3^{u-1}$ then forces $k=0$. The character identity

```math
\operatorname{Char}_{a,0}(\mathbf v)
=D m_0-\boldsymbol\omega^T\mathbf q
```

and adjointness prove SZA-R8.7. The rooted-loss identity
$r_*-\chi(L)=2^{-H}\operatorname{Char}_{a,0}(\mathbf v(L))$ proves
SZA-R8.8. Finally,
$3\omega_{t+1}=2^{a_t+1}\omega_t$ and the definition of $g_t$ prove
SZA-R8.10--SZA-R8.13. $\square$

## SZA-R9. Primal--Dual Wronskian And Seam Uncertainty

**Status: Proved for the APS primal residual and the `SZA-R8` dual residual
on every row in the common result context.**

Write

```math
q_t=2^{a_t+1}\xi_{t+1}-3\xi_t,
\qquad
d_{t+1}=2^{a_t+1}x_t-3x_{t+1}.
\tag{SZA-R9.1}
```

### SZA-R9a. Wronskian Identity

```math
\boxed{
x_tq_t-\xi_{t+1}d_{t+1}
=3(x_{t+1}\xi_{t+1}-x_t\xi_t).}
\tag{SZA-R9.2}
```

Hence

```math
\boxed{\langle\mathbf x,\mathbf q\rangle
=\langle\mathbf d,\boldsymbol\xi\rangle.}
\tag{SZA-R9.3}
```

On every interval on which $q_t=d_{t+1}=0$,

```math
\boxed{x_t\xi_t=\text{constant}.}
\tag{SZA-R9.4}
```

### SZA-R9b. Dual Corridor Seam

**Bound Result.**

Let $I=[p,q)$ be a cyclic interval of temporal length $\ell$, put

```math
N_I:=\sum_{t\in I}(a_t+1),
\qquad
N_S:=n-N_I,
\qquad
\ell_S:=u-\ell,
```

and assume $d_{t+1}^{(k)}=0$ for $t\in I$. There is a unique
$h_I^\vee\in\mathbb Z$ such that

```math
\boxed{
R_p^{(k)}=3^\ell h_I^\vee,
\qquad
R_q^{(k)}=2^{N_I}h_I^\vee.}
\tag{SZA-R9.5}
```

Its additive-order law is

```math
\boxed{
\operatorname{ord}_{\mathbb Z/D\mathbb Z}(k)
=\frac D{\gcd(D,h_I^\vee)}.}
\tag{SZA-R9.6}
```

Put $\varepsilon:=n-u\log_2 3>0$. Centering gives the bound

```math
\boxed{
|h_I^\vee|
<\frac12\min\left\{
2^{N_S}(1-2^{-\varepsilon}),
3^{\ell_S}(2^\varepsilon-1)
\right\}.}
\tag{SZA-R9.7}
```

For $h_I^\vee\ne0$,

```math
\boxed{
N_S>
\log_2(2|h_I^\vee|)-\log_2(1-2^{-\varepsilon}),}
\tag{SZA-R9.8}
```

```math
\boxed{
\ell_S>
\log_3(2|h_I^\vee|)-\log_3(2^\varepsilon-1).}
\tag{SZA-R9.9}
```

### SZA-R9c. Bilinear Seam Uncertainty

**Bound Result.**

Assume additionally $q_t=0$ on $I$ and put
$\mathfrak r_t:=-D\xi_t$. There is a unique
$h_I^\wedge\in\mathbb Z$ such that

```math
\mathfrak r_p=2^{N_I}h_I^\wedge,
\qquad
\mathfrak r_q=3^\ell h_I^\wedge.
\tag{SZA-R9.10}
```

Then

```math
\boxed{
2^{N_S}3^{\ell_S}
>
\frac{
4\,2^{-\varepsilon}|h_I^\wedge h_I^\vee|
}{(1-2^{-\varepsilon})^2}.}
\tag{SZA-R9.11}
```

In particular, if $|h_I^\wedge|=|h_I^\vee|=1$, then

```math
\boxed{
N_S+(\log_2 3)\ell_S
>2\log_2\frac1\varepsilon+O(1)
\qquad(\varepsilon\to0^+).}
\tag{SZA-R9.12}
```

**Proof.** Expanding SZA-R9.1 gives SZA-R9.2; cyclic summation proves
SZA-R9.3, and simultaneous vanishing proves SZA-R9.4. Iterating the dual-zero
recurrence gives $2^{N_I}R_p=3^\ell R_q$; coprimality gives SZA-R9.5. Every
$\omega_t$ is a unit modulo $D$, so
$\gcd(D,k)=\gcd(D,h_I^\vee)$, proving SZA-R9.6. Substitute
$D=2^n(1-2^{-\varepsilon})$ and $3^u=2^{n-\varepsilon}$ into
$|R_p|,|R_q|<D/2$ to prove SZA-R9.7--SZA-R9.9. The primal-zero recurrence
gives SZA-R9.10. Multiplying the centered primal and dual endpoint bounds and
rewriting with complementary exponents proves SZA-R9.11; its primitive-seam
asymptotic is SZA-R9.12. $\square$

## SZA-R10. Terminal-Tower State Digit Recovery

**Status: Proved for every canonical terminal tower in `SZA-R5`.**

For $1\le k\le H$, the suffix sum in SZA-R5 satisfies

```math
\boxed{
\mathbf S_k^{\mathrm{tow}}
=2^k\mathbf m^{[H-k]}-\mathbf m^{[H]}.}
\tag{SZA-R10.1}
```

If $\mathbf q^{[H]}=0$ and
$\mathbf y:=\mathbf m^{[H]}=\mathsf A^{-1}\mathbf v(L)$, then

```math
\boxed{
\mathbf y\equiv-\mathbf S_k^{\mathrm{tow}}\pmod{2^k}.}
\tag{SZA-R10.2}
```

Let $r_t^{\mathrm{dep}}:=H-L_t$ and write

```math
y_t=2^{r_t^{\mathrm{dep}}}x_t^{\mathrm{odd}},
\qquad
x_t^{\mathrm{odd}}\in2\mathbb Z+1.
```

For $k>r_t^{\mathrm{dep}}$,

```math
\boxed{
x_t^{\mathrm{odd}}
\equiv
-2^{-r_t^{\mathrm{dep}}}S_{k,t}^{\mathrm{tow}}
\pmod{2^{k-r_t^{\mathrm{dep}}}}.}
\tag{SZA-R10.3}
```

At a top coordinate,

```math
\boxed{
y_t=x_t^{\mathrm{odd}}
\equiv-S_{H,t}^{\mathrm{tow}}
\pmod{2^H}.}
\tag{SZA-R10.4}
```

If $H\ge1$ and $L_t=H$, the peeled coordinate
$\eta'_t=(y_t-1)/2$ satisfies

```math
\boxed{
\eta'_t
\equiv
\frac{-S_{H,t}^{\mathrm{tow}}-1}{2}
\pmod{2^{H-1}}.}
\tag{SZA-R10.5}
```

At a CTF top entrance $t_i$, one has $L_{t_i}=H-1$ and the contracted
first-return amplitude is $x_i=\eta'_{t_i}=y_{t_i}/2$. Hence

```math
\boxed{
x_i
\equiv
-\frac{S_{H,t_i}^{\mathrm{tow}}}{2}
\pmod{2^{H-1}}.}
\tag{SZA-R10.6}
```

**Proof.** Substitute
$\mathbf s^{[h]}=2\mathbf m^{[h-1]}-\mathbf m^{[h]}$ into SZA-R5.1; the
weighted sum telescopes to SZA-R10.1. Reduction modulo $2^k$ proves
SZA-R10.2. Exact valuation division proves SZA-R10.3--SZA-R10.4. Dividing
the top congruence after subtracting one proves SZA-R10.5. Applying
SZA-R10.3 at depth one proves SZA-R10.6. Both passages to peeled coordinates
lose exactly one dyadic digit. $\square$

**Discussion.** SZA-R10 recovers state digits, not terminal incompatibility.
In particular, neither SZA-R10.5 nor SZA-R10.6 supplies a modulus $2^H$ for
a peeled first-return state.

## SZA-R11. Proper-Window Holonomy

**Status: Proved for every cyclic contracted affine circuit with dyadic
forward coefficients and ternary backward coefficients.**

Let

```math
A_jx_{j+1}-B_jx_j=c_j,
\qquad
\prod_jA_j=2^n,
\qquad
\prod_jB_j=3^u.
```

For a proper block $I=[p,q)$ and its complement $S=I^c$, write

```math
A_Ix_q-B_Ix_p=c_I,
\qquad
\Delta_S:=A_Sx_p-B_Sx_q-c_S,
```

and define the full rooted source

```math
Q_p:=B_Sc_I+A_Ic_S.
\tag{SZA-R11.1}
```

Then

```math
\boxed{Dx_p-Q_p=A_I\Delta_S.}
\tag{SZA-R11.2}
```

Consequently

```math
\boxed{
\Delta_S=0
\iff
Dx_p=Q_p,}
\tag{SZA-R11.3}
```

```math
\boxed{
\gcd(D,\Delta_S)
=\gcd(D,Dx_p-Q_p).}
\tag{SZA-R11.4}
```

If two exact proper-window solutions cover every contracted arc between them
and agree at one shared state, recurrence uniqueness glues them into the
unique full-circuit solution. Therefore a nonintegral full circuit must fail
such a cover either through incompatible shared-state reconstructions or a
nonzero complementary holonomy.

**Proof.** Multiply the $I$ equation by $B_S$, the complementary equation by
$A_I$, and substitute to obtain

```math
(2^n-3^u)x_p
=B_Sc_I+A_Ic_S+A_I\Delta_S.
```

This is SZA-R11.2. Since $D$ is odd and $A_I$ is a power of two, $A_I$ is a
unit modulo $D$, proving SZA-R11.3--SZA-R11.4. The gluing statement is
first-order affine recurrence uniqueness. $\square$

## SZA-R12. Corrected Tower--Window Localization And Giant-Arc Alternative

**Status: Proved under `SZA-R6` for every positive-height terminal tower hit;
proper-window pinning is applied at a minimum first-return entrance.**

**Bound Result.** Put

```math
\varepsilon_{n,u}:=n-u\log_2 3,
\qquad
C_{n,u}:=
\frac{2}{3(2^{\varepsilon_{n,u}/u}-1)},
```

```math
T_3(n,u):=1+\left\lfloor\log_3C_{n,u}\right\rfloor.
\tag{SZA-R12.1}
```

Let

```math
\mathbf y:=\mathbf m^{[H]}
=\mathsf A^{-1}\mathbf v(L)
```

be the terminal tower state. At every CTF top entrance $t_i$,

```math
\boxed{
L_{t_i}=H-1,
\qquad
x_i=\frac{y_{t_i}}2=X_{t_i}^{\mathrm{odd}},}
\tag{SZA-R12.2}
```

and

```math
\boxed{
x_i
\equiv
-\frac{S_{H,t_i}^{\mathrm{tow}}}{2}
\pmod{2^{H-1}},
\qquad
1\le x_i\le2^{H-1}C_{n,u}.}
\tag{SZA-R12.3}
```

Choose $i\in\arg\min_jx_j$. If $m_{\mathrm{top}}\ge2$, let
$I_i^-$ be the maximal proper backward block ending at $i$, so its complement
is the single omitted arc $i$. Write

```math
A_i=2^{p_i},
\qquad
B_i=3^{d_i^{\mathrm{omit}}}.
```

The tower and CTF-R3a classes combine into one class: there exists a
theorem-local residue $c_i^{\mathrm{TW}}$ such that

```math
\boxed{
x_i\equiv c_i^{\mathrm{TW}}
\pmod{2^{H-1}3^{u-d_i^{\mathrm{omit}}}}.}
\tag{SZA-R12.4}
```

Consequently,

```math
\boxed{
3^{u-d_i^{\mathrm{omit}}}>C_{n,u}
\Longrightarrow
\text{at most one positive entrance amplitude }x_i.}
\tag{SZA-R12.5}
```

An entrance can evade this sufficient pin only if

```math
\boxed{
d_i^{\mathrm{omit}}>u-T_3(n,u).}
\tag{SZA-R12.6}
```

On that exceptional branch,

```math
\boxed{m_{\mathrm{top}}\le T_3(n,u).}
\tag{SZA-R12.7}
```

If

```math
u>2T_3(n,u),
```

then

```math
\boxed{
\text{at most one minimum entrance can satisfy SZA-R12.6}.}
\tag{SZA-R12.8}
```

The case $m_{\mathrm{top}}=1$ has no nonempty proper backward block and is
assigned to this sole exceptional branch.

OAC-R8.3 gives

```math
\boxed{
C_{n,u}<\frac{2000}{3}n^{14.3},
\qquad
T_3(n,u)
\le
1+\left\lfloor
14.3\log_3n+\log_3\frac{2000}{3}
\right\rfloor
,
\qquad
T_3(n,u)=O(\log n).}
\tag{SZA-R12.9}
```

Finally, every exceptional omitted arc obeys

```math
\boxed{
n-p_i
<H-1+\log_2C_{n,u}
+\varepsilon_{n,u}
+(\log_2 3)(u-d_i^{\mathrm{omit}}).}
\tag{SZA-R12.10}
```

**Proof.** `SZA-R6` and CTF-R15 give SZA-R12.2. `SZA-R10.6` gives the
dyadic class in SZA-R12.3. OAC-R8.1 applied to the entrance odd state at
$L_{t_i}=H-1$ gives

```math
x_i
\le
\frac{2^H}{3(2^{\varepsilon_{n,u}/u}-1)}
=2^{H-1}C_{n,u},
```

completing SZA-R12.3. CTF-R3a applied to the maximal proper backward block
gives one class modulo $3^{u-d_i^{\mathrm{omit}}}$. Coprimality with
$2^{H-1}$ proves SZA-R12.4. Under the strict inequality in SZA-R12.5, the
combined modulus exceeds the entire amplitude interval, proving uniqueness.

By the definition of $T_3$, failure of SZA-R12.5 implies
$u-d_i^{\mathrm{omit}}<T_3$, proving SZA-R12.6. Every other contracted arc
has positive temporal length, so
$m_{\mathrm{top}}-1\le u-d_i^{\mathrm{omit}}<T_3$, proving SZA-R12.7. If
$u>2T_3$, two arcs cannot both exceed $u-T_3$, proving SZA-R12.8. The
OAC-R8.3 polynomial estimate proves SZA-R12.9.

For the omitted arc, positivity gives

```math
2^{p_i}x_{i+1}>3^{d_i^{\mathrm{omit}}}x_i.
```

Use $x_i\ge1$ and SZA-R12.3 at $i+1$, take binary logarithms, and substitute
$n=u\log_2 3+\varepsilon_{n,u}$ to obtain SZA-R12.10. $\square$

**Discussion.** SZA-R12 pins every ordinary minimum to at most one amplitude
and confines failure to a logarithmic-rank giant-arc branch. It does not
exclude the pinned amplitude, prove nonzero `SZA-R11` holonomy, or exclude
the giant-arc branch.

## SZA-R13. Canonical-Cube Incidence And Exponential Redundancy

**Status: Proved for the complete `SZA-R7` canonical-cube family on every row
in the common result context; the asymptotic is along coprime positive rows
with $u/n\to1/\log_2 3$.**

For a legal vertex $V\in\mathcal L_{u,z}$, define

```math
\mathcal R(V)
:=
\{t\in\{1,\ldots,u-1\}:V_t>0,\ g_t(V)>0\}.
```

The canonical cubes containing $V$ are exactly

```math
\boxed{
\{C(V-\mathbf1_S):S\subseteq\mathcal R(V)\}.}
\tag{SZA-R13.1}
```

Hence their incidence multiplicity is

```math
\boxed{
m_{\mathrm{cube}}(V)
:=\#\{L:V\in C(L)\}
=2^{|\mathcal R(V)|}.}
\tag{SZA-R13.2}
```

For every $F:\mathcal L_{u,z}\to\mathbb C$,

```math
\boxed{
\sum_{L\in\mathcal L_{u,z}}
\sum_{V\in C(L)}
\frac{F(V)}{2^{|\mathcal R(V)|}}
=
\sum_{V\in\mathcal L_{u,z}}F(V).}
\tag{SZA-R13.3}
```

**Bound Result.** With

```math
N_\delta(u,z)
:=
\frac1\delta
\binom{u-1}{\delta-1}
\binom{z-1}{\delta-1},
```

the total number of incidences is

```math
\boxed{
\sum_{L\in\mathcal L_{u,z}}|C(L)|
=
\sum_{\delta\ge1}N_\delta(u,z)2^{\delta-1}.}
\tag{SZA-R13.4}
```

Put $\theta_*:=1/\log_2 3$ and

```math
\rho_*
:=1-\sqrt{1-2\theta_*(1-\theta_*)}
=0.2690518481\ldots,
\tag{SZA-R13.5}
```

```math
\kappa_{\mathrm{cube}}
:=
\theta_*H_2\!\left(\frac{\rho_*}{\theta_*}\right)
+(1-\theta_*)H_2\!\left(\frac{\rho_*}{1-\theta_*}\right)
+\rho_*-H_2(\theta_*)
=0.2512270195\ldots.
```

Then the mean incidence multiplicity obeys

```math
\boxed{
\frac{\sum_L|C(L)|}{|\mathcal L_{u,z}|}
=2^{\kappa_{\mathrm{cube}}n+o(n)}.}
\tag{SZA-R13.6}
```

**Proof.** If $V=L+\mathbf1_S\in C(L)$, the gap update and the definition of
$\mathcal A(L)$ show $S\subseteq\mathcal R(V)$. Conversely, if
$S\subseteq\mathcal R(V)$, then $L=V-\mathbf1_S$ is legal and every
$t\in S$ lies in $\mathcal A(L)$. This proves SZA-R13.1--SZA-R13.3.
`CTF-R13c` gives the displayed exact rank distribution, and `SZA-R7.2` gives
$|C(L)|=2^{\delta(L)-1}$, proving SZA-R13.4. Stirling's formula reduces its
exponent to

```math
\theta H_2(\rho/\theta)
+(1-\theta)H_2(\rho/(1-\theta))+\rho.
```

The stationary equation is
$2(\theta-\rho)(1-\theta-\rho)=\rho^2$, with the unique admissible solution
in SZA-R13.5. Subtracting $H_2(\theta_*)$, the legal-language exponent,
proves SZA-R13.6. $\square$

**Discussion.** The complete canonical family has exponential mean overlap.
It cannot itself be a bounded-overlap decomposition. This does not exclude a
sparse selected matching, signed resolution, or nonabsolute cancellation
argument.

## SZA-R14. Dual-Seam Frequency Certificate

**Status: Proved for every nonzero frequency and every dual-zero corridor in
`SZA-R9b`.**

Let $k_H=[k2^{-H}]_D$, let $I=[p,q)$ have temporal length $\ell$, and put
$s:=u-\ell$. Then

```math
\boxed{
k
\equiv
2^H3^\ell h_I^\vee\omega_p^{-1}
\pmod D.}
\tag{SZA-R14.1}
```

**Bound Result.** The seam satisfies

```math
\boxed{
0<|h_I^\vee|
<\frac12(2^\varepsilon-1)3^s.}
\tag{SZA-R14.2}
```

For fixed $H$, integers $0\le S\le u$ and $K\ge1$, the number of frequencies
admitting a certificate with $s\le S$ and $|h_I^\vee|\le K$ is at most

```math
\boxed{2Ku(S+1).}
\tag{SZA-R14.3}
```

**Proof.** Substitute `SZA-R9.5` into
$R_p^{(k_H)}\equiv k_H\omega_p\pmod D$ and multiply by $2^H$. The second
branch of `SZA-R9.7` proves SZA-R14.2. For fixed $H$, the tuple
$(p,s,h_I^\vee)$ determines at most one frequency by SZA-R14.1; counting its
possible values proves SZA-R14.3. $\square$

**Discussion.** No result here proves that a large height-stratified Fourier
contribution has a long dual-zero corridor or bounded seam.

## SZA-R15. Proper-Window Residue Collapse And Scalar Lift

**Status: Proved for every cyclic contracted dyadic--ternary affine circuit
of top rank $r\ge3$.**

Write

```math
A_jx_{j+1}-B_jx_j=c_j,
\qquad
A_j=2^{p_j},
\qquad
B_j=3^{d_j},
```

```math
\prod_jA_j=2^n,
\qquad
\prod_jB_j=3^u.
```

Let $Q_i$ be the full source rooted at $i$, so the unique rational closed
amplitude is $Q_i/D$, and put

```math
\mathcal H_i(x):=Dx-Q_i.
```

For a proper two-sided window with $a,b\ge1$ and $a+b\le r-1$, define

```math
P_i^+(b):=\sum_{j=0}^{b-1}p_{i+j},
\qquad
D_i^-(a):=\sum_{j=1}^{a}d_{i-j},
```

```math
M_i(a,b):=2^{P_i^+(b)}3^{D_i^-(a)}.
```

Its root congruence is exactly

```math
\boxed{
\mathcal H_i(x)\equiv0\pmod{M_i(a,b)},}
\tag{SZA-R15.1}
```

equivalently,

```math
\boxed{
x\equiv D^{-1}Q_i\pmod{M_i(a,b)}.}
\tag{SZA-R15.2}
```

Thus all proper-window root congruences are reductions of one global class:

```math
\boxed{
\text{two proper windows at one root cannot prescribe incompatible
amplitude residue classes}.}
\tag{SZA-R15.3}
```

Their least common multiple is

```math
\boxed{
\mathcal M_i
:=\operatorname{lcm}_{a,b}M_i(a,b)
=2^{n-p_{i-2}-p_{i-1}}3^{u-d_i-d_{i+1}}.}
\tag{SZA-R15.4}
```

Every common proper-window amplitude satisfies

```math
\boxed{\mathcal M_i\mid\mathcal H_i(x).}
\tag{SZA-R15.5}
```

Define

```math
h_i^{\mathrm{win}}
:=\frac{\mathcal H_i(x)}{\mathcal M_i}\in\mathbb Z.
\tag{SZA-R15.6}
```

Then

```math
\boxed{
\gcd(D,\mathcal H_i(x))
=\gcd(D,h_i^{\mathrm{win}}),
\qquad
\operatorname{ord}_{\mathbb Z/D\mathbb Z}[\mathcal H_i(x)]
=\frac D{\gcd(D,h_i^{\mathrm{win}})}.}
\tag{SZA-R15.7}
```

Let

```math
r_i:=[D^{-1}Q_i]_{\mathcal M_i}
\in\{0,\ldots,\mathcal M_i-1\},
\qquad
h_i^{(0)}:=\frac{Dr_i-Q_i}{\mathcal M_i}.
\tag{SZA-R15.8}
```

Every common amplitude is $x_i=r_i+k\mathcal M_i$, $k\in\mathbb Z$, and

```math
\boxed{
\mathcal H_i(x_i)
=\mathcal M_i(h_i^{(0)}+Dk).}
\tag{SZA-R15.9}
```

Consequently,

```math
\boxed{
Dx_i=Q_i
\iff
h_i^{(0)}+Dk=0.}
\tag{SZA-R15.10}
```

**Proof.** Forward composition reduces $Q_i$ modulo the forward dyadic
factor to its forward-window source. Backward composition does the same
modulo the backward ternary factor, up to a unit. The two `CTF-R3a`
congruences therefore combine into SZA-R15.1--SZA-R15.2. Monotonicity in the
two radii gives the largest forward and backward exponents independently,
proving SZA-R15.4. The remaining claims follow from
$\gcd(D,\mathcal M_i)=1$ and substitution of
$x_i=r_i+k\mathcal M_i$. $\square$

**Compute Support.** On the completed Spike-I certificate for ordinal
$19{,}468$ at entrance $11$, the three proper-window moduli have least common
multiple $102{,}036{,}672$, the common amplitude is $251$, and
$\mathcal H=408{,}146{,}688=4\mathcal M$. See
[`sza_window_gluing_holonomy_round_20260809.md`](../../../../../../working_data/sparse_zero_avoidance/sza_window_gluing_holonomy_round_20260809.md).

**Discussion.** Window intervals, caps, positivity conditions, reconstructed
charts, and complementary defects can still conflict. Only incompatible root
residue classes are excluded.

## SZA-R16. Crossed-Pair Concentration And Conditional Rank-Six Gate

**Status: The concentration statements are proved for every circuit in
`SZA-R15`. The rank bound and height floors are proved conditional on the
displayed all-root penultimate hypotheses and the imported positive-cycle
verification bounds.**

Put

```math
\lambda:=\log_2 3,
\qquad
\varepsilon:=n-u\lambda,
\qquad
S:=2n-\varepsilon=n+\lambda u,
```

```math
w_j^\times:=p_j+\lambda d_{j+2}.
\tag{SZA-R16.1}
```

Then

```math
\boxed{
\sum_{j=0}^{r-1}w_j^\times=S,
\qquad
\log_2\mathcal M_i
=S-(w_{i-2}^\times+w_{i-1}^\times).}
\tag{SZA-R16.2}
```

**Bound Result.** If $\mathcal M_i\le Y$, then

```math
\boxed{
\sum_{j\notin\{i-2,i-1\}}w_j^\times
\le\log_2Y.}
\tag{SZA-R16.3}
```

If $\log_2Y<S/2$, the dominant pairs of any two such roots intersect. For
$r\ge4$, there are at most two such roots, they are adjacent, and if both
occur their shared crossed arc satisfies

```math
\boxed{w_j^\times\ge S-2\log_2Y.}
\tag{SZA-R16.4}
```

For $r=3$, all three adjacent pairs may be exceptional; no two-root count is
asserted.

Assume now that, at every root $i$,

```math
x_i,\ Q_i/D\in(0,Y],
\qquad
0\ne\mathcal H_i(x_i),
\qquad
\mathcal M_i\mid\mathcal H_i(x_i).
\tag{SZA-R16.5}
```

Define

```math
B_{n,u,H}^{\mathrm{hol}}
:=\log_2((2^\varepsilon-1)Y).
```

Then

```math
\boxed{
w_{i-2}^\times+w_{i-1}^\times
>n-B_{n,u,H}^{\mathrm{hol}},}
\tag{SZA-R16.6}
```

```math
\boxed{
r(n-B_{n,u,H}^{\mathrm{hol}})
<4n-2\varepsilon.}
\tag{SZA-R16.7}
```

For the CTF-R3b cap

```math
Y=Y_{n,u,H}
=\frac{2^{H-1}}
{3(2^{1/u}-1)(2^{\varepsilon/u}-1)},
```

one has

```math
\boxed{
B_{n,u,H}^{\mathrm{hol}}
=H-1+
\log_2
\frac{\sum_{j=0}^{u-1}2^{j\varepsilon/u}}
{3(2^{1/u}-1)},}
\tag{SZA-R16.8}
```

```math
\boxed{
B_{n,u,H}^{\mathrm{hol}}
\le
H-1+2\log_2u+\varepsilon-\log_2(3\log2).}
\tag{SZA-R16.9}
```

**Bound Result.** Suppose a hypothetical nontrivial positive cycle has a
penultimate circuit with the same $(n,u,H,r)$, satisfying `CTF-R3`
$H+r\le z+1$ and SZA-R16.5 at every root with the CTF-R3b cap. Conditional
on the imported verified basin through $2^{71}$ and the imported odd-length
floor $u>1.375\times10^{11}$,

```math
\boxed{r\le6.}
\tag{SZA-R16.10}
```

Under the same hypotheses,

```math
\boxed{
r=6
\Longrightarrow
H>
\frac n3-\frac23\varepsilon-2\log_2u
+1+\log_2(3\log2),}
\tag{SZA-R16.11}
```

```math
\boxed{
r=5
\Longrightarrow
H>
\frac n5-\frac35\varepsilon-2\log_2u
+1+\log_2(3\log2).}
\tag{SZA-R16.12}
```

For $r=6$, define

```math
e_i
:=w_i^\times+w_{i+1}^\times
-(n-B_{n,u,H}^{\mathrm{hol}})>0.
```

Then

```math
\boxed{
\sum_ie_i
=6B_{n,u,H}^{\mathrm{hol}}-2n-2\varepsilon,
\qquad
w_{i+2}^\times-w_i^\times=e_{i+1}-e_i.}
\tag{SZA-R16.13}
```

**Proof.** SZA-R16.2 follows from the cyclic exponent sums and
`SZA-R15.4`; SZA-R16.3 is its complement form. Two subsets of total weight
greater than $S/2$ intersect. For $r\ge4$, a pairwise-intersecting family of
cyclic adjacent pairs has size at most two, and inclusion--exclusion proves
SZA-R16.4.

Under SZA-R16.5,
$\mathcal M_i\le|Dx_i-Q_i|<DY$. Substitute
$D=2^{n-\varepsilon}(2^\varepsilon-1)$ into SZA-R16.2 and sum over $i$ to
prove SZA-R16.6--SZA-R16.7. The finite geometric sum proves SZA-R16.8;
$\sum_j2^{j\varepsilon/u}\le u2^\varepsilon$ and
$2^{1/u}-1>(\log2)/u$ prove SZA-R16.9.

For a nontrivial positive cycle, the verified basin and the minimum-state
inequality give

```math
0<\varepsilon/u
<2^{-71}/(3\log2).
```

If $r\ge7$, combine $H-1\le z-r$, SZA-R16.7, and SZA-R16.9. The resulting
contradiction margin is bounded below by

```math
(7-4\log_2 3)u+49-14\log_2u
+7\log_2(3\log2)-9\varepsilon>0
```

for every $u>1.375\times10^{11}$; the lower bound is increasing there. This
proves SZA-R16.10. Solving SZA-R16.7 at $r=6$ and $r=5$, then applying
SZA-R16.9, proves SZA-R16.11--SZA-R16.12. Direct summation and subtraction
prove SZA-R16.13. $\square$

**Discussion.** SZA-R16.10 does not apply to the terminal exact circuit,
whose holonomy is zero. It becomes usable only after proving that a canonical
penultimate collision state supplies SZA-R16.5 at every root.

## SZA-R17. Canonical Collision Carry And Parent-Connector Obstruction

**Status: Proved for every positive integral legal bridge and canonical
top-clipped parent in the common result context. The proper-window conclusion
assumes clipped-parent top rank $r\ge3$.**

Let $L$ have height $H\ge1$, and put

```math
K_t:=\min\{L_t,H-1\},
\qquad
e_t:=\mathbf1_{\{L_t=H\}}.
```

Let $\mathsf A$ be the phase transfer matrix and define

```math
\mathbf v:=\mathbf v(K),
\quad
\mathbf q:=\mathbf q^{\mathrm{snap}}(K)
=\mathbf q^{\mathrm{par}}(\mathbf e),
\quad
\mathbf c^{\mathrm{col}}:=\mathbf e+2\mathbf q,
\quad
\mathbf s:=\mathsf A^{-1}\mathbf c^{\mathrm{col}}.
```

Put

```math
b_t:=e_t-2^{a_t}e_{t+1},
\qquad
\mathbf k:=\operatorname{nint}(\mathsf A^{-1}\mathbf b).
```

Then

```math
\boxed{\mathbf s=-\mathbf e-2\mathbf k.}
\tag{SZA-R17.1}
```

If $\mathbf m=\mathbf m^{\mathrm{snap}}(K)$, $\mathbf y$ is the terminal
repayment of $L$, and $\mathbf y':=(\mathbf y-\mathbf e)/2$, then

```math
\boxed{
\mathbf y=2\mathbf m-\mathbf s,
\qquad
\mathbf y'=\mathbf m+\mathbf k.}
\tag{SZA-R17.2}
```

If $t_i$ is a CTF top entrance of $K$, then

```math
K_{t_i}=L_{t_i}=H-2,
\qquad
e_{t_i}=0,
\qquad
s_{t_i}\in2\mathbb Z_{\ge0}.
\tag{SZA-R17.3}
```

Therefore $s_{t_i}$ cannot equal an integral CTF entrance amplitude, which
is positive odd.

For the canonical CTF arcs $I_i=[t_i,t_{i+1})$, write

```math
A_i=2^{p_i},
\qquad
B_i=3^{d_i},
\qquad
c_i^-:=\Theta_{I_i}(\mathbf q^{\mathrm{peel}}(K)),
\qquad
z_i:=s_{t_i},
```

and define $\Delta_i:=A_i z_{i+1}-B_i z_i-c_i^-$. Then

```math
\boxed{
\Delta_i
=\Theta_{I_i}
(\mathbf c^{\mathrm{col}}-\mathbf q^{\mathrm{peel}}(K))
\equiv1\pmod2.}
\tag{SZA-R17.4}
```

If every $z_i$ satisfied every proper two-sided parent-window congruence,
then, with

```math
M_i:=2^{n-p_{i-2}-p_{i-1}}3^{u-d_i-d_{i+1}},
```

one would have

```math
\boxed{
G_i
:=\gcd(A_iM_{i+1},B_iM_i)
=2^{n-p_{i-2}-p_{i-1}}
3^{u-d_{i+1}-d_{i+2}}
\mid\Delta_i.}
\tag{SZA-R17.5}
```

For $r\ge3$, $G_i$ is even. Hence

```math
\boxed{
r\ge3
\Longrightarrow
(s_{t_i})_i\text{ cannot satisfy all proper parent-window congruences}.}
\tag{SZA-R17.6}
```

Finally, let a maximal zero run of $\mathbf s$ have positive boundary states
$s_p,s_q$. `APS-R13` gives $s_p,s_q\in\{1,2\}$. Its contracted source cannot
vanish, since that would imply

```math
2^{N_I}s_q=3^{|I|}s_p,
\qquad |I|\ge1,
\tag{SZA-R17.7}
```

and therefore $3\mid s_q$. Thus

```math
\boxed{
\text{every maximal collision-state zero component carries a nonzero seam}.}
\tag{SZA-R17.8}
```

**Proof.** `APS-R11.4` gives
$\mathbf q=\mathbf b-\mathsf A\mathbf k$ and
$\mathsf A\mathbf e=-\mathbf e-2\mathbf b$. Hence
$\mathbf c^{\mathrm{col}}=-\mathsf A(\mathbf e+2\mathbf k)$, proving
SZA-R17.1. The `APS-R11` collision identity
$\mathbf s=2\mathbf m-\mathbf y$ then proves SZA-R17.2.

At a CTF entrance of the height-$(H-1)$ profile $K$, the entrance phase has
height $H-2$; clipping changes only height-$H$ phases. This proves
SZA-R17.3, and exact state valuation makes the corresponding integral CTF
amplitude odd.

Phase contraction gives
$A_i z_{i+1}-B_i z_i=\Theta_{I_i}(\mathbf c^{\mathrm{col}})$.
CTF-R2 gives $q_{t_i}^{\mathrm{peel}}=-1$, whereas
$c_{t_i}^{\mathrm{col}}$ is even. The first block-character coefficient is
odd and every later coefficient is even, proving SZA-R17.4.

If all proper windows held, `SZA-R15.4` would give
$M_i\mid Dz_i-Q_i$. Combining adjacent roots with
$A_iQ_{i+1}-B_iQ_i=Dc_i^-$ gives $G_i\mid D\Delta_i$. Since
$\gcd(D,G_i)=1$, direct prime-exponent calculation proves SZA-R17.5. For
$r\ge3$, the displayed dyadic exponent is the positive sum on the remaining
arcs, proving SZA-R17.6. The APS-R13 boundary classification and coprimality
of $2$ and $3$ prove SZA-R17.7--SZA-R17.8. $\square$

**Discussion.** The collision state is a bounded carry between the actual
parent shadow and terminal state. It is neither the canonical parent CTF
amplitude nor an all-window substitute. A zero component is not locally a
closed correction. `SZA-R16` remains a valid conditional theorem, but this
canonical collision state does not supply its all-root hypotheses.

## SZA-R18. Exact Carry--Valuation Terminal Normal Form

**Status: Proved for every nonzero legal parent-depth path and its canonical
top-clipped child in `APS-R23`.**

Let $L$ have height $H\ge1$ and define

```math
r_t:=H-L_t,
\qquad
e_t:=\mathbf1_{\{r_t=0\}},
\qquad
d_t:=(r_t-1)_+.
```

Put

```math
\mathbf q^{\mathrm{par}}
:=\mathbf q^{\mathrm{par}}(\mathbf e),
\qquad
\mathbf s(\mathbf e)
:=\Pi_{\mathbf e}(\mathsf A^{-1}\mathbf e).
```

Then positive terminal closure is equivalent to the existence of
$\mathbf m\in\mathbb Z^u$ satisfying

```math
\boxed{
\mathsf A\mathbf m
=2^{\mathbf d}+\mathbf q^{\mathrm{par}}}
\tag{SZA-R18.1}
```

and

```math
\boxed{
2\mathbf m-\mathbf s(\mathbf e)
\in2^{\mathbf r}(2\mathbb Z+1)^u_{>0}.}
\tag{SZA-R18.2}
```

For every coordinate with $r_t\ge1$, SZA-R18.2 is equivalent to

```math
\boxed{
m_t
\equiv
\frac{s_t(\mathbf e)}2+2^{r_t-1}
\pmod{2^{r_t}}.}
\tag{SZA-R18.3}
```

**Proof.** `APS-R23` gives
$\mathbf v(K)=2^{\mathbf d}$ and
$\mathbf v(L)=2^{\mathbf r}=2\mathbf v(K)-\mathbf e$. By `APS-R18`, exact
collision is equivalent to SZA-R18.1. Put
$\mathbf y:=2\mathbf m-\mathbf s(\mathbf e)$. Since

```math
\mathsf A\mathbf s(\mathbf e)
=\mathbf e+2\mathbf q^{\mathrm{par}},
```

SZA-R18.1 gives $\mathsf A\mathbf y=2^{\mathbf r}$. By `APS-R8.7`, this
repayment is positive integral exactly when
$\mathbf y\in2^{\mathbf r}(2\mathbb Z+1)^u_{>0}$, proving the equivalence.
For $r_t\ge1$, collision parity makes $s_t(\mathbf e)$ even; division by two
gives SZA-R18.3. $\square$

**Discussion.** `SZA-R20` proves that this exact normal form is a one-level
affine gauge of the original repayment equation: SZA-R18.2 follows
automatically once SZA-R18.1 is integrally solvable. It is retained as a
correct equivalence, not an independent obstruction gate.

## SZA-R19. Transfer-Only Window-Nonimplication Family

**Status: Proved for every fixed cycle-facing transfer matrix and binary mask
whose parity collision state is nonnegative. No legal bridge-source
realization is claimed.**

Fix $\mathsf A$, $\mathbf e\in\{0,1\}^u$, and put

```math
\mathbf q:=\mathbf q^{\mathrm{par}}(\mathbf e),
\qquad
\mathbf s:=\Pi_{\mathbf e}(\mathsf A^{-1}\mathbf e)\ge0,
\qquad
\mathbf g:=D\mathsf A^{-1}\mathbf1\in\mathbb Z_{>0}^u.
```

For a root $p$ and integers $N,r$, define

```math
\mathbf m_{N,r}:=N\mathbf g+r\mathbf e_p,
\qquad
\mathbf v_{N,r}:=\mathsf A\mathbf m_{N,r}-\mathbf q,
\qquad
\mathbf y_{N,r}:=2\mathbf m_{N,r}-\mathbf s.
\tag{SZA-R19.1}
```

For every fixed $r$ and all sufficiently large $N$,
$\mathbf v_{N,r},\mathbf y_{N,r}>0$,
$\mathbf m_{N,r}$ is the exact nearest-integer shadow of
$\mathsf A^{-1}\mathbf v_{N,r}$, and

```math
\boxed{
\mathsf A\mathbf y_{N,r}=2\mathbf v_{N,r}-\mathbf e.}
\tag{SZA-R19.2}
```

For any fixed proper-window modulus $M$ at root $p$,

```math
\boxed{
Ds_p-Q_p(\mathbf v_{N,r})
=Ds_p-Dm_{N,r,p}
+\operatorname{Char}_{a,p}(\mathbf q).}
\tag{SZA-R19.3}
```

Increasing $r$ by one changes SZA-R19.3 by $-D$. Since $\gcd(D,M)=1$,
these values run through every class modulo $M$. Consequently,

```math
\boxed{
\text{collision algebra, positivity, and nearest-shadow structure alone}
\not\Longrightarrow
\text{any specified parent-window congruence}.}
\tag{SZA-R19.4}
```

**Proof.** `APS-R18.3` gives
$\mathsf A^{-1}\mathbf q\in(-1/2,1/2)^u$, so $\mathbf m_{N,r}$ is the exact
nearest shadow. Also $\mathsf A\mathbf g=D\mathbf1$; hence positivity holds
for large $N$. The identity
$\mathsf A\mathbf s=\mathbf e+2\mathbf q$ proves SZA-R19.2. Finally,
$D(\mathsf A^{-1}\mathbf v_{N,r})_p=Q_p(\mathbf v_{N,r})$ and
$D(\mathsf A^{-1}\mathbf q)_p=\operatorname{Char}_{a,p}(\mathbf q)$ prove
SZA-R19.3. Coprimality proves SZA-R19.4. $\square$

**Discussion.** Any valid replacement connector must use the special source
$v_t=2^{(r_t-1)_+}$ and the legal nesting of the parent-depth path. It cannot
be a formal consequence of collision positivity or the parity quantizer.

## SZA-R20. One-Level Parent Gauge Collapse

**Status: Proved for every nonzero legal parent-depth path and canonical
top-clipped child in `APS-R23`.**

Retain the `SZA-R18` definitions

```math
e_t:=\mathbf1_{\{r_t=0\}},
\qquad
d_t:=(r_t-1)_+,
\qquad
\mathbf s:=\Pi_{\mathbf e}(\mathsf A^{-1}\mathbf e),
\qquad
\mathbf q:=\mathbf q^{\mathrm{par}}(\mathbf e),
```

and put

```math
\mathbf b:=2^{\mathbf d}+\mathbf q,
\qquad
\widetilde{\mathbf m}:=\mathsf A^{-1}\mathbf b,
\qquad
\mathbf y:=\mathsf A^{-1}2^{\mathbf r}.
```

Then

```math
\boxed{
2\mathbf b=2^{\mathbf r}+\mathsf A\mathbf s,
\qquad
\widetilde{\mathbf m}=\frac{\mathbf y+\mathbf s}{2},
\qquad
\mathbf y=2\widetilde{\mathbf m}-\mathbf s.}
\tag{SZA-R20.1}
```

For every such legal path,

```math
\boxed{
\mathbf y>0,
\qquad
\mathbf s\ge0,
\qquad
\widetilde{\mathbf m}>0.}
\tag{SZA-R20.2}
```

Moreover,

```math
\boxed{
\widetilde{\mathbf m}\in\mathbb Z^u
\iff
\mathbf y\in\mathbb Z^u.}
\tag{SZA-R20.3}
```

When these equivalent conditions hold,

```math
\boxed{
y_t\in2^{r_t}(2\mathbb Z+1)_{>0}
\qquad(t\in\mathbb Z/u\mathbb Z).}
\tag{SZA-R20.4}
```

In $\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z$,

```math
\boxed{
2[\mathbf b]=[2^{\mathbf r}],
\qquad
[\mathbf b]=2^{-1}[2^{\mathbf r}],
\qquad
\operatorname{ord}[\mathbf b]=\operatorname{ord}[2^{\mathbf r}].}
\tag{SZA-R20.5}
```

At every root $t$,

```math
\boxed{
2\operatorname{Char}_{a,t}(\mathbf b)
=\operatorname{Char}_{a,t}(2^{\mathbf r})+Ds_t.}
\tag{SZA-R20.6}
```

Consequently,

```math
\boxed{
\mathsf A^{-1}\mathbf b\in\mathbb Z^u
\iff
\mathsf A^{-1}2^{\mathbf r}\in\mathbb Z^u,}
\tag{SZA-R20.7}
```

and the positivity and valuation line `SZA-R18.2` supplies no additional
one-level obstruction beyond the integrality line `SZA-R18.1`.

**Proof.** Coordinatewise,
$2^{r_t}=2^{d_t+1}-e_t$. `APS-R18.2` gives
$2\mathbf q=\mathsf A\mathbf s-\mathbf e$, proving SZA-R20.1. Positive
Green response gives $\mathbf y>0$ and
$\mathsf A^{-1}\mathbf e>0$. Coordinatewise nearest rounding in the parity
class gives $\mathbf s\ge0$, proving SZA-R20.2.

SZA-R20.1 proves the forward implication in SZA-R20.3. If $\mathbf y$ is
integral, `APS-R2` and odd $D$ give $\nu_2(y_t)=r_t$, so
$\mathbf y\equiv\mathbf e\equiv\mathbf s\pmod2$ and
$(\mathbf y+\mathbf s)/2$ is integral. This also proves SZA-R20.4.
Passing SZA-R20.1 to the odd cyclic cokernel proves SZA-R20.5. Applying the
rooted character proves SZA-R20.6, and the cyclic cokernel criterion proves
SZA-R20.7. $\square$

**Discussion.** The one-level parent equation is an affine gauge of the
original repayment equation, not an independent obstruction.

## SZA-R21. Canonical Residual Section And Collision Equivalence

**Status: Proved for the fixed positive-$D$ transfer matrix in the common
result context and every integer source.**

For $\mathbf v\in\mathbb Z^u$, put

```math
\boldsymbol\eta:=\mathsf A^{-1}\mathbf v,
\qquad
\mathbf m:=\operatorname{nint}(\boldsymbol\eta),
\qquad
\mathbf q^{\mathrm{snap}}(\mathbf v)
:=\mathsf A\mathbf m-\mathbf v.
```

Then

```math
\boxed{
\mathbf q^{\mathrm{snap}}(\mathbf v+\mathsf A\mathbf z)
=\mathbf q^{\mathrm{snap}}(\mathbf v)
\qquad(\mathbf z\in\mathbb Z^u).}
\tag{SZA-R21.1}
```

The induced map is a bijection

```math
\boxed{
\operatorname{coker}\mathsf A
\xrightarrow{\ \sim\ }
\mathcal Q^{\mathrm{snap}}
:=\mathsf A((-1/2,1/2)^u)\cap\mathbb Z^u,
\qquad
[\mathbf v]\longmapsto\mathbf q^{\mathrm{snap}}(\mathbf v).}
\tag{SZA-R21.2}
```

**Bound Result.**

In particular,

```math
\boxed{|\mathcal Q^{\mathrm{snap}}|=D.}
\tag{SZA-R21.3}
```

The parity section obeys

```math
\boxed{
2[\mathbf q^{\mathrm{par}}(\mathbf e)]=-[\mathbf e].}
\tag{SZA-R21.4}
```

For a legal parent-depth path,

```math
\boxed{
\mathbf q^{\mathrm{snap}}(2^{\mathbf d})
=\mathbf q^{\mathrm{par}}(\mathbf e)
\iff
[2^{\mathbf d+1}-\mathbf e]
=[2^{\mathbf r}]=0.}
\tag{SZA-R21.5}
```

**Proof.** Translation by $\mathsf A\mathbf z$ translates both
$\boldsymbol\eta$ and its nearest shadow by $\mathbf z$, proving SZA-R21.1.
Equal residuals imply that the source difference lies in
$\mathsf A\mathbb Z^u$, so the induced map is injective. Conversely, if
$\mathbf q=\mathsf A\boldsymbol\xi\in\mathbb Z^u$ with
$\boldsymbol\xi\in(-1/2,1/2)^u$, the source $-\mathbf q$ has nearest shadow
zero and snap residual $\mathbf q$. This proves SZA-R21.2; the cyclic Smith
form proves SZA-R21.3.

Equation `APS-R18.2` proves SZA-R21.4. The snap residual of
$2^{\mathbf d}$ represents $-[2^{\mathbf d}]$. Multiplication by two is an
automorphism of the odd cokernel, so its class equals the parity-residual
class exactly when $[2^{\mathbf d+1}-\mathbf e]=[2^{\mathbf r}]=0$.
Uniqueness in SZA-R21.2 upgrades equality of classes to equality of residual
vectors, proving SZA-R21.5. $\square$

**Discussion.** Bounded snap residuals are not a sparse exceptional family;
they are a complete canonical coordinate system for all $D$ obstruction
classes.

## SZA-R22. Automatic Local-Adic Compatibility And Synchronized Denominator

**Status: Proved for every integer parent source on the fixed positive-$D$
transfer matrix. Exact dyadic valuations additionally use a legal
parent-depth source.**

For every prime $p\nmid D$,

```math
\boxed{\mathsf A\in GL_u(\mathbb Z_p).}
\tag{SZA-R22.1}
```

Consequently, for every $B,C\ge1$, the parent equation has a unique solution

```math
\boxed{
\mathbf m_{B,C}
\in(\mathbb Z/2^B3^C\mathbb Z)^u,
\qquad
\mathsf A\mathbf m_{B,C}\equiv\mathbf b\pmod{2^B3^C},}
\tag{SZA-R22.2}
```

and these solutions are compatible under reduction. For a legal depth path,
the unique $2$-adic solution additionally satisfies

```math
\boxed{
\nu_2(y_t)=r_t,
\qquad
\widetilde m_t
\equiv
\frac{s_t}{2}+2^{r_t-1}
\pmod{2^{r_t}}
\quad(r_t\ge1).}
\tag{SZA-R22.3}
```

**Bound Result.**

Let

```math
M
:=\operatorname{ord}[\mathbf b]
=\frac{D}{\gcd(D,\operatorname{Char}_{a,0}(\mathbf b))}
=\frac{D}{\gcd(D,\operatorname{Char}_{a,0}(2^{\mathbf r}))}.
\tag{SZA-R22.4}
```

Then $M$ is the least positive integer with
$M\widetilde{\mathbf m}\in\mathbb Z^u$, and every coordinate of both
$\widetilde{\mathbf m}$ and $\mathbf y$ has exact reduced denominator $M$:

```math
\boxed{
\operatorname{den}(\widetilde m_t)
=\operatorname{den}(y_t)
=M
\qquad(t\in\mathbb Z/u\mathbb Z).}
\tag{SZA-R22.5}
```

In particular,

```math
\boxed{
\widetilde m_t\in\mathbb Z\text{ for one }t
\iff
\widetilde{\mathbf m}\in\mathbb Z^u.}
\tag{SZA-R22.6}
```

Writing

```math
\theta_t:=\widetilde m_t\pmod{\mathbb Z}
\in\frac1M\mathbb Z/\mathbb Z,
```

the fractional orbit is source-free:

```math
\boxed{
2^{a_t+1}\theta_{t+1}=3\theta_t\pmod1.}
\tag{SZA-R22.7}
```

One phase determines the complete fractional vector, and

```math
\boxed{
3^u2^{-n}\equiv1\pmod M.}
\tag{SZA-R22.8}
```

The full-order band is characterized by

```math
\boxed{
M=D
\iff
\gcd(D,\operatorname{Char}_{a,0}(2^{\mathbf r}))=1.}
\tag{SZA-R22.9}
```

**Proof.** Since $\det\mathsf A=\pm D$, SZA-R22.1 is immediate and the
Chinese remainder theorem proves SZA-R22.2. `APS-R2` gives
$\nu_2(Dy_t)=r_t$; odd $D$ proves the first part of SZA-R22.3, and
$\mathbf y=2\widetilde{\mathbf m}-\mathbf s$ proves its congruence.

The cyclic character gives the order formula SZA-R22.4; SZA-R20.6 and odd
$D$ give its second form. For $p\mid D$, the recurrence

```math
2^{a_t+1}\widetilde m_{t+1}=3\widetilde m_t+b_t
```

has $p$-unit transfer coefficients. A negative $p$-valuation propagates
unchanged, while one $p$-integral coordinate forces all coordinates to be
$p$-integral. Hence every coordinate has the same exact denominator $M$.
Since $M$ is odd and $\mathbf y=2\widetilde{\mathbf m}-\mathbf s$, the same
holds for $\mathbf y$, proving SZA-R22.5--SZA-R22.6.

Reduction of the recurrence modulo $\mathbb Z$ proves SZA-R22.7. Since
$M\mid D=2^n-3^u$ and $M$ is odd, SZA-R22.8 follows. The order formula gives
SZA-R22.9. $\square$

**Discussion.** Every legal one-level parent system has compatible binary
and ternary digits to arbitrary depth. Its only nontrivial datum is one odd
$D$-torsion phase. Therefore no one-level dyadic valuation-reset argument can
separate terminal from nonterminal legal paths.

## SZA-R23. Canonical-Cube Unit Phase And Coverage

**Status: Proved on every `SZA-R7` canonical legal cube in the common result
context. The distinguished-zero coverage bound is conditional only on the
supplied input vertex being a zero. The mechanical-base physical bound is for
exact endpoint recovery or decision uniform in a supplied target label, not
for the distinguished zero alone.**

Retain $\mathcal A(L)$ and $c_t(L)$ from `SZA-R7`. Thus

```math
L_t^\sigma:=L_t+\sigma_t,
\qquad
\sigma\in\{0,1\}^{\mathcal A(L)},
\qquad
|\mathcal A(L)|=\delta(L)-1.
```

Put

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
m_t:=t+U_t=\left\lfloor\frac{tn}{u}\right\rfloor.
```

The word $w(L)$ has one-positions $m_t-L_t$, so

```math
\rho(w(L))
=\sum_{t=0}^{u-1}2^{m_t-L_t}3^{u-t-1}.
```

The existing cube increment is therefore

```math
c_t(L)
=2^{t+U_t-L_t-1}3^{u-t-1}
\qquad(t\in\mathcal A(L)).
\tag{SZA-R23.1}
```

Every $c_t(L)$ is a unit modulo $D$.

### SZA-R23a. Exact Endpoint Phase And Edgewise Zero Isolation

For every cube vertex,

```math
\boxed{
\rho(w(L^\sigma))
=\rho(w(L))
-\sum_{t\in\mathcal A(L)}\sigma_tc_t(L).}
\tag{SZA-R23.2}
```

Consequently,

```math
\boxed{
D\mid\rho(w(L^\sigma))
\Longrightarrow
D\nmid\rho(w(L^{\sigma\oplus e_t}))
\quad(t\in\mathcal A(L)).}
\tag{SZA-R23.3}
```

Thus the distinguished zero set is an independent set in every canonical
cube graph.

**Proof.** Raising $L_t$ by one shifts the $t$th one-position from
$m_t-L_t$ to $m_t-L_t-1$. Its endpoint contribution decreases by

```math
2^{m_t-L_t-1}3^{u-t-1}=c_t(L).
```

The `SZA-R7` coordinates are simultaneously legal and additive, proving
(SZA-R23.2). Since $D$ is coprime to $6$, each increment is a unit modulo
$D$, so adjacent vertices cannot both have residue zero. $\square$

### SZA-R23b. Full Nonprincipal Multilinear Phase Degree

Put $\zeta_D:=e^{2\pi i/D}$. For every $k\not\equiv0\pmod D$,

**Bound Result.**

```math
\boxed{
\zeta_D^{k\rho(w(L^\sigma))}
=
\zeta_D^{k\rho(w(L))}
\prod_{t\in\mathcal A(L)}
\left(
1+
(\zeta_D^{-kc_t(L)}-1)\sigma_t
\right).}
\tag{SZA-R23.4}
```

The unique multilinear polynomial representing this character on the cube
has degree exactly $\delta(L)-1$, and every multilinear coefficient is
nonzero.

**Proof.** Exponentiate (SZA-R23.2). Multiplication by the unit $c_t(L)$
preserves nonzero residues modulo $D$, so
$\zeta_D^{-kc_t(L)}-1\ne0$ for every coordinate. Each multilinear
coefficient is the nonzero leading phase times a product of a subset of these
nonzero factors. $\square$

### SZA-R23c. Composition-Stable Cube-Coordinate Coverage

Consider an adaptive transcript on the declared cube. At round $i$ it may
choose a coordinate set $R_i\subseteq\mathcal A(L)$ from the previous
transcript and observe an arbitrary function
$\phi_i(\sigma|_{R_i})$. The method may use arbitrarily many rounds,
nonlinear functions, relation processing, and output bits, and may know
$(n,u,z,D)$, the canonical root, and the target $0$. It receives no endpoint-
residue, exact integral-state, or state-genealogy oracle.

**Bound Result.** If the method correctly decides distinguished-zero
membership at every cube vertex and $\sigma^\star$ is a zero vertex, then

```math
\boxed{
\left|
\bigcup_iR_i(\sigma^\star)
\right|
\ge|\mathcal A(L)|
=\delta(L)-1.}
\tag{SZA-R23.5}
```

For a hypothetical nontrivial positive cycle in least parity period, take its
canonical bridge $L$ as the cube base and $\sigma^\star=0$ as the zero input.
Then

```math
\boxed{
\left|
\bigcup_iR_i(0)
\right|
\ge\delta(L)-1\ge40.}
\tag{SZA-R23.6}
```

**Proof.** If the union in (SZA-R23.5) omits $t$, the inputs
$\sigma^\star$ and $\sigma^\star\oplus e_t$ give the same first
observation. Inductively they give the same adaptive choices and complete
transcript. Equation (SZA-R23.3) gives opposite zero labels, a contradiction.
The cycle-facing floor $\delta(L)\ge41$ gives (SZA-R23.6). $\square$

### SZA-R23d. Mechanical Base Cube And Physical Coverage

At the zero bridge,

```math
\boxed{
\mathcal A(0)
=\{p\in\{1,\ldots,u-1\}:a_{p-1}=1\},
\qquad
|\mathcal A(0)|=z-1.}
\tag{SZA-R23.7}
```

For $S\subseteq\mathcal A(0)$, put $L^S:=\mathbf1_S$. Then $L^S$ is legal,
and $w(L^S)$ is obtained from $w_{\mathrm{mech}}:=w(0)$ by the independent
swaps

```math
01\longmapsto10
\qquad\text{on}\qquad
I_p:=\{m_p-1,m_p\},
\quad p\in S.
\tag{SZA-R23.8}
```

The pairs $I_p$ are disjoint, and

```math
\boxed{
\rho(w(L^S))
=\rho(w_{\mathrm{mech}})
-\sum_{p\in S}2^{m_p-1}3^{u-p-1}.}
\tag{SZA-R23.9}
```

**Bound Result.** Consider an adaptive exact-bit or window method whose
charged physical coverage is the union of all physical positions on which
its observations depend; every position in a queried window is charged. Any
method that either recovers $[\rho(W)]_D$ on this cube or correctly decides
$[\rho(W)]_D=\zeta$ for every supplied target label $\zeta$ has worst-case
coverage

```math
\boxed{
\left|\bigcup_iR_i^{\mathrm{phys}}\right|
\ge z-1.}
\tag{SZA-R23.10}
```

On the displayed row, this is
$z-1=80{,}448{,}749{,}304$ physical positions.

**Proof.** A $0\to1$ transition of $\mathbf1_S$ at $p$ can occur only when
$p\in\mathcal A(0)$, so `SZA-R7.3` gives legality. The $p$th mechanical one
moves from $m_p$ to $m_p-1$, proving (SZA-R23.8)--(SZA-R23.9). If
$p<q$ lie in $\mathcal A(0)$, then $a_{q-1}=1$ gives
$m_q-m_p\ge2$, so the swap pairs are disjoint.

On input $w_{\mathrm{mech}}$, coverage below $z-1$ leaves one of the
$z-1$ disjoint pairs untouched. The adaptive transcript is identical on
$w_{\mathrm{mech}}$ and $w(L^{\{p\}})$, while (SZA-R23.9) changes the
residue by a unit. This contradicts exact recovery. For uniformly labeled-
target decision, use the common supplied label
$\zeta=[\rho(w_{\mathrm{mech}})]_D$. $\square$

**Discussion.** Full multilinear degree does not imply general circuit
hardness: (SZA-R23.4) is itself a product of unary factors. The coordinate
lower bound charges complete aggregate coordinate coverage but deliberately
excludes global endpoint and genealogy oracles. The stronger mechanical
physical bound uses a nonzero supplied label and is not a distinguished-zero
lower bound.

## Consequences And Open Boundary

SZA-R7 supplies a canonical cube of dimension $\delta(L)-1$ at every legal
bridge, while SZA-R8 identifies each frequency with a bounded dual residual
word and rewrites the height-stratified target phase as a primal--dual
pairing. SZA-R9 proves the exact Wronskian and joint seam-size constraints.
SZA-R10 identifies the low dyadic digits of terminal states, with the exact
one-bit loss at CTF top entrances. SZA-R11 identifies every proper-window
defect with the rooted global holonomy. SZA-R12 shows that the one-bit loss is
exactly matched by the entrance-state cap and yields height-independent
tower--window localization outside one logarithmic-rank giant-arc branch.
SZA-R13 proves that the complete canonical-cube family is exponentially
redundant. SZA-R14 parameterizes every bounded-complement dual seam by a short
frequency certificate. SZA-R15 collapses every proper-window root congruence
to one global class and reduces its remaining integrality question to one
scalar lift. SZA-R16 turns nonunique localization into crossed-pair
concentration and gives a conditional rank-six gate for an all-root
penultimate connector. SZA-R17 proves that the canonical collision carry is
not that connector: its clipped-parent entrance values are even, its
canonical all-window defects are odd, and its zero components are locally
nonneutral. SZA-R18 replaces the failed identification by an exact coupled
parent-shadow/carry/valuation terminal system. SZA-R19 proves that collision
algebra and positivity alone cannot force even one prescribed parent-window
class. SZA-R20 proves that this one-level parent system is an affine gauge of
the original repayment equation, with automatic positivity and no additional
valuation gate. SZA-R21 identifies the bounded snap residuals with a
canonical section of all $D$ cokernel classes and reduces parent collision to
the original terminal obstruction. SZA-R22 proves automatic compatibility at
the binary and ternary primes, one synchronized odd denominator at every
phase, and homogeneous one-phase fractional transport. SZA-R23 gives exact
unit endpoint phase on every canonical cube, isolates zeros along cube edges,
and proves complete coordinate coverage for the declared target-sensitive
observation class.

No result here proves a bounded-overlap aggregation of canonical cubes,
target-specific Fourier cancellation, a full-coefficient major-arc inverse
theorem, nonintegrality of the uniquely pinned ordinary amplitude,
vanishing-holonomy exclusion, an old-top coarse connector, a valuation-reset
obstruction, cross-level nearest-rounding transversality, bounded-rank parent
exclusion, an $S$-unit grammar, a lower bound against endpoint or genealogy
oracles, or positive-cycle exclusion.

## Source Map

| Result | Source material | Canonical imports |
|---|---|---|
| `SZA-R1` | revised research-posture return, sparse-state barrier | `CTF-R13c`, `SDP-R18a`, `CC-R11`, Parseval |
| `SZA-R2` | revised research-posture return, exact Fourier formulation | legal-path definition, rooted-loss decomposition, character orthogonality |
| `SZA-R3` | revised research-posture return, Boolean-cube lemma | additive one-cell obstruction weights |
| `SZA-R4` | revised research-posture return, backward tower formulation | `APS-R17` |
| `SZA-R5` | revised research-posture return, suffix identities | `APS-R17`, `APS-R23` |
| `SZA-R6` | TID-2 tower-to-proper-window theory spike and verification audit | `APS-R17`, positive Green geometry, repayment valuation rigidity, `CTF-R2`, `CTF-R3`, `CTF-R3b` |
| `SZA-R7` | primal--dual holonomy theory return and verification audit | legal gap word, rooted-loss cell charge, `SZA-R3` |
| `SZA-R8` | primal--dual holonomy theory return and verification audit | transfer character identity, APS nearest-shadow residual |
| `SZA-R9` | primal--dual holonomy theory return and verification audit | `SZA-R8`, APS primal residual, centered seam arithmetic |
| `SZA-R10` | primal--dual holonomy theory return and verification audit | `SZA-R5`, `APS-R17`, `SZA-R6` top peel |
| `SZA-R11` | primal--dual holonomy theory return and verification audit | `CTF-R3a` block composition, cyclic affine recurrence |
| `SZA-R12` | tower--window localization correction return and verification audit | `SZA-R6`, `SZA-R10.6`, `CTF-R3a`, `CTF-R15`, `OAC-R8` |
| `SZA-R13` | post-compute rank-one holonomy return and verification audit | `SZA-R7`, `CTF-R13c` exact rank distribution |
| `SZA-R14` | post-compute rank-one holonomy return and verification audit | `SZA-R9b` dual seam law |
| `SZA-R15` | post-compute rank-one holonomy return and verification audit | `CTF-R3a`, `SZA-R11`, cyclic affine composition |
| `SZA-R16` | post-compute rank-one holonomy return and verification audit | `SZA-R15`, `CTF-R3`, `CTF-R3b`, imported positive-cycle verification bounds |
| `SZA-R17` | penultimate connector failure return and verification audit | `APS-R11`, `APS-R13`, `APS-R18`, `CTF-R2`, `SZA-R15` |
| `SZA-R18` | penultimate connector failure return and verification audit | `APS-R8`, `APS-R18`, `APS-R23` |
| `SZA-R19` | penultimate connector failure return and verification audit | `APS-R18`, positive Green geometry, cyclic transfer character |
| `SZA-R20` | parent gauge-collapse return and verification audit | `APS-R2`, `APS-R18`, `APS-R23`, cyclic Smith form |
| `SZA-R21` | parent gauge-collapse return and verification audit | `APS-R1`, `APS-R18`, cyclic Smith form |
| `SZA-R22` | parent gauge-collapse return and verification audit | `APS-R2`, `SZA-R20`, cyclic transfer recurrence and character |
| `SZA-R23` | 2026-08-26 IA-14.1 absolute-phase return and verification audit | `SZA-R7`, canonical word positions, endpoint-loss identity, and the cycle-facing $\delta(L)\ge41$ floor |
