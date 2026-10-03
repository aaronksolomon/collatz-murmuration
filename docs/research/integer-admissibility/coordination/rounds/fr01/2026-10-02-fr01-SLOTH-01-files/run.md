# SLOTH/01 exact-arithmetic review run

Preregistered 2026-10-02 22:15 -0700 before execution.

Purpose: independent arithmetic audit of OKAPI-D1 only. No search or
enumeration is authorized by this registration.

Fixed data: u = 137528045312, S = floor(u/34), Nmin = u-S.

Exact predicate:
L = Nmin^33 * 31^2356
R = 153^33 * 33^2508
and the run passes exactly when L > R.

The checker also reports S, the remainder u-34*S, Nmin, and the bit lengths
of L and R.

Execution budget: one CPython process using only built-in arbitrary-precision
integers; one fixed comparison; no randomness; no dependency installation;
no network; no parameter changes; stop after the displayed fields.

A failed predicate remains a failed independent review. No neighboring
denominator or modified inequality is authorized in this run.
