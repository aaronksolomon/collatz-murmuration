# Integer Admissibility Directions 14.4 — Hard-Quotient Severity Junction

Date: 2026-09-01

Status: frozen 2026-09-02 after the HQ-2H to HQ-3T handoff

Successor:
[`IA Direction 14.5`](./ia-directions-14.5.md)

Frozen predecessor:
[`IA Direction 14.3`](./ia-directions-14.3.md)

Active compute companion:
[`IA14.4-CDIR-12`](../compute-directions/IA14.4-CDIR-12.md)

Current branch: `HQ-2H` completed on the exact canonical $(27,17,10)$ row.
Zero resolved before reconstruction on all three declared paths with step
margins $3$, $3$, and $7$, so `HQ-2S` fired and routes to `HQ-3T`. The finite
control discriminator was zero-separated only because of the prefix path;
no `HQ-3T` computation is authorized.

Completed compute predecessors:
[`IA14.2-CDIR-06`](../compute-directions/IA14.2-CDIR-06.md) and
[`IA14.3-CDIR-11`](../compute-directions/IA14.3-CDIR-11.md).

Theorem basis:
[`XRS-R22` and `XRS-R30`--`XRS-R32`](../cross-row-structure/cross-row-structure-results.md),
[`RWZ-R20`, `RWZ-R29`--`RWZ-R34`](../root-word-zero-exclusion/root-word-zero-exclusion-results.md),
and
[`EIS-R35a`--`EIS-R36`](../endpoint-image-tractability/endpoint-image-results.md).

Maintained heuristic boundary:
[`IA structural principles and heuristics`](../ia-structural-heuristics.md).

## 1. Reconciliation Decision

Direction 14.3 correctly required adversarial lower-capacity attacks before
severity upper bounds. SC-1a then found threshold legal cubes on every
declared modeled row. That outcome closes its tested structural stack, but it
does **not** supply a recurrence state: cube coordinates are free legal modes,
not repeated states whose intervening cells form a proper neutral filter.
The recurrence lane therefore remains behind the typed neutral-connector gate.

The next active lane returns to severity at the first unresolved quotient
regime. Earlier AR-0 and AR-1 work already exhausted the small saturated
completion-envelope experiment. It must not be rerun as a new program. The
new question begins where the boundary modulus no longer selects one quotient:

```math
M=2^b3^c\le X_{\mathrm{mech}}
```

and a carrier can contain several absolute-phase-compatible target quotients.
The sought structure is a zero-specific loss of candidate capacity before
completion fibers reconstruct the word.

## 2. Exact Object And Scope

Assume

```math
n=u+z,
\qquad
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D:=2^n-3^u>1.
\tag{IA-14.4.1}
```

For a canonical completion carrier $C$, target residue $a\in[0,D)$, and
boundary modulus $M=2^b3^c$, let $s_M(C,a)\in[0,M)$ be its exact CRT state.
Define the unsaturated candidate set

```math
\mathcal Q_M(C,a)
:=
\left\{
x\in\mathbb Z_{\ge0}:
x\equiv s_M(C,a)\pmod M,
\quad
\rho^-(C)\le a+xD\le\rho^+(C)
\right\}.
\tag{IA-14.4.2}
```

The carrier is envelope-hard when $\mathcal Q_M(C,a)\ne\varnothing$ and
false-hard when it contains no legal completion with endpoint residue $a$.
For zero on a certified zero-free finite row, every hard carrier is
false-hard.

This is an envelope model, not a theorem that a zero exists or that every
all-row obstruction is visible in these coordinates. A zero-exclusion theorem
would require either an all-row proof that every zero-compatible carrier loses
all candidates or a separate structural condition forcing the same outcome.

## 3. Why This Is The First New Regime

The completed `IA14.2-CDIR-06` series tested saturated states, where
$M>X_{\mathrm{mech}}$ and at most one quotient survives each CRT class. Its
fixed-prefix transition was subsequently explained by the two-bit calculation
recorded as candidate lemma `XRS-W27`: a canonical zero quotient must be
congruent to $7$ or $11$ modulo $12$, and hence is at least $7$. That candidate
derivation is not promoted here as a theorem.

The live regime is instead

```math
X_{\mathrm{mech}}\ge7,
\tag{IA-14.4.3}
```

with special emphasis on transitions for which both the old and refined
moduli are unsaturated. Exact candidate intervals, not least CRT residues
alone, are the required coordinates.

## 4. Active Outcome Tree

### `HQ-1` — First unsaturated prefix transition

Audit the universal fixed-prefix refinement $M=6\to12$ on a complete
canonical row in the hard regime, using zero and deterministic occupied-target
controls.

- **`HQ-1R` — zero resolves:** zero has no false-hard carrier at $M=12$.
  Preserve every dropped carrier and its complete candidate loss. If at least
  one control retains a false-hard carrier, open `HQ-2Z`, the exact
  zero-selective quotient-law audit. If all controls resolve as well, route to
  `HQ-1G` instead.
- **`HQ-1S` — zero survives:** preserve every surviving carrier, its legal
  membership, envelope, CRT class, and complete candidate interval. Open
  `HQ-2H`, the adversarial hard-survivor frontier along preregistered nested
  divisibility paths.
- **`HQ-1G` — target-generic transition:** zero's loss is not separated from
  the occupied controls under the declared discriminator. Close this
  transition as a zero-selective severity mechanism and export the exact
  control overlap as a method-boundary payload.
- **`HQ-1N` — non-firing start:** no zero carrier is hard at $M=6$. Preserve
  the exact lower-modulus candidate histogram and open a fixed lower-modulus
  predecessor audit; do not call the $6\to12$ transition explanatory.
- **`HQ-1A` — audit failure:** any input-hash, population, partition, nesting,
  or planted-target persistence failure is an implementation or model audit
  failure. Preserve the first full witness and reconcile before further
  compute.

### `HQ-2H` — Adversarial hard-survivor frontier

Follow divisibility-nested prefix, suffix, and balanced paths fixed before the
run. At every step retain the largest zero false-hard carrier by candidate
count, legal-fiber size, and variable-coordinate count.

- Resolution before reconstruction routes to `HQ-3T`, an all-row theorem
  extraction attempt on the exact quotient-loss mechanism.
- Survival until reconstruction closes the declared envelope route at a
  strong finite intractability boundary and preserves a minimal reconstructed
  survivor.
- A target-generic frontier closes zero-selectivity while preserving the
  complete control spectrum needed to state the method boundary.

### `HQ-2Z` — Zero-selective quotient-law audit

Factor each zero-only drop into fixed prefix, suffix-parity, envelope, and
quotient-range contributions. Held-out rows may open only after a symbolic
law is stated. A law that merely evaluates the endpoint is reconstructive and
closes this branch; a proper law becomes the input to `HQ-3T`.

### `HQ-3T` — Theory interface

Seek an all-row statement proving that every canonical zero-compatible
carrier loses its last quotient before reconstruction, or identify an exact
infinite hard-survivor family. Finite evidence alone does not discharge this
node.

## 5. Active Debts

| ID | Debt | Exact discharge |
|---|---|---|
| `IA-14.4/Q0` | Two-bit quotient law | Independently audit and promote, or correct, candidate `XRS-W27` with all hypotheses. |
| `IA-14.4/Q1` | Unsaturated candidate mechanics | Verify exact CRT nesting, complete candidate intervals, and target-bearing persistence without saturation. |
| `IA-14.4/Q2` | Zero selectivity | Separate zero's candidate loss from deterministic occupied-target controls on a declared exact domain. |
| `IA-14.4/Q3` | Pre-reconstruction frontier | Prove or refute that the zero candidate set empties before every completion fiber is singleton. |
| `IA-14.4/Q4` | All-row severity | Convert a proper quotient-loss law into an all-row zero exclusion, or construct a hard-survivor counterfamily. |
| `IA-14.4/R0` | Neutral recurrence connector | Prove that equality of a typed internal state yields a proper positive legal neutral child. Compute remains closed until then. |
| `IA-14.4/I0` | Method boundary | State the exact carrier class and preserved counterfamily for every generic or reconstructive outcome. |

## 6. Work Order And Stops

1. Run `HQ-1` on the first preregistered complete hard-regime row.
2. Route exactly to `HQ-2H`, `HQ-2Z`, `HQ-1G`, `HQ-1N`, or `HQ-1A` from its
   recorded discriminator.
3. Do not extend row scale merely because a finite pattern looks favorable.
4. Open recurrence computation only after debt `R0` is proved.
5. Stop the envelope lane when it becomes reconstructive, target-generic, or
   admits an explicit scalable hard-survivor family.

Direction 14.4 claims no all-row zero exclusion, proof-complexity lower bound,
or generic computational hardness. Every concrete run requires a
workspace-local preregistration and separate explicit user authorization.
