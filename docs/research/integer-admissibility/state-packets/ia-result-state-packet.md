# Integer Admissibility — Result State Packet

Status: task-neutral, standalone theory-agent packet
Current through: 2026-07-18

The canonical theorem state imported here is:

- the cycle, AB-minimax, legal-bridge, constrained-$\rho$, and finite-front
  results stated below;
- the imported Barina verified basin, Hercher cycle restrictions, and Knight
  no-high-cycle theorem stated below;
- resonant extension RE-R1--RE-R6;
- wall-unification interfaces WU-R13--WU-R14 and WU-R16--WU-R20 stated below;
- reciprocal band/local norm RBN-R1--RBN-R5;
- prime-local finite result PLC-E1;
- the completed paired-norm killer-set classifier, explicitly labeled as a
  finite result on its declared domain.

```math
[\mathrm P]=\text{repository proved},\qquad
[\mathrm I]=\text{external theorem imported under its stated hypotheses},
\qquad
[\mathrm C]=\text{conditional},\qquad
[\mathrm E]=\text{finite empirical or computer census},\qquad
[\mathrm O]=\text{open},\qquad
[\mathrm N]=\text{negative result or non-mechanism}.
\tag{Status.Key}
```

$[\mathrm P/\mathrm I]$ denotes a repository theorem using an imported
theorem, and $[\mathrm E/\mathrm N]$ denotes a finite empirical refutation of
a proposed uniform mechanism.  No empirical statement below is evidence
outside its exact declared domain.

## 0. Research Question And Accepted Evidence Discipline

The integer-admissibility (IA) objective is to exclude every nontrivial
positive integer cycle of the
accelerated Collatz branches

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
\tag{F1.Branches}
```

The trivial positive cycle is $\{1,2\}$ with least parity length $2$;
“nontrivial” excludes it.

By a **decorated cyclic integral extension** this packet means the single
cyclic divisibility obstruction $D\mid\rho(w)$ together with its distinguished
structural, arithmetic, and Archimedean representatives.  Its three useful
realizations are:

```math
\begin{array}{ccl}
\textbf{structural/localization} &:&
L,\ p_{\mathrm{loss}},\ e_{\mathrm{loss}},\text{ cylinder address and
forced continuation},\\
\textbf{arithmetic} &:&
\mathfrak o(w),\ \mathcal P_L,\ Q_J,\text{ resultants, local factors and
cyclotomic components},\\
\textbf{Archimedean} &:&
\Delta_{\mathrm{AB}}^{\mathrm{root}},\ \Delta_{\mathrm{rot}},\text{ Green
response, closure mass and basin loss}.
\end{array}
\tag{0.2}
```

RE-R6 proves that their central obstruction coordinates represent one
$D$-torsion class.  They must not be treated as independent random filters.
Their distinguished representatives nevertheless retain different geometric,
order, sign, positivity, locality, and norm information.  Any valid closing
argument would have to compare such representative information on the same
candidate family, root, phase orientation, and parameter range.

## 1. Fixed-Row Cycle Coordinates

For a rooted binary word $w=(w_0,\ldots,w_{n-1})$, let

```math
T_w=T_{w_{n-1}}\circ\cdots\circ T_{w_0},
\qquad
u=|w|_1,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
\tag{F1.Row}
```

A row $(n,u)$ is the set of length-$n$ rooted words with $u$ one-steps.
Write $w^{(j)}$ for cyclic rotation to phase $j$ and
$\rho_j(w)=\rho(w^{(j)})$.  The translation numerator and rational cyclic
profile are defined by

```math
2^nT_w(x)=3^ux+\rho(w),
\qquad
X_j=\frac{\rho_j(w)}{D},
\qquad
m(w)=\min_jX_j.
\tag{F1.FixedProfile}
```

They satisfy the exact recurrence

```math
[\mathrm P]\qquad
X_{j+1}=\frac{3^{w_j}X_j+w_j}{2}.
\tag{F1.ProfileRecurrence}
```

The exact positive-integer-cycle criterion is rotation invariant:

```math
[\mathrm P]\qquad
D\mid\rho(w)
\Longleftrightarrow
X_j\in\mathbb Z_{>0}\text{ for every }j
\Longleftrightarrow
\text{the prescribed word closes as a positive integer cycle}.
\tag{F2}
```

Let $R_j\in[0,2^n)$ be the least residue whose first $n$ prescribed branch
choices follow $w^{(j)}$; this is the parity-cylinder residue of $w^{(j)}$.
On the integral branch there is a unique lift coordinate

```math
[\mathrm P]\qquad
X_j=R_j+2^n\upsilon_j,
\qquad
\upsilon_j\in\mathbb Z_{\ge0}.
\tag{F2.Lift}
```

Lift-zero, $X_j=R_j$, is not the general divisibility criterion before
WU-R19 is applied.

*By affine branch composition and parity-cylinder uniqueness: the fixed point
is $\rho_j/D$, and oddness of $D$ propagates divisibility and the prescribed
parities through every rotation.*

Every positive cycle obeys the exact torus closure identity

```math
[\mathrm P]\qquad
\prod_{j:w_j=1}\left(1+\frac1{3X_j}\right)
=\frac{2^n}{3^u},
\tag{TorusClosure}
```

or, with

```math
\varepsilon=n-u\log_2 3>0,
\qquad
\lambda_j^{\mathrm{cl}}
=\mathbf1_{\{w_j=1\}}\log_2\left(1+\frac1{3X_j}\right),
\tag{1.7}
```

```math
[\mathrm P]\qquad
\sum_{j=0}^{n-1}\lambda_j^{\mathrm{cl}}=\varepsilon.
\tag{TorusClosure.Log}
```

*By multiplying the odd-step ratios $(3X_j+1)/X_j$ around one period and
telescoping the powers of two; taking base-$2$ logarithms gives the sum.*

### Imported cycle domain

Barina's exact computational verification establishes that every positive
integer below $2^{71}$ reaches the trivial cycle.  Therefore a hypothetical
nontrivial positive cycle satisfies

```math
[\mathrm I]\qquad m(w)>2^{71},
\tag{Barina.Basin}
```

*By Barina's exhaustive verification below $2^{71}$: any cycle meeting that
basin reaches $\{1,2\}$ and is therefore trivial.*

Hercher proves that verification through $3\cdot2^{69}$ forces every
nontrivial positive cycle to contain more than $1.375\times10^{11}$ odd
members.  Barina's verified range contains that threshold, and $D>0$ gives
$n>u\log_2 3$.  Hence

```math
[\mathrm I]\qquad
u>1.375\times10^{11},
\qquad
n>\log_2(3)(1.375\times10^{11})
>2.179\times10^{11}.
\tag{Hercher-Barina.Bounds}
```

*By Hercher's odd-member theorem at verification threshold $3\cdot2^{69}$,
Barina's stronger verified basin, and $D>0\Rightarrow n>u\log_2 3$.*

Hercher also proves, independently of the verified-basin threshold, that if a
**local minimum** means a cycle coordinate strictly below its two cyclic
neighbors, then

```math
[\mathrm I]\qquad
\text{every nontrivial positive cycle has at least }92\text{ local minima}.
\tag{Hercher.Minima}
```

*By Hercher's decomposition of a positive cycle into local-minimum blocks and
his exclusion of Collatz $m$-cycles with $m\le91$.*

Knight's no-high-cycle theorem gives a separate exact boundary.  If
$\gcd(n,u)=1$ and $D>0$, let $w_{\mathrm{high}}$ be the upper-Christoffel word
whose one-bits occur at positions $\lfloor ni/u\rfloor$ for $0\le i<u$.
Apart from the trivial cycle,

```math
[\mathrm I]\qquad
w_{\mathrm{high}}\text{ does not realize a positive integer cycle}.
\tag{Knight.NoHighCycle}
```

*By Knight's reversal identity for the upper-Christoffel high cycle: integral
closure would force the odd denominator $D>1$ to divide a power of two.*

Combining (Barina.Basin) with the independent exact AB-envelope certificate
gives

```math
[\mathrm P/\mathrm I]\qquad
n\le114{,}208{,}327{,}603
\Longrightarrow
\text{no nontrivial positive cycle}.
\tag{CB-R8}
```

*By the exact AB envelope and continued-fraction certificate through the
displayed endpoint, followed by (Barina.Basin).*

Thus all asymptotic cycle-facing arguments may work far beyond $n=505$, but
the stronger external numerical front should not be mistaken for a symbolic
closure theorem.

## 2. Canonical Legal Bridge And Exact Loss

In the IA strip

```math
z\le u<2z,
\tag{AB-R8.Strip}
```

write $A=10$ and $B=110$.  The AB necklace has $2z-u$ copies of $A$ and
$u-z$ copies of $B$ in upper-mechanical order, meaning that cyclic prefix
block counts differ from their proportional counts by less than one.  Its
lower-mechanical zero-gap increments are

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor
\in\{0,1\},
\tag{AB-R6.Gaps}
```

```math
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
M_{u,z}=\sum_{t=0}^{u-1}\omega_t,
\qquad
m_A=\frac{M_{u,z}}D.
\tag{F5}
```

The AB minimax theorem is

```math
[\mathrm P]\qquad m(w)\le m_A,
\tag{AB-R8}
```

with equality only for the mechanical AB necklace up to rotation.

*By the AB local-ascent reductions and mechanical balancing: zero defects and
long one-runs cannot improve the row minimum, and equality forces the balanced
mechanical necklace.*

For any cyclic word, let
$\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{u-1})$ record the numbers of zero
steps following its successive odd steps.  At odd-step root $i$, let $P_i(t)$
be the accumulated zero count across the first $t$ odd steps and define

```math
F_i(\boldsymbol\gamma)
=\sum_{t=0}^{u-1}2^{t+P_i(t)}3^{u-1-t},
\qquad
\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma),
\tag{2.5}
```

where $[\boldsymbol\gamma]$ denotes the rotation class.  A maximum-walk root
is an odd-step root satisfying
$P_i(t)\le\lfloor tz/u\rfloor$ for every $0\le t\le u$; among ties choose
$r_{\mathrm{AB}}$ to minimize $F_i$.  This is the canonical maximum-walk
AB-floor root.  Every cyclic word is represented losslessly at this root by a
legal bridge

```math
[\mathrm P]\qquad
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t,
\tag{R6.Language}
```

and the following-zero gap word is reconstructed by

```math
[\mathrm P]\qquad
\gamma_t=a_t+L_t-L_{t+1},
\qquad
P_{r_{\mathrm{AB}}}(t)=\left\lfloor\frac{tz}{u}\right\rfloor-L_t.
\tag{R6.Reconstruction}
```

Conversely, every integer array satisfying (R6.Language) reconstructs through
(R6.Reconstruction) a unique maximum-walk-rooted gap word and hence a rooted
parity word.

The candidate numerator and canonical rooted loss are

```math
[\mathrm P]\qquad
F(L)=F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)
=\sum_{t=0}^{u-1}\omega_t2^{-L_t},
\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)=M_{u,z}-F(L).
\tag{R1}
```

*By maximum-walk rooting and the reconstruction identity
$P_{r_{\mathrm{AB}}}(t)=\lfloor tz/u\rfloor-L_t$, substituted termwise into
the rooted translation numerator.*

Define the root-competition loss by

```math
\Delta_{\mathrm{rot}}([\boldsymbol\gamma])
=F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)
-\rho_{\min}([\boldsymbol\gamma])\ge0.
\tag{2.9}
```

The exact superlevel formula and arithmetic band are

```math
[\mathrm P]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t,
\tag{R3.Superlevels}
```

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\equiv M_{u,z}-D\pmod{2D}.
\tag{R4}
```

*By expanding $1-2^{-L_t}$ into bridge superlevels and using
$F(L)=M_{u,z}-\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)$ together with the exact
odd-divisibility class modulo $2D$.*

The minimum-coordinate loss has the exact decomposition

```math
[\mathrm P]\qquad
M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
=\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+\Delta_{\mathrm{rot}}([\boldsymbol\gamma]).
\tag{R14}
```

Consequently a hypothetical cycle must satisfy

```math
[\mathrm P/\mathrm I]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+\Delta_{\mathrm{rot}}([\boldsymbol\gamma])
\le D(m_A-2^{71}).
\tag{R15}
```

*By adding and subtracting the canonical rooted numerator for (R14), then
applying (Barina.Basin) to the minimum cycle coordinate for (R15).*

Let $e_p$ denote the bridge with value $1$ at index $p$ and $0$ elsewhere.
The zero bridge and every legal singleton bridge are excluded:

```math
[\mathrm P/\mathrm I]\qquad
L=0
\Longrightarrow
\text{no least-period nontrivial positive cycle}.
\tag{F7}
```

For $\gcd(n,u)=1$, the zero bridge is exactly
$w_{\mathrm{high}}$ and is excluded by Knight.  For $\gcd(n,u)>1$, it is a
proper repetition, whereas a cycle written with its least positive period has
a primitive parity word.

*By Knight's no-high-cycle theorem in coprime rows; in repeated rows the
mechanical word is a proper power, contradicting least-period primitivity.*

```math
[\mathrm P/\mathrm I]\qquad
L=e_p
\Longrightarrow
\text{no nontrivial positive cycle}.
\tag{R45}
```

*By the geometric-cofactor exclusion in noncoprime rows and the sparse
Knight-polynomial/resultant exclusion in coprime rows, with the finite front
closed by (CB-R8).*

The singleton theorem uses different coprime and noncoprime arithmetic;
$[\mathrm N]$ it does not prove that the support size
$|\{t:L_t>0\}|$ is an induction parameter.

If

```math
p_{\mathrm{loss}}=\min\{t:L_t>0\},
\qquad
e_{\mathrm{loss}}
=\left\lfloor\frac{p_{\mathrm{loss}}n}{u}\right\rfloor-1,
\tag{2.13}
```

then

```math
[\mathrm P]\qquad
L_{p_{\mathrm{loss}}}=1,
\quad
a_{p_{\mathrm{loss}}-1}=1,
\quad
v_2\!\left(\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)\right)
=e_{\mathrm{loss}}.
\tag{R16}
```

*By isolating the first positive bridge index: legality forces its height to
be $1$, and its numerator-loss summand is uniquely least in $2$-adic
valuation.*

This gives both a congruence class for the admissible loss and a selected-root
prefix-cylinder pin of depth $e_{\mathrm{loss}}$.  The depth is a binary
cylinder depth, not the physical position of the first bridge defect.

## 3. Resonant Extension

For a rooted word define the physical cyclic operator
$A_w:\mathbb Z^n\to\mathbb Z^n$, with indices read modulo $n$, by

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j.
\tag{3.1}
```

### RE-R1: obstruction and carry class

```math
[\mathrm P]\qquad
\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z.
\tag{ML-R4}
```

With $\mathbf w=(w_j)_j$, define

```math
\mathfrak o(w)=[\mathbf w]\in\operatorname{coker}A_w.
\tag{3.3}
```

Then

```math
[\mathrm P]\qquad
\mathfrak o(w)=0\Longleftrightarrow D\mid\rho(w).
\tag{RE-R1.Vanishing}
```

The canonical phase carries are defined by

```math
R_{j+1}=T_{w_j}(R_j)+\kappa_j2^{n-1}.
\tag{3.5}
```

They obey

```math
[\mathrm P]\qquad
A_wR=\mathbf w+2^n\kappa,
\qquad
\mathfrak o(w)=-2^n[\kappa].
\tag{RE-R1.Class}
```

*By cyclic Smith reduction of $A_w$ and substitution of the canonical carry
recurrence into the physical branch equations.*

The carry class is lift independent.  Its bounded alphabet and threshold
geometry belong to the distinguished canonical representative, not to the
abstract cokernel class.

### RE-R2: integral splitting

With

```math
M_w=
\begin{pmatrix}
3^u&\rho(w)\\
0&2^n
\end{pmatrix},
\tag{3.7}
```

Here an integral unipotent splitting means conjugation by
$U_q=\left(\begin{smallmatrix}1&q\\0&1\end{smallmatrix}\right)$ with
$q\in\mathbb Z$ to the diagonal matrix
$\operatorname{diag}(3^u,2^n)$.

```math
[\mathrm P]\qquad
D\mid\rho(w)
\Longleftrightarrow
M_w\text{ splits by an integral unipotent conjugacy}.
\tag{RE-R2}
```

*By direct conjugation with $U_q$: the upper-right entry becomes
$\rho(w)-Dq$, so an integral splitting exists exactly when
$q=\rho(w)/D\in\mathbb Z$.*

The unique splitting coordinate is $X_0=\rho(w)/D$.  Rational
diagonalization or splitting after changing to a finite-index lattice is
strictly weaker.

### RE-R3--RE-R4: lifted height and coprime arithmetic quotient

Let $j_t$ be the physical position of odd step $t$, and set

```math
\mathfrak h_t=nt-uj_t,
\qquad
r_t=zt-u\left\lfloor\frac{zt}{u}\right\rfloor.
\tag{3.9}
```

The legal bridge gives

```math
[\mathrm P]\qquad
\mathfrak h_t=r_t+uL_t.
\tag{RE-R3.BridgeHeight}
```

Define the Laurent section

```math
\mathcal P_L(Y)=\sum_{t=0}^{u-1}Y^{-\mathfrak h_t}.
\tag{3.11}
```

If $\gcd(n,u)=1$, choose integers $q_{\mathrm K},k_{\mathrm K}$ with
$q_{\mathrm K}u-k_{\mathrm K}n=1$ and define the Knight unit
$\gamma=2^{q_{\mathrm K}}3^{-k_{\mathrm K}}\pmod D$.  It satisfies

```math
[\mathrm P]\qquad
\gamma^u=2,
\qquad
\gamma^n=3
\pmod D.
\tag{R38}
```

Then

```math
[\mathrm P]\qquad
F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D,
\qquad
D\mid F(L)\Longleftrightarrow\mathcal P_L(\gamma)=0\pmod D.
\tag{RE-R3}
```

*By the lifted-height identity and the Bézout--Knight substitutions
$2\equiv\gamma^u$ and $3\equiv\gamma^n\pmod D$, applied termwise to $F(L)$.*

For any integer representative $\widetilde\gamma$,

```math
[\mathrm P]\qquad
(Y^u-2,Y^n-3)=(D,Y-\widetilde\gamma)
\quad\text{in }\mathbb Z[Y,Y^{-1}],
\tag{RE-R4.Ideal}
```

and hence

```math
[\mathrm P]\qquad
\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)
\cong\mathbb Z/D\mathbb Z.
\tag{RE-R4.Quotient}
```

*By the Bézout identity $q_{\mathrm K}u-k_{\mathrm K}n=1$: the two binomial
relations reduce to $D=0$ and $Y=\widetilde\gamma$, giving the stated ideal
and quotient.*

Circuit or Graver language is meaningful only after declaring a finite
exponent set $S$ and the integer relation lattice

```math
\mathcal L_{n,u,S}
=\ker\left(
\mathbb Z^S\longrightarrow\mathbb Z/D\mathbb Z,
\ (c_s)\longmapsto\sum_{s\in S}c_s\gamma^s
\right).
\tag{3.16}
```

$[\mathrm N]$ Conformal decomposition in this lattice need not preserve legal
bridges, interval order, the low-rank cap form, or positivity.  No legal inverse
theorem has been proved.

### RE-R5: integral phase elimination and weighted Green gauge

At odd phases, with $\gamma_i$ zero steps following odd phase $i$, define

```math
(\mathcal B_{\boldsymbol\gamma}x)_i
=2^{\gamma_i+1}x_{i+1}-3x_i.
\tag{3.17}
```

Physical zero phases eliminate unimodularly:

```math
[\mathrm P]\qquad
A_w\sim I_z\oplus\mathcal B_{\boldsymbol\gamma}.
\tag{RE-R5.Elimination}
```

Put

```math
D_L=\operatorname{diag}(2^{L_0},\ldots,2^{L_{u-1}}),
\qquad
(\mathcal G_az)_i=2^{a_i+1}z_{i+1}-3z_i,
\tag{3.19}
```

and define the weighted lattice

```math
\Lambda_L=D_L^{-1}\mathbb Z^u.
\tag{3.20}
```

The exact bridge gauge is

```math
[\mathrm P]\qquad
\mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a,
\tag{RE-R5.Gauge}
```

so

```math
[\mathrm P]\qquad
\operatorname{coker}(\mathcal G_a:\Lambda_L\to\Lambda_L)
\cong\operatorname{coker}A_w.
\tag{RE-R5.Cokernel}
```

Write $2^{-L}=(2^{-L_i})_{i=0}^{u-1}$.  The physical obstruction is
represented by the candidate source $2^{-L}$,
while the Green comparison source is its affine complement:

```math
[\mathrm P]\qquad
\mathcal G_ay=2^{-L},
\qquad
\mathcal G_aZ=\mathbf1-2^{-L}.
\tag{RE-R5.Sources}
```

Define the mechanical source character, reducing dyadic values modulo the odd
integer $D$ when necessary, by

```math
\lambda_a(b)=\sum_{t=0}^{u-1}\omega_tb_t.
\tag{3.21}
```

It satisfies

```math
[\mathrm P]\qquad
\lambda_a(2^{-L})=F(L),
\qquad
\lambda_a(\mathbf1)=M_{u,z},
\qquad
\lambda_a(\mathbf1-2^{-L})
=\Delta_{\mathrm{AB}}^{\mathrm{root}}(L).
\tag{RE-R5.Character}
```

*By unimodular elimination across every zero gap, conjugation by $D_L$ on the
weighted lattice, and direct evaluation of the mechanical source character on
$2^{-L}$, $\mathbf1$, and their difference.*

$[\mathrm N]$ The gauge is exact on $\Lambda_L$ but is generally not a
unimodular conjugacy on $\mathbb Z^u$.  It does not automatically preserve
small support, bounded coefficients, sign patterns, positivity, or the
modulo-$2D$ rooted-loss refinement.

### RE-R6: exact class-level unification and remaining boundary

The following are realizations of one obstruction class:

```math
[\mathrm P]\qquad
\begin{gathered}
[\mathbf w],\quad
-2^n[\kappa],\quad
[\mathbf1]\text{ in }\operatorname{coker}\mathcal B_{\boldsymbol\gamma},
\quad
[2^{-L}]\text{ in }\Lambda_L/\mathcal G_a\Lambda_L,\\
\rho(w)=F(L),
\quad
3^{u-1}\mathcal P_L(\gamma),
\quad
\text{the integral monodromy extension class}.
\end{gathered}
\tag{RE-R6}
```

They vanish together exactly when $D\mid\rho(w)$.  Resultants and local norm
projections contain additional off-diagonal-root data; rooted loss contains
additional canonical representative data.  Those extras are not additional
abstract obstruction classes.

*By composing the exact identifications in RE-R1--RE-R5 and, in coprime rows,
the Knight evaluation; each displayed representative maps to the same element
of the cyclic $D$-torsion cokernel.*

## 4. Cycle-Facing Lift-Zero And Reciprocal Cuts

The lift and carry recurrence is

```math
[\mathrm P]\qquad
2\upsilon_{j+1}=3^{w_j}\upsilon_j-\kappa_j.
\tag{WU.Setup}
```

*By substituting $X_j=R_j+2^n\upsilon_j$ into the fixed-profile recurrence and
using the defining carry equation for $R_{j+1}$.*

WU-R19 removes the entire positive-lift branch from the final cycle problem:

```math
[\mathrm P/\mathrm I]\qquad
n\ge505\text{ and }w\text{ is a hypothetical positive integer cycle}
\Longrightarrow
X_j=R_j<2^n,
\quad
\upsilon_j=\kappa_j=0
\quad(0\le j<n).
\tag{WU-R19}
```

*By the canonical low-entry bound and
$T_b(q)+1\le\tfrac32(q+1)$: every phase stays below $2^n$, forcing its
integral lift and then its physical carry to vanish.*

This does **not** imply $L=0$.  It says that all phases are their least
full-cylinder representatives and that the canonical physical carry vanishes.

For a finite block $W$ of length $N$ and weight $k$, define its mixed-radix
cylinder pair

```math
2^NT_W(x)=3^kx+\rho(W),
\qquad
\mathcal C(W)=(R(W),H(W)),
\tag{4.3}
```

where $R(W)\in[0,2^N)$ is the least binary entrance residue and
$H(W)=T_W(R(W))\in[0,3^k)$ is the least endpoint representative.

For the same hypothetical positive-cycle domain with $n\ge505$, at the
canonical root put
$B=\lceil n/4\rceil$, split $w=UV$, and write
$x=X_0$ and $y=T_U(x)$.  Then WU-R20 gives

```math
[\mathrm P/\mathrm I]\qquad
0<x<2^B,
\qquad
0<y<2^{n-B},
\qquad
\mathcal C(U)=(x,y),
\qquad
\mathcal C(V)=(y,x).
\tag{WU-R20}
```

*By the low-entry bounds at both sides of the quarter cut and uniqueness of
the least binary cylinder representative, followed by exact cyclic return.*

RBN-R1 upgrades this reciprocal contact to an all-root band.  Define

```math
M_{n,u}^{\mathrm{orb}}
=\left(\frac32\right)^u(m_A+1)-1,
\qquad
\beta_{\mathrm{rec}}
=1-\frac1{\log_2 3}\approx0.369070246.
\tag{4.4}
```

Every phase satisfies

```math
[\mathrm P/\mathrm I]\qquad X_j\le M_{n,u}^{\mathrm{orb}}.
\tag{RBN-R1.1}
```

For $1\le B<n$, let $U_j$ be the cyclic length-$B$ block rooted at phase
$j$, let $V_j$ be its length-$(n-B)$ complement, and put

```math
k_j(B)=\sum_{s=0}^{B-1}w_{j+s}.
\tag{4.5}
```

If both $M_{n,u}^{\mathrm{orb}}<2^B$ and
$M_{n,u}^{\mathrm{orb}}<2^{n-B}$, call $(j,B)$ a reciprocal cut.  Then at every
root $j$,

```math
[\mathrm P/\mathrm I]\qquad
\mathcal C(U_j)=(X_j,X_{j+B}),
\qquad
\mathcal C(V_j)=(X_{j+B},X_j).
\tag{RBN-R1.3}
```

For fixed

```math
0<\eta<\frac{1-2\beta_{\mathrm{rec}}}{2},
\tag{RBN-R1.4}
```

$[\mathrm P/\mathrm I]$ All sufficiently large $n$ admit every integer cut in

```math
(\beta_{\mathrm{rec}}+\eta)n
\le B\le
(1-\beta_{\mathrm{rec}}-\eta)n.
\tag{RBN-R1.5}
```

The limiting normalized band width is approximately $0.261859507$.

*By transporting the AB minimum bound around the orbit with
$T_1(x)+1=\tfrac32(x+1)$, then using $D>0$ to bound
$\log_2M_{n,u}^{\mathrm{orb}}$ by $\beta_{\mathrm{rec}}n+O(\log n)$.*

RBN-R2 supplies the exact positive sliding measure

```math
[\mathrm P]\qquad
\mathscr E_j(B)
=\sum_{s=0}^{B-1}\lambda_{j+s}^{\mathrm{cl}}
=\log_2\frac{2^BX_{j+B}}{3^{k_j(B)}X_j},
\tag{RBN-R2.1}
```

with

```math
[\mathrm P]\qquad
\mathscr E_j(B)+\mathscr E_{j+B}(n-B)=\varepsilon.
\tag{RBN-R2.2}
```

```math
[\mathrm P]\qquad
\sum_j\mathscr E_j(B)=B\varepsilon.
\tag{RBN-R2.3}
```

```math
[\mathrm P]\qquad
\mathscr E_{j+1}(B)-\mathscr E_j(B)
=\lambda_{j+B}^{\mathrm{cl}}-\lambda_j^{\mathrm{cl}}.
\tag{RBN-R2.4}
```

On a reciprocal cut,

```math
[\mathrm P]\qquad
\mathscr E_j(B)
=\log_2\left(1+\frac{\rho(U_j)}{3^{k_j(B)}X_j}\right).
\tag{RBN-R2.5}
```

*By multiplying the local branch ratios across a sliding window, counting each
phase mass in exactly $B$ windows, and substituting the reciprocal-cylinder
affine identity.*

$[\mathrm N]$ These identities give synchronized cut freedom and positive
mass, but do not by themselves localize a bridge defect, bound
$|\{t:L_t>0\}|$, or force mass concentration.

## 5. First-Loss Localization And Exact Prefix/Suffix Interfaces

Assume a hypothetical positive integer cycle with $n\ge505$, work at the
canonical root, and write $x=X_0$.  For the mechanical AB word, let
$R_{\mathrm{AB}}(h)$ be the least parity-cylinder residue of its length-$h$
prefix.  Put

```math
B=\left\lceil\frac n4\right\rceil,
\qquad
\tau_B=\max\{h\in[B,n]:R_{\mathrm{AB}}(h)=R_{\mathrm{AB}}(B)\}.
\tag{5.1}
```

These definitions govern the following established WU statements.

### Late first-loss depth

If $e_{\mathrm{loss}}\ge B$, WU-R13 and WU-R16 give

```math
[\mathrm P/\mathrm I]\qquad
x=R_{\mathrm{AB}}(e_{\mathrm{loss}})
=R_{\mathrm{AB}}(B)<2^B,
\qquad
e_{\mathrm{loss}}\le\tau_B,
\tag{WU-R13}
```

Put

```math
\chi_B=\frac{M_{u,z}-DR_{\mathrm{AB}}(B)}{2^B},
\qquad
C_B=\tau_B-B.
\tag{5.2}
```

Here $\chi_B\in\mathbb Z$ and $v_2(0)=+\infty$.

Then

```math
[\mathrm P/\mathrm I]\qquad
C_B=\min\{n-B,v_2(\chi_B)\},
\qquad
e_{\mathrm{loss}}-B\le C_B.
\tag{WU-R16}
```

$[\mathrm P/\mathrm I]$ At most one full rooted word remains after forcing the
terminal itinerary from the mechanical prefix endpoint.  It must still have
the correct weight, canonical root, first-loss depth, and exact return.
$[\mathrm O]$ No row-uniform bound on $C_B$ is proved.

*By the first-loss cylinder congruence and canonical low entry for WU-R13,
parity-cylinder uniqueness for WU-R14, and the valuation of
$M_{u,z}-DR_{\mathrm{AB}}(B)$ for WU-R16.*

### Early first-loss depth

WU-R17 gives a finite exact population.  With $U_{\mathrm{loss}}$ the
length-$e_{\mathrm{loss}}$ mechanical prefix and
$R_{\mathrm{loss}}=R(U_{\mathrm{loss}})$,

```math
[\mathrm P/\mathrm I]\qquad
x=R_{\mathrm{loss}}+2^{e_{\mathrm{loss}}}s,
\qquad
0\le s\le
\left\lfloor
\frac{2^B-1-R_{\mathrm{loss}}}{2^{e_{\mathrm{loss}}}}
\right\rfloor.
\tag{WU-R17.Range}
```

On the legal first-loss branch the prefix has exactly
$p_{\mathrm{loss}}$ odd steps, and

```math
[\mathrm P/\mathrm I]\qquad
T_{U_{\mathrm{loss}}}(x)
=H(U_{\mathrm{loss}})+3^{p_{\mathrm{loss}}}s.
\tag{WU-R17.Transport}
```

$[\mathrm P/\mathrm I]$ A compatible suffix selects one binary congruence class of $s$ and one finite
ternary endpoint progression.  $[\mathrm O]$ No theorem identifies this
population with a separately constructed scarcity population or with a
bounded Knight-cap family.

*By the mechanical one-position formula and the first-ascent identity from
(R16), followed by affine transport of one binary cylinder through the fixed
prefix and suffix.*

### Exact partial closure

Independently of the cycle hypothesis above, for a positive-$D$ prefix $U$ of
length $B$, weight $k$, positive entrance $R$, and
endpoint $H=T_U(R)$, define its partial closure budget by

```math
\mathscr E(U;R)
=\log_2\left(1+\frac{\rho(U)}{3^kR}\right).
\tag{5.6}
```

WU-R18 gives

```math
[\mathrm P]\qquad
\mathscr E(U;R)-\varepsilon
=\log_2\frac{3^{u-k}H}{2^{n-B}R}.
\tag{WU-R18.Comparison}
```

If a suffix $V$ of length $n-B$ and weight $u-k$ returns $H$ to $R$, then

```math
[\mathrm P]\qquad
2^{n-B}R-3^{u-k}H=\rho(V),
\qquad
\mathscr E(U;R)+\mathscr E(V;H)=\varepsilon.
\tag{WU-R18.Suffix}
```

*By the affine block equations
$2^BH=3^kR+\rho(U)$ and
$2^{n-B}R=3^{u-k}H+\rho(V)$, followed by logarithmic telescoping around the
closed word.*

$[\mathrm N]$ The scalar proposal
$\mathscr E(U;R)\ge\varepsilon$ is not an established uniform late-prefix
mechanism.  Only the exact coupled suffix identity (WU-R18.Suffix) survives,
and it must use the same itinerary, root, first-loss, address, and endpoint
data.

## 6. Exact Arithmetic Compression

### Coprime lifted-height and Knight order

Assume $\gcd(n,u)=1$.  Reindex the bridge by

```math
r_t=tz\bmod u,
\qquad
H_{r_t}=L_t.
\tag{R50.KnightOrder}
```

If $[a_j,b_j]$ are the maximal constant-height intervals of $H_r$, endpoint
differentiation gives

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\sum_j\left(
\gamma^{-a_j-uH_{a_j}}
-\gamma^{-(b_j+1)-uH_{a_j}}
\right)=0\pmod D.
\tag{R50}
```

For the legal height-one cap family

```math
L_t=\mathbf1_J(r_t),
\qquad
\varnothing\ne J=\bigsqcup_{\nu=1}^k[a_\nu,b_\nu]
\subseteq\{1,\ldots,z-1\},
\tag{R51.Cap}
```

put $B_*=1+\max J$ and

```math
Q_J(X)=X^{B_*}
-\sum_{\nu=1}^kX^{B_*-a_\nu}
+\sum_{\nu=1}^kX^{B_*-b_\nu-1}.
\tag{R51.Polynomial}
```

Then

```math
[\mathrm P]\qquad
D\mid F(L)\Longleftrightarrow Q_J(\gamma)=0\pmod D.
\tag{R51}
```

*By Bézout--Knight reindexing of the lifted-height polynomial, endpoint
differentiation on constant-height intervals, and telescoping the height-one
cap support.*

The implication can be projected to either resultant

```math
R_2(Q_J)=\operatorname{Res}(Q_J,X^u-2),
\qquad
R_3(Q_J)=\operatorname{Res}(Q_J,X^n-3).
\tag{6.6}
```

```math
[\mathrm P]\qquad
D\mid F(L)
\Longrightarrow
D\mid R_2(Q_J).
\tag{R54.Resultant}
```

The same evaluation argument with the supplementary projection gives

```math
[\mathrm P]\qquad
D\mid F(L)
\Longrightarrow
D\mid R_3(Q_J).
\tag{6.7}
```

$[\mathrm P/\mathrm I]$ Every one-Knight-interval cap is excluded.
$[\mathrm O]$ General two-interval caps remain open symbolically.
$[\mathrm N]$ A uniform size-only resultant bound for two intervals is false;
exact divisibility, modular factorization, or local intersection structure is
required.  For context, if
$Q(X)=a\prod_i(X-\alpha_i)$, its Mahler measure is
$M(Q)=|a|\prod_i\max(1,|\alpha_i|)$.

*By evaluating $Q_J$ at the modular Knight root to obtain both resultant
divisibilities; for one interval, the nonzero resultant bounds and (CB-R8)
exclude every remaining row.*

### Noncoprime block and cyclotomic structure

If $d=\gcd(n,u)>1$, write $n=dn_0$, $u=du_0$, $z=dz_0$,
$\mathsf U=2^{n_0}$, $\mathsf V=3^{u_0}$, and

```math
S_d=\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}.
\tag{R48.BlockData}
```

For the reduced mechanical row define

```math
\omega_s^{(0)}
=2^{s+\lfloor sz_0/u_0\rfloor}3^{u_0-1-s},
\qquad
\Delta_0(K)=\sum_{s=0}^{u_0-1}\omega_s^{(0)}(1-2^{-K_s}).
\tag{6.9}
```

Let $K^{(0)},\ldots,K^{(d-1)}$ be legal reduced-row bridges with zero endpoint
heights and concatenate them by
$L_{ju_0+s}=K_s^{(j)}$ for $0\le j<d$ and $0\le s<u_0$.  Put
$\Delta(L)=\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)$.  Then

```math
[\mathrm P]\qquad
\Delta(L)
=\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}
\Delta_0(K^{(j)}).
\tag{R48.Decomposition}
```

For every legal bridge, whether or not it has this block form, the
integer-admissible branch obeys

```math
[\mathrm P]\qquad
S_d\mid\Delta(L).
\tag{R46.Cofactor}
```

Fix a legal reduced bridge $K$ as a repeated background and define

```math
\delta_j=\Delta_0(K^{(j)})-\Delta_0(K),
\qquad
f(Y)=\sum_{j=0}^{d-1}\delta_jY^j.
\tag{6.11}
```

Since $\mathsf V$ is a unit modulo $S_d$, put
$\vartheta=\mathsf U\mathsf V^{-1}\pmod{S_d}$.  Then

```math
[\mathrm P]\qquad
S_d\mid\Delta(L)
\Longleftrightarrow f(\vartheta)\equiv0\pmod{S_d}.
\tag{R48.Fourier}
```

For $e\mid d$, let $\Phi_e(Y)$ be the ordinary cyclotomic polynomial and
define its homogeneous value

```math
\Phi_e(\mathsf U,\mathsf V)
=\mathsf V^{\varphi(e)}\Phi_e(\mathsf U/\mathsf V).
\tag{6.12}
```

Every component $e\mid d$, $e>1$, obeys

```math
[\mathrm P]\qquad
S_d\mid\Delta(L)
\Longrightarrow
\Phi_e(\mathsf U,\mathsf V)
\mid\operatorname{Res}_Y(f(Y),\Phi_e(Y)).
\tag{R53}
```

$[\mathrm P]$ More precisely, if both $K$ and $K+e_p$ are legal, using
$K+e_p$ in any proper nonempty subset of the $d$ blocks and $K$ in all other
blocks cannot be integer admissible.  This is the identical unit-cell-defect
exclusion.

*By factoring the mechanical weights across reduced-row blocks, subtracting
the common repeated background modulo $S_d$, and applying the resultant
Bézout identity to each homogeneous cyclotomic component; an identical unit
defect is a unit times a proper positive subsum of $S_d$.*

$[\mathrm O]$ Heterogeneous multi-defect cancellation and a full noncoprime
synthesis remain open.

## 7. Prime-Local And Reciprocal-Norm Structure

Fix a coprime row, a monic integral cap polynomial $Q$, and a prime power
$p^e\parallel D$.

### RBN-R3: tame distinguished branch

Assume $p\nmid un$.  Put

```math
f(X)=X^u-2,
\qquad
h(X)=2X^z-3.
\tag{7.1}
```

Then

```math
[\mathrm P]\qquad \operatorname{Res}(f,h)=\pm D.
\tag{RBN-R3.1}
```

Let $\gamma_p\pmod{p^e}$ be the Knight residue satisfying
$\gamma_p^u\equiv2$ and $\gamma_p^n\equiv3\pmod{p^e}$.  Let
$\alpha\in\mathbb Z_p$ be its unique lift satisfying $\alpha^u=2$, and let
$\theta\in\mathbb Z_p$ be its unique lift satisfying $\theta^n=3$.  Thus

```math
[\mathrm P]\qquad
\alpha^u=2,
\qquad
\theta^n=3,
\qquad
\alpha\equiv\theta\equiv\gamma_p\pmod{p^e}.
\tag{7.3}
```

$[\mathrm N]$ There is no single characteristic-zero $p$-adic element
satisfying both $\gamma^u=2$ and $\gamma^n=3$ exactly.  Confusing the two
lifts is invalid.

Work in common finite extensions containing the required roots of unity and
normalize all extended valuations by $v_p(p)=1$.  If $\mu_m$ denotes the set
of $m$th roots of unity, then

```math
[\mathrm P]\qquad
v_p(h(\alpha\zeta))=0
\quad(\zeta\in\mu_u\setminus\{1\}),
\qquad
v_p(h(\alpha))=e.
\tag{RBN-R3.2}
```

Since $v_p(\operatorname{Res}(f,h))=e$, (RBN-R3.2) says that its entire local
intersection valuation comes from the distinguished root $\alpha$; every
off-diagonal root $\alpha\zeta$ is transverse.  With

```math
d_p=\min\{e,v_p(Q(\gamma_p))\},
\tag{7.4}
```

define the off-diagonal valuation sums by

```math
s_{2,p}=\sum_{\zeta\in\mu_u\setminus\{1\}}v_p(Q(\alpha\zeta)),
\qquad
s_{3,p}=\sum_{\xi\in\mu_n\setminus\{1\}}v_p(Q(\theta\xi)).
\tag{7.5}
```

Then

```math
[\mathrm P]\qquad
\begin{aligned}
a_p&:=\min\{e,v_p(R_2(Q))\}=\min\{e,d_p+s_{2,p}\},\\
b_p&:=\min\{e,v_p(R_3(Q))\}=\min\{e,d_p+s_{3,p}\}.
\end{aligned}
\tag{RBN-R3.3}
```

*By the resultant product formula over the roots $\alpha\zeta$ and
$\theta\xi$: Hensel uniqueness concentrates the row-intersection valuation at
the distinguished root, while the remaining factors contribute the two
off-diagonal sums.*

The theorem supplies no ordering between $a_p$ and $b_p$ and does not cover
wild primes $p\mid un$.

### RBN-R4: clean killers

For every prime $p$, without a tame-prime hypothesis,

```math
[\mathrm P]\qquad
\gcd_{\mathbb F_p[X]}(\overline Q,X^u-2)=1
\Longrightarrow p\nmid R_2(Q).
\tag{RBN-R4.1}
```

If $\mu_p(u,2)$ is the least irreducible-factor degree of $X^u-2$ over
$\mathbb F_p$, then

```math
[\mathrm P]\qquad
\mu_p(u,2)>\deg Q
\Longrightarrow p\nmid R_2(Q).
\tag{RBN-R4.2}
```

*By the resultant common-factor criterion over $\mathbb F_p$; a common factor
must have degree at least $\mu_p(u,2)$, which is impossible when
$\deg Q<\mu_p(u,2)$.*

This is a sufficient criterion only.  It says nothing when $Q$ shares a
low-degree modular factor.

### RBN-R5: tame residue-field diagonal/off-diagonal decomposition

Assume again $p\nmid un$.  Let $\overline\gamma\in\mathbb F_p$ be the
Knight root.  Then

```math
[\mathrm P]\qquad
\gcd_{\mathbb F_p[X]}(X^u-2,X^n-3)
=X-\overline\gamma.
\tag{RBN-R5.1}
```

Define

```math
G_{2,p}=\gcd(\overline Q,X^u-2),
\qquad
G_{3,p}=\gcd(\overline Q,X^n-3).
\tag{7.10}
```

The distinguished factor $X-\overline\gamma$ occurs in both exactly when
$\overline Q(\overline\gamma)=0$.  Put

```math
\epsilon_p=\mathbf1_{\{\overline Q(\overline\gamma)=0\}},
\qquad
G_{2,p}^{\mathrm{off}}=\frac{G_{2,p}}{(X-\overline\gamma)^{\epsilon_p}},
\qquad
G_{3,p}^{\mathrm{off}}=\frac{G_{3,p}}{(X-\overline\gamma)^{\epsilon_p}}.
\tag{7.11}
```

After removing that common factor,

```math
[\mathrm P]\qquad
\gcd(G_{2,p}^{\mathrm{off}},G_{3,p}^{\mathrm{off}})=1.
\tag{RBN-R5.3}
```

Also

```math
[\mathrm P]\qquad
p\mid R_q(Q)\Longleftrightarrow\deg G_{q,p}>0
\quad(q=2,3).
\tag{RBN-R5.4}
```

*By the tame residue-field gcd
$\gcd(X^u-2,X^n-3)=X-\overline\gamma$: removing that unique diagonal factor
leaves coprime off-diagonal gcds, and resultant divisibility is equivalent to a
nonconstant modular gcd.*

This is a residue-field decomposition.  It neither orders the two resultants
nor controls higher prime-power intersection lengths.

## 8. Finite Arithmetic Results

This section deliberately contains only finite evidence that bears directly
on the current low-rank arithmetic interfaces.

### PLC-E1: exhaustive two-Knight cap census

The exact domain is

```math
[\mathrm E]\qquad
n\le60,
\quad
D>0,
\quad
z\le u<2z,
\quad
\gcd(n,u)=1,
\quad
z\ge4,
\tag{PLC-E1.Domain}
```

$[\mathrm E]$ The census includes every legal R51 cap with exactly two maximal
Knight intervals in this domain.  There are
$141$ rows, $738{,}963$ caps, and $2{,}064{,}674$ cap--prime-power records.
All resultants, factorizations, and valuations in the census use exact integer
arithmetic.

```math
[\mathrm E]\qquad
D\nmid R_2(Q_J)
\quad\text{and}\quad
D\nmid R_3(Q_J)
\tag{PLC-E1.SingleResultants}
```

for every tested cap.

*By exhaustive enumeration of every legal two-interval R51 cap in
(PLC-E1.Domain), using exact integer resultants, complete factorization of
$D$, and exact prime-power valuations.*

The local-depth counts are

```math
[\mathrm E]\qquad
\#\{a_p<b_p\}=18{,}093,
\qquad
\#\{a_p>b_p\}=18{,}035,
\qquad
\#\{a_p=b_p\}=2{,}028{,}546.
\tag{PLC-E1.DepthCounts}
```

At cap level, with $G_q=\gcd(D,R_q)$,

```math
[\mathrm E]\qquad
\begin{array}{c|r}
G_2=G_3&703{,}528\\
G_2\mid G_3\text{ properly}&17{,}533\\
G_3\mid G_2\text{ properly}&17{,}854\\
G_2,G_3\text{ incomparable}&48.
\end{array}
\tag{PLC-E1.GcdRelations}
```

$[\mathrm E/\mathrm N]$ Thus neither universal depth ordering, neither cap-gcd
nesting direction, nor local dual-resultant equivalence holds on this finite
population.

Put $c_p=\min\{a_p,b_p\}$.  A **switch-filled** record is one with
$d_p<e=c_p$: the distinguished Knight evaluation is deficient, but
off-diagonal norm contributions fill both resultant depths to the local
modulus.  $[\mathrm E]$ There are $73$ such records.  Other prime powers still
exclude each associated cap.  This shows why a resultant cannot be identified
with evaluation only at the distinguished Knight root.

*By exact recount of the cap--prime-power records using the capped depths
$d_p,a_p,b_p$ and cap-level gcds $G_2,G_3$.*

### Paired-norm killer-set classifier

For

```math
K_q(J)=\{p^e\parallel D:v_p(R_q(Q_J))<e\},
\qquad q\in\{2,3\},
\tag{8.5}
```

the completed classifier on exactly the PLC-E1 records found

```math
[\mathrm E]\qquad
K_2(J)\cap K_3(J)\ne\varnothing
\quad\text{for all }738{,}963\text{ caps}.
\tag{8.6}
```

Thus every tested cap has at least one prime power at which both norm
projections are deficient.  This is stronger finite evidence than separate
global deficiencies, but it is not an all-row theorem and does not choose a
canonical prime.

Call a deficient prime-power record a **mod-$p$ killer** when its resultant
valuation is $0$, and a **higher-Hensel-depth killer** when that valuation lies
strictly between $0$ and $e$.  $[\mathrm E]$ Across all local records, the
classifier counted $1{,}998{,}219$ mod-$p$ killers and $7{,}553$
higher-Hensel-depth killers for $R_2$, and $1{,}998{,}601$ mod-$p$ killers and
$7{,}462$ higher-Hensel-depth killers for $R_3$.  These counts overlap heavily
and are descriptive only.

The paired classifier is complete and exact on the declared PLC-E1 source
population.  It makes no claim outside that finite domain.

*By intersecting the two exact deficient-prime-power sets for every one of the
$738{,}963$ enumerated caps and classifying each deficient valuation by its
depth.*

## 9. Guardrails And Scope Boundaries

No theorem family is imported merely by naming it.  The following statements
are the exact boundaries needed to interpret this packet.

1. $[\mathrm P]$ The abstract cokernel, carry class, weighted source,
   canonical rooted numerator, and Knight evaluation are coordinates of one
   obstruction class.  $[\mathrm N]$ Apparent simultaneous rarity among them
   is not independent evidence.
2. $[\mathrm N]$ The weighted Green gauge does not preserve simple
   representatives.  Positivity, sparse support, bounded carries, and signs
   require a separate representative-transfer theorem.
3. $[\mathrm P/\mathrm I]$ WU-R19 proves lift-zero phasewise on the final
   hypothetical-cycle domain.  Terminal positive lift and nonzero physical
   carry are not live degrees of freedom there.
4. $[\mathrm N]$ Vanishing physical carry does not imply that the legal bridge
   $L$ vanishes.
5. $[\mathrm N]$ A uniform two-Knight-interval size-only resultant inequality
   is false.
6. $[\mathrm N]$ Exact mechanical-address continuation does not supply a
   row-uniform bound on $C_B$.
7. $[\mathrm N]$ The scalar inequality
   $\mathscr E(U;R)\ge\varepsilon$ is not an established uniform late-prefix
   mechanism.  Only the exact coupled suffix identity
   (WU-R18.Suffix) is imported.
8. $[\mathrm N]$ Raw bridge support does not control signed carry support, and
   endpoint support does not uniformly compress the full Laurent relation.
9. $[\mathrm E/\mathrm N]$ On the exact PLC-E1 population, neither
   $a_p\le b_p$ nor $b_p\le a_p$ is universal, and neither cap-gcd nesting
   direction is universal.  RBN-R3 and RBN-R5 provide decomposition, not an
   ordering.
10. $[\mathrm N]$ A single characteristic-zero $p$-adic element cannot satisfy
    both $\gamma^u=2$ and $\gamma^n=3$.  The separate lifts $\alpha$ and
    $\theta$ must be used.
11. $[\mathrm N]$ A circuit or Graver theorem must declare a finite exponent
    lattice and prove preservation of bridge legality.  The phrase “Graver
    basis of $(Y^u-2,Y^n-3)$” is not by itself a legal inverse theorem.
12. $[\mathrm E]$ The finite census proves nothing on untested rows without a
    symbolic theorem.
