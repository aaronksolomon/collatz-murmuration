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

## Executed first phase and preregistered logical-pair follow-up

The six fixed matrices have now been evaluated by `python prime5_automata.py`. Discovered radii (not proof): E0 1.8146941719513885; E1 1.8548268845500548; C0 1.8983597392782827; C1 1.9022074900300394; E 1.6528916502810713; C 1.4142135623730947. The broad E and C matrices each admit a positive rational certificate at lambda=27/16. No certificate below 7/4 was obtained for the four single-pattern matrices. This is failure of that proposed entropy argument, not nonexistence of compatible phases.

**New logical discriminator, before execution.** Existence of a complementary pair is `(E0 present AND C0 present) OR (E1 present AND C1 present)`. Its negation is a union of four double-avoidance classes: avoid E0 and E1; avoid E0 and C1; avoid C0 and E1; avoid C0 and C1. Testing those classes is a strictly different selection criterion, not searching more words or changing the six original graphs.

Read the saved first-phase matrices and form exactly these four matrices by intersecting their allowed transitions (entrywise minimum, valid because each transition has multiplicity one). Test the same six rational lambda candidates 27/16, 17/10, 55/32, 87/50, 349/200, 1749/1000, with exact rational Gaussian elimination and positive-vector verification. At most four further 20x20 matrices; preserve all results in `pairs.json` and code in `prime5_pairs.py`. If all four pass, derive complementary-pair word supply; if any fails, the corresponding explicit logical survivor remains and the simultaneous 2/3/5 claim is NOT established by this method. No additional domain or trajectory search is authorized by this follow-up.

Status of logical-pair follow-up at this append: NOT RUN.
