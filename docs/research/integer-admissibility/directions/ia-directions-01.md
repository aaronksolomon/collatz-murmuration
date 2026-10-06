# Integer Admissibility Directions 01 — Resonant-Extension Program

Date: 2026-07-18

Status: frozen direction epoch; superseded 2026-07-19 by
[`ia-directions-02.md`](./ia-directions-02.md)

This document records the accepted IA program reset after the canonical
AB-rooted isolation results, singleton arithmetic closure, WU-R1--WU-R20,
and RBN-R1--RBN-R5.
The organizing object is now a decorated rank-one cyclic integral extension.
Its structural/localization, arithmetic, and Archimedean realizations are
worked in parallel and must meet on the same theorem-defined candidate family.

The dated adoption record is
[`resonant-extension/snapshots/ia-resonant-extension-program-reset-2026-07-18.md`](../resonant-extension/snapshots/ia-resonant-extension-program-reset-2026-07-18.md).
The dated low-complexity/one-resultant refinement is preserved as provenance in
[`snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md`](../snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md).
Its finite valuation-order rationale is superseded by the corrected RBN
ledger and the synthesis below; the one-resultant-first work order survives
on Occam grounds.  The superseded first-defect priority remains in the earlier
same-day Occam contact snapshot as provenance.
The debt state accompanying this epoch is frozen at
[`ia-debt-matrix-through-2026-07-19.md`](../archive/ia-debt-matrix-through-2026-07-19.md).
Results and proof files govern mathematical claims; work ledgers preserve
derivations, computation, received theory, and corrections.

## 1. Objective And Evidence Discipline

The objective is expedient exclusion of nontrivial positive integer Collatz
cycles.  A hypothetical least-period cycle enters on the imported domain

```math
\boxed{
\begin{aligned}
&D=2^n-3^u>0,
\qquad [w]\text{ primitive},\\
&u>1.375\times10^{11},
\qquad m(w)\ge2^{71},\\
&0<n-u\log_2 3\le\frac{n-u}{2^{71}},\\
&\sum_{j:N_j\text{ odd}}
\log_2\left(1+\frac1{3N_j}\right)
=\log_2\left(1+\frac{D}{3^u}\right).
\end{aligned}}
```

The odd-count bound is conditional on Barina's verification through
$2^{71}$.  The primary basin interface remains

```math
X_{\mathrm{IA}}=X_{\mathrm{known}}=2^{71}.
```

The repository is an evidence and theorem library, not a boundary on proof
strategy.  New claims must remain labeled as proved, conditional,
computer-assisted, empirical, or proposed.  Computation answers a stated
structural question; it does not select the program.

## 2. Canonical Fixed-Row Representation

Fix a positive-denominator row $(n,u)$, put $z=n-u$, and choose the canonical
maximum-walk AB-floor root.  Every rooted candidate has

```math
2^nT_w(x)=3^ux+\rho(w),
```

and integer admissibility is the single rotation-invariant condition

```math
D\mid\rho(w).
```

At the canonical root, the legal bridge is

```math
L_t=\left\lfloor\frac{tz}{u}\right\rfloor-P(t),
\qquad
L_0=L_u=0,
```

with

```math
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t,
\qquad
\gamma_t=a_t+L_t-L_{t+1}.
```

The exact rooted loss and arithmetic gate are

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_t\omega_t(1-2^{-L_t}),
```

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\equiv M_{u,z}-D\pmod{2D}.}
```

This representation is lossless for arbitrary cycle words after
canonicalization.  It does not impose ABC parent-anchor coverage.

The full minimum-coordinate loss is

```math
\boxed{
M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
=\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+\Delta_{\mathrm{rot}}([\boldsymbol\gamma]).}
```

A hypothetical cycle must obey

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+\Delta_{\mathrm{rot}}([\boldsymbol\gamma])
\le D(m_A-X_{\mathrm{IA}}).
```

## 3. Accepted Organizing Framework

### 3.1 Audited master extension

For a rooted word $w$, the physical cyclic operator is

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j.
```

ML-R4 and RE-R1 prove

```math
\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z.
```

RE-R1--RE-R6 now prove the exact class-level package:

1. $\mathfrak o(w)=[\mathbf w]=-2^n[\kappa]$ in
   $\operatorname{coker}A_w$, with a lift-independent carry class and a
   distinguished bounded canonical representative;
2. integral admissibility is equivalent to splitting the triangular
   monodromy over its original filtered integral lattice;
3. $\mathfrak h_t=nt-uj_t=r_t+uL_t$ and
   $F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D$;
4. in coprime rows,
   $(Y^u-2,Y^n-3)=(D,Y-\widetilde\gamma)$ and the quotient is
   $\mathbb Z/D\mathbb Z$;
5. physical zero-phase elimination is unimodular, while the exact bridge
   gauge to R35 lives on the weighted lattice
   $\Lambda_L=D_L^{-1}\mathbb Z^u$;
6. the obstruction, carry, monodromy, candidate Green source, rooted
   numerator, and Knight character are realizations of one cyclic
   $D$-torsion class.

The candidate Green source is $2^{-L}$ and maps to $F(L)$.  R35's comparison
source $\mathbf1-2^{-L}$ is its affine complement relative to the mechanical
source and maps to $M_{u,z}-F(L)$.  This representative distinction is where
positivity, bounded carry geometry, sparse support, and the modulo-$2D$
refinement survive.  The master theorem is organizational infrastructure; it
does not close a cycle family or prove a legal inverse theorem.

### 3.2 Three cooperating realizations

The proof-facing architecture is

```math
\begin{array}{ccl}
\textbf{Localization} &:&
L,\ p_{\mathrm{loss}},\ e_{\mathrm{loss}},\ C_B,
\text{ forced continuation},\\
\textbf{Arithmetic} &:&
\mathfrak o(w),\ \mathcal P_L,\ Q_J,
\text{ resultants, subresultants, cyclotomic components},\\
\textbf{Archimedean} &:&
\Delta_{\mathrm{AB}}^{\mathrm{root}},\ \Delta_{\mathrm{rot}},
\text{ Green response, closure budget, overflow and basin loss}.
\end{array}
```

RE-R6 identifies the central obstruction coordinates in these three arms as
realizations of one candidate class, not independent filters.  The auxiliary
localization, norm, and Archimedean constraints in the display retain extra
information.  A valid meeting theorem must compare the distinguished
representatives on the same family, root, phase orientation, parameter range,
and endpoint coordinate rather than count the abstract class more than once.

### 3.3 Cycle-facing Occam reduction

WU-R19 proves that every hypothetical positive integer cycle in the current
domain is phasewise lift-zero and carry-free:

```math
X_j=R_j<2^n,
\qquad
\upsilon_j=\kappa_j=0
\quad(0\le j<n).
```

WU-R20 proves that the canonical quarter split $w=UV$ is a reciprocal
cylinder contact. With $x=X_0$ and $y=T_U(x)$,

```math
\boxed{
\mathcal C(U)=(x,y),
\qquad
\mathcal C(V)=(y,x).
}
```

These reductions remove positive phase lift, signed carry cancellation, and
root search for a least full-cylinder representative from the final
positive-cycle branch. They do **not** force the legal bridge $L$ to vanish.
The remaining program is to force a reciprocal low-entry contact carrying a
nonzero legal near-critical bridge into a bounded-rank cap or local arithmetic
circuit. The current proof architecture is

```math
\boxed{
\text{general legal bridge}
\Longrightarrow
\text{low-complexity cap or local circuit}
\Longrightarrow
D\nmid\operatorname{Res}(Q,X^u-2).
}
```

The first arrow is the central geometric/localization debt. The second is the
canonical R54 one-resultant theorem target, now selected by PLC-E1's nested
local depths. A possible lemma for the first arrow remains

```math
\text{short repayment}
\Longrightarrow
\text{bounded arithmetic circuit},
\qquad
\text{long or diffuse repayment}
\Longrightarrow
\text{incompatible positive Green cost}.
```

This dichotomy is optional and open; it is not the governing architecture.
The next subsection sharpens both sides without proving the dichotomy.

### 3.4 Reciprocal-band and local-norm refinement

RBN-R1 upgrades the single canonical quarter contact to every cyclic root and
every cut in an asymptotically linear band.  With

```math
M_{n,u}^{\mathrm{orb}}
=\left(\frac32\right)^u(m_A+1)-1,
\qquad
\beta_{\mathrm{rec}}=1-\frac1{\log_2 3},
```

every phase has $X_j\le M_{n,u}^{\mathrm{orb}}$.  For fixed
$0<\eta<(1-2\beta_{\mathrm{rec}})/2$ and all sufficiently large $n$, every
integer cut in

```math
(\beta_{\mathrm{rec}}+\eta)n
\le B\le
(1-\beta_{\mathrm{rec}}-\eta)n
```

is a reciprocal cylinder contact at every root.  RBN-R2 attaches the exact
positive window measure

```math
\mathscr E_j(B)
=\sum_{s=0}^{B-1}\lambda_{j+s}^{\mathrm{cl}},
\qquad
\mathscr E_j(B)+\mathscr E_{j+B}(n-B)=\varepsilon,
```

whose cyclic mean is $B\varepsilon/n$.  These results supply synchronized
cut freedom and a positive cost coordinate, but not bridge-rank control.

At a tame prime power $p^e\parallel D$, RBN-R3 proves that the row
intersection of $X^u-2$ and $2X^z-3$ is entirely on the distinguished Knight
branch.  The cap resultant depths decompose as

```math
a_p=\min\{e,d_p+s_{2,p}\},
\qquad
b_p=\min\{e,d_p+s_{3,p}\}.
```

Thus off-diagonal root switching is cap-specific rather than an ambiguity in
the row intersection itself.  RBN-R4 gives the simpler exact sufficient gate

```math
\mu_p(u,2)>\deg Q
\Longrightarrow
p\nmid\operatorname{Res}(Q,X^u-2),
```

where $\mu_p(u,2)$ is the least irreducible-factor degree of $X^u-2$ over
$\mathbb F_p$.  The first arithmetic route should therefore seek a uniform
clean-killer/factor-degree selector; tame off-diagonal sums and wild primes
are the residual cases, not the starting architecture.

RBN-R5 gives the corrected paired residue-field statement.  At a tame prime,
$X^u-2$ and $X^n-3$ share exactly the distinguished Knight factor.  After
that factor is removed from the two cap gcds, their off-diagonal parts are
coprime.  This separates the two norm shadows modulo $p$ without ordering
their resultant depths or controlling their higher prime-power lengths.

## 4. Established Closure And Non-Mechanisms

The following changes the active proof frontier:

- F7 excludes the zero bridge.
- R42--R45 exclude every legal singleton bridge, conditional on the imported
  Barina basin.
- R52 excludes one low-rank coprime Knight interval.
- R46--R54 provide universal higher-rank cofactor, Laurent, endpoint,
  resultant, and cyclotomic-component gates.
- WU-R10--WU-R20 provide the overflow, first-loss, Hensel, forced-word,
  binary-to-ternary, partial closure-budget, global carry-free, and reciprocal
  contact stack.
- RBN-R1--RBN-R2 provide an all-root linear reciprocal-cut band and its exact
  sliding positive closure measure.
- RBN-R3--RBN-R5 provide tame diagonal transversality, exact off-diagonal norm
  accounting, clean factor-degree killers for the canonical $R_2$ gate, and
  residue-field separation of the common Knight diagonal from the two
  off-diagonal norm shadows.

Consequently singleton Green-response classification is no longer a closure
task.  R34--R36 remain important structure and supply the Archimedean change
of coordinates, but arithmetic already excludes singleton bridges.

The empirical index also fixes the following guardrails:

- minimum-root locking is not a uniform selector;
- low bridge height/support does not control signed carry support;
- raw signed Knight support does not uniformly compress R47;
- a uniform two-interval Mahler-size bound is false;
- finite forced-word weight failure does not yet have a deterministic drift
  theorem;
- selector scarcity is not reusable without exact population coverage;
- observed generic $2$-adic Hensel tails do not prove a bound on $C_B$.

## 5. Structural/Localization Front

Let

```math
p_{\mathrm{loss}}=\min\{t:L_t>0\},
\qquad
e_{\mathrm{loss}}
=\left\lfloor\frac{p_{\mathrm{loss}}n}{u}\right\rfloor-1,
\qquad
B=\left\lceil\frac n4\right\rceil.
```

The primary open structural theorem is a complexity reduction: every
admissible nonzero legal bridge must contain, factor through, or force a
bounded-rank cap or explicitly bounded Laurent circuit. The first positive
bridge phase is one candidate anchor because it is visible in the legal
bridge, Green source, binary cylinder, and lifted Knight height.

RBN-R1 now supplies a linear band of synchronized reciprocal cuts at every
root, while RBN-R2 supplies an additive positive cost across complementary
cuts.  The strongest current formulation target is an exact cut-invariant
repayment span for a nonzero bridge, sufficient to prove

```math
\text{isolatable repayment}
\Longrightarrow
\text{bounded cap or circuit},
\qquad
\text{nonisolatable repayment}
\Longrightarrow
\text{macroscopic positive Green cost}.
```

This repayment dichotomy is proposed, not proved.  A successful general
complexity reduction need not use this particular definition.

### 5.1 Late first loss

WU-R13--WU-R16 prove

```math
e_{\mathrm{loss}}\ge B
\Longrightarrow
x=R_{\mathrm{AB}}(B),
\qquad
e_{\mathrm{loss}}-B\le C_B,
```

where

```math
C_B=\min\{n-B,v_2(\chi_B)\},
\qquad
\chi_B=\frac{M_{u,z}-DR_{\mathrm{AB}}(B)}{2^B}.
```

WU-R14 leaves at most one deterministic rooted word per row.  The finite
catalog rejects every tested forced word by odd-count mismatch, but direct
suffix density and maximum-walk failure look nonlocal.  The active theorem
target is therefore a Christoffel/continued-fraction or Ostrowski recurrence
for the forced cylinder pair and $\chi_B$, yielding deterministic control of
its required weight or exact return. A row-uniform bound on $C_B$ remains one
possible compression, not the only acceptable endpoint.

WU-R18 reduces the proposed closure-budget comparison to the exact sign of
$3^{u-k}H-2^{n-B}R$.  With $\delta=\varepsilon/u$, it proves the sharper
mechanical bound

```math
\mathscr E(U;R)
\le
\log_2\left(
1+\frac{2^{k\delta}-1}{3R(2^\delta-1)}
\right)
```

and the simpler corollary

```math
\mathscr E(U;R)
<\frac{k2^{\varepsilon}}{3R\ln2}.
```

The durable WU-E3 extension finds
$\mathscr E(U;R)<\varepsilon$ in all `130` declared catalog row/cap cases,
with enormous quarter-cap margins.  The proposed scalar late-prefix
exhaustion route is therefore closed in its stated form.  Partial closure
remains available as the exact coupled suffix interface

```math
2^{n-B}R-3^{u-k}H=\rho(V),
\qquad
\mathscr E(U;R)+\mathscr E(V;H)=\varepsilon.
```

The cross-determinant must belong to the legal suffix-numerator language for
the same itinerary, return, root, first-loss, address, and carry data.

### 5.2 Early first loss

WU-R17 gives the finite parameterization

```math
x=R_{\mathrm{loss}}+2^{e_{\mathrm{loss}}}s,
\qquad
0\le s\le S_{\mathrm{loss}},
```

and exact transport

```math
T_{U_{\mathrm{loss}}}(x)
=H_{\mathrm{loss}}+3^{p_{\mathrm{loss}}}s.
```

A compatible continuation selects one class
$s=s_V+2^{|V|}t$ and a finite ternary endpoint progression. One available
arithmetic-circuit interface is the six-part identification with SP-R13:

1. entrance coordinate;
2. cyclic segment and orientation;
3. odd count;
4. base residue;
5. finite parameter range;
6. active target interval.

WU-R18 remains useful here. For a shared prefix $U$, its exact suffix equation
must be expressed on the same $s$ that WU-R17 bounds. A successful
complexity-reduction theorem may map this population to SP-R13, a two-Knight
cap, or a new bounded mixed-radix circuit. In any such specialization, the
target is an exact empty intersection such as

```math
\text{legal suffix-numerator and return language}
\cap
\text{WU-R17 finite progression}
\cap
\text{SP-R13 active interval}
=\varnothing.
```

### 5.3 Terminal overflow

WU-R19 proves that positive phase lift cannot occur anywhere on the final
positive-cycle branch for $n\ge505$. Thus WU-R10--WU-R12 and WU-R15 remain
valid off-branch tools for nonintegral candidates and intermediate
reductions, but terminal overflow is no longer a cycle-facing closure route.

## 6. Arithmetic Front

### 6.1 Coprime rows

R47 gives the exact Laurent section

```math
\mathcal P_L(Y)
=\sum_{t=0}^{u-1}Y^{-(r_t+uL_t)},
\qquad
D\mid F(L)
\Longleftrightarrow
\mathcal P_L(\gamma)\equiv0\pmod D.
```

R50 compresses this to Knight-order plateau endpoints.  R51--R54 then give
signed low-rank polynomials and one-resultant gates.  ER9 proves that a
uniform Mahler-size bound cannot close two Knight intervals.

Constrained-$\rho$ E1 exhausts every legal two-Knight-interval cap in the
`141` eligible coprime rows through $n=60$, or `738,963` exact cases.  Every
case has

```math
\gcd\left(
\operatorname{Res}(Q_J,X^u-2),
\operatorname{Res}(Q_J,X^n-3)
\right)<D.
```

PLC-E1 resolves the same population at prime-power scale and strengthens the
finite evidence to

```math
D\nmid R_2(Q_J)
\quad\text{and}\quad
D\nmid R_3(Q_J)
```

separately for every cap.  The first uniform theorem target remains the
canonical R54 statement $D\nmid R_2(Q_J)$.  This priority is an Occam choice:
$R_2$ is already a sufficient one-resultant gate and RBN-R4 applies to it
directly.  It is not supported by a local-depth ordering.  The corrected
`2,064,674`-record census has

```math
\#\{a_p<b_p\}=18{,}093,
\qquad
\#\{a_p>b_p\}=18{,}035,
\qquad
\#\{a_p=b_p\}=2{,}028{,}546.
```

Thus neither resultant is uniformly locally stronger.  Moreover, if

```math
K_2(J)=\{p^e\parallel D:a_p<e\},
\qquad
K_3(J)=\{p^e\parallel D:b_p<e\},
```

then the exact finite refinement gives

```math
K_2(J)\cap K_3(J)\ne\varnothing
```

for all `738,963` tested caps.  This stronger common-prime paired-killer
statement is the natural symmetric refinement if the direct $R_2$ proof
meets a precise obstruction; it is finite evidence, not a uniform theorem.

RBN-R3 now isolates the exact tame-prime issue.  The $p^e$ depth of each
resultant is the distinguished Knight depth plus a nonnegative sum over its
off-diagonal root branches.  It proves that the row relation
$\operatorname{Res}(X^u-2,2X^z-3)=\pm D$ is transverse at every off-diagonal
root, but it does not force the cap's off-diagonal sums to vanish or prove the
disproved universal ordering between $a_p$ and $b_p$.

RBN-R5 sharpens the paired residue-field picture at tame primes:
$X^u-2$ and $X^n-3$ share exactly the distinguished Knight factor, while the
two cap gcds have coprime off-diagonal parts after that factor is removed.
It does not control higher prime-power intersection lengths or by itself
prove a common killer.

RBN-R4 supplies the first exact Occam gate.  If one divisor $p\mid D$ has

```math
\gcd_{\mathbb F_p}(\overline Q,X^u-2)=1,
```

then $p\nmid R_2(Q)$.  In particular, if the least factor degree
$\mu_p(u,2)$ exceeds $\deg Q$, the cap is killed; if it exceeds $z$, the same
prime kills every legal cap of degree at most $z$ in that row.  The first
uniform $R_2$ proof attempt should exploit this factor-degree criterion,
leaving shared-factor, higher Hensel-depth, and wild primes as explicit
residual families.

There are nevertheless `73` modulus-relevant root-switching witnesses with
$\gcd(D,R_2,R_3)>\gcd(D,Q_J(\gamma))$.  Thus equality with the Knight fiber is
false.  Of these records, `72` are tame and one is wild; RBN-R5 separates
the off-diagonal parts on the tame records.  Across the complete `73`-record
classification, `63` lack the diagonal factor and `10` carry it.  Exact
exclusion would also follow from the weaker uniform statement

```math
D\nmid\gcd(R_2(Q_J),R_3(Q_J)),
```

or, equivalently, one prime power $p^e\parallel D$ with

```math
\min\{v_p(R_2),v_p(R_3)\}<e.
```

The finite strict inequality $\gcd(R_2,R_3)<D$, PLC-E1's two separate
single-resultant deficiencies, and the stronger common-prime killer-set
intersection support this ladder but prove nothing beyond $n\le60$.  A
complementary norm proof must separate the diagonal Knight point from
off-diagonal switching and ramified local algebra; RBN-R5 performs the
residue-field separation at tame primes, while higher local lengths remain
open.  A one-resultant proof may avoid that comparison, and direct Laurent
ideal nonmembership avoids norm overcount entirely.

The primary arithmetic target is exact rank two:

- one bridge interval;
- two laminar bridge tokens;
- two Knight intervals.

For each family derive both arithmetic fibers and seek prime-local
nondivisibility, complementary resultants, subresultants, Fitting/Smith
information, sparse syzygies, or exact factor/dilation classification.
High-degree catalog resultants are not a compute target; the desired output is
a compressed symbolic theorem.

### 6.2 Noncoprime rows

R46 forces the geometric cofactor $S_d$ to divide the bridge loss.  R48--R49
remove repeated backgrounds and exclude proper subsets of identical unit-cell
defects.  R53 supplies cyclotomic component resultants and a two-defect scalar
gate.  The active target is classification of zero component resultants and
bounds for nonzero component resultants on the same declared rank-two
families.

### 6.3 General inverse theory

A legal circuit, Graver, or positive-section inverse theorem remains a reserve
program.  The phrase “Graver basis of $(Y^u-2,Y^n-3)$” is not well-defined.
For a declared finite exponent set $S$, define instead

```math
\Phi_{n,u,S}:\mathbb Z^S\longrightarrow\mathbb Z/D\mathbb Z,
\qquad
(c_s)\longmapsto\sum_{s\in S}c_s\gamma^s,
```

and take circuits or the Graver basis of $\ker\Phi_{n,u,S}$.  Alternatively,
work with integral syzygies

```math
Q=A(Y)(Y^u-2)+B(Y)(Y^n-3).
```

Before this becomes active, $S$, integral legality, and conformal generation
must be specified, and the rank-two case must demonstrate compression beyond
R47.  Likewise, a Hensel-skeleton probe requires exact definitions of a
normalized break, its cost, its row family, and its asymptotic target.

## 7. Archimedean Front And Basin Interface

R35 proves exact Green superposition after the bridge gauge.  There is no
Green-source interaction term; higher-rank difficulty lies in inverse gauge,
cyclic minimization, and arithmetic admissibility.  Use Green and total loss
to:

- force or classify a theorem-defined structural family;
- quantify many-break or persistent-excursion cost;
- supply the finite-basin contradiction after arithmetic localization;
- define an exact clearance interval for the WU-R17 progression.

Do not require Archimedean floor collapse when a direct arithmetic
nonvanishing theorem already excludes the family.  Do not infer fixed-basin
entry from an $O(1/u)$ singleton response or from positive rooted loss alone.

## 8. Current Work Order

1. Prove the canonical R54 one-resultant statement
   $D\nmid\operatorname{Res}(Q_J,X^u-2)$ for every legal two-Knight cap,
   first by seeking a prime divisor with RBN-R4's clean-gcd or
   factor-degree obstruction. Use RBN-R3's off-diagonal sums and wild-prime
   analysis only on the surviving shared-factor families. Treat this as the
   simplest sufficient gate, not as a consequence of an ordering between
   $R_2$ and $R_3$.
2. Define the weakest useful cut-invariant repayment span, or an equivalent
   localization object, on RBN-R1's all-root reciprocal band. Prove either
   that an isolatable span produces a bounded cap/circuit or that diffuse
   repayment forces a macroscopic RBN-R2/Green cost.
3. State the weakest exact complexity-reduction theorem that sends every
   admissible nonzero legal bridge to a bounded-rank cap or local circuit.
   Audit WU/Green, first-defect, reciprocal-cylinder, and Christoffel tools
   specifically against this target.
4. On the late branch, derive Christoffel/continued-fraction or Ostrowski
   recurrences for the WU-R14 forced cylinder pair and seek deterministic
   low-complexity factorization, weight failure, or return failure.
5. On the early branch, add WU-R18's suffix numerator to WU-R17's finite
   $s$-range and identify the smallest resulting Knight, mixed-radix, or
   selector circuit. Construct the six-part SP-R13 diagram only if this
   specialization actually lands in its population.
6. Extend the successful two-Knight analysis to one bridge interval, two
   laminar tokens, and noncoprime cyclotomic components.
7. Use ABC clearance, RLL, or historical selector certificates only
   after an exact connector places the current candidate in their scope.
8. Complete the noncoprime master synthesis IA-F6 only when it compresses an
   active cyclotomic component family.
9. Extract a numerical onset or finite certificate only after a uniform
   obstruction is explicit.

## 9. Computation Gate

Every proposed computation must state:

1. one theorem-local predicate or falsification target;
2. the smallest deciding domain;
3. a tractable representation;
4. the first counterexample or boundary signature to retain.

Do not extend forced-word, Hensel-tail, signed-support, Mahler, or selector
censuses merely by increasing the row range.  Large-row work requires a
compressed recurrence or theorem-defined finite state.  Every accepted probe
must follow the repository streaming, checkpoint, detached-run, and durable
summary rules.

## 10. Module Roles

- **Resonant extension:** accepted organizing framework with class-level
  master theorem RE-R1--RE-R6 proved; legal inverse, representative-transfer,
  and noncoprime synthesis claims remain open.
- **Wall unification:** proved lift/carry and first-loss localization through
  WU-R18, plus WU-R19's global carry-free reduction and WU-R20's reciprocal
  quarter-cylinder contact.
- **Constrained $\rho$:** canonical arithmetic arm and rank-two development.
- **Prime-local coordination:** downstream theorem-discovery workspace for
  the canonical $R_2$ theorem on the two-Knight family; canonical-prime,
  complementary, and off-diagonal routes are fallbacks.
- **Reciprocal band and local norm:** contained cross-front round holding
  RBN-R1--RBN-R5, the corrected paired-killer evidence, and the open
  repayment-span/factor-degree synthesis.
- **Selector phase:** frozen theorem library; reusable only through an exact
  WU-R17 connector.
- **ABC parent-anchor:** predecessor architecture and local clearance/sign
  module; not the governing program.
- **Word-floor exclusion:** Archimedean class results and empirical
  non-mechanisms; not a terminal standalone route.
- **RLL:** optional rigidity and comparison library after an import theorem.

## 11. Governing Documents At Epoch Closure

### Frozen orientation

- [`ia-debt-matrix-through-2026-07-19.md`](../archive/ia-debt-matrix-through-2026-07-19.md)
- [`resonant-extension/README.md`](../resonant-extension/)
- [`snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md`](../snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md)
- [`wall-unification/README.md`](../wall-unification/)
- [`reciprocal-band-norm/README.md`](../reciprocal-band-norm/)
- [`constrained-rho-families/constrained-rho-families-directions.md`](../constrained-rho-families/constrained-rho-families-directions.md)

### Claim and evidence scope

- [`../theory-result-index.md`](../../theory-result-index.md)
- [`../empirical-result-index.md`](../../empirical-result-index.md)
- [`resonant-extension/resonant-extension-results.md`](../resonant-extension/resonant-extension-results.md)
- [`constrained-rho-families/constrained-rho-families-results.md`](../constrained-rho-families/constrained-rho-families-results.md)
- [`wall-unification/wall-unification-results.md`](../wall-unification/wall-unification-results.md)
- [`reciprocal-band-norm/reciprocal-band-norm-results.md`](../reciprocal-band-norm/reciprocal-band-norm-results.md)
- [`wall-unification/wall-unification-emp-results.md`](../wall-unification/wall-unification-emp-results.md)
- [`selector-phase/selector-phase-results.md`](../selector-phase/selector-phase-results.md)
- [`selector-phase/selector-phase-arithmetic-results.md`](../selector-phase/selector-phase-arithmetic-results.md)

### Provenance

- [`resonant-extension/resonant-extension-work.md`](../resonant-extension/resonant-extension-work.md)
- [`wall-unification/wall-unification-work.md`](../wall-unification/wall-unification-work.md)
- [`reciprocal-band-norm/reciprocal-band-norm-work.md`](../reciprocal-band-norm/reciprocal-band-norm-work.md)
- [`snapshots/ia-singleton-green-reorientation-2026-07-15.md`](../snapshots/ia-singleton-green-reorientation-2026-07-15.md)
- [`abc/abc-resonant-extension-handoff-2026-07-18.md`](../abc/abc-resonant-extension-handoff-2026-07-18.md)
