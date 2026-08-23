# Integer Admissibility — State Packet 13.1

Date: 2026-08-20

Status: withdrawn as an inaccurate handoff draft; the Frobenius coordinate
used in §§2.4, 5.2, and 5.5 is incompatible with the imported positive-mass
coordinate, invalidating the stated `RWZ-R29e` consequences; not current

Mathematical scope: integer admissibility of periodic Collatz words; the
legal bridge, semimodule, flat-core, positive-mass, cyclic-transfer, and
actual-orbit forms; the current positive coprime, signed, and noncoprime
boundaries; fixed-modulus and full-determinant tractability; the rank-free
mechanical entrance envelope; the displayed-row all-rank decoded-containment
exclusion; and the surviving isolated-zero and direct-target interfaces.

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

Every retained statement supplies its mathematical content and hypotheses.
Result codes are stable source addresses only. The packet states the current
theorem boundary and does not prescribe a research program.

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
\tag{IA-SP13-1.1}
```

Every rooted legal bridge $L$ determines a primitive length-$n$, weight-$u$
binary word $w(L)$, an order ideal $I(L)$ in the rational-Catalan gap poset,
a flat-core polynomial $C_L$, and a positive integer mass $S_+(I(L))$.
With $\alpha$ the inverse canonical Knight unit modulo $D$,

```math
\boxed{
D\mid\rho(w(L))
\iff C_L(\alpha)=0
\iff E_D(I(L))=0
\iff
S_+(I(L))\equiv\operatorname{Tgt}_{S_+}(D)\pmod D.}
\tag{IA-SP13-1.2}
```

The equivalent mask-chain and canonical-residual forms are

```math
\boxed{
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0
\iff \mathbf q^{[H]}=\mathbf0.}
\tag{IA-SP13-1.3}
```

These are presentations of one zero fiber, not independent obstructions.
Positive coprime cycle exclusion is exactly the assertion that the zero fiber
contains no nonmechanical primitive legal object.

### 1.2 Current strongest state

$[\mathrm P]$ The legal language is a finite distributive ideal lattice of
cardinality $n^{-1}\binom nu$. The endpoint is an injective positive-integer
mass coordinate followed by reduction modulo $D$. Fixed small divisors of
$D$ are saturated and fixed-modulus rooted endpoints equidistribute, but
neither statement is uniform at the growing modulus $M=D$.

$[\mathrm P]$ On the displayed first-surviving record row, no nonempty proper
full-$D$ neutral upper filter can be removed from one decoded positive
full-$D$ zero ideal to produce another, at any generator rank:

```math
\boxed{
I_V=I_W\setminus F,
\quad S_+(F)\in D\mathbb Z_{>0}
\quad\Longrightarrow\quad\bot.}
\tag{IA-SP13-1.4}
```

The theorem is analytic and uses no verified-basin or state-size bound. It
does not exclude an isolated zero, exclude the parent affine-identity word,
or prove MCC.

$[\mathrm P]$ Every supplied full-$D$ neutral upper filter in the broader
positive coprime
multi-cap domain has a positive odd wrap-quotient chain at its generator
rank. On a strict upper-record row, every pairwise quotient order is fixed by
the corresponding cumulative dyadic--ternary slope. At rank four the four
cyclic quotients are pairwise distinct, with at least one rise and one fall,
but their absolute sizes remain uncontrolled. This structural theorem remains
valid, although the displayed decoded full-zero containment branch is now
empty before rank-four analysis is needed.

$[\mathrm P]$ Rotations of one zero necklace canonicalize to one legal zero
ideal. Proper neutral descent therefore requires a second canonical zero
necklace already ballot-comparable with the first. Given two canonical zero
ideals, descent exists exactly when one one-sided family of exchange-component
masses contains a nonempty zero-sum modulo $D$. On the displayed row no such
containment exists, so the canonical positive full-$D$ zero ideals form an
antichain.

$[\mathrm O]$ The surviving positive-row interfaces are therefore:

```math
\begin{gathered}
\text{full-}D\text{ target-anchored endpoint control},\\
\text{zero-specific maximum multiplicity or return control},\\
\text{anchored-polynomial compression at row scale},\\
\text{and direct exclusion of isolated canonical zeros}.
\end{gathered}
\tag{IA-SP13-O1}
```

### 1.3 Reading boundary

- The fixed-row mask, flat-core, residual, Fourier, and positive-mass forms
  identify one target fiber. Reorganizing that fiber does not exclude it.
- Positive Green weights, neutral-filter descent, and the RWZ rank floor
  require $D>0$. Signed closure remains a separate sign-uniform obstruction
  problem.
- When $\gcd(n,u)>1$, reduced-row vanishing is only necessary; faithful
  closure lives in the full-$D$ torsion sheet.
- The displayed-row all-rank exclusion assumes a supplied decoded positive
  full-$D$ zero parent and child. It is not a theorem about every arbitrary
  signed configuration or neutral filter in a nonzero translation fiber.
- Fixed-$M$ mixing is not uniform at $M=D$. Rotation multiplicity does not
  supply multiple canonical zero ideals.
- The verified lower basin remains valid background information, but no
  $x\lesssim2^{75}$ estimate is part of the live row-exclusion argument.

## 2. Exact Setting And Dictionary

### 2.1 Rows, words, and cycles

Let

```math
1\le u<n,
\qquad z:=n-u,
\qquad D:=2^n-3^u\ne0,
\qquad Q:=|D|,
\qquad s:=\operatorname{sgn}(D),
\tag{IA-SP13-2.1}
```

and put

```math
\lambda_3:=\log_2 3,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\Lambda_{n,u}:=2^{\varepsilon_{n,u}}=\frac{2^n}{3^u}.
\tag{IA-SP13-2.2}
```

For the accelerated branches

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2},
```

define $\rho(w)$ for a length-$n$, weight-$u$ binary word by

```math
T_w(x)=\frac{3^ux+\rho(w)}{2^n}.
\tag{IA-SP13-2.3}
```

The associated rational cycle is integral exactly when $D\mid\rho(w)$.
A word is primitive when it is not a proper cyclic repetition.

### 2.2 Legal bridges, masks, and words

In the coprime positive core (IA-SP13-1.1), define

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
a_t:=U_{t+1}-U_t\in\{0,1\}.
\tag{IA-SP13-2.4}
```

A maximum-rooted legal bridge is

```math
L\in\mathbb Z_{\ge0}^u,
\qquad
L_0=0,
\qquad
L_{t+1}\le L_t+a_t.
\tag{IA-SP13-2.5}
```

Write $\operatorname{Legal}(a)$ for the finite set of bridges satisfying
(IA-SP13-2.5).

Put

```math
H:=\max_tL_t,
\qquad
g_t:=a_t+L_t-L_{t+1}\ge0,
\qquad
\delta(L):=|\{t:g_t>0\}|,
```

```math
w(L):=(1\,0^{g_0})\cdots(1\,0^{g_{u-1}}),
\qquad
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}}.
\tag{IA-SP13-2.6}
```

The masks are nested and reconstruct $L_t=\sum_{h=1}^He_t^{[h]}$.

### 2.3 Cyclic transfer and residuals

Define

```math
(\mathsf A\mathbf x)_t:=2^{a_t+1}x_{t+1}-3x_t.
\tag{IA-SP13-2.7}
```

Then

```math
|\det\mathsf A|=D,
\qquad
G:=\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z.
\tag{IA-SP13-2.8}
```

For $0\le h\le H$, put

```math
L_t^{[h]}:=\min(L_t,h),
\qquad
v_t^{[h]}:=2^{h-L_t^{[h]}},
```

```math
\mathbf m^{[h]}:=\operatorname{nint}(\mathsf A^{-1}\mathbf v^{[h]}),
\qquad
\mathbf q^{[h]}:=\mathsf A\mathbf m^{[h]}-\mathbf v^{[h]}.
\tag{IA-SP13-2.9}
```

Here $\operatorname{nint}$ is the coordinatewise nearest-integer map; ties do
not occur because the relevant denominators divide the odd integer $D$.
Brackets $[\,\cdot\,]$ below denote the class in $G$.

The mask obstruction is

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
:=
\left[
2^H\mathbf1-
\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
\right]\in G.
\tag{IA-SP13-2.10}
```

### 2.4 Ideals, semimodules, flat cores, and endpoint mass

Let

```math
\Gamma_{u,z}:=\langle u,z\rangle,
\qquad
P_{u,z}:=\mathbb Z_{\ge0}\setminus\Gamma_{u,z},
\tag{IA-SP13-2.11}
```

and let $J(P_{u,z})$ denote its order-ideal lattice. Identify legal bridges
with ideals $I(L)\in J(P_{u,z})$. Equivalently,
$I(L)=\mathbb Z_{\ge0}\setminus\Delta_L$ for a normalized
$\Gamma_{u,z}$-semimodule $\Delta_L$. Define

```math
C_L(Y)
:=1+(Y-1)\sum_{g\in I(L)}Y^g.
\tag{IA-SP13-2.12}
```

Let $\alpha$ be the inverse canonical Knight unit:

```math
\alpha^u=\frac12,
\qquad
\alpha^z=\frac23,
\qquad
\alpha^n=\frac13
\quad\text{in }\mathbb Z/D\mathbb Z.
\tag{IA-SP13-2.13}
```

For a Frobenius cell $\Phi(a,b)=au-bz\in P_{u,z}$, define

```math
s_+(\Phi(a,b)):=2^{u+a-b-3}3^{b-1}\in\mathbb Z_{>0},
\qquad
S_+(I):=\sum_{g\in I}s_+(g).
\tag{IA-SP13-2.14}
```

Extend $S_+$ additively to every finite cell subset, in particular to Hasse
components and exchange lobes. The mechanical numerator is
$\rho_{\mathrm{mech}}:=\rho(w(0))$, for the zero bridge $L=0$.

There is a unit $\kappa_D$ such that

```math
E_D(I):=1+\kappa_DS_+(I)
\quad\text{in }\mathbb Z/D\mathbb Z,
\qquad
\operatorname{Tgt}_{S_+}(D):=-\kappa_D^{-1},
\tag{IA-SP13-2.15}
```

and

```math
E_D(I)=0
\iff
S_+(I)\equiv\operatorname{Tgt}_{S_+}(D)\pmod D.
\tag{IA-SP13-2.16}
```

Write

```math
Z_M:=\{I\in J(P_{u,z}):E_M(I)=0\},
\qquad
\operatorname{Hit}_{u,z}(M)
:=|Z_M|
\qquad(M\mid D).
\tag{IA-SP13-2.16a}
```

Here $E_M$ is the reduction of (IA-SP13-2.15) modulo $M$.

The mechanical numerator satisfies

```math
\rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L)).
\tag{IA-SP13-2.17}
```

### 2.5 Canonical zeros and neutral deletions

Let

```math
\operatorname{CanZero}_{u,z}(D)
:=\{W:\ W\text{ is the canonical legal root and }D\mid\rho(W)\},
\tag{IA-SP13-2.18}
```

and write $I_W$ for its legal ideal. For $W\ne V$, define

```math
[x]_D\in\{0,1,\ldots,D-1\},
\qquad
[x]_D\equiv x\pmod D.
\tag{IA-SP13-2.18a}
```

Thus $[x]_D$ is the least nonnegative residue, whereas un-subscripted vector
brackets in Section 2.3 denote cokernel classes. Now define

```math
\operatorname{ExComp}(W\mid V)
:=
\pi_0\!\left(
\operatorname{Hasse}_{\mathrm{und}}(I_W\setminus I_V)
\right),
\tag{IA-SP13-2.19}
```

```math
\operatorname{ExSubMass}_D(W\mid V)
:=
\left\{
\left[\sum_{C\in\mathscr F}S_+(C)\right]_D:
\varnothing\ne\mathscr F\subseteq\operatorname{ExComp}(W\mid V)
\right\}.
\tag{IA-SP13-2.20}
```

Define the generated residue subgroup and its integer step by

```math
\operatorname{ExResGrp}_D(W\mid V)
:=
\left\langle
\{[S_+(C)]_D:C\in\operatorname{ExComp}(W\mid V)\}
\right\rangle,
```

```math
\operatorname{ExStep}_D(W\mid V)
:=
\frac{D}{|\operatorname{ExResGrp}_D(W\mid V)|}.
\tag{IA-SP13-2.21}
```

## 3. Viable Inherited Theorem Spine

### 3.1 Cyclic obstruction and legal lattice

$[\mathrm P]$ For a cyclic bidiagonal operator

```math
(C\mathbf x)_i=A_ix_{i+1}-B_ix_i,
\qquad
A:=\prod_iA_i\ne B:=\prod_iB_i,
```

```math
\operatorname{SNF}(C)=\operatorname{diag}(1,\ldots,1,|A-B|).
\tag{IA-SP13-3.1}
```

Thus every additive fixed-row modular invariant vanishing on the transfer
image factors through one cyclic class. A second linear coordinate is not an
independent fixed-row obstruction.

$[\mathrm P]$ The legal-profile, ideal, and semimodule models are bijective:

```math
\operatorname{Legal}(a)
\longleftrightarrow
J(P_{u,z})
\longleftrightarrow
\{\text{normalized }\Gamma_{u,z}\text{-semimodules}\}.
\tag{IA-SP13-3.2}
```

They form a finite distributive lattice, with

```math
|\operatorname{Legal}(a)|=\frac1n\binom nu,
\qquad
N_\delta(u,z)
=\frac1\delta
\binom{u-1}{\delta-1}
\binom{z-1}{\delta-1}.
\tag{IA-SP13-3.3}
```

### 3.2 Coarea, complexity, and cycle scale

$[\mathrm P]$ Let $t(r)$ be the unique phase with $[t(r)z]_u=r$, put

```math
L_r^{\mathrm K}:=L_{t(r)},
\qquad
J_h:=\{r:L_r^{\mathrm K}\ge h\},
```

```math
|\partial_zJ|
:=\sum_{r\bmod u}
|\mathbf1_J(r)-\mathbf1_J(r-z)|,
\qquad
\operatorname{rise}(L)
:=\sum_t\max(0,L_{t+1}-L_t).
\tag{IA-SP13-3.3a}
```

$[\mathrm P]$ Every nonzero legal bridge obeys

```math
\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)\le2z,
\qquad
H\le\operatorname{rise}(L)\le z.
\tag{IA-SP13-3.4}
```

$[\mathrm P]/[\mathrm I]$ Along hypothetical coprime positive cycles with
$u\to\infty$, the residue-ordered plateau count satisfies

```math
\operatorname{plat}_{\mathrm K}(L)
:=1+|\{1\le r<u:L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\}|,
```

```math
\operatorname{plat}_{\mathrm K}(L)
\ge
(\sqrt{\log_2 3}-o(1))\sqrt u.
\tag{IA-SP13-3.5}
```

$[\mathrm I]/[\mathrm P]$ Every hypothetical nontrivial positive integer
cycle in least parity period obeys

```math
u>1.375\times10^{11},
\qquad
n>2.179\times10^{11},
\qquad
\delta(L)\ge41.
\tag{IA-SP13-3.6}
```

In the coprime bridge domain,

letting $b_{\min}(I)$ denote the number of global minimal gaps of a nonempty
ideal,

```math
\sigma(L):=|\{t:L_t>0\}|\ge1867,
\qquad
b_{\min}(I(L))\ge934.
\tag{IA-SP13-3.7}
```

$[\mathrm P]/[\mathrm{CAP}]$ Every legal singleton bridge is excluded on
every positive row:

```math
L=e_p\text{ legal}\Longrightarrow D\nmid\rho(w(L)).
\tag{IA-SP13-3.8}
```

### 3.3 Sign and noncoprime firewalls

$[\mathrm P]$ In the coprime signed domain, let
$\gamma\in(\mathbb Z/Q\mathbb Z)^\times$ be the canonical Knight unit
characterized by

```math
\gamma^u\equiv2,
\qquad
\gamma^n\equiv3
\pmod Q.
\tag{IA-SP13-3.9}
```

The canonical signed descent-boundary test and signed descent-core test both
vanish exactly when the defined flat core satisfies
$C_L(\gamma^{-1})\equiv0\pmod Q$. Thus those constructions supply no second
signed obstruction.

No primitive coprime signed descent circuit of rank three exists. Positive
mass and neutral-filter inequalities may not be imported into $D<0$.

$[\mathrm P]$ If $d:=\gcd(n,u)>1$, $n=dn_0$, and $u=du_0$, faithful closure
lives in the full-$D$ torsion sheet. Reduced-row vanishing modulo
$2^{n_0}-3^{u_0}$ is necessary but not sufficient. Sheet-period invariance
is exactly proper-power reduction; a least-period survivor requires genuinely
new cofactor decoding. This full-sheet problem remains open.

### 3.4 Common zero-fiber theorem

$[\mathrm P]$ The weighted masks satisfy

```math
\mathbf v^{[H]}
=2^H\mathbf1-
\sum_{h=1}^H2^{H-h}\mathbf e^{[h]},
\qquad
[\mathbf q^{[h]}]
=[\mathbf e^{[h]}]+2[\mathbf q^{[h-1]}].
\tag{IA-SP13-3.10}
```

Therefore

```math
\boxed{
D\mid\rho(w(L))
\iff C_L(\alpha)=0
\iff\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0
\iff\mathbf q^{[H]}=\mathbf0.}
\tag{IA-SP13-3.11}
```

The exact character identity

```math
\#\operatorname{Obs}_{\mathrm{mask}}^{-1}(0)
=\frac1D\sum_{\chi\in\widehat G}
\sum_{\mathbf e^\bullet}
\chi(\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet))
\tag{IA-SP13-3.12}
```

is a dual expression for the same zero fiber, not an estimate.

### 3.5 Retained actual-orbit backbone

$[\mathrm P]/[\mathrm I]$ Every hypothetical nontrivial positive cycle has
at least $92$ local minima. Its exact odd-state product is (IA-SP13-5.1a).

$[\mathrm P]$ Let a proper coefficient first hit have $K$ odd steps and

```math
N:=\lceil K\lambda_3\rceil,
\qquad
\varepsilon_{N,K}:=N-K\lambda_3,
\qquad
D_K:=2^N-3^K.
```

For its word $w$, let $\operatorname{Lift}_K(w)$ be the least positive
representative of $3^{-K}\rho(w)$ modulo $D_K$, and put

```math
x_{\max}^{\mathrm{FH}}(w)
:=
\frac{\rho(w)-2^N\operatorname{Lift}_K(w)}{D_K}.
```

Every positive integral solution of $T_w(x)=x+e$ is uniquely

```math
e_q=\operatorname{Lift}_K(w)+qD_K,
\qquad
x_q=x_{\max}^{\mathrm{FH}}(w)-q2^N,
\tag{IA-SP13-3.13}
```

with $0\le q\le\lfloor(x_{\max}^{\mathrm{FH}}-1)/2^N\rfloor$. Thus
$x_{\max}^{\mathrm{FH}}\le0$ excludes the entire cylinder.

For a proper completed first hit, define

```math
\mathcal M_K
:=\frac13\sum_{t=0}^{K-1}2^{-\{t\lambda_3\}},
\qquad
\Delta_K^{\mathrm{mech}}(w)
:=\mathcal M_K-\frac{\rho(w)}{3^K},
```

```math
\mathcal B_{K;n,u}
:=
\mathcal M_K
\frac{2^{\varepsilon_{n,u}-\varepsilon_{N,K}}-1}
{2^{\varepsilon_{n,u}}-1}.
```

Then

```math
0<\varepsilon_{N,K}<\varepsilon_{n,u},
\qquad
\operatorname{Lift}_K(w)\le e\le\mathcal B_{K;n,u},
\tag{IA-SP13-3.14}
```

and the exact budget is

```math
\Delta_K^{\mathrm{mech}}(w)
+(2^{\varepsilon_{N,K}}-1)x
+2^{\varepsilon_{N,K}}e
=\mathcal M_K.
\tag{IA-SP13-3.15}
```

Under the verified lower basin, every proper first hit obeys

```math
0<\frac NK-\lambda_3
<1.604202733164594\times10^{-22},
\qquad
K\ge72{,}057{,}431{,}991.
\tag{IA-SP13-3.16}
```

This proper-first-hit estimate is stronger and differently scoped than the
full-cycle row bound (IA-SP13-5.2). If $K=u$, the complementary return is
all-even and

```math
e_{\mathrm{FH}}
=(2^{n-\lceil u\lambda_3\rceil}-1)x_{\min}.
\tag{IA-SP13-3.17}
```

$[\mathrm P]/[\mathrm N]$ Coefficient-ballot prefixes admit exact root
progressions and strict upper-record completions. Their natural cylinder
pressure decays at exponential rate $2^{-R}$, while fixed- or sublinear-depth
hierarchies are exponentially negligible. These density statements do not
control the maximum gap of the actual residue union. The developed combination
of raw profile optimization, independent matching, sublinear root windows,
and scalar delay metrics is therefore insufficient; profile-independent
maximum-gap control and full proper-first-hit modular anti-concentration
remain open.

## 4. Endpoint And Tractability Layer

### 4.1 Canonical section and positive-mass lift

$[\mathrm P]$ Every length-$n$, weight-$u$ necklace is primitive and has one
canonical legal root. If rotation after $j$ bits crosses $k_j$ one-bits,

```math
\rho(w^{(j)})\equiv3^{k_j}2^{-j}\rho(w)\pmod D.
\tag{IA-SP13-4.1}
```

Hence rooted zero counts are $n$ times canonical legal zero counts.

$[\mathrm P]$ The map $I\mapsto S_+(I)$ is injective over $\mathbb Z$ on a
fixed row. For legal ideals $I,J$,

```math
E_D(I)=E_D(J)
\iff
S_+(I)-S_+(J)\in D\mathbb Z.
\tag{IA-SP13-4.2}
```

If $I\ne J$, the integer wrap is nonzero and unique.

### 4.2 Interval components and target lobes

$[\mathrm P]$ For $K\subseteq U$ in a finite ideal lattice, connected
components of the induced Hasse graph on $U\setminus K$ independently choose
every intermediate ideal. Endpoint collisions therefore decompose into
signed zero-sums of connected skew components.

For target ideals $I,J$ modulo $M\mid D$,

```math
I\cap J\in Z_M
\iff
I\cup J\in Z_M,
\tag{IA-SP13-4.3}
```

and either condition holds exactly when both exchange-lobe masses vanish
modulo $M$.

### 4.3 Anchored polynomial and fixed-ray capacity

$[\mathrm P]$ For nonempty legal $I$, define

```math
A_I(Y):=Y^n\sum_{g\in I}Y^g-\sum_{j=0}^{z-1}Y^j.
\tag{IA-SP13-4.4}
```

Then $E_D(I)=0$ iff $A_I(\alpha)=0\pmod D$. Fix
$a,b\in\mathbb Z_{>0}$ and a positive coprime Bézout-ray family
$(U_j,Z_j)$ satisfying

```math
aU_j-bZ_j=1,
\qquad
\lambda_3-1<\frac ab<1,
\qquad
D_j:=2^{U_j+Z_j}-3^{U_j}>1.
```

Put

```math
\vartheta:=\frac{3^b}{2^{a+b}}\in(0,1).
\tag{IA-SP13-4.5}
```

For every nonzero signed polynomial $P(Y)=Y^{r_0}Q(Y)$ with occupied span
$\ell$ and coefficients in $\{-1,0,1\}$, put

```math
\operatorname{RayInt}_{a,b}(P)
:=2^{(a+b)\ell}Q(\vartheta)\in\mathbb Z.
\tag{IA-SP13-4.5a}
```

Then

```math
0<|\operatorname{RayInt}_{a,b}(P)|
<\frac{2^{(a+b)\ell}}{1-\vartheta},
\tag{IA-SP13-4.6}
```

and $P(\alpha)=0\pmod D$ forces

```math
\ell>
\frac{\log_2(D(1-\vartheta))}{a+b}.
\tag{IA-SP13-4.7}
```

Thus every fixed flat core eventually fails on the ray, and every moving core
of degree $o(U)$ is eventually nonzero. Row-scale moving cores remain open.

### 4.4 Macroscopic neutrality and entropy threshold

$[\mathrm P]$ After factoring minimum dyadic and ternary powers from a finite
signed cell configuration $\xi$, neutrality modulo $M\mid D$ is equivalent
to divisibility of a translation-invariant primitive mass. Every non-alias
neutral configuration satisfies

```math
\operatorname{span}_{a-b}(\xi)
:=\max_{\xi_{a,b}\ne0}(a-b)-\min_{\xi_{a,b}\ne0}(a-b),
\qquad
\operatorname{span}_b(\xi)
:=\max_{\xi_{a,b}\ne0}b-\min_{\xi_{a,b}\ne0}b.
\tag{IA-SP13-4.7a}
```

```math
\log_2M
\le
\log_2\|\xi\|_1
+\operatorname{span}_{a-b}(\xi)
+\lambda_3\operatorname{span}_b(\xi).
\tag{IA-SP13-4.8}
```

A connected neutral $s$-cell set therefore has

```math
s\ge
\frac{\log_2M}{1+\lambda_3}
-O(\log\log M).
\tag{IA-SP13-4.9}
```

$[\mathrm P]$ Put

```math
H_2(p):=-p\log_2p-(1-p)\log_2(1-p),
\qquad
c_*:=1-H_2(1/\lambda_3)=0.0500444728116696\ldots.
```

Along near-critical rows with $D=2^{n-o(n)}$, any bound

```math
\operatorname{Hit}_{u,z}(D)
\le
2^{\eta n+o(n)}\frac{1}{D}\frac1n\binom nu,
\qquad \eta<c_*,
\tag{IA-SP13-4.10}
```

forces eventual zero avoidance. This states the required strength; no such
full-$D$ bound is proved.

### 4.5 Fixed-modulus return boundary

$[\mathrm P]$ For each fixed $M>1$ coprime to $6$, the two affine branch
permutations on $\mathbb Z/M\mathbb Z$ have permutation matrices
$\mathsf T_0^{(M)},\mathsf T_1^{(M)}$. With

```math
N_{\rho,M}^{\mathrm{root}}(r)
:=\#\{w\in\{0,1\}^n:|w|_1=u,\ \rho(w)\equiv r\pmod M\},
```

the exact coefficient formula

```math
N_{\rho,M}^{\mathrm{root}}(r)
=
[y^u]
(\mathsf T_0^{(M)}+y\mathsf T_1^{(M)})^n_{0,\,2^{-n}r}.
\tag{IA-SP13-4.11}
```

Uniformly when $u/n$ stays in a fixed compact subinterval of $(0,1)$,

```math
N_{\rho,M}^{\mathrm{root}}(r)
=\frac1M\binom nu
+O_M\!\left(\binom nu e^{-c_Mn}\right).
\tag{IA-SP13-4.12}
```

If $M\mid D$, then

```math
N_{\rho,M}^{\mathrm{root}}(0)
=n\operatorname{Hit}_{u,z}(M).
\tag{IA-SP13-4.13}
```

The constants are not uniform as $M$ grows to $D$.

$[\mathrm P]$ For $0<p<1$, normalize the two branch permutations as
$P_p=(1-p)U+pV$ on $\ell^2(\mathbb Z/M\mathbb Z)$. On the mean-zero
subspace,

```math
\boxed{
\|P_p\|_{\mathbf1^\perp}=1,
\qquad
\|P_p^2\|_{\mathbf1^\perp}<1.}
\tag{IA-SP13-4.14}
```

Indeed, $U^{-1}V$ is induced by $x\mapsto3x+1$ and has nonconstant
orbit-fixed vectors. After conjugation, the two relative permutations are
$x\mapsto3x+1$ and $x\mapsto3x+2$; their quotient is unit translation, so
their common fixed space consists only of constants. Thus the conventional
one-step second-singular-value gap is identically zero, while the two-step
hypocoercive gap

```math
\gamma_2(M,p):=1-\|P_p^2\|_{\mathbf1^\perp}
\tag{IA-SP13-4.15}
```

is positive for each fixed $M$. No lower bound as $M\to\infty$ or
fixed-weight consequence is proved.

## 5. Displayed-Row Affine And Neutral-Filter Layer

### 5.1 Row arithmetic without a state-size import

For the displayed first-surviving strict upper-record row,

```math
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305).
\tag{IA-SP13-5.1}
```

The strict-record fact and the exact row values are unconditional continued-
fraction arithmetic. The previously developed verified-basin route also
places a hypothetical cycle state below $2^{75}$, but that numerical state
window is not used below.

For a hypothetical nontrivial positive cycle with odd-state set $\mathcal O$,
the exact product is

```math
\frac{2^n}{3^u}
=\prod_{x\in\mathcal O}
\left(1+\frac1{3x}\right).
\tag{IA-SP13-5.1a}
```

The verified lower basin $x\ge2^{71}$ then gives the row-separation bound

```math
0<\bar\varepsilon_{n,u}
:=\frac nu-\lambda_3
<\log_2\!\left(1+(3\cdot2^{71})^{-1}\right)
<2.036684\times10^{-22}.
\tag{IA-SP13-5.2}
```

This full-cycle bound must not be confused with the stronger proper-first-hit
bound. For $u<4.9099\times10^{21}$ it places $\varepsilon_{n,u}$ in $(0,1)$,
so $n=\lceil u\lambda_3\rceil$. The separate $z=u-1$ exclusion is
unconditional but lies outside this verified-basin corridor.

### 5.2 Correct actual-filter collision

Let a nonempty proper full-$D$ neutral upper filter $F$ of a legal ideal have
ordered irredundant minimal generators
$c_i=\Phi(a_i,b_i)=a_i u-b_i z\in P_{u,z}$ in Frobenius coordinates,
contacts $t_i:=u-b_i$, and $k$ generators. Put

```math
\mathfrak p_t(L):=U_t-L_t,
\qquad
j_t:=t+\mathfrak p_t(L),
```

```math
\operatorname{cap}_F(t):=\max\bigl(\{a_i:t_i\le t\}\cup\{0\}\bigr),
\qquad
t_{\mathrm{last}}(F)
:=\max\{t:\mathfrak p_t(L)<\operatorname{cap}_F(t)\}.
\tag{IA-SP13-5.2c}
```

Thus the affected phases are exactly those where the actual cap exceeds the
parent complement profile. Also put

```math
q_i:=
\max\{t_i\le t<t_{i+1}:\mathfrak p_t(L)<a_i\}
\quad(i<k),
\qquad
q_k:=t_{\mathrm{last}}(F),
```

```math
\begin{aligned}
\operatorname{len}_i&:=q_i-t_i+1,
&\ell&:=j_{t_1},\\
r&:=u-1-q_k,
&\operatorname{disp}_i&:=j_{t_i}-\ell,\\
\operatorname{tail}_i&:=q_k-q_i,
&\delta_i&:=a_i-\mathfrak p_{t_i}(L),\\
\operatorname{inc}_{i,v}
&:=\mathfrak p_{t_i+v}(L)-\mathfrak p_{t_i}(L),
\end{aligned}
```

```math
\mathcal P_i
:=
\sum_{v=0}^{\operatorname{len}_i-1}
2^v
(2^{\delta_i}-2^{\operatorname{inc}_{i,v}})
3^{\operatorname{len}_i-1-v}.
\tag{IA-SP13-5.2a}
```

The ambient-staircase mass formula is not valid for a truncated filter.
Using the actual cap $\operatorname{cap}_F(t)$ gives an exact positive
collision. If $S_+(F)=mD$, remove the top dyadic and bottom ternary edge
divisor by setting

```math
\mu
:=
\frac{m}
{2^{\ell-2}3^{u-1-q_k}}.
\tag{IA-SP13-5.2b}
```

Then

```math
\boxed{
\mu D
=\sum_{i=1}^k
2^{\operatorname{disp}_i}
3^{\operatorname{tail}_i}
\mathcal P_i,}
\tag{IA-SP13-5.3}
```

where $\mu$ and every primitive block $\mathcal P_i$ are positive odd
integers, with

```math
0=\operatorname{disp}_1<\cdots<\operatorname{disp}_k<n,
\qquad
u>\operatorname{tail}_1>\cdots>\operatorname{tail}_k=0.
\tag{IA-SP13-5.3a}
```

### 5.3 Affine rigidity and run barrier

$[\mathrm P]$ If

```math
D>2^z-1,
\qquad
D^2>
2^z
(3^{\lfloor u/2\rfloor}-2^{\lfloor u/2\rfloor})
(3^{\lceil u/2\rceil}-2^{\lceil u/2\rceil}),
\tag{IA-SP13-5.4}
```

then a length-$n$, weight-$u$ affine-identity word has no nonempty proper
affine-identity prefix or cyclic factor. Under
$\log_2D+\log_3D\ge n$, no proper factor even has identity multiplier.

$[\mathrm P]$ On the displayed row, every affine-identity word has maximal
cyclic factor complexity at all lengths $z+24\le\ell\le n$. In particular,
its longest cyclic run of ones is at most

```math
\operatorname{RunCap}_1=50{,}759{,}329{,}944.
\tag{IA-SP13-5.5}
```

If $F$ is removed from a decoded full-zero parent and yields a decoded legal
child, the last cap forces $u-r-t_k$ consecutive ones in the child. Hence

```math
t_k+r\ge u-z-24=57{,}079{,}295{,}983.
\tag{IA-SP13-5.6}
```

### 5.4 Low-rank exclusion

$[\mathrm P]$ Summation by parts in the first primitive block gives a
truncation-safe head contraction. For one or two generators it bounds the
last contact far below (IA-SP13-5.6), excluding both branches. For three
generators, the middle-to-final separation is macroscopic; the terminal
congruence from (IA-SP13-5.3) admits two strict no-wrap bounds and becomes an
impossible equality between an odd and an even positive integer.

Therefore

```math
\boxed{
F\ne\varnothing,
\quad
F\text{ full-}D\text{ neutral},
\quad
I_{\mathrm{child}}=I_{\mathrm{parent}}\setminus F,
\quad
I_{\mathrm{parent}},I_{\mathrm{child}}\text{ decoded full-zero}
\Longrightarrow
k(F)\ge4.}
\tag{IA-SP13-5.7}
```

This is the earlier low-rank theorem, retained because its primitive-block
mechanism is imported by the rank-free refinement below.

### 5.5 Rank-free mechanical entrance and all-rank exclusion

Put

```math
\varepsilon:=n-u\lambda_3,
\qquad
\Lambda:=2^\varepsilon=\frac{2^n}{3^u},
```

```math
\rho_{\mathrm{mech}}
:=\sum_{t=0}^{u-1}2^{\lfloor tn/u\rfloor}3^{u-1-t},
\qquad
R_{\mathrm{mech}}:=\frac{\rho_{\mathrm{mech}}}{3^{u-1}},
\qquad
X_{\mathrm{mech}}:=\frac{\rho_{\mathrm{mech}}}{D}.
\tag{IA-SP13-5.8}
```

$[\mathrm P]$ Coprimality permutes the fractional parts in the mechanical
sum and gives

```math
R_{\mathrm{mech}}
<\frac{\Lambda}{2(1-2^{-1/u})},
\qquad
X_{\mathrm{mech}}
<\frac{\Lambda}{6(\Lambda-1)(1-2^{-1/u})}.
\tag{IA-SP13-5.9}
```

Every decoded positive full-$D$ zero state obeys $0<x\le X_{\mathrm{mech}}$.
If $I_V=I_W\setminus F$ is a supplied proper decoded containment, then

```math
x_W:=\frac{\rho(W)}D,
\qquad
x_V:=\frac{\rho(V)}D,
```

```math
\boxed{
x_V-x_W=4m=\mu2^\ell3^r<X_{\mathrm{mech}},
\qquad
\ell+\lambda_3r<\log_2X_{\mathrm{mech}},
\qquad
t_1\le\ell.}
\tag{IA-SP13-5.10}
```

The exact first primitive block further gives

```math
\boxed{
a_1<1+\log_2R_{\mathrm{mech}}+(\lambda_3-1)t_1.}
\tag{IA-SP13-5.11}
```

On the displayed row, directed interval arithmetic certifies

```math
\log_2R_{\mathrm{mech}}<36.530,
\qquad
\log_2X_{\mathrm{mech}}<74.963,
```

and hence

```math
\boxed{
\operatorname{lcp}(W,V)=\ell\le74,
\quad r\le46,
\quad t_1\le74,
\quad a_1,\delta_1\le80.}
\tag{IA-SP13-5.12}
```

Because the generators in §5.2 are explicitly the Frobenius cells
$\Phi(a_i,b_i)$ and $b_1=u-t_1$, gap positivity requires

```math
a_1>z-\frac{t_1z}{u}>z-74
=80{,}448{,}749{,}231,
```

contradicting $a_1\le80$. Therefore the displayed row has no decoded
positive full-$D$ neutral containment at any rank.

$[\mathrm P]$ More generally, any such containment requires

```math
\frac{z-1-\log_2R_{\mathrm{mech}}}
{z/u+\lambda_3-1}
<t_1<\log_2X_{\mathrm{mech}}.
\tag{IA-SP13-5.13}
```

Along families with $0<\varepsilon<1$ and $u\to\infty$, this forces

```math
D\le2^{n-u/2+O(\log u)}.
\tag{IA-SP13-5.14}
```

Thus decoded containment is absent throughout the
$D=2^{n-o(n)}$ regime in this scope. This does not prove zero avoidance.

## 6. Wrap-Chain Structure And Canonical-Containment Boundary

### 6.1 Positive wrap-quotient chain

$[\mathrm P]$ Extend the block coordinates by

```math
\operatorname{tail}_0:=u,
\qquad
\operatorname{disp}_{k+1}:=n.
```

For $1\le i\le k$, define

```math
\operatorname{mass}^{\mathrm{suf}}_i
:=
\sum_{i'=i}^k
2^{\operatorname{disp}_{i'}-\operatorname{disp}_i}
3^{\operatorname{tail}_{i'}}\mathcal P_{i'},
```

```math
\operatorname{quo}^{\mathrm{wrap}}_i
:=
\frac{
\mu2^{n-\operatorname{disp}_i}
-\operatorname{mass}^{\mathrm{suf}}_i
}{3^{\operatorname{tail}_{i-1}}},
\qquad
\operatorname{quo}^{\mathrm{wrap}}_{k+1}:=\mu,
```

```math
\operatorname{span}^{\mathrm{wrap}}_i
:=\operatorname{tail}_{i-1}-\operatorname{tail}_i,
\qquad
\operatorname{gain}^{\mathrm{wrap}}_i
:=
\frac{\mathcal P_i}
{3^{\operatorname{span}^{\mathrm{wrap}}_i}
\operatorname{quo}^{\mathrm{wrap}}_i}.
\tag{IA-SP13-6.0}
```

Every suffix mass and wrap quotient is a positive odd integer,
$\operatorname{quo}^{\mathrm{wrap}}_1
=\operatorname{quo}^{\mathrm{wrap}}_{k+1}=\mu$, and

```math
2^{\operatorname{disp}_{i+1}-\operatorname{disp}_i}
\operatorname{quo}^{\mathrm{wrap}}_{i+1}
=\mathcal P_i
+3^{\operatorname{span}^{\mathrm{wrap}}_i}
\operatorname{quo}^{\mathrm{wrap}}_i.
\tag{IA-SP13-6.0a}
```

The local equations telescope, and the normalized gains satisfy

```math
\prod_{i=1}^k(1+\operatorname{gain}^{\mathrm{wrap}}_i)
=\Lambda_{n,u},
\qquad
\sum_i\operatorname{gain}^{\mathrm{wrap}}_i
<\Lambda_{n,u}-1.
\tag{IA-SP13-6.1}
```

At an internal cut $i$, the quotient lies in an explicit open corridor of
absolute width

```math
\frac{\mu D}
{2^{\operatorname{disp}_i}3^{\operatorname{tail}_{i-1}}}.
\tag{IA-SP13-6.2}
```

When $0<\varepsilon_{n,u}<1$, the associated integer contact coordinate is
uniquely pinned.

### 6.2 Strict-record order

$[\mathrm P]$ On a strict upper-record row, for every proper chain segment
$i_0<i_1$, put

```math
\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}
:=\operatorname{disp}_{i_1}-\operatorname{disp}_{i_0},
\qquad
\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}
:=\sum_{i=i_0}^{i_1-1}
\operatorname{span}^{\mathrm{wrap}}_i.
\tag{IA-SP13-6.2a}
```

Then

```math
\operatorname{quo}^{\mathrm{wrap}}_{i_1}
>
\operatorname{quo}^{\mathrm{wrap}}_{i_0}
\iff
\frac{\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}}
{\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}}
<\lambda_3,
\tag{IA-SP13-6.3}
```

with both inequalities reversed simultaneously. At $k=4$, the endpoint
multiplier and three internal quotients are pairwise distinct positive odd
integers, and the cyclic quotient sequence has at least one rise and one
fall. Relative order alone supplies no absolute bound.

### 6.3 Canonical-root containment firewall

$[\mathrm P]$ Every primitive zero necklace has $n$ rooted zero rotations
but one canonical legal zero ideal. For canonical zeros $W,V$, define

```math
\operatorname{bal}_{W,V}(N)
:=\sum_{j=0}^{N-1}(W_j-V_j).
```

Then

```math
I_V\subsetneq I_W
\iff
W\ne V
\text{ and }
\operatorname{bal}_{W,V}(N)\ge0
\quad(0\le N\le n).
\tag{IA-SP13-6.4}
```

Neutral deletions of $I_W$ are in bijection with distinct canonical zero
ideals strictly below it. The cycle lemma may produce a comparable simultaneous
rotation, but a nonzero shift is canonical for neither necklace.

On the displayed row, §5.5 excludes every such containment. Therefore

```math
\boxed{
W,V\in\operatorname{CanZero}_{u,z}(D),
\quad W\ne V
\quad\Longrightarrow\quad
I_W\not\subset I_V\text{ and }I_V\not\subset I_W.}
\tag{IA-SP13-6.5}
```

This antichain statement permits zero, one, or multiple incomparable
canonical zeros.

### 6.4 Exchange-component zero-sum and dissociation

$[\mathrm P]$ For ordered distinct canonical zeros,

```math
\boxed{
\exists\ I_V\subsetneq I_W
\iff
\exists\ W\ne V:
0\in\operatorname{ExSubMass}_D(W\mid V).}
\tag{IA-SP13-6.6}
```

Thus the canonical zero ideals form an antichain exactly when every ordered
one-sided exchange-component residue sequence is zero-sum-free.

$[\mathrm P]$ For any two legal ideals, the positive integer masses of the
induced Hasse components of their symmetric difference are dissociated:
distinct component subfamilies have distinct integer sums. Consequently,

```math
\sum_{C\in\mathscr F}S_+(C)
\ge2^{|\mathscr F|}-1.
\tag{IA-SP13-6.7}
```

Every exchange lobe inherits this exponential floor. Under one-sided
zero-sum-freeness, subgroup-step normalization gives the sharper compression

```math
2^{|\operatorname{ExComp}(W\mid V)|}
\le
1+
\frac{S_+(I_W\setminus I_V)}
{\operatorname{ExStep}_D(W\mid V)}
-\left\lfloor
\frac{S_+(I_W\setminus I_V)}D
\right\rfloor.
\tag{IA-SP13-6.8}
```

No independent upper bound on the actual lobe mass is known in the broader
fixed-row pair problem. On the displayed row, §5.5 already rules out the
one-sided zero-sum associated with decoded containment.

## 7. Exact Open Interfaces

### 7.1 Positive coprime zero exclusion

$[\mathrm O]$ In any of the equivalent legal models, the inherited positive
coprime cycle-exclusion target is

```math
\boxed{
\{L\ne0:
L\text{ legal},\ w(L)\text{ primitive},\ D\mid\rho(w(L))\}
=\varnothing.}
\tag{IA-SP13-O2}
```

This is the nonzero-mask-chain formulation of the target.

### 7.2 Full-determinant endpoint control

$[\mathrm O]$ Upgrade fixed-$M$ return mixing or the anchored ray integer to
a pointwise estimate at $M=D$ strong enough for (IA-SP13-4.10), or otherwise
exclude the distinguished zero fiber by an arrangement-sensitive invariant.

### 7.3 Isolated-zero and direct-exclusion boundary

$[\mathrm O]$ The all-rank containment exclusion does not rule out a single
canonical zero, or several pairwise incomparable canonical zeros. Direct
full-$D$ target avoidance, a zero-specific maximum-fiber bound, or
row-scale anchored-polynomial compression is still required.

### 7.4 Containment and exchange mass beyond the displayed branch

$[\mathrm P]$ In the broader positive coprime domain, any neutral descent
requires all three steps

```math
\text{second canonical zero}
\Longrightarrow
\text{canonical ballot containment}
\Longrightarrow
0\in\operatorname{ExSubMass}_D(W\mid V).
\tag{IA-SP13-O3}
```

Neither implication is forced in general. On the displayed row, §5.5 proves
that the final two stages cannot occur. An exchange-lobe upper bound remains
a possible broader-domain mechanism, not a displayed-row debt.

$[\mathrm C]$ A compact equivalent closure architecture remains valid. Call
a decoded full-zero ideal **no-wrap** when every proper upper filter has mass
below $D$, and **exposed** otherwise. Assume

```math
\begin{aligned}
\mathrm{ER}:&\quad
\text{no decoded no-wrap legal ideal represents a nontrivial cycle},\\
\mathrm{MCC}:&\quad
\text{every decoded exposed cycle ideal is directly excluded, or has a}
\\[-1mm]
&\qquad\text{proper upper filter }F\text{ with }S_+(F)=rD.
\end{aligned}
\tag{IA-SP13-O4}
```

Then no nontrivial positive cycle exists: a minimal cycle is excluded by ER,
excluded directly by MCC, or descends to a lower decoded full-zero rung. ER
and MCC are both open. On the displayed row the descent alternative is
absent by §5.5, so any valid MCC conclusion there must be direct exclusion.
Exposure alone gives only a first-crossing mass $D+e$, not the divisibility
required by MCC.

### 7.5 Signed and noncoprime closure

$[\mathrm O]$ General signed all-rank exclusion and noncoprime full-sheet
closure remain separate. Positive-mass and decoded-filter results cannot be
transferred across either firewall without a new theorem.

## 8. Closed, Superseded, And Insufficient Routes

$[\mathrm N]$ **Fixed-row additive proliferation.** Every additive modular
invariant vanishing on the transfer image factors through the single cyclic
cokernel class.

$[\mathrm N]$ **Canonical reconstruction.** Masks, tower residuals, local
adic lifts, proper windows, and parent gauges reconstruct or re-express the
same obstruction and do not supply an independent coercive condition. More
precisely: the nearest-integer residual section represents every cokernel
class; multiplication by $2^h$ preserves additive order because $D$ is odd;
all proper windows at one root reduce one global holonomy; the proposed
collision carry has even entrance parity where a genuine parent amplitude is
odd; one-level parent integrality is equivalent to the original repayment;
and the parent system has compatible $2$-adic and $3$-adic solutions to every
finite depth.

$[\mathrm N]$ **Legacy cap-tower first-return program.** Exact cap deletion,
top-peel signs, digit walls, class rotation, rerooting, exchange holonomy,
prefix decoders, standard-run gates, coarea slack, and sparse-defect
recurrences remain valid local or subclass restrictions. Their developed
closure roles stop for four separate reasons: reconstruction supplies no new
cokernel coordinate; raw cap-class collision need not be a neutral
containment; the strongest run/window consequences retain cycle-, state-, or
branch-dependent hypotheses; and proper-quotient minimal atoms are unbounded.
The relaxed terminal-crossing countermodel also shows that free-concatenation
arc data are noncoercive, while its companion clumped-tile exclusion applies
only to that declared relaxed family. These facts do not invalidate the live
legal-lattice theorem or the corrected actual-filter theory.

$[\mathrm N]$ **Developed Fourier and charging architectures.** Sparse legal
support forces total-variation distance at least
$1-|\operatorname{Legal}(a)|/D$ from uniform and forces aggregate nontrivial
Fourier energy; it does not control the target character. Canonical Boolean
cubes have exact local product-cosine cancellation but exponentially large
mean overlap in the complete cover. Finally, the exact coarea identity gives

```math
B(L):=\sum_{h=1}^{H}|\partial_zJ_h|,
\qquad
X\subseteq\{1,\ldots,H\},
```

```math
B(L)=2\operatorname{rise}(L)\ge2H,
\qquad
|X|-B(L)\le-H
\tag{IA-SP13-N1}
```

for any activity set with at most one event per height. Uniform mixing,
absolute aggregation over the complete cube cover, and one-event-per-level
charging are therefore closed only at these displayed scopes.

$[\mathrm N]$ **Unanchored endpoint statistics.** Collision moments,
entropy, Fourier magnitudes, support size, and unit-gauge orbits do not label
the distinguished zero fiber.

$[\mathrm N]$ **Endpoint elimination algebra.** Irreducibility of the
endpoint polynomial does not imply nonvanishing at the distinguished root.
The proposed norm lower bound is defeated by maximal legal ideals; the
natural interval-kernel generators need not be legal; and Apéry/resultant
relations admit off-diagonal cancellations without producing a diagonal
target zero or a comparable legal ideal. These statements close those exact
elimination shortcuts, not all arrangement-sensitive algebraic methods.

$[\mathrm N]$ **Small-modulus extrapolation.** Small divisors are saturated;
their target fibers contain both Boolean sublattices and meet/join failures.
Fixed-$M$ equidistribution has no proved uniform extension to $M=D$.

$[\mathrm N]$ **Positive-mass refinement.** Exact connected refinements can
preserve total positive mass while changing support and component count.
Neither statistic is a canonical endpoint coordinate without the actual
component geometry.

$[\mathrm N]$ **Fixed-core cross-row transport.** A fixed legal core has an
exact rational evaluation along a fixed Bézout ray, but bounded fixed cores
have insufficient capacity and moving cores escape the estimate. Cross-row
transport therefore does not by itself give the required pointwise
full-$D$ bound.

$[\mathrm N]$ **Ambient principal filters.** The ambient staircase or
principal-rectangle mass cannot replace the actual truncated filter relative
to a legal ideal. This invalidates the original multiscale neutral-filter
identity.

$[\mathrm N]$ **Local root-word screens.** Backward-block injectivity,
low-height run/coarea floors, and first-surviving-row estimates are valid
local restrictions but do not control the conditioned global primitive legal
language. They cannot substitute for the actual-cap or canonical-containment
interfaces.

$[\mathrm N]$ **Exposure, envelope flux, and pseudo-orbit drift.** A minimal
first-crossing filter with at least two bottom generators has
$S_+(F)=D+e$ with $0<e<D/(b-1)$; this does not force $e=0$. Likewise a
response-selected envelope descends only conditionally on an unproved
divisibility of its crossing flux. If deletion removes mass $mD+e$ with
$0\le e<D$, the formal child satisfies exactly

```math
\rho(w(M))=D(x+4m)+4e,
\qquad
T_{w(M)}(x+4m)=x+4m+\frac{4e}{2^n}.
\tag{IA-SP13-N2}
```

Thus $e=0$ is exactly periodic; a small positive defect is not a descent or
an iteration theorem. Multiplication by the endpoint unit permutes the
nonzero defect residues rather than concentrating them at zero.

$[\mathrm N]$ **State-window dependence.** The earlier principal and
two-generator restrictions derived from the verified basin and
$x\lesssim2^{75}$ are superseded, in the decoded full-zero cycle-facing
scope, by the analytic state-free rank floor (IA-SP13-5.7).

$[\mathrm P]/[\mathrm{CAP}]$ The exact $r=22$ and $r=21$ two-generator
certificates remain valid in their stated broader neutral-filter domains but
are not needed by the live decoded full-zero $k\le2$ closure. Their schedules,
tuple tables, and edge-by-edge campaign are omitted.

$[\mathrm P]/[\mathrm{CAP}]$ The coprime ground-rung bounds and the stronger
noncoprime ground-rung/two-sheet bounds remain valid subclass restrictions.
They do not apply to an arbitrary cycle without ER/MCC or another legal
descent/completion theorem, and their numerical state-bound consequences are
omitted from the live spine.

$[\mathrm N]$ **Rotation multiplicity.** The $n$ rooted zeros arising from
one primitive zero necklace canonicalize to one legal zero ideal. Multiplicity
does not force a second zero or containment.

$[\mathrm N]$ **Relaxed rank-four arithmetic.** Positive odd quotients,
valuation, product, strict-record order, corridor widths, scalar contacts, and
run-cap-compatible geometry remain jointly feasible when the exact primitive
block polynomials are freed. The missing coupling is genuine, not a scalar
inequality already implicit in the wrap chain. This no longer defines the
displayed decoded-containment frontier: `RWZ-R29` uses the exact first block
and Frobenius typing to exclude that branch at every rank.

## 9. Promoted Finite Retention

$[\mathrm{CAP}]$ Complete singleton-bridge exclusion (IA-SP13-3.8) remains a
theorem-level finite certificate because it discharges the entire one-cell
family on all positive rows.

$[\mathrm E]$ Earlier exact inverse-envelope and carry-activity panels remain
finite mechanism boundaries only. No EIS or RWZ probe outcome is separately
promoted here: the finite two-generator certificates are superseded in the
live cycle-facing dependency spine, while all retained EIS/RWZ conclusions
above are analytic or exact symbolic theorems.

## 10. Current Mathematical Endpoint

The viable Packet-12.3 core survives: one cyclic obstruction, exact legal
language, common zero-fiber equivalences, universal complexity floors, and
the sign/noncoprime firewalls. The post-12.3 theory sharpens the positive
coprime endpoint in two ways:

```math
\text{fixed/small-modulus tractability}
\not\Rightarrow
\text{full-}D\text{ target control},
\tag{IA-SP13-10.1}
```

and, on the displayed decoded full-zero row,

```math
\text{proper neutral containment}
\Longrightarrow
\bot.
\tag{IA-SP13-10.2}
```

The same argument confines any such containment in the near-critical family
scope to $D\le2^{n-u/2+O(\log u)}$. It does not prove that the distinguished
zero fiber is empty. Direct positive-row zero avoidance, quantitative
growing-modulus return, signed all-rank closure, and noncoprime full-sheet
closure remain open.
