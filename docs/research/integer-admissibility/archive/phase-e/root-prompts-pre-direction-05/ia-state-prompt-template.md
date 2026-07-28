# Integer Admissibility — State Packet Template

Status: task-neutral theory, empirical, and accepted-program state packet  
Current through: 2026-07-18

Imported canonical source state: selector phase SP-R1--SP-R37 and SP-N1;
wall unification WU-R1--WU-R20 and WU-E1--WU-E4; resonant extension
RE-R1--RE-R6; reciprocal band/local norm RBN-R1--RBN-R4; durable empirical
findings through ER13. Later chat,
working-note conjectures, and unpromoted probe interpretations are not
imported.

## Accepted Program Context — Not A Theorem Import

On 2026-07-18 the user accepted the resonant-extension formulation as the
organizing framework for current IA research.  RE-R1--RE-R6 subsequently
promoted its audited class-level operator, splitting, quotient, and weighted
Green-gauge package.  Received inverse-theorem, noncoprime, and
representative-transfer claims remain open.  Canonical results files and the
theory and empirical indexes continue to govern mathematical status.

The accepted framework treats structural/localization, arithmetic, and
Archimedean coordinates as realizations of one decorated cyclic extension.
WU-R19--WU-R20 further remove final positive lift/carry and give reciprocal
quarter-cylinder contact. RBN-R1--RBN-R4 add an all-root reciprocal band,
sliding positive closure mass, tame norm decomposition, and clean
factor-degree gate. Its current high-value interfaces are:

1. prove the canonical R54 statement
   $D\nmid\operatorname{Res}(Q_J,X^u-2)$ for every legal two-Knight cap,
   starting with RBN-R4's modular factor-degree criterion;
2. define an exact repayment span, or an equivalent localization object, on
   RBN-R1's all-root cut band;
3. prove an exact reduction from every admissible nonzero legal bridge to a
   bounded-rank cap or explicitly bounded Laurent circuit;
4. use WU-R17/SP-R13, WU-R18, Christoffel/Ostrowski, Green, or first-defect
   structure only as candidate engines for that reduction.

Singleton Green classification is no longer a closure priority after R45.
Terminal overflow is off the final positive-cycle path by WU-R19. Forced-suffix
density, raw signed-support compression, and a uniform
two-interval Mahler-size bound are not governing routes.  ABC, selector, RLL,
and word-floor results remain reusable modules only under exact connectors.

```math
[\mathrm P]=\text{repository proved},\quad
[\mathrm I]=\text{imported proved},\quad
[\mathrm C]=\text{conditional},\quad
[\mathrm E]=\text{finite empirical},\quad
[\mathrm O]=\text{open},\quad
[\mathrm N]=\text{negative/non-mechanism}.
\tag{\text{Status.Key}}
```

Here $[\mathrm P/\mathrm I]$ means a repository proof using an imported
theorem, and $[\mathrm E/\mathrm N]$ means finite empirical evidence for a
stated non-mechanism. Canonical repository result codes label proved displays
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
X_j=R_j+2^nk_j\quad(k_j\in\mathbb Z_{\ge0})
\Longleftrightarrow
\text{the prescribed positive integer cycle}.
\tag{\text{F2}}
```

On this integral branch,

```math
E_j=-D2^nk_j,
\qquad
T_{w^{(j)}}(R_j)-R_j=Dk_j.
\tag{\text{F2.Lift}}
```

Thus $E_j=0\Longleftrightarrow R_j=X_j\Longleftrightarrow k_j=0$ is the
**lift-zero** case at the selected root, not the general integer-cycle
criterion. Divisibility in (F2), unlike lift-zero, is rotation invariant.
Equivalently, the integer coefficient matrix $A_w$ of the $n$ cyclic branch
equations has

```math
[\mathrm P]\qquad
\operatorname{SNF}(A_w)=\operatorname{diag}(1,\ldots,1,D).
\tag{\text{F3}}
```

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
not a general exact-cycle criterion when $k_j>0$. No threshold separating
“near” and “far” is canonical yet. A cycle-facing inverse theorem should use
$Q_j^{\mathrm{int}}$, or first prove a selected-root lift-zero interface such
as (F8.LowEntry)--(F8.Suffix).

The trivial positive cycle is $\{1,2\}$, with least parity length $2$.
“Nontrivial” excludes it.

## 2. Finite Front And Near-Critical Rows

**Repository provenance:** CB-R8 for the verified finite front.

```math
\epsilon=n-u\log_2 3>0.
\tag{\text{Row.Epsilon}}
```

```math
[\mathrm I]\qquad
x_{\min}>2^{71}
\tag{\text{Barina.Basin}}
```

for a nontrivial positive cycle, using the verified Collatz basin below
$2^{71}$.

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

The unresolved asymptotic rows are the upper rational approximants to
$\log_2 3$, where $\epsilon$ is exceptionally small.

## 3. AB Minimax And Canonical Bridge

**Repository provenance:** AB-R1--AB-R8 for minimax and canonical bridge;
R14--R17 for total loss and first-defect pinning; R32 for weighted support.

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

**Repository provenance:** R35--R36 for the Green gauge and column partition;
W8--W9 for the exact Green measure and low-height localization.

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
\frac{1-(2/3)^u}{2^\epsilon-1}.
\tag{\text{W7}}
```

Along near-critical rows with $u\asymp n$ and $\epsilon\to0$,

```math
m_A=\Theta\!\left(\frac{u}{\epsilon}\right),
\qquad
\frac{m_{\min}}{m_A}=\Theta\!\left(\frac1n\right).
\tag{\text{W7.Asymptotic}}
```

Hence no universal nonempty word class can improve the relative-floor
exponent beyond the fixed-row minimum. For the available verified-basin
ceiling $X_{\mathrm{known}}=2^{71}$, define

```math
\epsilon_{\min}(u;X_{\mathrm{known}})
=
\log_2\!\left(
1+\frac{1-(2/3)^u}{X_{\mathrm{known}}}
\right).
\tag{\text{W7.BasinCutoff}}
```

```math
[\mathrm N]\qquad
0<\epsilon\le\epsilon_{\min}(u;X_{\mathrm{known}})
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

## 6. Parity Cylinder, Carry Cocycle, And Low Entry

**Repository provenance:** SP-R5 for the global shadow identity and F8 for the
explicit canonical-root low-entry/suffix theorem.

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
$X_j=R_j+2^nk_j$ with $k_j\ge0$ at every cyclic root. Lift-zero at the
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

**Repository provenance:** F6--F7 for primitive/zero bridge; R42, R44--R45 for
singleton exclusion; R32 for weighted support; R24--R26 for mixed-radix
contact; R48--R49 and R53 for repeated blocks; R47 and R50--R54 for coprime
Knight order and resultant gates.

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
|R_J(u)|\le3^{B_*}M(Q_J)^u
\tag{\text{R54.Bounds}}
```

when $J$ is the union of $k$ rank intervals and $B_*=1+\max J$.

For a polynomial $Q(X)=a\prod_i(X-\alpha_i)$, its Mahler measure is
$M(Q)=|a|\prod_i\max(1,|\alpha_i|)$.

*By R52 and R54: apply the sparse cap gate (R51) and resultant/Mahler bounds
(R54.Resultant)--(R54.Bounds); for one interval, combine with the finite front
(CB-R8).*

Every coprime legal cap of the form (R51.Cap) with one Knight interval is excluded.
General $k\ge2$ remains open.

## 8. Durable Empirical Structure

### Floor bulk

With $r=m(w)/m_A$, the reviewed floor panels give the compact population-scale
summary

```math
\begin{aligned}
[\mathrm E]\quad
\text{uniform rows through }10^6:\;&
nr_{0.50}\in[18.30,25.55],\\
\text{six supplied cohorts}:\;&
nr_{0.50}\in[19.60,23.80],\\
\text{uniform rows }65\le n\le1024:\;&
\operatorname{corr}(r,Q_2)\in[0.99922,0.99970],\quad
\operatorname{med}\frac{ur}{Q_2}\in[0.98314,0.99547].
\end{aligned}
\tag{\text{ER2-ER4.Bulk}}
```

The domains are seven $10^4$-word panels through $n=1024$, then
$4000,800,200$ words at $n=10^4,10^5,10^6$; the supplied cohorts span
$65\le n\le402$. None are worst-case envelopes or samples from actual cycles.

For the model $\operatorname{median}(r)=C_{0.50}/n$, the four panels at
$n=1024,10^4,10^5,10^6$ have the simultaneous compatibility interval

```math
[\mathrm E]\qquad C_{0.50}\in[24.87,25.21].
\tag{\text{ER2-ER4.Fit}}
```

The interval is the intersection of simultaneous $99\%$ Bonferroni--DKW
median bands for those four panels.

### Entry and phase separation

For a row and cap, define the exact low-entry population

```math
\Omega_{n,u;B}
=
\left\{x:1\le x<2^B,\ \sum_{j=0}^{n-1}w_j(x)=u\right\},
\tag{\text{ER10.Population}}
```

where $w(x)$ is the first $n$ parity bits of the integer orbit. For a suffix
$[B,n-C)$, define its exact multiplier prefixes and cyclic minimum-position
set

```math
P_t=3^{s_t}/2^t,
\qquad
M_{B,C}(w)
=
\left\{B+t:P_t=\min_{0\le s\le n-C-B}P_s\right\}.
\tag{\text{ER10.IndexSets}}
```

Let $A(n,u)$ be the active-well set of the canonically rooted AB profile and
let $d_{\mathbb Z/n\mathbb Z}$ be cyclic index distance. Put

```math
\theta_{\mathrm{sh}}(w)=\frac{\min M_{B,C}(w)}n,
\qquad
\theta_A=\frac{\min A(n,u)}n,
\qquad
d_{\mathrm{sh},A}(w)
=
\frac1n\min_{j\in M_{B,C}(w),\,a\in A(n,u)}
d_{\mathbb Z/n\mathbb Z}(j,a).
\tag{\text{ER10.Displacement}}
```

The earlier packet version incorrectly identified $\theta_{\mathrm{sh}}$ with
$\{\log_2P_t\}$. An exact six-panel audit finds that the selected
$(233,147)$, $B=24$, $C=32$ all-start cohort
$G=\Omega_{233,147;24}$ has $|G|=62$ and

```math
[\mathrm E]\qquad
\operatorname{med}\theta_{\mathrm{sh}}=0.813,
\qquad
\theta_{A}=0.369,
\qquad
\operatorname{med}d_{\mathrm{sh},A}=0.444,
\tag{\text{ER10.SelectedPanel}}
```

but nearby caps and other rows have different medians, and several panels
contain exact zero- or near-separation witnesses. The retained result is a
panel-dependent cyclic-index diagnostic, not a phase-transfer law, uniform
separation, AB-well-width comparison, or transfer to the cyclic-profile
minimum.

### Residue null

Exact small-row censuses and reviewed larger samples show aggregate
$\rho\bmod D$ occupancy consistent with a uniform/Poisson model:

```math
[\mathrm E/\mathrm N]\qquad
\Pr(0\text{ occupied})
\approx
1-\exp\!\left(-\frac{\binom nu}{D}\right).
\tag{\text{ER1}}
```

No tested family shows a special zero-residue signature. This does not weaken
the exact zero-fiber obstruction; it says raw residue statistics do not
describe that fiber.

### Mahler non-mechanism

For two Knight intervals,

```math
Q(X)=X^B-X^{B-c_1}+X^{B-d_1}-X^{B-c_2}+1.
\tag{\text{ER9.Polynomial}}
```

The uniform sufficient targets

```math
M(Q)<1.577671605,
\qquad
M(Q)<1.494985962
\tag{\text{ER9.Targets}}
```

fail at degree $6$. A degree-$16$ witness is

```math
Q(X)=X^{16}-X^{10}+X^6-X^5+1,
\qquad
M(Q)=1.90179579265795\ldots.
\tag{\text{ER9.Witness}}
```

```math
M(Q(X^s))=M(Q),
\tag{\text{ER9.Dilation}}
```

and $Q(X^s)$ remains a two-interval polynomial at unbounded degree.

```math
[\mathrm E/\mathrm N]\qquad
\text{uniform Mahler size alone does not extend the one-interval exclusion.}
\tag{\text{ER9.Nonmechanism}}
```

Row-specific divisibility, complementary resultants, root location, and
endpoint interaction remain open.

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

## 10. Three Representative Orders Not Yet Low-Complexity Unified

Physical/bridge order:

```math
L_t,
\quad
\{L\ge h\},
\quad
Q_{2,\pi_0},
\quad
\mathcal G_a^{-1}.
\tag{\text{Orders.Bridge}}
```

Knight/arithmetic order:

```math
r_t=tz\bmod u,
\quad
H_r,
\quad
\kappa_{\mathrm K}(L),
\quad
Q_J,
\quad
\operatorname{Res}(Q_J,X^u-2).
\tag{\text{Orders.Knight}}
```

Integer-supply/address order:

```math
R_j,
\quad
\ell_t,
\quad
q_t,
\quad
\kappa_j,
\quad
g_j,
\quad
X_{B+t}=q_{B+t}+P_t\delta_B.
\tag{\text{Orders.Address}}
```

RE-R6 proves that the central obstruction coordinates represented in these
three orders realize one abstract $D$-torsion class; it does not identify
every auxiliary coordinate in the displays.  No proved low-complexity
coordinate is simultaneously controlled in all three distinguished
representative orders.

## 11. Audited Unification Update

### RE-R1--RE-R6 master-module package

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

The canonical WU result stack uses

```math
\upsilon_j=\frac{X_j-R_j}{2^n},
\qquad
2\upsilon_{j+1}=3^{w_j}\upsilon_j-\kappa_j.
\tag{\text{WU.Setup}}
```

The symbol $K_j$ is reserved elsewhere and is not used for this lift.

### Lift, carry, and Knight imports

- **WU-R1--WU-R2 $[\mathrm P]$:** every nonintegral lift profile has orbit-wide
  distance at least $1/5$ from $\mathbb Z_{\ge0}$, yielding the exact uniform
  integral-return quality threshold
  $\log_2(5/(1-2^{-\epsilon}))$.
- **WU-R3--WU-R6 $[\mathrm P]$:** exact phase and gap carry-source identities,
  the local compressed-carry alphabet, explicit lift-zero onset, weighted
  signed balance, and the negative-carry residue threshold are established.
- **WU-R7 $[\mathrm P]$:** the carry polynomial and word polynomial obey a
  linked Knight syzygy. WU-R7 is not R47 and is not independently an
  admissibility test; only after imposing R47 does it transfer admissibility
  to signed-carry vanishing.
- **WU-R8--WU-R9 $[\mathrm P]$:** the exact minimum-root locking threshold and
  exact Green-to-carry change of measure are established. Neither supplies a
  uniform selector or signed-contact theorem.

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

**WU-R11 $[\mathrm P/\mathrm I]$.** For a hypothetical nontrivial positive
integer cycle in the IA AB strip with $n\ge505$, put

```math
B=\left\lceil\frac n4\right\rceil,
\qquad
H_B=
\left\lfloor
B-\log_2 3-\epsilon+\log_2(1-2^{-n-1})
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
remains equal to its depth-$B$ value. *By R17, F8, and uniqueness of the least
residue modulo $2^{e_{\mathrm{loss}}}$.*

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
and first-defect depth, and exact return $T_{W_*}(x_B)=x_B$. *By WU-R13,
parity-cylinder uniqueness, and F8's suffix pin.*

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

### Canonical SP selector interface and scope boundary

The R17 first-loss cylinder and the SP selector are different coordinate
systems until a commuting transport identification is proved:

| Object | First-loss coordinate | SP selector coordinate | Current relation |
|---|---|---|---|
| Distinguished phase | $p_{\mathrm{loss}}$, first $L_t>0$ | $p_{\mathrm{sel}}$, active selector phase | No equality proved |
| Cut/depth | $e_{\mathrm{loss}}$ from the selected root | entrance cut $b$ and segment length $\ell_{\mathrm{sel}}$ | No cut identification proved |
| Orientation | forward transport from the R17 cylinder | pullback of the active cell to entrance values $Y_b$ | Orientation must be checked |
| Odd count/modulus | $k_{\mathrm{loss}}$; continuation step $3^{k_{\mathrm{loss}}+v}$ | $o_{\mathrm{sel}}$; $\Pi_{\mathrm{sel}}=3^{o_{\mathrm{sel}}}$ | Exponents are not identified |
| Base residue | determined by $R(U_{\mathrm{loss}})$ and the fixed continuation | $r_Q\equiv2^{-\ell_{\mathrm{sel}}}c_{\mathrm{sel}}\pmod{\Pi_{\mathrm{sel}}}$ | Residues are not identified |
| Range/target | finite low-entry $s$-range and an endpoint condition | active interval $I_{p_{\mathrm{sel}}}$ | Truncation and target map are open |

For the SP segment between its active phase and entrance cut, use only

```math
I_{p_{\mathrm{sel}}}
=[\alpha_{p_{\mathrm{sel}}},\beta_{p_{\mathrm{sel}}}]\cap\mathbb Z,
\qquad
W_{p_{\mathrm{sel}}}
=\beta_{p_{\mathrm{sel}}}-\alpha_{p_{\mathrm{sel}}}+1,
```

```math
\Pi_{\mathrm{sel}}=3^{o_{\mathrm{sel}}},
\qquad
r_Q\equiv
2^{-\ell_{\mathrm{sel}}}c_{\mathrm{sel}}
\pmod{\Pi_{\mathrm{sel}}},
\qquad
\tau_{p_{\mathrm{sel}}}
=[\beta_{p_{\mathrm{sel}}}-r_Q]_{\Pi_{\mathrm{sel}}}.
```

SP-R13 proves the exact one-residue alignment equivalence

```math
[\mathrm P]\qquad
\mathcal M_{p_{\mathrm{sel}}}
=I_{p_{\mathrm{sel}}}\cap
(r_Q+\Pi_{\mathrm{sel}}\mathbb Z),
\qquad
\mathcal M_{p_{\mathrm{sel}}}=\varnothing
\Longleftrightarrow
\tau_{p_{\mathrm{sel}}}\ge W_{p_{\mathrm{sel}}}.
\tag{\text{SP-R13}}
```

SP-R13 is an equivalence, not an emptiness theorem. It applies only after its
one-residue active-window hypotheses, exact interval, residue, and finite
parameter range have been supplied. It neither identifies an R17 progression
with the selector lattice nor proves the displayed inequality.

The canonical SP library has the following deliberately limited scope:

| Results | Reusable content | Boundary that remains |
|---|---|---|
| SP-R1--SP-R5 | address, zero-tail itinerary, suffix residue/affinity, global shadow and lift | no selector exclusion |
| SP-R6--SP-R8 | centered and pullback fences; witness-to-damage implication | no theorem supplying a witness for every candidate |
| SP-R9--SP-R12 | low-entry supply, exact branch split, same-branch cancellation, local shifted margin | no global shifted-margin or high-suffix closure theorem |
| SP-R13 | exact selector-alignment equivalence | no automatic emptiness and no R17 identification |
| SP-R14--SP-R23 and SP-N1 | floor-phase normal forms and exact modular/Hensel reductions | required row-uniform inequalities are open; the older positive-valuation claim is false |
| SP-R24--SP-R29 | terminal-carry reductions and an audited finite certificate | SP-R28--SP-R29 remain finite-scope, not a universal terminal exclusion |
| SP-R30--SP-R37 | endpoint/contact identities and conditional exits | useful-contact forcing and global routing remain open |

Withheld claims include the adjacent-transition classification, the reduced-gap
D3 theorem, a global L5B high-endpoint theorem, general D1 endpoint dominance
outside the exact primary-floor case, and universal terminal boundary
exclusion. No argument in this packet may import those claims under an SP
label.

Selector-margin diagnostics must be read in this order:

1. test whether the unrestricted lattice
   $r_Q+\Pi_{\mathrm{sel}}\mathbb Z$ intersects the exact active interval;
2. if it misses, record the exact residue-phase clearance;
3. if it intersects, test whether the legal finite parameter range truncates
   every intersection.

The capacity ratio $|I|/\Pi_{\mathrm{sel}}$ bounds how many lattice points
can occur; it is not an independent cause of a miss. If denominators are
cleared to an integral condition $|CQ-N|\le W$, then $W<1$ means exactly
$W=0$, the equality-width case. Exact integers, rational endpoints, and the
finite index range govern the criterion; floating “bits” values are derived
diagnostics only.

### Historical v4 terminology used in the empirical record

The following terms describe frozen selector-phase probe classes; they are not
current theorem hypotheses unless restated explicitly.

- **Low entry:** the selected cylinder residue satisfies $R<2^B$, equivalently
  its address bits vanish from depth $B$ onward. On the lift-zero branch the
  associated integer shadow $q_j$ follows the candidate branches exactly.
- **Floor gate:** $m(w)/m_A\ge f$; the recorded core panels use $f=0.15$.
- **Centered defect gate:** $G_A^-$ measures the largest normalized shortfall
  from the centered AB profile. “Formal hard” means that the word satisfies
  the formal floor and centered constraints before exact singleton,
  row-weight, or interval-residue compatibility is imposed; the recorded
  stability gate is $nG_A^-\le10$.
- **HSE (high-suffix escape):** a historical stable-branch class with low
  entry, a zero-address suffix, and all suffix shadow values above the chosen
  upper hard-band gate $Mm_A$.
- **Terminal-deficit-1:** the block scan leaves exactly one terminal
  uncertified/non-strict block. A **terminal absorber** exits the hard band
  upward, $q_j>m_A$, before the cap endpoint. A **positive ridge** is a nearby
  suffix phase giving direct positive centered damage. **Shield + no ridge**
  is the unresolved residual classifier: an unabsorbed terminal motif with no
  positive ridge.
- **Active interval $I_{p_{\mathrm{sel}}}$:** entrance values that transport
  the shadow at selector phase $p_{\mathrm{sel}}$ into the harmful
  $O(m_A/n)$ window. Its segment to the selector entrance has parameters
  $(\ell_{\mathrm{sel}},o_{\mathrm{sel}},c_{\mathrm{sel}})$, and branch
  compatibility restricts entrances to
  $r_Q+\Pi_{\mathrm{sel}}\mathbb Z$ with
  $\Pi_{\mathrm{sel}}=3^{o_{\mathrm{sel}}}$. The historical **harmful
  middle** is
  $\mathcal M_{p_{\mathrm{sel}}}
  =I_{p_{\mathrm{sel}}}\cap
  (r_Q+\Pi_{\mathrm{sel}}\mathbb Z)$; a progression/selector hit means this
  set is nonempty. Older notes use a bare $p$ and overload the name $H_p$ for
  this object.

### Empirical population provenance

The historical counts below answer different questions. A row may be nested
only where the “Relation” column says so; counts from opposite search
directions are not stages of one common funnel. Every listed row computation
uses exact integer arithmetic with its displayed row denominator
$D=2^n-3^u$; floating bit gaps are derived diagnostics, not acceptance tests.

| Population | Exact finite domain and generator | Count/outcome | Relation to theorem-facing candidates |
|---|---|---|---|
| Cap-first low-entry census | exact starts at caps `22`, `20`, `24` on rows $(89,56)$, $(145,91)$, $(233,147)$ | `22,020,093` starts $\supset$ `15,148` exact low-entry matches $\supset$ `12,966` floor passes; `0/15,148` centered-gate passes | Nested within this cap-first census; no selector or R17 coverage theorem |
| Word-first H2 front | H2 one-swap generation on the same three rows | `730` formal-hard records; `0` singleton low-prefix hits | Opposite search direction; not a subset or superset of the cap-first records |
| Historical active fronts | frozen H2/formal-hard fronts on rows $(89,56)$ and $(145,91)$ | `1,452+3,448=4,900` nonempty intervals; `0` progression hits | Diagnostic only: not known to be R17 first-loss, legal-bridge, canonical-root, or exact-cycle candidates |
| WU-R14 forced completions | `26` positive-$D$ catalog rows, $505\le n\le10^6$ | all `26` completions have insufficient one-bit count | A finite catalog theorem check, distinct from the Hensel panel |
| WU-R16 Hensel records | `9,548` row/cap records across dense, logarithmic, and eligible-catalog panels | maximum $C_B=12$ | Row/cap valuation records, not `9,548` cycle candidates |
| HSE L32 residual audit | three rows $(89,56)$, $(145,91)$, $(233,147)$ | `172`: `160` absorbers, `12` positive ridges, `0` shield + no ridge | Residual classifier at suffix length `32`; does not cover all HSE states |
| HSE L90 block audit | `8,916` records on the same three rows | `8,916/8,916` cut-dependent block-positive certificates | Separate certificate question; not a uniform length-90 or finite-state theorem |

Let $\mathcal E$ be the exact connector-valid population and $\mathcal H$ the
historical tested active-front population. The historical zero-hit result can
be reused only after proving

```math
\mathcal E\subseteq\mathcal H,
\tag{\text{Population.Coverage}}
```

or an equivalent total map from every exact candidate to a tested interval.
The reverse inclusion is insufficient; alternatively, construct and test
$\mathcal E$ directly.

The HSE L90 audit also has four nonnegotiable boundaries. All `8,916` records
lie outside the coefficient window used by the existing tool; the largest
rowwise witness lengths are `33`, `54`, and `79`; witnesses depend on the
chosen cyclic cut; and `7,338/8,916` records lack the stronger naive component
certificate. A finite-state upgrade would still require theorem-scope state
coverage, exact interval invariance, local transition closure, and an acyclic
transition graph or another well-founded rank.

### Durable unification empirical findings

- **WU-E1 $[\mathrm E/\mathrm N]$:** on the declared catalog/census panels,
  minimum-root locking is not a uniform selector; low bridge height/support
  does not control signed carries; and signed carry coefficients do not
  uniformly compress the R47 polynomial.
- **WU-E2 $[\mathrm E]$:** among all `26,787` primitive nonintegral canonical
  necklaces through $n=18$, the smallest exact orbit-wide lift gap is
  $128156/255583=0.50142\ldots$. This finite result proves no universal
  $1/2$ bound.
- **WU-E3 $[\mathrm E]$:** on all `26` positive-$D$ catalog rows with
  $505\le n\le1{,}000{,}000$, every WU-R14 forced completion has too few
  one-bits (deficits `-146` through `-29399`). Across five proportional caps
  per row, the largest observed address continuation is $\tau_B-B=8$. This
  excludes the late-depth branch only on the declared finite catalog panel
  and proves no asymptotic address bound. In the localization rerun, forced
  suffix densities lie in `[0.486600,0.511317]`, and the first maximum-walk
  violation in the `25` failing roots occurs `0.601040n`--`0.749923n` after
  the quarter cut. The panel therefore exposes no bounded join-local failure
  or deterministic suffix-density drift.  On the same `130` row/cap
  prefixes, every exact WU-R18 comparison has
  $\mathscr E(U;R)<\varepsilon$; the quarter-cap
  $\log_2(\mathscr E/\varepsilon)$ range is `-368.369...` to `-75461.486...`.
- **WU-E4 $[\mathrm E/\mathrm N]$:** across `9,548` exact row/cap records on a
  dense maximal-positive-$D$ panel through $n=5000$, a logarithmic panel
  through $n=10^6$, and the eligible catalog rows, the $C_B$ tail closely
  tracks $2^{-c}$ and has maximum `12`. This supports generic $2$-adic finite
  behavior and finds no linear continuation; it proves no $O(\log n)$ or
  constant bound.
- **SP-ER2 / ER12 $[\mathrm E]$:** the frozen selector-phase v4 round shows a
  repeated attrition funnel. `22,020,093` exact cap starts on three rows yield
  `15,148` low-entry records and `12,966` floor passes but zero centered-gate
  passes; word-first reversal yields `730` formal-hard H2 records but zero
  singleton low-prefix hits; two active fronts yield `4,900` nonempty
  intervals and zero progression hits. Nearest misses range from
  `66.794`--`208.92` bits at the singleton window down to `16.560` bits at the
  row-89 active interval. In the HSE residual scan, all `172` records are
  terminal-deficit-1: `160` have terminal absorbers, `12` have positive ridges,
  and `0` reach shield + no ridge. Several controls are outside theorem scale
  or have tiny null expectations, so this is a scarcity profile, not a
  universal obstruction theorem. See `integer-supply-attrition-survey.md`.
- **Constrained-$\rho$ E1 / ER13 $[\mathrm E]$:** all `738,963` legal
  two-Knight-interval caps in the `141` eligible coprime rows through $n=60$
  satisfy $\gcd(R_2,R_3)<D$.  There are `73` modulus-relevant witnesses with
  $\gcd(D,R_2,R_3)>\gcd(D,Q_J(\gamma))$, but no full-modulus false positive.
  This supports the weaker uniform target $D\nmid\gcd(R_2,R_3)$ and disproves
  equality of the complementary gcd with the exact Knight fiber on the finite
  domain.
- **PLC-E1 / ER13 $[\mathrm E]$:** prime-power resolution of the same
  `738,963` caps gives `2,064,674` local records and verifies
  $D\nmid R_2(Q_J)$ and $D\nmid R_3(Q_J)$ separately for every cap.  The
  records contain `2,023,198` clean killers, `41,403` exact hits, `73`
  switch-filled primes, and no partial-switch killers. Every record has
  $a_p\le b_p$, with `18,108` strict records from `17,975` caps. Exactly
  `17,499` records have $p^e\mid R_3$ but $p^e\nmid R_2$, while the reverse
  never occurs. Thus dual-resultant equivalence is false on the finite domain,
  and the canonical R54 projection $R_2$ is the sharper finite target.

### Unresolved interfaces

The following are open facts, not directions embedded in this template:

1. no cut-invariant repayment span or equivalent exact localization object
   has been defined and proved to turn the RBN-R1 band into bounded
   complexity or macroscopic RBN-R2/Green cost;
2. no theorem sends every admissible nonzero legal bridge to a bounded-rank
   cap or explicitly bounded Laurent circuit;
3. no theorem bounds $C_B=\tau_B-B$ on cycle-facing row families;
4. the WU-R14 forced completion has not been controlled beyond the declared
   WU-E3 finite computational panel;
5. WU-R17's endpoint progression has not been identified with SP-R13's
   selector coordinate, residue, finite range, or target interval;
6. no inclusion proves that the historical `4,900` tested active intervals
   contain every exact connector-valid candidate; reuse would require
   $\mathcal E\subseteq\mathcal H$, not the reverse;
7. the early-depth bridge branch $e<B$ remains unclassified; WU-R19 makes
   positive phase-lift excursion unavailable on the final cycle branch;
8. no proved low-complexity coordinate controls bridge, Knight, and address
   representative orders simultaneously, despite their RE-R6 class-level
   identification;
9. no declared finite-exponent relation lattice has a proved legal conformal
   generation theorem, and the noncoprime master synthesis IA-F6 is open;
10. two Knight intervals lack the uniform canonical theorem
   $D\nmid\operatorname{Res}(Q_J,X^u-2)$ despite PLC-E1's strong finite
   evidence; RBN-R4 does not yet supply a uniform prime/factor-degree selector,
   and RBN-R3 does not control shared-factor or wild residual families;
11. WU-R18's exact cross-determinant has not been converted into a bounded
    circuit on the WU-R17 population; SP-R13 matching is required only if the
    reduction lands in that historical population.

---

Append the task for the next theory pass below this line.  The state packet
distinguishes accepted priorities from theorem imports; the appended task
should state whether the pass is to audit, criticize, or pursue one interface.
