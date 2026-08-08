# Adversarial Pseudocycle Directions

Date: 2026-08-05

Status: active APS-local direction; not a replacement for canonical IA
Direction 07 and not a positive-cycle exclusion claim

Governing results:
[`adversarial-pseudocycle-results.md`](./adversarial-pseudocycle-results.md)

Governing ledger:
[`adversarial-pseudocycle-work.md`](./adversarial-pseudocycle-work.md)

## 1. Accepted Local Focus

The APS workspace now tests the exact residual-collision interface

```math
\mathbf e^J+2\mathbf q^{\mathrm{snap}}(K)
\in\mathsf A_a^{\mathrm{br}}\mathbb Z^u.
```

By APS-R11, this is equivalent to a legal inverse top lift from child bridge
$K$ to a positive integral parent. The resulting state is bounded by

```math
0\le s_t^{\mathrm{col}}<Y_{\mathrm{snap}}(n,u)
<1+\frac{2000}{3}n^{14.3}.
```

APS-R13--APS-R14 force either zero-wall structure or source support at
inverse-logarithmic scale, and every selected top phase has a nonzero source
predecessor within $B_{\mathrm{snap},3}(n,u)=O(\log n)$ phases. These are
tractability reductions, not exclusions.

The primary local program is therefore the unbounded dense-source regime.
Fixed residual rank and zero-wall circuits remain calibration cases rather
than prerequisites that must all be closed first.

## 2. Central Target

Seek a correctly typed implication of the form

```math
\boxed{
\text{dense bounded-source snap collision}
\Longrightarrow
\text{repeated sufficient state}
\Longrightarrow
\text{proper reduction}.}
```

A proper reduction must mean at least one of:

1. a proper period of the legal bridge and collision data;
2. a proper residual subcircuit with exact affine closure;
3. a proper neutral legal top filter; or
4. incompatible exact reconstructions of the same integer state.

Repeated scalar values or repeated source words alone are insufficient.

## 3. Active Proof Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| APS-D1 | P0 | Sufficient augmented state | Define the smallest local or logarithmic-radius state whose repetition has an exact legal consequence, including every necessary bridge, phase, and transfer datum. |
| APS-D2 | P0 | Recurrence-to-reduction | Prove that repetition of the APS-D1 state yields one of the four proper reductions above, rather than a merely local coincidence. |
| APS-D3 | P0 | Sublinear state complexity | Prove fewer than $u$ realizable APS-D1 states on a primitive dense collision, or derive a conflicting entropy upper/lower bound. A generic polynomial bound is insufficient because $u=\Theta(n)$. |
| APS-D4 | P1 | Contracting-block synchronization | Use $3^{|I|}/2^{N_I}<1$ on suitable proper blocks to force unique integral entrance/exit states and then a proper reduction. Existence of contraction alone is insufficient. |
| APS-D5 | P1 | Zero-wall and fixed-rank calibration | Explain the APS-R13 wall alphabet and low residual ranks as special cases of the same sufficient-state or affine-holonomy mechanism. |
| APS-D6 | P1 | Collision exclusion | Prove APS-C4 for every cycle-facing nonintegral child and every nonempty legal inverse top set, after retaining the established height-zero boundary. |

## 4. Proof Order

1. Type the augmented state and the exact reduction emitted by a repeat.
2. Count legally realizable states using mechanical factor complexity, bridge
   legality, APS-R12 defect transport, and APS-R14 predecessor syndeticity.
3. If counting is not sublinear, seek an entropy contradiction between
   primitive irreducibility and the low-complexity mechanical driver.
4. Develop contracting-block synchronization as the main alternative to
   pigeonhole recurrence.
5. Require any proposed invariant to specialize correctly to fixed-rank and
   zero-wall calibration cases.

## 5. Computation Gate

The exact APS-R11 census and its near-collision geometry follow-up completed
on every coprime positive row through $u=12$. No exact collision occurred
among `98,655` legal inverse-top lifts. Small rooted defects did occur, but
the full phase-character pass showed that they can amplify to nearly $D/2$;
rounded-state recurrence and one-phase contraction were ubiquitous without
exact rational recurrence.

The next computation should therefore optimize the global phase objective

```math
\min_{K,J}
\max_t
\frac{
|\operatorname{cent}_D
\operatorname{Char}_{a,t}
(\mathbf e^J+2\mathbf q^{\mathrm{snap}}(K))|}{D},
```

under legal inverse-top geometry and the actual snap residual. A rooted
character defect is no longer an adequate optimization proxy. Exact-window
reduction diagnostics remain gated on finding an exact survivor. The complete
finite outcome is in the
[`working_data` summary](../../../../working_data/adversarial_pseudocycle/aps_dense_collision_probe_summary.md).

The exact global minimax follow-up then exhausted all `1,350,778` legal lifts
on $u\in\{13,14\}$. No candidate beat the $u\le12$ floor and no exact
collision occurred. The closest new-shell candidate is dense and attains

```math
\mu_{13,14}^{\min}
=\frac{1181204}{6794285}
>\frac{150688}{871429}
=\mu_{\le12}^{\min}.
```

A targeted larger-row optimizer then screened `19` coprime rows at
$u\in\{20,30,40,60\}$ and evaluated `25,039` candidates in total. No exact
collision occurred and no sampled candidate beat the exact small-row floor.
The best sampled candidate was dense and attained

```math
\mu(K,J)
=\frac{170612993036}{546269029487}
\approx0.3123241184
```

on $(u,z)=(20,19)$. The per-$u$ sampled leaders did not decrease with $u$,
but the one-cell beam searches often stagnated; these sampled values certify
neither row minima nor an asymptotic trend.

The next gate is optimizer validation, not further large-row spending. Add
nonlocal legality-preserving mutations or a rigorous lower-bound surrogate,
withhold exact $u\le14$ minimizers from construction, and require the method
to recover them before using sampled larger-row behavior to assess whether
dense legal candidates can force $\mu(K,J)\to0$.

The full prioritized probe designs, adversarial objectives, relaxation
ladder, and falsification outcomes are preserved in Entry 8 of the work
ledger. They are not theorem claims and are intentionally not duplicated
here.
