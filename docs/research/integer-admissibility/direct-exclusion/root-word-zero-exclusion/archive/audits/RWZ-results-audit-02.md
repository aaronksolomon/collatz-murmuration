# RWZ Results Audit 02

Date: 2026-08-21

Status: completed exhaustive result-family, coordinate, dependency, and
certificate audit; governs the cleaned `RWZ-R1`--`RWZ-R30` stack

## Canonical Coordinate Invariants

Every RWZ theorem using Frobenius cells was checked against all four forms

```math
\Phi(a,b)=uz-au-bz,
\qquad
(a,b)=(U_t-h+1,u-t),
```

```math
\Phi(a,b)=[tz]_u+u(h-1),
\qquad
\operatorname{wt}_{+}(\Phi(a,b))=2^{u+a-b}3^b.
```

The reflected coordinate $\widehat a=z-a$ is equivalent only as

```math
\Phi(a,b)=\widehat a u-bz,
\qquad
\operatorname{wt}_{+}(\Phi(a,b))=2^{n-\widehat a-b}3^b.
```

No retained RWZ statement uses $\widehat a$ under the name $a$.

The algebraic triangle/weight audit checked all $17{,}864$ cells on $112$
positive coprime rows with $2\le u<30$. The independent temporal crosswalk
checked all $56{,}595$ temporal cells on $197$ positive coprime rows with
$2\le u<40$. Both audits had zero failures.

## Result-Family Disposition

| Results | Current disposition | Scope check |
|---|---|---|
| `RWZ-R1`--`RWZ-R2` | retained | exact rooted rotation and backward-block arithmetic; `RWZ-R2.3` now states distinct states as its precise premise |
| `RWZ-R3`--`RWZ-R5` | retained | cycle-facing conclusions keep their `XRS-R12`, `CCA-R9`, displayed-row, basin, and decoded-rung imports locally visible |
| `RWZ-R6`--`RWZ-R8` | retained | actual truncated filters use canonical $\Phi(a,b)$, not an ambient or reflected cell; full-$D$ and cycle assumptions remain local |
| `RWZ-R9` | retained with scope repair | the state/run restriction explicitly requires a full-$D$ neutral two-generator deletion producing a decoded positive legal child |
| `RWZ-R10`--`RWZ-R12` | retained | exact mass and residue arguments require no decoded-child or state-size premise beyond their displayed statuses |
| `RWZ-R13`--`RWZ-R15` | retained | affine, multiplier, real-envelope, separation, and terminal statements are independent of the Frobenius reflection issue |
| `RWZ-R16`, `RWZ-R19` | retained | theorem-level exact certificates discharge the named $r=22$ and $r=21$ obligations on their registered domains |
| `RWZ-R17`--`RWZ-R21` | retained | determinant gate, long-factor rigidity, and actual primitive-block contractions preserve all hypotheses and strict inequalities |
| `RWZ-R22`--`RWZ-R23` | retained | low-rank exclusion is only in the supplied decoded full-zero parent/decoded child containment domain; it proves $k\ge4$, not row exclusion |
| `RWZ-R24`--`RWZ-R28` | retained | canonical-root, containment, exchange-component, and dissociation results are exact conditional interfaces and do not assert existence |
| `RWZ-R29a`--`RWZ-R29d` | retained | mechanical state, edge, first-cap, and displayed-row entrance bounds localize a supplied containment but do not contradict canonical gap positivity |
| `RWZ-R30a`--`RWZ-R30f` | promoted after independent audit | the decoded child window, cap-run bound, contact recurrence, $k\ge23$ certificate, growing-family comparison, state-carry identity, and structural-slack normal form preserve canonical coordinates and their exact strict-record scope |

The current result family ends at `RWZ-R30f`. The displayed-row endpoint zero
fiber and supplied decoded containment at generator rank $k\ge23$ remain open.

## Dependency And Certificate Verification

The formal proof imports were checked against the common context and each
result's local status. All references to `RWZ-R1`--`RWZ-R30f` resolve to a
current statement; every quantitative named result retains a `Bound Result`
label and every computer-assisted conclusion retains its exact domain and
artifact links.

Focused verification completed with:

```text
41 passed
```

across `tests/test_rwz_coordinates.py`, `tests/test_verify_rwz_bounds.py`,
and all five `tests/test_probe_rwz_*.py` certificate files. The checks
reproduce the coordinate crosswalk, directed displayed-row constants,
top-contact enumerations, exact prefix frontiers, dual reachability engines,
registered targets, and zero-witness conclusions.

## Exact Current Boundary

The verified RWZ stack excludes supplied decoded neutral deletions of ranks
one through $22$ on the displayed row. Ranks one through three have
state-free exclusions; ranks four through $22$ use the decoded-child
scaled-state window and mechanical envelope. It does not prove existence of
a second canonical zero, existence of a neutral deletion, exclusion at rank
at least $23$, emptiness of the full-$D$ zero fiber, or the Collatz
conjecture. The `RWZ-R30` intake details are in
[`RWZ-rank-return-audit.md`](./RWZ-rank-return-audit.md).
