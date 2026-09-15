# Canonical-Budget Head Scaling

Date: 2026-09-09. Status: preregistered continuation of the user's authorized
first-layer compute/theory round. The completed full-head audit supplies the
controls; `TRA-S76`–`S77` supply rank extension and the affordability cap.

## Exact Domain

```math
\begin{gathered}
K=\{2,\ldots,64\}\cup\{72,80,88,96,104,112,120,128\},\qquad
X=\{65/41,485/306\},\\
m=5,\quad s\in\{0,1,2,3,4\},\quad J=\{0,1,2,6\}.
\end{gathered}
```

Here $s$ means surplus. At each $(k,x)$, compute `TRA-S75`'s combined
floor $\ell_{\mathrm{floor}}$. For $j\in J$, put

```math
\operatorname{Budget}_{k,x,j}
=N_0+5+\ell_{\mathrm{floor}}(x)+j-x(U_0+5).
```

Enumerate the complete affordable head class at $j=6$, surplus zero, using
`TRA-S77`'s exact position maximum and numerator interval. Filter those heads
by exact surplus and cost to recover all smaller declared budgets. Preserve
every accepted head and its gap, precision, arity, exact head demand and
cost excess. When this capped class is nonempty, its minimum is the true
minimum for that surplus on the full fixed-carry head class: excluded heads
cannot beat a cost at most six. An empty capped class means **cost exceeds
six or the whole class is empty**, not a whole-class absence certificate.

For each $k\ge9$, compare accepted words with the `TRA-S76` extensions of
all 21 saved rank-nine heads. This tests for affordable outsiders; it does
not assume that the templates exhaust any larger full class. The rank-nine
count and gap list are finite controls, not an all-rank theorem.

These are formal head ranks and slopes. The ratios do not supply a family
of actual coprime rows, canonical prefixes, integer histories or physical
carriers. Head length reaches 394; no ambient row census is launched.

## Forecast And Branches

Pre-run expectation: the fixed-template cost approaches a bounded head-demand
plateau, and nonzero cost above the baseline/tail floor becomes important as
rank grows. Complete affine cost collapse is not expected. Whether affordable
outsiders appear is deliberately left open; four equal counts do not warrant
an absence prediction. Known tail floors and inherited template successes
are controls, not new support for a hardness claim.

| Discriminator | Payload | Successor / scope |
|---|---|---|
| C1: affordable outsider, especially higher precision or lower cost | Full word, gap, rank, budget and failed template comparison | C2: exact connector/numerator identity and whether it has a rank extension; a finite exception defeats only the tested template-exhaustion claim |
| C1: no outsider on the complete capped domains | Full intervals, candidate counts, accepted template matches | C2: completeness of the fixed-connector family under this affordability hypothesis; no full-cone or all-rank conclusion |
| C1: floor attained for arbitrarily larger tested ranks | Exact minimizers and arities | C2: symbolic uniform affordability question with physical odd-cut admission still separate |
| C1: positive finite optimum | Exact minimum, binding head condition and best arity | C2: rank/precision cost law or its missing completeness premise |
| C1: empty capped class | Exhausted interval and strict cost-lower-bound-or-empty disjunction | C2: distinguish whole-class absence from cost beyond six; do not enlarge the budget automatically |
| C1: cap | Next numerator, completed rank/slope cases, partial heads and counts | Terminal partial domain; no exact minimum for an unfinished case |
| Any identity/control mismatch | First failed head and arithmetic equality | Stop and repair before dependent use |

## Verification And Operations

At all $k\le12$, compare complete accepted capped sets with the previous
full-head inventory filtered by this budget. Independently decode every
numerator by both existing decoders. Check full numerator/order, direct
canonical demand and prefix walks for accepted heads. Verify the rank-nine
extensions against `TRA-S76`'s gap/arity identities. Focused tests compare
canonical position maxima with brute-force small-word maxima and confirm
the demand plateau; no full suite.

Deterministic, no seed. Caps: 240 seconds, 1100000 numerator candidates,
128 MiB data, 3 GiB RSS. One stream of accepted heads, one completed case
table, events/source hashes, log and checkpoint; flush at most every 1.5 s.
Store exact interval, budget, next numerator, rejection counters and first
failed decoder/order/budget witnesses before the next checkpoint chunk.

Tool: `tools/probe_tra_head_cap.py`; wrapper: `tools/run_tra_head_cap.zsh`.
Launch: `screen -dmS tra-head-cap-01 /bin/zsh tools/run_tra_head_cap.zsh`.
Status: `tail -n 3 working_data/tractable-row-atlas/TRA-head-cap-01.log`.
Exclusive prefix: `working_data/tractable-row-atlas/TRA-head-cap-01`;
`-heads.csv`, `-cases.csv`, `-events.jsonl`, `-checkpoint.json`, `.log`.
Update the shared manifest and include this run in the round's single factual
work entry, separately from the local symbolic derivations.
