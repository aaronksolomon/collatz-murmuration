# MAPLE7 bounded exact-arithmetic record

Date: 2026-10-24 (America/Los_Angeles).
Authority: explicitly invoked connected FR07 researcher; local AGENTS permits
bounded preregistered supporting code. This is an evaluation of analytic
bounds, not a trajectory search, word census, installation or formal check.
Owning work: [MAPLE7/01](../2026-10-24-fr07-MAPLE7-01-work.md), §§3–5.
Initial published proof blob: d7d9ce284aa50f19313593a5abb438586aa57af1.

## A1 preregistration — written before execution

Question: which fixed mixed selected-length/height strata receive a positive
exit-weight threshold from the attached-prefix bounds, and how do the bounds
compare with the reviewed isolated-B-word expression?

Domain: exactly ell=6,...,24 and h=0,...,9, J=75, 190 parameter rows.
Smaller licensed bands J=72,73,74 need no numerical panel: M is nondecreasing
in J and every relevant bound is nonincreasing in M, so J=75 supplies a
uniform conservative threshold. All other selected lengths retain prior
statements. No change of Collatz row or search over root values.

Inputs: exact a=414308493, b=2274365983, d=a+b,
W_*=145839979/9520 and C_B=binom(23,ell-1).
Calculate M=2^max(0,h+75-71-r_min), the two published formulas M7.17/M7.18,
the proposed combined charge (b+aM)C_B, and the prior uniform expression
using 15319 and 8C_B. The combination is a separate candidate until
independent review. Keep every negative or nonfiring output.

Predicates: exact sign, exact pairwise comparison, minimum over h,
first h with a positive improvement; no inferred integer occupancy.
Expected gain: ell21 has a positive root/height-uniform threshold.
Adverse: some low-height mixed classes remain nonfiring.
Null: a new formula may be weaker than an inherited bound; retain the max
of valid alternatives on the same set, never add them.
Invalid: arithmetic or source mismatch stops numerical claims; preserve
partial rows and diagnose before any changed run.

Command, from this matching directory:
python -u evaluate_bounds.py

Runtime: Python 3.12.14, standard library only (fractions, math, csv, json,
pathlib, sys). Hard finite loops: 190 rows; ceiling 30 seconds, 64 MiB
intended working memory, output under 250 KiB. No random seeds.
Launch: detached subprocess with stdout/stderr to audit.log; progress per ell.
Checkpoint: write and flush one exact CSV row at a time; output at every
completed ell. Partial CSV remains interpretable after interruption.
Outputs: bounds.csv, summary.json, audit.log. Code and compact evidence are
published inside this same owned artifact directory.
Status before execution: preregistered, not run.

## Outcome

Pending execution. This section will be appended after completion without
changing the preregistration above.
