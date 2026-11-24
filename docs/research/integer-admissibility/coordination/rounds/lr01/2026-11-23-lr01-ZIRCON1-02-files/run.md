# ZIRCON1/02 — bounded checks

## 1. Uniform-valuation reset capacity — preregistration

**Recorded before research execution, 2026-11-23 America/Los_Angeles.**
Purpose: test Z4.9 of the owned work, using a finite arithmetic packet
population rather than trajectories or an inverse tree.

- Domain: $B=2^{20}$, $T=2^{17}$, $1\le a\le11$, odd positive $t$,
  $b=2^at-1<T$, $(2B-1)/3<p=2\,3^{a-1}t-1<B$.
  Retain the native terminal valuation $q=\nu_2(3p+1)$ and exact rational
  $Q=(1+[1-(2/3)^a]/b)/A_T^a$. Nondivisibility by three, joins, counts and
  minimum bounds may be dropped only in the stated upper relaxation.
- Discriminator: for each possible $q$, compare the product of positive
  per-reset maxima against $L/\mathcal U_*$. Check the independent coarse
  bound obtained by summing positive $1/b-a/(3T+1)$ over the 34-pair table.
  Record either strict insufficiency or the actual unresolved capacity.
- Coverage cross-check: independently generate packets from all 65,536 odd
  starts $1\le b<T$, using $a=\nu_2(b+1)$ and its exact first reset.
  This is a finite integer eligibility calculation; do not iterate Collatz
  trajectories or search for a target path.
- Exact arithmetic: Python standard library `fractions.Fraction`, integer
  powers and valuations. Decimal approximations are explanatory output only.
- Limits: one pass over the stated odd starts, at most 11 progression rows,
  at most 34 potentially positive pairs, no dynamic program, no unbounded
  exploration, no packages/network/jobs. Stop and record any assertion
  failure rather than silently changing the population.
- Additional fixed checks: CH1.23's nine escape representatives and exact
  $\mathcal U_*$; $\theta<1$; the lower and upper correction endpoints; the
  $a\le7$ pruning inequalities. These reproduce finite imported constants,
  not a new escape census.
- Environment: workspace Python standard library, local container; exact
  Python version and hashes will be recorded with the outcome.
- Command from this matching files directory:
  `python verify_uniform_reset.py`.
- Artifacts: `verify_uniform_reset.py`, `uniform_reset_capacity.json`.
  Keep every eligible progression candidate in the artifact, the 34-pair
  reduction, per-valuation representatives and exact comparison values.
- Status at preregistration: not run. No numerical result claimed.

