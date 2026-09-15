# Full Head Fiber And Tail-Normalized Cost

Date: 2026-09-09. Status: preregistered; the user authorized a first layer
of local computations and contained supporting theory. This refines work 02
Entry 4's HF-B/HF-C questions within TW; no program epoch is changed.

## Exact Domain And Stages

**F1 — Release the whole head.** Use `TRA-S74`'s complete
$\mathscr H_{k,s}$ for $2\le k\le12$, $0\le s\le6$; here the local
short label $s$ means $\operatorname{Surp}$. All $2k+3$ head ones may move
within length $3k+10$, subject only to incoming position order and the exact
residue. Enumerate the full numerator progression at surplus zero once,
then classify every accepted head by $\nu_3(\operatorname{Gap}(P))$.
Higher-surplus classes are its exact divisibility subfamilies.

The candidate interval, residue, decoding and completeness proof are
(TRA-S74.1)–(TRA-S74.3). Preserve all accepted heads, normalized gaps,
precision, positions, and excursions after the fixed $m=5$ tail. Also record
the complete candidate count, decoder failures, order failures and first
witness in each rejection category. Do not enumerate all binary heads.

**F2 — Separate the costs.** Reuse those same head classes for every known
tail $m\in\{5,14,15,146\}$ and slopes

```math
X=(65/41,485/306,8/5,13/8,5/3,7/4,19/10).
```

All slopes satisfy $\lambda_3<x<2$, checked by integer powers. These are
formal slopes, not seven actual carrier populations. Record `TRA-S75`'s
$\ell_W$, $\ell_{\mathrm{tail}}$, $\ell_{\mathrm{floor}}$ and
$\ell_{\mathrm{best}}$, the minimizing head/full word, and

```math
\ell_{\mathrm{best}}-\ell_W,\qquad
\ell_{\mathrm{best}}-\ell_{\mathrm{floor}},\qquad
\operatorname{HeadNeed}_{k,s}(x).
```

Record an empty head class once in the class table and mark its cost cases
unavailable. Never turn emptiness into infinite measured slack or a repair
failure on an actual baseline. No closure/physical admission rate is defined.

**F3 — Contained symbolic export.** For each new precision threshold or
attainment of the combined floor, retain the first $(k,s,x)$ witness and its
head identity. Attempt an algebraic family only if a literal repeated-block
description is apparent. Otherwise preserve the exact finite head and the
uniformity debt. This stage is not an additional unrestricted search.

## Forecast And Branch Dispositions

Pre-run near-worst forecast: releasing the entire head may defeat some
restricted-head rigidity, while some precision classes remain absent or some
head costs remain positive above the combined baseline/tail floor. Report
these two claims separately, by rank and surplus. Known positive tail floors
are controls and do not confirm the forecast.

| Discriminator | Durable payload | Successor / terminal scope |
|---|---|---|
| F1: surplus at least three first appears | Complete head, gap valuation, first rank within this panel and all lower-rank counts | F2 then F3; test a uniform identity, not continued reliance on the old restricted-head miss |
| F1: a class is absent throughout the complete rank panel | Exact progressions and empty head classes | F3: analytic missing-residue question with these exact room/order constraints; terminal finite absence if no local identity is apparent |
| F2: all nonempty classes attain the combined floor | Complete minimizing words and equality on the stated slopes | F3 uniform head-affordability question; TW still needs integer-prefix/prior realization |
| F2: positive excess survives at the largest rank | Full head minimum, extremizing word and which inequality binds | F3 scoped head/precision cost law; physical hard-family injection remains separate |
| F2: only the fixed tail prevents baseline equality | Zero excess over the combined floor, nonzero baseline gap, exact tail facet | Tail-admission/odd-cut compatibility question; no claim of head rigidity |
| F2: increasing rank improves but does not uniformly settle cost | Complete rank/precision minimum table and first changes | F3 exact recurrence or counterfamily question; no fitted asymptotic law from eleven ranks |
| F1/F2: cap or incomplete class | Last completed rank/case, next numerator, all accepted heads and partial counters | Terminal partial evidence on the unfinished domain; no complete minimum there |
| Any stage: identity/control mismatch | Candidate and failed independent replay | Stop and repair that connector before downstream use |

No branch requires an empty physical population to fire. No branch claims
all-carry coverage, a complete upper cone, generic cycle exclusion or a
computational lower bound. Carry-55 forbidden tails, including $m=197$,
remain outside F2 and cannot be repaired by this head audit.

## Controls And Operations

Focused tests compare numerator enumeration against brute-force small fixed
weight words and both decoders. Every candidate is independently checked by
forced numerator-bit recursion and the dyadic parity decoder. Every accepted
head replays its full-word numerator/order identity. At $k=8$, intersect the
complete head family with all nine old fixed-remainder domains and recover
every old `TRA-head-01` hit count. Replay the $441,392,399,369$ explicit
corrections under their rank hypotheses. Each cost minimizer is checked against
the direct full-word demand and direct prefix walk at its threshold and one
slack below. No full test suite.

Deterministic, no seed. Caps: 240 seconds, 128 MiB data, 3 GiB RSS,
at most 1100000 numerator candidates; no rank above twelve. Stream accepted
heads immediately to `-heads.csv`; flush and checkpoint at most every 1.5 s,
with numerator cursor and accepted/rejected counters. Save one rejected
witness per category per rank in events. F1 class and F2 cost rows stream
as completed. Before F2, the full accepted population of each completed rank
is durable. A stopped run remains usable without a final summary.

Tool: `tools/probe_tra_head_full.py`; wrapper: `tools/run_tra_head_full.zsh`.
Launch: `screen -dmS tra-head-full-01 /bin/zsh tools/run_tra_head_full.zsh`.
Status: `tail -n 3 working_data/tractable-row-atlas/TRA-head-full-01.log`.
Exclusive prefix: `working_data/tractable-row-atlas/TRA-head-full-01`;
outputs `-heads.csv`, `-classes.csv`, `-costs.csv`, `-events.jsonl`,
`-checkpoint.json`, `.log`. The shared operational manifest records source
hashes, counters and status; one factual work entry records the whole round.
