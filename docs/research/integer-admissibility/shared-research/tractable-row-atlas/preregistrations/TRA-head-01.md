# Complete Bounded Carry-55 Head Fiber

Date: 2026-09-09. Status: preregistered. The user authorized the first
promising investigation and incorporation of the new theory return.
Owner: TRA; scope: work 02 Entry 2, HF-A, within the retained TW interface.

## Exact Reduction And Domain

Use `TRA-S68` with $k=8$, $m=5$, supplied tail $1000110101$ and minimum
padding $\ell_0=8$. Denote its baseline $W$ and old replacement $W^{[2]}$;
both have length 44 and weight $U=24$. For each adjustable weight
$r\in\{2,\ldots,10\}$ keep all replacement one-positions at ordinals
$i\ge r$ fixed. Let $a_i=p_i(W)$, $b_i=p_i(W^{[2]})$, $L_r=b_r$ and

```math
\begin{gathered}
\mathcal P_r:=\{(p_0,\ldots,p_{r-1}):
0\le p_0<\cdots<p_{r-1}<L_r,\ p_i\ge a_i\},\\
F_r(p):=\sum_{i=0}^{r-1}3^{r-1-i}2^{p_i},\qquad
R_{r,s}:=[F_r(b)-441\,3^r]_{3^{r+s}},\quad s\in\{0,1,2,3\}.
\end{gathered}
```

Here $b$ in $F_r(b)$ means its first $r$ entries. Let $W(p)$ be the
equal-length word with first positions $p$ and the fixed remainder. Exact
concatenation gives

```math
\rho(W(p))-\rho(W)
=3^{U-r}\bigl(F_r(p)-F_r(b)+441\,3^r\bigr),
\qquad
\rho(W(p))\equiv\rho(W)\pmod{3^{U+s}}
\iff F_r(p)\equiv R_{r,s}\pmod{3^{r+s}}.
```

The $-441\,3^r$ term must be retained: the old head itself does not preserve
surplus three. The domain is the whole declared head fiber above the baseline,
not the smaller coordinatewise box below the old head. It is not the full
incoming cone. Modulus compression is exact; no residue-coverage law follows.

For each $x\in\{8/5,13/8,5/3,7/4,19/10\}$ minimize the complete-word
$\operatorname{Need}_{W(p)}(x)$ over the target residue, including all fixed
head/tail positions. Preserve the head-only minimum, the fixed-remainder
demand, and a minimizing full word. Record exact canonical slack thresholds

```math
\ell_H(x)=\max\{8,\lceil24x-36+\operatorname{Need}_H(x)\rceil\},
\qquad H\in\{W,W^{[2]},W(p)\}.
```

These rational slopes all have $\log_2 3<x<2$. They are five formal slope
tests, not a continuous-slope certificate or an actual row census. Additional
trailing zeros do not change the demand. No actual component, integer baseline,
critical prior, properness or closing equality is supplied by this probe.

## Forecast And Branches

Pre-run near-worst expectation: enlarging the head domain may lower its
canonical demand, but a residue/remaining-facet cost persists somewhere on
this panel, especially at higher surplus. Strong complete collapse is allowed.
The predeclared test is whether every nonempty target fiber reaches the
baseline clipped slack threshold and every $(r,s)$ fiber is nonempty;
report failures by $r,s,x$, not a pooled retrospective label.

| Discriminator | Preserved payload | Successor or terminal conclusion |
|---|---|---|
| HF-A: residual gap or absent target at the largest declared $r$ | Complete domain/image counts, exact minimum or missing target, binding fixed facets | HF-C: analytic persistence in this head-budget class or a specifically larger head/carry class; this round terminates with its exact bounded obstruction |
| HF-A: smaller heads fail but larger heads close the gap | First successful $r$, full minimizer, normalized gap, arity and fixed remainder | HF-B: symbolic identity and the exact uniformity/physical-admission debt; no automatic larger census |
| HF-A: every largest-budget case reaches the baseline threshold | Complete residue witnesses and zero-gap inequalities on the slope panel | HF-B: uniform affordable repair question; the unchanged prior, actual integer baseline and other slopes remain gates |
| HF-A: a target exists but only a fixed later facet binds | Head minimum and exact later position/ordinal | HF-B: quantify that unchanged tail/head cost, not another isolated early-position example |
| HF-A: cap | Last completed lexicographic combination per $r$, partial image counts, all accepted heads and minima so far | Terminal partial evidence; only the preserved unfinished domain may be resumed after scope review |
| HF-A: control or replay mismatch | First tuple and failed word/residue/envelope identity | Stop and repair; dependent summaries are invalid |

The known two-position table of `TRA-S69a` is a control, not new evidence.
Carry-55 all-slack failure at $m=197$ (`TRA-S59`) is an analytic non-admission
control: no head is claimed to repair a nonexistent tail, and no such tail
search is launched. All expected failures have a retained-domain successor.

## Execution And Durability

Deterministic exhaustive combinations, no random seed. Independently replay
each target head's full numerator, order and excursion count; compare every
reported minimum with direct one-position evaluation and integer rounding.
Focused tests independently enumerate small binary head domains and replay
the supplied corrected heads. No full test suite.

Caps: 180 seconds, 256 MiB output, 3 GiB RSS. Stream every legal head to
`-domain.csv`, every surplus-zero-compatible head to `-hits.csv`, completed
case minima to `-cases.csv`, and run metadata to `-events.jsonl`. Checkpoint
progress, image counts and current bests every at most 1.5 seconds, with
lexicographic cursors recorded. Save controls before enumeration. Partial
files remain interpretable and do not certify complete minima.

Tool: `tools/probe_tra_head.py`; wrapper: `tools/run_tra_head.zsh`.
Launch: `screen -dmS tra-head-01 /bin/zsh tools/run_tra_head.zsh`.
Status: `tail -n 3 working_data/tractable-row-atlas/TRA-head-01.log`.
Output prefix: `working_data/tractable-row-atlas/TRA-head-01`.
Update the shared operational manifest and append one factual ledger entry
for this round. No new tracked compute report or empirical promotion.
