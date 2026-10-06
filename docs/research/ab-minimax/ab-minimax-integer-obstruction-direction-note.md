# AB Minimax and Integer Obstruction — Direction Note

Date: 2026-07-09  
Status: source direction note; subsumed into the canonical current IA
directions on 2026-07-14; not a proof claim

Current synthesis:
[`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/directions/integer-admissibility-directions.md)

## Purpose

This note preserves the part of the Integer Admissibility Program that still
looks mathematically useful after the Layer 1 selection problem was isolated.
It is intended as a prompt for future researchers, not as a completed Collatz
argument.

The central question is:

```math
\text{How does integer admissibility interact with the AB minimax frontier?}
```

The current evidence suggests that the AB/mechanical word is the symbolic
floor-maximizer in each row, while integer-supplied near-return words may live
well below that symbolic frontier.  The missing bridge is a theorem explaining
why actual cycle candidates cannot occupy the high-floor AB neighborhood.

## 1. The proved anchor: AB minimax

The AB minimax theorem proves that, in the positive-denominator AB strip, the
upper mechanical AB necklace maximizes the rowwise rational floor:

```math
m(w) \le m_A(n,u)
```

for every cyclic parity word $w$ with row $(n,u)$.

This is a clean fixed-row symbolic theorem.  It should be read as a ceiling:
AB is the best possible rational profile in the row.  Therefore if $m_A$ is
already below a verified basin threshold, the whole row is excluded by purely
Archimedean reasoning.

The theorem does not say that an arbitrary integer cycle word is AB-like.  It
also does not by itself exclude rows where the AB floor is high.  Those rows
require an integer-admissibility bridge.

Primary source:

- [`ab-minimax-proof.md`](./ab-minimax-proof.md)

## 2. Empirical floor-loss and supply separation

The old cycle-explainer data and the newer cycle-bridge probe point to the same
research direction:

```math
\text{symbolic AB frontier}
\quad\text{versus}\quad
\text{integer-supplied / cycle-admissible words}.
```

Empirically, observed integer near-returns sit far below the AB floor frontier.
The cycle explainer presents this as a visible supply gap: AB gives the best
symbolic floor, while actual integer-supplied samples have substantially lower
AB-normalized floor.

The newer fixed-row arbitrary-word bridge probe adds an important correction.
AB minimax gives strict loss away from AB, but the closest non-AB shell loses
only at row-scaled order.  In the row $(233,147)$ sample, the nearest observed
one-exchange competitor had:

```text
normalized floor loss ≈ 0.0031608632
n * normalized floor loss ≈ 0.7364811
nG_A^- ≈ 1.4683534
cyclic discrepancy = 1
exchange distance = 1
```

Thus a naive theorem of the form "every non-AB word has a fixed positive
relative loss" is false.  The more realistic target is a dichotomy:

```math
\text{integer-compatible word}
\Rightarrow
\begin{cases}
\text{falls far below the AB frontier},\\
\text{or belongs to a small near-AB class requiring separate obstruction.}
\end{cases}
```

The one-exchange / discrepancy-one shell is the first concrete near-null class
that such a theorem must classify.

Primary sources:

- [`../integer-admissibility/archive/cycle-bridge-work-2026-07-15.md`](../integer-admissibility/archive/cycle-bridge-work-2026-07-15.md)
- [`../../../working_data/cycle_bridge/cycle_bridge_larger_20260708_summary.md`](../../../working_data/cycle_bridge/cycle_bridge_larger_20260708_summary.md)
- [`../../../working_data/cycle_bridge/cycle_bridge_233_20260708_summary.md`](../../../working_data/cycle_bridge/cycle_bridge_233_20260708_summary.md)

## 3. Rho cascade: residue supply looks random

The rho cascade work gives a useful negative result for the integer obstruction
question.  The shifted-$\rho$ dyadic cascade has substantial internal
structure: exact affine recurrences, martingale normalization, moment
recurrences, and heavy-tail behavior.  But when reduced modulo

```math
D=2^n-3^u,
```

the fixed-row values $\rho(w)\bmod D$ behave empirically like random residue
supply.

This matters because it discourages a proof route based on broad modular
divisibility alone.  The obstruction is unlikely to be:

```math
D\nmid \rho(w)
\quad\text{for structural cascade reasons}.
```

Instead, the obstruction should probably involve the interaction between:

- rational floor geometry;
- integer trajectory realization;
- low-entry / residue-cylinder constraints;
- near-AB Green response.

The rho cascade therefore supplies context for what the missing bridge is not:
it is probably not a generic $\rho\bmod D$ bias.

Primary sources:

- [`../rho-cascade/rho-dyadic-affine-cascade.md`](../rho-cascade/rho-dyadic-affine-cascade.md)
- [`../rho-cascade/rho-cf-spectrum-probe-survey.md`](../rho-cascade/rho-cf-spectrum-probe-survey.md)

## 4. Rho local ladder: promising but not yet closed

The rho local-ladder work is the most theorem-facing structural extension of
the AB minimax picture.  It studies cyclic gap necklaces and adjacent
unit-transfer ascent for the row minimum.

Current status:

- global mechanical maximizer: proved;
- oriented transfer lemma: proved;
- zero-free and coprime-row local ladder: proved;
- zero-return, return-rank, and affine-monodromy identities: substantial exact
  algebra;
- terminal-full $N=2$ and the known $N=4$ exceptional family: closed;
- general primitive mixed zero-return repayment: open.

If the full local ladder closes, it could give a stronger structural account of
how mechanical necklaces sit at the top of fixed-row floor geometry.  That
would not solve integer admissibility by itself, but it would sharpen the
symbolic side of the missing bridge.

The unified ladder–slack characterization note reorients the local-ladder
picture toward a finite-shell envelope theorem.  It distinguishes three separate
slack quantities (local-ladder transfer slack, Green AB-well slack, scale/cap
profile slack), introduces the finite AB-local shell deficit targets, and
provides exact calibration data showing that high-floor / near-AB words are
consistently localized to small move-template families.  Target B of that note
— localization of the dangerous frontier — is the most direct bridge between
the local-ladder order and the near-AB classification problem in §6 below.

Primary sources:

- [`../rho-local-ladder/rho-local-ladder-results-v3.md`](../rho-local-ladder/rho-local-ladder-results-v3.md)
- [`../rho-cascade/rho-monodromy-work.md`](../rho-cascade/rho-monodromy-work.md)
- [`../rho-local-ladder/rho-local-ladder-proof-work.md`](../rho-local-ladder/rho-local-ladder-proof-work.md)
- [`../rho-local-ladder/unified-ladder-slack-characterization.md`](../rho-local-ladder/unified-ladder-slack-characterization.md)

## 5. Layer 1 to Layer 2: a precise conditional obstruction

The cleaned-up Layer 1 to Layer 2 result is also worth preserving, provided it
is framed with its exact scope.

It should not be stated as:

```math
\text{cycle}\Rightarrow\text{Layer 2 contradiction}.
```

The proved/conditional statement is closer to:

```math
\text{cycle witness enters the selected AB-derived parent-anchor channel}
\Rightarrow
\text{Layer 2 obstruction}.
```

Layer 1 supplies detailed mechanical support-gap geometry and selected
parent-anchor data for the AB comparison row.  Layer 2 then gives a strong
negative result inside that selected parent-anchor admissibility object.  This
is a real obstruction mechanism: the interval, residue, cap endpoint, reflected
transport, and clearance calculations are not merely heuristic.

The limitation is the same selection problem.  The parent-anchor channel is not
currently defined for arbitrary non-AB row words, and it has not been proved
that an actual integer cycle witness must produce a coordinate in the selected
$\mathcal A_p$ interval.  Thus the result excludes an AB-derived channel, not all words
in the row.

To generalize this mechanism beyond the AB word, several structures would have
to be invented or proved canonical for a generic row word $w$:

- a replacement for the Beatty support positions
  $q_j=\lfloor jn/u\rfloor$;
- a word-dependent active phase or active phase set;
- a canonical parent or finite parent set replacing the determinant parent
  $P/Q$;
- an anchor phase convention replacing the fixed $t=2$ anchor;
- a word-dependent admissibility interval replacing $\mathcal A_p$;
- a rotation-invariant way to attach these data to the cyclic word rather than
  to a chosen root;
- a proof that the resulting object expresses necessary conditions for an
  actual integer cycle witness, not only sufficient comparison conditions.

The precise research value is:

- it gives a worked model of what an obstruction atlas cell could look like;
- it identifies which algebraic data must be attached to a near-AB class;
- it gives a negative result for one special channel that any future atlas must
  either use, generalize, or route around;
- it clarifies that the missing theorem is a coverage theorem, not just another
  endpoint calculation.

Future work could try to upgrade this from one AB-derived channel to a finite
atlas:

```math
\mathcal B(n,u)
\subseteq
\bigcup_i \mathcal H_i(n,u),
```

where $\mathcal B(n,u)$ is the high-floor / near-AB survivor set and each
$\mathcal H_i$ carries a Layer-2-like obstruction.

Primary sources:

- [`../integer-admissibility/ab-mechanical-obstruction-proof/abc-layer1-formal-proof-v2.md`](../integer-admissibility/direct-exclusion/ab-mechanical-obstruction-proof/proofs/abc-layer1-formal-proof-v2.md)
- [`../integer-admissibility/ab-mechanical-obstruction-proof/abc-layer2-formal-proof.md`](../integer-admissibility/direct-exclusion/ab-mechanical-obstruction-proof/proofs/abc-layer2-formal-proof.md)
- [`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/directions/integer-admissibility-directions.md)

## 6. Missing bridges

The failed IAP proof attempt clarified the necessary bridge statements.  Any
future route needs one or more of the following:

1. **Integer-supply floor separation.**

   ```math
   \text{integer-supplied near-return}
   \Rightarrow
   m(w)\le \theta(n,u)m_A
   ```

   with $\theta$ strong enough to force verified-basin entry or another
   contradiction.

2. **Near-AB classification.**

   Words that lose only $O(1/n)$ relative floor, such as the one-exchange
   shell, must be classified and given a separate obstruction.

3. **Cycle-to-AB stability import.**

   Prove that any actual cycle word must satisfy a strong AB-stability bound,
   for example $nG_A^-(w)\le C$, and then classify that stability cell.

4. **Parent-anchor atlas.**

   Replace the single AB-derived parent-anchor channel with a finite or
   low-complexity atlas covering all near-AB survivor words.

Without one of these bridges, the current Layer 2 and Lemma F machinery remains
conditional on special AB-derived coordinates.  It does not apply to arbitrary
cycle words in a row.

## 6.1. Sharpened RLL entrance architecture

The newer monodromy work suggests a more specific form of the near-AB
classification bridge.  Define

```math
\Delta_{\rho,\min}(w)
=
\rho_{\min}(w_A)-\rho_{\min}(w),
\qquad
\Delta_m(w)=m_A-m(w)=\frac{\Delta_{\rho,\min}(w)}{D}.
```

The immediate floor-loss implication is exact:

```math
\Delta_m(w)>\{m_A\}
\quad\Longrightarrow\quad
\lfloor m(w)\rfloor<\lfloor m_A\rfloor.
```

Thus the natural entrance domain is the near-equality window

```math
0\le\Delta_m(w)\le\{m_A\}.
```

The target is not simply “near AB in Hamming distance.”  It is a structural
classification of this window into return/contact systems, imprimitive
quotients, finite move-template families, terminal-full affine-monodromy
families, or additional classes revealed by exact data.

The candidate unifying mechanism is a **Green-response dichotomy**.  Seek an
exact AB-relative defect representation in which

```math
\text{large Green response}
\Longrightarrow
\text{floor loss},
```

whereas

```math
\text{anomalously small Green response}
\Longrightarrow
\text{cancellation identities and return rigidity}.
```

The second branch would provide the entrance into RLL's return-rank,
stabilizer, and optimized monodromy machinery.  The current terminal-full
Green kernel does not prove this global dichotomy; it is a model for the rigid
branch.

A directed census should therefore record exact $\Delta_{\rho,\min}$,
$\Delta_m$, floor loss, root-aligned defect data, return rank, primitivity,
terminal-full status, orbit order $N$, optimized $\Gamma$, and the Green margin
$\mathcal R-\Theta$.  Its purpose is to discover the correct residual taxonomy,
not to reconfirm that raw defect count or Hamming distance is insufficient.

## 7. Suggested framing for future work

A realistic project title would be:

> AB minimax, integer-supply floor loss, and the missing bridge to Collatz cycle
> obstruction.

The honest thesis is:

```math
\text{AB minimax identifies the symbolic ceiling.}
```

```math
\text{Experiments suggest integer supply does not reach that ceiling.}
```

```math
\text{The open problem is to prove or refute that separation.}
```

This is mathematically interesting even if it never closes Collatz.  It asks how
mechanical-word extremality, cyclic numerator geometry, and integer trajectory
realizability interact in a concrete dynamical system.
