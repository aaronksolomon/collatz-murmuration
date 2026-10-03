# BISON10/08 NI-core — Forced equality analysis, no additional search

Registered before execution, 2026-10-02. Owner BISON10. This is a structural analysis of the UNCHANGED NI-1 inventory, not an enlarged or resumed Boolean search. NI-1 reached its declared operation cap; it remains unresolved and is not overwritten.

## Exact discriminator and elementary proof

Use the same 666 source candidates 5<=x<=2000, odd and 3-free, and all prime equations for actual f(x). Retain source/successor injectivity and the nonincidence exclusions. Variables are Boolean.

Collapse only proven equal selector variables. After aggregation, one prime equation of the form sum a_C z_C=0 licenses these rules:

- nonzero coefficients all of the same sign force all involved selectors to zero;
- two nonzero coefficients of equal opposite magnitude force their selectors equal;
- two coefficients not summing to zero force both selectors zero (the all-(1,1) option also fails, as do either singletons);
- a selector class containing an excluded pair must be zero.

Each rule is an exact implication; no rounding, relaxation of integrality or assumption about independently favorable witnesses is used. Iterate in ascending prime order and lexicographic excluded-pair order until unchanged. This is not new arithmetic independent of AOP's product or PUMA's prime-support infrastructure. It asks whether the previously capped finite problem has a short proof using compulsory co-selection alone, or leaves an explicit higher-arity core.

## Limits

One CPU, standard library, no network or dependencies. Exact same 666 inputs; zero search/branch nodes; at most 1000 full reduction passes; at most 2000000 metered arithmetic/constraint operations; 10 seconds internal wall time; 256 MiB memory; 8 MiB output. No DFS, MILP, meet-in-middle enumeration or candidate expansion is permitted in this analysis. Checkpoint after every reduction pass.

Code: `code/prime_core.py`, using the previously published `nonincidence.py` only for deterministic successor/factor definitions; the NI-1 main/search is not invoked.
Output: `results/ni-core.json`, including a complete list of elementary deductions, residual selector classes and residual prime equations.

## Routing

All classes forced zero: finite nonincidence impossibility certificate at B=2000, subject to independent review; not a universal incidence theorem.

Residual higher-arity core: retain exact classes, constraints, and mathematical reason the elementary rules stop. Do not label the core feasible and do not branch or enlarge NI-1. Analyze a minimal interaction symbolically or pursue a distinct authorized theoretical question.

Failure/cap: incomplete structural analysis, not an absence conclusion.
