# TRA04 Forecast 01 — Hidden-Window Resistance

Date: 2026-09-07

Status: prospective forecast, before new P0/P1 hidden-prehistory evaluation.
Not a run preregistration or authorization. Governing local design:
[TRA04-CDIR-04](../compute-directions/TRA04-CDIR-04.md).

## 1. Information Boundary And Fixed Panel

The primary panel is the 23 saved proper initial single-root state-survivor
carriers: 17 on $(n,u)=(21,13)$ and 6 on $(22,13)$, with their original
physical priors. Exact source paths, carrier identifiers and hashes must be
fixed in the concrete run preregistration before new predicate evaluation.
All 23 are included, not only the 21 losing game roots. The 19 nonproper
state survivors are separate controls; boundary extensions are a second panel.

Already known: zero is absent on these complete rows; initial entrance moduli
equal one; candidate evolution rejects 20 proper candidates before a lap,
while three reach full-lap checks. None is a new prediction. Hidden-window
entrance-family membership and pruning have not been evaluated for this
forecast. These are selected hard cases on two rows, not independent trials
or a population sample.

## 2. Locked Predicates

Use the one-component notation and exact prior from
[TRA-04 Section 2](../directions/tra-directions-04.md#2-typed-objects-and-scaling-baselines):
$Q$ has length $q$ and weight $B_Q$; $N=n-q$, $U=u-B_Q$;
$x_*$ is its pinned entrance, $y_*=T_Q(x_*)$ its forward exit,
$M_{\mathrm{in}}=3^{B_Q-A}$ with earliest prefix weight $A$, and
$V=\lfloor2^z(3^u-2^u)/D\rfloor$.

For each transcript $\tau$, let $\operatorname{InSet}_\tau^+$ be its complete
positive hidden-entrance family and $\operatorname{InSet}_\tau^V$ its subfamily
whose entire hidden prehistory lies in $[1,V]$. Both retain the same physical
prior. Define the formula-only comparison envelope locally by

```math
\operatorname{Env}_\tau:=
\left[
\frac{2^Nx_*-2^{N-U}(3^U-2^U)}{3^U},
\frac{2^Nx_*-(3^U-2^U)}{3^U}
\right]
\cap[1,V]\cap(y_*+M_{\mathrm{in}}\mathbb Z).
```

This uses fixed-weight numerator bounds, not the extrema of an enumerated
hidden family. Define two panel counts (local notation):

```math
\begin{aligned}
\operatorname{HardCount}
&:=\#\{\tau:\operatorname{InSet}_\tau^V\ne\varnothing,
\ y_*\in\operatorname{Env}_\tau,
\ y_*\notin\operatorname{InSet}_\tau^V\},\\
\operatorname{PruneCount}
&:=\#\{\tau:\operatorname{InSet}_\tau^V
\subsetneq\operatorname{InSet}_\tau^+\}.
\end{aligned}
```

## 3. Forecast And Scoring

**Working forecast, tentative confidence:**
$\operatorname{HardCount}>0$ and $\operatorname{PruneCount}>0$.
The first predicts resistance to sufficient family rejection and the simple
envelope; the second predicts a real necessary constraint. They need not be
witnessed by the same carrier. This is a deliberately weak first forecast;
it does not predict a pruning rate or quantify how close the system is to
worst case. Report both exact counts by row, all family sizes, and whether
both effects occur in the same carrier.

| Complete-panel outcome | Forecast disposition | Payload and route |
|---|---|---|
| Both counts positive | Both predictions supported on this panel only | Hard prehistories plus eliminated paths; S2/T1 |
| HardCount zero | Hard-survival prediction wrong | Distinguish universal window emptiness from envelope rejection of surviving families; exact certificates to T1 |
| PruneCount zero | Constraint prediction wrong: window filter is maximally non-firing here | Exact unchanged families to S2/T1; do not relabel as near-worst success |
| Both zero | Both predictions wrong | Complete families and envelope certificates; T1 baseline absorption/separation audit |

The zero-count rows above overlap only in the explicitly stated both-zero
case; score each prediction separately. Absence of an exact closing entrance
is a replay check, not independent support for the forecast. A new match
requires independent cycle/model audit, not favorable scoring.

P0 replay failure invalidates downstream scoring until repaired. An incomplete
panel permits an existential positive score from a verified witness, but not
a zero count or complete rate. Preserve the missing domain and inverse frontier.
If symbolic inspection proves a predicate forced by the panel construction,
mark that component non-discriminating rather than crediting prediction skill.

## 4. Subsequent Forecasts And Record Discipline

Freeze this text and its hash with the run preregistration before implementing
or inspecting new predicate outputs. Record outcomes in a dated append-only
forecast assessment in the work ledger, cross-linked to the neutral compute
record; never rewrite the forecast to match the outcome.

Boundary extensions require a separately fixed inventory before scoring a
prediction about nontrivial entrance congruences. For scale, the working
expectation is nonuniform rather than automatic simplification: some adverse
survivors persist while simpler strata prune. This is not yet a scored scaling
forecast. After P1 chooses the discriminator and P2 supplies a feasible frame,
lock row strata, normalized horizon thresholds, coverage and counter-outcomes
before P3. Report preflight knowledge explicitly. No fitted exponent, generic
intractability claim or zero-frequency inference follows from this forecast.
