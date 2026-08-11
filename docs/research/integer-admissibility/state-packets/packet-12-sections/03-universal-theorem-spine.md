## 3. Universal Theorem Spine

### 3.1 One cyclic obstruction

$[\mathrm P]$ **Cyclic transfer and additive factorization (`IA-R1`).** Let

```math
(C\mathbf x)_i=A_i x_{i+1}-B_i x_i
\qquad(i\bmod m),
```

where every $A_i$ is a nonnegative power of $2$, every $B_i$ is a
nonnegative power of $3$,
$A:=\prod_iA_i$, $B:=\prod_iB_i$, and $A\ne B$. Then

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

Consequently every homomorphism from the fixed-row cokernel into an abelian
group factors through this single cyclic class. Another linear additive
congruence may change coordinates or multiply the class by a unit, but cannot
be an independent fixed-row obstruction.

### 3.2 Legal language, ideals, and exact rank count

$[\mathrm P]$ **Legal-profile lattice (`CTF-R13`, `SDP-R18`,
`SDP-R18a`).** The maps in Section 2 give mutually compatible bijections

```math
\boxed{
\operatorname{Legal}(a)
\longleftrightarrow
\{\text{order ideals of the rational-Catalan cell poset}\}
\longleftrightarrow
\{\text{normalized }\Gamma_{u,z}\text{-semimodules}\}.}
\tag{IA-SP12R-3.4}
```

Pointwise minimum and maximum make $\operatorname{Legal}(a)$ a finite
distributive lattice; under the semimodule map they reverse order:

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

For $1\le\delta\le\min(u,z)$, the number of profiles of descent rank
$\delta$ is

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

These identities describe the complete finite legal language. They do not
assert that its obstruction classes are uniform or random.

### 3.3 Coarea and universal positive-cycle restrictions

$[\mathrm P]$ **Exact coarea (`IA-R2.27`).** Every nonzero legal bridge
satisfies

```math
\boxed{
\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)
\le2z,
\qquad
H\le\operatorname{rise}(L)\le z.}
\tag{IA-SP12R-3.8}
```

The first inequality follows because a path from the rooted zero to height
$H$ must make at least $H$ unit rises. This is an exact geometric resource,
not by itself an obstruction to terminal closure.

$[\mathrm I]/[\mathrm P]$ **Cycle scale and descent floor (`IA-R9.0`,
`SDN-R8`).** Every hypothetical nontrivial positive integer cycle represented
by its least parity period obeys

```math
\boxed{
u>1.375\times10^{11},
\qquad
n>2.179\times10^{11},
\qquad
\delta(L)\ge41.}
\tag{IA-SP12R-3.9}
```

The size bounds import the established positive-cycle lower bound. The rank
floor additionally uses the proved Brox source estimate and denominator lower
bound at that scale. No coprimality hypothesis is required for
$\delta(L)\ge41$.

### 3.4 Sign and noncoprime firewalls

$[\mathrm P]$ **Coprime signed closure (`SDP-R3`, `SDP-R18`).** For
$\gcd(u,z)=1$ and $Q=|D|>1$, the signed descent boundary, signed descent core,
and flat core satisfy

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

This obstruction identity is sign-uniform. Positivity of Green response,
repayment, and weighted ideals is restricted to $D>0$ and may not be imported
into the negative branch.

$[\mathrm P]$ **Faithful positive noncoprime sheet (`IA-R1`,
`SDN-R3`--`SDN-R4`).** Assume $D>0$. Let $d=\gcd(n,u)>1$, write
$n=dn_0$, $u=du_0$, $z=dz_0$, and choose
$c,k\in\mathbb Z$ with $cu_0+kz_0=1$. Define

```math
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]
/(S^d-1,\ Y^{u_0}-2S^k),
\qquad
f_d:=2S^cY^{z_0}-3.
\tag{IA-SP12R-3.11}
```

There is a unimodular temporal basis $(e_t)_{t\bmod u}$ of $\mathscr K_d$.
For any common $H\ge\max_tL_t$, put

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

Reduction modulo $D_{\mathrm{red}}=2^{n_0}-3^{u_0}$ is necessary but in
general not sufficient. Indeed

```math
\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
=\gcd(D_{\mathrm{red}},d),
\qquad
D_{\mathrm{cof}}=D/D_{\mathrm{red}},
\tag{IA-SP12R-3.14}
```

so the reduced and cofactor conditions need not split into independent
integral CRT coordinates.
