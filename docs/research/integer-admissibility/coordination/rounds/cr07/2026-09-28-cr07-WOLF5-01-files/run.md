# WOLF5/01 bounded exact-arithmetic run

Created: 2026-09-28 16:14 -07:00 (America/Los_Angeles).
Purpose: support W5-D8 with a fixed explicit lower-approximant sign-coherent shift.
Status before execution: preregistered; no result claimed yet.

## Domain / predicate

Candidate adjacent rational pair for `lambda_3 = log_2 3`:

- lower candidate `P/Q = 16785921 / 10590737`;
- upper candidate `P2/Q2 = 17087915 / 10781274`.

Check exactly:

1. `2**P < 3**Q` (lower candidate lies below `log_2 3`);
2. `2**P2 > 3**Q2` (upper candidate lies above `log_2 3`);
3. `P2*Q - P*Q2 == 1` (adjacent determinant-one bracket).

If all hold, then elementary rational bracketing gives

`0 < Q*lambda_3 - P < 1/Q2`.

This is the only intended mathematical evidence from the run.

## Command / limits / environment

Python 3 standard library only; exact arbitrary-precision integers, no network,
no dependencies. Maximum exponent is 17,087,915; two integer power comparisons
and one small determinant calculation. No enumeration, search, stochastic work,
or external dispatch.

Checker:

```python
P,Q = 16785921,10590737
P2,Q2 = 17087915,10781274
print(pow(2,P) < pow(3,Q))
print(pow(2,P2) > pow(3,Q2))
print(P2*Q - P*Q2)
```

Outcome and terminal values will be appended below before the result is used.

## Outcome — 2026-09-28 16:15 -07:00

Terminal output:

```text
True
True
1
```

Therefore the exact integer comparisons certify

$$
\frac{16785921}{10590737}
<
\log_2 3
<
\frac{17087915}{10781274},
$$

and the cross determinant is $1$. Hence

$$
0<
10590737\log_2 3-16785921
<
\frac{1}{10781274}.
$$

Run complete. No other computation was performed under this plan.
