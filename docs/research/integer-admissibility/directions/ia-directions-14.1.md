# Integer Admissibility Directions 14.1 — Absolute-Phase Hard Edge

Date: 2026-08-26

Status: frozen theorem-delta IA strategy; superseded on 2026-08-26 by the
paired closure--intractability Direction 14.2

Active successor:
[`IA Direction 14.2`](./ia-directions-14.2.md)

Frozen predecessor:
[`IA Direction 14`](./ia-directions-14.md)

Frozen compute predecessor:
[`IA14-CDIR-05`](../compute-directions/IA14-CDIR-05.md); HC-0 completed, and
no later phase opened

Theorem basis:
[`RWZ-R1`, `RWZ-R20`, `RWZ-R24`, and `RWZ-R29`--`RWZ-R30`](../root-word-zero-exclusion/root-word-zero-exclusion-results.md),
[`XRS-R20`--`XRS-R24`](../cross-row-structure/cross-row-structure-results.md),
[`EIS-R26`--`EIS-R34`](../endpoint-image-tractability/endpoint-image-results.md),
[`SDP-R18l`](../signed-descent-polygon/signed-descent-polygon-results.md),
and
[`BHC-R11`--`BHC-R13`](../borel-hall-categorification/borel-hall-results.md).

Maintained heuristic boundary:
[`IA structural principles and heuristics`](../ia-structural-heuristics.md)

## 1. Theorem-Delta Boundary

Direction 14 correctly located the hard corner at

```math
\boxed{
\text{full determinant}
\times
\text{distinguished target}
\times
\text{cyclic legality}
\times
\text{cycle-forced large/growing support}
\times
\text{correlated integral state genealogy}.}
\tag{IA-14.1.1}
```

The exact local theory then resolved its proposed cut/state middle layer:

1. `XRS-R22` proves that canonical physical cuts factor by prefix weight;
   legal-continuation complexity is zero, and the full endpoint count is an
   exact anchor--suffix convolution.
2. `XRS-R23` proves that exact endpoint or displacement states reconstruct
   every block once length and weight are retained. Exact multiseam state is
   therefore information-complete, not a smaller obstruction.
3. `XRS-R24` proves that every physical cut gives the same endpoint-count
   function. Scalar recutting is tautological; target-zero complexity is empty
   on zero-free rows; and phase-blind summaries cannot determine the labeled
   zero correlation.

Thus the architecture in (IA-14.1.1) is retained, but Direction 14's cut
typing, exact multiseam, and generic joint-complexity debts are discharged or
closed. The active edge is now an independently derived theorem controlling
the absolute phase of the actual canonical factors, or a genuinely lossy
closure bridge that does not reconstruct the word.

This decimal epoch records a theorem-driven replacement within the same
hard-edge architecture. An integer successor is reserved for a later change
of architecture.

## 2. Common Context And Exact Projector

Assume

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{IA-14.1.2}
```

Let $\mathcal L_{u,z}$ be the canonical legal-profile language,
$\operatorname{CanWord}_{u,z}:=\{w(L):L\in\mathcal L_{u,z}\}$, and write
$[a]_D$ for the residue of $a$ modulo $D$. For a finite binary word $W$,
put

```math
\rho(W):=\sum_{\substack{0\le i<|W|\\W_i=1}}
2^i3^{|W[i+1:|W|]|_1},
\qquad
N_{\mathrm{can},D}(\zeta)
:=\#\{W\in\operatorname{CanWord}_{u,z}:
[\rho(W)]_D=\zeta\},
\qquad
\operatorname{Hit}_{u,z}(D):=N_{\mathrm{can},D}(0),
\qquad
N_{\rho,D}^{\mathrm{root}}(0)
:=\#\{w\in\{0,1\}^n:|w|_1=u,\ [\rho(w)]_D=0\}.
\tag{IA-14.1.3}
```

The exact rooted projector is

```math
\boxed{
N_{\rho,D}^{\mathrm{root}}(0)
=n\operatorname{Hit}_{u,z}(D)
=nN_{\mathrm{can},D}(0).}
\tag{IA-14.1.4}
```

Hence

```math
\boxed{
N_{\rho,D}^{\mathrm{root}}(0)<n
\iff N_{\mathrm{can},D}(0)=0}
\tag{IA-14.1.O1}
```

is exact row exclusion. The strict inequality has no intermediate positive
integer regime to estimate: it is the emptiness statement itself.

## 3. Canonical Cut Theorem And Absolute Phase

Put

```math
m_t:=\left\lfloor\frac{tn}{u}\right\rfloor
\qquad(0\le t<u).
\tag{IA-14.1.5}
```

For a physical cut $1\le j<n$ and prefix weight $1\le r\le u$, let
$\mathcal P_{j,r}^{\mathrm{can}}$ be the length-$j$, weight-$r$ prefixes
whose global one-positions $0=p_0<\cdots<p_{r-1}$ satisfy $p_t\le m_t$, and let
$\mathcal S_{j,r}^{\mathrm{can}}$ be the complementary length-$(n-j)$,
weight-$(u-r)$ suffixes whose relative one-positions $q_s$ satisfy
$j+q_s\le m_{r+s}$. Then

```math
\operatorname{CanWord}_{u,z}
=\bigsqcup_{r=1}^{u}
\mathcal P_{j,r}^{\mathrm{can}}
\mathcal S_{j,r}^{\mathrm{can}}.
\tag{IA-14.1.6}
```

For $P\in\mathcal P_{j,r}^{\mathrm{can}}$ and
$V\in\mathcal S_{j,r}^{\mathrm{can}}$, define

```math
\alpha_{j,r}(P):=[3^{u-r}\rho(P)]_D,\qquad
\beta_j(V):=[2^j\rho(V)]_D,
\tag{IA-14.1.7}
```

and their count arrays

```math
\begin{aligned}
A_{j,r}(a)&:=\#\{P:\alpha_{j,r}(P)=a\},\\
B_{j,r}(b)&:=\#\{V:\beta_j(V)=b\}.
\end{aligned}
\tag{IA-14.1.8}
```

The exact cut correlation is

```math
\operatorname{CutCorr}_j(\zeta)
:=\sum_{r=1}^{u}\sum_{a=0}^{D-1}
A_{j,r}(a)B_{j,r}([\zeta-a]_D)
=N_{\mathrm{can},D}(\zeta),
\tag{IA-14.1.9}
```

independently of $j$. In particular,

```math
\boxed{
N_{\rho,D}^{\mathrm{root}}(0)<n
\iff \operatorname{CutCorr}_j(0)=0
\iff
\forall r,P,V,\quad
[\alpha_{j,r}(P)+\beta_j(V)]_D\ne0.}
\tag{IA-14.1.10}
```

The quantifiers in the last clause range over the canonical prefix and suffix
sets in (IA-14.1.6). This is the unified hard edge: absolute alignment of the
actual canonical anchor and suffix phases at the full determinant.

Separate translation-invariant summaries of $A_{j,r}$ and $B_{j,r}$ do not
determine (IA-14.1.10). They preserve support cardinalities, value
multisets, power sums, entropy, and Fourier magnitudes while ambient
translation can change whether the zero correlation vanishes. Any admitted
theorem must therefore retain or independently control the labeled phase.

## 4. Admission Firewalls

Before a new metric, state, quotient, or computation enters the active
program, it must pass all applicable tests:

1. **Nonemptiness:** the measured relation must not vanish merely because the
   tested rows are already zero-free.
2. **Non-tautology:** it must not only reevaluate
   $N_{\mathrm{can},D}(0)$ at another cut or in another exact notation.
3. **Proper loss:** a proposed state reduction must identify distinct legal
   words or states; exact displacement data fail this test by `XRS-R23`.
4. **Absolute phase:** a factorwise invariant must retain or recover the
   labeled anchor--suffix alignment, not only translation or magnitude data.
5. **Closure:** the claim must imply (IA-14.1.O1), force a contradiction or
   proper descent from an aligned pair, or prove incompleteness of a precisely
   bounded method class.
6. **Independent input:** an alleged girth, correlation, or support theorem
   must use structure beyond direct re-expansion of $\rho(W)=xD$.

These are proof-route admission conditions, not claims that no future
compression or invariant can work.

## 5. P0 Hard-Edge Routes

### 5.1 Absolute-phase canonical correlation

The primary target is an independently derived theorem for the actual arrays
in (IA-14.1.8), on an infinite or exactly delimited cycle-facing family, that
implies at least one of

```math
\begin{cases}
\operatorname{supp}A_{j,r}\cap
(-\operatorname{supp}B_{j,r})=\varnothing
&\text{for every }r,\\
\operatorname{CutCorr}_j(0)<1,\\
\text{an aligned pair forces a contradiction},\\
\text{an aligned pair forces a proper positive legal descent}.
\end{cases}
\tag{IA-14.1.O2}
```

Because $\operatorname{CutCorr}_j(0)\in\mathbb Z_{\ge0}$, the second line is
already exact exclusion. Cross-cut information is relevant only if it
controls internal phase relations not contained in the invariant scalar
$\operatorname{CutCorr}_j(0)$.

The equivalent Fourier target is the impossibility of

```math
\sum_{r=1}^{u}\sum_{k=1}^{D-1}
\widehat A_{j,r}(k)\widehat B_{j,r}(k)
=-|\operatorname{CanWord}_{u,z}|,
\tag{IA-14.1.O3}
```

where the hats denote Fourier transforms on $\mathbb Z/D\mathbb Z$. Magnitude
bounds become relevant only if they retain enough phase to rule out this exact
cancellation.

### 5.2 Affine positive girth or target-anchored inverse theorem

For

```math
T_0(x):=\frac{x}{2},\qquad
T_1(x):=\frac{3x+1}{2}
\quad\text{on }\mathbb Z/D\mathbb Z,
\qquad
T_W:=T_{w_{n-1}}\circ\cdots\circ T_{w_0}
\quad(W=w_0\cdots w_{n-1}),
\tag{IA-14.1.11}
```

an independent affine-semigroup theorem may instead exclude a length-$n$,
weight-$u$ identity return in the canonical legal language. A useful inverse
theorem must force an already impossible structural certificate, quantitative
bound, or descent; merely recovering the parity word from an exact integral
orbit is `XRS-R23` and supplies no reduction.

### 5.3 Closure-sufficient lossy quotient or descent

A genuinely lossy map $Q$ remains admissible if it comes with a theorem of
the form

```math
D\mid\rho(W)
\Longrightarrow
Q(W)\in\mathcal Z_Q
\Longrightarrow
\text{contradiction or proper positive legal descent},
\tag{IA-14.1.O4}
```

where $Q$ is strictly coarser than the exact word or state and
$\mathcal Z_Q$ is defined independently of known zero-free finite data.
Finite collisions alone do not establish this bridge.

## 6. Secondary And Terminal Routes

### 6.1 Aggregate-budgeted method-class incompleteness

The Direction-14 method-class program remains valid only after fixing a total
budget for transcript bits, observations, aggregate modulus information,
window coverage, relation rank, adaptive rounds, root access, nonlinear
composition, and target access. A theorem must prove indistinguishability is
closed under every permitted composition. Failure of one coordinate or one
summary is not a method-class lower bound.

### 6.2 Support, height, and row scale

The cycle-facing support floor and height/plateau bounds may condition an
absolute-phase or lossy-closure theorem. They are not independent substitutes
for the distinguished target. Higher-row computation reopens only after a
target-sensitive statistic has a proved nonvacuous implication and a scalable
exact representation.

### 6.3 Positive legal realization

Re-enter the terminal positive ladder only from a coordinate-correct source:

```math
\mathbb Z\text{-span}
\longrightarrow
\mathbb Z_{\ge0}\text{-lift}
\longrightarrow
0/1\text{ incidence}
\longrightarrow
\text{filter/ideal closure}
\longrightarrow
\text{containment and decoding}.
\tag{IA-14.1.12}
```

Only after decoded containment is supplied do `RWZ-R29`--`RWZ-R30` apply.
BHC remains on hold: `BHC-R11`--`BHC-R13` give a split, rank-complete standard
lift but no canonical legal incidence or geometric correspondence.

## 7. Active Debts And Order

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| IA-14.1/D1 | P0 | Absolute-phase canonical correlation | Prove one implication in (IA-14.1.O2), or rule out the cancellation (IA-14.1.O3), on an infinite or exactly delimited cycle-facing family by input independent of the endpoint identity. |
| IA-14.1/D2 | P0 | Closure-sufficient lossy quotient or descent | Define a proper quotient $Q$ and prove the complete implication (IA-14.1.O4), including positivity and legality for any descent. |
| IA-14.1/D3 | P0/P1 | Affine positive girth or target-anchored inverse theorem | Exclude canonical length-$n$, weight-$u$ identity returns, or force a previously excluded certificate, without merely reconstructing the word or reevaluating $\rho(W)$. |
| IA-14.1/D4 | P1 | Aggregate-budgeted method class | Fix the complete aggregate budget and permitted composition, then prove target nonidentifiability is composition-stable within it. |
| IA-14.1/D5 | P1 held | Support--height and row-scale conditioning | Reopen only after `D1`, `D2`, or `D3` supplies a target-sensitive carrier with a proved closure implication. |
| IA-14.1/D6 | P1 terminal | Positive legal producer | Supply every layer of (IA-14.1.12), then meet or contradict the RWZ contact/rank system. |
| IA-14.1/D7 | Separate | Signed and noncoprime transfer | Transfer a hard-edge theorem only through an explicit sign- or sheet-correct interface. |
| IA-14.1/D8 | Compute gate | Nonvacuous target-sensitive predicate | State a scalable exact predicate, its independent theory implication, preserved witnesses, and stopping rule before any new companion or run is proposed. |

Work order:

1. pursue `D1` and `D3` as independent formulations of the absolute-phase
   hard edge;
2. pursue `D2` only for a demonstrably proper quotient or positive descent;
3. develop `D4` in parallel as a rigorously bounded tractability theorem;
4. reactivate support/scale or computation only through `D5`/`D8`; and
5. retain `D6` and `D7` as terminal or separately typed interfaces.

## 8. Computation Boundary

There is no active compute companion. `IA14-CDIR-05/HC-0` remains the exact
finite reference audit; `XRS-R22` analytically resolves HC-1's canonical cut
typing and factorization, `XRS-R23` closes exact-state HC-3 as reconstructive,
and `XRS-R24` makes scalar recutting and target-zero complexity empty or
tautological. The remaining HC phases do not transfer automatically.

A future companion, if opened after `IA-14.1/D8`, is
`IA14.1-CDIR-06`. It must target an independently defined absolute-phase,
lossy-closure, inverse-theorem, or method-class obligation. Broad zero
censuses, phase-blind summary scans, exact-state compression searches, and
higher-row expansion without such an implication remain outside scope.

## 9. Closed, Superseded, Or Held Direction-14 Debts

| Direction-14 item | Direction-14.1 disposition |
|---|---|
| `IA-14/D1` direct projector | Exact target retained; its inequality is exactly emptiness, so only an independent exclusion mechanism survives. |
| `IA-14/D2` canonical cut typing | Discharged by `XRS-R22`: $\tau_j(P)=|P|_1$ and the legal language factors as a Cartesian product at each type. |
| `IA-14/D3` exact multiseam state | Closed as a compression route by `XRS-R23`: exact signed endpoint states reconstruct each block. |
| `IA-14/D4` joint complexity | Developed formulation resolved by `XRS-R22` and `XRS-R24`: language complexity is zero, anchor/joint complexity coincide, and target-zero complexity can be vacuous. |
| `IA-14/D5` support--height band | Held as conditioning input; it has no independent target implication. |
| `IA-14/D6` budgeted method class | Retained as `IA-14.1/D4`. |
| `IA-14/D7` positive realization | Retained as terminal `IA-14.1/D6`. |
| `IA-14/D8` compute gate | Replaced by the stronger nonvacuity, phase, proper-loss, and closure gate `IA-14.1/D8`. |
| `IA-14/D9` signed/noncoprime transfer | Retained separately as `IA-14.1/D7`. |

State Packet 13.4 remains byte-unchanged. The new exact theorem layer is
recorded in the separate
[`post-13.4 theory register`](../state-packets/ia-state-delta-13.4.md).
