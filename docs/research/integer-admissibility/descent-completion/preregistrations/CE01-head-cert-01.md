# CE-01 exceptional-head certificate — 01

Date: 2026-09-21. Status: preregistered before execution.
Authorization: maintainer supports GPT's proposed quick certificate study.
Owner: descent and completion / relative response. Theory source: CE-01.

## Exact obligation

Retain the positive coprime maximum-walk context and the full RR-R33 gate. CE-e
proposes that a full zero in the exceptional head class

```math
\mathcal H=\{L:r=43,\ L_{44}=0\}
```

has entrance residue and complete root list below the mechanical ceiling

```math
e=\frac{5969\,2^{67}-1568693}{7153},\qquad
x_i=e+i2^{70},\quad 0\le i\le31,
\qquad 0<x_i<2^{75}.
```

Before launch verify exact division, least-positive representative, spacing,
distinctness and that precisely these 32 progression members lie below $2^{75}$.
For every $x_i$, trace the physical shortcut map

```math
T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even},\end{cases}
```

through at most $N=512$. Let $A_N$ count odd departures. Stop at the first

```math
65A_N-41N\le0.
```

On a canonical full zero in the strict strip $u/n>41/65$, periodic ballot
legality instead requires $65A_N-41N>0$ for every $N>0$ by TRA-S127.4–.5.
Thus a recorded first witness rejects that explicit root. This uses no claim of
general Collatz convergence and does not infer MCC.

## Ceilings and records

At most 512 transitions/root, 16,384 total, 4,096 state bits and 30 seconds.
No adaptive extension, extra roots, row sweep or retry. Stream and flush every
transition to CSV and JSONL; checkpoint current root/state/counts and source
hashes. Log progress at root boundaries and at least every few seconds. A signal,
time/size ceiling or failure preserves partial records and unresolved indices.
An unexpected repeated nontrivial state stops the run for model audit.

Launch detached as

```text
screen -dmS ce01-head-01 /bin/zsh tools/run_ce01_head.zsh
```

Outputs and one operational manifest belong in
`working_data/descent-completion/ce01-head-01/`. After completion,
`tools/check_ce01_head.py` independently reconstructs the root list, replays all
integer transitions, verifies first-witness stopping, cross-checks CSV/JSONL and
summary/checkpoint, checks process completion and freezes input/source hashes.

## Outcome routing

| Discriminator | Preserved payload | Disposition |
|---|---|---|
| All 32 roots independently certified | First witnesses and replayable prefixes | Subject to CE-e source audit, exclude $\mathcal H$ on its exact gate. Combine with CE-d only as uniform early admission; no MCC claim. |
| Residual roots at $N=512$ | Exact residual roots, states and prefixes | Horizon-limited outcome. GPT studies the common residual condition; no automatic extension. |
| Head/root arithmetic mismatch | Both derivations and failing exact value | Stop; repair CE-e before using any trace. |
| Recurrence/checker/source mismatch | Collector and checker values | Model audit; no mathematical promotion. |
| Interrupted/limited | Complete partial stream and unresolved indices | Preserve partial scope; no retry without a new disposition. |

Near-worst-case theory disposition already assumes all 32 reject and still finds
only theorem cleanup. The next research target is the common-parent cost of
killing the full admissible first-edit trial family, not deeper cap-by-cap tracing.
