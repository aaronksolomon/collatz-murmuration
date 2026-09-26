# COBR3/03 — bounded independent periodic-return gate ablation

Registered before research execution: 2026-09-26 08:30 -07:00 (America/Los_Angeles).

## Target, object revisions and collaboration

On the SINGLE core row (n,u)=(65,41), independently reconstruct all height-one original-rise return chains at the original root-pinned terminal, using exact rational arithmetic. COBR-H1-OUT/R0 omits DX-R25 and other global screens but keeps original rise-end SUC and next-anchor PRE filters. IBEX3's concurrently published /02 now owns the same no-G25 replay; this run's distinct question is whether either neighbor filter, or BOTH, are actually needed for periodic rejection. The baseline mode is a shared comparison, not a second novelty claim.

COBR-H1-OUT/R1 is the family indexed by (keep_SUC,keep_PRE) in {0,1}^2. All modes retain the SAME complete root range, original integer rise-state ports, constant-prefix first-rise inclusion, exact legal plateau endpoints, chronological closure, positive odd-unit terminal and the same-source state cap. They omit DX-R25, full histogram, injections, all other global screens and local filters indicated by the mask. Every mode is only an OUTER rejection test; positive return is not R1 admission. No R1 clauses are changed.

## Predicate and exact bounds

Compute m_mech from the exact mechanical numerator and D. Enumerate x from ceil(m_mech/2) to floor(m_mech), g in {1,2}, with x=3 mod 4 and 2^(g+1)x=1 mod 3. Require the actual terminal (2^(g+1)x-1)/3 to be a positive odd unit.

Independently enumerate every possible first rise by the fixed all-zero prefix, not by importing LA1 code. At each reachable (p,r), consider all next rises q>p+1 with a_q=1 up to the appropriate terminal-dependent last-rise bound. Enumerate all plateau lengths K=1,...,q-p-1. Compute their endpoints using Fraction recurrence, filter the SAME K by retained SUC/PRE predicates, and test every possible positive odd-unit endpoint s=3 mod 4 with s<2m_mech. Test the root-pinned low terminal using the same plateau construction and the high terminal using its fixed high suffix, including duration one. Store all reached nodes, edges, per-root counters, successful terminal paths and a gate-failure explanation for any returned path rejected in another mode.

For each computed plateau family verify its strict monotone endpoint order and the analytic diameter bound W<(d-2)/3. In a SUC-high family verify W<(d-3)/3, and in its PRE-low subfamily W<(d-4)/3 when it contains at least two plateaus. Test the resulting singleton-port consequences at d<=15 and d<=40, respectively, using the exact modular endpoint lattices.

Hard limits: this one row only; four gate masks; 100,000 processed nodes, 2,000,000 corridor expansions and 3,000,000 raw integer endpoint candidates across the run; 120 seconds elapsed in the program. Stop and write an incomplete outcome with terminal counters if any bound is hit. No larger root range, row sweep, new dependency, solver, paid service or external job. No numerical zero/R1 witness claim follows from a returned outer path.

## Environment, command, checkpoints

Environment: local container, Python 3.13.5, standard library only. Command from this files directory:

```text
python code/return_gate_ablation.py --output outcomes/return-gate-ablation.json
```

Each completed mask writes a checkpoint; final output includes exact mechanical fraction, root range, per-root results, compact paths and terminal counters. Analytic inclusion and evidence limitations are recorded separately in the owned contribution. Newly written code imports no LYNX2/IBEX3 program; source output comparison is performed only after this independent implementation is fixed.

## Outcome

Pending execution. No completed certificate is asserted at registration.
