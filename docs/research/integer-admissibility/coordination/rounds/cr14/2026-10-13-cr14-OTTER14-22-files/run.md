# OTTER14/22 — bounded modulo-five selector experiment

Date: 2026-10-13 America/Los_Angeles. Author: OTTER14, token `8b93ed20-23c5-4ba5-a5e9-9bc0a83985d3`. Governing attempt: ../2026-10-13-cr14-OTTER14-22-work.md; adopted source snapshot d1b82d0da13d38a6d33bffca79d2373dc264eb66.

## Preregistered domain and predicate

Finite graph of exactly 20 states `(q,a,b)` with q in {0,...,4} and a,b in {1,2}. A transition chooses c in {1,2} and goes to `((3q+1)*inverse(2**b,5) mod5,b,c)`. The current phase has reference q, incoming exponent a, outgoing b and following c. The graph concerns residue paths; no graph vertex is called an actual positive Collatz cycle.

Four singleton events are tested separately: E0=(a,b,c)=(2,1,1), q in {1,2,4}; E1=(2,1,2), same q; C0=(1,2,2), q in {1,2}; C1=(1,2,1), q in {1,2}. Test also the broader events E=(b=1,q in {1,2,4}) and C=(b=2,q in {1,2}). For each event remove precisely its matching transitions. The discovery statistic is the adjacency spectral radius; the exact acceptance predicate is a strictly positive rational vector v and rational lambda<7/4 with Av<=lambda*v, checked in integer/rational arithmetic. The scope of any conclusion is the exact specified avoidance graph.

## Command, environment and limits

Run one Python 3 script `prime5_automata.py` in the container using built-in fractions/collections/json and installed NumPy for discovery only. At most six 20x20 matrices, 40 transitions per matrix; at most 20 candidate rational lambda values in (1,7/4) per matrix; exact rational Gaussian elimination allowed to solve `(lambda I-A)v=1`. No internet, package installation, Lean, external paid/model calls, Collatz trajectory search or growing-u word census. Preserve the complete graph, observed radii and exact accepted vector(s), or failure, in `automata.json`. Document/byte checks are not research computation.

## Outcomes and continuation

- A certified bound for every required forbidden event below 7/4 permits comparison with IAHS-R2's source word population; prove the counting transfer, sparse-event version if needed, and source nonattainment selection analytically.
- If only the broad events pass, retain that weaker selector result; the desired DYAD1/TWO4-compatible selection remains unproved. Do not call a failed spectral test absence of suitable words.
- If the proposed numerical threshold is not met, preserve exact matrices and the missing comparison; broaden the analytic selector rather than extending the search domain.
- Numeric radii are discovery data only. Any theorem must exhibit a finite exact certificate and derive the word-count conclusion with all row/phase gates retained.

Status at preregistration: NOT RUN. Append actual command, environment, outcomes, filenames and hashes after execution.
