# IBEX10/06 run record — HD-1

Preregistered: 2026-10-02 13:46 -0700 (America/Los_Angeles), before mathematical execution.
Owner: continuing IBEX10; [HD/R0 theorem and scope](../2026-10-02-cr10-IBEX10-06-work.md).
Status: preregistered, not executed. This is a new bounded model-validation discriminator, not an extension of SC-1 or a cycle search.

## Domain, predicate and deterministic inputs

Single exact row (n,u,z)=(21,13,8), D=2^21-3^13>1. For k=1,...,8 enumerate every height vector (0,h1,...,h_(k-1),0) with interior heights in {0,1,2}. There are exactly 3280 candidate vectors across these eight depths. No other row, unconstrained boundary condition or larger depth is admitted.

Check the exact local inequalities h_(i+1)<=h_i+a_i, where a_i=floor((i+1)z/u)-floor(iz/u); compare exhaustive counts with the three-state transfer product. Every accepted vector must extend by zero to a full canonical legal profile on the same row. With the fixed mechanical prefix and initial height zero, confirm the height-to-gap-word map is injective. Check HD1's two block/aggregate matrices and the HD2 lower bound 121*N>=3*4^s*11^d on every tested prefix.

This tests fidelity of the observation model and its embedding, not the asymptotic row construction, exact integer closure, or the assertion of u simultaneously distinct factors on one parent. A large dictionary is NOT a positive-zero survivor. No comparison to an unknown cycle is counted as a successful test.

## Code, command, environment and numeric limits

Code: [code/check_height2_dictionary.py](code/check_height2_dictionary.py), SHA-256 `8be51b26bc9245c53f4f4bf302a38c00b8acf741872c5976e8a11e7e75efde84`, 8019 UTF-8 bytes. The code must be published unchanged before execution.

Command from this files directory:

```text
python3 -S code/check_height2_dictionary.py --output evidence/hd-1.json
```

Environment: Linux isolated working container, Python 3.13.5 standard library, one CPU process, no network calls, no added dependencies. The -S startup avoids the site-startup virtual-memory issue preserved in SC-1; no higher allowance is used.

Hard limits: u=13, n=21, k<=8, at most 16 occupied cells per constructed profile, 5000 visited candidates (planned exact total 3280), 100000 explicitly counted work-loop visits, 10 CPU seconds, 10-second alarm, 128 MiB address-space limit, 20-second outer tool timeout. No parallelism, alternate-input retry, cap splitting, paid call or central/external job. Any exhausted cap or assertion failure is a preserved unresolved/failed run, not evidence of nonexistence.

## Evidence and outcome routing

After each completed depth, save [evidence/hd-1.checkpoint.json](evidence/hd-1.checkpoint.json) with counts and cumulative counters. On completion save [evidence/hd-1.json](evidence/hd-1.json), including exact matrices/counts, a deterministic digest of the accepted legal vectors/gap words, example witnesses and terminal counters. Preserve errors and the last checkpoint on failure.

Pass: finite corroboration of HD1/HD2's observation model only; independent semantic review of HD/R0 and its asymptotic method scope remains required. Continue with the same-parent/full-horizon gap rather than enlarging the enumeration. Failure: preserve the exact defect and repair/withdraw only affected claims; no automatic rerun or enlargement is authorized here.

## Outcomes

Pending. Only routine syntax/hash validation of the staged script has been performed; the mathematical checker has not run.
