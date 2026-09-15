# Target-Fiber Testing Directions 02 — Absolute-Phase Hole Landing

Date: 2026-09-04

Status: active local experimental strategy; `HL-0`, exact depth-two and
depth-three `HL-1`, target survival through depth six, and fixed-pivot
compression complete with dispositions `HL-0N`, `HL-1D2F`, `HL-1QT`,
`HL-1SS`, and `HL-1PB`; no infinite-row or positive-cycle exclusion claimed

## 1. Central Question

For a positive coprime row, distinguish the exact endpoint holes into

```math
\mathcal H
=\mathcal H_{\mathrm{root}}
\sqcup\mathcal H_{\mathrm{res}},
\tag{TFT-02.1}
```

where `TFT-R6` rejects the first family at depth zero and
$\mathcal H_{\mathrm{res}}$ consists of unattained phases still lying inside
the root mass hull. The active question is whether legal, absolute-phase
case splits expose a family containing zero while retaining multiple legal
bridges, or whether zero survives until the transcript effectively
reconstructs the bridge or endpoint.

This combines row closure and method pressure. A family certificate need not
be unique to zero to close a fixed row. Conversely, a large family of
nonzero holes does not help unless its certificate includes canonical zero
or a proved legal transformation forces a hypothetical zero into it.

## 2. Exact Imports And New Connector

1. `TFT-R1` gives the exact legal interval and mass hull of every accumulated
   cell transcript.
2. `TFT-R2` gives the sound absolute-phase mass-miss certificate.
3. `TFT-R3`--`TFT-R5` identify full reconstruction, the exact maximin game,
   and the incident-edge necessary condition.
4. `TFT-R6` gives the complete depth-zero target family.
5. `TFT-R7` gives the internal family exposed by one cell $g$ when
   $W_{u,z}<D$:

   ```math
   \mathcal G_g
   =\{t:W_{u,z}-S_+(P_{\ge g})<t<S_+(P_{\le g})\},
   \tag{TFT-02.2}
   ```

   with exact size

   ```math
   |\mathcal G_g|
   =\max\{0,s_+(g)-S_+(P_{\parallel g})-1\}.
   \tag{TFT-02.3}
   ```

6. `TFT-R8` identifies the universal top-cell gap and proves that its
   positive query leaf is the singleton full ideal.
7. `TFT-R9` gives the exact bounded-depth family recurrence at every retained
   bridge floor $q$; its depth-unbounded union is equivalent to the `TFT-R4`
   game threshold.

8. `TFT-R10` identifies every root-allowed endpoint hole with an absent
   positive mass of an upper filter. It supplies the full-ideal deficit
   coordinate

   ```math
   r_D(a):=W_{u,z}-t_D(a),
   \tag{TFT-02.4}
   ```

   in which the observed short certificates form terminal bands while the
   selected zero deficit is macroscopic.

9. `TFT-R11` conjugates every ideal-interval query state to an
   upper-filter interval and proves that the full `TFT-R9` recurrence is
   reflected exactly by $t\mapsto W_{u,z}-t$. The deficit frontier is
   therefore an exact game coordinate, not a descriptive rescaling.

10. `TFT-R12` gives the exact two-slack condition for a statewise separator
    and its adversarial dual. It permits a target-specific depth lower-bound
    audit without enumerating the full target family.

11. `TFT-R13` characterizes a fixed legal-pivot adversary by two exact
    boundary-union maxima. It compresses a depth-$h$ adversary to one ideal,
    while proving that no absent target can retain such a pivot once $h$
    covers both boundary antichains.

12. `EIS-R35b` forbids translation-blind zero identification;
   `EIS-R35c` shows that the complete anchored edge-difference field
   reconstructs the endpoint map; and `EIS-R35e` shows why an empty nonzero
   fiber cannot serve as a second zero ideal.

## 3. Adversarial Design

The expected hard outcome is that many residual holes receive short proper
certificates while canonical zero avoids them, or that zero is captured only
after the retained legal interval becomes singleton or nearly singleton.
Every phase therefore measures all missing targets and matched controls, not
only zero, and preserves:

- the complete certified target family;
- the least zero-surviving transcript or overlap core;
- exact leaf bridge and endpoint populations;
- the first reconstructive transcript, if any;
- target-phase dependence and translation ablations; and
- a rigorous lower/upper bound when optimization is incomplete.

A statistic that is empty, target-blind, or endpoint-reconstructive is a
named method disposition. Higher $n$ is not a successor unless a symbolic
quantity has first been identified that can be transported across rows.

## 4. Node `HL-0` — One-Cell Family Frontier

On every available complete row with $W_{u,z}<D$, compute the exact residual
mass gaps, every `TFT-R7` cell gap, their union, leaf populations, and their
coverage of the residual holes. The prime row $(22,13,9)$ is the primary
zero-facing row because zero is root-allowed but absent. The larger prime row
$(27,14,13)$ supplies scale comparison, although its zero is already
root-excluded.

Use zero, the previously fixed matched missing control, and occupied controls
where available. Endpoint occupancy selects controls and audits soundness; it
does not enter the certificate.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `HL-0Z` | Some cell gap contains zero and both query leaves retain at least two legal bridges | Cell, exact dominance identity, gap family, leaf populations, matched controls | Exact local one-query zero exclusion; `HL-0T` symbolic row-family transport |
| `HL-0R` | Zero is captured only by a query with a singleton leaf | Least query, singleton decoder, all proper failures | One-query properness boundary; `HL-1` from the preserved zero overlap core |
| `HL-0G` | Zero is not captured, but a proper one-cell gap captures at least one residual nonzero hole | Complete one-cell family, best zero miss distance, matched target witnesses | `HL-1`, adversarial bounded-depth zero search |
| `HL-0N` | No proper internal one-cell family occurs on the primary row | For every cell, either $s_+(g)\le S_+(P_{\parallel g})+1$ or the firing gap has a singleton leaf; preserve every exception and closest equality | Exact one-query family boundary; `HL-1` only from this overlap certificate |
| `HL-0A` | Input, phase, mass, poset, gap, population, soundness, or replay audit fails | First failure witness | Correct the model; no successor compute |

### Node `HL-0T` — Symbolic Transport

If `HL-0Z` occurs, derive a symbolic condition on $(u,z,g)$ implying both
the cell-dominance inequality and zero-phase placement inside
$\mathcal G_g$. Its branches are: an infinite prime-window family; a finite
or factor-rich family only; failure of phase placement despite dominance; or
equivalence to exact endpoint evaluation. Preserve the exact failed
inequality in every nonclosing branch.

## 5. Node `HL-1` — Bounded-Depth Adversarial Frontier

On the primary zero-facing row, evaluate target-conditioned cell-query trees
from the `HL-0` survivor. Increase depth only through a preregistered bound or
a rigorous branch-and-bound recurrence. At each leaf retain the full legal
interval, endpoint-image size, mass width, and target phase.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `HL-1Z` | A complete zero-rejecting tree has minimum leaf population at least two | Exact policy, all adversarial replies, leaf distributions, controls | Local proper zero exclusion; symbolic policy transport |
| `HL-1G` | Zero and matched missing controls have the same optimal proper frontier | Paired policies or policy isomorphism, exact ambiguity profiles | Certificate is generic but still closes the fixed row; test only a symbolic shared family |
| `HL-1R` | Exact game value for zero is one | Earliest unavoidable singleton, decoder, adversarial reply policy | Terminal reconstruction boundary for the mass-interval/cell-query class |
| `HL-1X` | Resource ceiling leaves a nontrivial value interval | Certified controller lower bound, adversary upper bound, unresolved states, memoized cores | Theory compression of the exact recurrence; no blind depth increase |
| `HL-1A` | Soundness, laminarity, transcript, or replay audit fails | First failure witness | Correct the model |

The expected worst branch is `HL-1R` or `HL-1X`; a large state graph is not
itself a complexity theorem. A terminal method boundary requires an exact
adversarial policy or a proved closed recurrence class.

### Depth-Two Disposition And Node `HL-1Q`

On $(n,u,z)=(22,13,9)$ the exact depth-two audit found

```math
|\mathcal C_2^{(2)}(\varnothing,P)|=2046,
\qquad
0,D-228\notin\mathcal C_1^{(2)}(\varnothing,P),
\tag{TFT-02.5}
```

so the local disposition is `HL-1D2F`. In the `TFT-R10` coordinate its
proper family is

```math
\{r:1025\le r\le3071\}\setminus\{2560\},
\tag{TFT-02.6}
```

whereas $r_D(0)=1{,}553{,}453$. Node `HL-1Q` asks whether the exact family
frontier expands beyond this terminal upper-filter layer before properness
collapses or the state recurrence becomes irreducible.

For a root target family, write

```math
\widehat{\mathcal C}_q^{(h)}
:=\{r_D(a):a\in\mathcal C_q^{(h)}(\varnothing,P),\ t_D(a)\le W_{u,z}\}.
```

The exact depth-three disposition is `HL-1QT`. The proper family grows by
only $510$ phases and, in deficit coordinates, is

```math
\begin{aligned}
\widehat{\mathcal C}_2^{(3)}
={}&[1025,2559]\cup[2561,3071]\\
&\cup[4609,4863]\cup[6913,7167].
\end{aligned}
\tag{TFT-02.7}
```

Its maximum deficit is $7167$, while neither zero nor the matched missing
control belongs even to $\mathcal C_1^{(3)}$. The only root labels that add
new proper phases are $68,69,73,77$. This preserves a precise theory debt:
explain or bound terminal-frontier growth in the complemented `TFT-R11`
recurrence before considering depth four.

### Node `HL-1S` — Target-Specific Adversarial Survival

Use the `TFT-R12` recurrence on zero and the matched missing control through
a fixed preregistered depth, stopping at the first $q=1$ certificate or the
resource ceiling. This is not a full depth-four family extension: it asks
whether an explicit adversary can keep each prescribed macroscopic deficit
inside a legal filter-mass hull against every controller query.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `HL-1SZ` | Zero first becomes $q=2$ certifiable | Least depth, controller policy, exact leaf populations | Local proper zero exclusion; symbolic transport debt |
| `HL-1SR` | Zero first becomes $q=1$ but not $q=2$ certifiable | Least depth, controller policy, forced singleton leaf | Exact local reconstruction boundary |
| `HL-1SG` | The matched missing control fires while zero survives | Least control depth and policy, zero adversary state | Absolute-phase target divergence; seek its arithmetic law |
| `HL-1SS` | Both missing targets survive the declared depth | Exact lower bound and adversary-choice DAGs | Compress the common survivor; no automatic depth increase |
| `HL-1SX` | Exact resource ceiling is reached | Completed lower depths, partial DAG, unresolved states | State-quotient theory on the preserved partial recurrence |
| `HL-1SA` | Any recurrence, slack, containment, control, or replay audit fails | First failure witness | Correct the model |

The exact `HL-1S` disposition is `HL-1SS`. On $(22,13,9)$ both zero and the
matched missing target $D-228$ survive every depth through six even at
$q=1$. Therefore neither has any mass-miss cell-query rejection tree of
depth at most six, whether proper or reconstructive. The paired exact audit
required $3{,}438{,}715$ memoized target states. Its deterministic root
response masks are legal ideals, but their uniqueness is unaudited; they are
candidate pivot states rather than established canonical structure.

### Fixed-Pivot Disposition `HL-1PB`

The exact `TFT-R13` audit found six fixed pivots for zero and 36 for the
matched hole through depth six. Zero's pivots have lower boundary rank at
most one and complementary boundary rank seven or eight. Every matched-hole
pivot has boundary ranks seven and six and therefore fails exactly at depth
seven. The large `HL-1SS` state count is consequently not a depth-six
complexity lower bound: a compact legal certificate exists for both targets.

The preserved distinction is quantitative, not zero-selective. The next
theory question is whether the forced failure of every fixed pivot near
boundary rank can be replaced by a bounded moving-pivot quotient, or whether
that transition necessarily reconstructs an attained mass. No depth-seven
enumeration is authorized by this disposition.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `HL-1QZ` | A bounded-depth proper family contains zero | Least-depth policy, all leaf populations, deficit intervals, controls | Local zero exclusion; symbolic policy transport |
| `HL-1QR` | Zero enters the $q=1$ family but not the proper $q=2$ family | Least reconstructive policy and its singleton leaf | Exact bounded-depth reconstruction pressure; analyze the forced singleton path |
| `HL-1QG` | A matched missing control enters the proper family while zero does not | Control policy, zero avoidance state, deficit separation | Test whether the distinction has a symbolic absolute-phase law |
| `HL-1QT` | The next exact family grows but remains strictly below the zero deficit in $r$-space | Exact frontier, contributing policies, missing upper-filter masses | Prove or falsify a terminal-layer recurrence before any further depth |
| `HL-1QM` | The family reaches or crosses the zero-deficit scale without containing zero | Nearest intervals, avoidance gap, matched targets, policies | Target-specific recurrence analysis; no larger descriptive atlas |
| `HL-1QN` | The proper family does not grow, or the deficit statistic is non-firing | Equality certificate or empty increment and surviving zero state | Method stagnation at the declared depth; theory analysis of the survivor |
| `HL-1QX` | Exact evaluation reaches its resource ceiling | Certified partial family, unresolved states, bounds, checkpoint | Symbolic quotient of the preserved state graph |
| `HL-1QA` | Any recurrence, population, phase, soundness, or replay audit fails | First failure witness | Correct the model |

## 6. Conditional Node `HL-2` — Legal Hole-Landing Transformation

Open this node only after a predeclared transformation class $\mathfrak T$
has a proved endpoint update law and preserves the legal canonical domain.
The desired implication is

```math
E_D(I)=0
\Longrightarrow
E_D(T(I))\in\mathcal H_{\mathrm{cert}}
\qquad(T\in\mathfrak T),
\tag{TFT-02.8}
```

where $\mathcal H_{\mathrm{cert}}$ is a root, one-cell, or bounded-depth
family certified independently of occupancy.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `HL-2Z` | Every hypothetical zero admits a legal transform landing in a certified hole | Transformation theorem, landing family, legality proof | Zero exclusion in the proved row family |
| `HL-2G` | The implication works equally for matched target translates but remains absolute-phase sound | Common transform and family | Generic exclusion mechanism; retain only its actual row scope |
| `HL-2X` | An adversarial zero-compatible state avoids every certified landing zone | Least avoidance witness, surviving free mode, exact failed inequality | Method boundary for $\mathfrak T$; change transformation class |
| `HL-2R` | Selecting $T$ requires the complete endpoint, bridge, or target answer | Earliest decoder and pre-reconstruction aliases | Reconstruction boundary |
| `HL-2A` | Legality or endpoint transport fails | First counterexample | Reject the transformation class |

## 7. Infinite-Row Gate

Finite rows are discovery and exact local-closure domains. Any promoted
all-row statement must retain simultaneously

```math
D\text{ prime or factor-poor},\quad
D=2^n-3^u>0,\quad
\text{the Archimedean cycle window},\quad
\text{canonical legality},\quad
\text{absolute zero phase}.
\tag{TFT-02.9}
```

A finite onset or stable frequency is insufficient. The successor must be a
symbolic dominance, phase-placement, recurrence, or legal-transport theorem
whose hypotheses can be checked on an infinite adversarial row family.

## 8. Active Order

1. Preserve the complete `HL-0N` and `HL-1D2F` certificates.
2. Preserve the exact `HL-1QT` depth-three family and its contributing
   root policies; do not enlarge the row panel or run depth four.
3. Preserve the exact `HL-1SS` paired adversary DAGs and depth lower bound.
4. Preserve the exact `HL-1PB` fixed-pivot certificates. Analyze the
   rank-seven/rank-eight failure boundary and specify a bounded moving-pivot
   quotient before any depth-seven enumeration.
5. Prefer an exact local closure or exact method boundary over a larger
   descriptive atlas.
6. Open `HL-2` only after its legal update law exists on paper.

Every concrete run requires a local preregistration, detached streaming
execution, matched controls, replay audits, and explicit authorization.
