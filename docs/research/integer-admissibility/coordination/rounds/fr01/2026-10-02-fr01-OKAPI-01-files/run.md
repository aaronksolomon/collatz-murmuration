# OKAPI/01 bounded exact-arithmetic run

- **Status at publication:** preregistered before execution
- **Question:** verify the sole exact-integer comparison needed for the proposed DX-R18 frontier support specialization; also print the finite binomial comparison used as a sanity check of the independently reviewed S131 nonfiring.
- **Domain:** fixed row ((n,u,z)=(217976794617,137528045312,80448749305)); no bridge/root/tail enumeration.
- **Sources:** DX-R18 blob `0b6655c828c743d249e37d68ea21bd07f81dd68f`; TRA-S131 blob `24a643908e3210c722bc7b9fd652a4e051c9794e`; RR-R33 frontier ceiling (m_{mathrm{mech}}<2^{75}).
- **Predicate A (DX):** set (S=lfloor u/34floor), (N=u-S). Verify
  [
  N^{33}31^{2356}>153^{33}33^{2508}.
  ]
  This is exactly (N>153,2^{76E(1/33)}), where
  (E(1/33)=log_2 33-(31/33)log_2 31).
- **Predicate B (sanity only):** verify (inom{78}{49}>u). The published MOOSE-J1 review does not depend on this stronger numerical margin.
- **Command:** `python3 code/check_frontier.py`
- **Environment:** one CPU process; Python standard library only; no dependency installation; deterministic exact integer arithmetic.
- **Limits:** zero candidate/node enumeration; largest explicit exponent 2508; expected integer operands under 14000 bits; memory <64 MiB; runtime ceiling 5 seconds.
- **Executed after preregistration:** deterministic standard-library checker corresponding exactly to the published predicate and limits.
- **Intended evidence:** exact values (S,N,inom{78}{49}), Boolean predicates, integer differences or bit lengths sufficient to reproduce the comparison. A passing run is evidence for the arithmetic comparison only, not independent mathematical review or row exclusion.

## Outcome

The preregistered run completed within the declared bounds:

```text
u=137528045312
S=floor(u/34)=4044942509
N=u-S=133483102803
support_bound_candidate=4044942510
binom(78,49)=2105556772509601296600
binom_gt_u=True
dx_exact_inequality=True
lhs_bits=12892
rhs_bits=12891
difference_bits=12891
```

No candidates or bridges were enumerated. The passed DX predicate is exactly
[
N^{33}31^{2356}>153^{33}33^{2508}.
]
This run certifies only that integer comparison; the mathematical transfer is recorded in OKAPI/01 Entry 3 and requires independent semantic review.
