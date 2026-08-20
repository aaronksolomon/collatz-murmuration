# RWZ K2 Multiscale Envelope 01 Preregistration

Date: 2026-08-19

Status: completed exact fast-fail round under active RWZ Direction 01;
scalar relaxation nonempty; no $k=2$ exclusion claim

## Question And Fixed Domain

On the displayed first-surviving row

```math
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
```

test the full truncation-safe necessary system for a two-generator full-$D$
neutral filter from `RWZ-R6`--`RWZ-R9`. The round asks:

1. which exact binary--ternary edge pairs remain arithmetically possible;
2. what is the strongest last-generator floor obtained from every certified
   `CCA-R11.6` height, rather than the received choice $h=4$;
3. what phase floor follows after using the sharpened child-root ceiling;
4. whether the combined relaxation is empty, or admits an explicit
   adversarial survivor signature.

This is an exact inequality/certificate computation. It does not enumerate
words, legal ideals, phases up to $u$, or candidate values of the late phase.

## Certified State

For $S_+(F)=mD$, write

```math
e_2:=\operatorname{edge}_2(F)=2+\nu_2(m),
\qquad
e_3:=\operatorname{edge}_3(F).
```

The probe enumerates every integer pair in

```math
2\le e_2\le41,
\qquad
0\le e_3\le24,
```

and retains it only when the directed interval for

```math
m<\frac{2\Lambda_{n,u}}{4(\Lambda_{n,u}-1)}
```

permits an integer of exact dyadic valuation $e_2-2$ divisible by $3^{e_3}$.
Equivalently, with

```math
d(e_2,e_3):=2^{e_2-2}3^{e_3},
```

the retained multiplier has the form $m=d(e_2,e_3)q$ for positive odd $q$.
The number of such $q$ below the certified multiplier ceiling is recorded.

For each retained edge pair, enumerate the complete small first-generator
phase range $0\le t_1\le e_2$. Put

```math
p_1:=e_2-t_1,
\qquad
\ell_L(b_1)=p_1+1.
```

The phase is feasible only when an integer $a_1$ satisfies

```math
p_1+1\le a_1<\frac zu t_1.
```

This is stronger than applying the two inequalities separately and is a
required adversarial check.

## Multiscale Last-Generator Optimization

For every certified height $h\ge0$, let $Q_h$ be the isolated integral lower
bound from `CCA-R11.6`. Since only $e_3$ phases follow the last actually
occupied row and $\mathfrak p_t(L)<a_2$ before it,

```math
Q_h
\le
\left\lceil\frac{(a_2+h)u}{z}\right\rceil+e_3.
```

The exact least compatible integer is

```math
a_{2,\min}(h,e_3)
=
\max\left\{
1,
1-h+
\left\lfloor\frac{(Q_h-e_3-1)z}{u}\right\rfloor
\right\},
```

with the expression interpreted as $1$ when $Q_h\le e_3$. For each edge
pair, maximize this floor over $h$.

The height scan terminates only after a certified asymptotic upper bound on
all future $a_{2,\min}(h,e_3)$ is no larger than the current maximum. A fixed
uncertified height cutoff is not permitted.

For that stop certificate the implementation must also prove, by directed
intervals, that the subtractor in `CCA-R11.6` exceeds its limiting positive
term. This fixes the side from which the low-height bound approaches its
limit; the limiting ceiling alone is not an admissible tail argument.

## Late-Phase And Child-Root Bounds

For each edge pair, use the largest compatible odd multiplier to bound

```math
x'_0=x_0+4m
```

from the directed `RWZ-R4.6` state ceiling. Record the least integer $c$ for
which $x'_0<2^c$. The constant must be derived per edge pair; the received
coarse replacement $c=76$ is not assumed.

The second generator must satisfy both

```math
a_2u<t_2z
```

and the consecutive-odd child bound

```math
\left\lfloor\frac{t_2n}{u}\right\rfloor
\ge
u+a_2-e_3-c-2.
```

The probe inverts both inequalities exactly and records their joint lower
bound $t_{2,\min}$. Since

If $x'_0<2^c$, integrality gives $x'_0\le2^c-1$. Together with the strict
state bound and the odd-run congruence this sharpens the run cap by one unit:

```math
R\le U_{t_2}-a_2+c.
```

The implementation must retain this integral sharpening rather than replace
$2^c-1$ by $2^c$.

Since

```math
t_{\mathrm{last}}=u-1-e_3,
```

the edge cell is eliminated if $t_{2,\min}>t_{\mathrm{last}}$ or if
$a_{2,\min}\ge z$.

## Fast-Fail Outcomes

The mutually exclusive primary outcomes are:

1. **empty relaxation:** every edge pair is eliminated, giving a finite
   certificate for $k=2$ exclusion after analytic audit;
2. **strictly reduced survivor set:** some edge pairs are eliminated and the
   remainder is recorded exactly for the next boundary solver;
3. **nonempty broad relaxation:** the current multiscale, valuation, and
   child-run inequalities admit adversarial signatures, demonstrating that a
   new root-specific or containment constraint is required.

The probe must retain the lexicographically first survivor and the survivors
with smallest exclusion margins. A survivor is only a tuple satisfying the
declared necessary inequalities. It is not a legal ideal, neutral filter,
full-zero word, or cycle.

## Controls And Falsification Boundary

The implementation must reproduce:

- `CCA-R11.7` at $h=3,4$;
- `RWZ-R4.2` at $h=8$;
- the received $h=4$, worst-edge floors
  $a_2\ge1{,}971{,}810{,}682$ and
  $t_2\ge88{,}014{,}609{,}702$ when the received coarse $c=76$ is selected;
- `RWZ-R7` ceilings $e_2\le41$, $e_3\le24$.

Failure of any control aborts the run while preserving the checkpoint and
event record. Absence of a survivor proves only emptiness of this exact
relaxation after a separate proof audit. Presence of survivors proves only
insufficiency of the declared necessary system; no extrapolation to actual
neutral filters is allowed.

## Arithmetic Model And Outputs

Use 384-bit MPFR arithmetic with directed rounding for transcendental row
quantities and exact Python integers for all ceilings, divisibility, phase
inversion, and counts. The probe refuses to overwrite any output.

Output prefix:
`working_data/root-word-zero-exclusion/RWZ-k2-env-01`.

Required streaming artifacts:

- `*-heights.csv` — every scanned $h$, raw interval, and isolated $Q_h$;
- `*-edges.csv` — every enumerated edge pair and multiplier feasibility;
- `*-top-tuples.csv` — every exact
  $(e_2,e_3,t_1,p_1,a_1)$ top-contact tuple after multiplier feasibility;
- `*-survivors.csv` — every retained relaxation cell and optimized bounds;
- `*-events.jsonl` — start, progress, new-best, rejection, and terminal events;
- `*-checkpoint.json` — phase, counters, active indices, best bounds, command,
  session, and terminal status;
- `*-summary.md` — compact operational manifest with exact domain, counters,
  controls, outputs, command, and non-extrapolation boundary.

Rows and events are flushed and synchronized as written. The checkpoint and
running operational manifest are atomically replaced after each height and
edge chunk. `SIGINT` and `SIGTERM` are deferred to a chunk boundary so an
early stop leaves a terminal checkpoint, event, manifest, and usable partial
CSVs. Progress or a heartbeat is emitted at least every two seconds.

Implementation controls are in
[`tests/test_probe_rwz_k2_envelope.py`](../../../../../tests/test_probe_rwz_k2_envelope.py)
and the shared directed certificate tests in
[`tests/test_verify_rwz_bounds.py`](../../../../../tests/test_verify_rwz_bounds.py).
Both focused files passed together on 2026-08-19 (`7 passed`); targeted Ruff
checking and format verification also passed.

## Detached Launch

- session: `rwz_k2_env_01`
- wrapper: `tools/run_rwz_k2_envelope.zsh`
- log: `working_data/root-word-zero-exclusion/RWZ-k2-env-01.log`
- launch command:
  `screen -dmS rwz_k2_env_01 /bin/zsh tools/run_rwz_k2_envelope.zsh`
- terminal status: completed 2026-08-19; checkpoint `complete`
- operational manifest:
  [`RWZ-k2-env-01-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-k2-env-01-summary.md)
