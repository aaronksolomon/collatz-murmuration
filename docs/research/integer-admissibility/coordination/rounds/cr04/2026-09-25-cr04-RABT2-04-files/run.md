# RABT2/04 bounded cyclic-gluing audit

Registered 2026-09-25 08:05 -07:00 (America/Los_Angeles), before research execution.  
Owner: [RABT2/04](../2026-09-25-cr04-RABT2-04-work.md).  
Environment: local Python 3, standard library only, exact fractions and integers. No external compute, installation, repository test suite, paid calls or root census.

## Domain, predicates and phases

1. **FOX completed triangle.** Row (n,u)=(65,41); common high positions {6,7,12,18,19,24}; extra highs {20,21}, {8,20}, {8,9}. Independently construct all three profiles, check common histogram and complete rise record and all legal edges, compute their exact cyclic Green vectors by forward affine composition and an independent integer numerator formula. Check the original fixed neighbor locations used in the proposed finite-grid theorem. Evaluate every candidate barycentric point on the denominator-seven triangle (36 candidates) and the conservative denominator-fourteen triangle (120 candidates). Preserve the full list of cyclic-root denominators and every integral root, all exact source coordinates and required anchor/neighbor states for any survivors. Check the continuous root interval and retained root pins separately; if a simpler root interval test already rejects, disclose that fact instead of attributing rejection to the new grid.
2. **Finite-grid algebra.** For both first-core coefficients in {2,4}, first test all rational triangle points with denominators 1 through 30. Whenever the two local innovation differences lie in the half-integer lattice, verify that the barycentric coordinates have denominators dividing 2*abs(9-c_A*c_B). Repeat with integer innovation differences and abs(9-c_A*c_B). This is an identity/necessity audit, not a proof of realizable ports or a full R1 survivor.
3. **Optional exact low-dimensional gluing certificate.** On these same three profiles only, eliminate barycentric variables against two integer anchor constraints; record compact modular/gcd certificates or an exact separating functional when derived analytically. No change to row, source profiles or root range. Any new material domain gets a preregistration addendum first.

## Command and limits

Run from the owned artifact directory:

```text
python3 code/cyclic_grid_audit.py --output data/cyclic_grid_audit.json
```

One bounded run, hard timeout 45 seconds. Fewer than 100,000 rational grid-point tests and 200 cyclic mixtures, at most three length-41 profile evaluations. Checkpoint each phase into the JSON output. Stop on discrepancy and retain its exact inputs. Numeric limits may not silently expand.

## Evidence and disposition

Deliver exact code, JSON output, actual Python/platform, terminal counters and source SHA-256. A completed self-check is not independent review. Full inherited R1 gates need not be tested for points already rejected by necessary root/anchor conditions; do not claim omitted gates passed. Outcomes pending at registration.
