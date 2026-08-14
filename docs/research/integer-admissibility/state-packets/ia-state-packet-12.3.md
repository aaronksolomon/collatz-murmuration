# Integer Admissibility — State Packet 12.3

Date: 2026-08-13

Status: corrected successor to frozen Packet 12.2; task-neutral standalone research-state packet

Mathematical scope: the integer-admissibility condition for periodic Collatz words; its legal bridge, semimodule, flat-core, mask-chain, cyclic-lattice, and actual-orbit forms; the strongest universal restrictions presently available; exact noncoprime and signed boundaries; proved limits of established exclusion mechanisms; the actual-orbit packing layer; and the unresolved closure statements. This packet is a self-contained mathematical orientation, not a results ledger or research plan.

Use the status labels literally:

```math
[\mathrm P]=\text{proved},
\quad
[\mathrm I]=\text{imported proved},
\quad
[\mathrm{CAP}]=\text{computer-assisted proved on a stated finite domain},
```

```math
[\mathrm C]=\text{conditional proved},
\quad
[\mathrm E]=\text{finite empirical},
\quad
[\mathrm O]=\text{open},
\quad
[\mathrm N]=\text{false, closed, or insufficient at the displayed scope}.
```

Every retained statement supplies its own hypotheses and mathematical content. Result labels are stable addresses only. The order follows dependency and scope; it does not rank open questions or prescribe work.

## 1. Fast Orientation

### 1.1 Exact endpoint

Fix a coprime positive row

```math
0<z<u,
\qquad
n=u+z,
\qquad
\gcd(u,z)=1,
\qquad
D=2^n-3^u>1.
```

Every rooted legal bridge $L$ has a nested superlevel-mask chain $\mathbf e^\bullet$ and a finite flat semimodule numerator $C_L(Y)$. With $G=\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z$ and the canonical Knight unit $\gamma\in(\mathbb Z/D\mathbb Z)^\times$, positive integer admissibility has the equivalent exact forms

```math
\boxed{
D\mid\rho(w(L))
\iff
C_L(\gamma^{-1})\equiv0\pmod D
\iff
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0
\iff
\mathbf q^{[H]}=\mathbf0.}
\tag{IA-SP12R-1.1}
```

Here

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
=
\left[
2^H\mathbf1-
\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
\right]
\in G.
\tag{IA-SP12R-1.2}
```

Consequently the unresolved positive coprime statement is exactly

```math
\boxed{
\operatorname{Obs}_{\mathrm{mask}}^{-1}(0)
\cap
\{\text{nonzero primitive legal mask chains}\}
=\varnothing.}
\tag{IA-SP12R-1.3}
```

No theorem in the packet proves this statement.

### 1.2 Established state

$[\mathrm P]$ The mask chain uniquely determines the canonical source, cokernel walk, bounded residual, rounding error, and carry at every height. Tower nonintersection and target Fourier cancellation are respectively pointwise and character-dual formulations of the same zero fiber. Proper windows and one-level parents reduce to the same global phase rather than a second closure condition. Every additive fixed-row modular invariant that vanishes on the transfer image factors through the cyclic class $G$.

$[\mathrm N]$ The following exclusion implications are unavailable at their proved scopes:

- local caps, pins, windows, connectors, parent gauges, and valuation data do not yield an independent obstruction: the parent system is a gauge of the original repayment, and its binary and ternary local conditions are compatible to arbitrary depth;
- sparse support rules out convergence to uniform measure and simultaneous aggregate Fourier decay, while the complete canonical-cube cover has exponential mean overlap; and
- if an activity set $X$ has at most one event at each height, then the exact boundary count $B(L)$ satisfies

  ```math
  B(L)=2\operatorname{rise}(L)\ge2H,
  \qquad
  |X|-B(L)\le-H<0.
  \tag{IA-SP12R-1.4}
  ```

$[\mathrm E]$ On the exact four-row inverse-envelope panel, no tested fixed bounded-complement/bounded-seam threshold qualified, and an unclassified frequency attained the full row envelope on every row. On the exact $u+z\le18$ mask-chain census, raw carry activity exceeded unit boundary capacity on $5{,}572$ of $5{,}840$ nonzero chains, but no terminal-specific law was obtained. These are finite constraints, not asymptotic theorems.

Together these layers provide exact representations and mechanism-specific noncompression results, but no known coercive separator.

$[\mathrm P]$ The actual-orbit layer supplies exact odd-state and local-minimum products, excursion cylinders, an exact run-tail optimizer, and first-hit displacement/lift laws. The newest proved refinements (`AOP-R25`--`AOP-R27`) classify optimizer skeletons by a two-excursion alphabet, compress their independent matching data to transition counts, show that bounded-cylinder distinctness loss is only second order at the critical scale, give strict tiny-lift bounds for proper closest-row first hits, and classify the terminal-even branch by an exact all-even return. At fixed linear threshold $x_\star=cu$, $c\ge6$, bounded-radius independent cylinder occupation has a proved closest-row survivor family, while exact recurrence occupation telescopes back to closure.

Recent finite supporting probes found mixed survival and exclusion in transition-compressed independent-matching panels, but no necessary-lift survivor among $34{,}813$ preregistered first-hit-shell records covering $840$ eligible $K$ values; neither probe outcome controls complementary return, larger delay languages, or the full first-return branch, and neither is promoted as an empirical result.

The same fixed-row language still gives severe necessary restrictions. In particular, every hypothetical nontrivial positive cycle has

```math
u>1.375\times10^{11},
\qquad
n>2.179\times10^{11},
\qquad
\delta\ge41,
\tag{IA-SP12R-1.5}
```

where $\delta$ is the signed-descent rank defined below. These restrictions establish radical atypicality, not impossibility.

The sign and gcd firewalls remain essential. Signed descent closure has a sign-uniform formulation, but positive Green weights and positive repayment do not. When $d=\gcd(n,u)>1$, reduced-row vanishing is only necessary: the faithful condition is full-$D$ torsion-sheet vanishing. Neither domain is resolved by the positive coprime route closures above.

Beyond the zero-fiber statement, general signed all-rank closure and noncoprime full-sheet closure remain separate unresolved problems. Proposed proof architectures and their evaluation belong outside this packet; the open section records only the exact mathematical implications presently missing.

### 1.3 Reading boundary

- The equivalent mask, residual, flat-core, tower, and Fourier forms identify one zero fiber, not independent obstructions. Complete canonical reconstruction, compatible local lifts, and proper-window or parent gauges do not exclude that fiber; tower cuts preserve additive order and are not an order descent.
- Additive factorization applies only to observables invariant under the transfer image. It does not cover every nonlinear, order-sensitive, Archimedean, actual-orbit, cross-row, or whole-language observable.
- Weighted-ideal descent is conditional: an upper filter of mass $rD$ gives exact rung descent, but exposure, a small carry defect, envelope flux, or pseudo-orbit drift does not produce such a filter.
- A label $[\mathrm N]$ closes or limits only the displayed implication and scope. Promoted finite findings do not extrapolate, and local AOP probe outcomes are not imported as empirical results.
- Primitive and least-period hypotheses are strict. Positive Green and weighted-ideal inequalities require $D>0$; when $\gcd(n,u)>1$, reduced-row vanishing cannot replace full-$D$ sheet closure.
- `AOP-R1`--`AOP-R27` form an established actual-orbit layer, not a closure theorem. Transition compression and scale-aware matching loss are not orbit recurrence. Proper tiny-lift exclusion, the terminal-even equality branch, coefficient-first-return exclusion, fixed-block extension, and non-tautological growing-window control remain open.

## 2. Exact Setting And Dictionary

### 2.1 Rows, words, and integer cycles

Let

```math
1\le u<n,
\qquad
z:=n-u,
\qquad
D:=2^n-3^u\ne0,
\qquad
Q:=|D|,
\qquad
s:=\operatorname{sgn}(D).
```

Use the canonical row separation and expansion

```math
\lambda_3:=\log_2 3,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\Lambda_{n,u}:=2^{\varepsilon_{n,u}}=\frac{2^n}{3^u}.
```

The accelerated Collatz branches are

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2}.
```

For a binary word $w$ of length $n$ with $u$ one-bits, define $\rho(w)$ by

```math
T_w(x)=\frac{3^ux+\rho(w)}{2^n}.
\tag{IA-SP12R-2.1}
```

If $w^{(j)}$ is the $j$th cyclic rotation, put $\rho_j(w):=\rho(w^{(j)})$. The associated rational cycle is $X_j(w)=\rho_j(w)/D$. It is integral iff

```math
D\mid\rho_j(w)
```

for one, equivalently every, $j$. A word or cycle is primitive when it is not a proper cyclic repetition.

### 2.2 Legal bridges and masks

For the positive coprime core assume

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D>1,
```

and define the mechanical zero-prefix coordinate and increment word

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor
\quad(0\le t\le u),
\qquad
a_t:=U_{t+1}-U_t
\in\{0,1\},
\qquad 0\le t<u.
```

A maximum-rooted legal bridge is

```math
L=(L_t)_{t\in\mathbb Z/u\mathbb Z}\in\mathbb Z_{\ge0}^u,
\qquad
L_0=0,
\qquad
L_{t+1}\le L_t+a_t.
\tag{IA-SP12R-2.2}
```

Put

```math
H:=\operatorname{ht}(L)=\max_tL_t,
\qquad
g_t:=a_t+L_t-L_{t+1}\ge0,
\qquad
\delta(L):=|\{t:g_t>0\}|,
```

```math
w(L):=(1\,0^{g_0})\cdots(1\,0^{g_{u-1}}).
\tag{IA-SP12R-2.3}
```

Thus $L$ is positive integer-admissible exactly when $D\mid\rho(w(L))$.

For $1\le h\le H$, define the nested masks

```math
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
\mathbf e^{[h+1]}\le\mathbf e^{[h]}.
\tag{IA-SP12R-2.4}
```

They obey the horizontal interlacing law

```math
e_{t+1}^{[h+a_t]}\le e_t^{[h]},
\qquad
e_t^{[j]}:=0\quad(j>H),
\tag{IA-SP12R-2.5}
```

and reconstruct the bridge by

```math
L_t=\sum_{h=1}^He_t^{[h]}.
\tag{IA-SP12R-2.6}
```

### 2.3 Transfer, character, and canonical tower

Define

```math
(\mathsf A\mathbf x)_t
:=2^{a_t+1}x_{t+1}-3x_t.
\tag{IA-SP12R-2.7}
```

Then

```math
|\det\mathsf A|=D,
\qquad
G:=\operatorname{coker}\mathsf A
\cong\mathbb Z/D\mathbb Z.
\tag{IA-SP12R-2.8}
```

For $q\in\mathbb Z^u$, the rooted transfer character is

```math
\operatorname{Char}_{a,t}(q)
:=
\sum_{j=0}^{u-1}
\left(\prod_{i=0}^{j-1}2^{a_{t+i}+1}\right)
3^{u-1-j}q_{t+j},
```

so that

```math
\operatorname{Char}_{a,t}(\mathsf A\mathbf x)=Dx_t.
\tag{IA-SP12R-2.9}
```

For $0\le h\le H$, put

```math
L_t^{[h]}:=\min\{L_t,h\},
\qquad
v_t^{[h]}:=2^{h-L_t^{[h]}},
```

```math
\mathbf m^{[h]}
:=\operatorname{nint}(\mathsf A^{-1}\mathbf v^{[h]}),
\qquad
\mathbf q^{[h]}
:=\mathsf A\mathbf m^{[h]}-\mathbf v^{[h]},
```

and, for $1\le h\le H$,

```math
\mathbf s^{[h]}:=2\mathbf m^{[h-1]}-\mathbf m^{[h]}.
\tag{IA-SP12R-2.10}
```

Here $\operatorname{nint}$ is coordinatewise nearest-integer rounding with the canonical half-open convention. The vectors $\mathbf q^{[h]}$ and $\mathbf s^{[h]}$ are respectively the canonical residuals and vertical carries. The integer $\delta(L)$ is the signed-descent rank, equivalently the number of positive odd-gap components.

### 2.4 Order ideals, semimodules, and flat cores

Put

```math
r_t:=[tz]_u,
\qquad
\operatorname{Cell}(L):=
\{(t,h):0\le t<u,\ 1\le h\le L_t\},
```

```math
I(L):=
\{r_t+u(h-1):(t,h)\in\operatorname{Cell}(L)\}.
\tag{IA-SP12R-2.11}
```

The legal cells form an order ideal in the rational-Catalan gap poset. With

```math
\Gamma_{u,z}:=\langle u,z\rangle,
\qquad
\Delta_L
:=
\bigcup_{t=0}^{u-1}
(uL_t+r_t+u\mathbb Z_{\ge0}),
\tag{IA-SP12R-2.12}
```

$\Delta_L$ is a normalized $\Gamma_{u,z}$-semimodule and

```math
\mathbb Z_{\ge0}\setminus\Delta_L=I(L).
\tag{IA-SP12R-2.13}
```

Define the finite flat-core polynomial

```math
C_L(Y)
:=(1-Y)\sum_{m\in\Delta_L}Y^m
=1+(Y-1)\sum_{g\notin\Delta_L}Y^g.
\tag{IA-SP12R-2.14}
```

Its coefficients lie in $\{-1,0,1\}$ and $C_L(1)=1$. Let $\gamma\in(\mathbb Z/D\mathbb Z)^\times$ be the canonical Knight unit characterized by

```math
\gamma^u=2,
\qquad
\gamma^n=3
\pmod D.
\tag{IA-SP12R-2.15}
```

The flat-core terminal condition is $C_L(\gamma^{-1})=0\pmod D$.

### 2.5 Boundary and noncoprime notation

Let $L^{\mathrm K}$ be the Knight reordering of $L$ and $J_h:=\{r:L_r^{\mathrm K}\ge h\}$. For $J\subseteq\mathbb Z/u\mathbb Z$, put

```math
|\partial_zJ|
:=
\sum_{r\bmod u}
|\mathbf1_J(r)-\mathbf1_J(r-z)|,
\qquad
\operatorname{rise}(L)
:=\sum_t\max\{0,L_{t+1}-L_t\}.
\tag{IA-SP12R-2.16}
```

For $d:=\gcd(n,u)>1$, write

```math
n=dn_0,
\qquad
u=du_0,
\qquad
D_{\mathrm{red}}:=2^{n_0}-3^{u_0},
\qquad
D_{\mathrm{cof}}:=\frac D{D_{\mathrm{red}}}.
\tag{IA-SP12R-2.17}
```

Scalar reduced-row congruence lives modulo $D_{\mathrm{red}}$; faithful closure lives in the full-$D$ torsion sheet introduced in the theorem spine.

## 3. Universal Theorem Spine

### 3.1 One cyclic obstruction

$[\mathrm P]$ **Cyclic transfer and additive factorization (`IA-R1`).** Let

```math
(C\mathbf x)_i=A_i x_{i+1}-B_i x_i
\qquad(i\bmod m),
```

where every $A_i$ is a nonnegative power of $2$, every $B_i$ is a nonnegative power of $3$, $A:=\prod_iA_i$, $B:=\prod_iB_i$, and $A\ne B$. Then

```math
\det C=(-1)^{m-1}(A-B),
\qquad
\operatorname{SNF}(C)
=\operatorname{diag}(1,\ldots,1,|A-B|).
\tag{IA-SP12R-3.1}
```

For $I=[r,s)$, put

```math
\Theta_I(q)
:=
\sum_{j=r}^{s-1}
\left(\prod_{i=r}^{j-1}A_i\right)
\left(\prod_{i=j+1}^{s-1}B_i\right)q_j.
```

Every solution of $C\mathbf x=q$ obeys

```math
A_Ix_s-B_Ix_r=\Theta_I(q).
\tag{IA-SP12R-3.2}
```

For the bridge operator $\mathsf A$ of Section 2,

```math
\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z,
\qquad
q\in\mathsf A\mathbb Z^u
\iff
\operatorname{Char}_{a,t}(q)\equiv0\pmod D.
\tag{IA-SP12R-3.3}
```

Consequently every homomorphism from the fixed-row cokernel into an abelian group factors through this single cyclic class. Another linear additive congruence may change coordinates or multiply the class by a unit, but cannot be an independent fixed-row obstruction.

### 3.2 Legal language, ideals, and exact rank count

$[\mathrm P]$ **Legal-profile lattice (`CTF-R13`, `SDP-R18`, `SDP-R18a`).** The maps in Section 2 give mutually compatible bijections

```math
\boxed{
\operatorname{Legal}(a)
\longleftrightarrow
\{\text{order ideals of the rational-Catalan cell poset}\}
\longleftrightarrow
\{\text{normalized }\Gamma_{u,z}\text{-semimodules}\}.}
\tag{IA-SP12R-3.4}
```

Pointwise minimum and maximum make $\operatorname{Legal}(a)$ a finite distributive lattice; under the semimodule map they reverse order:

```math
L\le M
\iff
\Delta_M\subseteq\Delta_L,
\qquad
\Delta_{L\wedge M}=\Delta_L\cup\Delta_M,
\qquad
\Delta_{L\vee M}=\Delta_L\cap\Delta_M.
\tag{IA-SP12R-3.5}
```

Its exact cardinality is

```math
|\operatorname{Legal}(a)|
=\frac1n\binom nu.
\tag{IA-SP12R-3.6}
```

For $1\le\delta\le\min(u,z)$, the number of profiles of descent rank $\delta$ is

```math
N_\delta(u,z)
=
\frac1u\binom u\delta\binom{z-1}{\delta-1}
=
\frac1\delta
\binom{u-1}{\delta-1}
\binom{z-1}{\delta-1}.
\tag{IA-SP12R-3.7}
```

These identities describe the complete finite legal language. They do not assert that its obstruction classes are uniform or random.

### 3.3 Coarea and universal positive-cycle restrictions

$[\mathrm P]$ **Exact coarea (`IA-R2.27`).** Every nonzero legal bridge satisfies

```math
\boxed{
\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)
\le2z,
\qquad
H\le\operatorname{rise}(L)\le z.}
\tag{IA-SP12R-3.8}
```

The first inequality follows because a path from the rooted zero to height $H$ must make at least $H$ unit rises. This is an exact geometric resource, not by itself an obstruction to terminal closure.

$[\mathrm P]$ **Row-uniform boundary complexity (`IA-R8.0`).** Let $L$ be a least-period integer-admissible nonzero legal bridge in the positive coprime domain. Its canonical linear Knight plateau count is

```math
\operatorname{plat}_{\mathrm K}(L)
=1+\#\{1\le r<u:L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\},
```

Then every sequence of such bridges with $u\to\infty$ satisfies

```math
\boxed{
\operatorname{plat}_{\mathrm K}(L)\bigl(H+\log u\bigr)=\Omega(u).}
\tag{IA-SP12R-3.8a}
```

In particular,

```math
\boxed{
H=1
\Longrightarrow
\operatorname{plat}_{\mathrm K}(L)
=\Omega\!\left(\frac{u}{\log u}\right).}
\tag{IA-SP12R-3.8b}
```

This is a unit-free necessary complexity bound for hypothetical admissible bridges. It is not a bounded-height exclusion theorem and does not reduce arbitrary legal bridges to one of the exactly excluded cap families.

$[\mathrm P]/[\mathrm I]$ **Canonical sparse--dense factorization (`CBR-R2`, `IA-R3.35`--`IA-R3.36`).** For a nonzero legal bridge in the positive coprime domain, put

```math
v_r(L):=2^{H-L_r^{\mathrm K}},
\qquad
Q_L^{\mathrm K}
:=(2v_0-v_{u-1})
+\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r}.
\tag{IA-SP12R-3.8c}
```

The primitive polynomial $Q_L^{\mathrm K}$ determines $L$ and has

```math
\#\operatorname{supp}Q_L^{\mathrm K}
=\operatorname{plat}_{\mathrm K}(L).
\tag{IA-SP12R-3.8d}
```

If $L$ is integer-admissible, its unique integral boundary repayment satisfies

```math
\boxed{
Q_L^{\mathrm K}
=(2X^z-3)\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]
\quad\text{in }\mathbb Z[X]/(X^u-2).}
\tag{IA-SP12R-3.8e}
```

The corresponding dense positive repayment recovers the odd orbit with exact dyadic valuations. If the parity word is written with least period, then

```math
\boxed{
\#\operatorname{supp}
\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]=u.}
\tag{IA-SP12R-3.8f}
```

Thus few residue-ordered plateaux force a sparse primitive boundary to factor through a full-support repayment. In particular, along every sequence of hypothetical coprime positive cycles with $u\to\infty$,

```math
\boxed{
\operatorname{plat}_{\mathrm K}(L)
\ge
\left(\sqrt{\log_2 3}-o(1)\right)\sqrt u.}
\tag{IA-SP12R-3.8g}
```

The asymptotic cycle clause imports Laurent's logarithmic-form estimate. It is a necessary complexity theorem, not positive-cycle exclusion.

$[\mathrm I]/[\mathrm P]$ **Cycle scale and descent floor (`IA-R9.0`, `SDN-R8`).** Every hypothetical nontrivial positive integer cycle represented by its least parity period obeys

```math
\boxed{
u>1.375\times10^{11},
\qquad
n>2.179\times10^{11},
\qquad
\delta(L)\ge41.}
\tag{IA-SP12R-3.9}
```

The size bounds import the established positive-cycle lower bound. The rank floor additionally uses the proved Brox source estimate and denominator lower bound at that scale. No coprimality hypothesis is required for $\delta(L)\ge41$.

$[\mathrm P]/[\mathrm I]$ **Coprime support and bottom-gap floors (`SDP-R18l`).** Let $\operatorname{Min}_{\Gamma}(I)$ be the global minimal gaps of a nonempty ideal and put $b_{\min}(I):=|\operatorname{Min}_{\Gamma}(I)|$. Every hypothetical nontrivial positive cycle in the coprime bridge domain satisfies

```math
\boxed{
\sigma(L):=|\{t:L_t>0\}|\ge1867,
\qquad
b_{\min}(I(L))\ge934.}
\tag{IA-SP12R-3.9a}
```

These are structural floors on occupied temporal phases and global minimal gaps, not additional period bounds.

$[\mathrm P]/[\mathrm{CAP}]$ **Complete singleton-bridge exclusion (`CRF-R42`, `CRF-R44`--`CRF-R45`).** Let $e_p$ be the bridge with one unit cell at phase $p$ and zero elsewhere. On every positive row, coprime or noncoprime,

```math
\boxed{
L=e_p\text{ legal}
\Longrightarrow
D\nmid\rho(w(L)).}
\tag{IA-SP12R-3.9b}
```

Thus no one-cell perturbation of the mechanical bridge is full-$D$ admissible. The coprime proof combines complementary resultants with an exact finite certificate; the noncoprime proof uses the geometric cofactor.

### 3.4 Sign firewall

$[\mathrm P]$ **Coprime signed closure (`SDP-R3`, `SDP-R18`).** For $\gcd(u,z)=1$ and $Q=|D|>1$, the signed descent boundary, signed descent core, and flat core satisfy

```math
\boxed{
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)\equiv0
\iff
\operatorname{Core}_{\mathrm{desc}}(L;\gamma)\equiv0
\iff
C_L(\gamma^{-1})\equiv0
\pmod Q.}
\tag{IA-SP12R-3.10}
```

This obstruction identity is sign-uniform. Positivity of Green response, repayment, and weighted ideals is restricted to $D>0$ and may not be imported into the negative branch.

$[\mathrm P]/[\mathrm{CAP}]$ **Complete coprime signed rank-three exclusion (`SDP-R13`--`SDP-R16`).** No primitive coprime signed descent circuit of rank three exists. The positive branch is excluded by the all-row floor $\delta\ge41$; the negative branch is reduced analytically to $u\le63$, $n\le100$ and then discharged by exact enumeration. This classification does not extend the positive inequalities across the sign firewall or classify arbitrary signed rank.

### 3.5 Positive noncoprime sheet layer

$[\mathrm P]$ **Faithful positive noncoprime sheet (`IA-R1`, `SDN-R3`--`SDN-R4`).** Assume $D>0$. Let $d=\gcd(n,u)>1$, write $n=dn_0$, $u=du_0$, $z=dz_0$, and choose $c,k\in\mathbb Z$ with $cu_0+kz_0=1$. Define

```math
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]
/(S^d-1,\ Y^{u_0}-2S^k),
\qquad
f_d:=2S^cY^{z_0}-3.
\tag{IA-SP12R-3.11}
```

There is a unimodular temporal basis $(e_t)_{t\bmod u}$ of $\mathscr K_d$. For any common $H\ge\max_tL_t$, put

```math
\mathcal V_L^{[H]}
:=\sum_{t=0}^{u-1}2^{H-L_t}e_t.
\tag{IA-SP12R-3.12}
```

Then

```math
\mathscr K_d/f_d\mathscr K_d
\cong\mathbb Z/D\mathbb Z,
\qquad
\boxed{
\text{full-}D\text{ closure}
\iff
\mathcal V_L^{[H]}\in f_d\mathscr K_d.}
\tag{IA-SP12R-3.13}
```

Reduction modulo $D_{\mathrm{red}}=2^{n_0}-3^{u_0}$ is necessary but in general not sufficient. Indeed

```math
\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
=\gcd(D_{\mathrm{red}},d),
\qquad
D_{\mathrm{cof}}=D/D_{\mathrm{red}},
\tag{IA-SP12R-3.14}
```

so the reduced and cofactor conditions need not split into independent integral CRT coordinates.

$[\mathrm P]$ **Sheet ideals and exact neutral deletion (`SDN-R1`--`SDN-R3a`).** Legal profiles remain in order-reversing bijection with normalized semimodules in the sheet degree group

```math
G_d^{\mathrm{sh}}:=(\mathbb Z/d\mathbb Z)\times\mathbb Z.
\tag{IA-SP12R-3.15}
```

Differences of nested sheet ideals are upper filters. Give a sheet cell $(t,h)$ the positive weight

```math
\operatorname{wt}_{+}^{\mathrm{sh}}(t,h)
:=2^{t+\lfloor tz/u\rfloor-h+1}3^{u-t},
\qquad
W_{+}^{\mathrm{sh}}(F)
:=\sum_{(t,h)\in F}\operatorname{wt}_{+}^{\mathrm{sh}}(t,h).
```

Then

```math
\boxed{
F\text{ is full-}D\text{ neutral}
\iff
D\mid W_{+}^{\mathrm{sh}}(F).}
\tag{IA-SP12R-3.16}
```

Every sheet-cell weight is divisible by $24$, so a nonempty neutral filter has

```math
\boxed{W_{+}^{\mathrm{sh}}(F)=24jD
\quad\text{for a unique }j\in\mathbb Z_{>0}.}
\tag{IA-SP12R-3.17}
```

Thus the full-sheet positive ladder and contained-lower-rung criterion survive without coprimality. The scalar weight records full-$D$ neutrality only because it is the proved lift of the sheet character; it does not permit the sheet labels to be discarded before closure is tested.

$[\mathrm P]$ **Proper-power reduction and no-new-decoding gate (`SDN-R7`, `SDN-R7a`).** Sheet-period invariance is exactly reduced-block periodicity:

```math
L_{t+u_0}=L_t\quad(t\bmod u)
\Longrightarrow
w(L)=v^d,
\qquad
w(L)\text{ integer-admissible}
\iff
v\text{ integer-admissible}.
\tag{IA-SP12R-3.18}
```

Moreover

```math
\rho_{\mathrm{mech}}(n,u)
=D_{\mathrm{cof}}\rho_{\mathrm{mech}}(n_0,u_0),
\qquad
D=D_{\mathrm{cof}}D_{\mathrm{red}}.
\tag{IA-SP12R-3.19}
```

If a reduced target numerator decodes to a rooted reduced word $w_{\mathrm{red}}$, its unique full-row decoding is $w_{\mathrm{red}}^d$. Consequently a least-period noncoprime survivor can occur only through a genuinely new cofactor decoding: the reduced target fails to decode while its cofactor-multiplied full target decodes. This gate is exact, but no theorem excludes every new decoding.

$[\mathrm P]/[\mathrm{CAP}]$ **Qualified noncoprime length and ground-rung bounds (`RT-R16.2`, `SDN-R7c`).** Conditional on the verified positive basin below $2^{71}$, every fully glued noncoprime positive-cycle candidate satisfies

```math
\boxed{
n_0\ge114{,}208{,}327{,}604,
\qquad
n=dn_0\ge228{,}416{,}655{,}208.}
\tag{IA-SP12R-3.20}
```

For every least-period full-sheet-zero profile, let $j=\operatorname{lev}_{4D}(L)\ge0$ denote its unique full-sheet level in the $24D$ loss ladder. The proved cleared-sheet loss floor gives

```math
\boxed{
(j+1)(2^{\varepsilon_{n,u}}-1)>\frac{55}{384}.}
\tag{IA-SP12R-3.21}
```

Hence a noncoprime ground-rung cycle requires

```math
\boxed{
\varepsilon_{n,u}>\log_2\!\left(\frac{439}{384}\right),
\qquad
u>9.48\times10^{20}.}
\tag{IA-SP12R-3.22}
```

On the two-sheet branch the separation strengthens to

```math
\boxed{
\varepsilon_{n,u}>\log_2\!\left(\frac{19}{16}\right),
\qquad
u>1.217\times10^{21}.}
\tag{IA-SP12R-3.23}
```

The numerical odd-step bounds use the same verified-basin cycle-product import. They apply only to the displayed fully glued or ground-rung subclasses and are not universal noncoprime cycle bounds.

## 4. The Common Positive Fixed-Row Zero Fiber

Assume throughout this section

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D=2^{u+z}-3^u>1,
```

and use the legal bridge, masks, flat core, transfer operator, residuals, and cokernel from Section 2.

### 4.1 Weighted masks and the obstruction walk

$[\mathrm P]$ **Weighted mask expansion (`SSR-R1`).** For $0\le k<h\le H$,

```math
\boxed{
\mathbf v^{[h]}
=2^{h-k}\mathbf v^{[k]}
-\sum_{j=k+1}^h2^{h-j}\mathbf e^{[j]}.}
\tag{IA-SP12R-4.1}
```

In particular,

```math
\mathbf v^{[H]}
=2^H\mathbf1-
\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}.
\tag{IA-SP12R-4.2}
```

The residual classes obey the affine walk

```math
\boxed{
[\mathbf q^{[h]}]
=[\mathbf e^{[h]}]+2[\mathbf q^{[h-1]}]
=-[\mathbf v^{[h]}]
\quad\text{in }G.}
\tag{IA-SP12R-4.3}
```

Because the canonical residual section contains exactly one representative of each class and $\mathsf A^{-1}\mathbf q^{[H]}$ lies coordinatewise in the nearest-integer cell,

```math
[\mathbf q^{[H]}]=0
\iff
\mathbf q^{[H]}=\mathbf0.
\tag{IA-SP12R-4.4}
```

### 4.2 Equivalent terminal forms

$[\mathrm P]$ **Common zero-fiber theorem (`SDP-R18.9`, `SDP-R18.13`, `SSR-R3`).** Let $\mathscr E_{u,z}^{(H)}$ be the height-$H$ mask chains satisfying (IA-SP12R-2.4)--(IA-SP12R-2.6), with $\mathbf e^{[H]}\ne\mathbf0$, and put

```math
\mathscr E_{u,z}:=
\bigsqcup_{H=1}^{z}\mathscr E_{u,z}^{(H)}.
```

For $\mathbf e^\bullet\in\mathscr E_{u,z}^{(H)}$, define

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
:=
\left[
2^H\mathbf1-
\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
\right]
\in G.
\tag{IA-SP12R-4.5}
```

Then

```math
\boxed{
\begin{aligned}
L\text{ is positive integer-admissible}
&\iff D\mid\rho(w(L))\\
&\iff C_L(\gamma^{-1})\equiv0\pmod D\\
&\iff\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0\\
&\iff\mathbf q^{[H]}=\mathbf0.
\end{aligned}}
\tag{IA-SP12R-4.6}
```

The zero-fiber cardinality has the exact character expansion

```math
\boxed{
\#\operatorname{Obs}_{\mathrm{mask}}^{-1}(0)
=\frac1D
\sum_{\chi\in\widehat G}
\sum_{\mathbf e^\bullet\in\mathscr E_{u,z}}
\chi\!\left(
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
\right).}
\tag{IA-SP12R-4.7}
```

Thus pointwise tower exclusion and target-specific Fourier cancellation are primal and dual languages for the same finite map. Formula (IA-SP12R-4.7) is an identity, not an estimate.

### 4.3 Exact remaining positive statement

$[\mathrm O]$ Positive coprime cycle exclusion requires

```math
\boxed{
\forall\mathbf e^\bullet\in\mathscr E_{u,z},
\quad
w(L(\mathbf e^\bullet))\text{ primitive}
\Longrightarrow
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)\ne0.}
\tag{IA-SP12R-O1}
```

No retained local connector, parent equation, window condition, tower suffix, Fourier identity, or boundary count proves (IA-SP12R-O1). The following sections state exactly what those structures do prove and why their developed exclusion roles stop short.

## 5. Canonical Reconstruction And Fixed-Row Noncompression

Assume the positive coprime context of Section 4. The results below identify which tower, window, parent, and local-adic data are determined by the legal mask chain or by its single cyclic obstruction class.

### 5.1 Complete canonical reconstruction

$[\mathrm P]$ **Residual section and tower reconstruction (`SZA-R21`, `SSR-R2`).** Define

```math
\mathcal Q^{\mathrm{snap}}
:=
\mathsf A((-1/2,1/2)^u)\cap\mathbb Z^u.
```

Nearest-integer rounding induces a bijection

```math
\boxed{
\sigma:G\xrightarrow{\sim}\mathcal Q^{\mathrm{snap}},
\qquad
[\mathbf v]\longmapsto
\mathsf A\operatorname{nint}(\mathsf A^{-1}\mathbf v)-\mathbf v,}
\tag{IA-SP12R-5.1}
```

and therefore

```math
|\mathcal Q^{\mathrm{snap}}|=D.
\tag{IA-SP12R-5.2}
```

For every legal mask chain,

```math
\mathbf q^{[h]}=\sigma([\mathbf q^{[h]}]),
\tag{IA-SP12R-5.3}
```

```math
\mathbf m^{[h]}
=\mathsf A^{-1}(\mathbf v^{[h]}+\mathbf q^{[h]}),
\qquad
\boldsymbol\xi^{[h]}:=\mathsf A^{-1}\mathbf q^{[h]},
\tag{IA-SP12R-5.4}
```

```math
\mathbf s^{[h]}
=\mathsf A^{-1}
(\mathbf e^{[h]}+2\mathbf q^{[h-1]}-\mathbf q^{[h]})
\in\mathbb Z^u.
\tag{IA-SP12R-5.5}
```

Together with the class recurrence (IA-SP12R-4.3), this gives

```math
\boxed{
(\mathbf e^{[h]})_{h=1}^H
\Longrightarrow
(\mathbf v^{[h]},[\mathbf q^{[h]}],\mathbf q^{[h]},
\mathbf m^{[h]},\boldsymbol\xi^{[h]},\mathbf s^{[h]})_{h=0}^H
\text{ uniquely}.}
\tag{IA-SP12R-5.6}
```

Bounded canonical residuals are therefore not rare exceptional objects: they are exactly one coordinate representative of every class in $G$.

### 5.2 Tower cuts do not contract obstruction order

$[\mathrm P]$ **Target transport (`SSR-R4`).** If $0\le k<H$ and the terminal class vanishes, then

```math
\sum_{h=k+1}^H2^{H-h}[\mathbf e^{[h]}]
=-2^{H-k}[\mathbf q^{[k]}]
\quad\text{in }G.
\tag{IA-SP12R-5.7}
```

Since $D$ is odd, multiplication by $2^j$ is an automorphism of $G$, and

```math
\boxed{
\operatorname{ord}(2^jg)=\operatorname{ord}(g)
\qquad(g\in G,\ j\ge0).}
\tag{IA-SP12R-5.8}
```

A height cut transports the current target to one of the same additive order. Any valid induction must therefore control the legal tail geometry; it cannot descend merely by cokernel order.

### 5.3 Proper windows reduce to one global holonomy

$[\mathrm P]$ **Window residue collapse (`SZA-R15`).** Consider a cyclic contracted circuit of rank $r\ge3$,

```math
A_jx_{j+1}-B_jx_j=c_j,
\qquad
A_j=2^{p_j},
\qquad
B_j=3^{d_j},
```

with $\prod_jA_j=2^n$ and $\prod_jB_j=3^u$. Let $Q_i$ be the full source rooted at $i$ and put $\mathcal H_i(x):=Dx-Q_i$. A proper two-sided window with $a,b\ge1$ and $a+b\le r-1$ has modulus

```math
M_i(a,b)
:=
2^{\sum_{j=0}^{b-1}p_{i+j}}
3^{\sum_{j=1}^{a}d_{i-j}},
```

and its complete root condition is

```math
\boxed{
\mathcal H_i(x)\equiv0\pmod{M_i(a,b)}.}
\tag{IA-SP12R-5.9}
```

Thus all proper windows at one root are reductions of the same global class; two such windows cannot prescribe incompatible amplitude residues. Their least common multiple is

```math
\mathcal M_i
=2^{n-p_{i-2}-p_{i-1}}
3^{u-d_i-d_{i+1}},
\tag{IA-SP12R-5.10}
```

and every common-window amplitude has

```math
x_i=r_i+k\mathcal M_i,
\qquad
\mathcal H_i(x_i)
=\mathcal M_i(h_i^{(0)}+Dk).
\tag{IA-SP12R-5.11}
```

Consequently exact closure is still the single scalar condition $h_i^{(0)}+Dk=0$. Window reconstruction localizes that condition; it does not create a second residue obstruction.

### 5.4 The collision state is not a parent connector

$[\mathrm P]$ **Collision-carry mismatch (`SZA-R17`).** Let $L$ be a positive integer-admissible legal bridge of height $H\ge1$, let

```math
K_t:=\min\{L_t,H-1\},
\qquad
e_t:=\mathbf1_{\{L_t=H\}},
```

and let $\mathbf q=\mathbf q^{\mathrm{snap}}(K)$. Define

```math
\mathbf c^{\mathrm{col}}:=\mathbf e+2\mathbf q,
\qquad
\mathbf s^{\mathrm{col}}:=\mathsf A^{-1}\mathbf c^{\mathrm{col}}.
\tag{IA-SP12R-5.12}
```

If $t_i$ is a CTF top entrance for the clipped profile $K$, then the entrance precedes the top coordinate:

```math
K_{t_i}=H-2,
\qquad
K_{t_i+1}=H-1,
\qquad
g_{t_i}(K)=0,
\qquad
\mathbf1_{\{K_{t_i}=H-1\}}=0,
\qquad
e_{t_i}=0.
\tag{IA-SP12-C1}
```

At that entrance,

```math
s_{t_i}^{\mathrm{col}}\in2\mathbb Z_{\ge0},
\tag{IA-SP12R-5.13}
```

whereas an integral CTF entrance amplitude is positive odd. Hence the collision carry cannot be substituted for the canonical parent amplitude.

If the clipped-parent top rank is at least three, the collision states cannot satisfy every proper parent-window congruence. Moreover every maximal zero component of $\mathbf s^{\mathrm{col}}$ has nonzero contracted seam. These facts refute the proposed connector and neutral-component interpretations; they do not refute terminal closure, because the collision state is not the parent state those conditions require.

### 5.5 One-level parent gauge collapse

$[\mathrm P]$ **Parent equivalence (`APS-R18`, `SZA-R20`--`SZA-R21`).** For a legal depth path put

```math
r_t^{\mathrm{dep}}:=H-L_t,
\qquad
e_t:=\mathbf1_{\{r_t^{\mathrm{dep}}=0\}},
\qquad
d_t:=(r_t^{\mathrm{dep}}-1)_+.
```

Define the parity projection and parity residual by

```math
\boldsymbol\alpha:=\mathsf A^{-1}\mathbf e,
\qquad
\mathbf s
:=2\operatorname{nint}
\left(\frac{\boldsymbol\alpha+\mathbf e}{2}\right)-\mathbf e,
```

```math
\mathbf q^{\mathrm{par}}(\mathbf e)
:=\frac{\mathsf A\mathbf s-\mathbf e}{2}
\in\mathbb Z^u.
\tag{IA-SP12R-5.14}
```

Put

```math
\mathbf b:=2^{\mathbf d}+\mathbf q^{\mathrm{par}}(\mathbf e),
\qquad
\widetilde{\mathbf m}:=\mathsf A^{-1}\mathbf b,
\qquad
\mathbf y:=\mathsf A^{-1}2^{\mathbf r^{\mathrm{dep}}}.
```

Then

```math
\boxed{
2\mathbf b=2^{\mathbf r^{\mathrm{dep}}}+\mathsf A\mathbf s,
\qquad
\widetilde{\mathbf m}=\frac{\mathbf y+\mathbf s}{2},
\qquad
\mathbf y=2\widetilde{\mathbf m}-\mathbf s.}
\tag{IA-SP12R-5.15}
```

Positive Green response gives $\mathbf y,\widetilde{\mathbf m}>0$ and $\mathbf s\ge0$, while

```math
\boxed{
\widetilde{\mathbf m}\in\mathbb Z^u
\iff
\mathbf y\in\mathbb Z^u.}
\tag{IA-SP12R-5.16}
```

When integral, $y_t\in2^{r_t^{\mathrm{dep}}}(2\mathbb Z+1)_{>0}$ at every coordinate. In the cokernel,

```math
2[\mathbf b]=[2^{\mathbf r^{\mathrm{dep}}}],
\qquad
\operatorname{ord}[\mathbf b]
=\operatorname{ord}[2^{\mathbf r^{\mathrm{dep}}}].
\tag{IA-SP12R-5.17}
```

Finally,

```math
\boxed{
\mathbf q^{\mathrm{snap}}(2^{\mathbf d})
=\mathbf q^{\mathrm{par}}(\mathbf e)
\iff
[2^{\mathbf r^{\mathrm{dep}}}]=0.}
\tag{IA-SP12R-5.18}
```

Thus one-level parent integrality, positivity, exact dyadic valuation, and residual collision are equivalent lifts of the original repayment condition, not independent gates.

### 5.6 Automatic local-adic compatibility

$[\mathrm P]$ **Local solutions and common denominator (`SZA-R22`).** Since $\det\mathsf A=\pm D$, for every prime $p\nmid D$,

```math
\mathsf A\in GL_u(\mathbb Z_p).
\tag{IA-SP12R-5.19}
```

Hence for every $B,C\ge1$ and every integer parent source $\mathbf b$, there is a unique compatible solution

```math
\mathsf A\mathbf m_{B,C}
\equiv\mathbf b
\pmod{2^B3^C}.
\tag{IA-SP12R-5.20}
```

For the legal parent source of Section 5.5, put

```math
M
:=\operatorname{ord}[\mathbf b]
=\frac{D}{\gcd(D,\operatorname{Char}_{a,0}(\mathbf b))}
=\frac{D}{\gcd(D,\operatorname{Char}_{a,0}(2^{\mathbf r^{\mathrm{dep}}}))}.
\tag{IA-SP12R-5.21}
```

Every coordinate of $\widetilde{\mathbf m}$ and $\mathbf y$ has exact reduced denominator $M$:

```math
\boxed{
\operatorname{den}(\widetilde m_t)
=\operatorname{den}(y_t)=M
\quad(t\bmod u).}
\tag{IA-SP12R-5.22}
```

Writing $\theta_t:=\widetilde m_t\pmod{\mathbb Z}$, the fractional orbit is source-free:

```math
2^{a_t+1}\theta_{t+1}=3\theta_t\pmod1,
\qquad
3^u2^{-n}\equiv1\pmod M.
\tag{IA-SP12R-5.23}
```

Thus every one-level parent system is compatible over $\mathbb Z_2$ and $\mathbb Z_3$ to arbitrary depth. There is no local first integrality hit or dyadic valuation reset; the remaining datum is one odd $D$-torsion phase.

### 5.7 Exact noncompression boundary

Combining Sections 5.1--5.6 gives the proved implication

```math
\boxed{
\text{legal mask chain}
\Longrightarrow
\begin{gathered}
\text{complete canonical tower and parent data},\\
\text{one global proper-window holonomy},\\
\text{compatible local binary and ternary solutions},\\
\text{one cyclic endpoint obstruction}.
\end{gathered}}
\tag{IA-SP12R-5.24}
```

It does not give the reverse implication “all displayed local and lifted data are compatible, therefore the terminal class is nonzero.” More precisely, the cyclic-cokernel theorem classifies only additive observables whose kernel contains the transfer image. No theorem proves that every additive bridge statistic has that invariance, that every nonlinear or global fixed-row observable factors through $G$, or that the fixed-row problem is incompressible in an absolute sense. The established conclusion is representation completeness and failure of the developed compression mechanisms to produce a coercive separator, not impossibility of fixed-row analysis.

## 6. Developed Analytic-Route Boundary

Assume the positive coprime fixed-row context of Section 4. This section records the exact analytic mechanisms that remain valid and the precise points at which their developed exclusion roles stop.

### 6.1 Sparse support forbids ordinary mixing

$[\mathrm P]$ **Sparse-support barrier (`SZA-R1`).** Let

```math
\mathcal L_{u,z}:=\operatorname{Legal}(a),
\qquad
N_{u,z}:=|\mathcal L_{u,z}|=\frac1n\binom nu,
```

and let $\chi:\mathcal L_{u,z}\to\mathbb Z/D\mathbb Z$ be any fixed-row obstruction presentation. Define

```math
\mu_\chi(r)
:=\frac1{N_{u,z}}
\#\{L\in\mathcal L_{u,z}:\chi(L)=r\},
\qquad
s_\chi:=|\operatorname{supp}\mu_\chi|,
```

```math
\widehat\mu_\chi(k)
:=\sum_{r\bmod D}\mu_\chi(r)e^{2\pi i kr/D}.
```

If $U_D$ is uniform probability measure on $\mathbb Z/D\mathbb Z$, then

```math
\boxed{
\|\mu_\chi-U_D\|_{\mathrm{TV}}
\ge1-\frac{s_\chi}{D}
\ge1-\frac{N_{u,z}}D.}
\tag{IA-SP12R-6.1}
```

Parseval and Cauchy--Schwarz give

```math
\boxed{
\sum_{k=1}^{D-1}|\widehat\mu_\chi(k)|^2
\ge\frac D{s_\chi}-1
\ge\frac D{N_{u,z}}-1.}
\tag{IA-SP12R-6.2}
```

Along coprime positive rows with $u/n\to\theta_*:=1/\log_2 3$,

```math
\frac{N_{u,z}}D=2^{-c_*n+o(n)},
\qquad
\frac D{N_{u,z}}=2^{c_*n+o(n)},
```

```math
c_*:=1-H_2(\theta_*)
=0.0500444728116696\ldots,
\tag{IA-SP12R-6.3}
```

where $H_2$ is binary entropy. Thus the obstruction distribution is asymptotically far from uniform and has exponentially forced aggregate nontrivial Fourier energy. This rules out ordinary uniform-mixing and aggregate-decay arguments. It neither locates that energy nor controls the target-specific signed sum in (IA-SP12R-4.7).

### 6.2 Local cube cancellation does not globalize through the complete cover

$[\mathrm P]$ **Boolean-cube cancellation (`SZA-R3`).** Suppose a legal family contains an additive cube

```math
I_\sigma=I_0\cup\{c_j:\sigma_j=1\},
\qquad
\chi(I_\sigma)
\equiv\chi(I_0)+\sum_{j=1}^m\sigma_jw_j\pmod D
```

for every $\sigma\in\{0,1\}^m$. Its Fourier sum factors exactly as

```math
\boxed{
Z_{\mathrm{cube}}(k)
=e^{2\pi i k\chi(I_0)/D}
\prod_{j=1}^m(1+e^{2\pi i kw_j/D}),}
\tag{IA-SP12R-6.4}
```

```math
\boxed{
|Z_{\mathrm{cube}}(k)|
=2^m\prod_{j=1}^m
\left|\cos\left(\pi\frac{kw_j}D\right)\right|
\le
2^m\exp\left(
-c_0\sum_{j=1}^m
\left\|\frac{kw_j}D\right\|_{\mathbb R/\mathbb Z}^2
\right),}
\tag{IA-SP12R-6.5}
```

for an absolute $c_0>0$.

$[\mathrm P]$ **Complete-cover redundancy (`SZA-R7`, `SZA-R13`).** Every legal bridge $L$ has a canonical legal cube of dimension $\delta(L)-1$. For a vertex $V$, put

```math
\mathcal R(V)
:=\{t\in\{1,\ldots,u-1\}:V_t>0,\ g_t(V)>0\}.
```

The canonical cubes containing $V$ are indexed by the subsets of $\mathcal R(V)$, so

```math
\boxed{
m_{\mathrm{cube}}(V)
=2^{|\mathcal R(V)|}.}
\tag{IA-SP12R-6.6}
```

The total incidence count is

```math
\boxed{
\sum_{L\in\mathcal L_{u,z}}|C(L)|
=\sum_{\delta\ge1}N_\delta(u,z)2^{\delta-1}.}
\tag{IA-SP12R-6.7}
```

Along the rows of (IA-SP12R-6.3), its mean multiplicity satisfies

```math
\boxed{
\frac{\sum_L|C(L)|}{|\mathcal L_{u,z}|}
=2^{\kappa_{\mathrm{cube}}n+o(n)},
\qquad
\kappa_{\mathrm{cube}}
=0.2512270195\ldots.}
\tag{IA-SP12R-6.8}
```

Hence the complete canonical-cube family is not a partition or a bounded-overlap cover. The product-cosine estimate is a valid local cancellation mechanism, but absolute aggregation over this complete cover loses an exponential overlap factor. This does not exclude a sparse selected matching, a signed resolution, or a nonabsolute global argument.

### 6.3 Fixed bounded-seam inversion fails on its tested domain

$[\mathrm E]$ **Bounded-seam failure panel (`SZA-E1`).** The preregistered inverse-envelope census was exhaustive on

```math
(n,u)\in\{(12,7),(13,8),(18,11),(21,13)\}.
```

It evaluated $25$ occupied heights, $295{,}681$ canonical conjugacy-reduced frequencies, $4{,}635{,}286$ nonzero $(k,H)$ pairs, and $111{,}246{,}864$ thresholds over

```math
(S,K)\in\{1,2,3,4\}\times\{1,2,4,8,16,32\}.
```

No pair $(S,K)$ qualified. At the broadest threshold $(4,32)$, the unclassified $L^1$ masses on the four rows were

```math
0.8538286,
\qquad
0.9376595,
\qquad
0.9961625,
\qquad
0.9993657,
\tag{IA-SP12R-6.9}
```

and the unclassified envelope attained the full row envelope on every row. Thus the declared fixed bounded-complement/bounded-seam classifier fails on this complete finite panel. No asymptotic conclusion, growing-complexity inverse exclusion, or statement about every Fourier architecture follows.

### 6.4 One-event-per-level charging has insufficient capacity

$[\mathrm P]$ **Capacity barrier (`IA-R2.27`, `SSR-R5`).** Let

```math
B(L):=\sum_{h=1}^H|\partial_zJ_h|.
```

By (IA-SP12R-3.8),

```math
\boxed{
B(L)=2\operatorname{rise}(L),
\qquad
2H\le B(L)\le2z.}
\tag{IA-SP12R-6.10}
```

For every set of active levels $X\subseteq\{1,\ldots,H\}$,

```math
\boxed{
|X|-B(L)
\le H-2H
=-H<0.}
\tag{IA-SP12R-6.11}
```

Therefore activity counted at most once per height cannot overload the ordinary unit-capacity superlevel boundary. This closes the class, full-order, and residual-change charging baselines in which each level contributes at most one event.

$[\mathrm E]$ **Finite activity census (`SSR-E1`, activity projection).** On every coprime positive row with $u+z\le18$, an exact enumeration covered $13$ rows, $5{,}840$ nonzero legal chains, and $14{,}640$ intermediate levels. Every class, full-additive-order, and residual-change signature had negative unit-capacity deficit, as (IA-SP12R-6.11) requires. Coordinatewise carry activity, which permits multiplicity at a level, had deficit

```math
\begin{array}{c|rrrr}
\text{sign}&>0&=0&<0&\text{maximum}\\ \hline
\text{chain count}&5572&101&167&50.
\end{array}
\tag{IA-SP12R-6.12}
```

This finite census shows that raw carry multiplicity frequently defeats the unit-capacity count. It does not show that carry multiplicity is always abundant, that it correlates with terminal closure, or that no stronger weighted charge exists.

### 6.5 Exact analytic nonclaim

The developed failures have the precise form

```math
\boxed{
\begin{gathered}
\text{sparse support}
\Longrightarrow
\text{uniform mixing and aggregate Fourier decay unavailable},\\
\text{local cube cancellation}
\not\Longrightarrow
\text{global cancellation through the complete canonical cover},\\
\text{fixed bounded-seam inversion}
\text{ fails on its exact four-row panel},\\
\text{one event per level}
\Longrightarrow
\text{strictly insufficient boundary load}.
\end{gathered}}
\tag{IA-SP12R-6.13}
```

These conclusions close the developed uniform-mixing, complete-cover cube, fixed bounded-seam, and one-event-per-level architectures at their stated scopes. They do not imply that every Fourier method, every multiplicity-bearing space--scale law, every terminal-only identity, or fixed-row analytic exclusion is impossible. The zero-fiber statement (IA-SP12R-O1) remains open.

## 7. Retained Alternate Positive Geometry

Return to the positive coprime context of Section 4. The legal semimodule can also be viewed as a positively weighted order ideal. This presentation gives an exact neutral-deletion criterion and a conditional descent architecture. It remains distinct from the one-level parent gauges of Section 5, but its missing divisibility step is unresolved.

### 7.1 Positive weighted ideals

$[\mathrm P]$ **Weighted Ferrers model (`SDP-R18e`--`SDP-R18g`, `OAC-R1`).** Put

```math
\mathcal T_{u,z}
:=\left\{
(p,q)\in\mathbb Z_{>0}^2:
p<z, q<u, pu+qz<uz
\right\},
```

with reverse product order

```math
(p,q)\preceq(p',q')
\iff
p\ge p'
\text{ and }
q\ge q'.
```

The Frobenius-coordinate map

```math
\Phi:\mathcal T_{u,z}\xrightarrow{\sim}
\mathbb Z_{\ge0}\setminus\Gamma_{u,z},
\qquad
\Phi(p,q):=uz-pu-qz,
```

is an order isomorphism onto the numerical gap poset. Thus the numerical gap ideal $I(L)$ from Section 2 is identified with the coordinate ideal $\Phi^{-1}(I(L))\subseteq\mathcal T_{u,z}$. For a gap $c=\Phi(p,q)$ define

```math
\operatorname{wt}_{+}(c):=2^{u+p-q}3^q,
\qquad
s_{+}(c):=\frac{\operatorname{wt}_{+}(c)}{24},
```

and for a finite cell set $A$ put

```math
W_{+}(A):=\sum_{c\in A}\operatorname{wt}_{+}(c),
\qquad
S_{+}(A):=\sum_{c\in A}s_{+}(c).
\tag{IA-SP12R-7.1}
```

Every displayed cell weight is divisible by $24$, so $S_{+}(A)$ is integral. If $F\subseteq I(L)$ is an upper filter, equivalently $I(L)\setminus F$ is an order ideal, then

```math
\boxed{
F\text{ is full-}D\text{ neutral}
\iff
D\mid W_{+}(F)
\iff
D\mid S_{+}(F).}
\tag{IA-SP12R-7.2}
```

Thus a legal neutral deletion is exactly a proper upper filter whose normalized positive weight is a positive multiple of $D$.

### 7.2 The exact loss ladder and neutral-filter descent

$[\mathrm P]$ **Decoded rung ladder (`SDP-R18g`, `SDP-R18j`, `OAC-R2`).** Call $I(L)$ **decoded** when $L$ reconstructs a rooted parity word in the declared arithmetic candidate class, and call it **full zero** when $D\mid\rho(w(L))$. Assume that candidate class is nonempty. Define

```math
\rho_{\mathrm{mech}}(n,u)
:=\sum_{t=0}^{u-1}2^{t+U_t}3^{u-1-t},
```

```math
X_\star(n,u)
:=\max\left\{
x\in\mathbb Z_{>0}:x\equiv3\pmod4,
\quad
Dx<\rho_{\mathrm{mech}}(n,u)
\right\},
```

```math
G_0(n,u)
:=\frac{\rho_{\mathrm{mech}}(n,u)-DX_\star(n,u)}4.
\tag{IA-SP12R-7.3}
```

Then $0<G_0(n,u)<D$, and every decoded rung $j\ge0$ has normalized ideal mass

```math
\boxed{S_{+}(I_j)=G_0(n,u)+jD.}
\tag{IA-SP12R-7.4}
```

Each rung contains at most one rooted parity word. If a proper legal child $J\subsetneq I_j$ is full zero, then

```math
\boxed{
J\text{ is full zero}
\iff
S_{+}(I_j\setminus J)=rD
\text{ for some }1\le r\le j,}
\tag{IA-SP12R-7.5}
```

and $J$ lies on rung $j-r$. Therefore every nonzero full-zero legal ideal contains an inclusion-minimal one.

Call such an inclusion-minimal full-zero ideal an **order-Apéry atom**. Equivalently, it has no nonempty proper upper filter of mass $rD$. Furthermore,

```math
\boxed{
A\text{ is an order-Apéry atom and }S_{+}(A)<D
\iff
A\text{ lies on rung }0.}
\tag{IA-SP12R-7.6}
```

These statements turn exact neutral-filter containment into a genuine descent. They do not prove that such a filter exists.

$[\mathrm P]/[\mathrm{CAP}]$ **Coprime ground-rung cycle bound (`SDP-R18l`).** A hypothetical coprime positive cycle on rung $0$ satisfies

```math
\boxed{
\Lambda_{n,u}>\frac{1915}{48},
\qquad
\varepsilon_{n,u}>\log_2\!\left(\frac{1915}{48}\right).}
\tag{IA-SP12R-7.6a}
```

With the verified positive basin below $X_{\mathrm{known}}:=2^{71}$, the cycle-product identity gives

```math
\boxed{
u>
\frac{\log_2(1915/48)}
{\log_2(1+1/(3X_{\mathrm{known}}))}
>2.6111890\times10^{22}.}
\tag{IA-SP12R-7.6b}
```

Since $n>u\log_2 3$ on every positive row,

```math
\boxed{n>4.1386366\times10^{22}.}
\tag{IA-SP12R-7.6c}
```

This is a ground-rung subclass bound. Without ER/MCC or another legal descent/completion theorem, it does not apply to every coprime cycle.

### 7.3 Exposure gives size control, not divisibility

$[\mathrm P]$ **Exposure dichotomy (`OAC-R4`, `OAC-R5`).** For a nonempty legal ideal $I$, let $\operatorname{Min}(I)$ be its bottom cells and put

```math
s_{+,\min}^{\mathrm{bot}}(I)
:=\min_{c\in\operatorname{Min}(I)}s_{+}(c).
```

Then

```math
\boxed{
\max_{\substack{F\subsetneq I\\F\text{ upper filter}}}S_{+}(F)
=S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I).}
\tag{IA-SP12R-7.7}
```

Call $I$ **no-wrap** when the right side is below $D$, and **exposed** when it is at least $D$. Every no-wrap full-zero ideal is automatically an order-Apéry atom.

For an exposed ideal choose an inclusion-minimal proper upper filter $F$ with $S_{+}(F)\ge D$, and put

```math
r:=|\operatorname{Min}(F)|.
```

If $r\ge2$, then

```math
\boxed{
D\le S_{+}(F)<\frac r{r-1}D.}
\tag{IA-SP12R-7.8}
```

Consequently either $S_{+}(F)=D$, which is an exact neutral deletion, or

```math
S_{+}(F)=D+e,
\qquad
0<e<\frac D{r-1}.
\tag{IA-SP12R-7.9}
```

Exposure therefore produces a small positive carry defect, but

```math
\boxed{
S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I)\ge D
\not\Longrightarrow
\exists F\subsetneq I:
F\text{ upper},\ D\mid S_{+}(F).}
\tag{IA-SP12R-7.10}
```

The available corner bounds, first-crossing brackets, binary seam data, and Apéry defect walks do not supply the missing divisibility or the required legal containment. A defect walk in `OAC-R16` is a decomposition of an already-existing exact higher carry; it is not an existence theorem for one.

$[\mathrm P]$ **Cycle-facing first-crossing boundary (`OAC-R4`, `OAC-R9`--`OAC-R16`).** Every cycle-facing full-zero profile lies in one of the two branches

```math
\boxed{
\begin{aligned}
&\text{a no-wrap order-Apéry atom on rung }0\text{ or }1,\\
&\text{an exposed parent with an inclusion-minimal first-crossing core }F.
\end{aligned}}
\tag{IA-SP12R-7.10a}
```

Put $b:=b_{\min}(F)$, the number of bottom generators of $F$. If $b=1$, the crossing is principal. If $b\ge2$, then

```math
\boxed{
S_{+}(F)=D+e,
\qquad
e\in\mathbb Z_{>0},
\qquad
8\nmid e,
\qquad
0<e<\frac D{b-1}.}
\tag{IA-SP12R-7.10b}
```

The ordered principal-cone valuation uses at most $2b-1$ tokens, and the exact unit endpoint is absent. Consequently any exact full-zero filter descent must use a higher skip

```math
\boxed{mD,
\qquad
m\ge2,
\qquad
m\not\equiv1\pmod8.}
\tag{IA-SP12R-7.10c}
```

These conclusions sharpen the surviving OAC boundary, but they do not produce a higher-skip neutral filter or exclude the rung-$0$/rung-$1$ no-wrap atoms.

### 7.4 Conditional ER/MCC closure

$[\mathrm C]$ **Extremal-rigidity/carry-completion criterion (`OAC-R6`).** Consider the exact cycle-facing positive full-zero domain and assume:

```math
\begin{aligned}
\mathrm{ER}:&\quad
\text{no decoded no-wrap legal ideal represents a nontrivial cycle},\\
\mathrm{MCC}:&\quad
\text{every decoded exposed cycle ideal }I_j
\text{ is directly excluded, or}\
&\qquad
\exists F\subsetneq I_j\text{ upper}:
S_{+}(F)=rD,
\quad1\le r\le j.
\end{aligned}
\tag{IA-SP12R-7.11}
```

Then no nontrivial positive integer cycle exists.

Indeed, choose a hypothetical cycle minimal in least parity period and then in decoded rung. ER excludes its no-wrap branch. MCC either excludes the exposed parent or, by (IA-SP12R-7.5), gives a nonzero full-zero child of lower rung; proper-period reduction handles a child of shorter least period. Both alternatives contradict minimality.

Neither ER nor MCC is proved. In particular, (IA-SP12R-7.8)--(IA-SP12R-7.9) do not discharge MCC.

### 7.5 Envelope and pseudo-orbit guards

$[\mathrm P]$ **Conditional crossing-flux descent (`GES-R1`--`GES-R4`).** For a positive integer-admissible bridge $L$, define

```math
\mathfrak p_t(L):=U_t-L_t,
\qquad
X_t^{\mathrm{clk}}(L):=2^{\mathfrak p_t(L)}x_t(L),
```

where $x_t(L)$ is its positive odd state. For two distinct such bridges $L,M$ on one row, put

```math
\Delta_t:=X_t^{\mathrm{clk}}(M)-X_t^{\mathrm{clk}}(L),
\qquad
f_t^{\mathrm{cr}}
:=2|\Delta_{t+1}|\mathbf1_{\{\Delta_t\Delta_{t+1}<0\}},
```

```math
\Phi_{\mathrm{cr}}(M,L)
:=\sum_{t=0}^{u-1}2^t3^{u-1-t}f_t^{\mathrm{cr}}.
\tag{IA-SP12R-7.12}
```

The response-selected upper envelope determines a legal bridge $\widehat L$ and satisfies

```math
\boxed{
D\max\{x_0(L),x_0(M)\}
=\rho(w(\widehat L))+\Phi_{\mathrm{cr}}(M,L),
\qquad
\Phi_{\mathrm{cr}}(M,L)\in4\mathbb Z_{\ge0}.}
\tag{IA-SP12R-7.13}
```

If crossings occur and $D\mid\Phi_{\mathrm{cr}}$, then

```math
\Phi_{\mathrm{cr}}=4rD,
\qquad
x_0(\widehat L)
=\max\{x_0(L),x_0(M)\}-4r
\tag{IA-SP12R-7.14}
```

for some $r>0$. This is a strict conditional root-state descent. No theorem forces $D\mid\Phi_{\mathrm{cr}}$, makes $\widehat L$ an order-ideal child, or turns a crossing into MCC.

$[\mathrm P]$ **Exact carry overshoot (`GES-R6`).** If deletion from a cycle ideal removes mass $mD+e$, $0\le e<D$, and $x^\dagger:=x+4m$, then the formal child word $w(M)$ has

```math
\boxed{
\rho(w(M))=Dx^\dagger+4e,
\qquad
T_{w(M)}(x^\dagger)
=x^\dagger+\frac{4e}{2^n}.}
\tag{IA-SP12R-7.15}
```

Thus $e=0$ is exactly the periodic case. A positive defect is an exact pseudo-orbit drift, not a proof that the defect later vanishes or that the formal child itinerary remains valid.

### 7.6 Retained boundary

The weighted-ideal language retains one exact route interface:

```math
\boxed{
\begin{gathered}
I_j\text{ full zero},
\quad
F\subsetneq I_j\text{ upper},
\quad
S_{+}(F)=rD,
\quad
1\le r\le j
\end{gathered}
\Longrightarrow
I_j\setminus F
\text{ is full zero on rung }j-r.}
\tag{IA-SP12R-7.16}
```

What remains unproved is the reverse geometric production step from exposure, carry size, envelope flux, or pseudo-orbit drift to a permitted higher-skip filter, together with exclusion of the surviving no-wrap atoms on rungs $0$ and $1$. Accordingly this is a conditional alternate geometry, not a completed exclusion mechanism and not an independent additive obstruction.

## 8. Current Research Layers

### 8.1 Actual-orbit packing

Assume a hypothetical nontrivial positive integer cycle is displayed at least period. Put

```math
n=u+z,
\qquad
D=2^n-3^u>0,
\qquad
\varepsilon_{n,u}=n-u\log_2 3,
\qquad
\Lambda_{n,u}=\frac{2^n}{3^u},
```

let $x_{\min}>1$ be its least state, and let $r_{\mathrm{def}}$ be the number of positive temporal zero gaps. Least period makes the cycle states distinct.

$[\mathrm P]/[\mathrm I]$ **Actual-state packing spine (`AOP-R1`--`AOP-R10`).** The rank $r_{\mathrm{def}}$ is exactly the number of local minima and hence, by the imported local-minimum floor,

```math
r_{\mathrm{def}}\ge92.
\tag{IA-SP12.1R-AOP1}
```

If $\mathcal O$ is the set of odd states and the excursions have odd lengths $K_i^{\mathrm{odd}}$, then

```math
\boxed{
\Lambda_{n,u}
=\prod_{x\in\mathcal O}\left(1+\frac1{3x}\right)
=\prod_{i=0}^{r_{\mathrm{def}}-1}
\left(1+\frac{1-(2/3)^{K_i^{\mathrm{odd}}}}
{x_i^{\mathrm{loc}}}\right).}
\tag{IA-SP12.1R-AOP2}
```

The registered three-free support, valuation, verified-basin, and ground-rung consequences remain lower bounds and necessary packing restrictions, not cycle exclusions.

$[\mathrm P]$ **Closest-row first hit (`AOP-R11`--`AOP-R12`).** Root the cycle at $x_0=x_{\min}$. For a prefix of physical length $j$, let $u_j$ count odd steps and put

```math
\varepsilon_{j,u_j}=j-u_j\log_2 3.
```

Every proper prefix has $\varepsilon_{j,u_j}<\varepsilon_{n,u}$. For the first crossing

```math
N:=\min\{1\le j\le n:\varepsilon_{j,u_j}>0\}
=\lceil K\log_2 3\rceil,
\qquad K:=u_N,
```

exactly one of the following holds:

```math
\boxed{
\begin{array}{ll}
N=n,&e_{\mathrm{FH}}:=x_N-x_{\min}=0,\\[2mm]
N<n,&0<e_{\mathrm{FH}}<
x_{\min}\left[
\left(1+\dfrac{3K}{x_{\min}-5/2}\right)^{1/9}-1
\right],
\end{array}}
\tag{IA-SP12.1R-AOP3}
```

and on the proper branch the prefix word $w$ satisfies

```math
3^{-K}\rho(w)\equiv e_{\mathrm{FH}}
\pmod{D_K},
\qquad
D_K:=2^N-3^K.
\tag{IA-SP12.1R-AOP4}
```

$[\mathrm P]$ **Exact excursion cylinders (`AOP-R13`).** Every local minimum obeys one adjacent-excursion residue class

```math
x_i^{\mathrm{loc}}
\equiv-2^{-K_{i-1}^{\mathrm{even}}}
\pmod{3^{K_{i-1}^{\mathrm{odd}}}},
```

```math
x_i^{\mathrm{loc}}
\equiv
2^{K_i^{\mathrm{odd}}}3^{-K_i^{\mathrm{odd}}}
\left(1+2^{K_i^{\mathrm{even}}}\right)-1
\pmod{2^{K_i^{\mathrm{odd}}+K_i^{\mathrm{even}}+1}}.
\tag{IA-SP12.1R-AOP5}
```

These congruences specify one class $R_i^{\mathrm{adj}}+M_i^{\mathrm{adj}}\mathbb Z$ with

```math
M_i^{\mathrm{adj}}
=2^{K_i^{\mathrm{odd}}+K_i^{\mathrm{even}}+1}
3^{K_{i-1}^{\mathrm{odd}}}.
\tag{IA-SP12.1R-AOP6}
```

$[\mathrm P]$ **Aggregate cylinder capacity (`AOP-R14`).** For each distinct adjacent-cylinder label $\alpha$ in a fixed skeleton $\mathcal S$, let $\nu_\alpha$ be its multiplicity and let $\operatorname{cap}_\alpha(x_{\min},x_{\mathrm{cap}})$ count the members of its exact progression in $[x_{\min},x_{\mathrm{cap}}]$. Put

```math
C_{\mathcal S}(x_{\mathrm{cap}})
:=\sum_\alpha\min\{\nu_\alpha,
\operatorname{cap}_\alpha(x_{\min},x_{\mathrm{cap}})\}.
```

Whenever $x_{\mathrm{cap}}>x_{\min}$ and

```math
\varepsilon_{n,u}\log2>\frac{r_{\mathrm{def}}}{x_{\mathrm{cap}}},
```

every positive completion must satisfy

```math
\boxed{
C_{\mathcal S}(x_{\mathrm{cap}})
>
\frac{
\varepsilon_{n,u}\log2-r_{\mathrm{def}}/x_{\mathrm{cap}}
}{x_{\min}^{-1}-x_{\mathrm{cap}}^{-1}}.}
\tag{IA-SP12.1R-AOP6a}
```

A single violation excludes the skeleton. No uniform capacity deficit over all skeletons is proved.

$[\mathrm P]$ **Exact run-tail optimizer (`AOP-R15`).** For the run-tail profile $B=(b_k^{\mathrm{tail}})_{k\ge1}$, where $b_k^{\mathrm{tail}}$ counts odd runs of length at least $k$, the logarithmic envelope is a weighted Ferrers-ideal optimization. Every legal one-box local maximum is global. If $D>0$ and $x_{\min}\ge6u$, then its unique all-rank maximizer is

```math
\boxed{
B^\star=(b_1^\star,u-b_1^\star),
\qquad
b_1^\star=\min\{u,z\},}
\tag{IA-SP12.1R-AOP7}
```

with a zero second entry omitted. This solves the profile optimization, but the optimized envelope does not exclude every relevant row.

$[\mathrm P]$ **Counterfactual matching gate (`AOP-R16`).** For a fixed ordered excursion skeleton $\mathcal S$, put

```math
c_i:=1-(2/3)^{K_i^{\mathrm{odd}}}
```

and maximize over distinct integers in their exact adjacent cylinders:

```math
\operatorname{MatchCap}_{x_\star}(\mathcal S)
:=
\max_{\substack{
y_i\ge x_\star,\
y_i\equiv R_i^{\mathrm{adj}}\ (\mathrm{mod}\ M_i^{\mathrm{adj}}),\
y_i\ne y_j}}
\sum_i\log\left(1+\frac{c_i}{y_i}\right).
\tag{IA-SP12.1R-AOP8}
```

The maximum is finite and uses only the first $r_{\mathrm{def}}$ eligible members of each progression. Every positive integral completion with minimum at least $x_\star$ satisfies

```math
\boxed{
\log\Lambda_{n,u}
\le\operatorname{MatchCap}_{x_\star}(\mathcal S).}
\tag{IA-SP12.1R-AOP9}
```

Thus a strict matching deficit excludes the skeleton. A feasible matching need not satisfy the excursion recurrence and does not prove completion.

$[\mathrm P]$ **Proper first-hit CRT gate (`AOP-R17`).** If

```math
K<\frac{511}{3}\left(x_{\min}-\frac52\right),
\tag{IA-SP12.1R-AOP10}
```

then the proper first-hit endpoint is a local minimum and $e_{\mathrm{FH}}\in2\mathbb Z_{>0}$. Combining its prefix class with the two endpoint cylinders gives a least-positive CRT lift $\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,i_{\mathrm{FH}})$ such that every completion on this branch obeys

```math
\boxed{
\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,i_{\mathrm{FH}})
\le e_{\mathrm{FH}}
<e_{\max}(K,x_{\min}),}
\tag{IA-SP12.1R-AOP11}
```

where $e_{\max}$ is the upper bound in (IA-SP12.1R-AOP3). Hence a lift at least $e_{\max}$ excludes that declared branch. This gate does not cover $N=n$ and $e_{\mathrm{FH}}=0$.

$[\mathrm P]$ **Homogeneous excursion compression (`AOP-R18`).** With $y_i=x_i^{\mathrm{loc}}-1$, an excursion of type $(k,\ell)$ satisfies

```math
2^{k+\ell}y_{i+1}
=3^ky_i+2\cdot3^k-2^k(1+2^\ell).
\tag{IA-SP12.1R-AOP12}
```

The forcing term vanishes exactly for $(k,\ell)=(1,1)$. A block of $h$ such excursions obeys

```math
\boxed{
y_{i+h}=\left(\frac34\right)^hy_i,
\qquad
x_i^{\mathrm{loc}}\equiv1\pmod{4^h},
\qquad
x_{i+h}^{\mathrm{loc}}\equiv1\pmod{3^h}.}
\tag{IA-SP12.1R-AOP13}
```

$[\mathrm P]$ **Fixed-linear-scale independent-cylinder barrier
(`AOP-R19`).** Put $\lambda_3:=\log_2 3$, $\beta_3:=\lambda_3-1$, and fix
$c\ge6$. For positive rows $(n_\nu,u_\nu)$ with

```math
\varepsilon_\nu:=n_\nu-u_\nu\lambda_3\downarrow0,
\qquad
z_\nu:=n_\nu-u_\nu,
\qquad
u_\nu\to\infty,
```

the excursion multiplicities

```math
a_\nu:=2z_\nu-u_\nu,
\qquad
b_\nu:=u_\nu-z_\nu
```

are eventually positive. Every primitive cyclic skeleton formed from these
multiplicities gives the `AB-R4` alphabet
$\mathsf A=(1,1)$, $\mathsf B=(2,1)$ with run-tail profile
$B=(z_\nu,u_\nu-z_\nu)$. Every adjacent modulus is at most $144$. At the
independent threshold $x_\star=cu_\nu$, an injective assignment has product
$G_\nu$ satisfying

```math
\boxed{
\log G_\nu
\ge
z_\nu\log\left(1+\frac1{3(cu_\nu+144z_\nu+144)}\right),
\qquad
\liminf_{\nu\to\infty}\log G_\nu
\ge\frac{\beta_3}{3(c+144\beta_3)}>0.}
\tag{IA-SP12.2R-AOP14}
```

Since $\log\Lambda_{n_\nu,u_\nu}=\varepsilon_\nu\log2\to0$, these independent
matchings eventually survive. If a radius-$R$ independent-progression
refinement has modulus bound $M_R\le C^R$, avoiding the same lower-bound
mechanism requires

```math
\boxed{
R=\Omega\left(\log\frac1{\varepsilon_\nu}\right),
\qquad
\varepsilon_\nu=O(1/u_\nu)\Longrightarrow R=\Omega(\log u_\nu).}
\tag{IA-SP12.2R-AOP15}
```

This is a theorem at fixed linear threshold, not at a hypothetical cycle's
unknown actual $x_{\min}$.

$[\mathrm P]$ **Exact recurrence/product telescoping (`AOP-R20`).** For an
excursion of type $(k_i,\ell_i)$ put

```math
n_i^{\mathrm{exc}}:=k_i+\ell_i,
\qquad
\varepsilon_i^{\mathrm{exc}}:=n_i^{\mathrm{exc}}-k_i\lambda_3,
\qquad
c_i:=1-(2/3)^{k_i}.
```

Every contiguous actual-minimum segment satisfies

```math
\boxed{
\prod_{i=a}^{b-1}\left(1+\frac{c_i}{x_i^{\mathrm{loc}}}\right)
=2^{\sum_{i=a}^{b-1}\varepsilon_i^{\mathrm{exc}}}
\frac{x_b^{\mathrm{loc}}}{x_a^{\mathrm{loc}}}.}
\tag{IA-SP12.2R-AOP16}
```

Consequently, on a full skeleton,

```math
\boxed{
\prod_i\left(1+\frac{c_i}{x_i^{\mathrm{loc}}}\right)=\Lambda_{n,u}
\iff
x_{r_{\mathrm{def}}}^{\mathrm{loc}}=x_0^{\mathrm{loc}}.}
\tag{IA-SP12.2R-AOP17}
```

Thus exact recurrence-constrained product occupation is equivalent to closure,
not an independent terminal separator.

$[\mathrm P]$ **Mechanical coefficient-first-hit bound (`AOP-R21`).** Let
$N$ be the first index with $\varepsilon_{N,K}:=N-K\lambda_3>0$, where $K$ is the prefix
odd-step count, and let
$0=j_0<j_1<\cdots<j_{K-1}<N$ be the physical positions of the temporal odd
steps. Then

```math
j_t\le\lfloor t\lambda_3\rfloor,
\qquad
\mathcal M_K:=\frac13\sum_{t=0}^{K-1}2^{-\{t\lambda_3\}},
```

```math
\boxed{
\frac{\rho(w)}{3^K}\le\mathcal M_K,
\qquad
\mathcal M_K\le\frac{319K+344}{1215},
\qquad
\mathcal M_K=\frac{K}{6\log2}+o(K).}
\tag{IA-SP12.2R-AOP18}
```

Equality in the first inequality holds exactly for
$j_t=\lfloor t\lambda_3\rfloor$. With

```math
d_t:=\lfloor t\lambda_3\rfloor-j_t,
\qquad
q_t:=\frac13 2^{-\{t\lambda_3\}},
```

the exact defect and stability bound are

```math
\boxed{
\mathcal M_K-\frac{\rho(w)}{3^K}
=\sum_{t=0}^{K-1}q_t(1-2^{-d_t}),
\qquad
\#\{t:d_t>0\}
<12\left(\mathcal M_K-\frac{\rho(w)}{3^K}\right).}
\tag{IA-SP12.2R-AOP19}
```

If the prefix starts at $x_{\min}$, ends at
$x_{\min}+e_{\mathrm{FH}}$, is proper, and admits the complementary cycle
return, then

```math
\mathcal B_{K;n,u}
:=\mathcal M_K
\frac{2^{\varepsilon_{n,u}-\varepsilon_{N,K}}-1}
{2^{\varepsilon_{n,u}}-1},
```

```math
\boxed{
0<\varepsilon_{N,K}<\varepsilon_{n,u},
\qquad
\operatorname{Lift}_K(w)
\le e_{\mathrm{FH}}
\le\mathcal B_{K;n,u}.}
\tag{IA-SP12.2R-AOP20}
```

The final inequality is strict when $K<u$. Under the endpoint-local-minimum
hypothesis (IA-SP12.1R-AOP10), the combined endpoint-cylinder lift
$\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,i_{\mathrm{FH}})$ obeys the same bound.

$[\mathrm P]$ **Closest-row record routing (`AOP-R22`).** Define

```math
\eta_+(q):=\lceil q\lambda_3\rceil-q\lambda_3.
```

For the closest positive row $n=\lceil u\lambda_3\rceil$,

```math
\boxed{
\eta_+(u)<\eta_+(q)\quad(1\le q<u)
\Longrightarrow
\varepsilon_{j,u_j}\le0\quad(0<j<n).}
\tag{IA-SP12.2R-AOP21}
```

Thus record denominators enter the full coefficient-first-return branch.
Every row with $\varepsilon_{n,u}\ge1$ has a proper first hit.

$[\mathrm P]/[\mathrm I]$ **Two-block optimizer-language exclusion
(`AOP-R23`).** Put

```math
\mathsf A(x):=\frac{3x+1}{4},
\qquad
\mathsf B(x):=\frac{9x+5}{8},
```

and let $a,b\ge1$, $u=a+2b$, $n=2a+3b$, and $D=2^n-3^u>0$. Integer closure
of the cyclic two-block word $\mathsf B^b\mathsf A^a$ requires

```math
\boxed{D\mid9^b-8^b.}
\tag{IA-SP12.2R-AOP22}
```

Hence

```math
\boxed{
2^{\varepsilon_{n,u}}-1
>3^{-a}\left(1-(8/9)^b\right)
\Longrightarrow
\mathsf B^b\mathsf A^a\text{ is nonintegral}.}
\tag{IA-SP12.2R-AOP23}
```

On closest positive rows, $a=(2\lambda_3-3)u+O(1)$. The imported explicit
two-logarithm bound

```math
n\log2-u\log3\ge\exp[-O((\log u)^2)]
```

eventually dominates the exponentially small right side of
(IA-SP12.2R-AOP23), so every sufficiently large closest-row two-block word is
excluded. No explicit onset is claimed here.

$[\mathrm P]$ **Optimizer-language nonlinear laws (`AOP-R24`).** For
$x>1$, put $\phi(x):=\log((x-1)/(x+5))$. Then

```math
\boxed{
\phi(\mathsf A x)-\phi(x)
=-\log\left(1+\frac2{x+5}\right),
\qquad
\phi(\mathsf B x)-\phi(x)
=\log\left(1+\frac2{3(x-1)}\right),}
\tag{IA-SP12.2R-AOP24}
```

and

```math
\boxed{
(\mathsf B\circ\mathsf A)(x)
-(\mathsf A\circ\mathsf B)(x)=\frac3{16}.}
\tag{IA-SP12.2R-AOP25}
```

The cyclic sum of (IA-SP12.2R-AOP24) is an exact projective balance. These
identities do not prove fixed-block exclusion beyond the two-block family.

$[\mathrm P]$ **Optimizer excursion classification and transition
compression (`AOP-R25`).** Put

```math
a:=2z-u,
\qquad
b:=u-z,
\qquad
\mathsf A:=(1,1),
\qquad
\mathsf B:=(2,1).
```

Every skeleton with optimizer profile
$B^\star=(z,u-z,0,\ldots)$ consists of exactly $a$ copies of $\mathsf A$
and $b$ copies of $\mathsf B$, and every cyclic ordering of this content has
profile $B^\star$. If $\gcd(a,b)=1$, every such cyclic word is primitive and

```math
\boxed{
\#\mathcal N_{a,b}^{\mathrm{prim}}
=\frac1z\binom za.}
\tag{IA-SP12.2R-AOP26}
```

Define the transition-block count by
$\tau_{\mathrm{tr}}:=N_{\mathsf{AB}}=N_{\mathsf{BA}}$. Its transition counts are

```math
\boxed{
N_{\mathsf{AA}}=a-\tau_{\mathrm{tr}},
\qquad
N_{\mathsf{AB}}=N_{\mathsf{BA}}=\tau_{\mathrm{tr}},
\qquad
N_{\mathsf{BB}}=b-\tau_{\mathrm{tr}}.}
\tag{IA-SP12.2R-AOP27}
```

Consequently, for every threshold $x_\star>0$, two optimizer skeletons with
the same $(a,b,\tau_{\mathrm{tr}})$ have the same value of
$\operatorname{MatchCap}_{x_\star}$.

More generally, when every even-run length is one, put

```math
N_{k\ell}:=\#\{i:K_{i-1}^{\mathrm{odd}}=k,
K_i^{\mathrm{odd}}=\ell\},
\qquad
m_\ell^{\mathrm{run}}:=\#\{i:K_i^{\mathrm{odd}}=\ell\}.
```

Then

```math
\boxed{
\sum_kN_{k\ell}=m_\ell^{\mathrm{run}},
\qquad
\sum_\ell N_{k\ell}=m_k^{\mathrm{run}},}
\tag{IA-SP12.2R-AOP28}
```

and transition $(k,\ell)$ has weight
$c_\ell=1-(2/3)^\ell$ and adjacent cylinder

```math
\boxed{
\begin{aligned}
x_i^{\mathrm{loc}}&\equiv-2^{-1}\pmod{3^k},\\
x_i^{\mathrm{loc}}&\equiv
2^\ell3^{-\ell}(1+2)-1\pmod{2^{\ell+2}},\\
M_{k\ell}^{\mathrm{adj}}&=2^{\ell+2}3^k.
\end{aligned}}
\tag{IA-SP12.2R-AOP29}
```

Thus the independent matching functional depends only on the directed
transition-count matrix $(N_{k\ell})$, not on the full cyclic ordering.

$[\mathrm P]$ **Scale-aware bounded-cylinder matching loss (`AOP-R26`).**
Let a skeleton have $r_{\mathrm{def}}\ge1$ local minima, with the $i$th state
restricted to one progression of modulus $M_i\le M$ and weight $0<c_i<1$.
For every $x_\star>0$, there is an injective assignment $(y_i)$ using only
the first $r_{\mathrm{def}}$ candidates at least $x_\star$ in each progression such
that

```math
x_\star\le y_i<x_\star+Mr_{\mathrm{def}},
```

and

```math
\boxed{
\operatorname{MatchCap}_{x_\star}(\mathcal S)
\ge
\sum_{i=1}^{r_{\mathrm{def}}}
\log\left(1+\frac{c_i}{x_\star}\right)
-\frac{Mr_{\mathrm{def}}^2}{x_\star^2}.}
\tag{IA-SP12.2R-AOP30}
```

In particular,

```math
\boxed{
\sum_{i=1}^{r_{\mathrm{def}}}
\log\left(1+\frac{c_i}{x_\star}\right)
-\log\Lambda_{n,u}
>\frac{Mr_{\mathrm{def}}^2}{x_\star^2}
\Longrightarrow
\operatorname{MatchCap}_{x_\star}(\mathcal S)>\log\Lambda_{n,u}.}
\tag{IA-SP12.2R-AOP31}
```

Under the critical scaling

```math
r_{\mathrm{def}}=\Theta(u),
\qquad
x_\star=\Theta\left(\frac{u}{\varepsilon_{n,u}}\right),
\qquad
\frac{Mr_{\mathrm{def}}^2}{x_\star^2}
=O(M\varepsilon_{n,u}^2).
\tag{IA-SP12.2R-AOP32}
```

Thus fixed bounded moduli perturb this independent relaxation only at second
order. This does not assert survival at an unspecified actual $x_{\min}$ and
does not incorporate recurrence or other relational constraints.

$[\mathrm P]$ **Terminal-even first-hit classification (`AOP-R27`).** For a
proper coefficient first hit from $x_{\min}$ to
$x_{\min}+e_{\mathrm{FH}}$ with odd-step count $K$ and
$N=\lceil K\lambda_3\rceil<n$, if $K=u$, put

```math
\ell_{\mathrm{even}}:=n-\lceil u\lambda_3\rceil\ge1.
```

The complementary return then consists of exactly $\ell_{\mathrm{even}}$
even steps and

```math
\boxed{
x_{\min}+e_{\mathrm{FH}}=2^{\ell_{\mathrm{even}}}x_{\min},
\qquad
e_{\mathrm{FH}}=(2^{\ell_{\mathrm{even}}}-1)x_{\min}.}
\tag{IA-SP12.2R-AOP33}
```

On a closest positive row, every proper first hit instead has $K<u$, so

```math
\boxed{
n=\lceil u\lambda_3\rceil,
\quad N<n
\Longrightarrow
K<u,
\quad
e_{\mathrm{FH}}<\mathcal B_{K;n,u}.}
\tag{IA-SP12.2R-AOP34}
```

**Coefficient-stopping comparison only.** In the terminology of
Rozier--Terracol, the least $N$ with $3^K/2^N<1$ is the coefficient stopping
time. Their coefficient-stopping conjecture and paradoxical-sequence results
are comparison context only. No `AOP-R21`--`AOP-R22` conclusion imports a
theorem from that paper.


#### 8.1.1 Scope and noncompression guards

$[\mathrm N]$ **Fixed-radius independent matching as a uniform separator at
fixed linear threshold.** By (IA-SP12.2R-AOP14)--(IA-SP12.2R-AOP15), every
bounded-radius independent-progression relaxation eventually admits closest-row
optimizer-profile matchings at $x_\star=cu$, $c\ge6$. This does not close
`AOP-R16` at a hypothetical cycle's unknown actual $x_{\min}$, nor any
relational theorem that couples several cylinders before assignment.
At the critical scale, (IA-SP12.2R-AOP30)--(IA-SP12.2R-AOP32) show that
bounded-cylinder distinctness costs only $O(M\varepsilon_{n,u}^2)$; this is
still a statement about the independent relaxation, not actual recurrence.

$[\mathrm N]$ **Exact recurrence-constrained product strengthening.** By
(IA-SP12.2R-AOP16)--(IA-SP12.2R-AOP17), imposing the full recurrence makes
the product identity equivalent to exact closure. It is not a distinct
terminal obstruction.

$[\mathrm N]$ **Standalone envelope, plateau, and projected-factor routes.**
The `AOP-R15` run-tail optimization is solved but does not exclude every row.
Knight plateau preprocessing and maximization of
$D/\gcd(D,Q_L^{\mathrm K}(\gamma))$ remain diagnostic unless coupled by a
new theorem to first-hit order, a positive lift, complementary return, or
actual-state complexity. Proper-factor absorption is not full-$D$ closure.

$[\mathrm N]$ **Unproved block extrapolation.** `AOP-R23` proves only the
two-block $\mathsf A/\mathsf B$ family. Neither eventual exclusion for every
fixed block count nor an $\Omega(u/\log u)$ alternation theorem has been
proved.

$[\mathrm N]$ **Transition compression and terminal-even classification are
not exclusions.** `AOP-R25` compresses independent matching to transition
counts but does not create a matching deficit. `AOP-R27` identifies the
$K=u$ complementary return exactly but does not rule out its equality branch.


## 9. Open Interfaces

The positive coprime problem remains exactly (IA-SP12R-O1). Sections 5--8 delimit several formerly separate-looking local interfaces, but they do not settle the common zero fiber. The interfaces below are specifications of unproved implications, not ranked directions.

### 9.1 Common unresolved object

For fixed $(u,z)$ define the primitive legal group-algebra enumerator

```math
\mathcal P_{u,z}(X)
:=\sum_{\substack{
\mathbf e^\bullet\in\mathscr E_{u,z}\\
w(L(\mathbf e^\bullet))\text{ primitive}
}}
X^{\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)}
\quad\text{in }\mathbb Z[G].
\tag{IA-SP12R-8.1}
```

Its identity coefficient is

```math
\boxed{
[X^0]\mathcal P_{u,z}(X)
=\#\left\{
\mathbf e^\bullet:
w(L(\mathbf e^\bullet))\text{ primitive},
\ \operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0
\right\}.}
\tag{IA-SP12R-8.2}
```

By Section 4 this is also the number of primitive nontrivial legal flat cores satisfying

```math
C_L(\gamma^{-1})\equiv0\pmod D.
\tag{IA-SP12R-8.3}
```

Thus mask-chain nonintersection, flat-core kernel avoidance, pointwise tower exclusion, and target-specific Fourier cancellation are formulations of the same vanishing assertion

```math
\boxed{[X^0]\mathcal P_{u,z}(X)=0.}
\tag{IA-SP12R-O2}
```

They are not four independent obstructions.

### 9.2 Exact global legal-language identity

$[\mathrm O]$ A global-identity discharge consists of an exact determinant, reciprocity, factorization, representation decomposition, involution, or other whole-language identity for $\mathcal P_{u,z}$ or an equivalent primitive legal enumerator, together with a proof that

```math
\boxed{
\text{the identity and legal hypotheses}
\Longrightarrow
[X^0]\mathcal P_{u,z}(X)=0.}
\tag{IA-SP12R-O3}
```

Character orthogonality (IA-SP12R-4.7), a re-expression of the endpoint class, or cancellation on isolated local cubes does not by itself discharge this interface. The required implication must use a global relation across the complete primitive legal language and control the identity coefficient without assuming the desired nonattainment.

### 9.3 Archimedean--arithmetic separator

$[\mathrm O]$ A norm-separator discharge consists of an explicitly defined integer $N(L)$, possibly the absolute norm of a declared algebraic integer, for every primitive nonzero legal $L$, and proofs of

```math
\boxed{
C_L(\gamma^{-1})\equiv0\pmod D
\Longrightarrow
D\mid N(L),}
\tag{IA-SP12R-O4a}
```

```math
\boxed{
L\text{ legal and primitive}
\Longrightarrow
0<|N(L)|<D.}
\tag{IA-SP12R-O4b}
```

The two conclusions are incompatible and would prove positive exclusion. The strict bound and nonvanishing must follow from the legal semimodule/support geometry or another exact structure; a random-residue model, finite no-hit census, or unproved cancellation estimate is insufficient.

### 9.4 Actual-orbit completion

$[\mathrm O]$ The actual-orbit completion interface is now the disjunction

```math
\boxed{
\begin{array}{ll}
N<n:&
\operatorname{Lift}_K(w)>\mathcal B_{K;n,u}
\text{ generally, or }
\operatorname{Lift}_K(w)\ge\mathcal B_{K;n,u}
\text{ when }K<u,\\[1mm]
N=n:&
\text{exclude zero displacement on the primitive coefficient-first-return language}.
\end{array}}
\tag{IA-SP12R-O5}
```

Equivalent endpoint-cylinder lower bounds may replace $\operatorname{Lift}_K$
when (IA-SP12.1R-AOP10) applies. Fixed-block $\mathsf A/\mathsf B$ exclusion
beyond two blocks and any growing-window cylinder theorem remain open. These
request-neutral interfaces do not change the status of the global-identity,
norm-separator, legal-kernel, signed, or noncoprime interfaces.

For closest positive rows, (IA-SP12.2R-AOP34) removes the terminal-even
subbranch from every proper first hit, so the $K<u$ exclusion threshold in
(IA-SP12R-O5) applies. On nonclosest rows, the surviving $K=u$ branch has the
exact all-even return displacement (IA-SP12.2R-AOP33), whose incompatibility
with the first-hit lift and upper bound remains unproved.


### 9.5 Legal kernel-core construction or exclusion

$[\mathrm O]$ The flat-core interface is intrinsically two-sided. For a nonzero primitive legal profile, the polynomial

```math
C_L(Y)=(1-Y)\sum_{m\in\Delta_L}Y^m
```

must retain

```math
[Y^j]C_L(Y)\in\{-1,0,1\},
\qquad
C_L(1)=1,
\tag{IA-SP12R-8.4}
```

and its support must arise from a normalized legal $\Gamma_{u,z}$-semimodule. A complete discharge is either

```math
\boxed{
\exists L\ne0\text{ primitive and legal}:
C_L(\gamma^{-1})\equiv0\pmod D,}
\tag{IA-SP12R-O6a}
```

which constructs a positive integer-admissible counterexample, or

```math
\boxed{
\forall L\ne0\text{ primitive and legal}:
C_L(\gamma^{-1})\not\equiv0\pmod D,}
\tag{IA-SP12R-O6b}
```

which is positive exclusion.

At the evaluation point $Y=\gamma^{-1}$ one has

```math
2Y^u=1,
\qquad
3Y^n=1
\pmod D.
\tag{IA-SP12R-8.5}
```

Accordingly a candidate syzygy may use the relations $2Y^u-1$, $3Y^n-1$, and $D$, but it must also preserve every constraint in (IA-SP12R-8.4) and the full semimodule legality conditions. An unrestricted polynomial-kernel element is not a legal core. A scalable legal near-kernel family may refute a proposed separator, but does not itself establish (IA-SP12R-O6a).

### 9.6 Fixed-row novelty firewall

$[\mathrm P]/[\mathrm N]$ The retained theorems impose the following exact boundary on any proposed fixed-row interface, where $\mathcal B$ is an abelian group:

```math
\boxed{
\begin{gathered}
\phi:\mathbb Z^u\to\mathcal B\text{ additive},
\quad
\mathsf A\mathbb Z^u\subseteq\ker\phi
\Longrightarrow
\phi\text{ factors through }G\cong\mathbb Z/D\mathbb Z,\\
\mathbf e^\bullet
\Longrightarrow
\text{the complete canonical residual, carry, parent, and suffix data},\\
\text{tower cut}
\Longrightarrow
\text{target transport with unchanged additive order},\\
\text{one-level parent}
\Longrightarrow
\text{automatic local binary and ternary compatibility}.
\end{gathered}}
\tag{IA-SP12R-8.6}
```

Therefore an additional coordinate, deeper window, additive congruence, local valuation condition, or reconstructed tower statistic is not an independent interface unless accompanied by a new coercive theorem. This is a noncompression boundary for the developed structures, not a theorem that all possible fixed-row or analytic observables factor through $G$.

In particular, “fixed-row incompressibility” is not an established global theorem. What is proved is the displayed transfer-invariant additive factorization together with exact equivalences among the canonical reconstructions; what is adopted strategically is closure of the developed noncoercive representation mechanisms as primary programs.

The exact OAC interface of Section 7 remains separate because it asks for a legal containment theorem, not another additive invariant. Its unresolved content is precisely ER/MCC, especially the production or exclusion of a proper neutral upper filter.

### 9.7 Signed and noncoprime closure remain separate

$[\mathrm O]$ **Negative determinant.** For $D<0$, put $Q:=|D|$. The signed closure equivalence (IA-SP12R-3.10) remains valid, but positive Green, repayment, and weighted-ideal inequalities do not transfer. The low-descent classification gives only the cycles $-1,-5,-17$ for $\delta\le2$. The all-rank problem is the separate assertion that every primitive legal candidate with $\delta\ge3$ avoids the signed zero fiber.

$[\mathrm O]$ **Positive noncoprime sheets.** For $D>0$ and $d:=\gcd(n,u)>1$, full closure is the sheet condition

```math
\mathcal V_L^{[H]}\in f_d\mathscr K_d
\tag{IA-SP12R-8.7}
```

from (IA-SP12R-3.13). Reduction modulo $D_{\mathrm{red}}=2^{n/d}-3^{u/d}$ is necessary but insufficient. The open problem is to exclude every least-period full-$D$ zero sheet profile, or to produce a valid contained neutral filter/proper-period reduction for every survivor. Scalar reduced-row vanishing cannot replace the full sheet test.

Neither of these domains is resolved by the failure of the developed positive coprime bridge-local or Fourier mechanisms.

## 10. Closed and Insufficient Routes

The statements below prevent exact but insufficient mechanisms from being reintroduced as open interfaces. A route is closed only at the displayed scope; its underlying theorems remain valid.

### 10.1 One cyclic additive obstruction

$[\mathrm N]$ **Independent congruence stacking.** On a coprime row,

```math
\mathbb Z^u/\mathsf A\mathbb Z^u
\cong\mathbb Z/D\mathbb Z,
\qquad
q\in\mathsf A\mathbb Z^u
\iff
\operatorname{Char}_{a,t}(q)\equiv0\pmod D.
\tag{IA-SP12R-9.1}
```

Therefore every additive modular observable that vanishes on $\mathsf A\mathbb Z^u$ descends through the same cyclic quotient. Brox, Knight, bridge-character, complement, local-CRT, proper-window, and scalar holonomy congruences may expose different coordinates or moduli, but no proved combination supplies an independent second fixed-row additive class.

This does not preclude a nonlinear, nonadditive, cross-row, or genuinely global identity of Section 9.2.

### 10.2 Arithmetic equality does not force legal geometry

$[\mathrm N]$ **Arithmetic-to-containment inference.** A vanishing cokernel class or an integral circuit solution is an arithmetic statement. A descent requires a legal proper subobject. In the retained weighted geometry the gap is exact:

```math
S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I)\ge D
\not\Longrightarrow
\exists F\subsetneq I:
F\text{ upper},\ S_{+}(F)\in D\mathbb Z_{>0}.
\tag{IA-SP12R-9.2}
```

Likewise a circuit, common factor, abstract lattice relation, or cap flux need not have the sign, support, order-ideal containment, or decoding properties of a legal neutral filter. An exposed first-crossing filter has legal containment but only the size bracket (IA-SP12R-7.8), not divisibility by $D$. The exact ER/MCC implication remains conditional because this production step is unproved.

### 10.3 Canonical reconstruction is not coercivity

$[\mathrm N]$ **Additional reconstructed local layers.** The bounded snap section satisfies

```math
|\mathcal Q^{\mathrm{snap}}|=D,
\tag{IA-SP12R-9.3}
```

so bounded residual size does not distinguish the zero class from the other $D-1$ classes. The legal mask chain already determines the complete residual, error, carry, parent, and suffix tower. Proper windows reduce to one holonomy, the parent collision is the original endpoint in another gauge, and local binary/ternary lifts exist automatically.

Consequently

```math
\boxed{
\text{more canonical reconstruction}
\not\Longrightarrow
\text{terminal zero-fiber exclusion}.}
\tag{IA-SP12R-9.4}
```

Maximal seam order does not change this conclusion. For a coupled parent mismatch in the `APS-R23` contraction domain, write $[\Delta\mathbf q]\in G$ for its mismatch class and $h_I\in\mathbb Z$ for the contracted seam charge. Then

```math
\operatorname{ord}([\Delta\mathbf q])
=\frac D{\gcd(D,h_I)}.
\tag{IA-SP12R-9.5}
```

A unit-charge seam may therefore generate the entire obstruction group while the global mismatch remains nonzero. Full additive order and local repair are compatible with failure of closure.

### 10.4 Developed Fourier and activity mechanisms

$[\mathrm N]$ The exact analytic cascade is

```math
\boxed{
\begin{gathered}
\text{sparse legal support}
\Longrightarrow
\text{uniform mixing and aggregate Fourier decay unavailable},\\
\text{canonical local cube cancellation}
\not\Longrightarrow
\text{bounded-overlap complete-cover cancellation},\\
\text{fixed bounded-seam inverse classification}
\text{ fails on the four-row panel},\\
\text{one event per level}
\Longrightarrow
|X|-B(L)\le-H<0.
\end{gathered}}
\tag{IA-SP12R-9.6}
```

The theorem and finite domains are those of Sections 6.1--6.4. This closes ordinary equidistribution, simultaneous aggregate decay, the complete canonical-cube cover as a bounded-overlap globalization, the declared fixed bounded-complement/bounded-seam classifier, and unit-capacity one-event-per-level charging. It does not close every Fourier inverse theorem, sparse selected cube system, multiplicity-bearing charge, or terminal-only analytic identity.

## 11. Promoted Finite Results

Empirical findings belong here only after admission to a workspace empirical-results file; the canonical empirical-result index is their discovery surface. Exact finite theorem certificates retain $[\mathrm{CAP}]$ status and remain distinct from empirical results. Local probe outcomes remain in their workspace ledger, operational manifest, and factual compute return.

### 11.1 Promoted empirical results

$[\mathrm E]$ **Small-row endpoint census (`SSR-E1`, endpoint projection).** For every coprime positive row with

```math
0<z<u,
\qquad
D>1,
\qquad
u+z\le18,
```

the exact enumeration of $5{,}840$ nonzero legal chains found $14{,}640$ intermediate levels, of which $13{,}496$ had full additive order:

```math
\frac{13{,}496}{14{,}640}
=0.921857923497\ldots.
\tag{IA-SP12R-9.7}
```

The chains occupied $5{,}789$ rowwise endpoint classes, with $51$ collision pairs, maximum endpoint-fiber size $2$, no same-height endpoint collision, and no terminal hit. These facts are exact on the $13$ enumerated rows. They do not imply asymptotic injectivity, terminal nonattainment beyond the panel, or a probability law for endpoint classes.

$[\mathrm E]$ **Reduced/full sheet separation (`SDN-E1`).** Every normalized legal bridge was exhausted on the following capped positive noncoprime domain:

```math
\begin{array}{c|c|c|r|r|r}
(n,u)&d&(n/d,u/d)&\text{height cap}&\text{bridges}&
\text{reduced zeros}\\ \hline
(10,6)&2&(5,3)&3&23&6\\
(15,9)&3&(5,3)&3&352&64\\
(16,10)&2&(8,5)&3&499&44\\
(20,12)&4&(5,3)&3&5623&1152\\
(24,15)&3&(8,5)&2&17838&1359\\
(26,16)&2&(13,8)&2&48339&40\\ \hline
\text{total}&&&&72674&2665.
\end{array}
\tag{IA-SP12R-9.8}
```

All $2{,}665$ reduced zeros were heterogeneous across sheets, and none was a full-$D$ sheet zero. This exactly demonstrates that reduced cancellation can be abundant while the cofactor obstruction survives. It is not an all-height or all-row noncoprime exclusion.

### 11.2 Exact finite theorem certificate

$[\mathrm{CAP}]$ **Negative calibration (`NDC-R10c`).** Every primitive negative binary necklace of length $1\le n\le20$ was enumerated exactly. Of $16{,}100$ necklaces,

```math
13769\text{ failed the exact size gate},
\qquad
2331\text{ survived it},
\tag{IA-SP12R-9.9}
```

and exact divisibility retained only $-1,-5,-17$. Nothing is claimed for $n>20$; this is not an all-rank negative classification.

The bounded-seam statistics of Section 6.3 complete the retained finite Fourier boundary. Other local mismatch, trajectory, pseudocycle, and null censuses are not needed to state the present theorem boundary. In particular, neither the entropy deficit nor finite endpoint near-injectivity licenses a random-hash model for the exact zero fiber: (IA-SP12R-6.1)--(IA-SP12R-6.2) prove strong nonuniformity.
