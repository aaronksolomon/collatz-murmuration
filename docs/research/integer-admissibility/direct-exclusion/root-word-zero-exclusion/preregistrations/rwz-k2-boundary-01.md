# RWZ K2 Boundary 01 Preregistration

Date: 2026-08-19

Status: completed exact descending-boundary probe; the $r=21$ slice is
nonempty with one verified prefix survivor; supporting evidence only

## Adaptive Decision

`RWZ K2 Prefix Congruence 01` completed every registered depth through
$Q=20$. It reduced the exact two-cap prefix relaxation from $18{,}206$ to
$17{,}530$ top-contact tuples and from $512$ to $499$ projected edge modes,
with

```math
\max\operatorname{edge}_3=21.
```

The broad $Q=24$ pass was then stopped by `SIGTERM` at a durable inner
checkpoint. At that point it had begun rechecking thousands of lower-edge
tuples that could not affect the maximum surviving ternary edge. Under the
user-authorized fast-fail program, this round replaces that low-value breadth
with an exact descending-boundary scan.

No conclusion below uses $x_{\min}<2^{75}$ or any consequence of a verified
state bound.

## Pinned Inputs

Base finite ledgers:

- `RWZ-k2-env-01-top-tuples.csv`, SHA-256
  `d04dad6a949271a4ce8b2b9459fdb8f0d8602d9cc32e2191f1bc149a6a78dcf9`;
- `RWZ-k2-env-01-edges.csv`, SHA-256
  `9075e6014b707846e8b4391eeba3549c4e9192ed850ad899710e35f6fc162672`.

Stopped prefix artifacts:

- `RWZ-k2-prefix-01-depths.csv`, SHA-256
  `c0778b7930f504fb09ea0ce337e359444c18f8e178772e42bea42060f82366be`;
- `RWZ-k2-prefix-01-tuples.csv`, SHA-256
  `f783873f21fab2ca589cdec791e723740825457941527d1e5c32676ef0d682ff`;
- `RWZ-k2-prefix-01-checkpoint.json`, SHA-256
  `3c556c06073b5e3819a7486703e2a5869e1312de80df435e8df083cb96455256`.

The implementation must regenerate all $18{,}206$ tuples from the exact
`RWZ-R6`--`RWZ-R7` predicates. It then removes precisely the rows whose
earliest eliminating depth is at most $20$. The four recorded depth-$24$
eliminations belong to the stopped partial pass and must be ignored. Required
reconstruction controls are

```math
N_{Q=20}=17{,}530,
\qquad
N_{r=21}=2,
\qquad
N_{r=20}=12,
\qquad
\max r=21.
\tag{RWZ-K2B01.1}
```

The terminal row of the pinned depth ledger must be

```math
(Q,N_{\mathrm{surv}},E_{\mathrm{surv}},r_{\max})
=(20,17{,}530,499,21),
\tag{RWZ-K2B01.2}
```

and the pinned checkpoint must have status `stopped` with completed depths
$3,4,6,7,8,12,16,20$.

## Exact Boundary Search

Use the exact two-cap state and normalization from
[`RWZ K2 Prefix Congruence 01`](./rwz-k2-prefix-01.md). Fix residual depth

```math
Q=24.
```

Partition the $Q=20$ survivors by
$r=\operatorname{edge}_3(F)$ and process slices in strictly decreasing $r$.
Within one slice, exhaust every retained top tuple, every compatible odd
multiplier quotient, the late second-cap branch, every early second-cap
schedule, and every legal monotone prefix through $t_1+23$. The bottom-
occupation condition $p_t<a_2$ remains mandatory throughout an early
schedule.

After a slice finishes:

1. if it has at least one survivor, stop and report that $r$ as the exact
   maximum surviving boundary at $Q=24$;
2. if it is empty, continue to $r-1$.

Thus the two $r=21$ tuples are tested first. Lower slices are not searched
once the maximum surviving slice is identified. This does not claim the
unsearched lower tuples are eliminated; it answers only the maximum-boundary
question.

Every retained bitset match must be reconstructed as an explicit prefix and
checked both in normalized coordinates and directly against

```math
3^r qD\pmod{2^{24}}.
```

## Outcomes

The mutually exclusive outcomes are:

1. **boundary retained at $r=21$:** at least one of the two leading tuples
   survives;
2. **strict boundary reduction:** all $r=21$ tuples fail and the first lower
   nonempty slice fixes a smaller exact boundary;
3. **no surviving slice:** every $Q=20$ survivor fails at $Q=24$.

A surviving prefix is not a neutral filter, full-$D$ zero, legal cycle, or
Collatz cycle. A finite slice exclusion is a probe outcome until separately
audited for theorem-level use.

## Durability And Outputs

Use exact Python integers. Refuse existing final and temporary outputs,
stream every tuple decision and progress event, checkpoint within long DP or
witness work, and defer `SIGHUP`, `SIGINT`, and `SIGTERM` to a durable inner
boundary. Heartbeats must appear at least every two seconds.

Output prefix:
`working_data/root-word-zero-exclusion/RWZ-k2-bdry-01`.

Required artifacts:

- `*-slices.csv` — one row per completed descending $r$ slice;
- `*-tuples.csv` — every processed boundary tuple and its exact decision;
- `*-witnesses.jsonl` — reconstructed survivors;
- `*-events.jsonl` — start, inner progress, tuple, slice, and terminal events;
- `*-checkpoint.json` — hashes, active slice/tuple, counters, command, and
  status;
- `*-summary.md` — continuously updated operational manifest;
- `*.log` — combined detached stdout and stderr.

## Detached Launch

- session: `rwz_k2_bdry_01`;
- wrapper: `tools/run_rwz_k2_boundary.zsh`;
- log: `working_data/root-word-zero-exclusion/RWZ-k2-bdry-01.log`;
- planned command:
  `screen -T xterm -dmS rwz_k2_bdry_01 /bin/zsh tools/run_rwz_k2_boundary.zsh`;
- implementation:
  [`tools/probe_rwz_k2_boundary.py`](../../../../../tools/probe_rwz_k2_boundary.py);
- focused controls:
  [`tests/test_probe_rwz_k2_boundary.py`](../../../../../tests/test_probe_rwz_k2_boundary.py);
- verification: focused test file passed (`5 passed`); targeted Ruff check and
  format verification passed; full repository suite not run;
- terminal status: complete; both $r=21$ tuples were evaluated, one survived
  and one was eliminated, so the stopping boundary remains $r=21$;
- factual return:
  [`RWZ-k2-bdry-01.md`](../compute-returns/RWZ-k2-bdry-01.md).
