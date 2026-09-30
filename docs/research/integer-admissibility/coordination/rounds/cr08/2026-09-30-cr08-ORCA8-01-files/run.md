# ORCA8/01 bounded O2/O3 census run

Date: 2026-09-30.
Owner: ORCA8.
Purpose: adversarially test whether the exact O2 Kraft contraction is merely
formal or changes the accepted C15–C18 genealogy/root-deficit baseline.

## Command

    python o2_census.py

The executed local copy was identical in logic and bounds to the published
script.

## Frozen domain and limits

- \(2\le u\le128\).
- \(0<z<u\), \(\gcd(u,z)=1\).
- \(D=2^{u+z}-3^u>1\).
- \(0\le H\le3\).
- \(1\le k<u\).
- Exact Python integers and fractions.Fraction; no floating-point decision is
  used.
- Rows with \(m_{\rm mech}<7\) are counted but omitted from the nontrivial
  C18 comparison because the imported root floor already excludes them.
- This is a bounded same-chain calibration, not a full canonical-prior census.
- No paid model, network search, randomized sampling or long compute was used.

## Outcomes

- Eligible coprime positive rows: **2,083**.
- Nontrivial rows with \(m_{\rm mech}\ge7\): **247**.
- Parameter pairs with strict O2 capacity contraction: **990**.
- Contracted pairs with new \(G<u\): **423**.
- Pairs where old \(G\ge u\) but O2 \(G<u\): **17**.
- Rows whose optimized C17 deficit demand is strictly larger under O2:
  **70**.
- Old C18 excluded rows:
  \((19,12),(30,19),(49,31),(68,43),(71,45),(79,50),(87,55),
  (101,64),(109,69)\).
- O2-strengthened C18 excludes exactly the same nine rows in this domain.
- **New-only C18 exclusions: none.**

First cross-activation:

\[
(u,z,H,k)=(27,16,0,1),\quad
W=2,\ c=16,\ \kappa=12,
\]

so \(G_{\rm old}=32\ge27\) while \(G_{\rm O2}=24<27\).

Interpretation: O2/O3 create real nonvacuous baseline constraints and stronger
optimized deficit demands, but this bounded run does not produce a new
whole-row C18 exclusion.
