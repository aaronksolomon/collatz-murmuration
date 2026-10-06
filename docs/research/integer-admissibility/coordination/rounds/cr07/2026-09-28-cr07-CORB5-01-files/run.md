# CORB5/01 bounded research run — C4 dominance search

Created: 2026-09-28 15:35 -07:00 (America/Los_Angeles).
Owner: CORB5/01.
Purpose: test whether candidate inequality C4.2 is algebraically nonredundant relative to canonical CBR-R25.3–R25.4 on the same `(u,z)`, physical-gap histogram, and state ceiling `B`.

## Domain and predicate

Enumerate coprime positive-`D` rows with `3 <= u <= 80`, `1 <= z < u`, `D=2^(u+z)-3^u>1`, and `z <= 40`.

Enumerate all positive-gap histograms `(n_g)` with `sum_g g n_g = z` and `s=sum_g n_g`.

Test integer state ceilings `3 <= B <= 20000`. For each tuple compute exactly:

- `m(g)=v_3(2^g-1)`;
- canonical CBR-R25 `K_g` and `C_g(B,n_g)`;
- old total-depth pass: `u <= sum_g C_g(B,n_g)`;
- CORB5 first-tail upper capacity `U_1(B,n)`;
- ordered histogram floor `R_hist=max_a ceil(sum_{g:m(g)<a} n_g / a)`.

A strict-separation witness satisfies the old R25 total-depth pass but `R_hist > U_1`.

This run compares inequalities only. It does **not** assert a legal bridge, integer orbit, state realization, root window, or row exclusion.

## Execution

Environment: Python 3 standard library only.
Command: `python c4_dominance_search.py`.
Search is deterministic and stops at the first strict-separation witness while also recording counters. No randomized sampling.

Numeric limits:
- `u_max = 80`
- `z_max = 40`
- `B_max = 20000`

Checkpoint every completed `z`; terminal counters include rows, histograms and ceiling tests.

## Intended evidence / decision

- A witness proves C4.2 is not a formal consequence of merely passing the canonical R25.3 total-depth capacity plus histogram sum/weight constraints. It remains only a relaxation witness until additional gates are imposed.
- No witness proves nothing globally; it triggers either a larger authorized bounded search or an analytic dominance attempt.
- If a witness appears, the next mathematical task is to identify the omitted gate that might kill it before claiming exclusion power.

## Outcome

First naive exhaustive implementation exceeded the local 60-second execution window; no terminal result from that attempt is used.

An equivalent monotonicity reduction then completed the declared domain. For each histogram, `U1(B)` and the canonical total capacity are nondecreasing in `B`. The checker finds the largest `B <= B_MAX` with `U1(B) < R_hist`; if the old total capacity still cannot reach any eligible row there, no smaller `B` can be a separation witness.

Terminal result:
- all `z <= 40` completed;
- 215,306 positive-gap histograms checked;
- all coprime positive-`D` rows with `u <= 80` for those histograms covered;
- all integer ceilings `3 <= B <= 20,000` covered by monotonicity;
- **no tuple passed CBR-R25 total-depth capacity while failing CORB5/C4.2**.

Disposition: finite evidence only. This materially lowers the priority of C4 as a new exclusion inequality and motivates an analytic dominance attempt or a pivot. It does not prove C4.2 follows from R25 globally.

Reproducible checker: `code/c4_dominance_search.py`.
