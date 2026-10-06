# ABC Layer 0 — Proof Sequence

Date: 2026-07-06  
Sources: [`abc-layer0-results.md`](../abc-layer0-results.md),
[`../cycle-bounds/cycle-length-bound-standalone.md`](../../../cycle-bounds/cycle-length-bound-standalone.md),
[`ab-layer0-work.md`](../ab-layer0-work.md)

This note records Layer 0 as a formal proof sequence for use by later ABC
layers.  It does not reprove the canonical cycle-bound argument; it imports the
Direct AB Envelope and Barina basin threshold as the Layer 0 theorem input.

---

## L0-P0 — Setting

For a positive-denominator row, set

```math
D(n,u)=2^n-3^u>0,
\qquad
z=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3.
```

Let $M(n,u)$ denote the AB row minimum coordinate used in the canonical
cycle-bound proof.

Layer 0 is the off-critical stage: it excludes rows for which the AB envelope
already puts the row minimum below the verified basin threshold.

---

## L0-P1 — Direct AB Envelope

For every positive-denominator row,

```math
\boxed{
M(n,u)<\frac{z}{\varepsilon(n,u)}.
}
```

**Proof.** Imported from the canonical cycle-bound proof.  This is the Direct
AB Envelope input recorded as L0.1 in
[`abc-layer0-results.md`](../abc-layer0-results.md).

---

## L0-P2 — Verified Basin Threshold

If

```math
M(n,u)<2^{71},
```

then the row is discharged by the known verification range: any corresponding
positive integer enters the verified basin and hence cannot support a new
cycle.

**Proof.** This is the Barina basin input used by the canonical cycle-bound
proof and recorded as L0.2 in
[`abc-layer0-results.md`](../abc-layer0-results.md).  The verification itself is
external; in this program it is used only as a certified threshold.

---

## L0-P3 — Off-Critical Exclusion

If

```math
\varepsilon(n,u)>\frac{z}{2^{71}},
```

then the row is excluded.

**Proof.** By L0-P1,

```math
M(n,u)<\frac{z}{\varepsilon(n,u)}.
```

The hypothesis gives

```math
\frac{z}{\varepsilon(n,u)}<2^{71}.
```

Therefore $M(n,u)<2^{71}$, and L0-P2 discharges the row.

---

## L0-P4 — Survivor Strip Handoff

All remaining positive-denominator rows for the ABC program lie in the
survivor strip

```math
\boxed{
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
}
```

Rows outside this strip are cold/off-critical and have already been excluded
by L0-P3.

**Proof.** The positive-denominator condition is $\varepsilon(n,u)>0$.  If the
upper inequality fails, L0-P3 excludes the row.  Therefore any row not handled
by Layer 0 must satisfy the displayed strip condition.

---

## Layer 0 Output Contract

Layer 0 hands Layer 1 and Layer 2 only the near-critical survivor strip:

```text
positive-denominator row
+ not cold by AB envelope / Barina
=> 0 < epsilon(n,u) <= z / 2^71.
```

No selector, carry, parent-anchor, or finite-word analysis is used in Layer 0.
Those mechanisms begin only after this survivor-strip handoff.

