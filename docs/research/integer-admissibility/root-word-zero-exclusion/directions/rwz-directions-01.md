# RWZ Directions 01 — Affine Positive Girth And Conditioned Root Language

Date: 2026-08-19

Status: active local direction under IA Direction 12; accepted 2026-08-19;
not a proof claim and not a new IA epoch

Governing IA epoch:
[`IA Direction 12`](../../directions/ia-directions-12.md)

Verified theorem layer:
[`RWZ-R1`--`RWZ-R9`](../root-word-zero-exclusion-results.md)

Intake and correction boundary:
[`RWZ return audit`](../RWZ-return-audit.md)

Truncated-filter repair:
[`RWZ filter-repair audit`](../RWZ-filter-repair-audit.md)

This workspace uses `directions/` as the canonical home of its sequential
direction files. It has no separate pointer file.

## 1. Strategic Placement

RWZ does not yet create a new IA epoch. The parent objective remains the
Direction-12 exclusion of the distinguished full-$D$ zero. What changes is
the strongest local attack: generic endpoint collision geometry is replaced
by two exact zero-facing objects,

```math
\boxed{
\text{fixed-composition affine identity return}
\quad\text{and}\quad
\text{conditioned past-run language}.}
\tag{RWZ-D01.1}
```

The first has direct row-exclusion power. The second supplies a tractable
actual-cycle inverse constraint if the global affine trace remains too hard.
Endpoint Image Tractability supplies the negative boundary: unanchored
collisions are target-blind, raw moments do not control the distinguished
fiber, fixed-$M$ mixing is not uniform toward $D$, shape capacity is not
containment, and ambient rectangle mass is not the mass of a truncated legal
filter.

The resulting local program is deliberately adversarial. Before investing in
large computation or a new IA epoch, it must determine whether the currently
proved legal, loss, coarea, and state-window constraints can already realize
the RWZ-required local language. A surviving adversarial construction is a
diagnosis of the missing theorem, not a positive result.

## 2. Direct Affine Positive-Girth Target

Assume the positive coprime row context

```math
n=u+z,
\qquad0<z<u,
\qquad\gcd(n,u)=1,
\qquad D=2^n-3^u>1.
\tag{RWZ-D01.2}
```

On $\mathbb Z/D\mathbb Z$, let

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2},
```

and let $\operatorname{Perm}_D(T_b)$ be the corresponding permutation
matrix. Put

```math
\mathsf M_D(y)
:=\operatorname{Perm}_D(T_0)
+y\operatorname{Perm}_D(T_1).
\tag{RWZ-D01.3}
```

Define the fixed-composition identity-return count

```math
\operatorname{IdRet}_{n,u}(D)
:=
\#\left\{
w\in\{0,1\}^n:
|w|_1=u,
\ T_w=\operatorname{id}
\text{ on }\mathbb Z/D\mathbb Z
\right\}.
\tag{RWZ-D01.4}
```

`AOP-R7`, `EIS-R14c`, and `RWZ-R1` give the exact dictionary

```math
\boxed{
[y^u]\operatorname{Tr}\mathsf M_D(y)^n
=D\operatorname{IdRet}_{n,u}(D)
=nD\operatorname{Hit}_{u,z}(D),}
\tag{RWZ-D01.5}
```

```math
\boxed{
T_w=\operatorname{id}
\iff
\rho(w)\equiv0\pmod D
\iff
\rho(\operatorname{rot}(w))\equiv\rho(w)\pmod D.}
\tag{RWZ-D01.6}
```

Because every fixed-weight word is primitive, identity returns occur in
complete $n$-element rotation orbits. Hence any one of

```math
\boxed{
\operatorname{IdRet}_{n,u}(D)<n,
\qquad
[y^u]\operatorname{Tr}\mathsf M_D(y)^n<nD,
\qquad
\operatorname{Hit}_{u,z}(D)=0}
\tag{RWZ-D01.7}
```

is exact row exclusion.

Here **affine positive girth** means the assertion that no positive word of
length $n$ with exactly $u$ occurrences of $T_1$ represents the identity
translation modulo $D$. It is a fixed-composition semigroup statement, not
ordinary undirected graph girth.

### 2.1 Validation boundary

The RWZ validation did not weaken (RWZ-D01.7). It established that the trace
identity was already `AOP-R7` and that rooted-zero quantization was already
`EIS-R14c`; the adjacent-rotation projector is the new exact local
characterization. Thus the route retains maximal exclusion power, but the
return supplied no new trace upper bound, cancellation estimate, or inverse
theorem. Repackaging (RWZ-D01.5) is not progress unless it yields one of
those new coercive statements.

## 3. Relation To MCC

`OAC-R6` defines monotone carry completion (`MCC`) on a supplied exposed
cycle ideal $I_j$: either exclude it directly or produce a proper contained
upper filter $F$ with

```math
S_+(F)=rD,
\qquad1\le r\le j,
\tag{RWZ-D01.8}
```

thereby descending to a lower decoded rung.

Affine positive girth and MCC meet the same cycle-facing zero domain but are
logically different:

1. positive girth proves that the parent identity-return word does not exist;
2. MCC assumes an exposed parent cycle ideal and constructs or forces a legal
   descent;
3. positive girth therefore bypasses ER/MCC on every row it excludes, but it
   does not construct $F$ and does not prove MCC;
4. an implication from an affine identity return to a proper contained
   neutral filter would be a new collision-to-containment theorem and would
   connect the routes nonvacuously.

`RWZ-R6`--`RWZ-R9` now repair part of this fourth interface. They evaluate
the actual truncated rows, identify the exact binary edge and a ternary tail
divisor, represent removal as a monotone diagonal cap, and exclude principal
full-$D$ neutral filters on the displayed row. For $k=2$ they force an
early-small/late-macroscopic cap, but do not exclude it. None of these results
derives a neutral filter from an affine identity return, so collision-to-
containment and MCC remain open.

## 4. Conditioned Root-Language Target

For a cycle-facing legal bridge, define

```math
\mathscr B_{s,h}(L)
:=
\left\{
\operatorname{Past}_s(\mathbf g;t):L_t\le h
\right\}.
\tag{RWZ-D01.9}
```

By `RWZ-R2`--`RWZ-R3`, whenever

```math
3^s>(2^{h+1}-1)x_{\min},
\tag{RWZ-D01.10}
```

the past-block map is injective on the low-height phases, so

```math
\boxed{
|\mathscr B_{s,h}(L)|
=\operatorname{low}_h(L).}
\tag{RWZ-D01.11}
```

On the displayed first-surviving row,

```math
\boxed{
|\mathscr B_{53,8}(L)|
\ge6{,}183{,}983{,}786.}
\tag{RWZ-D01.12}
```

The first local exclusion target is a proved upper bound

```math
\sup_{L\in\mathcal A_{mathrm{cyc}}}
|\mathscr B_{53,8}(L)|
<6{,}183{,}983{,}786,
\tag{RWZ-D01.13}
```

where $\mathcal A_{\mathrm{cyc}}$ must be an explicitly defined class
containing every hypothetical cycle bridge on the row. It must include the
exact legal transition law, mechanical phase, root-loss and state-window
constraints, and every global budget actually used in the proof. A bound on
a narrower heuristic class is irrelevant.

## 5. Active Program

### A. Affine Positive Girth — P0

Prove (RWZ-D01.7) on a stated cycle-facing row class. The preferred form is an
inverse theorem:

```math
\text{affine identity return}
\Longrightarrow
\text{rigid prefix, block, resonance, or containment structure},
\tag{RWZ-D01.14}
```

followed by exclusion of every resulting structure. Eligible structures must
be intrinsic to the zero target; nonzero endpoint collisions and
profile-dependent gauges do not qualify.

The multiplicative-frequency trace may be used, but generic fixed-modulus
mixing is not the target. The required conclusion is an almost-injectivity or
identity-avoidance statement at the growing modulus $D$.

### B. Adversarial Conditioned-Language Feasibility — P0

Before seeking (RWZ-D01.13), attempt to construct a member of the broadest
proved admissible class $\mathcal A_{\mathrm{cyc}}$ with at least the required
number of distinct conditioned blocks. The construction must preserve every
constraint claimed in the class; a local height path that cannot extend to
the global loss/state data is not a valid survivor.

Outcomes:

1. a certified upper bound below (RWZ-D01.12), excluding the row;
2. an adversarial survivor identifying a missing global constraint;
3. proof that the present constraints do not yield a finite-state or useful
   entropy bound, stopping this version of the route.

### C. Conditioned-Language Compression — P0

Use

```math
g_t-a_t=L_t-L_{t+1}
\tag{RWZ-D01.15}
```

to encode past blocks by mechanical factor, terminal height, height
increments, and the minimum additional state needed to enforce the imported
global budgets. Seek a finite-state, generating-function, or entropy bound
for $\mathscr B_{s,h}$ that is proved to contain every cycle-facing block.

No dynamic program is authorized until its state is proved sufficient and an
adversarial construction has tested the discarded information.

### D. Multiscale Window Selection — P1

Do not assume $(h,s)=(8,53)$ is optimal. Combine the exact `CCA-R11.6`
low-height bound, the best certified $x_{\min}$ ceiling, and
(RWZ-D01.10) to rank a finite set of candidate pairs $(h,s)$. Selection must
occur before a conditioned-language computation and use exact interval
arithmetic.

### E. Collision-To-Containment Repair — P1, Guarded

The truncation audit is complete. `RWZ-R6`--`RWZ-R7` prove the exact actual-
filter identity and cap collision, while `RWZ-R8` gives the direct principal
exclusion alternative on the displayed row. The remaining target is either:

```math
\text{identity return}
\Longrightarrow
\text{proper OAC-compatible neutral filter},
\tag{RWZ-D01.16}
```

or a direct exclusion alternative. Ambient rectangle identities alone remain
the `EIS-R15` special case and do not discharge this target.

The next finite-rank target is the `RWZ-R9` two-generator survivor:

```math
t_1\le41,
\quad a_1\le23,
\quad
t_2\ge88{,}014{,}609{,}702,
\quad
a_2\ge1{,}971{,}810{,}682,
\quad
t_{\mathrm{last}}(F)\ge u-25.
\tag{RWZ-D01.17}
```

It must be excluded using the exact child odd run, backward-block separation,
parent low-height population, prefix edge, and short ternary tail; the old
last-generator cascade is unavailable.

### F. Anchored Polynomial Interface — P1

Retain the Direction-12 target polynomial as an independent representation of
the same zero. Promote it locally only if its one-sign-change or zero-corridor
structure yields an inverse statement usable in (RWZ-D01.14) or a bound below
the $c_*$ loss budget.

## 6. Proof Debts And Gates

| ID | Priority | Exact debt | Discharge or stop condition |
|---|---|---|---|
| RWZ-01/D1 | P0 | Affine positive girth | Prove $\operatorname{IdRet}_{n,u}(D)<n$ on a stated row class, or derive a new zero-specific inverse theorem with explicit remaining cases. |
| RWZ-01/D2 | P0 | Adversarial sufficiency | Define $\mathcal A_{\mathrm{cyc}}$ from proved constraints and determine whether it admits the required conditioned-language size. |
| RWZ-01/D3 | P0 | Conditioned-language upper bound | Prove (RWZ-D01.13), or a corresponding inequality at another preregistered $(h,s)$. |
| RWZ-01/D4 | P1 | Multiscale selection | Certify the strongest finite candidate set of $(h,s)$ pairs without empirical extrapolation. |
| RWZ-01/D5 | P1 guarded; partially discharged | Truncation-aware containment | `RWZ-R6`--`RWZ-R8` validate the actual-filter identity and close the displayed-row principal branch. Prove (RWZ-D01.16), exclude the `RWZ-R9` two-generator survivor, or obtain a stated broader direct alternative. |
| RWZ-01/D6 | Synthesis | Row-class propagation | Extend an exclusion or inverse theorem from the displayed row to a stated upper-record or broader cycle-facing family. |

## 7. Stopped And Demoted Work

| Object | Disposition |
|---|---|
| The trace identity by itself | Established encoding only; already `AOP-R7`. |
| Adjacent rotation count by itself | Exact zero projector only; no upper bound. |
| Generic nonzero collision moments | Stop unless a zero-specific inverse theorem is supplied. |
| Fixed-$M$ mixing as a substitute for positive girth | Stop; its constants are not uniform at $M=D$. |
| Broad raw word enumeration | Stop; the first surviving row is far beyond direct enumeration. |
| Ambient path mass for arbitrary filters | Invalid; retain only under proved full-containment hypotheses. |
| Old last-generator-depth cascade | Stop; actual bottom support can lie far below the last generator. Use `RWZ-R6`--`RWZ-R9` only. |
| Unconditioned local-language counts | Demote; the cycle-facing terminal-height and global-budget conditions are essential. |
| A finite adversarial survivor | Diagnostic only; it neither proves a cycle nor refutes RWZ-R1--RWZ-R9. |

## 8. Computation Gate

The user authorized an adaptive fast-fail computational program on
2026-08-19. Each round still requires its own preregistration and the normal
streaming, checkpoint, manifest, and detached-run controls.

A conditioned-language computation becomes eligible only after:

1. $\mathcal A_{\mathrm{cyc}}$ is defined from exact proved constraints;
2. a finite-state representation is proved to contain every relevant block;
3. the target pair $(h,s)$ and required lower count are fixed;
4. an adversarial construction and a falsification threshold are specified;
5. streaming, checkpoint, manifest, and detached-run requirements are met.

An affine-return computation must test a stated inverse hypothesis, resonance
classification, or coefficient bound. Small-row absence of identity returns,
additional raw trace values, and generic spectral plots are ineligible as
standalone evidence for (RWZ-D01.7).

## 9. IA-Epoch Gate

This local direction should trigger consideration of IA Direction 13 only if
at least one of the following occurs:

1. affine positive girth excludes a nontrivial cycle-facing row class;
2. conditioned-language capacity excludes the displayed first-surviving row;
3. a reusable inverse theorem propagates through the upper-record ladder or
   to all positive coprime candidate rows;
4. a validated collision-to-containment theorem makes RWZ the common source
   of direct exclusion and MCC descent.

Until then, IA Direction 12 remains the governing full-$D$ target epoch, EIS
Direction 01 remains its global endpoint/mass branch, and RWZ Direction 01 is
the accepted zero-specific local lead.
