# TIGR2B CR05 — bounded scale-lift audit

Created: 2026-09-25T22:24:00-07:00 (America/Los_Angeles).  
Owner: [TIGR2B/01](../2026-09-25-cr05-TIGR2B-01-work.md).  
Status: preregistered; no research execution before this publication.  
Environment: existing CPython 3.13.5, Linux, Python standard library only; exact integers and fractions.Fraction. No installation, paid service, external job or model call.

## Phase P1 — deterministic cylinder / depth-bound audit

Domain: every exponent word of length 1<=q<=8 over {1,2,3}, at most 9,840 words. For E_i=sum_{j<i}e_j and C_0=0, C_{i+1}=3 C_i+2^{E_i}, construct the unique residue

```math
r_0=(2^{E_q}-C_q)(3^q)^{-1}\pmod{2^{E_q+1}}.
```

Predicate: the resulting q-step trajectory is integral, positive and odd; all noninitial states are units modulo three. In the first 3(F+1) translates, F=q(q+1)/2, find an initial unit with pairwise distinct odd states. Verify that r < 3(F+1)2^{E_q+1}. Verify translation of every intermediate state and preservation of the exponent word. This is a bounded audit of the analytic construction and bound, not a cycle or original-row search. At most 3,000,000 translated candidate checks; stop/report a cap without expanding it.

## Phase P2 — constructive large-state released-motif witness

Domain: exactly RR-R50.3's 42-edge mechanical word and six rise offsets (0,9,16,24,33,40). Fix relative height one only immediately after each rise; all other relative heights, including both window endpoints, are zero. Thus every complete plateau has K=1, including the final guarded successor.

Predicate: generate e_i=1+a_i+L_i-L_{i+1}; solve the one cylinder congruence, select an initial unit/distinct-state representative, and verify the complete deterministic chain. Check every original rise-start/rise-end anchor in the window, all its IN-WINDOW PRE/SUC tests, all observed 11 endpoints, anchor and OddNext injection, and the exact A/B/C coefficient tables used by RR-R50. No initial predecessor outside the released window, global root window, cyclic Green closure, full-row histogram or other global gate is asserted.

For translations by 3*2^{sum e+1}, compute all possible integer collision parameters exactly and preserve them. Verify states and invariance for k in {0,1,2,17,1000}; the all-k conclusion remains analytic. Check the generated entrance is above the independently retained 2^30 ceiling. Record full exact states, coefficients, residues and collision evidence.

## Phase P3 — general OL1 algebra and cyclic defect

Using the same actual mechanical window, verify homogeneous local Green translation and local guard preservation at the conservative OL1 period. Separately verify the telescoping seam identity on at most 32 bounded rational source perturbations on core rows (5,3), (8,5), (13,8), (19,12), with at most four selected window partitions per row. Exact cyclic Green inversion and every seam term are recomputed. This tests the algebraic identity only; no R1 survivor or additional zero is sought.

## Limits, command and intended evidence

Command from this files directory: `python code/scale_lift_audit.py --output data/scale-lift-audit.json`.

Single bounded invocation; maximum 9,840 cylinder words, 3,000,000 translated candidates, one released motif, five displayed motif translations, and 32 cyclic-defect tests. Numeric sizes are at most the actual motif's modular integers plus its 1,000th displayed translate, and the small fixed cyclic rows. No root interval scan, extra motif catalogue, sampling claim or resource expansion.

Intended artifacts: executed standard-library checker at `code/scale_lift_audit.py`; compact full JSON evidence at `data/scale-lift-audit.json`; outcomes and terminal counters appended below. Failures/corrections must be retained, not silently replaced by another domain.
