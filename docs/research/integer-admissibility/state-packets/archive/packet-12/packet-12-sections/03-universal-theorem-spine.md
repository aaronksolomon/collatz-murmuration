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
