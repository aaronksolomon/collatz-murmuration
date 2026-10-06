# TRA Response-Box Preregistration

Date: 2026-09-06

Status: authorized by the user's request to push the open local directions;
completed; execution is recorded in the shared TRA operational manifest.
This is a bounded local extension
using `RR-R9`–`RR-R10`; it changes no canonical direction epoch.

## Question And Exact Domain

For a fixed canonical legal parent $L$, let $K\le L$ range over all legal
children on its row, including $K=L$. Use

```math
n=u+z,\quad D=2^n-3^u>1,\quad
\mathbf k=L-K,\quad
\mathbf N_L(K):=D\operatorname{Resp}_L(\mathbf k),\quad
\mathbf h_b(K):=(\min(k_t,b))_t,\quad b\in\{0,1,2\}.
```

Each transcript class $\mathbf h_b$ is a legal child interval
$[K^-,K^+]$. Define

```math
\begin{gathered}
\mathbf f^-:=\mathbf N_L(K^+)/D,\qquad
\mathbf f^+:=\mathbf N_L(K^-)/D,\qquad
\mathbf f^{[b]}:=[D^{-1}\mathbf N_L(K^+)]_{2^b},\\
\operatorname{BoxInt}_t:=[f_t^-,f_t^+]
\cap(f_t^{[b]}+2^b\mathbb Z).
```

Reduction at $b=0$ is modulo one. The tested predicate is `RR-R10`:
an empty coordinate rejects relative neutrality; if every coordinate has
one integral candidate, test the assembled vector's dyadic source,
canonical legality, and containment. Otherwise report unresolved.
No exact fiber-membership label enters this predicate.

| $(n,u,z)$ | Source population | Parent rule | Control role |
|---|---:|---|---|
| $(13,8,5)$ | 99 | Greatest legal bridge | Small comparison |
| $(21,13,8)$ | 9,690 | Greatest legal bridge | Prime $D=502829$ comparison |
| $(27,17,10)$ | 312,455 | First comparable equal-endpoint source pair | Composite $D=5077565$ proper-neutral control |

The greatest legal bridge is
$L_t=\lfloor tz/u\rfloor$ for $0\le t<u$, with $L_u=0$.
For the third row, scan profiles in increasing `profile_index`; when a new
profile first completes a strict comparable pair with the same
$[\rho]_D$, choose the earliest previously encountered compatible profile.
The larger bridge is the parent and the smaller the supplied proper-neutral
child. This is lexicographic order by the later, then earlier source index;
it does not rank pairs by subsequent box performance. Its supplied flat
endpoints must also agree.

All source profiles are read and validated; only $K\le L$ enter the
response census. Before classifying any box, stream the exact selected
parent, source hash, source indices, and supplied child to `parents.jsonl`.
If the required parent or positive control is absent, terminate invalid.

For each parent also test singleton point controls at
$b=\operatorname{ht}(L)$: the parent, the first source-order nonneutral
child, and the supplied proper-neutral child when present. This is not a
full census at reconstruction precision. No random sampling or seed.

## Arithmetic And Validation

All response coordinates are stored as integer numerators over $D$.
Initialize $N_0=\rho(K)-\rho(L)$ and propagate the exact odd transfer,
checking every dyadic division, the cyclic boundary, and

```math
\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf N_L(K)
=D(2^{L-K}-\mathbf1),\qquad
\mathbf N_L(K)\in D\mathbb Z^u
\iff\rho(K)\equiv\rho(L)\pmod D.
```

Independently reconstruct every source numerator from its bridge and
compare stored numerators where available. Verify source row counts,
consecutive indices, bridge legality, determinant, and the observed
bijection between canonical and supplied flat endpoint labels, including
their zero labels. Validate that every class's coordinatewise extrema are
attained source profiles. Ground-truth neutrality counts validate decisions
only after the box computation. A rejected neutral child invalidates the
run immediately and preserves the witness.

The hidden-family nonreconstruction flag is exactly
$|[K^-,K^+]|>1$. It is distinct from uniqueness of the possible integral
response. Record total neutral children and proper neutral children
separately; the diagonal $K=L$ is a positive control and cannot be
discarded silently. These are relative-fiber tests. Absolute-zero descent
would additionally require a supplied absolute-zero parent.

## Branches And Preserved Payloads

| Branch | Exact discriminator | Payload and disposition |
|---|---|---|
| `RB-A` | A rejected class has population $>1$ | Exact endpoints, response bounds/residues, empty coordinate or failed unique candidate; finite nonreconstructive capability for this rule |
| `RB-R` | Rejections occur but only on singleton classes | Deepest/largest surviving proper transcript and all point controls; finite reconstruction boundary for the declared panel/precisions |
| `RB-N` | No census rejection | Deepest/largest surviving interval and its coordinate candidate sets; next debt is the explicit correlated lattice/source intersection |
| `RB-H` | A unique candidate is a legal neutral child | Replayed child, response, source, and family population; verified positive certificate, no zero-existence inference |
| `RB-V` | Hash, source map, transfer, or neutral-control check fails | First exact failure; downstream phases stop as model/implementation invalid |
| `RB-X` | Resource or signal cap | Streamed profiles, memberships, completed classes, counters, and current phase; partial domain only, no complete-panel conclusion |

`RB-A` is a finite capability statement, not a uniform row-closure theorem.
`RB-R`/`RB-N` do not exclude other response predicates. Multiple integral
points in nonempty coordinate boxes leave their joint compatibility open.

## Pinned Sources And Execution

| Source | SHA-256 |
|---|---|
| `working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv` | `eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9` |
| `working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv` | `221a05bf6314590b58d1a2c71f8122c06fc9b67ac6bee86f5a633509075e8744` |

Implementation: `tools/probe_tra_response_box.py`; focused tests:
`tests/test_probe_tra_response_box.py`; wrapper:
`tools/run_tra_response_box.zsh`. Launch only after review and focused tests:

```bash
screen -dmS tra_response_box /bin/zsh tools/run_tra_response_box.zsh
```

Output prefix: `working_data/tractable-row-atlas/TRA-response-box-01`.
The wrapper redirects both streams to `TRA-response-box-01.log`.
Limits: 300 seconds, 4 GiB peak RSS, 128 MiB streamed output, and 50,000
census classes. The tool refuses existing output paths. Status checks:
`screen -ls` and the prefix's `checkpoint.json`/log.

Durable streams: `sources.jsonl`, `parents.jsonl`, accepted `profiles.csv`,
`members.csv`, `classes.csv`, exact `witnesses.jsonl`, `rows.jsonl`,
`events.jsonl`, `failures.jsonl`, atomic `checkpoint.json`, and one
`summary.md` manifest. Every source chunk, grouping chunk, and completed
class batch flushes; intervening heartbeats occur within approximately
1.5 seconds. The manifest records command, session, source pins, state,
output links, domain, caps, and terminal counters. Completion is recorded
in the local work ledger after the parent agent's review.
