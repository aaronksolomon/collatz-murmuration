# IA Canonical Results Consolidation — Wave 20 Dependency Report

Date: 2026-07-24

Status: seven-label lift-rigidity and carry-compression audit complete;
canonical families remain unnumbered

Wave 20 covers WU-R1--WU-R7.

## Dependency Closure

```mermaid
flowchart TD
    CG[Canonical closure-gap recurrence] --> R1[WU-R1 lift rigidity]
    R1 --> R2[WU-R2 quality threshold]
    RE1[RE-R1 canonical carry] --> R3[WU-R3 source identities]
    CG --> R4[WU-R4 local compression]
    R3 --> R5[WU-R5 lift-zero balance]
    AB[Explicit Rhin and AB envelope] --> R5
    R4 --> R6[WU-R6 negative contact]
    R5 --> R6
    R4 --> RT5[RT-R5 representative transfer]
    RE1 --> R7[WU-R7 Knight syzygy]
    CRF47[CRF-R47 Knight character] --> R7
```

## Reciprocal Minimality And Family Affinity

WU-R1--WU-R2 form `family:integral-lift-rigidity`. WU-R1 retains the
universal one-fifth separation of a nonintegral cyclic lift profile from the
nonnegative integer lattice. WU-R2 is its complete orbit-wide quality
corollary.

WU-R3--WU-R4 and WU-R6 form `family:canonical-carry-compression`. WU-R3 is
the scalar and odd-gap regrouping of RE-R1's canonical carry coordinate.
WU-R4 independently retains the local compressed recurrence and exact
representative alphabet imported by RT-R5. WU-R6 is the direct negative
address and balanced-mass consequence of WU-R4--WU-R5.

WU-R5 forms `family:canonical-root-lift-zero`. It independently retains the
explicit Rhin/AB envelope, exact lift-zero onsets, and probability-weighted
carry balance. WU-R7 belongs to `family:carry-knight-translation`: it is a
summation-by-parts syzygy that transfers CRF-R47 and explicitly supplies no
new modular gate.

Three of the seven reviewed statements require independent canonical
coverage: WU-R1, WU-R4, and WU-R5. No new canonical number is reserved.

## Exact Boundary

- WU-R1 proves a one-fifth gap, not the stronger half-cylinder gap.
- WU-R2 requires quality at every cyclic phase.
- WU-R4's alphabet is a property of the canonical least-residue
  representative.
- WU-R5 uses the external Rhin estimate and its explicit onset.
- WU-R6 does not supply signed contacts.
- WU-R7 is a syzygy for linked data, not an independent admissibility
  condition.
