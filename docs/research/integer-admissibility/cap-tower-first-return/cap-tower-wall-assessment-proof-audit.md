# Cap-Tower Wall Assessment Proof Audit

**Date:** 2026-07-27  
**Status:** Initial claim and dependency audit complete; no theorem promotion  
**Source snapshot:** [`snapshots/cap-tower-wall-assessment-theory-return-2026-07-27.txt`](snapshots/cap-tower-wall-assessment-theory-return-2026-07-27.txt)

This audit evaluates the second CTF theory return against the canonical IA
result families, the first CTF promotion, and the completed CTF-E1--CTF-E4
probe round. It records proof disposition and scope only. It authorizes no
new probe and assigns no stable result label.

## Canonical translation

Fix a coprime positive-$D$ row and a canonically rooted legal bridge $L$. Put

```math
r(L):=\operatorname{ent}(w(L)),
\qquad
h(L):=\operatorname{end}(w(L)),
```

only as theorem-local abbreviations. The canonical objects are

```math
\rho_{\mathrm{mech}}(n,u),
\qquad
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L),
\qquad
E_0(L):=D\,r(L)-\rho(L),
\qquad
\mathfrak e_0(L):=\frac{E_0(L)}{2^n}.
```

The received wall displacement is not new:

```math
W(L)=r(L)-h(L)=\mathfrak e_0(L).
```

The received mechanical numerator $\rho_\star$ is
$\rho_{\mathrm{mech}}(n,u)$, and its $\Delta(L)$ is
$\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)$.

## Claim dispositions

| Received claim | Disposition | Audit correction or remaining scope |
|---|---|---|
| Strategic demotion of proper-cap vanishing | Heuristic supported by CTF-E1 | The antecedent of CTF-C1 is unpopulated on the finite domain. This supports the wall-effect search prior but neither proves nor refutes CTF-C1. |
| W1--W4 canonical wall budget and obstruction representative | Pass as canonical reformulation | $2^n(r-h)=Dr-\rho=Dr+\Delta_{\mathrm{mech}}^{\mathrm{root}}-\rho_{\mathrm{mech}}$ follows from the existing closure error and mechanical-loss identity. The normalized wall is canonical $\mathfrak e_0$, not a new invariant. |
| Nonnegative wall gives the least nonnegative obstruction representative | Pass conditionally | If $\mathfrak e_0(L)\ge0$, then $0\le\mathfrak e_0(L)<D$ and obstruction-class zero forces $\mathfrak e_0(L)=0$. The universal sign statement remains open. |
| Prefix wall monotonicity | Pass after definition debt | Least cylinder entrances are monotone under binary-prefix extension. The forced loss must be defined as an exact set of bridge/Ferrers cells determined by the physical prefix before the claimed monotonicity is quotable. |
| Adaptive wall locking | Pass after the same definition debt | For completions with $\mathfrak e_0(L)\le0$, the remaining wall budget proves that $D2^b$ larger than the slack forces zero prefix-cylinder lift. |
| Global wall window $B_{\mathrm{wall}}$ | Pass | The displayed ceiling is a sufficient prefix-independent locking depth for wall-nonpositive completions. It is a sufficient bound, not asserted minimal. |
| Mechanical estimate for $\rho_{\mathrm{mech}}/D$ | Pass | The finite geometric-series bound is exact. The $O(\log u)$ closest-row conclusion requires an explicit imported lower bound for $\varepsilon_{n,u}$ and its exact domain. |
| Locked loss-target equivalence | Pass after prefix formalization | Once the prefix and forced loss are typed, equality with $\rho_{\mathrm{mech}}-D\operatorname{ent}(P)$ is equivalent to lift-zero closure for that completion. |
| Bounded-window cap-loss nonattainment | Open conjecture | This is the proposed universal exclusion statement, not a consequence of locking. |
| Ferrers-cell loss expansion | Pass as canonical reformulation | It is IA-R2's layer-loss identity expanded cellwise. The binary/ternary forced-front collision is a proposed proof architecture. |
| Ordered-weight row--height lower bound | Pass | Strict nesting implies the displayed cardinality lower bounds and hence the order-statistic loss bound. The $r_0=3$ gate is conditional on the exact rooted `11` cylinder hypothesis. |
| Global-minimum adjacent-pair reduction | Pass on one fixed row | The incoming determinant sign, interval bounds, and dyadic--ternary CRT class follow from a global minimum and adjacent pins. The bound $x_i<2^n$ must be attached to the proved phasewise lift-zero/cylinder scope. |
| Proposed adjacent-pair computation based on the existing 24 groups | Requires redesign | The previously reported $475$ positive determinants count rank-two product determinants, not incoming-edge determinants required by the minimum-node theorem. A free-mixing probe must also declare a common row bound or a deliberate finite relaxation. |
| Reduced-block seam sum | Pass as imported reformulation | Summing the proved zero-seam equations gives the displayed sheet-wall identity after translating each wall to reduced normalized closure error. |
| Universal nonnegative reduced-block wall | Open main conjecture | Its stated equality case would close the noncoprime primitive-cycle branch, subject to a formal audit of maximum rooting, cylinder uniqueness, and proper-power extraction. |
| Recommended computations A--E | Not results | Each requires a separate structural question, exact population, output schema, and storage estimate before authorization. |

## Proof checks

### 1. Canonical wall identity

The rooted branch equation gives

```math
2^n h(L)=3^u r(L)+\rho(L).
```

Therefore

```math
2^n\bigl(r(L)-h(L)\bigr)
=D\,r(L)-\rho(L)
=D\,r(L)
 +\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
 -\rho_{\mathrm{mech}}(n,u).
```

This is exactly $E_0(L)=2^n\mathfrak e_0(L)$. The useful novelty is the
cap-layer budget presentation, not a new obstruction coordinate.

### 2. Prefix locking

For a length-$b$ binary prefix $P$,

```math
r(L)=\operatorname{ent}(P)+2^b\ell_P^{\mathrm{cyl}}.
```

If an exact forced loss
$\Delta_{\mathrm{forced}}(P)\le
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)$ is defined monotonically, then
every wall-nonpositive completion obeys

```math
D2^b\ell_P^{\mathrm{cyl}}
\le
\rho_{\mathrm{mech}}(n,u)
-D\operatorname{ent}(P)
-\Delta_{\mathrm{forced}}(P).
```

The received adaptive lock follows immediately. The unresolved work is not
the inequality but the exact prefix-to-forced-cell map, including cyclic root
and temporal/physical index conversion.

### 3. Adjacent minimum

For the incident pair

```math
A_-x_i-B_-x_{i-1}=Q_-,
\qquad
A_+x_{i+1}-B_+x_i=Q_+,
```

global minimality gives $A_->B_-$ and the received lower bound. When
$A_+>B_+$ it gives the received upper bound. Reduction modulo $B_-$ and
$A_+$ gives one CRT class modulo $B_-A_+$. This is an arbitrary-rank local
necessary condition.

The existing state-unbounded rank-two probe tests a different condition:
closure of two arcs by themselves. Its $475$ positive-determinant group pairs
cannot be reused as the adjacent-minimum population without recomputation.

## Promotion decision

No stable `CTF-W*` label is assigned in this audit.

- The wall budget is recorded as a canonical closure-error/loss
  reformulation.
- Prefix monotonicity, locking, the exact analytic window, and the
  adjacent-minimum reduction are viable theorem candidates after their stated
  definition and scope debts are discharged.
- Bounded-window loss nonattainment and the universal reduced-block wall sign
  remain open conjectures.
- Probe selection is deferred until these formal interfaces determine one
  falsification target.
