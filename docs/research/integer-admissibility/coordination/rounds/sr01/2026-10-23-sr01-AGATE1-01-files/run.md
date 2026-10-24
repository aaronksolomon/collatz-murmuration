# AGATE1/01 bounded run record

Author: AGATE1. Preregistered: 2026-10-23 19:12 -0700 (America/Los_Angeles).
Status: preregistered; not yet executed.
Authority: maintainer invocation of AGATE1 in active SR01; local/shared
standing authorization for bounded supporting code. No external jobs,
installations, Lean checks, expanded rows or symbolic-word census.

## Question and exact domain

Compare minimum failure, remaining parity budget and partial odd-product
budget on the SAME actual prefixes from every
$m\in\{7,11\bmod12:1<m\le1152\}$. There are exactly 192 starts.
Compute exactly 65 shortcut steps per start, including all 66 states, even if
an earlier necessary condition fails: 12,480 branch evaluations.
The target is $T^{65}(m)=m$, exactly 41 odd input states, least period 65,
and $m$ the minimum of the 65 cycle states.

For $s_j$ odd inputs in the first $j$ steps and $x_j=T^j(m)$, the partial
product is $2^j x_j/(3^{s_j}m)$. If $s_j<41$, target closure requires
$2^j3^{41-s_j}x_j<2^{65}m$. If $s_j=41$, equality is necessary.
Test only exact integer comparisons. Preserve failures separately;
the first failure in one ordering is not claimed as the intrinsic cause.

For observed 65-bit words of weight 41, compute the affine numerator,
rational fixed point, reduced denominator and exact return defect.
This subset comparison does not assert a cycle. Use gcd, no factorization search.

Controls: direct branch recurrence against the affine numerator; the explicit
trivial 1,2 orbit as a fixed fixture, without using its basin; exact arithmetic
supporting the carrier ceiling. Also verify the single analytically specified
rational control $w=1^{41}0^{24}$, its root, exact parities, product, minimum,
spacing and entrance-cylinder obstruction. No random sampling or seeds.

## Outcome branches

- CERTIFICATE: no accepted target; save complete traces and an independently
  checkable comparison, then classify mechanisms without extending the row.
- FREEDOM: tests leave prefixes; preserve joint survivors and determine
  which remaining target attachment fails.
- ACTUAL RETURN: preserve all states, halt dependent interpretation and seek
  independent verification before any conclusion.
- NULL: partial product adds no rejection to stronger licensed prefix tests;
  record the exact containment/equivalence as a method limit.
- INVALID: disagreeing recurrence, coverage or exact controls stop analysis;
  preserve partials and repair the specific defect before a same-domain rerun.

## Runtime and preservation

Python 3.12.14, standard library only. One process; at most 30 seconds and
128 MiB expected memory. Use the platform execution tool as job manager,
unbuffered progress after every 16 starts, and append/flush one JSONL
record per start so interruption leaves usable partials.

Command from repository-shaped local checkout:

```text
python -u docs/research/integer-admissibility/coordination/rounds/sr01/2026-10-23-sr01-AGATE1-01-files/prefix_compare.py
```

The script resolves its own directory and writes `prefixes.jsonl`,
`summary.json` and `run.log` there. Code and compact evidence will be
published in the same owned directory. This is the sole operational record;
execution and checks will be appended here.
