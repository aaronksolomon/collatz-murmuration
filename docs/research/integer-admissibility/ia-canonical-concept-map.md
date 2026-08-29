# Integer Admissibility Canonical Concept Map

Date: 2026-08-28

Status: active draft concept registry for state-packet, handoff, and compact
closed-route construction

## Purpose And Scope

This document complements the
[canonical symbol glossary](./ia-canonical-symbol-glossary.md). The symbol
glossary defines persistent notation, types, and historical aliases. This
concept map defines the named mathematical mechanisms that state packets and
handoffs need to cite without losing context.

Each entry has two levels:

- `Compact packet statement`: a minimal mathematical statement suitable for a
  state packet, including closed, discontinued, superseded, or paused routes.
- `Fuller explanation`: the reader-facing meaning needed to recover the
  context behind the compact statement.

The compact statement is not a replacement theorem. It is a context-preserving
definition or disposition statement. Source results and proof files remain
authoritative for hypotheses, proof status, and derivations.

## Common Concept Context

Unless an entry states otherwise, rows are positive Collatz rows
$(n,u)$ with zero-step count $z=n-u$ and determinant

```math
D:=2^n-3^u.
\tag{IA-CM.1}
```

For sheet rows, write $(n,u,z)=d(n_0,u_0,z_0)$ and

```math
D=D_{\mathrm{red}}D_{\mathrm{cof}},
\qquad
D_{\mathrm{red}}:=2^{n_0}-3^{u_0}.
\tag{IA-CM.2}
```

Legal bridge profiles lie in the canonical legal set
$\mathcal L_{u,z}$, and a legal profile $L$ reconstructs a rooted word
$w(L)$ and numerator $\rho(L)$. The target predicate is full determinant
divisibility:

```math
L\in\mathcal Z_{u,z}
\quad\Longleftrightarrow\quad
L\in\mathcal L_{u,z}
\ \text{and}
D\mid\rho(L).
\tag{IA-CM.3}
```

## Zero Target And Rooting

### Full-$D$ Zero Fiber

**Compact packet statement.**

```math
\mathcal Z_{u,z}
:=
\{L\in\mathcal L_{u,z}:D\mid\rho(L)\};
\qquad
\mathcal Z_{u,z}=\varnothing
\text{ is the positive primitive IA target.}
\tag{IA-CM.4}
```

**Fuller explanation.** A full-$D$ zero is not merely a small residue, a
collision, or a zero modulo a chosen factor of $D$. It is a legal rooted
profile whose reconstructed numerator is divisible by the full row
determinant. Most auxiliary mechanisms in the program are useful only insofar
as they preserve or exclude this exact fiber.

**Nonclaims.** A result modulo $M\mid D$, a zero in a translated coordinate,
or a collision in a carrier does not exclude $\mathcal Z_{u,z}$ unless a
proved bridge back to full-$D$ divisibility and legal decoding is stated.

### Rooted Zero Versus Canonical Zero

**Compact packet statement.**

```math
N_{\rho,D}^{\mathrm{root}}(0)
=
n\,|\mathcal Z_{u,z}|
\quad
\text{when every legal zero necklace has all }n\text{ rooted rotations.}
\tag{IA-CM.5}
```

**Fuller explanation.** Rooted counts and necklace/canonical counts measure
different surfaces. A rooted affine endpoint multiplicity counts rooted words
or rooted rotations. A state-packet zero target usually wants a canonical
legal bridge or legal necklace statement. The conversion is available only
when the rooting action, legality convention, and zero-necklace partition are
all in scope.

**Nonclaims.** Extra rooted multiplicity is not extra evidence for multiple
canonical zero profiles. Conversely, a rooted zero count is not automatically
empty just because a canonical carrier is reconstructive.

## Obstruction Representatives

### Cyclic Obstruction And Carry Class

**Compact packet statement.**

```math
\mathfrak o(w)=[\mathbf w],
\qquad
\mathfrak c(w)=[\kappa]
\quad\text{in}\quad
\operatorname{coker}\mathsf A_w^{\mathrm{ph}},
\tag{IA-CM.6}
```

```math
\mathfrak o(w)=0
\Longleftrightarrow
\mathfrak c(w)=0
\Longleftrightarrow
D\mid\rho(w).
\tag{IA-CM.7}
```

**Fuller explanation.** The cyclic obstruction class and lift-independent
carry class are two cokernel presentations of the same target obstruction.
They are the canonical way to say that a word has the required full
determinant divisibility, independent of a chosen lift representative.

**Nonclaims.** A named obstruction symbol is not a new obstruction unless its
map to $\mathfrak o(w)$ or $\mathfrak c(w)$ is explicitly stated. Different
representatives may retain different 2-adic, Archimedean, support, or norm
information, so collapsing them to an abstract class can lose exactly the
features needed by a proof route.

### Knight Character

**Compact packet statement.**

```math
\gamma^u\equiv2,\qquad
\gamma^n\equiv3\pmod Q,
\qquad
\text{Knight evaluation at }\gamma
\text{ tests a declared obstruction representative modulo }Q.
\tag{IA-CM.8}
```

**Fuller explanation.** A Knight character is an evaluation of a boundary,
source, or numerator representative in a finite Knight quotient. It is useful
because it makes a cyclic obstruction visible in a sparse or phase-ordered
coordinate. Its force depends on the declared modulus $Q$, the chosen
representative, and the proved equivalence to a full or partial obstruction.

**Nonclaims.** A Knight character is not an independent zero-exclusion theorem.
Vanishing modulo $Q$ is full IA vanishing only when $Q=D$ or a proved
cofactor/sheet completion supplies the missing factors.

### Rooted Denominator And Target Cofactor

**Compact packet statement.**

```math
\operatorname{Cof}_D(w)
:=
\frac{D}{\gcd(D,\rho(w))};
\qquad
\operatorname{Cof}_D(w)=1
\Longleftrightarrow
D\mid\rho(w).
\tag{IA-CM.9}
```

**Fuller explanation.** The rooted target cofactor measures how far a rooted
word or necklace is from the full target divisibility condition. It belongs to
the rational carry-torsor and endpoint-multiplicity layer, not to the sheet
factorization $D=D_{\mathrm{red}}D_{\mathrm{cof}}$.

**Nonclaims.** Do not confuse $\operatorname{Cof}_D(w)$ with the sheet cofactor
$D_{\mathrm{cof}}$. Small target cofactor is not exclusion unless a theorem
forces it away from $1$ on the legal surface.

## Green And Transfer Concepts

### Green Source And Green Response

**Compact packet statement.**

```math
\mathsf G_a^{\mathrm{br}}
:=
(\mathsf A_a^{\mathrm{br}}\otimes\mathbb Q)^{-1},
\qquad
\mathbf y=\mathsf G_a^{\mathrm{br}}\mathbf v
\text{ is a rational source-to-response solve.}
\tag{IA-CM.10}
```

**Fuller explanation.** A Green source is the forcing vector supplied to a
rational transfer inverse. A Green response is the rational state, repayment,
or comparison vector produced by that inverse. This vocabulary is analytic:
it records an exact inverse solve before integrality, positivity, legality,
or target divisibility have been imposed.

**Nonclaims.** A rational Green response is not automatically a legal cycle
state. A positive-envelope or signed-descent comparison must state the extra
integrality, sign, and legal-decoding hypotheses it uses.

### Integral Cofactor Versus Green Operator

**Compact packet statement.**

```math
f_dW=D
\quad\text{is an integral cofactor identity, while}\quad
(\mathsf A_{f_d}^{\mathrm{ring}}\otimes\mathbb Q)^{-1}
=
\frac1D m_W
\text{ is the Green inverse.}
\tag{IA-CM.11}
```

**Fuller explanation.** Cofactor elements such as $W$, $W_{\mathrm{in}}$, and
$W_{\mathrm{out}}$ are exact integral numerators for rational inverses. The
operator that solves the transfer equation is the rational inverse after
division by $D$.

**Nonclaims.** Naming an integral cofactor does not prove an integral legal
solution. The cofactor identity is algebraic repayment data; legality and
target-zero exclusion remain separate.

## Positive Mass And Cap Concepts

### Positive Mass Neutrality

**Compact packet statement.**

```math
S_{+}(A)
:=
\sum_{x\in A}s_{+}(x)
=
\frac{W_{+}(A)}{24},
\qquad
D\mid S_{+}(F)
\text{ is full positive neutrality.}
\tag{IA-CM.12}
```

**Fuller explanation.** Positive mass converts a positive Frobenius gap
configuration into a determinant-scale quantity. Because $D$ is coprime to
$24$ in the positive odd determinant setting, divisibility of $S_{+}(F)$ is
the compact normalized form of full positive neutrality.

**Nonclaims.** Large mass, near mass, or threshold crossing is not neutrality.
State packets should reserve "exact carry" or "neutral filter" for an actual
divisibility statement.

### Cap And Cap Tower

**Compact packet statement.**

```math
F\subseteq I
\text{ upper},
\qquad
D\mid S_{+}(F)
\Longrightarrow
\text{a neutral cap can be deleted or descended in the stated scope.}
\tag{IA-CM.13}
```

**Fuller explanation.** A cap is an upper-filter portion of a legal ideal whose
positive mass can be isolated. A cap tower is an iterated sequence of such
upper-filter operations, usually tracking how a legal profile descends through
positive-mass rungs or returns to a smaller configuration.

**Nonclaims.** A cap tower is not automatically a proof by descent. The entry
point, legality preservation, exact neutrality, and terminal contradiction
must all be supplied by named results.

### Cap-Tower First Return

**Compact packet statement.**

```math
F_0\leadsto F_1\leadsto\cdots\leadsto F_m,
\qquad
F_m\text{ is the first descended cap configuration satisfying the declared
return predicate.}
\tag{IA-CM.14}
```

**Fuller explanation.** "First return" marks the earliest tower stage at which
the cap process re-enters a specified legal, mass, support, or boundary
condition. It is a stopping-time concept for a structured positive-geometry
process, not an automatically global cycle return.

**Nonclaims.** A first return need not be unique outside the declared tower
rule, and it need not exclude the original legal profile unless the return
predicate is linked to a contradiction or smaller zero target.

### No-Wrap And Exposure

**Compact packet statement.**

```math
I\text{ no-wrap}
\Longleftrightarrow
S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I)<D,
\qquad
I\text{ exposed}
\Longleftrightarrow
S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I)\ge D.
\tag{IA-CM.15}
```

If $F$ is an inclusion-minimal exposed upper filter with
$r:=|\operatorname{Min}(F)|\ge2$, then

```math
D\le S_{+}(F)<\frac{r}{r-1}D.
\tag{IA-CM.16}
```

**Fuller explanation.** No-wrap and exposure classify whether the positive
ideal has enough removable upper-filter mass to cross one full determinant
scale after the bottom minimal cell is protected. Exposure gives a
first-crossing core with strong size bounds.

**Nonclaims.** Exposure does not imply $D\mid S_{+}(F)$. It only gives a
threshold crossing and a bounded excess. Exact carry requires an additional
divisibility or cofactor-closure theorem.

### Exact Carry And Monotone Carry Completion

**Compact packet statement.**

```math
S_{+}(F)=rD
\quad(1\le r\le j)
\Longrightarrow
\text{the declared OAC/MCC descent has an exact neutral upper filter.}
\tag{IA-CM.17}
```

**Fuller explanation.** Exact carry is the positive-mass event that turns a
threshold crossing into a determinant-neutral cap. Monotone carry completion
is the open OAC interface asserting that exposed cycle ideals either are
directly excluded or contain a proper neutral upper filter at bounded rung.

**Nonclaims.** "Needs full-sheet cancellation" or "needs exact carry" should
not appear alone in packets. The packet-facing form should state the missing
equation, usually $D\mid S_{+}(F)$ or $S_{+}^{\mathrm{sh}}(F)=mD$ in the
typed sheet scope.

## ER/MCC Closure Interface

### Extremal Rigidity

**Compact packet statement.**

```math
\mathrm{ER}:
\quad
\text{no decoded no-wrap legal ideal represents a nontrivial positive cycle.}
\tag{IA-CM.18}
```

**Fuller explanation.** Extremal Rigidity is the no-wrap side of the
Order-Apery Carry closure interface. It says that if a legal profile cannot
support the positive mass needed for exposed carry, then it cannot be a
nontrivial positive integer cycle.

**Nonclaims.** ER is not proved in the current packet stack unless a later
source explicitly promotes it. It should be cited as an open interface or
closed secondary route, not as an established theorem.

### Monotone Carry Completion

**Compact packet statement.**

```math
\mathrm{MCC}:
\quad
I_j\text{ exposed cycle ideal}
\Longrightarrow
\left[
I_j\text{ directly excluded}
\ \text{or}
\exists F\subsetneq I_j:\ F\text{ upper},\ S_{+}(F)=rD,\ 1\le r\le j
\right].
\tag{IA-CM.19}
```

**Fuller explanation.** MCC is the exposed side of the same closure interface.
It asks for monotone extraction of an exact neutral cap from every exposed
cycle ideal, or a direct exclusion before extraction is needed.

**Nonclaims.** MCC is also not proved in the current packet stack unless a
later source explicitly promotes it. Exposed first crossing supplies the
inequality in (IA-CM.16), not the divisibility in (IA-CM.19).

### Conditional ER/MCC Closure

**Compact packet statement.**

```math
\mathrm{ER}\wedge\mathrm{MCC}
\Longrightarrow
\mathcal Z_{u,z}=\varnothing
\text{ for nontrivial positive integer cycles.}
\tag{IA-CM.20}
```

**Fuller explanation.** The ER/MCC pair partitions the positive OAC cycle
surface into no-wrap and exposed branches. If both open assertions were
proved under the same decoding and legality hypotheses, the positive
integer-cycle target would close through this route.

**Nonclaims.** The implication is a conditional route map, not a current proof
of cycle nonexistence. Packets should keep ER/MCC separate from active proved
imports.

## Carrier And Reconstruction Concepts

### Carrier

**Compact packet statement.**

```math
\mathcal K:\mathcal L_{u,z}\to\mathcal Q,
\qquad
\mathcal K\text{ is zero-reconstructive if }
|\mathcal K^{-1}(q)\cap\mathcal Z_{u,z}|\le1
\text{ for all }q.
\tag{IA-CM.21}
```

**Fuller explanation.** A carrier is a reduced datum that records selected
features of a legal profile, such as support, boundary, endpoint, jet, phase,
or cut data. A reconstructive carrier can recover the legal zero profile
inside a stated fiber.

**Nonclaims.** Reconstruction is not exclusion. A carrier can be exact and
still leave one surviving zero in each carrier fiber unless a separate
target-impossibility theorem is supplied.

### Phase Carrier And Boundary Carrier

**Compact packet statement.**

```math
\mathcal K_{\mathrm{phase}}(L)
\text{ records phase-typed data},
\qquad
\mathcal K_{\mathrm{bd}}(L)
\text{ records boundary, cut, or jet data.}
\tag{IA-CM.22}
```

**Fuller explanation.** Phase carriers preserve absolute or relative temporal
placement. Boundary carriers preserve how a profile meets cuts, endpoints,
jets, or local continuation interfaces. They are useful because many false
compressions failed by forgetting one of these two types of information.

**Nonclaims.** A phase-blind or boundary-blind summary is not a legal zero
separator unless a theorem proves that the forgotten data cannot affect the
target predicate.

### Target-State And Target-Phase Firewall

**Compact packet statement.**

```math
\text{state reconstruction}
\not\Longrightarrow
\text{target exclusion},
\qquad
\text{phase reconstruction}
\not\Longrightarrow
\text{legal incidence reconstruction}.
\tag{IA-CM.23}
```

**Fuller explanation.** The firewall records a recurring closure failure:
some objects reconstruct a state, phase, or endpoint exactly but do not decide
whether the reconstructed object is a legal full-$D$ zero. This is why many
compression, endpoint, and Borel-Hall style structures remain useful but not
closing.

**Nonclaims.** A firewall is not a negative theorem against all refinements.
It only blocks the named inference at the stated information level.

## Sheet, Gluing, And Cancellation Concepts

### Full-Sheet Cancellation

**Compact packet statement.**

```math
D\mid S_{+}^{\mathrm{sh}}(F)
\quad\text{or equivalently in context}\quad
S_{+}^{\mathrm{sh}}(F)=mD
\tag{IA-CM.24}
```

**Fuller explanation.** Full-sheet cancellation means that a sheet-typed
positive-mass object cancels at the full determinant scale, not merely after
projection to the reduced row. It is the sheet version of exact neutral
positive mass.

**Nonclaims.** Reduced-row cancellation is not full-sheet cancellation. A
packet should name which determinant is used: $D_{\mathrm{red}}$,
$D_{\mathrm{cof}}$, or $D$.

### Legal Gluing

**Compact packet statement.**

```math
L^{[0]},\ldots,L^{[d-1]}
\text{ legally glue}
\Longleftrightarrow
\text{the reduced blocks satisfy the stated endpoint, sheet, and cyclic
compatibility equations.}
\tag{IA-CM.25}
```

**Fuller explanation.** Legal gluing asks whether reduced or local pieces
assemble into a full legal profile, preserving endpoints, sheet labels,
cyclic order, and determinant-scale target data. It is the step that prevents
local exactness from being mistaken for a global legal cycle.

**Nonclaims.** Exact reduced blocks, exact local carries, or exact Hall
objects do not automatically glue. The compatibility equations must be
present.

### Cofactor Closure

**Compact packet statement.**

```math
D_{\mathrm{red}}\mid\rho
\quad\text{plus}\quad
D_{\mathrm{cof}}\mid \rho/D_{\mathrm{red}}
\Longleftrightarrow
D\mid\rho
\quad\text{only when the quotient is integrally typed.}
\tag{IA-CM.26}
```

**Fuller explanation.** Cofactor closure is the missing step from reduced
determinant vanishing to full determinant vanishing. In transfer language it
often appears as a periodic mixed-radix carry, sheet compatibility condition,
or outer cofactor divisibility.

**Nonclaims.** A reduced zero is not a full zero. A cofactor condition written
without the quotient type or sheet compatibility is underdefined.

## Closed Or Paused Route Concepts

### Borel-Hall Standard Closure

**Compact packet statement.**

```math
\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}),
\operatorname{PasRep}_{a,b},
\operatorname{CarObj}_w,
\operatorname{PhCar}^{\mathrm{clr}}_t(w)
\text{ are exact structural lifts, but no canonical legal incidence map is
proved.}
\tag{IA-CM.27}
```

**Fuller explanation.** The Borel-Hall layer supplies exact categorical and
rank-complete presentations of carry and phase data. Its current stopping
boundary is the absence of a canonical map from the categorical structure to
legal incidence or zero exclusion.

**Nonclaims.** The BHC layer is not discarded mathematics. It is a retained
exact structure whose active closure route is paused because exact structure
has not become a legal target separator.

### Target-Blind Translation

**Compact packet statement.**

```math
\text{translation preserves declared algebraic statistics}
\not\Longrightarrow
\text{translation preserves the full zero label }D\mid\rho.
\tag{IA-CM.28}
```

**Fuller explanation.** Several older routes found powerful translations,
Fourier summaries, collision counts, or compression maps that preserve broad
language statistics. They failed as closures when the distinguished target
label was not preserved or reconstructed.

**Nonclaims.** Target blindness does not make a translation useless. It marks
that the translation can support structure, diagnostics, or necessary
conditions but cannot alone close the IA target.

### Compression Firewall

**Compact packet statement.**

```math
\#\mathcal K(\mathcal L_{u,z})\ll\#\mathcal L_{u,z}
\quad\text{or}\quad
\mathcal K\text{ reconstructive}
\not\Longrightarrow
\mathcal Z_{u,z}=\varnothing.
\tag{IA-CM.29}
```

**Fuller explanation.** Compression routes reduce the legal language to a
smaller or more structured object. The recurring hard edge is that small
image size, exact reconstruction, or low-rank description does not decide the
distinguished zero target unless the carrier is target-aware.

**Nonclaims.** This does not prohibit a future target-aware compression. It
only records why older phase-blind, norm-only, orbit-count, and scalar
compression routes did not close.

### Sparse/Fourier Obstruction Route

**Compact packet statement.**

```math
\mu_\chi,\ \widehat\mu_\chi,\ Z_\chi
\text{ encode declared obstruction pushforwards, but no developed
sparse/Fourier route currently proves }\mathcal Z_{u,z}=\varnothing.
\tag{IA-CM.30}
```

**Fuller explanation.** Sparse zero-avoidance and Fourier methods remain a
source of exact transforms, spectra, and failed-route boundaries. Their
current role is historical and diagnostic unless a future result adds a
target-aware separator.

**Nonclaims.** Absence of a closing Fourier theorem is not evidence that the
Fourier data are false. It only fixes the disposition of this route in state
packets.

## Packet-Use Rule

When a state packet cites a compact concept statement, it should preserve four
items:

```math
\text{concept}
\quad+\quad
\text{typed symbols}
\quad+\quad
\text{status}
\quad+\quad
\text{nonclaim boundary}.
\tag{IA-CM.31}
```

For closed or paused workspaces, the preferred packet form is a single compact
mathematical sentence plus one clarifying sentence. Example:

```math
\text{BHC: exact }(\operatorname{CarObj}_w,\operatorname{PhCar}^{\mathrm{clr}})
\text{ lifts exist, but no canonical legal incidence map }
\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})\to\mathcal L_{u,z}
\text{ is proved.}
\tag{IA-CM.32}
```

The prose sentence then says what the route can still be used for and what it
cannot be used to infer.

## Supplemental Support Concepts

### Legal Mask-Chain Zero Fiber

**Compact packet statement.**

```math
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
=
\left[
2^H\mathbf1-\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
\right]\in\operatorname{coker}\mathsf A,
\tag{IA-CM.33}
```

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0
\Longleftrightarrow
\mathbf q^{[H]}=0
\Longleftrightarrow
L\text{ is positive integer-admissible}.
\tag{IA-CM.34}
```

**Fuller explanation.** A legal mask chain is the nested superlevel encoding
of a legal bridge. The mask-chain obstruction is the same full-$D$ target
fiber written in tower coordinates. It supports canonical reconstruction of
residuals, shadows, errors, and carry data from the mask chain.

**Nonclaims.** Mask-chain reconstruction does not exclude the zero fiber.
SSR capacity barriers rule out specified one-event-per-level charging
architectures, not every possible space-scale argument.

### Actual-Orbit First Hit

**Compact packet statement.**

```math
N=\lceil K\lambda_3\rceil,
\qquad
D_K=2^N-3^K,
\qquad
x_{\max}^{\mathrm{FH}}(w)
=
\frac{\rho(w)-2^N\operatorname{Lift}_K(w)}{D_K},
\tag{IA-CM.35}
```

```math
e_q=\operatorname{Lift}_K(w)+qD_K,
\qquad
x_q=x_{\max}^{\mathrm{FH}}(w)-q2^N.
\tag{IA-CM.36}
```

**Fuller explanation.** A coefficient first hit is the first positive
shortcut prefix whose row excess becomes positive. Actual-orbit first-hit
theorems constrain a supplied positive cycle by a local-minimum root, exact
lift lattice, mechanical budget, excursion equations, and verified-basin
denominator floor.

**Nonclaims.** A first-hit lattice or packing bound is a constraint on a
supplied actual orbit or first-hit cylinder. It is not a proof that the full
legal zero fiber is empty unless every possible zero is forced into an
excluded first-hit cylinder or incompatible actual-orbit skeleton.
