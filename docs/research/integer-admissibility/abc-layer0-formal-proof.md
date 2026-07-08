# ABC Layer 0 — Formal Proof Draft

Date: 2026-07-06  

Canonical name: **IAP-L0-FP**.

This document is a standalone formal proof draft for ABC Layer 0.  It may cite
only published work and canonically named formal proof documents.

Formal dependency:

- **IAP-CB-FP** — ABC Cycle-Bound Formal Proof.  Supplies the Direct AB
  Envelope used in L0-F1.  Current repo sources:
  `../cycle-bounds/cycles.md` and
  `../cycle-bounds/cycle-length-bound-standalone.md`.

Published dependency:

- **Barina 2025** — supplies the verified Collatz convergence basin threshold
  used in L0-F2.

---

## L0-F0 — Setting

For a positive-denominator row $(n,u)$, define

```math
D(n,u)=2^n-3^u,
\qquad
z=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3.
```

The positive-denominator condition is

```math
D(n,u)>0.
```

Let $M(n,u)$ be the AB row minimum coordinate supplied by **IAP-CB-FP**.

**Claim.**  Layer 0 only uses the scalar row data
$(n,u,z,\varepsilon,M)$ and excludes all rows outside the survivor strip

```math
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
```

**Proof.**

1. Since

   ```math
   D(n,u)>0
   \iff
   2^n>3^u,
   ```

   taking base-$2$ logarithms gives

   ```math
   n>u\log_2 3.
   ```

2. Therefore

   ```math
   D(n,u)>0
   \iff
   \varepsilon(n,u)>0.
   ```

3. Layer 0 has no phase, selector, carry, or local-word data.  Its only
   exclusion mechanism is the implication from the AB envelope to the verified
   basin threshold proved below.

---

## L0-F1 — Direct AB Envelope

**Imported theorem.**  For every positive-denominator row,

```math
\boxed{
M(n,u)<\frac{z}{\varepsilon(n,u)}.
}
```

**Formal dependency.**  This is the Direct AB Envelope theorem from
**IAP-CB-FP**.

**Use in this formalization.**

1. The theorem is used only as an upper bound for $M(n,u)$.
2. No later Layer 0 step uses the internal proof of the AB envelope.
3. Later ABC layers inherit only the survivor-strip consequence, not the
   envelope proof itself.

---

## L0-F2 — Verified Basin Threshold

**Imported theorem.**  If

```math
M(n,u)<2^{71},
```

then the row is discharged by the known verification range and cannot support
a new positive integer cycle outside the verified basin.

**Published dependency.**  This is the verified basin theorem from
**Barina 2025**.

**Use in this formalization.**

1. The theorem is used as a black-box verification threshold.
2. The proof does not require any selector, parity-cylinder, or AB local-word
   structure.
3. Therefore the theorem is logically prior to all Layer 1 and Layer 2
   mechanisms.

---

## L0-F3 — Off-Critical Exclusion

**Theorem.**  If

```math
\varepsilon(n,u)>\frac{z}{2^{71}},
```

then the row $(n,u)$ is excluded.

**Proof.**

1. By L0-F1,

   ```math
   M(n,u)<\frac{z}{\varepsilon(n,u)}.
   ```

2. The hypothesis is

   ```math
   \varepsilon(n,u)>\frac{z}{2^{71}}.
   ```

3. Since $z>0$ and $\varepsilon(n,u)>0$ for a positive-denominator row, all
   divisions below preserve the inequality orientation.

4. Divide the hypothesis by $\varepsilon(n,u)$ and multiply by $2^{71}$:

   ```math
   2^{71}>\frac{z}{\varepsilon(n,u)}.
   ```

5. Equivalently,

   ```math
   \frac{z}{\varepsilon(n,u)}<2^{71}.
   ```

6. Combining steps 1 and 5 gives

   ```math
   M(n,u)<2^{71}.
   ```

7. By L0-F2, any row with $M(n,u)<2^{71}$ is discharged by the verified basin.

8. Therefore $(n,u)$ is excluded.

---

## L0-F4 — Survivor Strip Handoff

**Theorem.**  Every positive-denominator row not excluded by Layer 0 satisfies

```math
\boxed{
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
}
```

**Proof.**

1. Since the row is positive-denominator, L0-F0 gives

   ```math
   \varepsilon(n,u)>0.
   ```

2. Suppose the upper survivor-strip inequality failed.  Then

   ```math
   \varepsilon(n,u)>\frac{z}{2^{71}}.
   ```

3. By L0-F3, this strict inequality would exclude the row.

4. Therefore any row not excluded by Layer 0 must satisfy

   ```math
   \varepsilon(n,u)\le \frac{z}{2^{71}}.
   ```

5. Combining steps 1 and 4 proves the displayed survivor-strip condition.

---

## Layer 0 Formal Output

Layer 0 proves the implication

```math
\boxed{
D(n,u)>0
\quad\text{and}\quad
(n,u)\text{ is not excluded by L0}
\quad\Longrightarrow\quad
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
}
```

Equivalently, any nontrivial positive integer cycle not discharged by the
verified basin must enter later layers through the survivor-strip hypothesis

```math
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
```

This survivor-strip condition is the only Layer 0 hypothesis passed to Layer 1
and Layer 2.

---

## References

**Barina 2025.**  D. Barina, "Improved verification limit for the convergence
of the Collatz conjecture," *The Journal of Supercomputing* 81, Article 810
(2025).  Used only for the verified basin threshold.
