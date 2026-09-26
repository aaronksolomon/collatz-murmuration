# IBEX3/01 — bounded exact finite-pattern lifting check

Registered: 2026-09-25T22:21:00-07:00 (America/Los_Angeles), before research execution.  
Owner: [IBEX3/01](../2026-09-25-cr05-IBEX3-01-work.md).  
Status: planned; outcomes will be appended.  
Environment: local container, CPython 3, standard library only; no network, installations, external jobs or paid services.

## Domain, predicates and limits

1. Independently compare the P1 residue formula with direct exact valuations for every exponent word of length 1 through 4 with letters in `{1,2,3}` and every odd root in one complete modulus `2^(sum(e)+1)`. At most 120 words and 50000 root cases; no random sampling and no inference beyond the finite check.
2. Construct the one frozen IBEX-LOCAL-R0 42-edge, six-rise, K=2 source. Compute its least parity-cylinder root, a unit root and explicit translated trajectories. Verify legality, complete rises, exact odd valuations, internal PRE/SUC, original rise residues, distinct displayed states, the SAME deterministic source recurrence, and all five A/B/C/A/B decoder intervals.
3. Repeat with the canonical one-edge head prepended, making 43 edges and canonical rises `(1,10,17,25,34,41)`. This remains an OPEN prefix, not an R1 witness.
4. Verify the proposed full released-decoder translation `3*2^68` and canonical-root translation `3*2^69` algebraically at each anchor and by finite checks at parameters `{0,1,2,7,31,1024,2^30,2^100}`. Intermediate sources/plateau choices remain fixed; verify all used residues and valuation predicates.

Hard limits: 30 seconds wall time; one standard-library script invocation; no enumeration of large roots, all profiles or full R1 witnesses. If a check fails, preserve the failure and amend the active claim rather than increase resources.

## Command and checkpoint

Run from this artifact directory:

```text
python3 code/finite_pattern_lift.py --output evidence/finite-pattern-lift.json
```

Checkpoint: deterministic terminal JSON, including complete fixed examples, profile/exponent data, anchor states, symbolic translation data, finite truth-table counters, Python version and assertion count. A successful computation checks the explicit artifacts; it does not replace the analytic all-parameter proof or independent semantic review.

## Intended evidence and scope

Deliver exact [code](code/finite_pattern_lift.py) and [output](evidence/finite-pattern-lift.json). The intended result is an adverse all-scale LOCAL family and a full-chain residue translation law. Periodic root compatibility, candidate roots, complete histograms and all-gate R1 admission are NOT tested or asserted.
