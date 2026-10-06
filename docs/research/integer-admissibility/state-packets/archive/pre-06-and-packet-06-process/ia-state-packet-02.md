# Integer Admissibility — State Packet 02

Status: task-neutral theory, empirical, and accepted-program state packet  
Current through: 2026-07-19

Included result state: SP-R1--SP-R37 and SP-N1; WU-R1--WU-R20 and
WU-E3--WU-E4; RE-R1--RE-R6; RBN-R1--RBN-R12; CBR-R1--CBR-R8 and CBR-C1;
CBR-E1--CBR-E2; PLC-E1; ER1--ER4, ER9, and ER10. Unpromoted conjectures and
probe interpretations are excluded.

## Program Context

The accepted organizing framework is the **Resonant Extension**, the decorated
cyclic integral extension proved by RE-R1--RE-R6. On 2026-07-19 the active strategy advanced
to IA Directions 03 after CBR-R2--CBR-R8 proved canonical boundary extraction,
legal inversion, nested layers, positive/full-support repayment, all-gap
packing, boundary energy, low-height positivity, and unit-free row-uniform
boundary complexity. Canonical results files and the theory and empirical
indexes govern mathematical status.

The current residual is not the earlier universal bridge-to-bounded-circuit
dichotomy. CBR-R1 disproves the proposed all-legal direct loss bounds, while
CBR-R8 proves that every least-period admissible canonical boundary must pay
row-uniform support/height complexity without any coefficient-wise
$3$-adic-unit hypothesis. The live closure interfaces are:

1. contradict the CBR-R7 strict octave ordering when $M(L)\le2$;
2. convert CBR-R6 positive boundary work into an isolated-boundary or
   diffuse-work contradiction when $M(L)\ge3$;
3. combine large Knight-order complexity with the temporal boundary budget,
   RBN-R2 sliding closure mass, Green loss, or lift-zero rigidity; and
4. complete the noncoprime cyclotomic layer isolated by RBN-R12d.

RBN-R10 already excludes every legal two-Knight cap on the hypothetical-cycle
domain under the stated Hercher--Barina import. RBN-R8--RBN-R9 apply only when
every nonzero coefficient is a $3$-adic unit; CBR-R8 is the separate unit-free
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
\tag{\text{Status.Key}}
```

Here $[\mathrm P/\mathrm I]$ means a repository proof using an imported
theorem, and $[\mathrm E/\mathrm N]$ means finite empirical evidence for a
stated non-mechanism. Canonical result codes label proved displays
wherever available. Definitions and empirical statements use stable semantic
labels.

## 1. Cycle, Row, And Exact-Return Coordinates

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2}.
\tag{\text{F1.Branches}}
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
\tag{\text{F1.Row}}
```

```math
2^nT_w(x)=3^ux+\rho(w),
\qquad
X_j=\frac{\rho_j(w)}D,
\qquad
m(w)=\min_jX_j.
\tag{\text{F1.FixedProfile}}
```

For a hypothetical integer cycle, $x_{\min}:=\min_jX_j=m(w)$ is its least
coordinate. Also put

```math
\Lambda_{n,u}=\frac{2^n}{3^u}>1.
\tag{\text{F1.ExpansionRatio}}
```

$\rho_j$ denotes the translation numerator of the rotation rooted at phase
$j$. The rational cyclic profile satisfies

```math
X_{j+1}=a_{w_j}X_j+\frac{w_j}{2},
\qquad
a_0=\frac12,
\quad
a_1=\frac32.
\tag{\text{F1.ProfileRecurrence}}
```

Let $R_j\in[0,2^n)$ be the unique parity-cylinder residue of the same rooted
word. Put

```math
E_j=DR_j-\rho_j,
\qquad
T_{w^{(j)}}(R_j)-R_j=-\frac{E_j}{2^n}.
\tag{\text{F2.Defect}}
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
\tag{\text{F2}}
```

On this integral branch,

```math
E_j=-D2^n\upsilon_j,
\qquad
T_{w^{(j)}}(R_j)-R_j=D\upsilon_j.
\tag{\text{F2.Lift}}
```

Thus $E_j=0\Longleftrightarrow R_j=X_j\Longleftrightarrow\upsilon_j=0$ is the
**lift-zero** case at the selected root, not the general integer-cycle
criterion. Divisibility in (F2), unlike lift-zero, is rotation invariant.
Equivalently, the integer coefficient matrix $A_w$ of the $n$ cyclic branch
equations has

```math
[\mathrm P]\qquad
\operatorname{SNF}(A_w)=\operatorname{diag}(1,\ldots,1,D).
\tag{\text{F3}}
```

*By affine branch composition, parity-cylinder uniqueness, rotation of the
fixed-point equation, and the cyclic Smith reduction of $A_w$.*

Every positive integer cycle also satisfies the global torus closure identity

```math
[\mathrm P]\qquad
\prod_{j:X_j\ \mathrm{odd}}\left(1+\frac1{3X_j}\right)
=\frac{2^n}{3^u}=\Lambda_{n,u},
\tag{\text{TorusClosure}}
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
\tag{\text{WU-R1.Defect}}
```

*By the phasewise divisibility criterion (F2).*

Define the scale-free integral-return quality

```math
Q_j^{\mathrm{int}}
=
\log_2
\frac{\min(R_j,T_{w^{(j)}}(R_j))}{\mathfrak d_j},
\tag{\text{WU-R2.Quality}}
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
\tag{\text{LiftZeroQuality.Def}}
```

with $Q_j=+\infty$ when $E_j=0$. For $E_j\ne0$, (F2.Defect) gives

```math
Q_j
=
\log_2\frac{2^n\min(R_j,T_{w^{(j)}}(R_j))}{|E_j|}.
\tag{\text{LiftZeroQuality.Eval}}
```

This $Q_j$ measures closeness of the least representative to lift-zero; it is
not a general exact-cycle criterion when $\upsilon_j>0$. No threshold separating
“near” and “far” is canonical yet. A cycle-facing inverse theorem should use
$Q_j^{\mathrm{int}}$, or first prove a selected-root lift-zero interface such
as (F8.LowEntry)--(F8.Suffix).

The trivial positive cycle is $\{1,2\}$, with least parity length $2$.
“Nontrivial” excludes it.

## 2. Finite Front And Near-Critical Rows

```math
\varepsilon=n-u\log_2 3>0.
\tag{\text{Row.Epsilon}}
```

```math
[\mathrm I]\qquad
x_{\min}>2^{71}
\tag{\text{Barina.Basin}}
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
\tag{\text{CB-R8}}
```

*By CB-R8: the exact AB envelope and continued-fraction certificate underlying
(CB-R8), followed by the imported basin bound (Barina.Basin).*

The certificate is exact for its direct envelope. The next upper
semiconvergent is

```math
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991}.
\tag{\text{CB-R8.NextRow}}
```

An independent Hercher--Barina import gives the stronger numerical front

```math
[\mathrm I]\qquad
n>2.179\cdot10^{11}
\tag{\text{Hercher-Barina.Length}}
```

for any nontrivial positive cycle.

Two additional imported cycle restrictions are available:

```math
[\mathrm I]\qquad
\text{every nontrivial positive cycle has at least }92\text{ local minima},
\tag{\text{Hercher.Minima}}
```

and, using the same Barina verification through $2^{71}$,

```math
[\mathrm I]\qquad
\text{every nontrivial positive cycle has more than }1.375\times10^{11}
\text{ odd elements.}
\tag{\text{Hercher-Barina.OddCount}}
```

*By Hercher's local-minimum and odd-member theorems, with Barina's verified
range supplying the $3\cdot2^{69}$ hypothesis for the odd-member bound.*

The unresolved asymptotic rows are the upper rational approximants to
$\log_2 3$, where $\varepsilon$ is exceptionally small.

## 3. AB Minimax And Canonical Bridge

Assume the AB strip

```math
z\le u<2z.
\tag{\text{AB-R8.Strip}}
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
\tag{\text{AB-R6.Gaps}}
```

```math
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
M_{u,z}=\sum_{t=0}^{u-1}\omega_t,
\qquad
m_A=\frac{M_{u,z}}D.
\tag{\text{F5}}
```

```math
[\mathrm P]\qquad
m(w)\le m_A
\tag{\text{AB-R8}}
```

for every word in the row; equality is the mechanical AB necklace up to
rotation.

*By AB-R1--AB-R8: eliminate zero defects and long one-runs by local ascents,
then use mechanical balancing for equality in (AB-R8).*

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
\tag{\text{R6.Language}}
```

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
P(t)=\left\lfloor\frac{tz}{u}\right\rfloor-L_t.
\tag{\text{R6.Reconstruction}}
```

Conversely, every integer array satisfying (R6.Language) reconstructs by
(R6.Reconstruction) a unique legal maximum-walk-rooted gap word and hence a
rooted parity word. Older
results and work ledgers may denote $\boldsymbol\gamma=(\gamma_t)_t$ by
$g=(g_t)_t$; the symbol $g_j$ below is reserved for the closure gap.

Its canonical numerator and rooted loss are

```math
F(L)=\sum_{t=0}^{u-1}\omega_t2^{-L_t},
\qquad
\Delta(L)=M_{u,z}-F(L),
\tag{\text{R1}}
```

```math
[\mathrm P]\qquad
\Delta(L)
=
\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t,
\tag{\text{R3.Superlevels}}
```

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\Delta(L)\equiv M_{u,z}-D\pmod{2D}.
\tag{\text{R4}}
```

*By substituting the legal-bridge reconstruction into the translation
numerator, expanding $1-2^{-L_t}$ by dyadic superlevels, and reducing the
integer-admissibility congruence modulo $2D$.*

For the rooted AB loss and the rotation-competition loss,

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)=\Delta(L),
\qquad
\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
=
F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)-\rho_{\min}([\boldsymbol\gamma]),
\tag{\text{R14.Definitions}}
```

there is an exact total-loss decomposition

```math
[\mathrm P]\qquad
M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+
\Delta_{\mathrm{rot}}(\boldsymbol\gamma).
\tag{\text{R14}}
```

Hence any least-period nontrivial positive cycle must satisfy the cycle-facing
loss bound

```math
[\mathrm P/\mathrm I]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+
\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
\le
D(m_A-2^{71}),
\tag{\text{R15}}
```

because every cycle coordinate lies above the verified basin.

*By R14--R15: the exact decomposition (R14) and imported basin bound
(Barina.Basin).*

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
\tag{\text{R16}}
```

Writing

```math
r_{u,z}=(M_{u,z}-D)\bmod 2D = 2r_0,
\qquad
e=\left\lfloor\frac{pn}{u}\right\rfloor-1,
\tag{\text{R17.Parameters}}
```

every admissible loss has

```math
\Delta(L)=r_{u,z}+2jD=2(r_0+jD),
\qquad
j\in\mathbb Z_{\ge0},
\tag{\text{R17.LossBand}}
```

and exact admissibility forces the first-loss-cylinder congruence

```math
[\mathrm P]\qquad
j\equiv \eta_e^{\mathrm{band}}+2^{e-1}\pmod{2^e},
\qquad
\eta_e^{\mathrm{band}}\equiv-r_0D^{-1}\pmod{2^e},
\tag{\text{R17.BandClass}}
```

when $e\ge1$. In particular $p=1$ is inadmissible in the IA AB strip, and any
candidate integer

```math
x=\frac{F(L)}D
\tag{\text{R17.Candidate}}
```

lies in the pinned prefix cylinder

```math
[\mathrm P]\qquad
x\equiv D^{-1}M_{u,z}\pmod{2^e}.
\tag{\text{R17.Cylinder}}
```

*By R16--R17: isolate the unique least-valuation summand in (R16), then combine
it with the loss progression (R17.LossBand) and residue band (R4).*

## 4. Green Response, Contact Mass, And Local Ladder

At odd-step root $i$, let $P_i(t)$ be the zero-gap prefix sum of the rotation
beginning at $i$, and define the candidate and mechanical rooted numerators

```math
F_i(\boldsymbol\gamma)
=
\sum_{t=0}^{u-1}2^{t+P_i(t)}3^{u-1-t},
\qquad
A_i=F_i(a).
\tag{\text{R35.RootedData}}
```

Thus $A_i$ retains its canonical glossary meaning as the mechanical rooted
numerator. Put $\alpha_i=A_i/D$, $x_i=F_i(\boldsymbol\gamma)/D$, and

```math
y_i=2^{-L_i}x_i,
\qquad
Z_i=\alpha_i-y_i.
\tag{\text{R35.Gauge}}
```

```math
[\mathrm P]\qquad
2^{a_i+1}Z_{i+1}=3Z_i+(1-2^{-L_i}).
\tag{\text{R35.Recurrence}}
```

For the cyclic Green inverse $\mathcal G_a^{-1}$,

```math
[\mathrm P]\qquad
Z
=
\sum_{h\ge1}2^{-h}
\mathcal G_a^{-1}\mathbf1_{\{L\ge h\}}.
\tag{\text{R35.Green}}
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
\tag{\text{W8}}
```

Define $m(L):=m(w_L)$ for the rooted word $w_L$ reconstructed from the legal
bridge $L$.

With

```math
Q_2(L)=\sum_t2^{-L_t},
\tag{\text{W1.DyadicMass}}
```

```math
[\mathrm P]\qquad
Q_2(L)=\sum_{h\ge1}2^{-h}|\{t:L_t<h\}|,
\tag{\text{W2}}
```

and if the binary word has $k$ cyclic one-runs,

```math
[\mathrm P]\qquad
Q_2(L)<4k.
\tag{\text{W10}}
```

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
\tag{\text{W9.Identity}}
```

Thus for every $H\ge1$ and $0\le\eta\le1$,

```math
[\mathrm P]\qquad
\mu_0(E_H(L))\le\eta
\Longrightarrow
\frac{m(L)}{m_A}
\le
\eta+(1-\eta)2^{-H},
\tag{\text{W9.Forward}}
```

and conversely, if $Q_{2,\pi_0}(L)\ge\kappa>2^{-H}$, then

```math
[\mathrm P]\qquad
\mu_0(E_H(L))
\ge
\frac{\kappa-2^{-H}}{1-2^{-H}}.
\tag{\text{W9.Inverse}}
```

This is the exact weighted localization principle for forcing substantial
mechanical mass into low bridge height.

*By R35--R36 and W8--W9: use the gauge recurrence (R35.Recurrence), Green superposition
(R35.Green), and weighted superlevel expansion (W9.Identity).*

The $\rho$ local-ladder program uses
$\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma)$ and

```math
[\mathrm P]\qquad
2^{\gamma_i+1}F_{i+1}=3F_i+D.
\tag{\text{RLL-R1}}
```

The balanced mechanical necklace globally maximizes
$\rho_{\min}([\boldsymbol\gamma])$. An oriented unit
transfer

```math
\gamma_q\mapsto \gamma_q-1,
\qquad
\gamma_{q-1}\mapsto \gamma_{q-1}+1
\tag{\text{RLL-R3.Transfer}}
```

strictly increases $\rho_{\min}([\boldsymbol\gamma])$ exactly when

```math
\widetilde F_q>2\min_i\widetilde F_i,
\qquad
\widetilde F_i:=F_i-3^{u-1}.
\tag{\text{RLL-R3.Criterion}}
```

Here $\widetilde F_i$ is the canonical local-ladder shifted numerator; older
RLL documents may denote it by $A_i$. It is distinct from the mechanical
numerator $A_i$ in (R35.RootedData).

```math
[\mathrm P]\qquad
\gcd(u,z)=1, \boldsymbol\gamma\text{ nonbalanced}
\Longrightarrow
\text{such an ascent exists}.
\tag{\text{RLL-R5}}
```

The general primitive mixed zero-return local-ladder case remains open. These
Archimedean ascent coordinates do not themselves impose $D\mid F_i$.

*By the exact cyclic numerator recurrence, the oriented-transfer comparison,
and the proved coprime nonbalanced ascent theorem RLL-R5.*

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
\tag{\text{W7}}
```

Along near-critical rows with $u\asymp n$ and $\varepsilon\to0$,

```math
m_A=\Theta\!\left(\frac{u}{\varepsilon}\right),
\qquad
\frac{m_{\min}}{m_A}=\Theta\!\left(\frac1n\right).
\tag{\text{W7.Asymptotic}}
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
\tag{\text{W7.BasinCutoff}}
```

```math
[\mathrm N]\qquad
0<\varepsilon\le\varepsilon_{\min}(u;X_{\mathrm{known}})
\Longrightarrow
m(w)\ge X_{\mathrm{known}}
\quad\text{for every word }w.
\tag{\text{W7.Nonmechanism}}
```

In this terminal critical regime, floor size plus a fixed finite basin
excludes no word.

For bounded cyclic one-run count $k$ along a near-critical family with
bounded $\Lambda_{n,u}$,

```math
[\mathrm P]\qquad
\frac{m(w)}{m_A}=O\!\left(\frac{k}{n}\right).
\tag{\text{W5.FewRuns}}
```

This is useful before the terminal cutoff, but not a terminal exact-return
obstruction.

*By the imported exact clumped-word row minimum, its near-critical asymptotic,
and the cyclic partial-product bound for words with $k$ one-runs.*

## 6. Parity Cylinder, Carry Cocycle, And Low Entry

Every finite word is realized by one integer residue class modulo $2^n$:

```math
[\mathrm P]\qquad
x\text{ follows }w
\Longleftrightarrow
x\equiv R(w)\pmod{2^n}.
\tag{\text{SP-R1.Cylinder}}
```

Thus finite integer realizability is not an exclusion mechanism.

Put $H=2^{n-1}$. For rotations,

```math
R_{j+1}=T_{w_j}(R_j)+\kappa_jH,
\tag{\text{Carry.Recurrence}}
```

```math
[\mathrm P]\qquad
\kappa_j\in
\begin{cases}
\{0,1\},&w_j=0,\\
\{-2,-1,0,1\},&w_j=1.
\end{cases}
\tag{\text{Carry.Alphabet}}
```

Define

```math
g_j=\frac{R_j-X_j}{H}=\frac{E_j}{DH}.
\tag{\text{WU-R1.Gap}}
```

```math
[\mathrm P]\qquad
g_{j+1}=a_{w_j}g_j+\kappa_j,
\qquad
g_{j+n}=g_j.
\tag{\text{WU-R1.Recurrence}}
```

Lift-zero at phase $j$ is $g_j=0$. General integral return is instead

```math
[\mathrm P/\mathrm I]\qquad
g_j=-2k_j\in2\mathbb Z_{\le0}
\quad\text{at one/every phase}.
\tag{\text{WU-R1.Lattice}}
```

A quantitative separation of noncycle periodic solutions from this even
nonpositive lift lattice would be a direct far-return theorem. Merely bounding
nonzero $|g_j|$ cannot exclude lifted integer cycles.

Write the rooted cylinder residue

```math
R=\sum_{t=0}^{n-1}\ell_t2^t.
\tag{\text{SP-R1.Address}}
```

The exact triangular-address construction gives quotients
$q_t^{\mathrm{tri}}$ from the lower address bits and gives

```math
[\mathrm P]\qquad
\ell_t\equiv w_t-q_t^{\mathrm{tri}}\pmod2.
\tag{\text{SP-R1.Triangular}}
```

For a cap $B<n$,

```math
[\mathrm P]\qquad
R<2^B
\Longleftrightarrow
\ell_t=0\quad(B\le t<n).
\tag{\text{SP-R1.ZeroTail}}
```

Let $q_0=R$ and $q_{t+1}=T_{w_t}(q_t)$ be the integer shadow. On the
zero-address suffix, the triangular quotients in (SP-R1.Triangular) coincide with this
shadow,
and

```math
[\mathrm P]\qquad
w_t\equiv q_t\pmod2,
\qquad
q_{t+1}=T_{w_t}(q_t),
\tag{\text{SP-R2.Itinerary}}
```

so the suffix is an actual integer Collatz itinerary. If

```math
s_t=\sum_{i=B}^{B+t-1}w_i,
\qquad
P_t=\frac{3^{s_t}}{2^t},
\qquad
\delta_B=X_B-q_B,
\tag{\text{SP-R4.Parameters}}
```

then

```math
[\mathrm P]\qquad
X_{B+t}=q_{B+t}+P_t\delta_B.
\tag{\text{SP-R4}}
```

The whole-cycle version of (SP-R4) is obtained by putting

```math
\delta_{\mathrm{cyc}}=1-\frac{3^u}{2^n}=\frac D{2^n},
\qquad
\Delta_{\mathrm{sh}}=T_w(R)-R,
\qquad
E_{\mathrm{sh}}=\frac{\Delta_{\mathrm{sh}}}{\delta_{\mathrm{cyc}}},
\qquad
A_t^{\mathrm{hom}}=\prod_{m<t}a_{w_m}.
\tag{\text{SP-R5.Parameters}}
```

Then

```math
[\mathrm P]\qquad
X_t=q_t+A_t^{\mathrm{hom}}E_{\mathrm{sh}}
\quad(0\le t\le n).
\tag{\text{SP-R5}}
```

On the integral branch (F2), the cycle-lift corollary gives
$X_j=R_j+2^n\upsilon_j$ with $\upsilon_j\ge0$ at every cyclic root. Lift-zero at the
selected root is $E_{\mathrm{sh}}=0$. The superscript distinguishes the
homogeneous multiplier $A_t^{\mathrm{hom}}$ from the mechanical numerator
$A_i$ in Section 4.

*By SP-R5, proved by induction on $t$: the rational profile and integer shadow
follow the same affine branches, giving (SP-R5).*

Low entry alone gives only

```math
[\mathrm P]\qquad
q_B<2^{2B}.
\tag{\text{SP-R3.EntryBound}}
```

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
\tag{\text{F8.LowEntry}}
```

Here $0<\alpha<1$ and $\alpha n\le B(n)\le n$ eventually. The full-tail
singleton conclusion below uses $\alpha<1/3$.

For $B(n)=\lceil n/4\rceil$ and $n\ge505$, the full terminal suffix is pinned:

```math
[\mathrm P/\mathrm I]\qquad
X_B=q_B=r_2(w_B\cdots w_{n-1}).
\tag{\text{F8.Suffix}}
```

Here $r_2(s)\in[0,2^{|s|})$ is the unique parity-cylinder residue of the
finite suffix word $s$.

Indeed, the imported explicit Rhin two-logarithm estimate
$\Lambda=n\log2-u\log3>\exp[-13.3(0.46057+\log u)]$, the AB envelope, and
$u<n/\log_2 3$ give $m_A<0.211n^{14.3}$; this is below
$2^{\lceil n/4\rceil}$ for every $n\ge505$.

*By F8 and SP-R5: combine the address equivalence
(SP-R1.Triangular)--(SP-R2.Itinerary), suffix propagation (SP-R4), global shadow
identity (SP-R5.Parameters)--(SP-R5), and the explicit Rhin estimate.*

## 7. Established Arithmetic Compression

### Zero and singleton bridge

```math
[\mathrm P/\mathrm I]\qquad
L=0
\Longrightarrow
\text{no least-period nontrivial positive cycle}
\tag{\text{F7}}
```

using Knight's high-cycle theorem in coprime rows and primitivity in repeated
rows.

*By F6--F7: use Knight's high-cycle theorem in coprime rows; in repeated rows
the mechanical necklace is a proper power, contradicting primitivity.*

```math
[\mathrm P/\mathrm I]\qquad
L=e_p
\Longrightarrow
\text{no nontrivial positive cycle}.
\tag{\text{R45}}
```

Here $e_p$ is the bridge with value $1$ at phase $p$ and $0$ elsewhere.

The singleton proof uses geometric-cofactor divisibility for
$\gcd(n,u)>1$, and Knight-order sparse polynomials, dual nonzero resultants,
explicit exponential bounds, and the finite cycle front for $\gcd(n,u)=1$.
It does not show that bridge rank is a general induction parameter.

*By R42 and R44--R45: combine noncoprime geometric-cofactor divisibility with
the coprime sparse-polynomial/resultant argument and finite front (CB-R8).*

More generally, the cycle-facing weighted-support budget gives

```math
[\mathrm P/\mathrm I]\qquad
\sum_{t:L_t>0}\omega_t
\le
2M_{u,z}\!\left(1-\frac{2^{71}}{m_A}\right),
\tag{\text{R32.Weight}}
```

and therefore, with $s(L)=|\{t:L_t>0\}|$ and
$S_u(\Lambda)=\sum_{j=0}^{u-1}\Lambda^{j/u}$,

```math
[\mathrm P/\mathrm I]\qquad
s(L)
<
4S_u(\Lambda_{n,u})\!\left(1-\frac{2^{71}}{m_A}\right).
\tag{\text{R32.Support}}
```

So any row satisfying

```math
4S_u(\Lambda_{n,u})\!\left(1-\frac{2^{71}}{m_A}\right)\le r+1
\tag{\text{R32.Router}}
```

forces physical support size $s(L)$ at most $r$; in particular the thresholds
$r=0,1,2$ reduce the cycle problem to support size $0$, $1$, or $2$
respectively. This does not bound token rank or Knight-interval rank.

*By R32: combine the superlevel loss (R3.Superlevels), total-loss bound
(R14)--(R15), and the row-weight lower bound encoded by
$S_u(\Lambda_{n,u})$.*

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
\tag{\text{R24.Lifts}}
```

with

```math
R(UV)=R(U)+2^{n_U}a_{\mathrm{bin}},
\qquad
H(UV)=H(V)+3^{u_V}b_{\mathrm{ter}}.
\tag{\text{R24.Composition}}
```

Under $b_{\mathrm{ter}}=0$ and $3^{u_U}>2^{n_V}$,
(R24.Lifts)--(R24.Composition) force

```math
a_{\mathrm{bin}}=0,
\qquad
H(U)=R(V),
\qquad
\mathcal C(UV)=(R(U),H(V)).
\tag{\text{R25}}
```

Then any closing prefix $P$ of length $B$ and weight $k$ is pinned to

```math
\rho(P)=\Xi(U,V):=2^BR(U)-3^kH(V).
\tag{\text{R26}}
```

A nonzero legal completion requires $0<\Xi(U,V)<A_{\mathrm{pref}}$, where
$A_{\mathrm{pref}}$ is the corresponding mechanical prefix numerator, and
has residual $K_B=A_{\mathrm{pref}}-\Xi(U,V)$; the same unique
least-valuation and prefix-support argument used in
(R16)--(R17.BandClass) applies.

*By R24--R26: use the lift formulas (R24.Lifts)--(R24.Composition), no-lift
consequence (R25), and cross-determinant completion (R26).*

### Noncoprime repeated blocks

Let $d=\gcd(n,u)>1$, $n=dn_0$, $u=du_0$,

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
S_d=\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}.
\tag{\text{R48.BlockData}}
```

Decompose $L$ into legal bridges $K^{(j)}$ of the reduced row $(n_0,u_0)$.
Then

```math
[\mathrm P]\qquad
\Delta(L)
=
\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}\Delta_0(K^{(j)}),
\tag{\text{R48.Decomposition}}
```

and integer admissibility requires

```math
S_d\mid\Delta(L).
\tag{\text{R48.Cofactor}}
```

After subtracting a repeated background $K$, put

```math
\delta_j=\Delta_0(K^{(j)})-\Delta_0(K),
\qquad
f(Y)=\sum_{j=0}^{d-1}\delta_jY^j.
\tag{\text{R49.DefectPolynomial}}
```

```math
[\mathrm P]\qquad
S_d\mid\Delta(L)
\Longleftrightarrow
f(\mathsf U\mathsf V^{-1})\equiv0\pmod{S_d}.
\tag{\text{R49}}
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
\tag{\text{R53}}
```

Here $\Phi_e(Y)$ is the ordinary cyclotomic polynomial and
$\Phi_e(\mathsf U,\mathsf V)
=\mathsf V^{\varphi(e)}\Phi_e(\mathsf U/\mathsf V)$ is its homogeneous
specialization.

Zero component resultants classify exact cyclotomic support, not failure of
the component decomposition. Heterogeneous multi-defect cancellation remains
open.

*By R48--R49 and R53: use block-loss decomposition (R48.Decomposition),
subtract the repeated background in (R49.DefectPolynomial)--(R49), and apply
cyclotomic projection (R53).*

### Coprime Knight order

Assume $\gcd(n,u)=1$ and define

```math
r_t=tz\bmod u,
\qquad
H_{r_t}=L_t.
\tag{\text{R50.KnightOrder}}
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
\tag{\text{R50}}
```

where

```math
\gamma^u\equiv2,
\qquad
\gamma^n\equiv3
\pmod D.
\tag{\text{R47.KnightUnit}}
```

For the legal cap family

```math
L_t=\mathbf1_J(r_t),
\qquad
\varnothing\ne J\subseteq\{1,\ldots,z-1\},
\tag{\text{R51.Cap}}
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
\tag{\text{R51.Polynomial}}
```

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow Q_J(\gamma)\equiv0\pmod D.
\tag{\text{R51}}
```

R47 compresses every full coprime legal bridge to the Laurent polynomial

```math
\mathcal P_L(Y)
=
\sum_{t=0}^{u-1}Y^{-(r_t+uL_t)},
\qquad
r_t=tz-u\left\lfloor\frac{tz}{u}\right\rfloor,
\tag{\text{R47.Polynomial}}
```

with the exact admissibility equivalence

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\mathcal P_L(\gamma)\equiv0\pmod D.
\tag{\text{R47}}
```

*By R47 and R50--R51: use Bézout--Knight reindexing
(R50.KnightOrder)--(R47.KnightUnit), endpoint differentiation (R50), and
equal-height collection in (R51.Polynomial) and (R47.Polynomial). R47 consists
of the definition (R47.Polynomial) and equivalence (R47).*

For low-rank caps this yields the universal resultant gate

```math
[\mathrm P]\qquad
R_J(u)=\operatorname{Res}_X(Q_J(X),X^u-2)\ne0,
\qquad
D\mid F(L)\Longrightarrow D\mid R_J(u),
\tag{\text{R54.Resultant}}
```

and the Mahler-size bound

```math
[\mathrm P]\qquad
|R_J(u)|\le 2^{B_*}(2k+1)^{u/2},
\qquad
|R_J(u)|\le3^{B_*}\mathcal M(Q_J)^u
\tag{\text{R54.Bounds}}
```

when $J$ is the union of $k$ rank intervals and $B_*=1+\max J$.

For a polynomial $Q(X)=a\prod_i(X-\alpha_i)$, its Mahler measure is
$\mathcal M(Q)=|a|\prod_i\max(1,|\alpha_i|)$.

*By R52 and R54: apply the sparse cap gate (R51) and resultant/Mahler bounds
(R54.Resultant)--(R54.Bounds); for one interval, combine with the finite front
(CB-R8).*

Every coprime legal cap of the form (R51.Cap) with one Knight interval is
excluded. RBN-R10 also excludes $k=2$ on the hypothetical-cycle domain.
General height-one caps with $k\ge3$ remain open, subject to RBN-R10's
$5{,}091{,}963$-interval lower bound on that domain.

## 8. Empirical Non-Mechanisms

**ER2--ER4 $[\mathrm E]$.** On seven $10^4$-word panels through $n=1024$
and panels of $4000$, $800$, and $200$ words at
$n=10^4,10^5,10^6$,

```math
nr_{0.50}\in[18.30,25.55].
\tag{\text{ER2--ER4}}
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
\tag{\text{ER10}}
```

Other tested rows and cuts contain zero- or near-separation witnesses.
No row-uniform phase-transfer law follows.

*By exact cyclic-index evaluation on the six declared panels.*

**ER1 $[\mathrm E/\mathrm N]$.** Exact small-row censuses and the declared
larger samples show no special zero-residue signature; aggregate occupancy is
consistent with

```math
\Pr(0\text{ occupied})
\approx1-\exp\!\left(-\frac{\binom nu}{D}\right).
\tag{\text{ER1}}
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
\tag{\text{ER9}}
```

gives unbounded-degree two-interval counterexamples. Uniform Mahler size alone
does not extend the one-interval exclusion.

*By the explicit two-interval witness and invariance of Mahler measure under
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
\tag{\text{Summary.Excluded}}
```

Survivors include:

```math
\begin{aligned}
&\text{general legal bridges of unbounded physical support/token count},\\
&\text{coprime bridges with unbounded Knight-plateau complexity},\\
&\text{coprime cap families with }k\ge2,\\
&\text{noncoprime heterogeneous multi-defect cancellation},\\
&\text{terminal near-critical rows where every word lies above }2^{71}.
\end{aligned}
\tag{\text{Summary.Survivors}}
```

Known non-mechanisms:

```math
\begin{aligned}
&\text{finite word realizability},\\
&\text{floor size plus a fixed verified basin in the terminal strip},\\
&\text{undifferentiated }\rho\bmod D\text{ statistics},\\
&\text{uniform two-interval Mahler size},\\
&\text{AB membership without an integer-supply/return interface},\\
&\text{physical support or token rank as an assumed induction parameter}.
\end{aligned}
\tag{\text{Summary.Nonmechanisms}}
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
\tag{\text{Orders}}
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

RE-R1--RE-R6 prove

```math
\mathfrak o(w):=[\mathbf w]
=-2^n[\kappa]
\in\operatorname{coker}A_w,
\qquad
\mathfrak o(w)=0\iff D\mid\rho(w),
```

integral filtered splitting of
$M_w=\left(\begin{smallmatrix}3^u&\rho(w)\\0&2^n\end{smallmatrix}\right)$
exactly when $D\mid\rho(w)$, and

```math
\mathfrak h_t=nt-uj_t=r_t+uL_t,
\qquad
F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D.
```

In coprime rows,

```math
(Y^u-2,Y^n-3)=(D,Y-\widetilde\gamma),
\qquad
\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)
\cong\mathbb Z/D\mathbb Z.
```

Physical zero-phase elimination is unimodular and gives
$A_w\sim I_z\oplus\mathcal B_{\boldsymbol\gamma}$.  The bridge gauge obeys

```math
\mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a
```

on the weighted lattice $\Lambda_L=D_L^{-1}\mathbb Z^u$.  The obstruction
source $2^{-L}$ maps to $F(L)$; R35's comparison source
$\mathbf1-2^{-L}$ is its affine complement and maps to
$M_{u,z}-F(L)$.  Inclusion $\mathbb Z^u\subseteq\Lambda_L$ induces an
abstract cokernel isomorphism because the lattice quotient is $2$-primary and
$D$ is odd, but it does not preserve simple representatives.  The class-level
identification does not transfer bounded carry support, signs, sparse support,
positivity, or the canonical modulo-$2D$ refinement.

*By RE-R1--RE-R6: compute the cyclic cokernel class, split the triangular
extension, eliminate zero phases unimodularly, conjugate on the weighted
lattice, and compare the obstruction and affine-complement sources.*

The canonical WU result stack uses

```math
\upsilon_j=\frac{X_j-R_j}{2^n},
\qquad
2\upsilon_{j+1}=3^{w_j}\upsilon_j-\kappa_j.
\tag{\text{WU.Setup}}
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
```

```math
\min_jQ_j^{\mathrm{int}}>
\log_2\frac5{1-2^{-\varepsilon}}
\Longrightarrow
\upsilon_j\in\mathbb Z_{\ge0}\quad(0\le j<n).
\tag{\text{WU-R1--R2}}
```

*By nearest-integer decomposition in the exact lift recurrence and one-period
closure; WU-R2 is the contrapositive distance-to-return estimate.*

**WU-R3--WU-R4 $[\mathrm P]$.**

```math
2\mathfrak e_{j+1}=3^{w_j}\mathfrak e_j+\kappa_jD,
\qquad
\mathfrak e_0
=\sum_{t=0}^{u-1}\widehat\kappa_t\omega_t2^{-L_t},
```

```math
2^{\gamma_t+1}R_{j_{t+1}}
=3R_{j_t}+1+2^n\widehat\kappa_t,
\qquad
-2\le\widehat\kappa_t\le2^{\gamma_t+1}-1.
\tag{\text{WU-R3--R4}}
```

If $\widehat\kappa_t<0$, then
$\widehat\kappa_t\in\{-2,-1\}$ and every zero-step carry in that gap is zero.

*By period-summing the phase recurrence, then compressing each odd step and
its following zero gap.*

**WU-R5--WU-R6 $[\mathrm P/\mathrm I]$.** For $n\ge91$ on the integer-cycle
branch,

```math
X_0=R_0<2^n,
\qquad
\sum_{t=0}^{u-1}\pi_L(t)\widehat\kappa_t=0.
```

Moreover,

```math
\widehat\kappa_t=-q,\ q\in\{1,2\}
\Longrightarrow
R_{j_t}\ge\frac{q2^n-1}{3},
\qquad
\pi_L(P)\le2\pi_L(N).
\tag{\text{WU-R5--R6}}
```

*By the explicit canonical AB envelope, WU-R3 weighted balance, and the
WU-R4 local carry recurrence.*

**WU-R7 $[\mathrm P]$.** If $\gcd(n,u)=1$, then

```math
2^n\sum_{t=0}^{u-1}
\widehat\kappa_t\gamma^{-(r_t+uL_t)}
+\mathcal P_L(\gamma)
\equiv0\pmod D.
\tag{\text{WU-R7}}
```

Together with R47, this is equivalent to signed-carry vanishing at $\gamma$;
alone it is only the linked word--carry syzygy.

*By Knight-order summation by parts in the exact residue recurrence.*

**WU-R8--WU-R9 $[\mathrm P/\mathrm I]$.** WU-R8 gives the exact
minimum-root locking threshold; WU-R9 gives the exact Green-to-carry
change of measure. Neither implies a row-uniform selector or signed-contact
theorem.

*By mechanical prefix-discrepancy minimization and the cyclic Green inverse
applied to the normalized carry source.*

### Terminal overflow and its scaling boundary

**WU-R10 $[\mathrm P]$.** On the positive integral branch,

```math
\upsilon_j=0<\upsilon_{j+1}
\Longrightarrow
(w_j,\kappa_j,\upsilon_{j+1})=(1,-2,1),
\qquad
R_j\ge\frac{2^{n+1}-1}{3}.
\tag{\text{WU-R10}}
```

On zero steps,

```math
\kappa_j=\upsilon_j\bmod2,
\qquad
\upsilon_{j+1}=\left\lfloor\frac{\upsilon_j}{2}\right\rfloor.
\tag{\text{WU-R10.Zero}}
```

On odd steps, the carry is determined exactly by $\upsilon_j\bmod2$ and the
residue cuts $(2^n-1)/3$ and $(2^{n+1}-1)/3$.

*By substituting the integral lift into the two branch recurrences and using
the canonical residue interval $0\le R_j<2^n$.*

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
\tag{\text{WU-R11}}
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
\tag{\text{WU-R15}}
```

Along near-critical coprime rows this loss fraction tends to $\ln3/3$. This
strengthens the overflow inverse theorem; it does not supply WU-R12's missing
row-uniform high-floor premise.

*By the exact lower bound for every mechanical ascent weight and summation
over the overflow-forced ascent chain.*

**WU-R12 $[\mathrm P/\mathrm I]$.** Above the complementary return threshold,
the terminal suffix is lift-zero and carry-free and the exact carry source is
confined to the closing prefix. The corresponding floor implication is

```math
\frac{m(w)}{m_A}
>
1-\pi_{\min}(H_B-1+2^{-H_B})
\Longrightarrow
\upsilon_j=\kappa_j=0\quad(B\le j<n).
\tag{\text{WU-R12}}
```

This is a conditional high-relative-floor theorem, not a terminal exclusion.
Barina's verified basin below $2^{71}$ gives a hypothetical nontrivial cycle
only

```math
\frac{m(w)}{m_A}>\frac{2^{71}}{m_A}.
\tag{\text{Barina.RelativeFloor}}
```

The right side tends to zero as $m_A$ grows, whereas WU-R12 requires a ratio
near a fixed positive threshold. Thus a fixed verified basin does not scale
with the terminal AB envelope and cannot instantiate WU-R12 uniformly.

*By contraposing WU-R11's rooted-loss lower bound and applying the exact
rooted-plus-rotation floor relation; Barina supplies only the displayed
relative-floor input.*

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
\tag{\text{WU-R13}}
```

where $\tau_B$ is the final prefix depth over which the mechanical address
remains equal to its depth-$B$ value.

*By R17, F8, and uniqueness of the least residue modulo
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
\tag{\text{WU-R14}}
```

It still must have odd count $u$, the required canonical maximum-walk root
and first-defect depth, and exact return $T_{W_*}(x_B)=x_B$.

*By WU-R13, parity-cylinder uniqueness, and F8's suffix pin.*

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
\tag{\text{WU-R16}}
```

Every WU-R13 candidate has $e_{\mathrm{loss}}-B\le C_B$ and at most
$\lceil u(C_B+1)/n\rceil$ possible first positive bridge indices.

*By factoring the mechanical address difference at depth $B$ and reading its
$2$-adic valuation.*

**WU-R17 $[\mathrm P/\mathrm I]$.** With the same first-loss coordinates, let
$U_{\mathrm{loss}}$ be the length-$e_{\mathrm{loss}}$ mechanical
prefix. Retain its literal odd count in the general cylinder identity:

```math
k_{\mathrm{loss}}=|U_{\mathrm{loss}}|_1.
```

On the legal R17 first-loss branch only, its odd count is exactly

```math
k_{\mathrm{loss}}=p_{\mathrm{loss}}.
\tag{\text{WU-R17.PrefixWeight}}
```

Indeed, the mechanical odd positions are
$\nu_t=\lfloor tn/u\rfloor$ and R16 gives
$a_{p_{\mathrm{loss}}-1}=1$, hence
$\nu_{p_{\mathrm{loss}}}-\nu_{p_{\mathrm{loss}}-1}=2$ and
$\nu_{p_{\mathrm{loss}}-1}=e_{\mathrm{loss}}-1$. This equality is special to
a legal first-loss phase and must not be inferred for an arbitrary phase.

Under exact divisibility, R17 first-loss pinning, and F8 selected-root low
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
\tag{\text{WU-R17.Transport}}
```

A compatible continuation $V$ of length $m$ and weight $v$ selects a unique
$s=s_V+2^mt$ and produces a finite endpoint progression of step
$3^{k_{\mathrm{loss}}+v}$, which equals
$3^{p_{\mathrm{loss}}+v}$ only after the legal first-loss specialization.
The displayed upper bound on $s$ is part of the theorem interface: a negative
upper bound gives no candidate, zero gives a singleton, and a positive bound
gives a finite truncated progression.

*By parity-cylinder lifting at the R17 first-loss depth, the legal
prefix-weight identity, and exact affine transport through the continuation.*

**WU-R18 $[\mathrm P]$.**  For any positive-$D$ prefix $U$ of length $B$,
weight $k$, positive cylinder residue $R$, and endpoint $H$,

```math
\mathscr E(U;R)-\varepsilon
=
\log_2\frac{3^{u-k}H}{2^{n-B}R}.
\tag{\text{WU-R18.Comparison}}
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
\tag{\text{WU-R18.SharpBound}}
```

Thus scalar exhaustion requires

```math
R\le
\frac{2^{k\delta}-1}
{3(2^\delta-1)(2^\varepsilon-1)}.
\tag{\text{WU-R18.SharpThreshold}}
```

The simpler corollary is

```math
\mathscr E(U;R)
<
\frac{k2^{\varepsilon}}{3R\ln2},
\tag{\text{WU-R18.Bound}}
```

so scalar exhaustion $\mathscr E(U;R)\ge\varepsilon$ also requires
$R<k2^{\varepsilon}/(3\varepsilon\ln2)$.  If a suffix $V$ of length
$N=n-B$ and weight $v=u-k$ returns $H$ to $R$, then

```math
2^NR-3^vH=\rho(V),
\qquad
\mathscr E(U;R)+\mathscr E(V;H)=\varepsilon.
\tag{\text{WU-R18.Suffix}}
```

This closes the scalar mechanism, not the coupled requirement that the
cross-determinant belong to the legal suffix-numerator language for the same
itinerary, root, first-loss, address, and carry data.

*By exact prefix composition, the mechanical one-position formula, elementary
logarithmic bounds, and the complementary suffix return equation.*

**WU-R19 $[\mathrm P/\mathrm I]$.** For every hypothetical positive integer
cycle with $n\ge505$, F8 and
$T_b(q)+1\le3(q+1)/2$ give

```math
X_j=R_j<2^n,
\qquad
\upsilon_j=\kappa_j=0
\quad(0\le j<n).
\tag{\text{WU-R19}}
```

This is phasewise lift-zero and zero carry; it does not imply $L=0$.

*By F8 low entry at the canonical root, the bound
$T_b(q)+1\le3(q+1)/2$, and cyclic propagation below $2^n$.*

**WU-R20 $[\mathrm P/\mathrm I]$.** At the canonical AB root, split
$w=UV$ at $B=\lceil n/4\rceil$, put $x=X_0$, $y=T_U(x)$, and $k=|U|_1$.
Then

```math
\mathcal C(U)=(x,y),
\qquad
\mathcal C(V)=(y,x),
\tag{\text{WU-R20.Contact}}
```

and

```math
2^By=3^kx+\rho(U),
\qquad
2^{n-B}x=3^{u-k}y+\rho(V).
\tag{\text{WU-R20.Affine}}
```

The R24 binary and ternary composition lifts vanish for $w=UV$.

*By WU-R19 phasewise lift-zero together with exact affine composition of the
prefix and complementary suffix.*

### Reciprocal-band and local-norm consequences

**RBN-R1 $[\mathrm P/\mathrm I]$.**  Define

```math
M_{n,u}^{\mathrm{orb}}
=\left(\frac32\right)^u(m_A+1)-1,
\qquad
\beta_{\mathrm{rec}}=1-\frac1{\log_2 3}.
\tag{\text{RBN-R1.Def}}
```

Every phase of a hypothetical positive integer cycle satisfies

```math
X_j\le M_{n,u}^{\mathrm{orb}}.
\tag{\text{RBN-R1.Height}}
```

If $M_{n,u}^{\mathrm{orb}}<2^B$ and
$M_{n,u}^{\mathrm{orb}}<2^{n-B}$, then for the length-$B$ block $U_j$ and
its complement $V_j$ at every cyclic root,

```math
\mathcal C(U_j)=(X_j,X_{j+B}),
\qquad
\mathcal C(V_j)=(X_{j+B},X_j).
\tag{\text{RBN-R1.Contact}}
```

For fixed $0<\eta<(1-2\beta_{\mathrm{rec}})/2$ and all sufficiently large
$n$, this holds for every integer cut in

```math
(\beta_{\mathrm{rec}}+\eta)n
\le B\le
(1-\beta_{\mathrm{rec}}-\eta)n.
\tag{\text{RBN-R1.Band}}
```

The limiting maximal normalized width is
$1-2\beta_{\mathrm{rec}}\approx0.261859507$.

*By the all-phase orbit-height ceiling, phasewise lift-zero, and applying the
two endpoint size inequalities uniformly across the stated central cut band.*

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
\quad
\mathscr E_j(B)+\mathscr E_{j+B}(n-B)=\varepsilon,
\tag{\text{RBN-R2.Sum}}
```

```math
\sum_j\mathscr E_j(B)=B\varepsilon,
\qquad
\mathscr E_{j+1}(B)-\mathscr E_j(B)
=\lambda_{j+B}^{\mathrm{cl}}-\lambda_j^{\mathrm{cl}}.
\tag{\text{RBN-R2.Slide}}
```

On an RBN-R1 reciprocal cut,

```math
\mathscr E_j(B)
=\log_2\left(
1+\frac{\rho(U_j)}{3^{k_j(B)}X_j}
\right).
\tag{\text{RBN-R2.Cylinder}}
```

These are positive identities, not a concentration or contradiction theorem.

*By telescoping the logarithmic branch ratios on a block and its complement,
then subtracting adjacent cyclic windows.*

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
\tag{\text{RBN-R3.Transverse}}
```

Thus the whole row-intersection depth lies on the distinguished branch.  If
$d_p$ is the capped Knight-evaluation depth and $s_{2,p},s_{3,p}$ are the
valuation sums over the nontrivial $u$th- and $n$th-root branches, then

```math
a_p=\min\{e,d_p+s_{2,p}\},
\qquad
b_p=\min\{e,d_p+s_{3,p}\}.
\tag{\text{RBN-R3.Depths}}
```

This does not compare $s_{2,p}$ and $s_{3,p}$ or cover $p\mid un$.

*By the exact resultant identity
$\operatorname{Res}(X^u-2,2X^z-3)=\pm D$, tame Hensel lifting, and separation
of the distinguished root from all off-diagonal roots.*

**RBN-R4 $[\mathrm P]$.** For a monic $Q\in\mathbb Z[X]$ and any prime $p$,

```math
\gcd_{\mathbb F_p}(\overline Q,X^u-2)=1
\Longrightarrow
p\nmid R_2(Q).
\tag{\text{RBN-R4.Clean}}
```

If $\mu_p(u,2)$ is the least irreducible-factor degree of $X^u-2$ over
$\mathbb F_p$, then

```math
\mu_p(u,2)>\deg Q
\Longrightarrow
p\nmid R_2(Q).
\tag{\text{RBN-R4.Degree}}
```

In particular, $p\mid D$ and $\mu_p(u,2)>z$ kill every legal cap of degree
at most $z$ in that row. No tame-prime hypothesis is required.

*By the resultant/common-factor criterion over $\mathbb F_p$ and the degree
of any common irreducible factor.*

### RBN-R5--RBN-R12 Arithmetic Continuation

**RBN-R5 $[\mathrm P]$.** For every coprime row and every prime $p\mid D$,
the two row binomials have exactly the distinguished common factor

```math
\gcd_{\mathbb F_p[X]}(X^u-2,X^n-3)=X-\overline\gamma.
\tag{\text{RBN-R5.1}}
```

For a monic circuit $Q$, remove this one common factor from the two modular
gcds. The remaining off-diagonal factors are coprime. At tame primes
$p\nmid un$, their total degree is at most
$\deg Q-\epsilon_p$, where
$\epsilon_p=\mathbf1_{\{\overline Q(\overline\gamma)=0\}}$; this gives the
RBN-R5 degree budgets and the capped-depth alternatives for $a_p,b_p,d_p$.

*By scaling $X=\overline\gamma Y$, using
$\gcd(Y^u-1,Y^n-1)=Y-1$ in every characteristic, and applying separability
and root-of-unity degree bounds only for the tame consequences.*

**RBN-R6 $[\mathrm P]$.** At every modulus prime $p\mid D$,

```math
\mu_p(u,2)=1,
\tag{\text{RBN-R6.2}}
```

so the unmodified least-factor-degree row gate in RBN-R4 is vacuous at the
very primes needed to divide $D$. The cap-specific coprimality test remains
valid.

*By reducing the Knight congruences
$\gamma^u\equiv2$ and $\gamma^n\equiv3$ modulo $p$, which supplies the
linear factor $X-\overline\gamma$ on both sides.*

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
\tag{\text{RBN-R7.2}}
```

for a unique integral quotient $B_Q$ of degree $<u$. With

```math
W_2=\sum_{t=0}^{u-1}3^{u-1-t}(2X^z)^t,
```

one has

```math
DB_Q=[QW_2]_{X^u=2}.
\tag{\text{RBN-R7.5}}
```

The dual degree-$<n$ quotient $C_Q$ is defined by
$Q\equiv(X^u-2)C_Q\pmod{X^n-3}$ and satisfies

```math
DC_Q=-[QW_3]_{X^n=3}.
\tag{\text{RBN-R7.6a}}
```

Divisibility modulo every $m\mid D$ is equivalent to coefficientwise content
divisibility of either displayed repayment vector.

*By the Smith form of multiplication by $h$ in
$\mathbb Z[X]/(X^u-2)$, the exact geometric-series inverses $W_2,W_3$, and
torsion-freeness of the quotient lattices.*

**RBN-R8 $[\mathrm P]$.** Write
$Q=\sum_rq_rX^r$, let $s_Q$ be its support size and $H_Q$ its coefficient
height, and assume every nonzero $q_r$ is a $3$-adic unit. If
$\ell_3(Q)$ is the longest Knight-ordered zero run, admissibility forces

```math
\delta:=\frac D{2^n}
<\frac{2s_QH_Q}{3}\,3^{-\ell_3(Q)},
\qquad
\ell_3(Q)\ge
\left\lceil\frac{u-s_Q}{s_Q}\right\rceil.
\tag{\text{RBN-R8.3--4}}
```

The dual dyadic statement assumes every nonzero coefficient is odd. Content
primitivity alone is not sufficient for either coefficientwise hypothesis.

*By iterating the integral quotient recurrence across a zero run, using the
unit impulse to prevent a zero entrance coefficient, and comparing the
resulting divisibility with the exact Green inverse bound.*

**RBN-R9 $[\mathrm P/\mathrm I]$.** Under the same coefficientwise
$3$-adic-unit hypothesis in the coprime IA strip,

```math
\ell_3(Q)\log3
<\mathcal L_m(u)+\log\left(\frac{4s_QH_Q}{3}\right),
\tag{\text{RBN-R9.2}}
```

where $\mathcal L_m$ is Laurent's explicit two-logarithm function. Independently
of circuit coefficients, Gouillon gives the row-only estimate

```math
\log(n\log2-u\log3)
\ge-C_G\max\{\log(cu)+3.1,1000\},
\qquad C_G<40{,}452.
\tag{\text{RBN-R9.3}}
```

*By Laurent's Corollary 2 combined with RBN-R8 for the first inequality, and
by Gouillon's Corollary 2.3 specialized to $(2,3;n,u)$ for the coefficient-free
row estimate.*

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
\tag{\text{RBN-R10.2}}
```

Hercher's Corollary 29, with Barina's verification supplying its required
$3\cdot2^{69}$ range, places every hypothetical nontrivial positive cycle at
$u>1.375\times10^{11}$. Hence no such cycle has a two-Knight cap, and any
admissible height-one cap on that imported domain has at least
$5{,}091{,}963$ Knight intervals.

*By applying RBN-R9 to the five $\{\pm1\}$ coefficients and their longest
zero gap; the universal cycle specialization then uses exactly the
Hercher--Barina odd-count import.*

**RBN-R11 $[\mathrm P]$.** A Knight-height profile with $K$ maximal linear
plateaus and height $M$ has an endpoint polynomial $Q_H^\partial$ with at
most $K$ terms and height at most $2^{M+1}$. If every nonzero endpoint
coefficient is a $3$-adic unit, then

```math
\left\lceil\frac{u-K}{K}\right\rceil\log3
<\mathcal L_m(u)+
\log\left(\frac{4K2^{M+1}}3\right).
\tag{\text{RBN-R11.3}}
```

Fixed $K$ therefore forces
$M\ge(\log_2 3)u/K-O_K((\log u)^2)$ under the displayed unit hypothesis.

*By telescoping adjacent dyadic plateau values into the endpoint polynomial,
using LTE for its exact $3$-adic coefficient valuations, and applying RBN-R9
only after the coefficientwise-unit condition is verified.*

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
   \tag{\text{RBN-R12.7}}
   ```

   which leaves the cyclotomic cofactor of $D$ outside these reduced blocks.

*By coefficient splitting in RBN-R7, reciprocal geometric-series identities,
the cyclotomic resultant formula for $\Phi_{10}$, and decomposition by
exponent classes modulo $d$, respectively.*

### CBR-R1--CBR-R8 canonical-boundary continuation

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
\qquad M(L)=1,
\qquad
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}{M_{u,u-1}}
=O\!\left(u^2(3/4)^u\right).
\tag{\text{CBR-R1}}
```

Thus both proposed universal positive lower bounds tying relative loss to
$K/u$, $M^2/u^2$, or $K(M+1)/u$ are false over all nonzero legal bridges.
This family is not integer admissible.

*By explicit evaluation of the singleton bridge, its Knight plateaus, its
mechanical mass, and its full cyclic numerator profile.*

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
Q_L^\partial=\partial_u\mathbf d,
\qquad
(\partial_uv)(X)
=(2v_0-v_{u-1})+
\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r}.
\tag{\text{CBR-R2.1--2}}
```

The map $\partial_u$ is unimodular, gives an exact fixed-row legality decoder,
and satisfies

```math
D\mid F(L)
\Longleftrightarrow
Q_L^\partial(\gamma)\equiv0\pmod D.
\tag{\text{CBR-R2.4}}
```

For nonzero $L$, its support equals the plateau rank $K(L)$, its content is
one, and its coefficient valuations are the exact valuations of adjacent
dyadic height jumps.

*By the identity
$\partial_uv=(X-1)\mathcal R_v-v_0(X^u-2)$, inversion of $X-1$ modulo
$X^u-2$, telescoping of plateau boundaries, and the R50 Knight evaluation.*

**CBR-R3 $[\mathrm P]$.** The superlevel sets of every nonzero legal bridge
form strictly nested legal height-one layers. They satisfy

```math
M(L)\le K(L)-2,
\tag{\text{CBR-R3.3}}
```

give an exact signed boundary/coarea expansion of $Q_L^\partial$, and pair
with the same layers in rooted Green loss. Their Knight-order and temporal
boundary ledgers obey

```math
\sum_{h=1}^M|\partial_zJ_h|\le2z,
\qquad
\sum_{h=1}^M|\partial_1J_h|=\sum_hp_h.
\tag{\text{CBR-R3.16}}
```

*By thresholding bridge legality at every height, applying linearity of
$\partial_u$, using the dyadic superlevel identity for loss, and counting
temporal rises and exits on each cyclic layer.*

**CBR-R4 $[\mathrm P]$.** The positive dense representative

```math
\mathcal V_L=\sum_{r=0}^{u-1}d_rX^{u-1-r}
```

has the same admissibility class and resultant gcd data as
$Q_L^\partial$. Under admissibility, its repayment quotient is positive and
recovers the exact odd orbit. Moreover

```math
B_{Q_L^\partial}=(X-1)B_{\mathcal V_L},
\tag{\text{CBR-R4.9}}
```

and least period forces
$\#\operatorname{supp}B_{Q_L^\partial}=u$.

*By the boundary identity
$Q_L^\partial=(X-1)\mathcal V_L-2^M(X^u-2)$, positivity of the RBN-R7 Green
inverse, valuation induction in the odd-step recurrence, and exclusion of a
repeated odd coordinate by least period.*

**CBR-R5 $[\mathrm P]$.** Every source-free Knight gap of length $\ell$
forces a repayment coefficient divisible by $3^\ell$. If the $K$ source
positions cut the cycle into gaps $m_1,\ldots,m_K$, then for $p\ge1$,

```math
\|B_{Q_L^\partial}\|_p^p
\ge\sum_{i=1}^K\frac{3^{pm_i}-1}{3^p-1}.
\tag{\text{CBR-R5.3}}
```

In particular,

```math
3^{\lceil u/K\rceil-1}
<\frac{2}{3\delta}\left((K+1)2^M-K\right),
\tag{\text{CBR-R5.5}}
```

and $K(L)\ge(\sqrt{\log_2 3}-o(1))\sqrt u$ whenever
$\log(1/\delta)=o(\sqrt u)$.

*By iterating the exact repayment recurrence across every zero-source gap,
summing the resulting geometric divisibility ladders, applying convexity, and
combining the longest gap with the RBN-R7 Green bound and CBR-R3 envelope.*

**CBR-R6 $[\mathrm P]$.** After scaling
$\bar q_t=2^{r_t/u}q_t$ and
$\bar\beta_t=2^{r_t/u}\beta_t$, the repayment recurrence has constant
coefficients. Its exact energy and boundary-work identities include

```math
\sum_t\bar q_{t+1}\bar\beta_t
=(2^{n/u}-3)\|\bar\beta\|_2^2
+\frac32\|\nabla\bar\beta\|_2^2>0.
\tag{\text{CBR-R6.4}}
```

At least one of the $K(L)$ source boundaries carries at least the average
positive work.

*By the identity
$2^{r_{t+1}/u}2^{1+a_t}=2^{n/u}2^{r_t/u}$, Fourier diagonalization of the
constant-coefficient operator, and cyclic summation by parts.*

**CBR-R7 $[\mathrm P]$.** Every sign change in the repayment quotient occurs
at a boundary impulse with magnitude at least five. Therefore

```math
M(L)\le2
\Longrightarrow
B_{Q_L^\partial}>0
\quad\text{coefficientwise},
\tag{\text{CBR-R7.2}}
```

equivalently the scaled odd orbit satisfies

```math
U_0<U_1<\cdots<U_{u-1}<2U_0.
\tag{\text{CBR-R7.3}}
```

*By the zero-source recurrence, which preserves sign, the lower bound
$2^{1+a_t}|\beta_t|+3|\beta_{t+1}|\ge5$ at a sign change, parity of cyclic
sign changes, and the identity $B_{Q_L^\partial}=\partial_uU$.*

**CBR-R8 $[\mathrm P/\mathrm I]$.** Without any coefficientwise
$3$-adic-unit hypothesis, every least-period admissible canonical boundary
obeys

```math
\left(\left\lceil\frac uK\right\rceil-1\right)\log3
<C_G\max\{\log(cu)+3.1,1000\}
+\log\left(\frac{4KH_Q}{3}\right),
\tag{\text{CBR-R8.1}}
```

and consequently

```math
K(L)(\log H_Q+\log u)=\Omega(u),
\qquad
K(L)(M(L)+\log u)=\Omega(u).
\tag{\text{CBR-R8.4}}
```

*By Gouillon's coefficient-free row estimate RBN-R9.3, the elementary
comparison between $\delta=1-e^{-\Lambda}$ and
$\Lambda=n\log2-u\log3$, CBR-R5 all-gap packing, and the CBR-R3
$\ell^1$/height envelope.*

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
\tag{\text{SP-R13}}
```

*By backward parametrization from $\beta_{p_{\mathrm{sel}}}$ in the unique
residue class modulo $\Pi_{\mathrm{sel}}$.*

**SP-R28--SP-R29 $[\mathrm{CAP}]$.** On exactly the $19$ positive-$D$
canonical convergent rows with $4\le n\le10{,}000$, the certified terminal
language has $26$ bad states, $7$ bad edges, no bad cycle, maximum bad-edge
span $4$, and

```math
\mathcal M_{p^*}=\varnothing.
\tag{\text{SP-R28--R29}}
```

The certificate contains $109$ candidate edges: $107$ admitted and $2$
rejected nonbad unobserved-gap-factor transitions. No claim extends beyond
the certified rows and language.

*By exhaustive state-language extraction, decreasing-rank verification on
every bad edge, and exact rowwise verification of both terminal boundary
flags.*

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
```

*By exact forced completion, weight comparison, address-continuation
measurement, and WU-R18 integer comparison on the declared catalog panel.*

**WU-E4 $[\mathrm E/\mathrm N]$.** On $9{,}548$ exact row/cut records from
the dense $505\le n\le5000$ panel, the logarithmic panel through $n=10^6$,
and the eligible catalog rows,

```math
\max C_B=12.
```

The observed tail is close to $2^{-c}$; no universal or asymptotic bound
follows.

*By exact $2$-adic valuation of the WU-R16 mechanical Hensel quotient on all
$9{,}548$ records.*

**PLC-E1 $[\mathrm E]$.** For all $738{,}963$ legal two-Knight-interval caps
in the $141$ eligible coprime rows through $n=60$,

```math
D\nmid R_2(Q_J),
\qquad
D\nmid R_3(Q_J),
\qquad
\exists p^e\parallel D:\ a_p<e\ \text{and}\ b_p<e.
\tag{\text{PLC-E1}}
```

The $2{,}064{,}674$ prime-power records comprise $2{,}023{,}198$ clean
killers, $41{,}403$ exact hits, $73$ switch-filled primes, and no
partial-switch killers. Neither ordering of $a_p,b_p$ holds on this domain.

*By exhaustive exact enumeration of the stated caps, integer resultants,
complete factorization of $D$, and direct prime-power depth comparison.*

## 13. Known Open Facts

These facts are open and are not attached to a single proved result unless a
result interface is named.

1. **Low-height octave exclusion:** no theorem contradicts the CBR-R7 strict
   octave ordering for a least-period positive Collatz orbit with $M(L)\le2$.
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
