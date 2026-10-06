# AOP Corrected-Follow-Up Verification Return

Date: 2026-08-11

Status: completed deterministic arithmetic/formula verification

## Compute Statement

For every odd integer $m$ in

```math
3\le m<10{,}000,
\qquad
3\nmid m,
```

the verifier evaluated the odd-run length $K=v_2(m+1)$, the following exact
even-run length, and the next odd state. It checked the triangular cylinder
identities `AOP-R13.2`--`AOP-R13.3` and the incoming/outgoing
adjacent-excursion congruences `AOP-R13.6`--`AOP-R13.8` using exact integer
arithmetic.

```math
\boxed{3{,}332\text{ eligible inputs checked},\qquad0\text{ failures}.}
```

At decimal precision $100$, it also evaluated the five exact right-hand
sides governing `AOP-R10.2`--`AOP-R10.6`:

| Quantity | Evaluated right-hand side |
|---|---:|
| ground-rung $u$ | $2.015377036247930442450398005920561365964\ldots\times10^{35}$ |
| ground-rung $r_{\mathrm{def}}$ | $1.586878540675992410580708330873197187871\ldots\times10^{30}$ |
| derived ground-rung $n$ | $3.194297027267512061542400084573853323107\ldots\times10^{35}$ |
| $\varepsilon_{n,u}\ge1$ bound for $u$ | $4.021882121243981173660168333333333333333\ldots\times10^{23}$ |
| $\varepsilon_{n,u}\ge1$ bound for $r_{\mathrm{def}}$ | $2.479242403506563737177600000000000000033\ldots\times10^{22}$ |

Each decimal printed in `AOP-R10` is strictly below its corresponding value.

## Artifacts And Scope

- verifier: [`tools/verify_aop_followup.py`](../../../../../tools/verify_aop_followup.py)
- focused regression: [`tests/test_verify_aop_followup.py`](../../../../../tests/test_verify_aop_followup.py)
- terminal outcomes: verifier completed; focused test `3 passed`; scoped Ruff
  check passed
- arithmetic: exact Python integers for cylinders; Python `Decimal` precision
  $100$ for exponential/logarithmic bounds
- boundary: no parity-word enumeration, bridge enumeration, or cycle search;
  no inference beyond the exact finite identity-check domain and decimal
  evaluation
