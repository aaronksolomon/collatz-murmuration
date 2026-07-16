# ABC Layer 0 — Main Results

Date: 2026-07-02  
Primary theorem source: [`cycle-length-bound-standalone.md`](../../../cycle-bounds/cycle-length-bound-standalone.md)
Interpretation note: [`ab-layer0-work.md`](./ab-layer0-work.md)

> **Scope note (2026-07-09).**  Layer 0 provides genuine cycle-facing row
> restrictions: survivor rows, excess bounds, and near-critical window entry.
> It does not depend on a specific parity word for a given row.  These results
> are unaffected by the Layer 1/2 scope correction described in
> [`integer-admissibility-directions.md`](../../integer-admissibility-directions.md).

This document records the current Layer 0 status for the ABC program.
Layer 0 is the off-critical / cold-row exclusion stage. Its role is to remove
rows that are already forced into the verified basin by Archimedean AB-envelope
mechanics, before any selector or 2-adic carry analysis.

The key point is that the Layer 0 theorem target is already supplied by the
canonical cycle-bound proof. The historical `ab-layer0-work.md` note remains
useful as interpretation and notation alignment, but it is not the primary
result-facing source.

---

## L0.1 — Direct AB Envelope Input

For positive-denominator rows

```math
D(n,u)=2^n-3^u>0,
\qquad
z=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3,
```

the canonical cycle-bound proof gives the Direct AB Envelope bound

```math
M(n,u)<\frac{z}{\varepsilon(n,u)},
```

where $M(n,u)$ is the AB row minimum coordinate.

**Status**: Proved.  
**Source**: `cycle-length-bound-standalone.md`.

---

## L0.2 — Barina Basin Closure

Barina's verified range below $2^{71}$ closes all rows whose AB minimum falls
below that threshold.

Thus if

```math
M(n,u)<2^{71},
```

the row is excluded without selector/carry analysis.

**Status**: Certified, using the canonical proof plus external verification.  
**Source**: `cycle-length-bound-standalone.md`; Barina (2025) verification as
recorded in `theory-result-index.md`.

---

## L0.3 — Layer 0 Exclusion Criterion

Combining the Direct AB Envelope with the verified basin threshold gives the
off-critical exclusion criterion

```math
\varepsilon(n,u)>\frac{z}{2^{71}}
\quad\Longrightarrow\quad
M(n,u)<2^{71},
```

hence the row is excluded by pure Layer 0 reasoning.

Equivalently, the theorem-facing ABC work is reduced to the survivor strip

```math
0<\varepsilon(n,u)\le\frac{z}{2^{71}}.
```

Rows outside this strip are cold/off-critical and are already discharged by the
canonical cycle-bound proof.

**Status**: Proved/certified as an imported Layer 0 result.  
**Source**: `cycle-length-bound-standalone.md`; interpretation in
`ab-layer0-work.md` §16.

---

## L0.4 — Program Interpretation

Layer 0 should now be regarded as closed enough for the current ABC route:

```text
Direct AB Envelope
  -> off-critical AB floor collapse
  -> basin entry below 2^71
  -> row exclusion outside an extremely thin critical strip.
```

The remaining theorem-facing ABC work therefore starts inside the survivor
band, not on generic rows.

For the current program, Layer 0 hands the problem to Layer 1 and Layer 2
in the form

```math
0<\varepsilon(n,u)\le\frac{z}{2^{71}}.
```

**Status**: Established program handoff.
