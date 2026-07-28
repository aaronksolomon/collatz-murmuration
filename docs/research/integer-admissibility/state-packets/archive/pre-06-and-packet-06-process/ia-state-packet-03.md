# Integer Admissibility — State Packet 03

Status: task-neutral theory, empirical, and accepted-program state packet
Current through: 2026-07-20

Included result state: SP-R1--SP-R37 and SP-N1; WU-R1--WU-R20 and
WU-E3--WU-E4; RE-R1--RE-R6; RBN-R1--RBN-R12; CBR-R1--CBR-R19,
CBR-C1--CBR-C2, and CBR-E1--CBR-E2; PLC-E1; ER1--ER4, ER9, and ER10.
Unpromoted conjectures, work orders, and probe interpretations are excluded.

## Program Context

The accepted organizing framework is the **Resonant Extension**, the decorated
cyclic integral extension proved by RE-R1--RE-R6.  The canonical-boundary
module CBR-R2--CBR-R19 supplies legal inversion, nested layers,
positive/full-support repayment, all-gap packing, boundary energy, unit-free
row-uniform complexity, exact low-height span contraction, CRT pin--lift
coordinates, and closest-row localization.  Canonical results files and the
theory and empirical indexes govern mathematical status.

CBR-R1 disproves the earlier all-legal direct loss bounds.  CBR-C2 separately
disproves the provisional universal span--pin rearrangement inequality, even
after restoring actual span orientation on the declared finite sample.  For a
hypothetical least-period integer-admissible bridge with $M(L)\le2$,
CBR-R16--CBR-R19 instead give an exact positive pin--lift circuit, signed
defect-block restrictions, the closest-row identity
$n=\lceil u\log_2 3\rceil$, short mechanical grammar for $u\ge67$, and
bounded determining windows.  These results do not yet exclude that branch.
The $M(L)\ge3$ coprime branch and the noncoprime cyclotomic cofactor isolated
by RBN-R12d also remain open.

RBN-R10 excludes every legal two-Knight cap on the hypothetical-cycle domain
under the stated Hercher--Barina import.  RBN-R8--RBN-R9 apply only when every
nonzero coefficient is a $3$-adic unit; CBR-R8 is the separate unit-free
canonical-boundary theorem. ABC, selector, RLL, word-floor, first-loss, and
reciprocal-cut results remain reusable only under their proved connectors.

```math
[\mathrm P]=\text{repository proved},\quad
[\mathrm I]=\text{imported proved},\quad
[\mathrm C]=\text{conditional},\quad
[\mathrm E]=\text{finite empirical},\quad
[\mathrm{CAP}]=\text{computer-assisted proved},\quad
[\mathrm O]=\text{open},\quad
[\mathrm N]=\text{negative/non-mechanism}.
```

Here $[\mathrm P/\mathrm I]$ means a repository proof using an imported
theorem, and $[\mathrm E/\mathrm N]$ means finite empirical evidence for a
stated non-mechanism.  A tagged display carries one complete canonical result
code.  Definitions, synthesis displays, and imported statements without a
repository result code are untagged.

## 1. Cycle, Row, And Exact-Return Coordinates

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2}.
```

For a rooted word $w=(w_0,\ldots,w_{n-1})$, write
$T_w=T_{w_{n-1}}\circ\cdots\circ T_{w_0}$. A row $(n,u)$ is the set of rooted
length-$n$ binary words with $u$ one-bits; roots related by cyclic rotation
remain distinct, and $w^{(j)}$ denotes the rotation beginning at phase $j$.

```math
w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n,
\qquad
u=|w|_1,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

```math
2^nT_w(x)=3^ux+\rho(w),
\qquad
X_j=\frac{\rho_j(w)}D,
\qquad
m(w)=\min_jX_j.
```

For a hypothetical integer cycle, $x_{\min}:=\min_jX_j=m(w)$ is its least
coordinate. Also put

```math
\Lambda_{n,u}=\frac{2^n}{3^u}>1.
```

$\rho_j$ denotes the translation numerator of the rotation rooted at phase
$j$. The rational cyclic profile satisfies

```math
X_{j+1}=a_{w_j}X_j+\frac{w_j}{2},
\qquad
a_0=\frac12,
\quad
a_1=\frac32.
```

Let $R_j\in[0,2^n)$ be the unique parity-cylinder residue of the same rooted
word. Put

```math
E_j=DR_j-\rho_j,
\qquad
T_{w^{(j)}}(R_j)-R_j=-\frac{E_j}{2^n}.
```

```math
[\mathrm P/\mathrm I]\qquad
D\mid\rho_j
\Longleftrightarrow
X_j\in\mathbb Z_{>0}
\Longleftrightarrow
X_j=R_j+2^n\upsilon_j\quad(\upsilon_j\in\mathbb Z_{\ge0})
\Longleftrightarrow
\text{the prescribed positive integer cycle}.
\tag{CRF-F2}
```

On this integral branch,

```math
E_j=-D2^n\upsilon_j,
\qquad
T_{w^{(j)}}(R_j)-R_j=D\upsilon_j.
```

Thus $E_j=0\Longleftrightarrow R_j=X_j\Longleftrightarrow\upsilon_j=0$ is the
**lift-zero** case at the selected root, not the general integer-cycle
criterion. Divisibility in (CRF-F2), unlike lift-zero, is rotation invariant.
Equivalently, the integer coefficient matrix $A_w$ of the $n$ cyclic branch
equations has

```math
[\mathrm P]\qquad
\operatorname{SNF}(A_w)=\operatorname{diag}(1,\ldots,1,D).
\tag{CRF-F3}
```

*CRF-F2, CRF-F3 by affine branch composition, parity-cylinder uniqueness, rotation of
the fixed-point equation, and the cyclic Smith reduction of $A_w$.*

Every positive integer cycle also satisfies the global torus closure identity

```math
[\mathrm P]\qquad
\prod_{j:X_j\ \mathrm{odd}}\left(1+\frac1{3X_j}\right)
=\frac{2^n}{3^u}=\Lambda_{n,u},
```

equivalently
$\sum_{j:X_j\ \mathrm{odd}}\log_2(1+1/(3X_j))=\log_2\Lambda_{n,u}$.

*By the Torus Cycle Closure Equation: multiply the odd-step ratios
$(3X_j+1)/X_j$ around one period and telescope the powers of two.*

The exact integral-lift defect at phase $j$ is

```math
\mathfrak d_j
=
\operatorname{dist}\!\left(
T_{w^{(j)}}(R_j)-R_j,\ D\mathbb Z_{\ge0}
\right)
=
2^{-n}\min_{k\ge0}|E_j+D2^nk|.
```

Define the scale-free integral-return quality

```math
Q_j^{\mathrm{int}}
=
\log_2
\frac{\min(R_j,T_{w^{(j)}}(R_j))}{\mathfrak d_j},
```

with $Q_j^{\mathrm{int}}=+\infty$ when $\mathfrak d_j=0$.

For comparison with existing near-return screens, define the **lift-zero
quality**

```math
Q_j
=
\log_2
\frac{\min(R_j,T_{w^{(j)}}(R_j))}
{|T_{w^{(j)}}(R_j)-R_j|},
```

with $Q_j=+\infty$ when $E_j=0$. For $E_j\ne0$, (CRF-F2) gives

```math
Q_j
=
\log_2\frac{2^n\min(R_j,T_{w^{(j)}}(R_j))}{|E_j|}.
```

This $Q_j$ measures closeness of the least representative to lift-zero; it is
not a general exact-cycle criterion when $\upsilon_j>0$. No threshold separating
“near” and “far” is canonical yet. A cycle-facing inverse theorem should use
$Q_j^{\mathrm{int}}$, or first prove a selected-root lift-zero interface such
as the one in CRF-F8.

The trivial positive cycle is $\{1,2\}$, with least parity length $2$.
“Nontrivial” excludes it.

## 2. Finite Front And Near-Critical Rows

```math
\varepsilon=n-u\log_2 3>0.
```

```math
[\mathrm I]\qquad
x_{\min}>2^{71}
```

for a nontrivial positive cycle, using the verified Collatz basin below
$2^{71}$.

*By Barina's exhaustive verification below $2^{71}$: a cycle meeting that
basin reaches the trivial cycle.*

The repository AB-envelope/continued-fraction certificate gives

```math
[\mathrm P/\mathrm I]\qquad
n\le114{,}208{,}327{,}603
\Longrightarrow
\text{no nontrivial positive cycle}.
\tag{CB-R8}
```

*By CB-R8: the exact AB envelope and continued-fraction certificate underlying
(CB-R8), followed by Barina's imported basin bound stated above.*

The certificate is exact for its direct envelope. The next upper
semiconvergent is

```math
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991}.
```

An independent Hercher--Barina import gives the stronger numerical front

```math
[\mathrm I]\qquad
n>2.179\cdot10^{11}
```

for any nontrivial positive cycle.

Two additional imported cycle restrictions are available:

```math
[\mathrm I]\qquad
\text{every nontrivial positive cycle has at least }92\text{ local minima},
```

and, using the same Barina verification through $2^{71}$,

```math
[\mathrm I]\qquad
\text{every nontrivial positive cycle has more than }1.375\times10^{11}
\text{ odd elements.}
```

*By Hercher's local-minimum and odd-member theorems, with Barina's verified
range supplying the $3\cdot2^{69}$ hypothesis for the odd-member bound.*

The unresolved asymptotic rows are the upper rational approximants to
$\log_2 3$, where $\varepsilon$ is exceptionally small.

## 3. AB Minimax And Canonical Bridge

Assume the AB strip

```math
z\le u<2z.
```

Put $A=10$, $B=110$. The AB necklace has $2z-u$ copies of $A$ and $u-z$
copies of $B$ in upper mechanical order, meaning that their cyclic prefix
counts differ from the proportional counts by less than one. In odd-step gap
coordinates,

```math
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
\in\{0,1\},
\tag{AB-R6}
```

*By differencing consecutive mechanical floors; the increment is binary
because $0<z/u<1$.*

```math
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
M_{u,z}=\sum_{t=0}^{u-1}\omega_t,
\qquad
m_A=\frac{M_{u,z}}D.
\tag{CRF-F5}
```

*By substituting the mechanical gaps into the exact rooted-numerator formula
at its canonical trough.*

For every word in the row, with equality precisely for the mechanical AB
necklace up to rotation,

```math
[\mathrm P]\qquad
m(w)\le m_A.
\tag{AB-R8}
```

*By eliminating zero defects and long one-runs through local ascents, then
using mechanical balancing to characterize equality.*

For a rooted word, let $\gamma_t$ be the number of zero steps following its
$t$-th one and put $P(t)=\sum_{s<t}\gamma_s$. A **maximum-walk root** is a
rotation for which
$P(t)\le\lfloor tz/u\rfloor$ for $0\le t\le u$; if several roots qualify, the
canonical root $r_{\mathrm{AB}}$ is the one minimizing the rooted numerator
$F_i$. Its bridge is

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t,
\tag{CRF-R6}
```

*By the maximum-walk prefix inequalities, with telescoping of
$\gamma_t=a_t+L_t-L_{t+1}$ and the endpoint conditions $L_0=L_u=0$.*

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
P(t)=\left\lfloor\frac{tz}{u}\right\rfloor-L_t.
```

Conversely, every integer array satisfying (CRF-R6) reconstructs by
(CRF-R6) a unique legal maximum-walk-rooted gap word and hence a
rooted parity word. Older
results and work ledgers may denote $\boldsymbol\gamma=(\gamma_t)_t$ by
$g=(g_t)_t$; the symbol $g_j$ below is reserved for the closure gap.

Its canonical numerator and rooted loss are

```math
F(L)=\sum_{t=0}^{u-1}\omega_t2^{-L_t},
\qquad
\Delta(L)=M_{u,z}-F(L),
\tag{CRF-R1}
```

```math
[\mathrm P]\qquad
\Delta(L)
=
\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t,
\tag{CRF-R3}
```

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\Delta(L)\equiv M_{u,z}-D\pmod{2D}.
\tag{CRF-R4}
```

*CRF-R1, CRF-R3, CRF-R4 by substituting the legal-bridge reconstruction into the
translation numerator, expanding $1-2^{-L_t}$ by dyadic superlevels, and reducing the
integer-admissibility congruence modulo $2D$.*

For the rooted AB loss and the rotation-competition loss,

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)=\Delta(L),
\qquad
\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
=
F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)-\rho_{\min}([\boldsymbol\gamma]),
```

there is an exact total-loss decomposition

```math
[\mathrm P]\qquad
M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+
\Delta_{\mathrm{rot}}(\boldsymbol\gamma).
\tag{CRF-R14}
```

*By adding the loss from the mechanical numerator to the canonical root and
the loss from that root to the minimum over rotations.*

Hence any least-period nontrivial positive cycle must satisfy the cycle-facing
loss bound

```math
[\mathrm P/\mathrm I]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+
\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
\le
D(m_A-2^{71}),
\tag{CRF-R15}
```

*By CRF-R14 and Barina's imported lower bound on every coordinate of a
hypothetical nontrivial cycle.*

If $p=\min\{t:L_t>0\}$, then

```math
[\mathrm P]\qquad
L_p=1,
\quad
a_{p-1}=1,
\quad
v_2(\Delta(L))
=
\left\lfloor\frac{pn}{u}\right\rfloor-1.
\tag{CRF-R16}
```

Writing

```math
r_{u,z}=(M_{u,z}-D)\bmod 2D = 2r_0,
\qquad
e=\left\lfloor\frac{pn}{u}\right\rfloor-1,
```

every admissible loss has

```math
\Delta(L)=r_{u,z}+2jD=2(r_0+jD),
\qquad
j\in\mathbb Z_{\ge0},
```

and exact admissibility forces the first-loss-cylinder congruence

```math
[\mathrm P]\qquad
j\equiv \eta_e^{\mathrm{band}}+2^{e-1}\pmod{2^e},
\qquad
\eta_e^{\mathrm{band}}\equiv-r_0D^{-1}\pmod{2^e},
```

when $e\ge1$. In particular $p=1$ is inadmissible in the IA AB strip, and any
candidate integer

```math
x=\frac{F(L)}D
```

lies in the pinned prefix cylinder

```math
[\mathrm P]\qquad
x\equiv D^{-1}M_{u,z}\pmod{2^e}.
\tag{CRF-R17}
```

*CRF-R16, CRF-R17 by isolating the unique least-valuation summand, then
combining it with the loss progression and the CRF-R4 residue band.*

## 4. Green Response, Contact Mass, And Local Ladder

At odd-step root $i$, let $P_i(t)$ be the zero-gap prefix sum of the rotation
beginning at $i$, and define the candidate and mechanical rooted numerators

```math
F_i(\boldsymbol\gamma)
=
\sum_{t=0}^{u-1}2^{t+P_i(t)}3^{u-1-t},
\qquad
A_i=F_i(a).
```

Thus $A_i$ retains its canonical glossary meaning as the mechanical rooted
numerator. Put $\alpha_i=A_i/D$, $x_i=F_i(\boldsymbol\gamma)/D$, and

```math
y_i=2^{-L_i}x_i,
\qquad
Z_i=\alpha_i-y_i.
```

```math
[\mathrm P]\qquad
2^{a_i+1}Z_{i+1}=3Z_i+(1-2^{-L_i}).
```

For the cyclic Green inverse $\mathcal G_a^{-1}$,

```math
[\mathrm P]\qquad
Z
=
\sum_{h\ge1}2^{-h}
\mathcal G_a^{-1}\mathbf1_{\{L\ge h\}}.
\tag{CRF-R35}
```

Here $\mathcal G_a$ is the cyclic linear operator
$(\mathcal G_a Z)_i=2^{a_i+1}Z_{i+1}-3Z_i$; positivity of $D$ makes its cyclic
inverse unique.

Thus bridge superlevel intervals are exact response sources; response
superposes before taking minima, gauges, or modular conditions.

At the canonical mechanical trough,

```math
\pi_0(t)=\frac{\omega_t}{M_{u,z}},
\qquad
\frac{m(L)}{m_A}
\le
Q_{2,\pi_0}(L)
:=
\sum_t\pi_0(t)2^{-L_t}.
\tag{WFE-W8}
```

Define $m(L):=m(w_L)$ for the rooted word $w_L$ reconstructed from the legal
bridge $L$.

With

```math
Q_2(L)=\sum_t2^{-L_t},
\qquad
S_u(\Lambda)=\sum_{t=0}^{u-1}\Lambda^{t/u}.
```

The exact dyadic bridge-mass ceiling is

```math
[\mathrm P]\qquad
\frac{m(L)}{m_A}
\le Q_{2,\pi_0}(L)
<\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}Q_2(L).
\tag{WFE-W1}
```

*By the CRF-R35 Green representation and CRF-R36's strict mechanical
Green-column bound, summed over the dyadic bridge source.*

```math
[\mathrm P]\qquad
Q_2(L)=\sum_{h\ge1}2^{-h}|\{t:L_t<h\}|,
\tag{WFE-W2}
```

*By the finite dyadic layer-cake identity applied pointwise to
$2^{-L_t}$ and then summed over bridge positions.*

If the binary word has $k$ cyclic one-runs, then

```math
[\mathrm P]\qquad
Q_2(L)<4k.
\tag{WFE-W10}
```

*By compressing each positive bridge plateau to its entering one-run and
summing the resulting strict dyadic geometric bounds.*

The weighted low-height localization sharpened from the mechanical weight
$\pi_0(t)=\omega_t/M_{u,z}$ is:

```math
[\mathrm P]\qquad
Q_{2,\pi_0}(L)
=
\sum_{h\ge1}2^{-h}\mu_0(E_h(L)),
\qquad
\mu_0(E)=\sum_{t\in E}\pi_0(t),
\quad
E_h(L)=\{t:L_t<h\}.
\tag{WFE-W9}
```

Thus for every $H\ge1$ and $0\le\eta\le1$,

```math
[\mathrm P]\qquad
\mu_0(E_H(L))\le\eta
\Longrightarrow
\frac{m(L)}{m_A}
\le
\eta+(1-\eta)2^{-H},
```

and conversely, if $Q_{2,\pi_0}(L)\ge\kappa>2^{-H}$, then

```math
[\mathrm P]\qquad
\mu_0(E_H(L))
\ge
\frac{\kappa-2^{-H}}{1-2^{-H}}.
```

This is the exact weighted localization principle for forcing substantial
mechanical mass into low bridge height.

*CRF-R35, WFE-W8, WFE-W9 by subtracting the candidate and mechanical cyclic
recurrences, applying the positive-$D$ Green inverse, and expanding the
normalized mechanical measure by dyadic superlevels.*

The $\rho$ local-ladder program uses
$\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma)$ and

```math
[\mathrm P]\qquad
2^{\gamma_i+1}F_{i+1}=3F_i+D.
\tag{RLL-R1}
```

The balanced mechanical necklace globally maximizes
$\rho_{\min}([\boldsymbol\gamma])$. An oriented unit
transfer

```math
\gamma_q\mapsto \gamma_q-1,
\qquad
\gamma_{q-1}\mapsto \gamma_{q-1}+1
```

strictly increases $\rho_{\min}([\boldsymbol\gamma])$ exactly when

```math
\widetilde F_q>2\min_i\widetilde F_i,
\qquad
\widetilde F_i:=F_i-3^{u-1}.
\tag{RLL-R3}
```

Here $\widetilde F_i$ is the canonical local-ladder shifted numerator; older
RLL documents may denote it by $A_i$. It is distinct from the mechanical
numerator $A_i$ in (CRF-R35).

```math
[\mathrm P]\qquad
\gcd(u,z)=1, \boldsymbol\gamma\text{ nonbalanced}
\Longrightarrow
\text{such an ascent exists}.
\tag{RLL-R5}
```

The general primitive mixed zero-return local-ladder case remains open. These
Archimedean ascent coordinates do not themselves impose $D\mid F_i$.

*RLL-R1, RLL-R3, RLL-R5 by the exact cyclic numerator recurrence, the
oriented-transfer comparison, and the proved coprime nonbalanced ascent
theorem.*

## 5. Exact Floor Boundary: A Non-Mechanism

Let $m_{\min}(n,u)=\min_w m(w)$ over the row. Its exact value is clumped:

```math
[\mathrm I]\qquad
m_{\min}(n,u)
=
m(1^u0^z)
=
\frac{3^u-2^u}{D}
=
\frac{1-(2/3)^u}{2^\varepsilon-1}.
\tag{WFE-W7}
```

Along near-critical rows with $u\asymp n$ and $\varepsilon\to0$,

```math
m_A=\Theta\!\left(\frac{u}{\varepsilon}\right),
\qquad
\frac{m_{\min}}{m_A}=\Theta\!\left(\frac1n\right).
```

Hence no universal nonempty word class can improve the relative-floor
exponent beyond the fixed-row minimum. For the available verified-basin
ceiling $X_{\mathrm{known}}=2^{71}$, define

```math
\varepsilon_{\min}(u;X_{\mathrm{known}})
=
\log_2\!\left(
1+\frac{1-(2/3)^u}{X_{\mathrm{known}}}
\right).
```

```math
[\mathrm N]\qquad
0<\varepsilon\le\varepsilon_{\min}(u;X_{\mathrm{known}})
\Longrightarrow
m(w)\ge X_{\mathrm{known}}
\quad\text{for every word }w.
```

In this terminal critical regime, floor size plus a fixed finite basin
excludes no word.

For bounded cyclic one-run count $k$ along a near-critical family with
bounded $\Lambda_{n,u}$,

```math
[\mathrm P]\qquad
\frac{m(w)}{m_A}=O\!\left(\frac{k}{n}\right).
\tag{WFE-W5}
```

This is useful before the terminal cutoff, but not a terminal exact-return
obstruction.

*WFE-W7, WFE-W5 by direct evaluation of the imported clumped-word row minimum,
its near-critical asymptotic, and the cyclic partial-product bound for words
with $k$ one-runs.*

## 6. Parity Cylinder, Carry Cocycle, And Low Entry

Every finite word is realized by one integer residue class modulo $2^n$:

```math
[\mathrm P]\qquad
x\text{ follows }w
\Longleftrightarrow
x\equiv R(w)\pmod{2^n}.
```

Thus finite integer realizability is not an exclusion mechanism.

Put $H=2^{n-1}$. For rotations,

```math
R_{j+1}=T_{w_j}(R_j)+\kappa_jH,
```

```math
[\mathrm P]\qquad
\kappa_j\in
\begin{cases}
\{0,1\},&w_j=0,\\
\{-2,-1,0,1\},&w_j=1.
\end{cases}
```

Define

```math
g_j=\frac{R_j-X_j}{H}=\frac{E_j}{DH}.
```

```math
[\mathrm P]\qquad
g_{j+1}=a_{w_j}g_j+\kappa_j,
\qquad
g_{j+n}=g_j.
```

Lift-zero at phase $j$ is $g_j=0$. General integral return is instead

```math
[\mathrm P/\mathrm I]\qquad
g_j=-2k_j\in2\mathbb Z_{\le0}
\quad\text{at one/every phase}.
```

A quantitative separation of noncycle periodic solutions from this even
nonpositive lift lattice would be a direct far-return theorem. Merely bounding
nonzero $|g_j|$ cannot exclude lifted integer cycles.

Write the rooted cylinder residue

```math
R=\sum_{t=0}^{n-1}\ell_t2^t.
```

The exact triangular-address construction gives quotients
$q_t^{\mathrm{tri}}$ from the lower address bits and gives

```math
[\mathrm P]\qquad
\ell_t\equiv w_t-q_t^{\mathrm{tri}}\pmod2.
```

For a cap $B<n$,

```math
[\mathrm P]\qquad
R<2^B
\Longleftrightarrow
\ell_t=0\quad(B\le t<n).
\tag{SP-R1}
```

*By iterating the triangular address recurrence and reading the zero-tail
condition modulo the matching power of two.*

Let $q_0=R$ and $q_{t+1}=T_{w_t}(q_t)$ be the integer shadow. On the
zero-address suffix, the triangular quotients in (SP-R1) coincide with this
shadow. Therefore

```math
[\mathrm P]\qquad
w_t\equiv q_t\pmod2,
\qquad
q_{t+1}=T_{w_t}(q_t),
\tag{SP-R2}
```

*By parity-cylinder uniqueness and forward iteration from the integral
zero-tail address.*

Thus the suffix is an actual integer Collatz itinerary. If

```math
s_t=\sum_{i=B}^{B+t-1}w_i,
\qquad
P_t=\frac{3^{s_t}}{2^t},
\qquad
\delta_B=X_B-q_B,
```

then

```math
[\mathrm P]\qquad
X_{B+t}=q_{B+t}+P_t\delta_B.
\tag{SP-R4}
```

*By exact affine composition along the pinned zero-address suffix.*

The whole-cycle version of (SP-R4) is obtained by putting

```math
\delta_{\mathrm{cyc}}=1-\frac{3^u}{2^n}=\frac D{2^n},
\qquad
\Delta_{\mathrm{sh}}=T_w(R)-R,
\qquad
E_{\mathrm{sh}}=\frac{\Delta_{\mathrm{sh}}}{\delta_{\mathrm{cyc}}},
\qquad
A_t^{\mathrm{hom}}=\prod_{m<t}a_{w_m}.
```

Then

```math
[\mathrm P]\qquad
X_t=q_t+A_t^{\mathrm{hom}}E_{\mathrm{sh}}
\quad(0\le t\le n).
\tag{SP-R5}
```

On the integral branch (CRF-F2), the cycle-lift corollary gives
$X_j=R_j+2^n\upsilon_j$ with $\upsilon_j\ge0$ at every cyclic root. Lift-zero at the
selected root is $E_{\mathrm{sh}}=0$. The superscript distinguishes the
homogeneous multiplier $A_t^{\mathrm{hom}}$ from the mechanical numerator
$A_i$ in Section 4.

*SP-R5 by induction on $t$: the rational profile and integer shadow follow the
same affine branches.*

Low entry alone gives only

```math
[\mathrm P]\qquad
q_B<2^{2B}.
\tag{SP-R3}
```

*By reducing the affine suffix identity modulo its terminal power and
isolating the singleton residue class.*

Placing $q_B$, $\delta_B$, or the phase of the profile minimum on the floor
scale requires additional selector/contact hypotheses.

For every fixed $0<\alpha<1$, an effective two-logarithm bound and the AB
envelope imply, for all sufficiently large hypothetical cycle words at the
canonical AB root,

```math
[\mathrm P/\mathrm I]\qquad
R<2^{B(n)},
\quad
\ell_t=0\ (B(n)\le t<n),
\quad
B(n)\ge\alpha n.
\tag{CRF-F8}
```

Here $0<\alpha<1$ and $\alpha n\le B(n)\le n$ eventually. The full-tail
singleton conclusion below uses $\alpha<1/3$.

For $B(n)=\lceil n/4\rceil$ and $n\ge505$, the full terminal suffix is pinned:

```math
[\mathrm P/\mathrm I]\qquad
X_B=q_B=r_2(w_B\cdots w_{n-1}).
```

Here $r_2(s)\in[0,2^{|s|})$ is the unique parity-cylinder residue of the
finite suffix word $s$.

Indeed, the imported explicit Rhin two-logarithm estimate
$\Lambda=n\log2-u\log3>\exp[-13.3(0.46057+\log u)]$, the AB envelope, and
$u<n/\log_2 3$ give $m_A<0.211n^{14.3}$; this is below
$2^{\lceil n/4\rceil}$ for every $n\ge505$.

*CRF-F8 by combining the SP-R1--SP-R2 address equivalence, SP-R4 suffix
propagation, SP-R5 global shadow identity, and the explicit Rhin estimate.*

## 7. Established Arithmetic Compression

### Zero and singleton bridge

```math
[\mathrm P/\mathrm I]\qquad
L=0
\Longrightarrow
\text{no least-period nontrivial positive cycle}
\tag{CRF-F7}
```

using Knight's high-cycle theorem in coprime rows and primitivity in repeated
rows.

*CRF-F7 by Knight's high-cycle theorem in coprime rows; in repeated rows the
mechanical necklace is a proper power, contradicting CRF-F6 primitivity.*

```math
[\mathrm P/\mathrm I]\qquad
L=e_p
\Longrightarrow
\text{no nontrivial positive cycle}.
\tag{CRF-R45}
```

Here $e_p$ is the bridge with value $1$ at phase $p$ and $0$ elsewhere.

The singleton proof uses geometric-cofactor divisibility for
$\gcd(n,u)>1$, and Knight-order sparse polynomials, dual nonzero resultants,
explicit exponential bounds, and the finite cycle front for $\gcd(n,u)=1$.
It does not show that bridge rank is a general induction parameter.

*CRF-R45 by combining noncoprime geometric-cofactor divisibility with the
coprime sparse-polynomial/resultant argument and finite front CB-R8.*

More generally, the cycle-facing weighted-support budget gives

```math
[\mathrm P/\mathrm I]\qquad
\sum_{t:L_t>0}\omega_t
\le
2M_{u,z}\!\left(1-\frac{2^{71}}{m_A}\right),
```

and therefore, with $s(L)=|\{t:L_t>0\}|$ and
$S_u(\Lambda)=\sum_{j=0}^{u-1}\Lambda^{j/u}$,

```math
[\mathrm P/\mathrm I]\qquad
s(L)
<
4S_u(\Lambda_{n,u})\!\left(1-\frac{2^{71}}{m_A}\right).
```

So any row satisfying

```math
4S_u(\Lambda_{n,u})\!\left(1-\frac{2^{71}}{m_A}\right)\le r+1
\tag{CRF-R32}
```

forces physical support size $s(L)$ at most $r$; in particular the thresholds
$r=0,1,2$ reduce the cycle problem to support size $0$, $1$, or $2$
respectively. This does not bound token rank or Knight-interval rank.

*CRF-R32 by combining CRF-R3 superlevel loss, the CRF-R14--CRF-R15 total-loss
bound, and the row-weight lower bound encoded by $S_u(\Lambda_{n,u})$.*

### Mixed-radix contact bridge

For a finite word $W$, define its cylinder pair
$\mathcal C(W)=(R(W),H(W))$, where $R(W)$ is its least binary parity-cylinder
residue and $H(W)=T_W(R(W))$ is its least ternary endpoint. For $W=UV$, the
exact composition law gives unique lifts

```math
a_{\mathrm{bin}}
\equiv(R(V)-H(U))3^{-u_U}\pmod{2^{n_V}},
\qquad
b_{\mathrm{ter}}
=\frac{H(U)+3^{u_U}a_{\mathrm{bin}}-R(V)}{2^{n_V}},
```

with

```math
R(UV)=R(U)+2^{n_U}a_{\mathrm{bin}},
\qquad
H(UV)=H(V)+3^{u_V}b_{\mathrm{ter}}.
\tag{CRF-R24}
```

Under $b_{\mathrm{ter}}=0$ and $3^{u_U}>2^{n_V}$,
CRF-R24 forces

```math
a_{\mathrm{bin}}=0,
\qquad
H(U)=R(V),
\qquad
\mathcal C(UV)=(R(U),H(V)).
\tag{CRF-R25}
```

Then any closing prefix $P$ of length $B$ and weight $k$ is pinned to

```math
\rho(P)=\Xi(U,V):=2^BR(U)-3^kH(V).
\tag{CRF-R26}
```

A nonzero legal completion requires $0<\Xi(U,V)<A_{\mathrm{pref}}$, where
$A_{\mathrm{pref}}$ is the corresponding mechanical prefix numerator, and
has residual $K_B=A_{\mathrm{pref}}-\Xi(U,V)$; the same unique
least-valuation and prefix-support argument used in
(CRF-R16)--(CRF-R17) applies.

*CRF-R24, CRF-R25, CRF-R26 by the exact lift formulas, their no-lift
consequence, and cross-determinant completion.*

### Noncoprime repeated blocks

Let $d=\gcd(n,u)>1$, $n=dn_0$, $u=du_0$,

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
S_d=\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}.
```

Decompose $L$ into legal bridges $K^{(j)}$ of the reduced row $(n_0,u_0)$.
Then

```math
[\mathrm P]\qquad
\Delta(L)
=
\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}\Delta_0(K^{(j)}),
\tag{CRF-R48}
```

Integer admissibility also requires

```math
S_d\mid\Delta(L).
```

After subtracting a repeated background $K$, put

```math
\delta_j=\Delta_0(K^{(j)})-\Delta_0(K),
\qquad
f(Y)=\sum_{j=0}^{d-1}\delta_jY^j.
```

```math
[\mathrm P]\qquad
S_d\mid\Delta(L)
\Longleftrightarrow
f(\mathsf U\mathsf V^{-1})\equiv0\pmod{S_d}.
\tag{CRF-R49}
```

Identical unit defects in any nonempty proper subset of repeated blocks are
excluded, for an arbitrary common background. More generally, each
cyclotomic component gives

```math
[\mathrm P]\qquad
\Phi_e(\mathsf U,\mathsf V)
\mid
\operatorname{Res}_Y(f(Y),\Phi_e(Y))
\qquad(e\mid d, e>1).
\tag{CRF-R53}
```

Here $\Phi_e(Y)$ is the ordinary cyclotomic polynomial and
$\Phi_e(\mathsf U,\mathsf V)
=\mathsf V^{\varphi(e)}\Phi_e(\mathsf U/\mathsf V)$ is its homogeneous
specialization.

Zero component resultants classify exact cyclotomic support, not failure of
the component decomposition. Heterogeneous multi-defect cancellation remains
open.

*CRF-R48, CRF-R49, CRF-R53 by block-loss decomposition, subtraction of the
repeated background through the defect polynomial, and cyclotomic projection.*

### Coprime Knight order

Assume $\gcd(n,u)=1$ and define

```math
r_t=tz\bmod u,
\qquad
H_{r_t}=L_t.
```

Choose integers $q_{\mathrm K},k_{\mathrm K}$ with
$q_{\mathrm K}u-k_{\mathrm K}n=1$ and put
$\gamma=2^{q_{\mathrm K}}3^{-k_{\mathrm K}}\pmod D$.

If $[a_j,b_j]$ are the maximal constant-height runs of $H_r$, let
$\kappa_{\mathrm K}(L)$ be their number. The exact endpoint derivative has
$2\kappa_{\mathrm K}(L)$ terms:

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\sum_j
\left(
\gamma^{-a_j-uH_{a_j}}
-
\gamma^{-(b_j+1)-uH_{a_j}}
\right)
\equiv0\pmod D,
\tag{CRF-R50}
```

where

```math
\gamma^u\equiv2,
\qquad
\gamma^n\equiv3
\pmod D.
```

For the legal cap family

```math
L_t=\mathbf1_J(r_t),
\qquad
\varnothing\ne J\subseteq\{1,\ldots,z-1\},
```

with $J$ the union of $k$ rank intervals and $B_*=1+\max J$,

```math
Q_J(X)
=
X^{B_*}
-
\sum_{\nu=1}^kX^{B_*-a_\nu}
+
\sum_{\nu=1}^kX^{B_*-b_\nu-1}.
```

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow Q_J(\gamma)\equiv0\pmod D.
\tag{CRF-R51}
```

CRF-R47 compresses every full coprime legal bridge to the Laurent polynomial

```math
\mathcal P_L(Y)
=
\sum_{t=0}^{u-1}Y^{-(r_t+uL_t)},
\qquad
r_t=tz-u\left\lfloor\frac{tz}{u}\right\rfloor,
```

with the exact admissibility equivalence

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\mathcal P_L(\gamma)\equiv0\pmod D.
\tag{CRF-R47}
```

*CRF-R50, CRF-R51, CRF-R47 by Bézout--Knight reindexing, endpoint
differentiation, and equal-height collection in the Laurent character and cap
polynomial.*

For low-rank caps this yields the universal resultant gate

```math
[\mathrm P]\qquad
R_J(u)=\operatorname{Res}_X(Q_J(X),X^u-2)\ne0,
\qquad
D\mid F(L)\Longrightarrow D\mid R_J(u),
\tag{CRF-R54}
```

It also gives the Mahler-size bound

```math
[\mathrm P]\qquad
|R_J(u)|\le 2^{B_*}(2k+1)^{u/2},
\qquad
|R_J(u)|\le3^{B_*}\mathcal M(Q_J)^u
```

when $J$ is the union of $k$ rank intervals and $B_*=1+\max J$.

For a polynomial $Q(X)=a\prod_i(X-\alpha_i)$, its Mahler measure is
$\mathcal M(Q)=|a|\prod_i\max(1,|\alpha_i|)$.

*CRF-R54 by the CRF-R51 sparse-cap gate, CRF-R52 nonvanishing, the resultant
identity, and a product bound over the $u$ roots of $X^u-2$; the one-interval
exclusion also uses the finite front CB-R8.*

Every coprime legal cap of the form (CRF-R51) with one Knight interval is
excluded. RBN-R10 also excludes $k=2$ on the hypothetical-cycle domain.
General height-one caps with $k\ge3$ remain open, subject to RBN-R10's
$5{,}091{,}963$-interval lower bound on that domain.

## 8. Empirical Non-Mechanisms

**ER2--ER4 $[\mathrm E]$.** On seven $10^4$-word panels through $n=1024$
and panels of $4000$, $800$, and $200$ words at
$n=10^4,10^5,10^6$,

```math
nr_{0.50}\in[18.30,25.55].
```

The panels are neither worst-case envelopes nor cycle samples.

*By exact panel generation and simultaneous Bonferroni--DKW median bands.*

**ER10 $[\mathrm E/\mathrm N]$.** On the $(233,147)$, $B=24$, $C=32$
all-start population $G=\Omega_{233,147;24}$ with $|G|=62$,

```math
\operatorname{med}\theta_{\mathrm{sh}}=0.813,
\qquad
\theta_A=0.369,
\qquad
\operatorname{med}d_{\mathrm{sh},A}=0.444.
\tag{ER10}
```

Other tested rows and cuts contain zero- or near-separation witnesses.
No row-uniform phase-transfer law follows.

*ER10 by exact cyclic-index evaluation on the six declared panels.*

**ER1 $[\mathrm E/\mathrm N]$.** Exact small-row censuses and the declared
larger samples show no special zero-residue signature; aggregate occupancy is
consistent with

```math
\Pr(0\text{ occupied})
\approx1-\exp\!\left(-\frac{\binom nu}{D}\right).
\tag{ER1}
```

*By exact residue enumeration on the finite censuses and direct occupancy
counts on the declared samples.*

**ER9 $[\mathrm E/\mathrm N]$.** For

```math
Q(X)=X^{16}-X^{10}+X^6-X^5+1,
\qquad
\mathcal M(Q)=1.90179579265795\ldots,
```

the proposed two-interval Mahler thresholds fail, and

```math
\mathcal M(Q(X^s))=\mathcal M(Q)
\tag{ER9}
```

gives unbounded-degree two-interval counterexamples. Uniform Mahler size alone
does not extend the one-interval exclusion.

*ER9 by the explicit two-interval witness and invariance of Mahler measure under
$X\mapsto X^s$.*

## 9. Current Survivors And Non-Mechanisms

Excluded:

```math
\begin{aligned}
&\text{all nontrivial cycles in the finite front},\\
&L=0,\\
&L=e_p,\\
&\text{noncoprime repeated backgrounds with identical unit defects}\\
&\qquad\text{in a nonempty proper subset of blocks},\\
&\text{coprime rank-one Knight caps }J=[a,b].
\end{aligned}
```

Survivors include:

```math
\begin{aligned}
&\text{general legal bridges of unbounded physical support/token count},\\
&\text{closest-row positive pin--lift circuits with }M(L)\le2,\\
&\text{coprime bridges with unbounded Knight-plateau complexity},\\
&\text{coprime cap families with }k\ge2,\\
&\text{noncoprime heterogeneous multi-defect cancellation},\\
&\text{terminal near-critical rows where every word lies above }2^{71}.
\end{aligned}
```

Known non-mechanisms:

```math
\begin{aligned}
&\text{finite word realizability},\\
&\text{floor size plus a fixed verified basin in the terminal strip},\\
&\text{undifferentiated }\rho\bmod D\text{ statistics},\\
&\text{uniform two-interval Mahler size},\\
&\text{universal all-legal direct loss bounds},\\
&\text{universal independent or actual-orientation span--pin bounds},\\
&\text{AB membership without an integer-supply/return interface},\\
&\text{physical support or token rank as an assumed induction parameter}.
\end{aligned}
```

Inside a selected AB-derived parent-anchor interval $\mathcal A_p$, exact
Green response, clearance decomposition, repointing, transport, and two-arc
identities are available. No proved theorem places an arbitrary cycle word in
that channel; the general non-AB complement is not discharged.

## 10. Representative Orders

The bridge, Knight, and address representatives are

```math
\begin{aligned}
\text{bridge:}\quad&
L_t,\ \{L\ge h\},\ Q_{2,\pi_0},\ \mathcal G_a^{-1},\\
\text{Knight:}\quad&
r_t=tz\bmod u,\ H_r,\ \kappa_{\mathrm K}(L),\ Q_J,\
\operatorname{Res}(Q_J,X^u-2),\\
\text{address:}\quad&
R_j,\ \ell_t,\ q_t,\ \kappa_j,\ g_j,\
X_{B+t}=q_{B+t}+P_t\delta_B.
\end{aligned}
```

**RE-R6 $[\mathrm P]$.** These representatives carry one abstract
$D$-torsion obstruction class. RE-R6 does not identify their auxiliary
coordinates or transfer sign, support, positivity, locality, or complexity.
No proved coordinate has low complexity in all three orders.

*By the RE-R1--RE-R6 cokernel, filtered-extension, weighted-lattice, and
polynomial realizations of the same obstruction class.*

## 11. Resonant Extension

The **Resonant Extension** is the accepted framework comprising RE-R1--RE-R6
and their WU, RBN, CBR, and SP consequences below. “Unification” refers only
to the common obstruction class in Section 10; representative-level
structure remains distinct.

### RE-R1--RE-R6 Master Module

For the physical operator

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j,
```

**RE-R1 $[\mathrm P]$.** The cyclic obstruction and canonical carry classes
coincide up to the unit $-2^n$:

```math
\mathfrak o(w):=[\mathbf w]
=-2^n[\kappa]
\in\operatorname{coker}A_w,
\qquad
\mathfrak o(w)=0
\Longleftrightarrow D\mid\rho(w).
\tag{RE-R1}
```

*By solving the cyclic branch system, applying the canonical carry
recurrence, and using the cyclic Smith form
$\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z$.*

**RE-R2 $[\mathrm P]$.** For
$M_w=\left(\begin{smallmatrix}3^u&\rho(w)\\0&2^n\end{smallmatrix}\right)$
and $U_x=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)$,

```math
U_x^{-1}M_wU_x
=
\begin{pmatrix}3^u&\rho(w)-Dx\\0&2^n\end{pmatrix},
\qquad
D\mid\rho(w)
\Longleftrightarrow
M_w\text{ splits by an integral unipotent conjugacy}.
\tag{RE-R2}
```

*By direct triangular conjugation; the unique splitting parameter is
$x=\rho(w)/D$, equivalently the filtered extension class vanishes modulo
$D$.*

**RE-R3 $[\mathrm P]$.** For every legal canonical bridge, the determinant
height and lifted-height character satisfy

```math
\mathfrak h_t=nt-uj_t=r_t+uL_t,
\qquad
F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D.
\tag{RE-R3}
```

*By substituting the exact bridge reconstruction into $nt-uj_t$ and using
$\gamma^u\equiv2$, $\gamma^n\equiv3\pmod D$ termwise in the lifted-height
occupation character.*

**RE-R4 $[\mathrm P]$.** In coprime rows, evaluation at the Knight unit gives
the exact arithmetic quotient

```math
(Y^u-2,Y^n-3)=(D,Y-\widetilde\gamma),
\qquad
\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)
\cong\mathbb Z/D\mathbb Z.
\tag{RE-R4}
```

*By Bézout reconstruction of $Y$ from $Y^u=2$ and $Y^n=3$, followed by
evaluation at $\gamma$ and equality of the two Laurent-ideal kernels.*

**RE-R5 $[\mathrm P]$.** Physical zero-phase elimination and the exact bridge
gauge give

```math
A_w\sim I_z\oplus\mathcal B_{\boldsymbol\gamma},
\qquad
\mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a,
\qquad
[\mathbf w]\longmapsto[\mathbf1]\longmapsto[2^{-L}].
\tag{RE-R5}
```

*By unimodular elimination across every zero gap and conjugation by $D_L$ on
the weighted lattice $\Lambda_L=D_L^{-1}\mathbb Z^u$; odd cokernel order
removes the $2$-primary inclusion kernel and cokernel.*

**RE-R6 $[\mathrm P]$.** The physical source, carry, odd-phase source,
weighted bridge source, lifted-height character, and triangular extension are
natural realizations of one obstruction class:

```math
[\mathbf w]
=-2^n[\kappa]
\longleftrightarrow[\mathbf1]
\longleftrightarrow[2^{-L}]
\longleftrightarrow
F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D,
\qquad
\text{all vanish}\Longleftrightarrow D\mid\rho(w).
\tag{RE-R6}
```

*By composing the natural isomorphisms and scalar characters of RE-R1 through
RE-R5.*

The obstruction source $2^{-L}$ maps to $F(L)$; CRF-R35's comparison source
$\mathbf1-2^{-L}$ is its affine complement and maps to $M_{u,z}-F(L)$.
The class-level identification does not transfer bounded carry support,
signs, sparse support, positivity, or the canonical modulo-$2D$ refinement.

The canonical WU result stack uses

```math
\upsilon_j=\frac{X_j-R_j}{2^n},
\qquad
2\upsilon_{j+1}=3^{w_j}\upsilon_j-\kappa_j.
```

The symbol $K_j$ is reserved elsewhere and is not used for this lift.

### Lift, Carry, And Knight Consequences

**WU-R1--WU-R2 $[\mathrm P]$.**

```math
\upsilon_j=\frac{X_j-R_j}{2^n},
\qquad
2\upsilon_{j+1}=3^{w_j}\upsilon_j-\kappa_j,
```

```math
\max_j\operatorname{dist}(\upsilon_j,\mathbb Z_{\ge0})\ge\frac15
\quad\text{for every nonintegral profile},
\tag{WU-R1}
```

*By nearest-integer decomposition in the exact lift recurrence and one-period
closure.*

```math
\min_jQ_j^{\mathrm{int}}>
\log_2\frac5{1-2^{-\varepsilon}}
\Longrightarrow
\upsilon_j\in\mathbb Z_{\ge0}\quad(0\le j<n).
\tag{WU-R2}
```

*By contraposing WU-R1's universal lift gap and translating the displacement
bound into the scale-free integral-return quality.*

**WU-R3--WU-R4 $[\mathrm P]$.**

```math
2\mathfrak e_{j+1}=3^{w_j}\mathfrak e_j+\kappa_jD,
\qquad
\mathfrak e_0
=\sum_{t=0}^{u-1}\widehat\kappa_t\omega_t2^{-L_t},
\tag{WU-R3}
```

```math
2^{\gamma_t+1}R_{j_{t+1}}
=3R_{j_t}+1+2^n\widehat\kappa_t,
\qquad
-2\le\widehat\kappa_t\le2^{\gamma_t+1}-1.
\tag{WU-R4}
```

If $\widehat\kappa_t<0$, then
$\widehat\kappa_t\in\{-2,-1\}$ and every zero-step carry in that gap is zero.

*WU-R3, WU-R4 by period-summing the phase recurrence, then compressing each odd step and
its following zero gap.*

**WU-R5--WU-R6 $[\mathrm P/\mathrm I]$.** For $n\ge91$ on the integer-cycle
branch,

```math
X_0=R_0<2^n,
\qquad
\sum_{t=0}^{u-1}\pi_L(t)\widehat\kappa_t=0.
\tag{WU-R5}
```

Moreover,

```math
\widehat\kappa_t=-q,\ q\in\{1,2\}
\Longrightarrow
R_{j_t}\ge\frac{q2^n-1}{3},
\qquad
\pi_L(P)\le2\pi_L(N).
\tag{WU-R6}
```

*WU-R5, WU-R6 by the explicit canonical AB envelope, WU-R3 weighted balance, and the
WU-R4 local carry recurrence.*

**WU-R7 $[\mathrm P]$.** If $\gcd(n,u)=1$, then

```math
2^n\sum_{t=0}^{u-1}
\widehat\kappa_t\gamma^{-(r_t+uL_t)}
+\mathcal P_L(\gamma)
\equiv0\pmod D.
\tag{WU-R7}
```

Together with CRF-R47, this is equivalent to signed-carry vanishing at $\gamma$;
alone it is only the linked word--carry syzygy.

*WU-R7 by Knight-order summation by parts in the exact residue recurrence.*

**WU-R8 $[\mathrm P/\mathrm I]$.** Put

```math
\mu_{n,u}
=\min_{1\le t<u}
\frac{\lfloor tn/u\rfloor+1-t\log_2 3}{t}.
```

Then the exact minimum-root locking criterion is

```math
x_{\min}>
\frac1{3(2^{\mu_{n,u}}-1)}
\Longrightarrow
r_{\min}=r_{\mathrm{AB}}.
\tag{WU-R8}
```

*By comparing exact orbit multiplication from the minimum coordinate with
the first failed maximum-walk prefix inequality.*

**WU-R9 $[\mathrm P]$.** The carry-balance measure is the Green measure
tilted by the bridge source:

```math
\pi_L(t)
=\frac{\pi_0(t)2^{-L_t}}{Q_{2,\pi_0}(L)},
\qquad
Q_{2,\pi_0}(L)=\sum_t\pi_0(t)2^{-L_t}.
\tag{WU-R9}
```

*By substituting the normalized mechanical weights into the exact WU-R5
carry-balance weights.*

Neither result implies a row-uniform selector or signed-contact theorem.

### Terminal overflow and its scaling boundary

**WU-R10 $[\mathrm P]$.** On the positive integral branch,

```math
\upsilon_j=0<\upsilon_{j+1}
\Longrightarrow
(w_j,\kappa_j,\upsilon_{j+1})=(1,-2,1),
\qquad
R_j\ge\frac{2^{n+1}-1}{3}.
```

On zero steps,

```math
\kappa_j=\upsilon_j\bmod2,
\qquad
\upsilon_{j+1}=\left\lfloor\frac{\upsilon_j}{2}\right\rfloor.
\tag{WU-R10}
```

On odd steps, the carry is determined exactly by $\upsilon_j\bmod2$ and the
residue cuts $(2^n-1)/3$ and $(2^{n+1}-1)/3$.

*WU-R10 by substituting the integral lift into the two branch recurrences and using the
canonical residue interval $0\le R_j<2^n$.*

**WU-R11 $[\mathrm P/\mathrm I]$.** For a hypothetical nontrivial positive
integer cycle in the IA AB strip with $n\ge505$, put

```math
B=\left\lceil\frac n4\right\rceil,
\qquad
H_B=
\left\lfloor
B-\log_2 3-\varepsilon+\log_2(1-2^{-n-1})
\right\rfloor+1.
```

Any positive lift after $B$ forces a bridge rise of at least $H_B$ and

```math
\frac{\Delta(L)}{M_{u,z}}
\ge
\pi_{\min}(H_B-1+2^{-H_B})
>
\frac{H_B-1+2^{-H_B}}{2\Lambda_{n,u}u}.
\tag{WU-R11}
```

*By the terminal-overflow residue threshold, forced bridge rise, the exact
rooted-loss superlevel formula, and the imported cycle-domain entrance.*

**WU-R15 $[\mathrm P/\mathrm I]$.** Put $d=\gcd(n,u)$ and

```math
c_{\mathrm{asc}}(n,u)
=
\frac{2^{1-(z-d)/u}(1-2^{-d/u})}{\Lambda_{n,u}d}.
```

Every ascent phase has mechanical mass greater than
$c_{\mathrm{asc}}(n,u)$, so terminal overflow strengthens (WU-R11) to

```math
\frac{\Delta(L)}{M_{u,z}}
>
c_{\mathrm{asc}}(n,u)(H_B-1+2^{-H_B}).
\tag{WU-R15}
```

Along near-critical coprime rows this loss fraction tends to $\ln3/3$. This
strengthens the overflow inverse theorem; it does not supply WU-R12's missing
row-uniform high-floor premise.

*WU-R15 by the exact lower bound for every mechanical ascent weight and summation over
the overflow-forced ascent chain.*

**WU-R12 $[\mathrm P/\mathrm I]$.** Above the complementary return threshold,
the terminal suffix is lift-zero and carry-free and the exact carry source is
confined to the closing prefix. The corresponding floor implication is

```math
\frac{m(w)}{m_A}
>
1-\pi_{\min}(H_B-1+2^{-H_B})
\Longrightarrow
\upsilon_j=\kappa_j=0\quad(B\le j<n).
\tag{WU-R12}
```

This is a conditional high-relative-floor theorem, not a terminal exclusion.
Barina's verified basin below $2^{71}$ gives a hypothetical nontrivial cycle
only

```math
\frac{m(w)}{m_A}>\frac{2^{71}}{m_A}.
```

The right side tends to zero as $m_A$ grows, whereas WU-R12 requires a ratio
near a fixed positive threshold. Thus a fixed verified basin does not scale
with the terminal AB envelope and cannot instantiate WU-R12 uniformly.

*WU-R12 by contraposing WU-R11's rooted-loss lower bound and applying the exact
rooted-plus-rotation floor relation; Barina supplies only the displayed relative-floor
input.*

WU-R19 below now proves the stronger final-branch conclusion directly:
positive phase lift never occurs on a hypothetical positive integer cycle in
scope. WU-R10--WU-R12 and WU-R15 remain correct off-branch results, but their
overflow antecedent is unavailable on the final cycle branch.

### First-loss mechanical address and forced completion

Let

```math
p_{\mathrm{loss}}=\min\{t:L_t>0\},
\qquad
e_{\mathrm{loss}}
=\left\lfloor\frac{p_{\mathrm{loss}}n}{u}\right\rfloor-1.
```

The quantity $e_{\mathrm{loss}}$ is cylinder depth; the condition
$e_{\mathrm{loss}}\ge B$ does not mean the odd-step index
$p_{\mathrm{loss}}$ is physically after $B$.

**WU-R13 $[\mathrm P/\mathrm I]$.** Under the cycle hypotheses above,

```math
e_{\mathrm{loss}}\ge B
\Longrightarrow
x=R_{\mathrm{AB}}(e_{\mathrm{loss}})=R_{\mathrm{AB}}(B)<2^B,
\qquad
e_{\mathrm{loss}}\le\tau_B(n,u),
\tag{WU-R13}
```

where $\tau_B$ is the final prefix depth over which the mechanical address
remains equal to its depth-$B$ value.

*WU-R13 by CRF-R17, CRF-F8, and uniqueness of the least residue modulo
$2^{e_{\mathrm{loss}}}$.*

**WU-R14 $[\mathrm P/\mathrm I]$.** Put $U=U_{\mathrm{AB}}$ for the length-$B$
mechanical prefix,

```math
x_B=R(U),
\qquad
y_B=T_U(x_B)=H(U).
```

If $e_{\mathrm{loss}}\ge B$, the branch is impossible when
$y_B\ge2^{n-B}$. Otherwise the
only possible rooted word is

```math
W_*=U\operatorname{Itin}_{n-B}(y_B).
\tag{WU-R14}
```

It still must have odd count $u$, the required canonical maximum-walk root
and first-defect depth, and exact return $T_{W_*}(x_B)=x_B$.

*WU-R14 by WU-R13, parity-cylinder uniqueness, and CRF-F8's suffix pin.*

**WU-R16 $[\mathrm P/\mathrm I]$.** With

```math
\chi_B
=
\frac{M_{u,z}-DR_{\mathrm{AB}}(B)}{2^B},
\qquad
C_B=\tau_B-B,
```

the address continuation is exactly

```math
C_B=\min\{n-B,v_2(\chi_B)\}.
\tag{WU-R16}
```

Every WU-R13 candidate has $e_{\mathrm{loss}}-B\le C_B$ and at most
$\lceil u(C_B+1)/n\rceil$ possible first positive bridge indices.

*WU-R16 by factoring the mechanical address difference at depth $B$ and reading its
$2$-adic valuation.*

**WU-R17 $[\mathrm P/\mathrm I]$.** With the same first-loss coordinates, let
$U_{\mathrm{loss}}$ be the length-$e_{\mathrm{loss}}$ mechanical
prefix. Retain its literal odd count in the general cylinder identity:

```math
k_{\mathrm{loss}}=|U_{\mathrm{loss}}|_1.
```

On the legal CRF-R17 first-loss branch only, its odd count is exactly

```math
k_{\mathrm{loss}}=p_{\mathrm{loss}}.
```

Indeed, the mechanical odd positions are
$\nu_t=\lfloor tn/u\rfloor$ and CRF-R16 gives
$a_{p_{\mathrm{loss}}-1}=1$, hence
$\nu_{p_{\mathrm{loss}}}-\nu_{p_{\mathrm{loss}}-1}=2$ and
$\nu_{p_{\mathrm{loss}}-1}=e_{\mathrm{loss}}-1$. This equality is special to
a legal first-loss phase and must not be inferred for an arbitrary phase.

Under exact divisibility, CRF-R17 first-loss pinning, and CRF-F8 selected-root low
entry, every candidate has

```math
x=R(U_{\mathrm{loss}})+2^{e_{\mathrm{loss}}}s,
\qquad
0\le s\le
\left\lfloor
\frac{2^B-1-R(U_{\mathrm{loss}})}{2^{e_{\mathrm{loss}}}}
\right\rfloor,
```

and the binary cylinder transports to

```math
T_{U_{\mathrm{loss}}}(x)
=
H(U_{\mathrm{loss}})+3^{k_{\mathrm{loss}}}s
=H(U_{\mathrm{loss}})+3^{p_{\mathrm{loss}}}s.
\tag{WU-R17}
```

A compatible continuation $V$ of length $m$ and weight $v$ selects a unique
$s=s_V+2^mt$ and produces a finite endpoint progression of step
$3^{k_{\mathrm{loss}}+v}$, which equals
$3^{p_{\mathrm{loss}}+v}$ only after the legal first-loss specialization.
The displayed upper bound on $s$ is part of the theorem interface: a negative
upper bound gives no candidate, zero gives a singleton, and a positive bound
gives a finite truncated progression.

*WU-R17 by parity-cylinder lifting at the CRF-R17 first-loss depth, the legal
prefix-weight identity, and exact affine transport through the continuation.*

**WU-R18 $[\mathrm P]$.**  For any positive-$D$ prefix $U$ of length $B$,
weight $k$, positive cylinder residue $R$, and endpoint $H$,

```math
\mathscr E(U;R)-\varepsilon
=
\log_2\frac{3^{u-k}H}{2^{n-B}R}.
\tag{WU-R18}
```

Thus the sign is decided by the exact integer comparison
$3^{u-k}H$ versus $2^{n-B}R$.  For the lower-mechanical prefix, put
$\delta=\varepsilon/u$.  Its one-position formula gives

```math
\mathscr E(U;R)
\le
\log_2\left(
1+\frac{2^{k\delta}-1}{3R(2^\delta-1)}
\right).
```

Thus scalar exhaustion requires

```math
R\le
\frac{2^{k\delta}-1}
{3(2^\delta-1)(2^\varepsilon-1)}.
```

The simpler corollary is

```math
\mathscr E(U;R)
<
\frac{k2^{\varepsilon}}{3R\ln2},
```

so scalar exhaustion $\mathscr E(U;R)\ge\varepsilon$ also requires
$R<k2^{\varepsilon}/(3\varepsilon\ln2)$.  If a suffix $V$ of length
$N=n-B$ and weight $v=u-k$ returns $H$ to $R$, then

```math
2^NR-3^vH=\rho(V),
\qquad
\mathscr E(U;R)+\mathscr E(V;H)=\varepsilon.
```

This closes the scalar mechanism, not the coupled requirement that the
cross-determinant belong to the legal suffix-numerator language for the same
itinerary, root, first-loss, address, and carry data.

*WU-R18 by exact prefix composition, the mechanical one-position formula, elementary
logarithmic bounds, and the complementary suffix return equation.*

**WU-R19 $[\mathrm P/\mathrm I]$.** For every hypothetical positive integer
cycle with $n\ge505$, CRF-F8 and
$T_b(q)+1\le3(q+1)/2$ give

```math
X_j=R_j<2^n,
\qquad
\upsilon_j=\kappa_j=0
\quad(0\le j<n).
\tag{WU-R19}
```

This is phasewise lift-zero and zero carry; it does not imply $L=0$.

*WU-R19 by CRF-F8 low entry at the canonical root, the bound $T_b(q)+1\le3(q+1)/2$, and
cyclic propagation below $2^n$.*

**WU-R20 $[\mathrm P/\mathrm I]$.** At the canonical AB root, split
$w=UV$ at $B=\lceil n/4\rceil$, put $x=X_0$, $y=T_U(x)$, and $k=|U|_1$.
Then

```math
\mathcal C(U)=(x,y),
\qquad
\mathcal C(V)=(y,x),
\tag{WU-R20}
```

The complementary affine identities are

```math
2^By=3^kx+\rho(U),
\qquad
2^{n-B}x=3^{u-k}y+\rho(V).
```

The CRF-R24 binary and ternary composition lifts vanish for $w=UV$.

*WU-R20 by WU-R19 phasewise lift-zero together with exact affine composition of the
prefix and complementary suffix.*

### Reciprocal-band and local-norm consequences

**RBN-R1 $[\mathrm P/\mathrm I]$.**  Define

```math
M_{n,u}^{\mathrm{orb}}
=\left(\frac32\right)^u(m_A+1)-1,
\qquad
\beta_{\mathrm{rec}}=1-\frac1{\log_2 3}.
```

Every phase of a hypothetical positive integer cycle satisfies

```math
X_j\le M_{n,u}^{\mathrm{orb}}.
\tag{RBN-R1.1}
```

If $M_{n,u}^{\mathrm{orb}}<2^B$ and
$M_{n,u}^{\mathrm{orb}}<2^{n-B}$, then for the length-$B$ block $U_j$ and
its complement $V_j$ at every cyclic root,

```math
\mathcal C(U_j)=(X_j,X_{j+B}),
\qquad
\mathcal C(V_j)=(X_{j+B},X_j).
\tag{RBN-R1.3}
```

For fixed $0<\eta<(1-2\beta_{\mathrm{rec}})/2$ and all sufficiently large
$n$, this holds for every integer cut in

```math
(\beta_{\mathrm{rec}}+\eta)n
\le B\le
(1-\beta_{\mathrm{rec}}-\eta)n.
\tag{RBN-R1.5}
```

The limiting maximal normalized width is
$1-2\beta_{\mathrm{rec}}\approx0.261859507$.

*RBN-R1.1, RBN-R1.3, RBN-R1.5 by the all-phase orbit-height ceiling, phasewise
lift-zero, and applying the two endpoint size inequalities uniformly across the stated
central cut band.*

**RBN-R2 $[\mathrm P]$.** Define

```math
\lambda_j^{\mathrm{cl}}
=\mathbf1_{\{w_j=1\}}
\log_2\left(1+\frac1{3X_j}\right),
```

```math
k_j(B)=\sum_{s=0}^{B-1}w_{j+s},
\qquad
\mathscr E_j(B)
=\log_2\frac{2^BX_{j+B}}{3^{k_j(B)}X_j}.
```

Then

```math
\mathscr E_j(B)=\sum_{s=0}^{B-1}\lambda_{j+s}^{\mathrm{cl}},
\tag{RBN-R2.1}
```

```math
\mathscr E_j(B)+\mathscr E_{j+B}(n-B)=\varepsilon.
\tag{RBN-R2.2}
```

```math
\sum_j\mathscr E_j(B)=B\varepsilon.
\tag{RBN-R2.3}
```

```math
\mathscr E_{j+1}(B)-\mathscr E_j(B)
=\lambda_{j+B}^{\mathrm{cl}}-\lambda_j^{\mathrm{cl}}.
\tag{RBN-R2.4}
```

On an RBN-R1 reciprocal cut,

```math
\mathscr E_j(B)
=\log_2\left(
1+\frac{\rho(U_j)}{3^{k_j(B)}X_j}
\right).
\tag{RBN-R2.5}
```

These are positive identities, not a concentration or contradiction theorem.

*RBN-R2.1, RBN-R2.2, RBN-R2.3, RBN-R2.4, RBN-R2.5 by telescoping the logarithmic branch
ratios on a block and its complement, then subtracting adjacent cyclic windows.*

**RBN-R3 $[\mathrm P]$.** In a coprime row, put

```math
f(X)=X^u-2,
\qquad
h(X)=2X^{n-u}-3.
```

Then $\operatorname{Res}(f,h)=\pm D$.  Fix $p^e\parallel D$ with
$p\nmid un$, and let $\alpha^u=2$ be the Hensel lift of the Knight root.
For every $\zeta\in\mu_u\setminus\{1\}$,

```math
v_p(h(\alpha\zeta))=0.
\tag{RBN-R3.2}
```

Thus the whole row-intersection depth lies on the distinguished branch.  If
$d_p$ is the capped Knight-evaluation depth and $s_{2,p},s_{3,p}$ are the
valuation sums over the nontrivial $u$th- and $n$th-root branches, then

```math
a_p=\min\{e,d_p+s_{2,p}\},
\qquad
b_p=\min\{e,d_p+s_{3,p}\}.
\tag{RBN-R3.3}
```

This does not compare $s_{2,p}$ and $s_{3,p}$ or cover $p\mid un$.

*RBN-R3.2, RBN-R3.3 by the exact resultant identity
$\operatorname{Res}(X^u-2,2X^z-3)=\pm D$, tame Hensel lifting, and separation of the
distinguished root from all off-diagonal roots.*

**RBN-R4 $[\mathrm P]$.** For a monic $Q\in\mathbb Z[X]$ and any prime $p$,

```math
\gcd_{\mathbb F_p}(\overline Q,X^u-2)=1
\Longrightarrow
p\nmid R_2(Q).
\tag{RBN-R4.1}
```

If $\mu_p(u,2)$ is the least irreducible-factor degree of $X^u-2$ over
$\mathbb F_p$, then

```math
\mu_p(u,2)>\deg Q
\Longrightarrow
p\nmid R_2(Q).
\tag{RBN-R4.2}
```

In particular, $p\mid D$ and $\mu_p(u,2)>z$ kill every legal cap of degree
at most $z$ in that row. No tame-prime hypothesis is required.

*RBN-R4.1, RBN-R4.2 by the resultant/common-factor criterion over $\mathbb F_p$ and the
degree of any common irreducible factor.*

### RBN-R5--RBN-R12 Arithmetic Continuation

**RBN-R5 $[\mathrm P]$.** For every coprime row and every prime $p\mid D$,
the two row binomials have exactly the distinguished common factor

```math
\gcd_{\mathbb F_p[X]}(X^u-2,X^n-3)=X-\overline\gamma.
\tag{RBN-R5.1}
```

For a monic circuit $Q$, remove this one common factor from the two modular
gcds. The remaining off-diagonal factors are coprime. At tame primes
$p\nmid un$, their total degree is at most
$\deg Q-\epsilon_p$, where
$\epsilon_p=\mathbf1_{\{\overline Q(\overline\gamma)=0\}}$; this gives the
RBN-R5 degree budgets and the capped-depth alternatives for $a_p,b_p,d_p$.

*RBN-R5.1 by scaling $X=\overline\gamma Y$, using $\gcd(Y^u-1,Y^n-1)=Y-1$ in every
characteristic, and applying separability and root-of-unity degree bounds only for the
tame consequences.*

**RBN-R6 $[\mathrm P]$.** At every modulus prime $p\mid D$,

```math
\mu_p(u,2)=1,
\tag{RBN-R6.2}
```

Thus the unmodified least-factor-degree row gate in RBN-R4 is vacuous at the
very primes needed to divide $D$. The cap-specific coprimality test remains
valid.

*RBN-R6.2 by reducing the Knight congruences $\gamma^u\equiv2$ and $\gamma^n\equiv3$
modulo $p$, which supplies the linear factor $X-\overline\gamma$ on both sides.*

**RBN-R7 $[\mathrm P]$.** In a coprime positive-$D$ row, put

```math
f=X^u-2,
\qquad
h=2X^z-3.
```

For every degree-$<u$ circuit $Q$,

```math
Q(\gamma)\equiv0\pmod D
\Longleftrightarrow
Q\equiv hB_Q\pmod f
\tag{RBN-R7.2}
```

Here $B_Q$ is the unique integral quotient of degree $<u$. With

```math
W_2=\sum_{t=0}^{u-1}3^{u-1-t}(2X^z)^t,
```

one has

```math
DB_Q=[QW_2]_{X^u=2}.
\tag{RBN-R7.5}
```

The dual degree-$<n$ quotient $C_Q$ is defined by
$Q\equiv(X^u-2)C_Q\pmod{X^n-3}$ and satisfies

```math
DC_Q=-[QW_3]_{X^n=3}.
\tag{RBN-R7.6a}
```

Divisibility modulo every $m\mid D$ is equivalent to coefficientwise content
divisibility of either displayed repayment vector.

*RBN-R7.2, RBN-R7.5, RBN-R7.6a by the Smith form of multiplication by $h$ in $\mathbb
Z[X]/(X^u-2)$, the exact geometric-series inverses $W_2,W_3$, and torsion-freeness of
the quotient lattices.*

**RBN-R8 $[\mathrm P]$.** Write
$Q=\sum_rq_rX^r$, let $s_Q$ be its support size and $H_Q$ its coefficient
height, and assume every nonzero $q_r$ is a $3$-adic unit. If
$\ell_3(Q)$ is the longest Knight-ordered zero run, admissibility forces

```math
\delta:=\frac D{2^n}
<\frac{2s_QH_Q}{3}\,3^{-\ell_3(Q)}.
\tag{RBN-R8.3}
```

```math
\ell_3(Q)\ge
\left\lceil\frac{u-s_Q}{s_Q}\right\rceil.
\tag{RBN-R8.4}
```

The dual dyadic statement assumes every nonzero coefficient is odd. Content
primitivity alone is not sufficient for either coefficientwise hypothesis.

*RBN-R8.3, RBN-R8.4 by iterating the integral quotient recurrence across a zero run,
using the unit impulse to prevent a zero entrance coefficient, and comparing the
resulting divisibility with the exact Green inverse bound.*

**RBN-R9 $[\mathrm P/\mathrm I]$.** Under the same coefficientwise
$3$-adic-unit hypothesis in the coprime IA strip,

```math
\ell_3(Q)\log3
<\mathcal L_m(u)+\log\left(\frac{4s_QH_Q}{3}\right),
\tag{RBN-R9.2}
```

where $\mathcal L_m$ is Laurent's explicit two-logarithm function. Independently
of circuit coefficients, Gouillon gives the row-only estimate

```math
\log(n\log2-u\log3)
\ge-C_G\max\{\log(cu)+3.1,1000\},
\qquad C_G<40{,}452.
\tag{RBN-R9.3}
```

*RBN-R9.2, RBN-R9.3 by Laurent's Corollary 2 combined with RBN-R8 for the first
inequality, and by Gouillon's Corollary 2.3 specialized to $(2,3;n,u)$ for the
coefficient-free row estimate.*

**RBN-R10 $[\mathrm P/\mathrm I]$.** Every legal two-Knight-interval cap has
the five-term polynomial

```math
Q_J=1-X^t+X^{t+g}-X^{t+g+r}+X^B,
```

and satisfies

```math
u\ge15{,}430
\Longrightarrow
Q_J(\gamma)\not\equiv0\pmod D.
\tag{RBN-R10.2}
```

Hercher's Corollary 29, with Barina's verification supplying its required
$3\cdot2^{69}$ range, places every hypothetical nontrivial positive cycle at
$u>1.375\times10^{11}$. Hence no such cycle has a two-Knight cap, and any
admissible height-one cap on that imported domain has at least
$5{,}091{,}963$ Knight intervals.

*RBN-R10.2 by applying RBN-R9 to the five $\{\pm1\}$ coefficients and their longest zero
gap; the universal cycle specialization then uses exactly the Hercher--Barina odd-count
import.*

**RBN-R11 $[\mathrm P]$.** A Knight-height profile with $K$ maximal linear
plateaus and height $M$ has an endpoint polynomial $Q_H^\partial$ with at
most $K$ terms and height at most $2^{M+1}$. If every nonzero endpoint
coefficient is a $3$-adic unit, then

```math
\left\lceil\frac{u-K}{K}\right\rceil\log3
<\mathcal L_m(u)+
\log\left(\frac{4K2^{M+1}}3\right).
\tag{RBN-R11.3}
```

Fixed $K$ therefore forces
$M\ge(\log_2 3)u/K-O_K((\log u)^2)$ under the displayed unit hypothesis.

*RBN-R11.3 by telescoping adjacent dyadic plateau values into the endpoint polynomial,
using LTE for its exact $3$-adic coefficient valuations, and applying RBN-R9 only after
the coefficientwise-unit condition is verified.*

**RBN-R12 $[\mathrm P]$.** The auxiliary exact decompositions establish:

1. the folded two-wall identity
   $Q=(2X^z-3)B_0+(4-3X^{u-z})B_1$ with two positive real-axis sign
   restrictions;
2. reciprocal positive representatives and exact reciprocal-resultant
   identities for every legal cap;
3. uniform exclusion of the legal $J=\{1,3\}$ cap with
   $Q_J=\Phi_{10}$; and
4. for $d=\gcd(n,u)>1$, the noncoprime operator decomposition

   ```math
   \operatorname{coker}(m_{2X^z-3})
   \cong(\mathbb Z/D_0\mathbb Z)^d,
   \qquad D_0=2^{n/d}-3^{u/d},
   \tag{RBN-R12.7}
   ```

   *By decomposing the multiplication operator into exponent classes modulo
   $d$ and identifying each reduced block's cokernel.*

   which leaves the cyclotomic cofactor of $D$ outside these reduced blocks.

*By coefficient splitting in RBN-R7, reciprocal geometric-series identities,
the cyclotomic resultant formula for $\Phi_{10}$, and decomposition by
exponent classes modulo $d$, respectively.*

### CBR-R1--CBR-R19 canonical-boundary continuation

Assume throughout CBR-R2--CBR-R8 that

```math
\gcd(n,u)=1,
\qquad
0<z=n-u<u,
\qquad
D=2^n-3^u>0,
```

and that cycle-facing conclusions concern a least-period integer-admissible
legal bridge where stated.

**CBR-R1 $[\mathrm P/\mathrm N]$.** The legal singleton family
$n=2u-1$, $L=e_2$ has

```math
K(L)=3,
\qquad M(L)=1.
\tag{CBR-R1.1}
```

Moreover,

```math
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}{M_{u,u-1}}
=O\!\left(u^2(3/4)^u\right).
\tag{CBR-R1.3}
```

Thus both proposed universal positive lower bounds tying relative loss to
$K/u$, $M^2/u^2$, or $K(M+1)/u$ are false over all nonzero legal bridges.
This family is not integer admissible.

*CBR-R1.1, CBR-R1.3 by explicit evaluation of the singleton bridge, its Knight plateaus,
its mechanical mass, and its full cyclic numerator profile.*

**CBR-C1 $[\mathrm E]$.** Exact enumeration of all nonzero maximum-walk roots
in the $19$ coprime IA rows with $3\le n\le22$ gives `72,168` records, no
boundary/legal-inverse failure, and no nonzero admissible record. The absence
of admissible records makes cycle-conditional implications vacuous on this
finite panel.

*By exhaustive exact-integer generation of every declared legal root, direct
boundary reconstruction, modular evaluation, and repayment-quotient checks on
the complete $3\le n\le22$ domain.*

**CBR-R2 $[\mathrm P]$.** For the Knight-order height profile
$H_r^{\mathrm K}(L)$, put $M=M(L)$ and
$d_r=2^{M-H_r^{\mathrm K}(L)}$. The canonical boundary is

```math
(\partial_uv)(X)
=(2v_0-v_{u-1})+
\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r}.
\tag{CBR-R2.1}
```

The canonical boundary is

```math
Q_L^\partial=\partial_u\mathbf d.
\tag{CBR-R2.2}
```

The map $\partial_u$ is unimodular, gives an exact fixed-row legality decoder,
and satisfies

```math
D\mid F(L)
\Longleftrightarrow
Q_L^\partial(\gamma)\equiv0\pmod D.
\tag{CBR-R2.4}
```

For nonzero $L$, its support equals the plateau rank $K(L)$, its content is
one, and its coefficient valuations are the exact valuations of adjacent
dyadic height jumps.

*CBR-R2.1, CBR-R2.2, CBR-R2.4 by the identity $\partial_uv=(X-1)\mathcal
R_v-v_0(X^u-2)$, inversion of $X-1$ modulo $X^u-2$, telescoping of plateau boundaries,
and the CRF-R50 Knight evaluation.*

**CBR-R3 $[\mathrm P]$.** The superlevel sets of every nonzero legal bridge
form strictly nested legal height-one layers. They satisfy

```math
M(L)\le K(L)-2,
\tag{CBR-R3.3}
```

give an exact signed boundary/coarea expansion of $Q_L^\partial$, and pair
with the same layers in rooted Green loss. Their Knight-order and temporal
boundary ledgers obey

```math
\sum_{h=1}^M|\partial_zJ_h|\le2z,
\qquad
\sum_{h=1}^M|\partial_1J_h|=\sum_hp_h.
\tag{CBR-R3.16}
```

*CBR-R3.3, CBR-R3.16 by thresholding bridge legality at every height, applying linearity
of $\partial_u$, using the dyadic superlevel identity for loss, and counting temporal
rises and exits on each cyclic layer.*

**CBR-R4 $[\mathrm P]$.** The positive dense representative

```math
\mathcal V_L=\sum_{r=0}^{u-1}d_rX^{u-1-r}
```

has the same admissibility class and resultant gcd data as
$Q_L^\partial$. Under admissibility, its repayment quotient is positive and
recovers the exact odd orbit. Moreover

```math
B_{Q_L^\partial}=(X-1)B_{\mathcal V_L},
\tag{CBR-R4.9}
```

Least period additionally forces
$\#\operatorname{supp}B_{Q_L^\partial}=u$.

*CBR-R4.9 by the boundary identity $Q_L^\partial=(X-1)\mathcal V_L-2^M(X^u-2)$,
positivity of the RBN-R7 Green inverse, valuation induction in the odd-step recurrence,
and exclusion of a repeated odd coordinate by least period.*

**CBR-R5 $[\mathrm P]$.** Every source-free Knight gap of length $\ell$
forces a repayment coefficient divisible by $3^\ell$. If the $K$ source
positions cut the cycle into gaps $m_1,\ldots,m_K$, then for $p\ge1$,

```math
\|B_{Q_L^\partial}\|_p^p
\ge\sum_{i=1}^K\frac{3^{pm_i}-1}{3^p-1}.
\tag{CBR-R5.3}
```

In particular,

```math
3^{\lceil u/K\rceil-1}
<\frac{2}{3\delta}\left((K+1)2^M-K\right),
\tag{CBR-R5.5}
```

Consequently, $K(L)\ge(\sqrt{\log_2 3}-o(1))\sqrt u$ whenever
$\log(1/\delta)=o(\sqrt u)$.

*CBR-R5.3, CBR-R5.5 by iterating the exact repayment recurrence across every zero-source
gap, summing the resulting geometric divisibility ladders, applying convexity, and
combining the longest gap with the RBN-R7 Green bound and CBR-R3 envelope.*

**CBR-R6 $[\mathrm P]$.** After scaling
$\bar q_t=2^{r_t/u}q_t$ and
$\bar\beta_t=2^{r_t/u}\beta_t$, the repayment recurrence has constant
coefficients. Its exact energy and boundary-work identities include

```math
\sum_t\bar q_{t+1}\bar\beta_t
=(2^{n/u}-3)\|\bar\beta\|_2^2
+\frac32\|\nabla\bar\beta\|_2^2>0.
\tag{CBR-R6.4}
```

At least one of the $K(L)$ source boundaries carries at least the average
positive work.

*CBR-R6.4 by the identity $2^{r_{t+1}/u}2^{1+a_t}=2^{n/u}2^{r_t/u}$, Fourier
diagonalization of the constant-coefficient operator, and cyclic summation by parts.*

**CBR-R7 $[\mathrm P]$.** Every sign change in the repayment quotient occurs
at a boundary impulse with magnitude at least five. Therefore

```math
M(L)\le2
\Longrightarrow
B_{Q_L^\partial}>0
\quad\text{coefficientwise},
\tag{CBR-R7.2}
```

Equivalently, the scaled odd orbit satisfies

```math
U_0<U_1<\cdots<U_{u-1}<2U_0.
\tag{CBR-R7.3}
```

*CBR-R7.2, CBR-R7.3 by the zero-source recurrence, which preserves sign, the lower bound
$2^{1+a_t}|\beta_t|+3|\beta_{t+1}|\ge5$ at a sign change, parity of cyclic sign changes,
and the identity $B_{Q_L^\partial}=\partial_uU$.*

**CBR-R8 $[\mathrm P/\mathrm I]$.** Without any coefficientwise
$3$-adic-unit hypothesis, every least-period admissible canonical boundary
obeys

```math
\left(\left\lceil\frac uK\right\rceil-1\right)\log3
<C_G\max\{\log(cu)+3.1,1000\}
+\log\left(\frac{4KH_Q}{3}\right),
\tag{CBR-R8.1}
```

Consequently,

```math
K(L)(\log H_Q+\log u)=\Omega(u),
\qquad
K(L)(M(L)+\log u)=\Omega(u).
\tag{CBR-R8.4}
```

*CBR-R8.1, CBR-R8.4 by Gouillon's coefficient-free row estimate RBN-R9.3, the elementary
comparison between $\delta=1-e^{-\Lambda}$ and $\Lambda=n\log2-u\log3$, CBR-R5 all-gap
packing, and the CBR-R3 $\ell^1$/height envelope.*

For CBR-R9--CBR-R19, retain the CBR-R2 hypotheses and write
$\varepsilon=\varepsilon_{n,u}=n-u\log_2 3>0$.  Results involving a
positive integral repayment additionally use boundary admissibility; results
involving positivity and an odd orbit use the least-period, $M(L)\le2$
hypotheses stated below.

**CBR-R9 $[\mathrm P]$.**  For $M=1$, with
$J=\{r:H_r^{\mathrm K}=1\}$, and for $M=2$, with
$J_1=\{r:H_r^{\mathrm K}\ge1\}$ and
$J_2=\{r:H_r^{\mathrm K}=2\}$, the exact normal forms are

```math
M=1:\quad Q_L^\partial=2-\partial_u\mathbf1_J,
\tag{CBR-R9.1}
```

For height two,

```math
M=2:\quad
Q_L^\partial=4-2\partial_u\mathbf1_{J_1}-\partial_u\mathbf1_{J_2}.
\tag{CBR-R9.2}
```

List the $K$ nonzero Knight-order sources cyclically as
$s_1,\ldots,s_K$, put

```math
m_i=s_{i+1}-s_i,
\qquad
\nu_i=\sum_{t=s_i}^{s_{i+1}-1}a_t,
\qquad
\alpha_i=m_i+\nu_i,
```

and define the primitive repayment amplitudes by
$y_i=\beta_{s_i}/3^{m_i-1}$.  The full integral repayment problem is
equivalent to the rank-$K$ cyclic circuit

```math
2^{\alpha_i}y_i-3^{m_{i+1}}y_{i+1}=q_{s_{i+1}},
\qquad i\pmod K.
\tag{CBR-R9.4}
```

Its determinant and Smith form are

```math
\det\mathcal C_{\mathrm{span}}=D,
\tag{CBR-R9.5}
```

```math
\operatorname{SNF}\mathcal C_{\mathrm{span}}
=\operatorname{diag}(1,\ldots,1,D).
\tag{CBR-R9.6}
```

Every edge supplies its two coprime mixed-radix pins, and in the positive
least-period low-height case cyclic multiplication gives

```math
\frac{2^n}{3^u}
=\prod_{i=1}^K
\left(1+\frac{q_{s_i}}{3^{m_i}y_i}\right).
\tag{CBR-R9.10}
```

Equivalently,

```math
\varepsilon
=\sum_{i=1}^K
\log_2\left(1+\frac{q_{s_i}}{3^{m_i}y_i}\right).
\tag{CBR-R9.11}
```

*CBR-R9.1, CBR-R9.2, CBR-R9.4, CBR-R9.5, CBR-R9.6, CBR-R9.10, CBR-R9.11 by applying the
unimodular boundary map to the height-one and height-two profiles, iterating the
zero-source repayment recurrence over each span, computing the two surviving determinant
permutations and coprime maximal minors, and multiplying the positive contracted
equations cyclically.*

**CBR-R10 $[\mathrm P]$.**  For $1\le k<u$, let
$j_k^{\mathrm{ch}}z\equiv k\pmod u$ and set

```math
N_k^{\mathrm{ch}}
=\frac{nj_k^{\mathrm{ch}}-k}{u},
\qquad
D_k^{\mathrm{ch}}
=2^{N_k^{\mathrm{ch}}}-3^{j_k^{\mathrm{ch}}}.
```

Every length-$k$ Knight chord obeys

```math
1-\gamma^k
\equiv2^{-N_k^{\mathrm{ch}}}D_k^{\mathrm{ch}}\pmod D.
\tag{CBR-R10.3}
```

Consequently,

```math
\gcd(D,D_k^{\mathrm{ch}})
\mid\gcd(2^k-1,3^k-1).
\tag{CBR-R10.5}
```

Thus a common prime-power divisor forces simultaneous length-$k$ resonance
of both two and three; in particular the chord determinants for
$k=1,2,3$ are coprime to $D$, while the $k=4$ gcd divides five.

*CBR-R10.3, CBR-R10.5 by the Bézout/Knight exponent identity
$uN_k^{\mathrm{ch}}=nj_k^{\mathrm{ch}}-k$ and elimination of the two row congruences at
every common prime-power depth.*

**CBR-R11 $[\mathrm P]$.**  Whenever the rational canonical-boundary
repayment $B_Q^{\mathbb Q}=D^{-1}[QW_2]_{X^u=2}$ is coefficientwise
positive, its inverse-boundary vector satisfies

```math
U_0<U_1<\cdots<U_{u-1}<2U_0.
\tag{CBR-R11.2}
```

The associated coordinates $x_{\pi(r)}=U_r/2^{M-H_r^{\mathrm K}}$ form a
positive rational Collatz odd-step orbit, integral under admissibility.  For
every $1\le k<u$, after lifting the endpoint through the octave,

```math
\left|
\log_2\frac{\widetilde U_{r+k}}{U_r}-\frac ku
\right|<\varepsilon.
\tag{CBR-R11.7}
```

The exact underlying block identity is

```math
2^{N_k^{\mathrm{ch}}}\widetilde U_{r+k}
=3^{j_k^{\mathrm{ch}}}U_r
+2^{M-H_r^{\mathrm K}}\rho(W_{r,k}).
\tag{CBR-R11.4}
```

*CBR-R11.2, CBR-R11.7, CBR-R11.4 by cancellation of the unit $X-1$ in the rational
repayment identity, coefficient comparison with the odd-step recurrence, exact branch
composition across the chord block, and strict positivity of the block and complement
closure masses.*

**CBR-R12 $[\mathrm P]$.**  For every contracted system and every
$p\mid D$, the matrix $\mathcal C_{\mathrm{span}}$ has rank $K-1$ modulo
$p$; both one-dimensional kernels have no zero coordinate.  If
$p^e\parallel D$ and

```math
d_p
=\min\left\{e,\min_i v_p(N_i^{\mathrm{span}})\right\},
\qquad
\mathbf N^{\mathrm{span}}
=\operatorname{adj}(\mathcal C_{\mathrm{span}})\mathbf q,
```

then $d_p=v_p(G_D)$, and when $d_p<e$ every numerator coordinate has
valuation exactly $d_p$.  Equivalently, with

```math
\Theta_0^{\mathrm{span}}(\mathbf q)
=\sum_{j=0}^{K-1}q_j
\left(\prod_{t=0}^{j-1}3^{m_{t+1}}\right)
\left(\prod_{t=j+1}^{K-1}2^{\alpha_t}\right),
```

one has

```math
\mathcal C_{\mathrm{span}}\mathbf y=\mathbf q
\text{ integrally solvable}
\Longleftrightarrow
D\mid\Theta_0^{\mathrm{span}}(\mathbf q).
\tag{CBR-R12.9}
```

At each $p^e\parallel D$,

```math
d_p=\min\{e,v_p(\Theta_0^{\mathrm{span}})\}.
\tag{CBR-R12.10}
```

*CBR-R12.9, CBR-R12.10 by the Smith form in CBR-R9, unit-coefficient kernel propagation
modulo $p$, the adjugate identity, and cyclic elimination to one scalar numerator.*

**CBR-R13 $[\mathrm P]$.**  Put
$\alpha=2^{1/u}$, $\eta=2^{\varepsilon/u}$,
$\sigma_i=r_{s_i}$, and

```math
\mathcal A_\alpha(L)
=\sum_{r=0}^{u-1}
\left(1-2^{-H_r^{\mathrm K}(L)}\right)\alpha^{u-1-r}.
```

For every coefficientwise positive rational repayment,

```math
\sum_{i=1}^K
\alpha^{\sigma_i}y_i3^{m_i}(\eta^{m_i}-1)
=Q_L^\partial(\alpha)
=2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right].
\tag{CBR-R13.5}
```

Moreover

```math
\mathcal A_\alpha(L)\ge\frac{K-1}{2^{M+1}},
\qquad
Q_L^\partial(\alpha)
\le2^M-\frac{K-1}{2}(\alpha-1).
\tag{CBR-R13.6}
```

For positive integral repayment, decreasing rearrangement and convexity give

```math
u3^{u/K}(2^{\varepsilon/u}-1)
\le2^M-\frac{K-1}{2}(2^{1/u}-1).
\tag{CBR-R13.9}
```

*CBR-R13.5, CBR-R13.6, CBR-R13.9 by evaluating the repayment identity at the positive
root of $X^u-2$, summing each source-free span geometrically, evaluating the boundary
representative at that root, applying scalar coarea, and rearranging the distinct Knight
exponents.*

**CBR-R14 $[\mathrm P]$.**  Every positive integral contracted amplitude is
pinned simultaneously by

```math
y_i\equiv2^{-\alpha_i}q_{s_{i+1}}\pmod{3^{m_{i+1}}},
\tag{CBR-R14.1}
```

The second pin is

```math
y_i\equiv-3^{-m_i}q_{s_i}\pmod{2^{\alpha_{i-1}}}.
\tag{CBR-R14.2}
```

If $\mu_i$ is the least positive CRT representative, then $y_i\ge\mu_i$,
and substitution into CBR-R13 yields the exact span--pin lower-bound
interface.  Also

```math
2\mid q_{s_{i+1}}\Longrightarrow2\mid y_{i+1},
\qquad
3\mid q_{s_{i+1}}\Longrightarrow3\mid y_i.
\tag{CBR-R14.6}
```

No nonempty proper $M=1$ contracted segment is neutral.  For $M=2$, the
only neutral two-internal-source motif is
$(A,m,q_1,q_2)=(1,1,3,-2)$ or its simultaneous sign reverse.

*CBR-R14.1, CBR-R14.2, CBR-R14.6 by reducing adjacent contracted equations modulo their
coprime prime-power coefficients, applying CRT and CBR-R13, and eliminating across a
segment while tracking its first three-adic and last dyadic source terms.*

**CBR-R15 $[\mathrm P]$.**  For every prime $p\mid D$,

```math
\mathsf K_p=\langle\overline\gamma_p\rangle
=\langle2,3\rangle\subseteq\mathbb F_p^\times,
\qquad
o_p^{\mathrm K}
=\operatorname{lcm}(\operatorname{ord}_p(2),\operatorname{ord}_p(3)).
\tag{CBR-R15.1}
```

A length-$d$ chord is resonant exactly when $o_p^{\mathrm K}\mid d$.
For nonresonant chords, anchored one-chord and homogeneous two-chord phase
solvability are exactly the coset tests

```math
-\frac{A}{w(1-\overline\gamma_p^d)}\in\mathsf K_p,
\tag{CBR-R15.5}
```

The homogeneous two-chord test is

```math
-\frac{1-\overline\gamma_p^{d_2}}
{1-\overline\gamma_p^{d_1}}\in\mathsf K_p.
\tag{CBR-R15.6}
```

*CBR-R15.1, CBR-R15.5, CBR-R15.6 by Bézout reconstruction of the Knight generator from
two and three, multiplicative order and odd-prime LTE, followed by division of the chord
equations by their nonzero factors.*

**CBR-R16 $[\mathrm P]$.**  Write the contracted circuit as
$a_iy_i-b_iy_{i+1}=q_i$, where $a_i=2^{\alpha_i}$ and
$b_i=3^{m_{i+1}}$.  The adjacent CRT pins give the unique decomposition

```math
y_i=\mu_i+\mathcal N_i^{\mathrm{pin}}t_i,
\qquad
\mathcal N_i^{\mathrm{pin}}=a_{i-1}b_i,
\qquad
t_i\in\mathbb Z_{\ge0}.
\tag{CBR-R16.1}
```

The correction vector satisfies a self-similar determinant-$D$ circuit

```math
a_{i-1}t_i-b_{i+1}t_{i+1}=d_i^{\mathrm{pin}},
\qquad
d_i^{\mathrm{pin}}
=\frac{q_i-a_i\mu_i+b_i\mu_{i+1}}{a_ib_i}.
\tag{CBR-R16.2}
```

With
$\Phi_i^{\mathrm{span}}=\alpha^{\sigma_i}3^{m_i}(\eta^{m_i}-1)$,
$W_i^{\mathrm{lift}}=\mathcal N_i^{\mathrm{pin}}\Phi_i^{\mathrm{span}}$,
and

```math
\mathfrak G_0(L)
=\sum_i\Phi_i^{\mathrm{span}}\mu_i
-2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right],
```

the exact positive lift budget is

```math
\mathfrak G_0(L)+\sum_iW_i^{\mathrm{lift}}t_i=0.
\tag{CBR-R16.3}
```

Thus $\mathfrak G_0>0$ excludes repayment,
$\mathfrak G_0=0$ forces $t=0$, and any nonzero lift obeys the quantized gap
$\mathfrak G_0\le-18(\eta-1)$.

*CBR-R16.1, CBR-R16.2, CBR-R16.3 by combining the adjacent coprime pins with CRT,
substituting their unique positive representatives into the contracted circuit and the
CBR-R13 span-area identity, and using the elementary lower bounds $\mathcal
N_i^{\mathrm{pin}}\ge6$ and $\Phi_i^{\mathrm{span}}\ge3(\eta-1)$.*

**CBR-R17 $[\mathrm P]$.**  Every nonzero pin defect forces a correction on
its specified side:

```math
d_i^{\mathrm{pin}}>0
\Longrightarrow
t_i\ge\left\lceil\frac{d_i^{\mathrm{pin}}}{a_{i-1}}\right\rceil,
\qquad
d_i^{\mathrm{pin}}<0
\Longrightarrow
t_{i+1}\ge\left\lceil\frac{-d_i^{\mathrm{pin}}}{b_{i+1}}\right\rceil.
\tag{CBR-R17.1}
```

On every maximal zero-defect block, either all corrections vanish or they
are a positive integer multiple of one primitive mixed-radix profile.
Summing the resulting forced block costs defines
$\mathfrak L_1^{\mathrm{pin}}(L)$ and gives the sufficient exclusion

```math
\mathfrak G_0(L)+\mathfrak L_1^{\mathrm{pin}}(L)>0
\Longrightarrow\text{no positive integral repayment}.
\tag{CBR-R17.3}
```

All defects vanish exactly when the adjacent minima $\mu_i$ already form the
exact positive integral solution.  Finally, two-sided radius-$r$ elimination
pins $y_i$ modulo at least $6^r$, so

```math
6^r>\frac{2^M}{3(\eta-1)}
\Longrightarrow
y_i\text{ is uniquely determined by its radius-}r\text{ window}.
\tag{CBR-R17.6}
```

*CBR-R17.1, CBR-R17.3, CBR-R17.6 by signwise rearrangement of the pin-lift circuit,
coprime propagation on zero-defect blocks, the exact positive lift budget, repeated
multi-edge elimination, and the individual amplitude bound from CBR-R13.*

**CBR-R18 $[\mathrm P]$.**  Assume now a coprime least-period
integer-admissible nonzero legal bridge with $M(L)\le2$.  Positive repayment
and octave ordering give

```math
U_0\ge u,
\qquad
x_{\min}\ge\frac{u}{2^M}.
\tag{CBR-R18.1}
```

For $M=1$, torus closure directly gives $\varepsilon<1$.  For $M=2$, the
CBR-R13 span identity, baseline span/divisibility costs, and the three-level
area--pin incidence inequality give the same conclusion.  Therefore

```math
0<\varepsilon_{n,u}<1,
\qquad
n=\lceil u\log_2 3\rceil.
\tag{CBR-R18.5}
```

*CBR-R18.1, CBR-R18.5 by the positive integral repayment-mass floor; torus closure in
height one; and, in height two, the exact span-area identity combined with source
divisibility, transition incidence, and the contradiction obtained from
$\varepsilon>1$.*

**CBR-R19 $[\mathrm P/\mathrm I]$.**  Under CBR-R18, for $u\ge67$,

```math
\frac12<\frac zu<\frac35,
\tag{CBR-R19.1}
```

Thus the cyclic lower-mechanical increment word contains neither `00` nor
`111`.  Every repayment span also satisfies

```math
m_i3^{m_i}(\eta-1)\le4,
\qquad
y_i\le\frac4{3(\eta-1)}.
\tag{CBR-R19.2}
```

If $n/u$ is not a continued-fraction convergent of $\log_2 3$, Legendre's
theorem yields $m_{\max}\le2\log_3u+O(1)$ and
$K\ge u/(2\log_3u+O(1))$.  On every closest row, including upper
convergents, Gouillon's imported estimate yields

```math
m_{\max}=O(\log u),
\qquad
K=\Omega(u/\log u).
\tag{CBR-R19.4}
```

Together with CBR-R17.6, the exact determining radius is polylogarithmic in
$u$ on this domain.

*CBR-R19.1, CBR-R19.2, CBR-R19.4 by closest-row slope bounds and mechanical
balancedness, termwise positivity in the CBR-R13 span identity, Legendre's theorem off
convergents, and the imported Gouillon lower bound RBN-R9.3 on all closest rows.*

**CBR-C2 $[\mathrm{CAP}/\mathrm N]$.**  On the complete declared CBR-E2
sample of 5,874 coefficientwise positive rational low-height repayments
(1,345 height one and 4,529 height two; 407,037 contracted edges), exact
algebraic sign certification found

```math
\#\{\mathfrak G_{\mathrm{pin}}>0\}=5{,}844,
\qquad
\#\{\mathfrak G_{\mathrm{pin}}<0\}=30,
\qquad
\#\{\mathfrak G_{\mathrm{pin}}=0\}=0.
\tag{CBR-C2.2}
```

Restoring every CRT cost to its actual Knight exponent leaves 22 negative
cases, all at height two: nine on $(46,29)$ and 13 on $(65,41)$.  Hence the
proposed universal strict span--pin inequality is false over all legal
low-height bridges.  No sampled residual is asserted integer admissible, and
the certificate does not rule out a stronger condition derived from
admissibility.

*CBR-C2.2 by exact-integer construction of the algebraic cost polynomial, certified
rational bracketing of the positive root of $X^u-2$, and directed-rounding evaluation of
every ordering and sign on the full stated deterministic sample.*

### Selector-Phase Results

SP-R1--SP-R37 form the canonical selector-phase library:

| Results | Exact content | Open boundary |
|---|---|---|
| SP-R1--SP-R5 | address recurrence, zero-tail itinerary, suffix residue and affinity, global shadow and lift | no selector exclusion |
| SP-R6--SP-R12 | centered and pullback fences, witness damage, low-entry supply, branch partition, local cancellation and margin | no universal witness or global shifted-margin theorem |
| SP-R13 | one-residue selector-alignment equivalence | no automatic emptiness or WU-R17 identification |
| SP-R14--SP-R23, SP-N1 | floor-phase normal forms and exact modular reductions | row-uniform closing inequalities remain open |
| SP-R24--SP-R29 | terminal-carry reductions and finite terminal exclusion | SP-R28--SP-R29 have finite certified scope only |
| SP-R30--SP-R37 | endpoint/contact identities and conditional exits | useful-contact forcing and global routing remain open |

*By SP-R1--SP-R12's exact cylinder, fence, branch, and local-margin
derivations; SP-R14--SP-R27's exact floor-phase, modular, and terminal-carry
reductions; and SP-R30--SP-R37's affine endpoint and contact identities.*

For
$I_{p_{\mathrm{sel}}}
=[\alpha_{p_{\mathrm{sel}}},\beta_{p_{\mathrm{sel}}}]\cap\mathbb Z$, put

```math
W_{p_{\mathrm{sel}}}
=\beta_{p_{\mathrm{sel}}}-\alpha_{p_{\mathrm{sel}}}+1,
\qquad
\Pi_{\mathrm{sel}}=3^{o_{\mathrm{sel}}},
\qquad
r_Q\equiv2^{-\ell_{\mathrm{sel}}}c_{\mathrm{sel}}
\pmod{\Pi_{\mathrm{sel}}},
```

```math
\tau_{p_{\mathrm{sel}}}
=[\beta_{p_{\mathrm{sel}}}-r_Q]_{\Pi_{\mathrm{sel}}}.
```

**SP-R13 $[\mathrm P]$.**

```math
\mathcal M_{p_{\mathrm{sel}}}
=I_{p_{\mathrm{sel}}}\cap
(r_Q+\Pi_{\mathrm{sel}}\mathbb Z),
\qquad
\mathcal M_{p_{\mathrm{sel}}}=\varnothing
\Longleftrightarrow
\tau_{p_{\mathrm{sel}}}\ge W_{p_{\mathrm{sel}}}.
\tag{SP-R13}
```

*By backward parametrization from $\beta_{p_{\mathrm{sel}}}$ in the unique
residue class modulo $\Pi_{\mathrm{sel}}$.*

**SP-R28--SP-R29 $[\mathrm{CAP}]$.** On exactly the $19$ positive-$D$
canonical convergent rows with $4\le n\le10{,}000$, the certified terminal
language has $26$ bad states, $7$ bad edges, no bad cycle, maximum bad-edge
span $4$, and

```math
\mathcal M_{p^*}=\varnothing.
\tag{SP-R29}
```

The certificate contains $109$ candidate edges: $107$ admitted and $2$
rejected nonbad unobserved-gap-factor transitions. No claim extends beyond
the certified rows and language.

*SP-R29 by exhaustive state-language extraction, decreasing-rank verification on every
bad edge, and exact rowwise verification of both terminal boundary flags.*

WU-R17 and SP-R13 use different coordinates. No proved theorem identifies
their depths, odd counts, residue classes, truncation ranges, or targets.

## 12. Current Empirical Results

**CBR-E1 $[\mathrm E]$.** The exact broad grid contains $142{,}770$ sampled
legal bridges on the closest positive-$D$ coprime row for every
$40\le n\le300$. CBR-R5 excludes $84{,}828$ and leaves $57{,}942$; no
record with $K\le5$ survives, and $2{,}623$ survivors have $M\le2$.
No sampled bridge is integer-admissible.

*By exact seeded generation, deduplication, repayment-content evaluation,
full bridge congruence, and CBR-R5 profile reclassification on the stated
panel.*

**CBR-E2 base panel $[\mathrm E]$.** The targeted panel contains $155{,}220$ unique
exact-height bridges with $M\in\{1,2\}$ on the closest positive-$D$ coprime
row for every $40\le n\le300$. CBR-R5 excludes $142{,}330$; CBR-R7 excludes
another $9{,}151$; $3{,}739$ positive/octave-ordered responses remain.
Among those, $260$ have a nontrivial boundary gcd and none has full modulus
gcd. There are no boundary-congruence or full-bridge hits.

*By exact seeded low-height generation, CBR-R5 profile evaluation, full
repayment inversion, CBR-R7 sign/octave testing, and exact congruence checks
on the stated panel.*

**WU-E3 $[\mathrm E]$.** On all $26$ positive-$D$ catalog rows with
$505\le n\le10^6$, every WU-R14 forced completion has deficient odd count;
the deficits range from $-146$ to $-29{,}399$. Across five proportional cuts
per row,

```math
\max(\tau_B-B)=8,
\qquad
\mathscr E(U;R)<\varepsilon
\quad\text{on all }130\text{ row/cut records}.
\tag{WU-E3}
```

*By exact forced completion, weight comparison, address-continuation
measurement, and WU-R18 integer comparison on the declared catalog panel.*

**WU-E4 $[\mathrm E/\mathrm N]$.** On $9{,}548$ exact row/cut records from
the dense $505\le n\le5000$ panel, the logarithmic panel through $n=10^6$,
and the eligible catalog rows,

```math
\max C_B=12.
\tag{WU-E4}
```

*By exact $2$-adic valuation of the WU-R16 mechanical Hensel quotient on all
$9{,}548$ records.*

The observed tail is close to $2^{-c}$; no universal or asymptotic bound
follows.

**PLC-E1 $[\mathrm E]$.** For all $738{,}963$ legal two-Knight-interval caps
in the $141$ eligible coprime rows through $n=60$,

```math
D\nmid R_2(Q_J),
\qquad
D\nmid R_3(Q_J),
\qquad
\exists p^e\parallel D:\ a_p<e\ \text{and}\ b_p<e.
\tag{PLC-E1}
```

The $2{,}064{,}674$ prime-power records comprise $2{,}023{,}198$ clean
killers, $41{,}403$ exact hits, $73$ switch-filled primes, and no
partial-switch killers. Neither ordering of $a_p,b_p$ holds on this domain.

*PLC-E1 by exhaustive exact enumeration of the stated caps, integer resultants, complete
factorization of $D$, and direct prime-power depth comparison.*

## 13. Known Open Facts

These facts are open and are not attached to a single proved result unless a
result interface is named.

1. **Low-height pin--lift closure:** CBR-R17 gives exact signed block demands
   and a sufficient exclusion, but no theorem proves that every nonzero
   defect vector satisfies
   $\mathfrak G_0+\mathfrak L_1^{\mathrm{pin}}>0$ on the closest-row
   admissible domain; the pin-perfect branch is also not excluded.
2. **Sign-changing boundary-work closure:** for $M(L)\ge3$, CBR-R6 does not
   yet yield an isolated-boundary contradiction or a diffuse-work lower bound.
3. **Two-order high-rank closure:** CBR-R3, CBR-R5, CBR-R8, and RBN-R2 do not
   yet convert Knight/temporal boundary complexity into contradiction.
4. **Noncoprime completion:** RBN-R12d gives $d$ reduced operator blocks but
   does not control the full-modulus cyclotomic cofactor.
5. No theorem bounds $C_B=\tau_B-B$ on cycle-facing row families or identifies
   the WU-R17 and SP-R13 coordinate systems.
6. No finite-exponent relation lattice has a proved legal conformal generation
   theorem. RE-R6 does not transfer sign, positivity, support, or locality
   among representatives.
